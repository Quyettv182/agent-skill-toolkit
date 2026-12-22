---
name: "site-audit"
description: "Audit kiến trúc và kỹ thuật của một website đúng như các crawler (chương trình tự động của Google và các hệ AI) nhìn thấy nó: cấu trúc URL, robots.txt, sitemap, canonical, liên kết nội bộ, độ sâu trang, trang mồ côi, trang trùng lặp và mỏng, crawler AI bị chặn ở robots.txt hay ở CDN, tốc độ tải trang ở mức chẩn đoán, và dữ liệu cấu trúc/thực thể doanh nghiệp. Chỉ chẩn đoán, không tự sửa: đầu ra là danh sách 5–10 vấn đề xếp theo tác động kinh doanh kèm hướng sửa đề xuất và khai báo độ phủ trung thực (đã kiểm được gì, chưa kiểm được gì). Dùng khi trang không xuất hiện trên Google, khi cần kiểm tra crawler AI có vào được site không, rà soát kỹ thuật SEO trước/sau khi sửa site, hoặc kiểm tra lại sau đợt sửa xem vấn đề nào đã hết"
---
# Audit kỹ thuật site cho SEO — chẩn đoán như crawler nhìn thấy

> **Credits:** boringmarketer/boring-marketing-skills — skill `site-audit` · MIT

Hầu hết các site không được tìm thấy chỉ vì một danh sách ngắn lý do, và một bảng audit 75 dòng sẽ chôn mất chúng. Skill này kiểm tra site đúng như cách Google và các crawler AI gặp nó, rồi trả về **5–10 việc sửa quan trọng nhất để được tìm thấy**, mỗi việc đều có bằng chứng quan sát đi kèm. Xong việc nghĩa là: chủ site hoặc lập trình viên của họ hành động được ngay hôm nay từ danh sách đó, và bất kỳ ai cũng kiểm chứng lại được từng khẳng định trong báo cáo. Các kiểm tra và thứ tự xếp hạng trong skill là **sàn, không phải trần**: khi tình hình của doanh nghiệp trước mặt cho thấy một thứ tự khác đúng hơn, đổi thứ tự và nói lý do trong một dòng.

Skill này **chỉ chẩn đoán, không tự sửa**. Đầu ra là danh sách vấn đề xếp theo mức ảnh hưởng kèm hướng sửa đề xuất; việc sửa thuộc về các skill dựng trang của nhà hoặc lập trình viên của chủ site.

Thuật ngữ dùng trong skill, giải thích lần đầu:

- **Crawler (trình thu thập):** chương trình tự động của Google (Googlebot), Bing (Bingbot) và các hệ AI (GPTBot, ClaudeBot, PerplexityBot…) đi đọc từng trang web để đưa vào kho tìm kiếm hoặc kho trả lời. Site chặn crawler nào thì vắng mặt ở bề mặt của nhà đó.
- **Được lập chỉ mục (index):** trang đã vào kho của công cụ tìm kiếm và *có thể* xuất hiện trong kết quả. Trang chưa vào kho thì không có hạng nào để bàn.
- **robots.txt:** file văn bản ở gốc site (`/robots.txt`) tuyên bố crawler nào được đọc phần nào của site. Một dòng sai trong file này có thể chặn cả site.
- **noindex:** chỉ thị trong trang (thẻ meta robots, thẻ riêng cho googlebot, hoặc header X-Robots-Tag) bảo công cụ tìm kiếm "đừng đưa trang này vào kho". Đặt nhầm lên trang bán hàng là lỗi nặng nhất thường gặp.
- **Canonical (URL chuẩn):** thẻ trong trang tuyên bố "URL này mới là bản chính của nội dung này". Khai sai thì Google lập chỉ mục trang khác — hoặc domain khác — thay cho trang định bán hàng.
- **Sitemap:** file liệt kê các URL của site để báo cho công cụ tìm kiếm. Sitemap liệt kê trang đang noindex là tín hiệu tự mâu thuẫn.
- **Trang mồ côi (orphan):** trang không có bất kỳ trang nào khác trên site liên kết tới — crawler chỉ gặp nó qua sitemap, khách gần như không bao giờ tới được.
- **Độ sâu trang:** số lần nhấp liên kết từ trang chủ để tới một trang. Quá 3 lần nhấp là sâu.
- **Soft 404:** URL không tồn tại nhưng máy chủ vẫn trả mã 200 kèm một trang "không tìm thấy" tự chế — Google gọi đây là lỗi mềm và có thể đối xử với các trang mỏng thật giống vậy.
- **Core Web Vitals (chỉ số trải nghiệm tải trang):** bộ số Google đo tốc độ và độ ổn định khi trang tải — LCP (nội dung chính hiện sau bao lâu), INP (bấm vào thì phản hồi sau bao lâu), CLS (trang có nhảy lệch khi đang tải không). Số liệu có hai loại: *field* (đo từ khách thật trong 28 ngày qua Chrome UX Report) và *lab* (một lần tải mô phỏng trên điện thoại giả lập).
- **Dữ liệu cấu trúc / schema (JSON-LD):** đoạn mã máy-đọc trong trang khai báo "đây là doanh nghiệp/tổ chức nào, bán gì, ở đâu" theo từ vựng schema.org. Nó chỉ có giá trị khi khớp điều trang thật sự hiển thị.
- **Thực thể (entity):** "doanh nghiệp này là ai" trong mắt máy — được quyết định bởi sự nhất quán của tên, số điện thoại, địa chỉ và các hồ sơ liên kết trên mọi bề mặt.
- **Trang tiền (money page):** trang trực tiếp mang khách/đơn — dịch vụ, sản phẩm, giá, đặt lịch, liên hệ. Mức nghiêm trọng của mọi vấn đề đều cân theo việc nó có chạm trang tiền không.
- **Kiểm tra ở biên (edge check):** gửi thử một yêu cầu lấy trang chủ với tên của từng crawler AI để xem CDN/tường lửa có từ chối cái tên đó không. Đây là yêu cầu *đóng thế* gửi từ máy của mình, không phải từ dải IP thật của nhà cung cấp — xem giới hạn ở mục Kiểm chứng.

## Ranh giới với các skill kề — đọc trước

| Skill | Câu hỏi nó trả lời | Khác skill này ở đâu |
|---|---|---|
| `vn-law-check` | Trang/sản phẩm có đúng nghĩa vụ luật Việt Nam không (dữ liệu cá nhân, thương mại điện tử, quảng cáo…)? | Cùng động tác "quét tín hiệu trong trang" nhưng hỏi câu khác hẳn: skill này hỏi *crawler có thấy và xếp hạng được không*, `vn-law-check` hỏi *có hợp pháp không*. Một trang hoàn hảo kỹ thuật vẫn có thể sai luật và ngược lại. |
| `canary-watch` | Sau khi phát hành, có gì hỏng/gãy so với trước không? | Canary theo dõi *thay đổi theo thời gian*; skill này chụp *trạng thái kỹ thuật tại một thời điểm* và xếp hạng việc sửa. |
| `ai-search` | Các hệ AI có nhắc tên và trích dẫn doanh nghiệp không, và sửa bằng nước đi nội dung nào? | Skill này chỉ kiểm *điều kiện kỹ thuật tiên quyết* (crawler AI có vào được không, chữ có nằm trong HTML không). Được trích dẫn hay không là việc của `ai-search` — không bao giờ hứa sửa kỹ thuật xong sẽ có trích dẫn. |
| `seo-content` | Nên viết nội dung gì, theo bản đồ chủ đề nào? | Khi trang đã lành kỹ thuật mà vẫn không có hạng, vấn đề là nội dung/chủ đề — chuyển sang đó, đừng đào tiếp kỹ thuật. |
| `landing-page` | Trang đích có chuyển đổi không (kiến trúc, khớp lời hứa, ma sát)? | Skill đó nhìn trang bằng mắt khách hàng; skill này nhìn bằng mắt crawler. Trang qua được audit này vẫn có thể không bán được hàng. |
| Các skill dựng trang (`scrapbook-web-design`, `video-ui-design`, `color-design`…) | Dựng/sửa trang thật thế nào? | Mọi hướng sửa trong báo cáo của skill này chỉ là *đề xuất*; khâu sửa thật thuộc các skill đó hoặc lập trình viên của chủ site. |

## Khi nào dùng, khi nào không

Dùng khi: trang quan trọng không xuất hiện trên Google dù đã đăng lâu; cần biết crawler AI (ChatGPT, Claude, Perplexity) có vào đọc site được không; rà soát kỹ thuật trước khi ra mắt lại site hoặc sau khi đổi nền tảng/đổi giao diện; kiểm tra lại sau một đợt sửa xem vấn đề nào đã hết, vấn đề nào mới sinh.

Không dùng cho: rà soát tuân thủ pháp luật (→ `vn-law-check`); theo dõi hồi quy sau phát hành (→ `canary-watch`); đo xem AI có trích dẫn mình không (→ `ai-search`); chọn chủ đề/từ khoá để viết (→ `seo-content`); sửa trang — skill này không sửa gì cả.

## Bốn luật cứng

1. **Chỉ chẩn đoán, không tự sửa.** Lượt audit không đổi bất kỳ thứ gì trên site: không sửa robots.txt, không gửi yêu cầu lập chỉ mục, không đụng cài đặt CMS/CDN. Mọi "cách sửa" trong báo cáo là đề xuất để chủ site hoặc lập trình viên của họ thực hiện.
2. **Không kết luận "hỏng" khi chưa có quan sát.** Mỗi vấn đề trong danh sách phải trỏ được về điều đã thật sự đọc được: dòng Disallow cụ thể, thẻ noindex cụ thể, mã trạng thái cụ thể. Nghi ngờ mà chưa quan sát được thì ghi vào phần "chưa kiểm chứng được", không vào danh sách vấn đề.
3. **"Chưa kiểm được" không bao giờ được gọi là "ổn".** Ba trạng thái tách bạch trong mọi báo cáo: *có vấn đề* (có bằng chứng), *đã kiểm và ổn* (đã kiểm thật), *chưa kiểm chứng được* (nêu lý do). Trộn trạng thái thứ ba vào thứ hai là lỗi nặng nhất của một báo cáo audit.
4. **Không bịa tác động.** Không phát minh số traffic, doanh thu hay thứ hạng sẽ tăng sau khi sửa; không hứa sửa kỹ thuật sẽ sinh trích dẫn AI. Chỉ được nói cơ chế: "trang đang noindex thì không thể có hạng cho tới khi gỡ".

## Các chế độ

| Người dùng nói | Chế độ | Phạm vi |
|---|---|---|
| Một URL, "audit SEO cho site", "audit kỹ thuật" | **Đầy đủ** (mặc định) | Tối đa ~200 trang (trần cứng 1.000), kiểm tra crawler AI đầy đủ, đo tốc độ trang chủ + 3 mẫu trang chính |
| "nhanh", "có gì chặn Google không", "crawler AI có bị chặn không" | **Nhanh** | Trang chủ + ~20 trang, robots.txt và quyền vào của crawler AI, đo tốc độ trang chủ |
| "audit lại", "sau khi sửa thì sao", "thay đổi gì" | **Audit lại** | Đầy đủ hoặc nhanh, đối chiếu với file kết quả của lượt trước cho cùng site |

Một câu hỏi hẹp ("GPTBot có bị chặn không?") thì chạy chế độ Nhanh và trả lời trong vài dòng — nhưng vẫn lưu file kết quả như thường lệ.

## Các phán đoán không hết hạn

- **Vào được và được lập chỉ mục đứng trước mọi thứ khác.** Một dòng Disallow hay một thẻ noindex trên trang tiền nặng hơn mọi cảnh báo còn lại cộng lại. Phần lớn audit thật chỉ có hai ba vấn đề loại này, cộng một đống cảnh báo trang trí.
- **Hạng tìm kiếm truyền thống là thượng nguồn của trích dẫn AI.** Trên các câu trả lời AI của Google, phần lớn trang được trích vốn đã có hạng; các hệ khác cũng dựa vào chỉ mục tìm kiếm của chính chúng. Nên "sẵn sàng cho AI" phần lớn nghĩa là: cho crawler tìm kiếm của AI vào, để chữ nằm trong HTML thô, và làm đúng các điều cơ bản như mọi site khác.
- **Vệ sinh tuỳ chọn thì để ở phần tuỳ chọn.** llms.txt (file tóm tắt site dành cho mô hình AI, một đề xuất cộng đồng chưa được hãng tìm kiếm nào xác nhận là có tác dụng) và dữ liệu cấu trúc chung chung đều rẻ và *chưa được chứng minh*. Chúng nằm ở mục "cũng nên làm", không bao giờ ở nhóm đầu. Dữ liệu cấu trúc chỉ xứng đáng khi nội dung trang đỡ được nó; khối khai báo doanh nghiệp viết nhất quán là mảnh duy nhất đáng thêm ở mọi nơi nó thiếu (`references/schema-va-thuc-the.md`).
- **Tín hiệu nội dung có bằng chứng phía sau** thì báo cáo cho bài viết: số liệu thống kê, trích dẫn và nguồn được dẫn (nghiên cứu có đối chứng duy nhất về câu trả lời sinh bởi AI cho thấy các yếu tố này nâng khả năng hiển thị), ngày đăng và ngày cập nhật hiển thị, tác giả có tên, và khối trả lời tự đứng được (một tiêu đề dạng câu hỏi kèm đoạn trả lời ngắn, ít liên kết, đọc riêng vẫn hiểu). Đây là *tín hiệu*, không phải luật: một bài blog thiếu ngày đăng không bao giờ là việc sửa top 5.
- **Mức nghiêm trọng tính bằng tác động kinh doanh**, không bằng số trang chạm phải. 300 ảnh thiếu chữ thay thế (alt text) nhẹ hơn một trang dịch vụ bị noindex.

## Pha 1 — Chốt phạm vi lượt chạy

Chốt ba việc trước khi thu thập, lấy từ file bối cảnh của goal/dự án hoặc từ yêu cầu. Chỉ hỏi điều không suy ra được, hỏi gộp trong một tin nhắn.

1. **Site và các trang tiền.** URL trang chủ, và các trang mang khách (dịch vụ, địa điểm, sản phẩm, giá, đặt lịch). Chúng quyết định mức nghiêm trọng về sau. Chưa có danh sách thì suy ra từ menu và đường dẫn URL (services, locations, products, pricing, booking, quote…) và ghi rõ đó là suy ra.
2. **Doanh nghiệp có muốn hiện diện trong câu trả lời AI không?** Mặc định là có với mọi doanh nghiệp cần khách. Nếu robots.txt cố ý chặn crawler AI (ví dụ nhà xuất bản bảo vệ nội dung), hỏi một lần trước khi gọi đó là vấn đề. Chặn crawler *huấn luyện* là lựa chọn kinh doanh: báo cáo một lần, không liệt kê thành việc sửa.
3. **Thời gian và phép lịch sự khi thu thập.** Lượt đầy đủ ~200 trang mất vài phút thu thập cộng vài phút gọi đo tốc độ; lượt nhanh khoảng một phút. Khi tự thu thập: xưng danh rõ trong chuỗi nhận diện trình duyệt (user-agent), tôn trọng robots.txt cho chính việc thu thập của mình, giữ nhịp yêu cầu thưa (tối đa ~4 yêu cầu đồng thời, có khoảng nghỉ giữa các đợt), và chậm lại còn 1 yêu cầu một lúc khi robots.txt đặt crawl-delay (lệnh yêu cầu crawler chờ giữa hai lần đọc). Kiểm tra ở biên gửi đúng một yêu cầu trang chủ cho mỗi tên crawler AI — tải rất nhẹ, kể cả với site của người khác.

Không có URL, hoặc URL là chỗ giữ chỗ kiểu example.com? Hỏi xin URL trong một dòng. Không bao giờ audit một URL giữ chỗ.

Audit site của người khác (đối thủ, khách tiềm năng) thì không nạp và không ghi file bối cảnh thương hiệu của nhà cho site đó; báo cáo vẫn lưu vào thư mục của goal/dự án đang chạy.

**Khoá đo tốc độ.** API PageSpeed Insights của Google chạy được không cần khoá, nhưng hạn mức dùng chung không khoá thường xuyên cạn — khi đó báo cáo ghi rõ Core Web Vitals *chưa kiểm được*. Có khoá miễn phí (bật API PageSpeed Insights trong Google Cloud Console, tạo API key) thì đo được ổn định hơn, và nếu bật thêm Chrome UX Report API trên cùng dự án thì lấy được cả dữ kiện khách thật. Khoá do chủ site tự tạo và nhập qua kênh bảo mật của nhà — agent không xin khoá qua chat. Cách gọi API bằng tay nằm ở `references/crawler-va-cong-cu-do.md`.

## Pha 2 — Thu thập như crawler nhìn thấy

Phương pháp gốc của bản nguồn là một script crawl tự động; **bản nhà không mang script đó** — toàn bộ việc thu thập làm bằng quy trình đọc/fetch/grep thủ công mô tả chi tiết ở `references/quy-trinh-crawl-thu-cong.md`. Tóm tắt các bước:

1. Đọc `/robots.txt`: trạng thái trả về, các nhóm quy tắc theo từng crawler, dòng sitemap được khai.
2. Đọc mọi sitemap được khai (kể cả sitemap index và file nén nếu đọc được): đếm URL, ghi các lỗi hình thức.
3. Đọc trang chủ, rồi duyệt theo liên kết cùng site theo chiều rộng (trang được nhiều trang khác trỏ tới trước), trộn thêm một mẫu URL từ sitemap; trích cho mỗi trang: mã trạng thái, thẻ title, meta robots, canonical, H1, viewport, dữ liệu cấu trúc, số từ của nội dung chính, các liên kết nội bộ.
4. Kiểm tra đích của các liên kết nội bộ không nằm trong mẫu đã đọc (đích nào trả 4xx/5xx, đích nào chuyển hướng).
5. Kiểm tra ở biên: lấy trang chủ lần lượt với tên của từng crawler tìm kiếm/người dùng của AI và so với lần lấy bằng trình duyệt thường.
6. Thăm dò soft 404: lấy một URL bịa chắc chắn không tồn tại và xem máy chủ trả gì.
7. Kiểm tra sự tồn tại của llms.txt và ai.txt (chỉ ghi nhận, mức thông tin).
8. Đo tốc độ: gọi PageSpeed Insights cho trang chủ và tối đa 3 mẫu trang chính; có khoá và có dữ kiện khách thật thì lấy thêm từ Chrome UX Report API.

**Site dựng chữ bằng JavaScript.** Khi phần lớn trang gửi về gần như không có chữ trong HTML thô (trang là khung ứng dụng rỗng kiểu `#root`/`#__next` rồi nạp nội dung sau), ghi nhận finding tương ứng và *loại các trang đó khỏi các kiểm tra nội dung* thay vì gọi chúng là mỏng. Nói thẳng trong báo cáo. Google có kết xuất JavaScript nhưng muộn hơn HTML; nhiều crawler AI chỉ đọc HTML được gửi về. Muốn audit đúng cái khách nhìn thấy thì phải có bản HTML đã kết xuất (qua trình duyệt thật hoặc dịch vụ kết xuất) rồi chạy lại các kiểm tra nội dung trên bản đó; không có thì liệt kê các kiểm tra đã bỏ qua và dừng ở đó.

**Ghi chú về script gốc.** Script `crawl_audit.py` của repo nguồn nằm trong quarantine, ở tầng tham khảo: nó là ứng viên sáng nhất cho một lượt **thử cô lập riêng, được duyệt riêng** nếu sau này cần năng lực crawl tự động (điều hướng hàng loạt trang, mô phỏng từng bot AI, phát hiện trùng lặp gần giống). Trong skill này nó không được chạy và không được mang sang; phương pháp của nó đã được viết thành quy trình thủ công ở references.

## Pha 3 — Đọc kết quả

Nạp `references/danh-muc-finding.md` để hiểu từng finding: quan sát nào sinh ra nó, khi nào nâng/hạ mức, điểm mù đã biết, và hướng sửa theo nền tảng. Trước khi bất cứ thứ gì vào danh sách đầu:

- **Tự nhìn một ví dụ bằng mắt.** Fetch lại URL ví dụ và tìm đúng dòng chứng minh (thẻ meta, dòng Disallow, mã 404). Các phép kiểm suy đoán (heuristic — quy tắc gần đúng dùng để rà soát nhanh) đều có trường hợp biên; một mục sai bị chủ site bắt được sẽ giết niềm tin vào cả báo cáo. Ghi vào ghi chú làm việc là đã kiểm chứng mục nào bằng tay.
- **Giữ "chưa kiểm được" tách khỏi "ổn"** theo luật cứng 3.
- **Tôn trọng phạm vi mẫu.** Khi lượt thu thập bị cắt ở giới hạn trang, mọi con số đếm phải đọc là "ít nhất N trong số trang đã đọc", và trang mồ côi chỉ là bằng chứng yếu.
- **Kiểm tra ở biên là yêu cầu đóng thế.** Nó gửi tên crawler từ máy của mình, không phải từ dải IP của nhà cung cấp. Một lần bị từ chối là bằng chứng mạnh rằng CDN hoặc tường lửa chặn *cái tên* đó; việc sửa được xác nhận trong phần cài đặt bot của CDN hoặc trong nhật ký máy chủ. Nói đúng như vậy, không nói quá.
- **Dữ kiện khách thật thắng dữ kiện phòng lab.** PageSpeed chỉ trả dữ kiện khách thật cho trang đủ lưu lượng. Khi chỉ có dữ kiện lab, viết "một lần tải mô phỏng trên điện thoại", không bao giờ viết "khách của bạn phải chờ".

## Pha 4 — Xếp hạng việc sửa

Xếp theo mức giúp doanh nghiệp được tìm thấy, sau đó theo công sức. Thứ tự mặc định dưới đây được phép đổi khi có lý do nêu rõ:

1. **Mọi thứ đang ngăn Google vào site hoặc vào trang tiền.** Trang chủ sập hoặc lỗi HTTPS, robots.txt lỗi hoặc cấm `/`, noindex trên trang tiền (cả site cùng noindex thường là một công tắc duy nhất — ví dụ ô "Ngăn công cụ tìm kiếm lập chỉ mục" trong WordPress), trang tiền bị canonical sang trang khác hoặc domain khác.
2. **Crawler AI bị chặn trong khi doanh nghiệp muốn hiện diện AI.** Nhóm crawler tìm kiếm và hỗ trợ người dùng (OAI-SearchBot, Claude-SearchBot, PerplexityBot, ChatGPT-User, Claude-User, Perplexity-User), bị chặn ở robots.txt hoặc ở biên CDN.
3. **Đường gãy tới trang tiền.** Liên kết hỏng trong menu hoặc từ trang chủ, vòng lặp chuyển hướng, lỗi máy chủ, sitemap liệt kê URL noindex/hỏng/bị chặn.
4. **Nội dung công cụ tìm kiếm không thấy hoặc không phân biệt được.** Chữ dựng bằng JavaScript, trang trùng và gần-trùng (trang theo thị trấn chỉ thay tên thị trấn), trang tiền mỏng.
5. **Khách thật phải chờ trên trang tiền.** Core Web Vitals từ dữ kiện khách thật ở dải kém. Chậm ở dữ kiện lab xếp thấp hơn.
6. **Điều cơ bản trên trang tiền.** Thiếu title, không có H1, thiếu viewport cho điện thoại.
7. **Mọi thứ còn lại** (độ dài mô tả, alt text, thẻ chia sẻ, HSTS, kiểu URL, llms.txt, schema chung chung, tín hiệu nội dung trên bài cũ) vào mục "cũng nên làm" hoặc danh sách "đã kiểm và ổn" một dòng.

Phán đoán cho các trường hợp sát nút:

- **Cân theo giá trị trang.** Một trang dịch vụ nặng hơn năm mươi trang lưu trữ theo thẻ. Việc sửa 10 phút mở khoá lập chỉ mục đi trước một đợt thiết kế lại.
- **Gộp các finding cùng một nguyên nhân.** Trang vừa noindex vừa nằm trong sitemap là *một* mục. Hai mươi liên kết hỏng từ một mục menu là *một* lần sửa.
- **Chọn 5–10 mục.** Site khoẻ có thể chỉ có 3; nói vậy và dừng. Đệm thêm cho đủ số sẽ chôn mất các mục quan trọng.
- **Khi vấn đề thật là thứ hạng**, sửa kỹ thuật không sinh trích dẫn AI hay traffic. Nói thẳng và chuyển sang `seo-content` hoặc `local-seo-plan`.

## Pha 5 — Viết báo cáo

Viết cho chủ site, bằng lời thường. Không đưa đường dẫn script, tên công cụ dùng như quy trình, mã finding hay nhãn mức nghiêm trọng vào báo cáo; những thứ đó ở lại trong ghi chú làm việc. Mỗi mục trong danh sách gồm: cái gì sai, vì sao nó quan trọng với *doanh nghiệp này*, các trang bị ảnh hưởng (số lượng cộng 2–3 ví dụ), hướng sửa đề xuất, và ước lượng công sức. Cấu trúc:

1. **Sửa trước tiên:** mục số 1 viết đầy đủ ngay đầu báo cáo; danh sách đánh số phía dưới giữ các mục còn lại theo thứ tự — không nói một việc hai lần.
2. **Cũng nên làm:** các mục tầng 7, mỗi mục một dòng.
3. **Đã kiểm và ổn:** liệt kê thật những gì đã kiểm và không có vấn đề — chỉ những mục đã kiểm thật mới được vào đây.
4. **Chưa kiểm chứng được:** mọi thứ chưa kiểm được kèm lý do (thiếu quyền Search Console, hạn mức PageSpeed cạn, trang cần kết xuất JavaScript mà chưa có bản kết xuất…). Đây là phần khai báo độ phủ — bắt buộc có, kể cả khi nó chỉ ghi "không có mục nào".
5. **Nguồn và giả định:** đã đọc bao nhiêu trang trong tổng số ước lượng, ngày đọc, dữ kiện tốc độ là khách thật hay mô phỏng, tính chất đóng thế của kiểm tra ở biên.

Độ dài tham chiếu: trần khoảng 1.200–2.500 từ; phần lớn audit chỉ cần 600–1.200 từ.

Ví dụ rút gọn, cho một tiệm dịch vụ giả định (số liệu minh hoạ, không phải site thật):

```markdown
## AUDIT SITE: tiemdienlanhminhphat.vn (ví dụ minh hoạ)
24/11/2026 · đã đọc 132 trang, cho việc được tìm thấy trên Google và trong câu trả lời AI

**Sửa trước tiên:** các trang dịch vụ đang tự bảo Google đừng lập chỉ mục. Cả 6 trang
dưới /dich-vu/ đều mang noindex (ví dụ /dich-vu/lap-dat-dieu-hoa/), và 4 trong số đó
nằm trong sitemap. Đây là các dịch vụ tiệm quảng cáo nhiều nhất, nên chúng không thể
có thứ hạng hay được trích dẫn cho tới khi việc này thay đổi. Hướng sửa: bỏ tuỳ chọn
ẩn khỏi công cụ tìm kiếm trên các trang đó trong plugin SEO, rồi yêu cầu Google đọc
lại trong Search Console. Khoảng 15 phút.

**Tiếp theo, theo thứ tự:**

1. **Crawler tìm kiếm của ChatGPT và Perplexity đang bị chặn.** robots.txt có nhóm
   `User-agent: OAI-SearchBot` / `Disallow: /` và tương tự cho PerplexityBot, nên site
   không thể được trích trong câu trả lời của chúng. Phạm vi: toàn site. Hướng sửa:
   xoá hai nhóm đó; giữ GPTBot bị chặn nếu không muốn nội dung dùng cho huấn luyện AI.
   5 phút.
2. **Liên kết "Đặt lịch" trong menu bị hỏng.** Nó trỏ tới /dat-lich/, trang này trả
   404, trên cả 132 trang. Hướng sửa: trỏ menu sang /lien-he/. 5 phút.
3. **Mười hai trang theo quận gần như là bản sao của nhau.** /sua-dieu-hoa-ha-dong/ và
   /sua-dieu-hoa-thanh-xuan/ chỉ khác nhau ở tên quận (12 trang). Hướng sửa: thêm việc
   đã làm thật ở từng quận, chi tiết địa phương và ảnh thật, hoặc gộp thành một trang
   khu vực phục vụ. Khoảng một giờ mỗi trang.
4. **Điện thoại phải chờ ở trang chủ.** Khách thật trên điện thoại thấy nội dung chính
   sau khoảng 4,6 giây (mốc tốt của Google là 2,5). Hướng sửa: nén và thu nhỏ ảnh bìa,
   và đừng nạp tiện ích chat trước khi trang hiện xong. Khoảng nửa ngày cho lập trình viên.

**Cũng nên làm:** thêm canonical tự trỏ cho 40 trang đang thiếu; thêm chữ thay thế cho
ảnh trong thư viện; thêm khối khai báo doanh nghiệp (tên, số điện thoại, địa chỉ) vào
trang chủ.

**Đã kiểm và ổn:** HTTPS và chuyển hướng, robots.txt với Google, định dạng sitemap,
không lỗi máy chủ, title có đủ và không trùng, viewport trên mọi trang.

**Chưa kiểm chứng được:** trang nào đã thật sự vào kho của Google (cần quyền Search
Console); tốc độ của các trang ngoài 4 trang đã đo.

**Nguồn và giả định:**
- Đã đọc 132 trong ~160 URL ngày 24/11/2026 (dừng ở giới hạn của lượt), cộng 96 lần
  kiểm tra đích liên kết; dữ kiện tốc độ: khách thật cho trang chủ, mô phỏng cho hai
  trang dịch vụ.
- Kiểm tra ở biên gửi tên crawler từ máy của mình, không phải từ mạng của các hãng;
  lượt này không phát hiện chặn ở biên.
```

Với **audit lại**, mở đầu bằng mục **Thay đổi gì từ <ngày>**: đã hết / mới xuất hiện / vẫn còn, đối chiếu với file kết quả lượt trước. Mỗi lượt thu thập có giới hạn trang riêng, nên một trang chỉ xuất hiện trong một lượt có thể chỉ vì nó nằm ngoài mẫu của lượt kia — nói vậy thay vì gọi nó là mới hay đã biến mất.

## Đầu ra và nơi lưu

- Báo cáo lưu thành file `site-audit-<domain>-<YYYY-MM-DD>.md` trong thư mục tài liệu của goal/dự án đang chạy (thư mục `files/` của goal), kèm file ghi chú làm việc `site-audit-<domain>-<ngày>-ghi-chu.md` chứa: các ví dụ đã tự kiểm chứng bằng tay, finding đã gộp hoặc bỏ và lý do, số Core Web Vitals thô, và những gì chủ site nên chuyển cho lập trình viên. Lượt chạy thứ hai trong cùng ngày thêm hậu tố `-2` — không bao giờ ghi đè lượt trước, vì audit lại cần bản cũ để đối chiếu.
- Tóm tắt trong chat: tiêu đề, danh sách việc sửa theo thứ tự, file đã lưu, bước tiếp gợi ý (trỏ skill nhà tương ứng: `ai-search` khi crawler đã vào được và cần đo trích dẫn; `seo-content` khi trang lành mà không có hạng; `local-seo-plan` cho doanh nghiệp địa phương; `landing-page` để nhìn trang tiền bằng mắt khách).

## Bản đồ references

| File | Nội dung | Khi nạp |
|---|---|---|
| `references/danh-muc-finding.md` | Danh mục finding rút gọn (~60 mục theo 9 nhóm): quan sát sinh ra finding, mức mặc định, khi nào nâng/hạ, điểm mù, hướng sửa theo nền tảng | Ở Pha 3, trước khi chốt danh sách đầu |
| `references/quy-trinh-crawl-thu-cong.md` | Quy trình thu thập thủ công thay script: thứ tự fetch, cách đọc robots.txt/sitemap bằng tay, trích xuất từng trang bằng grep, đồ thị liên kết/độ sâu/trang mồ côi, kiểm tra ở biên, thăm dò soft 404, gọi PageSpeed/CrUX, sổ độ phủ | Ở Pha 2, mọi lượt chạy |
| `references/crawler-va-cong-cu-do.md` | Bảng crawler (vai trò, tôn trọng robots.txt không, chặn thì mất gì), cách Google đọc robots.txt, ghi chú CDN, ngưỡng Core Web Vitals và cách đọc PageSpeed/CrUX — bản chụp tĩnh tại thời điểm thích nghi | Trước khi mô tả hành vi của bất kỳ crawler hay công cụ đo nào |
| `references/schema-va-thuc-the.md` | Loại dữ liệu cấu trúc nào đáng đề xuất khi nào, khối khai báo doanh nghiệp mẫu (đã VN hoá), kỷ luật nhất quán thực thể | Trước khi đề xuất bất kỳ markup nào, và khi finding chạm tên/số điện thoại doanh nghiệp |

## Kiểm chứng & giới hạn

Đây là các giới hạn trung thực phải giữ nguyên khi dùng skill — chỗ nào công cụ đo không kết luận được thì ghi rõ là không kết luận được, không phán bừa:

- **Ước lượng trọng lượng trang có sai số.** Các phép suy đoán kiểu "trang này nặng khoảng X nên chậm" (page-weight — tổng dung lượng trang và tài nguyên của nó) chỉ là ước lượng từ bên ngoài: không thấy được nén, cache, hay tài nguyên nạp lười. Chỉ số thật là Core Web Vitals đo được; ước lượng trọng lượng chỉ dùng để gợi ý hướng nhìn, không bao giờ là kết luận trong báo cáo.
- **llms.txt không kiểm chứng được hiệu quả.** Chưa có hãng tìm kiếm hay hãng AI nào xác nhận thưởng cho llms.txt; Google đã nói rõ không cần nó cho Tìm kiếm. Nó là vệ sinh tuỳ chọn rẻ tiền — ghi nhận có/không ở mức thông tin, không hứa tác dụng, không xếp vào việc sửa quan trọng.
- **Kiểm tra ở biên là yêu cầu đóng thế** (xem Pha 3): nó chứng minh được CDN/tường lửa phản ứng thế nào với *tên* crawler gửi từ máy của mình, không chứng minh được phản ứng với crawler thật đi từ dải IP của nhà cung cấp. Kết luận luôn kèm câu lưu ý này.
- **Dữ kiện tốc độ có điều kiện.** Dữ kiện khách thật chỉ tồn tại cho trang/origin đủ lưu lượng Chrome; ngoài ra chỉ có một lần tải mô phỏng tại một thời điểm, từ một vị trí mạng. Tốc độ máy chủ đo từ nơi audit chạy cũng vậy: một vị trí, một thời điểm — nói rõ khi báo cáo.
- **Không thấy được kho chỉ mục thật của Google.** Skill này suy ra khả năng được lập chỉ mục từ tín hiệu trên site; việc Google đã lập chỉ mục trang nào và vì sao bỏ qua trang khác chỉ Search Console trả lời được. Thiếu quyền Search Console thì ghi vào "chưa kiểm chứng được".
- **Trang dựng bằng JavaScript giới hạn các kiểm tra nội dung** (xem Pha 2). Không có bản đã kết xuất thì các kiểm tra nội dung trên các trang đó là *chưa kiểm*, không phải *mỏng*.
- **Số từ là đại diện, không phải phán quyết.** Trang dịch vụ 250 từ kèm khoảng giá và form đặt lịch có thể làm tròn việc của nó. Trước khi gọi một trang là mỏng, đọc một ví dụ bằng mắt.
- **Sự kiện về crawler và công cụ đo trong references là bản chụp tĩnh** tại thời điểm thích nghi (2026-11-24). Hành vi crawler, chính sách CDN và API đo thay đổi theo thời gian: trước khi dùng một sự kiện cụ thể cho quyết định thật, kiểm chứng lại từ trang chính thức của nhà cung cấp. Skill không tự làm mới các sự kiện này; việc cập nhật là một lượt riêng có duyệt.

## Điểm agent hay đoán sai

- Gọi một kiểm tra là "ổn" khi thật ra chưa kiểm được (thiếu khoá PageSpeed, trang cần kết xuất JS, sitemap nén chưa đọc được) — vi phạm luật cứng 3 và là lỗi làm mất niềm tin nhanh nhất.
- Xếp hạng theo số trang chạm phải thay vì tác động kinh doanh: liệt kê "300 ảnh thiếu alt text" lên đầu trong khi một trang dịch vụ đang noindex.
- Hứa sửa kỹ thuật xong sẽ được AI trích dẫn hoặc sẽ lên hạng — chỉ được hứa cơ chế (hết chặn thì *có thể* được xét), không hứa kết quả.
- Đề xuất llms.txt hoặc schema chung chung như việc sửa quan trọng, trong khi cả hai đều chưa được chứng minh hiệu quả.
- Đệm danh sách cho đủ 10 mục khi site chỉ có 3 vấn đề thật — hoặc ngược lại, chôn mục chặn lập chỉ mục ở giữa danh sách dài.
- Tự tay sửa robots.txt, gửi yêu cầu lập chỉ mục, hay đổi cài đặt CMS "cho tiện" trong lúc audit — skill này chỉ chẩn đoán.
- Viết "khách phải chờ 4,6 giây" từ dữ kiện phòng lab — lab là mô phỏng; câu đó chỉ được viết khi có dữ kiện khách thật.
- Coi việc chặn crawler huấn luyện (GPTBot, ClaudeBot…) là lỗi cần sửa — đó là lựa chọn của chủ site, báo cáo một lần ở mức thông tin.
- Đọc robots.txt bằng mắt thường rồi kết luận chặn/không chặn mà không áp quy tắc nhóm cụ thể nhất và đường dài nhất thắng (xem `references/crawler-va-cong-cu-do.md`) — nhóm `*` không áp cho crawler đã được nêu tên riêng.
- Báo cáo trang mồ côi như kết luận chắc chắn trên một lượt thu thập bị cắt mẫu — bằng chứng yếu thì nói yếu.
