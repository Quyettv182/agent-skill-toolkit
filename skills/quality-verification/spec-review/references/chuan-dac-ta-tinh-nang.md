# Chuẩn đặc tả tính năng (feature-spec)

> Thích nghi từ `resources/document_standards/feature-spec-standard.md` của google/elephant-goldfish-model (Google, Apache-2.0), viết lại bằng lời nhà · Hồ sơ: được lưu kèm trong thư viện cá nhân

Chuẩn này định thanh chất lượng cho một đặc tả tính năng ở mức cao, trước khi triển khai.

## Nguyên tắc lõi

Một đặc tả đạt chuẩn khi một kỹ sư có năng lực (hoặc một phiên agent mới) **chưa từng biết codebase** đọc vào là hiểu được: tính năng đề xuất là gì, động cơ nghiệp vụ đằng sau nó, các đánh đổi thiết kế đã cân, và xác nhận được rằng các rủi ro lớn cùng các phương án thay thế đều đã được xử lý. Đọc xong vẫn phải hỏi lại những điều trên thì chưa đạt — bất kể văn phong có mượt đến đâu.

## Luật phương án thay thế (bắt buộc)

Đặc tả phải chứa phần đánh giá các phương án thay thế. Trình **một đường duy nhất** mà không chứng minh được các thiết kế khả thi khác đã được cân nhắc và loại vì lý do cụ thể, có ghi lại (phức tạp, chi phí, hiệu năng, khả năng mở rộng…) là **không đạt chuẩn**. Lý do loại phải là đánh đổi kỹ thuật hoặc phạm vi cụ thể; không được gán việc loại cho một người duy trì/quyết định nào đó mà không trỏ tới issue, thảo luận, hay quyết định đã ghi của họ.

## Rủi ro và giới hạn phải tự khai

Đặc tả phải tự gọi tên các ràng buộc của chính nó: các dạng hỏng tiềm tàng, hệ quả bảo mật, giới hạn mở rộng, và cách giảm thiểu từng cái. Một đặc tả không có mục rủi ro không phải là đặc tả không có rủi ro — nó là đặc tả chưa rà.

## Các phần kỳ vọng (danh sách mở — áp dụng tuỳ tính chất thay đổi)

- **Bài toán:** vấn đề của người dùng/nghiệp vụ đang giải quyết.
- **Mục tiêu & không-mục-tiêu:** tính năng sẽ giao gì và dứt khoát không giao gì.
- **Kiến trúc đề xuất:** bố cục thành phần, luồng dữ liệu, điểm tích hợp với hệ sinh thái xung quanh.
- **Phương án đã xét:** các phương án bị loại và lý do loại của từng phương án.
- **Rủi ro & giảm thiểu:** rủi ro bảo mật, mở rộng, độ phức tạp đã nhận diện và biện pháp tương ứng.
