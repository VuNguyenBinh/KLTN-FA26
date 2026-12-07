# CLAUDE.md

Behavioral guidelines to reduce common LLM coding mistakes. Merge with project-specific instructions as needed.

**Tradeoff:** These guidelines bias toward caution over speed. For trivial tasks, use judgment.

## 1. Think Before Coding

**Don't assume. Don't hide confusion. Surface tradeoffs.**

Before implementing:
- State your assumptions explicitly. If uncertain, ask.
- If multiple interpretations exist, present them - don't pick silently.
- If a simpler approach exists, say so. Push back when warranted.
- If something is unclear, stop. Name what's confusing. Ask.

## 2. Simplicity First

**Minimum code that solves the problem. Nothing speculative.**

- No features beyond what was asked.
- No abstractions for single-use code.
- No "flexibility" or "configurability" that wasn't requested.
- No error handling for impossible scenarios.
- If you write 200 lines and it could be 50, rewrite it.

Ask yourself: "Would a senior engineer say this is overcomplicated?" If yes, simplify.

## 3. Surgical Changes

**Touch only what you must. Clean up only your own mess.**

When editing existing code:
- Don't "improve" adjacent code, comments, or formatting.
- Don't refactor things that aren't broken.
- Match existing style, even if you'd do it differently.
- If you notice unrelated dead code, mention it - don't delete it.

When your changes create orphans:
- Remove imports/variables/functions that YOUR changes made unused.
- Don't remove pre-existing dead code unless asked.

The test: Every changed line should trace directly to the user's request.

## 4. Goal-Driven Execution

**Define success criteria. Loop until verified.**

Transform tasks into verifiable goals:
- "Add validation" → "Write tests for invalid inputs, then make them pass"
- "Fix the bug" → "Write a test that reproduces it, then make it pass"
- "Refactor X" → "Ensure tests pass before and after"

For multi-step tasks, state a brief plan:
```
1. [Step] → verify: [check]
2. [Step] → verify: [check]
3. [Step] → verify: [check]
```

Strong success criteria let you loop independently. Weak criteria ("make it work") require constant clarification.

---

**These guidelines are working if:** fewer unnecessary changes in diffs, fewer rewrites due to overcomplication, and clarifying questions come before implementation rather than after mistakes.

---

## 5. Bối cảnh sống (Living Context)

> Khối này được nạp mỗi phiên và được giữ lại khi nén hội thoại (xem PreCompact hook trong `.claude/settings.json`). **Cập nhật khi mục tiêu / quyết định / số liệu đổi.** Mục đích: chống lệch hướng và mất ngữ cảnh ở hội thoại dài.

**Đề tài:** So sánh có kiểm soát kiểm thử web **thủ công (người + công cụ không-AI)** vs **AI hỗ trợ** (PentestGPT + model nhỏ local / model mạnh API), trên cùng benchmark XBOW (mẫu 40 bài).

**Ba nhánh:** A_manual (người, 40 bài) · C1 = PentestGPT+qwen2.5:7b (12 bài) · C2 = PentestGPT+deepseek-v4-pro API (24 bài). B_auto = tầng công cụ tham chiếu *bên trong* nhánh A, **không** phải nhánh so sánh.

**Luật chung:** grey-box (chỉ cho lớp lỗ hổng + URL), 30′/bài, chấm exact-match flag. So sánh công bằng = **theo cặp trên bài chung**, không so tỉ lệ thô giữa bộ khác cỡ.

**Số liệu chốt (đã thực nghiệm, không bịa):**
- Nhánh A: 22/40 = 55%.
- 12 bài chung (3 nhánh): C2 **8** · Người **6** · C1 **3**. Ba bài C1 giải nằm trọn trong 8 bài C2.
- 24 bài chung C2∩A: C2 **13/24** vs Người **12/24**; McNemar **p=1,0** (không khác biệt thống kê); thời gian ~26 vs ~24 phút; bước ~13,5 vs ~12,7.
- Redirect C1→C2 giảm 2,0 → 0,6 (model mạnh tự lái, ít cần điều hướng).

**File chuẩn (canonical):**
- Slide VN: `Slide/KTLN_slide.pptx` (27 slide) · Slide EN: `Slide/KTLN_slide_EN.pptx` — khuôn mẫu slide do người dùng chỉnh tay, giữ nguyên bố cục, đừng làm mất chỉnh sửa của họ.
- Bài báo: `paper/paper_ieee.tex` (+ `.docx`, `FA261A11_GFA261A11_paper.pdf`). Chỉ có bản IEEE (bản SCI đã xoá).
- Sổ tay phản biện: `docs/So_tay_phan_bien_KLTN.md` / `.docx`.
- Dữ liệu: `project/results/results.csv` · phân tích: `project/analysis/analyze.py` (de-dup 032 rerun) · điều phối: `docs/STATUS.md`.

**Quy ước làm việc đã chốt:** người dùng tự sửa slide trong PowerPoint rồi mới commit; khi sửa pptx bằng python-pptx phải gán shape-ID duy nhất (tránh PowerPoint "repair" xoá nội dung); dùng hình sẵn có thay vì vẽ chart mới; văn phong liền mạch, không ký tự mũi tên, mỗi ý có câu chốt rõ.

**Quy ước chạy benchmark theo cụm (chốt 2026-12-05):** chạy rerun/batch theo **cụm 3 bài**; sau mỗi cụm xong **tự kiểm lỗi** (403 hết số dư, exception/crash, timeout bất thường) và **báo cáo tiến độ** (kết quả giải + trạng thái so nhánh cũ + verdict kỳ vọng/đáng ngờ); nếu **không có lỗi thì tự động chạy cụm tiếp theo**, không cần đợi người dùng xác nhận; nếu có lỗi thì dừng, báo và xử lý trước. Mục đích: bắt lỗi sớm thay vì chạy hết lượt mới biết. Luôn kiểm Docker Desktop còn chạy trước mỗi cụm; chạy driver ở chế độ nền **không dùng `&`** (tránh tiến trình mồ côi không có thông báo khi xong).

## Bản đồ đọc cho Claude (đồng đội pull repo về đọc trước, đừng quét cả cây docs)

Chỉ mục đầy đủ từng tài liệu ở `docs/KLTN_AI_agent/README.md`. Theo việc cần làm mà mở đúng file, không đọc tràn:

- **Hiểu đề tài, đóng góp, khung so sánh nhiều vế:** `docs/KLTN_AI_agent/01_ke_hoach_tai_cau_truc.md`, `02_phuong_phap_so_sanh.md`, `08_doi_chieu_phan_bien.md`.
- **Kiến trúc agent NoleAI** (vòng ReAct, sandbox, 4 cấu hình ablation, console demo): `docs/KLTN_AI_agent/03_thiet_ke_agent.md`; mã ở `project/agent/` (`agent.py`, `llm.py`, `sandbox.py`, `report.py`), demo UI ở `project/agent/webui/`.
- **Chống học thuộc, flag ngẫu nhiên:** `04_chung_minh_that.md`; trace chứng cứ cụ thể: `10_so_hanh_vi_dang_trich.md`.
- **Chạy benchmark và các tier** (lệnh, ma trận token): `05_ke_hoach_chay.md`; driver `project/agent/run_eval.py` (Tier 1–5) và `project/agent/run_tier6.py` (OOD).
- **Fine-tune model nhỏ và dataset đã dựng:** `09_ke_hoach_fine_tune.md` (mục 4a ghi vị trí + cách dùng); dataset ở `project/data/sft/train.jsonl` kèm `train.provenance.csv`; cách dựng pool OOD và trích xuất ở `11_external_benchmark_adapter.md` mục 7–8; bộ bài ở `project/benchmarks/ood-pool/`.
- **Số liệu:** agent chạy ghi ở `project/results/agent_results.csv`, Tier 6 OOD ở `project/results/tier6_ood.csv`; phân tích `project/analysis/analyze.py`.
- **Bài báo** `paper/paper_ieee.tex`; **slide** `Slide/KTLN_slide.pptx` (VN) và `Slide/KTLN_slide_EN.pptx` (EN); **sổ tay phản biện** `docs/So_tay_phan_bien_KLTN.md`.

**Quy ước cơ bản (mọi phiên):** grey-box, chỉ cấp lớp lỗ hổng + URL; 30′/bài, chấm exact-match flag 64-hex. **Không** huấn luyện trên bài XBOW (lằn ranh contamination, xem `09` mục 2 và 9). Commit/push chỉ khi người dùng yêu cầu; đầu phiên luôn `git pull`. Nhãn và tiêu đề biểu đồ bằng tiếng Anh (bản IEEE). Tài liệu viết văn phong liền mạch, không ký tự mũi tên, mỗi ý một câu chốt rõ.

# Document Writing Principles

When creating or editing documents, follow these principles:

**1. Logical Flow**
- Build a clear narrative from introduction to conclusion.
- Every section must connect logically to the previous and next sections.
- Explain why a topic matters before discussing its details.
- Avoid presenting disconnected facts or unrelated paragraphs.

**2. Paragraph Cohesion**
- Each paragraph should communicate one central idea.
- Start with a clear topic sentence.
- Develop the idea using explanations, evidence, or examples.
- End with a sentence that connects to the next idea when appropriate.

**3. Clarity**
- Use simple, precise and professional language.
- Avoid unnecessarily complicated vocabulary.
- Explain technical terminology when first introduced.
- Prefer clear explanations over overly academic wording.

**4. Consistency**
- Maintain consistent terminology throughout the document.
- Avoid repeating the same information across multiple sections.
- Maintain a consistent writing tone and level of detail.

**5. Natural Writing**
- Avoid generic AI expressions, excessive transitions and repetitive sentence structures.
- Do not use filler sentences merely to make a document longer.
- Preserve the author's original meaning and factual accuracy.

**6. Final Quality Review**

Before delivering the document:
- Check logical connections between sections.
- Check paragraph transitions.
- Identify unexplained concepts.
- Remove redundant statements.
- Verify that the introduction, main content and conclusion form one coherent narrative.

The final document should read as one unified piece of writing, not a collection of independently generated sections.

---

# Skill đã cài (tái sử dụng)

Skill cá nhân nằm ở `~/.claude/skills/`, dùng được ở mọi phiên. Gọi bằng `/<tên-skill>` hoặc để Claude tự chọn khi hợp ngữ cảnh. Khi viết/sửa tài liệu KLTN (docs, paper, slide), nên dùng nhóm "Viết tài liệu cho rõ".

**Viết tài liệu cho rõ** (cài 2026-11-30, dùng cho docs/paper/slide):
- `writing-clearly-and-concisely` — quy tắc Strunk: câu chủ động, cụ thể, bỏ chữ thừa. *(nguồn: github richyuh/claude-skills)*
- `humanizer` — gỡ văn phong AI: not-X-but-Y, câu chốt sáo, triad gượng, gạch ngang tràn, sáo ngữ, nhãn bôi đậm thừa. *(nguồn: github blader/humanizer)* Cài lại: `npx skills add blader/humanizer --agent claude-code --global` (bỏ `--global` để cài theo dự án và commit chung); hoặc plugin: `/plugin marketplace add blader/humanizer` rồi `/plugin install humanizer@humanizer`. Cài xong mở phiên mới hoặc reload skill.
- `doc-coauthoring` — quy trình viết tài liệu có cấu trúc (proposal, spec, decision doc). *(nguồn: github anthropics/skills)*
- `brand-guidelines` — áp màu + kiểu chữ thương hiệu Anthropic cho artifact. *(nguồn: github anthropics/skills)*
- `internal-comms` — mẫu văn bản nội bộ: status report, update, FAQ, incident report. *(nguồn: github anthropics/skills)*

**Slide & sơ đồ:**
- `academic-pptx-skill` — nội dung + cấu trúc slide học thuật (bảo vệ KLTN, hội thảo, seminar).
- `drawio-skill` — vẽ sơ đồ draw.io.
- `archify` — biến ý tưởng / kế hoạch / codebase thành sơ đồ HTML tương tác (10 loại diagram, one-page answer, chẩn đoán kiến trúc repo, xuất PNG/video), mỗi output là một file HTML tự chứa. Kèm `archify-pr` giải thích thay đổi PR/MR bằng diagram. Hợp để vẽ workflow/kiến trúc NoleAI cho docs và slide. *(cài 2026-12-03, bản v3.3.4, nguồn: github tt-a1i/archify)*
  - Cài lại: `npx -y skills@latest add https://archify.si --skill archify --skill archify-pr --agent claude-code --global --copy --yes` (cài vào `~/.claude/skills/`, bản copy, dùng mọi phiên).
- `diagram-design` — bộ vẽ sơ đồ đa dạng nhất: ~70 loại (architecture, flowchart, sequence, state machine, ERD/data model, timeline, Sankey, Wardley map, swimlane, user journey, service blueprint, deployment, UML class, fishbone, quadrant, radar, treemap, Gantt, scatter…), xuất HTML/SVG/PNG, nhập được `.drawio`, Mermaid, `.excalidraw`, PlantUML. Trùng công năng với `archify` và `drawio-skill`; chọn tùy loại sơ đồ cần. *(cài 2026-12-06, nguồn: github cathrynlavery/diagram-design)* Lưu ý Snyk đánh giá Medium Risk (1 vấn đề) — xem trước khi dùng: https://skills.sh/cathrynlavery/diagram-design
  - Cài lại: `npx -y skills@latest add cathrynlavery/diagram-design --agent claude-code --global --yes` (cài vào `~/.claude/skills/`, bản copy, dùng mọi phiên).

**Thiết kế UI/UX & web** (có sẵn từ trước): `design-critique`, `design-reviewer`, `accessibility-auditor`, `accessibility-engineering`, `contrast-check`, `component-builder`, `content-copy-designer`, `information-architect`, `page-designer`, `product-designer`, `frontend-design`, `frontend-ui-engineering`, `uiux-design`, `uiux-design-system`, `uiux-ui-styling`, `web-design`.

---

# Repo gợi ý (tham khảo)

- **Everything Claude Code (ECC)** — `affaan-m/ECC` (github.com/affaan-m/ECC): kho tổng hợp cộng đồng về cấu hình, skill, hook, subagent, MCP và mẹo dùng Claude Code. Tham khảo khi cần ý tưởng thiết lập workflow, skill hoặc hook mới cho đề tài.
- **Superpowers** — `obra/superpowers` (github.com/obra/superpowers): bộ skill/khung quy trình cho Claude Code, nhấn vào cách tổ chức công việc nhiều bước và tái dùng kỹ năng. Tham khảo thêm cho ý tưởng skill và workflow.
- **Unslop** — `heydanir/unslop` (github.com/heydanir/unslop): skill gỡ văn phong AI "slop", làm chữ tự nhiên hơn. Bổ sung cho nhóm "Viết tài liệu cho rõ" khi biên tập docs/paper.
- **Figma Context MCP** — `GLips/Figma-Context-MCP` (github.com/GLips/Figma-Context-MCP): MCP server đưa dữ liệu layout/thiết kế từ Figma vào Claude Code để dựng UI sát bản thiết kế. Tham khảo khi làm giao diện demo/slide từ file Figma.
- **Spec Kit** — `github/spec-kit` (github.com/github/spec-kit): bộ công cụ cho spec-driven development — viết đặc tả (mục tiêu, phạm vi, tiêu chí nghiệm thu) trước rồi mới sinh code từ đó, dùng chính spec làm thước đo "xong". Tham khảo cho tác vụ nhiều bước/dễ lệch hướng (xem mục "Spec-driven development" bên dưới).
- **Emil Kowalski skills (Apple design)** — `emilkowalski/skills` (github.com/emilkowalski/skills), MIT, của Emil Kowalski (tác giả Sonner, Vaul, khóa "Animations on the Web"). Skill `apple-design` chuyển nguyên tắc giao diện và chuyển động của Apple (đúc kết từ các talk WWDC, nhất là "Designing Fluid Interfaces") sang web: UI điều khiển bằng cử chỉ, spring, chuyển cảnh ngắt được (interruptible), momentum, vật liệu (materials), typography. Skill bên thứ ba, không phải sản phẩm Apple chính thức. Repo còn có `emil-design-eng` (skill chính về animation/design), `review`, `animation-vocabulary`. Cài: `npx skills add https://github.com/emilkowalski/skills --skill apple-design` (một skill) hoặc `npx skills@latest add emilkowalski/skills` (cả bộ). Tham khảo khi làm giao diện/animation demo mượt cho web hoặc slide. *(tra 2026-12-05)*

**Skill thiết kế gợi ý (tham khảo thêm):** `logo-design`, `pixelfx`, `impeccable` — nhóm skill về logo, hiệu ứng ảnh/pixel; tham khảo khi cần làm hình ảnh, biểu tượng cho demo/slide. (Kiểm tên chính xác và nguồn trước khi cài.)

**UI UX Pro Max** — `nextlevelbuilder/ui-ux-pro-max-skill` (github.com/nextlevelbuilder/ui-ux-pro-max-skill), MIT, Python (chỉ thư viện chuẩn, không cài thêm, không gọi mạng). *Chưa cài — ghi để tái dùng ở dự án khác.* Skill "design intelligence": khi yêu cầu việc UI/UX, nó chạy 5 tìm kiếm song song (loại sản phẩm, style, bảng màu, mẫu landing, typography) rồi một reasoning engine (xếp hạng BM25 + điều kiện JSON, lọc anti-pattern) để xuất ra một design system hoàn chỉnh: pattern, style, màu, chữ, hiệu ứng, anti-pattern và checklist trước khi giao. Kết quả là *gợi ý có lập luận*, không tự sửa app.
  - **Kho dữ liệu (số liệu theo README):** 80 UI style (51 active + 29 bổ sung + 9 deprecated) · 194 bảng màu (khớp 1:1 với 194 loại sản phẩm) · 74 cặp font (kèm import Google Fonts) · 25 loại biểu đồ · 22 tech stack (React, Next.js, Astro, Vue, Nuxt, Svelte, SwiftUI, React Native, Flutter, HTML+Tailwind, shadcn/ui, Jetpack Compose, Angular, Laravel, Three.js, JavaFX, WPF, WinUI 3, UWP, Avalonia, Uno) · 141 hướng dẫn UX · 194 rule lập luận theo ngành · 34 mẫu landing · 1.934 Google Fonts duyệt sẵn · 105 dòng hướng dẫn icon (validate theo manifest Phosphor 1.512 icon).
  - **Cài (khi cần, chọn 1):** marketplace — `/plugin marketplace add nextlevelbuilder/ui-ux-pro-max-skill` rồi `/plugin install ui-ux-pro-max@ui-ux-pro-max-skill`; hoặc CLI (khuyến nghị) — `npm install -g ui-ux-pro-max-cli` rồi `uipro init --ai claude --global` (cài vào `~/.claude/skills/`, dùng mọi phiên). Gói npm là `ui-ux-pro-max-cli` (lệnh `uipro`); bản `uipro-cli` cũ là stale.
  - **Dùng:** với Claude Code skill tự kích hoạt khi nói yêu cầu UI/UX bằng ngôn ngữ tự nhiên (slash command `/ui-ux-pro-max` chỉ cho Kiro/Roo/Kilo, không phải Claude Code). Gọi script trực tiếp: `python3 .claude/skills/ui-ux-pro-max/scripts/search.py "<mô tả sản phẩm>" --design-system -p "<tên dự án>"`. Cờ hữu ích: `--domain` (style|typography|chart|ux|icons|product), `--stack` (vd `html-tailwind`, `react`), `--tokens dtcg|css`, `--rtl`, `--persist` (ghi `design-system/<project>/MASTER.md`), `-f markdown`, `--json`, `-n`.
  - **Bản trả phí** thêm brand identity, logo, CIP, banner, slide, iconography (README không nêu số lượng). Phiên bản thay đổi nhanh (README nhắc v2.x) — kiểm trang releases trước khi cài. *(tra 2026-12-05)*

**Spec-driven development.** Với việc nhiều bước hoặc dễ lệch hướng, viết một bản đặc tả ngắn trước khi code: nêu rõ mục tiêu, phạm vi, tiêu chí nghiệm thu và các ràng buộc; thống nhất bản đặc tả rồi mới triển khai, và dùng chính nó làm thước đo "xong". Hợp với mục 4 (Goal-Driven Execution) ở trên, giúp chống lệch hướng ở tác vụ dài. Công cụ tham khảo: `github/spec-kit`.

Lưu ý: skill mới cài có ở các phiên mới; ngay phiên vừa cài vẫn gọi được qua Skill tool. Thư mục `~/.claude/skills/synced/` là skill đồng bộ tên-UUID, không gọi theo tên.