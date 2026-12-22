---
name: "google-business-profile"
description: "Audit hồ sơ Google Business Profile (hồ sơ doanh nghiệp trên Google Maps/Tìm kiếm) đối chiếu top 3 trong map pack theo 5 pha, xếp khoảng cách theo Rủi ro → Mức liên quan → Độ nổi bật, viết 4 tuần bài đăng Google từ việc thật, và vận hành hệ review địa phương: scoreboard review, chẩn đoán điểm nghẽn theo thứ tự cố định, công thức biến khoảng cách nhịp review thành số lần phải xin, playbook xin review và trả lời review đúng chính sách Google, xử lý review giả/spam, và nhất quán thông tin giữa Google, Facebook Page và Zalo OA. Dùng khi doanh nghiệp có địa điểm hoặc khu vực phục vụ thật ở Việt Nam không hiện trên Google Maps, thua đối thủ về review, review chững lại hoặc chưa được trả lời, hoặc cần dựng vòng xin review sau mỗi việc mà không phạm luật"
---
# Hồ sơ Google và hệ thống review địa phương

> **Credits:** boringmarketer/boring-marketing-skills — skill `google-business-profile` + `reviews` · MIT

Với một doanh nghiệp có địa điểm, thứ khách nhìn thấy đầu tiên khi tìm trên Google thường không phải website mà là **ba doanh nghiệp kèm bản đồ hiện ở đầu kết quả** — và hồ sơ doanh nghiệp quyết định ai lọt vào ba chỗ đó, review quyết định khách chọn ai trong ba. Skill này làm hai việc nối nhau: **audit hồ sơ Google Business Profile đối chiếu với top 3 đang thắng**, xếp khoảng cách theo thứ tự sửa có đòn bẩy nhất; và **vận hành hệ review** — chẩn đoán vì sao review chững, biến khoảng cách thành số lần phải xin cụ thể, dựng vòng xin và trả lời review chạy được sau mỗi việc mà không phạm chính sách của Google. Xong việc nghĩa là: một bảng đối chiếu ai cũng kiểm lại được tháng sau, một danh sách sửa xếp hạng tối đa 10 mục với mục rủi ro đứng đầu, một câu chẩn đoán điểm nghẽn review viết thành một câu, và các bản nháp bài đăng/trả lời/kịch bản xin review để chủ doanh nghiệp duyệt và tự đăng.

Thuật ngữ dùng trong skill, giải thích lần đầu:

- **Google Business Profile (GBP):** hồ sơ doanh nghiệp miễn phí của Google — chính là khung thông tin hiện ra khi khách tìm tên doanh nghiệp hoặc tìm dịch vụ "gần đây" trên Google Tìm kiếm và Google Maps (tên, hạng mục, giờ mở cửa, ảnh, review, nút Gọi/Nhắn/Chỉ đường).
- **Map pack:** khối 3 doanh nghiệp kèm bản đồ nhỏ hiện ở đầu kết quả tìm kiếm địa phương. Lọt vào map pack là mục tiêu chính của audit; đứng ngoài nó, doanh nghiệp gần như vô hình với khách tìm theo dịch vụ.
- **Review gating (chặn lọc review):** mánh chỉ dẫn khách vui lòng đi đánh giá công khai, còn khách không vui thì rẽ sang kênh riêng — Google cấm tuyệt đối, xem là tương tác giả.
- **Nhất quán thông tin (NAP):** tên (Name), địa chỉ (Address), số điện thoại (Phone) phải giống hệt nhau trên mọi bề mặt khách nhìn thấy; lệch nhau là tín hiệu hồ sơ yếu và gây nhầm cho khách.
- **Điểm nghẽn (stall):** lý do chính khiến dòng review của doanh nghiệp chững lại so với top 3 — chẩn đoán theo một thứ tự cố định ở Pha R2, chỉ chọn một điểm nghẽn chính cho một kỳ.
- **Khu vực phục vụ:** với doanh nghiệp đến tận nơi phục vụ khách (thợ sửa chữa, giao lắp tận nhà), địa chỉ được ẩn đi và thay bằng danh sách khu vực phục vụ trên hồ sơ.


## Ranh giới với các skill kề — đọc trước

| Skill | Phân định |
|---|---|
| `local-seo-plan` | Skill đó giữ **kế hoạch SEO địa phương 90 ngày và các trang khu vực trên website** (bản đồ dịch vụ × khu vực, trang chống mồi). Skill này giữ **hồ sơ Google + review**. Khi vấn đề là "khách ở xa trụ pin tìm không thấy" thì đó là việc của website → `local-seo-plan`; skill này chỉ nêu tên khoảng cách địa lý, không chiến đấu với nó |
| `competitor-profiling` | Skill đó mổ đối thủ nói chung và đã có mảng LOCAL (scoreboard map pack, bản đồ "hứa rồi phá" phía đối thủ). Skill này **vận hành hồ sơ và review của chính doanh nghiệp mình**: Pha R5 mổ review đối thủ chỉ để rút lời hứa cho mình, không dựng lại hồ sơ đối thủ |
| `vn-law-check` | Mọi khẳng định về **nghĩa vụ pháp luật Việt Nam** quanh review, quảng cáo, tin nhắn rác (Luật Bảo vệ quyền lợi người tiêu dùng 2023, Nghị định 91/2020…) phải đối chiếu qua skill đó trước khi viết thành kết luận. Skill này giữ chuẩn vận hành theo **chính sách của Google** (toàn cầu, và nghiêm hơn luật ở mảng review) |
| `churn-prevention` | Skill đó giữ chiến lược và các chuỗi giữ chân tổng thể sau mua. Vòng xin review ở Pha R6 là **một mắt xích** trong hành trình sau mua — nhịp và quy tắc dừng của các chuỗi tin khác vẫn thuộc skill đó |
| `landing-page` | Nút Website trên hồ sơ phải mở đúng trang khớp dịch vụ và khu vực — kiến trúc và kiểm tra màn hình đầu của trang đó thuộc `landing-page`; skill này chỉ kiểm tra nút có mở đúng trang và có tham số theo dõi không |
| `performance-review` | Số liên hệ thật từ hồ sơ (cuộc gọi, tin nhắn, yêu cầu chỉ đường trong báo cáo Hiệu suất) là một mẫu số đầu vào cho skill đó; skill này dùng các số đó ở mức đọc xu hướng của hồ sơ, không phán hiệu quả kênh thay nó |
| `brand-voice` | Bài đăng Google và câu trả lời review viết theo hồ sơ giọng của skill đó khi đã có; chưa có thì đọc 5 câu trả lời cũ của chủ hoặc trang Giới thiệu trên website để bắt giọng |

## Khi nào dùng, khi nào không

Dùng khi: doanh nghiệp có địa điểm khách tới được hoặc khu vực phục vụ thật tại Việt Nam và không hiện trên Google Maps / thua đối thủ trong map pack; hồ sơ Google chưa từng được rà soát bài bản; review chững lại, ít hơn hẳn đối thủ cùng khu, hoặc có review xấu chưa trả lời; chủ doanh nghiệp muốn xin thêm review nhưng sợ phạm luật hoặc từng định mua review; cần nhất quán lại thông tin giữa Google, Facebook Page và Zalo OA.

Không dùng cho: doanh nghiệp **số thuần, không có địa điểm khách tới được và không có khu vực phục vụ thật** (ví dụ hub công cụ online) — tuyệt đối không dựng hồ sơ Google giả cho chúng, việc của chúng là `growth-hub`/`seo-content`; kế hoạch SEO địa phương tổng thể và trang khu vực (→ `local-seo-plan`); kết luận pháp lý về review/quảng cáo (→ `vn-law-check`); mua review, thuê dịch vụ "đẩy review", hoặc bất kỳ cách nào lách chính sách — skill này từ chối các việc đó và nói rõ vì sao.

## Bốn luật cứng

1. **Chỉ nháp, không tự đăng.** Agent không bao giờ tự sửa hồ sơ, tự đăng bài, tự trả lời review hay tự gửi tin xin review. Mọi thứ đều là bản nháp để chủ doanh nghiệp (hoặc người được uỷ quyền trên hồ sơ) duyệt đúng văn bản rồi tự đăng. Hồ sơ bị đình chỉ vì một lần sửa sai tốn nhiều tuần khôi phục — không đánh đổi.
2. **Không review giả, mua, lọc hay lái.** Không ưu đãi dưới bất kỳ hình thức nào để đổi review (giảm giá, quà, quay thưởng); không chỉ xin khách có vẻ hài lòng và không rẽ khách không vui sang kênh riêng (đó là gating); không xin số sao cụ thể, không gợi ý nội dung review; không review từ nhân viên, người nhà, đối tác, và không đổi review qua lại với doanh nghiệp khác. Chuẩn áp dụng là **chính sách của Google** ghi ở `references/chinh-sach-review-va-luat.md` — chính sách toàn cầu, áp nguyên cho hồ sơ tại Việt Nam, và nghiêm hơn luật nên theo nó là đủ an toàn vận hành.
3. **Số đếm trung thực.** Số review đọc từ mốc thời gian tương đối của Google ("2 tháng trước") là số xấp xỉ và luôn mang dấu `~`. Trường nào không quan sát được thì ghi **chưa quan sát**, không bao giờ ghi là "thiếu" hay "không có".
4. **Không bịa sự kiện của doanh nghiệp.** Giờ mở cửa, dịch vụ, khu vực phục vụ, cam kết ("có mặt trong 30 phút", "bảo hành 12 tháng") chỉ được viết khi chủ doanh nghiệp xác nhận là thật hôm nay. Bài đăng và lời hứa rút từ review đối thủ cũng theo luật này: chỉ hứa điều doanh nghiệp đã làm được hoặc cam kết làm được.

## Đầu vào và độ phủ

Audit đọc hồ sơ ở **hai tầng**:

- **Tầng công khai** — bất kỳ ai cũng xem được trên Google Tìm kiếm/Maps: tên hiển thị, hạng mục chính, điểm và số review, nhịp review, tỉ lệ trả lời, ảnh, bài đăng mới nhất, giờ mở cửa, thuộc tính hiển thị, trang đích của nút Website, nút Gọi/Nhắn/Đặt lịch.
- **Tầng chủ sở hữu** — chỉ thấy trong trình chỉnh sửa hồ sơ hoặc báo cáo Hiệu suất: hạng mục phụ, danh sách dịch vụ đầy đủ, khu vực phục vụ, lượt gọi/nhấp website/yêu cầu chỉ đường, các từ khoá đã làm hồ sơ xuất hiện, mục chỉnh sửa được đề xuất và thông tin Google tự thu thập. Xin chủ doanh nghiệp **một lần duy nhất** ở đầu lượt: quyền quản lý hồ sơ hoặc ảnh chụp các màn hình trên. Không có thì chạy audit tầng công khai và liệt kê các trường chưa quan sát được **một lần** trong mục Nguồn và giả định của báo cáo — không nhắc lại rải rác.

Google Maps **không đọc được bằng fetch trang thường** (trang yêu cầu đăng nhập và dựng bằng JavaScript). Đường đọc đúng: chủ doanh nghiệp hoặc người của shop tìm trên điện thoại tại điểm cần kiểm và gửi ảnh chụp; hoặc trình duyệt có đặt vị trí tại điểm đó. Không có ảnh chụp thì phần map pack ghi là chưa quan sát được — cấm dựng bảng đối chiếu từ kết quả tìm kiếm web thường, vì kết quả web không hiện map pack một cách đáng tin.

---

# PHẦN A — AUDIT HỒ SƠ GOOGLE (5 PHA)

Nạp `references/su-kien-ho-so-google.md` ở đầu Phần A: đó là bản chụp tĩnh các quy định và thông số của Google tại thời điểm thích nghi (3 yếu tố xếp hạng, luật tên/địa chỉ, giới hạn bài đăng…) kèm nhãn nguồn. Con số nào trong đó sắp dùng cho một quyết định thật thì kiểm chứng lại từ trang chính thức của Google tại thời điểm chạy — skill giữ kỷ luật kiểm chứng, không hứa số còn nguyên.

## Pha 1 — Chốt lượt tìm như khách tìm

- **Dịch vụ chính:** dịch vụ mang lại liên hệ giá trị nhất, không phải từ rộng nhất. Ví dụ tiệm điện lạnh ở Long Biên: dịch vụ chính là "sửa điều hoà", và "điện lạnh" là lượt kiểm thứ hai. Hạng mục và mọi đối chiếu sau đó bám theo dịch vụ này.
- **Thành phố chính và 2–3 điểm tìm:** trung tâm khu vực, điểm quanh trụ sở doanh nghiệp, và một khu dân cư giá trị cao doanh nghiệp muốn thêm việc. Map pack **thay đổi theo vị trí người tìm** — top 3 nhìn từ shop không phải top 3 khách cách 8 km nhìn thấy.
- **Ba dạng truy vấn:** chỉ từ dịch vụ ("sửa điều hoà"), dịch vụ + "gần đây", dịch vụ + tên khu vực/thành phố ("sửa điều hoà Long Biên").
- **Chụp map pack theo đường miễn phí:** (1) chủ doanh nghiệp hoặc nhân viên tìm trên điện thoại tại hoặc gần từng điểm, trong thẻ riêng tư, chụp ảnh top 3; (2) trình duyệt máy tính có đặt vị trí tại điểm (công cụ nhà phát triển của trình duyệt cho phép đặt vị trí cảm biến) — kiểm tra tên thành phố hiện ở cuối trang kết quả vì Google vẫn có thể dùng vị trí mạng. Ghi lại **truy vấn, điểm, ngày, thiết bị** cho mỗi lần chụp — đó là dòng kiểm lại của tháng sau. Điểm nào không chụp được thì ghi chưa quan sát.
- Các công cụ quét lưới map pack trả phí tồn tại và quét được hàng chục điểm cùng lúc; chúng là tuỳ chọn, không phải mặc định — nếu đề xuất dùng thì nói rõ chi phí trước, và lượt audit vẫn phải hoàn thành được bằng đường miễn phí.

## Pha 2 — Đọc bốn hồ sơ trên cùng một bộ trường

Nạp `references/bang-truong-audit.md` để biết từng trường đọc ở đâu và thế nào là tốt. Đọc hồ sơ của doanh nghiệp và của top 3 (từ điểm tìm chính) trên **cùng một bộ trường**: tên hiển thị, hạng mục chính, điểm và số review; nhịp review (ngày của 10 review mới nhất → số review mỗi tháng) và tỉ lệ có trả lời của chủ trong 20 review gần nhất; ảnh (số lượng ước lượng, ngày ảnh mới nhất, ảnh việc thật hay ảnh stock); ngày bài đăng mới nhất; giờ mở cửa (kể cả có hiện "đang mở" hay "mở 24 giờ" không); dịch vụ đã liệt kê và thuộc tính đang hiện; trang mà nút Website mở ra và trang đó có khớp dịch vụ + khu vực không; khoảng cách từ điểm tìm.

Hạng mục phụ **không hiện trên hồ sơ công khai** của đối thủ — một số tiện ích trình duyệt miễn phí tra được; với hồ sơ của chính doanh nghiệp thì đọc trong trình chỉnh sửa. Trường nào của đối thủ không đọc được thì ghi chưa quan sát, không suy đoán.

## Pha 3 — Kiểm tra những thứ có thể làm mất hồ sơ hoặc mất liên hệ

Chạy các kiểm tra này trên hồ sơ của chính doanh nghiệp **trước mọi việc tăng trưởng**. Mỗi mục đều rẻ khi sửa sớm và đắt khi phải khôi phục:

- **Tên khớp biển hiệu ngoài đời.** Nhồi thêm từ khoá dịch vụ hay tên khu vực vào tên hiển thị là vi phạm hướng dẫn của Google và là lý do đình chỉ hồ sơ phổ biến nhất.
- **Địa chỉ và khu vực phục vụ.** Doanh nghiệp phục vụ tại địa điểm của khách thì ẩn địa chỉ, liệt kê khu vực phục vụ trong giới hạn của Google (số khu vực và bán kính lái xe ở file sự kiện). Văn phòng ảo và hộp thư bưu điện không đủ điều kiện lập hồ sơ.
- **Mọi số điện thoại trên hồ sơ đều tới được người có ghi nhận.** Kiểm tra số chính, số phụ, số nằm trong phần mô tả hay trong văn bản dịch vụ, và **số Zalo** nếu có hiện. Đã có trường hợp hồ sơ giữ một số cũ trong mô tả một dịch vụ suốt nhiều tháng — khách gọi vào số đó là mất liên hệ mà không ai biết. Phương pháp đếm liên hệ thật từ nhật ký (gọi đến nghe máy, gọi nhỡ, gọi lại nhanh) là việc của `performance-review`; ở đây chỉ cần chắc chắn: số nào còn in ở đâu đó trên hồ sơ thì số đó phải có người nghe và có ghi nhận.
- **Link website có tham số theo dõi** (ví dụ `?utm_source=google&utm_medium=organic&utm_campaign=gbp`). Thiếu chúng, lượt vào từ hồ sơ bị tính là traffic trực tiếp trong công cụ phân tích và hồ sơ trông như không mang khách nào.
- **Mọi nút đều bấm được và có người ở đầu kia.** Bấm thử nút Website, nút Đặt lịch/Đặt hàng nếu có (đã ghi nhận trường hợp nút đặt lịch tự xuất hiện mà chủ không hề cài, bấm vào thì lỗi), và nút **Nhắn tin**: trên Google Maps nút Nhắn hiện cạnh nút Gọi và nối tới kênh doanh nghiệp đã liên kết (Zalo, Messenger, SMS tuỳ cấu hình và thị trường). Phải xác định được tin nhắn Maps rơi vào kênh nào, ai trả lời, trả lời trong bao lâu. Tin nhắn không ai trả lời là liên hệ mất trắng.
- **Chỉnh sửa được đề xuất có người trông.** Chủ hồ sơ có một cửa sổ ngắn (4 ngày tại thời điểm bản chụp sự kiện) để chấp nhận hay từ chối chỉnh sửa do người dùng/Google đề xuất trước khi Google có thể tự đăng; kiểm tra thông báo đang tới ai, và đọc mục thông tin Google tự thu thập trong trình chỉnh sửa nếu có.
- **Giờ mở cửa, gồm giờ ngày lễ,** khớp thực tế — sai giờ lễ là lỗi làm mất khách đúng ngày đông nhất.

## Pha 4 — Xếp khoảng cách theo đòn bẩy

Google công bố ba yếu tố xếp hạng địa phương: **mức liên quan** (hồ sơ khớp với điều khách tìm đến đâu), **khoảng cách** (từ người tìm), **độ nổi bật** (doanh nghiệp được biết đến đến đâu — review và điểm số tính vào yếu tố này), và nói rõ không ai trả tiền để có hạng địa phương tốt hơn được. Gắn mỗi khoảng cách vào một yếu tố hoặc vào chuyển đổi, rồi xếp theo thứ tự cố định sau — **không xếp theo thứ tự checklist**:

1. **Rủi ro (từ Pha 3).** Hồ sơ có nguy cơ bị đình chỉ hoặc một số điện thoại không ai ghi nhận đứng trên mọi thứ khác.
2. **Mức liên quan.** Hạng mục chính so với top 3 là trường có đòn bẩy cao nhất khi nó sai: cả ba đối thủ thắng đều dùng một hạng mục mà doanh nghiệp không dùng thì mọi mục dưới đều kém quan trọng hơn. Tiếp theo: hạng mục phụ mà từ hai đối thủ thắng trở lên cùng có, danh sách dịch vụ, và trang đích của nút Website có khớp dịch vụ + khu vực không. Đổi hạng mục chính có thể kích hoạt xác minh lại — đổi **một lần, có chủ đích**, không thử đi thử lại.
3. **Độ nổi bật.** Nhịp review so với top 3 nói bằng lời thường ("họ nhận khoảng 9 review một tháng, mình nhận 2" — số minh hoạ), tỉ lệ trả lời review, rồi mới tới điểm số. Ảnh việc thật và hồ sơ còn hoạt động giúp khách tin.
4. **Chuyển đổi.** Giờ mở cửa, ảnh việc thật, mô tả, nút nhắn tin, ưu đãi đang chạy.
5. **Thói quen.** Bài đăng và ảnh mới đều đặn. Google **chưa từng xác nhận** bài đăng là yếu tố xếp hạng — chấm chúng bằng lượt xem (thẻ Bài đăng trong hồ sơ có số này) và liên hệ mang lại, không chấm bằng thứ hạng.

**Khoảng cách địa lý thì nêu tên, không chiến đấu.** Doanh nghiệp cách trung tâm khu vực 12 km thì map pack của trung tâm có thể ngoài tầm với — nói thẳng điều đó, dồn sức vào map pack quanh trụ sở, và gửi các khu xa sang `local-seo-plan` (website là cách doanh nghiệp hiện ra ở xa trụ pin). **Không bao giờ** đề xuất một địa chỉ thứ hai mà doanh nghiệp không có người trực thật.

Mỗi khoảng cách viết **một dòng**: phát hiện so với top 3 (vài chữ, số nằm trong bảng đối chiếu), cách sửa, công sức, và bằng lời thường: chỗ này dựa trên hướng dẫn chính thức của Google hay là kinh nghiệm của giới làm nghề. **Tối đa 10 khoảng cách** — dài hơn thì đó là checklist, không phải kế hoạch.

Đối thủ vi phạm quy định (tên nhồi từ khoá, địa chỉ giả) có thể bị báo cáo qua "Đề xuất chỉnh sửa" trên hồ sơ của họ hoặc biểu mẫu khiếu nại của Google: báo cáo sự kiện, giữ ảnh chụp màn hình, và **không hứa với chủ doanh nghiệp là nó sẽ thay đổi gì**.

## Pha 5 — Viết bốn tuần bài đăng Google

Nạp `references/mau-bai-dang-google.md`. Mặc định: **một bài một tuần**, cộng một bài ưu đãi chỉ khi có ưu đãi thật. Bài đăng dựng từ việc thật của doanh nghiệp, không dựng từ lịch nội dung:

- **Câu chuyện việc thật:** một việc gần đây — khu vực, vấn đề, tìm thấy gì, sửa thế nào — kèm ảnh của chính việc đó.
- **Phòng ngừa theo mùa:** gắn với mùa của địa phương (ở miền Bắc: chống nồm ẩm trước mùa xuân, bảo dưỡng điều hoà trước đợt nóng đầu hè, chống rét đậm cho đường ống/bình nóng lạnh trước đợt rét sâu) — đăng **trước** mùa, không đăng giữa mùa.
- **Một câu hỏi thật được trả lời:** lấy từ cuộc gọi, tin nhắn hoặc review của khách, giữ nguyên cách hỏi của khách.
- **Ưu đãi:** chỉ khi có thật, ghi điều kiện và ngày hết hạn trong bài.

Luật cho mọi bài: ngắn, ý chính nằm trong **hai dòng đầu** (phần xem trước cắt phần còn lại); **không để số điện thoại trong văn bản** (Google có thể gỡ bài — dùng nút Gọi); một nút hành động trỏ tới trang khớp với bài, kèm tham số theo dõi; một brief ảnh cho ảnh việc thật; nhắc tên **một** khu vực nơi việc thật diễn ra, không liệt kê danh sách khu vực. Ảnh lấy từ điện thoại của đội làm việc — rà soát từng ảnh trước khi đăng: mặt người (trừ khi được đồng ý), số nhà và biển đường, biển số xe, giấy tờ, màn hình chứa dữ kiện khách.

Tự kiểm tra thầm mỗi bài trước khi trình: đúng (từ việc thật hoặc ưu đãi thật), cụ thể (nêu được vấn đề và nơi chốn), một hành động duy nhất, ảnh thật, an toàn chính sách. Bài không đạt thì viết lại, tối đa hai vòng, chỉ trình bài đã đạt. Bài đăng là **bản nháp** — chủ doanh nghiệp tự đăng hoặc hẹn lịch bằng công cụ hẹn giờ có sẵn trong hồ sơ; agent không đăng thay.

---

# PHẦN B — HỆ REVIEW

Review làm hai việc cùng lúc cho doanh nghiệp địa phương: nó là một phần của độ nổi bật quyết định ai vào map pack, và nó là thứ khách đọc để quyết định gọi ai trong ba doanh nghiệp đã lọt vào. Nạp `references/chinh-sach-review-va-luat.md` trước khi viết bất kỳ kịch bản xin hay câu trả lời nào.

## Pha R1 — Đọc scoreboard

Với doanh nghiệp và từng đối thủ trong top 3 (cùng bộ ba của Pha 1 Phần A; nếu doanh nghiệp đã ở trong top 3 thì đối chiếu với hai đối thủ còn lại cộng doanh nghiệp đứng ngay dưới), đọc:

| Trường | Cách đọc đường miễn phí |
|---|---|
| Điểm số và tổng số review | Đầu hồ sơ |
| Review mới trong ~90 ngày gần nhất | Mục Review, sắp xếp Mới nhất, đếm mọi review ghi theo ngày, theo tuần, "một tháng trước", "2 tháng trước", "3 tháng trước" |
| Review mới nhất | Review đầu tiên khi sắp xếp Mới nhất |
| Tỉ lệ trả lời | Trong 20 review gần nhất, bao nhiêu review có câu trả lời của chủ, và trả lời sau bao lâu |
| Review xấu chưa trả lời | Review 1–3 sao trong năm gần nhất chưa có trả lời (sắp xếp Thấp nhất) |
| Độ dày hồ sơ | Số ảnh và ảnh mới nhất, ảnh việc thật hay stock, hạng mục chính, dịch vụ đã liệt kê, giờ mở cửa, link website |

Google làm tròn mốc thời gian nên số đếm 90 ngày luôn chạy dài hơn thực tế một chút — dùng **cùng một luật đếm cho cả bốn hồ sơ** thì đối chiếu vẫn đúng. Với hồ sơ của chính doanh nghiệp, chủ sở hữu thấy ngày chính xác trong trình quản lý hồ sơ. (Google Places API trả điểm và tổng số chính xác và có hạn mức miễn phí hằng tháng, nhưng chỉ trả tối đa vài review mỗi nơi nên số đếm 90 ngày vẫn phải đếm tay; và **không dùng** các dịch vụ cào dữ liệu Maps/review hàng loạt — chúng vi phạm điều khoản của Google và đặt cả dữ kiện lẫn tài khoản vào rủi ro. Giá và hạn mức của API kiểm tra lại tại thời điểm dùng.)

## Pha R2 — Tìm điểm nghẽn theo thứ tự cố định

Đọc scoreboard theo đúng thứ tự này. Điểm đầu tiên **rõ ràng thua** thường là tiêu đề của cả kế hoạch:

1. **Nhịp.** Đối chiếu số review ~90 ngày của doanh nghiệp với trung vị của top 3. Khách đọc review mới nhất trước và phần lớn chỉ tin review gần đây, nên một hồ sơ 600 review nhưng quý này có 3 review trông "im lặng" hơn hồ sơ 150 review có 40 review quý này. Google cũng công bố: nhiều review hơn và điểm tích cực hơn có thể giúp hạng địa phương.
2. **Im lặng.** Review mới nhất đã hơn khoảng hai tuần trong khi đối thủ có review ngay tuần này.
3. **Review xấu chưa trả lời.** Mỗi review 1–3 sao không trả lời được mọi khách sau đó đọc thấy, và phần lớn khách kỳ vọng chủ doanh nghiệp sẽ trả lời.
4. **Hồ sơ mỏng.** Ít ảnh hoặc ảnh cũ, ảnh stock, hạng mục chính sai, thiếu dịch vụ — ghi nhận tại đây, phần sửa đầy đủ thuộc Phần A.
5. **Điểm số.** Dưới 4,5 sao thì mất khách khó tính; dưới 4,0 thì mất phần lớn. Điểm chỉ lên bằng thêm review từ dòng khách bình thường và bằng sửa đúng những điều review 1 sao đang chê — **không bao giờ** bằng lọc người được xin.
6. **Tổng số lượng.** Dưới khoảng 20 review là một sàn mà nhiều khách không bước qua.

**Biến khoảng cách nhịp thành số lần phải xin.** Mục tiêu review mỗi tháng = trung vị số review 90 ngày của top 3 chia 3. Số lần xin cần mỗi tháng = mục tiêu đó chia cho tỉ lệ khách được xin thật sự viết review. Các khảo sát (của Mỹ) nói phần lớn người được xin sẽ viết; chương trình xin thật tế đạt thấp hơn nhiều — **kế hoạch dùng một tỉ lệ thận trọng, đo tỉ lệ thật trong tháng đầu, rồi tính lại**. Nếu số lần xin cần vượt quá số việc doanh nghiệp làm xong mỗi tháng, nói thẳng điều đó: khoảng cách khi đó đóng lại trong hai đến ba quý, và kế hoạch ghi rõ như vậy thay vì hứa hẹn tháng sau bắt kịp.

Viết điểm nghẽn thành **một câu thường** trước mọi thứ khác. Mẫu (số minh hoạ, cho một tiệm điện lạnh giả định ở Long Biên):

> Tiệm nhận khoảng 6 review Google mới trong 90 ngày qua. Ba tiệm đứng trên trong map pack nhận khoảng 28, 35 và 41. Review mới nhất của tiệm đã cách 4 tuần, và 7 trong 20 review gần nhất chưa có trả lời.

## Pha R3 — Viết các câu trả lời đang nợ

Nạp `references/playbook-tra-loi-review.md` để lấy mẫu theo từng trường hợp. Thứ tự trả lời: review 1–3 sao chưa trả lời trong năm gần nhất, mới nhất trước; rồi mọi review trong 90 ngày gần nhất; review khen cũ hơn chỉ trả lời nếu chủ muốn (giá trị thấp).

Điều làm câu trả lời có giá trị thay vì văn mẫu:

- **Cụ thể theo đúng review đó.** Nhặt chi tiết khách đã cho (tên nhân viên, thiết bị, buổi hẹn cuối tuần). Không hai câu trả lời nào giống nhau — khách lướt đọc thấy một hàng "cảm ơn quý khách" y hệt nhau là đọc ra ngay "không có ai ở nhà".
- **Review xấu nhận được câu trả lời bình tĩnh, ngắn, nhận phần đúng** trong vòng một đến hai ngày: điều gì đúng, đã thay đổi gì, một cái tên và một cách liên hệ trực tiếp với chủ. Không bao giờ cãi sự kiện nơi công cộng, không lộ chi tiết công việc mà người viết review không tự nói ra.
- **Doanh nghiệp thuộc mảng sức khoẻ** (nha khoa, spa trị liệu, phòng khám) **không bao giờ xác nhận người viết là bệnh nhân/khách điều trị**, không nhắc tới ca điều trị hay kết quả — trả lời bằng câu chữ chung về cách cơ sở làm việc và mời gọi điện. Kỷ luật riêng tư này giữ nguyên ở Việt Nam.
- **Review trông như giả hoặc từ đối thủ** vẫn được một câu trả lời ngắn, bình tĩnh, đồng thời bị báo cáo qua hồ sơ kèm lý do chính sách — vì việc gỡ có thể mất vài tuần hoặc không bao giờ xảy ra, câu trả lời là thứ khách sau đọc được trong lúc chờ.
- Giọng trả lời lấy từ hồ sơ giọng (`brand-voice`) nếu có; chưa có thì đọc 5 câu trả lời cũ của chủ hoặc trang Giới thiệu và bắt theo.

Câu trả lời là công khai, hiện dưới tên doanh nghiệp, và người viết review nhận được thông báo. Trình mỗi bản nháp kèm số sao, ngày và dòng đầu của review nó trả lời; tự kiểm tra thầm về giọng, độ cụ thể và các câu cấm dùng trong playbook, viết lại trước khi trình nếu chưa đạt. Tất cả là **bản nháp** — chủ tự đăng.

## Pha R4 — Mổ review đối thủ thành lời hứa

Điều khách của đối thủ phàn nàn chính là lời hứa doanh nghiệp mình có thể đưa ra mà họ khó bắt chước kịp. Đây là mảng rút từ scoreboard địa phương của `competitor-profiling` nhưng vận hành ở tầng review chi tiết:

1. **Đọc.** Với mỗi đối thủ trong top 3: khoảng 30 review mới nhất và các review 1–3 sao trong hai năm gần nhất (sắp xếp Thấp nhất). Ngân sách đọc khoảng 5 lượt lấy dữ kiện mỗi nguồn. Không đọc được thì xin người dùng dán review vào và ghi cách mẫu được thu thập vào báo cáo.
2. **Gắn nhãn từng phàn nàn** bằng một chủ đề nói theo lời khách: đến trễ hoặc không đến, giá báo một đằng chốt một nẻo, không gọi lại, làm xong để bừa, sửa không khỏi, thái độ, chờ lịch nhiều ngày, không giữ bảo hành.
3. **Đếm gộp cả ba đối thủ**, trọng số 12 tháng gần nhất nặng hơn phần cũ. Lấy top 5 phàn nàn, mỗi phàn nàn kèm số lượng, độ mới, và một hai câu trích nguyên văn. Đồng thời ghi top 3 lời khen chung: điều **cả ba** đối thủ đều được khen là điều kiện tối thiểu của ngành, không phải lời hứa khác biệt.
4. **Biến phàn nàn thành lời hứa chỉ ở nơi doanh nghiệp đã làm được hoặc sẽ làm** (hỏi chủ để xác nhận). Mỗi lời hứa gồm: câu chữ dùng trên website và quảng cáo, thói quen của đội làm việc khiến nó thành thật, và cách biết nó đang thật (khách bắt đầu tự nhắc tới trong review mà không ai gợi ý).

Mẫu (minh hoạ): nếu 14 trong số review 1–3 sao gần đây của đối thủ chê thợ đến trễ hàng giờ hoặc không đến, lời hứa là "Tiệm nhắn Zalo khi thợ còn cách 30 phút. Đến trễ quá giờ hẹn, miễn phí chuyến đi." — câu đó lên website, vào quảng cáo và vào thói quen của người điều phối.

**Không bao giờ** xin khách nhắc tới lời hứa trong review của họ — Google cấm yêu cầu nội dung cụ thể. Làm thật được thì khách tự nhắc.

Các câu trích phàn nàn nguyên văn là ngôn ngữ khách hàng có giá trị — đề xuất đưa vào ngân hàng VoC qua `customer-research`, skill sở hữu file đó.

## Pha R5 — Thiết lập vòng xin review sau mỗi việc

Nạp `references/playbook-xin-review.md` để lấy kịch bản theo kênh và cách thiết lập theo công cụ. Đường đi đúng cho phần lớn doanh nghiệp dịch vụ địa phương ở Việt Nam:

- **Ai:** mọi khách sau mọi việc làm xong. Chọn người để xin theo vẻ hài lòng là gating; bản khảo sát "bạn có hài lòng không" chỉ gửi link cho người chấm 4–5 sao cũng là gating — cả hai đều bị cấm.
- **Khi nào:** người làm việc nhắc miệng ngay lúc kết thúc, lúc khách đang nhìn thấy kết quả; tin nhắn kèm link đi trong vòng vài giờ sau khi việc đóng; **một** lần nhắc lại sau 3–5 ngày, rồi dừng. Việc dài ngày (lắp đặt nhiều buổi, thi công) thì xin lúc hoàn thành, không xin lúc đặt cọc.
- **Kênh:** ở Việt Nam kênh chính là **tin nhắn Zalo** (từ Zalo OA của doanh nghiệp hoặc số Zalo làm việc khách đã trao đổi) và **Messenger của Page**; SMS là kênh dự phòng cho khách không dùng hai kênh trên — và tin nhắn SMS hàng loạt phải tuân quy định chống tin nhắn rác của Việt Nam (đối chiếu `vn-law-check` trước khi khẳng định nghĩa vụ cụ thể); email chỉ cho khách không có số di động và khách doanh nghiệp. Mã QR in trên hoá đơn/thẻ để tại quầy cho doanh nghiệp có khách đến tận nơi. Review phải đến từ **điện thoại và tài khoản Google của chính khách** — không bao giờ từ điện thoại của thợ hay máy tính bảng ở quầy lễ tân.
- **Link:** link và mã QR xin review lấy từ mục "Xin đánh giá" trong chính hồ sơ doanh nghiệp — không dùng link rút gọn của bên thứ ba không rõ nguồn.
- **Kích hoạt:** nối tin xin vào sự kiện "đóng việc". Phần mềm quản lý công việc/đơn hàng có sẵn tính năng gửi xin review thì bật lên và đặt văn bản; công cụ tự động hoá nối hệ thống việc với kênh nhắn cũng được; không có phần mềm thì cuối mỗi ngày làm việc, văn phòng gửi tin mẫu đã lưu. Trước khi bật bất kỳ công cụ nào, kiểm tra ba điều: nó gửi link cho **mọi** khách, nó không có màn hình "bạn thấy dịch vụ thế nào" giấu link khỏi người chấm thấp (một số công cụ bật sẵn tính năng này — đó là gating đội lốt phần mềm), và tin đi từ một số/kênh khách nhận ra.
- **Khách cũ tồn đọng:** khách 6–12 tháng gần nhất chưa từng được xin có thể được xin **một lần**, chia mẻ nhỏ rải trong vài tuần. Review tăng đột biến hàng loạt trông giống đúng mẫu mà hệ thống kiểm tra tương tác giả của Google săn tìm; hồ sơ bị hạn chế có thể mất quyền nhận review mới một thời gian và bị ẩn review hiện có.
- **Đo:** mỗi tháng đếm số việc làm xong, số lần đã xin, số review nhận được, số câu trả lời đã đăng — đối chiếu mục tiêu ở Pha R2. Tỉ lệ xin → review là con số phải theo; khi nó tụt, nhìn vào thời điểm gửi (quá muộn) và câu nhắc miệng của người làm việc (bị bỏ qua) trước tiên.

---

# PHẦN C — NHẤT QUÁN BỀ MẶT HIỆN DIỆN TẠI VIỆT NAM

Hồ sơ Google không đứng một mình. Khách Việt Nam kiểm tra chéo doanh nghiệp trên nhiều bề mặt trước khi liên hệ, và thông tin lệch nhau giữa các bề mặt vừa làm khách nghi ngờ vừa làm yếu tín hiệu địa phương. Lớp "danh bạ" kiểu Mỹ của tài liệu nguồn (Yelp, BBB, Angi, Apple Business Connect, Bing Places…) **bỏ toàn bộ** — bề mặt hiện diện địa phương tại Việt Nam viết lại như sau:

| Bề mặt | Vai trò ở VN | Việc phải khớp |
|---|---|---|
| **Google (GBP + Maps)** | Bề mặt số 1 cho tìm kiếm theo dịch vụ và "gần đây" — đối tượng của Phần A | Là nguồn chuẩn: tên, địa chỉ, số điện thoại, giờ, hạng mục lấy từ đây |
| **Facebook Page** | Bề mặt niềm tin chính của doanh nghiệp nhỏ VN: khách xem ảnh thật, bài đăng gần đây, tốc độ trả lời tin nhắn trước khi quyết định | Tên, địa chỉ, số điện thoại/số Zalo, giờ mở cửa phải khớp Google từng ký tự ở các trường cốt lõi; nút liên hệ đặt Zalo/Messenger ngang hàng nút Gọi |
| **Zalo Official Account (OA)** | Kênh chăm sóc và nhắn tin chính thức; khách tìm doanh nghiệp ngay trong Zalo | Tên OA, số điện thoại, địa chỉ, giờ khớp hai bề mặt trên; số Zalo hiển thị công khai là số có người trực thật |
| **Directory theo ngành dọc** | Tuỳ ngành: ăn uống có Foody/ShopeeFood và các app giao đồ ăn; dịch vụ nhà có các sàn thợ/directory địa phương; lưu trú có các OTA | Chỉ liệt kê bề mặt **đúng ngành của doanh nghiệp** và có khách thật tra cứu; mỗi listing ghi người phụ trách và ngày kiểm gần nhất |
| **Website / trang đích của hồ sơ** | Nơi nút Website của GBP mở ra; cũng là bề mặt Google đối chiếu khi xét chỉnh sửa đề xuất | Thông tin liên hệ ở chân trang khớp hồ sơ; trang đích khớp dịch vụ + khu vực như Pha 4 đã kiểm |

Nguyên tắc vận hành, giữ nguyên từ tài liệu nguồn vì nó không phụ thuộc quốc gia:

- **Nhất quán thắng số lượng.** Mười bề mặt khớp nhau thắng ba mươi bề mặt lệch nhau. Ưu tiên sửa lệch ở các trường cốt lõi (tên, địa chỉ, số điện thoại — gồm cả định dạng: một số duy nhất viết thống nhất dạng `0xxx xxx xxx` hoặc `+84`, không trộn hai dạng trên các bề mặt) trước khi mở thêm bề mặt mới.
- **Mỗi bề mặt có biên nhận:** ai phụ trách, lần kiểm gần nhất là khi nào, lệch gì đã sửa. Không có biên nhận thì bề mặt đó coi như chưa được quản.
- **Hành vi liên hệ kiểu Việt Nam:** khách VN mặc định **nhắn tin trước, gọi sau**. Ở mọi bề mặt, nút nhắn (Zalo/Messenger) đặt ngang hàng nút Gọi — không chôn dưới nút Gọi, không bắt khách phải gọi mới được tư vấn. Tin nhắn đến từ bất kỳ bề mặt nào cũng phải có người sở hữu và thời gian trả lời mục tiêu rõ ràng; một kênh nhắn không ai trả lời còn tệ hơn không có kênh đó.
- **Số điện thoại là một danh tính:** số in trên hồ sơ Google, Page, Zalo OA, hoá đơn và biển hiệu phải là cùng một số đang hoạt động. Đổi số điện thoại là một việc phải quét qua mọi bề mặt trong cùng một đợt, không sửa lẻ từng nơi.

## Chế độ nhanh

Khi chủ doanh nghiệp chỉ cần biết "review của tôi đang nghẽn ở đâu": chạy Pha R1 + R2 (scoreboard và một câu điểm nghẽn), liệt kê 3 việc sửa đầu tiên theo thứ tự đòn bẩy, và dừng. Không viết bài đăng, không soạn trả lời hàng loạt trong chế độ này.

## Đầu ra

Hai file trong thư mục của goal/dự án, dưới `files/ho-so-google/`:

**1. `<YYYY-MM-DD>-audit.md` — báo cáo audit hồ sơ**, viết để chủ doanh nghiệp đọc được, ngân sách khoảng 1.200–2.500 từ gồm cả bài đăng:

1. `## AUDIT HỒ SƠ GOOGLE cho <doanh nghiệp>` + một dòng ngày và audit này để làm gì.
2. Bảng đối chiếu: doanh nghiệp và top 3, mỗi bên một cột, chỉ các trường khác nhau hoặc ảnh hưởng liên hệ.
3. Các rủi ro tìm thấy ở Pha 3.
4. Danh sách khoảng cách đã xếp hạng (tối đa 10).
5. Bốn tuần bài đăng, mỗi bài kèm loại, văn bản, nút, link và brief ảnh.
6. Dòng kiểm lại tháng sau: dịch vụ, thành phố, các điểm tìm, truy vấn và thiết bị đã dùng — để tháng sau đọc lại đúng cùng một cách.
7. Mục "Chủ doanh nghiệp cần xác nhận": các sự kiện mà bài đăng và các sửa chữa dựa vào.
8. Nguồn và giả định, tối đa 10 dòng: audit dựa trên gì (ảnh chụp map pack ngày nào, ảnh chụp trình chỉnh sửa), trường nào chưa quan sát được, còn thiếu gì.

**2. `ke-hoach-review-<YYYY-MM>.md` — kế hoạch review của tháng**, các mục theo thứ tự:

1. Câu điểm nghẽn (một câu) + bảng scoreboard bốn hồ sơ.
2. Việc phải sửa, xếp hạng 3–5 mục kèm lý do.
3. Các bản nháp trả lời review, sẵn sàng dán, xếp xấu nhất và mới nhất trước.
4. Khách của đối thủ phàn nàn gì: top 5 kèm trích nguyên văn, và các lời hứa rút ra.
5. Vòng xin review: ai, khi nào, kênh nào, các kịch bản, bước thiết lập, mục tiêu tháng (số lần xin cần và tỉ lệ đo lại).
6. Nguồn và giả định, tối đa 10 dòng: đã đọc hồ sơ nào khi nào, map pack chụp ở đâu, ghi rõ số đếm từ ngày tương đối là xấp xỉ, các trang chính sách mà vòng xin dựa vào kèm ngày bản chụp, và điều chủ doanh nghiệp cần xác nhận.

Trong chat, báo cáo tóm tắt: 3 khoảng cách đầu (với audit) hoặc câu điểm nghẽn + việc sửa đầu (với review), các rủi ro, **Files saved**, **What's next** trỏ skill nhà (`local-seo-plan` khi thua vì khoảng cách xa, `landing-page` cho trang đích của nút Website, `churn-prevention` khi vòng xin review cần nối vào chuỗi sau mua).

Khi người dùng sửa sản phẩm bàn giao: áp dụng sửa, rồi lưu một gold case (bản được duyệt làm mẫu chuẩn) và 1–3 câu kiểm tra dạng có/không rút từ lần sửa đó vào hồ sơ của dự án; trước khi bàn giao lần sau, tự trả lời các câu kiểm tra đó và sửa mọi câu "không" trước khi trình.

## Ngữ cảnh hoá cho các sản phẩm hiện tại

Với từng sản phẩm/doanh nghiệp cụ thể của người dùng, kết luận áp dụng (có địa điểm thật hay không, áp skill ở mức nào, kênh chính là gì) ghi vào file bối cảnh của sản phẩm đó — không ghi cứng vào skill.

**Doanh nghiệp dịch vụ địa phương nói chung** (tiệm sửa chữa, phòng khám, quán ăn, salon… có khách tới hoặc phục vụ tận nơi trong một khu vực) là đất chính của skill này — toàn bộ Phần A và B áp nguyên.

## Bản đồ references

| File | Nội dung | Khi nạp |
|---|---|---|
| `references/bang-truong-audit.md` | Bảng trường audit đầy đủ: đọc ở đâu, thế nào là tốt, đối chiếu với top 3 thế nào; cách đọc nhịp review không tự lừa; định dạng một dòng khoảng cách | Trước Pha 2 |
| `references/su-kien-ho-so-google.md` | Bản chụp tĩnh sự kiện và quy định GBP tại thời điểm thích nghi: 3 yếu tố xếp hạng, tên/địa chỉ/khu vực phục vụ, hạng mục/dịch vụ/thuộc tính, ảnh/video, bài đăng, hỏi đáp và Ask Maps, chỉnh sửa đề xuất, xác minh và kháng nghị — kèm nhãn nguồn và kỷ luật kiểm chứng lại | Đầu Phần A |
| `references/mau-bai-dang-google.md` | Bốn mẫu bài đăng Google với ví dụ Việt Nam, luật viết bài, rà soát ảnh, khung 4 tuần mặc định | Trước Pha 5 |
| `references/playbook-xin-review.md` | Kịch bản xin review theo kênh VN (nhắc miệng, Zalo, Messenger, SMS, QR tại quầy, khách cũ tồn đọng), bảng câu nói phạm luật, thiết lập theo công cụ, chỉ số đo | Trước Pha R5 |
| `references/playbook-tra-loi-review.md` | Mẫu trả lời theo từng trường hợp: khen có chi tiết, khen không chữ, 4 sao có phàn nàn, 3 sao, phàn nàn thật, nghi giả/không phải khách, mảng sức khoẻ, khác ngôn ngữ; các câu không giúp ích | Trước Pha R3 |
| `references/chinh-sach-review-va-luat.md` | Chính sách review của Google (toàn cầu) trích theo nguyên tắc, hậu quả khi vi phạm, phía luật Việt Nam phải đối chiếu qua `vn-law-check`, số liệu hành vi khách đọc review (khảo sát Mỹ, gắn nhãn) | Trước Phần B và khi chủ hỏi "làm vậy có được không" |

## Kiểm chứng & giới hạn

- **Sự kiện nền tảng là bản chụp tĩnh.** File sự kiện của skill này ghi trạng thái tại thời điểm thích nghi 2026-11-24, có nhãn "Google công bố" và "giới nghề quan sát được" tách riêng. Skill **không có cơ chế tự làm mới**: việc cập nhật sự kiện là một lượt riêng có duyệt, đối chiếu trang chính thức của Google. Trước một quyết định thật dựa trên con số cụ thể (giới hạn ký tự, số khu vực phục vụ, cửa sổ ngày), kiểm chứng lại từ nguồn chính thức tại thời điểm chạy.
- **Tính năng hỏi–đáp AI trên Maps (Ask Maps)** — nơi khách hỏi bằng câu tự nhiên và AI trả lời từ dữ kiện hồ sơ — theo file sự kiện của tài liệu nguồn mới triển khai ở Mỹ và Ấn Độ tại thời điểm thích nghi, **chưa áp cho Việt Nam**: skill này bỏ phần đó, chỉ giữ hệ quả dùng được ở mọi nơi là "hồ sơ, review và website chính là thứ AI đọc — giữ chúng đúng và cụ thể". Khi tính năng về Việt Nam, bổ sung là việc của lượt cập nhật riêng.
- **Thuộc tính và hạng mục khả dụng thay đổi theo quốc gia và ngành:** kiểm tra bằng giao diện tiếng Việt của chính hồ sơ tại thời điểm làm, không khẳng định một thuộc tính tồn tại chỉ vì tài liệu nguồn (bối cảnh Mỹ) nhắc tới.
- **Số liệu hành vi khách trong file chính sách là khảo sát Mỹ** (BrightLocal), gắn nhãn rõ và chỉ dùng định hướng thứ tự ưu tiên; Việt Nam chưa có bộ số công bố tương đương — doanh nghiệp tự đo mốc nền của mình (tỉ lệ xin → review, tốc độ trả lời) từ tháng đầu.
- **Khẳng định pháp lý Việt Nam** trong skill này chỉ ở mức trỏ đường: kết luận về nghĩa vụ theo Luật Bảo vệ quyền lợi người tiêu dùng 2023, quy định quảng cáo/thương mại điện tử hay chống tin nhắn rác phải qua `vn-law-check`. Chuẩn vận hành hằng ngày lấy theo chính sách Google vì nó toàn cầu và nghiêm hơn.
- **Độ phủ của audit phụ thuộc ảnh chụp.** Không có ảnh chụp map pack tại điểm tìm và không có ảnh chụp trình chỉnh sửa, một phần trường là chưa quan sát được — báo cáo phải nói rõ thay vì lấp bằng suy đoán. Đây là giới hạn thật của đường miễn phí, không phải lỗi của lượt chạy.

## Điểm agent hay đoán sai

- Dựng bảng đối chiếu map pack từ kết quả tìm kiếm web thường — web không hiện map pack đáng tin; không có ảnh chụp tại điểm tìm thì ghi chưa quan sát, không ước lượng.
- Đề xuất nhồi từ khoá dịch vụ/khu vực vào tên hiển thị để "lên hạng" — đó là vi phạm hướng dẫn của Google và là đường nhanh nhất tới đình chỉ hồ sơ.
- Xếp khoảng cách theo thứ tự checklist thay vì Rủi ro → Mức liên quan → Độ nổi bật → Chuyển đổi → Thói quen; hoặc liệt kê hơn 10 khoảng cách để né việc chọn.
- Đề xuất địa chỉ thứ hai, văn phòng ảo hoặc hộp thư bưu điện để "phủ" khu vực xa — khoảng cách địa lý thì nêu tên và gửi sang `local-seo-plan`, không chiến đấu bằng địa chỉ không có người trực.
- Viết kịch bản xin review có ưu đãi, có câu "cho chúng tôi 5 sao", có gợi ý nội dung, hoặc có màn hình khảo sát lọc khách không vui khỏi link Google — tất cả đều phạm chính sách, dù chủ doanh nghiệp yêu cầu; từ chối và đưa đường đúng luật thay thế.
- Xin review từ điện thoại của thợ/máy quầy, hoặc dồn một mẻ lớn khách cũ trong một ngày — cả hai đều là mẫu hành vi mà hệ thống tương tác giả của Google săn tìm.
- Trả lời review xấu bằng văn mẫu "cảm ơn quý khách, chúng tôi rất tiếc" chung chung, hoặc cãi sự kiện, hoặc lộ chi tiết công việc khách không tự nói — câu trả lời viết cho khách *tiếp theo* đọc, phải cụ thể và bình tĩnh.
- Chép bề mặt danh bạ Mỹ (Yelp/BBB/Angi) vào kế hoạch cho doanh nghiệp Việt Nam, hoặc mở thêm bề mặt mới trước khi sửa lệch tên/địa chỉ/số điện thoại ở các bề mặt đang có.
- Khẳng định một con số trong file sự kiện (giới hạn ký tự bài đăng, số khu vực phục vụ, cửa sổ 4 ngày) là còn đúng hôm nay mà không kiểm chứng lại từ nguồn chính thức — file sự kiện là bản chụp tĩnh có ngày, không phải dữ kiện sống.
