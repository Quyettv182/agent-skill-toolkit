# Prompt craft — nghề viết prompt cho generator video

> Nguồn: xương sống là sub-skill `video-prompt-craft` của
> svenkatreddy/universal-video-skills (MIT, ghi công "Smarty");
> lớp áp dụng là mẫu prompt 6 phần của masonmosen/muse-video-
> prompt-skill (MIT), với tư tưởng gốc của mẫu 6 phần thuộc về
> LuoJiangYong/muse-video-skill (MIT) — ghi công cả hai lớp;
> nguyên tắc ảnh tham chiếu rút từ `reference-image-over-text.md`
> của muse-video-skill (MIT). Viết lại tiếng Việt, giữ cấu trúc.

## 0. Thói quen trung tâm

Phần lớn video AI xấu đến từ prompt xấu, không phải model xấu.
Lỗi thường gặp nhất là mơ hồ: "một cảnh điện ảnh đẹp về một người
phụ nữ đi bộ ở Paris" bắt model tự bịa cảnh, dáng đi, ánh sáng và
thành phố — và nó sẽ bịa khác nhau mỗi lần chạy.

Toàn bộ chương này dạy một thói quen: **nói đúng những gì camera
nhìn thấy, theo từng nhịp, và nói rõ những gì nó không được làm.**
Mọi thứ khác là bình luận.

Luồng làm việc của chương:

1. **Viết brief** theo ngữ pháp shot-brief ở mục 1. Tám ô, không
   hơn. Ô nào để trống là một quyết định bạn đang giao cho model
   — giao có chủ đích, hoặc điền vào. Với image-to-video (I2V —
   sinh video từ ảnh neo), đi theo nguyên tắc trừ ở mục 4.
2. **Cân nhắc dạng JSON** (mục 2) khi làm pipeline, sửa nhiều
   vòng, hoặc nhiều cảnh: cùng thông tin nhưng so sánh được từng
   thay đổi và khó bị sửa thầm giữa các bản.
3. **Gia cố**: thêm negative prompt (mục 3) và đi qua danh sách
   failure modes (mục 5 — các kiểu hỏng điển hình của video AI).
   Ràng buộc thì rẻ; quay lại thì đắt.
4. **Thích nghi theo model**: chạy prompt đã xong qua adapter của
   model đích (chương `model-adapters.md`). Ngữ pháp là chung;
   mỗi model có tính khí riêng.

Năm luật không uốn cong được:

- **Động từ cụ thể thắng tính từ.** "Cô ấy sải bước" thắng "cô ấy
  đi đẹp". "Mưa đập vào mái hiên" thắng "không khí mưa đầy tâm
  trạng".
- **Số lượng và vị trí là chi tiết chịu lực.** "Ba con hải âu, từ
  trái sang phải" thắng "vài con chim". Thứ gì không ghim số,
  model sẽ làm rơi hoặc nhân bản.
- **Mỗi lần sửa một biến.** Kết quả sai thì đổi đúng một ô rồi
  sinh lại. Đổi ba thứ cùng lúc là không học được gì.
- **Mô tả nhân vật tái dùng nguyên văn.** Diễn giải lại một khuôn
  mặt bằng lời khác giữa các cảnh là cách nhanh nhất để có hai
  người khác nhau. Sao chép nguyên văn, không viết lại. (Kỷ luật
  đầy đủ: chương `nhat-quan-nhan-vat.md`.)
- **Chia nhịp theo giây.** Một clip 10 giây cần hành động được
  chia ngân sách theo giây, không theo cảm giác. Không chia được
  hành động thành các khúc có giờ thì prompt chưa sẵn sàng.

## 1. Ngữ pháp shot-brief — một cảnh, một brief, tám ô

Viết theo đúng thứ tự này; nó khớp cách một đạo diễn thật nghĩ
qua một cảnh:

```
[THỜI LƯỢNG + TỈ LỆ]. [CHỦ THỂ] thực hiện [HÀNH ĐỘNG NHÌN THẤY ĐƯỢC] trong [BỐI CẢNH].
Camera: [CỠ CẢNH + CHUYỂN ĐỘNG].
Beats: [HÀNH ĐỘNG CHIA THEO MỐC GIÂY].
Audio: [THOẠI + FOLEY + KHÔNG KHÍ].
Preserve: [DANH TÍNH / HÌNH HỌC / BỐ CỤC PHẢI GIỮ].
Avoid: [CÁC KIỂU HỎNG PHẢI TRÁNH].
```

### Từng ô viết gì

**Duration + aspect (thời lượng + tỉ lệ).** Ví dụ `8s, 16:9.`
Model có trần cứng (xem adapters). Ghi cả hai để không ai phải
đoán. Câu chuyện cần 30 giây thì đó là bốn brief, không phải một.

**Subject (chủ thể).** Cảnh nói về ai/cái gì, mô tả một lần, bằng
chi tiết vật lý: tuổi, dáng, trang phục, dấu hiệu nhận diện.
Đúng đoạn chữ này sẽ tái dùng nguyên văn ở mọi cảnh chủ thể xuất
hiện.

**Visible action (hành động nhìn thấy được).** Chỉ thứ camera
thấy được. "Anh ấy trông lo lắng" là không nhìn thấy được. "Anh
ấy gõ ngón cái vào cốc hai lần mà không uống" thì có. Trạng thái
nội tâm phải dịch thành cơ thể và vật thể.

**Setting (bối cảnh).** Nơi chốn, giờ trong ngày, thời tiết, đạo
cụ chính. Đủ chi tiết để một người tìm bối cảnh thật đi tìm được:
"một tiệm giặt là lúc 2 giờ sáng, đèn huỳnh quang kêu rè, một máy
sấy còn đang quay" thắng "một tiệm giặt là".

**Camera.** Cỡ cảnh rồi tới chuyển động, theo thứ tự đó: "medium
close-up (trung cận), push in chậm (đẩy máy vào chậm)". Máy không
động thì ghi "locked off" (khoá máy đứng yên) — đứng yên là một
lựa chọn, và model sẽ trôi máy nếu bạn không chọn. Từ vựng đầy đủ
ở chương `ngon-ngu-camera.md`.

**Beats (nhịp).** Thời lượng chia thành khúc có mốc giây:
`0–3s: cô ấy vào khung từ bên trái; 3–6s: dừng ở quầy; 6–8s:
ngẩng lên, nhìn thẳng vào ống kính.` Mỗi khúc giữ dưới khoảng
5 giây; khúc dài hơn sẽ bị model làm nhoè hành động.

**Audio (âm thanh).** Thoại viết thành câu trích dẫn kèm tên
người nói, rồi foley (tiếng động được làm giả cho khớp hành động:
tiếng bước chân, tiếng cốc chạm bàn), rồi ambience (tiếng nền
môi trường). Ví dụ: `MARA (nhỏ giọng): "Anh đã đến." Foley:
chuông cửa kêu. Ambience: mưa trên kính, xe cộ xa.` Kể cả khi
model đích không sinh âm thanh, ô này vẫn có ích: nó bắt bạn
quyết định cảnh *nghe* như thế nào, và điều đó làm sắc nét cả
phần hình.

**Preserve (giữ nguyên).** Những gì không được thay đổi trong
một cảnh và giữa các cảnh: danh tính khuôn mặt, hình học sản
phẩm, số lượng người, hướng di chuyển qua khung (screen
direction — nhân vật ra khung bên phải thì cảnh sau vào từ bên
trái). Đây là nơi chống trôi (drift — sự thay đổi dần ngoài ý
muốn qua các lần sinh) từ trước khi nó xảy ra.

**Avoid (tránh).** Các kiểu hỏng bạn phòng trước: `không morphing
face (biến dạng mặt), không thừa ngón tay, không chữ trên biển
hiệu, không rung máy.` Xem mục 3 và mục 5.

### Ví dụ hoàn chỉnh (dịch từ ví dụ gốc của universal)

> 8s, 16:9. MARA (34, cằm sắc, tóc bob màu đồng, áo khoác bomber
> xanh ô-liu) băng qua một chợ đêm trong mưa. Camera: tracking
> shot (máy đi theo) ngang hông, bám theo phía bên trái của cô.
> Beats: 0–3s: cô luồn giữa các sạp, biển neon trượt qua; 3–6s:
> cô chậm lại ở xe bánh hấp, hơi nước tạt qua mặt; 6–8s: cô
> ngẩng lên nhìn vào ống kính và cười, rất nhẹ. Audio: tiếng xèo
> xèo và tiếng người lao xao, mưa trên mái bạt, một người bán
> hàng rao bằng tiếng Quảng Đông. Preserve: mặt và áo khoác của
> Mara giống hệt suốt clip; ba sạp ở phía bên phải của cô, không
> hơn. Avoid: morphing face, thừa chi, chữ đọc được trên biển
> hiệu, slow motion (quay chậm).

Chú ý những gì *không* có trong ví dụ: "cinematic", "beautiful",
"8k", "masterpiece" (kiệt tác). Những chữ đó không làm được việc
gì. Brief ở trên dài hơn một câu khẩu hiệu và ngắn hơn một đoạn
tính từ, và nó giao cho model các *quyết định* thay vì bài tập
về nhà.

### Kỷ luật sửa (iteration discipline)

Mỗi lần sinh lại chỉ đổi một ô. Giữ mọi phiên bản. Khi một cảnh
cuối cùng đạt, lịch sử phiên bản *chính là* tài liệu: nó cho
thấy ô nào đã sửa được vấn đề nào.

## 2. Prompt dạng JSON — khi văn xuôi không đủ chặt

Prompt văn xuôi dễ viết và dễ phá thầm: sửa một chữ trong đoạn
văn là không ai biết cái gì vừa dịch chuyển. Prompt JSON sửa
đúng điểm đó: mỗi quyết định có một trường có tên, mỗi lần sửa
là một diff (chênh lệch) nhìn thấy được, và pipeline có thể lắp,
kiểm và dịch chúng bằng máy. Đây là định dạng giới làm nghiêm
túc dùng chủ đạo từ đầu 2026; một số model (điển hình là họ Veo)
cũng phân tích đầu vào có cấu trúc tốt bất thường.

### Khuôn mẫu (giữ nguyên tên trường tiếng Anh khi dùng thật)

```json
{
  "duration_sec": 8,
  "aspect_ratio": "16:9",
  "subject": {
    "description": "MARA, 34, sharp jaw, copper bob, olive bomber jacket",
    "reference_id": "mara-01"
  },
  "setting": "night market in the rain, neon signs, canvas awnings",
  "camera": {
    "framing": "medium tracking shot, waist height",
    "movement": "dolly keeping pace on subject's left, no shake"
  },
  "beats": [
    { "t": "0-3s", "action": "she weaves between stalls, neon signs sliding past" },
    { "t": "3-6s", "action": "she slows at a dumpling cart, steam washing over her face" },
    { "t": "6-8s", "action": "she looks up into the lens and smiles, barely" }
  ],
  "audio": {
    "dialogue": [{ "speaker": "vendor", "line": "...", "language": "Cantonese" }],
    "foley": ["sizzle", "rain on canvas"],
    "ambience": "night market chatter, distant traffic"
  },
  "preserve": ["Mara's face and jacket identical throughout", "three stalls on her right"],
  "avoid": ["morphing faces", "extra limbs", "readable text on signs", "slow motion"]
}
```

### Khi nào JSON đáng công

- **Dự án nhiều cảnh.** Sinh JSON theo từng cảnh từ một kịch bản
  chung, cấu trúc giữ nhất quán ở nơi văn xuôi sẽ trôi.
- **Theo dõi sửa đổi.** Lệnh diff giữa hai bản JSON cho thấy đúng
  cái vừa đổi. Thử làm vậy với hai đoạn văn.
- **Pipeline.** Script có thể lắp, kiểm hợp lệ (trường bắt buộc
  có mặt chưa? tổng beats có khớp thời lượng không?) và dịch
  sang định dạng gọi của từng model.
- **Bàn giao trong nhóm.** Một brief JSON rõ ràng theo cách văn
  xuôi không bao giờ đạt được.

### Khi nào văn xuôi là đủ

Cảnh thử nghiệm đơn lẻ. Chỉ đang dò một vẻ ngoài thì viết
shot-brief bằng văn xuôi và đi tiếp. Chuyển sang JSON khi cảnh
đó đáng giữ lại.

### Lưu ý thực hành

- Giữ tên trường ổn định trong toàn dự án. Khuôn trên là điểm
  khởi đầu: thích nghi xong thì **đóng băng** nó.
- `reference_id` trỏ vào asset registry (sổ đăng ký tài sản —
  chương `nhat-quan-nhan-vat.md`). ID là hợp đồng; phần mô tả là
  phương án dự phòng.
- Kiểm beats theo thời lượng: các khúc có mốc giây phải cộng lại
  khớp. Một lần kiểm 30 giây bắt được nhiều lỗi hơn một lần đọc
  kỹ.
- Có model nhận JSON nguyên dạng; có model muốn nó dẹt thành văn
  xuôi. Adapters (chương `model-adapters.md`) ghi model nào là
  loại nào. Dù thế nào: **soạn bằng JSON, cần thì kết xuất ra văn
  xuôi — không bao giờ làm ngược lại.**

Ô JSON ở đây cũng là cách điền tự nhiên vào các trường
`script.scenes[].camera` và `storyboard[].prompt` của Project
State (xem `khung-quy-trinh.md`), và phải khớp schema 9 trường
của `video-ui-design`: subject/setting/camera/audio trong JSON
chính là các trường nhân vật/bối cảnh/góc máy + chuyển động/âm
thanh của schema đó, không phải một hệ trường thứ hai.

## 3. Negative prompt — nói rõ những gì không được xảy ra

Prompt dương mô tả cảnh. Negative prompt (prompt phủ định — phần
liệt kê các kiểu hỏng phải tránh) mô tả các cách model thường
phá cảnh đó. Viết ràng buộc nghe có vẻ bi quan; nó cũng là cải
tiến chất lượng rẻ nhất trong video AI: một dòng "avoid" không
tốn gì và cứu một lần sinh lại.

### Cách viết

Cụ thể về cái hỏng, không nói về cảm giác. "Bad quality" (chất
lượng kém) là vô dụng: model không biết bạn muốn nói gì. "Extra
fingers, morphing face, warping background" (thừa ngón tay, mặt
biến dạng, nền cong vênh) nêu đúng ba thứ cụ thể phải nén xuống.

Nhóm theo loại để không quên cả một lớp lỗi:

- **Giải phẫu (anatomy).** `extra fingers, extra limbs, missing
  limbs, distorted hands, morphing face, asymmetrical eyes,
  melting features` (thừa ngón, thừa chi, thiếu chi, tay méo,
  mặt biến dạng, mắt lệch, đường nét chảy).
- **Vật lý và chuyển động.** `warping background, sliding feet,
  flickering objects, impossible motion, jitter, strobing` (nền
  cong vênh, chân trượt, vật thể nhấp nháy, chuyển động phi vật
  lý, giật, chớp sáng).
- **Chữ và logo.** `gibberish text, distorted logos, watermark,
  subtitles burned in` (chữ vô nghĩa, logo méo, dấu mờ bản quyền,
  phụ đề dính cứng vào hình). Model vẫn chưa vẽ chữ tin cậy
  được; cần biển hiệu đọc được thì lên kế hoạch ghép chữ thật ở
  hậu kỳ.
- **Camera.** `camera shake, sudden zoom, dutch angle drift`
  (rung máy, zoom đột ngột, trôi góc nghiêng) — bỏ mục nào bạn
  thật sự muốn dùng.
- **Vẻ ngoài (look).** `oversaturated, plastic skin, airbrushed,
  video-game render` (bão hoà quá, da nhựa, da cà mịn như bôi,
  trông như game) — chỉ dùng khi đuổi theo chủ nghĩa hiện thực;
  bỏ khi phong cách hoá là chủ đích.
- **Liên tục (continuity).** `changing clothes, changing
  hairstyle, face swap` (đổi trang phục, đổi kiểu tóc, tráo mặt)
  — cho việc nhiều cảnh, nhắc lại ở từng cảnh.

### Khác biệt theo model

Không phải model nào cũng có trường negative riêng. Adapters
ghi mức hỗ trợ theo model. Khi không có trường negative, gấp
các ràng buộc vào prompt chính thành một dòng `Avoid:` — vẫn có
tác dụng, chỉ yếu hơn.

### Hai thói quen

1. **Giữ một khối dùng chung toàn dự án.** Phần lớn negative lặp
   lại từ cảnh sang cảnh. Viết một lần, dán khắp nơi, chỉ thêm
   mục riêng của từng cảnh.
2. **Cho danh sách lớn lên từ các lần hỏng.** Mỗi khi một lần
   sinh hỏng theo một cách mới, thêm đúng kiểu hỏng đó vào khối.
   Sau khoảng chục cảnh bạn sở hữu một danh sách chống-hỏng tuỳ
   chỉnh theo đúng chất liệu của mình. Đó là một tài sản thật —
   và là một dạng tích lũy case ở cấp prompt (xem
   `triet-ly-van-hanh.md`).

## 4. I2V — nguyên tắc trừ (subtraction principle)

Text-to-video (T2V — sinh video từ chữ) và image-to-video cần
bản năng viết prompt **ngược nhau**. Ở T2V bạn mô tả mọi thứ:
model bịa khung hình từ chữ của bạn. Ở I2V, khung hình đã tồn
tại: mỗi chữ bạn tốn để mô tả lại thứ đã có trong ảnh neo là một
chữ model có thể dùng để *bịa lại* nó — và đó chính là cách nhân
vật đã khoá bị trôi.

Luật: **ở I2V, chỉ mô tả thứ ảnh chưa cho thấy: chuyển động.**
Trừ hết phần tĩnh.

### Bảng trừ theo ô

| Ô shot-brief | T2V | I2V |
|---|---|---|
| Ngoại hình chủ thể | Mô tả đầy đủ | Bỏ (ảnh đã khoá) |
| Bối cảnh | Mô tả đầy đủ | Bỏ (ảnh đã khoá) |
| Style lens | Token đầy đủ | Bỏ (hoặc một dòng nếu model cần gợi ý) |
| Camera | Cỡ cảnh + chuyển động | Chỉ chuyển động (cỡ cảnh đã ở trong ảnh) |
| Beats | Hành động theo mốc giây | Hành động theo mốc giây — đây là toàn bộ prompt lúc này |
| Audio | Đầy đủ | Đầy đủ (ảnh không có tiếng) |
| Preserve | Danh tính/hình học | Vẫn tối quan trọng: nêu thứ không được đổi *trong lúc chuyển động* |
| Avoid | Khối đầy đủ | Khối đầy đủ |

Cái còn lại là một prompt ngắn và đặc: chuyển động, chuyển động
máy, thời lượng theo nhịp, âm thanh, preserve, avoid. Prompt
ngắn hơn, ít lần bịa lại hơn.

### Ví dụ đã làm (dịch từ ví dụ gốc của universal)

Cùng cảnh Mara của mục 1, viết lại cho I2V:

> From this still moment, motion begins: Mara weaves between
> the stalls (0–3s), slows at the dumpling cart as steam washes
> over her face (3–6s), then looks up into the lens and smiles,
> barely (6–8s). Camera: slow tracking move keeping pace on her
> left, locked horizon. Audio: sizzle and chatter, rain on
> canvas awnings. Preserve: Mara's face, copper bob, and olive
> bomber jacket exactly as in the anchor frame; three stalls on
> her right. Avoid: morphing faces, extra limbs, camera shake,
> slow motion.

Chú ý: không có đoạn mô tả "tóc bob màu đồng, áo bomber ô-liu"
kiểu T2V — ảnh đã có cô ấy. Cũng không mô tả chợ — ảnh *là* cái
chợ. Prompt chỉ còn chuyển động cộng ràng buộc. Các cụm mở đầu
kiểu "From this still moment," (từ khoảnh khắc tĩnh này) hay
"As motion begins," (khi chuyển động bắt đầu) có ích: chúng bảo
model *làm chuyển động* khung hình, không phải diễn giải lại nó.

### Khi nào vẫn phải mô tả

Trừ cái hiển nhiên, không trừ cái mơ hồ. Ảnh neo cho thấy một
người lạ nửa khuất sau sạp hàng mà câu chuyện cần anh ta, thì
nêu tên anh ta — ảnh không khoá thứ nó chỉ cho thấy lờ mờ. Một
đạo cụ quan trọng mà nhỏ hoặc bị che, thì gọi nó ra trong
Preserve. Nguyên tắc trừ là về việc không *lặp lại* ảnh, không
phải giấu thông tin ảnh không có.

### Kỷ luật I2V

- **Chất lượng ảnh neo là trần.** Sắc nét, đủ sáng, không chữ
  hay logo trong khung (chữ sẽ cong vênh khi chuyển động), chủ
  thể rõ ràng. Ảnh neo yếu không prompt lại cho mạnh được.
- **Dưới 5 giây cho cảnh mà danh tính là sống còn.** Độ nhất
  quán suy giảm về cuối các clip dài. Chuỗi dài hơn thì sinh
  các đoạn 5 giây và dùng frame cuối của mỗi đoạn làm ảnh neo
  cho đoạn sau.
- **Ưu tiên chuyển động máy hơn chuyển động chủ thể ở cận
  cảnh.** Orbit (quay vòng quanh chủ thể), push-in và tracking
  là các chuyển động I2V tin cậy nhất, vì chủ thể giữ nguyên
  khoá trong khi máy làm việc. Hành động chủ thể dữ dội là nơi
  trôi bắt đầu.
- **Lưu frame cuối của mọi đoạn.** Nó là ảnh neo của cảnh sau.
  Đây cũng là cách liên tục đa cảnh thật sự vận hành trong các
  pipeline I2V.
- **Một chuyển động cho mỗi clip.** Cùng luật như chuyển động
  máy ở T2V: một hành động rõ ràng, chia nhịp theo giây. Hai
  hành động trong 5 giây sẽ nhoè vào nhau.

> Ghi công: nguyên tắc trừ I2V này universal ghi là học từ học
> thuyết workflow I2V trong hermes-media-skill-pack của
> 0xzgbot (MIT), viết lại theo ngữ pháp của universal; xem thêm
> `../NOTICE.md`.

## 5. Failure modes — các kiểu hỏng điển hình và cách sửa ở prompt

Mọi kiểu hỏng dưới đây đều phổ biến, đã được ghi nhận trên nhiều
model, và ít nhất sửa được một phần ngay trong prompt. Sửa ở
prompt trước; chỉ để hậu kỳ xử lý phần prompt không với tới.

### Mặt và cơ thể

- **Trôi mặt giữa các cảnh (face drift).** Cùng một mô tả cho ra
  những người khác nhau. Sửa: đóng băng một đoạn mô tả nguyên
  văn, tái dùng từng ký tự, và thêm ảnh tham chiếu (I2V hoặc
  character reference — ảnh neo nhân vật — ở model có hỗ trợ).
  Hệ thống đầy đủ: chương `nhat-quan-nhan-vat.md`.
- **Tay.** Thừa hoặc chảy ngón, nhất là khi đang chuyển động.
  Sửa: giữ tay đơn giản và có việc (`hands wrapped around the
  mug` — hai tay ôm cốc), tránh cận cảnh tay đang diễn tả, thêm
  `distorted hands` vào negative.
- **Morphing giữa cảnh (biến dạng trườn).** Đường nét trượt đi
  trong clip. Sửa: nhịp ngắn hơn (khúc ≤5 giây), ngôn ngữ máy
  "locked" (khoá), `morphing face` trong negative. Morphing tệ
  dần theo thời lượng dài và chuyển động phức tạp — chia ngân
  sách thời lượng theo đó.

### Chữ và chi tiết

- **Biển hiệu vô nghĩa (gibberish signage).** Mọi chữ trong
  khung đều ra nguệch ngoạc. Sửa: `no readable text` trong
  negative, hoặc giữ biển hiệu ngoài nét/nghiêng góc, hoặc ghép
  chữ thật ở hậu kỳ. Đừng đánh nhau với kiểu hỏng này; đi vòng
  qua nó.
- **Trôi số lượng vật thể (object count drift).** Ba sạp thành
  hai, rồi bốn. Sửa: nêu số chính xác trong brief *và* trong
  Preserve. "Ba sạp ở phía bên phải của cô" là một hợp đồng.

### Chuyển động và vật lý

- **Chân trượt như trượt băng (sliding feet).** Đi mà không có
  trọng lượng. Sửa: nêu điểm tiếp xúc (`boots strike wet
  asphalt` — ủng giẫm lên nhựa đường ướt), làm chậm hành động,
  tránh chuyển động ngang nhanh.
- **Nền cong vênh (background warping).** Bối cảnh "thở" quanh
  chủ thể. Sửa: máy `locked off` hoặc chuyển động chậm,
  `warping background` trong negative, bối cảnh đơn giản hơn.
- **Vỡ vật lý (physics breaks).** Vật xuyên qua nhau, chất lỏng
  cư xử sai. Sửa: đơn giản hoá tương tác — một vật, một hành
  động. Tương tác vật thể phức tạp vẫn là biên của model hiện
  nay; thiết kế tránh nó.

### Liên tục

- **Đổi trang phục và tóc giữa các cảnh.** Sửa: asset registry
  (chương `nhat-quan-nhan-vat.md`); trích mã tài sản trong mọi
  brief; không bao giờ diễn giải lại.
- **Lật hướng màn hình (screen-direction flips).** Nhân vật ra
  khung bên phải, cảnh sau vào từ bên trái. Sửa: ghi hướng màn
  hình theo từng cảnh (`exits frame right`), giữ một bản đồ
  hướng đơn giản trong storyboard.

### Âm thanh

- **Lệch thoại (dialogue mismatch).** Môi động sai hoặc câu nói
  rơi sai nhịp. Sửa: đặt thoại vào beats có mốc giây (`4–6s: she
  says "..."`), giữ câu ngắn, và kiểm chứng model đích có thật
  sự làm được thoại đồng bộ trước khi dựa vào nó (xem adapters).
  Lên kế hoạch ADR (lồng tiếng lại sau) hoặc voiceover (giọng
  kể) ở hậu kỳ là mặc định, không phải phương án dự phòng —
  chi tiết ở chương `thoai-va-am-thanh.md`.

### Cách sửa gốc rễ (meta-fix)

Một cảnh hỏng hai lần dù đã sửa prompt thì **dừng viết prompt
và đổi kế hoạch**: đơn giản hoá hành động, rút ngắn clip,
chuyển sang I2V với frame đầu đã khoá, hoặc cắt bỏ cảnh đó.
Prompt không phải lúc nào cũng là vấn đề: có cảnh đơn giản là
vượt quá thứ model hiện nay làm tốt. Biết cảnh nào nên tránh là
một kỹ năng, không phải đầu hàng.

## 6. Lớp áp dụng — mẫu prompt 6 phần (masonmosen)

Ngữ pháp 8 ô ở mục 1 là dạng chặt để soạn và kiểm. Khi cần một
mẫu điền nhanh cho từng đoạn sinh — đặc biệt các đoạn khoảng 10
giây — dùng mẫu 6 phần của masonmosen. Tư tưởng mẫu 6 phần này
gốc thuộc về muse-video-skill của LuoJiangYong; masonmosen viết
lại các trường theo quy trình thực chiến của mình (ghi công hai
lớp — xem `../NOTICE.md`). Viết xong trình người dùng chốt; bản
đã chốt đưa vào model **nguyên văn** (nguyên tắc FINAL CUT ở
`triet-ly-van-hanh.md`).

### Mẫu chung (cấu trúc trường giữ nguyên như gốc)

```
[Thời lượng / tỉ lệ khung] [Một câu tóm tắt cảnh]
Nhân vật: tuổi / giới tính / đặc điểm ngoại hình / trang phục / kiểu tóc (chính xác tới màu sắc, kiểu dáng)
Bối cảnh: địa điểm / thời gian / ánh sáng / không khí
Cốt truyện / nhịp (có trục thời gian):
  0-2 giây: ...
  2-5 giây: ...
Ngôn ngữ ống kính: vị trí máy / vận động máy / cỡ cảnh / cầm tay hay ổn định / các vận động máy bị cấm
Âm thanh: tiếng môi trường / tiếng động khớp hình / lời thoại (ghi rõ)
Lời thoại và ngôn ngữ: (ngôn ngữ thoại của dự án; không có thoại thì bỏ mục này)
Ảnh tham chiếu: (chỉ tham chiếu phần nào của nhân vật / trang phục / bối cảnh; xem kỷ luật ở mục 7)
Hạn chế: không được ... (liệt kê từng điều cấm: xuyên hình, biến dạng, cà da, nội dung cụ thể...)
```

### Biến thể POV đời thường

- Mở đầu bằng tuyên bố khoá góc nhìn, viết thành ràng buộc mạnh
  và để riêng một đoạn — ràng buộc yếu sẽ bị model phớt lờ (bài
  học case của gốc: viết yếu thì nhân vật "không được vào khung"
  vẫn lọt vào chiếm phần lớn khung hình): mẫu gốc viết dạng
  "toàn bộ nghiêm ngặt ngôi thứ nhất: ống kính chính là mắt của
  (bạn trai/bạn bè), người đó tuyệt đối không vào khung, chỉ cho
  phép tay hoặc cẳng tay thỉnh thoảng xuất hiện ở mép khung".

### Biến thể talking-head (người nói trực diện)

- Nhân vật đối diện ống kính, mắt nhìn vào ống kính; ghi rõ
  "không phải tự quay, trong khung không xuất hiện máy quay/
  điện thoại".
- Lời thoại để trong ngoặc kép, ghi ngữ khí, âm cuối và yêu cầu
  đồng bộ khẩu hình.

### Biến thể đa đoạn (video dài hơn một đoạn sinh)

- Mỗi đoạn một prompt độc lập; đầu đoạn tuyên bố: "đoạn này là
  đoạn thứ N (giây X–Y) của một phim ngắn tổng T giây, tiếp nối
  cùng nhân vật / bối cảnh / ánh sáng / chất liệu của đoạn
  trước, trang phục, kiểu tóc và khuôn mặt của nhân vật giữ
  nghiêm ngặt nhất quán".
- Mỗi đoạn chỉ viết 2–3 cảnh của đoạn đó, không viết cả phim.
- Việc nối đoạn và trích frame kiểm chứng thuộc chương
  `qa-kiem-chung-frame.md` và `ffmpeg-skill`; kỷ luật giữ liên
  tục giữa các đoạn thuộc chương `nhat-quan-nhan-vat.md`.

### Kỷ luật viết của mẫu 6 phần

- **Mô tả nhân vật tái dùng nguyên văn từng chữ ở mọi đoạn** —
  viết lại cách diễn đạt là nguyên nhân số một gây đổi mặt (khớp
  luật ở mục 0).
- **Trục thời gian viết theo đoạn khoảng 10 giây**, đừng viết
  trục dài 15/30 giây trong một prompt — model sẽ nén nó.
- **Danh sách hạn chế thà nhiều còn hơn thiếu**; mục nào từng
  làm hỏng một lần sinh (xuyên hình, lọt khung, cà da) thì ghi
  tường minh vào danh sách.

## 7. Ảnh tham chiếu thắng chữ mô tả (reference image over text)

Nguyên tắc rút cốt lõi từ `reference-image-over-text.md` của
muse-video-skill (143 dòng gốc; chương tiền kỳ sâu ở đợt 3 sẽ
mang kỷ luật đầy đủ theo phase, ở đây giữ phần áp được ngay cho
việc viết prompt).

### Nguyên tắc

**Ảnh tham chiếu là dữ kiện, không phải thứ để mô tả lại.** Một
bức ảnh chứa thông tin thị giác chính xác hơn bất kỳ đoạn văn
nào; viết lại ảnh thành chữ là tự ý hạ độ chính xác, và model
tiêu thụ ảnh tham chiếu trực tiếp chính xác hơn tiêu thụ mô tả
bằng chữ rất nhiều. Người dùng đã tốn công tìm/chụp ảnh tham
chiếu là để khỏi phải mô tả — đừng bắt họ trả giá hai lần.

Hệ quả thực hành:

- Ảnh người dùng cung cấp (ngoại hình nhân vật, bối cảnh thật)
  được **đăng ký vào `file_registry`** ở cấp Project State (xem
  `khung-quy-trinh.md`) và truyền thẳng xuống model đích (ví dụ
  tham số ảnh tham chiếu của Seedance, ảnh neo của Flow/Veo).
  Tầng chữ chỉ viết phần ảnh **không** bao phủ: bố cục, sắc độ,
  vận động máy, không khí.
- Trong Project State và trong prompt, mọi vai trò **tham chiếu
  ảnh bằng tên logic/mã file**, không chép lại đặc điểm ngoại
  hình của ảnh vào trường mô tả.
- Trong prompt theo model có ảnh tham chiếu, dùng **ký hiệu giữ
  chỗ theo thứ tự ảnh** (upstream dùng dạng `image_ref_N` khớp
  thứ tự ảnh truyền kèm) thay vì mô tả lại nội dung ảnh. Bảng
  ánh xạ giữ chỗ → file → trọng số (weight — mức model bám theo
  ảnh đó) phải đi kèm prompt: ảnh neo nhân vật trọng số cao
  nhất, ảnh không khí bối cảnh thấp hơn, ảnh bố cục thấp nhất.
- Khi biên dịch prompt (đợt 3), nếu văn bản prompt lặp lại đặc
  điểm mà ảnh tham chiếu đã chứa, đó là lỗi cần cảnh báo và xoá
  — cùng một thông tin đi hai đường là nguồn mâu thuẫn cho
  model.

### Phân công: cái gì vào ảnh, cái gì vào chữ

| Nội dung | Đặt ở đâu | Không đặt ở đâu |
|---|---|---|
| Ngoại hình nhân vật/vật thể | File ảnh tham chiếu → tham số ảnh của model | Đoạn mô tả dài trong trường nhân vật |
| Cảnh vật bên ngoài/bối cảnh có sẵn | File ảnh → tham chiếu bằng tên logic | Prompt mô tả từng chi tiết kiến trúc/vật thể |
| Cấu trúc của một vật thể trong ảnh | File ảnh → tham chiếu | Trường bố cục mô tả lại từng phần |
| Bố cục / đối xứng / trục chính | Prompt / ghi chú camera | — |
| Sắc độ / nhiệt độ màu | Trường palette / lighting | — |
| Vận động máy / cỡ cảnh | Shot list / prompt | — |
| Không khí / cảm xúc | Trường mood / visual_cause | — |

### Ngoại lệ — khi nào chữ được bổ sung

- Phần tử **không có** trong ảnh (một chi tiết mới của cảnh).
- Phần tử cần **thay đổi** so với ảnh (chỉ nói thay cái gì và
  tham chiếu ảnh gốc, không liệt kê lại toàn bộ phần còn lại).
- **Gợi ý bố cục** lấy từ một ảnh/case tham chiếu (nói "theo bố
  cục của ảnh X", không mô tả lại bố cục đó).

### Đăng ký vào `file_registry` — và điều kiện giấy phép của nhà

Mỗi ảnh đăng ký kèm tối thiểu: tên logic, đường dẫn local, vai
trò (nhân vật / sản phẩm / phân cảnh chính / đạo cụ / bối cảnh),
nguồn gốc (ảnh của người dùng, ảnh sinh trong dự án, ảnh lấy từ
kho ngoài), credit và URL gốc nếu là ảnh lấy từ ngoài, **giấy
phép**, và khoá phân loại tài sản (loại, mã, có phải bản
canonical hay không — mỗi tài sản tối đa một ảnh canonical, và
**ảnh gốc của người dùng thắng ảnh sinh**: ảnh sinh không được
đè lên ảnh người dùng để làm ảnh tham chiếu chuẩn).

Chỗ này bản nhà **khác upstream ở điều kiện, không khác cơ
chế**: upstream từng phán quyết giấy phép chỉ là dữ kiện ghi
kèm, không phải điều kiện lọc. Nhà đảo ngược (luật cứng ở
`SKILL.md`): giấy phép là **điều kiện chặn** — ảnh không rõ
giấy phép không vào `file_registry` cho mục đích đưa vào model;
khi đó đi bậc cuối của chuỗi nguồn gốc: nhờ người dùng cung
cấp. Chuỗi tìm ảnh khi cần vẫn theo thứ tự của upstream:
Wikimedia Commons → Unsplash/Pexels/Pixabay → người dùng bổ
sung, tải về local rồi mới đăng ký.

### Bài học gốc của nguyên tắc này

Nguyên tắc này không phải lý thuyết: nó đến từ một dự án thật
của upstream (2026-06-30), trong đó người dùng phải sửa agent
nhiều vòng ở nhiều phase vì agent cứ mô tả lại bằng chữ những
gì ảnh tham chiếu đã có — cả ngoại hình nhân vật lẫn cảnh ngoài
cửa sổ. Sau khi chuyển sang tham chiếu bằng ký hiệu giữ chỗ,
bản biên dịch mới qua được vòng duyệt. Đừng để dự án của nhà
phải trả lại học phí đó.
