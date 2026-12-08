# GRWM Video Blocks — các khối prompt nguyên văn (tiếng Anh, gắn sau mô tả cảnh/nhân vật)

> **Dấu nguồn:** nanbada/muse-creative-skills (skill phone-shot-video,
> file `references/grwm-video-blocks.md`) · MIT · Thích nghi 2026-12-02 ·
> Hồ sơ: được lưu kèm trong thư viện cá nhân

Các khối dưới đây là **prompt text** — chép nguyên văn tiếng Anh vào
prompt gửi generator, không dịch. Phần chú thích tiếng Việt đi kèm chỉ
để người dùng nhà đọc hiểu; khi gắn vào prompt thì chỉ lấy phần trong
khung mã.

## Nguyên tắc cốt lõi

Không bao giờ prompt chữ "realistic" một cách mơ hồ. Phân rã rõ BA câu
hỏi: AI quay, quay BẰNG GÌ, quay THẾ NÀO — ở đây: chính người phụ nữ tự
cầm điện thoại ở khoảng cách cánh tay trong toàn bộ clip.

## Camera & visual spec (đặc tả máy quay và hình ảnh)

```
One continuous handheld front-facing smartphone selfie vlog, filmed entirely
by her with the phone held in her own hand at arm's length. No third-person
camera, tripod, cinematic shots, professional camera movement, or external
filming.

Make it look like an authentic modern smartphone recording:
Mild handheld movement and natural arm motion. Small framing imperfections.
Occasional autofocus adjustments. Natural exposure fluctuations. Realistic
front-camera lens distortion. Soft morning window light. Natural smartphone
colors. No beauty filter, skin smoothing, or cinematic color grading. Same
woman, same face and hair throughout. She holds the phone herself at all
times. No subtitles, logos, watermarks, captions, or on-screen text.
```

## Nhịp GRWM 30 giây (30s GRWM beats)

Khối nhịp có ba biến: `{{opening_line}}` (câu mở đầu), `{{closing_line}}`
(câu kết), `{{locale}}` (địa phương hoá — xem mục dưới). Thay biến
trước khi gửi; không để nguyên dấu ngoặc nhọn trong prompt.

```
She starts in her bedroom shortly after waking up, holding the phone toward
herself with a sleepy smile. She looks into the camera and says:
{{opening_line}}. She laughs, briefly turns the camera toward her closet,
then returns it to her face. She casually fixes her hair, applies a small
amount of makeup while occasionally looking into the phone camera, chooses
an outfit, and walks around her room. Include tiny natural moments:
adjusting her hair, checking herself in a mirror, realizing she forgot
something, laughing, and briefly looking away from the camera. She grabs
her bag and heads toward the door. Before leaving, she looks into the
camera and says: {{closing_line}}. She gives a quick smile and lowers the
phone slightly as the clip ends.
```

Lời mặc định theo `{{locale}}` (thay trọn bộ theo ngôn ngữ đích, không
bao giờ trộn hai ngôn ngữ trong một clip):

- EN open: "Okay, I have approximately ten minutes to look like I have my
  life together." / EN close: "Okay, that's good enough. Let's go."
- JP open: 「おはよう。あと10分で出なきゃなのに、まだ何も準備してない（笑）」
  / JP close: 「よし、こんなもんかな。行ってきます！」
- VI (bản nhà thêm theo cùng mẫu): mở: "Chào buổi sáng, tui còn đúng
  mười phút để trông như người có nề nếp." / kết: "Thôi, vậy là ổn rồi.
  Đi thôi." — thoại tiếng Việt cần đọc máy thì qua skill
  `vietnamese-pronunciation` trước khi tổng hợp.

## Audio spec (đặc tả âm thanh — chỉ diegetic)

Diegetic sound: âm thanh thuộc thế giới trong cảnh. Cấm nhạc nền.

```
Diegetic sound only. Include quiet bedroom ambience, fabric movement,
footsteps, drawers opening, subtle street ambience, and natural room tone.
No background music.
```

## Identity reference block (khối danh tính — đặt TRƯỚC prompt chính khi dùng ảnh tham chiếu)

Thứ tự gắn cố định: **gắn ảnh tham chiếu → khối danh tính → prompt
chính**. Ảnh danh tính (identity reference) và ảnh khung mở cảnh
(start-image) là hai vai khác nhau — không được lẫn: ảnh danh tính chỉ
cho danh tính nhân vật, start-image cho khung hình đầu của cảnh.

```
Use the attached image as the identity reference for the adult woman in the
video. Preserve her facial features, face shape, hair color, hairstyle, and
overall appearance consistently throughout the entire video. If the
reference contains multiple views, treat them as different views of ONE
woman. Show only one woman in the video. Use the image for character
identity only. Do not reproduce its layout, background, or pose.
```

## Bản địa hoá (`{{locale}}`)

- JP/KR daily vlog: căn hộ studio nhỏ gọn, bàn trang điểm nhỏ, rèm màu
  be; trang phục len đơn giản. Thay toàn bộ thoại theo locale.
- VI (bản nhà thêm theo cùng mẫu): phòng trọ/căn hộ nhỏ quen thuộc,
  bàn trang điểm nhỏ, rèm sáng màu; trang phục thường ngày đơn giản.
  Thay toàn bộ thoại sang tiếng Việt thuần.

## Điểm kiểm tra khi sinh hỏng (failure checkpoints)

- Xác nhận độ dài đích (30 giây) và khả năng voice/audio của model
  trên màn hình sinh trước khi chạy.
- Nếu quá nhiều hành động cùng hỏng (trang điểm + chọn đồ + lấy túi),
  đơn giản hoá nhịp: "fix hair → grab bag → leave" (sửa tóc → cầm túi
  → ra cửa), đừng nhồi thêm hành động.

## Checklist QC imperfection (chỉ quay lại khi take trông "quá hoàn hảo")

- [ ] thấy rõ rung tay nhẹ / chuyển động cánh tay
- [ ] có ít nhất một lỗi khung hình hoặc nghiêng khung
- [ ] có chỗ autofocus hoặc phơi sáng "thở" (biến thiên) trong clip
- [ ] không có vẻ beauty filter, không color grading điện ảnh
- [ ] danh tính giống hệt từ khung đầu đến khung cuối
