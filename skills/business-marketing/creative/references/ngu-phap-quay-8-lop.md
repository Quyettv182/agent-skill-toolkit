# Ngữ pháp quay 8 lớp cho video

Nạp file này khi viết prompt sinh video hoặc brief quay. Rút từ mode quay sản phẩm của skill nguồn. Các công cụ sinh video được huấn luyện trên ngôn ngữ điện ảnh — hãy nói đúng ngôn ngữ đó. Đây là sàn, không phải trần: tình huống đòi đường tốt hơn thì đi đường đó và nói lý do.

## Nguyên tắc khung nguồn: sinh từ ảnh thắng sinh từ chữ

Sinh video từ một ảnh tĩnh đã duyệt (I2V) cho một cảnh quay có đạo diễn: khung hình đầu chính là ảnh đã duyệt, sản phẩm bị khoá, mỗi lần lặp chỉ đổi chuyển động mà không quay xổ số lại sản phẩm. Sinh từ chữ (T2V) là xổ số — chỉ dùng khi không có ảnh nguồn nào tồn tại hoặc đang khám phá chính bố cục. Chưa có ảnh duyệt thì làm ảnh trước (trỏ `smb_product_shots` cho ảnh sản phẩm thật).

**Luật prompt I2V:** mô tả **chuyển động**, không mô tả lại cảnh — model đã nhìn thấy khung đầu. Viết "camera quay chậm sang phải, nhãn xoay vào tầm nhìn, phản chiếu quét qua mặt kính", không viết "một cái chai trên bàn".

## Tám lớp

Kỷ luật mặc định: bản nháp chạy 4–5 lớp, bản sản xuất và bản hero chạy đủ 8. Chỉ bỏ một lớp khi nó thật sự không thêm gì cho cảnh.

```
1 CHỦ THỂ     Cái gì trong khung, chính xác (chất liệu, trạng thái, vị trí)
2 CẢM XÚC     Cảm giác cảnh gợi lên (khao khát, yên tĩnh, khẩn trương)
3 QUANG HỌC   Ống kính + khẩu độ: "85mm prime f/1.4", "100mm macro f/2.8"
4 CHUYỂN ĐỘNG Cách quay có tên gọi: "dolly in chậm", không bao giờ "camera tiến về trước"
5 ÁNH SÁNG    Thuật ngữ quay phim: "ánh sáng Rembrandt", "giờ vàng", "sáng viền"
6 PHONG CÁCH  Màu + thân máy: "màu teal-cam, hạt phim, quay trên Arri Alexa"
7 ÂM THANH    Chỉ khi model tự sinh: "tiếng phòng nền, không nhạc"
8 LIÊN TỤC    Bộ nhiều cảnh: lặp nguyên văn cụm trang phục/đạo cụ/ánh sáng giữa các cảnh
```

**Yếu:** "Một cuốn sổ da trên mặt gỗ"
**Mạnh:** "Cận cảnh cực gần một cuốn sổ bìa da khâu tay, ánh sáng bên ấm màu hổ phách đổ bóng dài qua vân da, 100mm macro f/2.8, quay vòng 180 độ chậm lộ rõ độ patina và đường chỉ, độ sâu trường nông với nền bokeh tối, quay trên Arri Alexa, hạt phim analog ấm, không chữ phủ"

### Từ vựng điện ảnh (dùng đúng các thuật ngữ này)

- **Camera:** dolly in chậm · kéo ra (pull back) · quay vòng mượt / vòng cung 180 độ · crane đi lên · push-in góc thấp · tracking shot · steadicam bám theo · whip pan · rack focus · khung tĩnh khoá chết
- **Ống kính:** 85mm prime f/1.4 (sản phẩm/chân dung, bokeh mịn) · 35mm f/2.8 (bối cảnh môi trường) · 100mm macro f/2.8 (chất liệu) · 24mm f/5.6 (mở cảnh)
- **Ánh sáng:** Rembrandt · butterfly · sáng viền / ngược sáng thành bóng · giờ vàng · softbox studio · chiaroscuro (tương phản sáng tối mạnh)
- **Màu:** teal và cam · tông lạnh giảm bão hoà · hạt phim analog ấm · tương phản cao đen sâu

### Lặp có kỷ luật hạt giống

Công cụ nào hỗ trợ hạt giống (seed) thì cố định seed trong lúc lặp prompt — nó cô lập được thay đổi của câu chữ. **Đổi một lớp mỗi vòng lặp.** Ghi seed vào manifest để bản sản xuất quay lại khớp bản nháp.

## Năm phong cách chuyển động — khớp chuyển động với định vị

Chuyển động sai làm sản phẩm rẻ đi nhanh hơn ánh sáng sai. Vòng nháp chọn 3–5 hướng hợp, sinh nháp, trình đã xếp hạng.

| Phong cách | Hợp với | Tránh cho |
|---|---|---|
| **Lộ diện chậm (Slow Reveal)** | Sang trọng, làm đẹp, ẩm thực | Thứ cần năng lượng |
| **Quay quanh trưng bày (Orbit Showcase)** | Thực dụng, TMĐT, đồng hồ | Thương hiệu đặt tâm trạng lên đầu |
| **Bay lơ lửng cao cấp (Floating Premium)** | Công nghệ, gadget cao cấp | Thương hiệu mộc mạc/hữu cơ |
| **Năng lượng động (Dynamic Energy)** | Thể thao, game, bán lẻ táo bạo | Sang trọng (tốc độ đọc thành rẻ) |
| **Bối cảnh đời sống (Contextual/Lifestyle)** | Thời trang, nhà cửa, ẩm thực, bán lẻ gần gũi | Công nghệ nặng thông số |

- **Lộ diện chậm** — mặc định của hàng sang: "Push-in điện ảnh chậm về phía [sản phẩm], chuyển động mượt sang trọng, đèn spotlight kịch tính với dịch chuyển sáng nhẹ, hạt bụi bay trong tia sáng, lộ diện quảng cáo cao cấp, nhịp sang trọng." Biến thể: sáng dần như bình minh · quét sáng bên hông (điêu khắc) · hiện ra từ bóng tối (bí ẩn).
- **Quay quanh trưng bày** — giàu thông tin mà vẫn cao cấp được: "Camera quay vòng mượt quanh [sản phẩm], vòng cung 180 độ sang trọng, ánh sáng dịch chuyển lộ các mặt khác nhau, sản phẩm chính giữa tuyệt đối, trưng bày chuyên nghiệp, chuyển động liên tục mượt." Biến thể: quay góc thấp (hùng vĩ) · nửa vòng rồi quay lại · quay + zoom chậm.
- **Bay lơ lửng cao cấp** — không trọng lượng, mơ màng, vẻ ra mắt công nghệ: "[Sản phẩm] lơ lửng không trọng lượng, đu đưa nhẹ với vi chuyển động, trôi xoay mềm, môi trường tối giản sạch, chuyển động mơ màng thanh thoát, thẩm mỹ công nghệ cao cấp." Biến thể: trường hạt nhẹ · gợn sáng · chuyển động "thở".
- **Năng lượng động** — va chạm và tốc độ: "Lộ diện động của [sản phẩm], quét camera nhanh với góc kịch tính, khoảnh khắc va chạm, thay đổi sáng táo bạo, năng lượng động học, thẩm mỹ quảng cáo thể thao." Biến thể: lộ diện whip-pan · crash zoom · nhịp stop-motion theo beat.
- **Bối cảnh đời sống** — sản phẩm trong chuyển động đáng tin: "[Sản phẩm] trong [bối cảnh], chuyển động môi trường tự nhiên: [tay với lấy / gió / hơi nước / sáng dịch chuyển], chất lượng quảng cáo lifestyle, chân thật không sản xuất quá tay." Biến thể: dịch chuyển sáng buổi sáng · tay với/cầm lấy · hơi nước ngưng tụ.

Gợi ý theo ngành: công nghệ = phản chiếu có kiểm soát quét qua kim loại, đèn chỉ thị phát sáng nhẹ; thời trang = vải chảy tự nhiên và gió; ẩm thực = hơi nước/rót/nhỏ giọt đang chuyển động; trang sức = ánh sáng nhảy trên các mặt cắt (có kiểm soát, không bao giờ hỗn loạn); nội thất = sáng cửa sổ dịch chuyển trong phòng đã bài trí.

## Bảng chuyển động camera

| Chuyển động | Dùng cho | Tốc độ |
|---|---|---|
| Push-in | Lộ diện, thân mật, tập trung | Chậm = cao cấp, nhanh = khẩn trương |
| Pull-out | Lộ bối cảnh, kết thúc | Chậm |
| Quay vòng / vòng cung | Trưng bày 360 độ, tính năng | Vừa, đều |
| Dolly ngang | Quét, lộ diện theo chiều ngang | Vừa |
| Crane đi lên | Lộ diện hoành tráng, từ trên cao | Chậm |
| Tracking / steadicam | Đời sống, bám hành động | Tự nhiên |
| Whip pan / crash zoom | Kịch tính, nhịp năng lượng | Nhanh, tiết kiệm |
| Tĩnh khoá chết | Cảnh sản phẩm sạch | Không chuyển động |

Chuyển động của chủ thể: lơ lửng (công nghệ/mơ) · xoay (lộ tính năng) · lấp lánh (sáng quét bề mặt: sang trọng) · lắng xuống (kết thúc) · trồi lên (xuất hiện). Không khí: hạt bay, bokeh chuyển động, dịch chuyển sáng, phản chiếu di chuyển, bóng di chuyển — chọn một hoặc hai, không bao giờ cả năm.

## Chuỗi clip dài

Model đạt tốt nhất ở clip 5–8 giây; clip đơn 10+ giây thường hụt chất lượng giữa chừng. Nội dung dài là **chuỗi clip ngắn lên kế hoạch trước rồi cắt lại** — cũng là cách quảng cáo thật được làm. Trước khi sinh, lên kế hoạch từng clip: mục đích (mở cảnh / lộ diện / chi tiết / bối cảnh / kết), cách quay, thời lượng; **cùng một ảnh nguồn cho mọi clip** (nhất quán sản phẩm); **cụm mô tả ánh sáng giống hệt nhau** (lớp 8); đổi góc và khoảng cách giữa các clip (đó là thứ làm các cú cắt trông chuyên nghiệp); kết thúc mỗi clip ở trạng thái cắt sang clip sau được.

**Nối bằng khung hình:** khi chuỗi vượt trần của một clip đơn, hoặc các clip liên tiếp phải cảm giác như một cảnh liên tục, lấy khung cuối của clip N làm ảnh đầu của clip N+1 — kỷ luật ảnh-đã-duyệt áp dụng đệ quy, hình ảnh không bao giờ bị quay xổ số lại giữa các cú cắt. Khi ghép: chuẩn hoá mọi clip về cùng kích thước/tốc độ khung trước, rồi mới nối; âm thanh là một lượt riêng sau khi bản cắt khoá.

Bốn cấu trúc đã kiểm chứng và ví dụ chuỗi hoàn chỉnh (lộ diện cổ điển cho một sản phẩm) nằm ở mục Pipeline của SKILL.md; khi dựng chuỗi thật, ghi kế hoạch chuỗi vào manifest trước khi sinh clip đầu tiên.

## Prompt mở đầu có sẵn (đủ 8 lớp, điền vào chỗ trống)

```
HERO LỘ DIỆN   [Sản phẩm] chính giữa trên [bề mặt], một spotlight kịch tính từ trên
               trái, 100mm macro f/2.8, push-in chậm 5 giây lộ rõ chất liệu và tay
               nghề, độ sâu trường nông bokeh tối, ánh sáng Rembrandt, quay trên
               RED Komodo, tương phản cao đen sâu, lộ diện quảng cáo cao cấp
CẬN CHẤT LIỆU  Cận cảnh cực gần, tay tương tác với [sản phẩm], [chất liệu cụ thể],
               100mm macro, chuyển động chậm có chủ đích, sáng bên ấm, thẩm mỹ
               quảng cáo ASMR, độ sâu trường nông, hơi ấm phim analog
TRƯỚC/SAU      Bố cục chia đôi, [trạng thái vấn đề] lạnh giảm bão hoà bên trái,
               [giải pháp sản phẩm] ấm bão hoà bên phải, gạt mượt trái sang phải
               trong 5 giây, ánh sáng chuyển từ phẳng sang có chiều sâu
LIFESTYLE      [Sản phẩm] trong [tình huống cụ thể], 35mm f/2.8, chuyển động cầm
               tay nhẹ, giờ vàng qua cửa sổ, bảng màu tự nhiên, độ sâu trường nhẹ
UGC CẬN        Cận cảnh cầm tay đời thường, khung hơi lệch một cách không hoàn hảo,
               sáng cửa sổ ban ngày, thẩm mỹ điện thoại, tay xoay sản phẩm cho xem
               chi tiết
```

## Phần 80/20

80% kết quả đến từ: (1) ảnh nguồn chất lượng qua I2V, (2) phong cách chuyển động khớp định vị, (3) tốc độ khớp phân khúc giá, (4) prompt chuyển động sạch và đơn giản. Lỗi kinh điển: chuyển động quá tay (hỗn loạn chuyển động làm rẻ sản phẩm), clip 10 giây khi 5 giây cắt tốt hơn, T2V khi đã có ảnh tĩnh, và lặp trên một nền đã hỏng — nháp sai căn bản thì đổi phong cách hoặc đổi đường, đừng đánh bóng.

## Kiểm tra riêng cho video sinh (bổ sung cho vòng QA chung)

Trích khung đầu/giữa/cuối của mọi clip (cơ chế ở `qa-chong-slop-va-style-lock.md`) và kiểm thêm: sản phẩm còn nhận ra được suốt thời lượng (kiểm biến dạng qua ba khung), tốc độ chuyển động khớp định vị, không méo cạnh (quay camera nhanh dễ gây méo ở một số công cụ), khung đầu dùng làm ảnh thu nhỏ được, điểm lặp sạch nếu clip lặp. Cách sửa thường gặp: biến dạng → chuyển động đơn giản hơn + I2V; quá nhanh → thêm "chậm, sang trọng, có chủ đích"; vật lạ xuất hiện → rút gọn prompt hoặc đổi đường sản xuất; hụt chất lượng giữa clip → clip ngắn hơn rồi nối.
