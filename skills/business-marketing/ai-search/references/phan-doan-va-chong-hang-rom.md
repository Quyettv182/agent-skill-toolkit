# Phán đoán AEO: cái gì thật sự làm trích dẫn nhúc nhích, và cái gì là hàng rởm

Đọc file này trước Pha 4 (chẩn đoán) của AUDIT và trước khi đề xuất bất cứ thứ gì trong OPTIMIZE. Đây là lớp hiệu chuẩn: đòn bẩy nằm ở đâu, cách nhận diện chào hàng rởm, và khi nào phải nói với khách là đừng làm. Con số hiện hành nằm ở `su-kien-nen-tang-ai.md` (bản chụp tĩnh, nhãn chưa kiểm chứng độc lập).

## Thứ bậc đòn bẩy (một giờ làm việc đi xa nhất ở đâu)

1. **Định dạng nội dung áp đảo.** Câu trả lời AI được lắp từ các đoạn trích xuất được. Một trang mà tiêu đề khớp câu hỏi và 40–80 từ đầu tiên tự trả lời được câu hỏi đó sẽ được trích. Một trang nghiên cứu kỹ hơn nhưng chôn câu trả lời ở đoạn sáu thì không. Phần lớn khoảng trống hiện diện khép lại bằng biên tập, không phải công nghệ mới.
2. **Dữ kiện gốc là hào bền duy nhất.** Định dạng sao chép được trong một buổi chiều; một con số chỉ mình tạo ra thì không. Trích dẫn vào một con số độc quyền sống sót qua dao động tốt hơn nhiều trích dẫn vào một bản tóm tắt định dạng đẹp, vì con số đó có đúng một nguồn. Nếu một thương hiệu chỉ làm được một việc trong quý này, đó là công bố một con số thật.
3. **Độ rõ thực thể là điều kiện loại, không phải điều kiện cộng.** Sửa một danh tính mơ hồ (tên gọi không nhất quán, không markup Organization, tác giả ẩn danh) gỡ bỏ một lý do để không được trích. Nó không kiếm được trích dẫn mà một trang chưa xứng ở định dạng và nội dung.
4. **Schema giúp ở lề, nếu có.** Khoảng một nửa số trang được trích có dữ kiện cấu trúc, nhưng phần lớn trang làm chuyên nghiệp cũng vậy, và một kiểm tra đối chứng ghép cặp thấy việc thêm schema không tạo lực nâng trích dẫn. Coi nó là vệ sinh quy thuộc rẻ tiền. Ai bán schema như chiến lược tìm kiếm AI là đã để thứ bậc lộn ngược.
5. **Đường ống (IndexNow, llms.txt, quyền truy cập của bot) đáng đúng giá của nó.** Vài phút thiết lập, giá trị kỳ vọng nhỏ — trừ quyền truy cập của bot, vốn là điều kiện tiên quyết. Làm đi, rồi đừng nói về nó nữa.

Hệ quả chẩn đoán: khi một đối thủ thắng một trích dẫn, kiểm tra định dạng trước, dữ kiện thứ hai, thực thể thứ ba, schema cuối cùng. Một bản kiểm tra kết luận "thêm schema" mà không kiểm tra khối trả lời của kẻ thắng là đã chẩn đoán sai thứ tự.

Ba điều nằm quanh thứ bậc đó:

- **Trên các bề mặt AI của Google, hạng organic đứng trước.** Nghiên cứu cẩn thận nhất đến nay giữ hạng organic không đổi và thấy phần lớn tác dụng biểu kiến của schema và độ giàu thực thể biến mất, trong khi các kết quả organic đứng đầu lấy phần lớn trích dẫn (con số ở file sự kiện). Nên trước khi chẩn đoán định dạng trên một câu hỏi Google, kiểm tra trang tốt nhất của thương hiệu đứng hạng mấy ở bản tìm kiếm của câu hỏi. Một trang ở trang ba cần việc xếp hạng, không cần khối trả lời. ChatGPT và Perplexity truy hồi rộng hơn, nên hạng ít quan trọng hơn ở đó.
- **Câu trả lời đến từ đâu quyết định làn sửa.** Nếu các câu trả lời dựa vào list tổng hợp, chủ đề cộng đồng hay nguồn tham chiếu, sửa trên site không khép được khoảng trống: việc là chen vào được các nguồn đó. Nếu chúng dựa vào trang thương hiệu và sản phẩm, chính trang đó thắng được. Đọc các loại nguồn trước khi chọn giữa retrofit và kế hoạch chen nguồn.
- **Thí nghiệm có kiểm soát duy nhất tìm thấy gì.** Thêm câu trích từ người có tên, thống kê gốc và nguồn được trích làm tăng hiện diện của một trang trong câu trả lời sinh ra; nhồi từ khoá và giọng "thẩm quyền" không làm được gì hoặc gây hại. Đó là phía nghề của định dạng và dữ kiện, và nó rẻ.

## Nhận diện chào hàng rởm (công cụ, agency, tài liệu hướng dẫn)

Thị trường nhà cung cấp "hiện diện AI" đang ở chỗ thị trường nhà cung cấp SEO năm 2005. Các dấu hiệu một công cụ, agency hay tài liệu đang bán hàng rởm (snake oil — chào hàng hứa hẹn thần kỳ mà không có cơ chế thật):

- **Khuyên schema HowTo** (đã bị gỡ năm 2023) hoặc hứa rich results FAQ (đã bị gỡ cho mọi site tháng 5/2026). Sự kiện của họ cũ vài năm.
- **Bán một "điểm hiện diện AI" một lần, không có theo dõi.** Phần lớn URL được trích không sống qua một tháng. Một điểm số đơn lẻ là bức ảnh thời tiết bán như báo cáo khí hậu.
- **Hứa trích dẫn đảm bảo hoặc "xếp hạng" trong ChatGPT.** Không ai kiểm soát được một đường truy hồi và sinh văn xác suất. Nhà cung cấp trung thực nói về xác suất và động lực.
- **"Markup tối ưu AI độc quyền" hoặc thẻ bí mật.** Không có kênh bí mật nào. Các đòn bẩy đều công khai: định dạng, dữ kiện, thực thể, độ mới, phân phối.
- **Báo được nhắc tên như thắng lợi mà không tách CITED khỏi MENTIONED.** Được mô tả bởi các nguồn mình không kiểm soát là phơi bày, không phải thẩm quyền, và có thể là phơi bày tiêu cực.
- **Báo một phần trăm không có mẫu số.** "Bạn hiện diện 40%" — trên những câu hỏi nào, engine nào, thành phố nào, quan sát bao nhiêu lần? Không mẫu số, không phát hiện.
- **Tỉ lệ tiếng nói (share of voice) ở cấp chủ đề cho một ngách hay chủ đề địa phương.** Kiểm tra công cụ đã phân giải chủ đề thành cái gì. Ở độ hạt đó, các công cụ kho ngữ liệu thường khớp nhầm thứ (một nghề sửa điện thoại bị đọc thành một sản phẩm tiêu dùng), và tỉ lệ đó là về một thứ khác.
- **Hứa hẹn số lượng** ("500 trang tối ưu AI"). Trang được trích là trang đặc, có nguồn và còn mới. Trang chương trình mỏng là điều ngược lại. Với doanh nghiệp địa phương, cùng một bài chào đến dưới dạng "một trang cho mỗi thị trấn" — đó là trang mồi (doorway page) theo đúng định nghĩa của Google.

## Vì sao doanh nghiệp có dữ kiện gốc thắng vượt tỉ lệ

Trợ lý AI trả lời câu hỏi so sánh và hướng dẫn bằng các nguồn cung cấp chi tiết cụ thể: con số, tiêu chí, đánh đổi có tên. Doanh nghiệp B2B và phần mềm ngồi trên đúng nguyên liệu đó (dữ kiện sử dụng, benchmark, quan sát giá, khả năng khảo sát một tệp khách nghề nghiệp), và người mua của họ hỏi các câu dài, cụ thể, ý định cao, nơi một trích dẫn ánh xạ thành pipeline thật. Một công ty phần mềm 50 người công bố một benchmark thường niên đáng tin có thể trích dẫn hơn hẳn một đối thủ lớn hơn nhiều chỉ đăng marketing sản phẩm, vì trợ lý cần con số đó và chỉ một trong hai có nó. Doanh nghiệp địa phương có phiên bản của riêng mình: số ca việc thật, giá thật đã thu, thời gian phản hồi thật ở một thành phố. Ít nơi công bố chúng, nên số ít nơi công bố được trích dẫn.

## Khung kỳ vọng về traffic (đặt trước khi bản kiểm tra hạ cánh)

Khách neo vào traffic, và việc này sẽ không mang traffic trở lại. Phần lớn lượt tìm kiếm nay kết thúc không nhấp, và các trang nằm dưới một AI Overview mất một phần lớn lượt nhấp ngay cả khi được trích (con số hiện hành ở file sự kiện). Đặt lại khung trước khi con số tự làm điều đó thay mình: câu trả lời AI là ấn tượng đầu tiên mới, cú nhấp sống sót qua nó là cú nhấp đã được bán trước, và khách đến từ AI chuyển đổi tốt hơn rõ rệt so với khách organic cổ điển. Thước đo là share of model trên các câu hỏi tiền cộng chuyển đổi của lượt thăm từ AI (và với doanh nghiệp địa phương, là cuộc gọi/tin nhắn liên hệ), không phải số phiên. Nếu khách chỉ chấp nhận traffic làm thước đo, họ sẽ phán việc này thất bại dù nó đi tốt đến đâu. Đưa xung đột đó lên mặt trong bản kiểm tra, không phải sau.

## Doanh nghiệp địa phương: chạy khác đi, không phải không chạy

Người mua địa phương nay hỏi trợ lý và Google Maps xin giới thiệu theo thành phố, và các câu trả lời nêu một danh sách ngắn kèm lý do cho từng doanh nghiệp. Nên một doanh nghiệp địa phương có cần bản kiểm tra này, chạy theo cách của nó:

- **Luôn gắn thành phố.** Một bản kiểm tra share of model toàn quốc cho một phòng khám nha khoa không đo được gì. Mọi câu hỏi ghi rõ nơi chốn — ở VN là thành phố/quận của Việt Nam, và bộ câu hỏi là câu hỏi mua hàng tiếng Việt.
- **Đòn bẩy khác.** Hồ sơ Google, lượng và phần chữ của review, danh bạ nhất quán, các list "tốt nhất" và báo chí địa phương, và một khối sự kiện trơn trên site làm câu trả lời địa phương nhúc nhích nhiều hơn retrofit khối trả lời.
- **Sự kiện sai là phát hiện khẩn cấp.** Một số điện thoại sai hoặc một dịch vụ doanh nghiệp không làm, bị một câu trả lời AI lặp lại, tốn cuộc liên hệ trực tiếp. Sửa những thứ đó trước khi đuổi theo trích dẫn.
- **Map pack vẫn quan trọng hơn cho "gần tôi".** Chuyển khoảng trống hồ sơ và review sang skill hồ sơ Google & review của nhà; skill này đo và chẩn đoán tầng câu trả lời.
- **Bề mặt VN khác bề mặt Mỹ của tài liệu nguồn:** tính năng hỏi đáp AI trong Google Maps (Ask Maps) theo file sự kiện mới có ở Mỹ và Ấn Độ — ở VN, bề mặt đo là ChatGPT, Perplexity, Gemini và kết quả Google; không lập kế hoạch quanh một tính năng chưa có mặt.

## Cú nhấp hạ cánh ở đâu

Khi một trợ lý thật sự gửi ai đó đi, nó thường gửi họ qua khỏi trang chủ. Với một cửa hàng, khách từ AI thường hạ cánh thẳng vào trang sản phẩm, nên thông số, tính tương thích, câu hỏi thật và review trên trang sản phẩm quan trọng hơn thêm một bài biên tập. Với doanh nghiệp dịch vụ được nghiên cứu trước khi mua (sửa thiết bị, cải tạo, phòng khám chuyên khoa), tương đương là trang dịch vụ: phạm vi, cách tính giá, các câu hỏi khách thật sự hỏi, bằng chứng. Dồn trọng lượng kiểm tra trang của bản audit về các trang đó.

## Khi nào KHÔNG nên làm (nói thẳng, tiết kiệm tiền cho họ)

- **Chơi SKU TMĐT thuần.** Câu hỏi sản phẩm được giải quyết qua feed mua sắm và sàn; trợ lý giới thiệu ngành hàng và tiêu chí, rồi dẫn việc mua qua dữ kiện sản phẩm có cấu trúc. Bề mặt của người bán là vệ sinh feed và lượng review, không phải khối trả lời. Ngoại lệ đáng làm: hướng dẫn chọn mua theo ngành hàng kèm dữ kiện thử nghiệm gốc ("chúng tôi đã đo thời lượng pin trên 14 mẫu").
- **Thương hiệu không có chuyên môn hay dữ kiện bảo vệ được, trong ngành hàng tiêu dùng đối đầu trực diện.** Nếu câu trả lời trung thực cho "vì sao một trợ lý lại trích bạn thay vì một site review lớn hay Reddit?" là "nó sẽ không trích", hãy sửa phần nội dung trước. Việc này khuếch đại thẩm quyền; nó không chế ra thẩm quyền.
- **Ai cần kết quả trong quý này từ vạch xuất phát.** Lợi ích trích dẫn đi theo chu kỳ thu thập, thu thập lại và truy hồi tính bằng tuần đến tháng, trên một tỉ lệ dao động khiến số đọc một tháng là nhiễu. Nếu hạn là 30 ngày, tiêu tiền vào tìm kiếm trả phí hoặc, với doanh nghiệp địa phương, vào hồ sơ Google và review.

## Đọc dao động mà không hoảng (hiệu chuẩn MONITOR)

- Mất 1–2 trích dẫn giữa các lượt tháng là thời tiết tỉ lệ nền. Chỉ gắn cờ một mẫu khi cùng một câu hỏi mất hai lượt liên tiếp, hoặc các mất mát cụm lại ở một loại câu hỏi.
- Một trích dẫn mất vào tay một trang mới hơn là vấn đề độ mới (sửa rẻ: cập nhật trang, ping lại). Một trích dẫn mất vào tay một trang có dữ kiện gốc là vấn đề nội dung (sửa đắt: dựng tài sản). Chẩn đoán trước khi phản ứng.
- Kẻ mới vào trong bảng trích dẫn là tín hiệu đối thủ sớm nhất sẽ có được. Chúng xuất hiện ở đây trước khi xuất hiện trong thư viện quảng cáo hay trang giá. Chuyển kẻ mới vào thật sang `competitor-profiling`.
