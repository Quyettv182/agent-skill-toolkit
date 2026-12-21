> Nguồn lát cắt: svenkatreddy/universal-video-skills (MIT) · masonmosen/muse-video-prompt-skill (MIT) · LuoJiangYong/muse-video-skill (MIT) — thích nghi 2026-12-02 theo CHAT-LOC-lo-muse-video-2026-12-02.md

# QA — kiểm chứng nội dung bằng frame

## 1. Chương này kiểm cái gì

QA (quality assurance — bảo đảm chất lượng) ở chương này là **QA nội dung**:
clip sinh ra có đúng người, đúng hành động, đúng câu chuyện như brief
(đặc tả cảnh) đã hứa hay không, mặt có trôi danh tính giữa chừng không,
hai clip đặt cạnh nhau có khớp một thế giới hay không.

Nó **khác hẳn** QA định dạng của `ffmpeg-skill`: `ffmpeg-skill` trả lời
codec đúng chưa, độ phân giải, thời lượng, loudness (độ to âm thanh),
file có hỏng không; chương này trả lời nội dung trong khung hình có đúng
không. Một clip đạt QA định dạng vẫn có thể rớt QA nội dung, và ngược lại.
Hai lớp không thay nhau; clip phải qua cả hai trước khi giao.

Nguyên tắc nền: mọi clip AI sinh đều phải được **xem xét** trước khi giao,
không phải chỉ "xem qua" — xem xét nghĩa là đối chiếu với brief, nhìn frame
ở những chỗ quan trọng, và để lại một phán quyết bằng chữ. "Nhìn có vẻ ổn"
là cách các cảnh hỏng sống sót tới bản dựng cuối.

## 2. Luật vận hành — không bẻ cong

Đây là tầng luật cứng của chương, gộp từ kỷ luật của universal
và hai luật vận hành của masonmosen:

1. **Chưa xem frame thì không nói không sao.** Chưa trích frame của clip
   nào thì không được kết luận clip đó ổn, dù prompt viết kỹ đến đâu.
2. **Không bịa chi tiết chưa kiểm.** Điều gì chưa kiểm thì ghi rõ
   "chưa kiểm", kèm lý do. Cấm mô tả chi tiết suy đoán như đã nhìn thấy.
3. **Brief là đặc tả.** "Clip này đẹp" không phải là đạt. Câu hỏi duy
   nhất: clip có làm đúng việc mà dòng shot list giao không?
4. **Soi phần đuôi clip.** Clip AI thường xuống cấp về cuối; hai giây
   cuối phải được soi kỹ nhất, không phải hai giây đầu.
5. **Mỗi lần sửa chỉ đổi một biến.** Clip rớt thì gửi lại với đúng một ô
   (slot) trong prompt bị thay đổi; đổi hai chỗ cùng lúc là không học
   được gì từ kết quả.
6. **Hai lần rớt thì lên lại kế hoạch.** Clip rớt hai lần liên tiếp:
   vấn đề nằm ở cảnh, không nằm ở prompt — đơn giản hoá cảnh, rút ngắn,
   chuyển sang image-to-video (sinh video từ ảnh đầu vào), hoặc cắt cảnh.
7. **Mọi phán quyết đều ghi lại.** Mã clip, phán quyết, lỗi gì, đã đổi
   gì. Nhật ký này lớn dần thành danh sách failure mode (kiểu hỏng điển
   hình) riêng của dự án — tài liệu giá trị nhất còn lại sau dự án.

## 3. Quy trình QA bốn bước

### Bước 1 — Đối chiếu với brief

- Lấy shot-brief của clip làm đặc tả để chấm (checklist ở mục 5).
- Clip hoặc làm đúng việc câu chuyện giao, hoặc không; mọi thứ khác là phụ.
- Đặt tên lỗi theo bảng phân loại ở mục 8, để mỗi lỗi gắn thẳng với cách sửa.

### Bước 2 — Lấy bằng chứng bằng frame

- Trích frame ở ranh giới clip và ở các nhịp (beat) chính, theo mục 6.
- Khi số clip nhiều, có thể sàng lọc trước bằng QA danh tính tự động
  (mục 9) — nhưng phần đó hiện ở trạng thái đặc tả, chưa có quyền chạy.
- Người xem xét đọc: các clip rớt + một mẫu ngẫu nhiên trong số clip đạt.
  Mắt người bỏ sót độ trôi mà ảnh tĩnh bắt được.

### Bước 3 — Kiểm các điểm nối

- Kiểm tính liên tục (continuity) tại mọi vết cắt, theo năm trục ở mục 7:
  danh tính, địa lý, ánh sáng, hướng màn hình, âm thanh.

### Bước 4 — Viết phán quyết

Chỉ có ba phán quyết, không có phán quyết thứ tư: **Ship** (giao được),
**Fix** (sửa, kèm đúng một biến phải đổi), **Cut** (cắt bỏ cảnh).
Không tồn tại "chắc vào dựng sẽ ổn".

## 4. Cổng kiểm theo lớp — rẻ trước, đắt sau

Layered gates (cổng kiểm theo lớp) nghĩa là xếp các kiểm tra theo chi phí
tăng dần, để kiểm tra rẻ loại clip hỏng sớm, không tốn công xem xét đắt
tiền cho clip đã chết ở cổng rẻ:

1. **Probe (vài giây):** ffprobe — đúng codec, độ phân giải, thời lượng
   chưa? Clip cần 8 giây mà chỉ có 2 giây là chết ngay khi tới. Lớp này
   thuộc `ffmpeg-skill`; chương này chỉ nhắc thứ tự.
2. **Contact sheet (khoảng một phút):** frame đầu so với frame cuối —
   danh tính và số lượng còn giữ không? Phần lớn lỗi trôi chết ở cổng này.
3. **Frame ranh giới (vài phút):** ±1 giây quanh mỗi điểm nối —
   tính liên tục còn giữ không?
4. **Xem trọn (đắt nhất):** chỉ clip qua được cổng 1–3 mới được xem từ
   đầu tới cuối, có tiếng.

Clip rớt cổng 1 thì không bao giờ tới cổng 4. Đó là toàn bộ ý tưởng.

> Ghi công cho lớp này và cho bảng phân loại lỗi ở mục 8:
> khái niệm tham khảo openmontage (AGPLv3), không sao chép mã/văn bản.
> (universal tự khai hai phần này lấy khái niệm từ openmontage;
> bản nhà chỉ lấy khái niệm và viết lại hoàn toàn bằng lời nhà,
> theo điểm C5 đã duyệt trong hồ sơ lọc.)

## 5. Checklist chấm từng cảnh

Chạy mọi clip qua danh sách này. Khi đã quen, mỗi clip mất dưới hai phút
và bắt được gần như mọi lỗi đáng kể.

### Câu chuyện

- [ ] Clip có làm đúng việc shot list giao không (mục đích câu chuyện một dòng)?
- [ ] Hành động chính có đọc được trong 2 giây đầu không?
- [ ] Có gì trong clip mâu thuẫn câu chuyện không (sai vật, sai người, sai nơi)?

### Chủ thể

- [ ] Mặt/thân khớp sổ đăng ký tài sản (asset registry) — khớp thật, không "gần giống".
- [ ] Trang phục, tóc, dấu hiệu nhận dạng đúng.
- [ ] Hình học sản phẩm, màu, nhãn đúng (nếu có sản phẩm).
- [ ] Không thừa/thiếu tay chân; bàn tay trông hợp lý.

### Khung hình

- [ ] Bố cục khớp brief (không phải một cảnh khác tình cờ đẹp).
- [ ] Đúng một chuyển động camera đã hứa đã xảy ra, và chỉ chuyển động đó.
- [ ] Ánh sáng khớp "lens" (gói phong cách ánh sáng/màu của dự án) và các cảnh kề.
- [ ] Không có chữ vô nghĩa, watermark (hình mờ chìm), hay logo không được phép.

### Chuyển động

- [ ] Hành động hoàn tất bên trong clip (không cử chỉ cụt giữa chừng).
- [ ] Không morphing (biến dạng chảy), nền không méo, chân không trượt.
- [ ] Hai giây cuối đứng vững (kiểm riêng, luôn luôn).

### Âm thanh (nếu model sinh kèm)

- [ ] Lời thoại rơi đúng nhịp đã hẹn giờ.
- [ ] Âm nền (ambience) không đánh nhau với cảnh.
- [ ] Không thiếu thứ cần có — hoặc đã có kế hoạch làm ở hậu kỳ.

### Phán quyết

**Ship:** đạt mọi mục. **Fix:** ghi đúng một ô cần đổi rồi sinh lại.
**Cut:** cảnh không cứu được; bỏ hoặc thay ý tưởng.
Ghi nhật ký một dòng cho mỗi clip: mã clip, phán quyết, lỗi, cách sửa.

## 6. Bằng chứng bằng frame (frame evidence)

Xem clip chạy cho ta biết nó *có vẻ* đúng; ảnh tĩnh cho ta biết nó *có
thật* đúng không. Độ trôi, morphing và lỗi đếm nấp trong chuyển động và
lộ ra trong ảnh tĩnh. Hãy trích frame ở những thời điểm quan trọng và
nhìn chúng đứng yên.

### Contact sheet là gì, lấy ở đâu

Contact sheet là một lưới ảnh gồm nhiều frame trích đều trong clip, mỗi
frame ghi nhãn thời điểm, để so sánh bằng mắt trong một hình duy nhất.
Các mốc phải nhìn:
- **Frame đầu so với frame cuối:** cùng một khuôn mặt? Cùng trang phục?
  Cùng số lượng quầy/vật? Phép so đầu–cuối bắt được nhiều lỗi trôi hơn
  bất cứ phép nào khác.
- **Frame ranh giới:** ±1 giây quanh mỗi điểm nối, từ cả hai clip —
  điểm nối là nơi tính liên tục sống hoặc chết.
- **Frame theo nhịp:** mỗi nhịp đã hẹn giờ một frame — hành động của
  nhịp đó có thật xảy ra không?

Năng lực trích frame và dựng contact sheet thuộc **`ffmpeg-skill`** của
nhà — dùng công cụ của nó, không dựng thêm bản sao ở đây. (Ở upstream có
một script tiện ích riêng cho việc này; bản nhà chỉ giữ khái niệm và trỏ
về `ffmpeg-skill`, vì nhà đã có năng lực tương đương đã kiểm chứng.)

### Kỷ luật khẳng định

Nói đúng điều bằng chứng cho thấy, không nói điều mình hy vọng:
- "Frame cho thấy cùng một chiếc áo khoác ở cảnh 2–4": là một khẳng định.
- "Trông có vẻ nhất quán": không phải khẳng định.
- "Chưa kiểm chứng": nhãn trung thực cho mọi thứ chưa kiểm.

Mỗi loại kiểm chứng chỉ chứng nhận đúng phần của nó: contact sheet chứng
minh liên tục hình ảnh, nó không chứng minh âm thanh khớp. Đừng để một
mảnh bằng chứng chứng nhận cho cả clip.

### Khi frame không đủ

- **Lỗi chuyển động** (chân trượt, hình méo chảy) cần xem clip chạy chậm
  lại — ảnh tĩnh không thấy được.
- **Âm thanh** cần tai nghe, không cần mắt.
- **Nhịp điệu (pacing)** cần xem bản dựng trọn một lượt, không dừng.

Frame là một nhạc cụ trong dàn nhạc. Dùng tất cả.

## 7. Kiểm liên tục ở điểm nối (continuity)

Một video là một chuỗi lời hứa: cảnh này nối tiếp cảnh kia, cùng một thế
giới, cùng những con người, cách nhau vài khoảnh khắc. Mọi vết cắt hoặc
giữ lời hứa, hoặc phá lời hứa. Kiểm mọi điểm nối theo năm trục:

1. **Danh tính (identity).** Cùng khuôn mặt, cùng trang phục, cùng sản
   phẩm ở hai phía của vết cắt. So bằng frame ranh giới, không so trí nhớ.
2. **Địa lý (geography).** Nhân vật không dịch chuyển tức thời: ra khỏi
   khung bên phải thì vào lại từ bên trái, trừ khi vết cắt là bước nhảy
   thời gian/địa điểm có chủ đích — khi đó khán giả cần một cảnh thiết
   lập (establishing cue) để hiểu cú nhảy.
3. **Ánh sáng (light).** Giữa trưa không cắt sang nửa đêm; grade màu và
   hướng sáng phải khớp, trừ khi câu chuyện đã đổi thời điểm.
4. **Hướng màn hình (screen direction).** Chuyển động giữ nguyên hướng
   qua vết cắt; đảo hướng cần có lý do và thường cần cảnh trung tính đệm.
5. **Âm thanh (sound).** Tiếng nền phòng (room tone) phải liên tục dưới
   vết cắt; vết cắt âm thanh cứng đặt trên vết cắt hình mềm (hoặc ngược
   lại) tạo cảm giác "gãy" dù cả hai nửa riêng lẻ đều ổn.

### Cách rà một điểm nối

Với mỗi điểm nối, đặt frame cuối của clip A cạnh frame đầu của clip B,
hỏi năm câu trên. Mỗi điểm nối mất khoảng ba mươi giây và đây là lượt rà
có giá trị cao nhất của cả dự án.

### Sửa điểm nối gãy

- **Sinh lại phía yếu hơn**, với ô Preserve (ô "giữ nguyên" trong prompt)
  nêu đích danh thứ phải khớp phía kia: ví dụ "cùng chiếc áo khoác
  bomber màu olive như clip 2, cùng nền chợ đêm".
- **Bắc cầu:** một cảnh xen (cutaway), một cảnh chèn (insert), hoặc hai
  frame đen có thể giấu rất nhiều tội — dựng phim đã làm vậy cả trăm năm.
- **Cắt vòng tránh:** điểm nối không giữ nổi thì một trong hai cảnh phải
  đi; giữ một điểm nối gãy sẽ đầu độc cả chuỗi.

## 8. Bảng phân loại lỗi (failure taxonomy) và vòng sửa

Không phải lỗi nào cũng bằng nhau, và không phải cách sửa nào cũng là
"thử lại". Bảng này gắn mỗi loại lỗi với nguyên nhân khả dĩ nhất và cách
sửa có tỉ lệ thành công cao nhất. Clip rớt QA: tìm đúng hàng, áp cách
sửa, sinh lại một lần. Đó là vòng sửa:
**lỗi → cách sửa đã gắn → sinh lại → kiểm lại**.

| Mã lỗi | Thấy gì | Nguyên nhân khả dĩ | Cách sửa |
|---|---|---|---|
| `identity_drift` | Mặt/thân đổi qua các cảnh | Mô tả bị diễn đạt lại mỗi lần; không có ảnh tham chiếu | Đóng băng mô tả nguyên văn; thêm ảnh tham chiếu; trích dẫn mã tài sản |
| `part_loss` | Một bộ phận đặc trưng (tai, sừng, ăng-ten, chi tiết logo) biến mất hoặc đổi hình giữa cảnh | Model đánh rơi phần phụ phức tạp khi đang chuyển động | Sinh lại với bộ phận được nêu tên trong Preserve (ví dụ "sừng trái của rồng, thấy trọn, cùng đường cong suốt clip"); rút ngắn clip |
| `lineup_invention` | Người/vật lạ xuất hiện thêm | Số lượng không bị ghim | Khoá danh tính: ghi số lượng chính xác trong Subject và Preserve; đổi seed |
| `count_drift` | Ba quầy thành hai, rồi thành bốn | Số lượng chỉ nói một lần, nói yếu | Ghi số chính xác trong cả brief lẫn Preserve; kiểm frame ranh giới |
| `wardrobe_change` | Quần áo/tóc khác giữa các cảnh | Không khoá tài sản | Đăng ký tài sản; trích dẫn mã; không bao giờ diễn đạt lại |
| `face_morph` | Ngũ quan trượt chảy trong clip | Clip dài + chuyển động phức tạp | Rút nhịp xuống ≤5 giây; khoá camera; đưa "morphing face" vào negative prompt |
| `text_gibberish` | Biển hiệu thành chữ vô nghĩa | Model không render được chữ | Bỏ chữ khỏi khung hình hoặc ghép chữ ở hậu kỳ. Đừng viết lại prompt |
| `physics_break` | Vật xuyên nhau; chất lỏng sai | Tương tác quá phức tạp | Đơn giản hoá: một vật, một hành động |
| `screen_flip` | Hướng chuyển động đảo qua vết cắt | Hướng màn hình không được đánh dấu | Đánh dấu L→R / R→L trong shot list; sinh lại hoặc bắc cầu bằng cutaway |
| `light_break` | Giữa trưa cắt sang nửa đêm | Đổi thời điểm không theo kế hoạch | Ghi giờ trong ngày cho từng cảnh; sinh lại phía yếu hơn |
| `audio_mismatch` | Lời thoại rơi sai nhịp | Thoại không được hẹn giờ | Đặt thoại vào các nhịp có mốc thời gian; kiểm tra model có hỗ trợ đồng bộ không; lên kế hoạch lồng tiếng hậu kỳ |
| `tail_decay` | Hai giây cuối vỡ nát | Xuống cấp theo thời gian của model | Cắt bỏ phần đuôi; sinh lại ngắn hơn; dùng phần tốt |

Hai quy tắc về bảng này:

1. **Có hàng ghi rõ "đừng viết lại prompt".** Chữ vô nghĩa và lỗi vật lý
   là giới hạn của model, không phải lỗi của prompt; sinh lại chỉ đốt
   lượt sinh. Hãy đi vòng qua thay vì đâm thẳng.
2. **Bảng phải lớn lên.** Mỗi lỗi mới dự án gặp phải được thêm một hàng:
   lỗi, nguyên nhân, cách sửa đã hiệu nghiệm. Sau một đợt sản xuất, bảng
   này là trang giá trị nhất mình có.

### Vòng sửa viết đầy đủ

1. QA phát hiện lỗi → đặt tên lỗi theo bảng.
2. Áp cách sửa của hàng đó: đúng một thay đổi (một biến mỗi lần sinh lại).
3. Sinh lại, chạy lại các cổng kiểm từ cổng rẻ nhất.
4. Rớt hai lần dù đã áp cách sửa đã gắn: dừng lại — cảnh cần lên kế hoạch
   lại (đơn giản hoá, rút ngắn, chuyển sang I2V, hoặc cắt), không chỉnh
   prompt lần thứ ba.

Ghi lại mọi vòng: mã clip, lỗi, cách sửa đã áp, kết quả. Nhật ký đó
*chính là* bảng phân loại đang lớn lên.

## 9. QA danh tính tự động — khái niệm và đặc tả (chưa có quyền chạy)

### Khái niệm

Rà frame bằng tay không mở rộng được quá vài clip. Mẫu tự động hoá
(upstream ghi nhận đã được kiểm chứng ở một skill khác qua hàng trăm
thí nghiệm) gồm năm bước:

1. **Trích** N frame đều khắp mỗi clip (bằng ffmpeg).
2. **Nhúng (embed)** từng frame thành một vector embedding (vector số
   hoá đặc trưng hình ảnh): mặt người dùng embedding nhận diện khuôn
   mặt; mọi thứ khác — nhân vật hoạt hình, sản phẩm, sinh vật — dùng
   embedding thị giác tổng quát kiểu CLIP.
3. **Chấm điểm:** tính khoảng cách cosine (cosine distance — thước đo độ
   lệch giữa hai vector) của từng frame so với embedding của ảnh tham
   chiếu (character sheet — bảng hình nhân vật — hoặc ảnh sản phẩm).
   Điểm của clip là điểm của **frame tệ nhất**: một frame trôi là cả
   clip rớt.
4. **Ngưỡng:** đạt/rớt theo ngưỡng đã hiệu chuẩn; ghi mọi khoảng cách ra
   nhật ký dạng JSONL.
5. **Người rà lại** toàn bộ clip rớt cộng một mẫu ngẫu nhiên trong số
   clip đạt.

Trước khi chấm phải **hiệu chuẩn (calibrate)**: chạy thử trên tập frame
biết chắc là giữ danh tính và tập frame biết chắc là vỡ danh tính, để
suy ra ngưỡng cho đúng dự án đó. Không tồn tại ngưỡng phổ quát; ngưỡng
của model embedding này không dùng cho model khác.

### Giới hạn trung thực của phương pháp

- Embedding đo độ giống hình ảnh tổng thể, không đo tính đúng đắn của
  câu chuyện — clip qua được số vẫn có thể sai hành động.
- Lỗi tinh vi ở mức bộ phận (tai hơi đổi hình, logo hơi lệch) đôi khi
  lọt dưới ngưỡng; chi tiết tinh vẫn thuộc về các cổng thủ công ở mục 5, 8.
- Chấm theo frame tệ nhất là cố ý khắt khe: dự án có góc quay chênh nhau
  hợp lệ (cận mặt cực gần so với toàn cảnh) phải hiệu chuẩn bằng ví dụ
  của từng loại góc, nếu không cận mặt sẽ rớt oan.
- Với ít hơn khoảng 5 clip, contact sheet thủ công nhanh hơn dựng cả
  hệ thống tự động.

### Trạng thái quyền chạy — đọc kỹ trước khi dùng

Phần này trong bản nhà chỉ là **khái niệm + đặc tả**. Script tham chiếu ở
upstream **chưa có quyền chạy** (theo điểm C4 đã duyệt trong hồ sơ lọc):
muốn kích hoạt phải có một lượt thử cô lập riêng được duyệt trước.

Lý do cụ thể, đã đọc từ mã nguồn ở cổng 3:
- Script tự thân **không chứa mã tải xuống** — nó không tự đi tải gì cả.
- Nhưng thư viện `open_clip` mà nó gọi, ở lần chạy đầu tiên khi bộ nhớ
  đệm còn trống, sẽ **tự tải khoảng 350 MB trọng số CLIP** (mặc định
  ViT-B-32) về thư mục đệm của người dùng.
- Trọng số đó **không được ghim và không được kiểm SHA-256** bởi script:
  tính toàn vẹn của file tải về dựa hoàn toàn vào thư viện.
- Ngoài ra nó cần cài thêm `torch`, `open_clip_torch`, `Pillow` và ffmpeg
  có sẵn — một chồng phụ thuộc nặng, không dựng lên cho một việc nhanh.

Vì vậy: không chạy, không cài, không chép mã script này vào nhà. Khi nào
người dùng duyệt lượt thử cô lập riêng, lượt đó phải chốt trước ba việc: nơi
tải trọng số, cách kiểm toàn vẹn thay cho hash bị thiếu, và môi trường
cài phụ thuộc tách khỏi môi trường làm việc chính. Tới lúc đó, QA danh
tính trong nhà đi bằng mắt qua frame (mục 5–7) — chậm hơn, nhưng là
đường duy nhất đang được phép.

## 10. Thẻ case tích lũy — cơ chế và mẫu thẻ

Mỗi thí nghiệm, mỗi lần sinh đáng nhớ, đều để lại một thẻ case. Đây là
cơ chế tích lũy tài sản của masonmosen mà bản nhà giữ lại: kinh nghiệm
không nằm trong trí nhớ của người làm, mà nằm trong các thẻ có cấu trúc
giống nhau, tra cứu được. **Chỉ lấy cơ chế và mẫu thẻ — không nhập nội
dung case cụ thể của tác giả upstream vào nhà.** Case của nhà phải sinh
ra từ dự án của nhà.

### Mẫu thẻ case

```markdown
## <Tên case ngắn gọn>
- Ngày: YYYY-MM-DD
- Dự án / mã clip:
- Loại: (POV đời thường / thoại trực diện / đa đoạn / quảng cáo / ...)
- Brief / prompt — các ô chính: (mô tả khoá nguyên văn nếu có)
- Model + thiết lập: (model, chế độ, tỉ lệ khung, thời lượng)
- Frame đã kiểm: (số frame, mốc nào)
- Kết quả: (đạt / rớt / đạt một phần — kèm điều frame cho thấy)
- Độ lệch: (khác brief ở đâu)
- Cách sửa đã áp: (đúng một biến đã đổi)
- Kiểm lại: (kết quả sau sửa)
- Bài học: (một câu, dạng quy tắc dùng lại được)
- Mã lỗi liên quan: (theo bảng phân loại ở mục 8, nếu có)
```

### Kỷ luật ghi case

- **Case thất bại ghi đầy đủ như case thành công.** Thẻ ghi một phán
  quyết sai trước đó đã bị sửa (ví dụ tưởng các đoạn nối nhau nhất quán,
  soi frame kỹ mới thấy nhân vật đã đổi hẳn) có giá trị hơn mười thẻ
  thành công, vì nó dạy cả cách kiểm chứng tự đánh lừa mình.
- Mỗi case một thẻ; các thẻ cùng ngày gom vào một file theo ngày; một
  bảng chỉ mục (index) giữ các cột: ngày | case | loại | bài học then chốt.
- Bài học viết dạng quy tắc chuyển giao được ("ràng buộc quan trọng phải
  viết thành ràng buộc mạnh, đứng riêng một đoạn; viết yếu là model bỏ
  qua"), không viết dạng nhật ký cảm xúc.
- Khi một bài học lặp lại ở nhiều case, nó là ứng viên đưa vào bảng phân
  loại lỗi (mục 8) hoặc vào luật vận hành (mục 2).

## 11. Checklist xác minh cuối quy trình (trước khi giao)

Dịch ý từ checklist xác minh của muse-video-skill — lượt kiểm cuối sau
khi gói sản xuất đã lắp xong, trước khi giao. Ba tầng: bắt buộc, nên
đạt, và điểm nhỏ (nitpick).

### Bắt buộc (CRITICAL) — một mục rớt là không giao

- [ ] Trạng thái dự án đầy đủ: mọi phase đều có xác nhận của đạo diễn.
- [ ] Mọi sản phẩm của từng vai trò đều truy vết được (vai nào, lần sửa mấy).
- [ ] Không thiếu trường bắt buộc; không còn chỗ giữ chỗ kiểu TODO.
- [ ] Case tham chiếu đã nạp, nếu người dùng có nhắc phong cách tham chiếu.

### Nên đạt (SUGGESTION) — ảnh hưởng chất lượng, không chặn giao

- [ ] Đạo diễn tham gia rà soát toàn trình, không nhảy giai đoạn.
- [ ] Sắc độ (hue) màu chủ đạo của mọi cảnh lệch nhau không quá 30°.
- [ ] Số panel phân cảnh phủ đủ mọi cảnh then chốt.
- [ ] Phong cách thoại khớp giọng đã định trong character bible (hồ sơ nhân vật).
- [ ] Mọi dòng phụ đề đều trỏ về một panel đang tồn tại (không phụ đề treo;
      sau khi sắp xếp lại thứ tự phải rà lại mục này).
- [ ] Phụ đề nguồn từ thoại khớp văn bản thoại của cảnh, hoặc ghi rõ đã viết lại.
- [ ] Các mục song ngữ khớp chế độ ngôn ngữ với văn bản hai thứ tiếng.

### Điểm nhỏ (NITPICK) — kiểm khi có thời gian

- [ ] Định dạng xuất đã đúng yêu cầu người dùng (HTML / bảng tính / ...).
- [ ] Đường dẫn file của gói sáng tạo truy cập được.

Checklist này kiểm **gói sản xuất**; checklist ở mục 5 kiểm **từng clip**.
Cả hai đều phải qua trước khi nói "xong".

## Điểm hay đoán sai ở chương này

- **Đoán QA nội dung là QA định dạng:** thấy file đúng codec, đúng thời
  lượng là kết luận "clip đạt" — sai lớp kiểm; nội dung phải qua chương này.
- **Đoán xem lướt là đã kiểm chứng:** phát clip chạy một lượt rồi nói ổn
  trong khi chưa trích frame nào — vi phạm luật vận hành số 1; độ trôi
  chỉ lộ trong ảnh tĩnh.
- **Đoán script QA danh tính được chạy vì "nó sạch":** qua cổng tĩnh
  sạch không đồng nghĩa có quyền chạy — nó kéo theo ~350 MB trọng số
  không ghim hash qua thư viện; chưa có lượt thử cô lập thì không chạy.
- **Đoán ngưỡng embedding là hằng số phổ quát:** chép ngưỡng của một
  model/dự án khác sang dùng thẳng — không hiệu chuẩn trên dữ liệu của
  dự án mình thì con số vô nghĩa.
