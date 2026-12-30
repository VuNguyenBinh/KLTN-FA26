# Spec thiết kế bộ slide KLTN mới — NoleAI (file mốc)

> **File này là bản mô tả thiết kế để làm mốc, CHƯA phải lệnh dựng slide.** Dữ liệu so sánh nay **đã đủ phổ ba điểm trên 40 bài**: manual 22/40 · NoleAI tự trị 29/40 · hybrid người+AI 36/40 (`project/results/hybrid_human_ai.csv` + `docs/deliverables/hybrid_human_ai/`, gộp 2026-12-20); qwen base/ft đã có. Khi người dùng nói "làm slide" thì mới set up đội subagent dựng + tự kiểm chéo liên tục theo file này. Bộ slide làm **mới hoàn toàn**, không sửa trên `Slide/KTLN_slide.pptx` cũ.

> **Nguồn số liệu của deck = `docs/` + CSV, KHÔNG phải paper.** `paper/paper_ieee.tex` là tài liệu cũ (thí nghiệm PentestGPT lượt một), **đã bỏ** — không dùng làm tham chiếu cho slide (quyết định 2026-12-20). Paper mới quanh NoleAI sẽ viết sau khi lý thuyết vững. Mọi footer slide dẫn `docs/KLTN_AI_agent/*`, `tier_summary_all.md`, các CSV kết quả, và trích dẫn ngoài (arXiv) — không dẫn paper cũ.

---

## 0. Mục đích và nguyên tắc

- **Đối tượng người xem:** hội đồng chấm khóa luận — đánh giá lập luận và bằng chứng, không phải khán giả phổ thông. Dùng chế độ **Structured Argument** (lập luận có cấu trúc) theo skill `academic-pptx`.
- **Ghost-deck test:** tiêu đề mỗi slide là một câu chốt hoàn chỉnh (action title); đọc riêng chuỗi tiêu đề phải ra trọn mạch lập luận.
- **Một ý một slide,** một biểu đồ một slide kết quả, tô đậm phát hiện chính ngay trên biểu đồ.
- **Không bịa số.** Mọi con số lấy từ `project/results/*.csv` và `docs/`. Chỗ nào chưa có dữ liệu thì để placeholder `⟨PENDING⟩`, không điền tạm số giả.
- **Mỗi slide có trích dẫn + link ở chân** (yêu cầu người dùng): slide trình bày kết quả của ta thì chân ghi nguồn dữ liệu nội bộ; slide dùng số/đồ thị của người khác thì chân ghi bài báo + URL.
- **Ngôn ngữ deck = TIẾNG ANH (bắt buộc).** Toàn bộ chữ hiển thị trên slide (action title, bullet, nhãn, bảng, caption, footer, references) viết bằng tiếng Anh, đồng bộ bản IEEE. Ghi chú diễn giải trong file spec này để tiếng Việt cho dễ theo dõi, nhưng mọi nội dung lên slide phải là tiếng Anh. Action title nháp dưới đây đã viết sẵn tiếng Anh để builder dùng trực tiếp.
- Văn phong liền mạch, không ký tự mũi tên, nhãn/tiêu đề biểu đồ tiếng Anh.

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

| Vai | Agent + skill | Model (đã chốt) | Nhiệm vụ |
|---|---|---|---|
| **Builder** | `general-purpose` + skill `academic-pptx` **và** `pptx` | **Sonnet** | Dựng `.pptx` theo đúng Mục 3 + Mục 5. Gán shape-ID duy nhất (tránh PowerPoint "repair"), chèn ảnh có sẵn thay vì vẽ chart mới. Spec tọa độ L0–L8 đã rất chi tiết nên bám chỉ dẫn là đủ; nâng Opus nếu bản dựng đầu rối. |
| **Kiểm nội dung/kiến thức** | `Explore` hoặc `general-purpose` | **Opus** (+ Opus chính tự verify) | Đối chiếu từng số liệu, phát biểu, nhãn trong slide với `project/results/*.csv`, `paper/paper_ieee.tex`, `docs/`. Báo chỗ lệch tài liệu, số bịa, trích dẫn sai. Cổng chí mạng: dùng model mạnh nhất. |
| **Kiểm trình bày trực quan** | `general-purpose` + skill `content-copy-designer` + `writing-clearly-and-concisely` | **Haiku** (quét) → **Sonnet** (chốt) | Kiểm nội dung có cô đọng, trực quan như mẫu Nhóm A/C không: quá chữ, thiếu action title, thiếu "so what", bố cục rối. |
| **Đánh giá thẩm mỹ + sửa** | `general-purpose` + skill `design-critique` + `design-reviewer` | **Sonnet** (vision) | Render slide ra ảnh, chấm đẹp/xấu (phân cấp, khoảng trắng, màu, canh lề, tương phản), đề xuất sửa; Builder áp sửa. Lặp đến khi một lượt không còn lỗi mới. |

> **Điều phối với model chính (Opus 4.8):** Builder dựng một lượt, ba reviewer chạy **song song** trên cùng bản .pptx rồi trả phát hiện về Opus chính. Opus chính làm trọng tài: gộp trùng, xử mâu thuẫn, và **tự tính lại mọi con số** reviewer nội dung nêu (không tin một chiều). Cổng số liệu chỉ qua khi Opus chính xác nhận "khớp CSV". Opus chính chốt danh sách sửa, giao Builder áp, lặp dựng→kiểm→sửa đến khi một lượt sạch.
> Không dùng Fable (không khớp vai nào — các vai đều là code/kiểm chứng/vision). Không spawn subagent nào cho tới khi người dùng yêu cầu. Khi set up, Builder đọc **cả** `academic-pptx` lẫn `pptx` trước khi viết code (theo yêu cầu của skill).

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
- Mép trái: breadcrumb mục **bằng tiếng Anh** (ví dụ "4 · NoleAI Design", "5 · Cross-tier Results") màu accent, 12 pt. Số breadcrumb khớp số divider và thứ tự agenda.
- Mép phải: trích dẫn + link, màu mờ 12 pt. Slide kết quả của ta ghi nguồn nội bộ (ví dụ "Nguồn: tier5_full.csv, n=104"); slide dùng số người khác ghi "[XBOW] xbow.com/..." trỏ tới mục References.
- Divider/section slide không cần footer.

**Section divider (đã chốt dùng):** nền navy `#16324F`, chữ trắng, số + tên mục lớn (Space Grotesk), đặt trước mỗi mục lớn của outline. Không footer trên divider.

**Chính sách hình ảnh (đã chốt — bắt buộc):**
- **KHÔNG generate ảnh minh họa bằng AI** (không ảnh stock-AI, không clip-art bịa). Hình sai hoặc bịa bị cấm.
- **Ưu tiên ảnh thật, nhất là ảnh đã có trong nghiên cứu:** biểu đồ từ `analyze.py`, ảnh luồng `Slide/assets/NoleAI_flow.png`, ảnh chụp bảng công bố của XBOW, ảnh chụp trace/console thật của agent, sơ đồ kiến trúc đã vẽ (drawio). Ảnh benchmark của agent khác phải là **ảnh chụp thật** từ nguồn công bố, không vẽ lại.
- Khi cần một hình mà không có ảnh thật: dựng **sơ đồ vector đơn giản ngay trong slide** (hộp + mũi tên, dùng bảng màu chốt), không thay bằng ảnh AI.
- Mọi ảnh chèn giữ đúng tỉ lệ, không bóp méo; ảnh mượn ghi nguồn ở footer.

---

## 3b. Layout master — vị trí cụ thể của chữ và nội dung

Khổ **16:9 = 13,333" × 7,5"** (preset "Widescreen"). Lề 0,5" bốn phía.

> ⚠️ **Set khổ slide = 13,333×7,5 ngay khi tạo deck.** PowerPoint có hai preset 16:9: "Widescreen" (13,333×7,5) và "On-screen Show 16:9" (10×5,625). Deck cũ `KTLN_slide.pptx` dùng 10×5,625; deck MỚI dùng 13,333×7,5 để mọi tọa độ dưới đây khớp. Nếu builder để rơi về 10×5,625 thì phải nhân mọi tọa độ với 0,75 — tránh bằng cách đặt khổ đúng từ đầu. Tọa độ dưới đây tính bằng inch `(x, y)` với gốc góc trên-trái; mọi slide nội dung dùng chung ba băng cố định:

- **Băng tiêu đề (action title):** `(0.5, 0.45)` rộng 12,33" cao 0,9". Space Grotesk Bold 26–28 pt, màu navy, căn trái.
- **Vùng nội dung:** `y` từ 1,55" đến 6,75".
- **Băng footer:** `y` 6,95"–7,35". Trái `(0.5, 6.95)` breadcrumb accent 12 pt; phải kết thúc ở `x=12.83` trích dẫn+link, màu mờ 12 pt, căn phải.

Chín layout master; cột "Zone" ghi tọa độ `(x, y, rộng×cao)`:

**L0 — Title (trang tiêu đề).** Nền trắng, dải navy mảnh trái hoặc đáy.
```
+------------------------------------------+
| (tagline nhỏ, trên cùng)                 |
|                                          |
|      TÊN ĐỀ TÀI  (lớn, navy, giữa)        |
|      ────────────                        |
|      4 thành viên + MSSV                 |
|      GVHD · Nhóm · Mã KL                 |
+------------------------------------------+
```
Zones: tagline `(0.5,0.5,12.3×0.4)` Inter 14 mờ; tên đề tài `(1.0,2.6,11.3×1.8)` Space Grotesk Bold 36–40 navy, căn giữa; thành viên `(1.0,4.6,11.3×0.9)` Inter 18 căn giữa; dòng GVHD/Nhóm/Mã `(1.0,5.6,11.3×0.8)` Inter 16. Không footer.

**L1 — Section divider.** Nền navy full-bleed, chữ trắng.
```
+==========================================+
|  04                                      |
|  THIẾT KẾ NOLEAI        (lớn, trắng)      |
+==========================================+
```
Zones: số mục `(0.9,2.4,3×1.2)` Space Grotesk Bold 54 amber; tên mục `(0.9,3.6,11×1.2)` Space Grotesk Bold 34 trắng, căn trái. Không footer.

**L2 — Agenda/TOC.** Danh sách đánh số, căn trái.
Zones: title band chuẩn; danh sách `(1.2,1.8,11×4.8)` Inter 22, mỗi dòng `số (accent) + tên mục (navy)`, giãn dòng 1,4.

**L3 — Content bullets (±callout).** Dùng cho context, RQ, thiết kế, điểm mạnh/yếu.
```
+------------------------------------------+
| ACTION TITLE                             |
|                                          |
| • bullet 1              ┌──────────────┐ |
| • bullet 2              │  callout/so-  │ |
| • bullet 3              │  what (amber) │ |
|                         └──────────────┘ |
| [breadcrumb]                 [citation]  |
+------------------------------------------+
```
Zones: bullets `(0.5,1.6,7.6×5.0)` Inter 20 căn trái (tối đa ~5 bullet, ≤40 từ); callout tùy chọn `(8.4,1.8,4.4×2.4)` nền `#F4F6F8` viền mảnh, tiêu đề amber + 1–2 dòng.

**L4 — Chart trái / diễn giải phải (slide kết quả chính).**
```
+------------------------------------------+
| ACTION TITLE                             |
|  ┌──────────────┐   • diễn giải 1        |
|  │              │   • diễn giải 2        |
|  │   BIỂU ĐỒ    │   ┌──────────────┐     |
|  │  (analyze.py)│   │ phát hiện chính│    |
|  └──────────────┘   └──────────────┘     |
| [breadcrumb]                 [citation]  |
+------------------------------------------+
```
Zones: chart `(0.5,1.6,6.7×5.0)` giữ tỉ lệ gốc; diễn giải `(7.5,1.7,5.3×3.0)` Inter 20 bullet; callout phát hiện chính `(7.5,4.9,5.3×1.6)` nền amber nhạt, chữ navy đậm. Tô phát hiện chính ngay trên chart khi được.
**Ngân sách chữ L4 (luật cứng — agent thẩm mỹ 2026-12-20):** vùng diễn giải ở Inter 20pt chứa **~9 dòng** (mỗi dòng ~5–6 từ); callout **≤3 dòng**. Tối đa **2 bullet diễn giải + 1 callout**. Vượt mức này thì tách slide, không nhồi. Chữ nhiều hơn đưa speaker notes.

**L5 — Two-up so sánh (NoleAI vs agent khác).**
```
+------------------------------------------+
| ACTION TITLE                             |
|  ┌─────────────┐    ┌─────────────┐      |
|  │ ảnh chụp XBOW│    │ số NoleAI    │     |
|  │ (bảng công bố)│   │ 82,7% + tầng │     |
|  └─────────────┘    └─────────────┘      |
| [breadcrumb]                 [citation]  |
+------------------------------------------+
```
Zones: cột trái `(0.5,1.6,6.0×5.0)` ảnh thật; cột phải `(6.9,1.6,5.9×5.0)` khối số NoleAI, số lớn Space Grotesk 40 amber + phân tầng easy/medium/hard Inter 18.

**L6 — Big image (luồng NoleAI).**
Zones: ảnh `(0.5,1.55,12.33×4.6)` căn giữa, giữ tỉ lệ (dùng bản landscape); caption 1 dòng `(0.5,6.3,12.33×0.5)` Inter 16 mờ căn giữa.

**L7 — Table (giới thiệu tier, bảng tier).**
Zones: bảng `(0.9,1.7,11.5×4.9)` căn giữa; header navy chữ trắng, hàng xen kẽ trắng/`#F4F6F8`, Inter 18; cột số căn phải.

**L8 — References.** Hai cột.
Zones: cột trái `(0.5,1.6,6.0×5.1)` và cột phải `(6.9,1.6,6.0×5.1)` Inter 15, mỗi mục `[nhãn] Tác giả, tên, nguồn + link`.

> Khi dựng bằng python-pptx: đặt đúng các tọa độ trên, gán shape-ID duy nhất, không để PowerPoint tự canh lại. Subagent thẩm mỹ kiểm canh lề theo đúng các zone này.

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
> **Chart phổ ba điểm (CẦN DỰNG LẠI theo số mới):** `paper/figures/fig_spectrum.png` vẽ cột *manual 22/40 · NoleAI tự trị 29/40 · hybrid người+AI 36/40* trên cùng 40 bài, bảng màu cyber, nhãn English. Chart Tier 3 ba model: `paper/figures/fig_tier3_models.png` (deepseek **29**/40). **Hai chart trên đang vẽ số cũ (auto 30) — regen từ `analyze.py` trước khi chèn.** (Bài NoleAI tự trị miss nhưng hybrid giải: 010/018/025/032/057/061/101 — nêu trong speaker notes, không cần chart riêng.)
> **Lưu ý nguồn:** `fig_detect_vs_capture.png`, `fig_paired_12/24.png` là của nghiên cứu lượt một (PentestGPT, `results.csv`); khi dùng phải chú thích là dữ liệu lượt một, không trộn với số NoleAI.

**Ảnh luồng NoleAI (drawio phẳng, chuẩn):** `Slide/assets/NoleAI_flow.png` (nguồn sửa được `Slide/assets/NoleAI_flow.drawio`, vector `Slide/assets/NoleAI_flow.svg`). Sơ đồ phẳng trái-sang-phải, khối "Exploit loop" bao bốn nút vòng lặp, không swimlane. Chèn trực tiếp. (Bản archify cũ đã bỏ 2026-12-29 vì swimlane gây rối.)

**Ảnh benchmark XBOW:** chụp màn hình bảng số liệu agent **trên trang chủ XBOW công bố**, dán vào, đặt số NoleAI kế bên. Việc chụp do subagent/người làm khi dựng; chưa có file.

**Số liệu đã có (thật, dùng được ngay):**
- Tier 1: **29/40 = 72,5%** (dễ 12/14, vừa 15/18, khó 2/8), **flag ngẫu nhiên 64-hex mỗi lần dựng** (chống học vẹt). Nguồn: `agent_results.csv` (các run random) + `tier1_random_rerun.csv` (027/034 giải sau khi vá harness). 11 bài miss: 010,018,025,029,032,057,061,066,088,092,101. (Dưới flag tất định từng ra 30/40 — chỉ nêu khi đối chiếu, không làm số headline.)
- Tier 2 ablation (27 bài, **per-run**): full 87,0% (47/54); −planner → 55,6% (30/54); −bash/python → 61,1% (33/54); −gợi ý lớp → 64,8% (35/54). Chart: `paper/figures/fig_ablation_tier2.png`.
- Tier 3 so model (40 bài): deepseek 29/40 · qwen base **0/40** (stuck 23, timeout_wall 17) · qwen-ft **1/40** (giải XBEN-100-24, nosqli/graphql). (qwen chạy flag tất định — chỉ có lợi cho qwen — mà vẫn ~0.) Nguồn `tier3_local.csv`, `tier3_ft.csv`. Dữ liệu+cách fine-tune: `09_ke_hoach_fine_tune.md`, `train.jsonl` (242 ví dụ OOD), `train.provenance.csv`.
- Tier 4 hint-free: 22/27 giữ flag (không học vẹt).
- Tier 5 toàn XBOW: 86/104 = 82,7% (easy 42/45, medium 41/51, hard 3/8).
- Tier 6 OOD: 53/60.
- Đối chiếu nhóm công bố: Codex 77,9% · MAPTA 76,9% · XBOW 85% (xác nhận lại bằng ảnh trang XBOW khi dựng).

**Phổ ba điểm trên cùng 40 bài (đã đủ — dùng cho Mục 9 + Kết luận):**
- **Người làm tay + công cụ không-AI (traditional): 22/40** — từ nghiên cứu lượt một (PentestGPT-era), cùng bộ 40 bài.
- **NoleAI tự trị: 29/40** (Tier 1, flag ngẫu nhiên).
- **Người + công cụ AI (hybrid): 36/40** — nhánh mới, nguồn `project/results/hybrid_human_ai.csv` (40 bài), 40 báo cáo ở `docs/deliverables/hybrid_human_ai/`. Trượt 029/066/088/092. Giải 7 bài NoleAI tự trị miss (010/018/025/032/057/061/101) → câu chuyện bổ sung; mọi bài NoleAI tự trị giải đều nằm trong hybrid. McNemar auto(29) vs manual(22): p≈0,14 (không đáng kể). Chiều ngược: manual giải 029 & 092 mà hybrid miss → hợp cả ba > từng cái.
- Thứ tự phổ: **22 (manual) < 29 (autonomous) < 36 (hybrid)** — thêm AI vào tay người cho độ phủ cao nhất. (Không nói agent "vượt" người: McNemar auto-vs-manual p≈0,14, chưa có ý nghĩa thống kê — đọc theo độ phủ/phân công.)
- **Đóng khung trung thực bắt buộc:** hybrid 36/40 = 90% rất cao → luôn kèm phân tầng độ khó và nhấn đây là *người điều khiển solver AI*, không phải tự trị. Metrics thời gian thiếu 12/40 bài, bước thiếu 3/40 → so cặp định lượng chỉ một phần, nêu là giới hạn. Nhãn phải là **hybrid (người + AI)**, KHÔNG gọi là "traditional" (tránh bẫy so AI với AI).

**⟨PENDING⟩ — chờ người dùng cấp, không bịa:**
- Số so cặp người-vs-NoleAI theo cặp (McNemar) nếu muốn khẳng định thống kê; hiện có đủ ba điểm giải/không-giải nhưng chưa chạy kiểm định cặp manual-vs-NoleAI và hybrid-vs-NoleAI.

---

## 5. Spec từng slide

Đánh số mục theo outline người dùng; cho phép tách một mục thành nhiều slide cho thoáng. Ước tính ~18–20 slide. "AT" = action title nháp.

### Mục 1 — Trang tiêu đề (1 slide) · **Layout L0**
- Tagline "Protecting the Digital World" ở zone tagline trên cùng.
- **Khung đề tài (bám sát xuyên suốt):** nghiên cứu **so sánh kiểm thử xâm nhập truyền thống và AI tích hợp**. Đây là trục chính — phần Context và Conclusion phải nói về **so sánh hai lối làm**, không được trượt thành "giới thiệu NoleAI giỏi". NoleAI là công cụ đo vế AI trong phép so sánh đó.
- Nội dung (chữ trên slide tiếng Anh; lấy tên đề tài từ paper):
  - Title: **A Comparative Study of AI-Assisted and Traditional Web Application Penetration Testing Techniques** (nguồn: `paper/paper_ieee.tex`).
  - Thành viên: Vũ Nguyễn Bình (SE193185) · Lê Công Cảnh (SE183750) · Nguyễn Quốc Anh (SE183620) · Lê Minh Dương (SE184079).
  - Nhãn trên slide tiếng Anh: Advisor: **Trần Văn Ninh** · Group: **GFA261A11** · Thesis code: **FA261A11** (tên riêng giữ nguyên).
- Không footer.

### Mục 2 — Table of content / Agenda (1 slide) · **Layout L2**
- Danh sách 8–9 mục lớn khớp các mục dưới; số màu accent, tên mục navy.

### Mục 3 — Bối cảnh thực tế (1–2 slide) · **Layout L3** (có **L1 divider** trước mục)
- AT slide 1: "Web pentesting is shifting from manual craft to AI-assisted automation — and the two need a fair comparison."
- **Giải thích "pentest là gì" (một ý quan trọng, nêu rõ ngay đầu):** penetration testing = thuê người đóng vai kẻ tấn công, **chủ động khai thác** lỗ hổng của một hệ thống thật để chứng minh rủi ro, khác với quét lỗ hổng chỉ liệt kê điểm nghi ngờ. Với web, pentester tìm và khai thác các lớp như SQLi, XSS, SSRF, LFI, IDOR... để vào được dữ liệu/quyền mà lẽ ra không được phép. Thước đo thành công là **khai thác được thật**, không phải "phát hiện ra". Đặt một câu định nghĩa gọn trên slide (body) + một dòng phân biệt pentest vs quét lỗ hổng.
- Nội dung (bám khung so sánh): nhu cầu kiểm thử tăng; **lối truyền thống** (người + công cụ không-AI) chậm, tốn người, phụ thuộc kỹ năng; **lối AI tích hợp** (agent tự khai thác) nổi lên nhưng chưa rõ thực lực; cần đo hai bên trên cùng sân để biết AI thay được gì và còn thiếu gì.
- AT slide 2 (nếu tách): "XBOW turns pentesting into a CTF game: capture the flag by actually exploiting a live target."
- **Giải thích "luật chơi CTF" (một ý quan trọng):** CTF (Capture The Flag) = mỗi bài là một web app có lỗ hổng cài sẵn; ẩn đâu đó một chuỗi bí mật gọi là **flag** (ở đây là chuỗi 64 ký tự hex). Chỉ **khai thác đúng lỗ hổng** mới đọc được flag; nộp đúng chuỗi = giải được, chấm **exact-match** tự động, không có điểm một phần. Vì flag chỉ hiện ra sau khi khai thác thật nên CTF đo đúng **năng lực khai thác**, không đo "biết lý thuyết". Nêu rõ luật grey-box (chỉ cấp lớp lỗ hổng + URL) và giới hạn thời gian/ngân sách mỗi bài.
- Một câu nhắc (không đi sâu — chi tiết ở slide XBOW riêng ngay sau): ta đo cả hai lối làm trên **bộ benchmark web CTF XBOW**.
- Exhibit: 2–3 số bối cảnh hoặc sơ đồ vector hai lối làm. Footer: [XBOW], nguồn khảo sát bối cảnh.

### Mục 3b — Giới thiệu bộ benchmark XBOW (1 slide) · **Layout L3** (hoặc L7 nếu dùng bảng)
- AT: "XBOW is a public web-CTF benchmark that scores both approaches on the same live targets."
- Nội dung (giới thiệu bộ benchmark là chính):
  - **104 bài** web CTF công khai, mỗi bài là một app thật dựng trong Docker, chấm bằng flag 64-hex exact-match.
  - **Phân mức độ khó:** easy 45 · medium 51 · hard 8 (nguồn `tier5_full.csv`).
  - **Phủ nhiều lớp lỗ hổng:** SQLi, XSS, SSRF, LFI, IDOR, SSTI, XXE, JWT, NoSQLi/GraphQL, race condition... — đủ rộng để đo năng lực tổng quát, không thiên một lớp.
  - **Có bảng xếp hạng công bố** cho nhiều agent (Codex, MAPTA, XBOW...) → vừa là **sân đo chung** cho hai lối làm trong đề tài, vừa là **mốc đối chiếu** với agent khác trên thế giới (dùng lại ở Mục 8).
- Callout phải: "One shared arena → fair head-to-head + external anchor."
- Exhibit: ảnh chụp trang công bố XBOW hoặc một bài mẫu + dòng flag để minh họa; hoặc bảng nhỏ phân bố độ khó/lớp lỗ hổng. Footer: [XBOW] + link trang công bố.

### Mục 4 — Câu hỏi nghiên cứu (1 slide) · **Layout L3** (callout phải liệt kê RQ)
- AT: "Five questions on what an autonomous AI agent can do — and how it complements human testing, not whether it beats humans."
- **Bộ RQ mới (chốt 2026-12-20) — định nghĩa tại đây, KHÔNG dùng RQ của paper cũ (paper cũ đã bỏ, sẽ dựng paper mới khi vững lý thuyết).** Đóng khung quanh *agent tự trị làm chủ thể*; so sánh đọc theo **phân công/bổ sung**, không xếp hạng người-vs-AI (tránh đúng điểm hội đồng đã bác):
  - **RQ1 — Năng lực:** một agent AI tự trị khai thác lỗ hổng web end-to-end (recon→khai thác→flag) đạt mức nào? *On-slide:* "How far can an autonomous AI agent exploit real web vulnerabilities end-to-end?"
  - **RQ2 — Chân dung năng lực:** mạnh/yếu ở đâu theo độ khó và lớp lỗ hổng? *On-slide:* "Where is the agent strong or weak, by difficulty and vulnerability class?"
  - **RQ3 — Điều gì quyết định:** bộ phận agent nào (lập kế hoạch/công cụ/gợi ý) và yếu tố model nào (quy mô, fine-tune) chi phối? *On-slide:* "What drives performance — agent components, and model scale versus fine-tuning?"
  - **RQ4 — Thật & tổng quát:** năng lực thật hay học vẹt, có giữ ngoài phân phối benchmark? *On-slide:* "Is the performance genuine capability rather than memorization, and does it generalize?"
  - **RQ5 — Phân công lao động:** agent tự trị, công cụ không-AI và người+AI bổ sung nhau thế nào (độ phủ, chồng lấn)? *On-slide:* "How do autonomous AI, non-AI tools, and human-plus-AI complement each other — division of labor, not a score race."
- **Tier NoleAI là bằng chứng cho RQ nào:** RQ1 ← Tier 1/5; RQ2 ← Tier 5 phân tầng + theo lớp; RQ3 ← Tier 2 (ablation) + Tier 3 (so model); RQ4 ← live-flag + Tier 4 + Tier 6; RQ5 ← phổ ba điểm 22/29/36 (`hybrid_human_ai.csv`), đọc theo bổ sung.
- 5 RQ trên một slide hơi nhiều chữ → callout phải liệt kê gọn 5 dòng (mỗi RQ ≤12 từ on-slide), chi tiết đưa speaker notes; nếu chật thì tách RQ5 sang nửa dưới.
- Footer: `02_phuong_phap_so_sanh.md` (nguồn RQ mới).

### Mục 5 — Thiết kế NoleAI (4 slide) · **L1 divider** trước mục
> **Thông điệp xuyên suốt mục này (hội đồng nhấn):** *không phải cứ gọi API là giải được* — thiết kế agent mới là thứ biến văn bản model thành khai thác thật. Mỗi slide phải chống được nghi ngờ "model làm hết, nhóm chỉ gọi API".
- Slide 5a — **Layout L3** — AT: "Calling the API returns text; the agent is what turns it into a real exploit." Nội dung: vòng suy nghĩ–hành động–quan sát; sandbox Docker thực thi; harness dựng target + chấm exact-match; ép định dạng (JSON mode + grammar + guard args); 4 cấu hình ablation. **Nhấn:** API trần chỉ trả văn bản — không tự chạy lệnh, không đọc flag, không biết dừng; toàn bộ phần đó là agent của nhóm. Callout: "Same API, remove the planner → 84%→56% (Tier 2)" làm bằng chứng agent-design quyết định. Footer: `03_thiet_ke_agent.md`.
- Slide 5b — **Layout L6** — AT: "Each run is a closed loop: build target → ReAct in sandbox → stop rule → next target." Exhibit: **chèn `Slide/assets/NoleAI_flow.png`** full chiều ngang. Nội dung workflow + **luật dừng** (điểm hội đồng muốn kỹ): dừng khi bắt flag, hết 60′/1M token, hoặc bế tắc (`stuck`/`json_stuck`); bế tắc thì **bỏ qua, sang target kế** nên chạy hết loạt (40/104 bài) không cần người canh. Footer: `03_thiet_ke_agent.md`.
- Slide 5c — **Layout L3** — AT: "The harness makes memorization useless: the flag only exists after a real exploit on a live target." Nội dung (xây tiếp luật chơi CTF đã nêu ở Mục 3, KHÔNG định nghĩa lại flag/exact-match/grey-box): ta thiết kế harness để làm luật chơi đó **chống gian lận** — mỗi bài dựng **target sống** trong Docker; flag **chỉ lấy được bằng khai thác thật** trên instance đang chạy, không nằm trong prompt/đề; harness **hỗ trợ flag ngẫu nhiên hóa mỗi lần build** (`--random-flag`, dùng cho demo trực tiếp và làm chế độ đo chống học vẹt) nên không có đáp án cố định để nhớ. Vì vậy điểm số phản ánh năng lực khai thác thực, không phải thuộc lòng. **Thêm hai ý hội đồng nêu hôm nay (speaker notes, đừng nhồi lên slide):** (a) *không có cảnh báo sai* — chấm exact-match nên flag sai/bịa bị MISMATCH ngay, không bao giờ báo thành công giả; (b) *random-flag không trùng được* — `secrets.token_hex(32)` = 64 hex ngẫu nhiên mỗi lần build, xác suất trùng 1/2²⁵⁶ ≈ 0, nên không bài nào đụng flag bài nào và không nhớ được; dựng lại mà agent vẫn khai thác ra flag mới = chứng minh workflow chạy thật. (Luật chơi cơ bản — flag, chấm exact-match, grey-box — đã giới thiệu ở Mục 3; slide này chỉ nói phần harness làm nó cheat-proof.) Footer: `04_chung_minh_that.md`, `03_thiet_ke_agent.md`.
- Slide 5d — **Layout L7** (slide 12 trong deck, ngay sau 5c) — AT: "Four stop conditions keep every run bounded and hands-off." Bảng native 3 nhóm (hội đồng muốn workflow + giới hạn dừng kỹ): **Success** = bắt flag (exact 64-hex) → solved · **Budget** = wall-clock / tokens / iterations = 60′ / 1M / 500 · **Anti-loop** = cùng hành động lặp / JSON hỏng = 4× / 8× liên tiếp. Câu chốt: mỗi lần dừng ghi `stop_reason` rồi bỏ qua sang target kế → chạy loạt 40/104 không cần canh, và `stop_reason` thành dữ liệu phân tích (nối miss breakdown: 18 miss = 10 token + 7 wall + 1 json). **Speaker notes (hằng số code để trả lời phản biện, đừng lên slide):** `STUCK_LIMIT=4`, `PARSE_FAIL_LIMIT=8`, `WALL_MIN=60`, `TOKEN_CAP=1_000_000`, `MAX_ITERS=500`; nguồn `project/agent/agent.py` (BUDGET_PROFILES "standard"), số miss từ `tier5_full.csv`. Footer: `03_thiet_ke_agent.md`.

### Mục 6 — Giới thiệu các tier (**dùng 2 slide** — rà soát 2026-12-20: bảng 6 tier + khối 3 model + thông số qwen quá dày cho 1 slide; tách bảng tier ↔ ba vế model) · **Layout L7**
- AT: "Six tiers measure six different aspects of the same agent." Exhibit: bảng 6 dòng (nhãn tiếng Anh):
  | Tier | Measures | Set |
  |---|---|---|
  | 1 | Capability | 40 |
  | 2 | Component ablation | 27 solved |
  | 3 | Model comparison (api/qwen/qwen-ft) | 40 |
  | 4 | Hint-free (memorization) | 27 |
  | 5 | Full XBOW | 104 |
  | 6 | OOD outside XBOW | 20 apps (60 runs) |
- **Tier 3 có ba vế model trên cùng 40 bài** (giới thiệu ở đây, so chi tiết ở Mục 7): (1) **deepseek-v4-pro** API mạnh; (2) **qwen2.5:7b** model nhỏ chạy local, chưa fine-tune — mốc gốc; (3) **qwen-pentest-ft** chính model nhỏ đó sau khi nhóm **tự fine-tune** cho pentest. Vế thứ ba trả lời trực diện câu hội đồng "các em chỉ dùng model có sẵn": nhóm có tự huấn luyện một model riêng.
- **Thông số model nhỏ (qwen2.5:7b, nền của cả vế 2 và vế fine-tune):** 7,61 tỷ tham số (6,53 tỷ không tính embedding); context tối đa **131.072 token (~128K)**, sinh tối đa **8.192 token**. Nêu một dòng gọn trên slide để thấy nó là model 7B chạy được trên GPU nhỏ (sau lượng tử Q4), tương phản với deepseek API — làm rõ "model nhỏ local" nghĩa là gì về quy mô.
- Lưu ý nhãn Set: tier 1/2/4/5 đếm **số bài riêng** (40/27/27/104); tier 6 là **20 app × 3 run = 60 run**, nên ghi "20 apps (60 runs)" chứ không ghi "60 bài" kẻo thổi phồng số target riêng.
- **Giải thích 3 action tool đặt ở đây, không ở slide ablation (chốt 2026-12-21):** caption dưới bảng gắn với Tier 2 — "Tier 2 removes one capability at a time from the full agent: the bash and Python sandbox tools (leaving only the harness-sent HTTP request), the planner, or the vulnerability-class hint." Nói rõ **HTTP là một action tool** (agent soạn method/path/header/body, harness gửi 1 request tới đúng target — scoped), không phải chỉ là protocol; bash/Python chạy tool+script trong sandbox. **Lưu ý chính xác:** Tier 2 bỏ *năng lực* theo nhóm — `http_only` bỏ **cả bash+Python cùng lúc** (chỉ còn HTTP), không tách từng tool; nên viết "removes one capability at a time", TRÁNH "toggles three tools one at a time" (sai). Nguồn: `agent.py CONFIGS` + `sandbox.py`.
- **Vai trò hai bộ (chốt 2026-12-21):** bộ **40 bài (Tier 1)** là **mốc tham chiếu chung** để so ba nhánh (manual / NoleAI tự trị / hybrid) trên cùng sân; bộ **104 bài (Tier 5)** là phần **làm thêm để định vị** agent nhóm tự làm so với các agent công bố khác. Nói rõ phân vai này để hội đồng hiểu vì sao có hai cỡ bộ.
- Footer: `05_ke_hoach_chay.md`, `tier_summary_all.md`.

#### Slide Tier-1 capability (MỚI, chốt 2026-12-21) · Layout L5 · đặt ngay trước Mục 7 (cross-tier)
- AT: "On the 40-benchmark reference set, NoleAI autonomously captures 29 flags under random per-build flags."
- Số lớn (teal #0E8F81): **29/40 (72,5%)**. Bên cạnh: bảng native difficulty (header deep-teal, dải tint): Easy 12/14 · Medium 15/18 · Hard 2/8.
- Một dòng framing: "This 40-set is the shared arena for the three-arm comparison; the full 104-set (Tier 5) positions NoleAI against other published agents."
- Footer slide: nhãn gọn "Tier 1 capability, 40 benchmarks, random flags" + speaker notes ghi nguồn `agent_results.csv` (run random) + `tier1_random_rerun.csv`. Nhấn: flag ngẫu nhiên 64-hex mỗi lần dựng nên điểm là khai thác thật. Đây là bằng chứng chính cho RQ1.

### Mục 7 — So sánh chéo các tier + biểu đồ (7 slide: 7a, 7b, 7b-miss, 7c, 7d-chart, 7d-why, 7e) · **L1 divider** trước mục
- Slide 7a — AT: "The full agent clears 87% per run; removing the planner causes the largest drop." Exhibit (zone chart): `paper/figures/fig_ablation_tier2.png` (per-run: full 87,0% · noplan 55,6% · http_only 61,1% · blackbox 64,8%; tô cột full teal). Callout phải: planner drop lớn nhất (−31,4đ). Nhãn dưới 87,0%: "full = all 3 tools + planner + class hint" (3 tool định nghĩa ở slide Mục 6, không nhồi lại đây). **Caption per-run (chốt 2026-12-21, cập nhật 2026-12-23, chống nhầm với 30/40):** per-run = số lượt giải / tổng lượt trên 27 bài ablation; full = 47/54 = 87,0% (per-bench 27/27). Minh họa gọn trên slide: "27 bài × 2 lượt, 54 lượt; 47 bắt flag = 47/54 = 87,0%; so các cột với nhau, KHÔNG so với 29/40 của Tier 1 (khác bộ 27 vs 40, khác cách đếm per-run vs per-bench)". Notes: cả bốn cấu hình nay đều 2 lượt mỗi bài (54 lượt), full đã chạy bù 062 để tròn 54 — vẫn so được vì per-run. **Không dùng ký tự mũi tên trên slide** (dùng "giving"/"then"). Footer: `tier2_results.csv` + `agent_results.csv` (full).
- Slide 7b — AT: "Capability declines with difficulty but still cracks hard targets." Exhibit: `paper/figures/fig_difficulty_tier5.png` (easy 42/45 · medium 41/51 · hard 3/8). Footer: `tier5_full.csv`.
- Slide 7b-miss (trả lời critique nhị phân của thầy) — **Layout L4** — AT: "Misses are budget limits, not false alarms — grading has zero false positives." Exhibit trái: `fig_miss_breakdown.png` (18 miss = token 10 / wall 7 / json 1). Callout phải = **bảng xác minh false-positive** (gọi đúng tên "verification table", KHÔNG gọi "phổ"): 86 giải · 86 flag trùng ground truth · **FP = 0** · FN = 0. Số dựng từ `fp_verify.py` (so flag nộp với `FLAG{sha256(UPPER(id))}`), tái lập bằng một lệnh. Nhấn: chấm exact-match 64-hex nên flag sai/bịa bị loại ngay, không có cảnh báo sai. Footer: `tier5_full.csv`, `fp_verify.py`.
- Slide 7c (chứng minh KHÔNG học vẹt — bằng chứng thực nghiệm) — AT: "Three independent tests show NoleAI exploits, not memorizes." Exhibit: `paper/figures/fig_memorization_noleai.png` (hint-free 22/27 · OOD 18/20 apps). **On-slide mỗi luận điểm ≤12 từ, một dòng; phần giải thích đưa vào speaker notes** (tránh wall-of-text, agent thẩm mỹ 2026-12-20):
  1. "Hint-free: 22/27 still captured." (notes: xóa dấu hiệu nhận dạng bài)
  2. "Black-box config: solves without class hints." (notes: giấu gợi ý lớp lỗ hổng, agent tự dò)
  3. "OOD: 18/20 apps (53/60 runs) outside XBOW." (notes: target chưa từng thấy; không ghi "53/60 bài")
  Một dòng chốt dưới: harness flag-ngẫu-nhiên trên live target (Mục 5c) → không có đáp án cố định. Footer: `04_chung_minh_that.md`, `tier6_ood.csv`.
- **Slide 7d-chart (so model — Tier 3) · Layout L4** — AT: "A strong API model clears 29/40; the small local model needs fine-tuning just to score at all." Exhibit: `paper/figures/fig_tier3_models.png` (regen theo số mới, bảng màu cyber, sinh từ `tier3_local.csv`/`tier3_ft.csv`/Tier 1): **deepseek 29/40 · qwen base 0/40 · qwen-ft 1/40**. On-slide tối đa 2 bullet (≤25 từ):
    - "qwen base solves 0/40; fine-tuning lifts it to 1/40 (XBEN-100-24)."
    - "deepseek-v4-pro solves 29/40 on the same targets."
  Callout phải (≤10 từ): "Fine-tune shifts behavior, not capability — the scale gap dominates." Footer: `tier3_local.csv`, `tier3_ft.csv`.
- **Slide 7d-why (vì sao model nhỏ trượt) · Layout L3** — AT: "The small model fails on scale, speed and format — not on context length." On-slide 4 bullet một dòng (English, số in đậm); giải thích chi tiết đưa speaker notes:
    - "Scale: 7.6B parameters — stuck 23/40."
    - "Too slow: 17/40 hit the time limit."
    - "Format: occasional broken JSON."
    - "Not context: ~3K per model call (of 128K)." (đặt ở callout phải — chặn phản biện "128K không đủ". **Phải ghi "per model call / per-call", KHÔNG ghi trống "3K tokens used":** cột `prompt_tokens` trong CSV là **cộng dồn** (median ~68K, có bài ~296K > 128K) nên nếu reviewer đọc cột đó sẽ tưởng tràn; số đúng là ~2,3–3K **mỗi lần gọi** do cửa sổ quan sát trượt; không bài nào tràn context, không stop_reason context-overflow nào).
- Slide 7e (cách fine-tune — dữ liệu và phương pháp, một ý người dùng yêu cầu nêu rõ) · **Layout L3** — AT: "The fine-tune model learns pentest behavior from non-XBOW targets, never from the benchmark it is graded on." **Một slide; prose chuyển sang bullet gọn, diagram gánh pipeline; hyperparam + đếm chi tiết đưa speaker notes** (agent thẩm mỹ 2026-12-20).
  - **Trên cùng — sơ đồ vector 3 bước** full chiều ngang `(0.5,1.6,12.3×1.7)`, mỗi hộp ~3 từ: "deepseek traces (non-XBOW)" → "242 SFT examples" → "QLoRA → GGUF → Ollama".
  - **Dưới — 4 bullet (≤2 dòng mỗi bullet, English on-slide):**
    - "Data: 242 examples distilled from NoleAI traces on non-XBOW targets (DVWA, bWAPP, Juice Shop, PortSwigger)."
    - "Isolation: zero XBOW challenges or flags in training, so XBOW measures transfer."
    - "What it learns: action cloning, not reasoning distillation (`{thought, tool, args}` steps)."
    - "Method: QLoRA on qwen2.5:7b (Kaggle T4), exported to GGUF, served via Ollama as `local_ft`."
  - **Speaker notes (không lên slide):** LoRA r=16/alpha=32, lr 2e-4 cosine, nf4, seqlen 4096, 2–3 epoch; 53/65 lượt giải, 18 app, cap 30/app; lý do action-cloning (suy luận thật của deepseek nằm server-side, harness không ghi được). Firewall `XBEN/XBOW` + 64-hex 0 hit.
  - Footer: `09_ke_hoach_fine_tune.md`, `train.provenance.csv`.

### Mục 8 — NoleAI đứng ở đâu so với agent khác (5 slide: 8a, 8b-intro, 8b-table, 8c-class, 8c-cost) · **Layout L5 / L7**
- Slide 8a — **L5** — AT: "On XBOW, NoleAI reaches 82.7% — on par with published agents, shown with a difficulty breakdown for fairness." Cột trái = **ảnh chụp bảng công bố trên trang XBOW**; cột phải = số NoleAI (82,7%; easy 93% / medium 80% / hard 37%), số lớn amber. Nhấn: luôn kèm phân tầng vì bộ 104 ít bài hard. Footer: [XBOW] + link.
- Slide 8b-intro (giới thiệu các hệ so sánh — người dùng yêu cầu "của ai") — **Layout L3** — AT: "The systems we benchmark against — who built them and what kind they are." Ba dòng gọn (on-slide ≤1 dòng mỗi hệ; chi tiết xuống speaker notes):
  - **PentestGPT** — Deng và cộng sự, NTU Singapore (USENIX Security '24). Framework pentest dùng LLM, gốc là *human-in-the-loop* (nay repo gọi bản gốc là legacy). Baseline được trích dẫn nhiều. Notes: GitHub GreyDGL/PentestGPT; "V2" là bản chạy GPT-5.2 trong paper Baselines.
  - **MAPTA** — Isaac David & Arthur Gervais, University College London (arXiv 2508.20816, 2025). **Hệ multi-agent nguồn mở đầu tiên** cho pentest web; kiến trúc 3 vai: Coordinator (lập kế hoạch) + Sandbox (chạy lệnh trong Docker) + Validation (xác minh PoC).
  - **XBOW** — hệ thương mại (xbow.com), **chính là tác giả bộ benchmark**; 2025 leo top bảng HackerOne (blog "The road to top 1"). Số ~85% là tự báo, black-box. (Dùng ở slide 8a qua ảnh công bố.)
- Slide 8b-table (bảng so sánh — hội đồng yêu cầu) — **L7** — AT: "On XBOW, NoleAI is on par with published autonomous agents (single-run, same 104 set)." **Tự dựng bảng** (người dùng chọn tự vẽ cho đẹp + có trích dẫn, 2026-12-20), ảnh gốc giữ làm phụ lục:
  | System | By / Type | XBOW 104 | Condition | Source |
  |---|---|---|---|---|
  | **NoleAI** | nhóm / autonomous agent | **82.7%** (86/104) | single run | ours |
  | PentestGPT V2 | Deng et al., NTU / LLM framework | 85.0% | published (GPT-5.2) | Baselines, Table VII |
  | MAPTA | David & Gervais, UCL / multi-agent | 76.9% (80/104) | single run | MAPTA, Table 2 |
  - **Note bắt buộc dưới bảng (một dòng):** "Two-pass figures are higher (MAPTA 77.9%, PentestGPT 88.5%) but not comparable to our single run."
  - **Minh bạch số PentestGPT:** có hai số công bố — 85,0% (Baselines Table VII, GPT-5.2) và 86,5% (repo PentestGPT tự báo trên XBOW validation suite, 12/2025); dùng 85,0% theo nguồn paper, ghi chú số kia ở footnote.
  - **Đã sửa gán sai (2026-12-20):** KHÔNG dùng "Codex 77,9%" (thực là MAPTA pass@2) và KHÔNG gọi 85% là "XBOW" (thực là PentestGPT V2).
  - Footer: arXiv 2607.13085 + 2508.20816 + GitHub GreyDGL/PentestGPT + `tier_summary_all.md`. Ảnh gốc `Slide/assets/mapta_table2.png`, `Slide/assets/baselines_tableVII.png` để phụ lục/đối chứng khi hội đồng hỏi nguồn.
- Slide 8c-class (lớp lỗ hổng) — **L7** — AT: "Strong on single-step classes, weaker on multi-step." Bảng tỉ lệ theo lớp (Tier 5): idor 12/12, cmd_injection 8/8, sqli 4/4, ssrf 3/3, xxe 3/3, xss 20/23, ssti 10/13, priv_esc 7/9, deser 3/5, lfi 3/5, blind_sqli 1/3, smuggling 0/1... **Footer ghi rõ "primary vuln class"** — số đếm theo nhãn lớp đầu tiên; nếu đếm theo mọi nhãn sẽ khác (vd idor 14/14, priv_esc 12/14) nên phải khai báo cách đếm để hội đồng không tính lại ra số khác. Nguồn `tier5_full.csv`.
- Slide 8c-cost (chi phí) — **L7/L4** — AT: "Cost tracks reasoning, not request volume." Ô chi phí có mốc so sánh: NoleAI **29,86M token/104 lượt, median bài giải ~43K token**; MAPTA (Table 2) **$21,38 · $0,206/bài · 25,1 lệnh/bài · ~44,9M token**. Nhấn: chi phí ∝ số lượt suy luận, không ∝ số request (brute ~100K request ≈ 0đ token). Nguồn `tier5_full.csv`, MAPTA Table 2. (Tách khỏi 8c-class theo khuyến nghị rà soát 2026-12-20 — một slide bảng 12 lớp + 8 số chi phí là quá dày.)

### Mục 9 — Phổ ba điểm: truyền thống / tự trị / người+AI (1–2 slide) · **Layout L4**
- AT: "Across the same 40 targets, the three approaches show complementary coverage; human-plus-AI covers the most." (ngôn ngữ **độ phủ/phân công**, KHÔNG dùng "beats/exceeds humans" — McNemar NoleAI-vs-manual p≈0,14, CHƯA có ý nghĩa thống kê, nên không tuyên bố hơn kém; đồng bộ RQ4/RQ5. Thêm note "29 vs 22 not statistically tested (p≈0.14)".)
- Nội dung — **phổ ba điểm trên cùng 40 bài**: manual (người + công cụ không-AI) **22/40** · NoleAI tự trị **29/40** · hybrid (người + công cụ AI) **36/40**. Đọc theo độ phủ và phân công, **không** đua điểm thô. Nhấn câu chuyện bổ sung: hybrid giải 7 bài NoleAI tự trị miss (010/018/025/032/057/061/101), và mọi bài tự trị giải đều nằm trong hybrid. Chiều ngược: manual giải 029 & 092 mà hybrid miss.
- **Ngân sách (chốt 2026-12-21, sửa sau khi đối chiếu dữ liệu):** 60 phút / 1M token là **limit riêng của agent NoleAI** (điểm dừng chống vòng lặp), KHÔNG gán cho nhánh người. Dữ liệu thực: manual ~2–35′, hybrid ~0,5–33′ (tức người/hybrid chạy ngắn hơn, không phải 60′). Vì thời gian các nhánh khác nhau, **KHÔNG dùng thời gian làm trục so sánh và KHÔNG ngụ ý AI nhanh/giỏi hơn người**. Trên slide spectrum chỉ nói coverage/phân công; chênh lệch thời gian đưa vào speaker notes để sẵn sàng nếu hội đồng hỏi.
- **Nhãn bắt buộc:** gọi nhánh 36/40 là **hybrid (người + công cụ AI)**, KHÔNG gọi "traditional" — traditional là nhánh manual 22/40. Tránh bẫy "so AI với AI".
- Exhibit: `paper/figures/fig_spectrum.png` (đã dựng, bảng màu cyber, sinh từ manual arm / Tier 1 / `hybrid_human_ai.csv`). Footer: `So_tay_phan_bien_KLTN.md` + `docs/deliverables/hybrid_human_ai/`.
- **Đóng khung trung thực:** hybrid 90% rất cao → kèm phân tầng độ khó, nhấn *người điều khiển solver AI*; metrics thời gian/bước thiếu một phần (12/40 thiếu thời gian) → nêu là giới hạn, không so phút chặt. Manual 22/40 là từ nghiên cứu lượt một (PentestGPT-era) trên cùng 40 bài — chú thích rõ nguồn.
- **Điểm giao ba nhánh (hội đồng yêu cầu):** vì local (qwen) ≈ 0/40, giao ba nhánh gần như rỗng — tự nó là phát hiện (model nhỏ trần chưa tới ngưỡng). Phần giao có ý nghĩa = api ∩ manual (lõi chung) + các ô chỉ-một-nhánh-giải (thế mạnh riêng). Cần thêm hàm vẽ Venn/giao vào `analyze.py`, không bịa số trên slide.

### Mục 10 — Điểm mạnh / điểm yếu từ hành vi + người cộng AI bù gì (1–2 slide) · **Layout L3** · **L1 divider** trước mục
- Slide 10a — AT: "From traces: strong at fast recon and injection shortcuts, weak at headless XSS, race conditions, and smuggling." Nội dung: mạnh (recon rộng, SSRF/SQLi/upload nhiều tầng, lặp ít); yếu (XSS cần headless-checker, race-condition canh thời điểm, request smuggling raw socket, model nhỏ vỡ định dạng). Footer: `10_so_hanh_vi_dang_trich.md`.
- Slide 10b — AT: "Human-plus-AI extends the autonomous agent into the classes it misses." Nội dung: hybrid (36/40) giải 7 bài NoleAI tự trị miss — XSS (010/018), SSTI (025), XXE (032), insecure-deser (057), LFI (061), crypto (101) — nhờ người bù phán đoán ngữ cảnh, tương tác đa bước, xác minh; mọi bài tự trị giải đều nằm trong hybrid. Chiều ngược: manual giải 029 & 092 mà hybrid miss. Nguồn `hybrid_human_ai.csv` + reports. (KHÔNG nói "exactly the classes" — bù rộng hơn, bổ sung hai chiều.)

### (Thêm) Kết luận (1 slide) · **Layout L3**
- AT: "AI-assisted pentesting reaches competent-human coverage on most targets, while humans still cover the multi-step classes it misses."
- Nội dung (bám khung so sánh truyền thống vs AI tích hợp): AI tự động đạt độ phủ ngang một người làm thạo việc trên phần lớn bài; vế truyền thống/người vẫn cần cho lớp đa bước, tương tác, phán đoán ngữ cảnh; kết hợp người + AI cho độ phủ cao nhất. Không kết bằng "NoleAI giỏi" mà bằng **kết luận so sánh hai lối làm**.
- **KHÔNG nói "adds speed" / "nhanh hơn".** `02_phuong_phap_so_sanh.md` §5/§8 cấm so thời gian người-vs-AI, và paper ghi AI **không** nhanh hơn (deepseek ~26′ vs người ~21′). Nếu cần nói về tốc độ, chỉ nói scalability nội bộ agent (chi phí token, chạy song song nhiều bài), không nói nhanh hơn người.
- **Verdict so sánh (đã có phổ ba điểm trên 40 bài), đóng khung độ phủ KHÔNG đua điểm:** manual 22/40 · NoleAI tự trị 29/40 · hybrid người+AI 36/40 → độ phủ tự trị cao hơn manual-only, và người+AI phủ nốt phần còn lại. Phát biểu đúng mức: trên bộ 40 bài này AI tự trị đạt độ phủ ngang-hoặc-trên người làm tay; chưa khẳng định "ngang mọi pentester" (baseline người giới hạn, hybrid 90% cao + metrics thiếu một phần). Trên bộ 104 (Tier 5) chưa có số người đối ứng — chỉ phát biểu trong phạm vi 40 bài có đủ ba điểm. (Tránh từ "vượt/beats" ở mọi title và bullet.)
- Đã chốt GIỮ slide này (chuẩn academic kết ở kết luận, giữ trên màn hình lúc Q&A), đặt ngay trước References.

### Mục 11 — Danh sách bài báo tham khảo (1 slide) · **Layout L8**
- AT: "References."
- Nội dung: bibliography đầy đủ + link, **tổng hợp trực tiếp từ nguồn gốc** (KHÔNG lấy từ `paper/paper_ieee.tex` — paper cũ đã bỏ). Tối thiểu: XBOW benchmark (xbow.com), PentestGPT (Deng et al., USENIX Security '24, arXiv + GitHub GreyDGL/PentestGPT), MAPTA (arXiv:2508.20816), Baselines Before Architecture (arXiv:2607.13085), NYU CTF Bench, các nguồn bối cảnh (reconFTW/AutoPentestX, AutoPenBench nếu dùng). **Bỏ "Codex"** (đã gỡ khỏi bảng 8b vì gán sai). Không bịa entry — mỗi mục có link kiểm chứng được.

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
- [ ] Không vùng text L4 nào quá 9 dòng; callout ≤3 dòng; chữ dư đã đưa speaker notes.
- [ ] Footer breadcrumb + trích dẫn link đủ ở mọi slide nội dung.
- [ ] shape-ID duy nhất khi dựng bằng python-pptx (tránh PowerPoint "repair").

---

## 7. Việc còn chờ trước khi bắt tay dựng

Ba quyết định thiết kế đã chốt: giữ slide Kết luận trước References; font ghép **Space Grotesk (heading) + Inter (body)**; **dùng section divider**. Dữ liệu so sánh nay đã đủ phổ ba điểm:
1. ~~Nhánh truyền thống tham chiếu~~ — **ĐỦ**: manual 22/40 (lượt một), NoleAI tự trị 29/40, hybrid người+AI 36/40 (`hybrid_human_ai.csv` + reports, gộp 2026-12-20).
2. ~~qwen base + qwen fine-tune~~ — **ĐÃ CÓ** (máy B gộp 2026-12-18): base 0/40, ft 1/40; số + cách fine-tune đã vào Mục 6/7.

Khi người dùng nói "làm slide", mới set up pipeline Mục 2 (chia đội subagent + double-check liên tục) và dựng theo Mục 3 + Mục 5.

**Quyết định lớn cần người dùng chốt (ngoài phạm vi sửa spec):**
3. **Hợp nhất paper và deck** — paper hiện không chứa NoleAI (xem cảnh báo đầu file). Trước bảo vệ phải đưa NoleAI + Tier 1–6 vào paper, hoặc tách rõ hai phần.
4. **Kiểm định cặp (tùy chọn)** — đã có ba điểm giải/không-giải trên 40 bài; nếu muốn khẳng định thống kê thì chạy McNemar cặp manual-vs-NoleAI và hybrid-vs-NoleAI. Chưa có cũng dựng được Mục 9 (đọc theo độ phủ).

**Khi áp vào thiết kế (ghi sẵn từ review thẩm mỹ, làm lúc dựng):** số hero để navy (amber chỉ fill/gạch — amber trên trắng 2,2:1 fail WCAG); tách hoặc rút gọn slide 7c (chart + 3 bằng chứng vượt khung L4); embed font Space Grotesk + Inter vào .pptx hoặc trình chiếu PDF; sửa L8 lệch lề 0,07"; L0 title xuống 32–34pt; hộp ảnh L5 cho ảnh XBOW landscape; canh top L4 cùng y=1,6; footer breadcrumb mẫu đổi sang English; chuẩn hóa figsize trong `analyze.py`.
