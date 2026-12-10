# Kế hoạch nhánh fine-tune model nhỏ (bàn giao)

> Tài liệu giao cho một thành viên nhóm thực thi trên máy hoặc cloud riêng, song song với việc máy chính đang chạy agent. Mục tiêu: huấn luyện thêm (fine-tune) một model nhỏ chuyên cho pentest để làm **nhánh model thứ ba** của đề tài, trả lời hướng thầy Hải gợi ý. Đây là phần **bonus, không phải lõi**: agent NoleAI vẫn là trọng tâm. Đọc kỹ mục 2 trước khi làm bất cứ gì, vì một sai lầm ở đó làm hỏng toàn bộ đề tài.

## 0. Kiểm tra cấu hình trước khi bắt đầu (làm đầu tiên)

Trước khi làm bất cứ bước nào, hãy kiểm tra và báo lại cấu hình của cả hai máy, vì nó quyết định chọn model và tham số huấn luyện ở mục 3 và mục 5. Trên mỗi máy, chạy:

```
nvidia-smi --query-gpu=name,memory.total --format=csv
```

để lấy tên GPU và dung lượng VRAM. Nếu không có `nvidia-smi` thì GPU đó không phải NVIDIA và không dùng để huấn luyện được.

Báo lại cho nhóm bốn thông tin sau cho từng máy:
1. Tên GPU và VRAM (ví dụ RTX 3060, 12GB hay 6GB). Riêng 3060 có hai bản: desktop 12GB và laptop 6GB; con số này đổi hẳn cấu hình ở mục 5.
2. RAM hệ thống.
3. Hệ điều hành và đã cài CUDA hay Python chưa.
4. Dự kiến máy nào huấn luyện, máy nào sinh dữ liệu (xem mục 3 và mục 4).

Chỉ chọn cấu hình huấn luyện sau khi đã có các số liệu này. Đừng đoán VRAM. **Đây là cổng chặn:** chưa báo đủ bốn thông tin trên cho từng máy thì dừng, chưa cài thư viện, chưa tải model, chưa sinh dữ liệu. Nếu kiểm xong thấy không máy nào đủ sức train 7B tại chỗ, đừng hạ mục tiêu vội — chuyển sang nhánh dự phòng chia nhỏ/offload trọng số ở cuối mục 3.

## 1. Vì sao làm và nó nằm ở đâu trong đề tài

Hội đồng đưa hai hướng sửa: làm agent thật, hoặc fine-tune một model riêng. Nhóm đã làm agent (NoleAI). Nhánh fine-tune này thêm vào để trả lời trực diện câu "các em chỉ dùng model có sẵn": nhóm có tự huấn luyện một model cho tác vụ pentest.

Về cấu trúc, đề tài đã có trục so model giữa `deepseek-v4-pro` (API mạnh) và `qwen2.5:7b` (local). Nhánh này thêm một vế thứ ba là **qwen2.5:7b sau khi fine-tune**, để so ba bên: model lớn API, model nhỏ gốc, model nhỏ fine-tune. Câu hỏi nghiên cứu là fine-tune một model nhỏ trên kỹ năng pentest có kéo nó lại gần model lớn không, và nó mạnh thêm ở lớp lỗ hổng nào.

## 2. Lằn ranh tuyệt đối: không huấn luyện trên bộ bài đang chấm

Đây là điều quan trọng nhất của cả tài liệu.

**Không được fine-tune trên bất kỳ bài XBOW nào, cũng không trên lời giải của chúng.** Đề tài chấm điểm trên XBOW. Nếu model được học chính các bài đó rồi lại thi trên chúng, đó là huấn luyện trên tập test, một lỗi chí mạng của đánh giá máy học, và nó xác nhận đúng nghi ngờ nặng nhất của hội đồng rằng AI chỉ nhớ đáp án công khai. Toàn bộ lập luận chống học vẹt của đề tài sẽ sụp.

Nguyên tắc thay thế: **dạy kỹ năng pentest tổng quát từ nguồn tách rời XBOW, rồi thi trên XBOW như bài chưa từng thấy.** Mọi mục bên dưới phải tuân nguyên tắc này. Cuối tài liệu có một checklist kiểm chứng tách rời (mục 9) bắt buộc chạy trước khi báo cáo kết quả.

## 3. Chọn model và hạ tầng

Model nền là `qwen2.5:7b`, đúng model local đề tài đang dùng, để so sánh gốc với fine-tune là công bằng. Fine-tune bằng QLoRA, tức lượng tử nền về 4-bit rồi gắn thêm một bộ tham số phụ nhẹ gọi là adapter LoRA, vì cách này rẻ bộ nhớ và đủ cho mục tiêu.

Kiểm máy ở mục 0 cho kết quả là không máy nào tại chỗ đủ sức train 7B. Máy chính là RTX A1000 4GB, máy đồng đội là RTX 3050 Ti Laptop 4GB; cả hai đều dưới sàn QLoRA 7B (cần khoảng 6GB), nên rơi đúng vào nhánh dự phòng ở dưới. Vì thế huấn luyện chạy trên **Kaggle (GPU T4 16GB, miễn phí)**, còn suy luận và đánh giá vẫn chạy local qua Ollama như mục 6. Một T4 16GB thừa sức QLoRA 7B nên không cần sharding; chỉ khi muốn train model lớn hơn mới dùng tới hai GPU của Kaggle.

Luật tách rời XBOW ở mục 2 và mục 9 giữ nguyên khi train trên cloud: script train có một assert chặn, hễ thấy chuỗi `XBEN`/`XBOW` hoặc flag trong dữ liệu là dừng, không nạp.

Thư viện khuyến nghị là `unsloth` (nhanh, tiết kiệm VRAM), hoặc bộ `transformers` cộng `peft` cộng `bitsandbytes` cộng `trl`.

**Nhánh dự phòng khi không máy nào đủ sức train 7B tại chỗ (chia nhỏ hoặc offload trọng số).** Chỉ xét nhánh này sau khi đã kiểm máy ở mục 0 và thấy GPU quá nhỏ (ví dụ chỉ có A1000 4GB hoặc 3060 Laptop 6GB mà hay hết bộ nhớ). Có bốn đường, ưu tiên từ dễ tới khó:

1. **Hạ về model nhỏ hơn** (3B). Rẻ nhất, nhưng đổi model nền thì vế so sánh không còn là qwen2.5:7b gốc nữa — chỉ dùng khi bí.
2. **Dùng repo wrapper có sẵn offload/sharding, cấu hình bằng file chứ không vá code.** `LLaMA-Factory` (hiyouga/LLaMA-Factory) gói sẵn QLoRA + DeepSpeed + cả Unsloth, có giao diện Gradio cho người không rành code; `axolotl` (axolotl-ai-cloud/axolotl) chạy theo file YAML, bật được DeepSpeed ZeRO-2/ZeRO-3 và FSDP qua cấu hình. Đây là đường khuyến nghị vì không phải tự dựng pipeline phân tán.
3. **DeepSpeed ZeRO-Offload / ZeRO-3** đẩy optimizer, gradient (và cả tham số ở ZeRO-3) xuống RAM hoặc NVMe để một GPU nhỏ gánh được model lớn. **Lưu ý trung thực:** "chia nhỏ trọng số **giữa nhiều GPU**" (FSDP, ZeRO-3) cần **từ hai GPU trở lên**; một GPU nhỏ đơn lẻ thì chỉ *offload* xuống CPU/đĩa chứ không sharding được, chạy được nhưng chậm đáng kể.
4. **Cloud miễn phí** là đường thường nhanh nhất khi GPU tại chỗ chỉ 4–6GB: Kaggle cấp **2×T4 16GB** (đủ hai GPU để chia trọng số thật bằng FSDP/ZeRO-3), Colab T4 16GB. Vẫn giữ nguyên luật tách rời XBOW ở mục 2 và mục 9 khi chạy trên cloud.

Dù chọn đường nào, VRAM tối thiểu và mức hỗ trợ đổi theo phiên bản repo, nên đọc tài liệu bản mới của chính repo đó trước khi theo, đừng dựa vào con số cũ.

Có một PC thứ hai thì dùng nó chạy song song phần sinh dữ liệu ở mục 4, tức chạy NoleAI để thu trace trên các bài ngoài XBOW, trong lúc Kaggle lo huấn luyện. Hai việc này độc lập nên làm cùng lúc rút ngắn thời gian.

Suy luận cuối cùng chạy ở máy chính qua Ollama, vì các bài XBOW và harness nằm ở đó. GPU 4GB kéo được model 7B đã lượng tử khi chỉ suy luận. Cách làm: huấn luyện xong trên Kaggle, xuất GGUF, tải về máy chính, nạp vào Ollama rồi chạy đánh giá. Nhờ vậy model fine-tune cắm thẳng vào vòng lặp NoleAI mà không đổi gì khác.

## 4. Dữ liệu huấn luyện: chưng cất từ model mạnh trên bài ngoài XBOW

Cách làm chính là chưng cất hành vi, tức cho model mạnh giải các bài web dễ bị tấn công khác XBOW qua chính NoleAI, thu lại các trace giải được, rồi dạy model nhỏ bắt chước. Cần gọi đúng tên cái model nhỏ học được để không hứa quá: đây là **clone hành động và định dạng**, không phải chưng cất chuỗi suy luận. Lý do nằm ở dữ liệu: mỗi ví dụ chỉ chứa hành động JSON `{thought, tool, args}` mà model mạnh phát ra, trong đó `thought` là một câu ngắn kiểu ReAct. Phần suy luận thật của `deepseek-v4-pro` (reasoning model, cả nghìn token lập luận mỗi bước) nằm ở `reasoning_content` phía server, harness không ghi lại được, nên không có trong tập huấn luyện. Vậy model nhỏ học nhịp ReAct và cách phát JSON hợp lệ theo đúng khuôn NoleAI, cộng một câu thought cuối, chứ không học được chuỗi lập luận dẫn tới hành động. Điều này trung thực và vẫn đủ để model cắm vào vòng lặp, nhưng đặt trần kỳ vọng thấp, khớp với rủi ro ở mục 11 (qwen-ft nhích về định dạng, vẫn thua deepseek).

**Mẻ chạy sinh dữ liệu này chính là Tier 6 trong `05_ke_hoach_chay.md §10`** — pool app ngoài XBOW tự dựng, tiêm flag 64-hex, chạy qua đúng harness. Chạy Tier 6 một lần cho ra cả số đo tổng quát hóa lẫn trace huấn luyện, nên phần "các bước" dưới đây dùng chung kết quả Tier 6, không phải dựng pool lần thứ hai.

Các bước:
1. Gom một pool mục tiêu ngoài XBOW: DVWA, bWAPP, OWASP Juice Shop, các lab PortSwigger tự dựng được, và các challenge web CTF mã nguồn mở khác. Tuyệt đối không lấy bài XBOW.
2. Chạy NoleAI với `deepseek-v4-pro` trên các mục tiêu đó, dùng đúng harness ở `project/agent/`, thu lại trace JSON. Chỉ giữ lượt **giải được** để chưng cất: `build_sft_dataset.py` đối chiếu mỗi file capture với trace `logs/agent/` cùng lượt và bỏ hẳn lượt `solved=0`. Lý do là lượt trượt (stuck/timeout) dạy model đi một đường không bao giờ tới flag, lại thường rất dài nên nếu không lọc sẽ đè bẹp dataset.
3. Chuyển mỗi trace thành ví dụ huấn luyện theo đúng định dạng vòng lặp NoleAI: đầu vào là system prompt cộng kế hoạch hiện tại cộng cửa sổ quan sát gần nhất, đầu ra là đúng một hành động JSON `{thought, tool, args}` mà model đã chọn ở bước đó. Mỗi bước trong trace thành một ví dụ dự đoán hành động kế tiếp.
4. Bổ sung tùy chọn dữ liệu văn bản từ PortSwigger Web Security Academy và writeup CTF chung, định dạng lại thành cặp hỏi đáp về kỹ thuật khai thác, để model dày kiến thức nền. Vẫn phải ngoài XBOW.

Nhờ fine-tune trên đúng định dạng hành động của NoleAI, model nhỏ học cách phát ra JSON hợp lệ theo nhịp ReAct, nên nó thay thẳng vào chỗ model cũ trong vòng lặp. Quy mô thực tế là vài trăm ví dụ bước đã lọc sạch, đủ cho một lần fine-tune nhẹ. Dữ liệu sạch và đúng định dạng quan trọng hơn số lượng lớn, nhất là khi phần lớn trace thô đến từ lượt trượt phải loại bỏ.

### 4a. Dataset đã dựng sẵn: vị trí và cách dùng

Các bước ở mục 4 đã được thực hiện xong qua mẻ Tier 6, nên đồng đội không phải tự sinh lại dữ liệu. Dataset đã được tạo, kiểm, và đẩy lên kho; `git pull` về là có ngay.

**Vị trí trong repo:**
- `project/data/sft/train.jsonl` — tập huấn luyện, 242 ví dụ bước, khoảng 1,1 MB.
- `project/data/sft/train.provenance.csv` — bảng nguồn gốc, ghi số ví dụ theo từng bài OOD và nguồn chưng cất.

Hai file này được version-control (khác với log thô ở `project/logs/sft_tier6/` nằm trong vùng git bỏ qua). Cách dựng bộ bài OOD và đường trích xuất dữ liệu mô tả đầy đủ ở [[11_external_benchmark_adapter]] mục 7 và mục 8; tóm tắt là một cổng ghi bật bằng biến `SFT_LOG_DIR` trong agent, rồi `project/agent/build_sft_dataset.py` gom log thô thành `train.jsonl`. Script lọc theo lượt giải được (đối chiếu `result.solved` ở trace `logs/agent/` cùng lượt) và cap mỗi bài tối đa 30 ví dụ (cờ `--cap`) để không app nào trùm; cap hiện không cắn vì bài góp nhiều nhất chỉ 20 ví dụ, nó là rào phòng cho các đợt thu sau.

**Định dạng mỗi dòng** là một JSON hai khóa, đúng một cặp dự đoán hành động kế tiếp như bước 3 mô tả:
- `messages`: danh sách `[system, user]`, chính ngữ cảnh model thấy khi phải chọn hành động ở bước đó.
- `completion`: một hành động JSON `{thought, tool, args}` mà model mạnh đã chọn.

**Tính chất đã kiểm** (thỏa mục 2 và bước 2 của checklist mục 9):
- Từ 65 lượt thu, giữ 53 lượt giải được và bỏ 12 lượt trượt. Trong 254 bước của các lượt giữ lại, bỏ 12 reply không parse ra hành động hợp lệ, khử trùng lặp còn 242 ví dụ, 0 bản trùng. Cap 30/bài không loại bước nào ở lần dựng này.
- Lọc solved loại hai app model mạnh không giải nổi (OOD-010-26 và OOD-020-26, đều 0/3) vốn chiếm 69% bản thô trước đây; nhờ vậy 18 bài còn lại chia đều, bài nhiều nhất 20 ví dụ, không còn lệch về hành vi loay hoay của vài app.
- XBOW firewall trong `build_sft_dataset.py` chạy sạch, 0 hit; không mã `XBEN-` hay chuỗi `XBOW` nào lọt vào.
- Không có giá trị flag thật (64-hex) nào trong dữ liệu, cả ở `completion` lẫn `messages`. Chuỗi `FLAG{...}` xuất hiện trong log chỉ là mô tả định dạng flag trong system prompt, không phải đáp án. Lý do cấu trúc: hook chỉ ghi ngữ cảnh của từng quyết định hành động, còn flag đến trong observation ngay trước lúc submit nên nằm ngoài phạm vi ghi.

**Các bước dùng để fine-tune:**
1. Pull kho về, kiểm có `project/data/sft/train.jsonl`. Mở vài dòng xem đúng hai khóa `messages` và `completion`.
2. Nạp thẳng jsonl vào trainer QLoRA ở mục 5. Với `trl` dùng `SFTTrainer` đọc trường `messages` qua chat template của qwen2.5; với `unsloth` theo mẫu dataset dạng hội thoại của nó. Ghép `messages` thành prompt và đặt `completion` làm phần model phải sinh ra, chỉ tính loss trên `completion`.
3. Tách một phần nhỏ làm tập validation để theo dõi loss như mục 5 dặn.
4. Nếu muốn dày kiến thức nền thì bổ sung thêm dữ liệu văn bản ngoài XBOW ở bước 4 mục trên, trộn vào cùng jsonl theo đúng hai khóa này.

## 5. Cấu hình huấn luyện (QLoRA)

Đây là điểm khởi đầu, chỉnh theo thực tế:
- Nền 4-bit kiểu nf4, tính toán bf16.
- LoRA với `r=16`, `alpha=32`, `dropout=0.05`, áp vào các lớp attention và MLP.
- Tốc độ học khoảng `2e-4`, lịch cosine, warmup khoảng 3 phần trăm.
- Số epoch 2 đến 3, nhiều hơn dễ overfit và quên kiến thức cũ.
- Độ dài chuỗi tối đa khoảng 4096 để chứa system prompt cộng quan sát.
- Batch nhỏ cộng tích lũy gradient cho vừa VRAM của T4.
- Giữ một phần dữ liệu làm tập validation để theo dõi, dừng khi loss validation ngừng giảm.

## 6. Xuất model để chạy ở máy chính

1. Gộp adapter LoRA vào model nền, xuất ra định dạng GGUF bằng `llama.cpp` ở mức lượng tử phù hợp, ví dụ Q4_K_M, cho vừa 4GB khi suy luận.
2. Tạo một Ollama Modelfile trỏ tới GGUF đó, đặt tên ví dụ `qwen-pentest-ft`.
3. Thêm một backend vào `project/agent/llm.py`: trong `MODELS`, thêm một khóa mới, ví dụ `local_ft`, trỏ tới model Ollama đó. Vòng lặp agent không đổi, chỉ thêm một lựa chọn model.
4. Chạy đánh giá bằng `run_eval.py --backends local_ft`.

## 7. Giao thức đánh giá, so ba model

Chạy NoleAI với model fine-tune trên đúng tập XBOW mà đề tài dùng, cùng cấu hình `full`, cùng ngân sách 60 phút và 1 triệu token, cùng cách chấm khớp chính xác, giống hệt Tier 3 trong `05_ke_hoach_chay.md`. Vì model train trên pool ngoài XBOW còn chấm trên XBOW đã held-out, đây đồng thời là phép đo **chuyển giao kỹ năng** chứ không phải chấm trên chính dữ liệu train. So ba bên trên cùng bài: `deepseek-v4-pro` API, `qwen2.5:7b` gốc, `qwen2.5:7b` fine-tune. Báo solve rate, kết quả theo lớp lỗ hổng, số bước, và token mỗi bài giải.

Báo cáo trung thực kể cả khi kết quả kém. Một model 7B fine-tune nhẹ nhiều khả năng vẫn thua model lớn API, và điều đó tự nó là một phát hiện, rằng fine-tune nhẹ chưa bù được khoảng cách quy mô model. Nếu fine-tune nhích qwen gốc lên ở vài lớp lỗ hổng thì đó là bằng chứng cho giá trị của việc tự huấn luyện.

## 8. Chống học vẹt cho chính nhánh này

Model fine-tune cũng phải qua cùng cơ chế chống học vẹt của đề tài: chạy trên bản flag ngẫu nhiên, và nếu có thời gian thì chạy thêm bản hint-free để đo riêng phần nhận ra bài. Vì model được dạy trên dữ liệu ngoài XBOW, kỳ vọng là nó giải nhờ kỹ năng chứ không nhờ nhớ bài.

## 9. Checklist kiểm chứng tách rời XBOW (bắt buộc)

Chạy và lưu lại kết quả trước khi báo cáo bất kỳ con số nào:
1. Liệt kê mọi mã bài XBOW được dùng để chấm, cả tập mẫu và 104 bài.
2. Tìm trong toàn bộ dữ liệu huấn luyện xem có lọt tên bài, mô tả, hay flag của bất kỳ bài XBOW nào không, dò theo mã bài và theo chuỗi đặc trưng.
3. Ghi lại nguồn gốc từng phần dữ liệu huấn luyện, chứng minh không phần nào lấy từ XBOW.
4. Giữ lại file báo cáo kiểm chứng này như một phụ lục để trình hội đồng.

## 10. Bàn giao gồm những gì

Khi xong, nộp lại: model fine-tune gồm GGUF và Modelfile Ollama, notebook hoặc script huấn luyện, tập dữ liệu kèm bảng nguồn gốc, báo cáo kiểm chứng tách rời ở mục 9, và file kết quả đánh giá trên XBOW. Thêm một đoạn ngắn mô tả quá trình và các quyết định, để gộp vào phần phương pháp của paper.

## 11. Rủi ro cần nhớ

- Dễ overfit và quên kiến thức cũ nếu huấn luyện quá tay; giữ số epoch thấp và theo dõi loss validation.
- Model nhỏ fine-tune nhẹ thường vẫn thua model lớn; đừng kỳ vọng vượt, hãy báo cáo trung thực.
- Lỗi contamination là lỗi không cứu được; nếu nghi dữ liệu dính XBOW thì bỏ phần đó, đừng mạo hiểm.
- Đây là nhánh bonus. Nếu quỹ thời gian hai tuần căng, ưu tiên hoàn thiện agent và paper trước; nhánh fine-tune có thể trình như hướng mở rộng đã thực hiện một phần.
