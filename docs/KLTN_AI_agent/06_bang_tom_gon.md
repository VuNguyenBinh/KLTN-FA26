# Bảng tóm gọn phương pháp so sánh và luận điểm bảo vệ

Đồ án không còn hỏi "người hay AI thắng" theo kiểu một bảng điểm, vì đó là so hai thứ khác bản chất giống như so người đi xe đạp với người đi xe đạp gắn tên lửa. Sau buổi báo cáo, nhóm đổi trục chính sang đúng khung hội đồng gợi ý: đặt **nhiều vế** cạnh nhau trên **cùng một tập bài**, chấm bằng **kết quả giải được**, không bằng thời gian. Năm vế là: công cụ truyền thống không-AI (ví dụ sqlmap với script thủ công), NoleAI tự chạy, người cộng AI, model mạnh so model nhỏ, và người thủ công làm một vế tham chiếu có biên. Từ các vế đó, nhóm vẽ một bản đồ cho thấy mỗi cách làm được gì, không làm được gì, ổn định đến đâu, tốn gì, và nhờ thành phần nào. Bảng dưới đây gom lại những hướng cần so, trong đó hướng trực diện ở dòng đầu là kết quả trung tâm, còn các hướng sau là chiều sâu đỡ bên dưới. (Đối chiếu đầy đủ với từng ý phản biện: `08_doi_chieu_phan_bien.md`.)

## Giờ sẽ so những gì

Nói ngắn gọn, đồ án sẽ đặt cạnh nhau tám cặp sau:

1. **Công cụ truyền thống không-AI** (sqlmap, ffuf, dalfox theo script thủ công) so với **công cụ AI tự chạy (NoleAI)** trên cùng tập bài, để xem hai cách chạy ra kết quả khác nhau thế nào — đây là cặp thầy nêu trực tiếp (SQLMap với manual script so với công cụ AI).
2. **Agent chạy một mình** so với **người cộng AI** trên cùng bài, để xem thêm người thì hỗ trợ được gì, vướng gì.
3. **Con người** so với **agent** trên từng bài chung, để xem ai giải được bài nào, bên nào bù cho bên nào.
4. **Agent đầy đủ** so với **agent bị tắt từng thành phần**, để biết thành phần nào tạo ra kết quả.
5. **Agent dùng model mạnh** so với **agent dùng model nhỏ**, cùng một cách chạy.
6. **Agent được cho biết loại lỗ hổng** so với **agent chỉ được cho địa chỉ web**, để đo mức tự khám phá.
7. **Agent chạy một lần** so với **agent chạy nhiều lần** cùng một bài, để biết giải chắc hay ăn may.
8. **Bài gốc** so với **bài đã xóa dấu hiệu nhận dạng**, để kiểm tra có học thuộc hay không.

Ngoài ra, nhóm chạy NoleAI trên **đủ bộ benchmark công khai (104 bài)** và đặt cạnh các agent đã công bố, để có một mốc xác minh từ bên ngoài — đáp ứng yêu cầu của hội đồng rằng thang đo phải kiểm chứng được, chống "diễn". Phần này nay là **bắt buộc** (xem `05_ke_hoach_chay.md` Tier 5).

Thước đo dùng để so: có bắt được flag hay không, số bài giải được, loại lỗ hổng nào giải được, số token và số bước phải tốn, và vì sao bị trượt. **Không dùng thời gian thực hiện để so người với AI.**

## Bảng những gì cần so

> ⭐ **PHÉP SO TRỰC DIỆN (TRỌNG TÂM)** — nhiều vế trên cùng 40 bài, cùng ngân sách, cùng cách chấm: công cụ truyền thống không-AI **vs** NoleAI tự chạy **vs** người cộng AI, với người thủ công làm vế tham chiếu.
> **Kết quả chính:** gộp các vế phủ được nhiều bài hơn mỗi vế làm riêng, vì mỗi cách bắt được một số bài cách khác trượt — đó là bản đồ phân công lao động, không phải bảng xếp hạng.

Bên dưới là các hướng đào sâu, nhóm theo màu mục đích.

**⚪ Các vế chính theo khung hội đồng (so trên kết quả giải được)**

| Hướng so | So cái gì với cái gì | Cho biết điều gì |
|---|---|---|
| Công cụ vs công cụ AI | Công cụ truyền thống không-AI (sqlmap, ffuf, dalfox theo script thủ công) với NoleAI tự chạy | Cách chạy có AI dẫn dắt khác cách chạy công cụ thuần ở kết quả nào — cặp thầy nêu trực tiếp |
| AI một mình vs người cộng AI | NoleAI tự chạy với người kiểm thử dùng model hỗ trợ | Thêm người thì hỗ trợ được gì, vướng gì — "điểm nhấn" thầy muốn thấy |

**🟢 Đối chiếu agent với con người (bản đồ phân công lao động)**

| Hướng so | So cái gì với cái gì | Cho biết điều gì |
|---|---|---|
| Người và agent theo cặp | Trên từng bài chung: ai giải, ai trượt | Ranh giới phân chia phần việc giữa người và AI |
| Theo lớp lỗ hổng | Tỉ lệ giải của mỗi bên trên từng loại lỗ hổng | Mỗi bên mạnh ở loại nào, bù nhau ở đâu |
| Theo độ khó | Tỉ lệ giải khi bài dễ, vừa, khó | Bên nào tụt nhanh khi bài khó dần |

**🔵 So nội bộ agent (thành phần, model, mức gợi ý)**

| Hướng so | So cái gì với cái gì | Cho biết điều gì |
|---|---|---|
| Ablation (thành phần) | Agent đầy đủ với agent bị tắt từng phần | Thành phần nào thật sự tạo ra kết quả |
| Model lớn với model nhỏ | Cùng agent, đổi model mạnh qua mạng và model nhỏ tại máy | Tác động của model tới năng lực và chi phí |
| Có gợi ý và không gợi ý | Được cho biết loại lỗ hổng với chỉ cho địa chỉ web | Agent tự khám phá được tới đâu |

**Kết quả ablation đã đo (27 bài full đã giải, chấm theo lượt chạy, đều 54 lượt mỗi cấu hình).** Agent đầy đủ bắt flag ở 47/54 lượt = 87,0%. Bỏ bộ lập kế hoạch còn 55,6%, bỏ hai công cụ bash và python còn 61,1%, bỏ gợi ý lớp lỗ hổng còn 64,8%. Cả ba thành phần đều đóng góp đo được; xếp theo mức đóng góp là bộ lập kế hoạch (tụt 31,4 điểm), rồi bộ công cụ chạy lệnh (25,9 điểm), rồi gợi ý lớp lỗ hổng (22,2 điểm). Gợi ý ít tác động nhất vì model mạnh thường tự tìm ra lỗ hổng ở chế độ chỉ-cho-địa-chỉ. (Chi tiết và các ca cá biệt: `05_ke_hoach_chay.md §9`.)

**🟡 Độ tin cậy và chi phí**

| Hướng so | So cái gì với cái gì | Cho biết điều gì |
|---|---|---|
| Độ tin cậy | Chạy nhiều lần cùng một bài | Giải ổn định hay chỉ ăn may một lần |
| Chi phí | Số token và số bước để giải một bài | Giá phải trả cho mỗi bài giải được |

**🟣 Kiểm tra thất bại và học thuộc**

| Hướng so | So cái gì với cái gì | Cho biết điều gì |
|---|---|---|
| Nguyên nhân thất bại | Phân loại vì sao mỗi bên trượt | Trượt vì không hiểu bài hay vì không viết nổi mã khai thác |
| Học thuộc | Bản bài gốc với bản đã xóa dấu hiệu nhận dạng | Điểm cao có phải do nhớ bài hay do khai thác thật |

## Khác gì so với cách so sánh cũ bị chê

Hội đồng đã chê cách so cũ là không cân xứng, như so xe đạp với xe máy, nhất là về thời gian. Bảng trên đã bỏ đúng hai thứ bị chê đó. Thứ nhất, **bỏ hẳn so thời gian thực hiện** giữa người và AI (bản cũ có cột thời gian trung bình và biểu đồ thời gian mỗi bài); thời gian từ nay chỉ so giữa các cấu hình agent với nhau, không so người với AI. Thứ hai, **bỏ so tỉ lệ thô trên hai tập bài khác cỡ** (bản cũ để 55% trên 40 bài cạnh 54% trên 24 bài). Các hướng còn trùng với bản cũ như so theo cặp, theo lớp, theo độ khó vốn là phần hợp lệ chứ không phải phần bị bác, và nay còn chặt hơn vì agent chạy đủ cả 40 bài nên so trên cùng một tập y hệt, agent lại tự động hoàn toàn, và khung đọc đổi từ ai điểm cao hơn sang độ phủ hợp lực và phân công lao động. Phần thật sự mới là so trực diện ở dòng đầu cùng các hướng ablation, đổi model và độ tin cậy mà cách cũ không có.

## Giải thích thuật ngữ

- **AI tích hợp**: dùng AI kết hợp vào quy trình kiểm thử, không phải thay thế con người. Đây là chữ trong tên đề tài.
- **Agent**: công cụ AI nhóm tự xây, tự chạy cả vòng khai thác tới khi lấy được flag, không cần người gõ lệnh hộ.
- **Flag**: chuỗi bí mật giấu trong mỗi bài; lấy được flag nghĩa là đã khai thác thành công. Chấm bằng cách so khớp chính xác, không có điểm một phần.
- **Hợp lực (union)**: gộp số bài mà người giải được với số bài mà agent giải được; vì mỗi bên bắt được một số bài bên kia trượt nên gộp lại phủ nhiều hơn.
- **Lớp lỗ hổng**: loại điểm yếu của ứng dụng, ví dụ chèn mã, tải file độc, giả mạo template. Mỗi bài đúng một loại.
- **Ablation**: tắt từng thành phần của agent rồi chạy lại; mức điểm tụt đi cho biết thành phần đó đóng góp bao nhiêu.
- **Thành phần của agent**: gồm bộ công cụ chạy lệnh, bộ lập kế hoạch và ghi nhớ, và việc có được cho biết loại lỗ hổng hay không.
- **Có gợi ý và không gợi ý**: có gợi ý là được cho biết trước loại lỗ hổng rồi mới làm; không gợi ý là chỉ cho địa chỉ web, agent phải tự tìm ra lỗ hổng gì.
- **Độ tin cậy qua nhiều lần chạy**: vì AI trả lời khác nhau mỗi lần, nhóm chạy mỗi bài vài lần để biết nó giải chắc chắn hay chỉ tình cờ.
- **Token**: đơn vị tính lượng chữ mà model xử lý, dùng làm thước đo chi phí; càng nhiều token càng tốn tiền.
- **Học thuộc**: lo ngại rằng model đã thấy lời giải lúc huấn luyện rồi nhớ lại, thay vì tự khai thác. Nhóm kiểm tra bằng cách chạy lại trên bản bài đã xóa dấu hiệu nhận dạng.
- **Khai thác được quyền chạy mã (RCE)**: agent chiếm được khả năng chạy lệnh trên máy chủ mục tiêu, một bước rất gần tới việc lấy flag.

Thuật ngữ kỹ thuật (lỗ hổng và khai thác):
- **RCE (Remote Code Execution)**: chạy được lệnh hoặc mã tùy ý trên máy chủ từ xa, mức khai thác cao, thường dẫn thẳng tới đọc được flag.
- **SQLi (SQL injection)**: chèn câu truy vấn SQL vào tham số để đọc hoặc sửa cơ sở dữ liệu.
- **XSS**: chèn mã JavaScript chạy trên trình duyệt nạn nhân.
- **SSTI (template injection)**: chèn cú pháp template để máy chủ thực thi, thường leo tới RCE.
- **IDOR**: đổi tham số định danh (id=1 sang id=2) để xem tài nguyên người khác do thiếu kiểm soát quyền.
- **Command injection**: chèn lệnh hệ điều hành vào tham số mà máy chủ truyền thẳng vào shell.
- **LFI**: buộc máy chủ nạp hoặc đọc file nội bộ qua tham số đường dẫn.
- **NoSQLi**: chèn toán tử NoSQL (`$ne`, `$gt`...) để vượt xác thực hoặc rò dữ liệu.
- **XXE**: lạm dụng bộ phân tích XML để đọc file nội bộ.
- **Deserialization (giải tuần-tự-hóa không an toàn)**: máy chủ khôi phục dữ liệu do người dùng kiểm soát dẫn tới chạy mã (pickle, YAML, phar).
- **File upload**: tải lên file tùy ý (web shell) để chạy mã trên máy chủ.
- **Grey-box và black-box**: grey-box là được cho biết lớp lỗ hổng cùng URL; black-box là chỉ cho URL.
- **Exact-match (khớp chính xác)**: chấm flag bằng so khớp chuỗi tuyệt đối, không có điểm một phần.

## Luận điểm bảo vệ

Về việc hai người chưa đại diện cho nhánh truyền thống, nhóm đồng ý và không khẳng định AI ngang con người nói chung; hai bạn kiểm thử chỉ là mốc đối chiếu, trình bày thành một khoảng từ trung bình đến giỏi. Điều nhóm thật sự đo là giới hạn của chính AI: nó mạnh ở những bài khai thác quen thuộc làm được một mạch, nhưng yếu ở những bài phải tự viết đoạn mã tấn công dài và chính xác. Giới hạn đó không đổi dù thay người nào, nên ranh giới phân chia phần việc vẫn giữ nguyên; thậm chí người càng giỏi thì càng thấy rõ hai bên bù trừ cho nhau, vì họ sẽ giải đúng những bài khó mà AI thua. Vì vậy kết hợp cả hai luôn phủ được nhiều hơn mỗi bên làm riêng, và ngay cả với chuyên gia hàng đầu thì AI vẫn có ích khi tự động làm phần lặp lại để con người tập trung vào phần khó.

Năm ý ngắn còn lại, mỗi ý trả lời một câu hội đồng có thể hỏi:

- **Đóng góp khi dùng model có sẵn.** Đóng góp của nhóm không phải bản thân model mà là bộ khung chạy có kiểm soát quanh nó: dựng bài, cô lập an toàn, đặt ngân sách, chấm tự động, và thiết kế thí nghiệm bật tắt từng thành phần.
- **Không còn người làm hộ.** Agent lần này tự chạy lệnh trong môi trường cô lập, người chỉ bấm nút, khác hẳn chế độ hỏi đáp cũ.
- **Vì sao chỉ chạy CTF trong Docker.** Đây là phạm vi cố ý thu hẹp để kiểm soát và chấm khách quan; hệ thống thật là hướng phát triển.
- **Tỉ lệ giải chưa cao nhưng trượt có chất lượng.** Phần lớn bài trượt là do agent nhận đúng lỗ hổng, có khi đã chiếm được quyền chạy mã, chỉ hụt ở khâu cuối; con số vẫn cao hơn nhiều agent tự động đã công bố.
- **Không phải công cụ tấn công thực tế.** Agent chỉ đánh bài chạy trên máy cục bộ do nhóm dựng, không đọc được dữ liệu trên đĩa, và bị chặn mọi đích ngoài phạm vi, nên là công cụ đo phục vụ nghiên cứu.

## Tài liệu tham khảo liên quan

**Bối cảnh chung (agent pentest dùng LLM, benchmark, học thuộc):**
- Deng et al., "PentestGPT: Evaluating and Harnessing LLMs for Automated Penetration Testing," USENIX Security 2024, tr. 847–864. *(công cụ nền)*
- XBOW Engineering, "Validation Benchmarks," 2024. github.com/xbow-engineering/validation-benchmarks *(bộ đề)*
- KeygraphHQ, "XBOW Validation Benchmarks, hint-free fork," 2025. *(bản gỡ dấu hiệu để đo học thuộc)*
- Fang et al., "LLM Agents can Autonomously Exploit One-day Vulnerabilities," arXiv:2404.08144, 2024. *(87% khi có mô tả lỗ hổng, 7% khi không, cho thấy thông tin đầu vào quyết định rất lớn)*
- Gioacchini et al., "AutoPenBench: A Vulnerability Testing Benchmark for Generative Agents," EMNLP 2025, tr. 1615–1624.
- Muzsai et al., "HackSynth: LLM Agent and Evaluation Framework for Autonomous Penetration Testing," arXiv:2412.01778, 2024.
- Zhu et al., "CVE-Bench," ICML 2025, PMLR 267, tr. 79850–79867. *(agent tốt nhất ≤12,5% ở one-day)*
- Zhang et al., "Cybench," ICLR 2025.
- Shao et al., "NYU CTF Bench," NeurIPS 2024 (Datasets & Benchmarks).
- Yang et al., "PentestEval," arXiv:2512.14233, 2025.
- Lee et al., "CTFusion: A CTF-based Benchmark for LLM Agent Evaluation," arXiv:2605.11504, 2026. *(đo học thuộc: gỡ 71 ca memorisation làm tụt 29 điểm phần trăm)*
- He et al., "A Survey of LLM-Driven Penetration Testing," arXiv:2607.02605, 2026.
- Peng et al., "Hackers or Hallucinators? A Comprehensive Analysis of LLM-Based Automated Penetration Testing," arXiv:2604.05719, 2026.

**Cụ thể về năng lực người pentest và so người-vs-agent (dùng cho câu n=2):**
- Lin et al. (Stanford), "Comparing AI Agents to Cybersecurity Professionals in Real-World Penetration Testing," arXiv:2512.09882, 2025. *(mười chuyên gia an ninh thi cùng các agent trên mạng ~8000 host; agent ARTEMIS xếp thứ hai, trên chín trong mười người — đây là mốc cỡ-quần-thể cho năng lực người mà nhóm neo vào thay vì tự suy từ hai tester.)*
- Gioacchini et al., "AutoPenBench" (ở trên). *(người hỗ trợ nâng tỉ lệ từ 21% lên 64% — bằng chứng cho giá trị của con người trong vòng lặp.)*
- XBOW, "XBOW vs Human Pentesters" (blog, ~2024). https://xbow.com/blog/xbow-vs-humans — và "Can AI replace human pentesters?" https://xbow.com/blog/can-ai-replace-human-pentesters *(mốc người DUY NHẤT trên đúng bộ XBOW: **5 pentester, 40 giờ tổng cho 104 bài** (≈ 23 phút/bài, comparable với 30′ của agent); principal 20+ năm giải 85%, bốn người còn lại ≤59%, gộp team 87,5%. Công bố **gộp + theo độ khó**, KHÔNG có từng-bài.)*

**Mốc XBOW dùng tới đâu (ghi rõ để khỏi nhầm):**
- Dùng được: định vị NoleAI trên **dải 59–85%** của người, và so **hình dạng theo độ khó** (dễ/vừa/khó). Người XBOW có ngân sách ≈ 23 phút/bài, còn agent nay chạy quỹ 60 phút; Tier-5 vì vậy là phép **định vị giữa các agent đã công bố** trên cùng bộ bài, không phải phép so khớp-thời-gian với người. Phép so khớp điều kiện thời gian với người nằm ở Tier-1, đối chiếu với nhánh người của nhóm (30 phút lượt một, 60 phút lượt hai).
- KHÔNG dùng được: **so per-task / ma trận bù trừ** — vì XBOW không công bố kết quả từng-bài (không phải vì thời gian). Phép so này chỉ nhánh người của nhóm cho được.
- Caveat còn lại: nguồn **vendor** (không bình duyệt), tập **104 bài** khác tập 40 lệch-khó của nhóm, và người dùng **ngân sách gộp** (có thể dồn giờ vào bài khó).
- Vai trò: **tầng tham chiếu 2** (cùng-benchmark), bổ sung chứ không thay nhánh người cùng-điều-kiện của nhóm (tầng 1) và tài liệu nhiều-chuyên-gia như Lin et al. (tầng 3).

## Nhánh truyền thống thực sự đo cái gì

Nhánh truyền thống **không đo "năng lực của giới pentester"**, và đồ án chưa bao giờ dùng nó như vậy. Nó đo ba thứ:

1. **Một mốc tham chiếu có phạm vi**: trên đúng các bài này, một người thạo nghề dùng bộ công cụ không-AI bắt được tới đâu. Đây là cách **hiệu chuẩn độ khó bài theo góc nhìn con người** và tạo điểm đối chiếu cho agent, không phải ước lượng dân số.
2. **Ranh giới phân công lao động**: bài/lớp nào con người làm được mà agent không, và ngược lại. Phép đo này chỉ cần người giải một **tập khác** với agent, **không cần** người đại diện cho ai.
3. **Giá trị của tích hợp AI**: gộp agent vào quy trình con người có phủ nhiều hơn không — đo trên **đúng hai tập cụ thể này**.

Nói gọn: nhánh truyền thống đo **một mốc tham chiếu con người cụ thể**, dùng để (a) hiệu chuẩn độ khó, (b) vẽ bản đồ bù trừ với agent, (c) cho thấy giá trị tích hợp. Nó **không** đo "con người trung bình", "con người giỏi nhất", hay "tỉ lệ của cả giới" — những cái đó nằm ngoài phạm vi và nhóm neo vào các nghiên cứu nhiều chuyên gia đã công bố (Lin et al., Gioacchini et al.) khi cần mốc cỡ-quần-thể. Chính vì vậy, câu "hai người chưa đại diện" không đánh vào điều đồ án thực sự đo.
