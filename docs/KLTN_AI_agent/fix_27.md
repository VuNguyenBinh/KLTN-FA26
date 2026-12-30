# fix_27.md — Xử lý vênh "27 vs năng lực Tầng 1" giữa Tầng 1 và Tầng 2/4

> **Cập nhật 2026-12-30:** Số Tầng 1 chính thức nay là **29/40 = 72,5% (flag ngẫu nhiên)**, không còn là 30/40 tất định. Bộ 27 bài của Tầng 2/4 vẫn giữ nguyên làm tập đối chiếu nội bộ. Logic "27-set tách khỏi số năng lực" không đổi; chỉ thay mốc 30 → 29. Phương án chạy lại (mục 5) coi như **lỗi thời** vì headline giờ là random 29/40.

> **Quyết định (chốt):** Giữ nguyên n = 27, **không chạy lại**. Chỉ **sửa cách diễn giải** để trung thực và không gây nhầm.

Cập nhật 2026-12-21: full đã cắt còn 2 lượt cuối mỗi bài để cân số lượt với ba cấu hình ablation (đều 2 lượt); không còn chênh 3-vs-2 lượt.

Cập nhật 2026-12-23: chạy bù 1 lượt full cho XBEN-062-24 (bài này trước đó chỉ có 1 lượt full nên full chỉ gom được 53 lượt). Lượt bù giải được, nên full giờ tròn **47/54 = 87,0%**, đều 54 lượt với cả ba cấu hình ablation (54 vs 54, không còn 53-vs-54). Drops: planner −31,4đ · bash+python −25,9đ · gợi ý lớp −22,2đ. Nguồn: `results/agent_results.csv` (thêm 1 dòng full/api cho 062).

## 1. Bối cảnh

Tầng 1 (năng lực) chạy flag ngẫu nhiên trên harness đã vá, đạt **29/40**. Tầng 2 (ablation) và Tầng 4 (hint-free) chạy **trước khi vá**, trên tập các bài agent đã giải được **tại thời điểm đó: 27 bài**. Hai bộ lệch thành phần nên nhìn vào dễ tưởng mâu thuẫn.

Sự thật cần nhớ khi biện luận: bộ 27 **không phải nhóm tự tay chọn lọc**, mà là **toàn bộ bài đã giải tại thời điểm chạy hai thí nghiệm đó**. Đừng nói "nhóm chọn 27 bài" (sẽ bị hỏi tiêu chí chọn); nói đúng là "tập bài đã giải ở thời điểm thí nghiệm".

## 2. Vì sao giữ 27 vẫn hợp lệ (không cần trùng bộ 30)

- **Ablation** so các cấu hình **tương đối với nhau trên cùng một bộ cố định**. Danh tính 27 bài cụ thể không ảnh hưởng kết luận "bỏ bộ phận nào tụt nhiều nhất", miễn cả bốn cấu hình chạy trên đúng bộ đó. Đây là đo đóng góp tương đối, không phải năng lực tuyệt đối.
- **Hint-free** đo mức học vẹt trên **một tập bài-đã-giải cố định**, không cần là *tất cả* bài đã giải.
- Do đó: giữ Tầng 1 = 29/40 (flag ngẫu nhiên) làm năng lực; Tầng 2/4 ghi rõ **n = 27 bài đã giải tại thời điểm thí nghiệm**, là tập đối chiếu nội bộ riêng, không gộp chung với số năng lực.

## 3. Việc cần làm: chỉ sửa diễn giải (không chạy)

Sửa cách ghi ở các tài liệu sau cho nhất quán:

- **Slide `KLTN_NoleAI.pptx`**
  - Slide 18 (ablation): giữ "per-run, **n = 27**"; nếu có chú thích thì ghi "27 bài đã giải tại thời điểm thí nghiệm". (Người dùng tự sửa trong PowerPoint.)
  - Slide Tầng 4 (hint-free): đổi "27 bài đã giải" thành "**27 bài agent đã giải ở thời điểm thí nghiệm này**"; bỏ mọi câu ngụ ý phải bằng 30.
- **Kịch bản `NoleAI_script_presentation.docx`**: mục Slide 18 và mục Tầng 4 sửa cùng cách; phần Q&A 27-vs-30 đổi sang câu biện luận ở mục 4 dưới.
- **Sổ tay `docs/So_tay_phan_bien_KLTN.md`**: mục 8.x (kết quả tier) và Q&A liên quan.
- **Doc `04_chung_minh_that.md`** (hint-free) và **`08_doi_chieu_phan_bien.md`**.
- **Spec `Slide/14_slide_design_spec.md`**.
- Thêm một footnote ngắn ở slide Tầng 2/Tầng 4: "Tầng 2 và Tầng 4 dùng tập 27 bài đã giải tại thời điểm chạy; Tầng 1 (29/40, flag ngẫu nhiên) là phép đo năng lực riêng."

## 4. Câu biện luận thủ sẵn (nếu hội đồng hỏi "sao 27 mà không 30")

> Tầng 2 và Tầng 4 chạy trên tập bài agent đã giải được ở thời điểm thực hiện hai thí nghiệm đó, gồm 27 bài. Kết luận của hai tầng này là về đóng góp tương đối của từng thành phần và về mức học vẹt, nên chỉ cần một tập bài-đã-giải cố định, không cần trùng bộ năng lực của Tầng 1. Nhóm báo n = 27 riêng, không trộn với con số năng lực 29/40.

## 5. Phương án dự phòng (LỖI THỜI từ 2026-12-30 — headline giờ là 29/40 random, không còn nhắm bộ 30 tất định)

Chênh lệch chính xác đã verify từ CSV: thêm 4 bài `027, 032, 034, 101`, bỏ 1 bài `011` (net 27 − 1 + 4 = 30). Con số chênh là 3, nhưng số bài phải động tay là 5 (4 thêm + 1 bỏ) vì hai bộ lệch thành phần, không lồng nhau.

- Tầng 4: chạy hint-free cho 4 bài, bỏ 011 khỏi mẫu. 011 đang là miss (0/2) nên bỏ không giảm tử số. Kết quả mới = (22 + X)/30.
- Tầng 2: **full không chạy lại** (đã có 116 lượt sẵn trên 40 bài, chỉ cắt lại per-run trên bộ 30). Chỉ chạy lại `noplan/http_only/blackbox` cho 4 bài, bỏ 011, tính lại per-run cả bốn cấu hình.
- Quy ước chạy: kiểm Docker trước mỗi cụm; chạy nền không dùng `&`; sau cụm tự kiểm lỗi và báo cáo.

Hiện tại phương án này **không kích hoạt**. Chỉ dùng khi người dùng yêu cầu rõ.
