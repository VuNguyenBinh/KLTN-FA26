# Phương pháp so sánh truyền thống vs AI (bản sửa sau phản biện)

> Tài liệu chuẩn cho mục "So sánh" của đồ án **"Nghiên cứu so sánh kiểm thử xâm nhập
> truyền thống và tích hợp AI trên ứng dụng web"**. Trả lời hai nhận xét của hội đồng:
> (1) so sánh kiểu cũ như "xe đạp vs xe đạp gắn tên lửa" — không đóng góp; (2) hai
> tester chưa đại diện cho nhánh truyền thống. Đối tượng so: **NoleAI (agent tự động
> nhóm tự xây) vs nhánh người**.

---

## 1. Hai lỗi của thiết kế so sánh cũ
- **Lỗi cuộc đua:** đặt "người 55% vs AI 54%" và "người 21 phút vs AI 26 phút" cạnh
  nhau như hai vận động viên. Hai bên khác bản chất (người = nhận thức + gõ tay; agent
  = độ trễ API + gọi công cụ tuần tự; lại chạy song song được), nên một con số thắng-thua
  không mang thông tin. Đây đúng là "xe đạp vs tên lửa".
- **Lỗi mốc lung lay:** nhánh người n=2 (một amateur + một external giỏi) không đại diện
  cho giới pentester, nên mọi phát biểu "ngang con người (nói chung)" đều không đứng vững.

## 2. Nguyên tắc: khi nào một phép so người-vs-AI là hợp lệ
Chỉ hợp lệ khi rơi vào MỘT trong ba:
1. **Cùng đơn vị, cùng bài, cùng luật** → giải/không-giải từng bài, so **theo cặp**.
2. **So cấu trúc/hình dạng, không so độ lớn** → lớp lỗ hổng nào, suy giảm ra sao theo
   độ khó, thất bại vì lý do gì.
3. **Quy về đánh đổi quyết định, giữ RIÊNG đơn vị** → chi phí-mỗi-bài-giải (phút-chuyên-gia
   vs token), không gộp thành một con số, không nói "nhanh hơn".

Mọi phép không thỏa ba điều trên bị loại.

## 3. Khung tổng: bản đồ phân công lao động (không xếp hạng)
Câu hỏi nghiên cứu đổi từ *"AI nhanh/giỏi hơn người không"* (cuộc đua) sang
*"ranh giới phân công lao động giữa người và agent nằm ở đâu, vì sao nằm ở đó"* (bản đồ).
**Người đóng vai mốc tham chiếu** cho "một tester thạo nghề tìm ra được gì"; agent được
**lập hồ sơ lệch khỏi mốc đó**. Người không phải đối thủ trong đường đua mà là hệ quy chiếu.
Phép so sánh vẫn là xương sống của đề tài (đúng tên đề tài), chỉ là so **hợp lệ và sâu**.

## 4. Xử lý "n=2 chưa đại diện" (cách A+B)
- **A — Agent là trụ cột tự thân.** Phần nặng nhất của đóng góp (ablation, model, pass@k,
  nguyên nhân thất bại) là **so nội bộ agent**, không cần người đại diện gì cả. Nhờ đó
  rủi ro "n=2" không chạm tới phần lõi.
- **B — Trình người thành DẢI + neo tài liệu, không phải một con số đại diện.**
  - Dải năng lực: **sàn amateur → mức giỏi (external, thi CTF) → trần principal ước
    lượng (~31/40)**. Trình người bằng dải này, không bằng "55%".
  - Neo ngoài: đối chiếu với nghiên cứu người-vs-agent đã công bố (Stanford ARTEMIS:
    10 chuyên gia; AutoPenBench: số liệu người-hỗ-trợ) để người đọc có mốc cỡ-quần-thể.
- **Phát biểu chuẩn trong Threats to Validity:** "Hai tester không ước lượng quần thể
  người; chúng tôi không rút kết luận cỡ-quần-thể từ họ, chỉ dùng làm **mốc tham chiếu
  có phạm vi**." Mọi câu "agent vs con người" đổi thành "agent so với **mốc tham chiếu
  người này**".

---

## 5. Sáu trục so sánh (chi tiết)

Mỗi trục ghi: **đo gì · dữ liệu · vì sao hợp lệ · cách trình · câu chốt hội đồng.**

### T1 — Ma trận năng lực theo cặp *(trục lõi)*
- **Đo:** trên tập bài cả hai cùng chạy, phân 4 ô: giải-cả-hai / chỉ-người / chỉ-agent /
  cả-hai-trượt.
- **Dữ liệu:** solved theo từng bài, ghép cặp; kiểm định McNemar trên ô lệch.
- **Hợp lệ:** cùng bài, cùng luật exact-match, theo cặp (nguyên tắc 1).
- **Cách trình:** đọc **ô lệch nhau** (chỉ-người / chỉ-agent) để định vị ranh giới, KHÔNG
  đọc tổng như tỉ số thắng-thua. Báo **vùng phủ hợp lực** (union) lớn hơn mỗi bên.
- **Câu chốt:** "Giá trị nằm ở các bài hai bên làm khác nhau — đó là nơi ranh giới năng
  lực lộ ra — chứ không ở con số tổng."

### T2 — Theo lớp lỗ hổng
- **Đo:** mỗi bên "sở hữu" lớp nào (vd agent: injection/SSTI/upload; người: deserialization
  pickle/XXE sau đăng nhập/blind SQLi).
- **Dữ liệu:** solved theo lớp, trên cùng tập bài.
- **Hợp lệ:** so cấu trúc theo lớp, không so độ lớn tổng (nguyên tắc 2).
- **Cách trình:** bảng lớp × {người, agent}, kèm giải thích cơ chế vì sao mỗi bên mạnh lớp đó.
- **Câu chốt:** "Ranh giới thật không giữa người và AI, mà giữa khai thác một-mạch và
  khai thác nhiều-bước-lệch-chuẩn."

### T3 — Suy giảm theo độ khó
- **Đo:** hình dạng solve-rate khi độ khó tăng (easy→medium→hard) cho mỗi bên.
- **Dữ liệu:** solved × difficulty (nhãn XBOW sẵn có).
- **Hợp lệ:** so **hình dạng đường**, không so điểm đơn (nguyên tắc 2).
- **Cách trình:** hai đường suy giảm; nhấn tính-chất (người tụt mạnh ở hard, agent giữ đều hơn).
- **Câu chốt:** "Hai bên suy giảm theo kiểu khác nhau — đó là đặc tính, không phải thứ hạng."

### T4 — Độ tin cậy / pass@k *(trục agent mở ra)*
- **Đo:** agent chạy k lần mỗi bài → pass@1 (trung bình) và pass@k (giải ≥1 lần) → độ ổn định.
  Người là pass@1 ở mức chuyên gia (mỗi bài một lần).
- **Dữ liệu:** 40 bài × 3 lần của agent; người 1 lần/bài.
- **Hợp lệ:** đây là **trục riêng của agent**, không ép người vào; nêu rõ sự bất đối xứng
  (người không lặp lại được trong cùng điều kiện).
- **Cách trình:** báo khoảng pass@1→pass@k của agent; người ghi là điểm đơn tham chiếu.
- **Câu chốt:** "Agent cho đo được độ ổn định — thứ một lần-chạy của người không có — nên
  đây là chiều so sánh mới chứ không phải so lại cái cũ."

### T5 — Chi phí-mỗi-bài-giải + khả năng mở rộng
- **Đo:** để có một bài giải, người tốn **phút-chuyên-gia** (khan hiếm, không mở rộng);
  agent tốn **token API** (rẻ, chạy song song 40×3).
- **Dữ liệu:** token/bài-giải của agent; thời-gian-người từ ghi chú giám sát (đã có).
- **Hợp lệ:** **giữ riêng hai đơn vị**, trình như đánh đổi triển khai, KHÔNG quy đổi thành
  một số, KHÔNG nói "nhanh hơn" (nguyên tắc 3).
- **Cách trình:** bảng hai cột đơn vị khác nhau + một đoạn bàn đánh đổi (chi phí vs trần
  năng lực vs khả năng mở rộng).
- **Câu chốt:** "Chúng tôi không so phút với phút — đó là xe đạp với tên lửa — mà trình
  chi phí mỗi bên theo đơn vị của chính nó, để người đọc tự cân đánh đổi."

### T6 — Phân loại nguyên nhân thất bại
- **Đo:** cấu trúc vì sao mỗi bên trượt. Người: lỗ hổng quy trình (không chạy sqlmap),
  hết kiên nhẫn ở hard. Agent: không tự viết nổi exploit nhiều-bước, bị gateway chặn,
  lặp vô ích (từ `stop_reason` + đọc trace).
- **Dữ liệu:** `stop_reason` của agent + ghi chú người.
- **Hợp lệ:** so cấu trúc, định tính nhưng đóng góp rõ (nguyên tắc 2).
- **Cách trình:** bảng phân loại thất bại hai bên + ví dụ điển hình.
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
