# Unsafe & FFI — chuyển nghĩa vụ chứng minh sang người viết

Chắt lọc từ unsafe-checker (checklist + 18 rule FFI + rule chung) của upstream, viết lại bằng lời nhà.

## Khi nào unsafe là hợp lệ

Chỉ khi compiler không thể kiểm chứng một invariant thật: FFI tới C, cấu trúc dữ liệu tự quản bộ nhớ, tối ưu đã đo và chứng minh được điểm nóng. Unsafe để né borrow checker hoặc "cho nhanh" khi chưa đo là không hợp lệ. Phạm vi unsafe càng nhỏ càng tốt: bọc trong một abstraction an toàn, bề mặt công khai là API an toàn, invariant được bảo đảm bên trong.

## Kỷ luật bắt buộc

- Mọi khối `unsafe` có comment `// SAFETY:` ngay phía trên nêu invariant và vì sao nó đúng tại điểm này. Thiếu comment = chưa xong, rà soát phải bắt.
- Hàm `unsafe fn` ghi điều kiện tiên quyết trong doc comment (`# Safety`); người gọi chịu trách nhiệm đáp ứng, hàm không tự kiểm tra lại điều đã giao kèo.
- Bật lint `unsafe_op_in_unsafe_fn` để mỗi thao tác unsafe trong hàm unsafe vẫn phải nằm trong khối riêng có SAFETY comment.
- Ưu tiên abstraction có sẵn đã được kiểm chứng (crate FFI binding, `bytemuck`, `zerocopy`…) hơn tự viết con trỏ thô.

## FFI — các điểm chết người thường gặp

- **Chuỗi:** không truyền `String`/`&str` trực tiếp qua ABI; dùng `CString`/`CStr`, tôn trọng NUL kết thúc và quyền sở hữu bộ nhớ phía nào giải phóng.
- **Panic qua biên FFI là UB:** bắt panic bằng `catch_unwind` ở biên `extern "C"`, chuyển thành mã lỗi.
- **Layout:** kiểu qua biên phải `#[repr(C)]` (hoặc opaque pointer); `repr(packed)` dễ gây UB khi lấy reference tới field lệch — copy ra trước khi dùng. Không giả định layout của kiểu Rust thường là ổn định.
- **Con trỏ và vòng đời:** con trỏ C không tự có lifetime; tài liệu hoá ai sở hữu, khi nào giải phóng, có được null không, và kiểm tra null/lỗi từ phía C trước khi deref — dữ liệu từ bên ngoài luôn phải validate.
- **Drop:** tài nguyên C bọc trong struct Rust có `Drop` gọi hàm giải phóng tương ứng đúng một lần; tránh double-free khi chuyển giao quyền sở hữu qua biên.
- **Thread:** không giả định thư viện C thread-safe; ghi rõ và bọc đồng bộ nếu cần. Closure truyền qua C dùng trampoline + con trỏ context, không truyền trait object qua ABI.
- **Kiểu di động:** dùng kiểu có kích thước cố định (`u32`, `i64`, `c_int` từ `std::ffi`) thay vì giả định `usize`/enum khớp phía C.

## Rà soát unsafe có sẵn

Đếm khối unsafe, kiểm tra từng khối có SAFETY comment không, invariant có còn đúng sau các lần sửa xung quanh không, và có đường thay bằng API an toàn không. Ưu tiên sửa: unsafe không comment, deref con trỏ từ dữ liệu ngoài chưa validate, panic có thể xuyên biên FFI.
