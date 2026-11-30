# KLTN — Hướng AI agent tự động (sau phản biện)

Thư mục gom toàn bộ tài liệu cho hướng đồ án mới: nhóm tự xây agent AI tự động khai thác
lỗ hổng web (**XAgent**) và so sánh có kiểm soát với kiểm thử truyền thống. Trả lời hai
nhận xét của hội đồng: (1) phép so sánh cũ "xe đạp vs xe đạp gắn tên lửa" không đóng góp;
(2) dùng PentestGPT chỉ như hỏi-đáp nên nhóm không tự làm ra gì.

## Tài liệu
| File | Nội dung |
|---|---|
| [01_ke_hoach_tai_cau_truc.md](01_ke_hoach_tai_cau_truc.md) | Kế hoạch tái cấu trúc đồ án: đóng góp mới, ma trận thí nghiệm, khung bài báo, lộ trình 2 tuần |
| [02_phuong_phap_so_sanh.md](02_phuong_phap_so_sanh.md) | Phương pháp so sánh với nhánh người: khung "bản đồ phân công lao động", 6 trục, xử lý n=2 |
| [03_thiet_ke_agent.md](03_thiet_ke_agent.md) | Kiến trúc XAgent, ngân sách, công cụ, sandbox an toàn, 4 cấu hình ablation, console demo |
| [04_chung_minh_that.md](04_chung_minh_that.md) | Cách chứng minh agent thực sự pentest (không dàn dựng) + chế độ flag ngẫu nhiên |
| [05_ke_hoach_chay.md](05_ke_hoach_chay.md) | Bài nào chạy, phương pháp nào, ma trận tier + token, thứ tự thực thi, lệnh chạy |
| [06_bang_tom_gon.md](06_bang_tom_gon.md) | Bảng tóm gọn những gì cần so + giải thích thuật ngữ + luận điểm bảo vệ (văn phong liền mạch) |
| [07_nhanh_truyen_thong_luot2.md](07_nhanh_truyen_thong_luot2.md) | Runbook bàn giao nhánh truyền thống lượt 2 (dựng Docker, 40 bài, chuẩn hóa quy trình, báo cáo + log) |

## Mã nguồn liên quan
- `project/agent/` — XAgent (agent, sandbox, llm, run_eval, report, analyze) + `webui/` console demo.
- `project/harness/build_target.py` — dựng target, hỗ trợ `--random-flag` cho demo.
- `project/results/agent_results.csv` — dữ liệu chạy agent.
