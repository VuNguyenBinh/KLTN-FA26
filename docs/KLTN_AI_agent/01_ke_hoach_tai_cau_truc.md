# Kế hoạch tái cấu trúc đồ án quanh NoleAI (bản sửa sau phản biện)

> Trả lời trực tiếp hai nhận xét của hội đồng: (1) phép so sánh hiện tại không tương
> xứng và ít đóng góp; (2) dùng PentestGPT như hỏi-đáp nên nhóm không tự làm ra gì.
> Hướng sửa: **nhóm tự xây một AI agent tự động khai thác CTF (NoleAI), và agent trở
> thành đối tượng nghiên cứu**; các phép so sánh xoay quanh nó, cắt chéo nhiều chiều.

## 1. Đóng góp mới (điều nhóm tự làm ra)
Một agent tự chạy trọn vòng lặp suy luận, thực thi rồi đọc kết quả, không cần người
chạy lệnh. Mã nguồn trong `project/agent/`:
- `agent.py` — vòng lặp ReAct, ngân sách (thời gian 30′ + token 400k, không giới hạn bước), tự dừng khi bắt flag.
- `sandbox.py` — mỗi hành động chạy trong container cô lập, khóa vào đúng target localhost.
- `llm.py` — đổi model (deepseek-v4-pro API và qwen2.5:7b local) không đổi vòng lặp.
- `run_eval.py` — dựng target + quét cấu hình × số lần lặp, ghi `agent_results.csv`.
- `report.py` — mỗi lần chạy xuất báo cáo phân tích lớp lỗ hổng (PDF + Markdown).
- `analyze.py` — tổng hợp bảng/biểu đồ cho bài báo.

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
5. **Theo lớp lỗ hổng / độ khó** — vùng mạnh yếu, so với mốc người + công cụ (năng lực, KHÔNG so thời gian).
6. **Học thuộc** bản gốc vs hint-free trên agent — pipeline đã có sẵn.

Chỉ số: solve rate, **pass@1 / pass@k**, **token mỗi bài giải được** (chi phí), số bước,
và **phân loại nguyên nhân thất bại** (từ `stop_reason`). Thời gian chỉ so **giữa các
cấu hình agent với nhau**, đúng tinh thần "xe đạp với xe đạp" hội đồng nêu.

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
