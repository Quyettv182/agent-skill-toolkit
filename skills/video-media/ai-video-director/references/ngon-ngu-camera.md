# Ngôn ngữ camera — cinematic direction cho video AI sinh

> Nguồn: sub-skill `cinematic-direction` của svenkatreddy/
> universal-video-skills (MIT, ghi công "Smarty") — SKILL.md +
> `camera-language.md` + `lighting-and-color.md` +
> `style-lenses.md`, viết lại tiếng Việt, giữ bảng thuật ngữ gốc.
> Chương này cấp từ vựng; câu prompt hoàn chỉnh nằm ở
> `prompt-craft.md`.

## 0. Vì sao cần chương này

Model sinh video biết mọi thứ *trông như thế nào*; nó không tự
biết một *cảnh quay* là gì trừ khi bạn nói. "Một người đàn ông
trong quán cà phê" cho ra một người đàn ông trong quán cà phê.
"Low-angle medium shot (trung cảnh góc thấp), slow push in (đẩy
máy vào chậm), người đàn ông trong quán cà phê, đèn đường sodium
hắt qua rèm lá sách" cho ra điện ảnh. Khác biệt nằm toàn bộ ở từ
vựng đạo diễn.

Chương này là bộ từ vựng đó, tổ chức theo cách một DP (director
of photography — đạo diễn hình ảnh) tư duy: máy trước, ánh sáng
sau, phong cách tổng thể cuối.

## 1. Quy trình bốn bước

1. **Chọn cảnh quay.** Cỡ cảnh + góc máy + chuyển động từ mục 2.
   Mỗi loại đúng một lựa chọn, nói rõ ràng. Máy không chuyển
   động thì viết "locked off" (khoá máy) — đứng yên cũng là một
   quyết định.
2. **Thắp sáng.** Giờ trong ngày, nguồn sáng, chất lượng ánh
   sáng từ mục 3. Ánh sáng làm được cho chữ "cinematic" (điện
   ảnh) nhiều hơn bất kỳ lựa chọn đơn lẻ nào khác.
3. **Đặt phong cách.** Một style lens (thấu kính phong cách —
   xem mục 4): một loại phim, một thời kỳ, một ngữ pháp đạo
   diễn, nói bằng token cụ thể chứ không phải tính từ. Một
   thấu kính cho cả dự án, dùng nhất quán.
4. **Viết vào brief.** Ô camera và ô ánh sáng trong ngữ pháp
   shot-brief (`prompt-craft.md` mục 1) là nơi bộ từ vựng này
   sống. Chương này cấp chữ; prompt craft cấp câu.

## 2. Ngôn ngữ camera (camera language)

Ba quyết định cho mỗi cảnh: to cỡ nào, từ đâu, và có chuyển
động không. Nói đủ cả ba.

### 2.1 Cỡ cảnh (framing — khung hình chứa bao nhiêu)

| Thuật ngữ gốc | Nghĩa | Khi nào dùng |
|---|---|---|
| Extreme wide / establishing | Toàn cảnh cực rộng: nơi chốn là chính, người nhỏ bên trong | Mở cảnh, cho thấy quy mô |
| Wide / full | Toàn thân, có khoảng để di chuyển | Hành động và dàn dựng động tác sống ở đây |
| Medium | Từ thắt lưng trở lên | Cỡ cảnh lao động chính: thoại, tương tác, cử chỉ đọc được |
| Medium close-up | Từ ngực trở lên | Chú ý thu vào khuôn mặt mà chưa mất cơ thể |
| Close-up | Mặt lấp khung | Cảm xúc, khoảnh khắc nhận ra, chi tiết. Phải biết tiêu: video toàn close-up là video không còn chỗ để đi |
| Extreme close-up | Một con mắt, một bàn tay, một chiếc chìa đang xoay | Dấu chấm câu, không phải văn xuôi |
| Insert | Vật thể quan trọng: lá thư, con dao, tấm vé | Khi vật là thông tin của cảnh |
| Over-the-shoulder | Qua vai: thoại có địa lý — thấy người đối thoại và vị trí mọi người | Cảnh đối thoại hai người |

### 2.2 Góc máy (angle — máy đặt ở đâu so với chủ thể)

| Thuật ngữ gốc | Nghĩa và hiệu ứng |
|---|---|
| Eye level | Ngang tầm mắt. Trung tính — chọn có chủ đích, không chọn vì mặc định |
| Low angle | Góc thấp: quyền lực, đe doạ, choáng ngợp; chủ thể vươn lên trên người xem |
| High angle | Góc cao: dễ tổn thương, nhỏ bé; chủ thể thu lại |
| Bird's eye / top-down | Từ trên thẳng xuống: hoạ tiết, bố cục, sự tách bạch như mắt trời |
| Dutch / canted | Khung nghiêng: bất an. Một chút đi rất xa; nhiều thì trông như lỗi |
| POV | Điểm nhìn của nhân vật: người xem *là* nhân vật. Mạnh cho nhập vai nhưng khó giữ — model trôi khỏi POV rất nhanh |

### 2.3 Chuyển động máy (movement — đúng một chuyển động)

| Thuật ngữ gốc | Nghĩa và hiệu ứng |
|---|---|
| Locked off / static | Máy không động. Nói tường minh. Sự đứng yên để diễn xuất và ánh sáng gánh cảnh |
| Push in (dolly in) | Đẩy máy về phía chủ thể: khoảnh khắc nhận ra, thân mật, sợ hãi. Chậm |
| Pull back (dolly out) | Lùi máy ra xa: cô lập, hé lộ bối cảnh |
| Track / dolly alongside | Máy đi cùng chủ thể: nhịp độ và truy đuổi |
| Pan | Xoay ngang từ một điểm cố định: theo hành động hoặc hé lộ không gian |
| Tilt | Xoay dọc lên/xuống: hé lộ chiều cao, hoặc một khuôn mặt sau đôi chân |
| Crane / jib | Chuyển động dọc quét rộng: mở đầu, kết thúc, sự hoành tráng |
| Orbit | Quay vòng quanh chủ thể: cường độ, săm soi, cảm giác thời gian đông cứng |
| Handheld | Cầm tay: rung con người, khẩn cấp kiểu tài liệu. Viết "subtle handheld" (cầm tay nhẹ) — thiếu từ "subtle" là model làm quá tay |
| Whip pan / crash zoom | Chuyển động giật nhanh: chuyển cảnh và dấu chấm câu. Dùng *giữa* các nhịp, không dùng trong nhịp |

### 2.4 Ống kính và độ sâu (lens and depth — chất liệu của hình)

- **Tiêu cự 35mm / 50mm / 85mm.** Nói một con số tiêu cự; model
  bắt tín hiệu theo con số. Tiêu cự ngắn = nhiều không gian và
  méo hơn; tiêu cự dài = nén không gian và thân mật hơn.
- **Shallow depth of field / f/1.8** (độ sâu trường nông —
  chủ thể nét, thế giới tan ra sau). Công tắc "cinematic" nhanh
  nhất hiện có.
- **Deep focus** (nét sâu): mọi thứ đều nét. Cho cảnh bày biện
  nhiều chi tiết trong khung.
- **Anamorphic** (ống kính biến dạng): vệt sáng ngang, bokeh
  (vùng ngoài nét) hình bầu dục. Ngữ pháp điện ảnh tức thì —
  chỉ dùng khi bạn thật sự muốn cả dự án trông như vậy.

### 2.5 Viết dòng camera

`Camera: low-angle medium shot, slow push in, 35mm, shallow depth of field.`

Bốn token, một cảnh hoàn chỉnh. Nếu không viết được dòng camera
gọn như vậy, nghĩa là bạn chưa quyết định cảnh quay.

## 3. Ánh sáng và màu (lighting and color)

Nếu chỉ đạo diễn được một thứ, hãy đạo diễn ánh sáng. Khán giả
tha thứ một bố cục bình thường; họ không bao giờ tha thứ ánh
sáng phẳng, không nguồn. Mọi chẩn đoán "sao cái này trông rẻ"
đều kết thúc ở ánh sáng.

### 3.1 Giờ trong ngày — nhà thiết kế sản xuất miễn phí

| Thuật ngữ gốc | Nghĩa và khí chất |
|---|---|
| Blue hour | Chạng vạng sau hoàng hôn, trước khi tối hẳn: nền xanh, đèn thực tế ấm. Lãng mạn, u buồn, thành phố |
| Golden hour | Nắng thấp ấm, bóng dài: hoài niệm, ấm áp, vẻ đẹp. Ánh sáng bị dùng nhiều nhất và cũng dễ tha thứ nhất |
| Harsh noon | Nắng trưa gắt: bóng cứng, vùng sáng cháy. Phơi bày, sự thật, khó chịu |
| Overcast | Trời u: mềm, không hướng. Tự nhiên chủ nghĩa, ảm đạm, da đều |
| Night + practicals | Đêm + đèn trong cảnh (practicals — nguồn sáng nhìn thấy được trong khung: neon, đèn đường, ánh TV). Viết tên nguồn: "lit by a single vending machine" (chiếu sáng bởi một máy bán hàng tự động duy nhất) là cả một cảnh |

### 3.2 Nguồn sáng — ánh sáng đến từ đâu

Gọi tên chúng. "Window light from frame left" (ánh sáng cửa sổ
từ phía trái khung) thắng "ánh sáng đẹp". Các nguồn dùng được:
cửa sổ, ô cửa, biển neon, đèn đường, nến, ánh TV/màn hình, đèn
pha xe, màn hình điện thoại. Một nguồn có động cơ đọc như thật;
ba nguồn không động cơ đọc như video game.

### 3.3 Chất lượng ánh sáng — ánh sáng cảm thấy thế nào

| Thuật ngữ gốc | Nghĩa và hiệu ứng |
|---|---|
| Hard | Ánh sáng cứng: bóng sắc, tương phản cao. Nắng qua rèm lá sách, một bóng đèn trần. Kịch tính, thẩm vấn, noir (phim đen) |
| Soft | Ánh sáng mềm: khuếch tán, bóng nhẹ. Trời u, ánh sáng dội, cửa sổ lớn. Thân mật, đẹp, trung thực |
| Rim / backlight | Sáng viền/ngược sáng: viền sáng tách chủ thể khỏi nền. Chiều sâu tức thì — mẹo điện ảnh rẻ nhất trong sách |
| Silhouette | Bóng đen: chủ thể đen trên nền sáng. Bí ẩn, quy mô, kết thúc |
| Chiaroscuro | Tương phản sáng tối điêu khắc: bóng sâu với điểm sáng được gọt. Trọng lượng và sức nặng đạo đức kiểu hội hoạ cổ điển qua điện ảnh |

### 3.4 Màu — color grade (chỉnh màu tổng thể)

Đạo diễn màu đơn giản như đạo diễn sáng: gọi tên một bảng màu,
không gọi tên một cảm giác.

- **Teal and orange** (xanh teal và cam). Mặc định của phim bom
  tấn: tương phản bổ túc làm da đẹp. Hiệu quả, có mặt khắp nơi
  — dùng có ý thức.
- **Warm monochrome / sepia-adjacent** (đơn sắc ấm, gần sepia).
  Ký ức, thời kỳ đã qua, dễ chịu.
- **Cold desaturated** (lạnh, khử bão hoà). Sợ hãi, lâm sàng,
  thriller hiện đại.
- **Neon-noir** (neon phim đen). Magenta/cyan bão hoà trên nền
  đen: thành phố đêm, câu lạc bộ, cyberpunk.
- **Pastel / high-key** (màu phấn, sáng đều). Hài, lãng mạn, độ
  sáng quảng cáo.
- **Film stocks làm lối tắt** (loại phim chụp làm mã phong
  cách): `Kodak Vision3 500T`, `Fuji 400H`, `expired 35mm`
  (phim hết hạn). Model bắt các token này tốt hơn nhiều đoạn văn
  về hạt phim và độ ấm.

### 3.5 Thói quen một dòng

Kết thúc dòng bối cảnh hoặc dòng camera của mọi brief bằng ánh
sáng và màu: `...at blue hour, neon rim light, teal-orange grade.`
Ba token. Viết mất năm giây và nó là nửa bức hình.

## 4. Style lenses — thấu kính phong cách

Một style lens là vẻ ngoài của **toàn bộ dự án**, quyết định
một lần và áp cho mọi cảnh. Không có nó, mỗi lần sinh tự bịa
một thẩm mỹ riêng và video của bạn trông như mười hai bộ phim
khác nhau cắt ghép lại.

### 4.1 Cách đặt một thấu kính

Chọn một. Viết nó thành token cụ thể (loại phim, thời kỳ, kỹ
thuật, một ngữ pháp có tên) và dán cùng một dòng đó vào mọi
brief. Ví dụ:

`Style: 1970s paranoia thriller: 35mm, natural light, zoom lenses, muted warm grade, subtle grain.`
(Phim giật gân hoang tưởng thập niên 1970: phim 35mm, ánh sáng
tự nhiên, ống kính zoom, chỉnh màu ấm trầm, hạt phim nhẹ.)

Đó là một thấu kính. "Cinematic and moody" (điện ảnh và đầy tâm
trạng) thì không phải.

### 4.2 Các họ thấu kính dùng được

- **Vẻ ngoài theo thời kỳ (era looks).** Thập niên 1970 tự
  nhiên chủ nghĩa (zoom, ánh sáng có sẵn, hạt phim); thập niên
  1980 neon (bảng màu synth, khói mù, anamorphic); thập niên
  1990 indie (phim 16mm, sáng phẳng, màu trầm); Y2K bóng bẩy
  (tương phản cao, bão hoà, cắt kiểu music video).
- **Loại phim (film stocks).** Kodak Vision3 500T (đêm tungsten
  ấm), Fuji 400H (ánh ngày phấn mềm), Tri-X / HP5 (đen trắng
  cứng), expired 35mm (lệch màu, khó đoán — dùng tiết kiệm).
- **Ngữ pháp đạo diễn** (dùng làm lối tắt, không phải mạo
  danh): arthouse chậm (cảnh dài, khung khoá, ánh sáng tự
  nhiên), hành động động năng (whip pan, snap zoom — zoom giật,
  cắt cứng), tài liệu (cầm tay, ánh sáng có sẵn, bối cảnh thật),
  noir (bóng cứng, rèm lá sách, đường ướt).
- **Hoạt hình và phong cách hoá.** Anime vẽ tay (cel shading —
  tô bóng mảng phẳng, giữ hình kiểu limited animation),
  storybook màu nước, claymation (dấu vân tay nhìn thấy được,
  chuyển động giật bậc), pixel-art, paper-cutout (cắt giấy).
  Phong cách hoá che điểm yếu của model rất tốt: mặt người kém
  quan trọng hơn hẳn khi không ai đòi giống thật.

### 4.3 Luật của thấu kính

- **Một thấu kính cho mỗi dự án.** Đổi thấu kính giữa video là
  cách tạo ra vấn đề mười hai bộ phim.
- **Viết ra một lần, dán khắp nơi.** Dòng thấu kính là một phần
  của template dự án, đặt cạnh khối negative prompt dùng chung
  (`prompt-craft.md` mục 3).
- **Kiểm thấu kính trước câu chuyện.** Sinh một cảnh toàn cảnh
  mở đầu và một cận cảnh bằng thấu kính đó. Cả hai đều đúng vẻ
  thì thấu kính giữ được; không thì sửa thấu kính ngay, đừng
  đợi sau hai mươi cảnh.
- **Thấu kính không phải tính từ.** Mọi thấu kính phải đọc được
  thành chỉ thị: loại phim, tiêu cự, nguồn sáng, grade. Token
  nào không đổi được bức hình thì cắt.

## 5. Năm luật không uốn cong được

- **Gọi tên ống kính, đừng mô tả nó.** "35mm, f/2, Kodak
  Vision3 500T" thắng "quay bằng phim, vẻ điện ảnh". Token có
  chữ ký (loại phim, ống kính, thời kỳ) là cách model thật sự
  bắt vào một vẻ ngoài.
- **Một chuyển động cho mỗi cảnh.** Push in *hoặc* orbit *hoặc*
  track. Hai chuyển động trong 8 giây đọc như thiếu quyết đoán
  và thường làm nhoè hình.
- **Chuyển động phải có động cơ.** Máy chuyển động vì câu
  chuyện chuyển động: push in khi nhân vật nhận ra điều gì,
  pull back khi cô lập, track khi truy đuổi. Chuyển động không
  động cơ là đường nhanh nhất tới vẻ screensaver (hình nền
  động).
- **Ánh sáng là câu chuyện.** Nắng trưa gắt không phải cùng một
  cảnh với ánh cửa sổ giờ xanh. Chọn ánh sáng theo ý nghĩa của
  cảnh, rồi để model lo phần photon.
- **Tiết chế đọc như chất lượng.** Ít token phong cách hơn,
  dùng nhất quán, thắng một nồi súp "cinematic ultra-detailed
  8k masterpiece". Mỗi tính từ cắt đi làm các tính từ còn lại
  mạnh hơn.
