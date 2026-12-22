---
name: "direct-response-copy"
description: "Viết copy bán hàng chuyển đổi — trang bán, trang đích, bài đăng bán hàng, quảng cáo, email, tiêu đề, nút kêu gọi hành động — bằng chính ngôn ngữ nguyên văn của khách, khớp với lời hứa của nguồn traffic đưa khách đến, và qua cổng kiểm chứng lời hứa (claim gate) thực thi ngay tại điểm viết: mọi câu chữ sắp đăng chỉ dùng sự kiện đã truy được về nguồn, ý mạnh chưa đủ sự kiện thì vào danh sách 'To make this true' thay vì lách cổng. Kèm ngữ pháp khối 8 việc của một trang bán, vòng chấm 7 chiều theo neo hiệu chuẩn và viết lại phần yếu, và chế độ chấm điểm một bản copy có sẵn. Dùng khi cần viết hoặc sửa copy để bán, chấm một bản copy, hoặc khi quảng cáo có người bấm mà không ra đơn/liên hệ"
---
# Copy bán hàng (direct-response)

> **Credits:** boringmarketer/boring-marketing-skills — skill `direct-response-copy` · MIT

Copy bán hàng tốt nghe như một người bạn thông minh kể lại điều họ vừa vỡ ra, trong lúc lặng lẽ trả lời mọi ngờ vực của người đọc. Skill này sản xuất thứ copy đó: viết bằng **chính lời của khách**, khớp với lời hứa của nguồn traffic đã đưa khách tới, giữ mọi lời hứa trong giới hạn sự kiện doanh nghiệp chứng minh được, và tự chấm theo neo trước khi giao. Đây là sàn, không phải trần — tình huống có đường hay hơn thì đi đường đó và nói rõ vì sao.

Thuật ngữ dùng trong skill, giải thích lần đầu:

- **VoC (Voice of Customer — ngôn ngữ nguyên văn của khách):** câu chữ khách thật dùng để tả nỗi đau, mong muốn, phản đối — lấy từ đánh giá, bình luận, tin nhắn, hội nhóm. Ngân hàng VoC của nhà nằm ở `customer-research`; skill này là nơi *tiêu* ngân hàng đó.
- **Claim (lời hứa):** bất kỳ câu nào trong copy mà khách có thể kiểm chứng đúng/sai — con số, mốc thời gian, cam kết bảo đảm, tên cơ chế, tính năng. **Claim gate (cổng kiểm chứng lời hứa):** chốt chặn bắt mọi claim phải truy được về một sự kiện có nguồn mới được đăng.
- **Mức nhận thức (awareness level, theo Eugene Schwartz):** người đọc đang biết đến đâu về vấn đề và sản phẩm — 5 mức từ "chưa biết gì" đến "đã muốn mua, chỉ cần chốt". Mức này quyết định copy mở đầu bằng gì và dài bao nhiêu.
- **Khối (block):** một đoạn của trang, mỗi khối có đúng một "việc" nợ người đọc (hứa, chứng minh, nêu vấn đề, giải thích cơ chế, dựng uy tín, trình offer, giảm bất định, kêu gọi hành động) — ngữ pháp đầy đủ ở `references/ngu-phap-khoi.md`.
- **Neo hiệu chuẩn (calibration anchors):** cặp ví dụ 3/10 và 8/10 cho từng chiều chấm, để điểm số không trôi theo hướng nịnh — ở `references/neo-hieu-chuan.md`.
- **Promise match (khớp lời hứa):** màn hình đầu của trang phải lặp lại lời hứa của quảng cáo/bài đăng/email đã đưa khách đến, bằng cùng câu chữ.

## Ranh giới với các skill kề — đọc trước

| Việc | Skill giữ | Quan hệ với skill này |
|---|---|---|
| Cổng kiểm chứng lời hứa ở tầng offer | `offers` (Bước 8) | **Cơ chế cổng nằm ở đó** — bảng sự kiện, năm luật soi claim, danh sách "To make this true". Skill này *thực thi* cổng đó tại điểm viết từng câu copy (mục "Claim gate tại điểm viết" dưới đây là bản rút gọn vận hành, không phải cổng thứ hai). Offer chưa qua cổng của `offers` thì chưa viết copy chốt cho nó. |
| Giọng thương hiệu | `brand-voice` | Copy lấy giọng từ hồ sơ giọng của skill đó (khi đã có). Danh sách "dấu hiệu văn AI" tiếng Việt cũng ở đó — skill này chỉ nhắc các lỗi copy điển hình nhất, không chép lại danh sách. |
| Kiến trúc trang và dựng trang | `landing-page` + các skill FE (`scrapbook-web-design`, `video-ui-design`, `color-design`) | Skill này quyết *chữ gì nằm trong từng khối*; `landing-page` quyết khối nào lên trang và trang dựng thế nào. Copy qua cổng xong thì bàn giao sang đó. |
| Đào ngôn ngữ khách, insight | `customer-research` | Pha 0 của skill này đọc VoC đã có; chưa có thì đào nhanh tại chỗ và đề xuất chạy `customer-research` để xây ngân hàng tử tế. |
| Góc định vị, cơ chế đặt tên | `product-marketing` | Copy dùng góc đã chọn và tên cơ chế đã chốt ở đó; thị trường bão hoà mà chưa có góc thì dừng, đề xuất làm định vị trước. |
| Học từ kết quả thật | `performance-review` | Bài học (learnings/priors) từ các đợt trước — mẫu tiêu đề nào thắng, offer nào chạy — được đọc ở Pha 1 và áp dụng, có nói rõ đã áp dụng bài học nào. |

## Khi nào dùng, khi nào không

Dùng khi: viết mới copy cho trang bán/trang đích/bài đăng bán hàng/quảng cáo/email; viết biến thể tiêu đề; một bản copy có sẵn cần chấm điểm hoặc viết lại; quảng cáo có lượt bấm mà không ra đơn hay liên hệ (thường là lỗi khớp lời hứa hoặc lỗi copy, không phải lỗi traffic).

Không dùng cho: chốt offer và lời hứa ở tầng thiết kế (→ `offers`, cổng của nó đi trước); định vị và chọn góc (→ `product-marketing`); dựng trang (→ `landing-page`); viết nội dung định kỳ không nhằm bán trực tiếp (→ `content-atomizer`); sửa ảnh sản phẩm (→ `smb_product_shots`).

## Điểm vào

| Yêu cầu | Đường đi |
|---|---|
| Viết copy mới (mặc định) | Pha 0 → 5; trang thì xong Pha 4 đề xuất bàn giao `landing-page` |
| "Chấm bản copy này" / "sao không chuyển đổi" | Nạp bản copy + `references/neo-hieu-chuan.md`, chấm 7 chiều, trả bảng điểm và các sửa ưu tiên. Chỉ viết lại khi được yêu cầu. Trang đang sống cần mổ cả kiến trúc → `landing-page` chế độ TEARDOWN |
| Tài sản nhanh (5 dòng tiêu đề email, một quảng cáo, một tiêu đề + màn hình đầu) | Chế độ nhanh: bỏ qua vòng đào VoC của Pha 0 và file brief; sinh, chạy cổng một lượt, giao |
| "Dựng trang đi" (copy đã duyệt) | Chuyển `landing-page` dựng từ copy |

**Khi sửa một chiến dịch đã có copy:** đọc bản cũ trước, hỏi sửa / thêm một mảnh / làm mới hẳn. Nếu sửa, chấm bản cũ trước để vòng viết lại nhắm vào điểm yếu thật, không viết lại theo cảm tính.

## Pha 0 — Tìm lời của khách trước khi viết bất cứ chữ nào

Luật của Robert Collier: bước vào cuộc trò chuyện đã đang diễn ra trong đầu người đọc. Tiêu đề hay nhất thường được *tìm thấy*, nhiều khi nguyên văn, trong ngôn ngữ của khách — không được *bịa ra*.

1. **Đọc VoC và góc đã chọn nếu có.** Từ ngân hàng VoC của `customer-research` (hoặc file bối cảnh của goal), rút câu nguyên văn về nỗi đau, mong muốn, phản đối. "Nửa đêm vẫn ngồi gói quà vì sợ mai giao trễ" là một tiêu đề; "khách hàng gặp khó khăn khi tặng quà" thì không.
2. **Chưa có VoC mà có trang sản phẩm:** đào nhanh một vòng từ các bề mặt VN sẵn có — đánh giá và bình luận trên trang bán Shopee/TikTok Shop của chính shop và của đối thủ, bình luận trên Page, tin nhắn hỏi hàng, hội nhóm ngành. Mỗi nguồn trả về *câu trích nguyên văn kèm nơi lấy*, không trả văn xuôi tóm tắt. Đồng thời đọc 1–2 trang của đối thủ để biết những lời hứa đã bão hoà mà copy của mình không được nghe giống.
3. **Không có cả hai:** viết từ thông tin người dùng đưa, gắn nhãn sản phẩm bàn giao là `Dữ kiện: KIẾN THỨC MÔ HÌNH (kiểm chứng claim trước khi chi tiền)` và đề xuất chạy `customer-research`. Nếu hồ sơ giọng có danh sách từ cấm, chỉ trỏ tên danh sách — không bao giờ chép lại một cụm từ bị cấm vào bất kỳ đâu.

Sản phẩm bàn giao đào được từ nguồn thật gắn nhãn `Dữ kiện: TRỰC TIẾP (n nguồn)`.

## Pha 1 — Khung việc

Lần đầu làm dạng việc này, đọc `references/vi-du-hieu-chuan-vn.md` để thấy chuẩn trước/sau. Chốt năm thứ sau; chỉ hỏi phần còn thiếu.

**Định dạng.** Trang đích (một offer, một hành động chính, đọc lướt được), trang bán dài (kể chuyện, xử lý đủ phản đối), bài đăng bán hàng, email (một ý, một nút hành động, dòng tiêu đề chính là tiêu đề), quảng cáo, tin nhắn. Với quảng cáo và bài đăng: giới hạn ký tự và quy định định dạng của từng nền tảng thay đổi theo thời gian — kiểm tra tài liệu chính thức của nền tảng tại thời điểm viết, không dùng con số nhớ từ trước.

**Người đọc đến từ đâu, và họ đã được hứa gì.** Người đọc mang theo một lời hứa từ quảng cáo, email, bài đăng hay kết quả tìm kiếm đã đưa họ tới. Màn hình đầu phải lặp lại lời hứa đó bằng cùng câu chữ, nếu không họ rời đi. Lấy nguyên văn nguồn gửi (chữ quảng cáo, từ khoá, dòng tiêu đề email, nội dung bài đăng) và viết tiêu đề khớp với nó. Đây là lỗi rò lớn nhất của các trang bán nhỏ: quảng cáo hứa một đằng, trang mở ra nói một nẻo.

**Mức nhận thức (Schwartz)** — quyết định câu mở đầu:

| Mức | Họ biết | Mở đầu bằng |
|---|---|---|
| 1 Chưa biết | chưa biết có vấn đề | danh tính, cảm xúc, câu chuyện |
| 2 Biết vấn đề | nỗi đau | gọi tên nỗi đau thật sống động, rồi cho biết có cách giải quyết |
| 3 Biết giải pháp | đã có cách giải quyết trên thị trường | cơ chế khác biệt của mình |
| 4 Biết sản phẩm | sản phẩm của mình | điểm khác biệt, bằng chứng, xử lý phản đối |
| 5 Biết rõ nhất | đã muốn mua | chính offer — giá, điều kiện, nút mua |

Càng ít biết, copy càng dài. Mức 5 thì tránh đường: đưa offer ra ngay.

**Chuỗi "để làm gì".** Hỏi "để làm gì?" với mọi tính năng cho tới khi chạm tới thời gian, tiền hoặc nỗi lo, thường khoảng ba tầng: "tự nhắc hạn thanh toán" → "hoá đơn được trả mà không phải mở miệng đòi" → "khỏi phải gửi những tin nhắn khó xử cho khách mình quý". Viết từ tầng dưới cùng.

**Bảng sự kiện và kho bằng chứng.** Liệt kê mọi sự kiện copy được phép dùng, mỗi sự kiện kèm nguồn theo đúng bốn loại nguồn của cổng ở `offers` (brief/tin nhắn của chủ shop; tài liệu thật của shop; lời khách thật; nghiên cứu đã kiểm chứng ghi được nguồn). Rồi kê kho bằng chứng đang có: lời khách thật được phép trích, số liệu, câu chuyện ca thật, số lượng đánh giá, ảnh thật, chứng nhận. **Không bao giờ viết claim lớn hơn bằng chứng đỡ nó** — bằng chứng mỏng thì copy nói nhỏ lại, không nói to lên. Góc lấy từ định vị đã chọn; chưa có góc mà thị trường đã bão hoà thì đề xuất `product-marketing` trước. Có learnings liên quan từ `performance-review` thì áp dụng và nói rõ đã áp dụng bài học nào.

### Claim gate tại điểm viết (thực thi, không dựng lại)

Cơ chế cổng đầy đủ — lập bảng sự kiện, năm luật soi, mẫu danh sách "To make this true" — nằm ở **Bước 8 của `offers`** và là bản có thẩm quyền. Khi viết copy, cổng đó được thực thi tại đúng điểm đặt bút theo năm luật rút gọn sau; mâu thuẫn thì bản ở `offers` thắng:

1. **Mọi câu sắp đăng** (tiêu đề, tiêu đề phụ, thân, gạch đầu dòng, offer, bảo đảm, dòng dưới nút bấm) **chỉ dùng sự kiện có trong bảng sự kiện.** Claim không truy được nguồn: cắt, hoặc chuyển sang danh sách "To make this true" đi kèm sản phẩm bàn giao. Ghi chú "đây là giả định/minh hoạ" ngay trong copy **không** làm claim đó đăng được.
2. **Cơ chế có tên và cam kết bảo đảm phải đến từ việc doanh nghiệp làm thật hôm nay.** Không bịa một phương pháp để giải thích vì sao sản phẩm hiệu quả; không viết bảo đảm doanh nghiệp chưa hề áp dụng chỉ vì trang sẽ mạnh hơn.
3. **Thứ chưa tồn tại không được vào chữ:** tính năng chưa làm xong, tuỳ chọn chưa có, chính sách chưa duyệt — không "tuỳ ý bỏ qua một kỳ", không "huỷ bất cứ lúc nào" nếu không đúng.
4. **Giữ sự kiện nguyên văn, không nâng cấp khi diễn đạt lại:** "đa số đơn giao trong hai ngày" không thành "giao trong hai ngày"; "điểm 4,9" giữ là 4,9; ngày gửi không thành ngày nhận.
5. **Ý mạnh vẫn được nói — ở đúng chỗ của nó.** Khi câu copy mạnh nhất cần một điều doanh nghiệp chưa làm, viết bản đăng từ sự kiện thật và thêm mục vào danh sách **"To make this true"** (ý tưởng — câu chữ nó mở khoá — cái giá để thành thật: việc phải dựng, chính sách phải duyệt, con số phải đo, ai ký). Danh sách này đi kèm mọi sản phẩm bàn giao có claim bị chặn.

## Pha 2 — Viết

Giải thích như kể cho một người bạn thông minh, hơi hoài nghi nhưng tò mò; mọi claim đều có một chi tiết cụ thể đỡ lưng; trạng thái "sau khi dùng" phải là cảnh người đọc đứng vào được. Viết trang thì nạp `references/ngu-phap-khoi.md` (mỗi khối nợ người đọc cái gì). Viết dài hoặc đào sâu tiêu đề thì nạp `references/playbook-co-dien.md` (ngân hàng công thức của các bậc thầy, đã rút gọn).

### Tiêu đề

Một tiêu đề có thể kéo hơn tiêu đề khác tới 19,5 lần trên cùng một offer (số đo của John Caples trong ngành quảng cáo thư trực tiếp — giữ làm mốc định hướng về *tầm quan trọng của tiêu đề*, không phải lời hứa cho mọi thị trường). Công thức chủ: **[động từ hành động] + [kết quả cụ thể] + [mốc thời gian hoặc tương phản]**, kiểu "Giao trong ngày, không phải tuần sau". Sáu mẫu làm việc:

- **Cụ thể:** một con số cộng một chi tiết không ai ngờ (chiếc đồng hồ điện của Ogilvy) — người đọc tự kết luận thay vì bị thuyết phục.
- **Câu chuyện:** "Họ [nghi ngờ] khi tôi [hành động]… nhưng khi tôi [kết quả]".
- **Câu hỏi:** "Bạn có [vất vả quen thuộc]?" — tự lọc đúng người đọc.
- **Biến đổi:** "Từ [trạng thái tệ] đến [trạng thái tốt]".
- **Ngược dòng:** thách thức một niềm tin người đọc vốn đã nửa tin nửa ngờ — và bắt buộc phải trả lời được trong thân bài.
- **Lời khách:** chính câu của khách trong VoC, cắt gọt nhẹ.

Tiêu đề hỏng vì: khôn mà không rõ, mơ hồ thay vì cụ thể, nói về công ty thay vì người đọc, hoặc không chừa gì để khám phá tiếp.

### Mở đầu, vòng lặp và nhịp

Câu đầu tiên có một việc: làm người đọc đọc câu thứ hai. Các nước đi làm việc được: thách thức trực tiếp, câu chuyện vào thẳng cảnh, lời thú nhận, một kết quả cụ thể, câu hỏi khớp đúng thực tế của họ, một câu ngắn trơn tru. Cấm: "Trong thời đại hối hả ngày nay", "Bạn đã sẵn sàng nâng tầm…?", "Đừng tìm đâu xa", "Hãy cùng khám phá", và bất cứ câu nào vừa với mọi doanh nghiệp.

Vòng lặp mở (open loop — hứa một thông tin cụ thể rồi để sau mới trả) kéo người đọc đi tiếp: "điều thứ ba là lý do người ta đổi hẳn sang bên này". Mọi vòng đã mở đều phải đóng, vòng nhỏ đóng trong vài đoạn. Nhịp phải thay đổi: một câu móc ngắn, một câu dài hơn cho hơi thở, một câu ngắn chốt. Kẻ giết nhịp: thuật ngữ phải dừng lại để hiểu, đoạn văn tường, lạc đề, và các câu có cùng một hình dạng nối tiếp nhau.

### Nỗi đau bằng con số

Vấn đề được lượng hoá thì thấy giải quyết được và mua được: "4 giờ dựng trang + 6 giờ viết bài + 4 giờ nối thanh toán = 14 giờ trước khi bán được món đầu tiên". Hoặc cảnh sống làm họ *cảm* được. Số về doanh nghiệp phải là số thật của nó; kịch bản giả định thì đóng khung rõ là kịch bản ("giả sử mỗi tháng bạn gửi 20 hoá đơn…").

### Bằng chứng, câu chuyện và loại trừ

- **Lời khách là ca nghiên cứu thu nhỏ:** trạng thái trước, hành động, kết quả cụ thể, thời gian, phản ứng cảm xúc. Không bao giờ *viết hộ* lời khách — chỉ trích lời thật, có phép.
- **Câu chuyện người sáng lập** (khởi đầu khiêm tốn, vật lộn, khám phá, kết quả, offer) là thành phần dựng niềm tin mạnh nhất trên trang của người sáng tạo/chủ shop. Lấy câu chuyện thật; không bịa.
- **Loại trừ** ("không dành cho bạn nếu…") nâng độ tin cậy của mọi thứ còn lại. Gồm ít nhất một mục thật sự làm mất khách.

### Nút kêu gọi hành động (CTA)

CTA yếu ra lệnh ("Gửi", "Tìm hiểu thêm"); CTA mạnh nói điều sắp xảy ra ("Gửi cho tôi bài học đầu tiên", "Báo giá cho tôi trong 2 phút", "Nhắn ngay, có người thật trả lời"). Dưới nút, một dòng giảm ma sát đánh đúng phản đối đang sống: bảo đảm, con số người đã dùng, thời gian cần, "không cần thẻ". Lặp lại cùng một câu CTA xuống suốt trang — đổi chữ giữa chừng làm nó đọc như hai offer khác nhau.

### Giọng và dấu hiệu văn AI

Giọng lấy từ hồ sơ của `brand-voice` khi có; danh sách "dấu hiệu văn AI" tiếng Việt đầy đủ cũng ở skill đó. Ngay trong copy, cắt thêm các lỗi copy điển hình: từ rỗng kiểu "mở khoá", "bứt phá", "thay đổi cuộc chơi", "chúng tôi tự hào", "đối tác tin cậy của bạn"; khẩn cấp giả; claim rào đón ("có thể giúp bạn phần nào…"); mọi gạch đầu dòng mở đầu giống hệt nhau; văn không co gọn tự nhiên như người nói. Đọc to lên: nghe như "đang viết quảng cáo" thay vì một người đang nói thì viết lại đoạn đó.

### Copy cho shop và dịch vụ có địa điểm ở VN

Người mua VN trên điện thoại quyết trong vài giây và liên hệ bằng **nhắn tin trước, gọi điện sau** — khác hẳn mẫu dịch vụ địa phương Mỹ lấy cuộc gọi làm trung tâm. Các quyết định đổi theo:

- **Tiêu đề gọi tên dịch vụ/sản phẩm và khu vực, rồi hứa đúng một điều trên một đòn bẩy** mà shop *đã* làm được (claim gate áp dụng như thường): tốc độ ("Đặt trước 15h, giao trong ngày tại Hà Nội"), rõ giá ("Giá in trên hộp là giá bạn trả, không phụ phí gói quà"), bảo đảm ("Đến trễ giờ hẹn, miễn phí giao"), bằng chứng ("4,9 từ 1.200+ đánh giá trên Shopee" — chỉ khi đúng số thật), khu vực phục vụ. Đòn bẩy hay thiếu nhất là rõ giá.
- **Màn hình đầu trên điện thoại gánh toàn bộ lập luận:** dịch vụ + khu vực, lời hứa, bằng chứng, và nút nhắn Zalo/Messenger nổi ngang hàng nút gọi, ghi rõ điều xảy ra khi chạm ("Nhắn Zalo — trả lời trong 15 phút giờ làm việc"). Dòng "uy tín — chất lượng — tận tâm" để ở dải tin cậy chữ nhỏ bên dưới, không bao giờ làm tiêu đề.
- **Loại việc quyết định độ dài:** việc gấp thì copy ngắn tối đa (không có gì để đọc trước nút nhắn); việc chờ được một ngày cần giá hoặc cách tính giá, cửa sổ thời gian và đánh giá; việc có kế hoạch cần phương pháp, bằng chứng việc tương tự, điều kiện bảo hành và FAQ dài hơn.
- **Lời khách ghi tên + khu vực** và nêu trạng thái trước, thời gian, giá có khớp báo giá không.
- Khung khối đầy đủ và kỷ luật khớp lời hứa cho trang đích của shop nằm ở `references/ngu-phap-khoi.md` (khối 1 và khối 8) và `landing-page`.

## Pha 3 — Biến thể

Mặc định sinh biến thể (yêu cầu tài sản đơn lẻ gọn thì bỏ qua và nói rõ).

**Tiêu đề: 5–10 bản**, trải các khung (lợi ích trực tiếp, tò mò, bằng chứng, ngược dòng, câu chuyện, lời khách; với shop địa phương thì trải 5 đòn bẩy ở trên) cộng các bản lai. Đánh số, đánh dấu bản chọn, mở đầu bằng một khối chọn nhanh:

```
CHỌN NHANH
★ "{tiêu đề}"
  → Hợp nhất cho: {ai đang đọc và họ đến từ đâu, nói bằng lời thường}
  → Vì sao: {một câu}
Xem cả {N} biến thể ở dưới.
```

Mọi biến thể đều phải qua claim gate; biến thể chỉ chạy được nhờ tính năng chưa có thì thuộc danh sách "To make this true", không nằm trong bộ biến thể.

**Thân: 2–3 biến thể** cho trang. A — bản kiểm soát (bản thẳng của góc đã chọn). B — mở đầu ngược dòng hoặc đảo ngược rủi ro (hợp người đọc hoài nghi và thị trường bão hoà). C — mở đầu bằng bằng chứng mạnh nhất (hợp người đọc đã biết sản phẩm và mua có kế hoạch). Sau mỗi bản một ghi chú: góc, hợp cho ai, đề xuất kiểm chứng thế nào.

**Dòng tiêu đề email: 5–7 bản** (lợi ích trực tiếp, tò mò, nhá câu chuyện, câu hỏi, ngược dòng), đánh dấu bản chọn. **Quảng cáo:** một bộ cho mỗi hook (câu móc), ghi kèm bên cạnh tiêu đề trang đích mà nó bắt buộc phải khớp.

## Pha 4 — Cổng

**Kiểm claim chạy trước, đạt hay trượt.** Đặt bảng sự kiện cạnh bản copy. Mọi claim trong tiêu đề, tiêu đề phụ, thân, offer, bảo đảm và dòng dưới CTA đều truy được về một sự kiện. Một claim không nguồn là trượt cổng bất kể điểm số: cắt nó hoặc chuyển sang "To make this true".

**Nạp `references/neo-hieu-chuan.md` trước khi chấm.** Chấm mà không có neo thì điểm trôi về phía nịnh. Chấm biến thể được đề xuất theo thang 1–10 trên bảy chiều:

| Chiều | Câu hỏi |
|---|---|
| Rõ ràng | Người đọc đang xao nhãng có nắm được thông điệp cốt lõi trong một lượt đọc không? |
| Cụ thể | Số thật, chi tiết có tên, cơ chế cụ thể? |
| Giọng | Một con người nhận diện được, hay một uỷ ban? |
| Khát khao | Trạng thái "sau" là một khoảnh khắc hình dung được, hay một tính từ? |
| Bằng chứng | Mọi claim có bằng chứng tồn tại thật đỡ không? |
| Khẩn cấp | Có lý do thật để hành động ngay không? |
| Nhịp chảy | Mỗi dòng có kéo sang dòng tiếp theo, từ tiêu đề tới CTA không? |

**Chưa có bằng chứng** (offer mới): chấm Bằng chứng là `n/a`, giữ claim nhỏ tiếng đúng mức bằng chứng đang có, và chấm sáu chiều còn lại trên thang 48/60.

**Vòng lặp:** chiều nào dưới 7 hoặc tổng dưới 56/70 thì chỉ viết lại các chiều yếu rồi chấm lại. Khoảng ba lượt là trần; quá đó, nút thắt nằm ở offer hoặc kho bằng chứng chứ không nằm ở chữ — nói thẳng điều đó trong một câu. Không bao giờ bịa khan hiếm để nâng điểm Khẩn cấp (một dòng "cái giá của việc không làm gì" nói nhỏ tiếng chấm được 6–7, và như thế là ổn), và không bao giờ chấm Bằng chứng trên bằng chứng người dùng chưa cung cấp.

**Điểm số không vào sản phẩm bàn giao.** Bảng điểm và lịch sử chấm nằm trong file brief (lượt đầy đủ) và không ở đâu khác. File copy và phần tóm tắt trao đổi chỉ mang bản copy, danh sách "To make this true" và một ghi chú bằng chứng ngắn. Ngoại lệ duy nhất: khi người dùng yêu cầu "chấm bản này" thì bảng điểm chính là thứ được yêu cầu.

**Kiểm khớp lời hứa (trang, quảng cáo, email trỏ tới trang):** đặt nguồn gửi (quảng cáo/email/bài đăng) cạnh màn hình đầu của trang. Offer và lời hứa phải xuất hiện bằng cùng câu chữ. Lệch là trượt cổng bất kể điểm số.

## Pha 5 — Viết cho cả người đọc là AI

Người mua ngày càng hỏi trợ lý AI "cái này có đáng tin không?", "giá thế này có hợp lý không?" trước khi mua, và trợ lý đọc trang thay họ. Nó giữ sự kiện, bỏ tính từ — nên copy xây bằng tính từ sẽ bị tóm tắt thành con số không.

- Làm mọi claim lớn **sống sót được qua diễn đạt lại**: cụ thể, kiểm chứng được, gắn cơ chế. "Hoá đơn trung vị được trả trong 9 ngày (n = 1.400 người dùng)" sống sót; "thanh toán nhanh như chớp" bốc hơi. Claim lớn thì trích nguồn ngay trong câu.
- Viết FAQ cho đúng các phản đối một trợ lý AI sẽ nêu ra: giá thật, điều kiện hoàn/ huỷ, sản phẩm không dành cho ai, so với phương án hiển nhiên thì khác gì. Với shop có địa điểm: phí giao, nhanh tới đâu, bảo đảm gì, phục vụ khu vực nào, trả góp ra sao.

## Kiểm chứng A/B

Đề xuất 2–4 phép thử. Thứ tự ưu tiên: tiêu đề, khung offer, cấu trúc bằng chứng, CTA, thân. Một biến cho mỗi phép thử. Dưới khoảng 1.000 lượt xem mỗi tuần, các tinh chỉnh nhỏ không bao giờ đạt kết quả đọc được — chỉ thử những thay đổi lớn (góc khác, mở đầu khác) và nói thẳng điều đó. Đo hành động sinh tiền (đơn, đăng ký, tin nhắn/liên hệ thật), không đo lượt bấm. Không bao giờ dự phóng con số tác động; nêu giả thuyết và chỉ số đo. Khung kinh tế của phép thử (chi bao nhiêu, phán quyết thế nào) thuộc `budget-planning` và `performance-review`.

## Từ copy sang trang

Kiến trúc trang và khâu dựng nằm ở `landing-page`. Copy qua cổng xong thì đề xuất bàn giao, chuyển sang: đường dẫn file copy, mức nhận thức hoặc loại việc, nguồn traffic kèm nguyên văn nguồn gửi, và danh sách biến thể. **File copy là hợp đồng; bản dựng bị đối chiếu với nó.**

## Đầu ra

Lưu vào thư mục tài liệu của goal/dự án đang làm (theo quy ước file của nhà), không dựng cây thư mục riêng:

- `brief.md` (chỉ lượt đầy đủ): góc đã chọn, mức nhận thức, nguồn traffic và lời hứa của nó, bằng chứng VoC, bảng sự kiện, lịch sử chấm điểm — đây là file làm việc.
- File copy: `trang-dich.md` / `trang-ban.md` / `email-{slug-tieu-de}.md` / `quang-cao-{nen-tang}-{bien-the}.md` / `bai-dang-{nen-tang}-{mo-ta}.md`. Đầu mỗi file copy ghi các trường bàn giao: loại, chiến dịch, mức nhận thức, nguồn traffic, biến thể, số từ, ngày — để `landing-page` dựng đúng hợp đồng.

Nội dung bàn giao là chính bản copy, rồi **"To make this true"** (khi có), rồi một ghi chú bằng chứng ngắn: các claim dựa trên gì (brief, trang hiện tại, bao nhiêu đánh giá, nguồn có ngày) và điều người dùng nên kiểm lại trước khi đăng. Không bảng điểm, không nhãn khung lý thuyết, không đường dẫn script trong sản phẩm bàn giao — trừ khi người dùng yêu cầu chấm điểm.

**Khi người dùng sửa bản copy:** áp dụng sửa đổi, rồi làm nó dính lại — ghi một gold case (ví dụ mẫu đã được duyệt) và 1–3 câu kiểm tra dạng có/không vào sổ learnings của goal theo định dạng của `performance-review`, và xác nhận trong một dòng. Trước khi giao bất kỳ bản nào, tự trả lời các câu kiểm tra đó trong im lặng và sửa mọi câu trả lời "không".

## Bản đồ references

| File | Nội dung | Khi nạp |
|---|---|---|
| `references/ngu-phap-khoi.md` | Ngữ pháp khối 8 việc của một trang: mỗi khối nợ người đọc gì, mẫu làm việc, lỗi hỏng của từng khối, checklist rà trang đã viết xong | Khi viết trang đích/trang bán dài, offer stack, bảo đảm, mục giá, FAQ; hoặc rà một trang có sẵn |
| `references/neo-hieu-chuan.md` | Neo hiệu chuẩn chấm 7 chiều: cặp ví dụ 3/10 vs 8/10 bằng sản phẩm VN hư cấu, cách dùng neo, việc phải làm sau khi chấm | Bắt buộc trước mọi lượt chấm ở Pha 4 và mọi yêu cầu "chấm bản này" |
| `references/playbook-co-dien.md` | Playbook cổ điển rút gọn: 5 mức nhận thức Schwartz chi tiết, Hopkins, Ogilvy, Halbert, Caples, Sugarman, Collier; ngân hàng công thức tiêu đề; câu mở đầu; vòng lặp tò mò; kỹ thuật nhịp chảy | Khi viết dài (trang bán, chuỗi email) hoặc đào sâu tiêu đề |
| `references/vi-du-hieu-chuan-vn.md` | Ba ví dụ trước/sau kiểu VN: sổ quà tặng bán trên sàn, trang generator của hub sản phẩm số, shop dịch vụ giao nhanh tại địa phương — kèm ghi chú claim nào bị chặn và vào "To make this true" ra sao | Lần đầu làm một dạng việc; khi cần thấy chuẩn "trước/sau" trước khi viết |

## Kiểm chứng & giới hạn

- **Ví dụ trong references là hư cấu để dạy nghề.** Mọi con số trong `neo-hieu-chuan.md` và `vi-du-hieu-chuan-vn.md` đều là số bịa cho sản phẩm bịa, ghi rõ tại chỗ — không được chép vào copy thật và không phải bằng chứng cho bất kỳ tuyên bố nào. Copy thật chỉ dùng số của chính doanh nghiệp, qua claim gate.
- **Số liệu của các bậc thầy là số của ngành quảng cáo thư trực tiếp Mỹ thế kỷ trước** (tiêu đề kéo hơn 19,5 lần của Caples, "5 lần người đọc tiêu đề so với thân bài" của Ogilvy): giữ làm mốc định hướng về nguyên tắc, không hứa hẹn cho thị trường VN và không trích như nghiên cứu hiện hành.
- **Giới hạn ký tự, định dạng quảng cáo và chính sách nội dung của từng nền tảng thay đổi theo thời gian:** kiểm tra tài liệu chính thức của nền tảng tại thời điểm chạy; skill này giữ kỷ luật kiểm tra, không giữ con số.
- **Copy không cứu được offer yếu.** Vòng chấm quá ba lượt mà điểm không lên thì nút thắt ở offer/bằng chứng — nói thẳng và chuyển việc về `offers`/`product-marketing`, không đánh bóng chữ tiếp.
- Câu chữ quảng cáo ở VN còn chịu quy định pháp luật về quảng cáo và bảo vệ người tiêu dùng (cấm khẳng định "nhất", "số 1" không căn cứ, cấm so sánh trực tiếp kiểu hạ thấp đối thủ…): khi copy sắp đăng công khai mà có claim so sánh/superlative, đối chiếu qua `vn-law-check` trước khi chốt.

## Điểm agent hay đoán sai

- Viết tiêu đề từ tính năng và ngôn ngữ của công ty thay vì đào VoC trước — copy nghe như mọi đối thủ và không câu nào là của khách.
- Để một claim không nguồn ở lại bản chốt vì "nghe hay" hoặc kèm ghi chú "giả định" — cổng không có ngoại lệ bằng ghi chú; cắt hoặc chuyển "To make this true".
- Nâng cấp sự kiện khi diễn đạt lại ("đa số" thành khẳng định toàn thể, ngày gửi thành ngày nhận, 4,9 thành "gần 5 sao") — mỗi lần viết lại mạnh lên một nấc là một lần lách cổng.
- Bịa khan hiếm/khẩn cấp để qua cổng điểm Khẩn cấp, hoặc chấm Bằng chứng trên bằng chứng chưa ai cung cấp — cả hai đều là tự lừa, và người đọc định giá nó như lời nói dối rồi trừ vào mọi claim còn lại.
- Giao bảng điểm và nhãn khung lý thuyết trong sản phẩm bàn giao — điểm số là việc nội bộ của vòng sửa; khách chỉ nhận copy, danh sách "To make this true" và ghi chú bằng chứng, trừ khi họ yêu cầu chấm.
- Viết CTA ra lệnh ("Gửi", "Đăng ký ngay") và quên dòng giảm ma sát dưới nút — nút bấm là nơi phản đối đang sống bị trả lời, không phải chỗ ra lệnh.
- Chép ví dụ hư cấu trong references (số 4.000 cuốn, giá $19…) vào copy thật như thể là sự kiện của doanh nghiệp — ví dụ chỉ dạy hình dạng câu, sự kiện phải lấy từ bảng sự kiện của chính việc đó.
- Lặp lại toàn văn claim gate của `offers` vào brief hay ghi chú như một cổng thứ hai — cổng có một bản có thẩm quyền duy nhất; skill này chỉ thực thi nó tại điểm viết.
