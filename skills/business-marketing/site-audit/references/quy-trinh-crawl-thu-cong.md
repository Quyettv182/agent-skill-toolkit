# Quy trình thu thập thủ công — thay script crawl

> **Credits:** phương pháp rút từ script `crawl_audit.py` (3.381 dòng) của boringmarketer/boring-marketing-skills · MIT

Script gốc làm các việc: đọc robots.txt và mọi sitemap, fetch trang chủ, duyệt liên kết cùng site theo chiều rộng trộn mẫu sitemap, kiểm tra đích liên kết chưa đọc, so cách trang chủ trả lời trình duyệt và từng crawler AI, thăm dò soft 404, tìm llms.txt/ai.txt, gọi PageSpeed. File này viết lại đúng các việc đó thành quy trình agent làm bằng fetch/đọc/grep. Script gốc **không được mang sang và không được chạy** trong skill này; nó ở quarantine, tầng tham khảo, là ứng viên cho một lượt thử cô lập riêng được duyệt nếu sau này cần crawl tự động ở quy mô lớn.

Khác biệt phải ý thức: script đọc được hàng trăm trang đều tay; quy trình thủ công đọc ít trang hơn và mệt hơn ở các phép đếm toàn site. Vì vậy kỷ luật độ phủ (bước 9) là một phần của phương pháp, không phải phụ lục.

## Bước 0 — Chuẩn bị sổ làm việc

Mở file ghi chú làm việc của lượt chạy. Ghi: URL gốc, ngày giờ, chế độ (đầy đủ/nhanh), trần trang (đầy đủ ~200, nhanh ~20), danh sách trang tiền (từ Pha 1 của SKILL.md). Mọi bước dưới đây ghi kết quả thô vào sổ này; báo cáo cuối chỉ lấy phần đã qua Pha 3–4.

Nhận diện trang tiền khi chưa có danh sách: đường dẫn chứa các mẫu kiểu services/products/pricing/booking/quote/locations/contact (và bản tiếng Việt: dich-vu, san-pham, bang-gia, dat-lich, lien-he, khu-vuc) được coi là trang tiền; các mẫu utility (cart, checkout, thank-you, privacy, terms, search, tag/, author/, page/) và auth (login, account, wp-admin…) bị loại khỏi hầu hết các kiểm tra nội dung — chúng noindex hoặc mỏng là bình thường.

## Bước 1 — robots.txt

Fetch `/robots.txt` và ghi: mã trạng thái, dung lượng, nội dung đầy đủ.

- Trả 5xx/429/không trả lời → finding robots lỗi (nghiêm trọng): Google ngừng crawl khi robots.txt lỗi. 404 sạch thì ổn (coi như không có quy tắc). Trả về một trang HTML → robots là trang web (CMS bắt mọi đường dẫn) — Google coi như không có quy tắc.
- Dung lượng trên 500 KiB → phần vượt bị Google bỏ qua.
- Với từng crawler quan tâm (Googlebot, Bingbot, và các crawler AI ở `references/crawler-va-cong-cu-do.md`), tự áp quy tắc: lấy nhóm cụ thể nhất nêu tên crawler đó (không phân biệt hoa thường; nhiều nhóm cùng tên thì gộp); crawler đã có nhóm riêng thì **bỏ qua hoàn toàn nhóm `*`**; trong nhóm, đường khớp dài nhất thắng, hoà thì Allow thắng; `*` khớp mọi ký tự, `$` neo cuối đường. Kiểm tra ít nhất: đường `/`, các đường trang tiền, và các đường tài nguyên (CSS/JS) nếu nghi bị chặn.
- Ghi lại các dòng `Sitemap:` được khai cho bước 2.

## Bước 2 — Sitemap

Fetch từng sitemap được khai trong robots.txt; không có thì thử `/sitemap.xml` và `/sitemap_index.xml`.

- Sitemap index thì fetch tiếp các sitemap con (giới hạn theo trần trang của lượt).
- File `.gz`: nếu công cụ đọc giải nén được thì đọc; không thì ghi "chưa đọc được nội dung" vào sổ độ phủ — không đoán.
- Kiểm tra hình thức bằng đọc/grep: có phải XML sitemap thật không (hay HTML/XML hỏng); URL thuộc host khác; URL http trên site https; ngày `lastmod` ở tương lai; mục thiếu URL.
- Đếm tổng URL. Giữ danh sách URL làm một nguồn ứng viên cho bước 3 và làm mẫu đối chiếu ở bước 6 (trang trong sitemap mà không trang nào liên kết tới; URL trong sitemap bị noindex/chặn/404 — kiểm bằng cách lấy mẫu các URL sitemap chưa xuất hiện trong lượt duyệt liên kết).

## Bước 3 — Duyệt trang theo chiều rộng

Bắt đầu từ trang chủ. Hàng đợi theo nguyên tắc: trang được nhiều trang đã đọc trỏ tới nhất đi trước; trộn một phần URL từ sitemap vào hàng đợi để không bỏ sót phần site ít liên kết. Tôn trọng robots.txt cho chính mình và giữ nhịp thưa (SKILL.md, Pha 1 mục 3). Dừng ở trần trang hoặc khi hàng đợi cạn; ghi rõ đã dừng vì lý do nào.

Với mỗi trang, fetch bản HTML thô và trích bằng đọc/grep:

| Trường | Cách trích | Ghi chú |
|---|---|---|
| Mã trạng thái + chuỗi chuyển hướng | Từ phản hồi fetch | Đếm số hop; vòng lặp thì ghi vòng lặp |
| Title | Thẻ `<title>` | Thiếu/trùng/độ dài |
| Meta robots + thẻ googlebot riêng + header X-Robots-Tag | Grep `name="robots"`, `name="googlebot"`, header phản hồi | Nguồn của noindex — ghi đúng nguồn nào |
| Canonical | Thẻ `<link rel="canonical">` và header Link | Có hai canonical lệch nhau không; đích có ổn không |
| H1 | Thẻ `<h1>` | Thiếu/nhiều |
| Viewport | Grep `name="viewport"` | Thiếu trên trang tiền là việc lớn |
| Ngôn ngữ | Thuộc tính `lang` của thẻ html | Mức thông tin |
| Dữ liệu cấu trúc | Các khối `<script type="application/ld+json">` | Kiểm cú pháp JSON bằng mắt/parser có sẵn; loại schema; có khối doanh nghiệp không |
| Nội dung chính | Phần chữ ngoài menu/footer/sidebar | Đếm từ gần đúng; dưới ~300 từ là ứng viên mỏng — phải đọc một ví dụ trước khi kết luận |
| Dấu hiệu dựng bằng JS | HTML thô dưới ~50 từ nội dung nhưng có thẻ script / gốc ứng dụng rỗng (`id="root"`, `id="__next"`) | Đánh dấu trang "chữ dựng bằng JS": loại khỏi kiểm tra nội dung, ghi vào độ phủ |
| Liên kết nội bộ | Mọi `href` cùng host | Nạp vào đồ thị liên kết (bước 4); ghi anchor text rỗng/"click here" nếu gặp |
| Ảnh | Thẻ `<img>` | Thiếu alt, thiếu kích thước, định dạng cũ — mức thấp, đếm tổng là đủ |
| Thẻ chia sẻ | `og:title`, `og:image` | Chỉ kiểm trên trang tiền |

**Trùng lặp và gần-trùng bằng tay:** script gốc dùng vân tay chữ (simhash) so từng cặp trang. Thủ công: với các trang cùng mẫu (trang theo khu vực/dịch vụ), lấy đoạn chữ đã chuẩn hoá (bỏ menu/footer, thường hoá khoảng trắng) của 2–3 cặp nghi ngờ nhất và so trực tiếp — nếu hai trang chỉ khác nhau ở tên địa danh/tên dịch vụ trong khi toàn bộ câu chữ còn lại giống hệt, đó là gần-trùng. Không khẳng định tỉ lệ trùng toàn site từ vài cặp; báo cáo nêu đúng các cặp đã so.

## Bước 4 — Đồ thị liên kết, độ sâu, trang mồ côi

Từ các liên kết đã ghi: đếm số liên kết vào cho mỗi URL (trang được trỏ nhiều = quan trọng); tính độ sâu bằng duyệt chiều rộng từ trang chủ trên đồ thị đã có; trang có trong sitemap nhưng không trang đã đọc nào trỏ tới = ứng viên mồ côi.

Giới hạn phải nói: đồ thị chỉ gồm các trang đã đọc. Lượt bị cắt trần thì trang mồ côi và độ sâu đều là bằng chứng yếu — ghi đúng mức đó vào báo cáo.

## Bước 5 — Kiểm tra đích liên kết chưa đọc

Với các đích nội bộ xuất hiện trong liên kết nhưng không nằm trong mẫu đã đọc (ưu tiên đích được nhiều trang trỏ tới và đích trong menu/footer): fetch nhẹ từng đích, chỉ lấy mã trạng thái và đích chuyển hướng cuối. Đích 4xx/5xx → ứng viên liên kết hỏng (ghi rõ bao nhiêu trang trỏ tới, trang nào); đích chuyển hướng → ghi vào nhóm liên kết-tới-trang-chuyển-hướng. Đích trả 401/403/429 cho mình thì để ở trạng thái *chưa kiểm được* — chúng có thể mở bình thường với người và với Google.

## Bước 6 — Kiểm tra ở biên (crawler AI)

Với mỗi tên trong nhóm tìm kiếm/người dùng của AI (OAI-SearchBot, ChatGPT-User, Claude-SearchBot, Claude-User, PerplexityBot, Perplexity-User) cộng Googlebot/Bingbot làm đối chứng: gửi một yêu cầu lấy trang chủ với chuỗi user-agent mang tên đó (dùng `curl -A "<chuỗi>"` khi có terminal, hoặc công cụ fetch có đặt được user-agent). So với lần lấy bằng user-agent trình duyệt thường: mã trạng thái khác (403/429/503), trang thách thức (challenge), hay trang gần như rỗng → ghi nhận bị chặn ở biên cho tên đó.

Luôn ghi kèm tính chất đóng thế (SKILL.md, Pha 3): yêu cầu đi từ máy của mình, không phải dải IP của nhà cung cấp; kết luận là "CDN/tường lửa từ chối cái tên này", việc xác nhận cuối nằm ở cài đặt bot của CDN hoặc nhật ký máy chủ. Nếu header máy chủ lộ tên CDN (Cloudflare, Vercel…), ghi tên CDN và nơi cài đặt bot của nó vào hướng sửa.

## Bước 7 — Thăm dò soft 404 và các file phụ

- Fetch một URL bịa chắc chắn không tồn tại (chuỗi ngẫu nhiên dài ở gốc site). Trả 200 kèm trang "không tìm thấy" → soft 404. Trả 404/410 → ổn.
- Fetch `/llms.txt` và `/ai.txt`: ghi có/không ở mức thông tin. Không suy ra tác dụng (xem giới hạn ở SKILL.md).
- Kiểm tra các biến thể host: http/https × www/không-www của trang chủ — biến thể nào không kết thúc ở địa chỉ chính trong một lần chuyển hướng thì ghi nhận; biến thể tự trả nội dung riêng là một site trùng.

## Bước 8 — Đo tốc độ

Gọi PageSpeed Insights API cho trang chủ và tối đa 3 mẫu trang chính (mẫu = một trang cho mỗi loại trang tiền khác nhau), chiến lược mobile. Cách gọi và cách đọc kết quả (field thắng lab, ngưỡng từng chỉ số, khi nào phải nói "chưa kiểm được") ở `references/crawler-va-cong-cu-do.md`. Ghi số thô vào sổ làm việc: LCP, INP, CLS, và các cơ hội cải thiện lớn nhất API trả về. Đo từ API là một lần tải mô phỏng từ hạ tầng Google tại thời điểm gọi — không viết thành trải nghiệm của khách nếu không có dữ kiện field.

## Bước 9 — Sổ độ phủ (bắt buộc, đóng lượt thu thập)

Trước khi sang Pha 3, hoàn thành bảng này trong ghi chú làm việc và chép phần tóm tắt vào mục "Chưa kiểm chứng được"/"Nguồn và giả định" của báo cáo:

| Hạng mục | Đã làm | Chưa làm / giới hạn |
|---|---|---|
| Trang đã đọc | N trang (liệt kê cách chọn mẫu) | Tổng URL ước lượng của site; lý do dừng (trần/hết hàng đợi) |
| Sitemap | Đã đọc M sitemap, K URL | File nén chưa giải được, sitemap con chưa fetch… |
| Kiểm tra nội dung | Áp cho X trang | Y trang bị loại vì chữ dựng bằng JS |
| Kiểm tra ở biên | Đã thử Z tên crawler | Tên nào chưa thử; tính chất đóng thế |
| Tốc độ | Đã đo P trang, field/lab | Trang chưa đo; hạn mức API cạn ở đâu |
| Chỉ mục thật của Google | Có/không có Search Console | Thiếu thì ghi rõ đây là suy ra từ tín hiệu site |

Nguyên tắc: thà báo cáo ngắn với độ phủ rõ còn hơn báo cáo dài mà người đọc tưởng đã kiểm hết.
