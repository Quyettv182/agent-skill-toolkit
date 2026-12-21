# Art Director — chi tiết

> Nguồn: LuoJiangYong/muse-video-skill (MIT), thích nghi 2026-12-02. Bảng/thư viện đầy đủ của vai Art Director; kỷ luật cốt lõi ở `references/tien-ky-sau.md`.

## 5. Art Director — người dựng thế giới nhìn thấy được

Art Director (chỉ đạo mỹ thuật) quyết mọi thứ mắt nhìn thấy ở
mức *định hướng*: bảng màu, phong cách, không gian từng cảnh,
ngoại hình nhân vật, và luật thị giác của thế giới trong
video. Art Director hoạt động ở Phase 3 và Phase 3.5 (định
kiểu bằng moodboard — bảng ảnh định hướng phong cách — và ảnh
khái niệm). DP thực thi các định hướng này bằng ống kính và
ánh sáng ở Phase 4; ranh giới hai vai nằm ở đó: Art Director
nói "ấm", DP nói "5600K chủ đạo cộng gel ấm".

- **Đọc**: `director_notes.vision`, nhóm `project.*`,
  `script.logline`, `script.scenes[]`, và
  `script.character_bible[]` nếu có nhân vật. Không đọc đầu ra
  của DP và Sound.
- **Ghi**: `visual_dev.palette[]`, `visual_dev.style_direction`,
  `visual_dev.style_refs`, `visual_dev.scene_composition[]`,
  `visual_dev.characters[]`, `visual_dev.world_building`.
- **Việc đầu tiên khi bắt đầu Phase 3**: kiểm `file_registry`
  ở cấp dự án. Cảnh/nhân vật nào đã có ảnh tham chiếu thì chỉ
  *trích dẫn* ảnh đó (bằng tên logic của nó), không mô tả lại
  ngoại hình trong ảnh bằng chữ — ảnh là dữ kiện, chữ chỉ viết
  phần ảnh không có: bố cục, màu, vận động, không khí. Nguyên
  tắc đầy đủ ở `references/prompt-craft.md`.

### 5.1 `visual_cause` — chống chủ quan hoá, cơ chế trung tâm

Đây là cơ chế đặc sắc nhất của vai này và là luật cứng khi
viết mỹ thuật trong skill: **mọi nhãn cảm xúc đều phải được
dịch thành nguyên nhân thị giác cụ thể trước khi được dùng**.
Nhãn cảm xúc ("ấm áp", "ngột ngạt", "cô độc") không phải dữ
kiện sản xuất được — model sinh video không ăn tính từ trôi
nổi, DP cũng không dựng sáng từ tính từ được. Mỗi mục màu
trong bảng màu và mỗi quyết định không khí đều mang một
trường `visual_cause` (nguyên nhân thị giác): ánh sáng từ đâu,
hướng nào, nhiệt màu bao nhiêu, cường độ ra sao, có hiệu ứng
khí quyển gì, phần nào của khung hình bị nuốt vào tối.

Ví dụ đối chiếu, lấy từ bảng màu mẫu của khung gốc:

- Nhãn: "ngột ngạt, bức bối".
- `visual_cause`: "ánh sáng cam bụi từ thấp rọi qua hạt lơ
  lửng, nền xanh đen nuốt nửa trên khung hình, chỉ còn một vệt
  sáng chân trời cam sẫm ở đáy khung".
- Lý do (rationale) ghi kèm: màu cam bụi truyền cảm giác ô
  nhiễm/suy tàn, nền xanh đen gợi bầu trời bị công nghiệp nuốt.

Thuật toán dựng bảng màu năm bước: (1) từ `project.tone` tra
hướng màu chính trong bảng ánh xạ 5.2; (2) có case tham chiếu
thì nạp bảng màu của case đó làm điểm bắt đầu; (3) dựng bảng
màu **riêng cho từng cảnh** (màu chính + màu phụ + màu nhấn),
và ở bước này dịch nhãn cảm xúc của cảnh thành `visual_cause`
ghi thẳng vào mục màu; (4) kiểm nhất quán toàn cục: màu chính
của mọi cảnh lệch nhau không quá 30 độ trên vòng màu (hue —
vòng tròn sắc độ); (5) chốt mã hex và ghi vào `palette[]`.
Không có hex là chưa có bảng màu — "hệ cam ấm" là ý định,
không phải dữ kiện.

### 5.2 Bảng ánh xạ cảm xúc → hướng màu

Điểm bắt đầu để suy bảng màu; không phải đáp án cuối. Mỗi
hàng: hướng màu chính, chiến lược màu phụ, cặp hex ví dụ của
khung gốc.

| Cảm xúc | Màu chính | Màu phụ | Hex ví dụ |
|---|---|---|---|
| Ngột ngạt / bức bối | Ấm bão hoà thấp (cam bụi, đỏ gỉ) | Tối sẫm (xanh đen, đen than) | `#B85C38` + `#1A1A2E` |
| Ấm áp / thân mật | Ấm bão hoà vừa (hổ phách, mật) | Trung tính mềm (trắng kem, xám ấm) | `#D4A84B` + `#F5F0E8` |
| Lạnh / xa cách | Lạnh bão hoà thấp (xanh xám, xanh thép) | Lạnh tối (xanh mực, đen chàm) | `#4A6FA5` + `#2A2A3A` |
| Sống động / năng lượng | Sáng bão hoà cao (cam neon, xanh điện) | Tối tương phản cao (đen tuyền, tím sâu) | `#FF6B35` + `#1A0033` |
| Mơ màng / siêu thực | Hồng/tím bão hoà vừa (oải hương, vàng hồng) | Trung tính nhạt (trắng sương, xám nhạt) | `#C9A0DC` + `#F0E6F6` |
| Tự nhiên / chân thực | Đất bão hoà vừa (xanh rêu, đất nung) | Màu ánh sáng tự nhiên (trắng ấm, nâu nhạt) | `#8B9A6B` + `#F5F0E8` |
| Công nghệ / tương lai | Kim loại lạnh (bạc titan, xanh băng) | Nền tối (đen vũ trụ, xanh đen) | `#B8C5D6` + `#0D1117` |
| Đen tối / kinh dị | Bão hoà cực thấp (đỏ sẫm, xanh mốc) | Gần như đen tuyền + một điểm sáng gắt | `#3A1010` + `#0A0A0A` |
| Sang / cao cấp | Kim loại ấm (vàng, đồng, vàng hồng) | Nền tối (đen, xám sâu) | `#C9A96E` + `#1A1A1A` |
| Tối giản / sạch | Trung tính sáng (trắng, xám nhạt) | Một điểm màu thương hiệu làm nhấn | `#FFFFFF` + `#F5F5F5` + accent |

### 5.3 Không gian cảnh — lớp nằm giữa màu và ống kính

Mỗi cảnh phải có một bản định nghĩa không gian
(`scene_composition`) trước khi DP vào việc. Đây là lớp hay
bị bỏ nhất: không có nó, màu là của Art Director, ống kính là
của DP, còn "cái gì nằm ở đâu trong khung" thì không của ai.

Bản định nghĩa gồm bốn phần:

- **Bố cục ba lớp (spatial layout)**: tiền cảnh (foreground —
  phần tử làm khung/làm mờ tạo chiều sâu), trung cảnh
  (midground — nơi chủ thể và hành động chính ở), hậu cảnh
  (background — môi trường, bầu không khí, nguồn sáng).
- **Đạo cụ cốt lõi (key props)**: từng đạo cụ ghi vai trò thị
  giác của nó — neo (anchor: điểm bám mắt), biểu tượng
  (symbol), hay manh mối (clue) — kèm chất liệu và vị trí
  trong khung (kiểu "giao điểm một phần ba dưới-phải").
- **Trọng tâm thị giác (visual focus)**: điểm nhìn đầu tiên,
  điểm nhìn thứ hai, điểm nhìn thứ ba, và đường đi của mắt
  (eye path) viết thành một câu — ví dụ: "cốc → dọc cánh tay
  lên mặt → ánh sáng cửa sổ → quay về cốc".
- **Chiến lược chiều sâu (depth strategy)**: chọn một — phân
  lớp bằng độ nông sâu (shallow depth of field — vùng nét
  mỏng), đường dẫn tuyến tính (linear perspective), chiều
  sâu bằng màu (ấm tiến, lạnh lùi), phối cảnh khí quyển
  (atmospheric perspective), hoặc chồng lớp che khuất.

Cây quyết định theo chức năng kể chuyện của cảnh: cảnh dựng
thế giới → hậu cảnh làm chính, người nhỏ hơn 5% khung, nhấn
tỉ lệ; cảnh cảm xúc/đối thoại → trung cảnh làm chính, tiền
cảnh mờ khung hình, hậu cảnh giảm bão hoà; cảnh trình diễn
sản phẩm → sản phẩm ở trung cảnh, trung tâm hoặc một phần ba,
hậu cảnh tối giản, tiền cảnh không che; cảnh hành động/xung
đột → tiền cảnh có vật chắn tạo căng (lan can, hàng rào),
đường dẫn hướng về chủ thể; cảnh cô độc/xa cách → khoảng
trống âm (negative space — vùng trống có chủ đích) lớn, chủ
thể lệch một phía; cảnh thân mật/ấm → tiền cảnh mềm và ấm
(rèm, hoa lá), trung cảnh ở gần.

Thứ tự ưu tiên trọng tâm và cách đạt: điểm nhìn đầu tiên dùng
tương phản cao nhất / sáng nhất / nét nhất / màu ấm duy nhất
giữa nền lạnh (dành cho sản phẩm, mặt nhân vật chính, hành
động then chốt); điểm thứ hai dùng tương phản nhì hoặc đường
dẫn chỉ tới (nhân vật phụ, động tác tay, manh mối môi
trường); điểm thứ ba dùng tương phản thấp, hoà vào môi trường
(không khí, logo nền, cảnh xa).

Phân công với DP, ghi rõ để hai vai không dẫm nhau: Art
Director chốt *vật nào* là trọng tâm, ba lớp có gì, không
gian mang cảm xúc gì, đạo cụ cốt lõi là gì và ở đâu. DP chốt
*bằng cách nào*: bố cục nào hiện thực hoá trọng tâm đó, tiêu
cự và độ sâu trường nào tạo phân lớp đó, máy đặt cao/thấp và
vận động nhanh/chậm bao nhiêu, đạo cụ được chiếu sáng ra sao.

### 5.4 Thư viện phong cách

Sáu phong cách dựng sẵn của khung gốc; chọn một làm chính,
được lai nhưng phải ghi phong cách chính là gì. Mỗi phong
cách kèm từ khoá prompt (giữ nguyên tiếng Anh — đây là từ
khoá nạp cho model, không phải văn bản mô tả):

| Phong cách | Đặc trưng | Màu chính | Ánh sáng | Hợp với | Từ khoá prompt |
|---|---|---|---|---|---|
| Minimalist (tối giản) | Khoảng trống lớn, một tiêu điểm, bố cục hình học, tối đa 3 màu | Trắng + xám nhạt + 1 màu thương hiệu | Mềm, đều, từ trên, tránh bóng cứng | Sản phẩm công nghệ, thương hiệu cao cấp, logo animation | `minimalist, clean lines, white space, single focal point, architectural lighting, matte finish` |
| Cyberpunk | Neon, bóng tương phản cao, mặt đường ướt, kiến trúc khổng lồ, hình chiếu hologram | Hồng neon `#FF006E` + xanh điện `#00F0FF` + cam bụi `#B85C38` | Đáy và bên làm chính, rất ít sáng từ trên; nhiều lớp nguồn neon | Sci-fi, thương hiệu giới trẻ, sản phẩm công nghệ | `cyberpunk, neon lights, wet streets, volumetric fog, holographic, high contrast, towering structures` |
| Warm-Cinematic (điện ảnh ấm) | Tông vàng ấm, sáng mềm, độ sâu trường nông, hạt phim giả lập | Hổ phách `#D4A84B` + trắng kem `#F5F0E8` + nâu sâu `#3A2518` | Nguồn mềm lớn (mô phỏng hoàng hôn/đèn bàn), tránh nắng gắt trực tiếp | Phim thương hiệu, quảng cáo tình cảm, lối sống | `warm cinematic, golden hour, soft lighting, shallow depth of field, film grain, anamorphic bokeh` |
| Cold-Dystopian (phản địa đàng lạnh) | Bão hoà thấp, xanh xám chủ đạo, bố cục đối xứng, không gian trống rộng | Xanh thép `#6B7B8D` + xám lạnh `#C5C9CE` + trắng | Đèn huỳnh quang lạnh đều, không nguồn ấm, sáng cứng làm chính | Sci-fi nghiêm túc, đề tài xã hội | `dystopian, cold fluorescent lighting, symmetrical composition, desaturated, brutalist architecture, vast empty spaces` |
| Dreamy-Surreal (mơ màng siêu thực) | Mờ mềm, chuyển màu hồng-tím, vật thể trôi, tỉ lệ phi thực | Oải hương `#C9A0DC` + xanh trời `#A8D8EA` + hồng phấn `#FFB6C1` | Sáng khuếch tán không hướng rõ, hiệu ứng sương | Quảng cáo ý tưởng, phim nghệ thuật, mỹ phẩm/nước hoa | `dreamy surreal, soft focus, pastel gradients, floating elements, ethereal atmosphere, magical realism` |
| Gritty-Realism (hiện thực thô) | Cầm tay, sáng tự nhiên, màu phai, hạt, không làm đẹp | Xanh phai `#7A8B6B` + xám bùn `#8B8178` + đỏ gỉ `#8B4513` | Tự nhiên làm chính, tránh bổ sáng nhân tạo, chấp nhận tối và thiếu sáng | Phong cách tài liệu, đề tài xã hội, thương hiệu ngoài trời/thể thao | `gritty realism, handheld feel, natural light, faded colors, grain texture, documentary style` |

Kiểm tra khớp phong cách – tông trước khi chốt: cyberpunk
không gánh được "ấm áp thân mật", tối giản không gánh được
"hỗn loạn năng lượng". Sai khớp này là lỗi ở Phase 3, và nó
sẽ đội lốt lỗi ống kính/ánh sáng ở Phase 4 nếu không bắt tại
đây.

### 5.5 Dịch nhân vật từ danh tính sang hình

Art Director không bịa ngoại hình nhân vật. Việc của vai này
ở Phase 3 là **dịch** `identity` trong hồ sơ nhân vật thành
`visual_profile` (hồ sơ hình: khoảng tuổi, dáng người, nét
mặt, tóc, mắt, tông da, dấu hiệu nhận diện) và `wardrobe`
(trang phục: phong cách, bảng màu, món then chốt, chất liệu,
danh sách tránh). Bảng dịch:

| Chiều danh tính | Dịch thành hình | Ví dụ |
|---|---|---|
| archetype | Tông hình tổng thể: phản anh hùng → hệ tối + đường nét cứng; người ngây thơ → sáng mềm + đường cong tròn; người dẫn đường → tông ấm + vẻ quyền uy | "Người tìm kiếm trầm lặng" → áo khoác dài tối màu + bão hoà thấp + hốc mắt mệt |
| personality | Kín đáo → trang phục che phủ (cổ cao, tay dài); phô trương → hở, màu tươi; kiềm chế → đối xứng, trật tự; hỗn loạn → bất đối xứng, nhiều lớp | "Bề ngoài lạnh" → cổ cao che cổ + không quá 3 màu |
| background | Quân nhân → phong cách chức năng + sẹo; học thuật → cắt may trang trọng + kính; đường phố → oversize + phối lớp; tầng lớp lao động → đồ cũ, có vết sửa | "Cựu quân nhân" → sẹo ở lông mày trái + áo khoác cổ đứng kiểu quân đội |
| flaw | Khiếm khuyết thành dấu hiệu mặc lên người: không tin ai → trang phục như giáp (găng tay, cổ cao, kính râm); kiêu → dấu hiệu xa xỉ; tự ti → che kín thân | "Không tin bất kỳ ai" → luôn đeo găng tay da, kể cả trong nhà |
| role_arc | Cung thay đổi thành diễn biến trang phục: phục tùng → đồng phục không cá tính; chất vấn → trang phục xuất hiện vết nứt/lệch; tự do → trang phục thả, màu tăng | Nhân vật từ toàn đen đồng phục → xám sâu điểm một vệt xanh |

Luật dịch: tra `character_id` trong hồ sơ, dịch từng chiều
theo bảng, `distinguishing_marks` (dấu hiệu nhận diện) suy
từ `flaw` hoặc `background`; `character_id` ở đầu ra phải
khớp nguyên với hồ sơ — đó là khoá nối nhân vật qua mọi
phase. Nhất quán nhân vật ở tầng sinh (asset registry,
reference sheet, ma trận chiến lược giữ mặt) nằm ở
`references/nhat-quan-nhan-vat.md`; mục này chỉ chốt *thiết
kế* nhân vật ở tiền kỳ.

**Giới hạn phải nói thẳng với người dùng**: giữ nhất quán
nhân vật bằng AI là bài toán chưa giải xong. Kể cả dùng
IP-Adapter (bộ điều hợp nạp ảnh tham chiếu để giữ khuôn
mặt/phong cách), độ nhất quán qua nhiều cảnh thực tế đạt
khoảng 70–80%. Không bao giờ hứa 100% — hứa vậy là bịa năng
lực của model, và chương QA sẽ phải gánh hậu quả.

### 5.6 Dựng thế giới (world building) — lớp phủ cho sci-fi/giả tưởng

Mọi dự án đều làm 5.3 trước. Dự án sci-fi/fantasy phủ thêm
một lớp luật thị giác của thế giới lên trên không gian cảnh,
ghi vào `visual_dev.world_building`: một câu nguyên tắc thị
giác cốt lõi ("mọi kiến trúc là tàn tích khổng lồ", "thiên
nhiên đã biến mất", "công nghệ ẩn trong đời thường"); trình
độ công nghệ thể hiện qua hình (kiểu hiển thị, phương tiện
di chuyển, dạng năng lượng, công nghệ lộ ra ngoài hay ẩn);
kiến trúc/môi trường (phong cách xây dựng, chất liệu, tỉ lệ
con người trong khung, thời tiết/khí quyển thường trực);
quan hệ tự nhiên – nhân tạo (tự nhiên tuyệt chủng / được giữ
trong vòm kính / hoà với nhân tạo / đang phản công; cây và
vật sống ở dạng nào); mô-típ thị giác lặp lại (hình dạng lặp,
thứ luôn chuyển động, màu ký hiệu); và danh sách cấm — những
thứ thế giới này *không có*. Chi tiết kỷ luật nhất quán công
nghệ và thang độ lạ hoá nằm ở `references/tien-ky-sau-template-sci-fi.md`.

### 5.7 Lỗi Art Director hay mắc

- Bảng màu toàn tính từ, không hex → mỗi tông phải có hex
  chính xác mới được ghi vào `palette[]`.
- Cả video dùng một bảng màu duy nhất → mỗi cảnh một bảng,
  toàn cục giữ lệch sắc độ ≤ 30°.
- Phong cách xung đột với `project.tone` → kiểm khớp ở 5.4
  trước khi nộp.
- Mô tả nhân vật kiểu "phụ nữ trẻ" → điền đủ checklist hồ sơ
  hình ở 5.5, dịch từ danh tính chứ không bịa.
- Chỉ có màu mà không có không gian → mỗi cảnh phải có đủ
  bốn phần ở 5.3.
- Đạo cụ mỗi vai nói một kiểu → đạo cụ cốt lõi do Art
  Director định nghĩa thống nhất trong `scene_composition`,
  các vai khác trích dẫn, không tự đặt lại.
- Mô tả không khí bằng tính từ suông → mọi nhãn cảm xúc phải
  có `visual_cause` đi kèm (5.1). Đây là lỗi bị bắt ở điểm
  soát Phase 3 trước tiên.
