# Checklist màn hình đầu bản Việt Nam — chi tiết 9 điểm và nhóm lỗi phá niềm tin

**Nạp khi** chạy chế độ KIỂM MÀN HÌNH ĐẦU, hoặc kiểm chứng sau dựng cho trang địa phương. Mỗi điểm gồm: câu hỏi khách tự hỏi, cách kiểm, điều kiện đạt, trường hợp biên dễ lừa mắt nhìn nhanh, và câu "vì sao tốn khách" viết bằng lời thường để đưa vào báo cáo. Đây là các bài kiểm có phán đoán, không phải bảng chấm điểm cơ học: hai điểm "suýt đạt" trên trang đích của quảng cáo nặng hơn năm điểm đạt sạch trên trang giới thiệu.

**Chọn trang và lời hứa trước khi kiểm.** Kiểm trang khách *thật sự* tới, không phải trang chủ doanh nghiệp tự nghĩ là "website của mình": ưu tiên (1) trang mỗi quảng cáo mở ra (click trả tiền là khách đắt nhất), (2) trang nút website trên hồ sơ Google/Facebook mở ra, (3) trang đang xếp hạng cho từ khoá "<dịch vụ chính> <khu vực>". Nhiều trang khác nhau thì kiểm trang quảng cáo và trang hồ sơ — hai lượt kiểm kỹ thắng năm lượt mỏng. Lời hứa phải ghi lại **nguyên văn** trước khi kiểm: tiêu đề + mô tả quảng cáo, giờ mở cửa trên hồ sơ ("Mở 24 giờ"), mọi offer ("vệ sinh $25", "khảo sát miễn phí"). Lấy lời hứa quảng cáo từ: chủ doanh nghiệp dán/chụp từ tài khoản quảng cáo; Meta Ad Library và Google Ads Transparency Center (tra được quảng cáo VN, tìm theo nhà quảng cáo/tên miền, không theo từ khoá); hoặc tự tìm "<dịch vụ> <khu vực>" trên điện thoại trong khu vực phục vụ — quảng cáo đổi theo vị trí và giờ, nên ghi rõ đã xem ở đâu, lúc nào. Không có quảng cáo đang chạy thì lời hứa là những gì hồ sơ và đoạn trích tìm kiếm đã nói: giờ, dịch vụ, điểm đánh giá hiện cạnh kết quả.

**Cách nhìn màn hình đầu.** Ưu tiên ảnh chụp điện thoại bề rộng 390px (màn hình trong khung trình duyệt của điện thoại phổ thông), chờ ~3 giây để popup/bong bóng chat/banner hiện ra — khách cũng thấy những thứ đó. Không có bản chụp thì đọc HTML theo thứ tự và *ước lượng* màn hình đầu: nó thường chứa header, headline và khoảng 20–70 từ, ít hơn khi ảnh lớn/video/banner nằm trên headline; nội dung nằm quá ~80 từ đầu thường đã dưới màn hình đầu. Báo cáo phải ghi một câu rõ ràng là đứng trên ảnh chụp hay ước lượng từ HTML, vì popup và phần tử dựng bằng JavaScript không thấy được theo đường HTML. Hai cái bẫy làm trang trông tốt hơn hoặc tệ hơn thực tế: số điện thoại trên trang có thể bị công cụ theo dõi cuộc gọi hoán đổi (HTML một số, bản render một số khác — bình thường; điều quan trọng là số hiện trên màn hình gọi tới đúng doanh nghiệp và bấm được), và huy hiệu đánh giá thường nạp bằng JavaScript ("không thấy chữ review trong HTML" không chứng minh màn hình thiếu đánh giá — chỉ ảnh chụp mới kết luận được).

## Chín điểm kiểm

### 1. Khớp lời hứa (promise match)

- **Khách hỏi:** "Có đúng thứ quảng cáo/nguồn dẫn đã hứa không?"
- **Cách kiểm:** đặt cụm từ lời hứa đã ghi ở trên cạnh ảnh chụp; nếu chỉ có HTML, tìm vị trí xuất hiện đầu tiên của từng cụm từ so với vị trí của headline.
- **Đạt:** lời hứa xuất hiện trên màn hình đầu *nguyên văn*, tốt nhất trong headline hoặc dòng ngay dưới nó. Quảng cáo nói "trong ngày" thì trang phải có chữ "trong ngày", không phải "phục vụ nhanh" hay "luôn sẵn sàng vì bạn".
- **Trường hợp biên:** lời hứa nằm ở slide thứ hai của slider — khách không chờ slide hai, tính là thiếu. Lời hứa nằm trong ảnh chữ (banner đồ hoạ) — khách đọc được nếu chữ đủ lớn ở cỡ điện thoại, nhưng công cụ tìm kiếm và hệ AI trả lời không đọc được, ghi chú riêng. Mọi từ khoá quảng cáo cùng đổ về trang chủ — cách sửa thường là một trang cho mỗi lời hứa, không phải nhồi mọi lời hứa vào một headline. Trang ghi lời hứa nhưng doanh nghiệp không giữ được (không ai trực Zalo lúc 2 giờ sáng) — đó là vấn đề vận hành đội lốt vấn đề marketing: báo cho chủ doanh nghiệp, và đừng viết headline đó cho tới khi nó thành thật.
- **Vì sao tốn khách:** cú click không thấy điều quảng cáo đã hứa sẽ quay lại trang kết quả, và cú click đó vẫn đã bị tính tiền.

### 2. Hàng nút liên hệ — Zalo/Messenger ngang hàng nút gọi

- **Khách hỏi:** "Tôi liên hệ ngay bằng kênh tôi quen được không?"
- **Cách kiểm:** trên màn hình đầu phải thấy đồng thời: nút gọi (link `tel:` gọi đúng số đang hiển thị), nút Zalo (mở đúng cuộc trò chuyện Zalo/Zalo OA của doanh nghiệp), nút Messenger (mở đúng Page). Cả ba cùng một hàng hoặc cùng một cụm, kích thước bấm được bằng ngón cái (cao tối thiểu cỡ một dòng chữ lớn). Cuộn xuống: có thanh liên hệ dính (sticky) giữ ít nhất gọi + Zalo ở cuối màn hình không.
- **Đạt:** ba kênh hiện diện ngang hàng, một chạm tới nơi, và vẫn với tới được sau khi cuộn.
- **Trường hợp biên:** nút "Gọi ngay" mà link là `#` hoặc mở trang liên hệ — đó là nút gọi hỏng, phải đọc href thật. Nút Zalo/Messenger chỉ là icon trang trí không có link, hoặc link về trang chủ mạng xã hội thay vì mở cuộc trò chuyện. Số điện thoại chỉ nằm trong ảnh logo — không bấm được, công cụ tìm kiếm cũng không đọc được. Trang desktop-first giấu toàn bộ liên hệ sau menu hamburger trên điện thoại. Ở VN, thiếu nút Zalo trên trang dịch vụ địa phương là lỗi nặng ngang thiếu số điện thoại: phần lớn khách dịch vụ VN nhắn trước khi gọi, và người đang ở chỗ làm thường chỉ nhắn được.
- **Vì sao tốn khách:** khách không tìm thấy kênh liên hệ quen thuộc trong vài giây đầu sẽ nhắn cho đối thủ kế tiếp trên danh sách kết quả — đối thủ đó chỉ cần có nút Zalo bấm được.

### 3. Đúng loại hình và khu vực, bằng lời thường

- **Khách hỏi:** "Đây có đúng loại dịch vụ tôi cần, ở gần tôi không?"
- **Cách kiểm:** đọc headline và dòng chữ lớn nhất trên màn hình đầu — hai thứ này thường khác nhau, khách đọc dòng lớn nhất.
- **Đạt:** gọi tên dịch vụ bằng đúng lời khách dùng và gọi tên khu vực phục vụ. "Sửa điều hoà tại Long Biên" đạt; "Sự thoải mái của bạn là sứ mệnh của chúng tôi" trượt. Tên doanh nghiệp đứng một mình cũng trượt, trừ khi cái tên tự nó nói lên ngành nghề.
- **Trường hợp biên:** doanh nghiệp đa ngành (điện nước, điện lạnh, điện dân dụng) nên dẫn bằng ngành mà quảng cáo/từ khoá tìm kiếm đang nói tới — thêm một lý do quảng cáo cần trang riêng.
- **Vì sao tốn khách:** người lướt từ Google không phân biệt được ngay là mình tới đúng chỗ, và họ không ở lại để tìm hiểu.

### 4. Bằng chứng mạnh nhất, một dòng

- **Khách hỏi:** "Chỗ này có đáng tin không?"
- **Cách kiểm:** tìm điểm sao kèm số lượng review và nguồn ("4,8 sao từ 312 đánh giá Google"), số năm hoạt động, giấy phép/chứng chỉ nếu ngành có, cam kết bảo hành. Đối chiếu con số trên trang với hồ sơ Google/Page đang live.
- **Đạt:** bằng chứng thật mạnh nhất nằm trên màn hình đầu, gần cụm nút liên hệ. Một dòng là đủ.
- **Trường hợp biên:** widget đánh giá nạp muộn hoặc chỉ hiện trên desktop — tin ảnh chụp điện thoại. Điểm trên trang cao hơn hoặc cũ hơn hồ sơ live — khách kiểm tra được; cập nhật lại hoặc bỏ con số và link về hồ sơ. Bằng chứng yếu (dưới ~4,3 sao hoặc vài chục review) thì đừng trưng: dẫn bằng số năm, giấy phép và bảo hành, và việc sửa điểm đánh giá thuộc về `google-business-profile`, không sửa trên trang này. Logo hãng thiết bị mà doanh nghiệp lắp đặt (hãng điều hoà, hãng sơn) là thông tin phụ, không phải bằng chứng về doanh nghiệp.
- **Vì sao tốn khách:** bằng chứng tốt nhất của doanh nghiệp không bao giờ tới được trước mắt người đang chọn nhà cung cấp.

### 5. Đường phụ cho người chưa tiện liên hệ ngay

- **Khách hỏi:** "Giờ tôi chưa nhắn/gọi được, tôi để lại yêu cầu được không?"
- **Cách kiểm:** có nút đặt lịch hoặc form ngắn với tới được từ màn hình đầu (nút bấm cuộn tới hoặc mở form tính là đạt). Đếm số trường khách nhìn thấy.
- **Đạt:** một nút đặt lịch, hoặc một form vài trường (tên, số điện thoại/Zalo, việc cần làm, có thể thêm khu vực). Mỗi trường vượt quá nhu cầu của bước tiếp theo là một lý do bỏ cuộc trên điện thoại.
- **Trường hợp biên:** form chỉ tồn tại ở trang Liên hệ; widget đặt lịch chiếm toàn màn hình ngay khi trang tải; nút "Nhận báo giá" mở form 15 trường. Việc khẩn thì liên hệ trực tiếp đứng đầu, form đứng thứ hai; việc định kỳ (đặt lịch được) thì đặt lịch có thể dẫn đầu — ở VN đường phụ phổ biến nhất vẫn là nút nhắn Zalo để khách tự quay lại khi tiện, nên đừng cắt nó khỏi vai trò đường phụ.
- **Vì sao tốn khách:** người không liên hệ được ngay sẽ đặt lịch/để lại yêu cầu ở nơi nào cho phép, và mỗi câu hỏi thêm trên điện thoại là một cơ hội bỏ cuộc.

### 6. Lý do hành động hôm nay

- **Khách hỏi:** "Vì sao là chỗ này, và vì sao là ngay bây giờ?"
- **Cách kiểm:** tìm một lý do cụ thể và thật: còn lịch trống hôm nay, thời gian phản hồi ("phản hồi trong 15 phút, 7h–19h"), ưu đãi thật đang chạy, hoặc neo giá thật.
- **Đạt:** ít nhất một lý do thật, cụ thể, nằm trên màn hình đầu.
- **Trường hợp biên:** khẩn cấp giả (đồng hồ đếm ngược tự chạy lại) phá niềm tin ngay khi bị phát hiện. "Liên hệ ngay hôm nay!" không kèm lý do không phải là lý do.
- **Vì sao tốn khách:** người đang so ba doanh nghiệp sẽ chọn doanh nghiệp cho họ một lý do để quyết ngay.

### 7. Giá rõ bằng VND

- **Khách hỏi:** "Việc này tốn khoảng bao nhiêu?"
- **Cách kiểm:** màn hình đầu hoặc ngay dưới nó có giá/khoảng giá thật ghi rõ bằng đồng (ví dụ "$25", "từ $150") hoặc cách tính giá viết thành lời ("báo giá sau khảo sát, chốt giá trước khi làm — không phát sinh ngoài báo giá"). Đối chiếu mọi con số giá trên trang với giá doanh nghiệp thật sự thu: hỏi chủ doanh nghiệp đúng một câu "đây có phải giá anh/chị đang thu không?"
- **Đạt:** khách ước lượng được túi tiền của mình trước khi liên hệ, bằng VND, và con số đó là thật.
- **Trường hợp biên:** giá cố định cho việc định kỳ thì trưng ngay trên màn hình đầu càng tốt. "Liên hệ để biết giá" đứng cạnh một quảng cáo đã hứa giá cụ thể là không khớp lời hứa (quay lại điểm 1). Doanh nghiệp không công bố số thì mô tả *cách tính giá* thành lời — cấm bịa một khoảng giá cho có. Giá trong FAQ và dữ liệu cấu trúc phải nói cùng một điều với giá nhìn thấy, vì hệ AI trả lời trích chúng nguyên văn (xem lỗi giá bịa ở nhóm lỗi dưới).
- **Vì sao tốn khách:** ở thị trường VN, giá mập mờ là lý do bỏ trang hàng đầu với dịch vụ có giá tham chiếu được; khách mặc định nơi giấu giá là nơi đắt hoặc sẽ phát sinh.

### 8. Không gì che màn hình

- **Khách hỏi:** "Cái gì đang che trang của tôi vậy?"
- **Cách kiểm:** ảnh chụp sau ~3 giây. Popup, bong bóng chat, banner cookie, thanh ưu đãi có che headline hoặc cụm nút liên hệ không.
- **Đạt:** headline và cụm nút liên hệ nhìn thấy ngay, không phải đóng thứ gì trước.
- **Trường hợp biên:** banner cookie theo yêu cầu pháp lý có thể ở lại nhưng phải nhỏ và ở đáy. Bong bóng chat Zalo/Messenger nổi đè đúng lên thanh liên hệ dính là lỗi rất phổ biến và sửa trong vài phút (dời bong bóng lên trên thanh, hoặc chỉ hiện sau khi cuộn). Lưu ý nghịch lý bản VN: bong bóng Zalo nổi vừa là *kênh liên hệ* (điểm 2) vừa có thể là *vật che* (điểm này) — đạt khi nó nằm gọn một góc và không đè lên headline/nút chính.
- **Vì sao tốn khách:** thứ đầu tiên khách thấy sau khi bấm vào từ Google là một thứ phải đóng đi, thay vì doanh nghiệp.

### 9. Tốc độ trên điện thoại

- **Khách hỏi:** không hỏi gì — họ rời đi khi màn hình còn trắng.
- **Cách kiểm:** PageSpeed Insights (pagespeed.web.dev, tab Mobile) cho bức tranh tổng; dung lượng ảnh chính là thủ phạm thường gặp nhất và kiểm được không cần công cụ (đọc kích thước file ảnh hero); trang dựng bằng page builder nặng nhiều MB mã cũng lộ ở kích thước HTML.
- **Đạt:** màn hình đầu hiện nhanh trên kết nối di động VN; ảnh chính được cắt cỡ cho điện thoại (dưới 1 MB, ảnh chụp thường chỉ nên vài trăm KB).
- **Trường hợp biên:** video nền ở hero hiếm khi giúp trang dịch vụ và gần như luôn làm chậm. Ảnh cỡ desktop (rộng 2.000px+) gửi nguyên cho điện thoại là lỗi kinh điển.
- **Vì sao tốn khách:** người thấy màn hình trắng sẽ bấm quay lại và liên hệ kết quả kế tiếp.

## Nhóm lỗi dưới màn hình đầu — phá niềm tin chậm

Các lỗi này nằm trong mã nguồn, chuyển hướng hoặc cấu trúc site; khách ít thấy trực tiếp nhưng chúng tốn khách qua xếp hạng tìm kiếm, qua các hệ AI trả lời lặp lại dữ kiện sai, và qua cảm giác bị lừa khi giá/điểm thật khác trên trang. Kiểm sau 9 điểm trên.

- **Giá bịa hoặc giá cũ.** Đọc mọi chuỗi giá trên trang và trong dữ liệu cấu trúc (trường `priceRange`, câu trả lời FAQ chứa số tiền). Phiên bản phổ biến: FAQ ghi khoảng giá mà chủ doanh nghiệp chưa bao giờ thu — người dựng trang tự viết. Dữ kiện FAQ bị trích nguyên văn vào đoạn trích tìm kiếm và câu trả lời AI, nên giá sai đi xa hơn trang. Sửa: viết mô hình giá thật thành lời; visible FAQ và dữ liệu cấu trúc phải nói cùng một điều.
- **Điểm đánh giá tự ghi cứng.** Đối chiếu mọi `aggregateRating` trong dữ liệu cấu trúc với hồ sơ Google live. Phiên bản phổ biến: 5,0 sao hoàn hảo ghi cứng, không đổi dù hồ sơ thật thay đổi. Google từ lâu không hiển thị sao cho review doanh nghiệp tự đánh dấu về chính mình, nên dữ kiện ghi cứng không kiếm được gì trên tìm kiếm và là một khẳng định trên trang mà khách kiểm chứng được — sai là mất niềm tin. Sửa: gỡ điểm tự ghi khỏi dữ liệu cấu trúc, giữ một khối thông tin doanh nghiệp trung thực (tên, địa chỉ/khu vực, số điện thoại, giờ), và hiển thị điểm live cho người đọc dạng chữ gần nút liên hệ.
- **Link cũ dẫn vào trang lỗi.** Thu thập mọi URL dẫn người vào site (link website trên hồ sơ Google/Page, URL đích của từng quảng cáo, link trên các danh bạ, URL cũ) và đi theo từng cái tới trạng thái cuối — phải là trang sống (200), không phải 404 hay chuỗi chuyển hướng vòng. Sửa: mỗi URL cũ một chuyển hướng tới trang sống gần nhất; chạy lại kiểm tra sau khi sửa vì luật chuyển hướng hay va nhau ở dấu gạch chéo và www.
- **Ảnh nặng nhiều MB.** Ảnh hero cỡ desktop gửi cho mọi điện thoại. Sửa: bản WebP/AVIF cỡ điện thoại cho hero, bản desktop chỉ tải ở bề rộng desktop — trên hầu hết nền tảng dựng trang đây là một cài đặt, không phải dựng lại.
- **Trang khu vực trùng lặp.** Lấy 2–3 trang khu vực, bỏ tên khu vực ra rồi so: nếu chỉ khác nhau cái tên thì chúng là một trang sao chép. Công cụ tìm kiếm gộp các bản gần-trùng thành một và tự chọn bản hiển thị; khách tới trang cũng không học được gì về khu vực của họ. Sửa: ít trang hơn nhưng thật hơn (việc đã làm ở đó, thời gian di chuyển, phường cụ thể đã phục vụ) hoặc gộp các khu vực mỏng thành một trang khu vực phục vụ — chi tiết thuộc `local-seo-plan`.
- **Số liên hệ lệch nhau giữa các bề mặt.** Liệt kê mọi số điện thoại/Zalo trên site, trong dữ liệu cấu trúc, trên hồ sơ Google và các danh bạ: mỗi số phải là một đường dây doanh nghiệp thật sự nghe và theo dõi được. Phiên bản phổ biến: số cũ còn sót trong một góc hồ sơ đưa liên hệ ra ngoài mọi hệ thống đếm, nên các liên hệ đó không xuất hiện trong bất kỳ báo cáo nào. Sửa: một số chính ở mọi nơi khách đọc, rà lại các trường chữ của hồ sơ theo quý vì chúng dễ bị quên nhất.

Đọc các lỗi cùng nhau: một lỗi là một việc sửa; nhiều lỗi cùng lúc (giá bịa + điểm ghi cứng + trang khu vực sao chép) thường nghĩa là site được dựng từ mẫu bởi người chưa từng hỏi chủ doanh nghiệp điều gì — nói thẳng điều đó trong báo cáo, vì cách sửa rẻ nhất có thể là một lượt rà soát trung thực toàn site thay vì danh sách vá víu.

## Thứ tự xếp hạng khi báo cáo

Xếp theo **số khách mất trước, công sức sau**; thứ tự mặc định (được đổi khi có lý do nêu rõ):

1. Thứ chặn đứng liên hệ: quảng cáo/hồ sơ mở vào trang lỗi, màn hình đầu không có kênh liên hệ bấm được, nút liên hệ trỏ sai đích, popup che kín màn hình.
2. Lời hứa đã trả tiền mà thiếu: mỗi click vào quảng cáo đó đều đã tốn tiền và khách tới vì đúng chữ đó.
3. Bằng chứng đã có mà giấu: điểm đánh giá mạnh không trưng, giấy phép/bảo hành chôn sâu.
4. Headline không nói làm gì, ở đâu.
5. Giá mập mờ hoặc giá sai (đẩy lên đầu khi giá sai *nhìn thấy được* và khách sẽ đối chiếu khi báo giá thật).
6. Không có đường phụ cho người chưa tiện liên hệ (đẩy lên cao với dịch vụ định kỳ/đặt lịch).
7. Trang chậm, nặng.
8. Nhóm lỗi phá niềm tin ở trên (đẩy lên đầu khi lỗi *nhìn thấy được* với khách hoặc phá một link đang trả tiền).

Trọng số theo traffic: lỗi trên trang mọi quảng cáo mở ra nặng hơn cùng lỗi đó trên trang giới thiệu. Việc sửa 10 phút mở khoá được liên hệ đi trước việc thiết kế lại. Giữ danh sách ngắn: **5–7 mục** — dài hơn thì chủ doanh nghiệp không sửa mục nào. Mục **Sửa trước** là một mục duy nhất, chọn vì nó tốn nhiều khách nhất trên mỗi phút công sửa, kèm lý do trong một câu. Mỗi mục trong báo cáo phải gồm: khách thấy gì (trích nguyên văn trang hoặc trỏ ảnh chụp), vì sao tốn khách bằng lời thường, cách sửa (đúng chữ/phần tử cần thêm), ước lượng công sức. Không mục nào được đứng trên phỏng đoán: không nhìn thấy thì ghi vào phần Nguồn và giả định.
