# Chuẩn sẵn sàng triển khai (implementation readiness)

> Thích nghi từ `resources/document_standards/implementation-readiness-standard.md` của google/elephant-goldfish-model (Google, Apache-2.0), viết lại bằng lời nhà · Hồ sơ: được lưu kèm trong thư viện cá nhân

Chuẩn này định thanh chất lượng cho một kế hoạch triển khai / danh sách việc chi tiết.

## Nguyên tắc lõi

Một kế hoạch đạt chuẩn khi một kỹ sư có năng lực (hoặc một phiên agent mới) **chưa từng biết codebase** có thể thực thi kế hoạch và cho ra đúng thay đổi ngay lần đầu — không phải đoán, không phải quay lại hỏi làm rõ, và không phải tự ra bất kỳ quyết định thiết kế nào.

## Luật zero-decision (không quyết định tồn dư)

Kế hoạch phải để lại **0 quyết định thiết kế hay kiến trúc** cho người triển khai. Người triển khai còn phải tự quyết bất cứ điều nào sau đây thì kế hoạch **chưa đạt**: chọn schema dữ liệu, thiết kế đường API, chọn thư viện/phụ thuộc, hay quyết cách xử lý một trường hợp biên mới. Mọi quyết định như vậy phải được chốt trước và ghi ngay trong kế hoạch.

## Chia pha và điểm kiểm

Kế hoạch phải chia việc thành các pha tăng dần hợp lý. Kết thúc mỗi pha, codebase phải ở trạng thái ổn định: build được, kiểm thử được. Một kế hoạch mà trạng thái giữa chừng là "vỡ nửa vời, xong pha sau mới lành" là chưa đạt.

## Các phần kỳ vọng (danh sách mở — áp dụng tuỳ tính chất thay đổi)

- **Phạm vi đích & biên file:** danh sách tường minh các đường dẫn file (tương đối theo repo) sẽ tạo / sửa / xoá — đủ chặt để làm danh sách cho phép ghi (write allowlist) cho pha triển khai, không kèm refactor lân cận tự phát hay thêm phụ thuộc cơ hội. Chỉ dùng mẫu glob cho đầu ra sinh tự động mà tên file không biết trước được.
- **Bước thực thi cụ thể:** thay đổi logic, biến đổi dữ liệu, cập nhật API chính xác cho từng file.
- **Kế hoạch kiểm thử:** các ca kiểm thử cụ thể phải viết, gồm đường vui (happy path) và các trường hợp biên.
