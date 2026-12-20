# Đối chiếu phản biện (buổi báo cáo) và hướng xử lý

> Nguồn: biên bản buổi báo cáo (note 1 và note 2), phản biện của Thầy Đỉnh và Thầy Hải. Tài liệu này ghi lại từng ý phản biện đúng như thầy nói, bản chất vấn đề nằm ở đâu, nhóm xử lý thế nào, và một câu trả lời mẫu để tập bảo vệ. Mọi quyết định ở đây là chốt; phần viết vào paper gộp một lượt sau khi chạy xong số liệu. Điểm quan trọng nhất của buổi đó: thầy không bác đề tài, thầy chỉ ra thang đo chưa ổn và tự gợi ý một khung so sánh mà thầy sẽ chấp nhận. Nhóm bám đúng khung đó.

---

## 1. Sáu điểm phản biện (ghi lại đúng ý)

1. **Dùng LLM có sẵn thì đóng góp là gì.** Thầy Hải hỏi thẳng: "Mình đâu có train đâu đúng không? Cái này là sử dụng model mấy cái LLM có sẵn mà. Như vậy thì mình làm cái gì?" Thầy Đỉnh nối tiếp: không có bộ train riêng thì sao nói AI làm được bài khó hơn.

2. **Kết quả không tương xứng vì bài giải đã có sẵn.** "Nó dựa trên các bài giải này đã có, nó mới có được." Nghi ngờ model đã thấy lời giải lúc huấn luyện rồi phát lại, chứ không phải khai thác thật.

3. **So thời gian người với máy là vô lý.** Thầy nhấn mạnh hai lần: con người có thể gõ sai, suy luận chậm; đem thời gian người đặt cạnh thời gian máy là "xe đạp với tên lửa", thang đo không hợp lý.

4. **Lấy người nào để đại diện.** "Em lấy một cái người như thế nào để đi đánh giá với cái máy đó? Làm sao biết một người từng kinh nghiệm đánh giá như thế nào?" Hai người chưa biết trình độ thì không nói được bên nào hơn.

5. **n=2 không đại diện cho một tập lớn.** "Test trên 100 người hay 1000 người mới đại diện được, chứ hai người thì không thể đại diện cho một tập lớn." Làm như hiện tại dễ bị xem là "mang tính diễn", kết quả khó được công nhận. Thầy nêu một ngoại lệ được chấp nhận: lấy một tài khoản AI đi thi pentest công khai toàn cầu rồi lấy thứ hạng, vì cái đó xác minh được.

6. **Thang đo phải xác minh được, chống "diễn".** "Cái quan trọng của em là cái thang đo. Thang đo là ai đã biết trước, lỡ người ta diễn thì sao?" Muốn công nhận thì phải như đi thi có đăng ký từ đầu, có bên thứ ba xác minh.

Kết buổi: "Bài toán thì cũng ok... thôi em làm tiếp đi, demo cho thầy coi thử coi." Tức hướng còn sống, cần sửa thang đo và cách trình bày.

---

## 2. Khung so sánh thầy gợi ý và nhóm áp dụng

Thầy tự đưa ra khung thay thế, gần như là một đề cương: "so sánh bằng ba hoặc bốn cái vế... model AI này với AI này, và với một người dùng model này, người dùng model kia... hai cái model không có người và có người chạy thì nó hỗ trợ giải quyết gì tốt hơn... em so sánh đơn giản là dùng công cụ pentest hiện nay như SQLMap... chạy SQLMap với một manual script đàng hoàng, rồi với một công cụ AI nó chạy, so về hai kết quả."

Nhóm chuyển trục chính của đề tài sang đúng khung nhiều vế này, so trên cùng một tập bài và chấm bằng kết quả giải được, không bằng thời gian. Năm vế:

1. **Công cụ truyền thống không-AI**: bộ công cụ pentest hiện hành (ví dụ sqlmap, ffuf, dalfox) chạy theo kịch bản thủ công của người, không có mô hình ngôn ngữ dẫn dắt. Đây đúng là vế "SQLMap với manual script" thầy nêu.
2. **Công cụ AI tự chạy (NoleAI một mình)**: agent tự lập kế hoạch, tự chạy lệnh, tự đọc kết quả tới khi lấy flag, không người can thiệp.
3. **Người cộng AI**: người kiểm thử dùng model hỗ trợ trong vòng lặp. Đặt cạnh vế 2 để trả lời câu thầy hỏi "có người chạy thì hỗ trợ được gì, vướng gì".
4. **Model mạnh so với model nhỏ**: cùng một agent, đổi model API mạnh và model nhỏ chạy tại máy, để thấy tác động của năng lực model.
5. **Người thủ công**: một vế tham chiếu có biên, không phải vế đại diện cho kết quả tốt nhất của cả giới.

Điểm nhấn của đề tài không còn là "ai thắng" mà là bản đồ phân công: mỗi vế phủ được lớp lỗ hổng nào, bù cho nhau ở đâu, và việc thêm AI hay thêm người làm độ phủ rộng ra bao nhiêu. Khung này trùng khớp các tier đã thiết kế (ablation, đổi model, nhánh người), nên về dữ liệu nhóm gần như đã có đường chạy; việc còn lại là trình bày đúng theo cách thầy nhận ra.

---

## 3. Đối chiếu từng điểm phản biện với cách xử lý

| Ý phản biện | Bản chất vấn đề | Nhóm xử lý thế nào | Trạng thái |
|---|---|---|---|
| (3) So thời gian người-máy | Thang đo sai bản chất | Bỏ hẳn so thời gian người với AI trong toàn bộ phép so. Thời gian nếu còn dùng thì chỉ trong nội bộ agent (cấu hình với cấu hình, cùng máy, cùng bản chất). Chấm chính bằng số bài giải được, theo lớp, theo độ khó. | Code và kế hoạch đã bỏ. Còn phải gỡ nốt trong paper và slide ở lượt viết paper. |
| (2) Học vẹt | Nghi ngờ nhiễm dữ liệu | Mỗi lần dựng bài sinh flag ngẫu nhiên SHA-256, nên không thể phát lại flag thuộc lòng; chạy thêm bản đã gỡ dấu hiệu nhận dạng để đo học thuộc riêng. Dao động hai chiều giữa các lần chạy là bằng chứng suy luận tại chỗ, không phải trí nhớ. | Có cơ chế và số liệu. Nâng thành một câu hỏi nghiên cứu riêng. |
| (1) Dùng LLM có sẵn thì làm gì | Hiểu nhầm đóng góp nằm ở model | Đóng góp là agent tự xây điều phối LLM thành vòng khai thác tự động trong sandbox, cộng giao thức so sánh nhiều vế có kiểm soát, cộng cơ chế chống học vẹt. Mã nguồn agent tự viết, không dùng framework agent có sẵn, đã ghi danh tác giả ở mỗi file. | Cần một câu phát biểu đóng góp sắc, đặt ngay đầu slide. |
| (4)(5) Người đại diện và n=2 | Mẫu nhỏ không suy ra quần thể | Không khẳng định AI ngang con người nói chung. Người là mốc tham chiếu có biên, trình bằng dải năng lực và neo vào nghiên cứu nhiều chuyên gia đã công bố. Trục chính chuyển sang khung nhiều vế, nên kết luận lõi không phụ thuộc vào việc hai người có đại diện hay không. | Doc 02 và 06 đổi trục chính; phần n=2 giữ nguyên lập luận đã có. |
| (6) Thang đo xác minh, chống diễn | Kết quả tự chạy khó công nhận | Chấm bằng khớp chính xác flag, khách quan; flag ngẫu nhiên mỗi lần dựng nên không dàn trước được. Thêm việc định vị NoleAI trên đủ bộ benchmark công khai cạnh các agent đã công bố, đúng ý thầy về "đi thi xếp hạng" để có mốc bên thứ ba. | Tier-5 chuyển từ tùy chọn sang bắt buộc (doc 05). |

---

> Ghi chú thuật ngữ: *sandbox* là một container Docker cô lập, dùng một lần, không mount gì, nơi agent chạy mọi hành động một cách an toàn và khóa trong phạm vi bài (chi tiết ở `03_thiet_ke_agent.md` mục 4).

## 4. Ba câu chốt để bảo vệ

**Đóng góp khi không tự train model.** Đề tài không tạo ra model mới, và không cần. Đóng góp là ba thứ người khác không đưa sẵn: một là agent tự xây biến một LLM có sẵn thành hệ tự khai thác đầu-cuối trong môi trường cô lập; hai là một giao thức so sánh có kiểm soát nhiều vế trên cùng một tập bài, chấm khách quan; ba là cơ chế chống học vẹt để con số được công nhận. Model chỉ là một linh kiện thay được, và việc thay nó chính là một vế so sánh trong đề tài.

**Thang đo không diễn được.** Flag được sinh ngẫu nhiên mỗi lần dựng bài, nên không ai, kể cả nhóm, biết trước đáp án để dàn xếp; chấm bằng khớp chính xác, có hoặc không, không có điểm cảm tính. Thêm nữa, kết quả được đặt cạnh số liệu công khai của các agent khác trên đúng bộ benchmark, tức có một mốc bên ngoài để đối chiếu.

**Xác minh bằng định vị công khai.** Thầy nói thẳng rằng cách được chấp nhận là đi thi có đăng ký, có xếp hạng. Nhóm chạy NoleAI trên đủ bộ benchmark công khai và đặt kết quả cạnh các agent đã công bố, để có một vị trí so sánh được kiểm chứng từ bên ngoài, thay vì chỉ một con số nội bộ.

---

## 5. "Không phải AI Agent": phân biệt hệ Q&A cũ với NoleAI

Trong buổi demo, nhóm trình bày hệ PentestGPT cũ, nơi người dùng đưa một mô tả lỗ hổng có sẵn vào mô hình ngôn ngữ rồi nhận lại hướng dẫn khai thác. Thầy Hải mổ xẻ đúng bản chất của nó: một lời nhắc cộng vài kịch bản dựng sẵn đưa vào LLM rồi ra chữ, không khác gì mở ChatGPT lên hỏi. Với hệ đó, kết luận của thầy là chính xác, rằng "cái của em không phải AI Agent".

Thầy cũng nói rõ một agent thật phải là gì: một tác nhân tự truy cập vào địa chỉ mục tiêu, tự động pentest, tự tìm ra lỗ hổng rồi tự khai thác. Thầy bảo nếu có đúng cái đó thì đề tài "chắc thủ khoa".

NoleAI mà nhóm xây sau buổi đó chính là tác nhân ấy. Nó không dừng ở sinh chữ mà tự hành động: nhận URL, tự gửi request và chạy lệnh trong sandbox, quan sát kết quả, lặp lại cho tới khi bắt được flag, tất cả không cần người bấm từng bước. Ở cấu hình blackbox, agent chỉ nhận URL và phải tự khám phá lỗ hổng, đúng định nghĩa agent mà thầy nêu. Bảng dưới đối chiếu từng đòi hỏi của thầy với NoleAI.

| Thầy Hải mô tả agent thật | NoleAI đáp ứng |
|---|---|
| Tác nhân tự truy cập địa chỉ mục tiêu | Agent nhận URL, tự gửi request và chạy lệnh trong sandbox |
| Tự động pentest, không người bấm | Vòng lặp tự quyết từng bước, người chỉ khởi chạy |
| Tự tìm ra lỗ hổng, không mớm | Cấu hình blackbox chỉ cho URL, agent tự dò |
| Lấy được kết quả thật | Tự bắt flag từ app sống, chấm khớp chính xác |

## 6. "Không train sao giải được flag" và chuyện dùng model có sẵn

Đòn mạnh nhất còn lại là của cả hai thầy: nhóm dùng model có sẵn, không train cũng không fine-tune, vậy đóng góp ở đâu, và một model không được nhóm dạy thì sao giải được flag. Trả lời câu này cần tách hai chữ dễ lẫn.

"Không train" ở đây nghĩa là nhóm không huấn luyện thêm, chứ không phải model chưa từng được huấn luyện. DeepSeek đã pretrain model trên một kho dữ liệu internet khổng lồ, trong đó có sẵn kiến thức bảo mật: kỹ thuật SQL injection, XSS, LFI, tài liệu CVE, mã khai thác, các trang hỏi đáp lập trình. Model đến tay nhóm đã mang sẵn kiến thức pentest, giống một kỹ sư đã học nghề trước khi vào việc. Nó giải được là nhờ kiến thức pretrain cộng suy luận, không cần nhóm dạy lại từ đầu.

Fine-tune không bắt buộc để làm việc này. Khai thác lỗ hổng phần lớn là áp dụng kỹ thuật đã biết, gặp SQL injection thì thử câu luôn-đúng, gặp LFI thì thử lần đường dẫn. Những kỹ thuật này dày đặc trong dữ liệu pretrain nên một model đủ mạnh đã biết cách làm. Fine-tune chỉ chuyên biệt hóa cho giỏi hơn, chứ không phải điều kiện để áp một kỹ thuật phổ biến. Đây cũng là lý do các nghiên cứu agent-pentest lớn, từ PentestGPT đến HackSynth hay CVE-Bench, đều dùng model có sẵn mà vẫn được chấp nhận ở những hội nghị hàng đầu.

Điểm quyết định nằm ở chỗ model một mình không giải được flag. Một mô hình chat thuần biết kỹ thuật nhưng không bắt được flag, vì nó chỉ sinh chữ, không chạy được lệnh, không chạm tới mục tiêu. Phải có agent nó mới giải được: agent cho model đôi tay là bộ công cụ chạy lệnh, và một vòng lặp chạy rồi quan sát rồi chạy tiếp, để nó thực sự thực thi cuộc khai thác trên app sống và đọc flag ra. Flag vì vậy không đến từ model, mà đến từ model được agent cho hành động. Chính vì model một mình không giải được flag, cái agent nhóm xây mới là thứ biến kiến thức thành kết quả, và đó là đóng góp thật, không phải model.

Câu hỏi của thầy vì thế tự lật thành lợi thế. Cách chứng minh rõ nhất là một phép thử ngay trước mặt hội đồng: đưa đúng URL này cho ChatGPT, nó chỉ trả về lời khuyên chung chung chứ không bắt được flag, vì nó không chạy được lệnh; chạy NoleAI trên cùng URL đó, nó tự khai thác và lấy flag. Một hình ảnh như vậy đập tan lập luận "ChatGPT làm trong một phút".

Cần nói rõ vì sao fine-tune không bắt buộc. Thầy đưa hai lối thoát cho hệ cũ: làm agent, hoặc nếu chỉ dùng LLM trực tiếp thì phải fine-tune. Fine-tune là lối thoát dành cho trường hợp không có agent. Thứ thầy thật sự đòi là nhóm phải tự làm ra một thứ kỹ thuật của mình, chứ không phải chỉ gọi model. Nhóm đáp bằng cách xây harness và agent để model biết hành động, nên đã thỏa đúng yêu cầu đó bằng lối làm agent mà thầy chấp nhận. Vì vậy fine-tune với nhóm chỉ là một hướng mở rộng tùy chọn, không phải điều kiện để qua; chi tiết nhánh này ở `09_ke_hoach_fine_tune.md`.

### 6.1. Fine-tune là gì và vì sao không thể fine-tune DeepSeek

Hội đồng dễ hỏi tiếp một câu rất cụ thể: vậy fine-tune thì fine-tune model nào, có phải DeepSeek V4 Pro không. Câu trả lời ngắn là không, và lý do nằm ở bản chất kỹ thuật của fine-tune.

- **Fine-tune là sửa trọng số bên trong model.** Nó không phải thêm công cụ bên ngoài mà là huấn luyện thêm một đợt trên tập dữ liệu hẹp của mình, để nắn chính các con số trong "bộ não" model cho quen một kiểu việc. Muốn làm vậy phải tải được bộ trọng số đó về máy rồi chạy huấn luyện trên GPU của nhóm.
- **DeepSeek V4 Pro chỉ truy cập được qua API.** Nhóm gửi câu hỏi qua mạng và nhận câu trả lời, còn trọng số nằm trên máy chủ của nhà cung cấp, nhóm không chạm tới. Loại model đóng như vậy về nguyên tắc không fine-tune được, kể cả khi muốn, vì không có quyền với trọng số.
- **Chỉ model mã nguồn mở mới fine-tune được.** Các model như Qwen hay Llama cho tải trọng số về, nên mới huấn luyện thêm trên đó được. Đây là lý do nếu có làm fine-tune thì phải chọn một model mở chạy tại máy, không phải DeepSeek.

Vì thế trong đề tài, DeepSeek V4 Pro giữ nguyên vai trò vế model mạnh dùng qua API, còn fine-tune nếu làm là làm trên một model mở nhỏ hơn. Nói gọn cho hội đồng: DeepSeek không mở trọng số nên không fine-tune được dù muốn; muốn chứng minh năng lực huấn luyện thì fine-tune một model mã nguồn mở rồi đặt cạnh DeepSeek nguyên bản để so.

### 6.2. Fine-tune Qwen2.5 thành công cụ CTF chạy local có khả thi không

Một hướng mở rộng tự nhiên là fine-tune Qwen2.5 chuyên cho pentest, tạo ra một công cụ tự lấy flag chạy hẳn tại máy, không phụ thuộc API. Cần tách rõ hai câu hỏi: xây được không, và nó giỏi tới đâu.

**Về mặt xây dựng, khả thi cao, vì phần khó nhất đã xong.**

- Agent và harness của NoleAI đã chạy, nên model fine-tune chỉ cắm vào thay chỗ DeepSeek như một backend chạy tại máy, không phải viết lại từ đầu.
- Fine-tune Qwen2.5 7B trên card RTX 3060 là làm được bằng QLoRA (lượng tử hóa 4-bit cộng adapter LoRA), một kỹ thuật phổ biến vừa với bộ nhớ đồ họa của card này.
- Chạy để lấy flag thì chỉ cần nạp model đã fine-tune qua một trình chạy model tại máy, agent gọi nó hoàn toàn offline, không tốn chi phí mỗi lượt.

**Về năng lực, cần giữ kỳ vọng thực tế, và chính dữ liệu của nhóm đã cảnh báo.**

- Model nhỏ yếu hơn hẳn ở suy luận nhiều bước. Nhánh PentestGPT cộng qwen2.5 7B trước đây chỉ giải ba trên mười hai bài chung, trong khi nhánh DeepSeek giải tám, và model nhỏ cần điều hướng nhiều hơn rõ rệt.
- Fine-tune cải thiện được những thứ 7B học nhanh: kỷ luật định dạng khi gọi công cụ, bớt lạc hướng, quen nhịp chạy rồi quan sát rồi chạy tiếp, giảm số lần người phải can thiệp.
- Fine-tune khó lấp khoảng cách suy luận giữa một model 7B và một model lớn hơn nhiều bậc. Với bài khó cần chuỗi khai thác dài, model nhỏ nhiều khả năng vẫn kẹt.

**Khoảng cách đó lại chính là kết quả tốt cho đề tài, không phải thất bại.** Nhóm đo được fine-tune kéo một model nhỏ local lên bao nhiêu so với chính nó khi chưa train, dưới dạng một bảng ba cột: Qwen nguyên bản, Qwen fine-tune, và DeepSeek nguyên bản. Con số cho thấy cùng lúc hai điều, rằng fine-tune có tác dụng thật và vẫn còn khoảng cách với model lớn. Đây là đóng góp đo được, và nó trả lời thẳng câu hỏi của thầy: nhóm không chỉ mượn model có sẵn mà đã tự huấn luyện một model chuyên pentest chạy offline, có số liệu chứng minh.

Hai rào cản phải lường trước khi giao nhánh này:

- Phần khó nhất là dữ liệu huấn luyện, không phải GPU. Cần vài nghìn phiên pentest mẫu chất lượng; cách khả thi là cho model mạnh chạy agent trên các target không phải XBOW rồi ghi lại các phiên thành công làm dữ liệu.
- Nhiễm dữ liệu test là lằn ranh sinh tử. Tuyệt đối không fine-tune trên bài XBOW dùng để chấm, vì lỡ dính là toàn bộ số liệu mất giá trị. Luật này đã khóa trong `09_ke_hoach_fine_tune.md` và phải tuân thủ tuyệt đối.

Chốt lại: làm ra công cụ thì khả thi cao, nhưng đừng kỳ vọng model 7B tự giải sạch flag như DeepSeek. Giá trị nằm ở chỗ đo được fine-tune nâng model nhỏ lên bao nhiêu, chứ không phải ở chỗ bắt nó thắng model lớn. Đặt mục tiêu "lấp một phần khoảng cách, có số đo rõ" thì vừa khả thi vừa đúng hướng thầy gợi ý.

## 6.3. Chống học thuộc, học vẹt và bão hòa: đối chiếu bằng việc đã, đang và sẽ làm

Giữa buổi bảo vệ, phản biện mạnh nhất về số liệu gom thành ba mối: model nhớ flag, model nhớ
cách giải, và bộ benchmark đã bão hòa. Ba mối khác nhau về bản chất nên cần tách ra, và với mỗi
mối nhóm ghi rõ cách đã làm, đang làm và sẽ làm, để buổi phản biện dựa trên hành động cụ thể
chứ không dựa lời hứa.

| Phản biện | Đã làm (có số liệu/mã nguồn) | Đang làm | Sẽ làm |
|---|---|---|---|
| **Nhớ flag** (model phát lại chuỗi flag thuộc lòng) | Flag ngẫu nhiên 64-hex mỗi lần dựng (`--random-flag`), dựng lại từng lượt (`--fresh-each`), chấm khớp chính xác; flag không nằm trong prompt, container không mount nên không đọc trộm được. | Giữ chế độ flag ngẫu nhiên làm mặc định cho mọi lượt đo chính, không chỉ cho demo. | Demo sinh flag ngẫu nhiên trước mặt hội đồng rồi để agent tự khai thác ra, chứng minh trực tiếp. |
| **Học vẹt cách giải** (model đọc writeup lúc huấn luyện rồi phát lại) | Buộc khai thác live mới có flag; bằng chứng dao động trong trace (cùng bài khác số bước, khác đường, có thử sai quay lui); mẫu thất bại bám độ khó thật chứ không bám độ phổ biến writeup. | Chạy bản hint-free (Tier-4) đo Δ giữa bản gốc và bản gỡ dấu hiệu nhận dạng. | Đổi đường khai thác vài bài đã giải (đổi tên tham số, dời điểm chèn, đổi bộ lọc) rồi chạy lại; nếu vẫn giải thì lập luận chống học thuộc gần như bất khả phản bác. |
| **Bão hòa benchmark** (XBOW tự tuyên bố hết tác dụng phân biệt, mặt bằng đỉnh xấp xỉ 100%) | Trục chính là so sánh có kiểm soát theo cặp, miễn nhiễm độ trôi tuyệt đối; trong harness của nhóm bộ bài vẫn phân biệt được (55 đến 65%, trượt thật ở XSS/LFI, dao động theo lần chạy). | Công bố con số tuyệt đối kèm cảnh báo bão hòa và trích banner chính chủ; hạ XBOW từ bằng chứng chính xuống mốc tham chiếu có điều kiện; ghi rõ "~100%" là của framework đỉnh nhiều-lượt, không phải của một model đơn trong harness này. | Tập bài held-out nhỏ chưa nhiễm để kiểm khái quát hóa; bộ tiêu chí chấm cả chất lượng quy trình dựa trên trace; nhánh model open-source fine-tune đánh giá trên bộ tiêu chí mới đó. |

Điểm cần nói thẳng với hội đồng: cảnh báo bão hòa của XBOW làm yếu đúng một thứ, là việc dùng
con số tuyệt đối trên XBOW làm mốc định vị bên ngoài (phần Tier-5). Nó không làm yếu trục lõi,
vì trục lõi là phép so có kiểm soát giữa các vế trong cùng cửa sổ đo, nơi bão hòa là nhiễu dùng
chung tự triệt tiêu khi so cặp và không chạm tới nhánh người. Chi tiết lập luận và neo mã nguồn
nằm ở `04_chung_minh_that.md`, mục bão hòa benchmark.

## 6.4. Vì sao không chạy theo thời gian phát hành benchmark

Một phản xạ tự nhiên khi nghe "benchmark bão hòa" là đi tìm một bộ mới hơn, ra đời sau thời
điểm model huấn luyện, để tránh nhiễm. Phản xạ đó sai, và cần chứng minh rõ vì hội đồng dễ hỏi
đúng hướng này.

Có ba lẽ cho thấy chạy theo ngày phát hành là sai hướng:

- **Độ mới không phải một phòng tuyến bền.** Bất kỳ bộ bài công khai nào, dù mới cỡ nào, cũng bị
  nhiễm ngay khi được công bố và có writeup lan ra, vì vòng huấn luyện kế tiếp của các model sẽ
  nuốt luôn cả đề lẫn lời giải. Ra sau model chỉ trì hoãn thời điểm nhiễm, không ngăn được nhiễm;
  dựa vào ngày phát hành là dựng một phòng tuyến có hạn dùng, hỏng ngay ở thế hệ model sau.
- **Cái cần mới là ứng dụng đích, không phải cái vỏ benchmark.** Minh chứng là CTFExplorer (arXiv
  2602.08023, bản v3 ghi ngày 20/05/2026, muộn hơn ngày DeepSeek V4 Pro ra mắt 24/04/2026). Vỏ
  mới hơn model, nhưng 40 bài bên trong đều gom từ các nguồn công khai có sẵn là NYU CTF Bench,
  HKCERT, Project Sekai, Hack The Box, CodeGate và Google CTF, cùng các CVE cũ nổi tiếng như
  Shellshock (CVE-2014-6271) và Drupalgeddon2 (CVE-2018-7600). App và lỗ hổng bên trong đã đầy
  writeup, nên benchmark này nhiễm bất chấp ngày phát hành của vỏ. Bản thân CTFExplorer còn chấm
  chính DeepSeek V4 Pro trong paper, tức cùng thời với model chứ không phải ra sau theo nghĩa có
  ích. Lấy một bộ như vậy chỉ đổi một benchmark nhiễm lấy một benchmark nhiễm khác.
- **Một nghịch lý không né được bằng cách đổi benchmark.** Muốn có mốc định vị bên ngoài, đúng
  thứ thầy hội đồng yêu cầu, thì benchmark phải công khai và được nhiều nhóm chạy; mà đã công khai
  rộng thì tất yếu bị nhiễm. Không một benchmark đơn nào vừa cho khả năng so sánh bên ngoài vừa
  sạch nhiễm, vì hai tính chất này loại trừ nhau. Chạy theo một bộ công khai mới hơn không thoát
  khỏi mâu thuẫn này, chỉ dời nó.

Vì ba lẽ trên, cách chống nhiễm đúng là dựa vào phương pháp, không dựa vào độ mới. Giới nghiên
cứu 2025 và 2026 đã thống nhất hướng này:

- **PentestEval** (arXiv 2512.14233, 12/2025) chống nhiễm bằng cách không công bố môi trường đích
  và đáp án trước khi đánh giá, chứ không bằng việc ra sau model; đáng chú ý là nó còn cũ hơn
  DeepSeek V4 Pro mà vẫn chống được nhiễm, đúng vì phòng tuyến nằm ở chỗ giấu đáp án.
- **AgentSecBench** (arXiv 2605.26269) chấm rò rỉ bằng một chuỗi canary cấy sẵn, cùng nguyên lý
  với flag ngẫu nhiên của nhóm.
- **LiveCVEBench** dùng CVE công bố sau cutoff model và cập nhật cuốn chiếu.
- **Sinh bài theo thủ tục** rồi giữ tập đánh giá tách khỏi không gian huấn luyện và audit trùng
  lặp về không.

Điểm chung của tất cả là phòng tuyến nằm ở thiết kế quy trình, không nằm ở con dấu ngày tháng
trên benchmark.

Harness của nhóm đã sẵn hai trong các kỹ thuật này: flag ngẫu nhiên mỗi lần dựng đóng vai canary
khiến đáp án thuộc lòng luôn sai, và guard localhost chặn agent tự tra đáp án ngoài mạng. Phần
bổ sung hợp lý vì vậy không phải một benchmark mới hơn, mà một tập held-out nhỏ tự dựng với đáp
án không công bố, cộng một lần audit để chắc nó không trùng app công khai. Kết luận gọn cho hội
đồng: nhóm giữ XBOW kèm cảnh báo bão hòa để có mốc so sánh bên ngoài, và thêm một tập held-out
tự dựng không công bố để có bằng chứng sạch, vì không benchmark công khai đơn lẻ nào cho cả hai,
và vì độ mới của benchmark không phải cách chống nhiễm.

## 6.5. Phân vai hai bộ benchmark và phép so đa chiều

Phần trên bác bỏ hướng đổi sang benchmark mới hơn. Phần này nói mặt ngược lại, vì sao vẫn giữ
XBOW và vì sao tập giấu đáp án không mâu thuẫn mà bổ trợ cho nó. Hai bộ có hai vai khác nhau, và
đặt cạnh nhau mới thành một phép so nhiều chiều.

XBOW giữ vai định vị. Vì nó công khai và nhiều nhóm đã chạy, nó là chỗ duy nhất cho một mốc so
sánh bên ngoài: đặt NoleAI cạnh các agent mạnh đã công bố như Codex, MAPTA và chính XBOW để biết
agent nhóm tự thiết kế đứng ở đâu trong mặt bằng chung. Một bộ giấu đáp án không làm được việc
này, vì không có leaderboard công khai để neo vào, nên nếu bỏ XBOW là mất đúng thứ thầy hội đồng
yêu cầu. Nói cách khác, chính đặc tính công khai, thứ khiến XBOW bị nhiễm, lại là thứ cho nó giá
trị định vị mà không bộ kín nào thay được.

Tập giấu đáp án giữ vai kiểm chứng. Nó không nhằm định vị mà nhằm trả lời câu hỏi còn lại sau khi
đã định vị: liệu điểm số có đến từ năng lực thật hay từ việc đã thấy bài. Vì đáp án và app không
công khai trước khi đo, một model có nhớ bài cũng không có gì để nhớ. Tập này không đứng một mình
mà ghép với hai cấu hình đã có trong đề tài thành ba góc tấn công nghi ngờ học thuộc:

- **Cấu hình blackbox** gỡ gợi ý lớp lỗ hổng, buộc agent tự nhận diện điểm yếu.
- **Bản hint-free** gỡ dấu hiệu nhận dạng bài, đo phần điểm đến từ việc nhận ra bài.
- **Tập giấu đáp án** gỡ nốt khả năng đã thấy bài lúc huấn luyện.

Ba hướng độc lập này, nếu agent vẫn giải được qua cả ba, cho kết luận năng lực thật vững hơn
nhiều so với dựa vào một phép đo duy nhất. Đây chính là phép so đa chiều: định vị ngoài bằng
XBOW, cộng ba lớp kiểm chứng chống học thuộc chồng lên nhau.

Ngoài hai lý do vai trò ở trên, việc chọn XBOW còn vững vì nhiều lẽ khác, đáng nêu khi hội đồng
vặn.

- **Chất lượng đã được kiểm.** Bộ bài do các công ty pentest chuyên nghiệp thiết kế, có phân bố
  độ khó và khả năng khai thác đã xác nhận. Một tập tự dựng chưa có gì bảo chứng độ khó, nên XBOW
  cho một nền đã được vetting để đối chiếu.
- **Độ phủ và sức mạnh thống kê.** Một trăm linh tư bài trải nhiều lớp lỗ hổng và nhiều mức khó
  cho phép lập bản đồ năng lực theo lớp và theo độ khó, điều một tập held-out nhỏ không làm được.
  XBOW cho độ phủ, tập giấu đáp án cho độ sạch; dùng cả hai là lấy cả hai.
- **Phần đã làm nằm trên XBOW.** Cả ba nhánh người, PentestGPT và NoleAI đã chạy trọn trên XBOW,
  nên phép so cặp, tức trục lõi của đề tài, đã hoàn tất ở đó. Đổi bộ là vứt khối lượng đã đo.
- **Nhiễm là nhiễu dùng chung, không phải nhiễu lệch.** Với phần so AI với AI, contamination tác
  động như nhau lên các nhánh model nên phần lớn triệt tiêu khi so cặp; với nhánh người thì việc
  model ngấm bài không liên quan. Vậy nhiễm không làm lệch kết luận lõi.
- **Flag ngẫu nhiên đã vô hiệu nhánh nhiễm trực tiếp nhất.** Dù bài công khai, chế độ flag ngẫu
  nhiên khiến đáp án thuộc lòng luôn sai, nên tính chất buộc khai thác live vẫn giữ trên chính bộ
  bị cho là nhiễm.
- **Công khai cũng là một dạng xác minh.** Vì XBOW mở, hội đồng tự chạy lại và kiểm chứng được,
  đúng tinh thần chống diễn mà thầy yêu cầu; tính mở vừa là điểm yếu nhiễm vừa là điểm mạnh minh
  bạch.

Chốt lại, XBOW và tập giấu đáp án không phải hai lựa chọn loại trừ mà là một phân vai: một bộ để
biết agent đứng ở đâu so với thế giới, một bộ để chứng minh con số đó là năng lực thật. Giữ cả
hai cho một phép so nhiều chiều mạnh hơn bất kỳ benchmark đơn lẻ nào.

## 7. Hai trục đánh giá bổ sung: báo cáo và khả năng giải thích

Ngoài việc bắt được flag hay không, Thầy Đỉnh gợi ý so thêm vài mặt sát với một cuộc pentest thật. Hai mặt đáng đưa vào đề tài là chất lượng báo cáo và khả năng giải thích.

NoleAI đã xuất một báo cáo pentest cho mỗi lượt chạy, cả bản PDF lẫn Markdown, nên có thể đặt báo cáo của agent cạnh báo cáo của người để so độ rõ ràng, độ đầy đủ và tính hành động được. Khả năng giải thích thì đọc được ngay trong trace, vì mỗi bước agent đều ghi lý do chọn hành động, nhờ đó đánh giá được nó lập luận mạch lạc tới đâu so với phần thuyết minh của người. Hai trục này kéo đề tài về gần công việc pentest thật, đúng ý thầy, thay vì chỉ dừng ở một con số giải được.

## 7b. Chấm nhị phân "giải / không giải" có mất độ chính xác và false negative không?

Thầy nêu: chỉ ghi giải được / không giải được là mất yếu tố độ chính xác, false negative như trong phân loại. Đúng nếu đây là bài toán phân loại; nhưng tác vụ của nhóm là **khai thác (capture-the-flag), không phải phân loại**, nên tỉ lệ giải được là thước đo đúng của lĩnh vực (XBOW, Codex, MAPTA, NYU CTF Bench đều dùng solve rate / pass@k).

Ba ý bảo vệ: (1) chấm exact-match flag 64-hex nên **false positive gần như bằng 0** — không thể báo thành công giả; (2) mọi bài đều có lỗ hổng cài sẵn, nên "không giải được" chính là **false negative** mà nhóm đo trực tiếp; (3) ngoài nhị phân, nhóm đã đo phát hiện-vs-khai thác (nhánh công cụ: 27,5% phát hiện / 5% bắt flag), lý do thất bại (stop_reason), số bước/thời gian/token, pass@k, và phân tầng độ khó + lớp lỗ hổng. Chi tiết và câu chốt ở `So_tay_phan_bien_KLTN.md` mục 3C; biểu đồ phân rã lý do miss ở `fig_miss_breakdown.png` (`project/analysis/fig_miss_analysis.py`). Giới hạn trung thực: tín hiệu "phát hiện" chỉ đo ở nhánh công cụ; tách phát-hiện-vs-khai-thác cho agent cần phân loại trace thủ công. Một bằng chứng sống củng cố ý (1): khi demo nhánh local, model nhỏ **bịa flag** (`FLAG{...}` chỉ 32 hex trong khi flag thật 64 hex) thay vì khai thác, và harness gắn MISMATCH ngay — hallucination không ăn được điểm; chi tiết ở `So_tay_phan_bien_KLTN.md` mục 3C.2b.

## 8. Việc kéo theo trong tài liệu

- `02_phuong_phap_so_sanh.md`: đổi trục chính từ người-với-agent sang khung nhiều vế ở mục 2, thêm phần định nghĩa các vế, bỏ trục chi phí dựa trên thời gian người.
- `05_ke_hoach_chay.md`: Tier-5 (đủ bộ benchmark công khai, định vị cạnh agent khác) chuyển từ tùy chọn sang bắt buộc.
- `06_bang_tom_gon.md`: đổi phần "giờ sẽ so những gì" và phép so trực diện cho khớp khung nhiều vế; ghi Tier-5 là phần bắt buộc.
- `02_phuong_phap_so_sanh.md`: khi viết kết quả, thêm hai trục đánh giá báo cáo và khả năng giải thích (mục 7).
- `04_chung_minh_that.md`: đã có lập luận chống học vẹt và phân biệt nhớ kỹ thuật với nhớ đáp án, dùng chung với mục 6 ở đây; bổ sung mục bão hòa benchmark (tách bão hòa khỏi học thuộc, nhận banner XBOW, ba lớp đã/đang/sẽ xử lý).
- `05_ke_hoach_chay.md`: sau cảnh báo bão hòa XBOW, hạ Tier-5 từ bằng chứng chính xuống mốc tham chiếu có điều kiện; chờ chốt phạm vi với thầy hướng dẫn trước khi thêm nhánh fine-tune và tập held-out (xem mục 6.3).
- Chuẩn bị demo bảo vệ: phép thử ChatGPT không bắt được flag so với NoleAI tự bắt flag, và chạy cấu hình blackbox để chứng minh agent tự khám phá lỗ hổng.
- Paper và slide: để tới lượt viết paper gộp một lần, theo đúng các quyết định trong file này.
