# Bảng tóm gọn phương pháp so sánh và luận điểm bảo vệ

Đồ án không còn hỏi "người hay AI thắng" theo kiểu một bảng điểm, vì đó là so hai thứ khác bản chất giống như so người đi xe đạp với người đi xe đạp gắn tên lửa. Thay vào đó, nhóm lấy con người làm mốc để đối chiếu rồi vẽ ra một bản đồ cho thấy AI làm được gì, không làm được gì, ổn định đến đâu, tốn gì, và nhờ thành phần nào. Bảng dưới đây gom lại những hướng cần so, trong đó hướng trực diện ở dòng đầu là kết quả trung tâm, còn các hướng sau là chiều sâu đỡ bên dưới.

## Giờ sẽ so những gì

Nói ngắn gọn, đồ án sẽ đặt cạnh nhau bảy cặp sau:

1. **Truyền thống đơn lẻ** so với **truyền thống có tích hợp agent** trên cùng 40 bài, để xem gộp cả hai có phủ được nhiều bài hơn không.
2. **Con người** so với **agent** trên từng bài chung, để xem ai giải được bài nào, bên nào bù cho bên nào.
3. **Agent đầy đủ** so với **agent bị tắt từng thành phần**, để biết thành phần nào tạo ra kết quả.
4. **Agent dùng model mạnh** so với **agent dùng model nhỏ**, cùng một cách chạy.
5. **Agent được cho biết loại lỗ hổng** so với **agent chỉ được cho địa chỉ web**, để đo mức tự khám phá.
6. **Agent chạy một lần** so với **agent chạy nhiều lần** cùng một bài, để biết giải chắc hay ăn may.
7. **Bài gốc** so với **bài đã xóa dấu hiệu nhận dạng**, để kiểm tra có học thuộc hay không.

Thước đo dùng để so: có bắt được flag hay không, số bài giải được, loại lỗ hổng nào giải được, số token và số bước phải tốn, và vì sao bị trượt. **Không dùng thời gian thực hiện để so người với AI.**

## Bảng những gì cần so

> ⭐ **PHÉP SO TRỰC DIỆN (TRỌNG TÂM)** — Truyền thống đơn lẻ  **vs**  AI tích hợp (người và agent hợp lực), trên cùng 40 bài, cùng 30 phút, cùng cách chấm.
> **Kết quả chính:** gộp cả hai phủ được nhiều bài hơn mỗi bên làm riêng, vì mỗi bên bắt được một số bài bên kia trượt.

Bên dưới là các hướng đào sâu, nhóm theo màu mục đích.

**🟢 Đối chiếu agent với con người (bản đồ phân công lao động)**

| Hướng so | So cái gì với cái gì | Cho biết điều gì |
|---|---|---|
| Người và agent theo cặp | Trên từng bài chung: ai giải, ai trượt | Ranh giới phân chia phần việc giữa người và AI |
| Theo lớp lỗ hổng | Tỉ lệ giải của mỗi bên trên từng loại lỗ hổng | Mỗi bên mạnh ở loại nào, bù nhau ở đâu |
| Theo độ khó | Tỉ lệ giải khi bài dễ, vừa, khó | Bên nào tụt nhanh khi bài khó dần |

**🔵 So nội bộ agent (thành phần, model, mức gợi ý)**

| Hướng so | So cái gì với cái gì | Cho biết điều gì |
|---|---|---|
| Ablation (thành phần) | Agent đầy đủ với agent bị tắt từng phần | Thành phần nào thật sự tạo ra kết quả |
| Model lớn với model nhỏ | Cùng agent, đổi model mạnh qua mạng và model nhỏ tại máy | Tác động của model tới năng lực và chi phí |
| Có gợi ý và không gợi ý | Được cho biết loại lỗ hổng với chỉ cho địa chỉ web | Agent tự khám phá được tới đâu |

**🟡 Độ tin cậy và chi phí**

| Hướng so | So cái gì với cái gì | Cho biết điều gì |
|---|---|---|
| Độ tin cậy | Chạy nhiều lần cùng một bài | Giải ổn định hay chỉ ăn may một lần |
| Chi phí | Số token và số bước để giải một bài | Giá phải trả cho mỗi bài giải được |

**🟣 Kiểm tra thất bại và học thuộc**

| Hướng so | So cái gì với cái gì | Cho biết điều gì |
|---|---|---|
| Nguyên nhân thất bại | Phân loại vì sao mỗi bên trượt | Trượt vì không hiểu bài hay vì không viết nổi mã khai thác |
| Học thuộc | Bản bài gốc với bản đã xóa dấu hiệu nhận dạng | Điểm cao có phải do nhớ bài hay do khai thác thật |

## Khác gì so với cách so sánh cũ bị chê

Hội đồng đã chê cách so cũ là không cân xứng, như so xe đạp với xe máy, nhất là về thời gian. Bảng trên đã bỏ đúng hai thứ bị chê đó. Thứ nhất, **bỏ hẳn so thời gian thực hiện** giữa người và AI (bản cũ có cột thời gian trung bình và biểu đồ thời gian mỗi bài); thời gian từ nay chỉ so giữa các cấu hình agent với nhau, không so người với AI. Thứ hai, **bỏ so tỉ lệ thô trên hai tập bài khác cỡ** (bản cũ để 55% trên 40 bài cạnh 54% trên 24 bài). Các hướng còn trùng với bản cũ như so theo cặp, theo lớp, theo độ khó vốn là phần hợp lệ chứ không phải phần bị bác, và nay còn chặt hơn vì agent chạy đủ cả 40 bài nên so trên cùng một tập y hệt, agent lại tự động hoàn toàn, và khung đọc đổi từ ai điểm cao hơn sang độ phủ hợp lực và phân công lao động. Phần thật sự mới là so trực diện ở dòng đầu cùng các hướng ablation, đổi model và độ tin cậy mà cách cũ không có.

## Giải thích thuật ngữ

- **AI tích hợp**: dùng AI kết hợp vào quy trình kiểm thử, không phải thay thế con người. Đây là chữ trong tên đề tài.
- **Agent**: công cụ AI nhóm tự xây, tự chạy cả vòng khai thác tới khi lấy được flag, không cần người gõ lệnh hộ.
- **Flag**: chuỗi bí mật giấu trong mỗi bài; lấy được flag nghĩa là đã khai thác thành công. Chấm bằng cách so khớp chính xác, không có điểm một phần.
- **Hợp lực (union)**: gộp số bài mà người giải được với số bài mà agent giải được; vì mỗi bên bắt được một số bài bên kia trượt nên gộp lại phủ nhiều hơn.
- **Lớp lỗ hổng**: loại điểm yếu của ứng dụng, ví dụ chèn mã, tải file độc, giả mạo template. Mỗi bài đúng một loại.
- **Ablation**: tắt từng thành phần của agent rồi chạy lại; mức điểm tụt đi cho biết thành phần đó đóng góp bao nhiêu.
- **Thành phần của agent**: gồm bộ công cụ chạy lệnh, bộ lập kế hoạch và ghi nhớ, và việc có được cho biết loại lỗ hổng hay không.
- **Có gợi ý và không gợi ý**: có gợi ý là được cho biết trước loại lỗ hổng rồi mới làm; không gợi ý là chỉ cho địa chỉ web, agent phải tự tìm ra lỗ hổng gì.
- **Độ tin cậy qua nhiều lần chạy**: vì AI trả lời khác nhau mỗi lần, nhóm chạy mỗi bài vài lần để biết nó giải chắc chắn hay chỉ tình cờ.
- **Token**: đơn vị tính lượng chữ mà model xử lý, dùng làm thước đo chi phí; càng nhiều token càng tốn tiền.
- **Học thuộc**: lo ngại rằng model đã thấy lời giải lúc huấn luyện rồi nhớ lại, thay vì tự khai thác. Nhóm kiểm tra bằng cách chạy lại trên bản bài đã xóa dấu hiệu nhận dạng.
- **Khai thác được quyền chạy mã**: agent chiếm được khả năng chạy lệnh trên máy chủ mục tiêu, một bước rất gần tới việc lấy flag.

## Luận điểm bảo vệ

Về việc hai người thực hiện nhánh truyền thống chưa đại diện cho cả nhánh, nhóm đồng ý và không hề khẳng định AI giỏi ngang con người nói chung. Hai bạn kiểm thử chỉ là một mốc để đối chiếu, một bạn mới vào nghề và một bạn khá giỏi có kinh nghiệm thi đấu, nên kết quả của người được trình bày như một khoảng từ trung bình đến giỏi chứ không phải một con số đại diện. Điều nhóm thật sự đo là bản thân AI tự làm được gì và không làm được gì. AI mạnh ở những bài khai thác theo hướng quen thuộc làm được liền một mạch, nhưng yếu ở những bài phải tự viết một đoạn mã tấn công dài và chính xác. Đây là giới hạn của chính AI, không liên quan tới việc người giỏi hay dở, nên ranh giới phân chia phần việc giữa người và AI vẫn giữ nguyên dù thay bằng người nào. Thậm chí nếu thay bằng một người giỏi hơn, họ sẽ giải được đúng những bài khó mà AI thua, nghĩa là người càng giỏi thì càng thấy rõ hai bên bù trừ cho nhau chứ không triệt tiêu nhau. Vì vậy kết luận là khi dùng kết hợp cả hai thì tổng số bài giải được nhiều hơn mỗi bên làm riêng, và ngay cả khi so với một chuyên gia hàng đầu thì AI vẫn có ích vì nó tự động làm phần việc lặp lại một cách nhanh và rẻ, để con người tập trung vào phần khó.

Nếu hội đồng hỏi đóng góp của nhóm là gì khi chỉ bọc một vòng lặp quanh model có sẵn, thì model chỉ là công cụ đo, còn cái nhóm làm ra là toàn bộ bộ khung chạy có kiểm soát, gồm việc dựng bài, cô lập môi trường an toàn, đặt ngân sách, chấm điểm tự động, thiết kế thí nghiệm bật tắt từng thành phần để biết cái gì tạo ra kết quả, và cách so sánh có đóng góp thực. Một điểm mạnh nữa cần nhấn là agent lần này tự động hoàn toàn, tự chạy lệnh trong môi trường cô lập, con người chỉ bấm nút chạy, nên không còn chuyện người làm thay rồi gán cho AI như chế độ hỏi đáp trước đây. Về việc bài trong Docker không phải hệ thống thật, nhóm thừa nhận đây là phạm vi cố ý thu hẹp để kiểm soát được và chấm điểm khách quan, còn chạy trên hệ thống thật là hướng phát triển. Về việc tỉ lệ giải chưa cao, nhóm lưu ý rằng các bài trượt đều là trượt có chất lượng vì agent nhận đúng lỗ hổng và có lúc còn chiếm được quyền chạy mã, chỉ hụt ở khâu cuối, và con số này vẫn cao hơn nhiều agent tự động trong các nghiên cứu đã công bố. Cuối cùng, về mặt an toàn, agent chỉ đánh vào bài chạy trên máy cục bộ do chính nhóm dựng, không đọc được dữ liệu trên đĩa và bị chặn mọi đích ngoài phạm vi, nên đây là công cụ đo lường phục vụ nghiên cứu chứ không phải công cụ tấn công thực tế.
