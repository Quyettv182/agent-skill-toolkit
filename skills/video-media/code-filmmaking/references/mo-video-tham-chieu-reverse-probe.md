# Mổ video tham chiếu hai lớp (reverse-probe)

> **Nguồn kỷ luật:** chắt lọc 2026-12-24 từ zhenbai123/GPT-code-video-skills (MIT — xem `LICENSE-gpt-code-video-skills` ở gốc skill; dòng copyright upstream trống tên chủ), sau Cổng 2+3 sạch có điều kiện và thử cô lập đo số thật. Hồ sơ: `được lưu kèm trong thư viện cá nhân Nội dung dưới đây viết lại bằng lời nhà từ phương pháp; không chép references 14–15 (dính điều khoản thương mại bổ sung của nguồn thứ ba) hay catalog skill ngoài nguyên văn vào thư viện.

## Tuyến này là gì

Một kỷ luật **phân tích video tham chiếu thành gói tài liệu có cấu trúc** trước khi sản xuất video của mình: học format, nhịp, cấu trúc cảnh và cách đóng gói của một video mẫu (video thắng trên kênh, quảng cáo đối thủ, bản tin mẫu) rồi biến hiểu biết đó thành prompt/spec cho tuyến sản xuất của nhà. Đây là khâu *đọc* video, không phải khâu sinh video: chi phí phân tích gần như bằng không (công cụ đo xác định chạy local), giá trị nằm ở chỗ mọi kết luận về video mẫu đều có bằng chứng đo được hoặc được đánh dấu rõ là phán đoán chờ kiểm chứng.

Nguyên tắc hai lớp, là phần đáng giá nhất của phương pháp:

- **Lớp 1 — probe đo xác định:** chương trình đo những gì đo được bằng số mà không cần phán đoán: cắt shot và mốc cắt theo frame, storyboard lưới frame, bảng màu hex trích từ frame, waveform và ước lượng BPM, độ dài/tỉ lệ/fps, mật độ cắt. Kết quả lớp này lặp lại được: cùng video, cùng số.
- **Lớp 2 — agent phán:** agent đa phương thức xem storyboard và frame từng shot để phán những gì máy đo không phán được: loại hình ảnh của từng shot, phong cách khoá, nhân vật/bối cảnh/chất liệu thật, prompt suy ngược. Mọi phán đoán lớp 2 đi qua **hàng đợi review** tường minh — chưa review thì ghi rõ "chờ xem hình", không trình bày như sự thật.

Bài học đo thật khi thử cô lập (24/12/2026): probe phân loại một cảnh 3D procedural thành live-action với độ tin cậy 42% và tự đánh dấu chờ xem hình; prompt suy ngược xuất ra là placeholder chờ agent điền. Tức là công cụ **không** tự động đầu-cuối như tài liệu quảng bá gợi ý — nó là khung đo cộng hàng đợi review. Tin số lớp 1, kiểm chứng mọi thứ lớp 2 bằng mắt.

## Spec gói VIDEO.md

Gói phân tích một video tham chiếu gồm một file chỉ mục `VIDEO.md` và các file lớp đi kèm, đọc theo nhu cầu thay vì nạp tất cả:

- **Frontmatter máy đọc được:** file nguồn, thời lượng, độ phân giải, tỉ lệ khung, fps, số shot, mật độ cắt/phút, có audio không, BPM ước lượng, trạng thái review (đã review/chờ), tỉ lệ pha trộn loại hình ảnh suy ra. Frontmatter là nơi ghi rõ phần nào là đo, phần nào là suy ra.
- **Phán quyết một dòng:** pha trộn sản xuất suy ra + nhịp/audio, kèm số shot chưa review. Đọc dòng này là biết gói đáng tin tới đâu.
- **Bản đồ file:** mỗi file lớp một dòng — đường dẫn, dung lượng ước lượng, nội dung. Bốn lớp nội dung:
  1. `timeline` — một dòng mỗi shot; quy ước dấu: số đo ghi thẳng, số suy ra đánh dấu `~`. Không trộn hai loại mà không đánh dấu.
  2. `rhythm` — mốc cắt chính xác theo frame, đường cong chuyển động, BPM và quan hệ cắt–phách (đối chiếu với kỷ luật beat-sync của nhà khi cần số phách nghiệm thu).
  3. `cast` — phong cách hình ảnh khoá, nhân vật, bối cảnh, chất liệu thật xuất hiện.
  4. `sound` + `packaging` — độ lớn audio, waveform, kiểm chứng giọng/nhạc/hiệu ứng; phụ đề, sticker, lớp phủ cố định tách khỏi hình nền.
- **Lớp tái dựng (`remake`):** prompt suy ngược từng shot, spec code-animation tương ứng, và hướng dẫn đổi chủ thể — viết cho video *của mình*, không phải bản sao của mẫu (xem kỷ luật bản quyền dưới).
- **Hàng đợi review:** danh sách shot chưa phán được kèm mẫu câu trả lời; agent xem storyboard/frame, điền phán quyết, rồi mới cập nhật gói. Shot chưa qua hàng đợi thì mọi kết luận phụ thuộc vào nó đều là tạm.
- **Mục bất định:** liệt kê thẳng những gì chưa kiểm chứng — số shot chưa review, phân loại độ tin cậy thấp, bảng màu thô. Gói không có mục này là gói đang giấu độ không chắc chắn.

## Taxonomy phân loại cảnh

Mỗi shot được gán một loại hình ảnh chính để quyết định tuyến tái dựng tương ứng. Khung phân loại nhà dùng khi mổ video:

- **Quay thật (live-action):** người/vật/bối cảnh thật trước máy quay — tái dựng bằng quay thật hoặc stills-first, không bằng code.
- **3D render / procedural:** hình học và ánh sáng sinh bằng máy — tuyến cảnh 3D procedural hoặc mô hình 3D của nhà.
- **2D animation / motion graphics:** nét vẽ, chữ động, biểu đồ chuyển động — tuyến code-filmmaking trực tiếp.
- **AI sinh (text-to-video / image-to-video):** dấu hiệu biến hình, chữ méo, vật lý lỏng — học cấu trúc shot, sinh lại bằng tuyến của nhà với still đã chấm.
- **Stop-motion (định cách từng khung), tư liệu lưu trữ, màn hình ghi lại (screen capture), hỗn hợp:** ghi rõ thành phần nào thuộc loại nào khi shot pha trộn; tỉ lệ pha trộn của cả video là tổng có trọng số theo thời lượng shot, không đếm đầu shot.

Ba cặp dễ nhầm phải xem hình mới phán: 3D procedural phong cách hoá dễ bị máy đo xếp thành quay thật; AI sinh chất lượng cao dễ bị xếp thành quay thật; 2D animation render bằng engine 3D dễ bị xếp thành 3D. Cả ba đều thuộc hàng đợi review bắt buộc — độ tin cậy của máy đo thấp là tín hiệu đưa vào hàng đợi, không phải lỗi cần giấu.

## Kỷ luật bản quyền: chỉ học cấu trúc

- Mổ video đối thủ/video thắng để học **cấu trúc**: thứ tự beat, nhịp cắt, vị trí hook, cách đóng gói phụ đề/lớp phủ, tỉ lệ loại hình ảnh. Không tái dựng nguyên trạng nội dung, nhân vật, lời thoại, hình ảnh hay nhạc của người khác — prompt suy ngược là công cụ hiểu shot, đầu ra sản xuất phải là chủ thể, bối cảnh và lời của mình.
- Sản phẩm thật xuất hiện trong video mẫu: khi làm phim sản phẩm của mình, dùng ảnh sản phẩm thật của mình làm tham chiếu khoá hình (real-image-first), không sinh lại sản phẩm bằng AI rồi tin hình sinh ra.
- Gói VIDEO.md của video người khác là tài liệu nội bộ; không đăng công khai gói phân tích kèm frame/storyboard của video có bản quyền.

## Khi nào dùng, khi nào không

- **Dùng khi:** cần học format một video mẫu trước khi sản xuất (kênh nội dung học video thắng, bản tin clip học mẫu bản tin, phim sản phẩm mổ quảng cáo đối thủ ở mức cấu trúc); cần số đo nhịp/cắt/màu của video tham chiếu để viết spec thay vì mô tả cảm tính.
- **Không dùng khi:** chỉ cần xem nhanh một video để lấy ý — xem trực tiếp rẻ hơn dựng gói; hoặc khi mục đích là sao chép nguyên trạng — kỷ luật trên cấm, không có ngoại lệ "đổi màu là của mình".
- Công cụ probe gốc nằm ở bản cách ly của nhà; chạy nó là chạy code bên thứ ba đã rà tĩnh — trỏ thư mục output và HOME vào thư mục làm việc của dự án, không để nó ghi trạng thái ra ngoài. Catalog skill ngoài đi kèm upstream chỉ là danh bạ ứng viên tiếp nhận, nhãn an toàn tự chấm của tác giả không thay quy trình rà soát của nhà.
