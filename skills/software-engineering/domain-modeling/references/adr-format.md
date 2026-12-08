# Format ADR (bản ghi quyết định kiến trúc)

ADR là bản ghi ngắn cho một quyết định kiến trúc của dự án: ghi lại *rằng* quyết định đã được chốt và *vì sao*, để người đọc tương lai (kể cả chính agent ở phiên sau) không phải đoán và không "sửa" nhầm một lựa chọn có chủ đích.

ADR đặt trong thư mục tài liệu của goal/dự án theo quy ước nhà, dưới thư mục con `adr/`, đánh số tăng dần: `0001-<slug>.md`, `0002-<slug>.md`, … Chỉ tạo thư mục khi ADR đầu tiên xuất hiện.

## Mẫu

```md
# {Tiêu đề ngắn của quyết định}

{1–3 câu: bối cảnh là gì, đã quyết định gì, và vì sao.}
```

Chỉ vậy thôi. Một ADR có thể chỉ là một đoạn văn. Giá trị nằm ở việc ghi lại quyết định và lý do, không nằm ở việc điền đủ các mục.

## Các mục tuỳ chọn

Chỉ thêm khi chúng thật sự có giá trị; phần lớn ADR không cần:

- **Trạng thái** ở đầu file (`đề xuất | đã chấp nhận | đã lỗi thời | bị thay thế bởi ADR-NNNN`): hữu ích khi quyết định được xem lại sau này.
- **Các phương án đã cân nhắc**: chỉ khi các phương án bị loại đáng được nhớ tới.
- **Hệ quả**: chỉ khi có hệ quả xuôi dòng không hiển nhiên cần gọi tên.

## Đánh số

Quét thư mục `adr/` lấy số lớn nhất hiện có, cộng một.

## Khi nào mở ADR — ba tiêu chí phải đủ cả ba

1. **Khó đảo ngược**: chi phí đổi ý sau này là đáng kể.
2. **Gây ngạc nhiên nếu thiếu ngữ cảnh**: người đọc tương lai sẽ tự hỏi "sao lại làm thế này?".
3. **Là kết quả của một đánh đổi thật**: từng có các phương án thật khác nhau và đã chọn một phương án vì lý do cụ thể.

Thiếu một trong ba thì bỏ qua ADR: quyết định dễ đảo ngược thì cứ đảo khi cần; quyết định không gây ngạc nhiên thì không ai thắc mắc; không có phương án thay thế thật thì chẳng có gì để ghi ngoài "đã làm điều hiển nhiên".

## Những gì thường đạt chuẩn ADR

- **Hình dạng kiến trúc.** "Hub là các generator độc lập dùng chung một hợp đồng seam." "Phần mô phỏng nhiệt chạy ở cloud, phần kiểm tra nhanh chạy tại trình duyệt."
- **Mẫu tích hợp giữa các phần.** "Generator gọi lõi nhiệt qua API bất đồng bộ, không gọi trực tiếp đồng bộ."
- **Lựa chọn công nghệ có khoá chặt (lock-in).** Cơ sở dữ liệu, hàng đợi tin nhắn, nhà cung cấp xác thực, đích triển khai. Không phải mọi thư viện — chỉ những thứ thay ra phải mất hàng tuần trở lên.
- **Quyết định biên và phạm vi.** "Dữ liệu hiệu chuẩn thuộc về lõi nhiệt; hub chỉ tham chiếu theo ID." Những cái "không" tường minh có giá trị ngang những cái "có".
- **Lệch khỏi đường hiển nhiên một cách có chủ đích.** "Dùng kiểm tra L1 tại client dù lộ thuật toán, vì trải nghiệm tức thì quan trọng hơn." Bất cứ thứ gì người đọc hợp lý sẽ giả định ngược lại — ghi lại để phiên sau không "sửa" nhầm.
- **Ràng buộc không nhìn thấy trong code.** "Không dùng nhà cung cấp X vì lý do pháp lý/giấy phép." "Phải đáp ứng thời gian phản hồi theo hợp đồng đối tác."
- **Phương án bị loại mà lý do loại không hiển nhiên.** Đã cân nhắc phương án B và chọn A vì lý do tinh tế — ghi lại, kẻo sáu tháng sau có người đề xuất lại B từ đầu.
