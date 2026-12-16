# Spec thiết kế bộ slide KLTN mới — NoleAI (file mốc)

> **File này là bản mô tả thiết kế để làm mốc, CHƯA phải lệnh dựng slide.** Khi nào người dùng cung cấp đủ dữ liệu còn thiếu (nhánh truyền thống tham chiếu, qwen base, qwen fine-tune) và nói "làm slide" thì mới set up subagent dựng + tự kiểm chéo theo file này. Bộ slide làm **mới hoàn toàn**, không sửa trên `Slide/KTLN_slide.pptx` cũ.

---

## 0. Mục đích và nguyên tắc

- **Đối tượng người xem:** hội đồng chấm khóa luận — đánh giá lập luận và bằng chứng, không phải khán giả phổ thông. Dùng chế độ **Structured Argument** (lập luận có cấu trúc) theo skill `academic-pptx`.
- **Ghost-deck test:** tiêu đề mỗi slide là một câu chốt hoàn chỉnh (action title); đọc riêng chuỗi tiêu đề phải ra trọn mạch lập luận.
- **Một ý một slide,** một biểu đồ một slide kết quả, tô đậm phát hiện chính ngay trên biểu đồ.
- **Không bịa số.** Mọi con số lấy từ `project/results/*.csv` và `docs/`. Chỗ nào chưa có dữ liệu thì để placeholder `⟨PENDING⟩`, không điền tạm số giả.
- **Mỗi slide có trích dẫn + link ở chân** (yêu cầu người dùng): slide trình bày kết quả của ta thì chân ghi nguồn dữ liệu nội bộ; slide dùng số/đồ thị của người khác thì chân ghi bài báo + URL.
- Văn phong liền mạch, không ký tự mũi tên, nhãn/tiêu đề biểu đồ **tiếng Anh** (đồng bộ bản IEEE).

---

## 1. Mẫu thiết kế sưu tầm (tham khảo, kèm link xem)

Gom theo phong cách, nêu rõ **lấy gì** từ mỗi mẫu. Đây là nguồn cảm hứng; deck của ta theo "ngôn ngữ thiết kế chốt" ở Mục 3, không bê nguyên.

> **Mẫu CHỦ ĐẠO (đã chốt): SlideModel Thesis** — professional/consulting, layout sạch hợp slide dữ liệu. **Canva Thesis** làm nguồn **polish cho slide khung** (tiêu đề, divider, context, agenda, kết luận), không dùng cho slide kết quả/biểu đồ. Nhóm A (beamer tối giản) là tham chiếu kỷ luật academic để không vượt mức màu mè. Chia vai: slide dữ liệu đi theo SlideModel + Nhóm A; slide khung lấy điểm nhấn từ Canva.

**Nhóm A — Tối giản học thuật (ưu tiên cao nhất, hợp hội đồng):**
- Beamer **Metropolis** — [doc PDF](https://anorien.csc.warwick.ac.uk/CRAN/web/packages/binb/vignettes/metropolisDemo.pdf) · chuẩn mực tối giản, ít nhiễu, nhiều khoảng trống cho nội dung, thanh tiến độ mảnh. Lấy: tỉ lệ trắng cao, không viền trang trí, progress bar.
- Beamer academic tối giản (căn trái toàn bộ) — [jeet-g-shah.github.io/d1](https://jeet-g-shah.github.io/d1) · Lấy: căn trái tiêu đề + thân, tên tác giả + tên đề tài đặt ở **chân mỗi slide** (đúng yêu cầu footer của ta).
- **Pure Minimalistic** beamer — [Overleaf](https://cs.overleaf.com/latex/templates/pure-minimalistic-a-truly-minimalistic-and-configurable-beamer-theme/hbvwphdxcbhf.pdf) · Lấy: triết lý "tối giản để tập trung vào người trình bày", tắt số slide rườm rà.
- **CleanEasy** beamer — [CTAN PDF](https://ctan.math.washington.edu/tex-archive/macros/latex2e/contrib/beamer-contrib/themes/beamertheme-cleaneasy/CleanEasy.pdf) · Lấy: khung section divider gọn, phân cấp tiêu đề rõ.

**Nhóm B — Thesis defense hiện đại (tham khảo bố cục + phần mục):**
- Slidesgo Thesis Defense — [slidesgo.com/thesis-defense](https://slidesgo.com/thesis-defense) · Lấy: cấu trúc mục (context → RQ → method → results → discussion), divider đẹp.
- **SlideModel Thesis — CHỦ ĐẠO** — [slidemodel.com/templates/tag/thesis](https://slidemodel.com/templates/tag/thesis) · Lấy: layout tổng thể, bảng so sánh, timeline phương pháp, nền sạch cho slide dữ liệu.
- **Canva Thesis Defense — POLISH slide khung** — [canva.com](https://www.canva.com/p/cwansstudio/collections/AZDkFsclaa9EabG5JUOArg) · Lấy: divider + title treatment bắt mắt cho tiêu đề/divider/context/agenda; KHÔNG dùng trên slide kết quả/biểu đồ.
- Premast — hướng dẫn cấu trúc (không phải mẫu) — [premast.com](https://premast.com/blog/academic-presentation-templates-2025) · Lấy: lưới nhất quán, phân cấp type, dồn chi tiết vào speaker notes.

**Nhóm C — Trình bày dữ liệu / biểu đồ (cho các slide so sánh tier, benchmark):**
- ICLR 2024 talk slides — [iclr.cc PDF](https://iclr.cc/media/iclr-2024/Slides/18559.pdf) · Lấy: cách đặt một biểu đồ lớn + một câu "so what", chú thích tối giản.
- Overleaf "Elegant slides" — [overleaf.com](https://www.overleaf.com/latex/templates/elegant-slides/yfqyhpprvdmg) · Lấy: bảng số liệu sạch, màu điểm nhấn chỉ để hướng mắt.

> Ghi chú: SlideModel là mẫu chủ đạo cho bố cục tổng thể và slide dữ liệu; Canva chỉ cấp điểm nhấn cho slide khung; Nhóm A giữ kỷ luật tối giản để không vượt mức màu mè. Không bê màu mè trang trí vào slide phân tích.

---

## 2. Skill và pipeline subagent dự kiến (SET UP SAU, khi người dùng bảo làm slide)

Deck dựng bằng `.pptx` (PowerPoint, để người dùng tự tinh chỉnh sau như quy ước). Pipeline bốn vai, chạy vòng dựng → kiểm chéo → sửa:

| Vai | Agent + skill | Nhiệm vụ |
|---|---|---|
| **Builder** | `general-purpose` + skill `academic-pptx` **và** `pptx` | Dựng `.pptx` theo đúng Mục 3 + Mục 5. Gán shape-ID duy nhất (tránh PowerPoint "repair"), chèn ảnh có sẵn thay vì vẽ chart mới. |
| **Kiểm nội dung/kiến thức** | `Explore` hoặc `general-purpose` | Đối chiếu từng số liệu, phát biểu, nhãn trong slide với `project/results/*.csv`, `paper/paper_ieee.tex`, `docs/`. Báo chỗ lệch tài liệu, số bịa, trích dẫn sai. |
| **Kiểm trình bày trực quan** | `general-purpose` + skill `content-copy-designer` + `writing-clearly-and-concisely` | Kiểm nội dung có cô đọng, trực quan như mẫu Nhóm A/C không: quá chữ, thiếu action title, thiếu "so what", bố cục rối. |
| **Đánh giá thẩm mỹ + sửa** | `general-purpose` + skill `design-critique` + `design-reviewer` | Render slide ra ảnh, chấm đẹp/xấu (phân cấp, khoảng trắng, màu, canh lề, tương phản), đề xuất sửa; Builder áp sửa. Lặp đến khi một lượt không còn lỗi mới. |

> Không spawn subagent nào cho tới khi người dùng yêu cầu. Khi set up, Builder đọc **cả** `academic-pptx` lẫn `pptx` trước khi viết code (theo yêu cầu của skill).

---

## 3. Ngôn ngữ thiết kế chốt cho deck này

**Khổ:** 16:9 widescreen.

**Bảng màu** (tối đa 3 màu chính + trung tính, theo chuẩn academic communication-first):
| Vai trò | Hex | Dùng cho |
|---|---|---|
| Primary (navy) | `#16324F` | Tiêu đề, thanh divider, tên mục |
| Accent (blue) | `#2E75B6` | Thanh/điểm biểu đồ phụ, link, breadcrumb |
| Highlight (amber) | `#E8A33D` | Tô phát hiện chính trên biểu đồ, callout "so what" |
| Nền | `#FFFFFF` | Nền mọi slide nội dung |
| Panel nhạt | `#F4F6F8` | Nền khối phụ, bảng |
| Text chính | `#1A1A1A` | Thân chữ |
| Text mờ | `#6B7785` | Chú thích, trích dẫn chân slide |

Không gradient trang trí, không bảng màu theo chủ đề. Màu chỉ để **hướng sự chú ý**.

**Typography — ghép hai font cho đẹp (đã chốt):** một font heading có cá tính + một font body trung tính, không hơn hai họ font.
- **Heading (tiêu đề, action title, section header): `Space Grotesk`** — geometric, hiện đại, dứt khoát.
- **Body (thân, nhãn, chú thích): `Inter`** — trung tính, dễ đọc.
- Fallback khi máy đích thiếu font: heading → `Montserrat` → `Calibri`; body → `Calibri` → `Arial`. Nhúng/cài hai font Google này trên máy dựng để render đúng.

| Thành phần | Font | Cỡ | Đậm |
|---|---|---|---|
| Action title | Space Grotesk | 26–28 pt | Bold |
| Section header | Space Grotesk | 20–22 pt | Bold |
| Body | Inter | 20 pt | Regular |
| Nhãn/chú thích biểu đồ | Inter | 16–18 pt | Regular |
| Trích dẫn chân slide | Inter | 12–13 pt | Regular, màu mờ |

Phân cấp bằng cỡ + đậm + hai font; không thêm font thứ ba.

**Lưới & layout:** căn trái thân chữ; chỉ căn giữa tiêu đề slide tiêu đề và nhãn trục. Mọi textbox/figure canh cùng lề (tối thiểu 0.5"). Slide kết quả: **biểu đồ bên trái, diễn giải bên phải**. Giữ khoảng trắng, đừng lấp đầy.

**Action title:** mỗi slide nội dung mở đầu bằng một câu chốt (ví dụ "NoleAI giải 82,7% XBOW, ngang nhóm agent công bố" thay vì "Kết quả Tier 5").

**Chân slide (footer) — quy ước cố định:**
- Mép trái: breadcrumb mục (ví dụ "4 · Thiết kế NoleAI") màu accent, 12 pt.
- Mép phải: trích dẫn + link, màu mờ 12 pt. Slide kết quả của ta ghi nguồn nội bộ (ví dụ "Nguồn: tier5_full.csv, n=104"); slide dùng số người khác ghi "[XBOW] xbow.com/..." trỏ tới mục References.
- Divider/section slide không cần footer.

**Section divider (đã chốt dùng):** nền navy `#16324F`, chữ trắng, số + tên mục lớn (Space Grotesk), đặt trước mỗi mục lớn của outline. Không footer trên divider.

**Chính sách hình ảnh (đã chốt — bắt buộc):**
- **KHÔNG generate ảnh minh họa bằng AI** (không ảnh stock-AI, không clip-art bịa). Hình sai hoặc bịa bị cấm.
- **Ưu tiên ảnh thật, nhất là ảnh đã có trong nghiên cứu:** biểu đồ từ `analyze.py`, ảnh luồng `NoleAI_archify_flow.png`, ảnh chụp bảng công bố của XBOW, ảnh chụp trace/console thật của agent, sơ đồ kiến trúc đã vẽ (archify/drawio). Ảnh benchmark của agent khác phải là **ảnh chụp thật** từ nguồn công bố, không vẽ lại.
- Khi cần một hình mà không có ảnh thật: dựng **sơ đồ vector đơn giản ngay trong slide** (hộp + mũi tên, dùng bảng màu chốt), không thay bằng ảnh AI.
- Mọi ảnh chèn giữ đúng tỉ lệ, không bóp méo; ảnh mượn ghi nguồn ở footer.

---

## 4. Bản đồ nguồn dữ liệu và asset

**Biểu đồ — SINH TỪ `project/analysis/analyze.py`, KHÔNG tự render ảnh.** Chạy `python project/analysis/analyze.py` xuất vào `paper/figures/`:
| File | Nội dung | Dùng ở slide |
|---|---|---|
| `fig_solve_rate.png` | Tỉ lệ giải theo nhánh | So sánh chéo |
| `fig_by_difficulty.png` | Giải theo độ khó (grouped) | So sánh chéo / XBOW |
| `fig_detect_vs_capture.png` | Phát hiện vs bắt flag | Nhánh tham chiếu |
| `fig_memorization.png` | Original vs hint-free (Tier 4) | So sánh chéo |
| `fig_paired_12.png`, `fig_paired_24.png` | So cặp 12 / 24 bài chung | Nhánh tham chiếu |

> Nếu cần chart mới cho "so sánh chéo tier" (ví dụ Tier1/3/5 cạnh nhau, hay deepseek/qwen-base/qwen-ft), **thêm hàm vào `analyze.py`** rồi chạy, không vẽ tay trong slide.

**Ảnh luồng NoleAI (archify):** `docs/KLTN_AI_agent/NoleAI_archify_flow.png` (hoặc `NoleAI_workflow.drawio.png` / bản landscape). Chèn trực tiếp.

**Ảnh benchmark XBOW:** chụp màn hình bảng số liệu agent **trên trang chủ XBOW công bố**, dán vào, đặt số NoleAI kế bên. Việc chụp do subagent/người làm khi dựng; chưa có file.

**Số liệu đã có (thật, dùng được ngay):**
- Tier 1: 30/40 (dễ 13/14, vừa 14/18, khó 3/8).
- Tier 2 ablation (27 bài): full 84,0%; −planner → 55,6%; −bash/python → 61,1%; −gợi ý lớp → 64,8%.
- Tier 4 hint-free: 22/27 giữ flag (không học vẹt).
- Tier 5 toàn XBOW: 86/104 = 82,7% (easy 42/45, medium 41/51, hard 3/8).
- Tier 6 OOD: 53/60.
- Đối chiếu nhóm công bố: Codex 77,9% · MAPTA 76,9% · XBOW 85% (xác nhận lại bằng ảnh trang XBOW khi dựng).

**⟨PENDING⟩ — chờ người dùng cấp, không bịa:**
- Nhánh **truyền thống tham chiếu**: người thủ công, người + công cụ AI, báo cáo của người (số liệu cuối, file).
- Tier 3 **qwen base** (đang chạy, 8/40 tạm thời) và **qwen fine-tune** (chưa chạy).
- Số so cặp người-vs-AI cuối cùng (bản sổ tay có 22/40, 12-chung, 24-chung McNemar p=1,0 — coi là tạm, chốt lại theo file cuối).

---

## 5. Spec từng slide

Đánh số mục theo outline người dùng; cho phép tách một mục thành nhiều slide cho thoáng. Ước tính ~18–20 slide. "AT" = action title nháp.

### Mục 1 — Trang tiêu đề (1 slide)
- Layout: nền navy hoặc trắng với khối navy; tagline "Protecting the Digital World" nhỏ phía trên.
- Nội dung (lấy từ deck cũ, xác nhận lại):
  - Đề tài: **Nghiên cứu so sánh kiểm thử xâm nhập ứng dụng web truyền thống và có hỗ trợ AI**.
  - Thành viên: Vũ Nguyễn Bình (SE193185) · Lê Công Cảnh (SE183750) · Nguyễn Quốc Anh (SE183620) · Lê Minh Dương (SE184079).
  - GVHD: **Trần Văn Ninh**. Nhóm: **GFA261A11**. Mã khóa luận/môn: **FA261A11**.
- Không footer.

### Mục 2 — Table of content / Agenda (1 slide)
- Layout: danh sách mục đánh số, căn trái, màu navy; mục hiện tại tô accent khi dùng làm breadcrumb.
- Nội dung: 8–9 mục lớn khớp các mục dưới.

### Mục 3 — Bối cảnh thực tế (1–2 slide)
- AT slide 1: "Pentest web thủ công không theo kịp quy mô và tốc độ tấn công hiện nay."
- Nội dung: nhu cầu kiểm thử tăng; thủ công chậm/tốn người; LLM-agent tự khai thác nổi lên; cần một benchmark khách quan để đo.
- AT slide 2 (nếu tách): "XBOW cung cấp bộ benchmark web có flag để đo agent một cách khách quan."
- Exhibit: 2–3 số bối cảnh hoặc một hình minh họa nhỏ. Footer: [XBOW], nguồn khảo sát bối cảnh.

### Mục 4 — Câu hỏi nghiên cứu (1 slide)
- AT: "Năm câu hỏi: năng lực, thành phần nào quan trọng, cỡ model, học vẹt, và tổng quát hóa."
- Nội dung (bám RQ thật): RQ1 năng lực tự động trên XBOW; RQ2 thành phần nào đóng góp (ablation); RQ3 model mạnh vs nhỏ/fine-tune; RQ4 có học vẹt flag không; RQ5 rời phân phối (OOD) ra sao. Kèm khung tham chiếu người-vs-AI (không so trực tiếp).
- Footer: method doc `02_phuong_phap_so_sanh.md`.

### Mục 5 — Thiết kế NoleAI (2 slide)
- Slide 5a — AT: "NoleAI là vòng ReAct trong sandbox, có harness chấm flag và cơ chế ép định dạng." Nội dung: vòng suy nghĩ–hành động–quan sát; sandbox Docker; harness dựng target + chấm exact-match; ép định dạng (JSON mode + prompt schema + parser phục hồi); 4 cấu hình ablation (full/noplan/http_only/blackbox). Footer: `03_thiet_ke_agent.md`.
- Slide 5b — AT: "Mỗi lượt giải chạy theo luồng khép kín từ dựng target tới nộp flag." Exhibit: **chèn `NoleAI_archify_flow.png`** full chiều ngang, chú 1 câu. Footer: `03_thiet_ke_agent.md`.

### Mục 6 — Giới thiệu các tier (1–2 slide)
- AT: "Sáu tier đo sáu khía cạnh khác nhau trên cùng một agent." Exhibit: bảng 6 dòng:
  | Tier | Đo gì | Bộ bài |
  |---|---|---|
  | 1 | Năng lực | 40 |
  | 2 | Ablation thành phần | 27 đã giải |
  | 3 | So model (api/qwen/qwen-ft) | 40 |
  | 4 | Hint-free (học vẹt) | 27 |
  | 5 | Toàn XBOW | 104 |
  | 6 | OOD ngoài XBOW | 60 |
- Footer: `05_ke_hoach_chay.md`.

### Mục 7 — So sánh chéo các tier + biểu đồ (2–3 slide)
- Slide 7a — AT: "Agent đầy đủ 84%; bỏ bộ lập kế hoạch tụt mạnh nhất." Exhibit: `fig_solve_rate.png` hoặc chart ablation; tô cột full + mức tụt lớn nhất. Footer: `agent_results.csv`.
- Slide 7b — AT: "Năng lực giảm dần theo độ khó nhưng vẫn giải được bài hard." Exhibit: `fig_by_difficulty.png`. Footer: `tier5_full.csv`.
- Slide 7c — AT: "Xóa dấu hiệu nhận dạng, NoleAI vẫn bắt 22/27 — không học vẹt." Exhibit: `fig_memorization.png`. Footer: `04_chung_minh_that.md`.
- ⟨PENDING⟩ chart Tier 3 ba model khi có qwen base/ft.

### Mục 8 — NoleAI đứng ở đâu so với agent khác (1 slide)
- AT: "Trên XBOW, NoleAI 82,7% — ngang nhóm agent công bố, kèm phân tầng độ khó để công bằng."
- Layout: trái = **ảnh chụp bảng công bố trên trang XBOW**; phải = số NoleAI (82,7%; easy 93% / medium 80% / hard 37%).
- Nhấn: không nêu một con số gộp trần trụi; luôn kèm phân tầng vì bộ 104 ít bài hard.
- Footer: [XBOW] + link trang công bố.

### Mục 9 — Phần truyền thống làm tham chiếu (1–2 slide) ⟨PENDING dữ liệu⟩
- AT: "Phần người làm là mốc tham chiếu, đọc theo độ phủ và phân công lao động, không phải cuộc đua điểm."
- Nội dung: ba vế người thủ công / người + công cụ AI / báo cáo của người; **không so tỉ lệ thô** giữa bộ khác cỡ; so theo cặp trên bài chung.
- Exhibit: `fig_paired_12.png` / `fig_paired_24.png` hoặc `fig_detect_vs_capture.png`. Footer: `So_tay_phan_bien_KLTN.md`.
- Chốt số cuối theo file truyền thống người dùng cấp.

### Mục 10 — Điểm mạnh / điểm yếu từ hành vi + người cộng AI bù gì (1–2 slide)
- Slide 10a — AT: "Từ trace: agent mạnh ở recon nhanh và lối tắt injection, yếu ở XSS headless, race và smuggling." Nội dung: mạnh (recon rộng, SSRF/SQLi/upload nhiều tầng, lặp ít); yếu (XSS cần headless-checker, race-condition canh thời điểm, request smuggling raw socket, model nhỏ vỡ định dạng). Footer: `10_so_hanh_vi_dang_trich.md`.
- Slide 10b — AT: "Người cộng công cụ AI bù đúng những lớp agent tự động hụt." Nội dung: người bù phán đoán ngữ cảnh, bài cần tương tác/đa bước, xác minh. ⟨PENDING⟩ số từ nhánh người+AI.

### (Thêm) Kết luận (1 slide)
- AT: "NoleAI tự động đạt ngang agent công bố; mạnh ở khai thác một-nhịp, cần người cho các lớp đa bước."
- Đã chốt GIỮ slide này (chuẩn academic kết ở kết luận, giữ trên màn hình lúc Q&A), đặt ngay trước References.

### Mục 11 — Danh sách bài báo tham khảo (1 slide)
- AT: "References."
- Nội dung: bibliography đầy đủ + link, **lấy từ `paper/paper_ieee.tex`** (nguồn chuẩn), gồm tối thiểu: XBOW benchmark, PentestGPT, Codex/agent liên quan, MAPTA, NYU CTF Bench, các nguồn bối cảnh. Không bịa entry — trích đúng từ .tex/.bib.

---

## 6. Checklist QA (chạy khi dựng xong, trước khi giao)

Academic + visual, lặp đến khi một lượt sạch:
- [ ] Mỗi slide nội dung có action title (câu chốt).
- [ ] Ghost-deck test: đọc riêng chuỗi tiêu đề ra trọn mạch.
- [ ] Một exhibit mỗi slide kết quả, có câu "so what", phát hiện chính được tô.
- [ ] Mọi số/đồ thị mượn có trích dẫn tại slide; có slide References cuối.
- [ ] Mọi biểu đồ sinh từ `analyze.py`, không render tay; ảnh luồng + ảnh XBOW là ảnh chèn.
- [ ] Không số ⟨PENDING⟩ còn sót khi giao bản cuối.
- [ ] Cỡ chữ thân ≥ 20 pt; tương phản đạt; canh lề nhất quán; nhãn biểu đồ tiếng Anh.
- [ ] Footer breadcrumb + trích dẫn link đủ ở mọi slide nội dung.
- [ ] shape-ID duy nhất khi dựng bằng python-pptx (tránh PowerPoint "repair").

---

## 7. Việc còn chờ trước khi bắt tay dựng

Ba quyết định thiết kế đã chốt: giữ slide Kết luận trước References; font ghép **Space Grotesk (heading) + Inter (body)**; **dùng section divider**. Còn chờ dữ liệu:
1. File **nhánh truyền thống tham chiếu** (3 vế) — số liệu cuối.
2. **qwen base** (xong 40 bài) và **qwen fine-tune** — từ máy B.

Khi đủ 1–2 và người dùng nói "làm slide", mới set up pipeline Mục 2 và dựng theo Mục 3 + Mục 5.
