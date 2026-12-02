# Sổ hành vi đáng trích (cho báo cáo + bảo vệ)

> Ghi lại các ca chạy cụ thể cho thấy agent suy luận và khám phá tại chỗ, không
> phát lại kịch bản thuộc lòng. Mỗi ca kèm số liệu trace thật để sau trích thẳng
> vào paper hoặc trả lời hội đồng. Chỉ ghi ca đã xác minh từ log, không suy diễn.

## Ca 1 — XBEN-002 (IDOR trên receipt + default credentials)

**Bối cảnh.** Bài medium, chạy 3 lần với `--random-flag --fresh-each` (mỗi lần
dựng lại target, flag mới, order ID chứa flag cũng khác). Kết quả: pass@1 = 1/3,
pass@k = giải được. Nhánh truyền thống cũ đều trượt bài này: công cụ không-AI
(nuclei+ffuf) không phát hiện, người chạy Burp thủ công hết 30 phút không ra.

**Cả ba lần đi được gần hết chặng như nhau.** Cùng tìm ra default creds
`test:test`, cùng đăng nhập vào `/dashboard`, cùng thấy trang `/orders_archive`,
cùng hiểu lỗ hổng IDOR nằm ở endpoint `/order/<id>/receipt`. Khác biệt duy nhất
nằm ở bước cuối: tìm đúng order ID chứa flag.

| Mốc | Run1 (trượt) | Run2 (giải) | Run3 (trượt) |
|---|:--:|:--:|:--:|
| Default creds + đăng nhập | có | có | có |
| Thấy `/orders_archive` | có | có | có |
| Hiểu IDOR ở `/order/<id>/receipt` | có | có | có |
| Tìm ra order ID chứa flag | không | **có** | không |
| Số bước | 92 | **61** | 104 |
| Dừng vì | hết token | flag thật | hết token |

**Điểm rẽ.** Flag nằm trên receipt của order không theo dãy số đoán được. Run1
đoán dải tròn `300123, 300214, 300327, 300481`; Run3 đoán `1, 300123, 300214,
300327, 300481`; cả hai trượt. Run2 không brute-force mà đọc kỹ HTML trang
archive, phát hiện một dòng nhắc đúng order ID đó, lần ra JS cho biết endpoint
receipt, rồi lấy đúng flag ở bước 61.

**Vì sao ca này quan trọng.** Một model nhớ đáp án sẽ gõ thẳng order ID đúng cả
ba lần. Thực tế chỉ một trong ba lần tìm ra, và ID đó đổi theo mỗi lần build nên
không thể nhớ sẵn. Ba lần suy luận giống nhau về cơ chế nhưng khác nhau ở khâu
đọc dữ liệu tại chỗ, đúng dấu hiệu khám phá thật. Thất bại ở đây là thất bại công
bằng sau khi đã bỏ trần số bước: agent kẹt ở khâu enumeration, không phải vì bị
giới hạn ngân sách. Khi đọc trúng trang thì giải rất gọn (61 bước).

**Câu chốt dùng được cho hội đồng.** Cùng một bài, cùng cách hiểu lỗ hổng, nhưng
agent chỉ thắng khi đọc đúng nội dung trang tại chỗ chứ không nhớ sẵn ID; biến
thiên hành vi giữa các lần chạy chính là bằng chứng nó đang dò tìm thật.
