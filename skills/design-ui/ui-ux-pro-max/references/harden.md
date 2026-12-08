# Làm cứng UI cho production — input cực đoan, lỗi, i18n

> **Credits:** Viết lại bằng lời nhà từ pbakaus/impeccable (Apache-2.0), file `reference/harden.md`

Một giao diện chỉ chạy đẹp với dữ liệu hoàn hảo chưa sẵn sàng cho production (môi trường thật người dùng dùng). File này là checklist làm cứng (hardening) lúc dựng: thử giao diện với đầu vào cực đoan, kịch bản lỗi và điều kiện mạng/ngôn ngữ thật, rồi sửa trước khi giao — không đợi người dùng thật vấp phải.

Đọc file này khi: trang sắp lên production, form/danh sách/bảng dữ liệu sắp nhận dữ liệu thật, hoặc sản phẩm có người dùng ngoài một ngôn ngữ/một thị trường.

## 1. Ba nhóm thử nghiệm phải nghĩ tới trước

1. **Input cực đoan:** chữ rất dài (tên, tiêu đề, mô tả hàng trăm ký tự), chữ rất ngắn (rỗng, một ký tự), ký tự đặc biệt (emoji, dấu, chữ RTL — right-to-left, chữ viết từ phải sang trái), số rất lớn (hàng triệu, hàng tỷ), rất nhiều mục (danh sách 1.000+, menu chọn 50+ lựa chọn), và không có dữ liệu nào (trạng thái rỗng).
2. **Kịch bản lỗi:** mất mạng, mạng chậm, hết thời gian chờ (timeout), lỗi API theo từng mã trạng thái, lỗi kiểm tra dữ liệu (validation), lỗi quyền truy cập, bị giới hạn tần suất (rate limiting), và thao tác đồng thời (concurrent operations — hai hành động cùng lúc trên cùng một dữ liệu).
3. **Quốc tế hoá (i18n — internationalization):** bản dịch dài hơn bản gốc, ngôn ngữ RTL, các bộ chữ khác nhau (Hán, Nhật, Hàn, emoji), định dạng ngày/giờ, định dạng số, ký hiệu tiền tệ theo locale (định dạng riêng của từng ngôn ngữ/vùng).

## 2. Tràn chữ và xuống dòng (text overflow)

- **Một dòng:** cắt bằng dấu chấm lửng (`overflow: hidden; text-overflow: ellipsis; white-space: nowrap`) chỉ khi ngữ cảnh cho phép mất phần đuôi — tên/mã ngắn thì được, nội dung người dùng cần đọc hết thì không.
- **Nhiều dòng:** giới hạn số dòng bằng line-clamp khi thiết kế cố định chiều cao; còn lại ưu tiên cho chữ tự xuống dòng (`overflow-wrap: break-word; hyphens: auto`) và để container giãn theo nội dung.
- **Flex/Grid:** mục con trong flex/grid phải có `min-width: 0` (và `min-height: 0` với grid) — thiếu dòng này, nội dung dài sẽ đẩy vỡ bố cục thay vì tự co/cắt.
- **Cỡ chữ responsive:** dùng `clamp()` cho cỡ chữ linh hoạt (fluid typography — cỡ chữ tự co giãn theo bề rộng màn hình); giữ sàn đọc được — thân chữ 16px trên mobile (14px chỉ cho chữ phụ thật sự; dưới 16px, iOS Safari tự phóng to khi focus vào ô nhập và làm vỡ bố cục form).
- **Thử phóng chữ tới 200%:** container phải giãn được theo chữ, không cắt mất nội dung.

## 3. Quốc tế hoá (i18n)

### Ngân sách độ dài bản dịch

- Chừa **thêm 30–40% không gian** cho bản dịch so với bản gốc tiếng Anh (tiếng Đức thường dài hơn khoảng 30% — mốc hay dùng để thử).
- Dùng flex/grid tự thích ứng theo nội dung; **không đặt chiều rộng cố định cho container chứa chữ** (ví dụ nút bấm rộng cố định theo chữ tiếng Anh ngắn sẽ vỡ với bản dịch dài — đặt padding thay vì width).

### RTL (ngôn ngữ viết phải-sang-trái: tiếng Ả Rập, Hebrew…)

- Dùng **thuộc tính logic** của CSS thay cho thuộc tính vật lý: `margin-inline-start` thay `margin-left`, `padding-inline` thay `padding-left/right`, `border-inline-end` thay `border-right` — bố cục tự lật khi `dir="rtl"`.
- Icon có hướng (mũi tên tiến/lùi, chevron) phải lật gương trong RTL (`[dir="rtl"] .arrow { transform: scaleX(-1); }`); icon không hướng (tìm kiếm, cài đặt) thì không lật.
- Đặc thù chữ Ả Rập/Ba Tư: giữ nguyên ký tự Zero-Width Non-Joiner (U+200C — ký tự nối/không nối vô hình, việc lọc bỏ nó làm đổi nghĩa từ ghép trong tiếng Ba Tư/Kurd); phân biệt biến thể Yeh/Kaf giữa tiếng Ba Tư (ی U+06CC, ک U+06A9) và tiếng Ả Rập (ي U+064A, ك U+0643) — lưu đúng dạng gốc, khi tìm kiếm/kiểm tra thì coi hai biến thể là tương đương để không khoá người dùng vì bàn phím khác nhau.
- Chữ số và lịch theo locale: một số locale dùng chữ số Ả Rập-Ấn Đông (۰-۹, ٠-٩) thay chữ số Tây; lịch Ba Tư (Jalali) và lịch Hồi giáo khác lịch Gregorius. Dùng `Intl.NumberFormat` / `Intl.DateTimeFormat` với đúng locale (và tham số calendar khi cần) thay vì tự định dạng tay.

### Bộ chữ, ngày/giờ, số, tiền, số nhiều

- Mã hoá UTF-8 ở mọi nơi; thử với chữ CJK (Trung/Nhật/Hàn) và emoji (emoji chiếm 2–4 byte, đừng cắt chuỗi theo byte).
- Ngày/giờ, số và tiền tệ luôn qua API `Intl` của nền tảng (`Intl.DateTimeFormat`, `Intl.NumberFormat` với `style: 'currency'`) — cùng một giá trị hiển thị khác nhau theo locale (ví dụ `1,000` vs `1.000` cho dấu phân cách nghìn) và đó là đúng, không phải lỗi.
- Số nhiều (pluralization) không tự ghép đuôi kiểu tiếng Anh (`item` + `s`): nhiều ngôn ngữ có 3–6 dạng số nhiều. Giao cho thư viện i18n xử lý theo count.

## 4. Xử lý lỗi

### Lỗi mạng và API

- Mọi lỗi đều cần: thông điệp rõ ràng nói **chuyện gì đã xảy ra**, nút thử lại (retry) khi hành động có thể làm lại được, và lối thoát (về trang trước / dùng tiếp phần còn lại) — không để một khối lỗi chặn toàn bộ giao diện.
- Xử lý theo mã trạng thái, không gộp một thông điệp chung:
  - **400** — hiện lỗi kiểm tra dữ liệu cụ thể từ máy chủ, gắn với đúng trường.
  - **401** — đưa về đăng nhập, giữ lại ngữ cảnh để quay lại sau khi đăng nhập.
  - **403** — hiện trạng thái không có quyền, nói rõ thiếu quyền gì / xin quyền ở đâu.
  - **404** — hiện trạng thái không tìm thấy, kèm lối đi tiếp (tìm kiếm, trang chủ).
  - **429** — hiện thông điệp bị giới hạn tần suất, nói khi nào thử lại được nếu biết.
  - **500** — thông điệp chung dễ hiểu + đường liên hệ hỗ trợ; không lộ chi tiết kỹ thuật của máy chủ.
- Có chế độ ngoại tuyến (offline) hoặc ít nhất thông báo mất kết nối khi sản phẩm phụ thuộc mạng liên tục; xử lý riêng kịch bản timeout (không quay vòng tải vô hạn).

### Lỗi form

- Lỗi đặt cạnh đúng trường gây lỗi, thông điệp cụ thể và gợi ý cách sửa; **giữ nguyên dữ liệu người dùng đã nhập** sau khi báo lỗi.
- Không chặn nộp form một cách không cần thiết; kiểm tra phía client (trình duyệt) chỉ để phản hồi nhanh — kiểm tra và làm sạch dữ liệu phía máy chủ là bắt buộc, không bao giờ chỉ tin client.

### Suy giảm duyên dáng (graceful degradation)

- Chức năng lõi vẫn dùng được khi một tính năng nâng cao không được hỗ trợ: phát hiện tính năng (feature detection) thay vì đoán theo tên trình duyệt, ảnh có alt text, có phương án dự phòng (fallback) cho CSS/JS không được hỗ trợ.

## 5. Trường hợp biên và trạng thái đặc biệt

- **Trạng thái rỗng:** danh sách trống, tìm kiếm không có kết quả, không có thông báo, chưa có dữ liệu — mỗi trạng thái rỗng cần một hành động tiếp theo rõ ràng (xem thêm `references/onboard.md`).
- **Trạng thái tải:** tải lần đầu, tải thêm trang, làm mới — nói rõ đang tải cái gì ("Đang tải dự án của bạn…"), hiện khung giữ chỗ (skeleton) thay vì trang trắng; thao tác dài thì cho ước lượng thời gian nếu có cơ sở.
- **Dữ liệu lớn:** phân trang hoặc cuộn ảo (virtual scrolling), kèm tìm kiếm/lọc; không tải một lần 10.000 mục.
- **Thao tác đồng thời:** khoá nút nộp khi đang xử lý (chống nộp hai lần), xử lý tranh chấp dữ liệu (race condition), cập nhật lạc quan (optimistic update) phải có đường hoàn lui (rollback) khi máy chủ từ chối.
- **Cử chỉ bị ngắt** (thanh trượt tự chế, bề mặt kéo, dải điều khiển cuộn được): ngón tay/chuột thứ hai chạm vào giữa lúc kéo thì thao tác kéo đầu tiên giữ nguyên con trỏ của nó hoặc kết thúc sạch, không nhảy sang con trỏ mới; trình duyệt huỷ cử chỉ để cuộn (`pointercancel`), mất capture (`lostpointercapture`), thả chuột ngoài vùng điều khiển, hay cửa sổ mất focus giữa lúc kéo — mọi trường hợp đều phải xoá trạng thái đang kéo và thả capture, để lần chạm/kéo tiếp theo hoạt động ngay không cần tải lại trang.
- **Trạng thái quyền:** không có quyền xem, không có quyền sửa, chế độ chỉ-đọc — mỗi trạng thái nói rõ vì sao và làm thế nào để có quyền.
- **Tương thích trình duyệt:** polyfill/fallback cho tính năng mới, kiểm trên đúng các trình duyệt đích của project.

## 6. Kiểm tra dữ liệu đầu vào

- Phía client: trường bắt buộc, định dạng (email, điện thoại, URL), giới hạn độ dài, mẫu ký tự cho phép — và hiện gợi ý ràng buộc ngay cạnh trường (ví dụ thuộc tính `maxlength`, `pattern`, `aria-describedby` trỏ tới dòng gợi ý).
- Phía máy chủ (luôn luôn): kiểm tra và làm sạch mọi đầu vào, chống tấn công chèn mã (injection), giới hạn tần suất. Client đúng không có nghĩa máy chủ được bỏ qua.

## 7. Khả năng chống chịu về accessibility và hiệu năng

- **Accessibility:** mọi chức năng dùng được bằng bàn phím (thứ tự tab hợp lý, quản lý focus trong hộp thoại, skip link cho nội dung dài); vùng live region thông báo thay đổi động cho trình đọc màn hình; kiểm chế độ tương phản cao (không truyền nghĩa bằng màu đơn độc).
- **Hiệu năng khi mạng chậm:** tải ảnh tăng dần, skeleton, cập nhật lạc quan, hỗ trợ offline khi phù hợp.
- **Rò rỉ tài nguyên:** dọn listener, huỷ subscription, xoá timer/interval, huỷ request đang chờ khi component bị gỡ — rò rỉ bộ nhớ là lỗi production, không phải lỗi thẩm mỹ.
- **Chống dồn thao tác:** debounce cho ô tìm kiếm (ví dụ 300ms), throttle cho handler cuộn (ví dụ 100ms).

## 8. Cách kiểm trước khi giao

**Kiểm tay:**

- Đổ dữ liệu cực đoan vào mọi bề mặt: tên 100+ ký tự, trường rỗng, emoji ở mọi ô chữ.
- Đổi ngôn ngữ (kể cả một ngôn ngữ dài và một ngôn ngữ RTL), tắt mạng, bóp băng thông xuống mức 3G.
- Dùng thử chỉ bằng bàn phím và bằng trình đọc màn hình; thử trên trình duyệt cũ trong phạm vi đích.

**Kiểm tự động (khi project có hạ tầng):**

- Unit test cho các trường hợp biên, integration test cho kịch bản lỗi, E2E cho đường đi trọng yếu, kiểm hồi quy hình ảnh (visual regression) và kiểm accessibility tự động (axe, WAVE).
- Mỗi lỗi cử chỉ đã sửa và xác nhận được thì thêm một kiểm hồi quy hành vi, khi test runner của project lái được thao tác nhập liệu đó.

**Khi báo cáo kết quả kiểm cử chỉ:** nói rõ bằng chứng đến từ đâu (viewport giả lập, thao tác chạm tổng hợp, engine nào, hay thiết bị thật) và nêu phần nào chưa kiểm được — không trình bày phần chưa kiểm như đã kiểm.

## Những lỗi hay gặp (tránh)

- Giả định đầu vào luôn hoàn hảo; bỏ qua i18n vì "bản đầu chỉ một ngôn ngữ"; thông điệp lỗi chung chung kiểu "Đã xảy ra lỗi".
- Quên kịch bản offline/mạng chậm; chỉ tin kiểm tra phía client; đặt chiều rộng cố định cho chữ; giả định độ dài chữ tiếng Anh là chuẩn.
- Một component lỗi làm sập/chặn cả giao diện.
