# Sự kiện về crawler, CDN và công cụ đo tốc độ — bản chụp tĩnh

> **Credits:** rút từ `references/crawler-facts.md` của skill `site-audit`, boringmarketer/boring-marketing-skills · MIT

Nạp file này trước khi mô tả bất kỳ crawler nào làm gì, CDN nào chặn gì theo mặc định, hay PageSpeed đo được và không đo được gì.

**Kỷ luật bản chụp:** mọi sự kiện dưới đây là trạng thái tại thời điểm thích nghi (2026-11-24), tổng hợp từ tài liệu chính thức của các nhà cung cấp tại thời điểm đó. Chúng **không tự làm mới**. Trước khi dùng một sự kiện cụ thể (hành vi một crawler, mặc định của một CDN, tình trạng một API) cho một quyết định thật, kiểm chứng lại từ trang chính thức của nhà cung cấp đó và ghi ngày kiểm chứng vào báo cáo. Tên crawler mới xuất hiện sau thời điểm này sẽ vắng mặt ở đây — thấy tên lạ trong robots.txt thì tra tài liệu của hãng sở hữu, không đoán vai trò của nó.

## Bảng crawler

| Tên trong robots.txt | Hãng | Việc của nó | Tôn trọng robots.txt | Chặn nó thì mất gì |
|---|---|---|---|---|
| Googlebot | Google | Tìm kiếm, gồm AI Overviews và AI Mode | Có | Google Search |
| Google-Extended | Google | Chỉ là mã điều khiển (không có user-agent riêng): huấn luyện Gemini và grounding trong Gemini Apps/Vertex AI | Có | Huấn luyện và grounding Gemini. Google nói không ảnh hưởng việc được đưa vào hay xếp hạng trên Google Search |
| Bingbot | Microsoft | Tìm kiếm cho Bing và Copilot | Có | Bing và câu trả lời Copilot |
| OAI-SearchBot | OpenAI | Tìm kiếm trong ChatGPT | Có (mất khoảng 24 giờ để có hiệu lực) | Trang không được hiện làm nguồn trong câu trả lời tìm kiếm của ChatGPT; OpenAI nói chúng vẫn có thể xuất hiện dạng liên kết điều hướng |
| ChatGPT-User | OpenAI | Fetch một trang khi một người nhờ ChatGPT hoặc một GPT tuỳ chỉnh | OpenAI nói quy tắc robots.txt có thể không áp cho các lần thăm do người dùng khởi xướng này | ChatGPT không mở được trang cho người đang hỏi |
| GPTBot | OpenAI | Huấn luyện | Có | Chỉ huấn luyện; OpenAI tuyên bố mỗi cài đặt độc lập |
| Claude-SearchBot | Anthropic | Lập chỉ mục nội dung để cải thiện kết quả tìm kiếm của Claude | Có | Anthropic nói chặn nó có thể làm giảm khả năng hiển thị và độ chính xác trong kết quả tìm kiếm của Claude |
| Claude-User | Anthropic | Fetch một trang khi một người nhờ Claude | Có | Claude không lấy được trang cho người đang hỏi |
| ClaudeBot | Anthropic | Huấn luyện | Có (đọc cả Crawl-delay) | Chỉ huấn luyện; không ngăn Claude-SearchBot hay Claude-User |
| PerplexityBot | Perplexity | Hiện và liên kết site trong tìm kiếm Perplexity; không dùng cho huấn luyện | Có (tới 24 giờ) | Trang không được hiện trong câu trả lời Perplexity |
| Perplexity-User | Perplexity | Fetch một trang cho câu hỏi của một người | Perplexity nói fetcher này nhìn chung bỏ qua robots.txt | Chỉ chặn ở biên mới ngăn được nó |
| Applebot-Extended | Apple | Mã điều khiển cho huấn luyện | Chưa đọc lại tại thời điểm thích nghi | Huấn luyện của Apple |
| CCBot | Common Crawl | Bộ dữ liệu crawl mở mà nhiều mô hình huấn luyện trên đó | Chưa đọc lại tại thời điểm thích nghi | Các bộ dữ liệu huấn luyện |
| meta-externalagent | Meta | Huấn luyện | Chưa đọc lại tại thời điểm thích nghi | Huấn luyện của Meta |
| Bytespider | ByteDance | Huấn luyện | Chưa đọc lại tại thời điểm thích nghi | Huấn luyện của ByteDance |
| Amazonbot | Amazon | Câu trả lời Alexa và việc với mô hình | Chưa đọc lại tại thời điểm thích nghi | Các trợ lý của Amazon |

Các hàng Googlebot, Bingbot, OpenAI và Anthropic, Perplexity có nguồn từ trang của chính các hãng. Các hàng ghi "chưa đọc lại" (Applebot-Extended, CCBot, meta-externalagent, Bytespider, Amazonbot và các crawler huấn luyện nhỏ hơn như cohere-ai, AI2Bot, Timpibot, FacebookBot) thì **đọc trang của hãng trước khi khẳng định** một trong số chúng hành xử thế nào.

Kết luận thực hành cho doanh nghiệp muốn được tìm thấy: cho nhóm tìm kiếm và fetch-theo-người-dùng vào; nhóm huấn luyện là một lựa chọn tách biệt, không làm site biến mất khỏi tìm kiếm AI. Các hãng xác minh crawler của mình bằng dải IP đã công bố (OpenAI và Perplexity công bố danh sách JSON), nên quy tắc tường lửa chỉ tin user-agent thì lừa được, còn quy tắc kiểm IP sẽ từ chối một yêu cầu đóng thế chỉ mang cái tên — đây là lý do kiểm tra ở biên luôn là bằng chứng có điều kiện.

## Cách Google đọc robots.txt

Từ đặc tả robots.txt của Google:

- **Mã trạng thái.** 2xx: dùng quy tắc. 3xx: Google đi theo ít nhất năm hop rồi coi như 404. 4xx trừ 429: coi như không có robots.txt, tức không hạn chế crawl nào. 5xx (và timeout, lỗi DNS, lỗi kết nối — đều tính là lỗi máy chủ): 12 giờ đầu Google ngừng crawl site; 30 ngày tiếp theo dùng bản tốt gần nhất đã lưu (chưa có bản lưu thì coi như không hạn chế); sau 30 ngày, nếu site vẫn sống thì hành xử như không có robots.txt, site không sống thì ngừng crawl. Mã 503 được thử lại thường xuyên.
- **Dung lượng.** 500 KiB; nội dung sau giới hạn bị bỏ qua.
- **Trường.** user-agent, allow, disallow, sitemap. Google không hỗ trợ Crawl-delay (crawler khác, gồm ClaudeBot, có đọc). Dòng lạ bị bỏ qua, và một dòng sitemap nằm giữa các dòng user-agent không làm tách nhóm.
- **Nhóm.** Một crawler đi theo nhóm cụ thể nhất có nêu tên mã sản phẩm của nó, không phân biệt hoa thường. Nhiều nhóm cho cùng một tên được gộp. Nhóm có tên và nhóm `*` **không bao giờ được gộp**: crawler đã được nêu tên ở bất cứ đâu thì bỏ qua toàn bộ quy tắc `*`.
- **Ưu tiên quy tắc.** Đường khớp dài nhất thắng; hoà thì phía ít hạn chế hơn (allow) thắng. `*` khớp mọi ký tự, `$` neo cuối. Quy tắc không có đường thì bị bỏ qua — `Disallow:` để trống nghĩa là cho phép tất cả.
- Google thường lưu đệm robots.txt tối đa 24 giờ.

Từ tài liệu giới thiệu robots và trang noindex của Google: một URL bị Disallow vẫn có thể được lập chỉ mục nếu các trang khác liên kết tới nó; và noindex chỉ có tác dụng khi trang *không* bị robots chặn, vì crawler không fetch được trang thì không bao giờ thấy thẻ đó. Muốn giữ một trang ngoài kết quả: dùng noindex, không dùng Disallow.

## CDN và crawler AI

- **Cloudflare** (trang chính sách truy cập cho AI Crawler và Agent): chính sách đặt theo hành vi (Search, Agent, Training) với các hành động Block, Block on pages with ads, Allow, và Disallow (chỉ Training, được ghi vào robots.txt). Với domain mới, cả ba hành vi mặc định là Allow. Chặn Training cũng chặn các crawler đa năng dùng cho cả huấn luyện lẫn tìm kiếm. Các zone cũ có thể còn cài đặt "Block AI bots" đời trước hoặc robots.txt do Cloudflare quản lý (managed robots.txt), vốn chèn một khối chặn có dấu `# BEGIN Cloudflare Managed content` cấm các crawler huấn luyện (GPTBot, ClaudeBot, Google-Extended, CCBot…) và thêm dòng `Content-signal: search=yes, ai-train=no`. Bot Fight Mode cũng có thể thách thức crawler. Khi audit gặp khối do Cloudflare quản lý, ghi nhận nó và các dòng content-signal.
- Các CDN và tường lửa khác (Akamai, Fastly, Vercel, Sucuri, Wordfence…) có quy tắc bot riêng; file này **không khẳng định** mặc định của chúng. Nêu tên CDN mà header máy chủ trỏ tới và cho chủ site biết cài đặt bot của nó nằm ở đâu.

## Đo tốc độ: PageSpeed Insights và Chrome UX Report

Cách gọi thủ công khi cần số:

- **PageSpeed Insights API:** `GET https://www.googleapis.com/pagespeedonline/v5/runPagespeed?url=<URL>&strategy=mobile` (thêm `&key=<khoá>` nếu có). Chạy được không cần khoá nhưng hạn mức dùng chung không khoá thường xuyên cạn và trả lỗi quota — gặp lỗi đó thì ghi Core Web Vitals vào "chưa kiểm chứng được", không thay bằng phỏng đoán. Google khuyến nghị dùng khoá cho các truy vấn thường xuyên/tự động.
- **Dữ kiện khách thật đang rời khỏi API PageSpeed:** trang hướng dẫn của Google cho biết họ dự định ngừng đưa dữ kiện Chrome UX Report vào PageSpeed Insights API và khuyến nghị dùng CrUX API thay thế. Quy trình đúng: đọc dữ kiện field từ PageSpeed khi nó còn ở đó, và lấy từ CrUX API khi có khoá.
- **CrUX API:** `POST https://chromeuxreport.googleapis.com/v1/records:queryRecord?key=<khoá>` với thân `{"url": "...", "formFactor": "PHONE"}` hoặc `{"origin": "..."}`. Cần khoá Google Cloud đã bật Chrome UX Report API; miễn phí, 150 truy vấn/phút mỗi dự án. Trả 404 nghĩa là trang hoặc origin đó không đủ lưu lượng để có dữ kiện.
- Dữ kiện field phủ 28 ngày gần nhất ở phân vị 75, và chỉ tồn tại cho trang/origin có đủ lưu lượng Chrome. Dữ kiện lab là một lần tải mô phỏng duy nhất.
- **Ngưỡng (Google):** tốt là LCP trong 2,5 giây, INP dưới 200 ms, CLS dưới 0,1. Kém là LCP trên 4 giây, INP trên 500 ms, CLS trên 0,25.
- **Trọng lượng của chỉ số:** Google nói Core Web Vitals được hệ thống xếp hạng của họ sử dụng, điểm tốt không bảo đảm thứ hạng cao, và Google "luôn tìm cách hiện nội dung liên quan nhất, kể cả khi trải nghiệm trang dưới chuẩn". Tốc độ quan trọng nhất ở chỗ nó làm mất khách, không phải như một đòn bẩy xếp hạng thần kỳ. Mọi câu chữ trong báo cáo phải giữ đúng mức này.

## Dữ liệu cấu trúc và file AI

Mang sang từ sự kiện tìm kiếm AI của cùng thư viện nguồn (đã kiểm chứng 2026-09-02 tại thời điểm đó; kiểm chứng lại khi dùng):

- Kết quả giàu FAQ đã bị gỡ cho mọi site từ 2026-05-07; giá trị còn lại của markup FAQ là một cấu trúc hỏi–đáp sạch. Kết quả giàu HowTo đã kết thúc năm 2023.
- Hướng dẫn của Google về tính năng AI nói không cần markup đặc biệt nào, và llms.txt không cần cho Google Search; chưa hãng nào xác nhận thưởng cho llms.txt.
- Trong một phép thử có đối chứng ghép cặp, schema trên trang tự nó không cho thấy lực nâng trích dẫn nào.

## Nguồn chính thức để kiểm chứng lại

- Crawler của OpenAI: developers.openai.com/api/docs/bots
- Crawler của Anthropic: trang hỗ trợ "Does Anthropic crawl data from the web…" trên support.claude.com
- Crawler của Perplexity: docs.perplexity.ai, mục Perplexity Crawlers
- Crawler phổ biến của Google (Googlebot, Google-Extended): developers.google.com/crawling/docs/crawlers-fetchers/google-common-crawlers
- Đặc tả robots.txt của Google: developers.google.com/crawling/docs/robots-txt/robots-txt-spec
- Chính sách AI crawler và managed robots.txt của Cloudflare: developers.cloudflare.com/bots/additional-configurations/
- PageSpeed Insights API: developers.google.com/speed/docs/insights/v5/get-started
- CrUX API: developer.chrome.com/docs/crux/api
- Giới thiệu robots và chặn lập chỉ mục: developers.google.com/search/docs/crawling-indexing/
- Core Web Vitals và trải nghiệm trang: developers.google.com/search/docs/appearance/
