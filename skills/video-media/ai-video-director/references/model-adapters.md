> Nguồn lát cắt: svenkatreddy/universal-video-skills (MIT) — thích nghi 2026-12-02 theo CHAT-LOC-lo-muse-video-2026-12-02.md

# Model adapters — tra cứu thích nghi prompt theo từng model

> **Dấu ngày của thông số:** toàn bộ thông số adapter trong chương này là
> **bản chụp 2026-10-08** kèm lời dặn "verify specs" (kiểm lại thông số)
> của tác giả upstream. Giới hạn thời lượng, độ phân giải, giá và hạng
> dịch vụ của các model thay đổi theo tháng — **kiểm lại spec chính thức
> của nhà cung cấp khi dùng thật**, không lập kế hoạch sản xuất trên các
> con số trong chương này khi chưa kiểm lại.

## 1. Chương này nằm ở đâu

Adapter là **lớp tra cứu**: một shot-brief (đặc tả cảnh) đã viết xong,
không phụ thuộc model, được dịch sang cách nói mà từng model cụ thể
hiểu tốt nhất. Adapter không viết prompt — nó dịch prompt.

Ranh giới phải rõ:
- Viết shot-brief thuộc chương prompt craft.
- Chương này: tra cứu quirks (đặc tính riêng), giới hạn cứng,
  cách model xử lý negative prompt và ảnh tham chiếu.
- **Lớp biên dịch lệnh + ước tính chi phí** — compiler (trình biên dịch
  biến gói sáng tạo thành lệnh chạy thật kèm ước tính tiền) của
  muse-video-skill, trong đó có tuyến Seedance — thuộc **đợt 3**,
  không nằm trong chương này. Đừng tìm lệnh chạy hay bảng giá ở đây.

Bộ gốc có template + 8 thẻ model. Bản nhà giữ template và **7 thẻ**
(gemini-veo, kling, runway, sora, pika, luma, hailuo); một thẻ cho sản
phẩm bên thứ ba không có trong môi trường nhà đã bị cắt theo hồ sơ lọc
và không được liệt kê như một đầu sinh khả dụng.

## 2. Cách dùng — bốn bước

1. **Viết prompt không phụ thuộc model trước.** Hoàn thiện shot-brief
   hoàn toàn rồi mới mở adapter. Adapter dịch, không viết thay.
2. **Đọc thẻ của model đích.** Mỗi thẻ gồm: model giỏi việc gì,
   quirks nào đáng kể, giới hạn cứng, negative prompt và ảnh tham chiếu
   hoạt động ra sao ở model đó.
3. **Áp quirks, giữ nguyên câu chuyện.** Nhịp (beat), camera, ô Preserve
   (ô "giữ nguyên") không đổi. Chỉ định dạng và điểm nhấn thay đổi.
4. **Kiểm lại thông số dễ bay hơi.** Thời lượng, độ phân giải, giá thay
   đổi nhanh; thẻ nào cũ thì kiểm với nhà cung cấp trước khi tin con số.

## 3. Mẫu template adapter (dùng khi thêm model mới)

Mỗi thẻ tối đa một trang. Sự kiện hơn tính từ; mọi con số đều ghi ngày;
tách rõ "lời khuyên prompt" (bền) khỏi "thông số hiện hành" (dễ hỏng).
Không kiểm chứng được một thông số thì viết "cần kiểm lại", không đoán.

```markdown
# <Model> (Adapter)
_Last verified: YYYY-MM-DD. Specs change, so recheck before planning._

## In one line
Model này để làm gì, trong một câu; tiếng tăm của nó trong giới dùng thật.

## Prompt quirks
- Cách model thích được nói chuyện (văn xuôi hay cấu trúc, thứ tự từ khoá,
  điều cộng đồng dùng thật đã rút ra).
- Negative prompt: trường riêng? Chỉ viết inline? Bị bỏ qua?
- Ảnh tham chiếu: hỗ trợ không? Tối đa mấy ảnh? Trọng lượng ảnh hưởng?

## Hard limits
- Thời lượng tối đa, độ phân giải, tỉ lệ khung. (Kiểm lại; chúng di chuyển.)
- Việc model dứt khoát không làm được (chữ, thoại, ...).

## Good at / weak at
- 2–3 việc model làm tốt hơn mặt bằng.
- 2–3 việc phải thiết kế vòng tránh.

## Translating a shot-brief
Các delta cụ thể: thêm gì, bỏ gì, nói lại thế nào khi chuyển một brief
đã xong sang model này. Ví dụ thắng tổng quát.
```

## 4. Gemini / Veo (Google)

**Một dòng:** dòng model video của Google (Veo, qua Gemini API / ứng
dụng). Mạnh ở nghe lời, thoại native (model tự sinh lời thoại khớp
khẩu hình) và prompt có cấu trúc.

**Prompt quirks:**
- Nhận prompt dạng cấu trúc/JSON tốt bất thường; lối viết prompt JSON
  được phổ biến phần lớn nhờ nhóm model lớp Veo này.
- Thoại và âm thanh native: ghi rõ người nói + câu thoại + ngôn ngữ;
  đồng bộ tiếng vẫn phải kiểm từng câu.
- Đáp ứng tốt các token điện ảnh cụ thể (loại film stock, tiêu cự ống
  kính, tên grade màu).
- Negative prompt: hỗ trợ ở một số giao diện; nếu không, gập vào dòng
  `Avoid:` viết inline trong prompt.

**Giới hạn cứng:**
- Trần thời lượng và độ phân giải tối đa thay đổi theo phiên bản model
  và hạng dịch vụ. Kiểm lại.
- Chữ trên màn hình vẫn không tin được; giữ biển hiệu mờ ngoài nét
  hoặc ghép chữ ở hậu kỳ.

**Giỏi / yếu:**
- Giỏi: cảnh thoại, làm theo chỉ dẫn nhiều thành phần phức tạp,
  ánh sáng hiện thực.
- Yếu: cú quay rất dài, đếm chính xác số vật khi đang chuyển động,
  chữ nhỏ.

**Dịch shot-brief sang Veo:**
- Shot-brief ánh xạ gần như 1:1 — giữ đủ tám ô.
- Làm theo pipeline (đường ống sản xuất hàng loạt) thì viết bằng JSON
  và nộp dạng cấu trúc; làm lẻ thì văn xuôi cũng được.
- Đặt thoại vào các beat kèm mốc thời gian, không chỉ để ở ô Audio —
  vị trí theo thời gian quyết định độ khớp tiếng.
- Giữ ô Preserve tường minh; Veo nghe câu "giữ nguyên cái này" khá tốt.
- Đầu sinh Flow/Veo trên web có chương riêng trong bộ skill này
  (`dau-sinh-flow-veo.md`) — đó là tuyến nhà dùng thật.

## 5. Kling

**Một dòng:** mạnh ở chuyển động hiện thực và điều khiển camera;
được ưa chuộng cho chuyển động người và cảnh hành động.

**Prompt quirks:**
- Tính năng điều khiển camera (ở các giao diện hỗ trợ) nhận mô tả
  chuyển động tường minh tốt — dùng từ vựng ngôn ngữ camera đúng
  nguyên văn.
- Image-to-video (I2V — sinh video từ ảnh đầu) là điểm mạnh: khoá
  frame đầu, rồi đạo diễn chuyển động. Cảnh khó thì sinh ảnh tĩnh
  trước, khớp panel storyboard (bảng phân cảnh), rồi mới cho chuyển động.
- Negative prompt được hỗ trợ ở hầu hết giao diện; dùng block negative
  của dự án.
- Viết prompt theo ngôn ngữ/định dạng giao diện đó kỳ vọng; xem tài
  liệu hiện hành.

**Giới hạn cứng:**
- Trần thời lượng thay đổi theo phiên bản model. Kiểm lại; việc dài
  hơn thì lên kế hoạch nhiều cảnh.
- Render chữ không tin được, như mọi nơi.

**Giỏi / yếu:**
- Giỏi: chuyển động người hiện thực, chuyển động camera, cảnh hành động.
- Yếu: đồng bộ thoại dài, đếm chính xác, độ ổn định của chi tiết nhỏ.

**Dịch shot-brief sang Kling:**
- Ô Camera là ô chịu lực ở model này — viết đúng một chuyển động, chính xác.
- Ưu tiên I2V cho cảnh diễn xuất: ảnh tĩnh trước, cho chuyển động sau.
- Giữ các beat ngắn; Kling thưởng cho hành động rõ, đơn giản mỗi đoạn.

## 6. Runway

**Một dòng:** model dạng hộp công cụ sáng tạo — mạnh ở phong cách hoá
(stylization), các luồng mở rộng/lấp khung (expand/inpaint) và tính
năng kề bên dựng phim quanh khâu sinh.

**Prompt quirks:**
- Xuất sắc ở style transfer (chuyển phong cách) và diện mạo phong cách
  hoá; tài liệu style-lens (lăng kính phong cách) phát huy nhất ở đây.
- Luồng expand/inpaint: sinh hành động lõi trước, rồi mở rộng khung
  hoặc lấp vùng — lên cảnh với ý định mở rộng ngay từ đầu.
- Điều khiển camera và cọ chuyển động (ở nơi có) nhận chỉ đạo bằng
  ngôn ngữ thường tốt.
- Negative prompt được hỗ trợ ở hầu hết giao diện.

**Giới hạn cứng:**
- Trần thời lượng theo phiên bản model. Kiểm lại.
- Nhất quán người thật (photoreal) qua chuỗi dài vẫn cần kỷ luật tài
  sản của dự án; công cụ không thay được kỷ luật đó.

**Giỏi / yếu:**
- Giỏi: diện mạo phong cách hoá và nghệ thuật, chuyển cảnh sáng tạo,
  kéo dài footage.
- Yếu: thoại người thật dài, các việc sao chép chính xác.

**Dịch shot-brief sang Runway:**
- Đưa style lens lên đầu; Runway bám vào nó rất mạnh.
- Bố cục khó: sinh khung rộng rồi cắt/mở rộng, thay vì vật lộn giành
  đúng khung trong một lần.
- Giữ ô Avoid; phong cách hoá không miễn trừ ngón tay thừa.

## 7. Sora (OpenAI)

**Một dòng:** model video của OpenAI; nổi tiếng với cú quay dài mạch
lạc và prompt kiểu storyboard.

**Prompt quirks:**
- Xử lý prompt dài, giàu tính kể chuyện hơn hầu hết: có thể brief một
  cảnh đầy đặn hơn, không chỉ một cú máy.
- Đầu vào kiểu storyboard/dòng thời gian hoạt động tốt: mô tả chuỗi
  sự kiện, không chỉ khung hình.
- Remix và kéo dài clip là luồng cốt lõi: sinh, rồi mở rộng hoặc cắt
  lại, thay vì sinh lại từ đầu.
- Hỗ trợ negative prompt thay đổi theo giao diện; `Avoid:` inline là
  mặc định an toàn.

**Giới hạn cứng:**
- Trần thời lượng và độ phân giải phụ thuộc phiên bản model và gói
  dịch vụ. Kiểm lại.
- Tương tác nhiều nhân vật phức tạp vẫn trôi; giữ dàn nhân vật nhỏ.

**Giỏi / yếu:**
- Giỏi: cú quay dài mạch lạc, camera di chuyển xuyên không gian,
  thế giới phong cách hoá.
- Yếu: chữ chính xác, đếm vật chính xác, mặt người thật đang chuyển
  động (đang cải thiện, vẫn phải kiểm).

**Dịch shot-brief sang Sora:**
- Có thể gộp 2–3 shot-brief kề nhau thành một prompt Sora dài hơn khi
  hành động liên tục, rồi tách ở hậu kỳ nếu cần.
- Dựa vào storyboard: Sora thưởng cho cấu trúc "và rồi...".
- Giữ chuyển động camera đơn giản và có động cơ; nó render sạch.
- Vẫn viết ô Preserve — mạch lạc tốt không có nghĩa là tự động.

## 8. Pika

**Một dòng:** nhanh, vui, ưu tiên mạng xã hội — clip ngắn, hiệu ứng,
đầu ra phong cách hoá cho dạng ngắn (short-form).

**Prompt quirks:**
- Native với dạng ngắn: brief để "đã tay", không để làm sử thi —
  một hành động rõ cho mỗi clip.
- Hướng hiệu ứng: viết hiệu ứng thành hành động ("chiếc xe tan chảy
  thành kim loại lỏng mạ chrome") — model kiểu Pika rất ăn lối này.
- Giữ prompt gọn; brief dài bị pha loãng. Nén tám ô xuống bốn ô quan
  trọng: subject, action, camera, avoid.

**Giới hạn cứng:**
- Thời lượng ngắn; kiểm lại trần. Đây là công cụ làm clip, không phải
  công cụ làm cảnh.
- Độ ổn định chi tiết dưới chuyển động phức tạp bị giới hạn; đơn giản hoá.

**Giỏi / yếu:**
- Giỏi: clip xã hội nhanh, biến hình, chuyển động phong cách hoá.
- Yếu: cảnh dài mạch lạc, thoại, liên tục tinh.

**Dịch shot-brief sang Pika:**
- Nén: subject + hành động thấy được + camera + avoid; beat rút còn
  một dòng.
- Thiết kế cho vết cắt: clip Pika là nguyên liệu để lắp ráp, không
  phải cảnh hoàn chỉnh.
- Kế hoạch story-and-shots vẫn áp dụng: nhiều cảnh hơn, mỗi cảnh ngắn hơn.

## 9. Luma (Dream Machine)

**Một dòng:** được biết đến với chuyển động camera tự nhiên, mượt và
di chuyển mạch lạc xuyên không gian.

**Prompt quirks:**
- Mô tả chuyển động camera trả công xứng đáng — viết chính xác; từ
  vựng ngôn ngữ camera ánh xạ tốt sang model này.
- Luồng kiểu keyframe (ở nơi hỗ trợ): định frame đầu/frame cuối và để
  model nội suy chuyển động giữa chúng.
- Negative prompt được hỗ trợ ở hầu hết giao diện.

**Giới hạn cứng:**
- Trần thời lượng theo phiên bản. Kiểm lại.
- Danh tính nhân vật qua các clip vẫn cần cùng kỷ luật tài sản như
  mọi nơi khác.

**Giỏi / yếu:**
- Giỏi: chuyển động camera mượt, cảnh môi trường, chuyển động mơ màng.
- Yếu: đồng bộ thoại sắc nét, chữ, sản phẩm siêu chi tiết.

**Dịch shot-brief sang Luma:**
- Đầu tư vào ô Camera — đó là tính năng tốt nhất của model này.
- Cảnh thiết lập (establishing shot) và chuyển cảnh là vùng ngọt của
  nó; đặt các cú camera khó nhất vào đây.
- Giữ hành động đơn giản mỗi beat; để camera làm việc nặng.

## 10. Hailuo / MiniMax

**Một dòng:** diễn xuất nhân vật mạnh, chuyển động giàu biểu cảm; từng
được ưa chuộng cho nội dung tiếng Trung và phim ngắn phong cách hoá.

**Prompt quirks:**
- Làm tốt với prompt hướng diễn xuất, giàu biểu cảm: đạo diễn diễn
  viên, không chỉ đạo diễn camera ("cô ấy ngập ngừng, rồi gượng cười").
- Hỗ trợ prompt tiếng Trung và tiếng Anh; khớp với giao diện đang dùng.
- Tính năng tham chiếu/nhân vật (ở nơi có) giúp danh tính — dùng chúng
  *cộng với* sổ đăng ký tài sản, không thay cho nó.

**Giới hạn cứng:**
- Giới hạn thời lượng và hạng dịch vụ đã đổi theo thời gian — kiểm
  trần hiện hành trước khi dựng dự án quanh chúng.
- Tính năng âm thanh/thoại thay đổi theo phiên bản; mặc định lên kế
  hoạch lồng tiếng ở hậu kỳ.

**Giỏi / yếu:**
- Giỏi: khoảnh khắc nhân vật giàu biểu cảm, phim ngắn phong cách hoá,
  chất lượng chuyển động.
- Yếu: mạch lạc dạng dài, chữ chính xác, tính khả dụng phụ thuộc hạng.

**Dịch shot-brief sang Hailuo:**
- Viết ô Subject và Beats bằng chỉ đạo diễn xuất, không chỉ bằng
  điều động vị trí (blocking).
- Giữ block negative; model giàu biểu cảm vẫn bịa thêm ngón tay.
- Kiểm giới hạn của hạng dịch vụ hiện hành trước tiên — thông số của
  adapter này từng cũ đi nhanh, và thông số cũ tệ hơn không có thông số.

## 11. Bảng chọn nhanh

| Nhu cầu trội | Model nên tra trước |
|---|---|
| Thoại native, prompt cấu trúc/JSON | Gemini / Veo |
| Chuyển động người hiện thực, I2V | Kling |
| Phong cách hoá, mở rộng khung | Runway |
| Cú dài mạch lạc, prompt kiểu storyboard | Sora |
| Clip xã hội ngắn, hiệu ứng biến hình | Pika |
| Camera mượt, cảnh môi trường/chuyển cảnh | Luma |
| Diễn xuất nhân vật giàu biểu cảm | Hailuo / MiniMax |

Bảng này chỉ là điểm bắt đầu tra cứu, không phải phán quyết: quyết
định cuối vẫn theo brief, ngân sách và kết quả QA của dự án.

## 12. Thêm adapter mới và kỷ luật kiểm lại

- Thêm model mới: chép mẫu ở mục 3, tối đa một trang, ghi ngày kiểm
  chứng lên đầu thẻ.
- Mỗi lần dùng một thẻ sau thời gian dài không dùng: mở spec chính
  thức của nhà cung cấp, đối chiếu ba con số dễ bay hơi nhất —
  thời lượng tối đa, độ phân giải, giá/hạng — rồi cập nhật ngày
  "last verified" trên thẻ nếu đã khớp.
- Thẻ nào không còn model tương ứng trên thị trường thì đánh dấu
  ngừng dùng, không xoá thầm: lịch sử quyết định chọn model là một
  phần của nhật ký dự án.

## Điểm hay đoán sai ở chương này

- **Đoán adapter là nơi viết prompt:** mở thẻ model ra rồi viết brief
  ngay trong đó — ngược quy trình. Brief viết không phụ thuộc model
  trước; adapter chỉ dịch.
- **Đoán thông số trong thẻ là hiện hành:** các con số là bản chụp
  2026-10-08. Lập ngân sách hay hứa thời lượng dựa trên chúng mà không
  kiểm lại spec chính thức là tự chuốc sai lệch.
- **Đoán chương này có lệnh chạy và giá:** không — biên dịch lệnh +
  ước tính chi phí (compiler, tuyến Seedance) là đợt 3. Ai cần lệnh
  chạy thật phải chờ chương đó, kèm cổng xác nhận tiền của nhà.
- **Đoán model "giỏi X" thì khỏi cần kỷ luật tài sản:** mọi thẻ đều
  ghi nhất quán nhân vật vẫn cần asset registry và mô tả khoá nguyên
  văn — điểm mạnh của model không thay được kỷ luật của dự án.
