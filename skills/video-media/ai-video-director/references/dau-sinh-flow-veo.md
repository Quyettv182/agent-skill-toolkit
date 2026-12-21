> Nguồn lát cắt: svenkatreddy/universal-video-skills (MIT) — thích nghi 2026-12-02 theo CHAT-LOC-lo-muse-video-2026-12-02.md

# Đầu sinh Flow / Veo — sinh video bằng Google Flow trong trình duyệt

## 1. Định vị của chương

Đây là **đầu sinh (generation head — nơi thật sự sinh video)** chính của
skill: Google Veo chạy qua ứng dụng web Google Flow, trong phiên trình
duyệt đã đăng nhập của chính người dùng. Các chương khác giữ tính không
phụ thuộc model; chương này chứa các đặc thù của Flow.

Nguyên bản upstream kiểm chứng lần cuối 2026-10-11; giao diện Flow,
chi phí credit và giới hạn thay đổi theo thời gian — kiểm lại tài liệu
hiện hành của Google trước khi lập ngân sách cho một dự án.

Điều kiện tiên quyết:
- Một tài khoản Google có gói Google AI Pro (pool credit tháng đủ cho
  sản xuất theo lô); tài khoản thường chỉ có ít credit dùng thử mỗi ngày.
- Một trình duyệt desktop đã đăng nhập tài khoản đó.
  Flow là ứng dụng web; tuyến này không đi qua API.

## 2. Kỷ luật phiên của nhà (viết lại theo kỷ luật Flow của nhà)

Phần vận hành trình duyệt ở bản nhà **không chép nguyên văn upstream**
mà viết lại theo kỷ luật sau:

- **Phiên của chính người dùng, credit của chính người dùng.** Mọi lượt sinh
  chạy trong phiên trình duyệt đã đăng nhập của anh ấy và trừ vào pool
  credit Flow của anh ấy. Trần tham chiếu của nhà cho tuyến này là
  **250 credits/tháng** (theo gói video tham chiếu của nhà) — lập danh
  sách clip và ngân sách trong trần đó, chừa 20–30% cho sinh lại.
- **Chuẩn mặc định là Veo 3.1 Lite.** Chỉ nâng hạng (tier) đắt hơn cho
  bản final của clip đã qua QA ở hạng rẻ; chi phí mỗi hạng phải kiểm
  lại tại thời điểm sinh, không dùng số cũ.
- **Một tài khoản, một phiên, suốt một dự án.** Không đổi tài khoản
  giữa chừng: tài sản, ingredients (nguyên liệu tham chiếu) và số
  credit đi theo tài khoản; đổi giữa lô là cách clip lạc sang dự án khác.
- **Việc thao tác trình duyệt do agent nhà thực hiện** qua tuyến trình
  duyệt đã có của nhà, theo hàng đợi tuần tự (mục 3) — một nhiệm vụ,
  một phiên, sinh lần lượt.
- **Không trích xuất, không lưu credential.** Tuyến này không đọc,
  không sao chép, không lưu thông tin đăng nhập dưới bất kỳ dạng nào —
  bản gốc upstream cũng không làm việc này. Phiên đăng nhập là của
  người dùng; agent chỉ thao tác trong phiên đã mở sẵn.

## 3. Kỷ luật hàng đợi và vận hành

- **Tuần tự, không song song.** Xếp các lượt sinh nối tiếp trong một
  phiên. Nhiều phiên song song trên cùng tài khoản tranh nhau duyệt
  credit và trạng thái dự án, và làm mất dấu clip nào là clip nào.
- **Kiên nhẫn với render.** Một clip tốn thời gian đầu-cuối: xếp hàng,
  render, upscale (nâng độ phân giải) nếu chọn. Một lô đầy chạy nền
  hàng giờ là bình thường — xếp lô, làm việc khác, quay lại sau.
- **Tải xuống ngay khi duyệt.** Clip đạt thì tải MP4 ngay, lấy bản
  upscale khi Flow cho, đặt tên file theo slug của clip ngay lập tức
  (ví dụ `03-market-morning.mp4`). Ứng dụng web là bàn làm việc,
  không phải kho lưu trữ; dự án và lịch sử trên đó không vĩnh viễn.
- **Nói rõ phương tiện.** Trong các chế độ có trợ lý của Flow, mở đầu
  chỉ dẫn bằng câu tường minh kiểu "Generate a video: ..." — thiếu nó,
  trợ lý có thể mặc định sinh ảnh.

### Mẹo clipboard khi ô prompt từ chối text

Ô soạn prompt của Flow đôi khi từ chối text được điền bằng script hoặc
autofill. Cách vòng đáng tin ở mức kỹ thuật: điền prompt vào một ô text
thường bất kỳ, sao chép (copy), bấm vào ô soạn của Flow rồi dán (paste).
Nếu dán vẫn không được, gõ tay vài ký tự đầu, rồi dán phần còn lại.

## 4. Thiết lập dự án và kế hoạch clip

- **Một dự án Flow cho mỗi dự án video.** Giữ các lượt sinh, nguyên
  liệu và bản tải không chảy sang việc khác.
- **Biết trần credit trước khi đếm clip.** Số clip dự kiến × chi phí
  mỗi clip phải nằm trong ngân sách (mục 2), đã gồm phần chừa sinh lại.
  Clip rớt QA là trường hợp bình thường, không phải ngoại lệ.
- **Một clip cho mỗi beat (nhịp) của câu chuyện, 8 giây mỗi clip:**
  đó là điểm ngọt trên web của Veo về độ mạch lạc. Không kéo vài clip
  phủ nhiều phút bằng cách lặp (loop) — khán giả nhận ra ngay và nó
  trông rẻ. Danh sách clip phình to thì cắt câu chuyện, đừng cắt độ phủ.
- **Khoá tham chiếu trước.** Mọi thứ phải nhất quán qua các clip
  (nhân vật, sản phẩm, logo, địa điểm) đều có ảnh reference sheet
  (bảng hình tham chiếu) trước khi sinh clip đầu tiên.

## 5. Hai chế độ sinh và thiết lập mỗi clip

- **Ingredients-to-Video** (sinh video từ nguyên liệu ảnh) là ngựa thồ
  cho mọi việc có tính liên tục: nó nhận ảnh tham chiếu (bảng hình
  nhân vật, ảnh sản phẩm, ảnh địa điểm) để lái danh tính và phong cách.
  Gắn ảnh tham chiếu **ở mọi lượt sinh** — model không nhớ qua các
  clip; không gắn lại là không có nhất quán. Clip text-to-video một lần,
  không gánh liên tục, là ngoại lệ duy nhất được miễn.
- **Text-to-video** hợp với cảnh thiết lập dùng một lần, không gánh
  liên tục: bầu trời, phong cảnh, chuyển cảnh trừu tượng.

Thiết lập mỗi clip:
- Tỉ lệ khung khớp đầu ra giao (16:9 cho video chuẩn; 9:16 cho dọc).
- 8 giây mỗi clip: xin dài hơn thì trôi nhiều hơn; ngắn hơn thì phí credit.
- Hạng rẻ (Fast/Lite) cho nháp và khám phá; hạng Quality tốn gấp nhiều
  lần mỗi clip — chỉ chi cho clip đã qua QA ở hạng rẻ.

### Âm thanh: quyết một lần cho cả dự án

Clip tải về mang âm thanh native (tiếng nền, đôi khi thoại). Hoặc giữ
âm thanh native của Veo (thoại, ambience — âm nền không gian), hoặc lột
bỏ và làm toàn bộ tiếng ở hậu kỳ. Trộn cả hai mà không có kế hoạch sẽ
ra tiếng nền gấp đôi và trôi đồng bộ. Quyết một lần, áp mọi nơi.

### Watermark — nói rõ với người xem

Bản tải từ Flow mang **watermark (hình mờ nhận diện nội dung AI) bắt
buộc theo vùng** trong gói của nhà. Kỷ luật: **giữ nguyên watermark**,
không tìm cách xoá hay che, và khi giao video phải **nói rõ cho người
xem biết** video có watermark Flow và đây là nội dung sinh bằng AI.
Đây là một phần của hợp đồng giao việc, không phải chi tiết tuỳ chọn.

## 6. Viết prompt cho Veo — công thức năm phần

Veo nghe prompt có cấu trúc tốt bất thường. Viết mỗi prompt clip theo
năm phần, đúng thứ tự, rồi thêm hai ô Preserve/Avoid:

1. **Cinematography (kỹ thuật quay).** Chính cú máy: góc, ống kính,
   chuyển động, bố cục. Đặt lên đầu — Veo bám ngôn ngữ camera mạnh hơn
   hầu hết model, nên viết chính xác (dùng từ vựng của chương
   cinematic-direction).
2. **Subject (chủ thể).** Ai/cái gì trong khung, dùng mô tả đã khoá
   **nguyên văn**. Dán vào; không bao giờ diễn đạt lại giữa dự án.
3. **Action (hành động).** Một hành động rõ. Một clip một beat — hai
   hành động trong một prompt là cách morphing (biến dạng chảy) bắt đầu.
4. **Context (bối cảnh).** Ở đâu, khi nào: môi trường, điều kiện sáng,
   thời điểm trong ngày, thời tiết.
5. **Style & Ambiance (phong cách và không khí).** Diện mạo: chất liệu,
   grade màu, tâm trạng. Nếu giữ âm thanh native, mô tả lớp tiếng ở đây.

Rồi:
- **Preserve:** thứ không được đổi qua các clip (danh tính, trang phục,
  vị trí logo, phong cách hình, bảng màu).
- **Avoid:** thứ không được xuất hiện (tay chân thừa, chữ vô nghĩa,
  watermark lạ, trôi sang hiện thực trong dự án phong cách hoá,
  lệch phong cách giữa các clip).

### Ví dụ hoàn chỉnh (một clip quảng cáo 8 giây)

> Cinematography: slow dolly-in, eye level, 35mm, shallow depth of field.
> Subject: a matte-black insulated steel bottle, brushed finish, no label.
> Action: morning light sweeps across the bottle as fine mist drifts past.
> Context: minimalist concrete kitchen counter at dawn, soft window light
> from the left.
> Style & Ambiance: premium commercial photography, muted warm grade,
> quiet morning stillness.
> Preserve: bottle shape, matte finish, no label, warm muted grade.
> Avoid: text, logos, hands, people, plastic look.

### Lưu ý khi viết

- Với Ingredients-to-Video, chỉ mô tả cú máy và chuyển động — **không
  mô tả lại ảnh tham chiếu**: ảnh đã nói chủ thể trông thế nào, nhắc
  lại bằng chữ mời gọi độ trôi.
- Giữ chữ trên màn hình ra khỏi prompt: Veo render chữ không tin được;
  tiêu đề và biển hiệu để ghép ở hậu kỳ.
- Cần thoại thì ghi rõ người nói, câu thoại, ngôn ngữ, và kiểm độ khớp
  từng câu. Thoại native là điểm mạnh của Veo, nhưng "điểm mạnh" vẫn
  có nghĩa là "phải kiểm".

## 7. QA rút gọn cho clip Flow và cổng lắp ráp

Mọi clip phải được kiểm chứng **trọn thời lượng** trước khi chạm vào
timeline (bản dựng). Frame đầu là ảnh bìa; clip là tám giây. Quy trình
đầy đủ nằm ở chương QA (`qa-kiem-chung-frame.md`); bản rút gọn tại chỗ:

1. Lấy mẫu 5 frame rải khắp clip (kể cả giây cuối, nơi độ trôi thích nấp).
2. Chấm từng frame với brief của clip: danh tính khớp ảnh tham chiếu?
   giải phẫu/vật lý có gì chảy, biến dạng, hiện-biến bất thường?
   liên tục với các clip kề? có chữ vô nghĩa bị bịa ra? beat có thật
   diễn ra, hay chỉ là một cảnh đẹp không có gì xảy ra?
3. Clip qua vòng 5 frame thì lấy mẫu dày hơn (10+ frame) — độ trôi
   thường nấp giữa clip, chỉ lộ ở các frame bị bỏ qua.
4. Phân loại lỗi rồi mới sửa: trôi danh tính → gắn lại ảnh tham chiếu,
   tăng ô Preserve, đơn giản hoá hành động; morphing giữa clip → rút
   còn một beat, giảm chuyển động camera, sinh lại; sai hành động →
   chỉ viết lại ô Action, giữ nguyên phần còn lại (một biến mỗi lần);
   lệch phong cách → chép lại Style & Ambiance nguyên văn từ diện mạo
   đã khoá, kiểm tra đúng ảnh nguyên liệu chưa; vật lý không sửa được
   (tay, tương tác phức tạp) → đơn giản hoá cảnh hoặc cắt beat.
5. **Ngân sách thử: tối đa 4 lượt sinh cho mỗi clip.** Quá số đó thì
   cắt beat, đơn giản hoá cảnh, hoặc chấp nhận bản giản dị hơn —
   không đốt pool credit của tháng đuổi theo một clip.
6. Ghi phán quyết từng clip: ship / sinh lại (kèm số lần thử) / cut.
7. Xem trọn clip từ đầu tới cuối, có tiếng: mẫu frame bắt lỗi không
   gian; chỉ xem trọn mới bắt lỗi thời gian (nhấp nháy, biến dạng theo
   nhịp giữa các mẫu) và lỗi âm thanh. Không clip nào giao mà chưa
   được xem trọn.

Sau QA cấp clip, các clip sống sót đi qua cổng QA cấp điểm nối của
chương QA (liên tục qua các vết cắt) rồi mới lắp ráp — việc ghép nối
và xuất bản thuộc `ffmpeg-skill` của nhà. QA cấp clip không thay QA
cấp điểm nối: hai clip hoàn hảo vẫn có thể cắt cạnh nhau rất tệ.

## 8. Quy tắc không bẻ cong

- Ảnh tham chiếu gắn ở **mọi** lượt Ingredients-to-Video.
- Kiểm chứng **trọn thời lượng** mọi clip trước khi vào timeline.
- **Một clip một beat**; không lặp clip phủ thời lượng.
- Hạng rẻ để lặp thử, hạng đắt chỉ cho final đã qua QA.
- Âm thanh quyết một lần cho cả dự án (mục 5).
- Watermark giữ nguyên và khai rõ với người xem khi giao (mục 5).
- Một tài khoản/một phiên suốt dự án; tải xuống và đặt tên ngay.

## Điểm hay đoán sai ở chương này

- **Đoán Flow có API để gọi tự động:** tuyến này là ứng dụng web trong
  phiên đăng nhập của người dùng — không có đường API trong chương.
  Ai hứa "gọi Flow bằng API" là đang nói một tuyến khác chưa qua cổng.
- **Đoán credit là vô hạn vì "đã có Pro":** pool có trần, và trần tham
  chiếu của nhà là 250 credits/tháng. Không đếm clip × chi phí trước
  khi sinh là cách hết credit giữa dự án.
- **Đoán gắn ảnh tham chiếu một lần là đủ:** model không nhớ qua các
  clip. Mỗi lượt sinh Ingredients-to-Video phải gắn lại, không ngoại lệ.
- **Đoán watermark là lỗi cần xử lý mất:** watermark Flow là bắt buộc
  theo vùng trong gói của nhà — giữ nguyên và nói rõ với người xem,
  không xoá, không che, không giấu.
