---
name: "seo-content"
description: "Thực thi nội dung SEO ở cấp một bài và một cụm chủ đề: nhận brief/từ khoá (thường từ chiến lược hub của growth-hub), lập bản đồ chủ đề và bản đồ phủ câu hỏi kèm hợp đồng lời hứa, đọc thực tế trang kết quả và bề mặt trả lời AI, rồi viết bài thắng cả hai bảng — có hạng trên Google và được các hệ AI trích dẫn — với kỷ luật bằng chứng (số liệu phải có nguồn, trải nghiệm phải là thật) và khâu soi dấu hiệu văn AI tiếng Việt. Dùng khi cần viết bài SEO từ một brief hoặc từ khoá, lập kế hoạch chủ đề cho blog/hub, hoặc làm mới một bài đã đăng đang mất hạng/mất trích dẫn"
---
# Thực thi SEO — từ brief đến bài thắng hai bảng

> **Credits:** boringmarketer/boring-marketing-skills — skill `keyword-research` + skill `seo-content` · MIT

Phần lớn câu hỏi tra thông tin giờ được một bề mặt AI trả lời trước khi ai bấm vào kết quả nào. Việc của skill này không còn là "lên hạng 1" mà là: **trở thành nguồn mà câu trả lời AI được dựng từ đó, và chuyển đổi phần traffic nhỏ hơn nhưng đã được sàng lọc tốt hơn vẫn còn bấm vào.** Skill này là người *thực thi*: nhận brief/từ khoá, lập bản đồ phủ câu hỏi, đọc thực tế bề mặt tìm kiếm, viết bài thắng cả hai bảng — hạng Google và trích dẫn AI — và làm mới bài cũ theo chênh lệch (diff) của cả hai bề mặt. Thành công đo bằng ba thứ cùng nhau: vị trí cho truy vấn mục tiêu, sự hiện diện trong trích dẫn của bề mặt AI, và chuyển đổi từ trang. Một bài hạng 3 mà giữ được trích dẫn AI thắng một bài hạng 1 không được trích.

Thuật ngữ dùng trong skill, giải thích lần đầu:

- **SERP:** trang kết quả tìm kiếm Google cho một truy vấn.
- **PAA (People Also Ask):** khối "Mọi người cũng hỏi" trên SERP — các câu hỏi liên quan Google tự hiển thị; đây là nhu cầu thật đã quan sát được, không phải câu hỏi agent tự nghĩ.
- **AI Overview / bề mặt AI:** khối trả lời do AI sinh ở đầu SERP và các hệ hỏi-đáp như ChatGPT, Perplexity, Gemini — nơi câu trả lời được tổng hợp kèm nguồn trích dẫn.
- **GEO/AEO:** tối ưu để được bề mặt AI nhắc tên và trích dẫn (khác SEO cổ điển là tối ưu để có hạng và lượt bấm).
- **Bản đồ chủ đề (topic map):** cách tổ chức nhu cầu tìm kiếm theo *họ chủ đề* — mỗi họ là một câu hỏi kinh doanh — thay vì danh sách hàng nghìn từ khoá rời rạc.
- **Bản đồ phủ câu hỏi (coverage map):** lõi của một brief: mọi câu hỏi thật đã quan sát, hình dạng đáp án cho từng câu, khoảng trống nằm ở đâu và vì sao, kèm hợp đồng lời hứa.
- **Hợp đồng lời hứa (claim contract):** ba danh sách trong brief — bài *được nói gì*, *không được nói gì*, và *phải kiểm chứng trước khi nói*. Bản thảo không bao giờ vượt hợp đồng.
- **Trang trục / trang vệ tinh (hub/spoke):** trang trục giữ chủ đề lớn của một họ; các trang vệ tinh trả lời từng cụm câu hỏi hẹp và liên kết về trang trục.
- **Khoảng với tới (striking distance):** truy vấn mà một trang sẵn có đã ở vị trí 8–30 — Google đã "nửa thích" trang đó, sửa nó thường thắng nhanh hơn viết bài mới.
- **Rủi ro zero-click:** mức độ một truy vấn bị bề mặt AI trả lời trọn vẹn ngay trên SERP khiến lượt bấm gần như không còn.

## Khi nào dùng (When to Use)

- Người dùng cần thực thi nội dung SEO ở cấp một bài hoặc một cụm chủ đề: đã có brief/từ khoá (thường từ chiến lược hub của `growth-hub`) và cần bài viết thắng cả hai bảng — có hạng trên Google và được các hệ AI trích dẫn.
- Người dùng cần lập bản đồ chủ đề và bản đồ phủ câu hỏi kèm hợp đồng lời hứa, hoặc đọc thực tế trang kết quả và bề mặt trả lời AI trước khi viết.


## Ranh giới — đọc trước

| Skill | Câu hỏi của nó | Quan hệ với skill này |
|---|---|---|
| `growth-hub` | Chiến lược hub: làm generator/công cụ nào, nhân trang theo mẫu nào, dữ liệu độc quyền ở đâu | **Chủ chiến lược.** Skill này *nhận* quyết định từ đó (xem mục dưới), không tự quyết chiến lược hub |
| `site-audit` | Crawler có thấy, đọc và xếp hạng được trang không (kỹ thuật) | Kề, không trùng: bài viết tốt trên trang crawler không đọc được thì vẫn thua — lỗi kỹ thuật phát hiện khi thực thi được ghi lại và trỏ sang đó |
| `ai-search` | Đo và theo dõi toàn cục việc AI nhắc/trích doanh nghiệp (gồm chế độ MONITOR định kỳ) | Skill này chỉ chụp bề mặt AI *cho bài đang viết/làm mới*; bức tranh toàn cục và việc theo dõi định kỳ thuộc `ai-search` |
| `direct-response-copy` | Copy bán hàng cho trang bán/offer | Trang thương mại thuần (trang giá, trang sản phẩm) thuộc nó; skill này viết bài thông tin/so sánh/hướng dẫn và trang trục |
| `brand-voice` | Hồ sơ giọng thương hiệu + danh sách dấu hiệu văn AI tiếng Việt | Skill này đọc hồ sơ giọng khi viết, và khâu làm-người trỏ sang danh sách của nó (Pha 4) |
| `offers` (Bước 8) | Cổng kiểm chứng lời hứa (claim gate) có thẩm quyền cho mọi chữ sắp đăng | Hợp đồng lời hứa trong brief là claim gate *áp tại điểm viết bài*; khi mâu thuẫn, Bước 8 của `offers` thắng |
| `content-atomizer` | Băm một tư liệu gốc thành nội dung nhiều kênh | Bài SEO hoàn chỉnh là một *tư liệu gốc* tốt để băm tiếp; việc băm thuộc skill đó |
| `local-seo-plan` | Dịch vụ × khu vực nào được cấp trang (chống trang mồi) | Quyết định cấp trang khu vực thuộc nó; skill này chỉ viết nội dung quanh các trang đó (hướng dẫn, chi phí, triệu chứng) |

## Đầu vào chiến lược từ `growth-hub` — cách nối

Skill này không tự quyết: hub làm generator nào, mẫu trang nào được nhân, bộ dữ liệu nào là hào. Các quyết định đó đến từ `growth-hub` (hoặc từ file bối cảnh sản phẩm của `product-marketing` khi không phải bài cho hub). Đầu vào nhận được gồm: họ chủ đề/generator đã được chốt NOW, mẫu trang và bộ dữ liệu đi kèm, góc định vị đã chọn, và đích của trang (lượt dùng, lead, hay đường vào sản phẩm lõi).

Việc của skill này với đầu vào đó: biến quyết định chiến lược thành **bản đồ chủ đề + brief có bản đồ phủ câu hỏi** cho các trang nội dung quanh generator (bài hướng dẫn, bài so sánh, trang trục của cụm), rồi viết các bài đó. Khi bằng chứng ở Pha 0–1 cho thấy một họ không có nhu cầu thật hoặc không thắng được, skill này *báo ngược lên* kèm bằng chứng để tầng chiến lược quyết lại — không tự ý đổi chiến lược, cũng không viết bài cho một họ đã biết là không có khoảng trắng.

Khi không có hub (blog hoặc thương hiệu không gắn với hub): đầu vào chiến lược rút gọn thành file bối cảnh sản phẩm + mục tiêu của đợt nội dung, và Pha 0 chạy đầy đủ như một kế hoạch chủ đề độc lập.

## Chế độ chạy

- **Tạo mới** (mặc định): từ khoá/brief → bài sẵn sàng đăng. Nếu đã có brief cho từ khoá này (từ một lượt Pha 0 trước), nạp brief và không nghiên cứu lại phần nó đã chốt. Kiểm tra luôn xem bài đã tồn tại chưa trước khi tạo — không bao giờ ghi đè lặng lẽ.
- **Làm mới (Refresh):** bài đã đăng/tồn tại. Đi thẳng tới mục Làm mới ở cuối: diff cả SERP lẫn tập trích dẫn AI so với ảnh chụp đã lưu, sửa *bản đang sống*, không viết lại từ brief gốc.
- **Nhanh:** người dùng dán brief và nói "viết luôn" — chạy Pha 1 và 1.5 lặng lẽ, giao bài, một dòng bước tiếp theo.

Đầu vào bắt buộc duy nhất: từ khoá mục tiêu hoặc brief. Phần còn lại (ý định tìm kiếm, loại nội dung, góc độc đáo, trải nghiệm/thông tin xác thực thật của chủ shop về chủ đề này) lấy từ brief, file bối cảnh, hoặc một vòng hỏi duy nhất. Trải nghiệm thật là đầu vào bắt buộc phải *xin*, không bao giờ được bịa — xem Pha 3.

## Nguồn dữ kiện — đường miễn phí là mặc định

Đường mặc định của bản thích nghi này là các nguồn miễn phí, không cần khoá: **Google Autocomplete tiếng Việt** (gợi ý thật người dùng gõ — phương pháp thăm dò ở Pha 0), **Search Console** của chính site (dữ kiện tốt nhất: truy vấn thật, trang đang ở khoảng với tới, nhu cầu chưa có trang đáp), **Google Keyword Planner** (khoảng lượng tìm theo vị trí, khi có tài khoản Ads), và việc đọc trực tiếp SERP + các trang đang xếp hạng bằng công cụ tìm/fetch sẵn có của agent. Nguồn trả phí (DataForSEO tra được dữ kiện VN, các công cụ lượng tìm khác) chỉ là *tuỳ chọn khi người dùng đã có sẵn hoặc đồng ý chi*: trước khi chạy bất kỳ lượt gọi tốn tiền nào phải nói rõ số lượt gọi và chi phí ước tính theo bảng giá hiện hành của nhà cung cấp để người dùng chọn độ sâu. Không có nguồn lượng tìm thì **không in con số lượng tìm nào** — dùng bằng chứng nhu cầu dạng khác (độ giàu của autocomplete, lượt hiển thị Search Console, mức đầu tư của đối thủ) và đánh dấu mọi ước lượng bằng `~`.

Ba trạng thái dữ kiện, không bao giờ gộp: một cụm từ mà nguồn trả "không có kết quả" là **quan sát được số 0** cho nơi và kỳ đó; một cụm từ *không xuất hiện* trong dữ kiện nguồn trả về là **chưa quan sát được** (không biết, không phải 0); một lượt gọi lỗi/hết giờ là **thất bại** — ghi lại, nêu trong phần khoảng trống của kế hoạch, không biến thành "không có nhu cầu". Không bao giờ trình bày kiến thức của model như nghiên cứu trực tiếp: ghi chú nguồn luôn nói rõ kế hoạch/bài viết dựa trên bao nhiêu trang đã đọc thật và vào ngày nào.

## Pha 0 — Bản đồ chủ đề và hàng đợi quyết định (rút gọn từ `keyword-research`)

Đơn vị của pha này là **chủ đề**, không phải từ khoá: từ khoá chỉ là bằng chứng một chủ đề có nhu cầu. Đầu ra là một hàng đợi quyết định ngắn — NOW / NEXT / HOLD / DROP — mà người khác bảo vệ được bằng bằng chứng, cộng brief cho họ được cam kết. Chi tiết đầy đủ (6 vòng gieo, thang sâu, 4 bài kiểm, bảng quyết định, cách dựng nước đi cho họ đã cam kết) ở `references/ban-do-chu-de-va-brief.md`; các luật không được phá:

- **Hai không gian truy vấn là ngang hàng ngay từ hạt giống đầu tiên:** nhu cầu gõ vào Google (autocomplete, Search Console) và *câu hỏi kiểu AI* — câu dài, đàm thoại mà người dùng hỏi ChatGPT/Perplexity/Gemini ("có nên mua X nếu tôi chỉ dùng ba lần một tháng không?"). Nhiều câu kiểu AI có lượng tìm Google gần 0 nhưng quyết định ai được AI giới thiệu. Không có con số thì ghi "đã quan sát cách hỏi, chưa có lượng" — không bịa số.
- **Thang sâu có cầu chì:** thăm dò rẻ cho *mọi* họ ứng viên trước (autocomplete + đối chiếu Search Console), chỉ đào sâu tối đa 5 họ hứa hẹn nhất, và chỉ dựng nước đi đầy đủ cho họ được cam kết. Nếu thấy mình sắp đọc trang kết quả cho mọi từ khoá, dừng lại — đó là cái ống hàng nghìn dòng mà phương pháp này tồn tại để thay thế.
- **Định vị định hình cách viết về một chủ đề, không quyết định nhắm chủ đề nào.** Thương hiệu định vị "chống agency" thì viết về "chiến lược marketing" bằng góc chống agency; nó không nhắm từ khoá "chống agency".
- **Trang sẵn có ở vị trí 8–30 là thắng lợi nhanh nhất:** sửa trang đang ở khoảng với tới xếp trên viết bài mới cùng giá trị.
- **Một họ có rủi ro zero-click CAO và không có đường vào trích dẫn thì rớt xuống HOLD bất kể lượng tìm** — đó là nội dung không ai bấm vào được. Ngược lại một họ khiêm tốn nhưng có đường trích dẫn rõ ràng thì leo lên, vì khách đến từ AI đã được câu trả lời sàng lọc trước.
- **Cam kết là quyết định của người dùng:** hàng đợi trình đúng một họ để cam kết kèm lưu ý mạnh nhất của nó, và chờ cái gật đầu cho đúng họ đó rồi mới dựng nước đi — không giả vờ mười chủ đề cùng bắt đầu bằng một cái lịch.

## Pha 1 — Thực tế SERP

Tìm từ khoá mục tiêu. Từ trang kết quả ghi lại: 5–7 URL organic đầu, các câu PAA **nguyên văn như kết quả trả về** (chúng đến dưới dạng dữ kiện, không có gì để bấm), và AI Overview có xuất hiện không. Chạy thêm 2–3 biến thể từ khoá để mở rộng bể câu hỏi.

Đọc đầy đủ từng trang trong top 5 của đối thủ (fan-out song song nếu có subagent) và lập **gói bằng chứng** cho mỗi trang — chỉ sự kiện, không ước lượng: số từ thật (đếm từ nội dung đã đọc, không đoán từ đoạn trích), bản đồ H2/H3 đầy đủ, loại schema đang dùng, ngày đăng và ngày cập nhật gần nhất, có khối trả lời-ngay dưới mỗi heading lớn không, số liệu/dữ kiện gốc họ trình bày (nguyên văn kèm nguồn họ ghi), danh tính và thông tin xác thực của tác giả, góc độc đáo của họ, và chỗ họ thiếu hoặc sai. Nếu công cụ đọc chỉ cho bản tóm tắt chứ không phải toàn trang, đánh dấu số từ và schema bằng `~` và nói rõ điều đó trong ghi chú nguồn. Nếu thật sự không đọc được trang nào: nói thẳng, đánh dấu mọi thứ `~`, và hỏi người dùng có tiếp tục bằng kiến thức chung (ghi chú nguồn khi đó phải ghi "cần kiểm chứng trước khi đăng") hay dừng.

**Phân tích khoảng trống** từ các gói bằng chứng: cái gì đang thiếu, cái gì đã cũ, cái gì chung chung — và *lợi thế của mình*: điều chủ shop nói được mà không trang đang hạng nào nói được (dữ kiện riêng, kinh nghiệm thật, con số tự đo). Không nói được lợi thế thì gắn cờ ngay tại đây: một bài tổng hợp lại các trang khác sẽ không có hạng và cũng không được trích.

## Pha 1.5 — Phân tích bề mặt AI

Pha này quyết định bài có kiếm được trích dẫn không — nửa điều kiện thắng. Chạy song song với việc đọc trang đối thủ ở Pha 1.

1. **Bắt AI Overview** cho truy vấn mục tiêu: nội dung trả lời và mọi nguồn được trích (URL + nó đỡ cho khẳng định nào). Không có AI Overview thì ghi lại: truy vấn vẫn phân giải về kết quả cổ điển, và nỗ lực Đường B (Pha 5) dịch từ "giật một trích dẫn" sang "vào trước khi trích dẫn xuất hiện".
2. **Chạy 2–3 biến thể cách hỏi kiểu chatbot:** câu hỏi như người ta hỏi trợ lý AI, không phải gõ Google ("X là gì" → "giải thích X như thể tôi đang cân nhắc mua cho đội nhỏ", "X có đáng tiền không"). Tìm từng biến thể; ghi lại câu trả lời và tập nguồn trích thay đổi ra sao — cách hỏi đàm thoại thường trích nguồn khác hẳn cách gõ từ khoá.
3. **Với mỗi nguồn được trích, ghi vì sao nó được trích:** khối trả lời trích xuất được? một số liệu gốc mà câu trả lời dẫn lại? độ tươi mới? ghi danh thực thể rõ ràng? chỉ là uy tín tên miền? Đối chiếu với các yếu tố thúc đẩy ở `references/su-kien-nen-tang.md` (bản chụp tĩnh — đọc nhãn của nó trước khi dùng).
4. **Ghi khoảng trống trích dẫn** cạnh khoảng trống SERP cổ điển vào file ghi chú làm việc của bài: bề mặt, trích dẫn hiện tại và lý do, biến thể cách hỏi, và khoảng trống dạng "một trang cần có gì mà chưa nguồn trích nào có".

Lưu tập trích dẫn vào trường `aio_citations` trong frontmatter của bài — chế độ Làm mới diff dựa vào nó.

## Pha 2 — Brief và cấu trúc: bản đồ phủ câu hỏi là lõi

Hợp nhất thành brief (hoặc làm giàu brief có sẵn từ Pha 0): từ khoá chính + phụ, ý định, loại nội dung, khán giả, góc độc đáo, các điểm chính, câu PAA, khoảng trống SERP, khoảng trống trích dẫn AI, đích liên kết nội bộ, lời kêu gọi hành động. Mẫu đầy đủ và ví dụ đã làm ở `references/ban-do-phu-cau-hoi.md`; các luật cứng:

- Mọi câu hỏi ghi **nguyên văn**, kèm nhãn nguồn (PAA, câu hỏi kiểu AI, autocomplete, Search Console); câu nào do mình suy ra thì ghi nhãn **suy ra (derived)** — không bao giờ đóng gói một suy luận thành câu hỏi thật.
- Mỗi câu hỏi có một **hình dạng đáp án** (trả lời trực tiếp, định nghĩa, danh sách, bảng, các bước, so sánh) — hình dạng quyết định khối nội dung mà máy trích xuất được.
- **Khoảng trống xếp trước**, mỗi khoảng trống kèm lý do đã quan sát: thương hiệu vắng mặt khỏi các câu trả lời đã kiểm; các nguồn được trích không thật sự trả lời câu hỏi; hoặc câu trả lời đang dựa vào một nguồn mỏng mà một trang tử tế có thể thay thế. Khoảng trống không chỉ ra được thì không phải khoảng trống.
- **Chuẩn độ sâu lấy từ những trang đang thắng đã đo thật** trên bề mặt mình nhắm (nguồn được trích cho bề mặt AI, top kết quả cho Google): số đáp án tự đứng được và số sự kiện cụ thể họ mang — không chỉ số từ.
- **Hợp đồng lời hứa gồm ba danh sách:** được nói (sự kiện tự mô tả mà doanh nghiệp đã xác nhận, theo đúng câu chữ đã duyệt), không được nói, và phải kiểm chứng trước (so sánh, con số, kết quả, lời chứng thực, thông tin xác thực, giá — khi nguồn duy nhất là copy marketing của chính doanh nghiệp). Một khẳng định nằm trên trang chủ là *ghi danh nguồn*, không phải bằng chứng. Đây là claim gate áp tại điểm viết; cơ chế cổng đầy đủ và có thẩm quyền là Bước 8 của `offers`.
- Nếu mọi câu hỏi đều đã được trả lời tốt và không có khoảng trống: **nói điều đó trước khi viết** — bài không có khoảng trắng thắng được, người dùng quyết định có đáng viết không.

**Cấu trúc theo thông tin, không theo độ dài.** Không có mục tiêu số từ. Liệt kê mọi câu hỏi và chủ đề con bài phải phủ, cho mỗi cái đúng không gian nó cần, rồi dừng. Mật độ thắng: cả SERP lẫn câu trả lời AI đều phạt bài dài rỗng. Bài phình 6.000 từ kiểu "cẩm nang tối thượng" giờ là gánh nặng, không phải hào. Độ dài là đầu ra, không phải đầu vào.

Thứ tự theo loại nội dung: bài trục/giải thích mở bằng đáp án trực tiếp rồi đi từ rộng đến hẹp; bài hướng dẫn cho thấy kết quả cuối trước rồi các bước đánh số (mỗi bước một hành động, xử lý sự cố đặt ngay trong bước); bài so sánh mở bằng phán quyết ("chọn X nếu… Y nếu…") rồi bảng thông số rồi mới đào sâu; bài danh sách mở bằng toàn bộ danh sách cho người đọc lướt rồi mới đào sâu từng mục kèm giới hạn trung thực của nó.

**Chuẩn phủ PAA mặc định:** mọi câu hỏi bắt được đều được trả lời — thành H2 (xứng đáng đào sâu) hoặc mục FAQ (xứng đáng hai câu). Dùng chính cách hỏi của câu hỏi làm heading; đó là cách người ta tìm và cách máy khớp. Bỏ qua một câu hỏi chỉ khi nó thật sự lệch ý định hoặc thuộc trang khác, và nói rõ thuộc đâu.

**Liên kết nội bộ lấy từ dữ kiện thật:** đọc `sitemap.xml` của site (hoặc quét thư mục nội dung nếu là site trong repo) và chọn 4–8 URL thật sự liên quan. Không bao giờ viết placeholder kiểu "[liên kết tới nội dung liên quan]": không tìm được sitemap thì xin 3–5 URL hoặc bỏ liên kết và nói vì sao. Văn bản neo mô tả đúng đích, biến thiên tự nhiên.

## Pha 3 — Viết: kỷ luật bằng chứng là luật cứng

Đọc hồ sơ giọng (`brand-voice`) nếu có và nạp danh sách dấu hiệu văn AI (Pha 4) *trước* khi viết: viết người ngay từ đầu rẻ hơn sửa văn AI về sau. Không có hồ sơ giọng thì mặc định: trực tiếp, đàm thoại, cụ thể, có chính kiến — một người bạn thông minh tình cờ là chuyên gia.

- **Luật đoạn đầu:** trả lời truy vấn trong 2–3 câu đầu tiên. Không ai cuộn xuống tìm đáp án nữa, và model trích xuất cũng không.
- **Chuỗi "để làm gì?":** với mỗi điểm, hỏi "để làm gì?" cho tới khi chạm thứ người đọc quan tâm, rồi viết từ đáy chuỗi. "Tự động gửi chuỗi tin" → "tin theo sau tự gửi" → "sáng dậy thấy khách đã trả lời". Viết câu cuối cùng.
- **Cụ thể thắng chung chung.** "Tiết kiệm thời gian" là trọng lượng chết; "rút việc chăm khách từ 4 giờ xuống 15 phút" (nếu là số thật) là một lập luận. Con số, ví dụ, vật có tên.
- **Cho thấy bằng chứng:** khẳng định mang theo căn cứ của nó — "sau khi thử N công cụ", "trên N đơn hàng thật", "chúng tôi phân tích N trang". Đây phải là số **thật** của chủ shop: lấy từ file bối cảnh hoặc hỏi xin. Khẳng định trải nghiệm bịa là một món nợ tin cậy và làm E-E-A-T (kinh nghiệm – chuyên môn – uy tín – độ tin cậy, bộ tín hiệu Google dùng để đánh giá trang) âm. Trải nghiệm sống là đầu vào, không phải kỹ thuật viết: xin cho chính xác, đúng hình dạng chủ đề cần ("hai câu chuyện khách đổi lịch ở shop có từ hai cơ sở trở lên"). Xin mà không được trả lời thì bài mỏng hơn và ghi chú nguồn nói rõ điều đó; tuyệt đối không tự chế một câu chuyện.
- **Viết từ ghế của người làm nghề:** một người đã đo thị trường này viết bài họ ước đã tồn tại, cho một đồng nghiệp đọc. Hợp đồng lời hứa là biên tập viên, không phải tác giả: văn viết từng câu theo luật đọc như văn viết từng câu theo luật.
- **Người đọc không bao giờ thấy dụng cụ nghiên cứu.** Không "điều này xuất hiện trong autocomplete, nghĩa là mọi người đang hỏi", không "tính đến tháng này, ChatGPT nhắc…", không nói chuyện chiến lược ("một định nghĩa rõ ràng có thể chiếm chỗ này"). Nghiên cứu quyết định trang *nói gì*; nó không xuất hiện *trong* trang. Một dòng bằng chứng viết bằng ngôn ngữ của người đọc ("chúng tôi lôi 140 hoá đơn của chính shop ra đối chiếu") thì được.
- **Mỗi khẳng định nói một lần, hết sức.** Các mục sau xây tiếp trên nó thay vì diễn đạt lại yếu dần đi; FAQ trả lời một câu hỏi *khác*, không nhắc lại thân bài bằng chữ mới.
- **"An toàn sự thật" không phải là thủ tục.** Bị cấm bịa, người viết dễ lấp chỗ bằng cách gọi điện ra sao, kỳ vọng gì, thủ tục đặt lịch thế nào. Hãy hướng văn vào thực chất của việc (cái gì hỏng, chẩn đoán ra sao, sửa gồm những gì, chờ đợi tốn bao nhiêu) — phần đó vừa thật vừa cụ thể. Cắt mọi đoạn văn mà thay tên doanh nghiệp khác vào vẫn đúng.
- **So sánh phải xứng với phán quyết của nó:** chỉ kết luận khi mỗi lựa chọn có ít nhất hai sự kiện trên ít nhất hai chiều người đọc cân nhắc. Ghi nhãn nguồn của từng sự kiện (đã tự thử, trang của nhà bán, phán đoán biên tập) và dẫn người đọc: "chọn X nếu…, Y nếu…". Bài so sánh lúc nào cũng tôn sản phẩm nhà lên đầu đọc đúng như quảng cáo nó vốn là.
- **Định vị định hình CÁCH, không định hình CÁI GÌ:** từ khoá quyết chủ đề; định vị (nếu đã nạp) quyết lăng kính — chuyện người làm nghề, dẫn bằng dữ kiện, hay ngược dòng. Góc phải thấy được trong mọi mục, không gắn hời hợt vào đoạn mở.

Chuẩn "một người cụ thể viết bài này" (E-E-A-T hiện trên trang): (1) một người cụ thể với quan điểm cụ thể — không phải uỷ ban, không phải "bao quát cân bằng"; (2) trải nghiệm thật lộ qua văn — câu chuyện, sai lầm từng mắc, con số cụ thể từ việc thật; (3) chính kiến được bảo vệ bằng lý do, không lấp lửng kiểu "có người nói X, có người nói Y"; (4) một insight hoặc dữ kiện mà tổng hợp từ nguồn khác không có được; (5) giọng nhận ra được ngay cả khi bỏ tên tác giả. Thiếu dữ kiện cho (2) và (4) thì quay lại xin đầu vào — đó là khoảng trống đầu vào, không phải lỗi văn phong.

## Pha 4 — Làm người: trỏ sang danh sách tiếng Việt của `brand-voice`

Khâu này dùng **danh sách dấu hiệu văn AI tiếng Việt của `brand-voice`** (`được lưu kèm trong thư viện cá nhân) — danh sách xây mới cho tiếng Việt theo phương pháp phân loại từ/cụm/cấu trúc/nhịp và nguyên tắc mật độ. Skill này **không chép lại danh sách đó** (cũng không chép danh sách tiếng Anh của bản gốc — nó vô dụng với văn tiếng Việt); khi rà bài, nạp file đó và áp nguyên tắc của nó: một dấu hiệu lẻ không kết luận, cụm 3+ dấu hiệu trong một bài mới gắn cờ, sửa bằng cách phá sự đồng đều (độ dài đoạn, độ dài câu, số mục liệt kê) trước khi thay từ.

Phần việc riêng của pha này, ngoài danh sách:

- **Điểm tiêm giọng** lấy từ trải nghiệm thật của chủ shop: một ý kiến nói thẳng kèm lý do; một lần thừa nhận giới hạn hoặc sự không chắc chắn ở đúng chỗ thật sự không chắc; một chi tiết cụ thể từ việc thật (số, tên vật, một sai lầm). Mọi con số/câu chuyện trong ví dụ hiệu chuẩn của bất kỳ tài liệu nào đều là mẫu hình, không phải số để chép — điểm tiêm phải là của người dùng thật, lấy từ bối cảnh hoặc hỏi xin; bịa một câu "tôi đã thử 23 công cụ" tệ hơn không tiêm gì cả.
- **Biến nhịp:** độ dài câu thay đổi thật (có câu dưới 5 từ, có câu trên 20 từ), cho phép câu cụt để nhấn, bắt đầu câu bằng "Và"/"Nhưng" khi tự nhiên, chen câu ngoặc đơn kiểu nói miệng, đặt câu hỏi rồi trả lời — hoặc không.
- **Bài kiểm đọc thành tiếng:** đọc bản thảo ở tốc độ nói; vấp ở đâu người đọc vấp ở đó; nghe như sách giáo khoa thì viết lại đoạn đó.
- **Căng thẳng phải quản có chủ đích:** khối trả lời của Đường B (Pha 5) giữ nguyên trực tiếp và tự đứng được; văn xuôi *quanh* chúng mới mang cá tính. Làm-người cho cả bài, không vò các khối trích xuất thành cháo.

Pha đầy đủ là mặc định; chỉ rút gọn khi bản thảo đã đọc như người viết thật, và nói rõ đã rút gọn.

## Pha 5 — Tối ưu hai đường

### Đường A — On-page cổ điển

- Từ khoá chính: tiêu đề (đặt sớm, ≤60 ký tự), H1, 100 từ đầu, ít nhất một H2, slug URL, mô tả meta.
- Mô tả meta 150–160 ký tự: đáp án trực tiếp + bằng chứng + móc câu. Đó là copy quảng cáo cho lượt bấm vẫn còn tồn tại.
- Từ khoá phụ rải vào các H2 nơi tự nhiên, không bao giờ ép.
- Heading là tóm tắt quét được của mục nó đứng đầu; thứ bậc H2 > H3 hợp logic.
- 4–8 liên kết nội bộ (từ lần quét sitemap ở Pha 2), 2–4 liên kết ngoài tới nguồn có thẩm quyền cho các khẳng định thực tế, văn bản thay thế (alt) mô tả đúng cho ảnh.
- Đoạn trích nổi bật (featured snippet): không săn riêng. AI Overview đã ăn phần lớn đất đó, và khối trả lời của Đường B là cùng một định dạng thắng phần còn lại. Một định dạng, hai đích.

### Đường B — GEO: kỹ thuật trích dẫn

Đây là phần làm bài *trích xuất được và ghi danh được*, áp theo các yếu tố thúc đẩy trong `references/su-kien-nen-tang.md`:

1. **Khối trả lời-ngay dưới mỗi H2:** 40–80 từ, tự đứng được (không "như đã nói ở trên", không đại từ treo), trả lời trực tiếp heading. Đây là đoạn model nhấc đi; nó phải đứng một mình được ngoài ngữ cảnh.
2. **Ít nhất một số liệu gốc, trích dẫn được, trong mỗi mục lớn:** dữ kiện bên thứ nhất, một tổng hợp tự tính (trung vị của thứ mình đã đo trên các trang đang hạng, viết bằng ngôn ngữ người đọc, tự nó là dữ kiện gốc), hoặc số thật của chủ shop. Mỗi số viết sao cho dẫn lại được kèm ghi danh. Mục nào không có sự kiện trích dẫn được sẽ bị diễn đạt lại mà không ghi công — đó là kiểu hỏng cần tránh.
3. **Trích dẫn và nguồn có tên:** nơi một người thật ở doanh nghiệp nói được, một câu đáng trích ghi tên người nói; mọi con số đều ghi nguồn của nó.
4. **Nhất quán thực thể có tên:** một tên chuẩn duy nhất cho mỗi sản phẩm/công ty/người dùng xuyên suốt; định nghĩa mỗi thực thể ở lần nhắc đầu. Máy trích các trang nó ghi danh và phân biệt được chắc chắn.
5. **Tín hiệu tươi mới:** ngày cập nhật hiển thị, sự kiện của năm hiện tại, không ngày tháng hoá thạch trong ví dụ.
6. **Ghi chú phân phối cho người dùng** (mỗi cái một dòng trong đầu ra): ping IndexNow khi đăng (tới được Bing và Copilot; Google bỏ qua, ChatGPT lấy từ chỉ mục riêng của OpenAI); kiểm tra các bot tìm kiếm AI (OAI-SearchBot, GPTBot) được phép trong robots.txt và nội dung lõi nằm trong HTML render phía server. File `llms.txt` là tuỳ chọn, chưa có hiệu quả được xác nhận.

## Pha 6 — Schema

Schema làm trang đọc được bằng máy và làm rõ nó là gì, ai viết, ai xuất bản. Sinh vì các lý do đó, **không hứa kết quả rich result** nào; tình trạng rich result hiện hành nằm ở file sự kiện nền tảng.

Sinh vào frontmatter của file bài: **Article** (headline, description, datePublished, dateModified, mainEntityOfPage; không có thuộc tính `keywords` — trọng lượng chết, bị bỏ qua); **Person** cho tác giả (name, jobTitle, `sameAs` tới hồ sơ của tác giả — đây là con ngựa thồ của sự rõ ràng thực thể: cách máy phân giải AI đứng sau trang; xin URL hồ sơ nếu bối cảnh chưa có); **Organization** cho nhà xuất bản (name, url, logo, `sameAs`); **FAQPage** chỉ khi bài có mục FAQ, và nói trung thực với người dùng: nó không kiếm được rich result cho hầu hết các site, giá trị của nó là cho model một cấu trúc hỏi–đáp sạch để nhấc. **Không bao giờ sinh HowTo** — Google đã gỡ nó; sinh ra là giao mã chết.

## Cổng chất lượng — chạy lặng trước khi lưu

Chấm bản thảo, viết lại các chiều yếu rồi chấm lại; trần thực tế khoảng 3 vòng, quá đó nút thắt nằm ở thượng nguồn (góc, kho tồn trải nghiệm). Người dùng chỉ thấy bài đã qua cổng; điểm yếu không sửa được thì một dòng trong ghi chú nguồn:

1. Trả lời truy vấn ngay đoạn đầu, tốt hơn những gì đang có hạng.
2. Mọi câu PAA đều được trả lời (H2 hoặc FAQ); khoảng trống SERP ở Pha 1 đã xử lý.
3. Khoảng trống trích dẫn AI ở Pha 1.5 đã xử lý: ít nhất một mục cho máy một lý do trích *chính mình* cụ thể.
4. Kiểm tra làm-người qua (Pha 4, theo danh sách của `brand-voice`).
5. Mọi khẳng định trải nghiệm và con số đều thật (nguồn từ người dùng) hoặc ghi danh rõ ràng; số bịa bằng 0; không gì nằm ngoài hợp đồng lời hứa; không dụng cụ nghiên cứu hay nói chuyện chiến lược nào lọt vào văn.
6. Các mục Đường A + Đường B kiểm chứng được là có mặt (khối trả lời, nhất quán thực thể, schema là JSON-LD hợp lệ).
7. Bài kiểm cuối: có ai đánh dấu trang này không? Có một thứ ở đây mà họ không kiếm được ở nơi nào khác không?

## Chế độ Làm mới — diff cả hai bề mặt

Đọc bài và frontmatter của nó (`serp_snapshot_date`, `aio_citations`), chạy lại Pha 1 và 1.5 rồi diff:

- **Diff SERP:** đối thủ mới vào top 5 và góc của họ · câu PAA chưa phủ · ý định đã dịch chuyển · số liệu/khẳng định trong bài đã cũ.
- **Diff trích dẫn AI** (nửa tạo khác biệt): đối chiếu tập trích dẫn AI hôm nay với `aio_citations` đã lưu. Báo chuyển động bằng lời thường: "giữ được trích dẫn cho khẳng định giá; mất trích dẫn định nghĩa vào tay {tên miền} từ {ngày chụp}, vì khối trả lời của họ tươi hơn và mang một con số của năm hiện tại". Với mỗi mất mát, nêu cơ chế (định dạng / số liệu / độ tươi / thực thể) và cách sửa cụ thể. Ghi nhớ tỉ lệ nền trong file sự kiện: trích dẫn luân chuyển mạnh theo tháng — mất mát là bình thường và lấy lại được, đó chính là lý do làm mới là việc định kỳ đáng lên lịch (việc lên lịch thuộc người dùng/`ai-search`, skill này chỉ thực thi lượt làm mới).

Sửa **bản đang sống**; không bao giờ viết lại từ brief gốc — làm vậy vứt mọi thay đổi đã tích luỹ. Đề xuất phải cụ thể, không bao giờ là "cập nhật nội dung": *thêm H2 "{câu hỏi}" sau mục "{mục}" vì {bằng chứng}* · *thay con số {năm} ở mục {mục} bằng {số hiện tại}* · *viết lại khối trả lời dưới "{H2}" thành ≤80 từ tự đứng được* · *thêm mục FAQ cho {PAA mới}*. Áp dụng khi người dùng xác nhận; cập nhật `last_updated`, `serp_snapshot_date`, `aio_citations`; lưu bản cũ của file theo kỷ luật lưu trữ của dự án trước khi ghi đè.

## Đầu ra

Bài và file ghi chú làm việc lưu trong thư mục của goal/dự án đang chạy (mặc định `files/` cho bài bàn giao, `hidden_files/` cho ghi chú bằng chứng; nếu dự án là một site có sẵn thư mục nội dung thì theo quy ước của site đó). Tên file: slug của từ khoá (chữ thường, gạch nối, bỏ từ dừng nếu dài quá 60 ký tự). Frontmatter của file bài:

```yaml
---
title: ""
meta_description: ""
primary_keyword: ""
secondary_keywords: []
content_type: ""
search_intent: ""
author: ""
date_created: YYYY-MM-DD
last_updated: YYYY-MM-DD
status: draft
serp_snapshot_date: YYYY-MM-DD
aio_citations: []        # [{domain, claim_cited, why}] — Làm mới diff dựa vào đây
play: ""                 # họ/nước đi bài thuộc về, nếu có
acceptance_check: ""     # kết quả quan sát được chứng minh bài đã chạy
needs_checking: []       # khẳng định bị giữ lại chờ ai đó xác nhận
schema: |
  {Article + Person + Organization (+ FAQPage) JSON-LD, sẵn sàng dán vào CMS}
---
```

Thân bài: bài đầy đủ (cấu trúc H2/H3, mục FAQ cuối). Frontmatter là dữ kiện làm việc cho khâu bàn giao CMS và chế độ Làm mới; không lặp lại nó trong chat.

Trình bày cho người dùng theo quy ước của nhà: tiêu đề bài + một dòng ngày và bài này để làm gì; tóm tắt ngắn — góc trong một câu, khoảng trống nó đóng mà các trang đang hạng và câu trả lời AI đang để hở, những gì chủ shop phải xác nhận hoặc cung cấp trước khi đăng (các mục `needs_checking`, trải nghiệm sống còn thiếu), và các bước đăng từ Đường B mục 6. Sau đó một ghi chú **Nguồn và giả định** tối đa 10 dòng: bài dựa trên gì bằng lời thường (bao nhiêu trang đã đọc, bề mặt AI nào đã hỏi, ngày nào), chất lượng dữ kiện, và điều cần xác nhận — trong đó tối đa 3 dòng là biên nhận khoảng trống: đã kiểm gì, không kiểm được gì, và một yêu cầu duy nhất khép được khoảng trống lớn nhất. Cuối cùng: **Files saved** và **What's next** (2–3 gợi ý trỏ skill nhà: `content-atomizer` băm bài thành nội dung đa kênh; `ai-search` đo trích dẫn toàn cục; `creative` làm ảnh đại diện và thẻ mạng xã hội; hoặc bài tiếp theo trong hàng đợi NOW/NEXT). Không bảng điểm, không tên công cụ, không nhãn dữ kiện từng dòng trong phần trình bày.

Khi người dùng sửa bài của mình: áp sửa, rồi làm nó dính lại theo kỷ luật của dự án — lưu một gold case (bản được duyệt làm mẫu chuẩn) và 1–3 câu kiểm tra dạng có/không vào hồ sơ giọng/học của dự án (`brand-voice`, learnings của `performance-review`), xác nhận trong một dòng. Trước khi bàn giao bất kỳ sản phẩm nào, tự trả lời các câu kiểm tra đó và sửa mọi câu "không".

## Kiểm chứng & giới hạn

- Skill này không có công cụ đo riêng: mọi con số về hạng, trích dẫn và nhu cầu đều đến từ lượt tìm/fetch chạy thật trong phiên và phải ghi được ngày + bề mặt đã kiểm. Không chạy được lượt kiểm trực tiếp thì đầu ra phải ghi rõ phần nào dựa trên kiến thức chung và cần kiểm chứng trước khi đăng.
- Các "sự kiện nền tảng" trong `references/su-kien-nen-tang.md` là **bản chụp tĩnh tại thời điểm thích nghi (2026-11-24)**, phần lớn là số do tác giả gói nguồn trích từ các nghiên cứu của bên thứ ba, chưa được kiểm chứng độc lập. Dùng chúng làm định hướng phán đoán, không chép vào bài viết như sự kiện, và kiểm chứng lại từ tài liệu chính thức của nền tảng trước mọi quyết định tốn tiền.
- Độ phủ khi đọc trang đối thủ phụ thuộc công cụ đọc hiện có: đọc được bản tóm tắt thì số từ/schema chỉ là gần đúng (đánh dấu `~`) và phải nói rõ trong ghi chú nguồn — đúng kỷ luật độ phủ đã áp ở các skill rà soát của nhà.
- Bài thắng hai bảng vẫn cần thời gian và việc đăng thật mới đo được; skill này giao bài sẵn sàng đăng kèm `acceptance_check`, không hứa hạng hay trích dẫn.

## Điểm agent hay đoán sai

- **Nhắm độ dài thay vì phủ câu hỏi:** tự đặt mục tiêu "bài 3.000 từ" rồi nhồi. Độ dài là đầu ra của bản đồ phủ; bài đủ mọi câu hỏi ở 1.200 từ thắng bài 5.000 từ rỗng.
- **Bịa trải nghiệm để bài "có E-E-A-T":** chế một câu chuyện khách hàng hoặc một con số "chúng tôi đã thử" nghe rất người — đó là bịa đặt, và là kiểu hỏng nặng nhất của skill này. Thiếu trải nghiệm thật thì bài mỏng đi và ghi chú nguồn nói rõ; không lấp bằng hư cấu.
- **Đóng gói suy luận thành dữ kiện quan sát:** tự nghĩ ra một câu "PAA", một khoảng trống không có lý do quan sát được, hoặc một con số lượng tìm không nguồn. Câu suy ra phải mang nhãn "suy ra"; số không đo được thì không in.
- **Rửa khẳng định qua trang chủ:** thấy một claim trên trang chủ/copy bán hàng của chính doanh nghiệp rồi cho vào danh sách "được nói". Trang chủ là ghi danh nguồn, không phải bằng chứng — claim đó thuộc danh sách "phải kiểm chứng trước".
- **Để lộ dụng cụ nghiên cứu trong văn:** viết "theo gợi ý tìm kiếm, nhiều người hỏi…" hoặc "ChatGPT hiện trích dẫn…" vào thân bài. Nghiên cứu quyết định bài nói gì; người đọc không bao giờ thấy nó.
- **Vò khối trả lời khi làm-người:** sửa các khối trả lời 40–80 từ cho "có cá tính" đến mức chúng không còn tự đứng được — mất đúng thứ máy trích. Cá tính sống ở văn xuôi quanh khối.
- **Viết lại bài từ brief gốc khi làm mới:** vứt mọi sửa đổi đã tích luỹ trên bản sống. Làm mới là diff và vá trên bản đang sống, sau khi đã lưu bản cũ.
- **Tự quyết chiến lược hub:** thấy một họ chủ đề hay rồi tự thêm generator/mẫu trang vào kế hoạch. Quyết định đó thuộc `growth-hub`; skill này chỉ báo ngược kèm bằng chứng.
- **Hứa hẹn bằng schema:** nói FAQPage/Article schema sẽ "kiếm rich result" hay "tăng trích dẫn AI". Schema làm rõ thực thể và cấu trúc; hiệu quả rich result theo tình trạng hiện hành trong file sự kiện, và không hứa thay nền tảng.
