# Kiểm tra kỹ thuật và kiểm tra trùng lặp cho bộ trang khu vực

Nạp ở bước kỹ thuật và cổng chất lượng của bộ trang khu vực trong `local-seo-plan`. Mỗi kiểm tra đi kèm cách làm để kết luận nó, vì đây là sự kiện từ trang, không bao giờ là đoán. Chỉ chạy trên URL thật người dùng đưa hoặc trang của chính site; kết quả giữ trong file ghi chú làm việc.

## Dữ liệu cấu trúc (markup)

- **Một thực thể doanh nghiệp duy nhất.** Công bố một thực thể doanh nghiệp địa phương (LocalBusiness hoặc loại con theo ngành) cho doanh nghiệp thật, lý tưởng ở trang chủ hoặc trang liên hệ, với tên thật, số điện thoại/Zalo, URL, và địa chỉ chỉ khi doanh nghiệp công khai nó. Trang khu vực mô tả nơi doanh nghiệp làm việc bằng `areaServed`, trên một `Service` hoặc bằng cách trỏ về thực thể duy nhất đó. **Không bao giờ** một thực thể riêng cho mỗi khu vực với địa chỉ bịa hoặc toạ độ trống.
- **Không điểm sao tự ghi trong markup của chính mình.** Google không hiển thị sao review cho review doanh nghiệp tự viết về mình, và một điểm số gõ cứng vào mẫu trang sẽ cũ ngay ngày xuất bản.
- **Markup chỉ lặp lại cái trang hiển thị.** Giá, giờ, điểm, dịch vụ và câu hỏi trong dữ liệu cấu trúc phải xuất hiện trên trang nhìn thấy được và phải đúng.
- **Markup câu hỏi (FAQ)** chỉ phản chiếu câu hỏi thật sự hiện trên trang. Nó không còn mang kết quả giàu (rich result) nữa; giá trị còn lại là máy đọc được câu hỏi và trả lời sạch sẽ.
- **Kiểm chứng** bằng Schema Markup Validator (validator.schema.org) hoặc Rich Results Test của Google, và đọc mã nguồn trang để xác nhận cái thật sự đã xuất xưởng. (Audit markup toàn site thuộc `site-audit`; ở đây chỉ là điều kiện xuất bản của bộ trang khu vực.)

Các luật trên ngăn đúng những thứ từng thấy sống trên site của một doanh nghiệp dịch vụ (ẩn danh hoá): markup câu hỏi mang một khoảng giá doanh nghiệp không thật sự thu; mọi trang mang một điểm đánh giá hoàn hảo gõ cứng trong markup; site khai một thực thể doanh nghiệp riêng cho từng khu vực, nhiều cái để toạ độ trống và địa chỉ doanh nghiệp không hề có.

## Tiêu đề và heading

- Tiêu đề: dịch vụ, khu vực, tên doanh nghiệp, mỗi thứ một lần. Ví dụ: "Sửa điều hoà ở Thanh Xuân | Điện Lạnh An Phát".
- H1: cùng ý đó bằng lời thường. Một H1 duy nhất.
- Không danh sách khu vực trong tiêu đề, heading hay chân trang.

## Ảnh

- Cỡ cho điện thoại và định dạng hiện đại. Kiểm tra dung lượng bằng cách đọc header của URL ảnh (content-length) hoặc công cụ đo trang.
- Một lần kiểm tra từng thấy ảnh hero vài megabyte trên mẫu trang trong khi một bản nhỏ của chính ảnh đó nằm không dùng trên máy chủ.
- Ảnh ca việc thật thắng ảnh stock. Chữ thay thế (alt) mô tả ảnh, không phải danh sách từ khoá.

## Chuyển hướng (redirect)

- Mọi URL đã cho nghỉ hoặc đổi tên trả lời bằng một 301 duy nhất tới một trang trả 200. Kiểm bằng cách lần theo chuỗi chuyển hướng của URL cũ.
- Coi chừng quy tắc dấu gạch chéo cuối: từng có trường hợp URL cũ chuyển hướng 308 tới địa chỉ trả 404 vì quy tắc chuyển hướng và cài đặt gạch chéo của site không khớp nhau.
- Sau khi cho trang nghỉ, cập nhật liên kết nội bộ và sitemap để không gì trỏ vào một chuyển hướng.

## Một trang cho một truy vấn

- Trong Search Console (Hiệu năng), lọc theo truy vấn (ví dụ "sửa điều hoà thanh xuân") rồi xem thẻ Trang. Hơn một trang có lượt hiển thị nghĩa là chúng đang tranh nhau. Chọn trang sở hữu, cho các trang còn lại liên kết về nó, và dừng việc trang chủ nhắm các truy vấn khu vực đã có trang riêng.

## Canonical và lập chỉ mục

- Mỗi trang khu vực canonical về chính nó. Không bao giờ canonical mọi trang khu vực về trang trục; làm vậy là bảo Google chúng là bản trùng.
- Trang mới vào sitemap. Kiểm tra lập chỉ mục trong URL Inspection của Search Console trước khi thêm đợt tiếp theo.

## Quy trình kiểm tra trùng lặp câu (làm bằng đọc/grep, không script)

Đây là phương pháp của bài kiểm trùng lặp viết thành quy trình tay cho agent — bản thích nghi không mang script của nguồn. Áp trên toàn bộ bộ trang khu vực (trang mới + trang đang sống) trước khi xuất bản:

1. **Thu văn bản** của từng trang: chỉ phần nội dung chính, bỏ điều hướng, chân trang, khối liên hệ lặp lại và dữ liệu cấu trúc.
2. **Che tên riêng:** thay mọi tên khu vực (và tên khu dân cư trong đó) bằng một ký hiệu chung, ví dụ `KHUVUC`. Bước này là cốt lõi: "thợ sửa điều hoà ở Thanh Xuân" và "thợ sửa điều hoà ở Cầu Giấy" phải bị tính là cùng một câu, nếu không bài kiểm mù trước đúng căn bệnh nó sinh ra để bắt.
3. **Tách câu:** cắt văn bản tại dấu kết câu (. ! ?) và các dòng tiêu đề/mục lục; bỏ câu ngắn dưới khoảng 6 từ (nút bấm, nhãn) vì chúng là đồ dùng chung, không phải nội dung.
4. **Chuẩn hoá** để so khớp: chữ thường, bỏ dấu câu thừa, gộp khoảng trắng. (Không bỏ dấu tiếng Việt — dấu là một phần của từ.)
5. **So từng cặp:** với mỗi cặp trang, tỉ lệ trùng = số câu chung ÷ số câu của trang ngắn hơn trong cặp. Ghi lại mọi cặp kèm tỉ lệ.
6. **Mốc: mọi cặp phải dưới 30%.** Cặp nào vượt mốc thì sửa **mẫu trang hoặc bằng chứng đỡ sau nó** — không vá tay một trang, vì cùng khiếm khuyết nằm trên mọi trang anh em. Bằng chứng không lấp được khoảng thì khu vực yếu hơn quay về trang trục.

Làm bằng tay trên bộ trang lớn thì lấy mẫu theo cặp kề nhau trong cùng một mẫu trang trước (các cặp sinh từ cùng một khuôn là nơi trùng lặp sống), rồi mở rộng dần; ghi rõ độ phủ đã kiểm vào file ghi chú — đã kiểm bao nhiêu cặp trên tổng số cặp.

## Đếm chữ đệm

Tìm trong toàn bộ bộ trang các cụm thủ tục mà cái bẫy chữ đệm sinh ra — "chuẩn bị sẵn", "quy trình tiếp theo", "các bước tiếp theo", "khi bạn liên hệ", "sau khi đặt lịch" và các biến thể cùng họ. Kỷ luật: mỗi trang tối đa một khối "khi liên hệ" ngắn (hai câu trở xuống); không mục hỏi đáp nào về chính việc liên hệ hay đặt lịch; trích đoạn review nguyên văn, tối đa khoảng 40 từ mỗi đoạn, gắn tên khu vực và tháng. Đếm được bằng tìm kiếm văn bản trên các file trang; ghi số đếm vào file ghi chú làm việc.
