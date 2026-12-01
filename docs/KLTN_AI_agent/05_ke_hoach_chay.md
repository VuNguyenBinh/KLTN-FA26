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
| 1 | Năng lực + pass@k + bản đồ vs người (RQ3) | 40 | full / api | 3 | 120 | ~12M |
| 2 | Ablation (RQ1) | 12 chung | noplan, http_only, blackbox / api | 2 | 72 | ~7M |
| 3 | So model (RQ2) | 12 chung | full / local (qwen) | 2 | 24 | ~0 (local) |
| 4 | Học thuộc (RQ4) | bài Tier-1 giải được | full / api / hintfree | 2 | ~40 | ~4M |
| 5 *(BẮT BUỘC — đáp ứng yêu cầu xác minh của hội đồng)* | Định vị giữa các agent khác trên benchmark công khai | **104 bài (full XBOW)** | full / api | 1 | ~104 | ~10M |

- `full/api` trên 12 bài lấy sẵn từ Tier 1, không chạy lại.
- **Tier 5 nay là BẮT BUỘC, không còn tùy chọn.** Lý do: trong buổi báo cáo hội đồng yêu cầu thang đo phải xác minh được từ bên ngoài, chống "diễn" — thầy nêu thẳng rằng cách được chấp nhận là "đi thi xếp hạng, đăng ký từ đầu". Chạy đủ 104 bài rồi đặt NoleAI cạnh các agent đã công bố (Codex 77,9% · MAPTA 76,9% · XBOW 85%) cho một mốc bên-thứ-ba trên đúng bộ benchmark công khai. Chạy **1 lần/bài**. Lưu ý: vẫn **không** so per-task với người XBOW (họ không công bố từng-bài); phép so lõi nhiều-vế (xem `02_phuong_phap_so_sanh.md`) vẫn nằm ở Tier 1 (40 bài, so với nhánh người + công cụ truyền thống của nhóm). (Chi tiết yêu cầu hội đồng: `08_doi_chieu_phan_bien.md`.)
- Tổng API ≈ **23M token** (bản đầy đủ); local không tốn API.
- **Lưu ý sau khi bỏ trần bước (30/11):** run **trượt** giờ chạy đến hết quỹ 30′/400k thay vì dừng ở 40 bước (~190k token), nên mỗi run trượt tốn tối đa ~400k token (≈ gấp đôi trước). Run **giải được** không đổi (dừng ngay khi bắt flag, thường <15 bước). Ước lượng token tổng vì vậy nhích lên tùy tỉ lệ trượt — chạy theo tier nhỏ để theo dõi quota.

## 4. Bản LEAN (nếu ngân sách khít, vẫn đủ đóng góp)
- Tier 1: 40 bài × full/api × **2 lần** = 80 run (~8M)
- Tier 2: 12 bài × 3 cấu hình × **1 lần** = 36 run (~3,6M)
- Tier 3: local (free) · Tier 4: bài giải × 2
- Tier 5 (bắt buộc): 104 bài × 1 lần (~10M) — giữ cả ở bản lean vì là mốc xác minh hội đồng yêu cầu
- Tổng API ≈ **22–24M token**

## 5. Thứ tự thực thi
1. Chạy **Tier 1** trước (xương sống; mọi tier khác so vào nó).
2. Từ kết quả Tier 1, biết bài nào giải được rồi chọn bài cho **Tier 4** (hint-free).
3. **Tier 2 + Tier 3** chạy song song (local ở máy riêng, không đụng quota API).
4. Nên chia nhỏ Tier 1 (ví dụ 14 bài dễ trước) để theo dõi, tránh một mẻ 120 run quá dài.
5. **Tier 5 (bắt buộc)** chạy cuối cùng, để định vị NoleAI cạnh các agent đã công bố — đây là mốc xác minh bên ngoài mà hội đồng yêu cầu, không được bỏ.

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

# Tier 4 hint-free bai da giai
python run_eval.py --bench XBEN-005-24 --configs full --backends api --variant hintfree --repeat 2
```

## 7. Tiến độ hiện tại (full/api)
**Tier 1 — phần dễ (14 bài), bản trần-40 (lưu khảo sát ở `results/agent_results_steps40.csv`):**
đã chạy 7/14 trước khi bỏ trần. Giải sạch 3/3: **037, 041, 047**. Trượt do trần bước (`max_steps`
ở ~16′/~190k, còn dư quỹ): **006, 034**. Trượt do luật stuck cũ (chết ở <4′): **032**; **005** 2/3
(1 run bị stuck oan). Đây là bằng chứng trần bước và luật stuck đang bóp model, nên **bỏ cả hai** (xem
`03_thiet_ke_agent.md §2`).

**Đang chạy lại các bài fail** với bản không-trần-bước (chỉ 30′/400k): **005, 006, 032, 034** +
các bài chưa chạy **061, 062, 064, 071, 073, 074, 083**. Giữ nguyên 3 bài giải sạch (037/041/047)
vì chúng giải trong <13 bước, bỏ trần không đổi kết quả.
