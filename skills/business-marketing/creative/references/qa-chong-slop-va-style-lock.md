# QA chống slop và style lock

Nạp file này sau mỗi lần sinh và trước mọi bàn giao. "Slop" là sản phẩm AI trông giả, rẻ tiền, làm hàng loạt không suy nghĩ — người xem đã học được cách nhận ra và lướt qua nó, nên tránh slop giờ là yêu cầu cạnh tranh, không phải gu thẩm mỹ.

## Vòng QA — chạy sau MỌI lần sinh

Bạn nhìn mọi thứ trước khi người dùng nhìn. Không bao giờ ném đường dẫn thô chưa xem.

1. **Tải về ngay.** File sinh xong lưu về máy/thư mục chiến dịch trước khi làm bất cứ việc gì khác (liên kết xem trước của công cụ sinh có thể hết hạn).
2. **Nhìn:** ảnh tĩnh — đọc trực tiếp file. Video — trích ba khung: khung đầu (ảnh thu nhỏ/hook), khung giữa, khung gần cuối:

```bash
DUR=$(ffprobe -v error -show_entries format=duration -of csv=p=0 clip.mp4)
MID=$(awk -v d="$DUR" 'BEGIN{printf "%.2f", d/2}')
ffmpeg -y -i clip.mp4 -frames:v 1 f1.png 2>/dev/null
ffmpeg -y -ss "$MID" -i clip.mp4 -frames:v 1 f2.png 2>/dev/null
ffmpeg -y -sseof -0.2 -i clip.mp4 -frames:v 1 f3.png 2>/dev/null
```

   (`-ss` trước `-i` là nhảy tới điểm giữa; `-sseof -0.2` là nhảy tới 0,2 giây trước cuối.) Không có ffmpeg thì đọc ảnh bìa/thu nhỏ của clip và ghi một dòng trong ghi chú bàn giao: "chỉ kiểm từ ảnh thu nhỏ".
3. **Chấm 1–10, lặng lẽ,** theo rubric ghép từ: bảng màu/tâm trạng/danh sách tránh trong hồ sơ thương hiệu, danh sách chống slop ở dưới, và spec của chính yêu cầu (tỉ lệ, chỗ chừa cho chữ, điểm tập trung, nền tảng). Một điểm 6 kèm lỗi nêu tên thắng một điểm 8 chưa ai kiểm.
4. **Dưới 7:** nêu đúng lỗi, sửa **đúng chỗ đó** trong prompt, sinh lại. Trần thực tế khoảng 2 lần thử lại; quá trần thì nền prompt hoặc đường sản xuất là nút thắt — trình bản tốt nhất kèm lỗi nêu tên thay vì đốt thêm.
5. **Trình** tài sản đạt: nó là gì, dùng ở đâu, một dòng. Lỗi còn sót (một nhãn bị méo ở giây thứ 3) chỉ nêu một dòng khi thật sự còn. So sánh nhiều biến thể thì trình **đã xếp hạng** kèm lý do từng món — không điểm số, không tên công cụ: "Bản A: sản phẩm trung thực nhất nhưng sáng phẳng. Bản B: chuyển động tốt nhất, nhãn hơi méo ở giây 3, khuyến nghị." Không bao giờ đổ ba đường dẫn ra rồi hỏi "chọn cái nào?".

Điểm QA ghi vào manifest (để `performance-review` đối chiếu với kết quả chạy thật sau này); người dùng không nhìn thấy điểm.

## Bài kiểm hình ảnh ở cỡ điện thoại — mọi món, trước bàn giao

Xem bản render cỡ điện thoại (rộng ~390 px) của mọi ảnh tĩnh và bộ khung trích của mọi video ở cỡ đó. Với ảnh tĩnh: `ffmpeg -i ad.png -vf scale=390:-1 ad-phone.png` rồi đọc cả hai cỡ. Một món chỉ đạt khi **tất cả** đều đúng:

- **Sản phẩm hoặc con người hiện trong 2 giây đầu** (khung 0 với ảnh tĩnh).
- **Khung đầu tự đứng được khi tắt tiếng:** nó tự nói hoặc tự cho thấy điều gì đó.
- **Chữ đọc được ở cỡ điện thoại** (khoảng 28 px trở lên trên khung rộng 1080) và phụ đề bật cho mọi lời nói.
- **Không có gì đọc như bộ slide hay mẫu có sẵn.** Chữ trên nền gradient trơn không bao giờ là quảng cáo hoàn chỉnh cho sản phẩm vật lý; đặt chữ lên sản phẩm hoặc một cảnh thật.
- **Không vùng trống lớn vô dụng.** Mọi phần của khung hoặc đang làm việc, hoặc là khoảng lặng có chủ đích quanh sản phẩm.
- **Định dạng native trông phải native:** vẻ ảnh điện thoại, chữ kiểu nền tảng, không khối logo, không nút bấm nướng vào ảnh.
- **Thương hiệu rõ trong mọi quảng cáo:** tên đọc được trên sản phẩm, trong wordmark hoặc trong phần chữ. Chỉ một dấu logo (một cái lá trên cái túi) là không đủ. Khi sinh bao bì, đặt tên thương hiệu lên bao bì.
- **Mọi quảng cáo trừ bài native đều mang offer hoặc bước tiếp theo** (đặt định kỳ giảm 10%, đặt lịch, giá), để cú nhấp có lý do. Bài native để việc đó cho phần chú thích và nút của nền tảng.
- **Mọi khẳng định đều đúng,** kể cả thẻ cuối và phụ đề, đối chiếu claim gate của `offers`. Không khẳng định không bằng chứng về đối thủ, và không bao giờ đặt người AI cạnh một đánh giá thật (người xem sẽ đọc họ là người đánh giá).
- **Vùng an toàn của vị trí đăng giữ đúng** (bên dưới) và file mang đúng tên ô test.

Sửa chỗ hỏng rồi kiểm lại. Món vẫn hỏng sau khoảng hai lần thử thì trình kèm lỗi nêu tên một dòng, không bao giờ giả vờ sạch. Kết quả kiểm ghi vào manifest, không vào phần trình bày.

**Vùng an toàn tham chiếu** (kiểm tra lại số hiện hành trong tài liệu chính thức của nền tảng tại thời điểm chạy — giao diện nền tảng thay đổi): video dọc 9:16 tránh đặt chữ/logo ở ~14% trên cùng, ~35% dưới cùng và ~6% hai bên; vùng chữ an toàn dùng chung cho Reels/TikTok/Shorts nằm ở giữa khung, lệch trái ở nửa dưới vì cột nút bấm nằm bên phải. Feed: 4:5 hoặc 1:1, ~10% dưới cùng bị lớp phủ nút hành động che. Carousel: 1:1, 2–10 thẻ, mỗi thẻ tự đứng được.

## Bảy dấu hiệu lộ hàng AI — và cách sửa

1. **Màu quá bão hoà.** Model đẩy màu bão hoà hơn thực tế 20–40%, tạo vẻ "kẹo bọc đường". *Sửa:* thêm ngôn ngữ giảm bão hoà vào prompt; dùng tên màu cụ thể trầm thay vì tên chung ("đỏ gạch nung", "xanh đá phiến" thay vì "đỏ rực", "xanh sáng"); thêm "bảng màu giảm bão hoà", "màu tự nhiên", "tông trầm".
2. **Da nhựa / người sứ.** Da bị làm mịn tới mức hoàn hảo rợn người; lỗ chân lông và biến thiên tự nhiên biến mất. *Sửa:* yêu cầu tường minh "kết cấu da tự nhiên", "nhìn thấy lỗ chân lông", "da thật"; thêm "quay trên phim" hoặc "hạt phim" (tạo kết cấu tự nhiên); chỉ định khuyết điểm: tàn nhang, nếp cười, da rám nắng.
3. **Đối xứng quá hoàn hảo.** Ảnh thật không bao giờ đối xứng tuyệt đối; AI mặc định đối xứng hai bên vì đó là khả năng thống kê cao nhất. *Sửa:* phá đối xứng có chủ đích — "bố cục không đối xứng", "chủ thể lệch tâm", "đầu hơi quay", "tư thế tự nhiên, trọng lượng dồn một chân"; dùng "khoảnh khắc tình cờ" thay vì "chân dung".
4. **Ánh sáng "AI glow" / HDR phẳng.** Mọi thứ sáng đều từ mọi hướng, không nguồn sáng thật. *Sửa:* chỉ định ánh sáng có hướng và có lý do — "một nguồn sáng từ trên trái", "bóng sâu", "chiaroscuro", "sáng cửa sổ từ bên phải", "trời nhiều mây"; **tránh** "sáng rõ", "ánh sáng đẹp" (chúng khuyến khích sáng phẳng kiểu AI).
5. **Bố cục ảnh stock sáo rỗng.** Kiểu "người cười vào camera giơ ngón cái" hay "nhóm người đa dạng trong phòng họp" đóng hộp sẵn. *Sửa:* mô tả khoảnh khắc có câu chuyện cụ thể — thay vì "đội trong phòng họp" là "người sáng lập phác thảo trên bảng trắng lúc 2 giờ sáng, cốc cà phê vương vãi, ánh laptop hắt lên mặt"; thay vì "khách hài lòng" là "người phụ nữ cười giữa chừng ở quán cà phê, đang nhìn điện thoại, nắng chiều".
6. **Nền không thể có / súp vật thể.** Yếu tố nền tan thành hình mơ hồ, hoặc vật thể không có logic đời thật. *Sửa:* mô tả nền cụ thể như mô tả tiền cảnh — "trên mặt bê tông phong hoá" thay vì "trên bề mặt", "tường gạch sơn bong tróc phía sau" thay vì "nền đô thị"; mọi vật trong cảnh phải có lý do ở đó.
7. **Thẩm mỹ "trạm nghệ thuật AI".** Vẻ quá bóng bẩy, render quá tay, trộn tranh khái niệm + CGI + minh hoạ thành một phong cách nhà AI chung chung: quá nhiều điểm sáng, quá nhiều bloom, quá nhiều hạt hiệu ứng. *Sửa:* neo ảnh vào tham chiếu nhiếp ảnh đời thật — "quay trên Fujifilm X-T5", "nhiếp ảnh phim 35mm", "hậu kỳ tối thiểu", "nguyên từ máy ảnh"; **tránh** "siêu chi tiết", "siêu thực", "8K" (chúng đẩy về vẻ xử lý quá tay); dùng "nhiếp ảnh chuyên nghiệp", "chất lượng biên tập", "nhiếp ảnh thương mại".

**Phổ chân thật** — luôn nhắm phía trái:

```
CHÂN THẬT NHẤT ◄──────────────────────────────► NHÂN TẠO NHẤT
Hạt phim          Nhiếp ảnh      HDR/bão hoà      Render quá tay
Kết cấu tự nhiên  chuyên nghiệp  Mọi thứ đều sáng  "Trạm nghệ thuật AI"
Mài mòn nhìn thấy Sạch nhưng thật Da nhựa          Đối xứng hoàn hảo
Khoảnh khắc tình cờ Tạo dáng tự nhiên Tư thế stock  Đối xứng tuyệt đối
```

**Nguyên nhân gốc để nhớ khi viết prompt:** model dự đoán đầu ra "khả năng cao nhất" — prompt chung chung cho kết quả trung bình thống kê. Chống slop bằng **đặc tả chiến lược**: giờ trong ngày/điều kiện sáng chính xác, một trào lưu nghệ thuật hoặc tham chiếu cụ thể, bảng màu có mã/tên, một hai yếu tố neo khác biệt, tâm trạng gọi tên cụ thể. Và dùng **ràng buộc làm công cụ sáng tạo**: "không tư thế điển hình", "tránh bố cục chính giữa", "chỉ ánh sáng không đều", "kết cấu không hoàn hảo".

### Lớp chống slop gắn vào prompt (chọn 2–3 câu hợp)

```
- "màu tự nhiên, không quá bão hoà"
- "ánh sáng thật với bóng nhìn thấy được"
- "quay trên [máy cụ thể], [ống kính cụ thể]"
- "kết cấu da tự nhiên" (với người)
- "hạt phim nhẹ"
- "bố cục không đối xứng"
- "tình cờ, không tạo dáng"
- "bối cảnh môi trường, không phải studio"
- "hậu kỳ tối thiểu"
```

## Style lock — viết và dùng

**Khi nào khoá:** khi một dự án/chiến dịch mới chưa có phong cách cố định và phạm vi đủ lớn, đề xuất (không áp đặt) một vòng khám phá hướng — mặc định năm hướng: hướng an toàn của ngành, hướng đối ngược của nó, một hướng mượn từ ngành khác, một hướng đặt cảm xúc lên đầu, một hướng phá quy ước; brief hẹp thì ít hơn. Sinh bản nhỏ, trình kèm chiến lược/cảm xúc/độ rủi ro từng hướng, để người dùng chọn hoặc ghép ("ánh sáng của 2, bố cục của 4"), rồi viết style lock. Bỏ qua vòng khám phá khi: đã có style lock hoặc mẫu đã duyệt, yêu cầu đã cụ thể, là tài sản nối tiếp, hoặc người dùng bảo bỏ qua. Chế độ làm nhanh một món luôn bỏ qua.

**Style lock gồm:** bảng màu (mã màu + tên gọi), **cụm mô tả ánh sáng chính xác nguyên văn**, luật bố cục, tham chiếu kỹ thuật, danh sách chống chỉ định (anti-patterns). Lưu trong thư mục chiến dịch và ghi đường dẫn của nó vào manifest.

**Dùng style lock:** mọi prompt sau đó **trích nguyên văn** các cụm đã khoá thay vì diễn đạt lại (diễn đạt lại là cách phong cách trôi đi sau mười tài sản). Công thức nhất quán ở quy mô lớn = tiền tố thương hiệu + cụm đã khoá + hạt giống cố định (khi công cụ hỗ trợ) + ảnh tham chiếu. Khi người dùng sửa sản phẩm của bạn: áp dụng sửa đó, rồi làm nó dính — lưu một **gold case** (mẫu chuẩn đã duyệt) vào thư mục chiến dịch và một đến ba câu kiểm tra có/không rút từ lần sửa đó vào ghi chú chiến dịch; trước khi bàn giao việc sau, tự trả lời các câu kiểm tra đó và sửa mọi câu "không".
