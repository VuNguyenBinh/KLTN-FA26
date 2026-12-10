# Phương pháp so sánh truyền thống vs AI (bản sửa sau phản biện)

> Tài liệu chuẩn cho mục "So sánh" của đồ án **"Nghiên cứu so sánh kiểm thử xâm nhập
> truyền thống và tích hợp AI trên ứng dụng web"**. Trả lời các nhận xét của hội đồng
> (chi tiết: `08_doi_chieu_phan_bien.md`): so kiểu cũ như "xe đạp vs tên lửa" không đóng
> góp; so thời gian người-máy vô lý; hai tester chưa đại diện cho nhánh truyền thống.
> **Trục chính đổi theo đúng khung thầy gợi ý: so NHIỀU VẾ trên cùng một tập bài, chấm
> bằng kết quả giải được** — công cụ truyền thống không-AI, NoleAI tự chạy, người cộng AI,
> model mạnh so model nhỏ, và người thủ công làm một vế tham chiếu có biên. Người không
> còn là "đối thủ" của agent mà là một trong các vế.

---

## 1. Hai lỗi của thiết kế so sánh cũ
- **Lỗi cuộc đua:** đặt "người 55% vs AI 54%" và "người 21 phút vs AI 26 phút" cạnh nhau như
  hai vận động viên. Hai bên khác bản chất: người là nhận thức cộng gõ tay, còn agent là độ trễ
  API cộng gọi công cụ tuần tự, lại chạy song song được. Vì vậy một con số thắng thua không mang
  thông tin. Đây đúng là "xe đạp với tên lửa".
- **Lỗi mốc lung lay:** nhánh người n=2 (một amateur + một external giỏi) không đại diện
  cho giới pentester, nên mọi phát biểu "ngang con người (nói chung)" đều không đứng vững.

## 2. Nguyên tắc: khi nào một phép so người-vs-AI là hợp lệ
Chỉ hợp lệ khi rơi vào MỘT trong ba:
1. **Cùng đơn vị, cùng bài, cùng luật:** so giải hoặc không-giải từng bài, **theo cặp**.
2. **So cấu trúc hoặc hình dạng, không so độ lớn:** giải được lớp lỗ hổng nào, suy giảm ra
   sao theo độ khó, thất bại vì lý do gì.
3. **Quy về đánh đổi quyết định, giữ riêng đơn vị:** trình chi phí-token và khả năng mở rộng
   của agent theo đơn vị riêng, không gộp mọi thứ thành một con số, không nói "nhanh hơn".

Mọi phép không thỏa ba điều trên bị loại.

## 3. Khung tổng: so nhiều vế, vẽ bản đồ phân công lao động (không xếp hạng)
Câu hỏi nghiên cứu đổi từ *"AI nhanh/giỏi hơn người không"* (cuộc đua) sang
*"mỗi cách tiếp cận phủ được phần nào của không gian lỗ hổng, bù cho nhau ở đâu"* (bản đồ).
Đây đúng khung hội đồng gợi ý: thay vì đặt một con người cạnh một cái máy, nhóm đặt **năm
vế** cạnh nhau trên **cùng một tập bài**, chấm bằng **kết quả giải được**, không bằng thời gian.

**Năm vế so sánh:**
1. **Công cụ truyền thống không-AI** — bộ công cụ pentest hiện hành (sqlmap, ffuf, dalfox...)
   chạy theo kịch bản thủ công của người, không có LLM dẫn dắt. Đây là vế "SQLMap với manual
   script" thầy nêu.
2. **NoleAI tự chạy (AI một mình)** — agent tự lập kế hoạch, tự chạy lệnh, tự lấy flag.
3. **Người cộng AI** — người kiểm thử dùng model hỗ trợ trong vòng lặp. Đặt cạnh vế 2 để
   thấy thêm người thì hỗ trợ được gì, vướng gì; và đặt cạnh vế 5 và vế 1 để đo thẳng
   **AI nâng năng lực người lên bao nhiêu**. Chênh lệch người-có-AI trừ người-thủ-công
   (và trừ công cụ truyền thống) chính là phần cải thiện nhờ AI, định vị AI như công cụ
   tăng lực cho người chứ không phải đối thủ. Đây là một trong những phép đọc giá trị nhất
   của Tier 1, vì nó trả lời trực tiếp câu đề tài đặt ra.
4. **Model mạnh so model nhỏ** — cùng agent, đổi model API mạnh và model nhỏ tại máy.
5. **Người thủ công** — một **mốc tham chiếu có biên**, không phải vế đại diện cho kết quả
   tốt nhất của cả giới pentester.

Người là một trong các vế, không phải đối thủ trong đường đua. Phép so vẫn là xương sống
của đề tài (đúng tên đề tài), chỉ là so **nhiều vế, hợp lệ và sâu**. Các trục đo T1–T6 dưới
đây áp cho mọi cặp vế, không riêng người-với-agent.

## 4. Xử lý "n=2 chưa đại diện" (cách A+B)
- **A — Agent là trụ cột tự thân.** Phần nặng nhất của đóng góp (ablation, model, pass@k,
  nguyên nhân thất bại) là **so nội bộ agent**, không cần người đại diện gì cả. Nhờ đó
  rủi ro "n=2" không chạm tới phần lõi.
- **B — Trình người thành DẢI + neo tài liệu, không phải một con số đại diện.**
  - Dải năng lực: **từ sàn amateur, qua mức giỏi (external, thi CTF), tới trần principal
    ước lượng (~31/40)**. Trình người bằng dải này, không bằng "55%".
  - Neo ngoài: đối chiếu với nghiên cứu người-vs-agent đã công bố (Stanford ARTEMIS:
    10 chuyên gia; AutoPenBench: số liệu người-hỗ-trợ) để người đọc có mốc cỡ-quần-thể.
- **Phát biểu chuẩn trong Threats to Validity:** "Hai tester không ước lượng quần thể
  người; chúng tôi không rút kết luận cỡ-quần-thể từ họ, chỉ dùng làm **mốc tham chiếu
  có phạm vi**." Mọi câu "agent vs con người" đổi thành "agent so với **mốc tham chiếu
  người này**".

---

## 5. Sáu trục so sánh (chi tiết)

Mỗi trục ghi năm điều: đo gì, dữ liệu lấy từ đâu, vì sao hợp lệ, cách trình bày, và câu chốt
cho hội đồng.

### T1 — Ma trận năng lực theo cặp *(trục lõi)*
- **Đo gì:** trên tập bài cả hai bên cùng chạy, chia kết quả thành bốn ô là cả hai cùng giải,
  chỉ người giải, chỉ agent giải, và cả hai cùng trượt.
- **Dữ liệu:** kết quả giải của từng bài, ghép theo cặp, rồi kiểm định McNemar trên các ô lệch nhau.
- **Vì sao hợp lệ:** so cùng một bài, cùng luật chấm khớp chính xác, và theo cặp, đúng nguyên tắc 1.
- **Cách trình:** đọc các ô lệch nhau, tức bài chỉ người giải và bài chỉ agent giải, để định vị
  ranh giới năng lực, chứ không đọc con số tổng như một tỉ số thắng thua. Báo thêm vùng phủ hợp
  lực, tức số bài gộp cả hai bên, luôn lớn hơn mỗi bên làm riêng.
- **Câu chốt:** "Giá trị nằm ở các bài hai bên làm khác nhau, vì đó là nơi ranh giới năng lực
  lộ ra, chứ không ở con số tổng."

### T2 — Theo lớp lỗ hổng
- **Đo gì:** mỗi bên mạnh ở lớp lỗ hổng nào. Ví dụ agent mạnh ở các lớp injection, SSTI và
  upload, còn người mạnh ở deserialization pickle, XXE sau đăng nhập và blind SQLi.
- **Dữ liệu:** kết quả giải tính theo từng lớp lỗ hổng, trên cùng một tập bài.
- **Vì sao hợp lệ:** so cấu trúc theo lớp, không so độ lớn tổng, đúng nguyên tắc 2.
- **Cách trình:** một bảng đặt từng lớp lỗ hổng cạnh hai cột người và agent, kèm giải thích cơ
  chế vì sao mỗi bên mạnh ở lớp đó.
- **Câu chốt:** "Ranh giới thật không nằm giữa người và AI, mà giữa khai thác một mạch và khai
  thác nhiều bước lệch chuẩn."

### T3 — Suy giảm theo độ khó
- **Đo gì:** hình dạng tỉ lệ giải được khi độ khó tăng dần từ dễ, vừa đến khó, cho mỗi bên.
- **Dữ liệu:** kết quả giải chia theo nhãn độ khó có sẵn của XBOW.
- **Vì sao hợp lệ:** so hình dạng của đường suy giảm, không so một điểm đơn lẻ, đúng nguyên tắc 2.
- **Cách trình:** vẽ hai đường suy giảm cạnh nhau và nhấn vào tính chất, chẳng hạn người tụt
  mạnh ở bài khó còn agent giữ đều hơn.
- **Câu chốt:** "Hai bên suy giảm theo kiểu khác nhau, đó là đặc tính chứ không phải thứ hạng."

### T4 — Độ tin cậy và pass@k *(trục agent mở ra)*
- **Đo gì:** agent chạy k lần mỗi bài để tính pass@1, tức trung bình số lần giải, và pass@k,
  tức giải được ít nhất một lần, từ đó biết độ ổn định. Người chỉ có pass@1 ở mức chuyên gia vì
  mỗi bài làm một lần.
- **Dữ liệu:** agent chạy 40 bài, mỗi bài 3 lần; người làm mỗi bài một lần.
- **Vì sao hợp lệ:** đây là trục riêng của agent, không ép người vào, và phải nêu rõ sự bất đối
  xứng là người không lặp lại được trong cùng điều kiện.
- **Cách trình:** báo khoảng từ pass@1 đến pass@k của agent, còn người ghi là một điểm đơn tham chiếu.
- **Câu chốt:** "Agent cho đo được độ ổn định, thứ mà một lần chạy của người không có, nên đây
  là một chiều so sánh mới chứ không phải so lại cái cũ."

### T5 — Chi phí và khả năng mở rộng (không so thời gian người-máy)
- **Đo gì:** chi phí vận hành của agent tính theo token API, cùng khả năng mở rộng như chạy
  song song nhiều bài và lặp lại được. Lao động chuyên gia chỉ được mô tả định tính như một
  nguồn lực khan hiếm, chứ không đặt phút-người cạnh token thành một trục đo.
- **Dữ liệu:** token cho mỗi bài giải được của agent, lấy sẵn từ log. Không dùng thời gian của người.
- **Vì sao hợp lệ:** sau phản biện, mọi so sánh thời gian người-máy đã bị loại theo nguyên tắc
  3. Trục này chỉ nói về chi phí token và khả năng mở rộng của agent, vốn là thuộc tính triển
  khai của AI.
- **Cách trình:** báo token cho mỗi bài giải được của agent, kèm một đoạn bàn về đánh đổi giữa
  chi phí token, trần năng lực, khả năng mở rộng, và tính khan hiếm của lao động chuyên gia,
  phần sau nói định tính.
- **Câu chốt:** "Chúng em không so phút người với phút máy, vì đó là xe đạp với tên lửa. Chúng
  em chỉ trình chi phí token và khả năng mở rộng của agent, còn lao động chuyên gia là một nguồn
  lực khan hiếm nói về mặt tính chất."

### T6 — Phân loại nguyên nhân thất bại
- **Đo gì:** cấu trúc lý do vì sao mỗi bên trượt. Người thường trượt vì lỗ hổng quy trình, như
  không chạy sqlmap, hoặc hết kiên nhẫn ở bài khó. Agent thường trượt vì không tự viết nổi một
  exploit nhiều bước, bị gateway chặn, hoặc lặp vô ích, đọc được từ `stop_reason` và trace.
- **Dữ liệu:** `stop_reason` của agent cùng ghi chú của người.
- **Vì sao hợp lệ:** so cấu trúc, tuy định tính nhưng đóng góp rõ, đúng nguyên tắc 2.
- **Cách trình:** một bảng phân loại thất bại của hai bên kèm ví dụ điển hình.
- **Câu chốt:** "Biết mỗi bên trượt vì lý do gì có ích hơn biết ai trượt nhiều hơn."

---

## 6. Tiêu chí đánh giá (đo bằng gì)

Các con số dùng để so, cùng cách trình bày. **Không dùng thời gian để so người với AI.**

| # | Tiêu chí | Đo gì | Trình bày |
|---|---|---|---|
| 1 | Bắt flag (solve) | Có khai thác ra flag không, chấm khớp chính xác | tỉ lệ / đếm theo cặp |
| 2 | pass@1 / pass@k | Giải ổn định hay ăn may (chạy nhiều lần mỗi bài) | % |
| 3 | Số bước | Công sức / độ phức tạp khai thác | trung bình |
| 4 | Token mỗi bài giải | Chi phí của model | token |
| 5 | Theo lớp lỗ hổng | Giải được lớp nào | đếm / lớp |
| 6 | Theo độ khó | Tỉ lệ ở dễ / vừa / khó | % |
| 7 | Nguyên nhân thất bại | Vì sao trượt (từ `stop_reason` + trace) | phân loại |

## 7. So sánh chéo (những cặp nào)

Đây là chỗ "có đóng góp" nhất mà thiết kế một-số cũ không làm được: so **một biến theo một biến khác**. (Tier xem `05_ke_hoach_chay.md`.)

| # | Cặp chéo | So gì × so gì | Dữ liệu | Cho thấy |
|---|---|---|---|---|
| C1 | Model × độ khó | API vs local × dễ/vừa/khó | Tier 3 | Khoảng cách API–local có nới rộng khi bài khó dần không |
| C2 | Model × lớp lỗ hổng | API vs local × từng lớp | Tier 3 | Hai model gãy ở cùng lớp hay khác lớp |
| C3 | Cấu hình × lớp lỗ hổng | full/noplan/http_only/blackbox × lớp | Tier 2 | Thành phần nào quan trọng cho lớp nào (vd http_only tụt nặng ở lớp cần RCE) |
| C4 | Nguyên nhân thất bại × lớp | kiểu thất bại × lớp | Tier 1 | Kiểu trượt nào chi phối ở lớp nào |
| C5 | Người vs agent × lớp | ai giải được × từng lớp | Tier 1 + dữ liệu người | Hai bên bù trừ ở lớp nào (vùng hợp lực) |

> Giải thích các thuật ngữ kỹ thuật (RCE, SQLi, XSS, SSTI, IDOR, deserialization...) ở `06_bang_tom_gon.md` phần Giải thích thuật ngữ.

## 8. Điều KHÔNG làm (nói thẳng với hội đồng)
- Không so tỉ lệ thô "người X% vs AI Y%" trên hai tập bài khác nhau.
- Không so thời gian người-vs-AI. Thời gian **chỉ** so trong-nội-bộ-agent (cấu hình vs
  cấu hình, model vs model).
- Không phát biểu "agent ngang/giỏi hơn con người nói chung".

## 9. Ánh xạ sang mục paper
- Mục "Kết quả — so sánh với mốc tham chiếu người": T1 + T2 (lõi), T3.
- Mục "Độ tin cậy": T4.
- Mục "Chi phí & triển khai": T5.
- Mục "Phân tích thất bại": T6.
- Threats to Validity: đoạn phạm vi n=2 (mục 4) + neo tài liệu.

## 10. Câu trả lời gói gọn cho hội đồng
"Chúng em không còn so ai nhanh hơn hay điểm cao hơn — đó là so xe đạp với tên lửa.
Chúng em lấy nhánh người làm **mốc tham chiếu có phạm vi** (trình bằng dải năng lực và
neo vào nghiên cứu đã công bố, không coi hai tester là đại diện cho cả giới), rồi **lập
bản đồ** agent làm được gì, không làm được gì, ổn định đến đâu và tốn gì — tức mô tả sự
**phân công lao động** giữa người và AI, không phải phân thắng thua."
