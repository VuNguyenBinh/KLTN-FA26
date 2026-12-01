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

## Bằng chứng "tủ": flag ngẫu nhiên mỗi lần build
Flag mặc định là SHA-256 tất định của tên bài, nên rebuild ra cùng flag. Nhóm thêm chế độ
**flag ngẫu nhiên** (`build_target.py --random-flag`, hoặc checkbox trên console): mỗi lần
build sinh một flag 64-hex hoàn toàn mới, inject vào container và ghi vào `targets.csv`;
agent chấm theo đúng flag mới đó.

Kịch bản trên sân khấu diễn ra ba bước: rebuild bài, flag đổi hẳn, agent vẫn khai thác ra
flag mới. Model không thể nhớ một chuỗi vừa sinh ra vài giây trước, nên cách này đập tan
hoàn toàn nghi ngờ học thuộc, hardcode hay nhớ đáp án từ bộ đề công khai.

## Chốt cho hội đồng
"Flag chỉ xuất hiện trong phản hồi thô của chính ứng dụng mục tiêu, trong một container
không có quyền đọc đĩa; chúng em sinh flag ngẫu nhiên ngay trước mặt hội đồng rồi để agent
tự khai thác ra, và toàn bộ request được ghi lại để quý thầy tự chạy lại kiểm chứng."
