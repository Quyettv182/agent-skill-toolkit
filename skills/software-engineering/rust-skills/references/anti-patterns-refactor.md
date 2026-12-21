# Anti-pattern & refactor an toàn

Chắt lọc từ m15-anti-pattern và rust-refactor-helper của upstream, viết lại bằng lời nhà.

## Anti-pattern hay gặp và cách thay

| Anti-pattern | Vì sao xấu | Thay bằng |
|---|---|---|
| `.clone()` để hết lỗi compiler | Che giấu sở hữu chưa rõ, tốn alloc | Thiết kế lại sở hữu (xem ownership-lifetime) |
| `unwrap()` trong code sản phẩm | Sập chương trình ở dữ liệu bất ngờ | `?`, `ok_or`, xử lý tường minh; `expect` kèm lý do invariant |
| `Rc<RefCell<T>>` khắp nơi | Kiểm tra borrow lúc chạy, panic tiềm ẩn | Một chủ sở hữu rõ ràng + message/borrow ngắn |
| God struct / module ôm mọi thứ | Mọi thay đổi chạm một chỗ, test khó | Tách theo trách nhiệm, ranh giới crate/module rõ |
| Stringly-typed (chuỗi cho mọi khái niệm) | Lỗi chính tả thành lỗi lúc chạy | Newtype, enum cho tập giá trị đóng |
| `Box<dyn Error>` trong API thư viện | Người dùng không phân biệt được lỗi | thiserror với variant có nghĩa |
| Async hoá mọi thứ | Phức tạp hoá code CPU-bound | Sync cho CPU, async cho I/O đồng thời |
| Macro khi hàm/generic đủ | Khó đọc, khó debug, lỗi khó hiểu | Hàm/generic trước, macro khi thật cần cú pháp riêng |
| Dependency cho việc std làm được | Chuỗi cung ứng phình, rủi ro bỏ rơi | std trước (`OnceLock`/`LazyLock` thay lazy_static/once_cell) |
| Pattern lỗi thời: `try!`, `failure`/`error-chain`, `lazy_static!` | Không còn được duy trì, idiom cũ | `?`, thiserror/anyhow, `std::sync::OnceLock`/`LazyLock` |

## Refactor an toàn

1. **Phân tích trước:** tìm mọi reference của symbol, cây gọi (call hierarchy), test hiện có phủ hành vi sắp đổi. Không có test phủ thì viết test ghim hành vi hiện tại trước.
2. **Từng bước nhỏ, biên dịch được sau mỗi bước:** đổi tên → trích hàm → di chuyển module, mỗi bước chạy `cargo check` + test liên quan. Không trộn refactor cấu trúc với đổi hành vi trong cùng một lượt.
3. **Di chuyển symbol:** kiểm tra phụ thuộc vòng giữa module/crate đích và nguồn trước khi chuyển; cập nhật import ở mọi nơi dùng; giữ re-export tạm thời nếu API công khai đang có người dùng.
4. **Trích hàm:** đoạn trích phải có đầu vào/đầu ra rõ, không mượn chồng chéo khó hiểu; đặt tên theo ý định nghiệp vụ, không theo cơ chế.
5. **Sau refactor:** `cargo fmt`, `cargo clippy`, toàn bộ test liên quan xanh; diff chỉ chứa thay đổi cấu trúc đã tuyên bố, hành vi giữ nguyên được chứng minh bằng test ghim ở bước 1.
