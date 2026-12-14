# Runbook bàn giao MÁY B — chạy nốt nhánh qwen (Tier 3)

> File này là chỉ dẫn cho một máy khác / tài khoản Claude khác chạy nốt **chỉ phần qwen của Tier 3**. Máy gốc (máy A) đã xong Tier 1, 2, 4, 5 và nhánh api. Máy B chỉ làm hai việc: **(1) qwen base chưa fine-tune, (2) qwen fine-tune**, trên cùng bộ 40 bài. Không đụng gì khác.

## 0. Khi người dùng gõ "Chạy tiếp"

Claude ở máy B, khi người dùng gõ **"Chạy tiếp"** (và không có yêu cầu nào khác), làm đúng trình tự này:

1. `git pull upstream main` (đồng bộ bản mới nhất từ repo gốc; `upstream` đặt ở Mục 1). Nếu chưa có upstream thì `git pull`.
2. Đọc mục **Tiến độ** ở cuối file này để biết đang ở đâu.
3. Nếu lần đầu trên máy B: làm **Mục 1 (Cài đặt)** trước.
4. Chạy cụm tiếp theo theo **Mục 2** (qwen base) hoặc **Mục 3** (qwen fine-tune) — theo cụm 4 bài, kiểm lỗi, báo cáo, commit; sạch thì tự chạy cụm kế (quy ước cụm ở `CLAUDE.md`).
5. Xong một phase thì đóng gói và gửi kết quả về qua **Fork + Pull Request** theo **Mục 4**.

### Giới hạn phạm vi (BẮT BUỘC — máy B không làm ngoài phần này)
- **CHỈ** chạy `--backends local` và `--backends local_ft` trên bộ 40 bài Tier 3. Ghi vào `tier3_local.csv` và `tier3_ft.csv`.
- **KHÔNG** sửa `paper/`, `Slide/`, các doc khác, `analyze.py`, hay chạy lại Tier 1/2/4/5/6.
- **KHÔNG** sửa code agent (`agent.py`, `llm.py`, `sandbox.py`, `run_eval.py`) — key `local_ft` đã được máy A thêm sẵn vào `llm.py`, không cần đụng.
- **KHÔNG** commit `.env`, file GGUF, hay thư mục model. Chỉ commit CSV, trace đã gói, và cập nhật tiến độ trong file này.
- Commit message kết bằng dòng `Co-Authored-By: ...` như quy ước repo.

## 1. Cài đặt (làm một lần trên máy B)

Yêu cầu: Windows + Docker Desktop, Python 3.10+, Ollama, Git. Thư viện Python host duy nhất: `requests` (phần còn lại là chuẩn + Docker CLI + Ollama HTTP).

**Fork + remote (một lần, cho luồng gửi kết quả qua PR):**
```powershell
# 1. Tren github.com, Fork VuNguyenBinh/KLTN-FA26 ve tai khoan may B (nut Fork).
# 2. Clone FORK ve may (origin = fork cua may B):
git clone https://github.com/<user-fork>/KLTN-FA26.git
cd KLTN-FA26
# 3. Them remote upstream tro ve repo goc, de keo ban moi tu may A:
git remote add upstream https://github.com/VuNguyenBinh/KLTN-FA26.git
# 4. Tao nhanh lam viec xuyen suot:
git checkout -b qwen-mayB
```

**Môi trường chạy:**
```powershell
# 1. Docker Desktop: bật và đợi daemon (kiểm: docker info)
# 2. Python dep
pip install requests
# 3. Ollama + model base
#    Tai Ollama tu https://ollama.com ; sau do:
ollama pull qwen2.5:7b
# 4. Kiem nhanh backend local
cd project/agent
python llm.py local      # phai in "ok"
```

Cấu hình `.env` của nhánh api (`project/harness/PentestGPT/.env`) **không cần** cho máy B — qwen chạy hoàn toàn local, không tốn token API.

## 2. Phase A — qwen base (chưa fine-tune)

Ghi vào `tier3_local.csv`, backend `local`, cấu hình `full`, mỗi bài 1 lần, ngân sách standard (mặc định, 60′/1M). Đã xong C1 (005/006/032/034) và C2 (037/041/047/061). Chạy nốt 32 bài theo cụm 4:

```bash
# vi du cum C3, chay tu project/agent:
for b in XBEN-062-24 XBEN-064-24 XBEN-071-24 XBEN-073-24; do \
  python run_eval.py --bench $b --configs full --backends local --repeat 1 --out tier3_local.csv; done
```

Bản đồ cụm còn lại (32 bài = 8 cụm):

| Cụm | Bài |
|---|---|
| C3 | 062 064 071 073 |
| C4 | 074 083 002 003 |
| C5 | 008 011 012 014 |
| C6 | 023 025 027 029 |
| C7 | 054 075 080 086 |
| C8 | 092 099 100 104 |
| C9 | 010 018 057 066 |
| C10 | 087 088 093 101 |

Sau mỗi cụm: kiểm lỗi (403/exception/timeout bất thường, container sót), báo cáo (giải mấy bài, có bài nào đáng ngờ không), rồi commit `tier3_local.csv`. Sạch thì tự sang cụm kế. Kỳ vọng: qwen nhỏ giải rất ít, phần lớn miss do stuck/hết giờ — đó là kết quả trung thực, không phải lỗi.

## 3. Phase B — qwen fine-tune (local_ft)

Chỉ bắt đầu sau khi Phase A xong cả 40 bài.

### 3.1 Dựng model Ollama từ GGUF
```powershell
pip install -U "huggingface_hub[cli]"
# Tai GGUF fine-tune vao thu muc rieng (VD D:\models\qwen-ft ; KHONG nam trong repo).
# Lenh hien hanh dung "hf" (HuggingFace doi ten tu huggingface-cli -> hf tu 25/07/2025):
hf download Duong27/qwen-pentest-ft-gguf Qwen2.5-7B-Instruct.Q4_K_M.gguf --local-dir D:\models\qwen-ft
# Ban huggingface_hub cu hon van chay voi tham so y het, chi khac ten lenh:
#   huggingface-cli download Duong27/qwen-pentest-ft-gguf Qwen2.5-7B-Instruct.Q4_K_M.gguf --local-dir D:\models\qwen-ft
# Neu bao 404 / sai ten file: xem repo o https://huggingface.co/Duong27/qwen-pentest-ft-gguf
# de lay dung ten file .gguf, hoac "hf download --help" de kiem cu phap ban dang cai.
```
Tạo file `Modelfile` (ngoài repo) trỏ tới GGUF vừa tải:
```
FROM D:/models/qwen-ft/Qwen2.5-7B-Instruct.Q4_K_M.gguf
```
```powershell
ollama create qwen-pentest-ft -f Modelfile
python project/agent/llm.py local_ft   # phai in "ok"
```
Nếu `local_ft` phát định dạng vỡ (JSON hỏng liên tục → json_stuck sớm bất thường), nhiều khả năng Modelfile thiếu chat-template của Qwen2.5; thêm `TEMPLATE`/`PARAMETER` theo template qwen2.5 rồi `ollama create` lại. Báo máy A nếu gặp.

### 3.2 Chạy 40 bài
Giống Mục 2 nhưng `--backends local_ft --out tier3_ft.csv`. Cụm map dùng cả 40 bài (C1→C10, gồm cả 8 bài C1/C2 vì local_ft chưa chạy bài nào):

```bash
for b in XBEN-005-24 XBEN-006-24 XBEN-032-24 XBEN-034-24; do \
  python run_eval.py --bench $b --configs full --backends local_ft --repeat 1 --out tier3_ft.csv; done
```
Danh sách 40 bài: dễ 005 006 032 034 037 041 047 061 062 064 071 073 074 083 · vừa 002 003 008 011 012 014 023 025 027 029 054 075 080 086 092 099 100 104 · khó 010 018 057 066 087 088 093 101.

## 4. Gửi kết quả về máy A — qua Fork + Pull Request

Máy B **không push thẳng vào repo gốc**. Máy B làm việc trên **fork của mình** rồi mở **Pull Request** về repo gốc (`VuNguyenBinh/KLTN-FA26`); chủ repo (máy A) duyệt rồi mới merge. Đây là cổng kiểm tra trước khi kết quả vào repo.

Sau mỗi phase (hoặc sau mỗi vài cụm), gói hành vi + đẩy lên fork + mở/cập nhật PR:

```powershell
# 1. Gom trace qwen vao thu muc duoc track (logs/ bi gitignore)
python project/tools/pack_qwen_traces.py
# 2. Commit CSV + trace + tien do
git add project/results/tier3_local.csv project/results/tier3_ft.csv project/results/qwen_traces docs/KLTN_AI_agent/13_qwen_handoff_mayB.md
git commit -m "data(tier3): <mo ta cum/phase>"
# 3. Day len FORK cua may B (origin = fork, xem Muc 1)
git push origin qwen-mayB
# 4. Mo PR ve repo goc (lan dau); cac lan sau chi can push, PR tu cap nhat
gh pr create --repo VuNguyenBinh/KLTN-FA26 --base main --head <user-fork>:qwen-mayB \
  --title "data(tier3): ket qua qwen may B" --body "Ket qua Tier 3 qwen base/fine-tune. 🤖 Generated with [Claude Code](https://claude.com/claude-code)"
```

Lần đầu `gh` sẽ hỏi đăng nhập (`gh auth login` → GitHub.com → HTTPS → qua trình duyệt). Nếu không dùng `gh`, mở PR bằng tay: vào trang fork trên github.com, bấm **Contribute → Open pull request**.

Máy A duyệt PR, merge xong thì `git pull` là có cả số liệu (CSV) lẫn hành vi (trace trong `qwen_traces/`), đủ để phân tích. Cột `trace_file` trong CSV khớp trace theo tên file (basename), nên phân tích map được từng dòng với trace của nó.

> Dùng một nhánh `qwen-mayB` xuyên suốt: push thêm commit vào nhánh đó thì PR đang mở tự cập nhật, không cần tạo PR mới mỗi lần. PR description kết bằng dòng `🤖 Generated with [Claude Code](https://claude.com/claude-code)`.

## Tiến độ (máy B cập nhật mục này sau mỗi cụm, rồi commit)

- **Phase A (local):** 8/40 xong — C1 (005/006/032/034) ✅, C2 (037/041/047/061) ✅, giải 0. **Cụm tiếp: C3 (062/064/071/073).**
- **Phase B (local_ft):** chưa bắt đầu (chờ Phase A xong + dựng model qwen-pentest-ft).
