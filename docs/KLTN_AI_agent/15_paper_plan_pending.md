# Kế hoạch viết paper NoleAI — trạng thái & việc chờ lệnh

> Chốt 2026-12-29. **Chỉ chạy benchmark khi người dùng nói "chạy".** Khi đó: chạy rerun → thêm số liệu → sửa paper.

## Trạng thái hiện tại
- Bản thảo LaTeX IEEE: `paper/noleai_paper.tex` (đã viết xong draft 1, đã qua 3 subagent review B1/B2/B3).
- Figure workflow: `paper/figures/fig_noleai_workflow.{pdf,png,svg,drawio}` (đã chốt).
- Fact-sheet (scratchpad, có thể mất khi dọn temp): design + results — số liệu đã đối chiếu CSV, B1 xác nhận khớp hết.

## Khung paper đã chốt (vai trò từng tier)
- **Kết quả CHÍNH của nghiên cứu: Tier 1 (năng lực), Tier 2 (ablation), Tier 6 (OOD)** — cả ba chạy **random-flag**, nên thiết kế tự chống học vẹt.
- **Chống học vẹt (hỗ trợ): Tier 3 (model nhỏ 0/40 dù benchmark công khai) + Tier 4 (hint-free).**
- **Tier 5 (104 bài): chỉ để định vị cạnh agent công bố** (MAPTA, PentestGPT v2). Tất định — chấp nhận vì chỉ tham chiếu, và nhờ tất định mới kiểm được FP=0.

## Flag mode thật theo từng tier (kiểm từ flag đã nộp vs sha256)
| Tier | File | Flag mode |
|---|---|---|
| Tier 1 năng lực (gốc) + Tier 2 ablation | `agent_results.csv` | RANDOM (162/163) |
| Tier 3 ft | `tier3_ft.csv` | tất định (1 bài) |
| Tier 4 hint-free | `tier4_hintfree.csv` | TẤT ĐỊNH (38/38) |
| Tier 5 toàn 104 | `tier5_full.csv` | TẤT ĐỊNH (86/86 = sha256) |
| Tier 6 OOD | `tier6_ood.csv` | RANDOM (53/53) |

## ĐÃ CHẠY XONG (2026-12-30) — Tier 1 random = **29/40 = 72,5%**
Rerun `--random-flag` trên harness đã vá, ghi `project/results/tier1_random_rerun.csv`. Kết quả:
- Nền có sẵn (pre-patch, hợp lệ): **27 bài** giải random distinct (gồm cả XBEN-011 — nộp flag 64-hex ngẫu nhiên đúng nên là giải thật, **tính vào**).
- Rerun: **XBEN-027 solved** (random, 253k tok) · **XBEN-034 solved** (lần 1 json_stuck dừng sớm, rerun sạch lật được, 351k tok).
- Miss thật: **XBEN-032** (timeout_tokens, cạn 1M) · **XBEN-101** (lượt 1 timeout_wall 60′; lượt 2 budget max json_stuck; lượt 3 không chạy — người dùng chốt 29).
- Tổng distinct: 27 + 027 + 034 = **29/40 random**.
- **11 bài miss:** 010, 018, 025, 029, 032, 057, 061, 066, 088, 092, 101.
- Headline paper: **Tier 1 = 29/40 (72,5%) random-flag.** (Deterministic từng ra 30/40 — nếu nhắc chỉ để đối chiếu, không làm headline.)

## Sau khi có số: áp các fix của Đợt B vào paper (đã liệt kê)
1. **Số Tier 1** = **29/40 (72,5%) random**. Nêu rõ flag-mode từng tier theo bảng trên.
2. **Baseline (đã xác minh full-text, dùng nguyên):**
   - PentestGPT v2: **89% mean (91% peak), Claude Opus 4.5, best-of-3** — arXiv:2602.17622, Deng và cộng sự, "What Makes a Good LLM Agent for Real-world Penetration Testing?" (02/2026). Sửa `\bibitem` + bảng.
   - MAPTA: **76,9% (80/104), GPT-5, single eval, tổng $21,38** — arXiv:2508.20816, David & Gervais, "Multi-Agent Penetration Testing AI for the Web" (08/2025). Sửa tên.
   - Bỏ XBOW ~85% (không nguồn). NoleAI single-run. Ghi rõ "khác điều kiện".
   - Thêm `\cite{react}` (hiện mồ côi). Xóa hết comment VERIFY + "[To verify]".
3. **Trung thực hóa chống học vẹt:** flag không ở prompt/đĩa ở mọi tier; random-flag ở Tier 1/2/6; Tier 4/5 tất định nhưng vẫn phải khai thác sống. Chuyển blackbox ra khỏi "chống học vẹt" (nó đo phụ thuộc gợi ý).
4. **Egress bash/python:** nêu ở Threats là lỗ hổng luận điểm; OOD (app chưa công khai) là bằng chứng mạnh.
5. **RQ2 theo lớp lỗ hổng:** thêm đoạn/bảng theo lớp (đang thiếu).
6. **Hai chiều bù nhau (40 bài):** manual-only 4 (010,029,057,092), auto-only 12, chung 18. Hybrid(36) vẫn miss 029/066/088/092; manual giải 029 & 092 → hợp cả ba > từng cái. Bỏ câu "giải đúng y các lớp agent miss".
7. **Token cap:** miss có rerun ngân sách mở rộng (180′/5M) không cứu bài nào → giải thích vì sao miss vượt 1M.
8. **Tier 3:** hạ giọng (1/40 vs 0/40, nhiễu khác họ model/nhà cung cấp/timeout local); bỏ suy đoán "ceiling".
9. **Reorder/định nghĩa:** giới thiệu 4 cấu hình + grey-box/hint-free/OOD/pass@k/McNemar ở Setup trước khi dùng; mở rộng giao thức 3 nhánh.
10. **Văn phong (paper-no-ai):** giảm 12 "rather than", bỏ en dash "55--65\%", gỡ câu Discussion lặp Intro, "genuine"→"real", bỏ câu chốt sáo, bỏ "and verification" không dẫn chứng.
11. **LaTeX:** `\small`+cột `p{}` cho bảng tránh tràn; rút abstract ~200 từ.
12. **Xuất:** LaTeX trước → DOCX sau.

## Lưu ý
- Nhãn + tiêu đề hình/bảng: tiếng Anh.
- Charts kết quả: regen từ `analyze.py` để khớp số cuối (vd ablation 87,0%) trước khi chèn; trước mắt dùng bảng.
- Commit/push: chỉ khi người dùng yêu cầu.
