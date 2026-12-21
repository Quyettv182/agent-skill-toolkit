# Hiệu năng — đo trước, tối ưu điểm nóng, đo lại

Chắt lọc từ m10-performance và m04-zero-cost của upstream, viết lại bằng lời nhà.

## Thứ tự bắt buộc

1. **Đo:** benchmark (`criterion`) cho hàm nóng, profile (`perf`, `cargo flamegraph`, Instruments) cho chương trình, đo kích thước binary/thời gian khởi động nếu đó là vấn đề. Không có số đo thì không tối ưu.
2. **Thuật toán và cấu trúc dữ liệu trước:** độ phức tạp, tránh cấp phát trong vòng lặp, `Vec::with_capacity`/`String::with_capacity` khi biết trước kích thước, mượn thay vì clone, iterator lười thay vì thu thập trung gian.
3. **Cấp phát và copy:** đếm clone/alloc trên đường nóng; `Cow` khi thường mượn; truyền `&str`/`&[T]` thay `String`/`Vec` khi chỉ đọc.
4. **Đồng thời:** song song hoá chỉ khi việc đủ lớn để thắng chi phí điều phối; đo số thread tối ưu thay vì mặc định bằng số core.
5. **Cấu hình build:** `opt-level`, `lto` (thin/full), `codegen-units`, `panic = "abort"` (cân nhắc hệ quả), target-cpu khi đóng gói cho máy đích biết trước. Mỗi lựa chọn ghi lại đánh đổi thời gian build/kích thước.

## Zero-cost abstraction — hiểu đúng

Iterator, generic, trait tĩnh (monomorphization) thường không tốn chi phí lúc chạy so với viết tay, nhưng generic phình code (code bloat) và trait object (`dyn`) có chi phí gọi gián tiếp. Chọn `dyn` khi cần đa hình lúc chạy hoặc giảm kích thước binary/thời gian biên dịch; chọn generic khi cần inline và hiệu năng tối đa. Đây là đánh đổi đo được, không phải giáo điều.

## Sai lầm thường gặp

- Tối ưu vi mô (inline tay, unsafe) trong khi nút thắt là I/O hoặc thuật toán O(n²).
- Clone dữ liệu lớn trong vòng lặp/handler rồi mới hỏi vì sao chậm.
- `collect()` trung gian nhiều lần trên chuỗi iterator dài.
- Khóa lock quanh toàn bộ thao tác thay vì đoạn tới hạn tối thiểu.
- Đo bản debug rồi kết luận về hiệu năng bản release.
- Tối ưu xong không đo lại, hoặc đo trên dữ liệu không giống dữ liệu thật.
