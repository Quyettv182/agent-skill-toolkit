# Đọc dữ kiện địa phương mà không tự lừa mình

Nạp trước khi diễn giải bất cứ con số lượng tìm, Search Console, số ca việc hay số review nào trong `local-seo-plan`. Mỗi luật nêu tên sai lầm nó ngăn. Các con số trong ví dụ là minh hoạ, không phải dữ kiện thật.

## Lượng tìm kiếm

### Giữ các panel địa lý tách nhau

Có bốn cách thường gặp để hỏi "bao nhiêu người tìm cái này ở đây", và chúng chồng lấp nhau:

| Panel | Đo cái gì | Dùng cho |
|---|---|---|
| Vùng đô thị / tỉnh thành lớn | Lượt tìm từ người ở trong vùng | Hoạch định ở cấp thị trường |
| Quận/huyện hoặc phường/xã | Lượt tìm từ người ở trong ranh giới đó | So các khu vực với nhau |
| Một tập hợp khu vực không chồng lấp | Tổng hành lang thật | Chỉ khi thật sự cần một con số gộp |
| Cụm chứa tên khu vực, tìm trên cả nước | Tần suất bất cứ ai ở bất cứ đâu gõ "sửa điều hoà hà đông" | Xem người ta có gõ tên khu vực vào câu tìm không |

Phường nằm trong quận, quận nằm trong thành phố: cộng ba con số là đếm cùng một lượt tìm ba lần. Panel cuối là panel bị đọc sai nhiều nhất: lượng tìm toàn quốc cho "sửa điều hoà hà đông" nói rằng người ta gõ cách diễn đạt đó, không nói có bao nhiêu người ở Long Biên cần thợ. Phần lớn người tìm dịch vụ địa phương gõ "[dịch vụ] gần đây" và để vị trí điện thoại làm phần còn lại.

### Không cộng các biến thể gần nhau

Công cụ từ khoá thường trả cùng một con số và cùng một chuỗi tháng cho các cách gõ mà Google coi là một ý định, ví dụ "sửa điều hoà gần đây" và "thợ sửa điều hoà gần đây". Đó là một họ bị quan sát hai lần. Khi khác biệt có ý nghĩa, tra từng dạng riêng, giữ một mã nhóm chung, bày chúng cạnh nhau, và dùng một đại diện hoặc giá trị lớn nhất của nhóm. Không bao giờ tạo tổng bằng cách cộng.

Khi kiểm chứng nhu cầu theo từng khu vực, gửi một cụm đại diện cho mỗi nhóm, không gửi mọi biến thể; chỉ gửi biến thể riêng khi khác biệt của chúng đổi một quyết định. Việc này giữ yêu cầu nhỏ và ngăn biến thể bị đọc thành các thị trường riêng.

### Tách bạch không-có-số, 0 và mức sàn

- **Không có ước lượng trả về** nghĩa là công cụ không có gì để báo cáo. Viết "không có ước lượng báo cáo được", không bao giờ viết 0.
- **0** nghĩa là công cụ trả về 0 cho kỳ và nơi đó.
- **Mức báo cáo thấp nhất** (thường là 10 trong dữ kiện địa phương) là sàn làm tròn, không phải mười người.

Một kế hoạch biến "không có số" thành 0 sẽ loại mất khu vực thật. Một kế hoạch đọc mức sàn thành số đếm sẽ hứa traffic chưa từng tồn tại.

Lỗi là trạng thái thứ tư. Một yêu cầu hết giờ hoặc thất bại thì không quan sát được gì: nó ở trạng thái **chưa biết**, không bao giờ là 0, và được nêu tên trong phần khoảng trống của kế hoạch. Trả lời "không có kết quả" thì khác: công cụ đã nhìn và không thấy gì — đó là 0 đã quan sát.

### CPC không phải độ khó

Giá mỗi lượt bấm (CPC) và trường "mức cạnh tranh" mô tả sàn đấu giá quảng cáo. CPC cao nói các lượt bấm có giá trị thương mại. Nó không nói gì về việc kết quả tự nhiên hay map pack khó thắng đến đâu. Độ khó tự nhiên đến từ việc đọc kết quả thật: ai đang xếp hạng, trang của họ mạnh cỡ nào, map pack có đầy doanh nghiệp gấp mười lần số review không.

### Đọc chuỗi theo tháng

Đừng để một tháng thành mốc nền. Điều hoà vọt trước và trong đợt nóng, chống thấm vọt mùa mưa, dọn nhà và sửa nhà vọt trước Tết, sửa xe vọt quanh các kỳ nghỉ dài. Giữ số theo tháng, đánh dấu đỉnh nhọn một tháng, và hỏi thời tiết hay mùa vụ giải thích thay đổi đó thế nào trước khi gọi nó là xu hướng.

## Search Console

- Nó cho thấy nhu cầu đã chạm tới site, không phải thị trường. Một khu vực không có lượt hiển thị nào có thể có đầy nhu cầu và đơn giản là chưa có trang.
- Dùng tổng theo truy vấn ở cấp property cho lượt bấm và hiển thị. Dùng các hàng trang × truy vấn để thấy trang nào thắng truy vấn nào và hai trang nào tranh cùng một truy vấn (tự ăn lẫn nhau — cannibalization).
- Không cộng lượt hiển thị trang × truy vấn qua các trang như thể mỗi cái là nhu cầu riêng.
- Truy vấn "gần đây" không mang khu vực tin cậy được. Không gán chúng cho khu vực.
- Bản xuất bị giới hạn ở các hàng đầu. Nói điều đó trong mốc dữ kiện ("5.000 hàng trang × truy vấn đầu, 1/1 đến 12/7").
- Lọc bỏ truy vấn thương hiệu đối thủ trước khi đọc tổng.
- Xếp mọi truy vấn vào đúng một xô, theo thứ tự cố định, để không gì bị đếm hai lần: thương hiệu → gần đây → khu vực + dịch vụ → thông tin → chỉ dịch vụ. Xô đầu tiên khớp là xô thắng.
- Vị trí trung bình trên nhiều truy vấn phải trọng số theo lượt hiển thị (tổng của vị trí × hiển thị, chia tổng hiển thị). Trung bình thường để một truy vấn ba lượt hiển thị lay chuyển con số ngang một truy vấn ba nghìn lượt.

## Sổ việc và hoá đơn

- Lọc về việc đã thu tiền, rồi đọc từng hồ sơ ứng viên. Trường có cấu trúc (loại thiết bị, loại việc) thường sai; ghi chú thường đúng.
- Gộp trùng trước khi đếm: cùng khách, cùng địa chỉ hoặc cùng thiết bị, ngày gần nhau, báo giá rồi hoá đơn, lần quay lại bảo hành/sửa tiếp.
- Đã thu tiền không có nghĩa việc đã thành công. Dùng "hồ sơ ca đã thu tiền" trừ khi ghi chú hoặc review xác nhận kết quả.
- Báo giá, lead và dòng điều phối không phải năng lực.

## Review

Review là bằng chứng kết quả mạnh nhất khi chúng nêu được việc, vấn đề, nơi chốn và kết quả ("thay điều hoà ở Long Biên ngay chiều hôm đó"). Trích nguyên văn kèm ngày tháng. Chúng không bao giờ liệt kê mọi ca đã làm, nên thiếu một review không phải bằng chứng việc không xảy ra. (Vận hành hệ review — xin, trả lời, chẩn đoán nghẽn — thuộc `google-business-profile`; ở đây review chỉ đóng vai bằng chứng.)

## Nhật ký liên hệ (tin nhắn Page/Zalo, cuộc gọi)

Liên hệ là hồ sơ tốt nhất về khách hỏi gì và việc thắng/thua vì sao. Chúng chỉ đếm được thành nhu cầu định lượng khi phần lớn liên hệ được ghi và phân loại. Một đống bản ghi chưa phân loại là một mẫu, và bộ đếm "đã xử lý" có thể gồm cả những liên hệ bị bỏ qua vì không có nội dung. Kiểm tra con số thật sự đếm cái gì trước khi trích nó.

## Map pack và kết quả tự nhiên

- Ghi truy vấn, ngày, vị trí và thiết bị cho mọi lần kiểm tra.
- Một kết quả kiểm tra từ sai nơi là bằng chứng dán nhãn sai, không phải phát hiện.
- Cái không quan sát được là "chưa quan sát được", không bao giờ là "không xếp hạng".
- Kết quả động theo ngày. Coi một lần kiểm tra là một mẫu và kiểm tra lại trước khi trích nó cho chủ doanh nghiệp trong quyết định tốn tiền.
