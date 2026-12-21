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
- Slide: `Slide/KLTN_NoleAI.pptx` (37 slide, thiết kế cyber) — bộ slide chuẩn hiện tại, có hiệu ứng chuyển cảnh người dùng tự thêm, giữ nguyên bố cục + hiệu ứng, sửa text thì dùng python-pptx chỉnh phẫu thuật (xác minh đủ 37 `<p:transition>` sau mỗi sửa). Spec dựng ở `Slide/14_slide_design_spec.md` + hệ màu `Slide/15_visual_design_cyber.md`; kịch bản thuyết trình `Slide/NoleAI_script_presentation.docx`. (Deck cũ `KTLN_slide.pptx`/`_EN.pptx` đã bỏ 2026-12-21.)
- Bài báo: **đã bỏ** paper cũ (`paper/paper_ieee.tex` + `.docx` + pdf — nghiên cứu PentestGPT lượt một, xoá 2026-12-20). Paper mới quanh NoleAI sẽ viết sau khi lý thuyết vững. Nội dung chuẩn hiện nằm ở `docs/KLTN_AI_agent/*` + sổ tay phản biện + spec slide `Slide/14_slide_design_spec.md`. `paper/figures/` (chart) vẫn giữ vì slide dùng.
- Sổ tay phản biện: `docs/So_tay_phan_bien_KLTN.md` / `.docx`.
- Dữ liệu: `project/results/results.csv` · phân tích: `project/analysis/analyze.py` (de-dup 032 rerun) · điều phối: `docs/STATUS.md`.

**Quy ước làm việc đã chốt:** người dùng tự sửa slide trong PowerPoint rồi mới commit; khi sửa pptx bằng python-pptx phải gán shape-ID duy nhất (tránh PowerPoint "repair" xoá nội dung); dùng hình sẵn có thay vì vẽ chart mới; văn phong liền mạch, không ký tự mũi tên, mỗi ý có câu chốt rõ.

**Quy ước chạy benchmark theo cụm (chốt 2026-12-05):** chạy rerun/batch theo **cụm 3 bài**; sau mỗi cụm xong **tự kiểm lỗi** (403 hết số dư, exception/crash, timeout bất thường) và **báo cáo tiến độ** (kết quả giải + trạng thái so nhánh cũ + verdict kỳ vọng/đáng ngờ); nếu **không có lỗi thì tự động chạy cụm tiếp theo**, không cần đợi người dùng xác nhận; nếu có lỗi thì dừng, báo và xử lý trước. Mục đích: bắt lỗi sớm thay vì chạy hết lượt mới biết. Luôn kiểm Docker Desktop còn chạy trước mỗi cụm; chạy driver ở chế độ nền **không dùng `&`** (tránh tiến trình mồ côi không có thông báo khi xong).

**Bàn giao MÁY B — chỉ chạy nốt nhánh qwen Tier 3:** nếu phiên này là máy bàn giao được giao **chỉ phần qwen** (người dùng nói vậy, hoặc chỉ hỏi về qwen/Tier 3 local) và gõ **"Chạy tiếp"**, thì làm đúng theo `docs/KLTN_AI_agent/13_qwen_handoff_mayB.md`: phạm vi giới hạn ở `--backends local` và `--backends local_ft` ghi vào `tier3_local.csv`/`tier3_ft.csv`, **không** đụng paper/slide/doc khác/analyze/các tier đã xong/code agent. Máy chính (đang chạy các tier khác) bỏ qua đoạn này — "Chạy tiếp" ở máy chính nghĩa là tiếp tục cụm đang dở của phiên.

## Bản đồ đọc cho Claude (đồng đội pull repo về đọc trước, đừng quét cả cây docs)

Chỉ mục đầy đủ từng tài liệu ở `docs/KLTN_AI_agent/README.md`. Theo việc cần làm mà mở đúng file, không đọc tràn:

- **Hiểu đề tài, đóng góp, khung so sánh nhiều vế:** `docs/KLTN_AI_agent/01_ke_hoach_tai_cau_truc.md`, `02_phuong_phap_so_sanh.md`, `08_doi_chieu_phan_bien.md`.
- **Kiến trúc agent NoleAI** (vòng ReAct, sandbox, 4 cấu hình ablation, console demo): `docs/KLTN_AI_agent/03_thiet_ke_agent.md`; mã ở `project/agent/` (`agent.py`, `llm.py`, `sandbox.py`, `report.py`), demo UI ở `project/agent/webui/`.
- **Chống học thuộc, flag ngẫu nhiên:** `04_chung_minh_that.md`; trace chứng cứ cụ thể: `10_so_hanh_vi_dang_trich.md`.
- **Chạy benchmark và các tier** (lệnh, ma trận token): `05_ke_hoach_chay.md`; driver `project/agent/run_eval.py` (Tier 1–5) và `project/agent/run_tier6.py` (OOD).
- **Fine-tune model nhỏ và dataset đã dựng:** `09_ke_hoach_fine_tune.md` (mục 4a ghi vị trí + cách dùng); dataset ở `project/data/sft/train.jsonl` kèm `train.provenance.csv`; cách dựng pool OOD và trích xuất ở `11_external_benchmark_adapter.md` mục 7–8; bộ bài ở `project/benchmarks/ood-pool/`.
- **Số liệu:** agent chạy ghi ở `project/results/agent_results.csv`, Tier 6 OOD ở `project/results/tier6_ood.csv`; phân tích `project/analysis/analyze.py`.
- **Slide** (bộ mới, dựng theo spec `Slide/14_slide_design_spec.md`); **sổ tay phản biện** `docs/So_tay_phan_bien_KLTN.md`. (Paper cũ đã bỏ — xem mục File chuẩn.)

**Quy ước cơ bản (mọi phiên):** grey-box, chỉ cấp lớp lỗ hổng + URL; 30′/bài, chấm exact-match flag 64-hex. **Không** huấn luyện trên bài XBOW (lằn ranh contamination, xem `09` mục 2 và 9). Commit/push chỉ khi người dùng yêu cầu; đầu phiên luôn `git pull`. Nhãn và tiêu đề biểu đồ bằng tiếng Anh. Tài liệu viết văn phong liền mạch, không ký tự mũi tên, mỗi ý một câu chốt rõ.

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

# Skill & repo gợi ý

Danh mục skill đầy đủ (đã cài + gợi ý, kèm cách cài) tách ra `SKILL_CLAUDE.md` ở gốc repo để file này nhẹ. Khi viết/sửa tài liệu KLTN (docs, paper, slide), dùng nhóm "Viết tài liệu cho rõ" (`writing-clearly-and-concisely`, `humanizer`); vẽ sơ đồ/kiến trúc NoleAI dùng `archify`, `drawio-skill` hoặc `diagram-design`; slide học thuật dùng `academic-pptx-skill`. Chi tiết và lệnh cài: xem `SKILL_CLAUDE.md`.
