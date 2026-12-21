# Error handling — kỳ vọng, vắng mặt, hay bug

Chắt lọc từ m06-error-handling và m13-domain-error của upstream, viết lại bằng lời nhà.

## Câu hỏi gốc

Thất bại này có phải chuyện bình thường trong vận hành không, và ai là người xử lý nó?

| Loại thất bại | Kiểu đúng | Ví dụ |
|---|---|---|
| Lỗi kỳ vọng được, người gọi xử lý | `Result<T, E>` + `?` | Đọc file, gọi mạng, parse đầu vào |
| Vắng mặt là bình thường | `Option<T>` | Tìm kiếm, tra cứu, `get` |
| Bug / invariant bị phá | `panic!`, `assert!`, `unreachable!` kèm thông điệp | Trạng thái không thể xảy ra nếu code đúng |
| Không thể phục hồi | `panic!` có chủ đích, hoặc dừng tiến trình ở tầng biên | Cấu hình bắt buộc thiếu lúc khởi động |

## Thư viện vs ứng dụng

- **Crate thư viện:** lỗi có kiểu bằng `thiserror`, mỗi variant là một tình huống người dùng crate cần phân biệt để xử lý khác nhau. Không để `anyhow::Error`/`Box<dyn Error>` làm kiểu lỗi công khai — người dùng không match được.
- **Ứng dụng:** `anyhow` + `.context("đang làm gì")` ở mỗi tầng biên để chuỗi lỗi đọc được từ nguyên nhân gốc tới thao tác người dùng thấy.
- **Hỗn hợp (workspace nhiều crate):** thiserror ở ranh giới crate lõi, anyhow ở crate vỏ (CLI/UI/server) nơi lỗi cuối cùng thành thông điệp/log.
- Variant lỗi quá nhiều và không ai phân biệt: gộp lại. Variant quá ít khiến người gọi phải parse chuỗi thông điệp: tách ra.

## unwrap / expect / panic

- `unwrap()` trong code sản phẩm là một quyết định: "None/Err ở đây là bug". Nếu không chứng minh được điều đó ngay tại chỗ, đổi thành `?`, `ok_or`, hoặc xử lý tường minh.
- `expect("lý do invariant đúng")` tốt hơn `unwrap()` trần khi invariant thật sự giữ — thông điệp phải nói vì sao không thể sai, không phải nhắc lại việc đang làm.
- Trong test, `unwrap`/`expect` là bình thường và nên dùng để test đỏ rõ ràng.
- Đếm mật độ unwrap ngoài test khi rà soát; mỗi cụm unwrap quanh một nguồn dữ liệu (parse, IO, FFI) là một điểm sập tiềm ẩn.

## Ngữ cảnh lỗi

- Lỗi mất ngữ cảnh khi qua nhiều tầng `?` trần: thêm context tại tầng biết thao tác ("đọc cấu hình X", "gửi yêu cầu tới Y"), giữ nguyên nhân gốc trong chuỗi `source()`.
- Không nuốt lỗi bằng `let _ =`/`ok()` khi thất bại có hậu quả; nếu cố ý bỏ qua, ghi comment vì sao an toàn.
- Lỗi cho người dùng cuối và lỗi cho log là hai bề mặt khác nhau: thông điệp người dùng không chứa đường dẫn nội bộ/chi tiết triển khai, log giữ đủ chuỗi nguyên nhân.
