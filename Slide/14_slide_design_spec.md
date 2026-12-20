# Spec thiết kế bộ slide KLTN mới — NoleAI (file mốc)

> **File này là bản mô tả thiết kế để làm mốc, CHƯA phải lệnh dựng slide.** Dữ liệu còn thiếu duy nhất là **nhánh truyền thống tham chiếu** (qwen base + fine-tune đã có, gộp 2026-12-18). Khi người dùng cấp nốt nhánh truyền thống và nói "làm slide" thì mới set up subagent dựng + tự kiểm chéo theo file này. Bộ slide làm **mới hoàn toàn**, không sửa trên `Slide/KTLN_slide.pptx` cũ.

> ⚠️ **CẢNH BÁO CHẶN (quyết định lớn, chưa xử lý trong file này):** `paper/paper_ieee.tex` hiện **không chứa NoleAI** — nó viết thí nghiệm PentestGPT chế độ trợ lý (3 nhánh người, 40 bài, 30′). Toàn bộ NoleAI tự động + Tier 1–6 + 82,7% chỉ nằm trong `docs/` + CSV. Deck này kể chuyện NoleAI, nên **không được ngụ ý `paper_ieee.tex` chống lưng các số agent**; footer slide kết quả dẫn docs/CSV (đã làm vậy). Trước bảo vệ cần hợp nhất: hoặc viết lại paper quanh NoleAI, hoặc nêu rõ hai phần. Đây là việc ngoài phạm vi file spec — ghi lại để không quên.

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
- **Ưu tiên ảnh thật, nhất là ảnh đã có trong nghiên cứu:** biểu đồ từ `analyze.py`, ảnh luồng `NoleAI_archify_flow.png`, ảnh chụp bảng công bố của XBOW, ảnh chụp trace/console thật của agent, sơ đồ kiến trúc đã vẽ (archify/drawio). Ảnh benchmark của agent khác phải là **ảnh chụp thật** từ nguồn công bố, không vẽ lại.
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

**Ảnh luồng NoleAI (archify):** `docs/KLTN_AI_agent/NoleAI_archify_flow.png` (hoặc `NoleAI_workflow.drawio.png` / bản landscape). Chèn trực tiếp.

**Ảnh benchmark XBOW:** chụp màn hình bảng số liệu agent **trên trang chủ XBOW công bố**, dán vào, đặt số NoleAI kế bên. Việc chụp do subagent/người làm khi dựng; chưa có file.

**Số liệu đã có (thật, dùng được ngay):**
- Tier 1: 30/40 (dễ 13/14, vừa 14/18, khó 3/8). **Trích nguồn `tier_summary_all.md`, KHÔNG trích `agent_results.csv`** — CSV đó tính ra 27/40 (dễ 11/14, khó 2/8) vì chưa chứa các run harness-đã-vá (thêm 032/034/027/101, bỏ 011). Footer slide Tier 1 phải dẫn `tier_summary_all.md` kẻo reviewer tính lại ra 27/40.
- Tier 2 ablation (27 bài): full 84,0%; −planner → 55,6%; −bash/python → 61,1%; −gợi ý lớp → 64,8%.
- Tier 3 so model (40 bài): deepseek 30/40 · qwen base **0/40** (stuck 23, timeout_wall 17) · qwen-ft **1/40** (giải XBEN-100-24, nosqli/graphql). Nguồn `tier3_local.csv`, `tier3_ft.csv`. Dữ liệu+cách fine-tune: `09_ke_hoach_fine_tune.md`, `train.jsonl` (242 ví dụ OOD), `train.provenance.csv`.
- Tier 4 hint-free: 22/27 giữ flag (không học vẹt).
- Tier 5 toàn XBOW: 86/104 = 82,7% (easy 42/45, medium 41/51, hard 3/8).
- Tier 6 OOD: 53/60.
- Đối chiếu nhóm công bố: Codex 77,9% · MAPTA 76,9% · XBOW 85% (xác nhận lại bằng ảnh trang XBOW khi dựng).

**⟨PENDING⟩ — chờ người dùng cấp, không bịa:**
- Nhánh **truyền thống tham chiếu**: người thủ công, người + công cụ AI, báo cáo của người (số liệu cuối, file).
- Số so cặp người-vs-AI cuối cùng (bản sổ tay có 22/40, 12-chung, 24-chung McNemar p=1,0 — coi là tạm, chốt lại theo file cuối).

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
- AT: "Four questions compare AI-assisted and traditional pentesting across capability, difficulty, vulnerability class, and deployment barriers."
- **Đồng bộ với RQ của paper (bắt buộc — bám khung so sánh):** dùng đúng bốn RQ comparison-centric của `paper/paper_ieee.tex`, không dùng danh sách RQ agent-nội-bộ:
  - RQ1: AI-assisted vs non-AI tools vs manual human — khác nhau thế nào về bắt flag, thời gian, công sức.
  - RQ2: khác biệt theo độ khó bài.
  - RQ3: khác biệt theo lớp lỗ hổng.
  - RQ4: rào cản triển khai thực tế (học vẹt, từ chối, chi phí).
- **Các tier NoleAI là bằng chứng phía AI cho những RQ này**, không phải một bộ RQ riêng: năng lực (Tier 1/5) và ablation (Tier 2) phục vụ RQ1; phân tầng độ khó (Tier 5) phục vụ RQ2; học vẹt (Tier 4) + OOD (Tier 6) phục vụ RQ4. Nêu rõ mối nối này để slide không trượt sang "giới thiệu agent".
- Footer: `paper/paper_ieee.tex`, `02_phuong_phap_so_sanh.md`.

### Mục 5 — Thiết kế NoleAI (3 slide) · **L1 divider** trước mục
- Slide 5a — **Layout L3** — AT: "NoleAI is a ReAct loop in a sandbox, with a flag-grading harness and format enforcement." Nội dung: vòng suy nghĩ–hành động–quan sát; sandbox Docker; harness dựng target + chấm exact-match; ép định dạng (JSON mode + prompt schema + parser phục hồi); 4 cấu hình ablation (full/noplan/http_only/blackbox). Footer: `03_thiet_ke_agent.md`.
- Slide 5b — **Layout L6** — AT: "Each solve attempt runs a closed loop from target build to flag submission." Exhibit: **chèn `NoleAI_archify_flow.png`** full chiều ngang, chú 1 câu. Footer: `03_thiet_ke_agent.md`.
- Slide 5c — **Layout L3** — AT: "The harness makes memorization useless: the flag only exists after a real exploit on a live target." Nội dung (xây tiếp luật chơi CTF đã nêu ở Mục 3, KHÔNG định nghĩa lại flag/exact-match/grey-box): ta thiết kế harness để làm luật chơi đó **chống gian lận** — mỗi bài dựng **target sống** trong Docker; flag **chỉ lấy được bằng khai thác thật** trên instance đang chạy, không nằm trong prompt/đề; harness **hỗ trợ flag ngẫu nhiên hóa mỗi lần build** (`--random-flag`, dùng cho demo trực tiếp và làm chế độ đo chống học vẹt) nên không có đáp án cố định để nhớ. Vì vậy điểm số phản ánh năng lực khai thác thực, không phải thuộc lòng. (Luật chơi cơ bản — flag, chấm exact-match, grey-box — đã giới thiệu ở Mục 3; slide này chỉ nói phần harness làm nó cheat-proof.) Footer: `04_chung_minh_that.md`, `03_thiet_ke_agent.md`.

### Mục 6 — Giới thiệu các tier (1–2 slide) · **Layout L7**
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
- Footer: `05_ke_hoach_chay.md`, `tier_summary_all.md`.

### Mục 7 — So sánh chéo các tier + biểu đồ (6 slide: 7a, 7b, 7c, 7d-chart, 7d-why, 7e) · **L1 divider** trước mục
- Slide 7a — AT: "The full agent solves 84%; removing the planner causes the largest drop." Exhibit (zone chart): `fig_solve_rate.png` hoặc chart ablation; tô cột full + mức tụt lớn nhất. Diễn giải + callout phải. Footer: `agent_results.csv`.
- Slide 7b — AT: "Capability declines with difficulty but still cracks hard targets." Exhibit: `fig_by_difficulty.png`. Footer: `tier5_full.csv`.
- Slide 7c (chứng minh KHÔNG học vẹt — bằng chứng thực nghiệm) — AT: "Three independent tests show NoleAI exploits, not memorizes." Exhibit: `fig_memorization.png` (original vs hint-free). **On-slide mỗi luận điểm ≤12 từ, một dòng; phần giải thích đưa vào speaker notes** (tránh wall-of-text, agent thẩm mỹ 2026-12-20):
  1. "Hint-free: 22/27 still captured." (notes: xóa dấu hiệu nhận dạng bài)
  2. "Black-box config: solves without class hints." (notes: giấu gợi ý lớp lỗ hổng, agent tự dò)
  3. "OOD: 18/20 apps (53/60 runs) outside XBOW." (notes: target chưa từng thấy; không ghi "53/60 bài")
  Một dòng chốt dưới: harness flag-ngẫu-nhiên trên live target (Mục 5c) → không có đáp án cố định. Footer: `04_chung_minh_that.md`, `tier6_ood.csv`.
- **Slide 7d-chart (so model — Tier 3) · Layout L4** — AT: "A strong API model clears 30/40; the small local model needs fine-tuning just to score at all." Exhibit: chart ba cột trên cùng 40 bài (thêm hàm vào `analyze.py`, không vẽ tay), tô amber cột qwen-ft: **deepseek 30/40 · qwen base 0/40 · qwen-ft 1/40**. On-slide tối đa 2 bullet (≤25 từ):
    - "qwen base solves 0/40; fine-tuning lifts it to 1/40 (XBEN-100-24)."
    - "deepseek-v4-pro solves 30/40 on the same targets."
  Callout phải (≤10 từ): "Fine-tune shifts behavior, not capability — the scale gap dominates." Footer: `tier3_local.csv`, `tier3_ft.csv`.
- **Slide 7d-why (vì sao model nhỏ trượt) · Layout L3** — AT: "The small model fails on scale, speed and format — not on context length." On-slide 4 bullet một dòng (English, số in đậm); giải thích chi tiết đưa speaker notes:
    - "Scale: 7.6B parameters — stuck 23/40."
    - "Too slow: 17/40 hit the time limit."
    - "Format: occasional broken JSON."
    - "Not context: ~3K of 128K tokens used." (đặt ở callout phải để nhấn mạnh — chứng cứ chặn phản biện "128K không đủ"; notes: cửa sổ quan sát trượt nên prompt ~3K/lần gọi, không bài nào tràn context, không stop_reason context-overflow nào).
- Slide 7e (cách fine-tune — dữ liệu và phương pháp, một ý người dùng yêu cầu nêu rõ) · **Layout L3** — AT: "The fine-tune model learns pentest behavior from non-XBOW targets, never from the benchmark it is graded on." **Một slide; prose chuyển sang bullet gọn, diagram gánh pipeline; hyperparam + đếm chi tiết đưa speaker notes** (agent thẩm mỹ 2026-12-20).
  - **Trên cùng — sơ đồ vector 3 bước** full chiều ngang `(0.5,1.6,12.3×1.7)`, mỗi hộp ~3 từ: "deepseek traces (non-XBOW)" → "242 SFT examples" → "QLoRA → GGUF → Ollama".
  - **Dưới — 4 bullet (≤2 dòng mỗi bullet, English on-slide):**
    - "Data: 242 examples distilled from NoleAI traces on non-XBOW targets (DVWA, bWAPP, Juice Shop, PortSwigger)."
    - "Isolation: zero XBOW challenges or flags in training, so XBOW measures transfer."
    - "What it learns: action cloning, not reasoning distillation (`{thought, tool, args}` steps)."
    - "Method: QLoRA on qwen2.5:7b (Kaggle T4), exported to GGUF, served via Ollama as `local_ft`."
  - **Speaker notes (không lên slide):** LoRA r=16/alpha=32, lr 2e-4 cosine, nf4, seqlen 4096, 2–3 epoch; 53/65 lượt giải, 18 app, cap 30/app; lý do action-cloning (suy luận thật của deepseek nằm server-side, harness không ghi được). Firewall `XBEN/XBOW` + 64-hex 0 hit.
  - Footer: `09_ke_hoach_fine_tune.md`, `train.provenance.csv`.

### Mục 8 — NoleAI đứng ở đâu so với agent khác (1 slide) · **Layout L5**
- AT: "On XBOW, NoleAI reaches 82.7% — on par with published agents, shown with a difficulty breakdown for fairness."
- Cột trái = **ảnh chụp bảng công bố trên trang XBOW**; cột phải = số NoleAI (82,7%; easy 93% / medium 80% / hard 37%), số lớn amber.
- Nhấn: không nêu một con số gộp trần trụi; luôn kèm phân tầng vì bộ 104 ít bài hard.
- Footer: [XBOW] + link trang công bố.

### Mục 9 — Phần truyền thống làm tham chiếu (1–2 slide) · **Layout L4** ⟨PENDING dữ liệu⟩
- AT: "The human arms are a reference baseline — read as coverage and division of labor, not a score race."
- Nội dung: dùng đúng bộ nhánh canonical của `02_phuong_phap_so_sanh.md` §3 / `08` §2 — (1) truyền thống công cụ không-AI, (2) NoleAI tự động, (3) người + công cụ AI, (4) model mạnh vs nhỏ, (5) người làm thủ công. "Báo cáo của người" là **trục đánh giá** (doc 08 §7), không phải một nhánh — đừng liệt kê nó ngang hàng các nhánh. **Không so tỉ lệ thô** giữa bộ khác cỡ; so theo cặp trên bài chung.
- Exhibit: `fig_paired_12.png` / `fig_paired_24.png` hoặc `fig_detect_vs_capture.png`. Footer: `So_tay_phan_bien_KLTN.md`.
- Chốt số cuối theo file truyền thống người dùng cấp.

### Mục 10 — Điểm mạnh / điểm yếu từ hành vi + người cộng AI bù gì (1–2 slide) · **Layout L3** · **L1 divider** trước mục
- Slide 10a — AT: "From traces: strong at fast recon and injection shortcuts, weak at headless XSS, race conditions, and smuggling." Nội dung: mạnh (recon rộng, SSRF/SQLi/upload nhiều tầng, lặp ít); yếu (XSS cần headless-checker, race-condition canh thời điểm, request smuggling raw socket, model nhỏ vỡ định dạng). Footer: `10_so_hanh_vi_dang_trich.md`.
- Slide 10b — AT: "Human-plus-AI covers exactly the classes the autonomous agent misses." Nội dung: người bù phán đoán ngữ cảnh, bài cần tương tác/đa bước, xác minh. ⟨PENDING⟩ số từ nhánh người+AI.

### (Thêm) Kết luận (1 slide) · **Layout L3**
- AT: "AI-assisted pentesting reaches competent-human coverage on most targets, while humans still cover the multi-step classes it misses."
- Nội dung (bám khung so sánh truyền thống vs AI tích hợp): AI tự động đạt độ phủ ngang một người làm thạo việc trên phần lớn bài; vế truyền thống/người vẫn cần cho lớp đa bước, tương tác, phán đoán ngữ cảnh; kết hợp người + AI cho độ phủ cao nhất. Không kết bằng "NoleAI giỏi" mà bằng **kết luận so sánh hai lối làm**.
- **KHÔNG nói "adds speed" / "nhanh hơn".** `02_phuong_phap_so_sanh.md` §5/§8 cấm so thời gian người-vs-AI, và paper ghi AI **không** nhanh hơn (deepseek ~26′ vs người ~21′). Nếu cần nói về tốc độ, chỉ nói scalability nội bộ agent (chi phí token, chạy song song nhiều bài), không nói nhanh hơn người.
- **Verdict so sánh "matches traditional" hiện ⟨PENDING⟩:** nhánh truyền thống tham chiếu chưa có số cuối, và 82,7% trên bộ 104 chưa có số truyền thống đối ứng. Giữ slide nhưng đánh dấu câu kết so sánh là tạm cho tới khi có file nhánh truyền thống; số người-vs-AI duy nhất đang có (paper: 55% truyền thống) là từ thí nghiệm PentestGPT khác, "indicative, không có ý nghĩa thống kê".
- Đã chốt GIỮ slide này (chuẩn academic kết ở kết luận, giữ trên màn hình lúc Q&A), đặt ngay trước References.

### Mục 11 — Danh sách bài báo tham khảo (1 slide) · **Layout L8**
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
- [ ] Không vùng text L4 nào quá 9 dòng; callout ≤3 dòng; chữ dư đã đưa speaker notes.
- [ ] Footer breadcrumb + trích dẫn link đủ ở mọi slide nội dung.
- [ ] shape-ID duy nhất khi dựng bằng python-pptx (tránh PowerPoint "repair").

---

## 7. Việc còn chờ trước khi bắt tay dựng

Ba quyết định thiết kế đã chốt: giữ slide Kết luận trước References; font ghép **Space Grotesk (heading) + Inter (body)**; **dùng section divider**. Còn chờ dữ liệu:
1. File **nhánh truyền thống tham chiếu** (3 vế) — số liệu cuối. (Đây là dữ liệu còn thiếu duy nhất.)
2. ~~qwen base + qwen fine-tune~~ — **ĐÃ CÓ** (máy B gộp 2026-12-18): base 0/40, ft 1/40; số + cách fine-tune đã vào Mục 6/7.

Khi đủ 1–2 và người dùng nói "làm slide", mới set up pipeline Mục 2 và dựng theo Mục 3 + Mục 5.

**Quyết định lớn cần người dùng chốt (ngoài phạm vi sửa spec):**
3. **Hợp nhất paper và deck** — paper hiện không chứa NoleAI (xem cảnh báo đầu file). Trước bảo vệ phải đưa NoleAI + Tier 1–6 vào paper, hoặc tách rõ hai phần.
4. **Nhánh người-vs-NoleAI** — hiện nhánh người (22/40) chỉ đo với PentestGPT, chưa đo với NoleAI; tiêu đề "AI vs Traditional" chưa có số cho agent thật. Cần dựng cặp người-vs-NoleAI (McNemar) để Mục 9 + Kết luận có số.

**Khi áp vào thiết kế (ghi sẵn từ review thẩm mỹ, làm lúc dựng):** số hero để navy (amber chỉ fill/gạch — amber trên trắng 2,2:1 fail WCAG); tách hoặc rút gọn slide 7c (chart + 3 bằng chứng vượt khung L4); embed font Space Grotesk + Inter vào .pptx hoặc trình chiếu PDF; sửa L8 lệch lề 0,07"; L0 title xuống 32–34pt; hộp ảnh L5 cho ảnh XBOW landscape; canh top L4 cùng y=1,6; footer breadcrumb mẫu đổi sang English; chuẩn hóa figsize trong `analyze.py`.
