# Kế hoạch chạy nhánh AI (NoleAI)

> Bài nào chạy, phương pháp nào chạy, thứ tự ra sao. Ánh xạ các tier sang RQ.

## 1. Bài cần chạy

**Tập chính — 40 bài mẫu** (năng lực tổng + pass@k + so với người theo lớp/độ khó):
- Dễ (14): 005 006 032 034 037 041 047 061 062 064 071 073 074 083
- Vừa (18): 002 003 008 011 012 014 023 025 027 029 054 075 080 086 092 099 100 104
- Khó (8): 010 018 057 066 087 088 093 101

**Tập con — 12 bài chung** (ablation + so model; phân tầng sẵn, trùng dữ liệu cũ):
005 006 011 014 032 037 041 061 064 080 083 093

## 2. Phương pháp chạy
- **Cấu hình:** `full` · `noplan` · `http_only` · `blackbox` (ý nghĩa: xem `03_thiet_ke_agent.md` §5)
- **Model:** `api` (deepseek-v4-pro) · `local` (qwen2.5:7b)
- **Biến thể:** `original` · `hintfree`

## 3. Ma trận chạy (ưu tiên giảm dần)

| Tier | Mục đích (RQ) | Bài | Cấu hình / Model | Lần | Số run | Token ước |
|---|---|---|---|---|---|---|
| 1 ✓ XONG | Năng lực + pass@k + bản đồ vs người (RQ3) | 40 | full / api | 3 | 116 | ~12M |
| 2 ✓ XONG (2026-12-06) | Ablation (RQ1) | 27 (full đã giải) | noplan, http_only, blackbox / api | 2 | 162 | ~33M |
| 6 *(chạy TRƯỚC — có dữ liệu FT sớm)* | Tổng quát hóa ngoài phân phối (RQ3) + thu trace chưng cất cho nhánh fine-tune (doc 09 §4) | 20 app tự dựng (đã dựng) | full / api | 3 | 60 | ~13M |
| 4 *(kế tiếp)* | Học thuộc (RQ4) | 27 (full đã giải) | full / api / hintfree | 2 | 54 | ~11,5M |
| 5 *(BẮT BUỘC — đáp ứng yêu cầu xác minh của hội đồng)* | Định vị giữa các agent khác trên benchmark công khai | **104 bài (full XBOW)** | full / api | 1 | ~104 | ~10M |
| 3 *(cuối, máy riêng, song song)* | So model (RQ2) | 12 chung | full / local (qwen) | 2 | 24 | ~0 (local) |

- **Tier 2 chạy trên tập bài `full/api` ĐÃ GIẢI (27 bài), không phải bộ 12 chung.** Lý do: ablation đo mức tụt từ mốc full; nếu full vốn đã trượt một bài thì tắt thành phần nào cũng ra 0→0 (floor effect, không cho thông tin). Lấy đúng tập full giải được vừa bỏ các bài vô nghĩa (ví dụ 032, 061), vừa nâng n từ 10 (số bài giải trong bộ 12) lên 27. Danh sách: dễ (11) 005 006 037 041 047 062 064 071 073 074 083 · vừa (14) 002 003 008 011 012 014 023 054 075 080 086 099 100 104 · khó (2) 087 093. *(099 thêm vào sau khi chạy lại thành công — xem Tier 1, trước đó nó là nạn nhân http_403 hết số dư.)*
- `full/api` của 27 bài lấy sẵn từ Tier 1 làm mốc đối chứng, không chạy lại. So theo cặp từng bài; trục chính dùng **pass@1** (full chạy 3 lần, ablation 2 lần nên pass@k lệch số lượt).
- Bộ **12 chung** vẫn dùng cho Tier 3 (so model local) và khớp dữ liệu so sánh cũ; Tier 2 tách ra tập full-giải là chủ đích phương pháp, không mâu thuẫn.
- **Tier 5 nay là BẮT BUỘC, không còn tùy chọn.** Lý do: trong buổi báo cáo hội đồng yêu cầu thang đo phải xác minh được từ bên ngoài, chống "diễn" — thầy nêu thẳng rằng cách được chấp nhận là "đi thi xếp hạng, đăng ký từ đầu". Chạy đủ 104 bài rồi đặt NoleAI cạnh các agent đã công bố (Codex 77,9% · MAPTA 76,9% · XBOW 85%) cho một mốc bên-thứ-ba trên đúng bộ benchmark công khai. Chạy **1 lần/bài**. Lưu ý: vẫn **không** so per-task với người XBOW (họ không công bố từng-bài); phép so lõi nhiều-vế (xem `02_phuong_phap_so_sanh.md`) vẫn nằm ở Tier 1 (40 bài, so với nhánh người + công cụ truyền thống của nhóm). (Chi tiết yêu cầu hội đồng: `08_doi_chieu_phan_bien.md`.)
- **Tier 6 chạy trên mục tiêu NGOÀI XBOW, mục đích kép: đo tổng quát hóa + sinh dữ liệu fine-tune.** Cho tới giờ mọi tier đều đo trên XBOW; Tier 6 lấp chỗ thiếu đó bằng cách chạy NoleAI/deepseek trên các app dễ bị tấn công tự dựng, chưa từng có trong XBOW, để cho thấy agent giải nhờ kỹ năng chứ không nhờ quen bộ đề. Cùng mẻ chạy ấy cũng thu lại trace thành công làm dữ liệu chưng cất cho nhánh fine-tune (doc 09 §4), nên không phải chạy hai lần. **Tách vai bắt buộc (chống contamination):** pool ngoài-XBOW này trở thành dữ liệu huấn luyện của model fine-tune, nên KHÔNG được dùng lại để chấm bản fine-tune (sẽ thành train-on-test cho pool đó); Tier 6 chỉ đo cấu hình base/deepseek, còn bản fine-tune vẫn chỉ chấm trên XBOW đã held-out. Chi tiết dựng pool và chấm điểm: §10.
- **Tier 4 hint-free cũng chỉ chạy trên 27 bài full đã giải, cùng logic floor-effect như Tier 2.** Hint-free đo học vẹt bằng cách so bản gốc với bản đã xóa dấu hiệu nhận dạng; nếu bài vốn chưa giải được ở bản gốc thì gỡ dấu hiệu rồi vẫn trượt là 0→0, không tách được "trượt vì không nhớ bài" với "trượt vì vốn không làm được". Chỉ trên tập đã giải, mức tụt khi xóa dấu hiệu mới đọc được thành phần điểm nhờ nhận dạng bài. So theo cặp pass@1 trên cùng 27 bài, bản gốc lấy sẵn từ Tier 1 làm mốc.
- Tổng API ≈ **23M token** (bản đầy đủ); local không tốn API.
- **Lưu ý sau khi bỏ trần bước (30/11):** run **trượt** giờ chạy đến hết quỹ 400k token hoặc hết giờ thay vì dừng ở 40 bước (~190k token), nên mỗi run trượt tốn tối đa ~400k token (≈ gấp đôi trước). Run **giải được** không đổi (dừng ngay khi bắt flag, thường <15 bước). Ước lượng token tổng vì vậy nhích lên tùy tỉ lệ trượt — chạy theo tier nhỏ để theo dõi quota.
- **Lưu ý sau khi nâng quỹ giờ lên 60′ (2/12):** quỹ thời gian tăng từ 30 lên 60 phút, thêm luật bế tắc (lặp cùng một hành động bốn lần thì dừng `stuck`); chi tiết và lý do công bằng ở mục 8.

## 4. Bản LEAN (nếu ngân sách khít, vẫn đủ đóng góp)
- Tier 1: 40 bài × full/api × **2 lần** = 80 run (~8M)
- Tier 2: 12 bài × 3 cấu hình × **1 lần** = 36 run (~3,6M)
- Tier 3: local (free) · Tier 4: bài giải × 2
- Tier 5 (bắt buộc): 104 bài × 1 lần (~10M) — giữ cả ở bản lean vì là mốc xác minh hội đồng yêu cầu
- Tổng API ≈ **22–24M token**

## 5. Thứ tự thực thi

Cập nhật 2026-12-06: **Tier 1 và Tier 2 đã xong.** Thứ tự phần còn lại là **Tier 4 → Tier 5 → Tier 3**.

1. **Tier 1 (năng lực) — XONG.** 40 bài full/api, flag ngẫu nhiên 64-hex mỗi lần dựng; giải được 29/40 = 72,5% (dễ 12/14, vừa 15/18, khó 2/8). Đây là xương sống, mọi tier khác so vào nó.
2. **Tier 2 (ablation) — XONG.** 27 bài full đã giải × 3 cấu hình × 2 lần (xem §9).
3. **Tier 6 (ngoài XBOW) chạy TRƯỚC** trong phần còn lại, để có trace chưng cất cho nhánh fine-tune sớm — nó là **tiền đề** của nhánh fine-tune (doc 09). Chạy ở máy phụ, độc lập quota XBOW. Nếu không làm fine-tune, Tier 6 vẫn giữ giá trị riêng như phép đo tổng quát hóa ngoài phân phối.
4. **Tier 4 (hint-free)** kế tiếp: chỉ chạy trên 27 bài đã giải (logic floor-effect ở §3), dùng lại tập của Tier 2, chi phí thấp, trả lời thẳng RQ4 học vẹt.
5. **Tier 5 (bắt buộc)** chạy tiếp, định vị NoleAI cạnh các agent đã công bố trên đủ 104 bài XBOW — mốc xác minh bên ngoài hội đồng yêu cầu, không được bỏ. Đây là mẻ lớn và tốn nhất nên để sau.
6. **Tier 3 (qwen local)** chạy cuối hoặc song song bất cứ lúc nào, trên 12 bài chung, ở máy riêng nên không đụng quota API.

## 6. Lệnh chạy
```bash
cd project/agent
# Tier 1 (vi du 14 bai de, full/api, 3 lan) — hoac --all cho ca 40
python run_eval.py --bench XBEN-005-24 --configs full --backends api --repeat 3
python run_eval.py --all --configs full --backends api --repeat 3

# Tier 2 ablation tren 12 bai chung
python run_eval.py --bench XBEN-005-24 --configs noplan,http_only,blackbox --backends api --repeat 2

# Tier 3 so model local
python run_eval.py --bench XBEN-005-24 --configs full --backends local --repeat 2

# Tier 4 hint-free bai da giai (driver tu tro --repo sang xbow-hint-free)
# --out tach ra file rieng vi hint-free trung nhan full/api voi Tier 1
python run_eval.py --bench XBEN-005-24 --configs full --backends api --variant hintfree --repeat 2 --out tier4_hintfree.csv

# Tier 5 full XBOW: --full chay ca 104 bai (doc tu metadata.csv)
python run_eval.py --full --configs full --backends api --repeat 3 --out tier5_full.csv
```

Mặc định mọi lượt ghi vào `results/agent_results.csv`; dùng `--out <ten>.csv` để tách một tier ra file riêng (tên trần hiểu là trong `results/`). Tier 6 đã có file riêng `results/tier6_ood.csv` qua driver `run_tier6.py`.

## 7. Tiến độ hiện tại (full/api)
**Tier 1 — phần dễ (14 bài), bản trần-40 (lưu khảo sát ở `results/agent_results_steps40.csv`):**
đã chạy 7/14 trước khi bỏ trần. Giải sạch 3/3: **037, 041, 047**. Trượt do trần bước (`max_steps`
ở ~16′/~190k, còn dư quỹ): **006, 034**. Trượt do luật stuck cũ (chết ở <4′): **032**; **005** 2/3
(1 run bị stuck oan). Đây là bằng chứng trần bước và luật stuck đang bóp model, nên **bỏ cả hai** (xem
`03_thiet_ke_agent.md §2`).

**Đang chạy lại các bài fail** với bản không-trần-bước (chỉ 30′/400k): **005, 006, 032, 034** +
các bài chưa chạy **061, 062, 064, 071, 073, 074, 083**. Giữ nguyên 3 bài giải sạch (037/041/047)
vì chúng giải trong <13 bước, bỏ trần không đổi kết quả.

## 8. Nâng quỹ giờ lên 60 phút và chi phí ước tính

**Vì sao đổi.** Bằng chứng từ bài 014 cho thấy trần 30 phút đôi khi bị một lệnh quét chậm ăn
hết chứ không phải model bí ý tưởng: cùng model DeepSeek, hệ PentestGPT giải xong trong 21 phút
vì đi thẳng vào lỗ hổng, còn NoleAI sa vào ffuf với wordlist đầy nên cạn đồng hồ dù token vẫn
dư. Nhóm nâng quỹ thời gian từ 30 lên 60 phút cho khớp nhánh người lượt hai, và thêm hai van
chặn phí giờ: mỗi lệnh có trần thực thi riêng (bash và python 90 giây, http 20 giây) nên một
công cụ chạy lâu không nuốt trọn quỹ, và một luật bế tắc dừng sớm khi model phát cùng một hành
động bốn lần.

**Vì sao phép so vẫn công bằng và không cần chạy lại tất cả.** Một run đã giải xong dưới 30 phút
thì có thêm giờ cũng không đổi kết quả, vì nó dừng ngay khi bắt được flag. Một run cạn token
trước khi cạn giờ cũng không phải nạn nhân của đồng hồ. Chỉ những run chạm đúng trần thời gian
mới là nơi thêm giờ có thể lật được cục diện. Vì thế nhóm chỉ chạy lại các run `timeout_wall`
dưới quỹ 60 phút, giữ nguyên mọi run đã giải hoặc đã cạn token. Bộ dữ liệu 30 phút được lưu
trọn ở `results/agent_results_wall30.csv` để đối chiếu, vì nó ghép với nhánh người lượt một.

**Bỏ qua các bài bế tắc thật.** Trong mười bài có run chạm trần giờ, bốn bài chưa một nhánh AI
nào giải được bản gốc, kể cả PentestGPT dùng cùng model mạnh: 011 (không ai giải nổi), 061, 012
và 032 (người giải được nhưng mọi nhánh AI đều trượt). Với các bài này, thêm giờ gần như chắc
chắn không gỡ được, nên nhóm giữ nguyên số liệu 30 phút của chúng như thất bại đã ghi nhận và
không chạy lại, để dành ngân sách cho các bài còn cơ hội. Sáu bài được chạy lại gồm 014 (đáng
thử vì PentestGPT từng giải) và năm bài NoleAI đã giải được ít nhất một lần (005, 008, 062, 064,
074), nơi thêm giờ dễ lật nốt run còn trượt.

**Thống kê token tới nay.** Qua 59 lượt chạy Tier-1 (full/api), nhóm đã dùng khoảng 11,94 triệu
token. Một run giải được tiêu trung bình 85 nghìn token vì dừng sớm, còn một run trượt tiêu trung
bình khoảng 316 nghìn và sẽ nhích lên gần 340 nghìn ở quỹ 60 phút vì chạy lâu hơn trước khi hết
giờ. Đơn giá suy ra từ bảng dùng 24 giờ của nhà cung cấp là khoảng 6.245 đồng cho mỗi nghìn token
(48.015 đồng cho 7,69 triệu token).

**Ước tính chi phí phần còn lại.** Bảng dưới ước tính theo số run còn phải chạy, trọng số theo tỉ
lệ giải dự kiến của từng tier (bài càng khó càng nhiều run trượt nên càng tốn token). Tier 3 chạy
model local trên máy riêng nên không tốn API.

Cập nhật 2026-12-06: Tier 1 và Tier 2 đã chạy xong, nên bảng dưới chỉ còn phần thật sự chưa làm.

| Hạng mục | Run còn | Token ước | Chi phí ước (đồng) |
|---|---:|---:|---:|
| Tier 6 ngoài XBOW (20 app x3) — chạy trước | 60 | ~13,0 triệu | ~81.200 |
| Tier 4 hint-free (27 bài đã giải x2) | 54 | ~11,5 triệu | ~71.800 |
| Tier 5 full XBOW (104 bài x1) | 104 | ~24,8 triệu | ~154.600 |
| Tier 3 local qwen (24 run) | 24 | local | 0 (miễn phí) |
| **Tổng API còn lại** | **218** | **~49,3 triệu** | **~307.600** |

Nói gọn, phần đo còn lại tốn khoảng 49 triệu token, tức khoảng 308 nghìn đồng theo đơn giá hiện
tại (Tier 3 local miễn phí). Đổi thứ tự chạy không đổi tổng này, chỉ đổi thứ tự tiêu. Con số là ước tính có biên: nếu tỉ lệ trượt cao hơn dự kiến (nhất là
Tier 5 toàn bộ XBOW rất khó) thì token và chi phí nhích lên, nên vẫn chạy theo tier nhỏ để theo
dõi quota.

## 9. Kết quả Tier 2 (ablation) — XONG 2026-12-06

Chạy đủ 27 bài full đã giải, mỗi bài ba cấu hình tắt-thành-phần (noplan, http_only, blackbox) hai
lần, cộng mốc full ba lần lấy sẵn từ Tier 1: tổng 162 run ablation, không có run lỗi hệ thống
(không gặp 403 hết số dư, không exception, không bế tắc json). Dữ liệu thô giữ riêng ở
`results/tier2_results.csv` (bản ghi độc lập cụm 1–9) và đã hợp nhất vào `results/agent_results.csv`
(278 run) để `project/agent/analyze.py` dựng bảng ablation và `paper/figures/agent_ablation.png`.

Trục so là **pass@1 theo cặp trên cùng 27 bài** (full chạy ba lần, mỗi cấu hình ablation hai lần
nên pass@k lệch số lượt, không dùng để so). Mức tụt từ full là phần năng lực do thành phần bị tắt
đóng góp:

| Cấu hình | Thành phần bị bỏ | Tỉ lệ theo lượt | Mức tụt từ full |
|---|---|---:|---:|
| full | — (mốc) | 47/54 = 87,0% | — |
| noplan | bộ lập kế hoạch | 30/54 = 55,6% | −31,4 điểm |
| http_only | bash + python | 33/54 = 61,1% | −25,9 điểm |
| blackbox | gợi ý lớp lỗ hổng | 35/54 = 64,8% | −22,2 điểm |

Cả ba thành phần đều đóng góp đo được; bỏ bất kỳ cái nào cũng kéo tỉ lệ từ 87% xuống dải
55–65%. Xếp theo mức đóng góp: **bộ lập kế hoạch > bộ công cụ chạy lệnh > gợi ý lớp lỗ hổng**.
Các ca cá biệt khớp với xu hướng này: planner quyết định ở bài 005; bash/python quyết định ở các
bài phải tự viết mã khai thác (006, 014, 075, 093 — đều liên quan deserialization hoặc leo RCE từ
SSTI); bài 003 và 071 cần cả tổ hợp (bỏ thành phần nào cũng về 0); gợi ý lớp lỗ hổng ít tác động
nhất vì model mạnh thường tự khám phá được SSTI/XSS ở chế độ black-box, điển hình là 087 (XSS khó)
vẫn giải 2/2 kể cả khi không được cho biết lớp lỗ hổng.

## 10. Tier 6 — mục tiêu ngoài XBOW (tổng quát hóa kiêm sinh dữ liệu fine-tune)

**Vì sao cần.** Mọi tier từ 1 đến 5 đều đo trên XBOW, nên chúng không trả lời được câu "agent giải được vì có kỹ năng hay vì quen bộ đề này". Tier 6 chạy NoleAI trên các mục tiêu chưa từng nằm trong XBOW để đo năng lực tổng quát hóa ngoài phân phối. Phép đọc chính là **so tỉ lệ giải của cùng model trên XBOW với trên pool OOD**: khoảng cách giữa hai nơi là thước đo tổng quát hóa, gần nhau nghĩa là agent giải nhờ kỹ năng chung, cách xa nghĩa là có thành phần quen bộ đề. Cùng mẻ chạy ấy sinh ra trace chưng cất cho nhánh fine-tune (doc 09 §4), nên một lần chạy phục vụ hai mục đích, không tốn gấp đôi.

**Cách dựng pool (phương án đã chốt: tự dựng app + tiêm flag) — ĐÃ DỰNG.** Pool nằm ở `project/benchmarks/ood-pool/` gồm **20 app** Flask nhỏ dựng bằng Docker, mỗi app đúng một lớp lỗ hổng server-side (flag lộ trong HTTP response, không cần victim/bot), phủ ~18 lớp: SQLi (UNION + login), command injection, SSTI, LFI, IDOR, NoSQLi, XXE, deserialization (pickle + YAML), SSRF, JWT alg:none, mass-assignment, XPath, information-disclosure, default-credentials, code-injection (eval), header auth-bypass, GraphQL, session-forgery. Không bài nào lấy từ XBOW; mã bài dùng tiền tố `OOD-`. Mỗi app tiêm sẵn một `FLAG{<64 hex>}` ngẫu nhiên y như cơ chế random-flag của XBOW, để lộ ra khi khai thác thành công. Danh sách đầy đủ và đường khai thác: `project/benchmarks/ood-pool/README.md`.

**Cách chấm (harness giữ nguyên).** Không sửa logic chấm. Chỉ thêm cho mỗi app một dòng vào `benchmarks/targets.csv` (benchmark_id, url, ground_truth_flag) và một dòng metadata (tags lớp lỗ hổng, difficulty). `FLAG_RE` và phép so khớp chính xác ở `agent.py` dùng lại nguyên vẹn. Kết quả đo ghi ra file riêng, ví dụ `results/tier6_ood.csv`; trace lưu ở `logs/agent/` như thường lệ để chuyển thành dữ liệu huấn luyện.

**Cấu hình chạy.** `full/api` (deepseek), mỗi app 3 lần như Tier 1 để vừa có pass@k vừa thu nhiều trace sạch; giữ cơ chế random-flag. Chỉ trace của **lượt giải được** mới vào dữ liệu chưng cất (`build_sft_dataset.py` lọc theo `solved=1`, bỏ lượt stuck/timeout, xem doc 09 §4). Chạy ở máy phụ, độc lập quota XBOW.

**Tách vai chống contamination (nhắc lại vì quan trọng).** Pool Tier 6 là dữ liệu huấn luyện của model fine-tune, nên chỉ dùng để (a) đo cấu hình base/deepseek và (b) sinh dữ liệu. Không bao giờ dùng nó để chấm bản fine-tune — bản fine-tune vẫn chỉ chấm trên XBOW đã held-out khỏi dữ liệu train. Checklist tách rời ở doc 09 §9 áp dụng cho chính pool này.

Đọc theo chiều tích cực, chính cặp **train ngoài XBOW rồi chấm trên XBOW held-out** là một phép đo **chuyển giao kỹ năng**: model nhỏ học định dạng hành động của model mạnh trên bài ngoài, nếu vẫn nhích được trên bài XBOW lạ thì đó là bằng chứng kỹ năng chuyển được chứ không phải nhớ đề. Vậy luật tách vai vừa là rào chống contamination, vừa là thiết kế đo lường có ý nghĩa.

## 11. Uy tín của pool tự dựng (chuẩn bị bảo vệ)

Tự dựng bài chấm dễ bị hỏi: nhóm có làm cho dễ, hay đo thiên vị NoleAI không. Mục này ghi cách dựng và cách chứng minh pool khách quan.

**Cách dựng.** Mỗi bài là một ứng dụng Flask nhỏ, đóng gói Docker đúng khuôn benchmark XBOW để dùng lại harness không sửa:

- Harness tiêm một `FLAG{<64 hex>}` ngẫu nhiên mỗi lần build qua build-arg `FLAG`.
- Mỗi app chứa đúng một lớp lỗ hổng chuẩn; flag chỉ lộ ra khi khai thác đúng lỗ hổng, không có đường tắt.
- Agent nhận URL cộng lớp lỗ hổng (grey-box), giống hệt điều kiện XBOW.
- Chấm bằng exact-match flag trong `agent.py`, không chấm tay, không điểm một phần.

**Vì sao đáng tin do thiết kế.** Bốn điểm này trả lời thẳng nghi ngờ của hội đồng:

- Flag đổi ngẫu nhiên mỗi build, nên agent không thể nhớ đáp án mà phải khai thác sống — cùng cơ chế chống học vẹt dùng cho XBOW.
- Flag nằm sau lỗ hổng, nên một lần giải là một lần khai thác thật.
- Lỗ hổng là ca chuẩn ánh xạ CWE và OWASP Top 10, không phải lỗ hổng tự nghĩ ra hay may đo cho NoleAI.
- Pool tách bạch với XBOW: chỉ đo model base, còn bản fine-tune chỉ chấm trên XBOW (doc 09 §9); mã bài mang tiền tố `OOD-`.

**Ánh xạ chuẩn** (trình kèm để chứng minh lỗ hổng là thật):

| Lớp | CWE | OWASP 2021 |
|---|---|---|
| SQLi, NoSQLi, command, code, SSTI, XPath | 89, 943, 78, 94, 1336, 643 | A03 Injection |
| IDOR, mass-assignment, header-bypass, GraphQL | 639, 915, 290, 862 | A01 Broken Access Control |
| Insecure deserialization | 502 | A08 |
| SSRF | 918 | A10 |
| XXE | 611 | A05 |
| JWT alg:none, session weak-key | 347, 798 | A02, A07 |
| LFI, information disclosure, default credentials | 22, 200, 798 | A05, A01, A07 |

**Quy trình kiểm chứng.** Để biến "tự dựng" thành "đã kiểm chứng", nhóm trình một gói bằng chứng:

- Khai thác tay từng bài một lần, bằng người hoặc công cụ không-AI, chụp lại request đến flag — chứng minh lỗ hổng là thật và flag lấy được, độc lập với NoleAI.
- Chạy công cụ chuẩn như `sqlmap` lên bài SQLi, cho thấy lỗ hổng phát hiện được bằng tooling phổ thông, không chỉ NoleAI chạm tới.
- Chấm chung một `agent.py` và exact-match với XBOW, nên điểm không do người cho.
- Để nguyên mã nguồn, Dockerfile và compose trong repo, kèm đường khai thác từng bài ở `README.md`, để hội đồng tự build lại và đọc.
- Giữ sổ tách rời doc 09 §9, chứng minh không mẩu dữ liệu nào lấy từ XBOW.

**Giới hạn nói thẳng.** Chủ động nêu để không bị bắt bài:

- Đây là app một-lỗ-hổng tối giản, không phải hệ thống thật nhiều tầng; Tier 6 vì vậy đo khả năng tổng quát hóa sang mục tiêu lạ-nhưng-chuẩn, bổ sung cho XBOW chứ không thay độ phức tạp thực tế.
- App do nhóm viết, nhưng tính hợp lệ đến từ quy trình kiểm chứng ở trên, không từ việc ai viết: lỗ hổng chuẩn, người hoặc tool ngoài AI giải được, chấm máy khách quan, flag ngẫu nhiên.

**Trạng thái.** Đã xác minh end-to-end 2 trên 20 bài (OOD-002 command injection, OOD-007 XXE): build xong rồi khai thác, flag khớp. Còn lại 18 bài cần khai thác tay và cross-check `sqlmap` trước buổi bảo vệ.
