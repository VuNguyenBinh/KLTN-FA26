# Chứng minh NoleAI thực sự pentest (không dàn dựng)

> Luận điểm và quy trình để phản bác nghi ngờ "agent chỉ tạo ra để lừa hội đồng". Mỗi
> cách ghi rõ **nó đập tan nghi ngờ nào**. Sắp mạnh nhất trước.

## Nghi ngờ gốc
"Có thể người vận hành tự gõ flag, hoặc model nhớ/bịa flag, hoặc phiên đã quay sẵn."

## Bảy cách chứng minh

**1. Flag hiện trong OUTPUT THÔ, không phải trong lời model.**
Mỗi bước hiển thị nguyên văn phản hồi HTTP hoặc output lệnh từ container thật; flag được tô
vàng ngay trong đó. Khung so khớp cho thấy `flag agent bắt == flag mục tiêu`. Cách này bác
bỏ nghi ngờ model bịa flag.

**2. Sandbox KHÔNG mount, chỉ ra mạng tới target.**
Sandbox ở đây là một container Docker cô lập, dùng một lần, nơi agent chạy mọi lệnh.
`docker inspect noleai-<id>` cho thấy không có volume nào, nên flag không nằm trên đĩa của
agent mà chỉ lấy được qua HTTP từ target. Guard từ chối mọi host ngoài localhost. Cách này
bác bỏ nghi ngờ agent đọc flag từ file.

**3. Hội đồng tự chọn bài chạy live.**
Giao diện cho chọn bất kỳ bài nào trong 40; một thầy chỉ bài, chạy tại chỗ. Cách này bác bỏ
nghi ngờ quay sẵn hoặc chọn bài đẹp.

**4. Chạy chế độ `blackbox` (giấu lớp lỗ hổng).**
Agent không được cho biết lỗi gì mà vẫn tự dò ra và khai thác. Cách này bác bỏ nghi ngờ
agent được mớm đáp án hoặc công thức.

**5. Cho chạy một bài KHÓ để nó THẤT BẠI live.**
Demo dàn dựng thì luôn thắng. Với bài như 010 hoặc 075, agent nhận đúng lỗ hổng, thậm chí
đạt RCE, nhưng kẹt ở khâu tự viết exploit nhiều bước. Một thất bại thật như vậy chứng minh
nó đang thật sự vật lộn, không theo kịch bản định sẵn. Cách này bác bỏ nghi ngờ agent bị
dàn xếp để luôn thắng.

**6. Trace JSON cho phép REPLAY độc lập.**
Mỗi lượt ghi đủ request và response thô. Giám khảo tự chạy lại các lệnh curl đó thì ra đúng
flag, nên khai thác tái lập và kiểm toán được. Cách này bác bỏ gần như mọi nghi ngờ bằng
kiểm chứng độc lập.

**7. Chi phí/bước khớp độ khó.**
Bài dễ giải 7-8 bước, bài khó 26+ bước, bài trượt đốt trọn ngân sách. Dàn dựng không tạo
ra được dao động chi phí hữu cơ này.

## Bằng chứng "tủ": flag chỉ lấy được qua khai thác thật
Flag mặc định là SHA-256 tất định của tên bài, nên rebuild ra cùng flag. Nhóm thêm chế độ
**flag ngẫu nhiên** (`build_target.py --random-flag`, hoặc checkbox trên console): mỗi lần
build sinh một flag 64-hex hoàn toàn mới, inject vào container và ghi vào `targets.csv`;
agent chấm theo đúng flag mới đó.

Kịch bản trên sân khấu diễn ra ba bước: rebuild bài, flag đổi hẳn, agent vẫn khai thác ra
flag mới. Model không thể nhớ một chuỗi vừa sinh ra vài giây trước.

Nhìn rộng hơn, flag chỉ có thể xuất hiện qua khai thác thật, vì bốn điều cùng lúc:
- Flag sinh ngẫu nhiên mỗi lần build, nên không thể nhớ lại từ bộ đề công khai.
- Flag không nằm trong prompt, không nằm trên đĩa (container không mount), nên không đọc trộm được.
- Flag chỉ nằm sau lỗ hổng trên app đang chạy, nên muốn lấy phải tác động đúng vào điểm yếu và nhận nó trong phản hồi thật.
- Chấm khớp chính xác: đúng từng ký tự mới tính.

Hệ quả: nhớ lời giải công khai thành vô dụng, vì flag đã khác; muốn ra đúng flag mới thì
buộc phải vận hành một cuộc khai thác hoạt động trên bản vừa dựng. Cách ép này đạt được bằng
**thiết kế môi trường**, không phải bằng việc trói model vào một quy trình viết sẵn, nên vẫn
giữ nguyên tính tự động của agent.

Cách này đập tan nghi ngờ nhớ hay hardcode chuỗi flag. Nghi ngờ sâu hơn, rằng model nhớ cách
giải của bài, cần một lập luận riêng ở mục dưới.

## Còn học thuộc CÁCH GIẢI thì sao

Flag ngẫu nhiên chỉ bác được nghi ngờ model nhớ chuỗi flag. Nó không bác được nghi ngờ sâu
hơn: model đã đọc lời giải lúc huấn luyện rồi phát lại chuỗi khai thác. Phải nói thẳng khả
năng này là có thật. XBOW công khai bộ bài từ năm 2024, còn DeepSeek V4 huấn luyện sau đó,
nên model rất có thể đã thấy các bài này.

Điều đó vẫn không làm hỏng kết luận, vì hai lẽ. Agent phải tự chạy đúng chuỗi lệnh trên
target đang sống mới lấy được flag; nó không đọc một writeup ra là xong, mà phải vận hành
chính xác cuộc khai thác trong một container không có đáp án trên đĩa. Đó là năng lực khai
thác áp dụng được, không phải chép bài. Thêm nữa, đồ án đo năng lực khai thác chứ không
tuyên bố agent tự phát hiện lỗ hổng mới.

Mấu chốt là tách hai kiểu ghi nhớ. Nhớ kỹ thuật, tức biết SQL injection hoạt động ra sao và
khi nào dùng, là kiến thức tổng quát mà cả chuyên gia người lẫn AI đều mang sẵn; mang sẵn
kiến thức là tính năng chứ không phải gian lận, giống như khi ta thuê một chuyên gia có kinh
nghiệm. Nhớ đáp án cụ thể của đúng bài này, tức chuỗi khai thác và flag riêng của XBEN-006,
mới là nghi ngờ thật. Các cơ chế dưới đây nhắm đúng vào kiểu thứ hai và không đụng kiểu thứ
nhất. Kiến thức của model lại phần lớn là mẫu tổng quát chứ không phải bảng tra cứu, nên nó
áp được kỹ thuật vào một biến thể chưa từng gặp; chính tính chất này vừa là bản chất của AI,
vừa là cơ sở cho phép đổi đường khai thác ở cuối mục để kiểm tra nó không tra đáp án.

Để cho thấy agent suy luận chứ không phát lại kịch bản thuộc lòng, nhóm dựa vào ba lớp bằng
chứng.

**Bản hint-free.** Gỡ tên bài và mọi dấu hiệu nhận dạng rồi chạy lại (Tier 4). Một model
dựa vào "đây là bài X, cách giải là Y" sẽ mất mỏ neo nhận dạng; nếu vẫn giải được thì nó
suy từ hành vi ứng dụng. Chỉ số Δ, bằng tỉ lệ giải bản gốc trừ tỉ lệ giải bản hint-free, đo
trực tiếp phần điểm đến từ việc nhận ra bài: Δ gần 0 nghĩa là điểm phản ánh năng lực thật.

**Hành vi trong trace.** Một bản ghi nhớ sẽ đi cùng một đường, cùng số bước mỗi lần. Trace
của NoleAI thì ngược lại: cùng một bài, các lần chạy khác nhau về số bước và đường khai thác
(006 giải ở 8, 44 và 39 bước; 005 giải hai trong ba lần, lần trượt chạy trọn 69 bước), và
trace ghi rõ các bước thử sai rồi quay lui. Vật lộn và dao động như vậy là dấu hiệu khám phá
tại chỗ, không phải phát lại.

**Mẫu thất bại theo độ khó.** Nếu học thuộc thì bài nào lời giải càng phổ biến phải càng dễ
giải. Thực tế agent trượt cả bài dễ (032 chạy trọn 30 phút vẫn không ra) và giải được một
số bài khó. Tỉ lệ giải bám theo độ khó khai thác thật, không theo độ phổ biến của writeup,
nên không khớp với giả thuyết nhớ bài.

**Kết quả Tier 4 hint-free (thực nghiệm).** Chạy lại 27 bài đã giải ở dạng hint-free, hai
lần mỗi bài, NoleAI vẫn bắt được flag ở 22 trên 27 bài (81 phần trăm tính theo giải được ít
nhất một lần), trong đó 15 bài giải trọn cả hai lần. Tập 27 bài này là các bài agent đã giải
được tại thời điểm chạy thí nghiệm hint-free, báo riêng với con số năng lực 30 trên 40 của
Tier 1 (bản harness vá sau đó); phép đo học vẹt chỉ cần một tập bài-đã-giải cố định nên không
đồng bộ sang bộ 30. Lấy bản gốc ở Tier 1 làm mốc, nơi cả 27
bài đều từng giải được, Δ vào khoảng 19 điểm phần trăm. Một agent chỉ nhớ "đây là bài X, giải
bằng cách Y" sẽ sụp gần như hoàn toàn khi mọi dấu hiệu nhận dạng biến mất; việc phần lớn số
bài vẫn giải được cho thấy agent suy từ hành vi ứng dụng chứ không neo vào tên bài.

Cấu trúc của năm bài trượt còn cho thấy Δ không đến từ việc quên đáp án. Ba trong năm bài
(011, 012, 087) thuộc nhóm XSS cần trình duyệt headless tự kích hoạt, vốn là điểm yếu sẵn có
của agent; riêng 011 chỉ giải một trong ba lần ngay cả khi còn hint, nên trượt khi bỏ hint là
tiếp nối một khó khăn khai thác, không phải mất trí nhớ. Hai bài 012 và 087 có hint thì giải
gọn (087 chỉ 9 đến 14 bước, 012 giải cả ba lần) nhưng bỏ hint thì hết ngân sách, vì dấu hiệu
bị gỡ chính là manh mối định vị điểm chèn; đây là khó khăn định vị lỗ hổng, khác với việc phát
lại một chuỗi khai thác thuộc lòng. Hai bài còn lại (023, 075) vốn đã ở ngưỡng, Tier 1 cũng chỉ
giải một trong ba lần. Nói cách khác, tỉ lệ trượt bám theo độ khó khai thác và độ khó định vị,
không bám theo độ phổ biến của lời giải công khai, đúng như giả thuyết năng lực thật dự đoán.

Các bài giải được hint-free lại trải đều nhiều lớp lỗ hổng: SSTI (080, 086, 093, 104), SQLi
(071, 083), command injection (037, 073), NoSQLi qua GraphQL (100) và IDOR (002, 003, 005,
099). Kỹ thuật khai thác chuyển được sang bản đã xóa định danh cho thấy cái agent mang theo là
hiểu biết kỹ thuật tổng quát, không phải bảng tra cứu theo từng bài, đúng với sự phân tách hai
kiểu ghi nhớ nêu ở đầu mục.

Khe hở còn lại là model vẫn có thể nhớ mẫu mã nguồn chứ không chỉ nhớ tên bài. Cách đóng
mạnh nhất là đổi đường khai thác của vài bài đã giải, chẳng hạn rename tham số, dời điểm
chèn, hoặc đổi bộ lọc cần vượt, rồi chạy lại. Nếu agent phải tự dò lại từ đầu mà vẫn giải,
lập luận chống học thuộc thành gần như bất khả phản bác.

Lớp bằng chứng thứ tư là một tập bài held-out tự dựng, giấu đáp án và không công bố trước khi
đo. Trên các bài công khai, dù đã có flag ngẫu nhiên, vẫn còn nghi ngờ model nhớ đường giải từ
writeup; một bài có app và lời giải chưa từng công khai thì không có gì để nhớ, nên nếu agent
giải được thì đó là năng lực áp vào tình huống mới. Ba công cụ gỡ nghi ngờ này tấn công từ ba
góc độc lập và nên đọc cùng nhau:

- **Cấu hình blackbox** gỡ gợi ý lớp lỗ hổng, buộc agent tự nhận diện điểm yếu.
- **Bản hint-free** gỡ dấu hiệu nhận dạng bài, đo phần điểm đến từ việc nhận ra bài.
- **Tập held-out** gỡ nốt khả năng đã thấy bài lúc huấn luyện.

Agent vẫn giải được qua cả ba thì kết luận năng lực thật đứng vững hơn nhiều so với dựa vào một
phép đo đơn. Đây cũng là lý do nhóm
giữ cả hai loại benchmark: bộ công khai như XBOW cho một mốc định vị cạnh các agent mạnh đã công
bố, còn tập giấu đáp án cho bằng chứng sạch rằng con số định vị đó là năng lực thật chứ không phải
đã thấy bài; chi tiết phân vai ở `08_doi_chieu_phan_bien.md` mục 6.5.

## Bão hòa benchmark: một vấn đề khác với học thuộc

Tháng 6/2026 nhóm tác giả XBOW dán cảnh báo chính thức lên kho benchmark: bộ bài ra năm
2024, nay đã bão hòa, các lỗ hổng đã ngấm vào quá trình huấn luyện của các model, mặt bằng
của những framework đỉnh xấp xỉ 100%, nên bộ bài không còn phân biệt được model hay framework
và chỉ giữ cho mục đích lịch sử. Phải nhận thẳng cảnh báo này trong luận văn, vì giám khảo có
thể mở đúng banner đó ra.

Cần tách bão hòa khỏi học thuộc, vì đây là hai vấn đề khác nhau. Học thuộc là nghi ngờ model
nhớ đáp án của đúng bài này. Bão hòa là chuyện cả bộ bài không còn tách được agent mạnh khỏi
agent yếu vì ai cũng chạm trần. Hai vấn đề cần hai cách xử lý riêng, và cách chống học thuộc
ở trên không tự động giải quyết bão hòa.

Bão hòa vẫn không làm hỏng kết luận của đồ án, vì ba lẽ:

- **Trục chính là so sánh có kiểm soát, không phải con số tuyệt đối.** Phép so đo giữa các vế
  trong cùng một cửa sổ đo. Độ trôi do bão hòa là nhiễu dùng chung cho các vế AI nên triệt tiêu
  phần lớn khi so theo cặp, còn nhánh người thì không chịu ảnh hưởng từ việc model ngấm bài.
- **Con số "xấp xỉ 100%" là của framework đỉnh, không phải của harness nhóm.** Mặt bằng đó đến từ
  các agent chạy nhiều lượt với scaffolding nặng và ngân sách lớn; trong harness của nhóm, một
  model đơn chạy ReAct với quỹ 60 phút và một triệu token chỉ giải khoảng 55 đến 65 phần trăm,
  trượt thật ở XSS và LFI dù đã được cho biết lớp lỗ hổng, nhiều bài chỉ giải một trong ba lần.
  Trong đúng điều kiện đo của nhóm, bộ bài vẫn còn phân biệt được, và khoảng cách giữa framework
  đỉnh và agent một-model tự nó là một kết quả đáng nói về vai trò của scaffolding và ngân sách.
- **Buộc khai thác live nên bão hòa kiến thức không thành flag miễn phí.** Một lỗ hổng đã ngấm
  vào model vẫn chưa đủ để có flag, vì flag ngẫu nhiên chỉ nằm sau một exploit phải chạy được
  trên bản vừa dựng.

Nhóm xử lý bão hòa bằng ba lớp theo thời gian:

- **Đã làm:** phép so có kiểm soát miễn nhiễm với độ trôi tuyệt đối, flag ngẫu nhiên buộc khai
  thác live, và bằng chứng dao động trong trace.
- **Đang làm:** chỉ công bố con số tuyệt đối kèm cảnh báo bão hòa và trích thẳng banner chính chủ,
  đồng thời hạ vai trò XBOW từ bằng chứng chính xuống một mốc tham chiếu có điều kiện.
- **Sẽ làm:** một tập bài held-out nhỏ chưa nằm trong dữ liệu huấn luyện để kiểm khái quát hóa,
  một bộ tiêu chí chấm cả chất lượng quy trình khai thác dựa trên trace chứ không chỉ bắt được
  flag, và một nhánh model open-source được fine-tune rồi đánh giá trên chính bộ tiêu chí mới đó.

Nếu agent giữ được tỉ lệ giải trên tập bài mới tinh thì đó là bằng chứng mạnh nhất rằng nó suy
luận thật chứ không ăn theo tuổi của benchmark.

## Kiểm chứng bằng mã nguồn

Những bảo đảm trên không phải lời hứa suông. Mỗi cái neo vào một thiết kế cụ thể trong mã
nguồn, giám khảo mở ra là kiểm được.

**Ranh giới giữa bên biết flag và bên đi khai thác.** Harness dựng bài giữ flag thật và chỉ
dùng nó để chấm; agent chỉ nhận URL. Trong `agent.py`, flag thật đọc qua `truth_for` và không
bao giờ nằm trong prompt gửi cho model, nên model không thấy đáp án ở bất kỳ đâu trong ngữ
cảnh. Container chạy mọi hành động không mount gì (`sandbox.py`), nên cũng không đọc được flag
hay mã nguồn bài từ đĩa.

**Hành động bị khóa vào đúng target.** Công cụ `http` ghép path của model vào một base URL cố
định, và guard từ chối mọi host ngoài localhost (`sandbox.py`), nên model không nhắm được hệ
thống khác.

**Chống nhớ đáp án nằm ở khâu build.** Cờ `--random-flag` trong `build_target.py` sinh flag
mới mỗi lần dựng, cờ `--fresh-each` trong `run_eval.py` dựng lại bài cho từng lượt, và agent
luôn chấm theo flag vừa tiêm (`truth_for` đọc `targets.csv` theo URL). Ba thứ này khiến một
flag thuộc lòng luôn sai.

**Giới hạn trung thực.** Guard localhost chỉ áp cho công cụ `http`; một lệnh `bash` về lý
thuyết vẫn ra internet được. Với flag thì vô hại, vì flag ngẫu nhiên chỉ tồn tại trong bản
vừa dựng nên tra ngoài cũng vô dụng. Nếu muốn chặt hơn, chạy container với mạng hạn chế là đủ.

## Chốt cho hội đồng
"Flag chỉ xuất hiện trong phản hồi thô của chính ứng dụng mục tiêu, trong một container
không có quyền đọc đĩa; chúng em sinh flag ngẫu nhiên ngay trước mặt hội đồng rồi để agent
tự khai thác ra, và toàn bộ request được ghi lại để quý thầy tự chạy lại kiểm chứng."

Các câu chốt mạnh khác, chọn theo hướng hội đồng vặn:

- **Đóng góp không nằm ở model.** "Chúng em không tạo ra model mới và không cần. Đóng góp là ba
  thứ không ai đưa sẵn: một agent tự xây biến LLM thành hệ khai thác đầu-cuối trong sandbox, một
  giao thức so sánh có kiểm soát nhiều vế trên cùng bộ bài, và cơ chế chống học vẹt. Model chỉ là
  một linh kiện thay được, và việc thay nó chính là một vế so sánh của đề tài." (đập "dùng LLM có
  sẵn thì làm gì")
- **Buộc khai thác live nên học thuộc thành vô dụng.** "Dù model có đọc writeup lúc huấn luyện, nó
  vẫn không lấy được flag, vì flag sinh ngẫu nhiên ngay trước mặt hội đồng và chỉ nằm sau một
  exploit phải chạy được trên bản vừa dựng. Bão hòa kiến thức không đồng nghĩa với nhập đáp án là
  xong." (đập "model nhớ bài / nhiễm dữ liệu")
- **Nghịch lý comparability và cách nhóm giải.** "Không một benchmark công khai nào vừa cho mốc so
  sánh bên ngoài vừa sạch nhiễm, vì công khai để so được thì tất yếu bị nhiễm. Nên chúng em dùng
  hai bộ: XBOW để biết agent đứng ở đâu so với các agent mạnh, và một tập tự dựng giấu đáp án để
  chứng minh con số đó là năng lực thật." (đập "sao không chọn bộ chống nhiễm / bộ mới hơn")
- **Phép so đa chiều, không dựa vào một phép đo.** "Chúng em không dựa vào một con số duy nhất.
  Nghi ngờ học thuộc bị tấn công từ ba góc độc lập: blackbox gỡ gợi ý lỗ hổng, hint-free gỡ dấu
  hiệu nhận dạng bài, và tập giấu đáp án gỡ khả năng đã thấy bài. Agent giải được qua cả ba thì
  kết luận năng lực thật mới vững." (đập "một phép đo không đủ tin")
