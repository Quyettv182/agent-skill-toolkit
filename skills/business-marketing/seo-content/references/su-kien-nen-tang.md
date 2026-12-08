# Sự kiện nền tảng về tìm kiếm AI — bản chụp tĩnh

> **Nhãn nguồn và độ tin cậy:** Đây là **bản chụp tĩnh tại thời điểm thích nghi (2026-11-24)**, rút từ file sự kiện của gói nguồn (boringmarketer/boring-marketing-skills, MIT). Phần lớn con số dưới đây là kết quả các nghiên cứu của bên thứ ba mà tác giả gói nguồn trích lại — **chưa được kiểm chứng độc lập**, và bối cảnh đo chủ yếu là thị trường Mỹ. File này **không tự làm mới**: khi một con số ở đây sắp đỡ cho một quyết định tốn tiền hoặc một khẳng định sắp đăng, kiểm chứng lại từ tài liệu chính thức của nền tảng/nguồn gốc trước. Việc cập nhật file là một lượt riêng có người duyệt. Dùng các mục dưới đây làm *định hướng phán đoán* trong Pha 1.5 và Pha 5 của SKILL.md — không chép vào bài viết như sự kiện.

## Bức tranh chung (định hướng, chưa kiểm chứng độc lập)

- Các bề mặt AI (Google AI Overviews/AI Mode, ChatGPT, Perplexity, Gemini) trả lời phần lớn truy vấn thông tin trước khi người dùng bấm; tỉ lệ tìm kiếm kết thúc không lượt bấm ở Mỹ được các nghiên cứu năm 2026 báo ở mức cao (khoảng hai phần ba). Hệ quả vận hành: đo thành công bằng hạng + trích dẫn + chuyển đổi cùng nhau, không bằng hạng đơn thuần.
- Khách đến từ bề mặt AI có xu hướng chuyển đổi tốt hơn khách organic cổ điển trong các mẫu đo lớn, vì họ đến sau khi câu trả lời đã sàng lọc. Trích dẫn đáng theo đuổi kể cả ở lượng thấp hơn.

## Các yếu tố thúc đẩy được trích dẫn (xếp theo độ mạnh tác giả tổng hợp)

1. **Vị trí trả lời-ngay:** một tỉ lệ lớn trích dẫn của ChatGPT đến từ 30% đầu của trang. Đặt một đáp án tự đứng được ngay dưới mỗi heading khớp. Google nói trang không cần bị chặt thành mảnh; một đoạn sạch cho mỗi heading là đủ. Model trích *đoạn*, không trích *trang*.
2. **Dữ kiện bên thứ nhất gốc và quan điểm riêng:** tài liệu hướng dẫn của Google về tính năng AI nêu nội dung "không phải hàng hoá đại trà" (non-commodity) là thứ được bề mặt hoá. Một con số thật mình tự sinh thắng mười con số tổng hợp lại; đoạn được trích thường nêu tên thực thể ngay lần nhắc đầu và dày danh từ riêng hơn văn thường.
3. **Độ tươi mới:** đoạn được trích cho thấy ngày tháng hiển thị gần đây với tỉ lệ cao hơn hẳn đoạn không được trích; trang lâu không làm mới dễ rớt trích dẫn. Đây là căn cứ cho chế độ Làm mới định kỳ.
4. **Sự rõ ràng của thực thể:** đặt tên nhất quán, không mơ hồ cho sản phẩm, công ty, con người. Máy trích các trang nó ghi danh và phân biệt được chắc chắn.
5. **Dữ kiện cấu trúc (schema):** hiện diện trên khoảng một nửa số trang được AI trích, nhưng một kiểm chứng đối chứng (matched-control) mà tác giả trích **không thấy** schema làm tăng trích dẫn trên ChatGPT/AI Mode và thấy giảm nhẹ trên AI Overviews; ChatGPT và Perplexity đọc JSON-LD như văn bản thường. Google: không có markup schema.org đặc biệt nào cần thêm cho tính năng AI. Việc của schema là tư cách rich result và ghi danh, không phải trích dẫn. (Đây là lý do Pha 6 cấm hứa hiệu quả trích dẫn từ schema.)

## Tình trạng rich result và các ghi chú kỹ thuật (kiểm chứng lại trước khi khẳng định)

- **FAQ rich result:** theo file nguồn, Google đã gỡ hiển thị rich result của FAQ cho hầu hết các site; FAQPage schema vẫn có giá trị cấu trúc hỏi–đáp cho model nhấc, không phải để kiếm rich result.
- **HowTo rich result:** đã bị Google gỡ từ trước đó; không sinh HowTo schema.
- **IndexNow:** ping khi đăng tới được Bing/Copilot; Google bỏ qua; ChatGPT lấy dữ kiện từ chỉ mục riêng của OpenAI. Kiểm tra robots.txt cho phép các bot tìm kiếm AI (OAI-SearchBot, GPTBot) và nội dung lõi nằm trong HTML render phía server — trang chỉ render bằng JavaScript phía client có nguy cơ vô hình với các bot này.
- **`llms.txt`:** tuỳ chọn, chưa có hiệu quả được xác nhận; không coi là việc bắt buộc.

## Tỉ lệ luân chuyển trích dẫn (căn cứ cho Làm mới)

- File nguồn ghi tỉ lệ nền: khoảng 40–60% trích dẫn của bề mặt AI thay đổi theo tháng. Hệ quả: mất một trích dẫn là chuyện bình thường và lấy lại được bằng làm mới đúng cơ chế (định dạng/số liệu/độ tươi/thực thể); và một ảnh chụp trích dẫn cũ hơn khoảng một tháng thì nên được coi là đã cũ khi ra quyết định.
