# Bảng thứ tự dùng model miễn phí (template trống)

Nguồn sự thật duy nhất về việc tuyến model miễn phí nào phục vụ việc nào. Ghim mọi tuyến tường minh — không bao giờ dùng chế độ "auto" của gateway cho việc thật. Mọi thay đổi thứ tự đều ghi vào swap log ở cuối văn bản này, kèm ngày và lý do.

## Bảng thứ tự chính

| Vai trò / loại việc | Lựa chọn 1 | Lựa chọn 2 | Lựa chọn 3 | Trần ngân sách | Làm được / Không làm được hoặc chưa kiểm chứng | Ghi chú |
|---|---|---|---|---|---|---|
| <nghiên cứu> | <nhà cung cấp/model> | | | <quota/ngày, points, hạn dùng> | <làm được: … · không: …> | |
| <viết / lập kế hoạch> | | | | | | |
| <kiểm chứng> | | | | | | |
| <vận hành / cron> | | | | | | |
| <trợ lý coding> | | | | | | |

## Pool ứng viên (đang bench, chưa thăng hạng)

| Model | Tuyến / nhà cung cấp | Tìm thấy qua | Bench từ | Trạng thái |
|---|---|---|---|---|
| | | | | |

## Bench vi mô hằng tuần

- 3 task cố định, chấm khách quan, mỗi task tối đa 512 token đầu ra:
  1. Trích xuất số từ một câu mẫu.
  2. Bài toán số học dạng lời.
  3. Tóm tắt chỉ-JSON theo schema cố định.
- Nhịp: 1 lần/tuần, mọi tuyến trong bảng chính và pool ứng viên. Ghi vào file lịch sử bench: số task đạt, độ trễ trung vị, số lỗi theo từng tuyến.

## Luật thay đổi (tóm tắt)

1. Hỏng toàn bộ task bench 2 tuần liên tiếp, hoặc tỉ lệ đạt tụt rõ → giáng hạng.
2. Bị khai tử (404 / biến mất / nhà cung cấp thông báo ngừng) → loại ngay.
3. Log production cho thấy một tuyến chiếm đa số lỗi → giáng tạm thời ngay, và báo.
4. Model mới: kiểm catalog → 1 lượt smoke → bench 2 tuần → mới thăng. Không bao giờ vào thẳng lựa chọn 1.

## Swap log

| Ngày | Thay đổi | Lý do (bằng chứng bench / log) |
|---|---|---|
| | | |

## Survey log

| Ngày | Mới / thay đổi / khai tử | Nguồn chính thống | Hành động |
|---|---|---|---|
| | | | |
