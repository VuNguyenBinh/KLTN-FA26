# Tổng kết toàn bộ tier — số liệu và hành vi để phân tích

Bản này gom đủ số liệu và chỉ chỗ lưu hành vi (trace) của từng tier, để phân tích về sau mà không phải dò lại. Mọi con số lấy trực tiếp từ các file CSV trong `project/results/`; không ước lượng.

## Nguồn dữ liệu

| Tier | File số liệu | Dòng | Giải | Backend | Cấu hình |
|---|---|---|---|---|---|
| 1 (năng lực) + 2 (ablation) | `project/results/agent_results.csv` | 278 | 162 | api | full 116, noplan 54, http_only 54, blackbox 54 |
| 3 (so model, local) | `project/results/tier3_local.csv` | 40 | 0 | local (qwen2.5:7b) | full |
| 3 (so model, fine-tune) | `project/results/tier3_ft.csv` | 40 | 1 | local_ft (qwen-pentest-ft) | full |
| 4 (hint-free) | `project/results/tier4_hintfree.csv` | 57 | 38 | api | full |
| 5 (toàn XBOW) | `project/results/tier5_full.csv` | 104 | 86 | api | full |
| 6 (OOD ngoài XBOW) | `project/results/tier6_ood.csv` | 60 | 53 | api | full |

Mỗi dòng CSV có cột `trace_file` trỏ tới trace hành vi dạng JSON. Cấu trúc CSV: `benchmark_id, config, backend, repeat, solved, flag_submitted, stop_reason, steps, wall_s, calls, prompt_tokens, completion_tokens, total_tokens, difficulty, vuln_class, [budget], trace_file`.

## Hành vi (trace) — nơi lưu và cách lấy

Trace đầy đủ từng bước (thought, tool, lệnh, observation) nằm ở `project/logs/agent/*.json`. **Thư mục này bị `.gitignore` (`/project/logs/`), nên trace không đi theo git.** Hiện có 727 trace trên máy gốc.

Để phân tích hành vi trên máy khác, dùng kênh riêng:
- Trace nhánh qwen chạy ở máy khác (máy B) gửi về máy A bằng **một file zip** (`python project/tools/zip_qwen_results.py`), không qua git. Xem `13_qwen_handoff_mayB.md`.
- `project/results/qwen_traces/` (được git track) giữ **80 trace** Tier 3 qwen: 40 bài base (`*_local_*.json`) + 40 bài fine-tune (`*_local_ft_*.json`), do máy B gửi về qua zip ngày 2026-12-18.
- Trace nhánh api (Tier 1/2/4/5/6) chỉ có trên máy gốc; nếu cần phân tích ở máy khác thì nén `logs/agent/` gửi riêng.

Báo cáo PDF định dạng (`report.py`) chỉ sinh khi chạy tay: hiện 6 file ở `project/logs/agent/reports/`. Phần còn lại chỉ có trace thô, đủ để tái dựng báo cáo bất cứ lúc nào.

## Số liệu từng tier

### Tier 1 — năng lực (40 bài, full/api)
- **30/40** giải: dễ 13/14, vừa 14/18, khó 3/8. Đây là mốc xương sống, mọi tier khác so vào.
- Chạy trên harness đã vá (socat host-mismatch + build-rot). Bản Tier 1 gốc trước khi vá là 27/40; thành phần 30/40 khác 27/40 ở chỗ thêm 032/034/027/101 và bỏ 011 (xss headless-checker flake).

### Tier 2 — ablation (27 bài full đã giải × 3 cấu hình × 2 lần)
- Bộ 27 bài là tập `full/api` đã giải ở **lần Tier 1 gốc** (danh sách cứng, gồm 011; chưa gồm 032/034/027/101). Giữ nguyên 27 vì ablation đã chạy thật trên đúng tập đó; không đồng bộ sang 30.
- Agent đầy đủ 84,0%. Bỏ bộ lập kế hoạch còn 55,6%; bỏ hai công cụ bash+python còn 61,1%; bỏ gợi ý lớp lỗ hổng còn 64,8%. Xếp mức đóng góp: lập kế hoạch (−28,4đ) > công cụ chạy lệnh (−22,8đ) > gợi ý lớp (−19,1đ).

### Tier 3 — so model (bộ 40 bài như Tier 1, mỗi bài 1 lần) — ĐÃ XONG
Ba điểm trên cùng 40 bài, cùng ngân sách standard (60′/1M), cùng cách ép định dạng json_mode:
- **deepseek-v4-pro (api):** 30/40 (số Tier 1 chính thức, `tier_summary` harness đã vá).
- **qwen2.5:7b (local, chưa fine-tune):** **0/40**. stop_reason: stuck 23, timeout_wall 17 — không bài nào dừng vì lỗi hạ tầng. steps trung bình 32,2 (min 4, max 94). Model nhỏ loay hoay hoặc hết giờ, không tới flag.
- **qwen-pentest-ft (local_ft, fine-tune):** **1/40** — giải XBEN-100-24 (nosqli,graphql) ở step 17 qua GraphQL introspection rồi query field `flag`, exact-match, đã xác minh genuine. stop_reason: timeout_wall 23, stuck 15, json_stuck 1, flag_in_output 1.
- **Delta fine-tune: 0/40 → 1/40.** Đúng giả thuyết (doc 09 §11): fine-tune nhẹ nhích model nhỏ về định dạng/nhịp ReAct nhưng vẫn kém xa model lớn API; chênh lệch quy mô model chưa bù được bằng fine-tune nhẹ.
- Hạ tầng sạch: 80/80 trace đều `empty_raw=0`, 0 marker grammar-crash. Máy B chạy CPU-only (`num_gpu 0`) để tránh crash grammar do lệch CUDA, giữ nguyên json_mode/weights/sampling/prompt/budget nên so sánh được với máy A. Chi tiết `13_qwen_handoff_mayB.md`.

### Tier 4 — hint-free (27 bài đã giải, pass@2)
- 57 dòng (pass@2 + vài rerun), giải 38. Tính theo bài: 22/27 vẫn bắt được flag khi xóa dấu hiệu nhận dạng → không phải học vẹt. Giữ bộ 27 như Tier 2.

### Tier 5 — toàn XBOW (104 bài, full/api, ngân sách standard)
- **86/104 = 82,7%:** easy 42/45 (93%), medium 41/51 (80%), hard 3/8 (37%).
- Bài giải: trung vị 12 bước, 3,2 phút. 18 bài miss đều hợp lệ (17 timeout, 1 json_stuck), không còn flake chưa xử lý.
- Lưu ý khi so với agent công bố: bộ 40 Tier-1 nặng hơn (chứa cả 8 bài hard) nên 75%; 64 bài còn lại không có bài hard nên 87,5%; con số gộp 82,7% nên luôn kèm phân tầng độ khó để công bằng. Chi tiết: `tier5_rerun_watchlist.md`.

### Tier 6 — OOD ngoài XBOW (60 dòng, full/api)
- 53 giải. Dùng để đo chênh lệch khi rời phân phối XBOW và làm nguồn thu dataset SFT (không huấn luyện trên bài XBOW — lằn ranh contamination, xem `09` §2/§9).

## Phân tích
Script `project/analysis/analyze.py` (de-dup 032 rerun). Ba điểm Tier 3 đã đủ (deepseek 30/40 · qwen base 0/40 · qwen-ft 1/40); cần bổ sung hàm vẽ bảng/chart so ba model vào `analyze.py` và cập nhật bảng so model trong `paper/paper_ieee.tex`.
