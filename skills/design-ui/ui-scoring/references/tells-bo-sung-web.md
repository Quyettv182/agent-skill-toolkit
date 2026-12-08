# Tell web bổ sung — "mặc định mới" và tell theo loại trang

> **Credits:** Viết lại từ `reference/tells.md` (§5, §6, §7) và `reference/web.md` của erkamyaman/unslop-anything (MIT, © Erkam Yaman)

File này giữ phần chữ web **chưa có tên** trong `references/slop-floor.md`: gom "mặc định mới" thành một mục kiểm riêng ở Bước 2, và tell riêng cho hai loại trang (app web và site). Phần đã có trong slop-floor không chép lại ở đây; các quy tắc bộ dò tương ứng (id, ánh xạ cột + mức) nằm ở `references/detect-rules.md`. Mọi tell dưới đây vẫn theo kỷ luật chung: ghi cột + mức Must fix/Worth fixing, phán quyết "giữ" theo DESIGN.md thắng mọi dòng ở đây.

## 1. "Mặc định mới" — mục kiểm riêng ở Bước 2

Mặc định cũ (gradient tím, chữ gradient, quầng sáng) phần lớn model đã học tránh. Mặc định mới trông "có gu", calm, sạch — và cũng là mẫu sẵn như mặc định cũ. Vòng sửa mà rơi vào đây là **tráo một mặc định bằng một mặc định khác**, không phải đã sửa xong. Khi nhìn ảnh chụp ở Bước 2, rà riêng các dấu hiệu sau:

- Mọi thứ trên nền trắng/trắng ngà, mọi nhóm nội dung trong thẻ bo góc viền xám 1px + bóng mềm, một bán kính bo duy nhất khắp trang.
- Đúng một nhấn xanh hoặc đen; phần còn lại của bảng màu không mang nghĩa gì.
- Icon trong ô vuông bo góc tô màu ở đầu mọi hàng (dạng quy tắc: `icon-tile`).
- Chấm màu nhỏ cạnh nhãn không mang trạng thái nào người dùng hành động theo (dạng quy tắc: `status-dot` — ngoại lệ trạng thái thật xem ở detect-rules.md).
- Tiêu đề mục kiểu "Overview", "Quick actions", "Recent activity" — chữ xám nhỏ hoặc giãn chữ viết hoa (dạng quy tắc: `tracked-caps-label`).
- Lề trống lớn được trình bày như "calm", tới mức nội dung người dùng đến vì nó chiếm ít màn hình hơn phần khung (chrome).
- Dòng chữ xám phụ dưới mọi tiêu đề, nói lại tiêu đề bằng từ khác.
- Một hàng ba con số thống kê ở đầu mọi màn hình chính.
- Một cỡ chữ và một độ đậm làm mọi việc; hoặc font web thay font hệ thống tốt mà không có lý do thương hiệu — thường là Inter nạp làm font duy nhất (dạng quy tắc: `default-font`).
- Khoảng cách giống hệt nhau khắp nơi, nên không có gì được gom nhóm.
- Chữ căn giữa ở chỗ một danh sách căn trái đọc nhanh hơn.
- Chữ xám tương phản thấp trên nền tô màu.
- Chú thích, annotation, callout trang trí không thêm thông tin.
- Hai nút trùng nhau cùng làm một việc.

**Hai phép thử** (chạy trên ảnh chụp ở Bước 2, ghi kết quả vào báo cáo):

1. **Che logo/tên sản phẩm:** che logo và tên sản phẩm trên ảnh chụp. Màn hình này có thuộc về một sản phẩm không liên quan được không — một app ngân hàng, một app thể dục và một app việc cần làm dùng chung được không? Nếu có, đó là mặc định, dù trông sạch đến đâu.
2. **Phép thử hàng xóm** (neighbor test): một đối thủ cùng ngành, nhận cùng một yêu cầu, có ra đúng màn hình này không? Nếu có, ít nhất một quyết định phải khác đi — và ở vòng sửa phải nói rõ quyết định nào đã đổi.

## 2. Phân loại trang trước khi rà tell

Hai loại trang hỏng theo hai cách khác nhau; chấm lẫn sẽ phạt oan:

- **App web** (nơi người ta làm việc: dashboard, trình soạn, cài đặt, quản trị, hộp thư, thanh toán): xét như app — đường làm việc (task path) trước, mật độ hợp với dùng hằng ngày, khung yên tĩnh, nội dung mang màu. Một hero kiểu landing nằm trong app là tell.
- **Site** (trang thuyết phục người ta hành động: landing, bảng giá, portfolio, nhà hàng, sự kiện): xét trên việc khách có hiểu lời chào hàng và tìm thấy hành động chính trong vài giây không, và trang có thuộc về ai khác cũng được không.

Site marketing của một sản phẩm và app của nó là **hai phạm vi chấm riêng** — mỗi lượt chỉ chấm một, như luật "một trang ở trạng thái đầu tiên" của Bước 1.

## 3. Tell riêng cho site

- **Hero tổ hợp:** eyebrow dạng pill giãn chữ ("✨ New: AI-powered") + tiêu đề gradient + dòng phụ nói lại tiêu đề + hai nút + một blob mờ phía sau. Từng mảnh đã có trong slop-floor; tổ hợp đủ bộ là một tell riêng, mức Must fix.
- Hero không cho thấy sản phẩm thật, hoặc cho thấy một cửa sổ trình duyệt giả vẽ tay.
- Ba thẻ tính năng (icon tile + tiêu đề hai từ + một câu) lặp lại ở mọi mục.
- Logo wall, lưới testimonial với avatar mẫu (dạng quy tắc: `unverified-claim`).
- Bảng giá có thẻ "phổ biến nhất" phát sáng, và checklist giống hệt nhau ở mọi gói.
- Dải đăng ký email ở cuối mọi trang, bất kể trang đó để làm gì.
- Cuộn bị chiếm quyền (scroll-jacking), parallax, mọi mục fade-up khi cuộn tới.
- Hơn ~80 từ trên một màn hình của landing page; tiêu đề dài hơn hai dòng ở bề rộng 1280px.
- Tiêu đề hero, câu chính và hành động chính không cùng lọt trong khung 1280×800.

## 4. Tell riêng cho app web

- Dashboard mở đầu bằng lời chào và ba thẻ thống kê thay vì thứ người dùng đến để làm.
- Mọi mục trong một thẻ có viền, thẻ xếp lưới đều nhau, một bán kính bo khắp nơi.
- Thẻ thống kê có sparkline, icon, delta có màu mà không nói "so với cái gì" (delta không có mốc so sánh là số trang trí).
- Biểu đồ dùng cầu vồng màu trong cùng một chuỗi số liệu, cột phát sáng, hoặc dữ liệu placeholder trình bày như thật.
- Thanh bên có icon trong ô tô màu cạnh mọi mục (dạng quy tắc: `icon-tile`), hoặc chiều cao hàng và khoảng cách không đều.
- Bảng bị biến thành thẻ trên desktop, hoặc thẻ đáng lẽ phải là bảng.
- Modal cho việc đáng lẽ là một trang hoặc sửa tại chỗ; toast cho lỗi mà người dùng buộc phải xử lý (lỗi đó sẽ biến mất trước khi kịp đọc).
- Dạng quy tắc đi kèm: `transition-all`, `hover-scale`, `decorative-pulse` — xem detect-rules.md.

## 5. Phần mở rộng cho các tell đã có

- **`glass-everywhere`:** slop-floor cấm quầng mờ/blob trang trí sau nội dung nhưng chưa đặt tên hiệu ứng kính (glassmorphism) phủ khắp nơi. Nay có tên: blur + nền bán trong suốt trên **nhiều bề mặt nội dung** trong cùng một trang là một tell (Màu, Worth fixing). Vật liệu mờ của hệ thống nằm sau thanh công cụ/sheet thì không tính.
- **`unverified-claim`:** nhà trước đây cấm số bịa và "logo wall của công ty không phải khách" nằm rải ở audit.md. Nay gộp thành một tell có tên: mọi tuyên bố xã hội/tốc độ không chống lưng được — số khách hàng, logo wall, testimonial, "10x faster" — là một tell (Nội dung, Must fix khi là bịa). Tuyên bố có nguồn thật ghi được nguồn thì giữ.
- **`status-dot`:** nhà cấm chấm trang trí trên nav/hàng; phần mới là **ngoại lệ viết rõ**: chấm mang trạng thái thật (chưa đọc, online), có dự phòng chữ hoặc hình (không bao giờ chỉ bằng màu), nhất quán toàn app → phán quyết "giữ", không trừ điểm.
- **`default-lucide`:** slop-floor có luật một họ icon không tự vẽ; phần mới là mức chi tiết — icon Lucide mẫu (Zap, Rocket, Shield, Star) ở đúng cỡ/nét mặc định, đứng thay cho "một tính năng", là tell dù cả trang chỉ dùng một họ icon (Bố cục, Worth fixing).
- **`transition-all`:** nhà đã cấm animate width/height và chuyển động theo thói quen; mẫu mã `transition: all` nay có tên riêng để rà mã và rà CSS đã render (Hoàn thiện, Worth fixing). Cách sửa: kể tên thuộc tính (`transition-colors`, `transform, opacity`).

## 6. Đo cứng bổ sung cho bản web (đo ở Bước 1)

Các mục này bổ sung cho danh sách đo cứng hiện có của Bước 1 — đo trên bản render/DOM bằng trình duyệt của nhà:

- **Zoom 200%:** phóng trang lên 200% — không có gì chồng đè, biến mất hay bị cắt. Đây cũng là đường xác minh bản web của quy tắc `fixed-text-size`.
- **Tab xuyên trang:** Tab từ thanh địa chỉ qua hết trang — mọi điểm dừng đều nhìn thấy và đúng thứ tự đọc; Enter/Space kích hoạt được; Escape đóng được thứ vừa mở. Đây là đường xác minh trên render của `focus-removed` và `clickable-div`.
- **URL có nghĩa:** nút quay lại của trình duyệt về đúng view trước; bộ lọc/tab/tìm kiếm/phân trang mà người ta có thể muốn chia sẻ thì nằm trong URL; mở tab mới hoạt động.
- **Không cuộn ngang ở 375px**, và bố cục giữ được ở 1920px (chiều rộng nội dung có trần và căn giữa).
- **Biểu mẫu:** nhãn thật (không phải placeholder làm nhãn), đúng `type` và `autocomplete`, lỗi hiện cạnh ô bằng lời, dữ liệu đã nhập còn nguyên sau khi báo lỗi.
