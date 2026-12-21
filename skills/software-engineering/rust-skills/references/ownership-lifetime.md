# Ownership & lifetime — chẩn đoán theo câu hỏi thiết kế

Chắt lọc từ m01-ownership, m02-resource, m03-mutability, m14-mental-model của upstream, viết lại bằng lời nhà.

## Câu hỏi gốc

Ai sở hữu dữ liệu này, và sở hữu trong bao lâu? Trước khi sửa bất kỳ lỗi ownership nào, phân loại dữ liệu:

- **Entity** — danh tính duy nhất (bản ghi, phiên làm việc, kết nối): một chủ sở hữu rõ ràng, chia sẻ bằng `Arc` khi thật sự nhiều chủ, không clone tuỳ tiện.
- **Value object** — thay thế được, so sánh bằng giá trị (toạ độ, tiền, cấu hình nhỏ): `Copy`/`clone` là hợp lệ và rẻ về mặt thiết kế.
- **Giá trị tạm** — kết quả tính toán trung gian: cân nhắc cấu trúc lại luồng thay vì kéo dài lifetime.

## Bảng lỗi → câu hỏi thiết kế

| Lỗi | Vá nhanh (tránh) | Hỏi thay vào đó |
|---|---|---|
| E0382 use of moved value | "clone đi" | Ai nên sở hữu dữ liệu này? Người gọi còn cần nó sau lời gọi không? |
| E0597 borrowed value does not live long enough | "kéo dài lifetime" | Ranh giới scope có đúng chỗ không, hay chủ sở hữu chết sớm vì cấu trúc luồng sai? |
| E0506 cannot assign while borrowed | "kết thúc borrow trước" | Việc sửa đổi có nên xảy ra ở nơi khác/chủ khác không? |
| E0507 cannot move out of borrowed content | "clone trước khi move" | Vì sao đang move ra khỏi một reference — API có nên nhận owned ngay từ đầu? |
| E0515 cannot return reference to local | "trả owned" | Người gọi có nên sở hữu kết quả không, hay dữ liệu nên sống ở cấu trúc cha? |
| E0716 temporary value dropped | "gán vào biến" | Vì sao giá trị này là tạm — biểu thức có đang tạo dữ liệu không ai sở hữu? |
| E0106 missing lifetime specifier | "thêm `'a`" | Quan hệ lifetime thật giữa các tham chiếu là gì, đặt tên có nghĩa (`'src`, `'ctx`) thay vì `'a` trần |

## Chọn pattern sở hữu

| Pattern | Sở hữu | Chi phí | Dùng khi |
|---|---|---|---|
| Move | Chuyển giao | 0 | Người gọi không cần dữ liệu nữa |
| `&T` | Mượn đọc | 0 | Chỉ đọc |
| `&mut T` | Mượn độc quyền | 0 | Cần sửa, một người sửa tại một thời điểm |
| `clone()` | Nhân bản | Cấp phát + copy | Thật sự cần bản sao độc lập (value object) |
| `Rc<T>` / `RefCell<T>` | Chia sẻ 1 thread | Đếm tham chiếu / kiểm tra lúc chạy | Đồ thị dữ liệu 1 thread, borrow kiểm tra lúc chạy chấp nhận được |
| `Arc<T>` | Chia sẻ nhiều thread | Đếm nguyên tử | Nhiều chủ thật sự, dữ liệu bất biến hoặc bọc lock |
| `Cow<'_, T>` | Clone-khi-sửa | Cấp phát khi sửa | Thường mượn, thỉnh thoảng phải sửa |
| `Box<T>` | Sở hữu trên heap | Cấp phát | Kiểu đệ quy, trait object, dữ liệu lớn cần địa chỉ ổn định |

## Interior mutability — dùng có ý thức

`Cell`/`RefCell`/`Mutex`/`RwLock`/atomics cho phép sửa qua reference dùng chung, đổi kiểm tra lúc biên dịch lấy kiểm tra lúc chạy (RefCell panic khi mượn chồng) hoặc đồng bộ hoá (lock). Dấu hiệu lạm dụng: `RefCell` xuất hiện chỉ để né việc thiết kế lại quyền sở hữu; `Rc<RefCell<T>>` lan khắp codebase thay cho một chủ sở hữu rõ ràng. Ưu tiên `try_borrow()` khi panic không chấp nhận được.

## Anti-pattern

- `.clone()` khắp nơi che giấu thiết kế sở hữu chưa rõ — mỗi clone trong code nóng phải trả lời được "vì sao cần bản sao".
- Đánh nhau với borrow checker bằng cách thêm tầng gián tiếp vô hạn; compiler thường đúng về mô hình dữ liệu.
- `'static` cho mọi thứ: ràng buộc vĩnh viễn làm API mất linh hoạt, thường là dấu hiệu dữ liệu nên owned.
- `Box::leak` để lấy `'static`: rò rỉ bộ nhớ có chủ đích, chỉ chấp nhận được cho dữ liệu sống suốt chương trình và phải ghi rõ.
- Lifetime annotation lan vào API công khai khi trả owned/`Arc` sẽ đơn giản hơn cho người dùng crate.
