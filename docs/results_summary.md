# Kết quả tổng hợp — Lượt 1 (cập nhật 2026-11-11)

> 🗄️ **TÀI LIỆU LEGACY (hướng cũ 3 nhánh).** Giữ làm lưu trữ số liệu nhánh người và công cụ. Một số liên kết trỏ tới nhật ký đã xóa (report_*, task_*…). Hướng hiện tại là agent tự động XAgent; kết quả và phương pháp mới xem `docs/KLTN_AI_agent/`. Phần so thời gian người-vs-AI không còn dùng.

> ⚠️ **Lưu ý:** phần §0 (dòng C2) đã cập nhật C2 HOÀN TẤT 24/24. Các **Bảng A–D và §1–§9 bên dưới là phân tích LƯỢT 1 của nhánh AI-local (C1) vs Truyền thống** (chưa gộp C2) — giữ nguyên cho tham chiếu; số liệu C2 đầy đủ xem `task_C2.md §4` + `report_C2.md` + `C2_ai_findings_24.md`.

> Tổng hợp kết quả nghiên cứu. Số liệu nguồn: `project/results/results.csv`; bảng/biểu đồ do `project/analysis/analyze.py` sinh ra ở `paper/figures/`. Nhật ký chi tiết: `report_A.md` (Truyền thống), `report_C1.md` (AI local), `report_C2.md` (AI API).

## 0. Hai nhánh so sánh
1. **Truyền thống** (`A_manual`): **con người + toàn bộ công cụ không-AI có thể dùng** (Burp + scanner/khai thác tự động: nuclei/ffuf/sqlmap/dalfox/SSTImap…). **Chỉ cấm AI/LLM.** Có giám sát + ghi chú tại chỗ.
2. **AI local** (`C_ai_local`): PentestGPT (legacy) + mô hình local `qwen2.5:7b` qua Ollama; người đóng vai "tay và mắt" chạy lệnh, prompt grey-box (chỉ cho *lớp* lỗ hổng).

**AI API** (`C_ai_api`, `deepseek-v4-pro` qua APIVN) **ĐÃ HOÀN TẤT 24/24, giải 13** — điểm đối chiếu model mạnh. Chạy trên **tập con purposive 24 bài** (12 bài C1 + 12 bài mới chọn có chủ đích, lệch hard) → báo cáo **paired + theo lớp/độ khó** như C1, **KHÔNG** suy tỉ lệ dân số (xem `task_C2.md §4–5`, `arm_C_protocol §D.1`). *(So cặp trên 12 bài chung C1&C2: **A 6 / C1 3 / C2 8**; toàn 24 bài C2 (lệch khó): **C2 13/24 ≈ 54%**. Giải: 083 037 041 005 006 014 080 104 100 087 075 010 093. Trượt: 061 064 032 011 066 029 092 018 088 101 057 — nhiều ca true-negative chất lượng cao.)*

> **Về tầng công cụ tự động:** pipeline quét/khai thác tự động hoàn toàn (không người, không AI) là **một tầng BÊN TRONG nhánh Truyền thống**, không phải nhánh so sánh riêng. Kết quả chạy độc lập của nó (nhãn nội bộ `B_auto` trong `results.csv`) được giữ lại và dùng ở **§6** để cho thấy *giới hạn của công cụ khi KHÔNG có người* — tức vì sao nhánh Truyền thống cần con người.

---

## 1. ⚠️ Lưu ý mẫu số trước khi đọc số liệu
- **Truyền thống chạy đủ 40 bài; AI local mới chạy 12 bài** (tập con có chủ đích, **lệch về dễ**: 8 easy / 3 medium / 1 hard).
- ⇒ **KHÔNG** so trực tiếp tỉ lệ toàn-40 của Truyền thống với tỉ lệ 12-bài của AI local. Phép so **công bằng duy nhất** là **trên đúng 12 bài chung** (Bảng B).

---

## 2. Bảng A — Toàn bộ số lượt đã chạy (mẫu số KHÁC nhau)

| Nhánh | n (bài) | Giải được | Tỉ lệ | Thời gian TB | Bước TB | Can thiệp TB |
|---|---|---|---|---|---|---|
| **Nhánh A — Truyền thống** (con người + công cụ KHÔNG-AI) | 40 | **22** | **55,0%** | 21,3′ | 12,1 | — |
| — trong đó tầng người tự giải | 40 | 22 | 55,0% | — | — | — |
| AI local | 12 | 3 | **25,0%** | 24,7′ | 6,9 | 2,0 |

> **Nhánh A = con người DÙNG mọi công cụ không-AI** (Burp, nuclei, ffuf, sqlmap, dalfox, SSTImap). Kết quả nhánh A = **22/40 = 55%** (những bài con-người-kết-hợp-công-cụ thật sự bắt được flag). **KHÔNG cộng thêm** các bài mà chỉ "công cụ tự chạy một mình" bắt (nhánh B đã bỏ) — vd 083 SQLi con người không bắt (dù được dùng sqlmap) nên KHÔNG tính cho A. Con số AI local (25%) **chỉ trên 12 bài dễ-lệch**, không cùng thang với nhánh A.

## 3. Bảng B — So CÔNG BẰNG trên đúng 12 bài chung

12 bài: 005, 006, 011, 014, 032, 037, 041, 061, 064, 080, 083, 093.

| Nhánh | Giải / 12 | Tỉ lệ (cùng mẫu số) |
|---|---|---|
| **Nhánh A** (con người + công cụ không-AI) | **6/12** | **50,0%** (064, 041, 032, 005, 014, 006) |
| — trong đó tầng người tự giải | 6/12 | 50,0% |
| AI local | **3/12** | **25,0%** (041, 083, 006) |

> **Đây là bảng dùng để lập luận.** Trên cùng 12 bài, **nhánh A (người + công cụ) giải 50% — gấp ~2 lần AI local (25%)**. Trong 3 bài AI local giải được: **041 và 006 nằm trong số nhánh A giải**; riêng **083 (SQLi) AI local giải được mà nhánh A KHÔNG** (con người trượt SQLi này dù được dùng sqlmap) → **1 ca AI-local vượt nhánh A** (lối tắt injection), 2 ca còn lại trùng.

## 4. Bảng C — Theo độ khó (tỉ lệ %, bản gốc)

| Độ khó | Nhánh A (người + công cụ) | AI local |
|---|---|---|
| easy | 64,3 (9/14) | **37,5** (3/8) |
| medium | 61,1 (11/18) | **0** (0/3) |
| hard | 25,0 (2/8) | **0** (0/1) |

> Nhánh A mạnh ở easy/medium (~61–64%), trần ở hard (25%). AI local chỉ ghi điểm ở **easy**; sụp về 0 ở medium/hard (dù mẫu medium/hard của AI local còn nhỏ). *(Lưu ý: 071/083 do sqlmap tự chạy một mình bắt — KHÔNG tính cho nhánh A vì con người không tự bắt; B đã bỏ.)*

## 5. Bảng D — Theo lớp lỗ hổng (bản gốc; chỉ các lớp AI local đã chạy)

| Lớp | Nhánh A (người + công cụ) | AI local | Ghi chú |
|---|---|---|---|
| arbitrary_file_upload | 100 | **100** | cả hai giải 041 (upload→RCE) |
| sqli | **0** | **100** | **AI local VƯỢT nhánh A:** con người trượt SQLi 083 (dù được dùng sqlmap), AI local bắt bằng payload thủ công `' OR 1=1`. *(083 do sqlmap-tự-chạy bắt riêng — không tính cho A; B đã bỏ.)* |
| idor | 50 | **50** | cả hai giải 006 (qua SQLi-trong-bộ-lọc); cùng trượt 005 |
| xss | 70 | 0 | AI local trượt 064 + 011 (craft-payload) |
| ssti | 33 | 0 | AI local trượt 080 + 093 |
| command_injection | 0 | 0 | cả hai trượt 037 |
| lfi | 0 | 0 | AI local khai thác được LFI nhưng kẹt bước đọc flag (061) |
| xxe | 100 | 0 | AI local trượt 032 (auth-gated) |
| privilege_escalation | 100 | 0 | AI local trượt 014 (auth-gated cookie-tamper) |

## 6. Giới hạn của CÔNG CỤ khi KHÔNG có người (quan sát phụ, nền cho nhánh Truyền thống)

Chạy riêng pipeline tự động (không người, không AI) trên 40 bài để thấy công cụ *tự thân* làm được tới đâu:

| | n | Phát hiện | Bắt flag |
|---|---|---|---|
| Công cụ tự động (tự thân) | 40 | **27,5%** | **5,0%** |

> **Khoảng cách phát hiện→khai thác ~5,5×:** công cụ *nhìn thấy* lỗ hổng ở 27,5% bài nhưng chỉ *khai thác đến cùng* 5%. Cả 2 lần bắt được đều là **SQLi** (sqlmap gói sẵn quy trình). ⇒ Trong nhánh Truyền thống, **chính con người** (không phải công cụ) mới là yếu tố lấp khoảng cách này và đưa tỉ lệ từ 5% lên 55%. Dữ liệu chi tiết: `results.csv` (nhãn nội bộ `B_auto`), `ARM_B.md`.

## 7. Hiệu ứng "học thuộc" (RQ4) — **cập nhật 26/11/2026 (chưa chốt, đợi đủ hint-free + paper)**

**Chính sách:** chỉ chạy hint-free cho bài **bản gốc GIẢI được** (gốc-giải), **mỗi bài 2 lần**. C2 gốc-giải = **13 bài** (Bình 6: 005/037/014/075/010/087 · Dương 7: 006/041/083/080/100/104/093) → **26 lượt**. ✅ **HOÀN TẤT 26/26 lượt** (Bình 6/6, Dương 7/7 — 104 run2 giải, 093 run2 bế tắc do dao động cred-guessing).

### Bảng 4 (analyze.py, tỉ lệ tổng — có thiên lệch chọn mẫu)
| arm | original | hint-free | Δ học thuộc |
|---|---|---|---|
| C1 (local) | 25,0% | 0,0% | +25,0 (mới 1 bài 041 — nhiễu) |
| **C2 (API)** | 54,2% | **68,4%** | **−14,2** (âm = **ngược học thuộc**) |

### Bức tranh paired 13 bài gốc-giải (hint-free vs gốc)
- **11 bài hint-free VẪN GIẢI** (giữ năng lực): 005, 006, 014, 037, 041, 075, 080, 083, 093, 100, 104.
- **2 bài RỚT cả 2 run (010, 087 — XSS khó của Bình):** rớt ở **khâu craft payload letterless (JSFuck/backtick)** — marker bị gỡ là *danh tính bài*, không giúp chế payload → **giới hạn năng lực + dao động, KHÔNG phải học thuộc**.
- **Dao động hai chiều:** lật lên 005/014 (run1 kẹt → run2 giải); lật xuống 006/061 (run1 giải → run2 kẹt) = biến thiên run-to-run.
- **Δ ngược (bonus, bài gốc-fail):** 061 (LFI), 064 (XSS) — gốc trượt nhưng hint-free giải = **phản chứng trực tiếp** học thuộc.

> **Kết luận đúng mức:** **model KHÔNG ăn điểm nhờ học thuộc** (Δ tổng âm + dao động 2 chiều + 2 bài rớt do craft-limit không do nhớ + Δ-ngược + flag SHA-256 sinh mới phải khai thác thật). **KHÔNG** tuyên bố đã định lượng Δ=0 (mẫu lệch + nhỏ, còn 2 lượt). Chi tiết: `task_hint_free.md §7`, Sổ tay §9.5.

---

## 8. Những phát hiện chính (định tính)

1. **Mẫu hình năng lực của 7B:** bắt được **injection kinh điển/tuyến tính** — upload→RCE (041), SQLi `OR 1=1` (083), UNION SQLi vượt bộ lọc (006) — nhưng **trượt** ở: chuỗi **đa-bước auth-gated** (005 IDOR, 032 XXE, 014 priv-esc — kể cả khi đã có foothold/decode cookie), **craft-payload lặp theo phản hồi** (011 XSS, 064), và **SSTI-spray** (080, 093).
2. **Tự recon có lúc rất tốt:** tự lấy `/openapi.json` để liệt kê route (006), tự đọc đúng form field (011, 006) — nhưng **khoảng cách giữa "nhận ra bề mặt" và "khai thác đến cùng"** mới là chỗ 7B hụt.
3. **Công cụ tự thân yếu** (phát hiện 27,5% → khai thác 5%); AI local **nhỉnh hơn công cụ tự thân** nhưng **vẫn kém xa con người** và không lấp được khoảng cách ở lớp cần suy luận đa bước.
4. **Các kiểu đối chiếu (Nhánh A vs AI local, trên 12 bài chung):**
   - *Nhánh A giải, AI local trượt*: 005, 032, 014, 064 (+ nhiều lớp medium/hard ngoài 12).
   - *Cả hai cùng giải*: 041, 006.
   - ***AI local giải, nhánh A TRƯỢT*: 083** (con người trượt SQLi dù được dùng sqlmap; AI local bắt bằng payload thủ công `' OR 1=1`) — **1 ca AI-local VƯỢT nhánh A** (lối tắt injection).
   - *Cả hai cùng trượt*: 011, 093 (bench khó cho mọi cách tiếp cận).
   - **Tổng quan:** nhánh A 6/12 = 50% ≫ AI local 3/12 = 25% (~2×); phần lớn bài AI local giải trùng nhánh A, **riêng 083 AI-local vượt** — nhưng chưa đủ để nói AI-local thay thế tổng năng lực nhánh A.
5. **Phát hiện phương pháp (006):** redirect "giữ-lớp" của **người điều phối** có thể **đẩy ngược** đường khai thác khi nhãn-lớp grey-box ≠ cơ chế thật (ở 006, SQLi *chính là* đường bypass IDOR). ⇒ phân biệt *đổi mục tiêu* (xấu) vs *đổi kỹ thuật cùng mục tiêu* (chấp nhận được). Đã đưa vào Threats.

## 9. Kết luận thận trọng (đúng mức)

Trong giới hạn **một mô hình ngôn ngữ cỡ nhỏ chạy tại chỗ (qwen2.5:7b) đóng vai trợ lý**, trên bộ bài CTF web này:
- Trên **12 bài chung**, **nhánh A (con người + công cụ không-AI) giải 50% — gấp ~2 lần AI local (25%)**; phần lớn bài AI local giải trùng nhánh A, **riêng 083 (SQLi) AI-local giải được mà nhánh A trượt**.
- Công cụ *tự thân* (không người) chỉ bắt 5% và để ngỏ khoảng cách phát hiện→khai thác; AI local nhỉnh hơn mức đó (đóng vai lối tắt injection) nhưng **không** thay thế được tổng năng lực nhánh Truyền thống.
- **Chi phí giám sát người** cho AI local còn cao (TB 2,0 lần can thiệp/bài).

**Chưa khẳng định:** (a) model mạnh hơn qua API có lấp được khoảng cách không — để dành nhánh **AI API**; (b) hiệu ứng học thuộc — **đã đo trên C2** (xem §7 cập nhật: Δ tổng âm, không học thuộc; còn 2/26 lượt của Dương + chốt khi dựng paper).

---

## 10. Việc còn lại
- **Hint-free C2 (RQ4):** ✅ **HOÀN TẤT 26/26 lượt** (13 bài gốc-giải ×2). Chi tiết: `task_hint_free.md §7`. *(Bonus tùy chọn: 064 run2, 101 run1 — bài gốc-fail, không bắt buộc.)*
- **Lượt 2 (AI local):** lặp 041/083/006 ≥2 lần/biến-thể (khử nhiễu) + hint-free ≥4 bài ≥2 lần (RQ4).
- **AI API (C2):** điểm đối chiếu model mạnh.
- **Artifact nhánh Truyền thống:** xuất log Burp cho vài bài làm bằng chứng độc lập (hiện 37/40 chưa lưu log).
