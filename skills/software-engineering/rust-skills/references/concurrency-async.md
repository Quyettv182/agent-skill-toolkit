# Concurrency & async — I/O hay CPU, chia sẻ qua kênh nào

Chắt lọc từ m07-concurrency của upstream, viết lại bằng lời nhà.

## Câu hỏi gốc

Việc này chờ I/O hay đốt CPU? Async là cho I/O đồng thời; CPU-bound chạy trong async runtime sẽ chặn executor — đưa sang thread riêng, `spawn_blocking`, hoặc pool tính toán (`rayon`) và trả kết quả qua kênh/await.

## Send / Sync

- `Send`: giá trị chuyển được sang thread khác. `Sync`: reference dùng chung được giữa các thread (`&T` là `Send`).
- Lỗi `Rc`/`RefCell` không `Send` trong handler/task đa thread không sửa bằng cách ép kiểu: state chia sẻ giữa thread dùng `Arc`, sửa đổi dùng `Mutex`/`RwLock`/atomics, hoặc giữ dữ liệu trong một task sở hữu duy nhất và giao tiếp bằng message.
- Future của `tokio::spawn` phải `Send` (runtime đa thread): kiểu không-Send giữ qua `.await` là nguyên nhân lỗi thường gặp nhất — thu hẹp phạm vi biến không-Send để nó chết trước điểm await, hoặc dùng `LocalSet` có chủ đích cho việc 1 thread.

## Lock

- **Không giữ lock qua `.await`:** guard của `std::sync::Mutex` giữ qua await vừa có thể không-Send vừa giữ lock suốt thời gian chờ. Thu hẹp: lấy dữ liệu cần thiết, thả guard, rồi mới await. Lock async (`tokio::sync::Mutex`) chỉ khi thật sự cần giữ qua await và hiểu chi phí.
- Nhiều lock: định thứ tự khoá toàn cục và tuân thủ mọi nơi, ghi thứ tự đó ở nơi khai báo state. Deadlock thường là hai đường code khoá ngược thứ tự.
- Kiểu nguyên thuỷ (bool, bộ đếm, cờ) dùng atomics thay Mutex; chọn memory ordering có ý thức: `Relaxed` cho bộ đếm thuần, `Acquire`/`Release` cho cờ báo dữ liệu sẵn sàng, `SeqCst` khi không chắc và chi phí chấp nhận được — ghi lý do cạnh chỗ dùng ordering yếu.
- Tranh chấp lock là tín hiệu thiết kế: state bị khoá quá to hoặc giữ quá lâu; tách state, dùng message passing, hoặc sharding trước khi đổi loại lock.

## Task và kênh

- Mỗi task spawn ra phải có đường kết thúc/huỷ rõ ràng: `JoinHandle` được giữ, `CancellationToken`/kênh đóng, hoặc `select!` với tín hiệu dừng. Task "bắn rồi quên" rò rỉ và nuốt lỗi.
- Kênh có giới hạn (bounded) để có backpressure; kênh không giới hạn chỉ khi tốc độ sản xuất đã bị chặn ở nơi khác và nói rõ.
- Lỗi trong task phải nổi lên nơi giám sát được, không biến mất trong `JoinHandle` bị bỏ.
- Timeout cho mọi chờ đợi bên ngoài (mạng, kênh, lock tranh chấp) ở tầng biên; chờ vô hạn là treo có lịch hẹn.

## Mẫu hay gặp

- Worker pool: kênh bounded + N worker nhận việc, kết quả trả qua oneshot; dừng bằng cách đóng kênh gửi và chờ worker thoát.
- State chia sẻ đọc nhiều ghi ít: `Arc<RwLock<T>>` hoặc snapshot bất biến `Arc<T>` thay nguyên khối khi cập nhật.
- Cache dùng chung: kiểm tra tính đúng đắn của việc hết hạn/huỷ bỏ trước khi tối ưu hit rate.
