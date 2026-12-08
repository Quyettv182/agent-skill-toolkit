# Onboarding — luồng lần đầu dùng và trạng thái rỗng

> **Credits:** Viết lại bằng lời nhà từ pbakaus/impeccable (Apache-2.0), file `reference/onboard.md`

Việc của onboarding (hướng dẫn người dùng mới làm quen sản phẩm) không phải dạy hết sản phẩm. Việc của nó là đưa người dùng tới **khoảnh khắc "aha"** (aha moment — khoảnh khắc người dùng lần đầu nhận được giá trị thật khiến sản phẩm đáng dùng) càng nhanh càng tốt. Trước khi thiết kế, cần biết hai thứ: khoảnh khắc aha muốn hướng tới là gì, và trình độ kinh nghiệm của nhóm người dùng đích.

Đọc file này khi: dựng luồng đăng ký/kích hoạt lần đầu, thiết kế trạng thái rỗng cho màn hình/danh sách, hoặc rà vì sao người dùng mới bỏ đi sớm.

## 1. Đánh giá nhu cầu onboarding

1. **Thử thách:** người dùng đang muốn làm gì? Điểm nào trong trải nghiệm hiện tại gây khó hiểu? Họ mắc kẹt hoặc bỏ đi ở đâu? Khoảnh khắc aha cần đạt là gì?
2. **Người dùng:** trình độ nào (mới hẳn, người dùng có kinh nghiệm, hay hỗn hợp)? Động lực gì (tự nguyện khám phá hay bị yêu cầu dùng vì công việc)? Ngân sách thời gian bao nhiêu (5 phút hay 30 phút)? Họ đến từ đối thủ hay mới với cả loại sản phẩm?
3. **Định nghĩa thành công:** tối thiểu người dùng cần học được gì để dùng được? Hành động then chốt muốn họ làm là gì (tạo dự án đầu tiên, mời người đầu tiên…)? Đo onboarding chạy tốt bằng gì (tỉ lệ hoàn thành, thời gian tới giá trị đầu tiên — time to value)?

Onboarding chỉ dạy phần tối thiểu dẫn tới thành công đó; phần còn lại để khám phá theo ngữ cảnh sau.

## 2. Năm nguyên tắc lõi

- **Cho thấy, đừng chỉ kể (show, don't tell):** minh hoạ bằng ví dụ chạy thật, cho dùng chức năng thật ngay trong onboarding — không dựng một "chế độ hướng dẫn" tách rời khỏi sản phẩm.
- **Cho phép bỏ qua khi có thể:** người dùng có kinh nghiệm được bỏ qua (skip), không bị chặn khỏi sản phẩm; luôn có lựa chọn "Bỏ qua" / "Tôi tự khám phá".
- **Thời gian tới giá trị (time to value):** đưa khoảnh khắc aha lên sớm nhất; dạy 20% kiến thức mang lại 80% giá trị trước; tính năng nâng cao để dành cho khám phá theo ngữ cảnh.
- **Ngữ cảnh hơn nghi lễ (context over ceremony):** dạy tính năng đúng lúc người dùng cần tới nó, không dạy dồn lên đầu; trạng thái rỗng chính là cơ hội onboarding; gợi ý đặt ngay tại điểm dùng.
- **Tôn trọng trí tuệ người dùng:** không lên giọng dạy đời, không giải thích điều hiển nhiên; ngắn, rõ, và giả định người dùng hiểu được các pattern (mẫu tương tác) chuẩn.

## 3. Các hình thức onboarding

### 3.1 Onboarding sản phẩm lần đầu

- **Màn hình chào:** nêu rõ sản phẩm là gì / giá trị chính, người dùng sẽ học/làm được gì, ước lượng thời gian trung thực, và lựa chọn bỏ qua cho người đã biết.
- **Thiết lập tài khoản:** chỉ thu thông tin tối thiểu bắt buộc (phần còn lại thu sau), giải thích vì sao hỏi từng mục, dùng giá trị mặc định thông minh khi có thể, đăng nhập qua mạng xã hội khi phù hợp.
- **Giới thiệu khái niệm lõi:** chỉ 1–3 khái niệm trung tâm (không phải mọi thứ), ngôn ngữ đơn giản kèm ví dụ, tương tác được thì tốt hơn đọc chay, có chỉ báo tiến trình (bước 1/3).
- **Thành công đầu tiên:** dẫn người dùng hoàn thành một việc thật; dùng ví dụ điền sẵn hoặc mẫu (template) để họ không bắt đầu từ trang trắng; ghi nhận khi hoàn thành (vừa đủ, không phô trương) và chỉ rõ bước tiếp theo.

### 3.2 Khám phá và dùng tính năng (feature discovery)

- **Trạng thái rỗng** — xem mục 4, đây là bề mặt khám phá quan trọng nhất.
- **Tooltip theo ngữ cảnh (contextual tooltip — hộp gợi ý nhỏ hiện cạnh đúng phần tử giao diện):** hiện đúng lúc người dùng lần đầu gặp tính năng, chỉ thẳng vào phần tử liên quan, giải thích ngắn kèm lợi ích, đóng được và có "Không hiện lại"; có thể kèm liên kết "Tìm hiểu thêm".
- **Thông báo tính năng mới:** nêu cái mới và vì sao đáng quan tâm, cho dùng thử ngay, đóng được.
- **Onboarding tăng dần (progressive onboarding):** dạy tính năng khi người dùng chạm tới nó, đánh dấu tính năng mới/chưa dùng, mở độ phức tạp dần thay vì phô bày mọi lựa chọn ngay từ đầu.

### 3.3 Tour hướng dẫn (guided tour / walkthrough)

- **Khi dùng:** giao diện phức tạp nhiều tính năng, thay đổi lớn trên sản phẩm đang chạy, hoặc công cụ chuyên ngành cần kiến thức miền.
- **Cách dựng:** làm nổi bật từng phần tử (làm mờ phần còn lại), mỗi tour tối đa 3–7 bước, cho bấm xuyên qua tự do, luôn có "Bỏ qua tour", và xem lại được từ menu trợ giúp.
- **Thực hành tốt:** tương tác thật hơn xem thụ động (cho bấm nút thật), bám theo luồng việc ("Tạo một dự án") thay vì liệt kê tính năng ("Đây là nút dự án"), có dữ liệu mẫu để thao tác chạy được.

### 3.4 Bài tập tương tác (interactive tutorial)

- **Khi dùng:** người dùng cần luyện tay thật, khái niệm phức tạp/lạ, hoặc môi trường rủi ro cao cần tập trong vùng an toàn trước.
- **Cách dựng:** môi trường sandbox (vùng thử tách rời) với dữ liệu mẫu, mục tiêu rõ ("Tạo biểu đồ doanh thu theo vùng"), hướng dẫn từng bước, có kiểm tra người dùng đã làm đúng, và một khoảnh khắc "tốt nghiệp" xác nhận họ sẵn sàng dùng thật.

### 3.5 Tài liệu và trợ giúp trong sản phẩm

- Liên kết trợ giúp theo ngữ cảnh rải khắp giao diện; bảng phím tắt tra cứu được; trung tâm trợ giúp tìm kiếm được; video hướng dẫn cho luồng phức tạp.
- Mẫu hay dùng: icon `?` cạnh tính năng phức tạp, liên kết "Tìm hiểu thêm" trong tooltip, gợi ý phím tắt hiện ngay trên bề mặt (ví dụ `⌘K` trên ô tìm kiếm).

## 4. Thiết kế trạng thái rỗng (empty state)

Trạng thái rỗng lần-đầu-dùng (first-use) phải mang đủ **năm thành phần** dưới đây. Các loại trạng thái rỗng khác cần ít hơn: trạng thái do người dùng tự xoá thì giữ nhẹ, trạng thái không-có-kết-quả chủ yếu cần một lối thoát.

1. **Cái gì sẽ ở đây:** "Các dự án gần đây của bạn sẽ hiện ở đây."
2. **Vì sao nó đáng giá:** "Dự án giúp bạn tổ chức công việc và cộng tác với nhóm."
3. **Bắt đầu thế nào:** một CTA (call to action — nút kêu gọi hành động) rõ ràng tạo mục đầu tiên, kèm lựa chọn bắt đầu từ mẫu: `[Tạo dự án đầu tiên]` hoặc `[Bắt đầu từ mẫu]`.
4. **Điểm nhấn thị giác:** minh hoạ hoặc icon — không để chữ trơ trên trang trắng.
5. **Trợ giúp theo ngữ cảnh:** "Cần hỗ trợ bắt đầu? [Xem video hướng dẫn 2 phút]".

**Năm loại trạng thái rỗng, xử lý khác nhau:**

| Loại | Tình huống | Trọng tâm |
|---|---|---|
| Lần đầu dùng | Chưa từng dùng tính năng | Nhấn giá trị, cho mẫu/template |
| Người dùng tự xoá | Chủ động xoá hết | Nhẹ nhàng, dễ tạo lại |
| Không có kết quả | Tìm kiếm/lọc không ra gì | Gợi ý đổi truy vấn, nút xoá bộ lọc |
| Không có quyền | Không truy cập được | Giải thích vì sao, cách xin quyền |
| Lỗi tải | Tải dữ liệu thất bại | Nói chuyện gì đã xảy ra, nút thử lại |

## 5. Mẫu triển khai kỹ thuật

- **Thư viện gợi ý (chỉ là tên để project tự chọn, không bắt buộc):** tooltip — Floating UI, Tippy.js; tour — Driver.js, React Joyride (đều MIT); hộp thoại — bẫy focus (focus trap), đóng bằng phím ESC và bấm ra ngoài (backdrop).
- **Theo dõi tiến trình:** lưu trạng thái "đã xem/đã hoàn thành" ở bộ nhớ cục bộ (localStorage); **khoá (key) phải gắn kèm định danh tài khoản và phiên bản onboarding** — ví dụ `onboarding-completed:v1:<userId>`, `feature-tooltip-seen-reports:v1:<userId>` — để một trình duyệt dùng chung không làm tài khoản này kế thừa tiến trình của tài khoản khác.
- **Chỉ hiện một lần:** tôn trọng lần đóng/bỏ qua của người dùng; không hiện lại onboarding ban đầu cho người dùng quay lại.
- **Đo lường:** ghi sự kiện hoàn thành và điểm rơi (drop-off point) để biết onboarding kẹt ở đâu.

## 6. Kiểm chất lượng onboarding

- **Thời gian hoàn thành:** người dùng đi hết nhanh không?
- **Mức hiểu:** xong onboarding, họ có hiểu sản phẩm không?
- **Hành động:** họ có làm bước tiếp theo mong muốn không?
- **Tỉ lệ bỏ qua:** quá nhiều người bỏ qua nghĩa là onboarding có thể quá dài hoặc không đáng giá.
- **Tỉ lệ hoàn thành:** thấp thì đơn giản hoá.
- **Thời gian tới giá trị:** bao lâu tới khoảnh khắc aha đầu tiên?

## Những lỗi hay gặp (tránh)

- Ép người dùng đi hết onboarding dài mới cho dùng sản phẩm; giải thích lên giọng dạy đời những điều hiển nhiên.
- Hiện cùng một tooltip lặp lại (không tôn trọng lần đóng); chặn toàn bộ giao diện trong tour, không cho tự khám phá.
- Dựng chế độ hướng dẫn tách rời khỏi sản phẩm thật; dồn thông tin lên đầu thay vì tiết lộ dần (progressive disclosure — chỉ hiện thông tin khi cần tới).
- Giấu nút "Bỏ qua" hoặc làm nó khó tìm; quên người dùng quay lại và hiện lại onboarding ban đầu cho họ.
