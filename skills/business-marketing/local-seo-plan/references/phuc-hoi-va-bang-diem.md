# Phục hồi và bảng điểm: đọc một đợt trượt trước khi sửa nó

Nạp khi một doanh nghiệp địa phương nói "đang tụt trên Google", trước khi hứa bất cứ sự phục hồi nào, và khi dựng bảng điểm tháng. Các bài học này đến từ công việc phục hồi trên các site dịch vụ địa phương thật, đã ẩn danh hoá. Mọi con số là minh hoạ.

## Chẩn đoán trong một trang trước

Một đợt trượt thường có nhiều hơn một nguyên nhân, và mỗi nguyên nhân cần một cách sửa khác nhau. Viết một hàng cho mỗi lực bị nghi, kèm bằng chứng và một phán quyết: **chứng minh trực tiếp**, **có mặt**, hoặc **chỉ là giả thuyết**:

| Lực | Bằng chứng | Phán quyết |
|---|---|---|
| Hạng không-thương-hiệu rơi | Nhóm cố định không-thương-hiệu mất vị trí trung bình theo hai bước, không có thay đổi site ở cả hai ngày đó | Chứng minh trực tiếp |
| Lượt tìm thương hiệu rơi | Lượt hiển thị nhóm thương hiệu sụp trong khi vị trí của nó cải thiện, đúng tháng quảng cáo bị tạm dừng | Có mặt — hiệu ứng nhu cầu, không phải khiếm khuyết SEO |
| Map pack đang hút lượt bấm | Lượt bấm tự nhiên giảm trong khi lượt chạm gọi trên hồ sơ đạt kỷ lục | Chỉ là giả thuyết cho tới khi kiểm tra map pack xác nhận |

Search Console không nhìn thấy lượt bấm map pack, nên "map pack hút bấm" ở trạng thái giả thuyết cho tới khi kiểm tra map pack từ các khu vực quan trọng. Nói điều đó trong kế hoạch.

## Năm kiểm tra ngăn một lần sửa sai

1. **Thương hiệu và quảng cáo.** Khi quảng cáo bị cắt, lượt tìm thương hiệu rơi theo. Một nhóm thương hiệu mất lượt hiển thị trong khi vị trí giữ nguyên hoặc cải thiện là mất nhu cầu, không phải mất hạng. Chỉ tuyên bố phục hồi trên nhóm không-thương-hiệu.
2. **Mất hiển thị khác mất hạng.** Một truy vấn mất hẳn lượt hiển thị trong khi vị trí cải thiện là đã ngừng được hiển thị cho truy vấn đó (một map pack hay khối trả lời AI mới chiếm chỗ). Đó là vấn đề định dạng, không phải vấn đề trang.
3. **Loại trừ thay đổi của chính mình trước khi hoàn tác bất cứ thứ gì.** Đọc lịch sử phát hành, kiểm tra URL trong Search Console và HTML đã render ở các ngày của từng đợt rơi. Không có gì đổi vào những ngày đó thì đợt rơi là từ bên ngoài, thường là một đợt cập nhật đánh vào các nợ chất lượng đã có sẵn. Đừng hoàn tác các thay đổi chỉ-đo-lường theo linh cảm.
4. **Map pack hút bấm.** Tự nhiên giảm, lượt gọi hồ sơ tăng, và map pack hiện trên phần lớn kết quả tiền: lượt bấm đã dời chỗ, không biến mất. Dùng giả định tỉ lệ bấm bảo thủ cho mọi ước lượng "lượt bấm phục hồi", vì map pack phía trên kết quả ăn phần lớn chúng.
5. **Trang nào nên thắng từng truy vấn.** Đọc Search Console theo trang × đúng truy vấn. Trang chủ xếp quanh #3 cho "[dịch vụ] [khu vực]" trong khi trang khu vực ngồi quanh #30 là tự chia tín hiệu. Sửa bằng tiêu đề, heading và liên kết nội bộ (trang chủ nói ở cấp vùng, trang khu vực dẫn đầu bằng khu vực, liên kết mang tên khu vực + dịch vụ trỏ về trang khu vực) — không bao giờ bằng canonical từ trang này sang trang kia.

## Các "nợ sự thật" nằm trên site chờ một đợt cập nhật

Mỗi thứ dưới đây từng được thấy sống trên một site dịch vụ địa phương, và mỗi thứ là loại việc một đợt cập nhật trừng phạt:

- một khoảng giá trong văn bản hỏi đáp và trong markup mà doanh nghiệp không thu;
- một điểm sao hoàn hảo gõ vào markup của mọi trang;
- một thực thể doanh nghiệp riêng cho mỗi trang khu vực, với địa chỉ bịa và toạ độ trống;
- các trang khu vực là cùng một trang hoán đổi tên nơi chốn;
- một trang hứa phục vụ ở tỉnh doanh nghiệp không phục vụ, sót lại từ một chiến dịch quảng cáo cũ;
- các trang cảm ơn và trang trạng thái mở cho lập chỉ mục; một sitemap khẳng định mọi trang đổi ở mọi lần build.

Cách sửa cho markup: một thực thể doanh nghiệp trung thực khớp hồ sơ Google, trang khu vực và trang dịch vụ mô tả bằng `areaServed` và trỏ về thực thể đó, không điểm tự ghi, và giá công bố ở dạng cấu trúc của nó (phí kiểm tra, mức tối thiểu chẳng hạn) không kèm số tiền trừ khi chủ doanh nghiệp công bố. `references/kiem-tra-ky-thuat-va-trung-lap.md` mang các kiểm tra kỹ thuật và bài kiểm trùng lặp.

**Trang khu vực sao chép vẫn kiếm được lượt bấm thì không xoá hàng loạt.** Phân loại từng trang: dựng lại bằng chất liệu địa phương thật nếu nó kiếm được; chuyển hướng (cả hai biến thể gạch chéo) tới trang gần nhất đang giữ nếu nó không kiếm được gì.

## Bảng điểm nhóm cố định

Thứ hạng của "mọi từ khoá" động theo danh sách từ khoá. Đóng băng các nhóm (cohort) thay vào đó và đọc chúng hằng tuần:

| Nhóm | Gồm gì | Cách đọc |
|---|---|---|
| Từ tiền không-thương-hiệu | 30–60 truy vấn dịch vụ và dịch vụ + khu vực sinh tiền | Lượt hiển thị, vị trí trọng số theo hiển thị, lượt bấm, trang thắng từng truy vấn |
| Thương hiệu | Tên doanh nghiệp và các biến thể của nó | Chỉ lượt hiển thị, để thấy hiệu ứng nhu cầu từ quảng cáo |
| Từng khu vực chính | Các truy vấn "[dịch vụ] [khu vực]" của nó | Vị trí và trang thắng |

Đặt cạnh chúng: lượt gọi/nhắn từ hồ sơ Google và lượt bấm sang website, và hiện diện map pack từ một tập điểm cố định. Phục hồi nghĩa là nhóm không-thương-hiệu vượt một vị trí đã thoả thuận, không phải một tổng số đẹp hơn.

## Listing: nhất quán thắng số lượng (bề mặt VN)

Viết bộ thông tin chuẩn một trang trước (xem mục bề mặt hiện diện trong SKILL.md): tên chính xác, một số điện thoại/Zalo được kiểm soát, website, chính sách địa chỉ (doanh nghiệp phục vụ theo khu vực thì ẩn địa chỉ), khu vực phục vụ, giờ, hạng mục chính, mô tả ngắn, đầu mối có người trông, logo và ảnh. Rồi làm theo tầng:

1. **Lõi:** hồ sơ Google, Facebook Page, Zalo OA — ba bề mặt khách VN thật sự nhìn và liên hệ.
2. **Directory ngành dọc của chính ngành:** các listing có ý định cao nhất, và thường tự chúng là nguồn khách (với ngành ăn uống là Foody/ShopeeFood; ngành dịch vụ nhà thì là các sàn thợ/directory địa phương của ngành đó).
3. **Đuôi dài:** chỉ khi có lý do cụ thể. Tránh các dịch vụ "thuê" listing — chúng biến mất khi ngừng trả tiền.

Một listing được tính khi nó **đang sống**, không phải khi đã gửi. Giữ biên nhận cho từng listing: nơi đăng, trực tiếp hay qua trung gian, đã gửi/đã duyệt/đang sống, URL công khai của nó, tên/số/địa chỉ có khớp không, bản trùng tìm thấy, và chi phí cho mỗi listing đang sống. "Tiếp cận 300 site" là lời hứa phân phối, không phải 300 listing.

## Va chạm tên và kẻ sao chép

Doanh nghiệp trùng tên ở tỉnh khác bị các directory và câu trả lời AI gộp nhầm với doanh nghiệp này. Mọi lần đăng đều mang tên, khu vực và số liên hệ đi cùng nhau. Một site sao chép đăng số điện thoại của doanh nghiệp này, hoặc một số cũ sống dai trong các bài đăng cũ, đều nuôi sự kiện sai vào các câu trả lời. Mỗi quý, tìm một lượt: tên doanh nghiệp, mọi số điện thoại doanh nghiệp từng dùng, và tên miền — rồi sửa cái tìm thấy tại nguồn của nó.

## Cái bẫy viết lách trong một đợt dựng lại

Người viết được dặn "không bao giờ bịa sự kiện" sẽ lấp trang bằng thủ tục: cách liên hệ, cần chuẩn bị gì, các câu hỏi về chính cuộc trò chuyện đặt lịch. Trong một đợt dựng lại, cả hai vòng soạn đều trôi vào đó. Cách sửa là chỉ người viết vào chất liệu của chính công việc (triệu chứng, kiểm tra gì, sửa hay thay, chờ thì tốn gì) — phần an toàn về sự thật vì doanh nghiệp thật sự làm nó. Rồi thực thi: mỗi trang tối đa một khối "khi liên hệ" ngắn, và không mục hỏi-đáp nào về chính việc liên hệ.
