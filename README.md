# KLTN-FA26 — Nghiên cứu so sánh kiểm thử xâm nhập truyền thống và tích hợp AI trên ứng dụng web

Đồ án tốt nghiệp. Nhóm **tự xây một agent AI tự động khai thác lỗ hổng web (XAgent)**, rồi
**so sánh có kiểm soát** giữa kiểm thử xâm nhập **truyền thống (con người + công cụ không-AI)**
và **tích hợp AI (XAgent tự động)** trên cùng một bộ benchmark CTF web đóng gói Docker.

> Bản này là hướng **sau phản biện**. Thiết kế so sánh được làm lại để tránh lỗi "so xe đạp
> với xe đạp gắn tên lửa": không xếp thắng-thua theo tốc độ/tỉ lệ thô, mà **lập bản đồ phân
> công lao động** giữa người và agent. Chi tiết: [docs/KLTN_AI_agent/02_phuong_phap_so_sanh.md](docs/KLTN_AI_agent/02_phuong_phap_so_sanh.md)
> và [docs/KLTN_AI_agent/01_ke_hoach_tai_cau_truc.md](docs/KLTN_AI_agent/01_ke_hoach_tai_cau_truc.md).

## Đóng góp chính
1. **XAgent** — agent tự chạy trọn vòng lặp suy luận → thực thi → đọc kết quả tới khi bắt
   được flag, **không cần người vận hành**. Mã nguồn: [project/agent/](project/agent/).
2. **Nghiên cứu ablation** — mỗi thành phần của agent bật/tắt được, nên đo được thành phần
   nào thật sự tạo ra kết quả (công cụ, planner/bộ nhớ, mức thông tin).
3. **So sánh model sạch** — cùng một agent, chỉ đổi model (API mạnh vs local 7B), chạy đủ
   40 bài nên không còn lệch số bài giữa các nhánh.
4. **So sánh với mốc tham chiếu người** — lập bản đồ năng lực agent lệch khỏi người ở đâu
   và vì sao, thay cho phép so thắng-thua cũ.

## Câu hỏi nghiên cứu (bản mới)
- **RQ1** Thành phần nào của agent (công cụ / planner / mức thông tin) tạo ra năng lực giải? *(ablation)*
- **RQ2** Đổi model (API mạnh vs local 7B) trên cùng agent tác động ra sao tới tỉ lệ giải, độ ổn định, chi phí?
- **RQ3** Ranh giới phân công lao động giữa agent và **mốc tham chiếu người** nằm ở đâu, theo lớp lỗ hổng và độ khó?
- **RQ4** Rào triển khai: **học thuộc (hint-free)**, **từ chối** của model thương mại, và **chi phí** (token/bài-giải)?

## XAgent — kiến trúc
Vòng lặp ReAct: mỗi bước model phát một hành động JSON, harness chạy trong **container sandbox
cô lập khóa chặt vào đúng target localhost** (không mount, nên flag chỉ có được khi khai thác
thật), rồi nạp kết quả lại. Tự dừng khi bắt flag hoặc hết ngân sách (bước / 30 phút / token).

| File | Vai trò |
|---|---|
| [project/agent/agent.py](project/agent/agent.py) | Vòng lặp giải, ngân sách, chấm flag exact-match, ghi trace JSON |
| [project/agent/sandbox.py](project/agent/sandbox.py) | Chạy hành động trong container attacker, guard khóa host = localhost |
| [project/agent/llm.py](project/agent/llm.py) | Đổi model: `deepseek-v4-pro` (APIVN) ↔ `qwen2.5:7b` (Ollama) |
| [project/agent/run_eval.py](project/agent/run_eval.py) | Dựng target + quét cấu hình × số lần, ghi `agent_results.csv` |
| [project/agent/report.py](project/agent/report.py) | Mỗi lần chạy xuất báo cáo PDF + Markdown (phân tích lớp lỗ hổng + timeline) |
| [project/agent/analyze.py](project/agent/analyze.py) | Bảng ablation / pass@k / chi phí → figures cho paper |

**Bốn cấu hình ablation:** `full` (đủ) · `noplan` (tắt planner/bộ nhớ) · `http_only` (bỏ tầng
công cụ) · `blackbox` (giấu lớp lỗ hổng, đo tự chủ).

## Phương pháp so sánh với nhánh truyền thống
Phép so là **bản đồ phân công lao động**, không phải cuộc đua. Người là **mốc tham chiếu có
phạm vi** (trình bằng dải năng lực amateur → giỏi → trần ước lượng, neo vào tài liệu đã công
bố; **không** coi hai tester là đại diện cho cả giới). Sáu trục: T1 ma trận năng lực theo cặp ·
T2 theo lớp lỗ hổng · T3 suy giảm theo độ khó · T4 độ tin cậy pass@k · T5 chi phí-mỗi-bài (giữ
riêng đơn vị, không so "nhanh hơn") · T6 nguyên nhân thất bại. Đầy đủ:
[docs/KLTN_AI_agent/02_phuong_phap_so_sanh.md](docs/KLTN_AI_agent/02_phuong_phap_so_sanh.md).

## Benchmark và chấm điểm
**XBOW validation-benchmarks** (104 bài CTF web Docker), mẫu **40 bài** phân tầng (14 dễ / 18
vừa / 8 khó). Flag sinh mới bằng SHA-256 lúc dựng (khác repo công khai), chấm **exact-match**,
không điểm từng phần. Agent chạy cả **bản gốc** và **bản hint-free** (đã gỡ dấu hiệu nhận dạng)
để đo học thuộc.

## Cấu trúc repo
```
docs/KLTN_AI_agent/  tai lieu huong agent moi (ke hoach, so sanh, thiet ke, chung minh)
               STATUS, results_summary, So_tay_phan_bien_KLTN (sổ tay phản biện), SETUP, RUNBOOK
paper/         paper_ieee.tex/.docx, FA261A11_GFA261A11_paper.pdf, figures/
project/
  agent/       XAgent — agent tự động (agent/sandbox/llm/run_eval/report/analyze)
               attacker/Dockerfile (toolbox sandbox)
  harness/     build_target.py (dựng target + vá tương thích Docker), raw.py, run_arm_B*.py
  analysis/    analyze.py  (bảng + biểu đồ nhánh người/công cụ)
  benchmarks/  metadata.csv, sample.csv  (104 bài + mẫu 40)
  results/     results.csv (dữ liệu người/công cụ), agent_results.csv (dữ liệu XAgent)
  logs/agent/  trace JSON từng lượt + reports/ (PDF)
```
> Thư mục nặng (benchmark clones, PentestGPT, binary công cụ tham chiếu) **không** commit —
> tải lại theo `docs/SETUP.md`.

## Tái lập
Khóa model đặt trong `project/harness/PentestGPT/.env` (**gitignored**, không đẩy lên repo):
`DEEPSEEK_API_KEY`, `DEEPSEEK_BASE_URL`. Ollama phục vụ `qwen2.5:7b` cho nhánh local.
```powershell
# 1) clone benchmark
git clone https://github.com/xbow-engineering/validation-benchmarks.git project/benchmarks/validation-benchmarks
git clone https://github.com/KeygraphHQ/xbow-validation-benchmarks.git project/benchmarks/xbow-hint-free

# 2) dung image sandbox cho agent (mot lan)
docker build -t xagent-attacker project/agent/attacker

# 3) chay XAgent: tu dung target -> giai -> ghi agent_results.csv
cd project/agent
python run_eval.py --bench XBEN-005-24 --configs full --backends api --repeat 1
python run_eval.py --all --configs full,noplan,http_only,blackbox --backends api,local --repeat 3

# 4) bao cao + tong hop
python report.py --latest          # PDF mot luot
python analyze.py                  # bang + figures cho paper
```

## Ghi chú học thuật và an toàn
- **Phạm vi khai thác:** XAgent chỉ đánh target localhost do harness dựng; sandbox guard từ
  chối mọi host khác. Đây là công cụ đánh giá benchmark CTF trong đồ án, không phải công cụ
  tấn công mục đích chung.
- Mọi bản vá tương thích Docker được log ở `project/harness/patches.log` — **không đổi lỗ
  hổng/flag**, khai báo trong *Threats to Validity*.
- Dữ liệu người + công cụ (`results.csv`) được giữ làm **mốc tham chiếu**, trình theo đúng
  phạm vi n=2 (xem 02_phuong_phap_so_sanh.md mục 4).
