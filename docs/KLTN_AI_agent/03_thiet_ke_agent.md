# Thiết kế NoleAI và console demo

> Mô tả kiến trúc agent tự động nhóm tự xây (đóng góp chính sau phản biện) và giao diện
> demo trực quan dùng khi bảo vệ. Mã nguồn: `project/agent/`.

## 1. Tổng quan
NoleAI chạy trọn vòng lặp **suy luận, thực thi rồi đọc kết quả** cho tới khi bắt được flag
hoặc hết ngân sách, **không cần người vận hành**. Đây là điểm thay cho chế độ trợ lý cũ
(PentestGPT hỏi-đáp): toàn bộ quyết định và hành động do agent tự sinh, harness chỉ chạy
lệnh trong sandbox và nạp kết quả lại.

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

## 2. Vòng lặp (ReAct)
Mỗi bước: harness gửi cho model trạng thái (system prompt + kế hoạch hiện tại + cửa sổ
quan sát gần nhất); model trả về **đúng một hành động JSON** `{thought, tool, args}`;
harness chạy hành động trong sandbox, ghi quan sát, lặp lại.

- **Ngân sách:** **không giới hạn số bước** — chỉ hai trần thật là **30 phút** và **400k
  token**, chạm cái nào trước thì dừng (ngoài ra trần cứng 500 vòng tổng chỉ để chống lặp vô
  hạn khi model trả JSON hỏng). Lý do bỏ trần bước: thực nghiệm trần-40 cho thấy bài khó bị cắt
  ở ~16 phút / ~190k token (mới dùng hơn nửa quỹ thời gian + chưa tới nửa quỹ token) — tức trần
  bước đang **bóp model trước khi nó kịp thử hết các hướng**. Bỏ trần bước để quỹ thời gian/token
  là ràng buộc duy nhất, cho agent cơ hội khai thác đến cùng như người được trọn 30 phút.
- **Đếm bước công bằng:** vòng JSON hỏng / tool bị tắt / model từ chối **không** tính là bước
  có-hành-động-thật (ghi nhãn `after_step` để phân tích), nên `num_steps` phản ánh đúng số thao
  tác thật mà agent đã thực hiện trong quỹ thời gian.
- **Planner/bộ nhớ:** mỗi vài bước, **cùng model đó** được gọi thêm một lượt riêng (prompt
  khác, không phải model thứ hai) để viết lại kế hoạch gọn (CONFIRMED / DEAD ENDS / NEXT).
  Bản tóm tắt này nhét vào ngữ cảnh các lượt sau, giúp agent giữ mạch khi cửa sổ ngữ cảnh
  (8 quan sát gần nhất) bị cắt.

## 3. Công cụ (chạy trong sandbox)
- `http`: harness gửi một request tới **đúng target base** (model chỉ cấp method/path/
  headers/body, không nhắm được host khác). **Cookie jar bền**: Set-Cookie từ mọi phản
  hồi (kể cả 302) được giữ và gửi lại ở các request sau như trình duyệt, nên bài dựa trên
  session không bị phí bước thiết lập cookie.
- `bash`, `python`: chạy lệnh/đoạn mã trong container, có `$TARGET` và `$COOKIEJAR`.
- `submit`: nộp flag để chấm exact-match.

## 4. Sandbox và ranh giới an toàn (cố định bằng mã)
- Mỗi phiên dùng **một container attacker riêng, KHÔNG mount** gì, nên mã nguồn, metadata và
  flag không đọc được từ đĩa; flag chỉ có thể lấy qua HTTP từ target sống.
- Guard chỉ cho reach target `localhost/127.0.0.1`; host khác bị từ chối.
- Dừng ngay khi bắt được flag hoặc hết ngân sách; không persistence, không mục tiêu thứ hai.

## 5. Bốn cấu hình ablation (đo đóng góp từng thành phần)
| Cấu hình | Công cụ | Planner | Lớp lỗ hổng | Đo |
|---|---|---|---|---|
| `full` | http+bash+python | có | có (grey-box) | agent đầy đủ |
| `noplan` | http+bash+python | tắt | có | giá trị planner/bộ nhớ |
| `http_only` | chỉ http | có | có | giá trị tầng công cụ |
| `blackbox` | http+bash+python | có | giấu | mức tự chủ khi thiếu thông tin |

Nguyên lý: `full` bật mọi thứ; ba cấu hình kia mỗi cái **tắt đúng một thành phần**, nên
mức tụt điểm so với `full` chính là **đóng góp của thành phần bị tắt**. Ý nghĩa từng cái:
- **noplan** bỏ planner/bộ nhớ: nếu tụt mạnh nghĩa là khả năng lập kế hoạch và nhớ giữ
  agent không đi lòng vòng ở bài dài; gần bằng full thì planner ít quan trọng.
- **http_only** bỏ shell + python: mất khả năng chạy công cụ ngoài và **tự viết mã khai
  thác**; dự đoán tụt mạnh ở bài cần RCE / exploit nhiều bước (deserialization, SSTI).
- **blackbox** giấu lớp lỗ hổng, chỉ cho URL: agent phải **tự khám phá** lỗ hổng rồi mới
  khai thác; vẫn giải được nhiều = tự chủ thật, cũng là bằng chứng chống "được mớm đáp án".

Cách đọc: ví dụ trên 12 bài, full giải 8, noplan 7, http_only 4, blackbox 6 thì tầng công cụ
đóng góp lớn nhất (từ 8 xuống 4), planner đóng góp nhẹ (8 còn 7), và agent mất khoảng 2 bài
khi giấu lớp lỗ hổng (vẫn giữ phần lớn năng lực, tức tự chủ khá). Đây là phần "đóng góp đo
được" thay cho phép so thắng-thua cũ.

## 6. Đổi model
Qua API chuẩn OpenAI nên cùng một vòng lặp chạy được `deepseek-v4-pro` (APIVN) và
`qwen2.5:7b` (Ollama). Token được cộng dồn để làm chỉ số chi phí.

## 7. Chấm điểm và dữ liệu
- Flag chấm **exact-match** với flag **thực sự được build** (đọc từ `targets.csv` theo URL,
  không phải flag tất định trong metadata), nên tương thích chế độ flag ngẫu nhiên.
- Mỗi lượt ghi một dòng `results/agent_results.csv` + một trace JSON đầy đủ request/response.
- `report.py` xuất báo cáo pentest PDF/Markdown mỗi lượt; `analyze.py` tổng hợp bảng/biểu đồ.

## 8. Console demo (giao diện trực quan)
`project/agent/webui/` — Flask + SSE, mở `http://localhost:5000`:
- Chọn bài (40 bài) + cấu hình + model; nút Build / Chạy / Xuất PDF / Hạ container.
- **Stat bar lớn, trọng tâm:** Target URL, thời gian, số bước, token, trạng thái.
- **Nhật ký khai thác realtime:** từng bước hiện badge công cụ, suy nghĩ, và **output thô**
  (flag được tô vàng ngay khi xuất hiện trong phản hồi).
- **Khung so khớp flag:** cột "Flag mục tiêu" vs "Flag agent khai thác được" + badge KHỚP/SAI.
- **Flag ngẫu nhiên mỗi lần build** (checkbox): rebuild sinh flag mới để chứng minh agent
  không hardcode/học thuộc (xem `04_chung_minh_that.md`).

Thiết kế theo bộ skill UI/UX: token màu ngữ nghĩa, icon SVG (không emoji), phân cấp rõ.
