# Định giá bằng đo lường — bản rút gọn

Tài liệu dùng ở Pha 4 của skill `niche-to-offer`, cho trường hợp **chưa biết khoảng giá** thị trường chấp nhận. Thay vì đoán giá, dùng hai phương pháp nghiên cứu giá chuẩn để đo: Van Westendorp tìm *khoảng* giá chấp nhận được, Gabor–Granger chọn *điểm* giá trong khoảng đó. Đây là nhóm phương pháp gói gốc không có (gói chỉ có tâm lý giá) và là chuẩn thể chế lâu năm, được tích hợp sẵn trong các nền tảng khảo sát lớn như Qualtrics, SurveyMonkey, Conjointly.

## 1. Van Westendorp — Price Sensitivity Meter (đồng hồ đo độ nhạy giá)

Phương pháp của nhà kinh tế Hà Lan Peter van Westendorp, trình bày tại ESOMAR Congress năm 1976. Người trả lời tự nêu giá (không bị đưa sẵn mức nào), qua đúng **4 câu hỏi** về cùng một sản phẩm đã được mô tả rõ:

1. Ở mức giá nào sản phẩm này **rẻ đến mức bạn nghi ngờ chất lượng** của nó? (quá rẻ)
2. Ở mức giá nào sản phẩm này là **một món hời** — rất đáng tiền? (hời)
3. Ở mức giá nào sản phẩm này **bắt đầu thấy đắt**, nhưng bạn vẫn cân nhắc? (bắt đầu đắt)
4. Ở mức giá nào sản phẩm này **đắt đến mức bạn không cân nhắc nữa**? (quá đắt)

### Cách đọc kết quả

Cộng dồn câu trả lời của mọi người thành **4 đường cong theo giá** (với mỗi mức giá: tỉ lệ người cho rằng giá đó thuộc mỗi loại trên), rồi đọc các **điểm giao nhau**:

- Giao của đường "quá rẻ" và đường "bắt đầu đắt" → **điểm rẻ biên** (Point of Marginal Cheapness): dưới điểm này, nghi ngờ chất lượng bắt đầu lấn át cảm giác hời.
- Giao của đường "quá đắt" và đường "hời" → **điểm đắt biên** (Point of Marginal Expensiveness): trên điểm này, gần như không còn ai thấy đáng tiền.
- Khoảng giữa hai điểm trên là **khoảng giá chấp nhận được** (acceptable price range).
- Giao của đường "quá rẻ" và đường "quá đắt" → **điểm giá tối ưu** (Optimal Price Point) theo nghĩa tại đó số người phản đối vì quá rẻ bằng số người phản đối vì quá đắt.
- Giao của đường "hời" và đường "bắt đầu đắt" → **điểm giá trung dung** (Indifference Price Point), thường gần mức giá thị trường đang thịnh hành trong đầu khách.

Điểm thực dụng quan trọng: đường "quá rẻ" cho biết **sàn chất lượng cảm nhận** — định giá dưới điểm rẻ biên không làm khách vui hơn mà làm họ nghi ngờ, đặc biệt với sản phẩm định vị cao cấp.

### Cỡ mẫu tham khảo

Hướng dẫn của các nhà cung cấp khảo sát thường đặt mục tiêu **100–200 câu trả lời hoàn chỉnh cho mỗi phân khúc khách**; dưới mức đó các đường cong nhiễu nhanh và điểm giao chạy lung tung giữa các lần đo. Nếu chỉ có vài chục câu trả lời, kết quả chỉ dùng như tín hiệu định hướng thô và phải ghi rõ giới hạn này khi đưa vào brief.

## 2. Gabor–Granger — đường cầu từ câu hỏi mua/không

Phương pháp của André Gabor và Clive Granger (Đại học Nottingham, thập niên 1960). Người nghiên cứu **đưa ra sẵn các mức giá ứng viên**; mỗi người trả lời được hỏi tại một mức giá (hoặc lần lượt vài mức theo logic rẽ nhánh): "Ở giá này, bạn có mua không?" hoặc thang khả năng mua.

Từ tỉ lệ đồng ý mua tại từng mức giá, dựng **đường cầu** (demand curve — quan hệ giữa giá và tỉ lệ người mua), rồi tính **doanh thu kỳ vọng trên mỗi người = giá × tỉ lệ mua** tại từng mức; mức giá làm tích này lớn nhất là mức tối đa hoá doanh thu trong tập đã thử. Nếu biết chi phí đơn vị, thay doanh thu bằng lợi nhuận trên mỗi người để tìm mức tối đa hoá lợi nhuận.

Giới hạn cấu trúc: phương pháp này **chỉ chọn được trong số các mức giá đã đem hỏi** — nó không phát hiện được khoảng giá, và mức tối ưu nằm ở biên của dải đã thử là dấu hiệu phải mở rộng dải và hỏi lại.

## 3. Khi nào dùng cái nào

| Tình huống | Dùng |
|---|---|
| Sản phẩm mới, chưa biết giá nên nằm vùng nào, chưa có mức giá ứng viên | **Van Westendorp trước** — nó không cần neo giá có sẵn |
| Đã có 3–10 mức giá ứng viên cụ thể, có mục tiêu doanh thu hoặc biên lợi nhuận | **Gabor–Granger** |
| Giá hoàn toàn mở và cần chốt một con số | **Chạy cả hai theo thứ tự**: Van Westendorp tìm khoảng, Gabor–Granger chọn điểm trong khoảng |
| Đã có giá đối thủ và giá sàn dồi dào từ Pha 1/Pha 3 của chuỗi | Có thể không cần khảo sát; dùng hai phương pháp này để kiểm lại khi giá định chốt nằm ngoài hẳn khoảng thị trường |

Cả hai phương pháp đều **không tính yếu tố đối thủ** trong chính phép đo — khoảng giá đo được phải luôn đặt cạnh bảng giá đối thủ trong brief trước khi chốt.

## 4. Giới hạn bắt buộc phải nhớ

- Cả hai đều đo **ý định khai báo** (stated intent — điều người ta nói khi được hỏi), **không phải hành vi mua thật**. Người trả lời khảo sát giá có hệ thống lệch so với lúc rút tiền thật; kết quả là đầu vào để quyết giá thử, không phải bảo chứng doanh thu.
- Vì vậy, giá chốt từ đo lường vẫn nên được kiểm lại bằng hành vi khi có thể: bán thử ở giá đã chốt (một pretotype dạng fake door có trang giá thật là cách rẻ nhất) và đối chiếu tỉ lệ mua thật với đường cầu đã đo.
- Câu trả lời nhạy với cách mô tả sản phẩm trước 4 câu hỏi: mô tả thiếu tính năng lõi thì khoảng giá đo được sẽ thấp giả tạo. Mô tả dùng trong khảo sát phải khớp offer thật ở Pha 4.
- Van Westendorp cho khoảng và điểm "tối ưu" theo cảm nhận, nhưng **không cho biết có bao nhiêu người sẽ mua** ở điểm đó — đó là việc của Gabor–Granger.

## Điểm agent hay đoán sai (riêng cho tài liệu này)

- Dùng Gabor–Granger khi chưa có mức giá ứng viên nào hợp lý, rồi coi mức "tối ưu" ở biên dải đã thử là kết luận.
- Đọc kết quả Van Westendorp từ vài chục câu trả lời như thể đó là khoảng giá đã đo chắc chắn, không ghi cỡ mẫu và giới hạn vào brief.
- Coi điểm giá tối ưu từ khảo sát là giá bán chắc thắng, bỏ qua bước đối chiếu giá đối thủ và kiểm lại bằng hành vi mua thật.
