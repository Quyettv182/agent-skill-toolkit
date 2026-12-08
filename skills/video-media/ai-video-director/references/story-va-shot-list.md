> Nguồn lát cắt: svenkatreddy/universal-video-skills (MIT, ghi công "Smarty") — thích nghi 2026-12-02 theo CHAT-LOC-lo-muse-video-2026-12-02.md

# Story và shot list — tầng phân cảnh dưới tiền kỳ

## 1. Chương này ở đâu trong toàn skill

Một prompt (câu lệnh mô tả gửi cho model sinh video) tốt cho ra một clip tốt.
Một video tốt cần thêm một thứ khác: cấu trúc.
Model sinh video chỉ sinh từng shot (cảnh quay đơn lẻ); chúng không tự nối
các shot thành một chuỗi có truyện.
Chuỗi đó là việc của người làm, và phải được lên kế hoạch trước khi ai
chạm vào prompt.

Chương này là **tầng shot-list**: từ một câu chuyện đã có, chia thành
beat, lập bảng shot, vẽ storyboard (bảng phân cảnh — dãy ô hình phác thảo
từng shot theo thứ tự), rồi qua các quality gate (cổng chất lượng —
điểm kiểm tra bắt buộc phải đạt mới được đi tiếp).

Ranh giới phải nhớ rõ:

- **Tiền kỳ sâu cấp dự án** — quy trình theo vai trò nghề (roles),
  scene template theo thể loại, và Creative Package (gói sáng tạo —
  bộ hồ sơ sản xuất hoàn chỉnh của một dự án) của muse-video-skill —
  thuộc **đợt 3** của skill này. Chương này không thay thế nó.
- **Kịch bản truyện thuần** — cốt truyện, nhân vật, lời thoại có
  tính truyện — thuộc skill `screenwriting` của nhà. Chương này bắt
  đầu từ chỗ câu chuyện đã tồn tại và cần được chia shot để sinh.
- **Viết prompt cho từng shot** (shot-brief — bản mô tả ngắn gọn mà
  đầy đủ cho một shot, dùng làm đầu vào viết prompt) thuộc chương
  prompt craft. Ở đây chỉ quy định: không shot nào tồn tại mà không
  có brief, không brief nào tồn tại mà không có beat đỡ dưới nó.

## 2. Quy trình 5 bước

1. **Chia beat.** Bẻ câu chuyện thành các beat (nhịp truyện — đơn vị
   truyện nhỏ nhất, mỗi beat là một thay đổi nhìn thấy được). Mỗi beat
   một dòng. Không liệt kê được beat thì chưa có truyện.
2. **Lập shot list cho từng beat.** Một beat thường thành một đến ba
   shot. Mỗi shot có một shot-brief. Thứ tự này không đảo được:
   story trước, prompt sau.
3. **Vẽ storyboard khi việc phức tạp.** Phác thảo chuỗi shot bằng
   hình để bắt lỗi mà chữ che mất: hướng màn hình lật ngược, nhịp
   không có chỗ thở, địa lý không nối nhau.
4. **Qua cổng.** Chạy các quality gate ở mục 6: chứng minh phong cách
   (style proof) trước, khoá tài sản (asset lock) trước khi sinh,
   mỗi beat card mang đúng một thay đổi hình ảnh rõ ràng. Mỗi cổng
   tối đa hai vòng sửa, sau đó đi tiếp — vòng thứ ba không bao giờ
   là nơi lời giải nằm.
5. **Đi đường tắt khi việc đơn giản.** Một shot sản phẩm, một clip
   mở cảnh (establishing clip — clip giới thiệu bối cảnh) thì bỏ
   nghi lễ, theo đường tắt ở mục 7. Quy trình phải co xuống được,
   không chỉ phình lên.

## 3. Beat — đơn vị nhỏ nhất của truyện

Beat là đơn vị truyện nhỏ nhất: **một thứ gì đó thay đổi**.

- "Mara bước vào chợ" không phải beat — chưa có gì thay đổi.
- "Mara quyết định bám theo người lạ" là beat — quyết định đã đổi
  hướng câu chuyện.

Viết beat thành từng dòng, theo thứ tự. Một video 60 giây thường có
5–9 beat. Nhiều hơn thế là đang cắt trailer, không phải kể truyện.

Ví dụ rút gọn — phim ngắn 45 giây, 6 beat, 6 thay đổi:

1. Mara băng qua chợ đêm dưới mưa, đang tìm một người.
2. Cô thấy chiếc ô đỏ của người lạ: hắn ở đây.
3. Cô bám theo; hắn rẽ góc phố và biến mất.
4. Chiếc ô nằm bỏ lại trong ngõ. Không phải hắn.
5. Cô bật cười chính mình, và nhận ra người bán há cảo đang nhìn cô.
6. Cô ngồi xuống: "Cho một bát." Có lẽ đêm nay chưa hỏng hẳn.

## 4. Shot list — bảng là hình thức bắt buộc

Mỗi beat thành một đến ba shot. Shot list là một **bảng**, giữ nó gọn:

| # | Beat | Shot | Camera | Thời lượng | Ghi chú |
|---|------|------|--------|-----------|---------|
| 1 | 1 | Mở cảnh chợ | Wide, crane hạ chậm | 8s | Mưa, neon, giờ xanh |
| 2 | 1 | Mara đi bộ | Medium track, ngang thắt lưng | 8s | Asset: mara-01 |
| 3 | 2 | Lộ diện ô đỏ | Push in vào ô | 6s | Điểm màu: đỏ trên nền teal |
| 4 | 3 | Bám theo qua đám đông | Track kiểu handheld | 8s | Hướng màn hình: L→R |
| 5 | 3 | Góc phố trống | Wide khoá máy | 5s | Beat của sự vắng mặt |
| 6 | 4 | Ô trong ngõ | Close-up góc thấp | 6s | Mưa quất lên ô |
| 7 | 5 | Mara bật cười | Medium close-up, push in | 8s | Shot diễn xuất |
| 8 | 6 | Hai bát mì, hơi bốc | Overhead, trôi chậm | 8s | Ấm áp kết thúc |

Cột Ghi chú gánh phần nặng nhất: ID tài sản, hướng màn hình, quyết
định màu, và khớp nối sang shot sau. Người (hoặc agent) viết prompt
làm việc từ bảng này, không làm việc từ đoạn văn kể truyện.

### Kỷ luật shot list

- **Một dòng là một lần sinh.** Một dòng cần hai lần sinh thì đó là
  hai dòng.
- **Hướng màn hình (screen direction — chiều nhân vật di chuyển
  trong khung hình, trái sang phải hay phải sang trái) là một cột,
  không phải trí nhớ.** Đánh dấu L→R hoặc R→L cho từng shot có
  chuyển động. Lật hướng là lỗi đa-shot phổ biến nhất và dễ phòng
  nhất.
- **Ghi khớp nối (join — cách hai shot cắt sang nhau).** Ví dụ "cắt
  trên tiếng cười của cô sang cảnh hai bát mì" hoặc "match cut
  (cắt nối hình giống nhau): đỏ của ô → đỏ của đèn lồng". Khâu lắp
  ráp không bao giờ phải đoán.
- **Đánh dấu shot rủi ro.** Shot diễn xuất cận mặt thì dùng
  image-to-video (sinh video từ một ảnh đầu vào) với khung hình
  khoá; shot mở cảnh rộng thì text-to-video (sinh video từ chữ)
  là đủ. Rủi ro ghi sớm thì xử lý sớm.
- **Ngân sách giây.** Tổng thời lượng chia cho số shot là ngân sách
  mỗi shot. Video 60 giây, clip 8 giây một cái, là tối đa 8 shot.
  Lên kế hoạch 8, không phải 15.

## 5. Storyboard — tài liệu kế hoạch, không phải tác phẩm

Không cần biết vẽ. Storyboard cho video AI là tài liệu kế hoạch:
ô hộp, người que, mũi tên đều được. Việc của nó là bắt các vấn đề
chữ che mất: địa lý không nối, nhịp không có chỗ thở, năm close-up
(cận cảnh) liền nhau.

### Tấm board tối thiểu dùng được

Mỗi shot một panel (ô hình). Mỗi panel có:

- Một phác thảo thô (một hình chữ nhật ghi "Mara L→R" kèm mũi tên
  cũng tính);
- Số shot, khớp với shot list;
- Dòng camera (cỡ cảnh + chuyển động);
- Việc truyện một dòng của beat ("cô nhận ra không phải hắn");
- Thời lượng.

Xếp các panel theo thứ tự và đọc từ trái sang phải, tìm bốn thứ:

1. **Địa lý.** Lần được vị trí của mọi người từ panel này sang
   panel kia không? Nhân vật "dịch chuyển tức thời" thì khán giả
   cảm thấy dù không gọi tên được.
2. **Nhịp cỡ cảnh.** Wide → medium → close-up → wide là nhịp thở
   được. Sáu medium liền nhau gây ngạt. Luân phiên có chủ đích.
3. **Hướng màn hình.** Mũi tên phải chảy nhất quán. Một lần lật
   hướng cần có lý do (và một ghi chú trong shot list).
4. **Nhịp độ.** Đánh dấu các panel tĩnh lặng. Video không có shot
   tĩnh lặng nào sẽ thấy cuống; shot góc phố trống trong ví dụ
   đang làm việc thật, không phải shot thừa.

### Ghi chú storyboard riêng cho video AI

- **Đánh dấu chiến lược sinh cho từng panel:** text-to-video,
  image-to-video, hay "sinh ảnh tĩnh trước rồi mới làm chuyển động".
  Shot rủi ro được chiến lược cẩn thận.
- **Panel là đặc tả khung hình đầu.** Với shot image-to-video, panel
  trên board *chính là* đặc tả của khung hình đầu tiên (first frame).
  Mô tả hoặc sinh ảnh tĩnh đó với cùng mức chăm chút như prompt video.
- **Ghi điều mỗi shot phải giữ nguyên.** Mang trường Preserve (giữ
  nguyên — phần của shot-brief liệt kê những gì không được thay đổi)
  lên panel. Quyết định liên tục phải nằm ở nơi mắt nhìn tới.

### Khi nào bỏ qua storyboard

Shot đơn, bản thử, thí nghiệm không cần board. Luật là: vẽ board
khi các shot phải liên quan đến nhau — thường từ ba shot trở lên,
hoặc bất cứ khi nào có thoại, truy đuổi, hay một cú lộ diện (reveal).

## 6. Quality gates — cổng có răng

Cổng là điểm kiểm tra có răng: dự án không đi tiếp cho đến khi câu
hỏi của cổng được trả lời. Mỗi cổng tối đa hai vòng sửa.

- **Gate 1 — Story.** Beat đã liệt kê, mỗi beat là một thay đổi thật.
  Câu hỏi: *truyện có đứng được trong một đoạn văn không?* Chưa
  đứng được thì chưa có shot list.
- **Gate 2 — Style proof (chứng minh phong cách).** Sinh một shot mở
  cảnh và một close-up bằng style lens (thấu kính phong cách — bộ
  mô tả phong cách hình ảnh dùng chung cho cả dự án) của dự án.
  Câu hỏi: *hình ảnh có giữ được qua các cỡ cảnh không?* Sửa thấu
  kính ở đây, không sửa sau hai mươi lần sinh.
- **Gate 3 — Asset lock (khoá tài sản).** Nhân vật, sản phẩm, đạo cụ
  then chốt đã đăng ký ID và ảnh tham chiếu (xem chương
  `nhat-quan-nhan-vat.md`). Câu hỏi: *mọi shot có trích dẫn được
  tài sản của nó thay vì mô tả lại không?* Chưa khoá thì chưa sinh.
- **Gate 4 — Duyệt shot list.** Beat → shot đã thành bảng, hướng màn
  hình đã đánh dấu, khớp nối đã ghi, shot rủi ro đã gắn chiến lược
  sinh. Câu hỏi: *người khác cầm shot list này có sinh ra đúng video
  của mình không?* Chưa thì nó chưa phải kế hoạch.
- **Gate 5 — Kiểm từng shot.** Mỗi clip đã sinh được đối chiếu với
  brief của nó (thuộc chương QA). Câu hỏi cho từng clip: *nó có làm
  đúng việc truyện của nó không?* Sửa prompt (mỗi lần một biến) hoặc
  cắt shot. Đừng tích trữ clip "gần được".
- **Gate 6 — Kiểm bản lắp.** Xem bản cắt từ đầu đến cuối. Câu hỏi:
  *nó có chảy không?* Nhịp, chuyển cảnh, âm thanh, credit được phán
  ở đây — không bao giờ phán theo từng shot.

### Beat card — bài kiểm chống slideshow

Trước khi sinh shot của một beat, điền một thẻ cho beat đó:

- **Vật chuyển động chính:** (chỉ một — beat có đúng một nhân vật
  chính về mặt hình ảnh);
- **Trạng thái đầu → trạng thái cuối:** (cái gì thay đổi nhìn thấy
  được);
- **Chuyển động camera:** (đúng một chuyển động, có lý do);
- **Rủi ro hỏng:** (cái gì khả năng cao sẽ sai, và cách giảm nhẹ).

Beat mà không có gì thay đổi nhìn thấy được là một slide trình
chiếu, không phải beat truyện. Viết lại hoặc cắt. Thẻ này là bộ lọc
chất lượng rẻ nhất trong toàn pipeline (quy trình sản xuất).

## 7. Đường tắt cho việc đơn giản

Cho việc đơn giản (một shot sản phẩm, một clip mở cảnh, một bản thử):

1. Một shot-brief viết đầy đủ (theo chương prompt craft);
2. Dán dòng style lens vào;
3. Dán khối negative prompt (phần prompt liệt kê những gì model
   không được sinh ra) vào;
4. Sinh, đối chiếu với brief, xong.

Đường tắt không phải cẩu thả; đó là cùng một kỷ luật với giấy tờ đã
bỏ đi. Dùng nó bất cứ khi nào việc chỉ có một shot và không có yêu
cầu liên tục giữa các shot.

## 8. Luật không uốn cong

- **Story trước, prompt sau.** Một shot list viết trước mọi lần sinh
  thắng mười prompt xuất sắc sinh theo thứ tự ngẫu nhiên.
- **Mỗi shot phải tự kiếm được chỗ của nó.** Bỏ một shot mà không
  có gì thay đổi thì bỏ shot đó. Video AI cám dỗ người ta cứ sinh
  tiếp; biên tập mới là kỹ năng.
- **Lên kế hoạch cho khớp nối.** Shot không chỉ nằm cạnh nhau —
  chúng cắt sang nhau. Không ghi chuyển cảnh hay match cut cho từng
  khớp nối thì khâu lắp ráp thừa hưởng một đống lộn xộn.
- **Khoá tài sản trước khi sinh.** Nhân vật, sản phẩm, đạo cụ then
  chốt đăng ký trước lần sinh đầu tiên, không phải sau lần quay
  lại thứ ba.

## Điểm hay đoán sai ở chương này

- Dùng chương này làm tiền kỳ trọn gói của một dự án lớn: đây chỉ là
  tầng shot-list; tiền kỳ sâu (roles/scenes/Creative Package) là
  đợt 3, và truyện thuần là việc của `screenwriting` — nhảy thẳng
  từ ý tưởng sang shot list sẽ thiếu cả hai tầng trên.
- Viết beat dạng mô tả cảnh ("Mara bước vào chợ") rồi tưởng đã có
  beat: beat phải chứa một **thay đổi**; không có thay đổi thì beat
  card ở mục 6 sẽ phơi bày nó là slide.
- Để hướng màn hình trong đầu thay vì ghi thành cột: lật hướng là
  lỗi đa-shot phổ biến nhất, và nó chỉ rẻ khi được phòng trên giấy.
- Qua Gate 3 khi tài sản chưa khoá vì "sinh thử vài shot xem sao":
  những shot thử đó sẽ thành chuẩn tham chiếu sai cho cả dự án.
