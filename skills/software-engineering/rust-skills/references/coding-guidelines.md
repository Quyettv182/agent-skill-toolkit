# Quy ước code Rust — điểm không hiển nhiên

Chắt lọc từ coding-guidelines của upstream (nguồn gốc của nó: rust-coding-guidelines-zh), viết lại bằng lời nhà. Quy ước sẵn có của repo đích luôn thắng mặc định ở đây.

## Đặt tên

- Không tiền tố `get_` cho getter đơn giản: `fn name()` thay vì `fn get_name()`.
- Iterator: `iter()` mượn đọc, `iter_mut()` mượn sửa, `into_iter()` tiêu thụ sở hữu.
- Chuyển đổi: `as_` rẻ và mượn, `to_` tốn chi phí tạo giá trị mới, `into_` tiêu thụ sở hữu.
- `snake_case` hàm/biến, `CamelCase` kiểu, `SCREAMING_CASE` hằng; lifetime có nghĩa (`'src`, `'ctx`) khi có nhiều lifetime.

## Kiểu và dữ liệu

- Newtype cho khái niệm miền (`struct Email(String)`) để compiler bắt lỗi trộn lẫn đơn vị/khái niệm.
- Enum cho tập giá trị đóng thay vì chuỗi/số ma thuật; match phải xử lý hết variant hoặc có nhánh mặc định có chủ đích.
- Mảng cho kích thước cố định, `Vec` khi động; cấp phát trước dung lượng khi biết kích thước.
- `Cow<str>` khi thường mượn nhưng thỉnh thoảng phải sửa; `format!` thay nối chuỗi bằng `+` lặp lại.

## Lint và format

- `rustfmt` là mặc định không tranh luận; cấu hình riêng của repo (rustfmt.toml) nếu có thì theo repo.
- Clippy: bật ít nhất `clippy::all` ở mức warn trong `[lints]` của workspace để mọi crate cùng chuẩn; `clippy::pedantic` chọn lọc từng lint có lý do, không bật toàn bộ rồi tắt dần vô kỷ luật. Mỗi `#[allow(clippy::...)]` kèm lý do.
- Doc comment `///` cho item công khai, `//!` cho module/crate; ví dụ trong doc phải biên dịch được (doctest) nếu là thư viện.
- Cảnh báo compiler trong bản release là nợ: mục tiêu build sạch warning trên crate của mình, dependency cảnh báo thì ghi nhận riêng.
