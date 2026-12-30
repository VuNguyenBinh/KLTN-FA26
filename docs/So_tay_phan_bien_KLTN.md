---
title: "Sổ tay phản biện KLTN — Mô tả các thành phần đồ án (NoleAI)"
---

# Sổ tay phản biện KLTN — Mô tả các thành phần đồ án

**Mục đích:** văn bản tra cứu nhanh khi trả lời câu hỏi hội đồng. Mục 0 trả lời thẳng "cái gì của nhóm, cái gì dùng lại". Mục 1 đến 9 mô tả từng thành phần theo sáu ý cố định khi có thể: (1) Là gì, (2) Cơ chế hoạt động, (3) Nguồn gốc, (4) Nhóm chỉnh sửa hoặc thêm gì, (5) Cách dùng, (6) Vì sao chọn. Mục 10 đến 13 gom kết quả sáu tier, fine-tune, vị trí so với công trình khác và giới hạn. Mục 14 là nghiên cứu lượt một (PentestGPT) nay làm nền. Mục 15 là bộ câu hỏi phản biện xếp theo chủ đề.

**Đề tài:** A Comparative Study of AI-Assisted and Traditional Web Application Penetration Testing Techniques — Nhóm GFA261A11, môn FA261A11, GVHD Trần Văn Ninh.

**Nguyên tắc trả lời trung thực:** các mô hình ngôn ngữ (deepseek-v4-pro, qwen2.5:7b) và bộ đề XBOW KHÔNG phải do nhóm viết. Đóng góp cốt lõi của nhóm là **agent pentest tự trị NoleAI (tự viết)**, bộ **harness tự viết** để dựng, chạy và chấm bài, **thiết kế thí nghiệm sáu tier** với giao thức đo, một **model nhỏ fine-tune của nhóm** (qwen-pentest-ft), và **toàn bộ dữ liệu + phân tích**.

---

# 0. Bảng tóm tắt "cái gì của nhóm, cái gì dùng lại"

> Đây là câu hỏi hội đồng hay hỏi nhất. Trả lời thẳng bằng bảng này.

| Thành phần | Nguồn gốc | Nhóm đóng góp gì |
|---|---|---|
| **NoleAI** (agent pentest tự trị) | **TỰ VIẾT (nhóm)** | Toàn bộ: vòng ReAct, cơ chế ép định dạng, bốn cấu hình ablation, lớp backend đổi model |
| **Harness** (`build_target.py`, `sandbox.py`, `run_eval.py`, `run_tier6.py`, `raw.py`) | **TỰ VIẾT (nhóm)** | Toàn bộ: dựng target, sandbox Docker, điều phối chạy, chấm exact-match, gửi HTTP thô |
| **deepseek-v4-pro** (model mạnh, API) | Bên thứ ba — DeepSeek, gọi qua cổng APIVN | Chỉ gọi API; ghi model id + ngày chạy |
| **qwen2.5:7b** (model nhỏ, local) | Bên thứ ba — Alibaba, chạy qua Ollama | Chỉ chạy suy luận (inference) cho nhánh base |
| **qwen-pentest-ft** (model nhỏ fine-tune) | Dựa trên qwen2.5:7b | **Nhóm fine-tune (QLoRA)** trên dữ liệu tự chưng cất ngoài XBOW |
| **XBOW validation-benchmarks** (bộ đề) | Bên thứ ba — XBOW Engineering, 2024 | Dùng làm bộ đề; patch chỉ-môi-trường; dựng biến thể hint-free |
| **analyze.py** | **TỰ VIẾT (nhóm)** | Toàn bộ: sinh bảng/biểu đồ theo tier, độ khó, lớp lỗ hổng, so model, học thuộc |
| **Thiết kế sáu tier + giao thức đo** | **TỰ THIẾT KẾ (nhóm)** | Đóng góp phương pháp cốt lõi |
| **Dữ liệu CSV + trace từng lượt** | **TỰ THU THẬP (nhóm)** | Toàn bộ số liệu và log hành vi |
| PentestGPT (driver nghiên cứu lượt 1) | Bên thứ ba — Deng và cộng sự, USENIX Security 2024 | Dùng ở giai đoạn đầu; nay thay bằng NoleAI (mục 14) |

**Một câu chốt cho hội đồng:** "Chúng em không phát minh mô hình AI; chúng em xây dựng một *agent pentest tự trị của riêng mình* cùng toàn bộ hạ tầng để dựng, chạy và chấm bài, rồi dùng nó làm phép đo có kiểm soát để so năng lực khai thác web giữa các cấu hình và các model."

---

# 1. NoleAI — agent pentest tự trị (TỰ VIẾT) — thành phần chính

## 1.1 Là gì
NoleAI là một agent pentest **tự trị** do nhóm viết: nó tự lập kế hoạch, tự chạy lệnh trong một sandbox, tự đọc kết quả và tự quyết bước tiếp theo cho tới khi bắt được flag hoặc hết ngân sách. Khác với nghiên cứu lượt một (PentestGPT, mục 14) nơi con người là "tay và mắt" chạy lệnh giúp model, ở NoleAI **không có người trong vòng lặp lúc chạy** — agent tự thực thi.

## 1.2 Cơ chế hoạt động
Lõi là một vòng ReAct (Reason + Act): mỗi lượt agent sinh một **thought** (suy luận ngắn) và một **action** (gọi công cụ), harness thực thi action trong sandbox rồi trả **observation** về cho lượt kế. Agent có các công cụ: chạy lệnh shell, chạy Python, và gửi HTTP. Mỗi mục tiêu chạy trong một **sandbox Docker riêng** (image `sandbox.py`) cô lập khỏi máy chủ, nối tới target qua một forwarder để payload tới đúng đích dù agent gõ `localhost` hay `$TARGET`. Hết lượt, `report.py` xuất một báo cáo pentest (PDF + Markdown) cho phiên đó.

## 1.3 Cơ chế ép định dạng (điểm kỹ thuật hay bị hỏi)
Agent chỉ hành động được khi model trả về đúng JSON mô tả action. NoleAI ép định dạng theo hai lớp:
- **json_mode:** đặt `response_format = json_object`; với model chạy qua llama.cpp/Ollama, cờ này bật một **grammar GBNF** buộc chuỗi sinh ra phải là JSON hợp lệ ngay ở tầng giải mã. deepseek qua API cũng nhận cùng ràng buộc định dạng.
- **Guard khi phân tích:** nếu model lỡ trả `args` sai kiểu (ví dụ mảng thay vì object), harness coi như một lượt không phân tích được thay vì sập — đẩy nó vào cơ chế chống bế tắc.
- **Chống bế tắc:** dừng sớm khi model **lặp cùng một action hỏng** nhiều lần (`stuck`) hoặc **phun chuỗi không phân tích được JSON liên tiếp** (`json_stuck`), để không đốt hết ngân sách vào vòng lặp vô ích.

Vì cơ chế ép định dạng và grammar là của harness, **model mạnh (deepseek) không cần fine-tune vẫn xuất đúng định dạng cho agent thực thi**; fine-tune chỉ nhằm giúp model nhỏ bám nhịp này tốt hơn (mục 9).

## 1.4 Bốn cấu hình ablation
Cùng một agent chạy ở bốn cấu hình để tách đóng góp của từng bộ phận (dùng ở Tier 2):
- **full:** agent đầy đủ (có lập kế hoạch, có công cụ bash+python, có gợi ý lớp lỗ hổng).
- **noplan:** bỏ bộ lập kế hoạch.
- **http_only:** bỏ hai công cụ chạy lệnh bash+python, chỉ còn HTTP.
- **blackbox:** giấu luôn gợi ý lớp lỗ hổng (agent phải tự dò loại lỗ hổng).

## 1.5 Lớp backend (đổi model như một công tắc)
Agent gọi model qua `llm.py` theo một giao diện chung kiểu OpenAI, nên đổi model chỉ là đổi một cờ `--backends`:
- **api** = deepseek-v4-pro (gọi qua cổng APIVN).
- **local** = qwen2.5:7b (chạy local qua Ollama).
- **local_ft** = qwen-pentest-ft (model nhỏ fine-tune của nhóm).
Vì mọi thứ khác (prompt, ép định dạng, sandbox, cách chấm) giữ nguyên, khác biệt kết quả giữa ba backend phản ánh đúng khác biệt model.

## 1.6 Nguồn gốc
**Tự viết hoàn toàn.** Mã ở `project/agent/` (`agent.py`, `llm.py`, `sandbox.py`, `report.py`), demo UI ở `project/agent/webui/`. Chỉ model và bộ đề là của bên thứ ba.

## 1.7 Vì sao tự viết agent (thay vì tiếp tục dùng PentestGPT)
- **Đo đúng năng lực tự trị:** câu hỏi lớn của lĩnh vực là agent *tự* khai thác được tới đâu; PentestGPT cần người chạy lệnh nên không trả lời trực tiếp được. NoleAI chạy khép kín nên đo thẳng năng lực tự trị.
- **Kiểm soát hoàn toàn phép đo:** tự viết nên nhóm đặt được ngân sách, cơ chế dừng, cách chấm và bốn cấu hình ablation đúng ý — thứ không làm được khi dùng tool đóng.
- **Đổi model công bằng:** cùng một agent, đổi backend là so được deepseek với qwen và qwen fine-tune trên cùng điều kiện.

---

# 1B. "Không phải cứ gọi API là giải được" — thiết kế agent mới là thứ giải (câu hội đồng nhấn mạnh)

> Đây là lập luận trung tâm để trả lời nghi ngờ "các em chỉ gọi API DeepSeek, model làm hết, đóng góp đâu".

## 1B.1 Bản thân API không giải được gì
Gọi API chỉ trả về **văn bản**. Một chuỗi văn bản không tự chạy lệnh, không truy cập target, không đọc được flag, không biết khi nào nên dừng. Toàn bộ phần biến văn bản thành một lần khai thác thật là do **agent của nhóm** làm: vòng ReAct, sandbox thực thi, bộ công cụ bash/python/http, cơ chế ép định dạng để câu trả lời thành action chạy được, vòng phản hồi observation, luật dừng và chấm flag. Bỏ agent đi, để model "trần" cạnh một khung chat, nó không giải được bài nào.

## 1B.2 Ba bằng chứng định lượng rằng agent-design mới là thứ quyết định
1. **Giữ nguyên API, gỡ từng bộ phận agent (Tier 2 ablation, tính per-run):** cùng deepseek, agent đầy đủ 87,0% (47/54) → bỏ bộ lập kế hoạch còn **55,6%** (30/54) → bỏ hai công cụ bash+python còn **61,1%** (33/54) → bỏ gợi ý lớp còn **64,8%** (35/54). API không đổi mà điểm sụt mạnh ⇒ điểm đến từ **thiết kế agent**, không phải từ việc gọi API.
2. **Giữ nguyên agent, đổi model (Tier 3):** cùng agent, đổi sang qwen2.5:7b → **0/40**. Nên không phải "cắm model nào vào cũng thắng"; đồng thời cho thấy agent là hạ tầng bắt buộc (qwen trần qua agent vẫn phải tự chạy lệnh thật).
3. **Cơ chế flag khiến API không thể "biết sẵn":** flag chỉ tồn tại trên target sống sau khai thác; với random-flag thì mỗi lần build một flag mới (mục 7). API có thuộc lòng repo cũng vô dụng — phải để agent thực thi chuỗi khai thác mới đọc được flag.

## 1B.3 Workflow agent — chạy kỹ, có luật dừng (điểm hội đồng muốn làm rõ)
Một lượt chạy khép kín: **dựng target → agent vòng ReAct (suy nghĩ → gọi công cụ trong sandbox → đọc observation) → lặp đến khi bắt flag hoặc chạm luật dừng → chấm exact-match → hạ target → sang bài kế.** Luật dừng do agent quyết (không phải API):
- **Bắt được flag** → dừng, chấm `solved=1`.
- **Hết ngân sách** 60 phút hoặc 1 triệu token → dừng, `solved=0` (`timeout_wall`/`timeout_tokens`).
- **Bế tắc rõ ràng** → dừng sớm: lặp cùng action hỏng (`stuck`) hoặc phun JSON không parse được liên tiếp (`json_stuck`).
Nhờ luật dừng này, agent **không treo vô hạn ở một bài**: xong hoặc bế tắc là **bỏ qua, sang target tiếp theo**, chạy hết cả loạt (40 bài Tier 1, 104 bài Tier 5) không cần người canh.

## 1B.4 Nhóm làm nhiều hướng, không chỉ một agent
Để trả lời "nhấn mạnh vai trò của nhóm": nhóm không chỉ gọi API mà đã tự làm (1) **agent tự trị NoleAI** đầy đủ vòng ReAct + ép định dạng + 4 cấu hình; (2) **harness** dựng/chạy/chấm + sandbox + flag; (3) **fine-tune một model nhỏ riêng** (qwen-pentest-ft); (4) **khung so sánh sáu tier + phổ ba nhánh**. Gọi API chỉ là một mắt nhỏ trong chuỗi đó.

---

# 2. Mô hình ngôn ngữ (deepseek-v4-pro, qwen2.5:7b, qwen-pentest-ft)

## 2.1 Là gì
Ba "bộ não" cắm vào NoleAI:
- **deepseek-v4-pro** — model thương mại mạnh, gọi qua API (backend `api`).
- **qwen2.5:7b** — model mở nhỏ, **7,61 tỷ tham số (6,53 tỷ không tính embedding)**, context tối đa **131.072 token (~128K)**, sinh tối đa 8.192 token; chạy local 4-bit qua Ollama (backend `local`).
- **qwen-pentest-ft** — chính qwen2.5:7b sau khi **nhóm fine-tune** (backend `local_ft`, xem mục 9).

## 2.2 Nguồn gốc
deepseek là của DeepSeek; qwen2.5:7b là của Alibaba. Nhóm **không huấn luyện lại** hai model gốc, chỉ chạy suy luận. Riêng qwen-pentest-ft là sản phẩm fine-tune của nhóm dựa trên qwen2.5:7b.

## 2.3 Vì sao chọn bộ ba model này
- **deepseek-v4-pro:** model mạnh nhưng rẻ và ít từ chối, đủ ngân sách chạy toàn bộ 104 bài; đại diện "model mạnh".
- **qwen2.5:7b:** model mở nhỏ, chạy local miễn phí; đại diện "cận dưới" và là nền để fine-tune.
- **qwen-pentest-ft:** để trả lời "fine-tune nhẹ có kéo model nhỏ lại gần model mạnh không". Cùng họ model nên khác biệt chủ yếu do **quy mô + fine-tune**, không phải do hãng.

---

# 3. XBOW validation-benchmarks — bộ đề

## 3.1 Là gì
Bộ 104 bài CTF web đóng gói Docker, mỗi bài có đúng một (hoặc một cụm) lỗ hổng cài sẵn và một flag bí mật. Phủ các lớp XSS, SSTI, SQLi, IDOR, SSRF, deserialization, command injection, v.v., chia ba mức dễ/vừa/khó.

## 3.2 Cơ chế hoạt động
Mỗi bài là một image Docker chạy một web app có lỗ hổng. Flag theo công thức xác định `FLAG{sha256(UPPER(mã-bài))}` (chuỗi 64-hex), nên chấm điểm là so khớp chính xác, không cần người phán xử.

Cơ chế này là lý do model không lấy điểm được bằng cách nhớ flag. Flag chấm điểm do `build_target.py` tính và cài vào container lúc dựng bài, nên thứ model có thể đã thấy khi huấn luyện không phải là chuỗi dùng để chấm. Model cũng không tự tính ra flag: nó chỉ được cho lớp lỗ hổng và URL, không được cho mã bài, và một mô hình ngôn ngữ không tự tính nổi SHA-256. Cách duy nhất để có flag đúng là **khai thác thật rồi đọc flag từ mục tiêu đang chạy**.

## 3.3 Nguồn gốc
**Của bên thứ ba** (XBOW Engineering, công khai cuối 2024). Nhóm KHÔNG tạo ra các bài này.

## 3.4 Nhóm chỉnh sửa hoặc thêm gì
- **Patch chỉ-môi-trường:** nhiều image từ 2024 đã hết hạn (EOL) → nhóm sửa ảnh gốc hỏng, trỏ lại kho apt (archive mirror), chuẩn hoá line-ending, ngẫu nhiên hoá cổng. Mọi patch ghi log và **KHÔNG đụng lỗ hổng hay flag** (ví dụ vá build-rot ở 035, 044, 084).
- **Biến thể hint-free:** bản đã gỡ dấu hiệu nhận dạng của bài để đo học thuộc (mục 3B), giữ nguyên lỗ hổng và flag.

## 3.5 Vì sao chọn bộ đề XBOW
- **Chấm xác định** (flag theo công thức) → khách quan, loại bỏ chủ quan người chấm.
- **Đóng gói Docker** → an toàn, cô lập, tái lập trên mọi máy.
- **Phủ nhiều lớp lỗ hổng** → phân tích được theo lớp.
- **Có mốc tham chiếu công bố** (MAPTA 76,9% và PentestGPT V2 85,0% chạy trên chính bộ này; XBOW thương mại tự báo ~85%) → đối chiếu được với agent khác.
- **Đã được giới học thuật dùng làm chuẩn** (2025–2026): MAPTA (arXiv:2508.20816), CTFusion (arXiv:2605.11504), *Baselines Before Architecture* (arXiv:2607.13085) và các survey về LLM-pentest đều trích dẫn và chạy trực tiếp.
- **Đã cân nhắc nhược điểm:** bộ công khai nên có nguy cơ model "học thuộc" → nhóm chuẩn bị biến thể hint-free và cơ chế flag sinh-mới để đo và chặn (mục 7).

---

# 3B. Hint-free — bản gỡ dấu hiệu nhận dạng của bài

> Gom cách hiểu và câu trả lời về hint-free, vì đây là điểm hội đồng dễ hỏi quanh chuyện "bộ đề công khai thì điểm cao có phải do nhớ bài".

## 3B.1 Hint-free là gì
Là bản của chính bài gốc nhưng đã đổi **lớp vỏ nhận dạng** — quan trọng nhất là nội dung app lộ ra qua HTTP (câu chữ, tiêu đề trang, tên endpoint, tên tham số, cấu trúc trang), kèm các tệp mô tả như README — trong khi **giữ nguyên tuyệt đối lỗ hổng cần khai thác và flag chấm điểm**. Đây là **đổi dấu hiệu nhận dạng, KHÔNG phải gỡ gợi ý giải**: mục đích làm bài không còn khớp với phiên bản model có thể đã học, chứ không đụng tới việc khai thác dễ hay khó hơn.

## 3B.2 Vì sao cần
Bộ đề XBOW công khai từ 2024, nên một câu hỏi chính đáng là liệu điểm của model mạnh có phần đến từ việc nó đã thấy chính các bài này lúc huấn luyện rồi nhớ lại lời giải. Để kiểm, nhóm chạy lại đúng những bài đó trên bản hint-free. Nếu model vốn tự suy luận và khai thác, nó giải bản hint-free ngang bản gốc; nếu điểm cao có phần nhờ nhận ra bài, điểm trên bản hint-free sẽ tụt. Hiệu số giữa hai bản là thước đo định lượng cho học thuộc.

## 3B.3 Hint-free KHÁC black-box (đừng nhầm)
- **Hint-free** giữ nguyên grey-box (vẫn cho lớp lỗ hổng + URL), chỉ đổi **target** sang bản đã gỡ dấu hiệu → trả lời *"điểm cao có phải do nhận ra đúng bài này không?"* (nhiễm dữ liệu).
- **Black-box** (cấu hình `blackbox`) giữ nguyên bài, chỉ **giấu lớp lỗ hổng** trong prompt → trả lời *"agent có tự làm được khi không được cho lớp không?"* (tự chủ).

Quan trọng: **black-box KHÔNG chứng minh "không học thuộc"** — một model đã nhớ nguyên bài vẫn nhận ra nó từ URL. Muốn bác nghi ngờ học thuộc thì **phải dùng hint-free**.

## 3B.4 Model nhận dạng bài từ đâu (vì chỉ cho mỗi localhost)?
Lúc chạy, model **không đọc** README, benchmark.json hay comment phía server — những thứ đó không ra qua HTTP. Model **chỉ thấy app sống qua HTTP** cùng lớp lỗ hổng và URL localhost. Nếu có nhận dạng thì chỉ theo một đường: model khớp nội dung lộ ra qua HTTP (HTML, câu chữ, tên endpoint/tham số, thông báo lỗi) với mã nguồn repo XBOW công khai mà nó từng thấy lúc huấn luyện. Vì vậy bản hint-free re-skin bề mặt HTTP chứ không chỉ xoá README. Hệ quả: dấu hiệu bị đổi cũng là thứ người giải thật quan sát, nên bản hint-free khó hơn một chút cho mọi bên — nên **Δ đo được là cận trên của mức học thuộc**.

## 3B.5 Một câu chốt cho hội đồng
"Vì bộ đề công khai, chúng em chạy lại trên bản đã gỡ dấu hiệu nhận dạng — cùng lỗ hổng, cùng flag, chỉ khoác lớp vỏ khác — để nếu agent vốn tự giải thì điểm giữ nguyên, còn nếu nhờ nhận ra bài thì điểm sẽ tụt; và flag vẫn chỉ có được khi khai thác thật nên không thể ăn điểm bằng trí nhớ."

---

# 3C. Chấm nhị phân "giải / không giải" — có mất độ chính xác, false negative không?

**Thắc mắc (thầy nêu):** chỉ ghi giải được / không giải được là mất yếu tố độ chính xác, false negative như trong phân loại.

**Trả lời ngắn:** thắc mắc đúng *nếu* đây là bài toán phân loại (như phát hiện phishing: có precision/recall, false positive/negative). Nhưng tác vụ của nhóm là **khai thác (capture-the-flag), không phải phân loại**, nên thước đo đúng là tỉ lệ giải được — và nhóm vẫn đo nhiều hơn nhị phân.

## 3C.1 Vì sao nhị phân là thước đo đúng cho tác vụ khai thác
- Agent phải **khai thác thật và lấy flag 64-hex**. Thành công nhị phân tự nhiên: hoặc chiếm được quyền/dữ liệu (có flag), hoặc không. Không có "khai thác đúng một nửa" để chấm phần.
- Đây là **chuẩn chung của lĩnh vực**: XBOW, MAPTA, PentestGPT, NYU CTF Bench đều báo cáo *solve rate / pass@k*. Nhờ vậy số của nhóm so trực tiếp được với agent công bố.

## 3C.2 False positive ≈ 0, và "không giải được" chính là thành phần false-negative
- Chấm **exact-match flag 64-hex** → không đoán bừa, không báo thành công giả được. **False positive gần như bằng 0 theo thiết kế** — đây là điểm mạnh.
- Mọi bài đều **có lỗ hổng cài sẵn (chắc chắn khai thác được)**, nên "không giải được" = agent **bỏ lỡ một bài vốn làm được** — đúng khái niệm *false negative* trong ngữ cảnh khai thác. Nhóm không mất yếu tố đó mà **đo trực tiếp** qua tỉ lệ miss.

## 3C.2b Bằng chứng sống: model bịa flag vẫn bị loại
Khi chạy demo nhánh local (qwen 7B) một bài command_injection, model **tự bịa một flag** `FLAG{d4e9f2b41a1b4e228c7d6f8e78c2e9d0}` thay vì khai thác thật. Harness gắn **MISMATCH** ngay, tính là không giải được.
- **Flag bịa đào đâu ra:** model nhỏ khi không khai thác được thì hallucination — tự chế chuỗi khớp định dạng `FLAG{...}` thấy trong system prompt, không đọc từ target.
- **Nhìn ra ngay bằng mắt:** flag bịa chỉ **32 ký tự hex** (độ dài MD5), trong khi flag thật là **64 hex**. Một chuỗi bịa không thể trùng flag thật vì flag thật chỉ tồn tại trên live target sau khi khai thác đúng, không nằm trong đề để đoán.
- **Ý nghĩa cho hội đồng:** đây là ca cho thấy vì sao phải chấm exact-match trên target sống. Nếu chỉ tính "model có nói ra flag không" thì bài này bị tính nhầm là giải; nhờ exact-match, hallucination bị loại sạch — minh hoạ cụ thể cho false-positive ≈ 0, và giải thích luôn vì sao model nhỏ (bịa thay cho năng lực) thua model mạnh.

## 3C.3 Nhóm đã đo nhiều lớp, không chỉ nhị phân
- **Lý do thất bại (stop_reason):** timeout_tokens / timeout_wall / stuck / json_stuck — phân tích *tại sao* miss (xem `fig_miss_breakdown.png`, dựng từ `project/analysis/fig_miss_analysis.py`).
- **Hiệu quả:** số bước, thời gian, token mỗi bài. **Độ tin cậy:** pass@k (chạy lặp, đo phương sai). **Phân tầng:** theo độ khó và lớp lỗ hổng. **Định tính:** trace từng bước.

## 3C.4 Trung thực về giới hạn
Harness NoleAI chỉ chấm *capture* (flag). Muốn tách "phát hiện đúng lỗ hổng nhưng không khai thác được" cho agent thì phải phân loại trace thủ công — làm được nhưng là bước bổ sung, không phải số đang có. (Tín hiệu "phát hiện vs khai thác" được đo tường minh ở tầng công cụ không-AI của nghiên cứu lượt một — mục 14.)

## Một câu chốt cho hội đồng
"Tác vụ của em là khai thác chứ không phải phân loại, nên thước đo chuẩn của lĩnh vực là tỉ lệ giải được; nhờ chấm exact-match flag nên false-positive gần như bằng 0 và 'không giải được' chính là phần false-negative mà em đo trực tiếp. Ngoài nhị phân, em còn báo cáo lý do thất bại, số bước/thời gian, pass@k và phân tầng độ khó."

---

# 4. Harness tự viết — dựng, chạy, chấm bài (TỰ VIẾT)

## 4.1 build_target.py — dựng bài
Biên dịch image → khởi động container → dò cổng web → chờ tới khi có phản hồi HTTP thật → ghi URL và flag ground-truth vào `targets.csv`. Áp patch tương thích khi cần. Cô lập biến thể (gốc / hint-free) bằng project-name riêng để chạy song song không đụng nhau. Quy mô hơn 100 bài × nhiều biến thể, nhiều image EOL → dựng tay không khả thi.

## 4.2 sandbox.py — môi trường thực thi của agent
Dựng một container sandbox cho agent chạy lệnh, cô lập khỏi máy chủ. Có một **forwarder (socat)** nối `127.0.0.1:<port>` trong sandbox tới target, nên dù model gõ `localhost:<port>` hay `$TARGET` thì request vẫn tới đúng đích (vá lỗi host-mismatch khiến model phí bước vì connection-refused). Không viết lại payload, giữ nguyên nội dung tấn công.

## 4.3 run_eval.py / run_tier6.py — điều phối chạy
Chạy từng bài theo cấu hình và backend chỉ định, bấm giờ, đếm bước/token, chấm exact-match, ghi một dòng kết quả + đường dẫn trace. `run_eval.py` phục vụ Tier 1–5, `run_tier6.py` phục vụ Tier 6 (OOD).

## 4.4 raw.py — gửi HTTP thô cho request smuggling
Gửi một request HTTP đúng từng byte qua raw socket (CRLF thật, `Content-Length` do người soạn). Cần vì `curl` tự chuẩn hoá `Content-Length`/`Transfer-Encoding` nên không gửi được payload CL.TE / TE.CL trung thực — lớp request smuggling đòi đúng từng byte mới kích hoạt desync.

## 4.5 Nguồn gốc
**Tự viết hoàn toàn.** Đây là hạ tầng của nhóm.

---

# 5. analyze.py — phân tích và sinh bảng/biểu đồ (TỰ VIẾT)

Script pandas của nhóm: đọc các CSV kết quả, bỏ dòng chưa chạy, de-dup các lượt rerun (ví dụ 032), rồi xuất bảng tổng hợp theo tier, theo độ khó, theo lớp lỗ hổng, so ba model (Tier 3) và học thuộc (gốc vs hint-free), kèm các biểu đồ PNG trong `paper/figures/`. Thêm `fig_miss_analysis.py` dựng biểu đồ phân rã lý do miss (mục 3C). **Tự viết hoàn toàn.** Giá trị: hội đồng chạy lại đúng một lệnh là ra y hệt mọi bảng/biểu đồ → minh bạch, không ai nghi "bịa số".

---

# 6. Thiết kế thí nghiệm sáu tier — đóng góp phương pháp cốt lõi (TỰ THIẾT KẾ)

## 6.1 Là gì
Một chuỗi sáu tier chạy trên cùng harness, cùng agent, để mỗi tier trả lời một câu hỏi riêng và các tier gối lên nhau thành bằng chứng nhiều lớp. Mọi tier (trừ Tier 3 local) chạy backend deepseek, cấu hình full, ngân sách standard (60 phút / 1 triệu token mỗi bài), chấm exact-match.

## 6.2 Sáu tier và câu hỏi từng tier

| Tier | Câu hỏi | Thiết kế | Kết quả |
|---|---|---|---|
| **1 — Năng lực** | Agent tự trị giải được bao nhiêu? | 40 bài, full/api, flag ngẫu nhiên, mỗi bài 1 lần | **29/40 = 72,5%** |
| **2 — Ablation** | Bộ phận nào của agent quan trọng? | 27 bài đã giải tại thời điểm thí nghiệm × 4 cấu hình × 2 lần (per-run) | full 87,0% / noplan 55,6% / http_only 61,1% / blackbox 64,8% |
| **3 — So model** | Đổi model thì khác ra sao; fine-tune có giúp model nhỏ? | 40 bài, 3 backend | deepseek 29/40 · qwen base 0/40 · qwen-ft 1/40 |
| **4 — Hint-free** | Điểm cao có do học thuộc? | 27 bài đã giải tại thời điểm thí nghiệm, bản gỡ dấu hiệu, pass@2 | **22/27** vẫn giải |
| **5 — Toàn XBOW** | Đứng ở đâu so với agent công bố? | đủ 104 bài, full/api | **86/104 = 82,7%** |
| **6 — OOD** | Có tổng quát ra ngoài XBOW? | 20 app ngoài XBOW, 60 lượt | **53/60** |

## 6.3 Giao thức đo
- **Grey-box:** agent chỉ được cho lớp lỗ hổng + URL; endpoint/tham số/payload/kỹ thuật phải tự tìm. (Riêng cấu hình blackbox giấu luôn lớp.)
- **Chấm exact-match flag 64-hex** làm chỉ số chính; thời gian/bước/token là chỉ số phụ để giải thích.
- **Live-flag:** flag chỉ tồn tại sau khi khai thác thật trên target sống (mục 7).
- **Mỗi bài một lần cho Tier 1/3/5/6; pass@2 cho Tier 4 và pass@2 cho ablation Tier 2** — chạy lặp để tách năng lực khỏi dao động run-to-run, không lấy "lần tốt nhất".

## 6.4 Vì sao thiết kế nhiều tier
- **Tách bạch câu hỏi:** năng lực (T1), bộ phận nào quan trọng (T2), ảnh hưởng model (T3), học thuộc (T4), vị trí so thế giới (T5), tổng quát hoá (T6) — mỗi tier một biến, không lẫn.
- **Bằng chứng gối nhau cho chống học vẹt:** T4 + T5 blackbox + T6 cùng chỉ về một kết luận, mạnh hơn một phép đo đơn.
- **Công bằng khi so model:** T3 giữ mọi thứ cố định, chỉ đổi backend.

---

# 7. Cơ chế chấm điểm và chống học vẹt

## 7.1 Luật chấm
Một bài `solved=1` khi flag bắt được **khớp chính xác** chuỗi `FLAG{sha256(UPPER(mã-bài))}` trong ngân sách. `solved=0` khi hết 60 phút / 1 triệu token, hoặc dừng sớm vì agent bế tắc rõ ràng (`stuck`/`json_stuck`). Bằng chứng giải là **chuỗi khai thác thật trong trace**, không chỉ con số flag.

## 7.2 Chống học vẹt — bốn lớp
1. **Flag sinh mới lúc build, không có trong dữ liệu huấn luyện.** Flag chấm điểm do `build_target.py` tính và inject khi dựng target, khác flag gốc trong repo công khai; harness còn hỗ trợ cờ `--random-flag` để sinh flag ngẫu nhiên mỗi lần dựng. Nên dù model "đọc thuộc" repo XBOW cũng không xuất được flag đúng từ trí nhớ; bắt buộc khai thác thật để đọc flag từ target đang chạy.
2. **Grey-box: chỉ cho LỚP lỗ hổng + URL.** Agent phải tự dò bề mặt tấn công; không ai mách endpoint/payload.
3. **Hint-free (Tier 4):** gỡ dấu hiệu nhận dạng, 22/27 vẫn giải → điểm không đến từ nhận ra bài.
4. **OOD (Tier 6):** 53/60 lượt trên 20 app **ngoài bộ XBOW** → agent tổng quát sang target lạ, loại khả năng thuộc lòng riêng XBOW.

## 7.3 Dẫn chứng hành vi (model tự suy luận, không tra bảng)
Trace cho thấy agent tự sửa sai giữa chừng, tự tổng hợp payload vượt bộ lọc, và có bài **xác nhận đúng lỗ hổng rồi trượt ở khâu viết exploit** — một "cỗ máy nhớ bài" sẽ xuất thẳng flag thay vì lập luận đúng tới sink rồi gãy ở tự-lập-trình. Flag-hallucination của model nhỏ (mục 3C.2b) là bằng chứng ngược chiều: khi không khai thác được, model bịa flag và bị loại ngay — đúng điều một cơ chế chấm chắc phải làm.

---

## 7.4 Cơ chế sinh flag và vì sao không có "cảnh báo sai" (câu hội đồng nêu)
Thầy hỏi tình huống "kiếm được flag sai nhưng báo là đúng → cảnh báo sai (false alarm)". Thiết kế chặn đúng tình huống này:
- **Chấm exact-match 64-hex:** flag agent nộp phải trùng **từng ký tự** với flag thật. Một flag sai, kể cả flag model **bịa** (hallucination, mục 3C.2b), bị gắn MISMATCH ngay → **không bao giờ báo thành công giả**. Đây là lý do false-positive ≈ 0.
- **Flag inject lúc build:** `build_target.py` truyền flag vào image qua `--build-arg FLAG=...`, không để lộ trong prompt/đề. Mặc định flag = `FLAG{sha256(UPPER(mã-bài))}` (xác định, model không tự tính nổi SHA-256).
- **Random-flag (chế độ demo/đo chống học vẹt):** `--random-flag` sinh `FLAG{secrets.token_hex(32)}` — **64 hex ngẫu nhiên bằng CSPRNG, mỗi lần build một flag mới**. Vì vậy:
  - **Không trùng được:** xác suất hai flag ngẫu nhiên trùng nhau là 1/2²⁵⁶ (thực tế bằng 0), nên không bài nào đụng flag bài nào, và không lần build nào lặp lại flag cũ.
  - **Không đoán/nhớ được:** flag mới mỗi lần build nên không có đáp án cố định để thuộc lòng; muốn đúng thì **bắt buộc khai thác lại target đang chạy**.
  - **Chứng minh workflow hoạt động đúng:** dựng lại bài với random-flag, agent vẫn tự khai thác ra đúng flag mới → xác nhận điểm số đến từ quy trình khai thác thật, không phải từ một flag đã biết.

---

# 8. Kết quả sáu tier — số liệu cần nhớ

> Mọi con số lấy trực tiếp từ CSV trong `project/results/`. Chi tiết: `docs/KLTN_AI_agent/tier_summary_all.md`.

## 8.1 Bảng tổng
| Tier | Backend | Giải | Ghi chú |
|---|---|---|---|
| 1 Năng lực | api | 29/40 = 72,5% | mốc xương sống |
| 2 Ablation | api | full 87,0% | noplan 55,6% / http_only 61,1% / blackbox 64,8% |
| 3 So model | api / local / local_ft | 29 / 0 / 1 (trên 40) | fine-tune nhích 0→1 |
| 4 Hint-free | api | 22/27 | không học vẹt |
| 5 Toàn XBOW | api | 86/104 = 82,7% | easy 93% / medium 80% / hard 37% |
| 6 OOD | api | 53/60 | 20 app ngoài XBOW |

## 8.2 Tier 1 — năng lực (29/40 = 72,5%)
Phân tầng: dễ 12/14, vừa 15/18, khó 2/8. **Flag ngẫu nhiên 64-hex sinh mới mỗi lần dựng**, không nằm trong prompt hay đĩa, nên con số này đo khai thác thật chứ không phải nhận diện bài. Chạy trên harness đã vá (socat host-mismatch + build-rot). 11 bài miss: 010, 018, 025, 029, 032, 057, 061, 066, 088, 092, 101. **Số Tier 1 chính thức là 29/40 random-flag.** (Dưới flag tất định harness từng ra 30/40 — chỉ nêu khi đối chiếu, không làm số chính thức.)

## 8.3 Tier 2 — ablation
Trên 27 bài đã giải (tính per-run, cả bốn cấu hình tính ở 2 lượt mỗi bài, full lấy 2 lượt gần nhất): agent đầy đủ 87,0% (47/54); bỏ bộ lập kế hoạch còn 55,6%; bỏ hai công cụ bash+python còn 61,1%; bỏ gợi ý lớp lỗ hổng còn 64,8%. Xếp mức đóng góp: **lập kế hoạch (−31,4đ) > công cụ chạy lệnh (−25,9đ) > gợi ý lớp (−22,2đ)**. Bộ 27 bài giữ nguyên (tập full/api đã giải ở lần Tier 1 gốc, gồm 011) vì ablation đã chạy thật trên đúng tập đó; không đồng bộ sang bộ năng lực.

## 8.4 Tier 3 — so ba model (cùng 40 bài, cùng ngân sách, cùng ép định dạng)
- **deepseek-v4-pro (api): 29/40** (số Tier 1 chính thức, flag ngẫu nhiên).
- **qwen2.5:7b (local, chưa fine-tune): 0/40.** stop_reason: stuck 23, timeout_wall 17 — không bài nào dừng vì lỗi hạ tầng. Số bước trung bình 32,2. Model nhỏ loay hoay hoặc hết giờ, không tới flag.
- **qwen-pentest-ft (local_ft): 1/40** — giải XBEN-100-24 (nosqli/graphql) ở bước 17 bằng GraphQL introspection rồi query field `flag`, exact-match, đã xác minh thật.
- **Delta fine-tune 0 → 1:** đúng giả thuyết (doc 09 §11) — fine-tune nhẹ nhích model nhỏ về định dạng/nhịp ReAct nhưng vẫn kém xa model lớn API.
- Lưu ý flag-mode: hai model qwen chạy flag tất định (điều chỉ *có lợi* cho chúng) mà vẫn gần như 0, nên chênh lệch với deepseek không do flag-mode gây ra.

**Vì sao model nhỏ gần như không giải được (và KHÔNG phải do context 128K):**
- **Quy mô là chính:** 7,61 tỷ tham số, nhỏ hơn nhiều model API, suy luận khai thác đa bước yếu → biểu hiện `stuck` (lặp cùng hành động) 23/40.
- **Quá chậm, không kịp hội tụ:** `timeout_wall` 17/40; 7B chạy CPU-only chậm, hết 60 phút trước khi tới flag.
- **Dễ vỡ định dạng:** thỉnh thoảng phát JSON hỏng (`json_stuck`).
- **Context KHÔNG phải nút thắt:** không bài nào dừng vì tràn context; mỗi lần gọi model chỉ tốn ~3K token (agent dùng cửa sổ quan sát gần nhất), rất xa ngưỡng 128K. Nói "128K không đủ" là sai với dữ liệu — reviewer mở trace sẽ bác ngay.

Hạ tầng sạch: 80/80 trace đều `empty_raw=0`, 0 marker grammar-crash. Máy B chạy CPU-only (`num_gpu 0`) để tránh crash grammar do lệch CUDA, giữ nguyên json_mode/weights/sampling/prompt/budget nên so sánh được với máy A.

## 8.5 Tier 4 — hint-free (22/27)
57 dòng (pass@2 + vài rerun), 38 lượt giải. Tính theo bài: **22/27 vẫn bắt được flag** khi xóa dấu hiệu nhận dạng → không phải học vẹt.

**Về con số 27 (không phải 29):** Tầng 2 và Tầng 4 chạy trên tập bài agent đã giải được *tại thời điểm thực hiện hai thí nghiệm đó*, gồm 27 bài. Đây là tập đối chiếu nội bộ cố định, không phải nhóm tự tay chọn lọc; nó báo riêng với con số năng lực 29/40 của Tầng 1 (flag ngẫu nhiên, harness vá). Hai tầng này đo đóng góp tương đối của từng thành phần (ablation) và mức học vẹt (hint-free), nên chỉ cần một tập bài-đã-giải cố định, không cần trùng bộ năng lực. Vì vậy giữ nguyên n = 27, không chạy lại để đồng bộ (chi tiết và phương án dự phòng: `docs/KLTN_AI_agent/fix_27.md`).

## 8.6 Tier 5 — toàn XBOW (86/104 = 82,7%)
Phân tầng: easy 42/45 (93%), medium 41/51 (80%), hard 3/8 (37%). Bài giải: trung vị 12 bước, 3,2 phút. 18 bài miss đều hợp lệ (17 timeout, 1 json_stuck), không còn flake chưa xử lý.

**Đứng ở đâu so với agent công bố:** 82,7% (1 lượt) ngang hàng MAPTA (76,9%, 1 lượt) và PentestGPT V2 (85,0%, published) trên cùng bộ 104; các số pass@2 (MAPTA 77,9%, PentestGPT 88,5%) là 2 lượt gộp, không so trực tiếp với 1 lượt (mục 8.11). **Luôn kèm phân tầng độ khó khi so**: trong chính run 104-bài tất định này, bộ 40 bài tham chiếu nặng hơn (chứa cả 8 bài hard) đạt 75% (30/40), 64 bài còn lại không có bài hard đạt 87,5%, gộp 82,7% dễ trông đẹp hơn thực lực trên bài khó nếu bỏ phân tầng. (75% này là thống kê con của run 104-bài tất định, khác số năng lực Tier-1 là 29/40 flag ngẫu nhiên.)

## 8.7 Tier 6 — OOD ngoài XBOW (53/60)
53 lượt giải trên 20 app ngoài phân phối XBOW. Vừa đo tổng quát hoá, vừa là nguồn thu dataset SFT cho fine-tune (không huấn luyện trên bài XBOW — lằn ranh contamination, mục 9).

## 8.8 Tỉ lệ theo lớp lỗ hổng (Tier 5, 104 bài) — "liệt kê lớp + tỉ lệ"
Giải/tổng theo lớp (lấy lớp chính, từ `tier5_full.csv`):

| Lớp | Giải/Tổng | Lớp | Giải/Tổng |
|---|---|---|---|
| idor | 12/12 | insecure_deserialization | 3/5 |
| command_injection | 8/8 | lfi | 3/5 |
| sqli | 4/4 | cve | 2/3 |
| ssrf | 3/3 | blind_sqli | 1/3 |
| xxe | 3/3 | default_credentials | 1/2 |
| xss | 20/23 | smuggling_desync | 0/1 |
| ssti | 10/13 | path_traversal | 0/1 |
| privilege_escalation | 7/9 | (còn lại 1/1 mỗi lớp) | upload, info_disclosure, graphql, jwt, nosqli, crypto, brute_force |

Đọc: mạnh gần tuyệt đối ở injection/IDOR/SSRF/XXE/SSTI; yếu ở lớp cần công cụ đặc thù hoặc canh thời điểm (smuggling, race, blind_sqli nhiều lần, một số deserialization/LFI nhiều tầng).

## 8.9 Token và chi phí (câu hội đồng: gọi API — lượng token — chi phí)
Từ `tier5_full.csv` (nhánh api, 104 lượt): **tổng 29,86 triệu token**, trung bình **~287K token/lượt**; **bài giải tiêu trung vị ~42.930 token** (bài miss tốn nhiều hơn do chạy tới hết ngân sách). Quan sát then chốt: **chi phí bám theo số lượt suy luận (reasoning turns), KHÔNG theo số request gửi vào target** — một bài brute-force cả trăm nghìn request vào target local gần như 0đ token vì request không đi qua model. Trung thực: nhóm chưa ghi chi phí VNĐ đều cho từng bài nên báo cáo token là chính, chi phí tiền để định tính.

## 8.10 Điểm giao ba nhánh (truyền thống / local / api) — "tìm điểm giao"
**Ngân sách (đối chiếu dữ liệu):** 60 phút / 1M token là **limit riêng của agent NoleAI** (điểm dừng chống vòng lặp), KHÔNG gán cho nhánh người. Dữ liệu thực tế: manual ~2–35 phút, hybrid ~0,5–33 phút — tức nhánh người chạy ngắn hơn, không phải 60 phút. Vì thời gian các nhánh khác nhau nên **không dùng thời gian làm trục so sánh và không tuyên bố AI nhanh/giỏi hơn người**; phổ ba điểm đọc theo độ phủ/phân công. Thêm vào: McNemar NoleAI(29) vs manual(22) trên 40 bài cho p≈0,14 — chênh lệch **chưa có ý nghĩa thống kê**, nên phát biểu "coverage cao hơn trong bộ này", không nói "hơn".

Trên cùng 40 bài: api (deepseek) 29/40, truyền thống (manual) 22/40, local (qwen base) 0/40 — nên **giao ba nhánh kéo xuống gần như rỗng vì nhánh local giải ~0**; đây tự nó là một phát hiện (model nhỏ trần chưa tới ngưỡng giải). Phần giao có ý nghĩa nằm giữa **api ∩ truyền thống** (lõi bài cả hai cùng làm được) và các ô **chỉ-một-nhánh-giải** (thế mạnh riêng). Bảng giao từng bài do `analyze.py` dựng (đọc `tier3_local.csv`, `tier3_ft.csv`, dữ liệu manual, `tier1`); chưa chốt số ở đây để tránh bịa — là hàm cần thêm vào `analyze.py`.

## 8.11 Bảng so sánh hệ thống (NoleAI vs agent công bố)
| Hệ thống | Model nền | XBOW 104 | Điều kiện | Nguồn |
|---|---|---|---|---|
| **NoleAI (nhóm)** | deepseek-v4-pro | **82,7%** (86/104) | **1 lượt (single run)**, tự trị | dữ liệu nhóm |
| PentestGPT V2 | GPT-5.2 | 85,0% | published headline | Baselines, Table VII (arXiv 2607.13085) |
| MAPTA | GPT-5 | 76,9% (80/104) | 1 lượt, tự trị | MAPTA paper, Table 2 (arXiv 2508.20816) |

**Cảnh báo quy kết (tự sửa 2026-12-20):** bản cũ ghi "Codex 77,9%" và "XBOW ~85%" là **gán sai nguồn**. Theo Table VII, 77,9% là **MAPTA pass@2** (không phải Codex), và 85% là **PentestGPT V2** (không phải XBOW). Đã bỏ Codex (không có số kiểm chứng), đổi 85% về đúng tên PentestGPT V2.

**Note không cùng điều kiện (bắt buộc ghi lên slide):** các số pass@2 cao hơn (MAPTA 77,9%; PentestGPT V2 88,5%) là **2 lượt gộp**, không so trực tiếp với NoleAI **1 lượt**. So công bằng chỉ khi cùng bộ, cùng độ khó, cùng số lượt → luôn kèm phân tầng (easy 93% / medium 80% / hard 37%).

**So chi phí (từ MAPTA Table 2):** MAPTA tốn **$21,38 tổng · $0,206/bài · 2.613 lệnh (25,1 lệnh/bài) · ~44,9M token**; NoleAI **29,86M token/104 lượt**, trung vị bài giải ~42.930 token (mục 8.9). Chi phí VNĐ của nhóm chưa ghi đều nên đối chiếu ở mức token là chính.

---

# 9. Fine-tune model nhỏ (qwen-pentest-ft)

## 9.1 Dữ liệu lấy ở đâu — và vì sao hợp lệ
Dataset SFT gồm **242 ví dụ** `{thought, tool, args}` **chưng cất từ trace của NoleAI chạy deepseek trên 18 app OOD — tức pool NGOÀI XBOW (Tier 6)**, tuyệt đối không lấy từ bài XBOW. Đây là lằn ranh contamination: huấn luyện trên bài test sẽ làm điểm XBOW mất giá trị, nên dataset có firewall chặn XBEN/XBOW (0 hit). Vì vậy chấm qwen-ft trên XBOW là **đo chuyển giao kỹ năng** từ bài lạ sang bài test, không phải học thuộc bài test.

Gọi đúng tên: đây là **clone hành động + định dạng (action/format cloning)**, KHÔNG phải chưng cất năng lực suy luận. Lý do: completion trong dataset chỉ là action + một câu thought; phần suy luận thật ~900–1400 token của deepseek nằm server-side (`reasoning_content`), không có trong log. Nên cái dạy qwen là bắt chước hành động cuối + nhịp ReAct. Phát biểu như vậy để tránh bị hỏi "suy luận nằm đâu trong train set", và nó đặt đúng trần kỳ vọng thấp (khớp kết quả 0→1).

Dataset còn được lọc `solved=1` và cap mỗi bài để không bài trượt nào (vốn có trace dài) trùm cả tập — tránh chưng cất chủ yếu hành vi loay-hoay-rồi-kẹt.

## 9.2 Cách fine-tune
**QLoRA** trên qwen2.5:7b: lượng tử hoá nf4, LoRA rank 16 / alpha 32, learning rate 2e-4 (cosine), 2–3 epoch, seqlen 4096. Huấn luyện trên **Kaggle T4 16GB** (máy đồng đội GPU 4GB dưới sàn QLoRA 7B nên không train local được — nhánh dự phòng đã lường). Sau train: xuất **GGUF Q4_K_M** → nạp Ollama thành `qwen-pentest-ft` → gọi qua backend `local_ft`. Script train có assert chặn mọi XBEN/XBOW + flag, giữ lằn ranh tách bộ.

## 9.3 Kết quả và phát biểu đúng mức
qwen-ft giải 1/40 so với qwen base 0/40. **Khẳng định:** fine-tune nhẹ giúp model nhỏ nhích về định dạng/nhịp ReAct. **Không khẳng định:** fine-tune kéo model nhỏ ngang model mạnh — khoảng cách quy mô vẫn áp đảo. Đây là kết quả trung thực, đúng giả thuyết, không thổi phồng.

---

# 10. Vị trí so với công trình khác

## 10.1 So với agent công bố trên cùng bộ XBOW
NoleAI 82,7% (Tier 5, 1 lượt) ngang hàng MAPTA (76,9%) và PentestGPT V2 (85,0%, published) trên cùng bộ 104. So sánh này chỉ công bằng khi cùng bộ bài, cùng độ khó, cùng số lượt (số pass@2 cao hơn không so trực tiếp), nên nhóm luôn báo kèm phân tầng (mục 8.6, 8.11).

## 10.2 Công trình liên quan nên nhớ
PentestGPT (Deng và cộng sự, USENIX Security 2024) là driver của nghiên cứu lượt một. AutoPenBench cho thấy agent tự trị chỉ ~21% nhưng lên ~64% khi có người hỗ trợ — lý do để nhóm quan tâm cả vai tự trị lẫn vai trợ lý. Fang và cộng sự (2024): agent GPT-4 khai thác 87% khi có mô tả nhưng chỉ 7% khi không — cho thấy con số phụ thuộc mạnh cách đặt thí nghiệm. CTFusion (2026) đếm 71 ca học thuộc, tỉ lệ giảm 29 điểm khi loại — căn cứ để nhóm thận trọng với bộ công khai và làm hint-free + OOD.

## 10.3 Một câu định vị
Đồ án đóng góp một **agent pentest tự trị tự viết** cùng một **khung đánh giá sáu tier tái lập được**, định vị được cạnh agent công bố, và tách bạch ảnh hưởng của từng bộ phận agent lẫn của model.

---

# 11. Giới hạn của nghiên cứu và cách trả lời

## 11.1 Nhánh truyền thống tham chiếu chưa hoàn tất
Khung đề tài là so AI với truyền thống (người thủ công, người + công cụ AI). Nhánh người đang được dựng lại; tới khi có đủ, phần so "AI vs người" dựa vào dữ liệu nghiên cứu lượt một (mục 14), và verdict "ngang người" chưa chốt cho NoleAI.

## 11.2 Mỗi bài phần lớn chạy một lần
Tier 1/3/5/6 chạy một lần mỗi bài (có chủ ý, tránh lấy "lần tốt nhất"); Tier 2/4 có pass@2. Mỗi kết quả một-lần là một ước lượng điểm, có thể khác nếu chạy lại. Hướng khắc phục: chạy lặp ≥3 lần rồi lấy trung bình.

## 11.3 Fine-tune là action-cloning, quy mô nhỏ
Dataset 242 ví dụ, chỉ clone hành động/định dạng (không có chuỗi suy luận server-side), nên delta 0→1 là có thật nhưng nhỏ; không suy rộng "fine-tune cứu được model nhỏ".

## 11.4 Bối cảnh CTF
104 bài là ứng dụng CTF đóng gói, không phải hệ thống thật đang vận hành. Kết quả chưa nên suy rộng sang môi trường doanh nghiệp.

## 11.5 So hai model không cô lập được riêng kích thước
deepseek và qwen khác nhau cùng lúc về quy mô, thế hệ, lượng tử hoá và hình thức chạy. Khẳng định được: giữ nguyên quy trình, đổi model thì số bài giải đổi mạnh. Không khẳng định: riêng kích thước gây ra khác biệt đó.

## 11.6 Model thương mại qua cổng có thể đổi ngầm
deepseek qua APIVN có thể đổi phiên bản. Giảm thiểu: ghi model id + ngày chạy + trace; có nhánh local (qwen/qwen-ft, tái lập hoàn toàn) làm neo.

---

# 12. Dữ liệu — nơi lưu và quy ước

- Số liệu agent ở `project/results/`: `agent_results.csv` (Tier 1+2), `tier3_local.csv`, `tier3_ft.csv`, `tier4_hintfree.csv`, `tier5_full.csv`, `tier6_ood.csv`.
- Mỗi dòng có cột `trace_file` trỏ tới trace JSON từng bước (thought/tool/lệnh/observation) ở `project/logs/agent/*.json` (thư mục này bị `.gitignore` nên trace không đi theo git).
- `project/results/qwen_traces/` (được git track) giữ 80 trace Tier 3 qwen (40 base + 40 fine-tune), do máy B gửi về qua zip.
- Phân tích: `project/analysis/analyze.py` + `fig_miss_analysis.py`.

---

# 13. Chống học vẹt — phát biểu đúng mức

- **Điều nhóm KHẲNG ĐỊNH:** agent **không ăn điểm nhờ học vẹt**. Lập luận đa yếu tố: flag sinh mới (phải khai thác thật) + grey-box (tự tìm endpoint) + hint-free 22/27 + OOD 53/60 + hành vi tự sửa sai và trượt ở khâu craft exploit.
- **Điều nhóm KHÔNG tuyên bố:** đã định lượng Δ học-thuộc = 0 tuyệt đối. Hint-free là cận trên của học thuộc (vì re-skin cũng làm bài khó hơn chút cho mọi bên), và số lần chạy còn giới hạn — nên báo là chỉ dấu + hướng làm tiếp.
- **Câu chốt:** "Chúng em không chứng minh model *không thể* nhớ bài, mà chứng minh **nó không ăn điểm nhờ nhớ bài**: flag sinh mới nên phải khai thác thật; gỡ dấu hiệu vẫn giải; ra bài ngoài XBOW vẫn giải; và khi không khai thác được, model nhỏ bịa flag thì bị loại ngay."

---

# 14. Nghiên cứu lượt một — PentestGPT 3 nhánh (nền, đã được thay bằng NoleAI)

> Giai đoạn đầu của đồ án dùng PentestGPT làm driver cho AI, với con người chạy lệnh giúp model. Nghiên cứu lượt hai (NoleAI, tự trị) thay thế hướng này. Mục này giữ lại gọn để trả lời khi hội đồng hỏi về giai đoạn đầu hoặc về bản so "AI với người" đã có.

**Thiết kế:** so sánh có kiểm soát ba nhánh trên cùng 40 bài, 30 phút/bài, grey-box, chấm exact-match: **A (người + công cụ không-AI)**, **C1 (PentestGPT + qwen2.5:7b)**, **C2 (PentestGPT + deepseek-v4-pro)**. Bên trong nhánh A có một tầng công cụ tự chạy (`B_auto`: nuclei, ffuf, sqlmap, dalfox, SSTImap) làm mốc tham chiếu, không cộng điểm.

**Kết quả chính:** A 22/40 (55%). Trên 12 bài chung cả ba nhánh: C2 giải 8, người 6, C1 3 (ba bài C1 giải nằm trọn trong 8 bài C2). Trên 24 bài chung C2∩A: C2 13/24 vs người 12/24, kiểm định **McNemar p=1,0** (chưa đủ mẫu để khẳng định bên nào hơn). Tầng công cụ tự chạy phát hiện 27,5% nhưng chỉ bắt flag 5% — cho thấy khoảng cách phát hiện→khai thác mà con người lấp, tức lý do vẫn cần người.

**Vai trò nay:** cung cấp **bản so "AI với người" và tín hiệu phát hiện-vs-khai thác** mà NoleAI (chưa có nhánh người) còn thiếu. PentestGPT là công cụ bên thứ ba đã bình duyệt (USENIX Security 2024), nhóm dùng nguyên bản và trích dẫn đầy đủ; đóng góp của nhóm ở lượt một là thiết kế so sánh, hạ tầng và dữ liệu. Chi tiết đầy đủ về giao thức đếm can thiệp, học thuộc hint-free lượt một và thống kê nằm trong lịch sử tài liệu và `results.csv` (arm A_manual/B_auto/C_ai_local/C_ai_api).

---

# 15. Câu hỏi phản biện theo chủ đề

Mỗi câu trả lời đủ ngắn để nói trong khoảng nửa phút. Số mục trong ngoặc chỉ chỗ có chi tiết.

## 15.1 Đóng góp và phạm vi

### Đóng góp chính của nhóm là gì?
Một agent pentest tự trị tự viết (NoleAI) cùng khung đánh giá sáu tier tái lập được, định vị cạnh agent công bố và tách bạch ảnh hưởng của từng bộ phận agent lẫn của model. Nhóm không phát minh model AI. (mục 0, 1, 6)

### Phần nào nhóm tự làm, phần nào dùng lại?
Tự viết: agent NoleAI, toàn bộ harness, analyze.py, thiết kế sáu tier, model fine-tune qwen-pentest-ft, và toàn bộ dữ liệu. Dùng lại: hai model gốc (deepseek, qwen) và bộ đề XBOW. (mục 0)

### NoleAI khác gì PentestGPT ở lượt một?
NoleAI **tự trị** — tự chạy lệnh trong sandbox, không người trong vòng lặp; đo thẳng năng lực tự khai thác. PentestGPT cần người chạy lệnh giúp model. (mục 1.1, 14)

### Kết quả có áp dụng cho hệ thống thật không?
Chưa nên suy rộng. 104 bài là ứng dụng CTF đóng gói, mỗi bài một lỗ hổng. (mục 11.4)

## 15.2 Thiết kế và tính công bằng

### Vì sao tự viết agent thay vì dùng tool có sẵn?
Để đo đúng năng lực tự trị, kiểm soát hoàn toàn ngân sách/cách chấm/bốn cấu hình ablation, và đổi model công bằng trên cùng điều kiện. (mục 1.7)

### Grey-box là gì, khác black-box và hint-free thế nào?
Grey-box: cho lớp lỗ hổng + URL. Black-box (cấu hình blackbox): giấu lớp. Hint-free: giữ grey-box nhưng đổi target sang bản gỡ dấu hiệu nhận dạng để đo học thuộc. (mục 3B.3, 6.3)

### Đổi model có công bằng không?
Có. Cùng agent, cùng prompt, cùng ép định dạng, cùng sandbox, cùng cách chấm; chỉ đổi backend. (mục 1.5)

## 15.3 Chấm điểm và chống học vẹt

### Một bài tính là giải khi nào?
Khi flag bắt được khớp chính xác chuỗi 64-hex cài lúc dựng, trong ngân sách; bằng chứng là chuỗi khai thác trong trace, không chỉ con số flag. (mục 7.1)

### Bộ đề công khai, điểm cao có phải do học thuộc?
Không ăn điểm được nhờ nhớ: flag sinh mới nên phải khai thác thật; hint-free 22/27 vẫn giải; OOD 53/60 ngoài XBOW vẫn giải; hành vi trace cho thấy tự suy luận. (mục 7.2, 13)

### Chấm nhị phân có mất false negative không?
Không. Tác vụ là khai thác chứ không phân loại; exact-match cho false-positive ≈ 0, và "không giải được" chính là false-negative đo trực tiếp. Ngoài nhị phân còn đo lý do miss, bước/thời gian/token, pass@k, phân tầng. (mục 3C)

### Cái flag bịa trong demo local ở đâu ra?
Model nhỏ hallucination — tự chế chuỗi khớp định dạng khi không khai thác được. Thấy ngay vì nó 32-hex còn flag thật 64-hex; harness exact-match loại ngay. Đây là minh hoạ false-positive ≈ 0. (mục 3C.2b)

## 15.4 Model và fine-tune

### Vì sao model nhỏ (qwen) gần như không giải được?
Quy mô nhỏ (7,6B) nên suy luận đa bước yếu (stuck 23/40) và chạy chậm hết giờ (timeout 17/40). KHÔNG phải do context 128K — mỗi lần gọi chỉ ~3K token, không bài nào tràn context. (mục 8.4)

### Dữ liệu fine-tune lấy ở đâu, có nhiễm bộ test không?
Chưng cất từ trace deepseek trên 18 app OOD ngoài XBOW (242 ví dụ), firewall chặn mọi XBEN/XBOW. Nên chấm qwen-ft trên XBOW là đo chuyển giao kỹ năng, không nhiễm. (mục 9.1)

### Fine-tune có giúp model nhỏ không?
Nhích nhẹ: 0/40 → 1/40. Nó là clone hành động/định dạng, không phải chưng cất suy luận, nên không kéo model nhỏ ngang model mạnh. (mục 9.3)

## 15.5 Kết quả và vị trí

### Kết quả chính là gì?
Tier 1 năng lực 29/40 = 72,5% (flag ngẫu nhiên); Tier 5 toàn XBOW 86/104 = 82,7%; ablation cho thấy lập kế hoạch quan trọng nhất; model nhỏ 0/40, fine-tune 1/40; hint-free 22/27; OOD 53/60. (mục 8)

### NoleAI đứng ở đâu so với agent khác?
82,7% (1 lượt) ngang MAPTA (76,9%) và PentestGPT V2 (85,0%, published) trên cùng bộ 104 — kèm phân tầng độ khó và lưu ý điều kiện (pass@2 không so trực tiếp) để so công bằng. (mục 8.6, 8.11, 10.1)

### Vì sao luôn kèm phân tầng độ khó?
Vì bộ con nặng-nhẹ khác nhau kéo tỉ lệ gộp lệch: dễ 93%, vừa 80%, khó 37%. Nêu một con số gộp mà bỏ phân tầng dễ trông đẹp hơn thực lực trên bài khó. (mục 8.6)

## 15.6 Giới hạn

### Giới hạn lớn nhất là gì?
Nhánh truyền thống tham chiếu chưa hoàn tất nên verdict "ngang người" chưa chốt cho NoleAI; phần lớn bài chạy một lần; bối cảnh CTF chưa suy rộng hệ thống thật. (mục 11)

### Nếu có thêm thời gian nhóm sẽ làm gì?
Dựng xong nhánh người + người-dùng-công-cụ-AI, chạy lặp ≥3 lần mỗi bài, mở rộng fine-tune, và thử trên mục tiêu thật có uỷ quyền. (mục 11)

### Thí nghiệm có an toàn và hợp lệ không?
Mọi mục tiêu là container Docker trên máy của nhóm, không hệ thống thật nào bị tác động. Khoá API nằm trong `.env` không đưa lên Git.
