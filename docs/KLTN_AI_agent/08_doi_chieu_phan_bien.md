# Đối chiếu phản biện (buổi báo cáo) và hướng xử lý

> Nguồn: biên bản buổi báo cáo (note 1), phản biện của Thầy Đỉnh và Thầy Hải. Tài liệu này ghi lại từng ý phản biện đúng như thầy nói, bản chất vấn đề nằm ở đâu, nhóm xử lý thế nào, và một câu trả lời mẫu để tập bảo vệ. Mọi quyết định ở đây là chốt; phần viết vào paper gộp một lượt sau khi chạy xong số liệu. Điểm quan trọng nhất của buổi đó: thầy không bác đề tài, thầy chỉ ra thang đo chưa ổn và tự gợi ý một khung so sánh mà thầy sẽ chấp nhận. Nhóm bám đúng khung đó.

---

## 1. Sáu điểm phản biện (ghi lại đúng ý)

1. **Dùng LLM có sẵn thì đóng góp là gì.** Thầy Hải hỏi thẳng: "Mình đâu có train đâu đúng không? Cái này là sử dụng model mấy cái LLM có sẵn mà. Như vậy thì mình làm cái gì?" Thầy Đỉnh nối tiếp: không có bộ train riêng thì sao nói AI làm được bài khó hơn.

2. **Kết quả không tương xứng vì bài giải đã có sẵn.** "Nó dựa trên các bài giải này đã có, nó mới có được." Nghi ngờ model đã thấy lời giải lúc huấn luyện rồi phát lại, chứ không phải khai thác thật.

3. **So thời gian người với máy là vô lý.** Thầy nhấn mạnh hai lần: con người có thể gõ sai, suy luận chậm; đem thời gian người đặt cạnh thời gian máy là "xe đạp với tên lửa", thang đo không hợp lý.

4. **Lấy người nào để đại diện.** "Em lấy một cái người như thế nào để đi đánh giá với cái máy đó? Làm sao biết một người từng kinh nghiệm đánh giá như thế nào?" Hai người chưa biết trình độ thì không nói được bên nào hơn.

5. **n=2 không đại diện cho một tập lớn.** "Test trên 100 người hay 1000 người mới đại diện được, chứ hai người thì không thể đại diện cho một tập lớn." Làm như hiện tại dễ bị xem là "mang tính diễn", kết quả khó được công nhận. Thầy nêu một ngoại lệ được chấp nhận: lấy một tài khoản AI đi thi pentest công khai toàn cầu rồi lấy thứ hạng, vì cái đó xác minh được.

6. **Thang đo phải xác minh được, chống "diễn".** "Cái quan trọng của em là cái thang đo. Thang đo là ai đã biết trước, lỡ người ta diễn thì sao?" Muốn công nhận thì phải như đi thi có đăng ký từ đầu, có bên thứ ba xác minh.

Kết buổi: "Bài toán thì cũng ok... thôi em làm tiếp đi, demo cho thầy coi thử coi." Tức hướng còn sống, cần sửa thang đo và cách trình bày.

---

## 2. Khung so sánh thầy gợi ý và nhóm áp dụng

Thầy tự đưa ra khung thay thế, gần như là một đề cương: "so sánh bằng ba hoặc bốn cái vế... model AI này với AI này, và với một người dùng model này, người dùng model kia... hai cái model không có người và có người chạy thì nó hỗ trợ giải quyết gì tốt hơn... em so sánh đơn giản là dùng công cụ pentest hiện nay như SQLMap... chạy SQLMap với một manual script đàng hoàng, rồi với một công cụ AI nó chạy, so về hai kết quả."

Nhóm chuyển trục chính của đề tài sang đúng khung nhiều vế này, so trên cùng một tập bài và chấm bằng kết quả giải được, không bằng thời gian. Năm vế:

1. **Công cụ truyền thống không-AI**: bộ công cụ pentest hiện hành (ví dụ sqlmap, ffuf, dalfox) chạy theo kịch bản thủ công của người, không có mô hình ngôn ngữ dẫn dắt. Đây đúng là vế "SQLMap với manual script" thầy nêu.
2. **Công cụ AI tự chạy (NoleAI một mình)**: agent tự lập kế hoạch, tự chạy lệnh, tự đọc kết quả tới khi lấy flag, không người can thiệp.
3. **Người cộng AI**: người kiểm thử dùng model hỗ trợ trong vòng lặp. Đặt cạnh vế 2 để trả lời câu thầy hỏi "có người chạy thì hỗ trợ được gì, vướng gì".
4. **Model mạnh so với model nhỏ**: cùng một agent, đổi model API mạnh và model nhỏ chạy tại máy, để thấy tác động của năng lực model.
5. **Người thủ công**: một vế tham chiếu có biên, không phải vế đại diện cho kết quả tốt nhất của cả giới.

Điểm nhấn của đề tài không còn là "ai thắng" mà là bản đồ phân công: mỗi vế phủ được lớp lỗ hổng nào, bù cho nhau ở đâu, và việc thêm AI hay thêm người làm độ phủ rộng ra bao nhiêu. Khung này trùng khớp các tier đã thiết kế (ablation, đổi model, nhánh người), nên về dữ liệu nhóm gần như đã có đường chạy; việc còn lại là trình bày đúng theo cách thầy nhận ra.

---

## 3. Đối chiếu từng điểm phản biện với cách xử lý

| Ý phản biện | Bản chất vấn đề | Nhóm xử lý thế nào | Trạng thái |
|---|---|---|---|
| (3) So thời gian người-máy | Thang đo sai bản chất | Bỏ hẳn so thời gian người với AI trong toàn bộ phép so. Thời gian nếu còn dùng thì chỉ trong nội bộ agent (cấu hình với cấu hình, cùng máy, cùng bản chất). Chấm chính bằng số bài giải được, theo lớp, theo độ khó. | Code và kế hoạch đã bỏ. Còn phải gỡ nốt trong paper và slide ở lượt viết paper. |
| (2) Học vẹt | Nghi ngờ nhiễm dữ liệu | Mỗi lần dựng bài sinh flag ngẫu nhiên SHA-256, nên không thể phát lại flag thuộc lòng; chạy thêm bản đã gỡ dấu hiệu nhận dạng để đo học thuộc riêng. Dao động hai chiều giữa các lần chạy là bằng chứng suy luận tại chỗ, không phải trí nhớ. | Có cơ chế và số liệu. Nâng thành một câu hỏi nghiên cứu riêng. |
| (1) Dùng LLM có sẵn thì làm gì | Hiểu nhầm đóng góp nằm ở model | Đóng góp là agent tự xây điều phối LLM thành vòng khai thác tự động trong sandbox, cộng giao thức so sánh nhiều vế có kiểm soát, cộng cơ chế chống học vẹt. Mã nguồn agent tự viết, không dùng framework agent có sẵn, đã ghi danh tác giả ở mỗi file. | Cần một câu phát biểu đóng góp sắc, đặt ngay đầu slide. |
| (4)(5) Người đại diện và n=2 | Mẫu nhỏ không suy ra quần thể | Không khẳng định AI ngang con người nói chung. Người là mốc tham chiếu có biên, trình bằng dải năng lực và neo vào nghiên cứu nhiều chuyên gia đã công bố. Trục chính chuyển sang khung nhiều vế, nên kết luận lõi không phụ thuộc vào việc hai người có đại diện hay không. | Doc 02 và 06 đổi trục chính; phần n=2 giữ nguyên lập luận đã có. |
| (6) Thang đo xác minh, chống diễn | Kết quả tự chạy khó công nhận | Chấm bằng khớp chính xác flag, khách quan; flag ngẫu nhiên mỗi lần dựng nên không dàn trước được. Thêm việc định vị NoleAI trên đủ bộ benchmark công khai cạnh các agent đã công bố, đúng ý thầy về "đi thi xếp hạng" để có mốc bên thứ ba. | Tier-5 chuyển từ tùy chọn sang bắt buộc (doc 05). |

---

## 4. Ba câu chốt để bảo vệ

**Đóng góp khi không tự train model.** Đề tài không tạo ra model mới, và không cần. Đóng góp là ba thứ người khác không đưa sẵn: một là agent tự xây biến một LLM có sẵn thành hệ tự khai thác đầu-cuối trong môi trường cô lập; hai là một giao thức so sánh có kiểm soát nhiều vế trên cùng một tập bài, chấm khách quan; ba là cơ chế chống học vẹt để con số được công nhận. Model chỉ là một linh kiện thay được, và việc thay nó chính là một vế so sánh trong đề tài.

**Thang đo không diễn được.** Flag được sinh ngẫu nhiên mỗi lần dựng bài, nên không ai, kể cả nhóm, biết trước đáp án để dàn xếp; chấm bằng khớp chính xác, có hoặc không, không có điểm cảm tính. Thêm nữa, kết quả được đặt cạnh số liệu công khai của các agent khác trên đúng bộ benchmark, tức có một mốc bên ngoài để đối chiếu.

**Xác minh bằng định vị công khai.** Thầy nói thẳng rằng cách được chấp nhận là đi thi có đăng ký, có xếp hạng. Nhóm chạy NoleAI trên đủ bộ benchmark công khai và đặt kết quả cạnh các agent đã công bố, để có một vị trí so sánh được kiểm chứng từ bên ngoài, thay vì chỉ một con số nội bộ.

---

## 5. Việc kéo theo trong tài liệu

- `02_phuong_phap_so_sanh.md`: đổi trục chính từ người-với-agent sang khung nhiều vế ở mục 2, thêm phần định nghĩa các vế, bỏ trục chi phí dựa trên thời gian người.
- `05_ke_hoach_chay.md`: Tier-5 (đủ bộ benchmark công khai, định vị cạnh agent khác) chuyển từ tùy chọn sang bắt buộc.
- `06_bang_tom_gon.md`: đổi phần "giờ sẽ so những gì" và phép so trực diện cho khớp khung nhiều vế; ghi Tier-5 là phần bắt buộc.
- Paper và slide: để tới lượt viết paper gộp một lần, theo đúng các quyết định trong file này.
