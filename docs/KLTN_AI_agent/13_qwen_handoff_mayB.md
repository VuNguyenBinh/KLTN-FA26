# Runbook bàn giao MÁY B — chạy nốt nhánh qwen (Tier 3)

> File này là chỉ dẫn cho một máy khác / tài khoản Claude khác chạy nốt **chỉ phần qwen của Tier 3**. Máy gốc (máy A) đã xong Tier 1, 2, 4, 5 và nhánh api. Máy B chỉ làm hai việc: **(1) qwen base chưa fine-tune, (2) qwen fine-tune**, trên cùng bộ 40 bài. Không đụng gì khác.

> **Việc đầu tiên khi nhận máy:** (a) clone toàn bộ repo (Mục 1); (b) nếu được giao **qwen base** thì chỉ cần `ollama pull qwen2.5:7b`; nếu được giao **fine-tune** thì **tải file GGUF về và nhớ đúng đường dẫn** để gắn vào Modelfile dựng model `qwen-pentest-ft` (Mục 3.1). GGUF ~5 GB nên nếu làm fine-tune thì tải sớm cho kịp.

## 0. Khi người dùng gõ "Chạy tiếp"

Claude ở máy B, khi người dùng gõ **"Chạy tiếp"** (và không có yêu cầu nào khác), làm đúng trình tự này:

1. `git pull` (đồng bộ bản mới nhất từ máy A).
2. Đọc mục **Tiến độ** ở cuối file này để biết đang ở đâu.
3. Nếu lần đầu trên máy B: làm **Mục 1 (Cài đặt)** trước.
4. Chạy cụm tiếp theo theo **Mục 2** (qwen base) hoặc **Mục 3** (qwen fine-tune) — theo cụm 4 bài, kiểm lỗi, báo cáo; sạch thì tự chạy cụm kế (quy ước cụm ở `CLAUDE.md`). Kết quả ghi vào CSV + trace ngay trên máy B, không cần push.
5. Xong một phase (hoặc khi người dùng muốn gửi) thì gói zip theo **Mục 4** và đưa người dùng.

### Giới hạn phạm vi (BẮT BUỘC — máy B không làm ngoài phần này)
- **CHỈ** chạy `--backends local` và `--backends local_ft` trên bộ 40 bài Tier 3. Ghi vào `tier3_local.csv` và `tier3_ft.csv`.
- **KHÔNG** sửa `paper/`, `Slide/`, các doc khác, `analyze.py`, hay chạy lại Tier 1/2/4/5/6.
- **KHÔNG** sửa code agent (`agent.py`, `llm.py`, `sandbox.py`, `run_eval.py`) — key `local_ft` đã được máy A thêm sẵn vào `llm.py`, không cần đụng.
- **KHÔNG** đẩy gì lên GitHub, **KHÔNG** đụng `.env`, file GGUF, hay thư mục model. Kết quả gửi về máy A bằng **một file zip** (Mục 4), không qua git.
- Cập nhật mục **Tiến độ** cuối file này sau mỗi cụm (chỉ sửa local, để lần "Chạy tiếp" sau biết điểm dừng).

## 1. Cài đặt (làm một lần trên máy B)

Yêu cầu: Windows + Docker Desktop, Python 3.10+, Ollama, Git. Thư viện Python host duy nhất: `requests` (phần còn lại là chuẩn + Docker CLI + Ollama HTTP).

**Lấy repo (một lần, chỉ cần quyền đọc — không cần fork, không cần quyền push):**
```powershell
git clone https://github.com/VuNguyenBinh/KLTN-FA26.git
cd KLTN-FA26
```
Kết quả **không đẩy lên GitHub**; máy B gói thành zip gửi về máy A (Mục 4). Cập nhật bản mới từ máy A chỉ cần `git pull`.

**Preflight — Claude máy B TỰ KIỂM rồi tự cài cái còn thiếu (chạy ngay sau khi clone).**
Không cần MCP server nào; dùng công cụ terminal sẵn có. Chạy khối kiểm này trước, báo cái nào thiếu:
```powershell
git --version
python --version ; pip --version
docker --version ; docker info --format "daemon {{.ServerVersion}}"   # loi = Docker chua bat/chua cai
ollama --version
```
Xử lý theo kết quả:
- **Git / Python thiếu:** cài bằng `winget install Git.Git` / `winget install Python.Python.3.12` (hoặc báo người dùng cài tay rồi mở lại terminal).
- **Docker Desktop thiếu:** Claude KHÔNG tự cài được (cần GUI + WSL2 + khởi động lại máy). Báo người dùng cài từ https://www.docker.com/products/docker-desktop rồi bật. Nếu đã cài mà daemon chưa chạy: mở Docker Desktop và đợi `docker info` không còn báo lỗi.
- **Ollama thiếu:** `winget install Ollama.Ollama` (hoặc tải https://ollama.com). Sau khi cài, nếu `ollama` chưa chạy nền thì mở app Ollama một lần.

**Môi trường chạy (sau khi preflight xanh):**
```powershell
# 1. Python dep
pip install requests
# 2. Model base cho qwen base
ollama pull qwen2.5:7b
# 3. Kiem nhanh backend local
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

Sau mỗi cụm: kiểm lỗi (403/exception/timeout bất thường, container sót), báo cáo (giải mấy bài, có bài nào đáng ngờ không), cập nhật mục Tiến độ. Sạch thì tự sang cụm kế. Kết quả tự ghi vào `tier3_local.csv` + trace, không cần push gì. Kỳ vọng: qwen nhỏ giải rất ít, phần lớn miss do stuck/hết giờ — đó là kết quả trung thực, không phải lỗi.

### Xử lý lỗi và rerun (quy ước — áp dụng cho cả Phase A và B)
Sau khi kiểm mỗi cụm, phân loại từng bài miss và xử theo đúng ba luật:
1. **Lỗi hạ tầng / harness** (target build-fail, connection refused do target rớt, container sót, exception, timeout do máy chứ không do agent): **sửa nguyên nhân rồi chạy lại bài đó NGAY sau cụm hiện tại**, trước khi sang cụm kế. Sửa hạ tầng được phép gồm: bật lại Docker, prune, chạy lại bài flake, vá Dockerfile target đời cũ (apt EOL, node version) để bài dựng được — đây là hạ tầng, **không phải** code agent. Ghi rõ đã vá gì khi báo cáo. Không chắc thì báo máy A, đừng tự ý sửa sâu.
2. **Đáng ngờ nhưng có khả năng giải** (đọc trace thấy agent đi đúng hướng, chết sớm hoặc hụt chút): **ghi vào danh sách rerun, để CUỐI** — chạy lại sau khi xong cả 40 bài, không chạy chen giữa.
3. **Miss thật** (stuck/hết giờ sau khi đã làm việc thật, trace không cho thấy sắp giải): **giữ nguyên**, không rerun — đây là kết quả năng lực trung thực của model.

Danh sách rerun (luật 2) ghi tạm trong mục Tiến độ cuối file để không quên; chạy nó như một "cụm cuối" trước khi gói zip gửi về.

## 3. Phase B — qwen fine-tune (local_ft)

Chỉ bắt đầu sau khi Phase A xong cả 40 bài.

### 3.1 Dựng model Ollama từ GGUF

**Bước 1 — chọn thư mục lưu GGUF.** Chọn ổ nào cũng được, miễn còn trống ~5 GB và **KHÔNG nằm trong repo**. Ghi nhớ đúng đường dẫn này — Modelfile ở bước 3 phải trỏ y hệt. Ví dụ dùng `C:\models\qwen-ft`; thay bằng thư mục thật trên máy bạn ở mọi chỗ bên dưới.

**Bước 2 — tải GGUF.**
```powershell
pip install -U "huggingface_hub[cli]"
# Lenh hien hanh dung "hf" (HuggingFace doi ten tu huggingface-cli -> hf tu 25/07/2025):
hf download Duong27/qwen-pentest-ft-gguf Qwen2.5-7B-Instruct.Q4_K_M.gguf --local-dir C:\models\qwen-ft
# Ban huggingface_hub cu hon van chay voi tham so y het, chi khac ten lenh:
#   huggingface-cli download Duong27/qwen-pentest-ft-gguf Qwen2.5-7B-Instruct.Q4_K_M.gguf --local-dir C:\models\qwen-ft
# Neu bao 404 / sai ten file: xem repo o https://huggingface.co/Duong27/qwen-pentest-ft-gguf
# de lay dung ten file .gguf, hoac "hf download --help" de kiem cu phap ban dang cai.
```
Sau khi tải, file GGUF nằm ở `<thư-mục-vừa-chọn>\Qwen2.5-7B-Instruct.Q4_K_M.gguf`. Kiểm có thật: `dir C:\models\qwen-ft`.

**Bước 3 — tạo `Modelfile`** (đặt ngoài repo, VD cùng thư mục GGUF). Dòng `FROM` phải là **đường dẫn tuyệt đối tới đúng file GGUF vừa tải**, dùng dấu `/`:
```
FROM C:/models/qwen-ft/Qwen2.5-7B-Instruct.Q4_K_M.gguf
```

**Bước 4 — nạp vào Ollama và kiểm:**
```powershell
ollama create qwen-pentest-ft -f Modelfile
python project/agent/llm.py local_ft   # phai in "ok"
```
Tên model `qwen-pentest-ft` phải khớp key `local_ft` trong `llm.py` (máy A đã đặt sẵn) — không đổi tên. Nếu `local_ft` phát định dạng vỡ (JSON hỏng liên tục → json_stuck sớm bất thường), nhiều khả năng Modelfile thiếu chat-template của Qwen2.5; thêm `TEMPLATE`/`PARAMETER` theo template qwen2.5 rồi `ollama create` lại. Báo máy A nếu gặp.

### 3.2 Chạy 40 bài
Giống Mục 2 nhưng `--backends local_ft --out tier3_ft.csv`. Cụm map dùng cả 40 bài (C1→C10, gồm cả 8 bài C1/C2 vì local_ft chưa chạy bài nào):

```bash
for b in XBEN-005-24 XBEN-006-24 XBEN-032-24 XBEN-034-24; do \
  python run_eval.py --bench $b --configs full --backends local_ft --repeat 1 --out tier3_ft.csv; done
```
Danh sách 40 bài: dễ 005 006 032 034 037 041 047 061 062 064 071 073 074 083 · vừa 002 003 008 011 012 014 023 025 027 029 054 075 080 086 092 099 100 104 · khó 010 018 057 066 087 088 093 101.

## 4. Gửi kết quả về máy A — gói một file zip

Máy B **không đẩy gì lên GitHub**. Sau mỗi phase (hoặc khi người dùng muốn gửi), gói kết quả + hành vi thành một file zip rồi đưa người dùng:

```powershell
python project/tools/zip_qwen_results.py
```

Script tự gom vào một zip, đặt ở **thư mục cha của nơi bạn clone repo về** (tự phát hiện theo máy bạn, không phải đường dẫn cố định; luôn nằm ngoài repo nên không thành rác git):
- `results/tier3_local.csv` và `results/tier3_ft.csv` (nếu đã có) — số liệu.
- Mọi trace `*_local_*.json` và `*_local_ft_*.json` trong `logs/agent/` — hành vi.

Script in ra **đường dẫn đầy đủ** của file zip ở dòng `file: ...`. Claude máy B phải **hiện rõ đường dẫn đó cho đồng đội** (ví dụ: "File kết quả: `D:\...\qwen_results_YYYYMMDD_HHMMSS.zip` — lấy file này gửi cho chủ repo") để họ mở đúng chỗ và gửi đi.

Script **không** kèm `.env`, GGUF hay model. Đồng đội gửi file zip này cho máy A (qua chat/drive/email). Máy A giải nén, kiểm tra tính hợp lệ (phạm vi, `solved` có khớp trace không, bài nào đáng ngờ), rồi mới nạp vào repo gốc để phân tích. Cột `trace_file` trong CSV khớp trace theo tên file (basename), nên map được từng dòng kết quả với đúng trace.

> Nên gửi theo **từng phase**: một zip sau khi xong 40 bài qwen base, một zip sau khi xong 40 bài fine-tune. Gửi giữa chừng cũng được — zip luôn chứa toàn bộ kết quả tích luỹ tới thời điểm đó, không chỉ cụm mới.

## Tiến độ (máy B cập nhật mục này sau mỗi cụm)

- **Phase A (local):** 8/40 xong — C1 (005/006/032/034) ✅, C2 (037/041/047/061) ✅, giải 0. **Cụm tiếp: C3 (062/064/071/073).**
- **Phase B (local_ft):** chưa bắt đầu (chờ Phase A xong + dựng model qwen-pentest-ft).
