# CHECKLIST GỠ NỢ AI — quét theo thứ tự, đánh dấu [x] kèm vị trí file:dòng

## Lớp 1 — Bảo mật
- [ ] Liệt kê mọi endpoint/method; method phá huỷ dữ liệu, đổi cấu hình, kết nối ra ngoài, hoặc phát nội dung tuỳ ý đã nằm trong nhóm CONTROL và bắt buộc token chưa?
- [ ] Token so bằng hàm chống timing attack, đặt qua env, không có token mặc định in trong code/tài liệu?
- [ ] CORS là allowlist theo env, không phải `*`?
- [ ] Mọi URL do người dùng cung cấp mà server sẽ fetch đều bị chặn theo allowlist host (SSRF)?
- [ ] Mọi thao tác tiêu tài nguyên trả phí (transform ảnh, gọi API theo request, gửi mail/SMS, chạy model) đều yêu cầu quyền — người lạ không tạo được tài nguyên mới chỉ bằng một URL công khai (Denial-of-Wallet)?
- [ ] Dịch vụ bên thứ ba (Cloudinary fetch, upload preset unsigned, bucket storage, proxy AI) đã khóa theo allowlist nguồn + signed URL / strict transformations, không để chế độ demo mở?
- [ ] Mỗi dịch vụ trả phí có trần quota và cảnh báo billing 50–70–90%, theo dõi đột biến theo source domain/referrer — và cảnh báo được hiểu là lớp phát hiện, không thay allowlist/signed URL?
- [ ] Trước khi public, đã thử gọi thẳng dịch vụ bên thứ ba mà không qua app (đóng vai người lạ) để xác nhận bị từ chối?
- [ ] Dữ liệu người dùng nhập (tên, nội dung, URL avatar) được kiểm tra scheme và escape khi hiển thị ở mọi điểm innerHTML?
- [ ] Không có secret, đường dẫn máy cá nhân, tài khoản riêng của tác giả trong code và trong lịch sử file đã lưu?

## Lớp 2 — Dữ liệu bền
- [ ] Ghi file/DB có nguyên tử (tmp + rename hoặc transaction) và có bản sao lưu gần nhất để khôi phục?
- [ ] Nạp dữ liệu hỏng có đường rơi về bản sao lưu trước khi rơi về mặc định?
- [ ] Mọi bộ sưu tập tăng theo người dùng (users, events, cache) đều có trần và chính sách cắt tỉa/hết hạn?
- [ ] Cache trên đĩa có giới hạn dung lượng và chính sách dọn?

## Lớp 3 — Cấu hình & hardcode
- [ ] Mọi giá trị riêng của một bản cài đặt (kênh, tên, endpoint, giọng, ngưỡng) nằm trong env/file cấu hình, có `.env.example`?
- [ ] Khởi động không tự kết nối/tự chạy tới tài nguyên của tác giả gốc khi chưa cấu hình tường minh?
- [ ] File mà code tham chiếu (nhạc, model, dữ liệu mẫu) có thật trong repo, hoặc tài liệu nói rõ cách bổ sung và hành vi khi thiếu?

## Lớp 4 — Đúng đắn logic
- [ ] Khớp từ khoá/ý định theo từ trọn vẹn hoặc regex có biên, đã test các từ gần giống (âm đầu giống, chứa chuỗi con)?
- [ ] Mọi số nhập từ ngoài đều bị kẹp khoảng ở server, không tin client?
- [ ] Thứ tự ưu tiên khi 1 đầu vào khớp nhiều quy tắc là có chủ đích và có test?
- [ ] Hằng số đếm được trong tài liệu (số quẻ, số module, số method) bằng đúng số trong code?

## Lớp 5 — Phục hồi lỗi
- [ ] Tiến trình con chết sẽ tự khởi động lại với backoff và có trạng thái báo ra ngoài?
- [ ] Ghi vào stdin/pipe của tiến trình đã chết được bọc lỗi, không làm sập tiến trình chính?
- [ ] Mất kết nối realtime có reconnect với backoff luỹ tiến và đồng bộ lại trạng thái?
- [ ] Hàng đợi có trần; khi đầy, chính sách rớt không phá vỡ đồng bộ giữa các kênh (hình/tiếng/trạng thái)?

## Lớp 6 — Hiệu năng
- [ ] Sự kiện tần suất cao (like, view, ping) được gộp theo cửa sổ thời gian trước khi tính toán/ghi?
- [ ] Không tính lại toàn bộ bảng xếp hạng và không broadcast toàn bộ state sau từng sự kiện nhỏ (có delta hoặc coalesce)?
- [ ] Render danh sách lớn có memo theo chữ ký dữ liệu; số phần tử DOM và hạt hiệu ứng có trần cứng?
- [ ] Vòng lặp vẽ không cấp phát nặng (gradient, shadow, layout) mỗi frame?

## Lớp 7 — Nhất quán tài liệu
- [ ] README, spec và code khớp nhau về: cách cài đặt, cổng/endpoint, ngưỡng và công thức, số lượng thành phần, tên file?
- [ ] Tính năng ghi trong spec mà code chưa có đã bị xoá khỏi tài liệu hoặc đánh dấu chưa triển khai?
- [ ] Có tài liệu gỡ nợ đi kèm: mapping nợ → sửa → kiểm chứng, và danh sách nợ còn chấp nhận?

## Lớp 8 — Kiểm thử được
- [ ] Module import được mà không tự khởi động server/kết nối ngoài (điểm khởi động tách riêng)?
- [ ] Có cờ env để tắt tích hợp nặng khi test?
- [ ] Mỗi lỗi đã sửa có ít nhất 1 test bắt đúng lỗi đó, và test đã được chạy đỏ trên bản gốc, xanh trên bản sửa?
- [ ] Có test khói: boot + gọi luồng chính + gọi method CONTROL khi thiếu token (phải bị từ chối)?

## Lớp 9 — Vệ sinh
- [ ] Assets không trùng lặp định dạng/kích thước vô ích; tổng dung lượng đóng gói được ghi rõ?
- [ ] Không còn biến/hàm/file chết, tên mẫu và dữ liệu mẫu của tác giả trong form mặc định?
- [ ] Seed dữ liệu "làm đẹp" (số liệu khởi tạo, người dùng giả lập) nếu có thì hiển thị minh bạch cho người vận hành/người xem?

## Lớp 10 — Giấy phép & nguồn gốc
- [ ] Giấy phép của repo gốc và của từng dependency chính đã được ghi lại; thiếu LICENSE được nêu rõ là rủi ro khi dùng thương mại?
- [ ] Nội dung bên thứ ba (nhạc, ảnh, văn bản) có nguồn và điều kiện dùng rõ ràng, file bị loại khỏi repo vì bản quyền được ghi chú?
