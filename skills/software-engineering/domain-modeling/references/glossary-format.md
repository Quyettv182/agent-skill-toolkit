# Format GLOSSARY (sổ thuật ngữ của dự án)

GLOSSARY là sổ thuật ngữ riêng của một dự án: nơi ghi ngôn ngữ chung mà mọi phiên làm việc về dự án đó phải dùng thống nhất. Mỗi dự án một sổ riêng, đặt trong thư mục tài liệu của goal/dự án (ví dụ `được lưu kèm trong thư viện cá nhân<slug>/files/GLOSSARY.md` hoặc thư mục tài liệu của dự án). Không gộp nhiều dự án vào một sổ.

## Cấu trúc

```md
# {Tên dự án / ngữ cảnh}

{1–2 câu: ngữ cảnh này là gì, vì sao tồn tại.}

## Thuật ngữ

**Generator**:
Một công cụ sinh mô hình nhỏ chạy trên trình duyệt, người dùng nhập thông số và nhận file in 3D.
_Tránh_: tool, tiện ích, app con

**Seam**:
Điểm nối đã chốt trong thiết kế, nơi hành vi có thể được thay thế hoặc kiểm thử mà không sửa phần còn lại.
_Tránh_: điểm cắt, chỗ nối (khi nói về seam kiểm thử)

**TQI**:
Chỉ số chất lượng nhiệt do hệ thống tính cho một mô hình trước khi in.
_Tránh_: điểm in, điểm nhiệt
```

## Luật viết

- **Có quan điểm.** Khi nhiều từ cùng chỉ một khái niệm, chọn một từ chuẩn và liệt kê các từ còn lại vào dòng `_Tránh_:` của mục đó. Sổ mà ghi cả ba từ như nhau thì không phải sổ thuật ngữ, đó là danh sách từ đồng nghĩa.
- **Định nghĩa chặt, 1–2 câu.** Định nghĩa thuật ngữ *là gì*, không phải nó *làm gì* hay được cài đặt ra sao.
- **Chỉ ghi thuật ngữ riêng của dự án này.** Khái niệm lập trình phổ thông (timeout, hàng đợi, cache…) không vào sổ dù dự án dùng nhiều đến đâu. Trước khi thêm một mục, tự hỏi: khái niệm này là riêng của ngữ cảnh dự án, hay là kiến thức chung? Chỉ loại đầu mới thuộc về sổ.
- **Không chi tiết cài đặt.** GLOSSARY không phải đặc tả, không phải giấy nháp, không chứa quyết định triển khai. Nó là sổ thuật ngữ và chỉ là sổ thuật ngữ. Quyết định thuộc về ADR; yêu cầu thuộc về spec/PRD.
- **Nhóm theo cụm khi tự nhiên.** Khi các thuật ngữ bắt đầu tụ thành cụm rõ ràng (ví dụ cụm sinh mô hình, cụm kiểm tra nhiệt), tách tiểu mục. Một danh sách phẳng cũng ổn nếu toàn bộ thuật ngữ thuộc một mảng liền.

## Nhiều ngữ cảnh trong một dự án lớn

Phần lớn dự án chỉ có một ngữ cảnh: một file GLOSSARY duy nhất. Khi một dự án lớn tách thành nhiều ngữ cảnh con thật sự khác nhau (ví dụ mảng công cụ hướng người dùng và mảng lõi xử lý của cùng một sản phẩm, nếu ngôn ngữ hai bên bắt đầu tách hẳn), mới lập một file bản đồ `GLOSSARY-MAP.md` ở thư mục tài liệu của dự án, liệt kê các ngữ cảnh, vị trí sổ của từng ngữ cảnh, và quan hệ giữa chúng:

```md
# Bản đồ sổ thuật ngữ

## Các ngữ cảnh

- [Hub generator](./GLOSSARY-hub.md): các công cụ sinh mô hình trên trình duyệt
- [Lõi nhiệt](./GLOSSARY-nhiet.md): mô phỏng nhiệt, TQI và dữ liệu hiệu chuẩn

## Quan hệ

- **Hub → Lõi nhiệt**: Hub gửi mô hình + thông số vật liệu; Lõi nhiệt trả TQI và cảnh báo.
```

Cách nhận biết cấu trúc đang áp dụng: có file bản đồ thì theo bản đồ; chỉ có một GLOSSARY thì là đơn ngữ cảnh; chưa có gì thì tạo GLOSSARY lười biếng — chỉ khi thuật ngữ đầu tiên được chốt. Khi có nhiều ngữ cảnh, suy ra chủ đề hiện tại thuộc ngữ cảnh nào; không rõ thì hỏi người dùng.
