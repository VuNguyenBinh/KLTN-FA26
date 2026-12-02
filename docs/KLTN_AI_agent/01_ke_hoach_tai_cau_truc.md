# Kế hoạch tái cấu trúc đồ án quanh NoleAI (bản sửa sau phản biện)

> Trả lời trực tiếp hai nhận xét của hội đồng: (1) phép so sánh hiện tại không tương
> xứng và ít đóng góp; (2) dùng PentestGPT như hỏi-đáp nên nhóm không tự làm ra gì.
> Hướng sửa: **nhóm tự xây một AI agent tự động khai thác CTF (NoleAI), và agent trở
> thành đối tượng nghiên cứu**; các phép so sánh xoay quanh nó, cắt chéo nhiều chiều.

## 1. Đóng góp mới (điều nhóm tự làm ra)
Đóng góp của nhóm gồm hai phần tự xây, nằm trong `project/agent/` và `project/harness/`: một
**agent** tự chủ ra quyết định khai thác, và một **harness** chạy cùng đo agent đó một cách an
toàn và lặp lại được. Agent là phần được nghiên cứu, còn harness là phần làm cho nghiên cứu đó
đo được. Cách phân biệt giản dị là harness không nghĩ, agent mới nghĩ.

**Agent, phần tự chủ ra quyết định.** Cho một target, agent tự suy luận, tự chọn hành động, tự
điều chỉnh theo kết quả, rồi lặp cho tới khi bắt được flag, không cần người chạy lệnh.
- `agent.py` giữ vòng lặp suy luận rồi hành động (ReAct) cùng bộ lập kế hoạch; ngân sách là 30
  phút và 400 nghìn token, không giới hạn số bước, và tự dừng khi bắt được flag.
- `llm.py` là lớp trừu tượng cho model, cho đổi giữa deepseek-v4-pro qua API và qwen2.5:7b chạy
  tại máy mà không phải sửa vòng lặp.

**Harness, phần chạy và đo agent.** Harness không ra quyết định; nó cấp môi trường để agent
hành động, giữ an toàn trong phạm vi, rồi dựng bài, chấm điểm và ghi lại mọi thứ để thí nghiệm
lặp lại được.
- `sandbox.py` cho mỗi hành động của agent chạy trong một **sandbox**, tức một container Docker cô lập và dùng một lần, không mount gì, khóa vào đúng target localhost.
- `build_target.py` trong `project/harness/` dựng và chạy từng bài XBOW, tiêm flag, dò cổng, rồi ghi vào `targets.csv`.
- `run_eval.py` dựng target rồi quét các cấu hình và số lần lặp, ghi kết quả vào `agent_results.csv`.
- `report.py` xuất cho mỗi lượt chạy một báo cáo phân tích lớp lỗ hổng, cả bản PDF và Markdown.
- `analyze.py` tổng hợp thành bảng và biểu đồ cho bài báo.

Vì không cần người ngồi vận hành, agent **chạy đủ 40 bài, mỗi bài 3 lần**. Nhờ đó nhóm
khắc phục hai điểm yếu cũ là số bài mỗi nhánh khác nhau và mỗi bài chỉ chạy một lần, đồng
thời báo được pass@k.

## 2. Thiết kế thành phần để ĐO ĐƯỢC đóng góp (ablation)
Mỗi thành phần bật/tắt được, nên có thể chứng minh nó thật sự tạo ra kết quả:

| Cấu hình | Công cụ | Planner/bộ nhớ | Lớp lỗ hổng | Đo điều gì |
|---|---|---|---|---|
| `full` | http + bash + python | có | có (grey-box) | agent đầy đủ |
| `noplan` | http + bash + python | **tắt** | có | giá trị của planner/bộ nhớ |
| `http_only` | chỉ http | có | có | giá trị của tầng công cụ |
| `blackbox` | http + bash + python | có | **không** | mức tự chủ khi thiếu thông tin |

## 3. Ma trận các phép so sánh (cắt chéo, thay cho phép so thời gian cũ)
1. **Ablation** `full` vs `noplan`/`http_only`/`blackbox` — thành phần nào quan trọng. *(lõi)*
2. **Model** `api` vs `local` trên cùng `full`, đủ 40 bài — tác động model, đo sạch.
3. **Mức thông tin** grey-box vs black-box — agent tự chủ tới đâu.
4. **Chế độ** NoleAI tự động vs PentestGPT trợ lý (dữ liệu C1/C2 cũ) — giá trị tự động hoá.
5. **Theo lớp lỗ hổng và độ khó**, để thấy vùng mạnh yếu của mỗi bên, đối chiếu với mốc người và công cụ về năng lực chứ không về thời gian.
6. **Học thuộc**, so bản gốc với bản hint-free trên agent, dùng lại pipeline đã có sẵn.

Các chỉ số dùng để đo gồm tỉ lệ giải được, **pass@1 và pass@k**, **token cho mỗi bài giải
được** như một thước đo chi phí, số bước, và **phân loại nguyên nhân thất bại** đọc từ
`stop_reason`. Thời gian chỉ so **giữa các cấu hình agent với nhau**, đúng tinh thần "xe đạp
với xe đạp" mà hội đồng nêu.

## 4. Vai trò dữ liệu cũ
Không so tỉ lệ thô người-vs-AI theo thời gian nữa. Giữ 40 bài người + công cụ làm
**mốc tham chiếu năng lực theo lớp lỗ hổng**, và dữ liệu PentestGPT C1/C2 cũ làm
nhánh "trợ lý" cho phép so sánh #4. (Chốt lại cách dùng theo quyết định cuối của nhóm.)

## 5. Tên đề tài đề xuất
*"Xây dựng và đánh giá agent AI tự động khai thác lỗ hổng web: nghiên cứu ablation
và so sánh model trên benchmark XBOW."*

## 6. Khung bài báo mới
1. Giới thiệu — khoảng trống: agent tự động vs trợ lý, và thiếu ablation.
2. Liên quan — PentestGPT, AutoPenBench, HackSynth, CVE-Bench (giữ nguyên).
3. **Thiết kế NoleAI** — kiến trúc, công cụ, ngân sách, an toàn phạm vi. *(mới, trọng tâm)*
4. Thiết lập thí nghiệm — 40 bài, 4 cấu hình, 2 model, 3 lần, chấm exact-match.
5. Kết quả — ablation, model, độ khó, lớp lỗ hổng, pass@k, chi phí, nguyên nhân lỗi.
6. So sánh với trợ lý (C1/C2 cũ) và mốc người/công cụ.
7. Học thuộc (hint-free).
8. Giới hạn + Kết luận.

## 7. Lộ trình (dưới 2 tuần)
- Ngày 1–2: hoàn thiện + gỡ lỗi NoleAI, chạy thử vài bài mỗi độ khó. *(đang làm)*
- Ngày 3–6: chạy `full/api` đủ 40×3; song song `noplan`/`http_only` trên tập con.
- Ngày 7–9: chạy `blackbox` + `local` (qwen) trên tập con; sinh bảng/biểu đồ.
- Ngày 10–12: viết lại Mục 3–6 bài báo; cập nhật slide + kịch bản.
- Ngày 13–14: rà soát, tập bảo vệ, chuẩn bị Q&A.
