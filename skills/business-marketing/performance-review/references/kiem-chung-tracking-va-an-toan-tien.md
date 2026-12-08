# Kiểm chứng tracking và an toàn tiền/token

Hai mảng rút từ skill `meta-ads` của bộ nguồn (mảng phương pháp — phần thực thi campaign qua API ở tầng tham khảo, không vào skill này). Nạp file này khi: một lượt đo lường sắp kết luận dựa trên dữ kiện tracking của Meta, hoặc khi bất kỳ việc gì trong quy trình đo đụng tới việc tạo/sửa đối tượng quảng cáo và token.

## 1. Bẫy kiểm chứng: công cụ đo mù với thứ cần đo

Hầu hết các cuộc điều tra "pixel hỏng" thực ra là **đo cái pixel bằng một công cụ không nhìn thấy nó**. Trước khi kết luận một sự kiện không bắn, bắt buộc kiểm tra: công cụ đang dùng có nhìn thấy được sự kiện đó *nếu nó có bắn* không. Bảng mù kinh điển của Meta:

| Công cụ | Nhìn thấy | Mù với |
|---|---|---|
| Meta **Test Events** | Sự kiện trình duyệt trực tiếp; sự kiện máy chủ **chỉ khi có mã kiểm tra (test_event_code)** | Sự kiện máy chủ không kèm mã kiểm tra |
| **Tổng quan** trong Events Manager | Thể tích và chất lượng khớp, trễ ~20 phút | Bất cứ thứ gì vừa xảy ra |
| DevTools **Network** của trình duyệt | Các request XHR/fetch tới facebook.com | **`sendBeacon`** — mà thư viện sự kiện của Meta dùng chính cơ chế này mỗi khi sự kiện có mã định danh |
| `performance.getEntriesByType('resource')` | Các request có đo thời gian tài nguyên | **`sendBeacon`**, cùng điểm mù như trên |
| Trường phản hồi `meta_capi` do máy chủ tự trả về | Đúng thứ máy chủ đã gửi và nhận lại | Mọi thứ phía trình duyệt |
| Tiện ích **Pixel Helper** | Pixel có mặt, sự kiện bắn, cảnh báo tham số | Sự kiện máy chủ |

Ba kết luận "không bắn" sai từng sinh ra từ cột bên phải của bảng này. Quy tắc suy ra cho mọi nền tảng, không riêng Meta: **một kết luận âm tính về tracking chỉ có giá trị khi công cụ kiểm chứng được chứng minh là nhìn thấy được đối tượng.** Không chứng minh được thì kết luận đúng là "chưa kiểm chứng được", và việc cần làm là đổi công cụ kiểm chứng — ví dụ bắt máy chủ tự báo cáo kết quả gửi sự kiện của chính nó trong phản hồi (gửi sự kiện theo dõi không bao giờ được phép làm hỏng hành động của người dùng, nhưng cũng vì thế nó có thể hỏng lặng lẽ nhiều tháng; cho nó tự trả về trạng thái `đã gửi: n sự kiện` / `lỗi: …` là cách kiểm chứng tách bạch nhất).

Các bẫy liên quan phải kiểm cùng lượt:

- **Thư viện đã nạp thật chưa:** các biến trạng thái do đoạn mã nhúng (stub) tự đặt có thể hiện "đã sẵn sàng" ngay cả khi file thư viện thật bị chặn và không bao giờ nạp. Kiểm tra hàm gọi thật của thư viện tồn tại, không kiểm tra biến cờ của stub.
- **Chính sách bảo mật nội dung (CSP) của site thật:** một CSP thiếu tên miền của nền tảng đo sẽ giết pixel mà không có lỗi nhìn thấy nào — mã nhúng vẫn xếp hàng sự kiện và không gửi đi đâu cả, mãi mãi. Kiểm chứng phải làm **trên site đã triển khai**, không phải bản local (local thường không có CSP nên bài kiểm tra ở local đạt trong khi bản thật đã hỏng lặng lẽ nhiều tuần).
- **Sự kiện bắn đúng thời điểm có nghĩa:** một sự kiện "đặt lịch" bắn khi *lịch hiển thị* có nghĩa là "ai đó đã nhìn thấy cái lịch". Tối ưu theo nó là huấn luyện nền tảng tìm người đến rồi đi. Sự kiện thật phải bắn ở hành động hoàn tất (callback thành công của tiện ích nhúng), còn lần hiển thị ghi thành sự kiện tuỳ chỉnh riêng.
- **Sự kiện do nền tảng tự phát hiện:** Meta có thể tự nhận diện thao tác nút/form trên trang và biến chúng thành sự kiện, rồi các sự kiện bịa đó xuất hiện trong báo cáo và có thể bị chọn làm mục tiêu tối ưu. Tắt tính năng tự phát hiện sự kiện trong cài đặt của pixel/dataset; nó khác với tính năng tự động khớp nâng cao (băm trường email/số điện thoại để cải thiện khớp — giữ bật trừ khi chính sách bảo mật của sản phẩm cấm).
- **Dữ kiện kiểm tra làm bẩn dữ kiện thật:** chuyển đổi kiểm tra rơi vào bộ dữ kiện sản xuất và cơ sở dữ liệu thật. Xoá bản ghi kiểm tra ở phía mình sau khi kiểm chứng; phía nền tảng không xoá được — chúng tự hết hạn theo cửa sổ ghi công.

**Tối ưu theo thể tích, đo theo sự thật:** nền tảng cần một lượng chuyển đổi tối thiểu mỗi tuần cho mỗi nhóm quảng cáo để phân phối ổn định (Meta công bố ngưỡng tham chiếu khoảng **50 chuyển đổi/tuần/nhóm quảng cáo** để thoát giai đoạn học — nguồn: tài liệu chính thức của Meta về giai đoạn học, kiểm tra lại tại thời điểm chạy). Dưới ngưỡng đó, phân phối thất thường và CPA đọc được là nhiễu. Nếu kết quả thật hiếm hơn ngưỡng, tối ưu theo sự kiện thượng nguồn có thể tích cao hơn (lead thay vì đơn chốt) nhưng **giữ sự kiện thật cho báo cáo và phán quyết** — và chính mẫu số độc lập của `performance-review` là nơi sự kiện thật được đếm, không phải báo cáo của nền tảng.

## 2. Kiến trúc đo hai đường của Meta — và vì sao số trình duyệt luôn thiếu

Phương pháp (dạng văn bản, rút từ cùng mảng tracking trên) — cần biết để đọc đúng số Meta trong mọi lượt đo:

- **Hai đường, một sự kiện.** Sự kiện chuyển đổi được gửi đồng thời từ trình duyệt (pixel) và từ máy chủ (Conversions API). Đường máy chủ tồn tại vì trình chặn quảng cáo và cơ chế chống theo dõi của trình duyệt/hệ điều hành làm rơi đường trình duyệt ở một phần đáng kể khán giả (thường được ước lượng khoảng một phần ba — con số thay đổi theo tệp khách, không dùng làm hằng số). Gửi cả hai đường và **khử trùng** giúp thu lại phần đó mà không đếm đôi.
- **Khử trùng cần ba thứ khớp nhau:** cùng mã định danh sự kiện (`event_id`), cùng tên sự kiện, và trong vòng 48 giờ. Mã định danh sinh một lần ở trình duyệt rồi chuyển cho máy chủ kèm theo biểu mẫu — sinh hai nơi độc lập là sự kiện sẽ bị đếm đôi.
- **Cookie của nền tảng phải được đọc ở trình duyệt và chuyển tiếp.** Các cookie định danh phiên nhấp (`_fbp`, `_fbc`) là cookie của chính tên miền mình; một máy chủ chạy ở nơi khác (hàm serverless trên host khác, tên miền con khác, backend bên thứ ba) không bao giờ tự nhận được chúng, và thiếu chúng thì sự kiện máy chủ khớp được ít người hơn hẳn. `_fbc` chỉ tồn tại khi khách đến kèm tham số `fbclid`.
- **Băm đúng trường, để nguyên đúng trường.** Email và số điện thoại gửi đi phải được băm SHA-256 sau khi cắt khoảng trắng và hạ chữ thường, số điện thoại ở định dạng quốc tế E.164 bỏ dấu `+`. Ngược lại, các trường định danh phiên (`fbp`, `fbc`), địa chỉ IP và user-agent gửi **nguyên văn** — băm chúng làm hỏng khả năng khớp. Nền tảng chấm chất lượng khớp cho từng nguồn sự kiện; điểm khớp quá thấp (Meta công bố thang điểm Event Match Quality, dưới khoảng 5,0 là đóng góp ít) thì đường máy chủ gần như vô dụng. Ngưỡng và tên gọi thuộc tài liệu của Meta — kiểm tra lại tại thời điểm chạy.
- **Hệ quả cho người đo:** khi số chuyển đổi của Meta thấp bất thường, thứ tự nghi ngờ đúng là (1) đường máy chủ chưa chạy hoặc hỏng lặng (kiểm bằng trường tự báo cáo ở mục 1), (2) khử trùng sai mã định danh nên hoặc mất hoặc đôi, (3) cookie không được chuyển tiếp, (4) điểm khớp thấp — rồi mới tới (5) quảng cáo thật sự không hiệu quả. Nhảy thẳng tới kết luận (5) là lỗi đọc số kinh điển mà skill này tồn tại để chặn.

## 3. An toàn tiền và token khi đụng vào hệ thống quảng cáo

Đây là kỷ luật áp cho mọi thao tác tạo/sửa đối tượng quảng cáo (dù qua giao diện, connector hay API) mà các skill thực thi phải tuân; skill đo lường ghi nó ở đây vì pause test và các đợt rà soát là lúc người ta hay "tiện tay" sửa:

- **Tạo ở trạng thái TẠM DỪNG (PAUSED). Luôn luôn.** Bật chạy là một bước riêng, do con người xác nhận. Mọi đối tượng tạo ra trong một lượt làm việc đều sinh ra ở trạng thái dừng.
- **Chạy khô (dry-run) trước:** một chế độ kiểm tra không ghi gì cả sẽ bắt lỗi quyền và cấu hình trước khi bất kỳ đối tượng nào tồn tại.
- **Kiểm tra khoảng đơn vị tiền trước khi gửi.** Ngân sách trên các nền tảng thường tính theo **đơn vị tiền nhỏ nhất** của tài khoản. Sai lầm đắt nhất kinh điển: gửi con số theo đơn vị lớn vào trường đơn vị nhỏ → cháy ngân sách gấp 100 lần. **Riêng tài khoản quảng cáo tiền Việt (VND) không có đơn vị nhỏ kiểu cent** — 1 đồng là 1 đơn vị — nên hệ số cháy khác bản Mỹ và kỷ luật phải viết đúng bản VN: trước khi gửi, khẳng định bằng lời con số trong trường ngân sách đọc theo VND là bao nhiêu tiền thật, đối chiếu với ngân sách đã duyệt, lệch bậc độ lớn (×100, ×1.000) là dừng. Mọi giá trị ngân sách đều phải qua một chốt khẳng định: là số nguyên, nằm trong dải kỳ vọng đã duyệt; `NaN` hoặc giá trị ngoài dải thì huỷ thao tác.
- **Dọn đối tượng mồ côi** của các lượt chạy hỏng trước khi thử lại — đối tượng dở dang còn bật được là một rủi ro tiền thật.
- **Token lộ là thu hồi.** Token truy cập quảng cáo không bao giờ được ghi vào file, commit, hay dán vào báo cáo; nó chỉ sống trong biến môi trường/cơ chế lưu trữ bảo mật của nhà (Secure Vault). Phát hiện token đã lộ (trong log, trong file, trong ảnh chụp) → coi như đã rò rỉ: thu hồi và cấp lại trước mọi việc khác, rồi mới điều tra. Trong báo cáo đo lường, chỉ được nhắc token ở dạng "đã thu hồi ngày …", không bao giờ chép giá trị.
- **Đo lường chỉ đọc:** mọi thao tác kéo số liệu cho lượt đo dùng endpoint đọc/báo cáo. Hai động từ POST của các API truy vấn (Google) vẫn là đọc; không có lượt đo nào được tạo, sửa hay xoá đối tượng ở phía nền tảng.
