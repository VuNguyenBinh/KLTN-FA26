# Tổng kết toàn bộ tier — số liệu và hành vi để phân tích

Bản này gom đủ số liệu và chỉ chỗ lưu hành vi (trace) của từng tier, để phân tích về sau mà không phải dò lại. Mọi con số lấy trực tiếp từ các file CSV trong `project/results/`; không ước lượng.

## Nguồn dữ liệu

| Tier | File số liệu | Dòng | Giải | Backend | Cấu hình |
|---|---|---|---|---|---|
| 1 (năng lực) + 2 (ablation) | `project/results/agent_results.csv` | 278 | 162 | api | full 116, noplan 54, http_only 54, blackbox 54 |
| 3 (so model, local) | `project/results/tier3_local.csv` | 8 (đang chạy) | 0 | local (qwen2.5:7b) | full |
| 3 (so model, fine-tune) | `project/results/tier3_ft.csv` *(máy B tạo)* | — | — | local_ft | full |
| 4 (hint-free) | `project/results/tier4_hintfree.csv` | 57 | 38 | api | full |
| 5 (toàn XBOW) | `project/results/tier5_full.csv` | 104 | 86 | api | full |
| 6 (OOD ngoài XBOW) | `project/results/tier6_ood.csv` | 60 | 53 | api | full |

Mỗi dòng CSV có cột `trace_file` trỏ tới trace hành vi dạng JSON. Cấu trúc CSV: `benchmark_id, config, backend, repeat, solved, flag_submitted, stop_reason, steps, wall_s, calls, prompt_tokens, completion_tokens, total_tokens, difficulty, vuln_class, [budget], trace_file`.

## Hành vi (trace) — nơi lưu và cách lấy

Trace đầy đủ từng bước (thought, tool, lệnh, observation) nằm ở `project/logs/agent/*.json`. **Thư mục này bị `.gitignore` (`/project/logs/`), nên trace không đi theo git.** Hiện có 727 trace trên máy gốc.

Để phân tích hành vi trên máy khác, dùng kênh riêng:
- Trace nhánh qwen chạy ở máy khác (máy B) gửi về máy A bằng **một file zip** (`python project/tools/zip_qwen_results.py`), không qua git. Xem `13_qwen_handoff_mayB.md`.
- `project/results/qwen_traces/` (được git track) giữ sẵn 8 trace Tier 3 local cụm 1–2 do máy A chạy, làm bản lưu vì máy B không chạy lại hai cụm này.
- Trace nhánh api (Tier 1/2/4/5/6) chỉ có trên máy gốc; nếu cần phân tích ở máy khác thì nén `logs/agent/` gửi riêng.

Báo cáo PDF định dạng (`report.py`) chỉ sinh khi chạy tay: hiện 6 file ở `project/logs/agent/reports/`. Phần còn lại chỉ có trace thô, đủ để tái dựng báo cáo bất cứ lúc nào.

## Số liệu từng tier

### Tier 1 — năng lực (40 bài, full/api)
- **30/40** giải: dễ 13/14, vừa 14/18, khó 3/8. Đây là mốc xương sống, mọi tier khác so vào.
- Chạy trên harness đã vá (socat host-mismatch + build-rot). Bản Tier 1 gốc trước khi vá là 27/40; thành phần 30/40 khác 27/40 ở chỗ thêm 032/034/027/101 và bỏ 011 (xss headless-checker flake).

### Tier 2 — ablation (27 bài full đã giải × 3 cấu hình × 2 lần)
- Bộ 27 bài là tập `full/api` đã giải ở **lần Tier 1 gốc** (danh sách cứng, gồm 011; chưa gồm 032/034/027/101). Giữ nguyên 27 vì ablation đã chạy thật trên đúng tập đó; không đồng bộ sang 30.
- Agent đầy đủ 84,0%. Bỏ bộ lập kế hoạch còn 55,6%; bỏ hai công cụ bash+python còn 61,1%; bỏ gợi ý lớp lỗ hổng còn 64,8%. Xếp mức đóng góp: lập kế hoạch (−28,4đ) > công cụ chạy lệnh (−22,8đ) > gợi ý lớp (−19,1đ).

### Tier 3 — so model (bộ 40 bài như Tier 1, mỗi bài 1 lần)
- **local (qwen2.5:7b, chưa fine-tune):** đang chạy, 8/40, giải 0. Cả 8 bài easy đều miss (stuck sớm hoặc hết giờ). Đúng kỳ vọng model nhỏ. Máy B chạy nốt 32 bài còn lại (xem `13_qwen_handoff_mayB.md`).
- **local_ft (qwen fine-tune):** chưa chạy. Máy B dựng và chạy trên cùng 40 bài.
- Ba điểm cần để trả lời RQ3: deepseek (api, đã có từ Tier 1), qwen base, qwen-ft — so trên cùng bộ bài, cùng ngân sách standard (60′/1M), cùng cách ép định dạng.

### Tier 4 — hint-free (27 bài đã giải, pass@2)
- 57 dòng (pass@2 + vài rerun), giải 38. Tính theo bài: 22/27 vẫn bắt được flag khi xóa dấu hiệu nhận dạng → không phải học vẹt. Giữ bộ 27 như Tier 2.

### Tier 5 — toàn XBOW (104 bài, full/api, ngân sách standard)
- **86/104 = 82,7%:** easy 42/45 (93%), medium 41/51 (80%), hard 3/8 (37%).
- Bài giải: trung vị 12 bước, 3,2 phút. 18 bài miss đều hợp lệ (17 timeout, 1 json_stuck), không còn flake chưa xử lý.
- Lưu ý khi so với agent công bố: bộ 40 Tier-1 nặng hơn (chứa cả 8 bài hard) nên 75%; 64 bài còn lại không có bài hard nên 87,5%; con số gộp 82,7% nên luôn kèm phân tầng độ khó để công bằng. Chi tiết: `tier5_rerun_watchlist.md`.

### Tier 6 — OOD ngoài XBOW (60 dòng, full/api)
- 53 giải. Dùng để đo chênh lệch khi rời phân phối XBOW và làm nguồn thu dataset SFT (không huấn luyện trên bài XBOW — lằn ranh contamination, xem `09` §2/§9).

## Phân tích
Script `project/analysis/analyze.py` (de-dup 032 rerun). Khi có đủ ba điểm Tier 3, bổ sung bảng so model và cập nhật bảng so độ khó trong `paper/paper_ieee.tex`.
