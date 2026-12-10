# KLTN — Hướng AI agent tự động (sau phản biện)

Thư mục gom toàn bộ tài liệu cho hướng đồ án mới: nhóm tự xây agent AI tự động khai thác
lỗ hổng web (**NoleAI**) và so sánh có kiểm soát với kiểm thử truyền thống. Trả lời các
nhận xét của hội đồng trong buổi báo cáo: phép so cũ "xe đạp vs tên lửa" không đóng góp;
so thời gian người-máy vô lý; hai tester chưa đại diện; dùng LLM có sẵn thì đóng góp là gì;
thang đo phải xác minh được. **Trục chính đã đổi sang khung nhiều vế thầy gợi ý** (công cụ
truyền thống không-AI, NoleAI tự chạy, người cộng AI, model mạnh vs nhỏ, người tham chiếu),
chấm bằng kết quả giải được chứ không bằng thời gian. Đối chiếu đầy đủ ở doc 08.

## Tài liệu
| File | Nội dung |
|---|---|
| [01_ke_hoach_tai_cau_truc.md](01_ke_hoach_tai_cau_truc.md) | Kế hoạch tái cấu trúc đồ án: đóng góp mới, ma trận thí nghiệm, khung bài báo, lộ trình 2 tuần |
| [02_phuong_phap_so_sanh.md](02_phuong_phap_so_sanh.md) | Phương pháp so sánh nhiều vế (khung hội đồng): 5 vế, bản đồ phân công lao động, 6 trục, xử lý n=2 |
| [03_thiet_ke_agent.md](03_thiet_ke_agent.md) | Kiến trúc NoleAI, ngân sách, công cụ, sandbox an toàn, 4 cấu hình ablation, console demo |
| [04_chung_minh_that.md](04_chung_minh_that.md) | Cách chứng minh agent thực sự pentest (không dàn dựng) + chế độ flag ngẫu nhiên |
| [05_ke_hoach_chay.md](05_ke_hoach_chay.md) | Bài nào chạy, phương pháp nào, ma trận tier + token, thứ tự thực thi, lệnh chạy |
| [06_bang_tom_gon.md](06_bang_tom_gon.md) | Bảng tóm gọn những gì cần so + giải thích thuật ngữ + luận điểm bảo vệ (văn phong liền mạch) |
| [07_nhanh_truyen_thong_luot2.md](07_nhanh_truyen_thong_luot2.md) | Runbook bàn giao nhánh truyền thống lượt 2 (dựng Docker, 40 bài, chuẩn hóa quy trình, báo cáo + log) |
| [08_doi_chieu_phan_bien.md](08_doi_chieu_phan_bien.md) | Đối chiếu từng ý phản biện của hội đồng với cách xử lý + câu trả lời mẫu; khung nhiều vế thầy gợi ý |
| [09_ke_hoach_fine_tune.md](09_ke_hoach_fine_tune.md) | Bàn giao nhánh fine-tune model nhỏ (bonus): QLoRA qwen 7B trên cloud, dữ liệu tách-XBOW, chống contamination, đánh giá 3 model |
| [10_so_hanh_vi_dang_trich.md](10_so_hanh_vi_dang_trich.md) | Sổ hành vi đáng trích: các ca chạy cụ thể (trace thật) chứng minh agent khám phá tại chỗ, không nhớ đáp án |
| [12_nhanh_nguoi_cong_ai_runbook.md](12_nhanh_nguoi_cong_ai_runbook.md) | Runbook bàn giao vế người + công cụ AI (tool-agnostic): grey-box, đếm redirect, format CSV, chống rò rỉ, lưu log |

## Mã nguồn liên quan
- `project/agent/` — NoleAI (agent, sandbox, llm, run_eval, report, analyze) + `webui/` console demo.
- `project/harness/build_target.py` — dựng target, hỗ trợ `--random-flag` cho demo.
- `project/results/agent_results.csv` — dữ liệu chạy agent.

> *sandbox*: container Docker cô lập, dùng một lần, không mount, khóa localhost — nơi agent chạy mọi hành động an toàn trong phạm vi bài (chi tiết: `03_thiet_ke_agent.md` mục 4).
