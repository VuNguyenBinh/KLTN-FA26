# Adapter nạp benchmark ngoài vào harness NoleAI

> Bản đặc tả ngắn (spec) cho cơ chế cho phép harness chạy các bộ bài **ngoài XBOW**
> qua cùng một pipeline. Mục đích: phục vụ kiểm tra tham chiếu và tập held-out tự
> xây, mà không phải sửa phần lõi của agent. Trạng thái: **đề xuất, chờ chốt phạm vi
> với thầy hướng dẫn trước khi triển khai** (xem [[09_ke_hoach_fine_tune]] về ranh giới
> không huấn luyện trên bài test).

## 1. Vì sao cần

Phần lõi NoleAI đã độc lập với benchmark: vòng ReAct chỉ cần bốn thứ là định danh
bài, URL mục tiêu, lớp lỗ hổng (chế độ grey-box) và flag thật để chấm. Nó không biết
gì về XBOW. Cái đang gắn chặt vào XBOW chỉ là lớp giàn giáo xung quanh: cách dựng
target, cách đọc metadata và cách tra flag. Vì vậy, để chạy một bộ bài khác, ta không
cần viết lại agent mà chỉ cần một adapter mỏng dạy harness đọc một bản kê khai
(manifest) do người dùng cung cấp.

Khả năng này phục vụ hai việc đã thống nhất trong thiết kế. Thứ nhất là tập **held-out**
tự xây (ứng dụng lỗ hổng chưa công khai, flag ngẫu nhiên) dùng làm bằng chứng chống học
thuộc, chạy qua đúng pipeline nên số liệu so sánh trực tiếp được với XBOW. Thứ hai là
mở rộng về sau: thêm bài mới, CVE mới hay app mới mà không phải đụng vào agent.

## 2. Phạm vi và ngoài phạm vi

Trong phạm vi: một định dạng manifest cho bài ngoài; một adapter đọc manifest tại ba
điểm chạm đã xác định; giữ nguyên cách chấm flag khớp chính xác và chế độ flag ngẫu
nhiên. Ngoài phạm vi: thay đổi vòng ReAct, bộ công cụ, sandbox, hay cách tính chi phí;
mọi thứ này dùng lại nguyên vẹn. Cũng ngoài phạm vi: bất kỳ hình thức huấn luyện nào
trên bài test, vốn đã bị cấm trong [[09_ke_hoach_fine_tune]].

## 3. Ba điểm chạm trong mã hiện tại

Adapter chỉ cần can thiệp ba chỗ, tất cả đều đang hard-code theo layout XBOW:

- **Dựng target** — `project/harness/build_target.py` và `run_eval.build_target()`
  giả định mỗi bài là một docker-compose của XBOW rồi tiêm flag SHA-256. Adapter cần
  cho phép một bài ngoài khai báo cách khởi chạy riêng (một docker-compose tùy ý, hoặc
  một URL đã chạy sẵn) và cách tiêm flag riêng.
- **Metadata** — `agent.meta_for(bench)` đọc lớp lỗ hổng và độ khó từ file META của
  XBOW. Adapter cần lấy các trường này từ manifest khi bài không thuộc XBOW.
- **Flag thật** — `agent.truth_for(bench, url)` tra flag đã tiêm từ `targets.csv` theo
  URL. Adapter cần ghi flag của bài ngoài vào đúng `targets.csv` lúc dựng, để đường
  chấm điểm không đổi.

Nguyên tắc: adapter chỉ **định tuyến** ba hàm này sang nguồn manifest khi gặp bài ngoài,
còn bài XBOW đi đúng đường cũ. Không đổi chữ ký hàm nào mà agent đang gọi.

## 4. Định dạng manifest đề xuất

Một file `external_targets.yaml` (hoặc CSV tương đương), mỗi bài một mục:

```yaml
- id: EXT-SSTI-01              # định danh duy nhất, không trùng tiền tố XBEN
  launch:
    kind: compose              # compose | url
    path: ./held_out/ssti01    # thư mục chứa docker-compose.yml, nếu kind=compose
    # url: http://localhost:8099  # dùng thay path, nếu kind=url (app đã chạy sẵn)
  vuln_class: ssti             # cấp cho agent ở chế độ grey-box
  difficulty: medium           # chỉ để phân nhóm báo cáo
  flag:
    mode: random               # random | fixed
    # value: FLAG{...}         # bắt buộc nếu mode=fixed
    inject: env:FLAG           # cách tiêm: biến môi trường, file, hoặc endpoint seed
```

`flag.inject` tả cách đưa flag vào app lúc dựng (giống XBOW tiêm qua build), để flag
không bao giờ nằm trong prompt và chỉ lấy được bằng khai thác thật.

## 5. Ràng buộc an toàn giữ nguyên

Adapter không được nới lỏng các rào đã cố định trong [[03_thiet_ke_agent]]: sandbox
không mount gì từ máy chủ; guard chặn đích ngoài localhost; flag chỉ lấy qua HTTP từ
target; chấm bằng khớp chính xác với flag thật trong `targets.csv`. Bài ngoài phải
chạy trong cùng container cô lập và chịu cùng trần thời gian và token.

## 6. Tiêu chí nghiệm thu

Adapter coi như xong khi: (1) một bài held-out khai báo bằng manifest chạy trọn vòng
ReAct, trace và báo cáo sinh ra giống hệt bài XBOW; (2) flag ngẫu nhiên của bài ngoài
được chấm đúng qua `truth_for`; (3) chạy lại toàn bộ bài XBOW cũ cho kết quả không đổi
(adapter không phá đường cũ); (4) thêm một bài ngoài mới chỉ cần sửa manifest, không
chạm mã agent.

## 7. Việc kéo theo

Khi triển khai, cập nhật [[03_thiet_ke_agent]] mục công cụ và sandbox để nêu adapter,
và bổ sung mô tả tập held-out vào phần chứng minh chống học thuộc ở
[[04_chung_minh_that]] và [[08_doi_chieu_phan_bien]]. Việc dựng app held-out cụ thể là
một công việc riêng, thực hiện sau khi chốt phạm vi với thầy.
