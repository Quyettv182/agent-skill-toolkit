---
name: "ai-search"
description: "Đo và sửa việc doanh nghiệp có được các công cụ tìm kiếm AI (ChatGPT, Perplexity, Gemini, Google AI Overviews) nhắc tên và trích dẫn khi khách hỏi câu hỏi mua hàng hay không: chấm 4 trạng thái CITED/MENTIONED/ABSENT/NOT OBSERVED trên các câu trả lời thật sự quan sát được, chẩn đoán 3 lớp (được tìm thấy / đáng trích / được trích ở nguồn ngoài), 6 nước đi sửa xếp theo đòn bẩy, và chế độ MONITOR chạy lại nguyên văn bộ câu hỏi để theo dõi thay đổi. Dùng khi cần biết AI có giới thiệu mình không, vì sao đối thủ được giới thiệu thay mình, làm sao để được AI trích dẫn, hoặc theo dõi trích dẫn AI theo tháng cho một doanh nghiệp, thương hiệu hay kênh nội dung"
---
# Được AI nhắc tên và trích dẫn (GEO/AEO)

> **Credits:** boringmarketer/boring-marketing-skills — skill `ai-search` (+ mảng kiểm tra câu trả lời AI của `positioning-angles`) · MIT

Một phần ngày càng lớn khách hàng không bao giờ nhìn thấy trang chủ của doanh nghiệp. Họ thấy một đoạn văn do trợ lý AI viết về ngành hàng — trong đó có vài cái tên và vài nguồn được trích — hoặc một danh sách ngắn ba đến năm doanh nghiệp kèm lý do cho từng cái tên. Skill này **đo xem doanh nghiệp có nằm trong đoạn văn đó không, chẩn đoán vì sao những cái tên thắng lại thắng, sửa những gì sửa được trên trang và hồ sơ sẵn có, rồi theo dõi kết quả**. Xong việc nghĩa là: một bản kiểm tra mà người khác chạy lại bằng đúng bộ câu hỏi đó cũng ra cùng kết quả, một kế hoạch sửa xếp theo đòn bẩy trích dẫn, và một bản kê trung thực về cái đã quan sát được và cái chỉ là đại diện (proxy). Khác SEO truyền thống ở đích đến: SEO xếp hạng một đường link; ở đây đích là **được AI nhắc tên và trích dẫn ngay trong câu trả lời**.

Thuật ngữ dùng trong skill, giải thích lần đầu:

- **GEO/AEO** (Generative Engine Optimization / Answer Engine Optimization): tối ưu để được các hệ AI trả lời (ChatGPT, Perplexity, Gemini, Google AI Overviews) nhắc tên và trích dẫn. Hai chữ viết tắt chỉ cùng một việc; skill này gọi chung là "tìm kiếm AI".
- **Trích dẫn (citation):** trang của chính doanh nghiệp xuất hiện trong danh sách nguồn của câu trả lời AI. Khác với **được nhắc tên (mention)**: AI nêu tên doanh nghiệp nhưng nguồn nó dựa vào là trang của người khác — người khác đang kể câu chuyện của mình thay mình.
- **Share of model (tỉ lệ hiện diện trong câu trả lời AI):** tỉ lệ câu trả lời đã quan sát được mà doanh nghiệp được trích dẫn, tính trên mẫu số là các câu trả lời *thật sự thu được* — không bao giờ tính trên số câu hỏi đã thử.
- **Khối trả lời (answer block):** đoạn 40–80 từ tự đứng được, đặt ngay dưới tiêu đề khớp với câu hỏi, trả lời thẳng câu hỏi đó. Đây là định dạng các hệ AI hay nhấc nguyên vào câu trả lời; ở hệ skill nhà, khối này đã là một mục trong cổng chất lượng cấp trang của `growth-hub` — skill này trỏ sang đó, không định nghĩa lại.
- **Câu mô tả (descriptor):** cụm từ ngắn AI gán cho một doanh nghiệp khi nhắc tới ("nổi tiếng vì giao nhanh", "hợp với ngân sách thấp"). Đó là một vị thế doanh nghiệp không tự chọn nhưng khách sẽ dùng để so sánh.

## Bốn trạng thái — thước đo của mọi chế độ

Mỗi câu trả lời đã quan sát, với mỗi thực thể (thương hiệu của mình và từng đối thủ), gán đúng một trạng thái:

| Trạng thái | Nghĩa |
|---|---|
| **CITED** | Trang của chính thực thể nằm trong nguồn được trích của câu trả lời |
| **MENTIONED** | Được nhắc tên, nhưng trang của mình không phải nguồn — người khác kể câu chuyện của mình |
| **ABSENT** | Câu trả lời đã quan sát được và thực thể không có mặt trong đó |
| **NOT OBSERVED** | Không thu được câu trả lời (hết lượt, lỗi, không truy cập được) — *không bao giờ* được tính là ABSENT |

Share of model = tỉ lệ câu trả lời đã quan sát mà thực thể ở trạng thái CITED; MENTIONED tính nửa. Báo cáo luôn kèm mẫu số ("được nhắc tên trong 7 trên 12 câu trả lời đã quan sát"), không bao giờ báo một phần trăm trần trụi.

## Ranh giới với các skill kề — đọc trước

| Skill | Câu hỏi của nó | Quan hệ với skill này |
|---|---|---|
| `growth-hub` | Chiến lược trang theo mẫu cho hub: trang nào đáng dựng, dữ kiện riêng nào là hào | Trang được trích dẫn là *đầu ra* của hub; cổng chất lượng cấp trang của nó (khối trả lời trước 40–80 từ nêu thực thể + dữ kiện, ≥3 dữ kiện riêng/trang) là điều kiện cần để trang có cơ hội được trích. Skill này đo kết quả ở tầng câu trả lời AI và báo ngược gap về cho hub |
| `seo-content` | Viết một bài thắng cả hai bảng: hạng Google + được AI trích | Gap thuộc loại "chưa có trang ứng viên" là việc của `seo-content`, không phải việc vá của skill này. Skill này chỉ vá trang đã có (retrofit) và ra brief cho tài sản dữ kiện |
| `site-audit` | Crawler có thấy và xếp hạng được site không (kỹ thuật) | Skill này có kiểm tra tầng "được tìm thấy" ở mức đủ chẩn đoán (robots.txt có chặn bot AI không, nội dung có trong HTML máy chủ trả về không); audit kỹ thuật sâu là việc của `site-audit` |
| `competitor-profiling` | Hồ sơ đối thủ đầy đủ: định vị, giá, kênh, quảng cáo | Đối thủ mới xuất hiện trong bảng trích dẫn là tín hiệu sớm nhất về đối thủ — chuyển tên đó sang `competitor-profiling` để mổ sâu, không tự kết luận về họ ở đây |
| `performance-review` | Đo hiệu quả sau khi chi bằng dữ kiện thật | Bài học (learnings) từ các lượt MONITOR được đề xuất sang `performance-review`, nơi sổ learnings sống; skill này không tự ghi vào sổ đó |
| `product-marketing` | Câu định vị chính thức của sản phẩm | Câu mô tả mà AI đang gán cho thương hiệu là dữ kiện đầu vào cho định vị; câu định vị muốn AI lặp lại phải là câu đã chốt ở `product-marketing` và được nói nguyên văn, nhất quán khắp nơi |

Với doanh nghiệp địa phương: phần sửa hồ sơ Google và hệ review thuộc skill hồ sơ Google & review của nhà (cụm địa phương); skill này đo và chẩn đoán ở tầng câu trả lời, rồi trỏ việc sang đó.

## Khi nào dùng, khi nào không

Dùng khi: cần biết trợ lý AI có giới thiệu mình cho câu hỏi mua hàng không; đối thủ liên tục được AI nhắc thay mình; sắp đầu tư nội dung cho hub/kênh và muốn một mốc nền (baseline) trích dẫn trước khi chi; theo dõi tháng về trích dẫn AI sau một đợt sửa.

Không dùng — và phải nói thẳng để khỏi tốn tiền — khi: (1) mô hình bán hàng là SKU thuần trên sàn (câu hỏi sản phẩm được giải quyết qua feed và sàn TMĐT; bề mặt của người bán là vệ sinh feed và lượng review, trừ ngoại lệ hướng dẫn chọn mua theo ngành hàng kèm dữ kiện thử nghiệm gốc); (2) thương hiệu không có chuyên môn hay dữ kiện nào bảo vệ được trong một ngành hàng tiêu dùng đối đầu trực diện — việc này khuếch đại thẩm quyền sẵn có, không chế ra thẩm quyền; (3) cần kết quả ngay trong quý từ vạch xuất phát — trích dẫn đi theo chu kỳ thu thập/lập chỉ mục lại tính bằng tuần đến tháng, và một tháng đọc số chủ yếu là nhiễu. Chi tiết ở `references/phan-doan-va-chong-hang-rom.md`.

## Luật đo — áp cho mọi chế độ, không co giãn

- **Lấy mẫu, không quét diện.** 10–15 câu hỏi là khoảng hữu ích. Đóng băng chúng *nguyên văn* trong bản kiểm tra; MONITOR lặp lại đúng danh sách đó.
- **Đếm trên cái đã quan sát.** Báo "được nhắc tên trong 7 trên 12 câu trả lời đã quan sát", không bao giờ báo "hiện diện 58%" trên số câu hỏi đã thử. Câu hỏi không thu được câu trả lời là NOT OBSERVED, không phải ABSENT.
- **Câu trả lời biến thiên giữa các lượt chạy.** Cùng một câu hỏi chạy lại chỉ trùng một thiểu số nguồn (số liệu ở file sự kiện). Chạy các câu hỏi quan trọng nhất hai lần hoặc trên nhiều engine, và coi một lượt chạy là một mẫu.
- **Khẳng định là về các câu trả lời đã thu,** không phải về "ChatGPT nghĩ gì". Luôn nói rõ engine nào, ngày nào, bối cảnh địa lý nào.
- **Thu thập thất bại không bao giờ là một phát hiện.** Hết giờ, hết lượt, trang không tải được đều là NOT OBSERVED. Tuyệt đối không viết "bạn vô hình" trên một lượt chạy có các lần thu thập lỗi/chưa quan sát, và không khẳng định một site bị chặn hay không đọc được chỉ vì lần fetch của chính mình thất bại.
- **Ba lớp bằng chứng, luôn ghi nhãn trong file ghi chép** (không đưa nhãn lớp vào báo cáo): (1) câu trả lời thật do người dùng dán vào từ ChatGPT/Perplexity/Gemini — bằng chứng gốc, thắng mọi lớp đại diện cho các câu hỏi đó; (2) **lớp truy hồi** — chạy câu hỏi dạng hội thoại qua tìm kiếm web để xem nguồn nào đang chi phối: đây là *đại diện* cho cách ChatGPT/Perplexity truy hồi, không phải câu trả lời trực tiếp của chúng, và báo cáo phải nói điều này một lần bằng lời thường; (3) **kiến thức mô hình** — tự trả lời từ kiến thức của mình xem sẽ nêu tên ai, theo thứ tự nào. Google AI Overviews: thu được thì ghi cả đoạn tổng quan và mọi URL được trích; không thu được thì ghi kết quả organic hàng đầu và đánh dấu là đại diện organic.

## Ba chế độ

| Cách gọi | Chế độ |
|---|---|
| Mặc định: đưa một tên miền, một thương hiệu, hoặc không gì cả | **AUDIT** |
| "tối ưu đi", "sửa đi", "làm llms.txt", "làm cho được trích dẫn" | **OPTIMIZE** — chưa có audit thì chạy AUDIT rút gọn trước |
| "theo dõi", "có gì thay đổi", hoặc lượt chạy theo lịch/không tương tác | **MONITOR** — không hỏi câu nào, bao giờ cũng vậy |

Việc hẹp ("mình có được trích cho câu hỏi này không?") thì thu một lần và trả lời một đoạn, không sinh file trừ khi được yêu cầu.

### AUDIT — Pha 1: dựng bộ câu hỏi

Bộ câu hỏi phải là **câu hỏi mua hàng tiếng Việt** — cách khách Việt thật sự gõ vào trợ lý AI — và với doanh nghiệp địa phương thì mọi câu hỏi ghi rõ thành phố/khu vực của Việt Nam (vd "ở Hà Nội", "quận Long Biên"). Câu hỏi không ghi nơi chốn sẽ được trả lời cho bất cứ nơi nào engine đoán người dùng đang ở, và kết quả đó là bằng chứng dán nhãn sai.

Nếu đã có bản đồ chủ đề/từ khoá (đầu ra của `seo-content` hoặc `growth-hub`): bắt đầu từ họ thương mại và họ so sánh trong đó, viết lại mỗi từ khoá thành câu hỏi khách sẽ gõ vào trợ lý — cách diễn đạt thay đổi tập nguồn được truy hồi, nên giữ cả hai dạng khi chúng có khả năng cho kết quả khác nhau. Nếu chưa có, suy ra từ định vị theo bốn loại, lệch về phía tiền:

1. **Ngành hàng:** "… nào tốt nhất cho <người mua>" (3–5 câu)
2. **So sánh:** "<thương hiệu> vs <đối thủ>", "lựa chọn thay thế <đối thủ dẫn đầu>" (2–4 câu)
3. **Vấn đề:** nỗi đau bằng lời của khách trước khi họ biết ngành hàng tồn tại (3–4 câu)
4. **Thương hiệu:** "<thương hiệu> là gì", "<thương hiệu> có đáng không", "thay thế <thương hiệu>" (2–3 câu)

Giữ bộ câu hỏi trên một chủ đề khi có thể: 15 câu về chủ đề doanh nghiệp quyết thắng có giá trị hơn 15 câu rải khắp mọi thứ nó bán, vì kết quả phải chọn được một nước đi sửa. Đừng bỏ các dạng thuần AI: câu hỏi dài, dạng trò chuyện, lượng tìm kiếm Google gần như bằng không — chúng thường quyết định ai được giới thiệu.

**Chạy phép thử thực thể trước.** Trước cả bộ câu hỏi, hỏi mỗi engine "<thương hiệu> là gì?" và "<tên miền> là gì?". Nếu câu trả lời mô tả một công ty khác, một sản phẩm trùng tên, hay thứ không liên quan, đó là phát hiện đầu tiên: chừng nào engine chưa gắn được cái tên với đúng site, không sửa nội dung nào cộng dồn được. Đồng thời ghi lại **câu mô tả nguyên văn** AI gán cho từng cái tên được nhắc và **các trục so sánh** câu trả lời dùng (giá, dễ dùng, hỗ trợ, tốc độ…) — đó là đồng thuận AI về ngành hàng, là dữ kiện đầu vào cho `product-marketing`: đừng đối đầu trực diện với đồng thuận (nó gọi kẻ dẫn đầu là "dễ nhất" thì góc "còn dễ hơn" bắt khách phải bác trợ lý của họ); hãy sở hữu một trục các câu trả lời đang bỏ trống, và nói câu mô tả mình muốn bằng đúng một câu chữ, nhất quán khắp nơi.

**Tập đối thủ:** 2–3 cái tên ngang hàng thật (hồ sơ ở `competitor-profiling` nếu có), không phải kẻ dẫn đầu mơ ước. Doanh nghiệp địa phương: top 3 map pack (khối 3 doanh nghiệp kèm bản đồ đầu kết quả Google) cho dịch vụ chính thường là tập đúng. Đây là câu hỏi duy nhất AUDIT được hỏi người dùng nếu chưa có dữ kiện.

**Nhánh địa phương:** thêm hai loại câu quan trọng ở địa phương: **khẩn cấp** ("<dịch vụ> <thành phố> còn mở bây giờ") và **chi phí** ("<việc> ở <thành phố> giá bao nhiêu"). Mẫu bộ câu hỏi 6 loại và bảng ghi chép ở `references/bo-cau-hoi-va-vi-du.md`. Lưu ý bề mặt: tính năng hỏi đáp AI trong Google Maps (Ask Maps) theo file sự kiện mới có ở Mỹ và Ấn Độ — **không áp cho VN**, không đưa vào kế hoạch thu thập ở VN.

### AUDIT — Pha 2: thu câu trả lời

Hỏi người dùng một lần trước khi thu: nếu họ dán được câu trả lời thật từ ChatGPT, Perplexity, Gemini cho 3–5 câu hỏi quan trọng nhất, các câu đó được chấm như bằng chứng gốc. Không chặn việc vì chờ việc này.

Trọng tâm nền tảng cho thị trường VN: **ChatGPT, Perplexity, Gemini là chính**; Google AI Overviews ghi nhận khi thu được, không thu được thì dùng đại diện organic và nói rõ. Mỗi câu hỏi thu theo ba lớp bằng chứng ở mục Luật đo. Với doanh nghiệp địa phương, cộng thêm **kiểm tra sự kiện sai**: mọi câu trả lời có nhắc doanh nghiệp đều phải đối chiếu từng trường — số điện thoại/Zalo, địa chỉ/khu vực phục vụ, giờ mở cửa, dịch vụ, giá, tên — với sự thật. Một câu trả lời AI đưa số điện thoại của doanh nghiệp này dưới tên doanh nghiệp khác là phát hiện tốn tiền thật, xếp trên mọi phần trăm.

Ghi một dòng bằng chứng cho mỗi câu hỏi vào file ghi chép (mẫu ở `references/bo-cau-hoi-va-vi-du.md`); file ghi chép lưu cùng thư mục đầu ra và không bao giờ dán vào báo cáo.

### AUDIT — Pha 3: chấm điểm

Trước khi chấm một khoảng trống, kiểm tra xem engine đã hiểu câu hỏi thành gì. Một thương hiệu vắng mặt trong "… tốt nhất" có thể vắng vì engine đọc thuật ngữ đó thành một ngành hàng khác — đó là phát hiện về nghĩa câu hỏi (query-sense), không phải khoảng trống hiện diện. Một câu trả lời không nêu tên doanh nghiệp nào cả là **ô trống**: không ai để đánh bật, và thường là thắng lợi rẻ nhất trong bộ.

Chấm theo bốn trạng thái cho từng câu hỏi × từng thực thể. Tính một doanh nghiệp là "được nhắc" chỉ khi các từ tên riêng đặc trưng của nó xuất hiện (bỏ từ địa danh và từ ngành: "An Phát" tính, "điện lạnh ở Long Biên" không tính), và khớp site của nó bất kể đuôi tên miền. Các doanh nghiệp câu trả lời thật sự nêu tên, trong từ hai câu trả lời trở lên, là tập đối thủ thật: thêm vào bảng kể cả khi không ai liệt kê trước. Báo share of model tổng và theo từng loại câu hỏi — thương hiệu thường được trích ở câu hỏi thương hiệu của chính mình và vắng ở câu hỏi ngành hàng, và con số ngành hàng mới định giá được cơ hội. Mỗi chỗ thương hiệu vắng mặt, nêu tên ai đang được giới thiệu thay.

Nhánh địa phương: báo theo engine và theo thành phố. Các engine bất đồng nhau và cách sửa khác nhau theo engine — một doanh nghiệp có thể là câu trả lời trong Perplexity và vô hình trong ChatGPT.

### AUDIT — Pha 4: chẩn đoán vì sao kẻ thắng thắng

Đọc `references/phan-doan-va-chong-hang-rom.md` trước pha này. Đọc mọi khoảng trống qua ba lớp, theo thứ tự, vì sửa sai lớp thì không có tác dụng:

1. **Được tìm thấy.** Engine có với tới và xếp hạng được trang tốt nhất của thương hiệu cho câu hỏi này không? Bot AI có được phép trong robots.txt không, nội dung có nằm trong HTML do máy chủ trả về không, và trang đứng hạng mấy ở bản tìm kiếm thường của câu hỏi (kiểm tra hạng theo đúng vị trí địa lý). Trên các bề mặt AI của Google, hạng organic nằm ở thượng nguồn của phần lớn trích dẫn: một trang ngoài nhóm kết quả đầu hiếm khi được nhấc lên dù định dạng tốt đến đâu.
2. **Đáng trích.** Trang có đưa ra câu trả lời đáng nhấc không? Kiểm tra theo thứ tự: khối trả lời tự đứng được ngay dưới tiêu đề khớp câu hỏi (định dạng đã có ở cổng chất lượng của `growth-hub`); dữ kiện gốc (con số do chính tác giả tạo ra, không phải gom về); câu trích được từ một người có tên + nguồn đứng sau các con số; thực thể được nêu tên nhất quán; ngày cập nhật nhìn thấy được và dữ kiện còn mới; có mặt trong cộng đồng (một chủ đề diễn đàn/cộng đồng nằm trong nguồn trích là nguồn *đánh bật được*); schema — ghi lại, nhưng nó là động lực yếu nhất.
3. **Được trích ở nguồn ngoài.** Các câu trả lời có dựa vào nguồn ngoài mà thương hiệu không có mặt không? Phân loại mọi nguồn được trích theo loại: bài tổng hợp/list, chủ đề cộng đồng, nguồn tham chiếu (Wikipedia, cơ quan nhà nước, tiêu chuẩn), site so sánh/review, trang sản phẩm/thương hiệu, danh bạ địa phương, video. Đếm số loại theo loại câu hỏi. Loại chi phối quyết định làn sửa: list và chủ đề cộng đồng nghĩa là phải *kiếm trích dẫn* (citation earning), nguồn tham chiếu nghĩa là việc thực thể, nội dung chung chung sao chép được nghĩa là cần dữ kiện gốc, trang sản phẩm nghĩa là chính trang đó thắng được.

Với mỗi câu hỏi có khoảng trống: fetch 3–5 trang đang thắng trích dẫn ở đó và viết đúng một dòng chẩn đoán — kẻ thắng có gì mà trang ứng viên tốt nhất (hoặc hồ sơ) của thương hiệu thiếu. Không có trang ứng viên nào cả là việc của `seo-content`, không phải retrofit — nói thẳng. Không khẳng định vì sao đối thủ thắng khi chưa đọc trang của họ; chưa đọc thì lý do là giả thuyết và ghi nhãn như vậy.

**Gán loại cho mọi phát hiện** để nước đi sửa suy ra từ chính phát hiện: **phòng thủ** (đang được trích, giữ lấy), **mở phạm vi** (được nhắc ở vài thị trấn/phân khúc, vắng ở số còn lại), **thiếu trang** (chưa có trang ứng viên), **trang không nhấc được** (trang có và có hạng, nhưng chôn câu trả lời), **khoảng trống nguồn ngoài** (câu trả lời đọc list/chủ đề/nguồn tham chiếu mà thương hiệu không có mặt), **sự kiện sai hoặc bị gộp** (câu trả lời nói sai về doanh nghiệp hoặc nhầm với doanh nghiệp khác), **chưa đo được** (lượt này không nhìn thấy, phải nói thành tiếng, không bao giờ im lặng bỏ qua). Phát hiện dạng phạm vi (có mặt ở nhà, vắng ở nơi khác) thì chạy bài khoan phạm vi (scope drill) trong file bộ câu hỏi trước khi đề xuất trang mới.

Đầu ra AUDIT: file `ai-search/audit-<YYYY-MM-DD>.md` trong thư mục tài liệu của dự án/goal đang làm (khoảng 1.200–2.500 từ), kèm file `ai-search/notes-<YYYY-MM-DD>.md` chứa dòng bằng chứng và mốc nền cho MONITOR. Khung báo cáo và ví dụ đoạn đọc (read) mạnh/yếu ở `references/bo-cau-hoi-va-vi-du.md`. Viết đoạn đọc: mở đầu bằng *ai đang thắng thay mình*, bằng lời của khách và có số liệu thu thập đỡ sau lưng — không bao giờ mở đầu bằng một điểm số. Chỉ gọi là khẩn cấp khi có ít nhất hai câu hỏi tiền đã quan sát cho thấy cùng một khoảng trống, hoặc một câu hỏi ý định cao trao khách của doanh nghiệp cho một đối thủ có tên; ngoài ra viết "việc này chưa có vẻ khẩn cấp" và đề xuất lần kiểm tra nhỏ nhất hữu ích tiếp theo. Đề xuất **một** nước đi; đường thứ hai chỉ xuất hiện khi nó thật sự ngang cơ đường đầu, không bao giờ là thực đơn ba món.

### OPTIMIZE — 6 nước đi sửa, xếp theo đòn bẩy

Chạy kế hoạch sửa của audit theo thứ tự đòn bẩy. Đọc `references/phan-doan-va-chong-hang-rom.md` trước khi đề xuất bất cứ thứ gì. **Sửa trước khi xây:** cải thiện hai trang đã có hạng thường là toàn bộ đề xuất của tháng, và đó là sản phẩm bàn giao thật. Khi các phát hiện cụm lại trên một chủ đề, các nước đi dưới đây là một đòn đánh, không phải các việc rời nhau.

**Nước 1 — Tài sản đáng trích (đòn bẩy cao nhất trên từng món).** Dữ kiện gốc của chính doanh nghiệp là động lực trích dẫn mạnh nhất: mọi câu trả lời AI đều cần một con số, và gần như không ai sở hữu một con số. Đề xuất 2–3 tài sản doanh nghiệp có thể công bố từ dữ kiện nó đã có (dữ kiện sử dụng, khảo sát khách, chỉ số giá, benchmark). Mỗi tài sản phải qua ba kiểm tra: **con số trả lời được** — rút được thành một câu AI nhấc đi được; **kề câu hỏi tiền** — trả lời hoặc đứng cạnh một câu hỏi tiền; **lặp lại được** mỗi năm, để độ mới cộng dồn. Đầu ra: brief một trang cho mỗi tài sản; việc viết trang thuộc `seo-content`. Với doanh nghiệp địa phương, tài sản thường nhỏ hơn mà vẫn đáng trích ngang: "việc X thật sự tốn bao nhiêu với khách ở <thành phố> năm nay, từ N ca thật" thắng mọi con số trung bình toàn quốc.

**Nước 2 — Vá khối trả lời (chỉ trang sẵn có).** Nội dung mới là việc của `seo-content`. Từ các phát hiện loại "trang không nhấc được", lấy các câu hỏi mà thương hiệu có trang ứng viên có hạng nhưng chưa đáng trích. Mỗi trang: một khối trả lời tự đứng được 40–80 từ ngay dưới tiêu đề khớp câu hỏi (đúng định dạng cổng chất lượng của `growth-hub` — trỏ sang đó, không định nghĩa lại ở đây). Câu đầu tiên trả lời luôn. Thực thể nêu tên đầy đủ (không "nó", không "công cụ của chúng tôi"). Một con số cụ thể kèm ngày tháng nếu có, và ghi nguồn của nó. Nơi nào có người thật của doanh nghiệp nói được, thêm một câu trích được ghi tên người nói. Không hâm nóng. Tiêu đề không khớp cách diễn đạt của câu hỏi thì sửa cả tiêu đề. Bàn giao dạng diff từng trang (tiêu đề trước/sau, khối trả lời, vị trí đặt) vào `ai-search/retrofits-<ngày>.md`.

**Nước 3 — Nhất quán thực thể và schema.** Sự mơ hồ bị loại khỏi cuộc chơi; bản thân schema gần như không làm trích dẫn nhúc nhích. Fetch trang chủ và 2–3 trang chính, rồi sửa: JSON-LD Organization (hoặc LocalBusiness) với tên pháp lý, URL, logo và `sameAs` trỏ mọi hồ sơ chính thức; markup Person cho tác giả có tên; một cách viết tên thương hiệu ở mọi nơi; và gỡ schema đã chết (không HowTo; FAQ markup chỉ ở nơi câu hỏi nhìn thấy được và phải nói trung thực giá trị hạn chế của nó; không thuộc tính `keywords` trong Article).

**Nước 4 — llms.txt.** Khung trung thực, ghi nguyên tinh thần này vào sản phẩm bàn giao: *llms.txt là một quy ước đang hình thành. Một số bot AI có đọc nó, chưa engine nào được xác nhận là thưởng cho nó, và Google nói không cần nó. Chi phí gần như bằng không và hiệu quả chưa chắc. Đáng làm ở mức giá này, không đáng tái cấu trúc bất cứ thứ gì vì nó.* Dựng từ cấu trúc site thật (`/sitemap.xml`): một H1 là tên site, một đoạn tóm tắt, rồi các mục liệt kê 10–30 trang chính dạng `- [Tiêu đề](url): một dòng`. Bàn giao file và vị trí đặt `<domain>/llms.txt`.

**Nước 5 — Quyền truy cập của bot và IndexNow.** ChatGPT truy hồi từ chỉ mục riêng của OpenAI, nên điều kiện tiên quyết là OAI-SearchBot và GPTBot được phép trong robots.txt và nội dung lõi nằm trong HTML do máy chủ trả về. Kiểm tra cả hai. IndexNow chạm tới Bing và Copilot và gần như miễn phí: đặt một file khoá tại `<domain>/<key>.txt` và ping mỗi lần đăng/cập nhật (`https://api.indexnow.org/indexnow?url=<url-trang>&key=<key>`). Google bỏ qua IndexNow. Ưu tiên plugin CMS nếu có sẵn.

**Nước 6 — Hiện diện cộng đồng (phán đoán, không phải chiến thuật).** Diễn đàn và cộng đồng mang một tỉ lệ trích dẫn thật, và cám dỗ là thao túng giả dạng cộng đồng (astroturfing). Chỉ tham gia nơi thương hiệu có vị thế chuyên môn thật, và không bao giờ giả dạng từ dưới lên: vị thế nghĩa là có người của doanh nghiệp trả lời được đúng câu hỏi của chủ đề đó bằng chuyên môn thật, và công khai tư cách khi thương hiệu được nhắc tới. Không tài khoản giả, không câu hỏi gieo sẵn, không thao túng bình chọn, không nhân viên không công khai tư cách đi giới thiệu sản phẩm. Nó rủi ro bị cấm, bị phơi bày và vướng quy tắc chứng thực (endorsement), và chủ đề được trích sống lâu hơn chiến dịch. Không ai có vị thế thật thì bỏ qua nước này và nói rõ.

**Nước sửa địa phương (nhánh địa phương):**
- **L1. Sửa sự kiện sai tại nguồn.** Với mỗi sự kiện sai, tìm nơi nó sống (hồ sơ Google, một danh bạ cũ, một trang cũ trên site, một site sao chép) và sửa ở đó, rồi hỏi lại câu hỏi sau vài tuần. Chỉ sửa site hiếm khi sửa được một câu trả lời đang đọc danh bạ.
- **L2. Nhất quán danh bạ.** Cùng tên, địa chỉ hoặc khu vực phục vụ, số điện thoại/Zalo, giờ mở cửa trên hồ sơ Google, Facebook Page, Zalo OA và các directory theo ngành dọc VN. Câu trả lời dựa vào các bề mặt này, và một số điện thoại sai ở một trong số chúng là một cuộc liên hệ mất.
- **L3. List và báo chí địa phương.** Nếu câu trả lời dựa vào các list "tốt nhất", dựng kế hoạch chen vào: đúng các list engine trích, ai vận hành từng list, họ đòi gì, và một bài chào sẵn có bằng chứng thật (review, số năm, giấy phép, một câu chuyện địa phương). Mọi đích đều là list đã tận mắt thấy được trích; liên hệ không biết thì ghi không biết, không đoán email. List trả tiền mới được vào thì nêu rõ là trả tiền. Không review giả, không giải thưởng giả. Không trả lời một khoảng trống dạng list bằng cách tự đăng list "tốt nhất ở <thành phố>" của chính mình: câu trả lời trích list của bên thứ ba.
- **L4. Một khối sự kiện trên site.** Một đoạn văn trơn, đáng trích trên trang giới thiệu hoặc liên hệ: dịch vụ, khu vực phục vụ, giờ, giấy phép, số năm hoạt động, cách liên hệ. Câu trả lời AI nhấc đúng loại đoạn này.
- **L5. Hồ sơ và review.** Các câu trả lời địa phương của Google đọc hồ sơ Google và review của nó — chuyển việc sang skill hồ sơ Google & review của nhà.

Đầu ra OPTIMIZE: file `ai-search/optimize-<YYYY-MM-DD>.md` với sản phẩm của từng nước đi (brief tài sản, diff retrofit, khối schema, llms.txt, thiết lập bot/IndexNow, phán đoán cộng đồng, nước sửa địa phương), việc hoàn chỉnh xếp trước.

### MONITOR — chạy lại nguyên văn, không hỏi câu nào

Khuôn này rút từ mẫu routine theo dõi trích dẫn AI của gói gốc: **chỉ báo cáo, không bao giờ đăng/gửi/chi tiền**, và báo cáo "không có thay đổi" là một báo cáo hoàn chỉnh hợp lệ.

1. **Mốc nền:** đọc file `notes-*.md` mới nhất và mục mốc nền của nó (danh sách câu hỏi nguyên văn, các engine, địa điểm, trạng thái theo câu hỏi theo thực thể, ngày thu). Không có file ghi chép thì dùng bảng điểm của `audit-*.md` hoặc `monitor-*.md` mới nhất. Không có cả hai thì viết báo cáo một đoạn nói AUDIT phải chạy trước, rồi dừng. Không bao giờ bịa bộ câu hỏi ở đây.
2. **Thu lại** bằng đúng các câu hỏi nguyên văn, đúng các engine, và với doanh nghiệp địa phương là đúng địa điểm. Địa điểm thay đổi thì phá vỡ phép so sánh: ghi lại thay vì diff.
3. **Diff** theo câu hỏi và thực thể: ĐƯỢC THÊM (absent/mentioned → cited), MẤT (cited → absent/mentioned), GIỮ, KHÔNG ĐỔI (absent cả hai lượt), KHÔNG XÁC ĐỊNH (một trong hai phía không quan sát được — một lần kiểm tra lại thất bại không bao giờ là MẤT), MỚI QUAN SÁT ĐƯỢC (lượt trước không quan sát được, nay có mặt — đó không phải "được thêm"), và **kẻ mới vào** (tên miền/doanh nghiệp nay thắng mà trước không có). Địa phương cộng thêm: sự kiện sai đã sửa, còn sai, mới sai. Trước khi gọi bất cứ thứ gì là cải thiện, tìm một lượt lặp không-đụng-gì (cùng câu hỏi hỏi lại khi không thay đổi gì) để xem tự nó đã dao động bao nhiêu. Theo dõi phát hiện *thay đổi*; nó không chứng minh nước sửa gây ra thay đổi — nói "sau khi nước sửa được đưa lên", không bao giờ "vì nước sửa".
4. **Báo cáo** vào `ai-search/monitor-<YYYY-MM-DD>.md`, theo thứ tự: **quyết định trước** (lượt trước đề xuất gì và nó ra sao: đã đưa lên, bị từ chối, còn mở), **một quyết định bây giờ** hoặc nguyên câu "Tháng này không có gì cần anh quyết định.", **cái đã thay đổi** (chỉ cái thay đổi: được thêm, mất, kẻ mới vào, sự kiện sai đã sửa hoặc mới sai), số lượng giữ so với tỉ lệ dao động nền trong file sự kiện, và các bài học đề xuất. Một tháng yên tĩnh là báo cáo hoàn chỉnh — nhưng chỉ khi lần thu lại thật sự thành công; lượt chạy có thu thập thất bại thì nói rõ cái nào trong ghi chú của báo cáo và không bao giờ tự gọi mình là yên tĩnh. Mất 1–2 trích dẫn trong một tháng là thời tiết. Chỉ gắn cờ một mẫu khi cùng một câu hỏi mất hai lượt liên tiếp, hoặc các mất mát cụm lại ở một loại câu hỏi. Theo dõi từng nước sửa của audit trên một dòng: đã lên kế hoạch, đã đưa lên, đang theo dõi, rồi thắng hoặc trượt, đọc ở mốc 2, 4 và 8 tuần sau khi đưa lên.
5. **Bộ câu hỏi chỉ cải thiện bằng đề xuất, không bao giờ sửa thầm,** và chỉ sau hai lượt chạy hoàn chỉnh: một doanh nghiệp mới được nêu tên trong hai lượt thì đáng được đề xuất thêm một câu hỏi so sánh; ba lượt không chuyển động thì đề xuất nhịp chậm lại. Người dùng duyệt; rồi bộ mới thành mốc nền mới, ghi nhãn như vậy — vì một bộ câu hỏi đã sửa đem so với bộ cũ là một mốc nền mới giả dạng xu hướng.
6. **Trí nhớ:** viết file `notes-<YYYY-MM-DD>.md` của lượt này kèm mục mốc nền (mốc nền mới chỉ sau khi thay đổi câu hỏi được duyệt). Bài học đề xuất chỉ viết cho các chuyển động có nguyên nhân truy được, đặt dưới mục "Bài học đề xuất" trong file báo cáo và chuyển sang `performance-review` — nơi sở hữu sổ learnings. Chỉ ghi thẳng vào sổ khi người dùng nói rõ.

## Các file tham chiếu

| File | Nội dung | Khi nào đọc |
|---|---|---|
| `references/su-kien-nen-tang-ai.md` | Bản chụp tĩnh các sự kiện về hành vi nền tảng AI (động lực trích dẫn, độ dao động, schema, đường lập chỉ mục) — số của tác giả/nghiên cứu Mỹ, **chưa kiểm chứng độc lập**, ghi ngày chụp | Đầu mọi chế độ, trước khi dùng bất cứ con số nào |
| `references/phan-doan-va-chong-hang-rom.md` | Thứ bậc đòn bẩy 5 tầng, danh sách nhận diện chào hàng rởm, khi nào không nên làm, khung kỳ vọng về traffic, cách đọc dao động trích dẫn | Trước Pha 4 của AUDIT và trước mọi đề xuất OPTIMIZE |
| `references/bo-cau-hoi-va-vi-du.md` | Mẫu bộ câu hỏi (4 loại chung + 6 loại địa phương), bảng ghi chép, khung báo cáo, ví dụ đoạn đọc mạnh/yếu và bản cập nhật MONITOR mẫu | Khi dựng bộ câu hỏi, viết báo cáo, viết bản MONITOR |

## Kiểm chứng & giới hạn

- **Lớp sự kiện nền tảng là bản chụp tĩnh, sẽ cũ đi.** File `references/su-kien-nen-tang-ai.md` chụp lại các file sự kiện của tác giả tại thời điểm thích nghi 2026-11-24, kèm ngày kiểm chứng gần nhất của chính tác giả và nhãn chưa kiểm chứng độc lập. Skill này **không tự làm mới** file đó; cập nhật là một lượt riêng có duyệt, đối chiếu nguồn chính thức. Trước một quyết định thật tốn tiền, kiểm chứng lại con số định dùng từ tài liệu chính thức của nền tảng hoặc nghiên cứu gốc.
- **Bối cảnh số liệu là Mỹ, không phải chuẩn VN.** Tỉ lệ zero-click, tỉ lệ trích dẫn, thị phần nguồn trong file sự kiện đến từ các nghiên cứu thị trường Mỹ do tác giả trích. Cách người dùng VN hỏi ChatGPT/Gemini/Perplexity bằng tiếng Việt và mức hiện diện của Google AI Overviews ở VN khác bối cảnh đó và **chưa được kiểm chứng tại thời điểm thích nghi** — bộ câu hỏi đo phải là câu hỏi mua hàng tiếng Việt theo thành phố VN, và không con số Mỹ nào được dùng làm mốc chuẩn cho kết quả VN.
- **Phần lớn lượt chạy là đại diện, không phải câu trả lời trực tiếp.** Trừ khi người dùng dán câu trả lời thật, lớp ChatGPT/Perplexity là truy hồi qua tìm kiếm web và lớp Google là đại diện organic. Báo cáo phải nói điều này một lần bằng lời thường; kết luận mạnh chỉ được phép trên phần đã quan sát thật.
- **Một lượt chạy là ảnh chụp thời tiết, không phải khí hậu.** Trích dẫn dao động theo tháng; một lần được thêm/mất giữa hai lượt phần lớn là nhiễu. Xu hướng qua từ 3 lượt tháng trở lên mới là tín hiệu.
- **Skill này đo và vá, không sản xuất nội dung mới.** Trang mới thuộc `seo-content`, chiến lược trang thuộc `growth-hub`, audit kỹ thuật sâu thuộc `site-audit`. Vượt ranh giới này là tự dựng hệ song song.

## Điểm agent hay đoán sai

- Báo một phần trăm hiện diện không kèm mẫu số, hoặc tính trên số câu hỏi đã *thử* thay vì số câu trả lời đã *quan sát được* — không mẫu số thì không có phát hiện.
- Đếm một lần thu thập lỗi/hết lượt thành ABSENT rồi kết luận "bạn vô hình" — thu thập thất bại là NOT OBSERVED, và kết luận vô hình trên một lượt chạy lỗi là bịa đặt.
- Chẩn đoán "thêm schema" trước khi đọc khối trả lời của trang đang thắng — thứ bậc đòn bẩy là định dạng → dữ kiện gốc → thực thể → schema; chẩn đoán ngược thứ tự là chẩn đoán sai lớp.
- Khẳng định vì sao đối thủ thắng khi chưa fetch và đọc trang của họ — chưa đọc thì đó là giả thuyết, phải ghi nhãn giả thuyết.
- Chép tỉ lệ zero-click/trích dẫn của Mỹ trong file sự kiện thành chuẩn cho thị trường VN, hoặc trích chúng như sự thật đã kiểm chứng — chúng là số của tác giả, nhãn chưa kiểm chứng, bối cảnh Mỹ.
- Tự ý sửa bộ câu hỏi trong MONITOR để kết quả đẹp hơn, hoặc gọi một lần thu lại thất bại là "mất trích dẫn" — bộ câu hỏi chỉ đổi bằng đề xuất được duyệt và thành mốc nền mới.
- Đề xuất llms.txt như một đòn bẩy trích dẫn, hoặc hứa "đảm bảo được trích dẫn" — llms.txt là việc gần như không tốn gì với hiệu quả chưa chắc; không ai kiểm soát được một đường truy hồi–sinh văn xác suất.
- Đưa Ask Maps vào kế hoạch thu thập cho doanh nghiệp VN — theo file sự kiện nó mới có ở Mỹ và Ấn Độ; bề mặt VN là ChatGPT/Perplexity/Gemini và Google.
- Lấp khoảng trống dạng list bằng cách tự đăng list "tốt nhất" của chính doanh nghiệp, hoặc bịa liên hệ của người vận hành list — câu trả lời trích list bên thứ ba, và liên hệ không biết thì ghi không biết.
