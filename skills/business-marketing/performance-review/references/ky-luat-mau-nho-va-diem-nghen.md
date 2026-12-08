# Kỷ luật mẫu nhỏ, toán điểm nghẽn và bản chất số của từng nguồn

Nạp file này trước Pha 2 (Chẩn đoán) của `performance-review`. Đây là tầng phán đoán: đọc mẫu nhỏ sao cho trung thực, tìm điểm nghẽn của phễu bằng số, tật riêng của từng nguồn số, và chỉ số nào đáng kể theo kênh. Mọi con số trong ví dụ là minh hoạ, trừ chỗ ghi rõ là ngưỡng có nguồn.

## 1. Kỷ luật mẫu nhỏ

Phần lớn doanh nghiệp nhỏ có `n` ở hàng chục đến hàng trăm mỗi kỳ, không phải hàng triệu như tài liệu A/B test giả định. Trực giác thay cho công thức: **một chênh lệch là thật khi số đếm của sự kiện hiếm hơn không thể plausibly hoán đổi cho nhau vì tình cờ.** Số đếm một chữ số hoán đổi nhau suốt; số đếm cách nhau gấp đôi ở mức 20+ sự kiện mỗi phía thì hầu như không.

Ví dụ đã tính sẵn (thật hay nhiễu):

- **THẬT.** Tiêu đề A: 41 lượt nhấp, tiêu đề B: 17 lượt nhấp, trên hai nửa bằng nhau của một đợt gửi — gấp 2,4 lần trên 58 sự kiện nhấp. Lật vài lượt nhấp cũng không khép được khoảng cách đó. Phán: rõ ràng thắng, viết prior.
- **NHIỄU.** Biến thể trang A chuyển đổi 4,4%, biến thể B 3,8%, trên ~180 phiên mỗi phía — tức 8 đơn so với 7 đơn. Cách nhau đúng một tâm trạng của một khách. Phán: không phát hiện được chênh lệch ở cỡ `n` này; muốn thấy hiệu ứng 15% cần khoảng gấp 10 lần traffic — hãy thử thay đổi lớn hơn thay vì tinh chỉnh.
- **THẬT nhờ nhất quán.** Hook dạng câu hỏi thắng hook trực tiếp ở 5/5 đợt gửi tuần, mỗi đợt riêng lẻ đều quá nhỏ để phán. Năm kết quả độc lập cùng hướng là bằng chứng mạnh. Viết prior với `n=5 đợt gửi`.
- **BẪY: mẫu số dịch chuyển.** Tỉ lệ nhấp "tăng gấp đôi" nhưng lượt hiển thị rơi từ 1.200 xuống 80 vì ngân sách bị chuyển đi. Chỉ số không hề cải thiện; khán giả đã thay đổi. Luôn kiểm tra mẫu số trước khi ăn mừng một tỉ lệ.
- **BẪY: cắt lát phân đoạn.** Mẫu nhỏ cắt đủ nhiều cách kiểu gì cũng ra một "bên thắng" (khách mobile tuần 2 thích biến thể B). Phân đoạn không được nêu tên *trước* khi nhìn dữ kiện thì đó là giả thuyết cho phép thử sau, không bao giờ là phát hiện.

Luật vận hành: báo cáo hướng và độ lớn thô ("khoảng gấp đôi", "gần như không đổi"), không phần trăm giả chính xác trên số đếm hai chữ số. So **số đếm của sự kiện hiếm hơn**, không so tỉ lệ. Không p-value, không "tin cậy 95%" trên mẫu nhỏ; bộ phán quyết trung thực là *rõ ràng thắng / nghiêng về / chưa biết được (kèm `n` bao nhiêu thì biết)*. Khi `n` không lớn thêm được trong tương lai gần, ưu tiên phép thử có hiệu ứng kỳ vọng gấp đôi trở lên (đổi lớp hook, đổi offer) thay vì tinh chỉnh (màu nút, dấu phẩy) mà mẫu nhỏ không bao giờ phân xử nổi.

**Cần bao nhiêu sự kiện để gọi một bên thắng** — quy tắc ngón tay cái theo bậc độ lớn, đếm bằng sự kiện hiếm hơn (lượt nhấp, đơn) **mỗi phía**:

| Hiệu ứng muốn thấy | Sự kiện mỗi phía trước khi phán |
|---|---|
| ~gấp đôi trở lên | ~20–30 |
| ~1,5 lần | ~75–100 |
| ~1,2 lần | ~500+ |
| ~1,1 lần | hàng nghìn — ngoài tầm hầu hết danh sách nhỏ; đừng chạy phép thử này |

Dùng bảng cả hai chiều: để từ chối phán quyết ("8 đơn so với 6 đơn không thể hiện được 1,3 lần") và để định cỡ phép thử tiếp theo ("mỗi đợt gửi ~40 lượt nhấp thì chỉ giả thuyết gấp đôi là kiểm chứng được — chọn thay đổi lớn hơn").

## 2. Toán điểm nghẽn của phễu — ví dụ đã làm sẵn

Tháng minh hoạ của một doanh nghiệp dịch vụ: 6.200 phiên → 148 lead → 9 đơn chốt.

| Tầng | Tỉ lệ | Khoảng đạt được điển hình* | Đọc |
|---|---|---|---|
| Phiên → lead | 2,4% | ~2–5% cho một trang offer tập trung | Trong khoảng |
| Lead → đơn | 6,1% | ~10–25% cho danh sách ấm, được chăm sóc | **Rò nặng nhất** |

Cách đi: traffic đủ (6.200 phiên là đủ thể tích để phán). Bắt lead ở mức giữa khoảng: cải thiện được, chưa hỏng. Lead → đơn ở 6,1% so với khoảng đạt được ~10–25% là tầng xa mức đạt được nhất, nên đây là **vấn đề offer** (hoặc vấn đề đường chăm sóc), không phải vấn đề traffic. Tăng gấp đôi traffic ở cùng tỉ lệ chỉ mua thêm 9 đơn và gấp đôi chi phí; sửa lead → đơn lên mức khiêm tốn 15% biến chính số lead hiện có thành ~22 đơn. Sửa tầng rò nặng nhất so với khoảng đạt được của nó trước — mọi cải thiện ở thượng nguồn đều chảy qua nó, nên một tầng rò đánh thuế lên toàn bộ việc còn lại.

\* Khoảng đạt được ở đây rút từ bối cảnh doanh nghiệp dịch vụ Mỹ trong tài liệu nguồn của bộ skill gốc — **chưa có bộ benchmark công bố tương đương cho Việt Nam**. Dùng làm điểm khởi đầu đối chiếu ở những lượt đầu; sau 2–3 kỳ đo, thay bằng khoảng dao động thật của chính doanh nghiệp và ghi ngày thay (xem mục 6 của bản lọc và mục Kiểm chứng & giới hạn trong SKILL.md). Đây là kỷ luật "mốc nền VN phải tự đo", không phải chi tiết trang trí.

Chữ viết tắt phân loại: rò nặng nhất ở tầng trên cùng = vấn đề traffic (thể tích hoặc độ liên quan); tầng giữa = vấn đề chuyển đổi (trang, magnet, ma sát); tầng dưới = vấn đề offer (định vị, giá, niềm tin, follow-up). Luôn nêu rõ chẩn đoán tiêu đề thuộc loại nào.

## 3. Tật của từng nguồn số

| Nguồn / chỉ số | Tật | Cách xử lý |
|---|---|---|
| Lượt mở email | Tính năng bảo mật của Apple Mail tải trước pixel theo dõi nên "mở" bắn cả khi không có người nhìn. Mức thổi phồng tuỳ tỉ lệ người dùng Apple trong danh sách; so sánh giữa các danh sách hoặc qua thời gian đều không tin được | Phán bằng lượt nhấp, phản hồi, huỷ đăng ký, chuyển đổi. Mở chỉ dùng làm chuông báo lao dốc khả năng vào hộp thư (rơi đột ngột = vấn đề vị trí hộp thư) |
| Lượt nhấp email (B2B) | Máy quét bảo mật nhấp mọi liên kết ngay khi thư đến, thổi phồng lượt nhấp | Giảm trọng các đợt nhấp bùng nổ tức thì (mọi liên kết, vài giây sau gửi). Phản hồi là thứ không giả được — trọng số cao nhất |
| Chuyển đổi / sự kiện chính trên công cụ phân tích web (GA4) | Là số **mô hình hoá** (người dùng từ chối theo dõi được ước lượng bù); dữ kiện cần thời gian xử lý và phần ghi công còn dịch chuyển trong nhiều ngày sau khi kỳ đóng | Chờ dữ kiện ổn định (ít nhất ~48 giờ, an toàn là 72 giờ) trước khi phán một ngày; so các kỳ được đo cùng một cách; coi số sự kiện là ước lượng, không phải bút toán sổ sách. Con số giờ/ngày chính xác thay đổi theo tài liệu của Google — kiểm tra tài liệu chính thức tại thời điểm chạy nếu cần trích dẫn |
| Báo cáo khám phá (explorations) của GA4 | Bị lấy mẫu trên khoảng ngày lớn | Dùng báo cáo chuẩn hoặc xuất dữ kiện thô khi cần đếm |
| Nền tảng quảng cáo (Meta/Google/TikTok) | Chuyển đổi được **ghi bổ sung trong ~72 giờ** sau chi tiêu; chuyển đổi xem-qua (view-through) thổi phồng "kết quả"; CTR mục dần khi tần suất tăng | Không bao giờ giết hay phong vương một ô test trong 72 giờ sau lần chi cuối. Ưu tiên chuyển đổi nhấp-qua khi phán. CTR rơi khi tần suất qua ~2–3 là creative đuối, không phải thông điệp sai — xoay creative trước khi đổi hook |
| Vị trí trung bình Search Console | Trung bình có trọng số theo lượt hiển thị trên mọi truy vấn: "vị trí 8,2" có thể là vị trí 3 lúc này và 15 lúc khác; một phần truy vấn dài bị ẩn danh; dữ kiện trễ ~2–3 ngày | Coi vị trí là một phân phối, không phải một thứ hạng. Lượt nhấp và lượt hiển thị là số cứng. Vị trí 8–15 kèm hiển thị thật = khoảng cách với tới được (striking distance) |
| Phân tích của nền tảng mạng xã hội | Định nghĩa reach/hiển thị khác nhau theo nền tảng và thay đổi không báo trước; số người theo dõi trôi theo ý nền tảng | Chỉ so trong cùng nền tảng, cùng kỳ. Phán bằng chỉ số tương tác ở mục 4, không phán bằng reach |
| Tổng số giữa các nguồn | Chuyển đổi của nền tảng ads, sự kiện của công cụ phân tích web và số của hệ thống đơn **không bao giờ khớp**: khác cửa sổ ghi công, mô hình và cách khử trùng — theo thiết kế | Chọn một nguồn sự thật cho từng câu hỏi (số nền tảng cho so sánh trong nền tảng; hệ thống đơn/Page làm mẫu số cho câu hỏi "có khách thật không") và không bao giờ "hoà" chúng thành một con số pha trộn |
| Hành động cục bộ do Google lưu trữ ("bấm gọi từ hồ sơ", "chỉ đường" trên Google Business Profile) | Được đếm khi xảy ra sau một tương tác quảng cáo trong cửa sổ ghi công (mặc định dài ngày), kể cả lần chạm sau đó vào hồ sơ tự nhiên của doanh nghiệp. Doanh nghiệp địa phương có tiếng nhận các hành động này mỗi ngày, có quảng cáo hay không | Coi con số là cận trên của hoạt động vốn có, không phải nhu cầu quảng cáo tạo ra. Đọc đối chiếu nhật ký liên hệ thật; kiểm bằng pause test trước khi ghi công |
| Nhật ký cuộc gọi / liên hệ thô | Gồm spam, gọi nhầm, nhà cung cấp và khách đang hỏi việc đã đặt; giờ thường theo UTC; thư thoại được ghi khác nhau theo hệ thống | Dùng cuộc gọi đến được nghe máy từ 30 giây trở lên trên số công khai + người gọi duy nhất; đổi về giờ địa phương trước khi chia theo ngày/giờ |
| Ảnh chụp dashboard bất kỳ | Độ trung thực thấp nhất: khoảng bị cắt, số làm tròn, bộ lọc đang bật mà người đọc không thấy | Chép số đọc được, gắn nhãn `CHƯA RÕ` cho phần còn lại, ghi khoảng ngày hiển thị hoặc sự vắng mặt của nó |

## 4. Ba chỉ số đáng kể theo kênh

- **Email:** lượt nhấp (trên số đã gửi thành công), phản hồi, tỉ lệ huỷ đăng ký/khiếu nại. Mở chỉ là chẩn đoán bị thổi phồng. Tỉ lệ khiếu nại là chỉ số có vách đá: theo quy định người gửi hàng loạt của Gmail/Yahoo, tỉ lệ khiếu nại spam phải giữ **dưới 0,10%** để an toàn và **0,30% là mốc bị xử lý** (nguồn: tài liệu chính thức về người gửi hàng loạt của Google — kiểm tra lại tại thời điểm chạy vì ngưỡng thuộc chính sách nền tảng).
- **SEO / được AI trích dẫn:** lượt hiển thị (tín hiệu sớm rằng Google đang thử trang), lượt nhấp, và lượt được AI trích dẫn/nhắc tới (mục 5). Vị trí trung bình là dẫn xuất; thứ hạng không kèm hiển thị là chuyện phiếm.
- **Quảng cáo trả phí:** CPA so với LTV — tỉ lệ duy nhất quyết định tăng hay giết; CTR làm sức khoẻ creative; đường cong đuối (CTR theo tần suất) làm chuông báo xoay creative. Chỉ số chi tiêu (CPM) giải thích chi phí, không bao giờ là thành công.
- **Mạng xã hội:** phản hồi/bình luận có nội dung, lượt nhấp vào hồ sơ, lượt nhấp liên kết. Người theo dõi là phù phiếm; hiển thị là tâm trạng; cả hai tự chúng không đủ sức sinh một mục learnings.

## 5. Nhận diện traffic từ trợ lý AI

Trong công cụ phân tích web, tách traffic có nguồn giới thiệu là các bề mặt AI thành kênh riêng: các tên miền thường gặp gồm `chatgpt.com`, `perplexity.ai`, `claude.ai`, `gemini.google.com`, `copilot.microsoft.com`, `meta.ai` và các tham số `utm_source` mang tên tương tự (trợ lý AI ngày càng gắn thẻ nguồn vào liên kết chúng trích dẫn). **Danh sách này cũ đi nhanh**: một số nền tảng phân tích đã có sẵn nhóm kênh AI riêng trong giao diện — tại thời điểm chạy, kiểm tra trực tiếp trong công cụ đang dùng và tài liệu chính thức của nó thay vì tin danh sách trên là đủ. Lưu ý: một số bề mặt AI cắt bỏ thông tin giới thiệu, nên traffic AI đo được là **sàn**, không phải tổng; một đợt tăng "trực tiếp" rơi vào các trang thông tin sâu là cái bóng khả nghi của traffic AI — báo cáo điều đó dưới dạng suy luận, có gắn nhãn.

Vì sao đáng tách dù thể tích nhỏ: khách đến từ AI đã được trợ lý trả lời phần cơ bản và *giới thiệu trang này* — một lời trích dẫn là một lời giới thiệu ấm, không phải một lần khớp từ khoá, nên nhóm này thường chuyển đổi cao hơn traffic tìm kiếm thường. Đọc hai cách: (1) theo trang — trang nào kiếm được traffic AI là trang đang được trích dẫn, cần bảo vệ và giữ tươi, danh sách đó giao cho `ai-search` mở rộng dấu chân; (2) theo phễu — nếu chuyển đổi của nhóm AI chạy khoảng gấp đôi nhóm tìm kiếm thường, việc tối ưu cho AI là chính đáng ngay cả khi số phiên còn nhỏ. Kỷ luật mẫu nhỏ áp dụng gấp đôi ở đây: `n` của traffic AI thường rất nhỏ, phán hướng và tỉ lệ chuyển đổi so với nhóm thường, không phán số đếm thô.

## 6. Các tình huống đọc số thường gặp

- **Nền tảng báo chuyển đổi tăng, mẫu số đứng yên.** Đọc: kênh đang giành công nhiều hơn, hoặc cửa sổ ghi công vừa được nới, hoặc một chiến dịch bám đuổi/thương hiệu vừa được bật. Việc làm: kiểm tra thay đổi cài đặt trong kỳ trước khi khen creative; nếu chi tiêu đáng kể, đề xuất pause test.
- **Mẫu số tăng, mọi kênh đều báo giảm.** Đọc: có lực ngoài marketing (mùa vụ, hiệu ứng truyền miệng, một bài đăng tự nhiên lan truyền, đối thủ vừa rút). Việc làm: ghi nhận thành quan sát, kiểm tra nguồn "trực tiếp/không rõ nguồn" tăng ở đâu; đừng ép một kênh nhận công thay.
- **CTR tăng gấp đôi sau khi thu hẹp tệp.** Đọc: bẫy mẫu số dịch chuyển (mục 1) — khán giả thay đổi, không phải thông điệp tốt lên. Việc làm: so số đếm tuyệt đối của sự kiện đích, không so tỉ lệ.
- **Một ô test "thắng lớn" trong 48 giờ đầu.** Đọc: số nền tảng chưa ổn định (ghi bổ sung ~72 giờ) cộng mẫu nhỏ. Việc làm: chờ đủ cửa sổ ổn định và đủ ngưỡng sự kiện ở mục 1 rồi phán lại; cấm phong vương sớm.
- **Email mở cao, nhấp thấp.** Đọc: mở bị thổi phồng bởi Apple Mail; nhấp mới là tín hiệu thật. Việc làm: phán đợt gửi bằng nhấp/phản hồi/huỷ đăng ký; kiểm tra vị trí hộp thư nếu mở *rơi đột ngột* (đó là lúc chỉ số mở có ích).
- **Hai nguồn cho hai con số khác nhau cho cùng một chiến dịch.** Đọc: bình thường — khác cửa sổ ghi công và khử trùng. Việc làm: chọn nguồn sự thật theo câu hỏi (mục 3, hàng cuối bảng) và ghi lựa chọn đó vào Nguồn và giả định; tuyệt đối không lấy trung bình hai số.
- **Traffic "trực tiếp" tăng, rơi vào trang thông tin sâu.** Đọc: có thể là cái bóng của traffic AI bị cắt thông tin giới thiệu (mục 5). Việc làm: ghi dưới dạng suy luận có nhãn, đối chiếu trang nào tăng với trang nào đang được AI trích dẫn.
- **Lead nhiều nhưng đơn không tăng.** Đọc: chưa chắc là vấn đề offer — kiểm tra liên hệ bị lỡ và tốc độ phản hồi trước (cuộc gọi không nghe, tin nhắn trả lời chậm trông giống hệt lead kém). Việc làm: đọc nhật ký liên hệ; nếu nghẽn ở phản hồi, chuyển sang `churn-prevention` trước khi đụng offer.

## 7. Thiết kế phép thử khi `n` không lớn thêm được

Doanh nghiệp nhỏ không thể "chạy lâu hơn cho đủ mẫu" với mọi câu hỏi — có những phép thử mà cỡ mẫu sẵn có không bao giờ phân xử nổi. Kỷ luật thiết kế:

- **Chọn giả thuyết có hiệu ứng kỳ vọng lớn.** Ở ~40 sự kiện mỗi phía, chỉ chênh lệch khoảng gấp đôi mới đọc được (bảng ở mục 1). Vậy phép thử phải so những thứ khác nhau ở cấp độ lớp: lớp hook khác, offer khác, bề mặt khác — không so hai biến thể của cùng một ý.
- **Gộp bằng nhất quán thay vì gộp bằng thể tích.** Không đủ `n` trong một lần thì lặp lại phép thử nhỏ ở nhiều lần độc lập và đếm số lần cùng hướng (3+ lần cùng hướng đạt thanh ghi learnings). Đây là cách doanh nghiệp nhỏ tích lũy bằng chứng thay cho một A/B test lớn duy nhất.
- **Đặt tên phân đoạn trước khi nhìn.** Mọi cắt lát (theo kênh, theo tệp, theo tuần) muốn được phán như phát hiện phải được nêu tên trong kế hoạch đo *trước* khi dữ kiện về. Cắt lát sau khi nhìn là máy sản xuất "bên thắng" giả.
- **Chấp nhận câu hỏi không trả lời được.** Có những câu hỏi (hiệu ứng 10–20% của một thay đổi nhỏ) nằm ngoài tầm đo của doanh nghiệp ở quy mô hiện tại. Nói thẳng điều đó, ghi vào quyết định còn mở, và chuyển nguồn lực sang câu hỏi đo được — đây là một kết luận chuyên môn, không phải thất bại của lượt đo.

## 8. Đọc một kênh đối chiếu mẫu số

Khi mẫu số đứng yên trong lúc chuyển đổi tự báo của một kênh dao động mạnh (cắt ngân sách, tạm dừng, chiến dịch mới), kênh đó phần lớn đang **giành công**. Khi mẫu số chuyển động cùng chiều chi tiêu của kênh, ở cả hai hướng tăng và giảm, kênh đó đang **mang khách thật**. Kỷ luật mẫu nhỏ vẫn áp dụng: so với khoảng dao động tuần-qua-tuần bình thường của mẫu số, không so với một tuần đơn lẻ trước đó. Đây là bản chất của pause test ở dạng quan sát — pause test chủ động (SKILL.md, Pha 3) là phiên bản có kiểm soát của cùng một logic.
