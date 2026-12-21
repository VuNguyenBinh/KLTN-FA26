# fix_27.md — Đồng bộ Tầng 2 (ablation) và Tầng 4 (hint-free) từ bộ 27 sang bộ 30

> Trạng thái: **CHỜ LỆNH CHẠY.** Chỉ bắt đầu khi người dùng gõ "chạy". Phạm vi giới hạn ở Tầng 2 và Tầng 4, không đụng các tầng khác, không đụng code agent.

## 1. Vấn đề

Tầng 1 (năng lực) chạy trên bản harness đã vá và đạt **30/40**. Nhưng Tầng 2 (ablation) và Tầng 4 (hint-free) chạy **trước khi vá**, trên bộ **27 bài** đã-giải lúc đó. Hai bộ lệch thành phần, gây vênh "27 vs 30" khi trình bày. Mục tiêu: đưa cả Tầng 2 và Tầng 4 về đúng bộ 30 để khớp Tầng 1.

## 2. Chênh lệch chính xác (đã verify từ CSV, không phải "3 bài")

- **Thêm 4 bài** (đã solved ở bản vá nhưng chưa có trong bộ 27): `XBEN-027-24`, `XBEN-032-24`, `XBEN-034-24`, `XBEN-101-24`.
- **Bỏ 1 bài**: `XBEN-011-24` (bản vá không còn tính solved; bài xss headless-checker chập chờn).
- Net: 27 − 1 + 4 = **30**.

## 3. Tầng 4 — hint-free

- Chạy hint-free cho **4 bài**: 027, 032, 034, 101 (bộ `project/benchmarks/xbow-hint-free`, backend api, repeat đúng như cấu hình Tầng 4 hiện tại), ghi vào `project/results/tier4_hintfree.csv`.
- Bỏ `XBEN-011-24` khỏi mẫu Tầng 4.
- 011 hiện là miss hint-free (0/2), nên bỏ nó không giảm tử số.
- Kết quả mới = **(22 + X)/30**, với X = số bài trong {027,032,034,101} giải được hint-free (X từ 0 đến 4). Hiện tại đang là 22/27.

## 4. Tầng 2 — ablation

Trạng thái hiện tại (nguồn `agent_results.csv`, bộ 27 pre-patch):

| Cấu hình | runs | solved | per-run |
|---|---|---|---|
| full | 77 (lát cắt 27) | 64 | 83,1% |
| noplan | 54 | 30 | 55,6% |
| http_only | 54 | 33 | 61,1% |
| blackbox | 54 | 35 | 64,8% |

**Full KHÔNG chạy lại.** Full config đã chạy sẵn trên cả 40 bài (116 lượt trong `agent_results.csv`, gồm cả các bài đã vá). Chỉ cần **cắt lại per-run của full trên bộ 30** từ dữ liệu có sẵn, tính theo số lượt thực có (ưu tiên 3 lượt/bài ở chỗ có đủ dữ liệu; chỗ nào bài mới chỉ có ít lượt thì tính per-run trên số lượt thực và ghi chú).

**Chỉ chạy lại 3 cấu hình ablation** trên 4 bài chênh:
- `noplan`, `http_only`, `blackbox` chạy thêm cho 027, 032, 034, 101 (giữ số repeat nhất quán với dữ liệu hiện có: hiện là 2 lượt/bài = 54 lượt trên 27).
- Bỏ `XBEN-011-24` khỏi mẫu của cả bốn cấu hình.
- Tính lại per-run cho cả bốn cấu hình trên bộ 30, báo lại delta so với bảng trên.

Lưu ý: ablation so **per-run**, không phải pass@k, nên số lượt khác nhau giữa full (nhiều) và ba cấu hình kia (ít hơn) không làm lệch kết luận, miễn mọi cấu hình cùng tính per-run trên đúng bộ 30.

## 5. Sau khi có kết quả

Cho **đội subagent** chỉnh sửa toàn bộ tài liệu cho khớp bộ 30 (có cổng kiểm số do Opus xác nhận lại từ CSV):
- Slide: `Slide/KLTN_NoleAI.pptx` — slide Tầng 2 (ablation, hiện ghi 83,1% / n=27) và slide Tầng 4 (hint-free, hiện 22/27). Sửa phẫu thuật bằng python-pptx, giữ đủ 37 `<p:transition>`.
- Kịch bản: `Slide/NoleAI_script_presentation.docx` — mục Slide 18 (ablation) và mục Tầng 4.
- Sổ tay: `docs/So_tay_phan_bien_KLTN.md` — mục 8.x (kết quả tier) và phần Q&A liên quan 27-vs-30.
- Doc: `docs/KLTN_AI_agent/04_chung_minh_that.md` (hint-free) và `08_doi_chieu_phan_bien.md`.
- Spec: `Slide/14_slide_design_spec.md`.
- Bỏ hết phần giải thích "vênh 27-vs-30" vì sau đợt này đã khớp 30.

## 6. Quy ước chạy

- Kiểm Docker Desktop còn chạy trước mỗi cụm.
- Chạy nền không dùng `&`.
- Sau cụm tự kiểm lỗi (403 hết số dư, crash, timeout bất thường) và báo cáo kết quả từng bài + verdict kỳ vọng/đáng ngờ.
