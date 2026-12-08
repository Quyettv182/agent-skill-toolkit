# Danh mục finding — mỗi vấn đề nghĩa là gì, khi nào nâng/hạ mức, sửa thế nào

> **Credits:** rút gọn từ `references/checks.md` của skill `site-audit`, boringmarketer/boring-marketing-skills · MIT

Nạp file này ở Pha 3, trước khi quyết định finding nào vào danh sách đầu. Mỗi mục: mức mặc định, quan sát sinh ra nó, khi nào nâng/hạ mức, điểm mù đã biết, hướng sửa. Tên mục và nhãn mức trong file này là từ vựng làm việc nội bộ — **không bao giờ xuất hiện trong báo cáo cho chủ site** (báo cáo viết bằng lời thường, xem Pha 5 của SKILL.md).

Thang mức: **nghiêm trọng** (ngăn Google hoặc khách tới site/trang tiền) · **cao** (tốn khả năng hiển thị trên trang quan trọng) · **trung bình** (thật nhưng khoanh được) · **thấp** (đáng làm khi tiện) · **thông tin** (một sự kiện hoặc một lựa chọn, không phải vấn đề). Nhiều mục tăng một mức khi chạm trang tiền.

## Nhóm 1 — Được thu thập và được lập chỉ mục

- **Trang chủ không tới được** (nghiêm trọng). Trang chủ không trả 2xx kèm HTML cho lượt đọc của mình. Trước khi báo cáo, mở bằng trình duyệt thật: nếu ở đó mở được, máy chủ/CDN đang từ chối crawler lạ — đó là finding khác và phải nói rõ là cái nào. Sửa hosting/tường lửa/domain trước; mọi thứ khác vô nghĩa cho tới khi trang chủ tải được.
- **Lỗi chứng thư TLS** (nghiêm trọng). Kiểm tra chứng thư thất bại; trình duyệt hiện trang cảnh báo nên khách cũng bỏ đi. Gia hạn hoặc cài lại; phủ cả www lẫn domain trần.
- **Chưa HTTPS** (nghiêm trọng). Địa chỉ cuối của trang chủ là http://. Bật HTTPS ở host/CDN và chuyển hướng mọi URL http:// trong một hop.
- **Biến thể host lệch** (cao; thấp khi các biến thể về đích trong hơn một hop). Một trong http/https/www/domain trần không kết thúc ở địa chỉ chính. Biến thể nào tự trả nội dung là một site trùng. Một quy tắc 301 cho mỗi biến thể.
- **robots.txt lỗi** (nghiêm trọng). /robots.txt trả 5xx, 429 hoặc không trả lời. Google ngừng crawl khi robots lỗi (chi tiết ở `crawler-va-cong-cu-do.md`). 404 sạch thì ổn; lỗi thì không.
- **robots.txt là trang HTML** (trung bình). Thường là CMS bắt mọi đường dẫn. Google khi đó không thấy quy tắc nào: không gì bị chặn, nhưng cũng không gì được khai.
- **Thiếu robots.txt** (thấp). Crawler coi như cho phép tất cả; chi phí duy nhất là không khai được sitemap. Không bao giờ đưa vào danh sách đầu.
- **robots.txt quá lớn** (trung bình). Trên 500 KiB; Google bỏ qua phần còn lại.
- **robots chặn Googlebot khỏi gốc** (nghiêm trọng). Googlebot không được fetch `/`. Thường là quy tắc của bản staging (`Disallow: /`) bị đưa lên site thật. Quan sát phải trích đúng dòng quy tắc.
- **robots chặn các trang** (cao; nghiêm trọng trên trang tiền). Googlebot bị chặn khỏi các trang được ít nhất hai trang khác liên kết tới, có trong sitemap, hoặc là trang chính. Đường quản trị/giỏ hàng/tài khoản/tìm kiếm được loại có chủ đích. Lưu ý cơ chế: chặn đọc không đồng nghĩa chặn lập chỉ mục — URL bị chặn vẫn có thể xuất hiện trong kết quả nhưng không có mô tả.
- **robots chặn tài nguyên** (trung bình). File CSS/JS trên site bị chặn với Googlebot (thường là quy tắc WordPress cũ trên /wp-includes/), khiến Google kết xuất trang mà không có bố cục.
- **noindex trên trang tiền** (nghiêm trọng). Trang tiền, hoặc gần như mọi trang, mang noindex (meta robots, thẻ googlebot, hoặc header X-Robots-Tag). Khi gần như mọi trang cùng noindex, tìm *một công tắc*: WordPress — Settings → Reading → "Discourage search engines from indexing this site"; cài đặt staging trên host; mặc định của plugin SEO cho một loại bài. Ở Wix/Squarespace/Webflow là tuỳ chọn ẩn-khỏi-tìm-kiếm trong cài đặt SEO của trang. Sửa xong thì yêu cầu lập chỉ mục lại các trang chính trong Search Console.
- **noindex trên trang thường** (trung bình). Thường là cố ý (trang cảm ơn, ưu đãi cũ). Liệt kê và để chủ site xác nhận; không xếp cao khi chưa có lý do.
- **Soft 404** (trung bình). URL bịa trả 200 kèm trang. Google có thể đối xử với trang mỏng thật giống vậy. Máy chủ phải trả 404 cho URL không tồn tại trong khi vẫn hiển thị trang thân thiện.
- **Chữ dựng bằng JavaScript** (cao khi phần lớn trang hoặc trang chủ dính, còn lại trung bình). HTML thô dưới ~50 từ nội dung nhưng có script/gốc ứng dụng rỗng. Các kiểm tra nội dung bỏ qua các trang này. Muốn kết luận về nội dung phải có bản đã kết xuất. Hướng sửa: kết xuất phía máy chủ (SSR) hoặc tiền kết xuất (pre-rendering) — tài liệu của framework dùng sẽ nêu đúng cài đặt.
- **Chuyển hướng bằng meta refresh** (trung bình). Thay bằng 301.

## Nhóm 2 — Sitemap

Bản thích nghi đọc sitemap thật (kể cả sitemap index và file nén nếu đọc được) nên các finding này dựa trên nội dung file, không dựa vào việc URL có tồn tại không.

- **Thiếu sitemap** (trung bình). Không khai trong robots.txt và không có ở /sitemap.xml hay /sitemap_index.xml. Site nhỏ liên kết nội bộ tốt vẫn được tìm thấy, nên hiếm khi là mục top 3. Hầu hết CMS/plugin SEO tự sinh; nộp trong Search Console và khai trong robots.txt.
- **Sitemap không phân tích được** (cao). File tải được nhưng không phải sitemap (HTML, XML hỏng, DOCTYPE lạ). Google không dùng được.
- **Sitemap có lỗi hình thức** (thấp). URL thuộc host khác, http trên site https, lastmod ở tương lai, mục thiếu URL.
- **Sitemap chưa khai trong robots.txt** (thấp). Sửa một dòng.
- **Trang noindex nằm trong sitemap** (cao; nghiêm trọng với trang tiền). Sitemap nói "hãy lập chỉ mục" còn trang nói "đừng". Quyết định từng trang phía nào đúng. Số đếm chỉ phủ các URL sitemap đã fetch trong lượt; sitemap lớn thì là mẫu.
- **URL trong sitemap không trả 200** (trung bình với chuyển hướng, cao với lỗi). Chỉ liệt kê URL cuối cùng.
- **URL trong sitemap bị robots chặn** (cao).
- **URL trong sitemap bị canonical đi nơi khác** (trung bình).
- **Trang lập chỉ mục được nhưng vắng trong sitemap** (thấp). Chỉ báo cáo khi cả lượt duyệt lẫn sitemap đều được đọc trọn.

## Nhóm 3 — Canonical

- **Canonical mâu thuẫn** (cao). Hai canonical khác nhau trên một trang (hai thẻ, hoặc thẻ và header Link lệch nhau). Thường do hai plugin, hoặc theme cộng plugin.
- **Canonical trỏ đích hỏng** (cao; nghiêm trọng trên trang tiền). Canonical trỏ tới URL chuyển hướng, lỗi, hoặc noindex.
- **Canonical ra domain khác** (cao; nghiêm trọng khi trang chủ dính). Trừ khi nội dung được đăng lại có chủ đích, hãy tìm: host staging, domain cũ, hoặc template chép từ site khác.
- **Canonical sang trang khác trong site** (trung bình; cao trên trang tiền). Trang tự khai trang khác là bản chính nên Google được yêu cầu lập chỉ mục trang kia. URL có tham số trỏ về bản sạch là bình thường, loại ra.
- **Thiếu canonical** (thấp). Google tự chọn. Vệ sinh, không phải việc sửa.
- **Canonical tương đối** (thông tin). Vẫn chạy, nhưng URL tuyệt đối an toàn hơn.

## Nhóm 4 — Liên kết và mã trạng thái

- **Liên kết nội bộ hỏng** (cao; nghiêm trọng khi liên kết nằm trong menu, trên trang chủ, hoặc trên nửa site). Đích trả 4xx/5xx. Finding ghi bao nhiêu trang trỏ tới mỗi đích. Sửa một liên kết menu là sửa toàn site.
- **Lỗi máy chủ 5xx** (cao). Mở thử một URL bằng trình duyệt trước khi báo cáo — có thể chỉ là trục trặc thoáng qua lúc thu thập.
- **Vòng lặp chuyển hướng** (cao). Không bao giờ về đích.
- **Chuỗi chuyển hướng** (trung bình). Từ hai hop trở lên. Trỏ URL cũ thẳng tới trang cuối.
- **Liên kết trỏ tới trang chuyển hướng** (thấp). http://, thiếu dấu gạch cuối, đường cũ. Sửa menu và footer trước.
- **Trang mồ côi** (trung bình; thấp khi lượt thu thập bị cắt trần). Trang trong sitemap mà không trang đã đọc nào liên kết tới. Bằng chứng yếu khi mẫu bị cắt — nói rõ.
- **Trang sâu** (thấp). Hơn 3 lần nhấp từ trang chủ.
- Trang từ chối lượt đọc của mình (401, 403, 429) hoặc không trả lời thì nằm ở trạng thái *chưa kiểm được*, không bao giờ ghi là hỏng. Chúng có thể mở bình thường với người và với Google.

## Nhóm 5 — Trên trang

- **Thiếu title** (cao, tăng mức trên trang tiền). Trang lập chỉ mục được mà không có thẻ title.
- **Title trùng** (trung bình). Nhiều trang dùng chung một title, thường là mặc định của template.
- **Độ dài title** (thấp). Trên 60 hoặc dưới 30 ký tự. Trang trí; Google vẫn viết lại nhiều title. Không bao giờ là việc sửa top 5.
- **Thiếu/trùng mô tả (meta description)** (thấp). Ảnh hưởng đoạn trích hiển thị, không ảnh hưởng hạng.
- **Thiếu H1** (trung bình). Trang có chữ mà không có H1.
- **Nhiều H1 / cấu trúc tiêu đề** (thông tin). Ổn với hầu hết site.
- **Thiếu viewport** (cao, tăng mức trên trang tiền). Không có meta viewport nên điện thoại kết xuất trang desktop thu nhỏ.
- **Thiếu lang** (thông tin).
- **Ảnh thiếu alt / thiếu kích thước** (thấp); **ảnh định dạng cũ** (thông tin). Pixel theo dõi và fallback trong noscript được bỏ qua.
- **Anchor text rỗng hoặc "click here"** (thấp).
- **Thiếu thẻ chia sẻ** (thấp). Trang tiền thiếu og:title/og:image sẽ hiện bản xem trước trần trụi khi được chia sẻ.
- **Vệ sinh URL** (thông tin). Chữ hoa, gạch dưới, URL rất dài. Không bao giờ đổi tên URL đang chạy chỉ vì mục này.

## Nhóm 6 — Nội dung

- **Nội dung mỏng** (trung bình; cao khi trang chủ hoặc từ ba trang dịch vụ/địa điểm trở lên bị mỏng). Dưới ~300 từ nội dung chính (đã trừ menu/footer) trên trang lập chỉ mục được. Trang liên hệ được loại. Số từ là đại diện: đọc một ví dụ trước khi gọi là mỏng — trang dịch vụ 250 từ kèm khoảng giá và form đặt lịch có thể đã làm tròn việc.
- **Nội dung trùng** (trung bình; cao khi chạm trang tiền). Chữ chính giống hệt trên từ hai trang lập chỉ mục được trở lên.
- **Nội dung gần-trùng** (trung bình). Cặp trang mà vân tay chữ gần như khớp; ca kinh điển là trang theo thị trấn chỉ thay tên thị trấn. Việc viết lại thuộc `local-seo-plan` (kỷ luật chống trang mồi).
- **Tín hiệu nội dung trên bài viết** (thấp): thiếu ngày hiển thị, nội dung cũ, thiếu tác giả, thiếu khối trả lời tự đứng được, ít bằng chứng (số liệu/trích dẫn/nguồn ngoài). Chỉ tính cho bài viết từ 300 từ trở lên. Dùng để brief các đợt làm mới nội dung ở `seo-content`, không làm mục trong danh sách đầu — trừ khi việc kinh doanh của site chính là nội dung của nó.

## Nhóm 7 — Quyền vào của crawler AI

Đối chiếu hai lớp: robots.txt nói gì (nhóm quy tắc quyết định cho từng tên) và biên CDN/tường lửa làm gì (kiểm tra ở biên ở quy trình thu thập). Vai trò từng crawler ở `crawler-va-cong-cu-do.md`.

- **Crawler tìm kiếm AI bị chặn** (cao khi chặn hẳn, trung bình khi chặn một phần). OAI-SearchBot, Claude-SearchBot hoặc PerplexityBot bị chặn trong robots.txt. Xác nhận doanh nghiệp muốn hiện diện AI trước, rồi mới đề xuất gỡ các nhóm đó.
- **Crawler fetch-theo-người-dùng bị chặn** (trung bình). ChatGPT-User, Claude-User, Perplexity-User bị chặn. Một số fetcher loại này có thể không tôn trọng robots.txt (xem file sự kiện), nên quy tắc robots có thể kém quan trọng hơn một lần chặn ở biên.
- **Bingbot bị chặn** (cao). Cắt cả Bing lẫn các câu trả lời Copilot xây trên Bing.
- **Bị chặn ở biên** (cao). Trang chủ trả 200 cho trình duyệt nhưng từ chối yêu cầu mang tên crawler tìm kiếm/hỗ trợ (403, 429, 503, trang thách thức, hoặc trang gần rỗng). Độ tin cậy là "yêu cầu đóng thế" — luôn ghi kèm. Header máy chủ lộ CDN nào thì nêu cài đặt cần kiểm ở CDN đó trong hướng sửa.
- **Crawler huấn luyện bị chặn** (thông tin). GPTBot, ClaudeBot, Google-Extended, CCBot và các crawler huấn luyện khác bị từ chối. Đây là *lựa chọn* của chủ site. Nhắc một lần để chủ site biết, kèm câu nó không ảnh hưởng tìm kiếm AI.
- **Thiếu llms.txt** (thông tin). Vệ sinh tuỳ chọn, hiệu quả chưa được kiểm chứng — xem giới hạn ở SKILL.md.

## Nhóm 8 — Dữ liệu cấu trúc và thực thể

Nạp `schema-va-thuc-the.md` trước khi đề xuất bất kỳ markup nào.

- **Lỗi cú pháp schema** (trung bình). JSON-LD không phải JSON hợp lệ thì mọi công cụ đều bỏ qua. Nguyên nhân thường gặp: hai đối tượng dán vào một thẻ script, thừa dấu phẩy cuối, thẻ script chưa đóng.
- **Schema thiếu trường cơ bản** (thấp). Thiếu @context hoặc thuộc tính tối thiểu của loại.
- **Markup FAQ không hiển thị** (trung bình). Câu hỏi trong markup không có trong chữ HTML của trang. Câu hỏi nạp bằng JavaScript sẽ bị phép kiểm này bỏ sót — kiểm trang đã kết xuất trước khi báo cáo.
- **Loại schema đã chết** (thông tin). Markup HowTo — kết quả giàu của nó đã bị gỡ từ 2023.
- **Thiếu schema doanh nghiệp** (thấp). Trang chủ không khai doanh nghiệp bằng Organization hoặc LocalBusiness.
- **Thực thể không nhất quán** (thấp; trung bình với doanh nghiệp địa phương khi số điện thoại lệch nhau). Nhiều tên doanh nghiệp hoặc số điện thoại khác nhau trên các trang. Số theo dõi cuộc gọi (call-tracking) có thể là cố ý — hỏi trước khi gọi là lỗi.
- **Thiếu sameAs / review tự khen trong schema / không có dữ liệu cấu trúc nào** (thông tin).

## Nhóm 9 — Tốc độ, bảo mật, đa ngôn ngữ

- **Máy chủ chậm** (trung bình). Thời gian phản hồi trên 1,8 giây ở ít nhất một phần năm số trang, đo từ nơi audit chạy. Một vị trí, một thời điểm — nói rõ.
- **Core Web Vitals kém** (trung bình; cao trên trang chủ hoặc trang tiền). Dữ kiện khách thật ở phân vị 75 nằm trong dải kém của LCP, INP hoặc CLS. Các "cơ hội" PageSpeed trả về nêu các đòn bẩy lớn nhất.
- **Core Web Vitals mức cần cải thiện** (thấp). Dải giữa.
- **Lab chậm** (thấp). Không có dữ kiện khách thật; một lần tải mô phỏng bị chậm. Không bao giờ viết "khách phải chờ" chỉ từ dữ kiện lab.
- **Nội dung hỗn hợp (mixed content)** (cao khi script/style/frame nạp qua http:// — trình duyệt sẽ chặn; thấp với ảnh và media).
- **Thiếu HSTS** (thấp).
- **Lỗi hreflang** (trung bình). Thiếu x-default, trang không tự liệt kê chính nó, hoặc bản ngôn ngữ không liên kết ngược lại. Chỉ áp cho site có dùng hreflang.

## Ghi chú xếp hạng chéo nhóm

- Cùng một nguyên nhân sinh nhiều finding thì gộp thành một mục trong báo cáo (noindex + có trong sitemap; một mục menu hỏng sinh 20 liên kết hỏng).
- Mức trong file này là mặc định cho trang thường; khi finding chạm trang tiền, nâng theo ghi chú của mục và theo thứ tự 7 tầng ở Pha 4 của SKILL.md.
- Finding nào mình chưa tự nhìn một ví dụ bằng mắt thì chưa vào danh sách đầu (Pha 3 của SKILL.md).
