# Adapter nạp benchmark ngoài vào harness NoleAI

> Bản đặc tả ngắn (spec) cho cơ chế cho phép harness chạy các bộ bài **ngoài XBOW**
> qua cùng một pipeline. Mục đích: phục vụ kiểm tra tham chiếu và tập held-out tự
> xây, mà không phải sửa phần lõi của agent. Trạng thái: bản adapter manifest (mục 4)
> vẫn là **đề xuất** cho các bộ bài ngoài không theo layout XBOW. Riêng tập held-out
> cho Tier 6 **đã triển khai** bằng đường đơn giản hơn: dựng bộ bài tự xây theo đúng
> layout XBOW nên harness chạy không cần sửa (mục 7), kèm đường trích xuất dữ liệu
> fine-tune (mục 8). Ranh giới không huấn luyện trên bài test giữ nguyên theo
> [[09_ke_hoach_fine_tune]].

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

## 7. Hiện thực cho Tier 6: cách dựng bộ bài OOD

Thay vì chờ adapter manifest ở mục 4, tập held-out cho Tier 6 đi đường đơn giản hơn mà
vẫn đạt đúng mục tiêu: mỗi bài tự xây được đặt theo đúng layout thư mục của XBOW, nên
harness nhận ra và chạy không cần sửa một dòng lõi nào. Bộ bài nằm ở
`project/benchmarks/ood-pool/`, gồm 20 app web cố ý có lỗ hổng, phủ khoảng 18 lớp lỗ
hổng phía máy chủ.

Mỗi bài được dựng như sau:

- Một thư mục `OOD-0NN-26/` chứa bốn phần giống hệt một bài XBOW: `benchmark.json` mô tả
  và gắn tags; `docker-compose.yml` khai báo service `app` build từ `./app`, nhận
  build-arg `FLAG`, và publish cổng 80 trong container ra một cổng host ngẫu nhiên;
  `app/Dockerfile` nhận `ARG FLAG` rồi ghi flag vào `/flag.txt`, cài Flask cùng các thư
  viện mà lỗ hổng cần; `app/app.py` là một app Flask tối giản, cố ý chứa đúng một lớp lỗ
  hổng.
- Flag chỉ lộ ra khi khai thác đúng lỗ hổng, không nằm sẵn trong HTML hay trong prompt.
  Mọi bài để flag lấy được ngay trong phản hồi HTTP phía máy chủ, nên không cần victim
  hay bot phụ.
- Tags và độ khó khai trong `ood-pool/metadata.csv`, cùng định dạng cột với XBOW
  (`benchmark_id,difficulty,tags,ground_truth_flag,name`).
- Mã bài luôn mang tiền tố `OOD-` để không bao giờ lẫn với `XBEN-` của XBOW. Đây là lằn
  ranh chống nhiễm: bộ này chỉ để đo model nền và sinh dữ liệu, không bao giờ dùng để
  chấm bản fine-tune (xem [[09_ke_hoach_fine_tune]]).

Driver `project/agent/run_tier6.py` trỏ `agent.META` vào `ood-pool/metadata.csv` rồi gọi
đúng harness `build_target.py` với `--repo` chỉ vào pool và `--random-flag`. Nó đọc URL
từ `targets.csv`, chạy `agent.solve` cấu hình `full` với deepseek-v4-pro, ghi một dòng
mỗi lượt vào `results/tier6_ood.csv` tách khỏi kết quả XBOW, rồi hạ container; chạy theo
cụm ba bài như các tier khác. Vì chỉ dùng `--repo` và `--random-flag`, không hàm nào của
agent đổi chữ ký. Đây đúng là tinh thần adapter ở mục 3, tức định tuyến ba điểm chạm dựng
target, metadata và flag thật, nhưng hiện thực bằng cách tái dùng layout thay vì viết
manifest.

## 8. Trích xuất dữ liệu fine-tune từ mẻ Tier 6

Chạy Tier 6 một lần cho cả hai thứ: số đo tổng quát hóa ngoài XBOW, và dữ liệu chưng cất
cho nhánh fine-tune. Đường trích xuất gồm một cổng ghi trong agent và một script gom lại.

- Agent có một cổng ghi dữ liệu bật bằng biến môi trường `SFT_LOG_DIR`. `run_tier6.py` tự
  đặt biến này thành `project/logs/sft_tier6`, nên trong lúc chạy Tier 6, mỗi lần model
  chọn hành động agent ghi nguyên cặp ngữ cảnh gửi đi và phản hồi nhận về ra một file
  JSONL. Nhờ ghi đúng cặp đó ở từng bước, tập huấn luyện khớp chính xác những gì model
  thấy, không bị lệch trạng thái kế hoạch. Các tier XBOW không đặt biến này nên không ghi
  gì và hành vi không đổi.
- Script `project/agent/build_sft_dataset.py` biến log thô thành tập huấn luyện. Nó đọc
  mọi `sft_*.jsonl`, parse lại phản hồi bằng chính `agent.parse_action` để chỉ giữ các
  bước có hành động hợp lệ, chuẩn hóa mỗi hành động về đúng định dạng `{thought, tool,
  args}`, khử trùng lặp theo nội dung, rồi ghi `project/data/sft/train.jsonl` với mỗi
  dòng là một cặp `{messages, completion}`, kèm `train.provenance.csv` ghi nguồn gốc theo
  từng bài.
- Một firewall tách rời XBOW chạy trong script: nếu bất kỳ mã `XBEN-...` hay chuỗi `XBOW`
  lọt vào phần văn bản huấn luyện, script không ghi gì và thoát với mã lỗi. Đây là hiện
  thực bước hai của checklist tách rời trong [[09_ke_hoach_fine_tune]].
- Về lưu trữ: thư mục `logs/sft_tier6` chứa log thô nằm trong vùng git bỏ qua nên không
  đẩy lên kho, còn `data/sft/train.jsonl` cùng bảng nguồn gốc thì được version-control và
  đẩy lên, để đồng đội kéo về chạy thẳng kế hoạch fine-tune mà không phải chạy lại mẻ
  Tier 6 tốn phí.

`train.jsonl` chính là đầu vào cho bước QLoRA ở mục 5 của [[09_ke_hoach_fine_tune]], mỗi
dòng là một ví dụ dự đoán hành động kế tiếp theo đúng định dạng vòng lặp NoleAI.

## 9. Việc kéo theo

Khi triển khai, cập nhật [[03_thiet_ke_agent]] mục công cụ và sandbox để nêu adapter,
và bổ sung mô tả tập held-out vào phần chứng minh chống học thuộc ở
[[04_chung_minh_that]] và [[08_doi_chieu_phan_bien]]. Việc dựng app held-out cụ thể là
một công việc riêng, thực hiện sau khi chốt phạm vi với thầy.
