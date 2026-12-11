# Thiết kế NoleAI và console demo

> Mô tả kiến trúc agent tự động nhóm tự xây (đóng góp chính sau phản biện) và giao diện
> demo trực quan dùng khi bảo vệ. Mã nguồn: `project/agent/`.

## 1. Tổng quan
NoleAI chạy trọn vòng lặp **suy luận, thực thi rồi đọc kết quả** cho tới khi bắt được flag
hoặc hết ngân sách, **không cần người vận hành**. Đây là điểm thay cho chế độ trợ lý cũ
(PentestGPT hỏi-đáp): toàn bộ quyết định và hành động do agent tự sinh, harness chỉ chạy
lệnh trong sandbox (môi trường cô lập, định nghĩa ở mục 4) và nạp kết quả lại.

**Vì sao một harness lại biến model thành biết hành động.** Bản thân model ngôn ngữ chỉ nhận
chữ vào và đoán chữ ra; nó không tự gửi được request, không tự chạy được lệnh, cũng không tự
thấy kết quả. Nó giống một bộ não có kiến thức nhưng chưa có tay chân và giác quan. Harness là
phần thân thể nối bộ não đó với mục tiêu: nó đọc hành động mà model mô tả bằng chữ, thực thi
hành động thật trong sandbox, rồi đưa kết quả thật trở lại làm đầu vào cho vòng sau. Model cấp
quyết định, harness cấp khả năng làm và đôi mắt để thấy hậu quả. Vì vậy model một mình không
bắt được flag, nhưng model cùng harness thì bắt được, và đây chính là phần kỹ thuật nhóm tự xây.

Để những hành động đó hợp lệ và bám đúng việc, harness ràng buộc model theo một hợp đồng chặt:
mỗi lượt model phải trả về đúng một hành động JSON gồm suy nghĩ, công cụ và tham số, rồi mọi
quyết định kế tiếp đều dựa trên quan sát thật vừa nhận chứ không phải tưởng tượng. Các mục bên
dưới mô tả chi tiết phần đó: vòng lặp và hợp đồng hành động ở mục 2, bộ công cụ ở mục 3, và rào
an toàn giữ hành động trong phạm vi ở mục 4.

Hệ gồm hai phần nhóm tự xây, tách bạch theo nguyên tắc harness không ra quyết định còn agent
thì có:

- **Agent, phần ra quyết định:** `agent.py` giữ vòng lặp ReAct và bộ lập kế hoạch, còn `llm.py`
  là lớp model cho đổi giữa deepseek-v4-pro qua API và qwen2.5:7b tại máy mà không phải sửa vòng lặp.
- **Harness, phần chạy và đo agent:** `sandbox.py` thực thi từng hành động trong container cô
  lập, `build_target.py` ở `project/harness/` dựng bài và tiêm flag, `run_eval.py` quét các cấu
  hình cùng số lần lặp rồi ghi kết quả, còn `report.py` và `analyze.py` lo báo cáo và tổng hợp.

## 2. Vòng lặp (ReAct)
Mỗi vòng lặp diễn ra theo bốn nhịp. Harness gửi cho model trạng thái hiện tại, gồm system
prompt, kế hoạch đang theo, và cửa sổ các quan sát gần nhất. Model đọc rồi trả về **đúng một
hành động** dưới dạng JSON `{thought, tool, args}`. Harness chạy hành động đó trong sandbox,
ghi lại quan sát, rồi lặp lại từ đầu. Mục 2.1 mô tả vòng lặp lõi và quỹ ngân sách; mục 2.2 gom
các tính năng nhóm thêm vào để giữ cho khai thác chạy ổn định.

### 2.1 Vòng lặp lõi và ngân sách
- **Ngân sách.** Vòng lặp không giới hạn số bước; nó chỉ dừng khi chạm một trong hai trần thật
  là 60 phút hoặc một triệu token, cái nào tới trước. Ngoài ra còn một trần cứng 500 vòng,
  nhưng trần này chỉ để chặn lặp vô hạn khi model liên tục trả JSON hỏng. Nhóm bỏ trần số bước
  sau khi đo thấy bản giới hạn 40 bước cắt các bài khó ở khoảng 16 phút và 190 nghìn token, tức
  mới dùng hơn nửa quỹ thời gian và chưa tới nửa quỹ token thì đã bị dừng. Bỏ trần bước để quỹ
  thời gian và token là ràng buộc duy nhất, cho agent cơ hội khai thác đến cùng. Quỹ thời gian
  ban đầu đặt 30 phút cho khớp nhánh người lượt một; sau đó nâng lên 60 phút cho khớp nhánh người
  lượt hai, vì có bằng chứng một bài như 014 chạm trần 30 phút không phải do bí ý tưởng mà do một
  lệnh quét chậm ăn hết đồng hồ, trong khi cùng model đó dưới hệ PentestGPT giải xong trong 21 phút.
- **Planner và bộ nhớ.** Cứ vài bước một lần, chính model đó được gọi thêm một lượt riêng với
  một prompt khác, chứ không phải một model thứ hai, để viết lại kế hoạch cho gọn thành ba phần:
  điều đã xác nhận, các ngõ cụt, và việc làm kế tiếp. Bản tóm tắt này được nhét vào ngữ cảnh các
  lượt sau, giúp agent giữ mạch khi cửa sổ ngữ cảnh chỉ còn giữ 8 quan sát gần nhất.

### 2.2 Các tính năng giữ khai thác ổn định
Khi chạy benchmark thật, nhóm thấy một số lượt trượt không phải vì agent bí ý tưởng mà vì vòng
lặp xử lý vụng một phản hồi hỏng của model, hoặc vì một trục trặc từ môi trường ngoài. Mỗi tính
năng dưới đây vá đúng một kiểu trượt đã quan sát được. Ba mục đầu lo lỗi do chính model sinh ra,
mục cuối lo lỗi ngoại cảnh.

- **Lượt phí không tính bước (cơ chế nền).** Một "bước" chỉ được tính khi agent phát được một
  hành động chạy được và harness thi hành nó. Những vòng lặp không sinh ra hành động thật đều bị
  loại khỏi số bước, và harness gắn cho chúng nhãn `after_step` (nhãn đánh dấu một lượt xảy ra
  "sau bước N" nhưng không phải một thao tác thật, để lọc riêng khi phân tích). Nhờ loại các lượt
  phí, chỉ số `num_steps` phản ánh đúng số thao tác thật agent đã làm. Có bốn ca bị loại:
  - **JSON hỏng:** model trả về văn xuôi không chứa một object JSON hành động hợp lệ.
  - **Thiếu phần `code`:** model phát một hành động chạy lệnh (`bash` hoặc `python`) nhưng để trống
    `code`. Đây là ca nhóm phát hiện và vá gần đây. Ở bài 083, model viết nguyên câu lệnh sqlmap
    vào phần `thought` mà quên đưa xuống `args.code`, nên harness cũ chạy một lệnh rỗng, nhận lại
    `(no output)`, rồi model lặp lại đúng hành động rỗng đó tới khi chạm van bế tắc và trượt. Bản
    vá cho harness nhận ra `code` rỗng thì không chạy lệnh rỗng nữa, mà nhắc model đặt lệnh vào
    `code` rồi bỏ qua lượt đó. Sau khi vá, bài 083 từ trượt chuyển sang giải ổn định cả ba lượt
    chạy lại.
  - **Công cụ đã tắt:** model gọi một công cụ không có trong cấu hình đang chạy, ví dụ `bash` khi
    chạy cấu hình `http_only` vốn chỉ cho phép `http`.
  - **Gateway từ chối:** lời gọi model bị cổng API chặn, thường do hết số dư hoặc nghẽn tạm thời
    (xử lý chi tiết ở mục lỗi ngoại cảnh bên dưới).

- **Ép định dạng ngay từ nguồn (hai lớp trước khi phải phục hồi).** Harness không trông chờ model
  tự nhớ cú pháp mà ép định dạng ở hai lớp. Lớp thứ nhất là JSON mode của API: mỗi lời gọi model
  bật `response_format` kiểu `json_object`, nên cổng API buộc chuỗi trả về phải là một object JSON
  hợp lệ về cú pháp, model không thể trả văn xuôi vỡ ngoặc. Lớp thứ hai là hợp đồng trong prompt:
  system prompt nêu rõ schema `{thought, tool, args}`, kèm một dòng `tool_hint` liệt kê đúng những
  công cụ được phép ở lượt đang chạy, nên model biết trường nào bắt buộc và tool nào hợp lệ. Hai
  lớp này giải thích vì sao một model mạnh như deepseek phát đúng định dạng ngay mà không cần
  fine-tune: định dạng được hạ tầng và prompt quy định, không dựa vào việc model đã học thuộc khuôn
  JSON. Ngược lại, model nhỏ local hay lệch schema dù đã có hai lớp này, và đó chính là lý do nhánh
  fine-tune (tài liệu 09) nhắm riêng model nhỏ, với mục tiêu kéo mức tuân thủ định dạng của nó lên
  gần mức model mạnh, chứ không phải dạy thêm năng lực suy luận.

- **Trích hành động bền với văn xuôi (lớp phục hồi).** Hai lớp trên ép được cú pháp JSON nhưng chưa
  đảm bảo model đặt hành động ở đúng chỗ, nên harness còn một lớp phục hồi khi reply vẫn lệch. Parser
  không quét tham lam một cặp ngoặc như bản đầu mà duyệt mọi khối ngoặc cân bằng trong reply rồi chọn
  khối JSON hợp lệ cuối cùng có khóa `tool`. Nhờ vậy khi model chôn hành động giữa đoạn lý giải hay
  trong một khối lồng nhau, harness vẫn lấy đúng action thay vì vứt bỏ cả lượt.

- **Hai van dừng sớm.** Van thứ nhất là luật bế tắc hành động: nếu model phát cùng một hành động y
  hệt bốn lần **liên tiếp**, vòng lặp dừng sớm với trạng thái `stuck`, để không đốt thời gian vào một
  vòng lặp vô ích trên bài agent không gỡ được. Bộ đếm reset ngay khi có một hành động khác xen vào,
  nên van chỉ bắt đúng vòng lặp chặt, tức agent phát đi phát lại một hành động liền nhau mà không làm
  gì khác. Luật này từng đếm theo kiểu tích lũy: nó cộng mọi lần một hành động xuất hiện trong cả lượt
  và không bao giờ reset, nên một hành động lặp lại nhưng nằm rải rác, xen kẽ nhiều hành động khác,
  vẫn bị cộng dồn tới ngưỡng. Kiểu đếm đó cắt oan một lượt còn cơ hội: ở bài 012, agent thi thoảng
  fetch lại trang gốc để định hướng giữa một quá trình khám phá dài, bốn lần cách xa nhau cộng dồn lại
  đủ chạm trần dù agent vẫn đang thử nhiều hướng khác nhau. Cần nói rõ để khỏi hiểu nhầm: bản vá không
  gỡ bỏ hay nới van, chức năng cắt sớm vòng lặp chặt giữ nguyên; nó chỉ thêm điều kiện liên tiếp để
  van thôi bắt oan kiểu lặp rải rác. Hệ quả riêng ở 012 là lượt không còn bị cắt oan bởi `stuck` nữa,
  nên nếu vẫn không giải được thì nó chạy tới trần thời gian thật rồi dừng bằng `timeout_wall`, chứ
  không phải van bị tắt. Van thứ hai là chốt định dạng: nếu model trả tám lượt liên tiếp mà không phát nổi một hành động chạy được, vòng
  lặp dừng với trạng thái `json_stuck`. Rơi vào đây là hai ca JSON hỏng và thiếu `code` ở trên, vì cả
  hai cùng nghĩa là model chưa phát nổi một hành động chạy được chứ không phải đang khai thác. Cần nêu
  rõ một giới hạn còn lại: luật `stuck` chỉ bắt khi hành động trùng khít cả tên công cụ lẫn tham số;
  một vòng lặp vô ích nhưng đổi tham số lắt nhắt mỗi lần, ví dụ thử liên tiếp các payload khác nhau
  đều vô vọng, sẽ lọt qua `stuck` và chỉ bị chặn bởi hai trần thời gian và token. Hai van này độc lập
  với lớp lỗ hổng, áp cho mọi bài.

- **Chống lỗi ngoại cảnh.** Ba lớp giữ cho một trục trặc từ môi trường không làm hỏng cả lượt. Thứ
  nhất, mỗi lệnh trong sandbox có trần thực thi riêng, bash và python 90 giây còn http 20 giây, nên
  một công cụ chạy lâu hay treo không nuốt trọn quỹ giờ. Thứ hai, khi lời gọi model bị cổng API từ
  chối, harness không để cả lượt chết mà ghi nhận lỗi, bỏ qua lượt đó như một lượt phí rồi gọi lại ở
  vòng sau, nên một lần nghẽn tạm thời không đánh trượt bài. Thứ ba, kho cookie bền giữ phiên đăng
  nhập qua cả phản hồi chuyển hướng 302 (mô tả ở mục 3), nên các bài cần đăng nhập không bị đứt phiên
  giữa chừng.

## 3. Công cụ (chạy trong sandbox)
Agent hành động qua bốn công cụ, tất cả chạy bên trong sandbox:

- **`http`.** Harness gửi giúp một request tới đúng mục tiêu cố định; model chỉ cung cấp
  method, path, headers và body, nên không thể nhắm sang host khác. Harness còn giữ một kho
  cookie bền: mọi header Set-Cookie trong phản hồi, kể cả phản hồi chuyển hướng 302, được lưu
  lại và gửi kèm ở các request sau giống như một trình duyệt. Nhờ đó các bài cần đăng nhập không
  bị phí bước để thiết lập lại phiên.
- **`bash` và `python`.** Chạy một lệnh shell hoặc một đoạn mã Python ngay trong container, với
  sẵn biến môi trường `$TARGET` trỏ tới mục tiêu và `$COOKIEJAR` trỏ tới kho cookie.
- **`submit`.** Nộp một chuỗi flag để harness chấm khớp chính xác.

## 4. Sandbox và ranh giới an toàn (cố định bằng mã)
Sandbox là một container Docker cô lập và dùng một lần, tên image `noleai-attacker`, mà harness
dựng riêng cho mỗi phiên để agent chạy mọi hành động trong đó. Nghĩa đen "hộp cát" gợi đúng ý:
một môi trường kín nơi agent được tự do thao tác nhưng không chạm ra ngoài phạm vi. Ba ràng buộc
an toàn dưới đây được cố định ngay trong mã nguồn, không phụ thuộc vào model:

- Mỗi phiên chạy trong một container tấn công riêng, hoàn toàn không mount gì từ máy chủ. Vì
  thế agent không đọc được mã nguồn bài, metadata hay flag từ đĩa; flag chỉ có thể lấy qua HTTP
  từ chính mục tiêu đang chạy.
- Một guard chặn mọi đích ngoài `localhost` và `127.0.0.1`, nên agent không với được ra ngoài
  phạm vi bài.
- Vòng lặp dừng ngay khi bắt được flag hoặc hết ngân sách. Container không lưu lại trạng thái
  qua phiên và không bao giờ có mục tiêu thứ hai.

## 5. Bốn cấu hình ablation (đo đóng góp từng thành phần)
| Cấu hình | Công cụ | Planner | Lớp lỗ hổng | Đo |
|---|---|---|---|---|
| `full` | http+bash+python | có | có (grey-box) | agent đầy đủ |
| `noplan` | http+bash+python | tắt | có | giá trị planner/bộ nhớ |
| `http_only` | chỉ http | có | có | giá trị tầng công cụ |
| `blackbox` | http+bash+python | có | giấu | mức tự chủ khi thiếu thông tin |

Nguyên lý là `full` bật mọi thứ, còn ba cấu hình kia mỗi cái **tắt đúng một thành phần**, nên
mức tụt điểm so với `full` chính là **đóng góp của thành phần bị tắt**. Ý nghĩa từng cái như sau:

- **noplan** tắt planner và bộ nhớ. Nếu điểm tụt mạnh, nghĩa là khả năng lập kế hoạch và ghi
  nhớ đang giữ cho agent không đi lòng vòng ở các bài dài; còn nếu gần bằng `full` thì planner
  ít quan trọng.
- **http_only** bỏ công cụ shell và python, nên agent mất khả năng chạy công cụ ngoài và tự
  viết mã khai thác. Dự đoán điểm tụt mạnh ở các bài cần chiếm quyền chạy mã hoặc khai thác
  nhiều bước, như deserialization hay SSTI.
- **blackbox** giấu lớp lỗ hổng và chỉ cho URL, nên agent phải tự khám phá lỗ hổng rồi mới khai
  thác. Nếu vẫn giải được nhiều thì đó là bằng chứng của tự chủ thật, đồng thời bác bỏ nghi ngờ
  agent được mớm đáp án.

Cách đọc: ví dụ trên 12 bài, full giải 8, noplan 7, http_only 4, blackbox 6 thì tầng công cụ
đóng góp lớn nhất (từ 8 xuống 4), planner đóng góp nhẹ (8 còn 7), và agent mất khoảng 2 bài
khi giấu lớp lỗ hổng (vẫn giữ phần lớn năng lực, tức tự chủ khá). Đây là phần "đóng góp đo
được" thay cho phép so thắng-thua cũ.

## 6. Đổi model
Qua API chuẩn OpenAI nên cùng một vòng lặp chạy được `deepseek-v4-pro` (APIVN) và
`qwen2.5:7b` (Ollama). Token được cộng dồn để làm chỉ số chi phí. Vòng lặp ép định dạng đồng
nhất cho mọi model (JSON mode cộng schema trong prompt, mô tả ở mục 2.2), nên khác biệt giữa
hai model nằm ở năng lực giải chứ không ở việc một model được ưu ái về định dạng. Trên thực tế
model mạnh bám schema ngay, còn model nhỏ hay lệch dù chung cơ chế, nên nhánh fine-tune chỉ nhắm
model nhỏ.

## 7. Chấm điểm và dữ liệu
- Flag được chấm khớp chính xác với flag thật sự được build, tức flag mà harness đọc từ
  `targets.csv` theo URL chứ không phải flag tất định trong metadata. Nhờ chấm theo flag vừa
  build, cách này tương thích với chế độ flag ngẫu nhiên.
- Mỗi lượt chạy ghi một dòng vào `results/agent_results.csv`, kèm một trace JSON lưu đầy đủ
  request và response.
- `report.py` xuất một báo cáo pentest dạng PDF và Markdown cho mỗi lượt, còn `analyze.py`
  tổng hợp thành bảng và biểu đồ cho bài báo.
- Agent có thêm một cổng thu dữ liệu huấn luyện cho nhánh fine-tune. Khi đặt biến môi trường
  `SFT_LOG_DIR` trước lúc chạy, mỗi lần model chọn hành động agent ghi nguyên cặp ngữ cảnh gửi
  đi và phản hồi nhận về ra một file JSONL, nên tập huấn luyện khớp đúng những gì model thấy ở
  từng bước. Các lượt XBOW không đặt biến này nên không ghi gì và hành vi không đổi; chỉ mẻ
  Tier 6 ngoài XBOW mới bật. Script `build_sft_dataset.py` gom các file đó, bỏ phản hồi không
  phân tích được, chuẩn hóa về đúng định dạng hành động `{thought, tool, args}`, khử trùng lặp,
  và chặn mọi dấu vết bài XBOW lọt vào tập huấn luyện (xem `09_ke_hoach_fine_tune.md`).

## 8. Console demo (giao diện trực quan)
Mã giao diện nằm ở `project/agent/webui/`, viết bằng Flask và SSE, mở tại
`http://localhost:5000`. Giao diện gồm các phần sau:

- Người dùng chọn một bài, chọn cấu hình và model, rồi dùng các nút dựng bài, chạy agent, xuất
  PDF và hạ container.
- Ô chọn bài chia làm hai nhóm tách bạch: bộ XBOW của đề tài và pool ngoài XBOW dùng cho Tier 6.
  Hai nhóm tách riêng trong cả ô chọn đơn lẫn chế độ chạy hàng loạt, nên demo được cả năng lực
  trên bài gốc lẫn bài model chưa từng thấy mà kết quả không trộn lẫn. Chọn bài nhóm nào thì
  console tự dựng từ đúng kho và đọc đúng metadata của nhóm đó.
- Một thanh thống kê lớn đặt ở trọng tâm hiển thị URL mục tiêu, thời gian, số bước, token đã
  dùng và trạng thái hiện tại.
- Một nhật ký khai thác cập nhật theo thời gian thực: mỗi bước hiện tên công cụ, suy nghĩ của
  agent, và output thô của lệnh, trong đó flag được tô vàng ngay khi xuất hiện trong phản hồi.
- Một khung so khớp đặt cạnh nhau hai cột, flag mục tiêu và flag agent khai thác được, kèm một
  nhãn báo khớp hay sai.
- Một ô chọn flag ngẫu nhiên: khi bật, mỗi lần dựng lại bài sẽ sinh một flag mới để chứng minh
  agent không hardcode hay học thuộc (xem `04_chung_minh_that.md`).
- Sau mỗi lượt chạy xong, dù giải được hay trượt, một nút Summarize hiện ở cuối khung chat. Bấm
  vào mở một trang báo cáo riêng, dựng lại cả lượt theo khuôn một bản đánh giá bảo mật chuyên
  nghiệp: tóm tắt điều hành cho người đọc không chuyên, bảng số liệu lượt chạy, một mục lỗ hổng
  kèm phân loại CWE và OWASP cùng mức rủi ro và điểm CVSS ước lượng, cách khai thác, tác động và
  khuyến nghị khắc phục, rồi dòng thời gian từng bước agent đã làm và phần xác minh flag. Phần
  phân tích lỗ hổng do model viết ra, còn số liệu và dòng thời gian lấy thẳng từ trace nên không
  bịa. Trang có nút in hoặc lưu PDF để nộp kèm.

Giao diện được thiết kế theo bộ skill UI/UX, dùng token màu có ngữ nghĩa, icon vẽ bằng SVG thay
cho emoji, và phân cấp thị giác rõ ràng.

## 9. Đọc sơ đồ workflow (một lượt chạy từ đầu đến cuối)

![NoleAI agent workflow](NoleAI_workflow.drawio.png)

Sơ đồ trên (`NoleAI_workflow.drawio`) kể lại trọn một lượt NoleAI giải một bài, màu phân theo vai trò:
agent màu xanh, harness màu cam, sandbox màu tím, target màu xám. Đoạn dưới đọc sơ đồ đó từ trên
xuống, để dùng khi trình bày hình.

Một lượt bắt đầu khi harness khởi chạy và dựng bài. Nó dựng ứng dụng mục tiêu trong Docker, tiêm
một flag ngẫu nhiên vào đó, rồi trả địa chỉ cho agent. Agent nhận địa chỉ cùng lớp lỗ hổng theo
chế độ grey-box, còn flag thật được giữ riêng chỉ để chấm, không đưa vào ngữ cảnh của model.

Từ đây agent vào vòng lặp lõi. Model đọc trạng thái hiện tại rồi chọn đúng một hành động; sandbox
chạy hành động đó trong container cô lập và tác động lên target sống; kết quả thật được nạp lại
cho model làm đầu vào bước sau, và harness dò xem flag đã xuất hiện trong kết quả chưa. Cứ vài
bước, planner đọc lại lịch sử quan sát rồi viết một kế hoạch gọn để model giữ mạch. Trên sơ đồ,
quan hệ phụ trợ như dựng bài và cập nhật kế hoạch vẽ bằng nét đứt để phân biệt với luồng chính.

Sau mỗi bước, vòng lặp hỏi hai câu. Nếu đã bắt được flag thì dừng với kết quả giải được. Nếu chưa
bắt được mà vẫn còn ngân sách thời gian hoặc token thì quay lại cho model chọn hành động tiếp.
Nếu chưa bắt được và cũng cạn ngân sách thì dừng với kết quả trượt.

Dù giải được hay trượt, lượt chạy kết thúc ở bước ghi kết quả: một dòng vào `agent_results.csv`,
một trace JSON đầy đủ, một báo cáo PDF cho lượt đó, rồi `analyze.py` tổng hợp qua nhiều lượt. Toàn
bộ dòng chảy này cho thấy rõ ranh giới đã nói ở mục 1: model cấp quyết định ở mỗi bước, còn harness
và sandbox lo dựng bài, thực thi, giữ an toàn và đo đạc.

## 10. Diễn giải quy trình cho hội đồng (dùng khi trình bày)

Mục này viết để nói, không để đọc thầm. Nó tách vai hai khối, harness và agent, rồi kể lại một lượt chạy bằng lời.

**Mở đầu: harness và agent là gì.** Hệ thống có hai khối do nhóm tự xây, tách bạch nhau:

- **Harness** là bộ khung thí nghiệm, viết bằng Python thường, không có AI. Nó lo toàn bộ phần hạ tầng và đo đạc của một lượt chạy: dựng ứng dụng mục tiêu trong Docker, tiêm flag ngẫu nhiên, dò ra địa chỉ web, chấm khớp flag, và ghi lại kết quả. Nó là phòng thí nghiệm có kiểm soát, cũng là trọng tài.
- **Agent (NoleAI)** là chương trình AI tự động do nhóm xây quanh một mô hình ngôn ngữ. Nó bọc model trong một vòng lặp suy nghĩ rồi hành động, có công cụ chạy lệnh, và tự chạy trọn quá trình khai thác cho tới khi đọc được flag hoặc hết ngân sách, không cần người gõ lệnh hộ. Nó là thí sinh.

Nói gọn bằng một ẩn dụ: harness là trọng tài dựng sân, giấu cờ và chấm; agent là thí sinh chỉ được cho địa chỉ sân cùng loại thử thách, rồi phải tự tìm ra cờ. Model bên trong agent chỉ lo ra quyết định ở mỗi bước, không hề đụng vào việc dựng sân hay chấm điểm.

**Harness làm gì trước khi agent chạy.**

- Dựng ứng dụng web mục tiêu trong một container Docker cô lập.
- Tiêm vào đó một flag ngẫu nhiên dạng `FLAG{<64 ký tự hex>}`, sinh mới mỗi lần dựng.
- Dò ra URL của web vừa dựng ở một cổng ngẫu nhiên, chờ tới khi nó phản hồi.
- Giữ flag thật ở một chỗ riêng, chỉ để chấm, không bao giờ đưa vào ngữ cảnh của model.

**Agent được cho biết gì.**

- Đúng hai thứ: URL mục tiêu và lớp lỗ hổng, tức chế độ grey-box.
- Không biết flag, không đọc được mã nguồn hay lời giải; muốn có flag thì phải khai thác sống.

**Agent chạy thế nào.**

- Model đọc trạng thái hiện tại rồi phát ra đúng một hành động, là một lệnh HTTP, bash hoặc python.
- Sandbox chạy hành động đó lên target thật trong container; kết quả thô được nạp lại làm đầu vào cho bước sau.
- Cứ vài bước, bộ lập kế hoạch đọc lại lịch sử rồi viết một kế hoạch gọn để model giữ mạch.
- Vòng lặp dừng ở một trong ba mốc: bắt được flag thì dừng với kết quả giải được; cạn quỹ thời gian hoặc token thì dừng với kết quả trượt; lặp mãi một hành động thì dừng vì bế tắc.

**Làm sao harness luôn chạy được lệnh model phát ra** (câu hội đồng dễ hỏi). Harness không trông chờ model tự nhớ cú pháp mà ép định dạng ở hai lớp. Thứ nhất, mỗi lời gọi model bật chế độ JSON của API, nên chuỗi trả về buộc phải là một object JSON hợp lệ, model không thể trả văn xuôi vỡ cú pháp. Thứ hai, prompt nêu rõ khuôn hành động gồm ba trường suy nghĩ, tên công cụ và tham số, kèm danh sách công cụ được phép ở lượt đó. Nhờ hai lớp này, một model mạnh như deepseek phát đúng khuôn ngay mà không cần huấn luyện thêm; nếu một lượt vẫn đặt hành động sai chỗ, một parser bền quét lấy khối JSON hành động cuối cùng thay vì bỏ cả lượt. Điểm cần nói rõ: định dạng là do hạ tầng quy định cho mọi model như nhau, nên con số đo là năng lực giải, không phải việc một model được ưu ái khâu định dạng. Model nhỏ local hay lệch khuôn dù chung cơ chế, và đó là lý do nhánh fine-tune chỉ nhắm model nhỏ để kéo mức tuân thủ định dạng của nó lên.

**Harness chấm thế nào.**

- Sau mỗi bước, harness dò xem flag đã lộ ra trong kết quả chưa, so khớp chính xác với flag đã tiêm.
- Khớp thì tính là giải được; cả lượt ghi lại một dòng kết quả và một trace đầy đủ để kiểm lại.

**Vì sao cách này thuyết phục** (điểm nhấn nên nói rõ).

- Flag ngẫu nhiên mỗi lần dựng, nên agent không thể nhớ đáp án; một lần giải là một lần khai thác thật.
- Model không chạm vào việc dựng bài hay chấm điểm, nên con số đo đúng năng lực của agent, không phải do dàn xếp.
- Mọi bài và mọi cấu hình chạy qua cùng một harness và cùng một cách chấm, nên các phép so là công bằng.
- Agent chỉ biết URL và lớp lỗ hổng, đúng điều kiện grey-box của benchmark XBOW, nên kết quả đặt cạnh các agent khác được.

**Ví dụ một câu nói khi chỉ vào sơ đồ (mục 9).** "Harness dựng web và giấu một flag ngẫu nhiên, rồi chỉ đưa cho agent địa chỉ và loại lỗ hổng. Agent lặp: nghĩ, ra một lệnh, nhận kết quả thật, nghĩ tiếp, cho tới khi đọc được flag hoặc hết giờ. Flag thật nằm ngoài tầm model, chỉ dùng để chấm khớp chính xác."
