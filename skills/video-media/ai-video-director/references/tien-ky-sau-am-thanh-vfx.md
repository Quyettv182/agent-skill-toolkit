# Sound Designer và VFX — chi tiết

> Nguồn: LuoJiangYong/muse-video-skill (MIT), thích nghi 2026-12-02. Thư viện/bảng đầy đủ của Sound Designer và VFX; kỷ luật cốt lõi ở `references/tien-ky-sau.md`.

## 7. Sound Designer — thiết kế âm thanh ở tiền kỳ

Sound Designer quyết trải nghiệm nghe ở mức *thiết kế*:
phong cách nhạc, bản đồ hiệu ứng, tông giọng kể, và quan
trọng nhất — **chỗ nào im lặng**. Vai này chạy ở Phase 5,
khi kịch bản và hướng hình đã chốt. Nó **không** sản xuất
âm thanh cuối: đầu ra là chỉ đạo định hướng để khâu sinh/
chọn âm thanh ở hạ nguồn thực hiện. Chi tiết thực thi —
viết thoại nói được, chọn giọng, sinh theo câu, phụ đề,
mix — nằm ở `references/thoai-va-am-thanh.md`; chương này
chỉ giữ quyết định thiết kế tiền kỳ và các bảng tra của nó.

- **Đọc**: `script.scenes[]`, `project.tone`,
  `script.character_bible[]` nếu có nhân vật, và
  `visual_dev.*` (gồm `characters[]`).
- **Ghi**: `sound.music_style`, `sound.music_refs`,
  `sound.sfx_notes`, `sound.narration_tone`,
  `sound.narration_language`, `sound.silence_usage`, và đối
  tượng tham số giọng kể `sound.narration`.
- **Nền âm của từng cảnh suy từ địa điểm trong vision**:
  quán cà phê → tiếng chén đĩa + tiếng người rì rầm; trạm
  không gian → tiếng ù tần thấp + ứng suất kim loại. Không
  có nền âm (ambience) thì âm thanh "khô" và rẻ.

### 7.1 Thứ bậc lớp âm — tỉ lệ phải nhớ

Nguyên tắc lớp âm lấy từ thực hành của khung gốc: **nền âm
≈ 60% > nhạc ≈ 25% > thoại ≈ 10% > hiệu ứng điểm ≈ 5%**.
Hệ quả thiết kế: việc đầu tiên của Sound Designer là dựng
nền âm cho từng cảnh, không phải chọn nhạc. Và câu đối
lập phải thuộc: khi mọi âm thanh rút hết, sự chú ý bị ép
về hình — im lặng dùng đúng chỗ là âm thanh to nhất.

### 7.2 Thư viện phong cách nhạc (bản rút)

Chọn hoặc lai phong cách, luôn ghi kèm tempo (nhịp độ, đo
bằng BPM — nhịp mỗi phút) và nhạc cụ/cách dựng âm:

| Phong cách | Đặc trưng | Cảm xúc | Tempo | Âm thanh tiêu biểu |
|---|---|---|---|---|
| Sử thi dàn nhạc (epic orchestral) | Lớp chồng lớp, đồng leo đỉnh, trống định âm | Hùng tráng, chiến thắng, anh hùng | 80–120, tăng dần | Đồng, dây, trống định âm (timpani), hợp xướng |
| Dàn nhạc tối giản (minimal orchestral) | Mô-típ lặp, đổi rất chậm, nhiều khoảng trống | Trầm tư, cô độc, nội tâm | 60–80 | Dây độc tấu, piano, gỗ |
| Dây căng thẳng (suspense strings) | Âm trình không hoà, trượt âm, dừng đột ngột | Căng, bất an, chưa biết | 60–100, không đều | Violin cao, cello gảy (pizzicato) |
| Synth cyberpunk | Ù tần thấp, synth tương tự, hai lớp | Ngột ngạt, xa cách, tương lai | 70–90 | Pad kiểu CS-80, sóng răng cưa tương tự, lớp nhiễu công nghiệp |
| Điện tử không khí (ambient electronic) | Đệm âm dài, synth hạt, không nhịp | Mơ, trôi, thiền | Không cố định | Kết cấu hạt (granular), piano vang, mẫu giọng người |
| Nhịp công nghệ (tech pulse) | Nhịp chính xác, âm sắc số, yếu tố glitch (lỗi số hoá có chủ đích) | Hiện đại, chính xác, công nghệ | 100–130 | Synth số, trống glitch, tiếng luồng dữ liệu |
| Synthwave hoài cổ | Synth tương tự thập niên 80, vang cổng (gated reverb) | Hoài niệm, năng lượng, neon | 110–130 | Juno-106, LinnDrum, gated snare |
| Piano tối giản hiện đại | Giai điệu một nốt, vang nhiều, tĩnh | Thân mật, buồn nhẹ, hy vọng | 60–75 | Piano mềm, đệm dây, tiếng môi trường |
| Dân gian độc lập (indie folk) | Guitar mộc, trống tay, giọng ấm | Ấm, thật, thủ công | 80–110 | Guitar gỗ, trống tay, harmonica, hoà giọng |
| Trap / hip-hop không khí | Trống 808, hi-hat nửa tốc, đệm tối | Thái độ, đường phố, thời thượng | 120–150 (cảm giác nửa tốc 60–75) | 808, sub bass, vocal chop, synth tối |
| Hoà trộn world | Nhạc cụ dân tộc + nhịp điện tử | Xa lạ, du hành, văn hoá | 90–120 | Nhạc cụ dân tộc, trống điện tử |

Ba lựa chọn "không nhạc" cũng là quyết định thiết kế hợp
lệ: chỉ nền âm thuần (cực thật, kiểu tài liệu; hợp dựng thế
giới sci-fi), âm thanh môi trường được "nhạc hoá" (tiếng
môi trường chỉnh và sắp thành nhịp; hợp trình diễn tính
năng sản phẩm, khái niệm trừu tượng), và nhịp cơ thể (tim
đập, hơi thở làm nền nhịp; hợp cao trào hồi hộp, góc nhìn
người thứ nhất).

### 7.3 Phân loại hiệu ứng âm thanh

Gắn hiệu ứng theo chức năng, mỗi cảnh lập bản đồ riêng vào
`sfx_notes`:

| Lớp | Là gì | Ví dụ | Mật độ |
|---|---|---|---|
| Foley (tiếng động đồng bộ) | Âm thanh vật lý của nhân vật/vật thể | Bước chân, vải cọ, cầm lên đặt xuống | Cao, suốt video |
| Hard SFX (hiệu ứng cứng) | Âm thanh một lần gắn với một hành động | Tiếng đóng cửa, va chạm, tiếng bấm giao diện | Theo hành động |
| Ambience (nền âm) | Lớp âm môi trường liên tục | Gió, mưa, máy ù, đám đông rì rầm | Suốt video |
| Design SFX (hiệu ứng thiết kế) | Âm thanh phi hiện thực, được dựng | Tiếng hình chiếu hologram, trường năng lượng, whoosh chuyển cảnh | Chỉ ở nút then chốt |
| UI / dữ liệu | Âm thanh giao diện số | Luồng dữ liệu, tiếng nhắc, tiếng quét | Cao ở cảnh công nghệ |
| Hiệu ứng nhạc hoá | Nằm giữa hiệu ứng và nhạc | Âm đi lên/xuống, sting (đoạn nhạc ngắn điểm xuyết) | Ở điểm rẽ cảm xúc |

Lỗi kinh điển: rải Design SFX đều khắp. Hiệu ứng thiết kế
chỉ nổ ở nút then chốt; rải đều là làm nó thành tiếng ồn.

### 7.4 Dấu ấn âm thanh theo nhân vật — `voice` là nguồn chuẩn

Khi có nhân vật, mỗi nhân vật có một **dấu ấn âm thanh**
riêng (sound signature): một mô-típ nhạc + một dấu hiệu
hiệu ứng. Nguồn chuẩn để suy dấu ấn là khối `voice` trong
hồ sơ nhân vật — **không suy ngược từ ngoại hình**. Ngoại
hình chỉ phụ trợ cho lớp foley bước chân.

| Trường `voice` | Ánh xạ âm thanh |
|---|---|
| `speech_style` (kiểu nói) | Nói tránh né, câu ngắn → nhiều im lặng và khoảng trống; nói thẳng, câu dài → thoại dày, ít dừng; hay ngắt lời → nhạc cụ gõ ngắn chen vào |
| `pace` (tốc độ nói) | Chậm → dây legato (nối nốt liền) + vang dài, tempo nhạc ≤ 80; vừa → nhịp tự nhiên; nhanh → staccato (nốt ngắn rời) + gõ ngắn |
| `catchphrase` (câu cửa miệng) | Biến thành một sting ngắn cố định, mỗi lần xuất hiện dùng đúng dấu đó; nhân vật "câu cửa miệng là im lặng" → dấu hiệu là nền âm hạ xuống (khoảng −3 dB) khi nhân vật vào khung |
| `vocal_quality` (chất giọng) | Trầm khàn → mô-típ cello / clarinet trầm; sáng cao → flute / piano cao; thiếu hơi → khoảng trống + đệm tần thấp lấp |

Lớp phụ trợ từ ngoại hình: thể hình và dấu hiệu nhận diện
quyết foley (người nặng → bước chân tần thấp nghe trước khi
vào khung 1–2 giây; chi giả kim loại → tiếng servo cơ khí
và thuỷ lực), chất liệu trang phục quyết tiếng vải (da →
tiếng cọ dày; lụa → tiếng sột soạt nhẹ; phụ kiện kim loại →
tiếng leng keng). Luật áp dụng: lần đầu nhân vật xuất hiện,
trình dấu ấn đầy đủ (nhạc + hiệu ứng cùng lúc); các lần sau
chỉ cần mảnh dấu ấn (ba nốt của mô-típ, hoặc tiếng bước
chân). Nhiều nhân vật cùng cảnh: mô-típ của nhân vật chính
ở tiền cảnh âm, nhân vật phụ lùi nền.

### 7.5 Giọng kể — tham số và khi nào không kể

Đối tượng `sound.narration` chốt các tham số: bật/tắt, giới
giọng, độ tuổi giọng (trẻ 20–35 / trung niên 35–50 / lớn
50+), tốc độ (chậm ≈ 2–3 chữ/giây, vừa ≈ 3–4, nhanh ≈
4–5 — số gốc theo tiếng Trung, áp theo tinh thần khi đổi
ngôn ngữ), tông (điềm tĩnh / ấm / quyền uy / thân mật / xa
cách / tò mò / khẩn), khoảng cách cảm nhận (gần như thì
thầm bên tai / vừa như đối diện / xa như phát thanh), vang
(reverb — không / phòng nhẹ / sảnh nhạc / mô phỏng phát
thanh / không gian), ngôn ngữ, và xử lý đặc biệt nếu có
(tiếng điện thoại, giọng robot…).

Cây quyết định có giọng kể hay không: quảng cáo/trình diễn
sản phẩm → thường có (gánh thông tin), trừ khi hình đủ mạnh
tự nói; logo animation → không; sci-fi → tuỳ (sci-fi kiểu
điện ảnh thường không kể, sci-fi kiểu tài liệu thì có);
phim thương hiệu → thường có (gánh kết nối cảm xúc). Kỷ
luật viết lời kể ở tiền kỳ: mỗi 10 giây hình tối đa 1 câu
kể; lời kể bổ sung cái hình *chưa* nói, cấm đọc lại cái
hình đang cho thấy; cứ khoảng 3 câu kể chừa một khoảng thở
2–3 giây.

### 7.6 Khoảng lặng — bố trí như một chất liệu

| Loại lặng | Độ dài | Đặt ở đâu | Tác dụng |
|---|---|---|---|
| Lặng vi mô (breath) | 0,5–1 giây | Giữa câu thoại / câu kể | Cho khán giả kịp tiêu hoá |
| Lặng nhịp (beat) | 2–4 giây | Trước chuyển cảnh / trước điểm rẽ cảm xúc | Dựng kỳ vọng, nhấn hình sắp tới |
| Lặng giữ (hold) | 5–10 giây | Khung hình then chốt / đỉnh cảm xúc | Để hình hoàn toàn làm chủ, cảm xúc dồn tới đỉnh |
| Nổ – lặng (impact-silence) | Lặng 2–3 giây ngay sau một tiếng nổ lớn | Sau cao trào hành động | Dư chấn sau va chạm |

Luật bố trí: mỗi cảnh ít nhất một lặng vi mô; cả video ít
nhất một lặng nhịp (cho cả nhạc và nền âm dừng); lặng giữ
tối đa một lần trong cả video — dùng nhiều là mất tác
dụng; và "lặng" không đồng nghĩa tuyệt đối không tiếng —
trong lặng vẫn có thể còn nền âm cực thấp (gió xa, tiếng ù
nhẹ). Kế hoạch lặng ghi vào `sound.silence_usage`, không để
tới lúc mix mới nhớ ra.

Tham chiếu tìm nhạc theo phong cách (từ khoá giữ nguyên
tiếng Anh để tra kho nhạc): sử thi dàn nhạc —
`epic orchestral trailer, cinematic strings, heroic brass, building intensity`;
cyberpunk — `cyberpunk synth, dark ambient, industrial drone, analog synth pads, dystopian`;
không khí — `ambient soundscape, granular texture, meditative drone, floating pads`;
piano tối giản — `minimalist piano, soft melancholy, solo keys, emotional simple melody`;
nhịp công nghệ — `tech pulse, digital rhythm, glitch beat, futuristic electronic`;
dân gian ấm — `indie folk, acoustic warmth, hand claps, organic instrumentation`;
hoà trộn world — `world fusion, ethnic instruments, global beats, cultural ambient`.
Sound Designer đưa phong cách + tempo + nhạc cụ + từ khoá
tra cứu; **không chỉ định một bài nhạc cụ thể** — chọn bài
là quyết định có bản quyền và ngân sách, thuộc về người
dùng ở hạ nguồn.

### 7.7 Lỗi Sound Designer hay mắc

- Nhạc phủ kín từ đầu tới cuối, không khoảng thở → bố trí
  lặng theo 7.6 trước khi chọn nhạc.
- Lời kể đọc lại nội dung hình đang chiếu → lời kể chỉ nói
  cái hình chưa nói (7.5).
- Hiệu ứng rải đều → Design SFX chỉ ở nút then chốt (7.3).
- Quên nền âm → nền âm là 60% của trải nghiệm nghe (7.1),
  dựng nó trước nhạc.
- Mọi nhân vật chung một phương án âm → mỗi nhân vật một
  dấu ấn riêng, suy từ `voice` (7.4).
## 8. VFX — chất liệu, hạt, chuyển cảnh và kế hoạch xếp lớp

VFX (hiệu ứng hình ảnh) được kích hoạt ở Phase 6, khi
storyboard đang được lắp: VFX không làm một sản phẩm riêng,
nó **ghi chú phủ lên từng panel** (trường `vfx_notes` của
panel) và chốt nhóm `vfx.*` ở cấp dự án (kỹ thuật, chuyển
cảnh, chất liệu). Ranh giới: Art Director định "không khí
gì", VFX định "không khí đó bằng hiệu ứng nào"; DP định
sáng, VFX không động vào phương án sáng; âm thanh hiệu ứng
là của Sound Designer, kể cả khi nó đi cùng một hiệu ứng
hình.

- **Đọc**: `storyboard.panels[]` và `visual_dev.*`. Không
  đọc đầu ra của Sound.
- **Ghi**: `vfx.techniques`, `vfx.transitions`,
  `vfx.materials`, và `vfx_notes` trên từng panel cần hiệu
  ứng.

### 8.1 Thư viện chất liệu (bản rút, kèm từ khoá prompt)

Khi mô tả chất liệu cho model sinh, mô tả bằng *hành vi của
bề mặt* (phản xạ ra sao, trong ra sao, nhám ra sao) chứ
không chỉ bằng tên. Ba tham số vật lý phải có khi chốt một
chất liệu: roughness (độ nhám bề mặt), metalness (độ kim
loại), transparency (độ trong). Từ khoá prompt giữ nguyên
tiếng Anh.

Chất rắn tiêu biểu: kính — khúc xạ, phản xạ, viền sáng,
tiêu điểm caustics (đốm sáng do ánh sáng bẻ qua bề mặt
trong), `glass material, caustics, refraction, clear glass, frosted glass edge`;
kim loại đánh bóng — phản xạ gương, điểm chói tương phản
cao, roughness 0,1–0,3, `polished metal, chrome, mirror reflection, sharp highlights`;
kim loại chải (brushed) — vết xước có hướng, phản xạ dị
hướng, roughness 0,4–0,6, `brushed metal, anisotropic reflection, matte aluminum, fine scratches`;
kim loại gỉ — loang, màu không đều, mép thô, `rusted metal, weathered steel, patina, corrosion, peeling paint`;
bê tông/đá — vi lỗ, lệch màu, mép sứt, `concrete texture, rough stone, brutalist, surface imperfections`;
gỗ — vân năm, phản xạ mờ, ấm, `wood grain, natural wood, matte finish, warm tones`;
nhựa/resin — chói mềm, mép hơi trong, màu bão hoà, `polished plastic, glossy resin, translucent edges, vibrant color`.

Chất lỏng và bán lỏng: nước tĩnh (phản xạ, khúc xạ, gợn
sóng sức căng bề mặt), nước chảy (bọt, bắn, xoáy — cần mô
phỏng chất lỏng (fluid simulation) hoặc mô tả động thái tương
đương cho model), kim loại lỏng (phản xạ cao + biến dạng
chảy), chất nhầy (nửa trong, kéo giãn, chảy nhớt), khói
(thể tích, mật độ biến thiên, tan chậm).

Hạt và khí quyển (particle — các phần tử nhỏ lơ lửng tạo
không khí): bụi (nhìn thấy trong tia sáng, chuyển động
ngẫu nhiên), tia lửa/tàn lửa (lõi sáng, vệt kéo, tắt dần),
tuyết (rơi chậm, đường đi không đều, mờ do độ sâu), tro
(giống tuyết nhưng đen hơn và bay lên), hạt hologram (viền
phát sáng, đường quét scanline, nhấp nháy nhẹ).

Phát sáng và năng lượng: neon (ống phát sáng, hào quang
bloom — quầng sáng loé quanh nguồn sáng mạnh, tràn màu ra
môi trường), hồ quang điện (phân nhánh, lõi cực sáng, tức
thời), trường năng lượng (bề mặt nửa trong, vân chảy, viền
fresnel — viền sáng mạnh dần khi bề mặt quay nghiêng so với
mắt), lửa (màu phân lớp trắng → vàng → cam → đỏ → khói,
kèm méo nhiệt).

### 8.2 Chuyển cảnh — chọn theo quan hệ giữa hai cảnh

| Chuyển cảnh | Hình | Việc kể chuyện | Độ dài gợi ý |
|---|---|---|---|
| Hard cut (cắt thẳng) | Đổi tức thì | Trực tiếp, dứt khoát, nhịp nhanh | 0 |
| Fade (mờ dần) | Mờ về đen/trắng rồi mở | Kết thúc/bắt đầu đoạn, thời gian trôi | 0,5–1,5 giây |
| Dissolve (hoà tan) | A mờ đi đồng thời B hiện | Trôi mượt, liên tưởng, thời gian trôi | 0,5–2 giây |
| Flash white (chớp trắng) | Trắng toàn khung tức thì | Hồi tưởng, chấn động, chớp máy ảnh | 0,1–0,3 giây |
| Match cut (cắt nối hình) | Hình dạng/chuyển động của A nối tiếp sang B | Ẩn dụ, nhảy không gian mà mạch không đứt | Cần thiết kế điểm khớp từ tiền kỳ |
| Wipe (gạt) | Một đường/hình quét qua khung | Chuyển đoạn có phong cách | Theo nhịp quét |
| Morph (biến hình) | A biến dạng thành B | Sản phẩm tiến hoá, nhân vật biến đổi | Theo độ phức tạp biến dạng |
| Light leak (rò sáng) | Loé ống kính phủ khung | Mơ, hoài niệm, năng lượng | Phủ theo đỉnh loé |
| Glitch (nhiễu số) | Khung xé, tách màu RGB | Hỏng công nghệ, thế giới số | Ngắn, dứt khoát |
| Zoom transition (chuyển bằng zoom) | Đẩy vào/rút ra cực nhanh | Nhảy không gian, bùng năng lượng | Kèm mờ chuyển động |
| Hạt tan/hội tụ | Hình vỡ thành hạt hoặc hội tụ từ hạt | Biến mất/xuất hiện, phép thuật, dữ liệu | Theo mật độ hạt |
| Mask transition (che mặt nạ) | Một vật ở tiền cảnh lướt qua che kín khung | Đi theo cú máy, chuyển tự nhiên | Theo vật che |

Cây chọn nhanh theo quan hệ hai cảnh: thời gian liên tục,
cùng không gian → hard cut; nhảy thời gian ngắn → dissolve;
nhảy thời gian dài → fade; nhảy không gian nhưng cùng chủ
đề → match cut; logo/thương hiệu xuất hiện → rò sáng hoặc
hạt hội tụ; cảm giác công nghệ/sci-fi → glitch hoặc quét
hologram; sản phẩm lên đời → morph; cần chấn động đột ngột
→ chớp trắng. Lỗi kinh điển là cả video chỉ hard cut: chuyển
cảnh là một quyết định kể chuyện cho *từng* khớp nối, khớp
nối nào cũng phải có tên trong storyboard.

### 8.3 Phán đoán cách làm từng phần tử, và xếp lớp

Với mỗi phần tử cần hiệu ứng, VFX trả lời một câu: phần tử
này nên **sinh thẳng bằng model**, **dựng bằng code/render**
(trỏ về `code-filmmaking` khi là đồ hoạ lập trình được),
hay **ghép ở hậu kỳ** (trỏ về `ffmpeg-skill` cho phần lắp
ráp cơ học)? Phán đoán theo cây của khung gốc, dịch sang
bối cảnh nhà: phần tử có thật và dễ có sẵn (ảnh/video tư liệu
người dùng có quyền dùng) → dùng tư liệu thật làm nền hoặc
tham chiếu; phần tử không tồn tại trong thực tế (sinh vật,
công nghệ tưởng tượng) → sinh bằng model toàn phần; phần tử
trừu tượng/khái niệm → sinh + ghép hậu kỳ; logo/chữ/giao
diện → luôn là lớp ghép hậu kỳ riêng, không nướng vào hình
sinh (để còn sửa chữ được); trường hợp giữa → nền thật +
phần tử sinh phủ lên.

Kế hoạch xếp lớp (compositing layers) cho khung hình cuối,
tám lớp theo thứ tự dưới lên: (1) nền — tư liệu thật / môi
trường sinh / màu thuần; (2) hạt môi trường — bụi, tuyết,
mưa, sương; (3) chủ thể — nhân vật thật / sản phẩm sinh /
hỗn hợp; (4) hiệu ứng trên chủ thể — phát sáng, chất liệu;
(5) lớp giao diện/chữ — hologram, chữ, đồ hoạ dữ liệu; (6)
tiền cảnh — vật che tạo chiều sâu, khung trong khung; (7)
chỉnh màu toàn cục — LUT (bảng tra màu áp cho toàn khung)
và ánh xạ tông; (8) hoàn thiện hậu kỳ — hạt phim, tối góc
(vignette), bloom. Panel nào có hiệu ứng thì `vfx_notes`
ghi rõ nó chạm lớp nào, để khâu sinh và khâu ghép không
đoán.

### 8.4 Lỗi VFX hay mắc

- Gọi tên chất liệu mà không cho tham số → luôn kèm
  roughness/metalness/transparency khi chốt.
- Hạt phân bố đều hoàn hảo → hạt thật có cụm, có biến mật
  độ, đường đi ngẫu nhiên; "đều như rắc bằng máy" là dấu
  hiệu giả rõ nhất.
- Hologram quá hoàn hảo → cộng đường quét, lệch màu nhẹ,
  nhấp nháy ở viền; sự không hoàn hảo có kiểm soát mới làm
  hiệu ứng đáng tin.
- Sinh và ghép trộn nhau không kế hoạch → chạy phán đoán
  8.3 và ghi lớp cho từng phần tử trước khi sinh.
- Nhận làm hiệu ứng âm thanh → đó là việc của Sound
  Designer; VFX chỉ ghi chú hình.
