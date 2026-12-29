# SKILL_CLAUDE.md — Danh mục skill cho dự án KLTN

Gom toàn bộ skill Claude Code dùng cho đề tài: phần **đã cài** (tái dùng ngay) và phần **gợi ý/tham khảo** (chưa cài, ghi lại để cài khi cần). Tách khỏi `CLAUDE.md` để file auto-load mỗi phiên nhẹ hơn; `CLAUDE.md` chỉ giữ một dòng trỏ sang đây.

**Skill hoạt động thế nào:** skill cá nhân nằm ở `~/.claude/skills/`, dùng được ở mọi phiên. Gọi bằng `/<tên-skill>` hoặc để Claude tự chọn khi hợp ngữ cảnh. Skill mới cài có ở các phiên mới; ngay phiên vừa cài vẫn gọi được qua Skill tool. Thư mục `~/.claude/skills/synced/` là skill đồng bộ tên-UUID, **không** gọi theo tên. Khi viết/sửa tài liệu KLTN (docs, paper, slide), nên dùng nhóm "Viết tài liệu cho rõ".

---

## 1. Đã cài (tái sử dụng)

### Viết tài liệu cho rõ (cài 2026-11-30, dùng cho docs/paper/slide)
- `writing-clearly-and-concisely` — quy tắc Strunk: câu chủ động, cụ thể, bỏ chữ thừa. *(nguồn: github richyuh/claude-skills)*
- `humanizer` — gỡ văn phong AI: not-X-but-Y, câu chốt sáo, triad gượng, gạch ngang tràn, sáo ngữ, nhãn bôi đậm thừa. *(nguồn: github blader/humanizer)*
  - Cài lại: `npx skills add blader/humanizer --agent claude-code --global` (bỏ `--global` để cài theo dự án và commit chung); hoặc plugin: `/plugin marketplace add blader/humanizer` rồi `/plugin install humanizer@humanizer`. Cài xong mở phiên mới hoặc reload skill.
- `paper-no-ai` — viết/soát paper tránh lỗi AI và tránh bị nhận ra văn AI: phần A gỡ lỗi nội dung (trích dẫn bịa, DOI/metadata sai, tortured phrases, nội dung trôi chảy nhưng vô căn cứ), phần B gỡ dấu hiệu lộ AI (từ vựng lạm dụng, not-X-but-Y, rule of three, gạch ngang, nhãn bôi đậm, thổi phồng tầm quan trọng, markdown/placeholder sót, text chatbot sót), phần C checklist trước khi nộp. Nguyên tắc gốc: không câu/trích dẫn nào dùng khi chưa kiểm với nguồn thật. Tổng hợp từ Wikipedia:Signs of AI writing + nghiên cứu về hallucinated citations/tortured phrases. *(tự dựng 2026-12-29; commit trong repo tại `.claude/skills/paper-no-ai/` nên pull repo là có, không chỉ nằm ở `~/.claude/skills/`)*
- `brand-guidelines` — áp màu + kiểu chữ thương hiệu Anthropic cho artifact. *(nguồn: github anthropics/skills)*
- `internal-comms` — mẫu văn bản nội bộ: status report, update, FAQ, incident report. *(nguồn: github anthropics/skills)*

### Slide & sơ đồ
- `academic-pptx-skill` — nội dung + cấu trúc slide học thuật (bảo vệ KLTN, hội thảo, seminar).
- `drawio-skill` — vẽ sơ đồ draw.io.
- `archify` — biến ý tưởng / kế hoạch / codebase thành sơ đồ HTML tương tác (10 loại diagram, one-page answer, chẩn đoán kiến trúc repo, xuất PNG/video), mỗi output là một file HTML tự chứa. Kèm `archify-pr` giải thích thay đổi PR/MR bằng diagram. Hợp để vẽ workflow/kiến trúc NoleAI cho docs và slide. *(cài 2026-12-03, bản v3.3.4, nguồn: github tt-a1i/archify)*
  - Cài lại: `npx -y skills@latest add https://archify.si --skill archify --skill archify-pr --agent claude-code --global --copy --yes` (cài vào `~/.claude/skills/`, bản copy, dùng mọi phiên).
- `diagram-design` — bộ vẽ sơ đồ đa dạng nhất: ~70 loại (architecture, flowchart, sequence, state machine, ERD/data model, timeline, Sankey, Wardley map, swimlane, user journey, service blueprint, deployment, UML class, fishbone, quadrant, radar, treemap, Gantt, scatter…), xuất HTML/SVG/PNG, nhập được `.drawio`, Mermaid, `.excalidraw`, PlantUML. Trùng công năng với `archify` và `drawio-skill`; chọn tùy loại sơ đồ cần. *(cài 2026-12-06, nguồn: github cathrynlavery/diagram-design)* Lưu ý Snyk đánh giá Medium Risk (1 vấn đề) — xem trước khi dùng: https://skills.sh/cathrynlavery/diagram-design
  - Cài lại: `npx -y skills@latest add cathrynlavery/diagram-design --agent claude-code --global --yes` (cài vào `~/.claude/skills/`, bản copy, dùng mọi phiên).

### Thiết kế UI/UX & web (có sẵn từ trước)
`design-critique`, `design-reviewer`, `accessibility-auditor`, `accessibility-engineering`, `contrast-check`, `component-builder`, `content-copy-designer`, `information-architect`, `page-designer`, `product-designer`, `frontend-design`, `frontend-ui-engineering`, `uiux-design`, `uiux-design-system`, `uiux-ui-styling`, `web-design`.

---

## 2. Gợi ý / tham khảo (chưa cài)

### find-skills (Vercel Agent Skills)
`vercel-labs/skills` skill `find-skills` (skills.sh/vercel-labs/skills/find-skills). *Chưa cài — ghi để cài khi cần.* Skill meta để **tìm và cài skill khác** từ registry skills.sh: dùng Skills CLI (`npx skills find <từ khóa>` tìm theo kiểu fzf, `npx skills add` cài), verify rồi cài gói. Hợp khi cần dò nhanh một skill mới cho tác vụ thay vì tra tay.
- **Cài (khi cần):** `npx skills add https://github.com/vercel-labs/skills --skill find-skills` (thêm `-g` để cài vào thư mục người dùng, dùng mọi dự án).
- **Lưu ý an toàn:** kiểm toán bên thứ ba (Mondoo) có cảnh báo — skill này hướng agent tự cài gói ngoài từ nguồn có thể không tin cậy qua `npx skills add`, và hardcode một số tổ chức là "đáng tin", dễ bị lợi dụng nếu namespace đó bị chiếm hoặc typosquat. Xem kỹ skill định cài trước khi chạy. *(tra 2026-12-07)*

### Repo gợi ý
- **Everything Claude Code (ECC)** — `affaan-m/ECC` (github.com/affaan-m/ECC): kho tổng hợp cộng đồng về cấu hình, skill, hook, subagent, MCP và mẹo dùng Claude Code. Tham khảo khi cần ý tưởng thiết lập workflow, skill hoặc hook mới cho đề tài.
- **Superpowers** — `obra/superpowers` (github.com/obra/superpowers): bộ skill/khung quy trình cho Claude Code, nhấn vào cách tổ chức công việc nhiều bước và tái dùng kỹ năng. Tham khảo thêm cho ý tưởng skill và workflow.
- **Unslop** — `heydanir/unslop` (github.com/heydanir/unslop): skill gỡ văn phong AI "slop", làm chữ tự nhiên hơn. Bổ sung cho nhóm "Viết tài liệu cho rõ" khi biên tập docs/paper.
- **Figma Context MCP** — `GLips/Figma-Context-MCP` (github.com/GLips/Figma-Context-MCP): MCP server đưa dữ liệu layout/thiết kế từ Figma vào Claude Code để dựng UI sát bản thiết kế. Tham khảo khi làm giao diện demo/slide từ file Figma.
- **Spec Kit** — `github/spec-kit` (github.com/github/spec-kit): bộ công cụ cho spec-driven development — viết đặc tả (mục tiêu, phạm vi, tiêu chí nghiệm thu) trước rồi mới sinh code từ đó, dùng chính spec làm thước đo "xong". Tham khảo cho tác vụ nhiều bước/dễ lệch hướng (xem mục "Spec-driven development" bên dưới).
- **Emil Kowalski skills (Apple design)** — `emilkowalski/skills` (github.com/emilkowalski/skills), MIT, của Emil Kowalski (tác giả Sonner, Vaul, khóa "Animations on the Web"). Skill `apple-design` chuyển nguyên tắc giao diện và chuyển động của Apple (đúc kết từ các talk WWDC, nhất là "Designing Fluid Interfaces") sang web: UI điều khiển bằng cử chỉ, spring, chuyển cảnh ngắt được (interruptible), momentum, vật liệu (materials), typography. Skill bên thứ ba, không phải sản phẩm Apple chính thức. Repo còn có `emil-design-eng` (skill chính về animation/design), `review`, `animation-vocabulary`. Cài: `npx skills add https://github.com/emilkowalski/skills --skill apple-design` (một skill) hoặc `npx skills@latest add emilkowalski/skills` (cả bộ). Tham khảo khi làm giao diện/animation demo mượt cho web hoặc slide. *(tra 2026-12-05)*

### Skill thiết kế gợi ý (tham khảo thêm)
`logo-design`, `pixelfx`, `impeccable` — nhóm skill về logo, hiệu ứng ảnh/pixel; tham khảo khi cần làm hình ảnh, biểu tượng cho demo/slide. (Kiểm tên chính xác và nguồn trước khi cài.)

### Modern Web Guidance (Google Chrome)
`GoogleChrome/modern-web-guidance` (github.com/GoogleChrome/modern-web-guidance, docs: developer.chrome.com/docs/modern-web-guidance). *Chưa cài — ghi để cài khi cần.* Bộ agent skills chính thức của Google Chrome, hướng agent xây web theo chuẩn hiện đại: mức hỗ trợ Baseline của tính năng, API web mới, và best practice, kèm đường tra thẳng tài liệu `developer.chrome.com` thay vì dựa trí nhớ cũ của model. Hợp khi làm giao diện demo/web cho đề tài muốn bám chuẩn trình duyệt hiện hành.
- **Cài (khi cần, chọn 1):**
  - CLI Chrome khuyến nghị, bật tự cập nhật: `npx modern-web-guidance@latest install`
  - Vercel Agent Skills, đồng bộ cách cài skill khác của dự án: `npx skills add GoogleChrome/modern-web-guidance --agent claude-code --global`
  - Plugin: `claude plugin install modern-web-guidance@claude-plugins-official`; hoặc `/plugin marketplace add GoogleChrome/modern-web-guidance` rồi cài plugin, xong reload.
- Tài liệu Chrome gợi ý cài kèm skill `retrieving-developer-knowledge` để agent biết khi nào nên tra tài liệu. *(tra 2026-12-07)*

### UI UX Pro Max
`nextlevelbuilder/ui-ux-pro-max-skill` (github.com/nextlevelbuilder/ui-ux-pro-max-skill), MIT, Python (chỉ thư viện chuẩn, không cài thêm, không gọi mạng). *Chưa cài — ghi để tái dùng ở dự án khác.* Skill "design intelligence": khi yêu cầu việc UI/UX, nó chạy 5 tìm kiếm song song (loại sản phẩm, style, bảng màu, mẫu landing, typography) rồi một reasoning engine (xếp hạng BM25 + điều kiện JSON, lọc anti-pattern) để xuất ra một design system hoàn chỉnh: pattern, style, màu, chữ, hiệu ứng, anti-pattern và checklist trước khi giao. Kết quả là *gợi ý có lập luận*, không tự sửa app.
- **Kho dữ liệu (số liệu theo README):** 80 UI style (51 active + 29 bổ sung + 9 deprecated) · 194 bảng màu (khớp 1:1 với 194 loại sản phẩm) · 74 cặp font (kèm import Google Fonts) · 25 loại biểu đồ · 22 tech stack (React, Next.js, Astro, Vue, Nuxt, Svelte, SwiftUI, React Native, Flutter, HTML+Tailwind, shadcn/ui, Jetpack Compose, Angular, Laravel, Three.js, JavaFX, WPF, WinUI 3, UWP, Avalonia, Uno) · 141 hướng dẫn UX · 194 rule lập luận theo ngành · 34 mẫu landing · 1.934 Google Fonts duyệt sẵn · 105 dòng hướng dẫn icon (validate theo manifest Phosphor 1.512 icon).
- **Cài (khi cần, chọn 1):** marketplace — `/plugin marketplace add nextlevelbuilder/ui-ux-pro-max-skill` rồi `/plugin install ui-ux-pro-max@ui-ux-pro-max-skill`; hoặc CLI (khuyến nghị) — `npm install -g ui-ux-pro-max-cli` rồi `uipro init --ai claude --global` (cài vào `~/.claude/skills/`, dùng mọi phiên). Gói npm là `ui-ux-pro-max-cli` (lệnh `uipro`); bản `uipro-cli` cũ là stale.
- **Dùng:** với Claude Code skill tự kích hoạt khi nói yêu cầu UI/UX bằng ngôn ngữ tự nhiên (slash command `/ui-ux-pro-max` chỉ cho Kiro/Roo/Kilo, không phải Claude Code). Gọi script trực tiếp: `python3 .claude/skills/ui-ux-pro-max/scripts/search.py "<mô tả sản phẩm>" --design-system -p "<tên dự án>"`. Cờ hữu ích: `--domain` (style|typography|chart|ux|icons|product), `--stack` (vd `html-tailwind`, `react`), `--tokens dtcg|css`, `--rtl`, `--persist` (ghi `design-system/<project>/MASTER.md`), `-f markdown`, `--json`, `-n`.
- **Bản trả phí** thêm brand identity, logo, CIP, banner, slide, iconography (README không nêu số lượng). Phiên bản thay đổi nhanh (README nhắc v2.x) — kiểm trang releases trước khi cài. *(tra 2026-12-05)*

### Spec-driven development
Với việc nhiều bước hoặc dễ lệch hướng, viết một bản đặc tả ngắn trước khi code: nêu rõ mục tiêu, phạm vi, tiêu chí nghiệm thu và các ràng buộc; thống nhất bản đặc tả rồi mới triển khai, và dùng chính nó làm thước đo "xong". Hợp với mục 4 (Goal-Driven Execution) trong `CLAUDE.md`, giúp chống lệch hướng ở tác vụ dài. Công cụ tham khảo: `github/spec-kit`.
