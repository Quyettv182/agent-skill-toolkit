---
name: "niche-to-offer"
description: "Chạy liền mạch một chuỗi nghiên cứu ngách ăn tiền đến đóng gói offer trong 5 pha có cổng quyết: mở brief file, nghiên cứu và chấm ngách bằng scorecard VN 100 điểm (có chặn trần test clone 72 giờ và người trả tiền), kiểm chứng hành vi bằng Mom Test và pretotype, soi đối thủ gồm cả giải pháp thay thế kiểu Dunford và định vị 5 thành phần, đóng gói offer theo quy trình 5 bước của Hormozi kèm định giá đo lường Van Westendorp. Dùng khi người dùng muốn tìm/chấm một ngách, kiểm chứng một ý tưởng kinh doanh, soi đối thủ trong một ngách, hoặc dựng offer cho một sản phẩm/dịch vụ. Không dùng cho việc chỉ viết nội dung marketing cho sản phẩm đã có (đi các skill marketing lá), hay định giá một sản phẩm lẻ không qua nghiên cứu ngách."
---
# Nghiên cứu ngách ra offer — một lệnh chạy liền mạch 5 pha

> **Credits:** tự xây · Chắt lọc từ fullstack-ai-starter (MIT, © Hoang Vu) + các khung công bố (Hormozi 2021, Dunford 2019, Savoia 2019, Fitzpatrick 2013, Van Westendorp 1976)

Skill này là một **quy trình điều phối chuỗi**: một lệnh chạy liền mạch từ một ý tưởng/ngách ban đầu tới một offer đã đóng gói, qua 5 pha có cổng quyết, với toàn bộ trạng thái nằm trong một **brief file** (hồ sơ ngách dạng file) để chuỗi sống sót qua việc ngữ cảnh bị nén (compaction) và qua nhiều phiên làm việc. Kiến trúc chuỗi học từ gói fullstack-ai-starter (một agent điều phối + các pha nối nhau bằng mẫu đầu ra cố định + một scorecard — bảng chấm điểm — làm cổng quyết), nhưng đã thay 6 điểm theo kỷ luật nhà: trạng thái bằng file thay vì chỉ trong ngữ cảnh, nguồn dữ liệu thị trường Việt Nam thay cho nguồn Mỹ, cổng duyệt người giữa các pha, thêm pha kiểm chứng hành vi mà gói gốc thiếu, thêm định giá bằng đo lường thay cho chỉ tâm lý giá, và cắm hai tôn chỉ của nhà (test clone 72 giờ, xác định người trả tiền) thành cơ chế chặn trần trong scorecard.

## Mục đích và khi nào dùng

Dùng khi người dùng muốn: tìm hoặc chấm một ngách để làm sản phẩm/dịch vụ; kiểm chứng một ý tưởng kinh doanh trước khi bỏ tiền và thời gian; soi đối thủ trong một ngách cụ thể; dựng offer (gói đề xuất bán hàng gồm sản phẩm lõi, quà kèm, bảo đảm và giá) cho một ý tưởng đã qua kiểm chứng. Đầu ra cuối là một brief file hoàn chỉnh chứa điểm ngách, bằng chứng hành vi, bảng đối thủ, định vị và offer stack (chồng giá trị — danh sách các thành phần xếp chồng để tăng giá trị cảm nhận) kèm căn cứ giá.

Không dùng khi: sản phẩm đã có và chỉ cần viết nội dung marketing (đi các skill marketing lá trong thư viện); chỉ cần định giá một sản phẩm lẻ mà không qua nghiên cứu ngách; hoặc ngách đã có brief hoàn chỉnh và chỉ cần sửa một mục nhỏ (khi đó mở brief cũ và sửa trực tiếp, ghi ngày).

## Đầu vào tối thiểu từ người dùng

Trước Pha 0, cần tối thiểu:

1. **Ý tưởng hoặc ngách**: sản phẩm/dịch vụ định làm, hoặc lĩnh vực đang cân nhắc (càng cụ thể càng tốt; nếu người dùng mới có lĩnh vực rộng, pha 1 sẽ sinh ngách ứng viên trước).
2. **Khách mục tiêu sơ bộ**: ai là người dùng, ai là người trả tiền — hai vai này có thể là hai người khác nhau; nếu chưa rõ, ghi "chưa rõ" chứ không đoán, vì đây là dữ kiện bị chấm ở Pha 1 và Pha 2.
3. **Ràng buộc nếu có**: ngân sách, thời gian, kỹ năng sẵn có, kênh phân phối sẵn có, thị trường địa lý (mặc định là Việt Nam).

Thiếu mục 1 thì hỏi lại trước khi mở brief. Thiếu mục 2 hoặc 3 thì mở brief với trường để trống ghi rõ "chưa có", không tự điền.

## Quy trình 5 pha

Mọi pha đều **đọc brief file trước khi làm và ghi kết quả vào brief file ngay khi xong** — không giữ kết quả chỉ trong ngữ cảnh hội thoại. Mỗi cổng quyết (điểm dừng cần người dùng phán) được hỏi bằng **option bấm trong chat**, không hỏi bằng văn bản thuần và không tự quyết thay.

### Pha 0 — Mở brief

- **Việc làm:** tạo thư mục `được lưu kèm trong thư viện cá nhân<slug>/` (slug là tên ngách viết thường, không dấu, nối bằng gạch ngang) và file `BRIEF.md` trong đó từ mẫu `references/brief-template.md`. Điền phần đầu vào từ dữ kiện người dùng đã cho; trường nào chưa có ghi "chưa có".
- **Khung sử dụng:** không khung phân tích — đây là pha hạ tầng trạng thái.
- **Đầu ra ghi vào brief:** mục 1 (thông tin đầu vào) và dòng trạng thái "Pha hiện tại: 0 — vừa mở brief".
- **Điều kiện qua pha:** brief file tồn tại, đầu vào tối thiểu đã ghi, các trường thiếu đã đánh dấu tường minh.

### Pha 1 — Nghiên cứu và chấm ngách

- **Việc làm:** nghiên cứu trực tiếp (live research — tra cứu dữ kiện thật trên mạng tại thời điểm chạy, không ước lượng từ trí nhớ) về nhu cầu, tín hiệu mua bán và mức cạnh tranh của ngách; sau đó chấm điểm từng tiêu chí. Nguồn mặc định cho thị trường Việt Nam: **Shopee và TikTok Shop** (số shop đang bán, lượng đã bán, khoảng giá, đánh giá), **các nhóm Facebook VN** theo chủ đề (số thành viên, mức hoạt động), **Google Trends khu vực Việt Nam**, **YouTube VN** (kênh theo chủ đề, lượt xem), cộng đồng VN theo ngành (diễn đàn, group Zalo công khai nếu tới được). Không dùng Amazon/Reddit/Udemy làm nguồn chính cho thị trường VN — chúng chỉ là nguồn phụ khi ngách có tính toàn cầu. Nếu có nhiều ngách ứng viên, chấm tất cả vào cùng một brief hoặc mỗi ngách một brief, theo yêu cầu của người dùng.
- **Khung sử dụng:** scorecard VN 100 điểm ở `references/scorecard-vn.md` (thích nghi từ Niche Validation Scorecard của gói gốc: 10 tiêu chí × 0–10 điểm, có neo điểm 0/5/10 và hai cơ chế chặn trần của nhà); định cỡ TAM/SAM/SOM (tổng thị trường / phần phục vụ được / phần chiếm được thực tế) ở mức ước lượng có ghi rõ giả định, chỉ khi người dùng cần con số quy mô.
- **Đầu ra ghi vào brief:** mục 2 — điểm từng tiêu chí kèm bằng chứng cụ thể cho từng điểm (link, số liệu, ngày tra), tổng điểm, kết quả hai câu chặn trần (test clone 72 giờ: nếu ai đó sao chép sản phẩm này trong 72 giờ thì mình còn giữ lại tài sản tích luỹ cụ thể nào — người dùng trung thành, dữ liệu tích luỹ, thương hiệu, kênh phân phối, quy trình đã ăn sâu; và người trả tiền cụ thể là ai).
- **Điều kiện qua pha — CỔNG 1:** tổng điểm **dưới 40: dừng chuỗi**, ghi quyết định dừng vào brief, báo người dùng. **40–59: chỉ đi tiếp khi người dùng duyệt** qua option bấm trong chat (đây là vùng "risky — cần xoay trục", phải nêu rõ điểm yếu nhất khi hỏi). **60 trở lên: đi tiếp** sang Pha 2 (60–79 là làm thận trọng, 80+ là làm mạnh — ghi mức này vào brief vì nó chi phối mức đầu tư ở các pha sau).

### Pha 2 — Kiểm chứng hành vi

Đây là pha gói gốc không có và là lý do chuỗi này khác với chấm điểm cảm tính: điểm scorecard là *nhận định*, pha này đòi *bằng chứng hành vi* — việc khách đã thật sự làm (trả tiền, đặt cọc, đăng ký, dành thời gian) chứ không phải việc khách nói sẽ làm.

- **Việc làm:** (1) rà lại mọi dữ kiện dạng phỏng vấn/hỏi đáp/khảo sát đã dùng ở Pha 1 theo 3 quy tắc của **The Mom Test** (khung phỏng vấn khách của Rob Fitzpatrick, 2013 — chi tiết ở `references/kiem-chung-hanh-vi.md`): dữ kiện nào vi phạm (hỏi về ý tưởng của mình, hỏi ý định tương lai, khen xã giao) thì hạ cấp thành "không tính là bằng chứng". (2) Tìm ít nhất một bằng chứng hành vi thuộc một trong các dạng: đã có người trả tiền cho giải pháp tương tự trong ngách (doanh số sàn, sản phẩm đang bán chạy); kết quả một pretotype (mẫu kiểm chứng nhu cầu trước khi xây sản phẩm — fake door, Mechanical Turk, Pinocchio, one-night stand; xem reference) do người dùng đã chạy hoặc đề xuất chạy; cam kết cụ thể từ khách thật (đặt cọc, đăng ký sớm, thư ý định). (3) Viết **câu Jobs-to-Be-Done** (khung "việc cần làm xong" của Clayton Christensen: khách "thuê" sản phẩm để hoàn thành một việc trong một hoàn cảnh) cho ngách theo dạng: "Khi [hoàn cảnh], [khách] muốn [việc cần xong] để [kết quả]".
- **Khung sử dụng:** The Mom Test; pretotyping của Alberto Savoia (kèm giả thuyết XYZ — "ít nhất X% của nhóm Y sẽ làm Z"); Jobs to Be Done. Nếu sản phẩm đã có người dùng thật, có thể bổ sung bài kiểm PMF (product-market fit — độ khớp sản phẩm–thị trường) của Sean Ellis ở reference.
- **Đầu ra ghi vào brief:** mục 3 — danh sách bằng chứng hành vi (hoặc cờ), kết quả rà Mom Test, câu JTBD.
- **Điều kiện qua pha — CỔNG 2:** nếu **không có bất kỳ bằng chứng hành vi nào**, ghi cờ nguyên văn **"CHƯA CÓ BẰNG CHỨNG HÀNH VI"** vào brief và vẫn được đi tiếp, nhưng hệ quả cứng là: offer ở Pha 4 chỉ được ở **mức phác thảo** và phải ghi rõ mức đó trong brief và khi báo người dùng. Không được xoá cờ này trừ khi bằng chứng hành vi thật xuất hiện và được ghi vào brief kèm nguồn.

### Pha 3 — Soi đối thủ và định vị

- **Việc làm:** (1) Lập danh sách đối thủ theo định nghĩa rộng của **April Dunford** (tác giả *Obviously Awesome*, 2019): đối thủ gồm cả **giải pháp thay thế** mà khách đang dùng nếu không có sản phẩm này — làm tay, dùng bảng tính, thuê người làm lẻ, dùng sản phẩm khác ngành, và **không làm gì cả** — chứ không chỉ đối thủ trực tiếp cùng ngành. (2) Với 3–5 đối thủ chính (gồm ít nhất một giải pháp thay thế), lập **SWOT** (bảng 4 ô điểm mạnh / điểm yếu / cơ hội / đe doạ) riêng cho từng đối thủ, mọi ô phải gắn dữ kiện đã tra (giá thật, tính năng thật, đánh giá thật), không viết SWOT chung chung. (3) Chạy **gap analysis** (phân tích khoảng trống) theo 5 loại khoảng trống của gói gốc: nội dung, offer, dịch vụ, giá, tốc độ — chọn 1–2 khoảng trống để đánh, kiểm tra chống "gap giả" (khoảng trống tồn tại vì không ai cần, không phải vì chưa ai làm). (4) Viết câu định vị theo **5 thành phần Dunford rút gọn**, đúng thứ tự phụ thuộc: giải pháp thay thế cạnh tranh → thuộc tính độc nhất → giá trị (kèm bằng chứng) → khách quan tâm nhất → danh mục thị trường.
- **Khung sử dụng:** định nghĩa đối thủ và 5 thành phần định vị của Dunford; SWOT theo từng đối thủ; gap analysis 5 loại. Khi ngách thuộc ngành có cấu trúc rõ, có thể quét thêm Five Forces (5 lực cạnh tranh của Michael Porter) ở mức tóm tắt và ghi vào brief — không bắt buộc.
- **Đầu ra ghi vào brief:** mục 4 (bảng đối thủ + SWOT tóm tắt), mục 5 (khoảng trống chọn + định vị).
- **Điều kiện qua pha:** danh sách đối thủ có ít nhất một giải pháp thay thế phi-trực tiếp; mỗi SWOT có dữ kiện chống lưng; khoảng trống chọn qua được câu hỏi chống gap giả; câu định vị đủ 5 thành phần. Thiếu một trong các điều này thì pha chưa xong — ghi rõ phần thiếu vào brief thay vì lấp bằng câu chữ.

### Pha 4 — Đóng gói offer và định giá

- **Việc làm:** (1) Dựng offer theo **quy trình 5 bước của Alex Hormozi** (*$100M Offers*, 2021): xác định kết quả mơ ước bằng ngôn ngữ của khách → liệt kê mọi trở ngại ngăn khách đạt kết quả (trước, trong và sau khi mua) → biến từng trở ngại thành một giải pháp cụ thể → chọn cách giao cho từng giải pháp (một-một, nhóm nhỏ, một-nhiều; mức công sức khách phải bỏ) → cắt các giải pháp đắt mà giá trị cảm nhận thấp, xếp chồng các giải pháp rẻ mà giá trị cảm nhận cao thành một gói duy nhất. (2) Kiểm offer bằng **phương trình giá trị**: Value = (Kết quả mơ ước × Khả năng đạt được cảm nhận) ÷ (Thời gian chờ × Công sức và hy sinh) — offer yếu thì tăng tử số hoặc giảm mẫu số, không giảm giá. (3) Chọn **guarantee** (cam kết bảo đảm/đảo ngược rủi ro) theo phân loại 4 dạng: vô điều kiện, có điều kiện, anti-guarantee (tuyên bố không bảo đảm và biến nó thành tín hiệu chất lượng), ngầm định — chọn theo trở ngại thật đang chặn khách mua, không chọn theo thói quen. (4) Phác **value ladder** (thang giá trị, khung của Russell Brunson) 5 tầng rút gọn: tầng miễn phí dẫn khách → tầng giá thấp → tầng lõi → tầng cao cấp → tầng VIP, chỉ cần nêu vai trò và khoảng giá tương đối của từng tầng ở bước này. (5) Định giá tầng lõi theo mục "Định giá" bên dưới.
- **Định giá:** nếu **chưa biết khoảng giá** thị trường chấp nhận, không đoán giá — thiết kế một **khảo sát Van Westendorp thu gọn** (phương pháp đo độ nhạy giá bằng 4 câu hỏi, Peter van Westendorp 1976; bản thiết kế ở `references/dinh-gia-do-luong.md`, gồm cả Gabor–Granger để chọn điểm giá trong khoảng đã tìm) và ghi vào brief dưới dạng việc cần chạy, kèm cỡ mẫu. Nếu đã có dữ kiện giá của đối thủ và sàn (từ Pha 1 và Pha 3), đề xuất giá kèm căn cứ đó. **Tâm lý giá** (neo giá, gói 3 tầng good–better–best, cách trình bày con số) chỉ là lớp áp sau cùng lên trên khoảng giá đã có căn cứ — không bao giờ là căn cứ giá duy nhất, và không mang charm pricing theo USD (giá lẻ kiểu $19.99) sang thị trường VN.
- **Khung sử dụng:** quy trình dựng offer 5 bước + phương trình giá trị + phân loại guarantee của Hormozi; value ladder của Brunson; Van Westendorp và Gabor–Granger cho định giá đo lường.
- **Đầu ra ghi vào brief:** mục 6 (offer stack đầy đủ: kết quả mơ ước, bảng trở ngại → giải pháp, cách giao, phần đã cắt và lý do, guarantee đã chọn) và mục 7 (giá đề xuất + căn cứ giá, hoặc thiết kế khảo sát giá cần chạy).
- **Điều kiện qua pha — hoàn tất chuỗi:** offer stack đủ các thành phần trên; nếu Cổng 2 đã gắn cờ chưa có bằng chứng hành vi thì offer ghi rõ "mức phác thảo"; giá hoặc có căn cứ dữ kiện, hoặc có thiết kế khảo sát đo lường đi kèm. Kết thúc: cập nhật dòng trạng thái brief thành "Hoàn tất 5 pha" kèm ngày, và báo người dùng bằng bản tóm tắt lấy từ brief (điểm ngách, cờ bằng chứng, định vị, offer, giá) — kèm option bấm cho quyết định tiếp theo nếu có (ví dụ: chạy khảo sát giá, chạy pretotype, hay dừng ở đây).

## Kỷ luật cứng

- **No Speculations (không suy đoán):** không có dữ kiện thì báo rõ là không có, cấm bịa số, bịa doanh số, bịa hành vi khách. Mọi con số trong brief phải có nguồn và ngày tra; số tự công bố của bên được tra (doanh số shop tự khai, số liệu tác giả khung tự đưa) phải ghi nhãn "tự công bố".
- **Chấm điểm phải có bằng chứng:** mỗi điểm scorecard nối tới một bằng chứng cụ thể trong brief; tiêu chí nào không có bằng chứng thì chấm theo neo thấp và ghi "thiếu bằng chứng" — không chấm theo cảm tính rồi bổ sung lý do sau.
- **Bí mật logic ăn tiền:** giá bán cụ thể, cấu trúc các tầng doanh thu, cổng thanh toán và lý do chống clone của người dùng là logic lõi tuyệt mật — chúng chỉ nằm trong brief file nội bộ tại `được lưu kèm trong thư viện cá nhân không đưa lên bất kỳ bề mặt ngoài nào (repo công khai, tài liệu chia sẻ, trang công khai). Khi cần mô tả ra ngoài, chỉ mô tả ở mức chức năng/kỹ thuật.
- **Cổng quyết hỏi bằng option bấm:** mọi điểm dừng cần phán quyết (Cổng 1 ở vùng 40–59, tiếp tục hay dừng sau Cổng 2, quyết định sau hoàn tất) đều hỏi người dùng bằng option bấm trong chat. Người dùng không trả lời thì chuỗi dừng tại cổng đó, trạng thái đã ghi trong brief — không tự suy ra sự đồng ý từ im lặng.
- **Brief là sự thật duy nhất của chuỗi:** kết luận nào không có trong brief thì coi như chưa làm. Sau compaction hoặc qua phiên mới, đọc lại brief trước khi tiếp tục bất kỳ pha nào.

## Điểm agent hay đoán sai

- **Chấm scorecard bằng cảm tính:** cho điểm cao ở các tiêu chí nghe hợp lý (nhu cầu "chắc chắn lớn") mà không có số liệu sàn/Trends/cộng đồng chống lưng. Đúng: mỗi điểm phải chỉ được bằng chứng; không có bằng chứng thì chấm thấp và ghi thiếu.
- **Quên hai cơ chế chặn trần:** chấm tổng điểm thẳng mà không kiểm test clone 72 giờ (không nêu được tài sản tích luỹ cụ thể thì tổng bị chặn ở 59) và người trả tiền (không xác định được người trả tiền cụ thể thì tiêu chí sẵn sàng chi trả bị chặn ở 3/10). Hai chặn này áp *sau* khi cộng điểm, trước khi đối chiếu Cổng 1.
- **Coi đối thủ chỉ là đối thủ trực tiếp:** liệt kê các shop/app cùng ngành mà bỏ qua giải pháp thay thế — làm tay, bảng tính, thuê lẻ, và "không làm gì cả" — vốn thường là đối thủ lớn nhất theo Dunford.
- **Dùng nguồn Mỹ cho thị trường VN:** lấy Amazon, Reddit, Udemy làm tín hiệu chính và chấm tiêu chí theo bối cảnh Mỹ. Đúng: Shopee, TikTok Shop, nhóm Facebook VN, Google Trends VN, YouTube VN là nguồn chính.
- **Bỏ qua Cổng 2 mà vẫn dựng offer như đã kiểm chứng:** điểm scorecard cao không thay được bằng chứng hành vi. Thiếu bằng chứng hành vi thì offer bắt buộc ghi "mức phác thảo" và giữ cờ trong brief.
- **Tính lời khen và ý định tương lai là bằng chứng:** khách nói "ý tưởng hay", "ra mắt mình sẽ mua" là dữ kiện xấu theo Mom Test, không phải tín hiệu nhu cầu. Chỉ hành vi đã xảy ra và cam kết có giá (tiền, thời gian, danh tiếng) mới tính.
- **Đoán giá rồi phủ tâm lý giá lên:** chốt một con số giá vì "nghe hợp lý" rồi thêm neo giá và gói 3 tầng cho đẹp. Đúng: chưa biết khoảng giá thì thiết kế khảo sát Van Westendorp; tâm lý giá là lớp cuối, không phải căn cứ.
- **Mang charm pricing USD sang VN:** áp giá lẻ kiểu .99 của USD hoặc dịch máy móc khoảng giá Mỹ sang VND. Giá VN phải dựng từ dữ kiện sàn và đối thủ VN.
- **Viết SWOT chung chung:** điền 4 ô bằng tính từ ("đối thủ mạnh về marketing") không gắn giá, tính năng hay đánh giá thật đã tra. SWOT không có dữ kiện thì không tính là đã làm Pha 3.
- **Giữ trạng thái trong đầu thay vì brief:** chạy liền mấy pha rồi mới ghi một lần, hoặc báo kết quả miệng mà brief chưa cập nhật — sau compaction là mất sạch. Đúng: xong pha nào ghi brief ngay pha đó.
- **Tự qua cổng khi người dùng im lặng:** vùng 40–59 mà không thấy trả lời thì tự đi tiếp "cho liền mạch". Đúng: dừng tại cổng, brief đã ghi trạng thái chờ.
