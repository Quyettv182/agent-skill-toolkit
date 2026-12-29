# Hình minh hoạ cho báo cáo nghiên cứu: tiết chế trước, hình sau

> **Ghi công:** Phương pháp chắt lọc viết lại bằng lời nhà từ skill `research-visuals` của google-gemini/demolab (Apache-2.0, commit `19edd061`, qua 3 cổng 2026-12-27). Giấy phép tại `LICENSE-demolab` ở gốc skill.

## Nguyên tắc

Biến bằng chứng **đã kiểm chứng** thành hình trừ dần: bắt đầu từ một chủ thể không khung ở kích thước đầy đủ, chỉ thêm khung/nền khi bỏ đi thì không hiểu được nữa. Hình không bao giờ đi trước bằng chứng.

## Tiết chế và định tuyến

- Câu hỏi chỉ cần chữ: **0 hình**, dừng. Chủ đề thiên về chữ: 0–2 hình. Còn lại: 2–4 họ hình khác nhau, không lặp cùng một dạng.
- **Bảng và ma trận thông số: giữ native** Markdown/HTML, không bao giờ chụp thành PNG — bảng native còn sửa, còn trích, còn đọc bằng máy được.
- **Biểu đồ, số liệu chính xác, dòng thời gian, luồng phần mềm:** tự dựng HTML độc lập với CSS/SVG nội tuyến (không URL ngoài), render 2x. Đây cũng là đường dự phòng khi không có công cụ sinh ảnh.
- **Sơ đồ phẳng, khung giao diện, phân loại, bố cục không gian:** ảnh sinh ra chỉ làm phác thảo tham chiếu bố cục, không đưa vào bản cuối; dựng lại sạch bằng HTML/SVG với hình học và nhãn đã kiểm chứng. Không bao giờ dùng ảnh sinh cho biểu đồ định lượng.
- **Cắt lớp phần cứng / giải phẫu có nhãn:** vật cắt trong suốt không chữ đặt không kéo giãn trên nền phẳng, nhãn HTML không khung ở lề trống, đường dẫn mảnh. Không dán nhãn đè lên ảnh raster đục.
- **Bản đồ, sinh học, khoa học tự nhiên, hình biên tập:** sinh trực tiếp được, chỉ giữ nhãn ngắn trong ảnh; vị trí vẽ chính xác thì dựng HTML/SVG trước rồi mới tinh chỉnh.

## Kỷ luật trình bày và kiểm cuối

- Một nền phẳng thống nhất cho cả báo cáo (mặc định trắng `#FFFFFF` để hình hoà vào trang; tránh kem/be ấm), mực `#111111`, chữ phụ `#575B5F`, đường mảnh `#D8DCE0`; xám trung tính cho phần phụ, **một** màu nhấn cho điểm kết luận, màu thứ hai chỉ khi dữ liệu nhiều chuỗi bắt buộc.
- Bỏ hộp thẻ, panel nhuộm màu, bóng đổ, gradient, viền nhấn, phụ đề, kicker viết hoa, viên trang trí, số hình, chân nguồn trong canvas. Tách nhóm bằng khoảng trắng hoặc đường mảnh.
- Tối đa một tiêu đề câu khẳng định ngắn; chữ sans thường, số dạng bảng (`tabular-nums`), chỉ số trên/dưới đúng Unicode, monospace chỉ cho code nguyên văn. Gắn nhãn trực tiếp lên cột/điểm/nút, mỗi chỉ số hiện một lần; số thô đặt cạnh hệ số nhân; tránh trục kép, dùng small multiples thẳng hàng; chỉ vẽ điểm đã kiểm chứng, không lặp lại bảng kề bên.
- Giữ nguồn HTML, bản trung gian và PNG cuối cùng một thư mục `visuals/`. Chạy một lượt trừ: cắt dấu không cần, phóng chủ thể. **Mở từng PNG cuối để kiểm** chính tả, đầu đường dẫn, hướng mũi tên, vạch chia, màu chú giải, đơn vị, cắt xén, khớp nguyên văn với ghi chú; sửa một lần, không đạt thì lùi về HTML/SVG hoặc bỏ hình. Nhúng PNG bằng đường dẫn tương đối kèm dòng nguồn nghiêng ngay dưới.

## Ràng buộc tuyến ảnh của nhà

Skill gốc gọi Nano Banana 3 qua Gemini API — tuyến đó hiện không dùng trong nhà. Phần HTML/SVG và kỷ luật tiết chế dùng ngay không cần API; phần ảnh sinh đi qua Flow như hiện tại, và mọi nhãn/số liệu chính xác vẫn nằm ở lớp HTML, không tin chữ trong ảnh sinh.

## Điểm hay đoán sai

- Chụp bảng thành ảnh cho "đẹp" — mất khả năng sửa/trích và thường mờ khi in.
- Thêm hình cho đủ bộ dù văn xuôi đã đủ — tiết chế là một phần của phương pháp, không phải thiếu sót.
- Để ảnh sinh mang số liệu/nhãn dài — sai một ký tự là sai bằng chứng.
