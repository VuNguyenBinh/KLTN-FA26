# Visual design system: phong cách "Simple Style Thesis Defense" đổi sang tone cybersecurity

Tài liệu này rút ngôn ngữ thiết kế từ template Slidesgo "Simple Style Thesis Defense" (24 slide mẫu) và đặc tả lại bằng bảng màu cybersecurity xanh, để Builder dựng deck KLTN bằng python-pptx. Bố cục và motif giữ nguyên như template, chỉ đổi màu và tiết chế trang trí ở slide dữ liệu. Phần đặc tả layout thay cho bộ navy/amber trước đây trong `14_slide_design_spec.md` ở mặt hình ảnh; nội dung từng slide vẫn theo spec 14.

Số liệu đo từ template (python-pptx, khổ gốc **10 x 5.625 in**). Mọi tọa độ trong tài liệu này đã quy đổi sang khổ **13.333 x 7.5 in** (nhân 1.3333). Tên màu và font lấy từ run, shape fill và slide XML thật, không lấy từ `theme1.xml` (theme1 chỉ ghi Arial và màu trắng).

## 0. Điều chỉnh nhận định ban đầu

Template không dùng font condensed. Heading là **Montserrat ExtraBold** (chữ hoa, căn trái hoặc căn giữa tùy slide), body là **Montserrat Medium**. Master có khai báo Bebas Neue nhưng không slide nào dùng. Vì vậy cảm giác "đậm, dày" đến từ độ nặng ExtraBold và chữ hoa, không phải từ chiều ngang hẹp. Builder dùng Montserrat, không cần Oswald hay Archivo.

Nền của template là màu cream phẳng có vân giấy rất nhẹ ở dạng ảnh nền. Bản cyber dùng nền phẳng, không dựng vân giấy.

## 1. Bảng màu cyber

### 1.1 Màu chính thức

| Token | Hex | Vai trò |
|---|---|---|
| bg | `#F2F5F6` | Nền mọi slide (sáng, cool, thoáng) |
| ink (heading) | `#0E3B43` | Heading, số mục, chữ trên nền teal |
| teal (accent chính) | `#15B8A6` | Hình tròn đặc, khung vuông viền rỗng đậm, đường kẻ chính, thanh tiến độ phần đạt |
| teal-text | `#0E8F81` | Từ khóa nhấn trong chữ lớn (từ 24pt trở lên), tiêu đề phụ nhấn màu |
| steel (accent phụ) | `#2E6E8E` | Viền khung ngoài slide divider, blob góc, đường nối phụ, circle phụ |
| tint | `#CDE7E1` | Khung vuông nhạt đặt nền, blob nhạt, ô card nền |
| tint-deep | `#B5D8D3` | Cạnh trong của khung nhạt (tạo cảm giác khung dày, nổi nhẹ) |
| body | `#2E3B43` | Chữ thân, caption, footer |
| track | `#0E3B43` | Thanh nền của progress bar (như DARK_1 trong template) |
| white | `#FFFFFF` | Chữ/biểu tượng trên steel, chữ overlay trên ảnh |

### 1.2 Bảng ánh xạ từ template gốc

| Vai trò | Template gốc | Hex gốc | Cyber mới | Hex mới |
|---|---|---|---|---|
| Nền slide | cream | `#E3DAC5` | bg | `#F2F5F6` |
| Khung vuông nền, ô card | beige | `#D4CAB7` | tint | `#CDE7E1` |
| Heading, số mục, body đậm | xanh rêu | `#334436` | ink | `#0E3B43` |
| Accent chính (hình tròn, khung đậm, từ khóa) | cam | `#EA5430` | teal | `#15B8A6` |
| Accent phụ (viền divider, blob, vòng tròn) | vàng mustard | `#DFAA28` | steel | `#2E6E8E` |
| Accent xanh dương (khung viền slide 12, đường nối slide 18) | blue | `#2C4EB8` | steel | `#2E6E8E` |
| Thanh nền progress bar | DARK_1 xanh rêu | `#334436` | track | `#0E3B43` |
| Body | xanh rêu | `#334436` | body | `#2E3B43` |

Template có hai biến thể màu viền ngoài slide: mustard (slide 5) và blue (slide 12). Cyber gộp cả hai về steel.

### 1.3 Quy tắc tương phản (đã tính)

Teal `#15B8A6` trên nền bg chỉ đạt khoảng 2.3:1, và chữ trắng trên teal khoảng 2.5:1, nên **không dùng teal làm màu chữ thân và không đặt chữ trắng trên teal**. Quy tắc:

- Chữ trên hình tròn teal (số 01, 02, ký hiệu): dùng ink `#0E3B43` (khoảng 4.7:1). Biểu tượng line-art trắng trong hình tròn teal chỉ là trang trí, không mang thông tin.
- Từ khóa nhấn màu trong heading: dùng teal-text `#0E8F81` (khoảng 3.6:1), chỉ cho cỡ chữ từ 24pt trở lên.
- Chữ trắng chỉ đặt trên steel `#2E6E8E` (khoảng 5.6:1) hoặc trên ảnh có overlay tối.
- Chữ body trên nền tint `#CDE7E1`: dùng ink hoặc body, không dùng teal.

## 2. Font

| Vai trò | Font | Ghi chú |
|---|---|---|
| Heading, số lớn, nhãn card, chỉ số | **Montserrat ExtraBold** | Luôn chữ HOA khi là heading ngắn |
| Body, caption, footer | **Montserrat Medium** | Chữ thường, căn trái (hoặc giữa trong card icon) |
| Thay thế nếu máy không có Montserrat | Arial (bold cho heading) | Montserrat có Vietnamese subset, nên cài font thay vì thay thế |

Bảng cỡ chữ. Cột "template" là pt trên khổ 10in gốc (đã đo hoặc đọc từ master); cột "khuyến nghị" là pt dùng trên khổ 13.333in cho deck học thuật, giảm nhẹ so với mức nhân tỷ lệ (nhân tỷ lệ sẽ ra 37, 27, 19 nhưng tiếng Việt dài hơn tiếng Anh).

| Cấp | Template (10in) | Khuyến nghị (13.333in) | Màu | Ghi chú |
|---|---|---|---|---|
| Title bìa | 44 | 48 | ink | HOA, căn trái, tối đa 3 dòng |
| Số section (01, 02) | 60 | 72 | ink (divider) hoặc teal-text (agenda: 36) | ExtraBold, căn giữa trên divider |
| Section title | 36 | 40 | teal-text | HOA, ExtraBold |
| Action title (tiêu đề slide nội dung) | 28 | 28 đến 30 | ink | Câu khẳng định đầy đủ, tối đa 2 dòng, 1.05 line spacing; template căn giữa, deck này căn trái (xem mục 4) |
| Nhãn card / tiêu đề phụ | 20 | 20 | ink hoặc teal-text | ExtraBold HOA |
| Chỉ số lớn (20%, 13/24) | 30 | 36 | ink, số then chốt teal-text | ExtraBold |
| Body | 14 | 16 đến 18 | body | Medium, line spacing 1.15; không xuống dưới 14 |
| Caption, nguồn biểu đồ | 11 | 12 | body | Medium |
| Footer, số trang | không có trong template | 10 | body, độ mờ 70% (hoặc `#5B6A72`) | Xem mục 4 |

## 3. Motif trang trí (tọa độ inch, khổ 13.333 x 7.5)

Tọa độ đo trực tiếp từ shape (python-pptx) hoặc từ ảnh render rồi quy đổi. Gốc (0,0) ở góc trên trái. Shape tràn ngoài khung slide được phép (template cũng tràn); Builder đặt `left/top` âm hoặc vượt rồi để PowerPoint cắt khi trình chiếu, hoặc dùng picture crop nếu cần xuất PDF sạch.

### M1. Hình tròn đặc (solid circle)

Hình tròn đơn màu teal, không viền, không bóng.

- Lớn (bìa, agenda): đường kính 2.2 đến 2.45 in. Bìa: `left 8.20, top 3.63, d 2.44`. Agenda: `left 1.07, top 4.08, d 2.18`.
- Vừa (icon-circle ở slide 2 cột): d 1.32, ví dụ `left 1.05, top 2.16` và `left 3.11, ...` theo từng cột.
- Nhỏ (đánh số, nút): d 1.12 (nút số 01, 02), d 1.04 (hình tròn nền ô số ở slide 17, tô tint thay vì teal).
- Nút số: chữ ExtraBold 30 đến 36pt màu ink căn giữa trong hình tròn, `d 1.12`.

### M2. Khung vuông viền rỗng (square frame)

Có hai loại, luôn đi theo cặp hoặc chồng lên nhau.

- **Khung đậm (teal)**: nét dày 0.31 in, chỉ gồm hai cạnh vuông góc (chữ L) hoặc ba cạnh, không khép kín hẳn; một phần tràn ra ngoài mép slide. Bìa: cạnh dọc `left 9.26, top 1.11, w 0.31, h 5.82`, cạnh ngang trên `left 9.26, top 1.11, w 4.07+ (tràn phải), h 0.31`, cạnh ngang dưới `left 9.26, top 6.62, w 4.07+, h 0.31`. Hình tròn M1 cắt ngang cạnh dọc để tạo motif tròn trên đường kẻ.
- **Khung nhạt (tint)**: khung vuông nét dày 0.55 đến 0.6 in, màu tint `#CDE7E1`, cạnh trong tô tint-deep `#B5D8D3` mảnh 0.05 in để có cảm giác khung gỗ phẳng. Bìa: `left 11.32, top 2.21, w 2.9 (tràn phải), h 3.7`. Agenda: khung lồng hai lớp ở góc dưới trái, lớp ngoài `left 0.31, top 3.56, w 3.7, h 3.95 (tràn xuống)`, lớp trong thụt vào 0.5 in.
- Góc "bracket" nhỏ: một chữ L teal đặt ở góc trên phải, `left 11.75, top 0, w 1.58, h 1.4`, nét 0.35 in (slide agenda); hoặc ở góc dưới phải `left 10.3, top 6.2, w 3.03, h 1.3` (slide có hình sơ đồ, đổi sang steel).

### M3. Tròn + đường kẻ + vuông (motif ký hiệu của template)

Một đường kẻ dày (0.31 in) chạy dọc hoặc ngang, một hình tròn đặc đè lên đường kẻ, kết thúc bằng một góc vuông tạo hình chữ L.

- Bìa: tròn `d 2.44` tại `(8.20, 3.63)` đè lên cạnh dọc của khung đậm M2 (x 9.26 đến 9.57).
- Slide ảnh lớn (L6): cạnh dọc `left 8.83, top 3.84, w 0.31, h 3.66 (tới đáy)`; cạnh ngang `left 8.83, top 3.84, w 4.5 (tới mép phải), h 0.31`; tròn `d 1.78` tâm tại `(8.98, 6.05)`.
- Góc trên phải slide 2 cột: cạnh dọc `left 11.5, top 0, w 0.31, h 2.9`, tròn `d 1.32` tại `(11.84, 0.40)`, cạnh ngang `left 11.5, top 2.6, w 1.83, h 0.31`; kèm khung nhạt M2 lùi sau 0.5 in.

### M4. Blob hữu cơ ở góc

Đường cong mềm dạng "nhỏ giọt" hoặc "sóng", tô steel (divider) hoặc tint (slide dữ liệu). Python-pptx không vẽ được freeform cong tự nhiên; Builder dựng bằng `build_freeform` với đa giác đủ nhiều điểm (bezier lấy mẫu 40 điểm), hoặc ghép 3 đến 4 hình elip/tròn chồng nhau thành blob.

- Blob trên (divider): `left 7.97, top 0.05, w 5.17, h 1.99`, hai gờ tròn bên dưới như giọt nước. Steel `#2E6E8E`.
- Blob dưới (slide ảnh + chữ): `left 7.84, top 5.87, w 5.85, h 2.25`, sóng hai đỉnh. Steel.
- Blob góc trên phải (slide 2 cột): `left 12.3, top -2.7, w 5.4, h 5.8`, teal, chỉ lộ một góc; dùng tối đa một blob mỗi slide.
- Blob tint trên slide dữ liệu: `left 11.6, top -1.4, w 3.4, h 2.8`, màu tint, không dùng teal đậm.

### M5. Ảnh cắt hình tròn (circular photo)

Ảnh vuông cắt theo elip (python-pptx: `pic.auto_shape_type = MSO_SHAPE.OVAL`, cắt crop sao cho tâm chủ thể giữa khung). Template dùng blob tròn hơi méo, bản cyber dùng tròn chuẩn.

- Divider: `left 7.23, top 1.11, d 5.2` (template 5.19 x 5.28).
- Slide ảnh + chữ (L3): `left 6.89, top 0.76, d 5.9`.
- Cạnh ảnh có thể có một hình tròn steel `d 1.6` ở góc trên phải nửa nằm sau ảnh: `left 10.75, top 0.8` (sau ảnh theo z-order).

### M6. Viền khung ngoài slide (frame border)

Chỉ dùng ở divider và slide 3 cột có icon. Nền slide bg, viền ngoài steel dày 0.31 in ở cả bốn cạnh: hình chữ nhật steel full-slide ở dưới, hình chữ nhật bg đè lên với `left 0.31, top 0.31, w 12.71, h 6.88`.

### M7. Thanh và đường kẻ

- Thanh tiến độ (progress bar): track `#0E3B43`, cao 0.32 in, bo góc 0; phần đạt tô teal, cùng `top`, chiều rộng theo tỷ lệ. Ví dụ track dài 3.12 in: `left 2.40`, phần đạt 1.09 in.
- Đường nối ngang giữa các hình tròn (timeline 3 bước): `left` bằng mép phải hình tròn trước, `top` bằng tâm hình tròn, nét 0.04 in steel.
- Đường chia dọc hai cột (so sánh): `left 6.67, top 1.5, h 5.3`, nét 0.03 in tint-deep.
- Sơ đồ phân cấp: đường nối steel 0.04 in, góc vuông (không cong), nút là hình chữ nhật tint không viền (`h 1.5`, `w 3.45`).
- Thanh nhấn dưới action title (tùy chọn, không có trong template): `left 1.05, top 1.62, w 0.9, h 0.07`, teal. Chỉ dùng nếu title dài một dòng.

## 4. Đặc tả 9 layout master

Quy ước chung: lề trái/phải 1.05 in, vùng nội dung `x 1.05 đến 12.28` (rộng 11.23), `y 1.7 đến 6.6`. Action title `left 1.05, top 0.6, w 11.23, h 1.0`, căn trái (template căn giữa; deck học thuật căn trái cho đọc câu khẳng định dài, nhưng L2 và L5 có thể căn giữa nếu title ngắn). Footer: nhãn deck bên trái `left 1.05, top 7.0, 10pt` và số trang bên phải `left 11.9, top 7.0`, màu `#5B6A72`; ẩn footer trên L0, L1, L6.

### L0. Title (bìa)

Tham chiếu template slide 1.

- Title: `left 1.05, top 1.39, w 7.72, h 2.48`, Montserrat ExtraBold 48pt, ink, HOA, căn trái, tối đa 3 dòng.
- Subtitle: `left 1.05, top 4.23, w 5.44, h 1.16`, Montserrat Medium 20pt, body (tên đề tài tiếng Việt, tác giả, GVHD, ngày).
- Trang trí: M3 (khung đậm teal + hình tròn teal) ở nửa phải như tọa độ mục M3 bìa; M2 khung nhạt tint tràn mép phải. Không ảnh.
- Footer: không.

### L1. Section divider có số lớn

Tham chiếu template slide 5 (số 01, tiêu đề, ảnh tròn, viền mustard) và slide 9 (không ảnh).

- Viền ngoài M6 steel; nền bg bên trong.
- Số: `left 1.04, top 1.95, w 6.08, h 1.2`, Montserrat ExtraBold 72pt, ink, căn giữa trong cột trái.
- Tiêu đề section: `left 1.04, top 3.19, w 6.08, h 1.2`, 40pt, teal-text, HOA, căn giữa.
- Subtitle: `left 1.04, top 4.57, w 6.08, h 1.04`, 18pt, body, căn giữa, 1 đến 2 dòng.
- Trang trí: M1 tròn steel `d 2.16` tại `(0.84, 0.64)`; M4 blob trên steel; M5 ảnh tròn ở bên phải (nếu có ảnh, mục 6); nếu không có ảnh, thay bằng M3 theo kiểu bìa thu nhỏ (khung teal + tròn teal) ở nửa phải, `d 3.2`.
- Footer: không.

### L2. Agenda

Tham chiếu template slide 3 (lưới 2 x 2, số cam, nhãn, mô tả) và slide 4 (lưới 3 cột).

- Title (nếu có "NỘI DUNG"): bỏ, để số và nhãn là tiêu đề. Lưới 2 cột x 3 hàng (6 mục) hoặc 2 x 2.
- Cột trái `left 4.48`, cột phải `left 8.39`, w 3.89. Hàng 1: số `top 0.91` (h 0.87), nhãn `top 1.77` (h 0.77), mô tả `top 2.63` (h 0.71). Hàng 2: số `top 3.71`, nhãn `top 4.56`, mô tả `top 5.43`. Hàng thứ 3 (nếu 6 mục) rút khoảng cách còn 1.7 in mỗi hàng.
- Số: ExtraBold 36pt teal-text; nhãn: 20pt ink HOA; mô tả: 14pt body.
- Trang trí: M2 khung nhạt lồng hai lớp ở góc trái dưới + M1 tròn teal `d 2.18` đè giữa khung (như tọa độ M1, M2); M2 bracket teal ở góc trên phải. Cột trái (x dưới 4.2) dành cho trang trí, không đặt chữ.
- Footer: có.

### L3. Nội dung + ảnh/callout

Tham chiếu template slide 6 và 11 (heading lớn trái + ảnh tròn phải).

- Action title: `left 1.05, top 0.99, w 5.6, h 2.0`, 28 đến 32pt, ink, căn trái (cho phép 3 dòng).
- Vùng nội dung trái: `left 1.05, top 3.2, w 5.4, h 3.0`, body 16 đến 18pt, tối đa 4 gạch đầu dòng hoặc 5 dòng chữ; mỗi ý có câu chốt in đậm.
- Bên phải (`x từ 6.89`): M5 ảnh tròn `d 5.9`, hoặc **callout card**: hình chữ nhật tint `left 7.2, top 1.4, w 5.1, h 4.6`, bên trong con số then chốt 36pt teal-text và 2 đến 3 dòng giải thích.
- Trang trí: M4 blob steel dưới phải (chỉ khi có ảnh tròn), M2 khung nhạt góc dưới trái `left 0, top 5.83, w 4.03, h 1.67`.
- Footer: có.

### L4. Chart trái + diễn giải phải

Không có mẫu chart trong template; áp phong cách bằng cách dùng khung và lề của slide 16/17. Slide dữ liệu: **tiết chế trang trí**.

- Action title: `left 1.05, top 0.6, w 11.23, h 1.0`, 28pt, căn trái (câu kết luận của biểu đồ).
- Chart (ảnh sẵn có trong `paper/figures/`): `left 1.05, top 1.8, w 7.2, h 4.7`, nền bg, không viền.
- Cột diễn giải: `left 8.75, top 1.8, w 3.53, h 4.7`; trên cùng một chỉ số lớn 36pt (teal-text), tiếp là 2 đến 3 gạch đầu dòng 16pt, cuối là một câu chốt in đậm. Đường chia dọc mảnh M7 tint-deep giữa chart và cột phải tại `x 8.5`.
- Caption nguồn: `left 1.05, top 6.55, 12pt`.
- Trang trí: chỉ một bracket teal nhỏ ở góc trên phải (`left 12.2, top 0, w 1.13, h 0.9`), không blob, không khung nhạt.
- Footer: có.

### L5. Two-up so sánh

Tham chiếu template slide 16 (2 cột, hình tròn icon, tiêu đề phụ, đoạn văn).

- Action title: căn giữa hoặc trái, `top 0.6`.
- Hai cột: cột 1 `left 1.05, w 5.4`; cột 2 `left 7.0, w 5.4`. Mỗi cột: hình tròn icon `d 1.2` (teal; nếu không có icon thì để số 1, 2 chữ ink), nhãn 20pt ink HOA `top 3.2`, đoạn văn 16pt body `top 3.8, h 2.6`, căn giữa.
- Cho so sánh C1/C2/Người: dùng 3 cột `w 3.5` cách nhau 0.37 in, tròn `d 1.0`, giữ cấu trúc y hệt.
- Kết bằng một dải chốt tint: `left 1.05, top 6.35, w 11.23, h 0.55`, câu kết 16pt ink đậm, nếu có.
- Trang trí: M3 góc trên phải (tròn + đường kẻ + vuông) và M2 nhạt góc dưới trái; có thể bỏ nếu cột dày chữ.
- Footer: có.

### L6. Ảnh lớn + tiêu đề overlay

Tham chiếu template slide 8.

- Ảnh full-bleed `left 0, top 0, w 13.333, h 7.5`. Nếu không có ảnh, thay bằng nền steel `#2E6E8E` kèm M2 khung nhạt.
- Tiêu đề overlay: `left 6.2, top 0.79, w 6.08, h 3.29`, 44pt, trắng, HOA, căn phải; nếu ảnh sáng, phủ lớp ink 45% độ trong suốt để đảm bảo tương phản.
- Trang trí: M3 góc dưới phải đúng tọa độ ở mục M3 (cạnh dọc 8.83, cạnh ngang tới mép phải, tròn `d 1.78`); M2 khung nhạt góc trên trái `left -0.4, top 0.5, w 2.1, h 3.1`.
- Footer: không.

### L7. Bảng

Không có trong template; dùng ngôn ngữ của slide 18 (ô nền tint, chữ ink đậm) và slide 21 (lưới).

- Action title: `top 0.6`, 28pt căn trái.
- Bảng: `left 1.05, top 1.8, w 11.23`, hàng tiêu đề nền ink `#0E3B43` chữ trắng ExtraBold 14pt HOA; hàng thân luân phiên bg và tint `#CDE7E1`, chữ body 14pt (không nhỏ hơn 12 với bảng nhiều cột); ô số: căn phải, ExtraBold; ô nổi bật (kết quả cao nhất): chữ teal-text.
- Viền ngang mảnh 0.01 in tint-deep, không viền dọc.
- Trang trí: không (hoặc một bracket teal 1.1 x 0.9 ở góc trên phải).
- Footer: có.

### L8. References

- Title "TÀI LIỆU THAM KHẢO": `left 1.05, top 0.6`, 32pt ink.
- Danh sách: hai cột chữ, mỗi cột `w 5.4`, 12pt body, line spacing 1.1, đánh số `[1]` bằng ExtraBold teal-text.
- Trang trí: M2 khung nhạt góc dưới phải `left 11.0, top 5.4, w 2.5, h 2.5`; không blob.
- Footer: có.

## 5. Ghi chú cho deck dữ liệu học thuật

Template gốc thiên về trình bày truyền cảm hứng (nhiều ảnh, nhiều hình tròn). Deck KLTN là deck dữ liệu có biểu đồ, bảng và p-value, nên mật độ trang trí phải thấp hơn template.

- Slide có chart hoặc bảng (L4, L7): tối đa một motif nhỏ, không blob, không khung nhạt lồng, không ảnh tròn. Nhường vùng nội dung cho số liệu.
- Slide khung (L0, L1, L2, L3, L6): được dùng đủ motif như mô tả. Một deck 27 slide chỉ nên có khoảng 5 đến 6 slide ở nhóm này.
- Mỗi slide chỉ một accent chính (teal) và một accent phụ (steel); không trộn teal đậm và steel trong cùng một nhóm phần tử ngang hàng.
- Không đặt chữ lên blob hoặc lên hình tròn ảnh; chữ trên hình tròn chỉ là số ngắn.
- Biểu đồ giữ nguyên ảnh sẵn có (nhãn tiếng Anh), nền ảnh nên là trắng hoặc trong suốt để hòa với nền bg; không vẽ lại chart.

## 6. Ảnh và nơi cần ảnh

Ảnh cắt tròn (M5) và ảnh full-bleed (L6) cần ảnh thật. Template dùng ảnh người (sinh viên, nghiên cứu sinh) mà deck này không có sẵn. Vị trí cần ảnh:

| Layout | Vị trí | Kích thước |
|---|---|---|
| L1 (divider) | ảnh tròn bên phải | d 5.2 in |
| L3 (nội dung + ảnh) | ảnh tròn bên phải | d 5.9 in |
| L6 (ảnh lớn) | nền full-bleed | 13.333 x 7.5 |

Deck này có thể bỏ hoàn toàn ảnh người. Thay thế theo thứ tự ưu tiên: (1) ảnh minh họa kỹ thuật thật của đề tài (ảnh chụp console NoleAI, sơ đồ kiến trúc, ảnh trace) cắt tròn; (2) motif hình học ở L1 (khung teal + hình tròn teal cỡ lớn, theo mục M3) và callout card ở L3; (3) nền steel kèm khung nhạt ở L6. Không dùng ảnh stock người nếu không liên quan nội dung, vì ảnh vô nghĩa làm lệch tính nghiêm túc của một đề tài về bảo mật. Dù chọn cách nào, cấu trúc tọa độ giữ nguyên để người dùng có thể thay ảnh sau trong PowerPoint.

## 7. Ghi chú kỹ thuật cho Builder

- Quy ước dự án: gán shape-ID duy nhất khi sửa pptx bằng python-pptx (tránh PowerPoint "repair" xoá nội dung); không làm mất chỉnh sửa tay của người dùng trong `KTLN_slide.pptx`; nhãn chart và tiêu đề biểu đồ bằng tiếng Anh; văn phong liền mạch, không ký tự mũi tên, mỗi ý một câu chốt rõ.
- Template nguồn: `Slide/Simple Style Thesis Defense _ by Slidesgo.pptx`; font cần cài trên máy dựng và máy trình chiếu: Montserrat ExtraBold và Montserrat Medium.
- Thứ tự z (dưới lên): nền bg, khung nhạt M2, blob M4, ảnh M5, đường kẻ + tròn M3, chữ.
- Chỉ số lớn, số mục và nhãn card nên dùng ExtraBold; mọi chữ còn lại dùng Medium, tránh Regular/Light để giữ độ đậm của template.
