# Sự kiện nền tảng AI — BẢN CHỤP TĨNH

> **Bản chụp tĩnh tại thời điểm thích nghi: 2026-11-24.** Nguồn: hai file sự kiện của tác giả bộ skill gốc — `aeo-facts.md` (ngày kiểm chứng gần nhất của tác giả: 2026-09-02, kèm một lượt nghiên cứu tháng 6/2026) và `local-ai-facts.md` (ngày kiểm chứng gần nhất của tác giả: 2026-11-13). Toàn bộ con số dưới đây là **số của tác giả trích từ các nghiên cứu thị trường Mỹ, CHƯA ĐƯỢC KIỂM CHỨNG ĐỘC LẬP** — không khẳng định chúng đúng, và không con số nào là chuẩn cho thị trường Việt Nam. File này **không tự làm mới**: cập nhật là một lượt riêng có duyệt, đối chiếu nguồn chính thức (tài liệu của Google/OpenAI, nghiên cứu gốc). Trước một quyết định thật tốn tiền, kiểm chứng lại con số định dùng từ nguồn chính thức tại thời điểm đó.

Đọc file này ở đầu mọi chế độ của `ai-search`, trước khi dùng bất cứ con số nào. Quan sát riêng của từng thương hiệu (thương hiệu thắng câu hỏi nào, nguồn nào được trích trong ngành của nó) ghi vào file ghi chép của dự án, không ghi vào đây.

## Thực tế lưu lượng (bối cảnh Mỹ, số của tác giả)

- Các bề mặt AI trả lời phần lớn câu hỏi thông tin: Google AI Overviews hơn 2,5 tỷ người dùng/tháng và AI Mode 1 tỷ (Google I/O, tháng 5/2026; hai bề mặt nay chạy như một trải nghiệm hợp nhất); ChatGPT ở mức 900 triệu người dùng/tuần được xác nhận tháng 2/2026, ChatGPT Search ước 250–500 triệu truy vấn/tuần.
- 68% lượt tìm kiếm Google ở Mỹ kết thúc không có cú nhấp nào trong tháng 1–4/2026 (dữ kiện panel web). AI Overviews xuất hiện trên hơn 20% lượt tìm kiếm và cắt tỉ lệ nhấp khoảng 60% khi hiện diện; AI Mode giới thiệu ra ngoài chỉ trên 1,6–2,5% truy vấn so với 17–19% của kết quả cổ điển.
- Sự kiện bù lại: **khách đến từ AI chuyển đổi cao hơn rõ rệt** so với khách organic cổ điển, gấp 4–5 lần trong các mẫu 2026 lớn hơn (định nghĩa chuyển đổi khác nhau giữa các nghiên cứu, và khách từ AI vẫn chỉ ~1% số phiên). Câu trả lời đã sàng lọc họ trước. Ít nhấp hơn, nhấp tốt hơn. Đây là lý do đích đúng là "trở thành thẩm quyền được trích", không phải giành lại lượng nhấp thô.

## Động lực trích dẫn (đã đo, mạnh nhất trước — theo tác giả)

1. **Vị trí trả lời trước:** 44% trích dẫn của ChatGPT đến từ 30% đầu của trang (18.000 trích dẫn đã kiểm chứng, tháng 2/2026). Một câu trả lời tự đứng được ngay dưới tiêu đề khớp là thứ được nhấc đi. Google nói trang không cần bị chặt thành mảnh, và điều đó đúng: một đoạn sạch cho mỗi tiêu đề là đủ. Các hệ AI trích *đoạn*, không trích *trang*.
2. **Dữ kiện gốc của chính mình và một góc nhìn riêng:** hướng dẫn tháng 5/2026 của Google gọi nội dung "không phải hàng hoá phổ thông" (non-commodity) là thứ các tính năng AI đưa lên. Một con số do mình tạo ra thắng mười con số gom về; các đoạn được trích nêu tên thực thể ngay lần nhắc đầu tiên ở 96% trường hợp và mang mật độ danh từ riêng gấp 2–3 lần văn thường.
3. **Độ mới:** các đoạn được trích có ngày tháng 2025–26 nhìn thấy được ở 80% trường hợp so với 53% ở các đoạn không được trích; trang không làm mới theo quý có khả năng mất trích dẫn cao gấp ~3 lần. Trang cũ bị xoay ra ngoài.
4. **Thực thể rõ ràng:** gọi tên sản phẩm, công ty, con người nhất quán và không mơ hồ. Engine trích cái nó tự tin quy thuộc được.
5. **Dữ kiện có cấu trúc (schema):** hiện diện trên ~53% trang được AI trích, nhưng một kiểm tra đối chứng ghép cặp trên 1.885 trang đã thêm JSON-LD (8/2025–3/2026) cho thấy không có lực nâng trích dẫn trên ChatGPT hay AI Mode và giảm nhẹ trên AI Overviews. Google: "không có markup schema.org đặc biệt nào cần thêm" cho các tính năng AI. Giữ schema cho kết quả giàu (rich results) và quy thuộc thực thể; không bao giờ bán nó như đòn bẩy trích dẫn.

## Các nghiên cứu có kiểm soát nói gì (theo tác giả)

- **Hạng nằm ở thượng nguồn trên Google.** Một nghiên cứu kiểm soát theo hạng (SSRN, 2026) thấy kết quả organic đứng đầu được trích cho khoảng 43% truy vấn, rơi xuống khoảng 5% ở vị trí 7, và schema phổ thông cùng độ giàu thực thể không có tác dụng khi đã giữ hạng không đổi. Phần lớn "yếu tố xếp hạng AI" dạng tương quan thực ra là hạng ngụy trang.
- **Thí nghiệm có kiểm soát duy nhất** (nghiên cứu tối ưu engine sinh văn của Princeton) thấy việc thêm câu trích từ người có tên, thống kê và nguồn được trích làm tăng hiện diện trong câu trả lời sinh ra khoảng 30–40%, trong khi nhồi từ khoá không làm được gì hoặc gây hại.
- **Được nhắc tên thắng liên kết, ở mức tương quan.** Số lần thương hiệu được nhắc trên web tương quan với hiện diện AI mạnh gấp khoảng ba lần backlink (Ahrefs, 2025). Đó là tương quan mà hạng giải thích một phần, không phải đòn bẩy đã được chứng minh độc lập.

## Tập trung và dao động (vì sao theo dõi mới là sản phẩm)

- Đầu bảng tập trung tàn khốc: qua các nghiên cứu 2026 lớn, khoảng 15 tên miền đứng đầu chiếm chừng hai phần ba trích dẫn, và riêng Wikipedia là ~48% thị phần nguồn top 10 của ChatGPT. Chỉ ~12% URL được AI trích cũng nằm trong top 10 organic của Google.
- Nhưng trích dẫn là thuê, không phải sở hữu: chỉ ~11% URL được trích còn tồn tại qua cửa sổ 28 ngày (1.127 URL, năm engine, ba đợt, tháng 7/2026), và các lượt chạy lặp lại của cùng một câu hỏi ChatGPT chỉ chia sẻ ~21% nguồn (~31% trên AI Overviews). Một bản kiểm tra đơn lẻ là ảnh chụp, và bất cứ nhà cung cấp nào bán một "điểm hiện diện AI" một lần là đang bán một bức ảnh thời tiết.
- **Reddit là con số theo từng engine, không phải một con số.** Tháng 1/2026: ~24% trích dẫn của Perplexity, ~5% trên ChatGPT, ~0,1% trên Gemini, và là nguồn xã hội lớn nhất trong AI Overviews. Sau đó, trong tuần 14/8/2026, thị phần Reddit trong trích dẫn ChatGPT Search rơi từ ~3,8% xuống ~0,5%. Một chủ đề Reddit được trích cho câu hỏi tiền của mình vẫn là kẻ đương nhiệm đánh bật được (khớp độ trực tiếp của nó, thắng nó bằng thẩm quyền dữ kiện) và là nơi đáng tham gia thật — không bao giờ thao túng giả dạng. Kiểm tra engine nào trích nó trước khi xây quanh nó.

## Tình trạng schema (cái gì đã chết, cái gì còn)

- **Rich results HowTo: BỊ GOOGLE GỠ tháng 9/2023.** Không bao giờ sinh JSON-LD HowTo; công cụ hay tài liệu nào còn khuyên nó là đã cũ 3 năm (một dấu hiệu nhận diện hàng rởm hữu ích).
- **Rich results FAQ: BỊ GỠ cho mọi site ngày 7/5/2026** (trước đó từ 8/2023 chỉ còn cho site chính phủ/y tế; tài liệu bị xoá tháng 6/2026). JSON-LD FAQ không kiếm được rich result ở đâu nữa; giá trị còn lại của nó là cấu trúc hỏi–đáp sạch mà các hệ AI nhấc được. Giữ nó chỉ vì lý do đó, và nói trung thực như vậy.
- **Schema Article:** vẫn là nền. Thuộc tính `keywords` là trọng lượng chết, bỏ đi.
- **Schema Organization / Person kèm `sameAs`:** vẫn là cách engine xác định AI đứng sau một trang, nuôi độ rõ thực thể và E-E-A-T (tín hiệu kinh nghiệm–chuyên môn–thẩm quyền–tin cậy). Hướng dẫn của Google nói rõ không markup nào là bắt buộc cho tính năng AI, nên trình bày nó là vệ sinh quy thuộc, không phải đòn bẩy AI.
- **Chính sách spam áp dụng cho câu trả lời AI** (Google, tháng 5/2026): một trang là spam trong mười link xanh thì cũng là spam trong AI Overviews/AI Mode.

## Đường lập chỉ mục

- **IndexNow chạm tới Bing và Copilot; nó không còn là làn của ChatGPT.** Nghiên cứu tháng 8/2026 cho thấy ChatGPT truy hồi từ chỉ mục và bộ nhớ đệm trang riêng của OpenAI (chồng lấp ~1,5% với top 20 của Bing). Tiếp tục ping khi đăng/cập nhật (`https://api.indexnow.org/indexnow?url=<url>&key=<key>`, file khoá đặt ở gốc site) — gần như miễn phí cho Bing/Copilot. Điều kiện tiên quyết của ChatGPT là OAI-SearchBot và GPTBot được phép trong robots.txt và nội dung lõi nằm trong HTML do máy chủ trả về. Google bỏ qua IndexNow hoàn toàn.
- **llms.txt:** một chỉ mục markdown chọn lọc ở gốc site (tên site, đoạn tóm tắt dạng trích dẫn khối, các mục liên kết kèm mô tả một dòng). Google tuyên bố (tháng 6/2026) nó không cần cho Google Search và không có tác dụng xếp hạng; chưa engine nào xác nhận thưởng cho nó. Chỉ làm khi chi phí gần như bằng không, không bao giờ thổi phồng.
- **Báo cáo hiệu năng AI sinh văn của Search Console** cho thấy lượt hiển thị từ AI Overviews/AI Mode — mốc nền của chính chủ site trước mọi công cụ theo dõi bên thứ ba.

## Bề mặt địa phương (từ file sự kiện địa phương của tác giả)

Nhãn của tác giả: **Đã xác nhận** = Google nói vậy. **Đã quan sát** = người làm nghề hoặc kiểm tra độc lập ghi lại, Google chưa xác nhận. Trình bày mục Đã quan sát như quan sát, không như sự thật.

- **Ask Maps (Google Maps kèm Gemini). Đã xác nhận:** ra mắt 12/3/2026, đang triển khai ở **Mỹ và Ấn Độ** trên Android và iOS. Nó thay thế mục hỏi–đáp cũ trên hồ sơ doanh nghiệp: khách hỏi trong Maps và nhận câu trả lời AI dựng từ thông tin của doanh nghiệp và các review liên quan; chủ doanh nghiệp không còn tự gieo câu hỏi được. Hệ quả thực tế: đòn bẩy là hồ sơ Google (hạng mục, dịch vụ, mô tả, giờ), phần chữ của review khách viết, và site của doanh nghiệp. **Với Việt Nam: tính năng này chưa có mặt theo file sự kiện — không đưa vào kế hoạch thu thập hay đề xuất cho doanh nghiệp VN.**
- **Đã quan sát (kiểm tra độc lập, một thị trường, tháng 4/2026):** với truy vấn thợ ống nước, thợ điện, điều hoà, Ask Maps trả một tập doanh nghiệp gọn, khoảng 3–5 cho mỗi truy vấn, và dành phần lớn câu trả lời cho lý do từng nơi phù hợp khi câu hỏi càng dạng trò chuyện. Chỉ mang tính định hướng.
- **Google Search. Đã quan sát (17/9/2026, triển khai chưa xác nhận):** panel kiến thức địa phương mang nhãn "AI Overview" với nút "Hiện thêm" mở ra khung trò chuyện kiểu AI Mode. Nếu nó triển khai rộng, mô tả đầu tiên người tìm đọc là văn sinh ra từ hồ sơ, review và site.
- **Đã xác nhận:** các tính năng AI của Google tuân theo cùng chính sách spam như kết quả web. Trang mồi theo thị trấn (doorway) và review giả không an toàn hơn trong câu trả lời AI so với trong mười link xanh.
- **Trợ lý ngoài Google:** ChatGPT, Perplexity và Gemini trả lời câu hỏi "dịch vụ nào tốt nhất ở <thành phố>" bằng cách truy hồi trang, danh bạ, site review và list. Nguồn mỗi engine dựa vào khác nhau và dịch chuyển theo tháng. Cách xử lý vị trí khác nhau theo engine và theo việc người dùng có đăng nhập hay không: ghi thành phố vào mọi câu hỏi thay vì dựa vào phỏng đoán của engine, và ghi lại cài đặt vị trí khi thu bằng tay.
- **Nhắn tin từ hồ sơ. Đã xác nhận (tháng 11/2026, theo tác giả):** Google Maps hiện nút Nhắn tin cạnh nút Gọi trên Android và iOS, dẫn về kênh đã liên kết. Một câu trả lời AI gửi khách tới hồ sơ sẽ uổng phí nếu không ai trả lời tin nhắn. Ở VN, kênh liên kết thực tế là Zalo/Messenger — nguyên tắc giữ nguyên: bề mặt AI chỉ có giá trị khi kênh liên hệ phía sau có người trực.
