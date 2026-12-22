---
name: "performance-review"
description: "Đo hiệu quả marketing sau khi chi bằng dữ kiện thật của chính doanh nghiệp: mẫu số độc lập ngoài nền tảng quảng cáo, kiểm tra tính tăng thêm của quảng cáo (gồm pause test — tạm dừng có kiểm soát rồi đối chiếu), kỷ luật thống kê mẫu nhỏ cho doanh nghiệp nhỏ, và hệ learnings/priors ghi bài học kèm độ tin cậy để các đợt chi sau dùng lại. Dùng khi cần phán một kênh/chiến dịch có thật sự mang khách đến không, rà soát hiệu quả theo tháng, đối chiếu số nền tảng tự báo với đơn hàng và liên hệ thật, hoặc quyết định giữ/cắt/tăng ngân sách dựa trên bằng chứng thay vì số của nền tảng"
---
# Đo lường marketing sau khi chi

> **Credits:** boringmarketer/boring-marketing-skills — skill `performance-review` + `ads-incrementality-check` (+ 2 mảng của `meta-ads`: kiểm chứng tracking, an toàn tiền/token) · MIT

Mọi skill và chiến dịch marketing đều đặt cược: góc này thắng, hook này chạy, kênh này mang khách. Skill này **kiểm chứng các cược đó bằng dữ kiện thật của chính doanh nghiệp** — đơn hàng thật, liên hệ thật — rồi ghi lại điều đã chứng minh được thành bài học cho đợt chi tiếp theo. Xong việc nghĩa là: một chẩn đoán mà người hoài nghi cũng ký được, một điểm nghẽn duy nhất đáng sửa trước, và 3–5 hành động tiếp theo xếp theo bằng chứng. Không phải một bức tường biểu đồ.

Thuật ngữ dùng trong skill, giải thích lần đầu:

- **Mẫu số độc lập (denominator):** số đếm kết quả thật mà nền tảng quảng cáo không kiểm soát được — đơn hàng trong hệ thống bán hàng, cuộc gọi trong nhật ký điện thoại, tin nhắn trong Page/Telegram. Mọi con số nền tảng tự báo đều phải đọc *đối chiếu* với mẫu số này, không bao giờ thay nó.
- **Tính tăng thêm (incrementality):** phần kết quả xảy ra *vì* quảng cáo — khách đến vì quảng cáo chứ không phải vốn sẽ đến. Quảng cáo có thể "chạm" vào rất nhiều khách sắp mua sẵn rồi giành công; chỉ phần tăng thêm mới đáng tiền.
- **Pause test:** phép thử tạm dừng quảng cáo có kiểm soát — tắt một chiến dịch trong một cửa sổ đã định, đối chiếu mẫu số trước/trong/sau, để xem kết quả có thật sự giảm khi quảng cáo tắt không.
- **Learnings / priors:** sổ bài học có cấu trúc — mỗi bài học ghi kèm số mẫu (`n=`) và nguồn dữ kiện (`source:`), để các skill sản xuất nội dung và quảng cáo đọc lại và áp dụng trong đợt sau. Bài học không có hai thứ đó chỉ là nhận xét, không vào sổ.


## Ranh giới với `budget-planning` — đọc trước

Hai skill này kề nhau, không trùng nhau, phân định theo **thời điểm và loại câu hỏi**:

| | `budget-planning` | Skill này (`performance-review`) |
|---|---|---|
| Thời điểm | **Trước khi chi** | **Sau khi chi** |
| Câu hỏi | Chi bao nhiêu thì hợp lý? Hoà vốn ở đâu? Ngân sách chia thế nào? | Tiền đã chi có thật sự mang khách đến không? Kênh nào đáng giữ, kênh nào đang giành công? |
| Dữ kiện | Giả định và số kế hoạch: AOV, biên đóng góp, CPL/CPA mục tiêu | Dữ kiện thật đã xảy ra: đơn hàng, nhật ký liên hệ, số nền tảng đối chiếu mẫu số |
| Đầu ra | Ngân sách, ngưỡng hoà vốn, quy tắc tăng/cắt viết trước | Phán quyết bằng chứng, điểm nghẽn, bài học (priors), quyết định giữ/cắt có ngày kiểm lại |

Quy tắc phối hợp: `budget-planning` viết sẵn quy tắc "khi nào cắt" bằng con số kế hoạch; skill này là nơi quy tắc đó được *thi hành* bằng dữ kiện thật. Một kênh bị skill này phán "không có tính tăng thêm" thì quay lại `budget-planning` để phân bổ lại tiền — không tự ý tăng ngân sách ngay trong báo cáo đo lường. Quảng cáo trong sàn (Shopee/TikTok Shop Ads) vẫn thuộc `agency-cross-border-e-commerce-specialist` ở tầng quản chi phí; skill này chỉ mượn số đơn của sàn làm mẫu số khi phán các kênh *ngoài* sàn.

## Khi nào dùng, khi nào không

Dùng khi: một chiến dịch/đợt nội dung/đợt quảng cáo đã chạy và có số, cần biết nó có hiệu quả thật không; rà soát hiệu quả theo tháng; một kênh được nền tảng ghi công phần lớn kết quả nhưng doanh nghiệp không thấy khách tăng tương ứng; trước khi tăng ngân sách hoặc bật lại một chiến dịch đã tạm dừng; cần quyết định giữ/cắt một kênh bằng bằng chứng.

Không dùng cho: tính ngân sách và hoà vốn trước khi chi (→ `budget-planning`); kiểm tra kỹ thuật site cho crawler (→ `site-audit`); rà soát tuân thủ pháp luật của trang và cách thu thập dữ kiện (→ `vn-law-check` — đặc biệt khi việc đo đụng dữ liệu cá nhân); dựng chiến dịch mới (đo lường chỉ phán, không sản xuất).

## Hai luật cứng

1. **Chỉ đọc, không tự đổi.** Lượt đo lường không bao giờ tự sửa chiến dịch, ngân sách, cài đặt hay tài khoản trên bất kỳ nền tảng nào. Pause test cũng vậy: việc tạm dừng là **quyết định của chủ doanh nghiệp** — skill này lập kế hoạch, nêu rõ cái giá nếu quảng cáo thật sự mang khách, và chỉ ghi nhận quyết định sau khi có cái gật đầu. Không gật đầu thì chỉ có bản kế hoạch, không có phép thử.
2. **Bài học phải có bằng chứng.** Mọi mục trong sổ learnings đều mang `n=` (số mẫu của sự kiện hiếm hơn) và `source:` (nguồn dữ kiện). Thiếu một trong hai thì phát hiện đó ở lại trong báo cáo dưới dạng quan sát, không thành prior.

## Đầu vào và độ phủ

Nhận dữ kiện ở mọi dạng nó đến: file xuất (CSV/bảng tính) từ sàn, Ads Manager, Search Console, hệ thống đơn hàng; ảnh chụp màn hình dashboard; số đọc tay từ Page/Telegram. Chi tiết đầy đủ — bảng nhận diện nguồn theo cột, hình dạng chuẩn hoá, thứ tự ghép thực thể, mẫu khai báo độ phủ — nằm ở `references/nguon-du-kien-va-do-phu.md`, nạp ở đầu mỗi lượt rà soát. Kỷ luật xử lý:

- Nhận diện nguồn bằng **cột dữ liệu**, không bằng tên người dùng gọi (cột query/click/impression là Search Console; cột chi tiêu/kết quả/CPA là báo cáo quảng cáo; cột ngày/mã đơn/khách mới-khách cũ là hệ thống đơn).
- Ảnh chụp là nguồn độ trung thực thấp nhất: chép đúng số đọc được, số bị che hoặc mờ thì ghi `CHƯA RÕ` chứ không nội suy; ghi lại khoảng ngày hiển thị trên ảnh, không thấy thì ghi "không rõ kỳ".
- File xuất bị định dạng lại (dấu thập phân kiểu VN, số viết tắt "1,2K") thì làm sạch và ghi một dòng đã giả định gì. Cột nào không hiểu thì loại khỏi phân tích, không đoán.
- **Độ phủ phải hiện trong báo cáo:** đã xem được nguồn nào, kỳ nào; nguồn nào thiếu và thiếu vì sao. Kỳ của các nguồn lệch nhau (xuất 30 ngày của sàn cạnh báo cáo ads 7 ngày) thì phân tích riêng từng kỳ và nói rõ — không bao giờ trộn hai kỳ thành một con số.
- Ghép thực thể về đúng thứ đã sản xuất (chiến dịch ↔ ô test, bài viết ↔ cụm chủ đề, tiêu đề ↔ biến thể) theo quy ước đặt tên đã có. Hàng không ghép được thì để nhãn `KHÔNG GHÉP ĐƯỢC`, không ép ghép. Tỉ lệ không ghép được trên khoảng một phần ba là một phát hiện riêng: một phần hoạt động không truy vết được về kế hoạch, đợt sau phải sửa cách đặt tên trước khi sửa nội dung.

## Pha 1 — Chốt mẫu số độc lập

Trước khi chẩn đoán bất cứ thứ gì, lấy **một số đếm kết quả thật cho đúng kỳ** từ hệ thống nền tảng không kiểm soát:

| Loại hình | Mẫu số | Làm sạch bắt buộc |
|---|---|---|
| Bán hàng online (sàn/web) | **Đơn khách mới mỗi ngày** từ hệ thống đơn (Shopee/TikTok Shop/trang bán), tách khách mới khỏi khách quay lại | Bỏ đơn test, đơn huỷ/hoàn; ghi rõ kỳ xuất có khớp kỳ quảng cáo không |
| Doanh nghiệp có địa điểm, khách gọi/nhắn | **Liên hệ thật mỗi ngày**: cuộc gọi đến được nghe máy từ 30 giây trở lên trên số công khai + tin nhắn bắt đầu hội thoại thật ở Page/Zalo | Bỏ số nội bộ/nhà cung cấp/spam; cuộc gọi nhỡ và cuộc dưới 30 giây không tính là liên hệ thật |
| Thu lead có CRM/bảng theo dõi | Lead tạo mới và deal thắng mỗi tuần, theo trường nguồn | Khử trùng liên hệ; kiểm tra trường nguồn có được điền đủ không trước khi chia theo nguồn |

Số chuyển đổi nền tảng quảng cáo báo sau đó được **đọc đối chiếu** với mẫu số này: nếu Meta ghi công 60 đơn trong tháng mà tổng đơn khách mới của cả doanh nghiệp là 70, thì tuyên bố đó gần bằng toàn bộ doanh nghiệp — phải hỏi các kênh còn lại đang làm gì, trước khi tin. Chi tiết làm sạch và cách đọc mẫu số cho pause test nằm ở `references/worksheet-pause-test-vn.md`.

## Pha 2 — Chẩn đoán

### 2.1. Dự đoán đối chiếu thực tế

Mọi lựa chọn có chủ đích khi sản xuất (ô test được chọn chạy chính, cụm chủ đề ưu tiên 1, biến thể được khuyên dùng) đều là một **dự đoán kiểm chứng được**. Thu thập chúng từ tài liệu của đợt chi và phán từng cái: **đúng** / **sai** / **không kiểm chứng được** (không có dữ kiện chạm tới nó). Dự đoán sai là hàng có giá trị nhất của cả lượt rà soát — chúng thành priors làm thay đổi đợt sản xuất sau. Dự đoán không kiểm chứng được là vấn đề phân phối (không được chạy, không có traffic), ghi một dòng vì sao, không phán như kết quả.

### 2.2. Kỷ luật mẫu nhỏ

Phần lớn doanh nghiệp nhỏ có `n` ở hàng chục đến hàng trăm mỗi kỳ — kỷ luật đầy đủ và ví dụ đã tính sẵn nằm ở `references/ky-luat-mau-nho-va-diem-nghen.md`. Ba nguyên tắc cốt lõi phải thuộc:

- **Hướng và độ lớn thô, không phần trăm giả chính xác:** nói "khoảng gấp đôi", "gần như không đổi" — không viết "+23,7%" trên số đếm hai chữ số.
- **So số đếm của sự kiện hiếm hơn, không so tỉ lệ:** chênh tỉ lệ chuyển đổi dựa trên 8 đơn so với 6 đơn không phải là chênh lệch.
- **Cấm "vở kịch ý nghĩa thống kê":** không p-value, không "tin cậy 95%" phủ lên mẫu nhỏ. Chỉ có **ba phán quyết trung thực được phép kết luận: rõ ràng thắng / nghiêng về / chưa biết được** — kèm con số `n` bao nhiêu thì sẽ biết được. "Chưa biết được ở cỡ mẫu này" là một phán quyết hoàn chỉnh, không cần xin lỗi.

Ngưỡng tham chiếu để đủ tự tin viết prior: hiệu ứng khoảng **gấp đôi trở lên với ít nhất ~20 sự kiện mỗi phía** của sự kiện hiếm hơn, **hoặc** cùng một hướng lặp lại ở **3+ lần độc lập** (3 đợt gửi, 3 tuần, 3 bài), **hoặc** một dự đoán bị bác bỏ (luôn ghi, đánh dấu "định hướng"). Bảng số sự kiện cần theo kích thước hiệu ứng nằm trong references.

### 2.3. Đọc số đúng bản chất của nguồn

Số của mỗi nguồn đều có tật riêng phải trừ trước khi suy luận (bảng đầy đủ ở references): số mở email bị thổi phồng bởi tính năng bảo mật của Apple Mail; chuyển đổi của nền tảng quảng cáo được **ghi bổ sung trong ~72 giờ** sau khi chi (không phán một ô test trước mốc đó — đây là kỷ luật vận hành của nền tảng, kiểm tra lại tài liệu chính thức của nền tảng tại thời điểm chạy nếu cần con số chính xác); vị trí trung bình trên Search Console là trung bình có trọng số theo lượt hiển thị, không phải một thứ hạng; tổng số giữa các nguồn (nền tảng ads, công cụ phân tích web, hệ thống đơn) **không bao giờ khớp nhau** vì khác cửa sổ ghi công và cách khử trùng — chọn một nguồn sự thật cho từng câu hỏi, cấm "hoà" chúng thành một con số pha trộn.

Riêng lượt truy cập đến từ các trợ lý AI (ChatGPT, Gemini, Perplexity…) phải tách thành kênh riêng khi thấy trong dữ kiện: nó có nghĩa là nội dung đang được AI trích dẫn, hành vi chuyển đổi khác hẳn traffic tìm kiếm thường. Cách nhận diện nguồn giới thiệu AI và cách đọc nằm ở references; danh sách tên miền AI thay đổi theo thời gian — tại thời điểm chạy, kiểm tra lại trong công cụ phân tích đang dùng thay vì tin danh sách cũ trong skill này.

### 2.4. Tìm MỘT điểm nghẽn

Đi dọc phễu bằng số đếm thật của kỳ: **lượt tiếp cận → liên hệ/lead → đơn/doanh thu** (hoặc các tầng tương đương của sản phẩm). Tính tỉ lệ chuyển đổi từng tầng, đối chiếu với khoảng đạt được điển hình (references), và gọi tên tầng rò rỉ nặng nhất *so với mức đạt được của chính nó* — không phải tầng có con số nhỏ nhất:

- Rò ở tầng tiếp cận → **vấn đề traffic** (SEO, quảng cáo, phân phối).
- Rò ở tiếp cận → liên hệ → **vấn đề chuyển đổi** (trang đích, offer, ma sát).
- Liên hệ ổn nhưng liên hệ → đơn vỡ → **vấn đề offer** (định vị, giá, đường chăm sóc/bán). Với doanh nghiệp có địa điểm: trước khi kết luận offer, kiểm tra liên hệ bị lỡ — cuộc gọi không ai nghe, tin nhắn trả lời sau nhiều giờ — vì liên hệ bị lỡ trông giống hệt lead kém chất lượng trong mọi báo cáo (việc sửa nhịp phản hồi thuộc `churn-prevention`).

Mỗi lượt rà soát chỉ có **một** điểm nghẽn làm tiêu đề chẩn đoán. Năm vấn đề xếp hạng ngang nhau là một bản rà soát không thay đổi được gì; các quan sát còn lại ghi thành phát hiện phụ, subordinated rõ ràng dưới điểm nghẽn chính.

### 2.5. Tính tăng thêm — trước khi ghi công cho bất kỳ kênh nào

Số chuyển đổi một kênh tự báo là một **tuyên bố ghi công**, chưa phải bằng chứng. Trước khi chẩn đoán ghi công cho kênh nào, kiểm ba việc:

1. **Hợp lý so với mẫu số:** tuyên bố của kênh có vượt quá tổng kết quả thật không; các kênh khác đang làm gì trong cùng kỳ.
2. **Loại chuyển đổi là gì:** tìm kiếm đúng tên thương hiệu, quảng cáo bám đuổi (retargeting), chuyển đổi "xem qua" (view-through) và các hành động do nền tảng lưu trữ (bấm gọi từ hồ sơ doanh nghiệp) phần lớn đếm những người **vốn đã sắp đến**. Tìm kiếm ý định mới với tracking sạch đếm ít người như vậy hơn.
3. **Thí nghiệm tự nhiên trong dữ kiện:** có lần nào chiến dịch tự dừng (hết ngân sách, thẻ lỗi, bị khoá) không — đọc mẫu số trước và trong quãng đó.

Khi chi tiêu đáng kể mà không có thí nghiệm tự nhiên nào, khuyến nghị đầu tiên phải là khuyến nghị **đo lường**: chạy pause test (Pha 3) trước mọi thay đổi ngân sách. Một kênh chỉ được ghi "có hiệu quả" vào sổ learnings khi số của nó hợp lý so với mẫu số **và** (nó bắt ý định mới với tracking sạch **hoặc** một pause test/lift test đã cho thấy nó mang khách thật).

Lưu ý kiểm chứng tracking trước khi tin bất kỳ con số nào: công cụ đo không nhìn thấy được thứ cần đo sẽ cho kết luận sai một cách tự tin — bảng "công cụ nào mù với cái gì" và kỷ luật an toàn tiền/token khi đụng vào hệ thống quảng cáo nằm ở `references/kiem-chung-tracking-va-an-toan-tien.md`.

## Pha 3 — Pause test (kiểm tra tính tăng thêm bằng tạm dừng có kiểm soát)

Áp dụng khi một kênh/chiến dịch bị nghi giành công và chi tiêu đủ lớn để đáng thử. Toàn bộ quy trình, worksheet bản Việt Nam và mẫu kế hoạch nằm ở `references/worksheet-pause-test-vn.md`. Khung tóm tắt:

1. **Viết kế hoạch trước khi tắt bất cứ thứ gì:** chiến dịch bị nghi, chi tiêu, tuyên bố của nền tảng quy ra kết quả/ngày ("nếu nền tảng đúng, mẫu số sẽ giảm ngần này mỗi ngày" — cho chủ doanh nghiệp thấy con số đó trước khi xin gật đầu), các thước đo, các cửa sổ, **quy tắc quyết định viết trước**, và nhật ký thay đổi trong cửa sổ (giá, giờ mở cửa, nhân sự, đợt review, quảng cáo khác, dịp lễ/mùa vụ).
2. **Cửa sổ:** trọn tuần, tối thiểu 2 tuần, 4 tuần nếu chịu được; cửa sổ "trước" dài bằng cửa sổ "trong", ngay trước đó; cửa sổ "sau" (bật lại và đọc tiếp) là tuỳ chọn nhưng làm kết luận mạnh hơn nhiều. Tránh cửa sổ chứa lễ Tết, đầu mùa vụ, tuần khuyến mãi lớn của sàn; sự kiện như vậy lỡ rơi vào cửa sổ thì ghi vào nhật ký.
3. **Đọc kết quả theo khoảng dao động bình thường:** chia cửa sổ "trước" thành từng tuần — khoảng min–max của các tuần đó là dao động bình thường. Kết quả cửa sổ "trong" nằm trong khoảng đó là **không phát hiện thay đổi**, bất kể phần trăm nói gì. Thể tích thấp (dưới ~5 kết quả thật/ngày) thì kéo dài cửa sổ thay vì phán sớm.
4. **Bốn phán quyết:** *mang khách thật* (mẫu số rơi dưới dao động bình thường trong lúc tắt và hồi lại sau khi bật — bật lại, định cỡ ngân sách theo mức rơi thật chứ không theo số nền tảng); *mang một phần* (rơi thật nhưng nhỏ hơn tuyên bố — tính **chi phí cho mỗi kết quả tăng thêm** = chi tiêu tháng ÷ (kết quả mất mỗi ngày × 30), so với giá trị một kết quả = tỉ lệ chốt × lãi gộp trung bình); *không mang* (mọi thước đo nằm trong dao động bình thường — giữ tắt, chuyển tiền sang thứ đo được); *chưa biết được* (nói rõ điều kiện nào hỏng: cửa sổ, thay đổi chồng lấn, hay thể tích — và lần chạy lại thế nào thì sẽ biết).
5. **Ghi hạn chế vào bản đọc kết quả** như chính nó vốn thế: cửa sổ lệch độ dài, mùa vụ chưa kiểm soát hết, thước đo là liên hệ chứ chưa phải đơn chốt. Đặt **ngày kiểm lại**. Một chiến dịch không tăng thêm gì có thể trông xuất sắc trong nền tảng nhiều năm liền — chạy lại phép thử này mỗi khi tuyên bố của một chiến dịch tăng nhanh hơn mẫu số.

Biến thể theo kênh: chỉ tắt chiến dịch tên thương hiệu (dễ nhất — để nguyên phần còn lại); tắt theo khu vực (giữ một số tỉnh/tỉnh thành bật, một số tắt — cần mẫu số chia được theo khu vực từ địa chỉ đơn, không suy từ mã vùng điện thoại); giảm nửa ngân sách (đọc yếu hơn, chỉ dùng khi chủ không chịu tắt hẳn); nền tảng có chương trình lift study chính thức thì cân nhắc dùng — điều kiện và ngưỡng chi của các chương trình đó thay đổi theo thời gian, kiểm tra tài liệu chính thức của nền tảng tại thời điểm chạy, không tin con số ghi sẵn trong bất kỳ tài liệu nào.

## Pha 4 — Ghi learnings và khuyến nghị

Khung báo cáo đầy đủ cho cả hai chế độ, định dạng sổ learnings, mẫu gold case và nghi thức gộp sổ nằm ở `references/mau-bao-cao-va-learnings.md` — nạp khi bắt đầu pha này.

### Sổ learnings/priors

Ghi vào file learnings của sản phẩm (theo quy ước file bối cảnh của `product-marketing` trong thư mục goal; chưa có file thì tạo và ghi vị trí vào báo cáo). Chỉ **thêm** vào cuối mục phù hợp (`Điều có hiệu quả` / `Điều không hiệu quả` / `Hiểu biết về khách`), đọc file trước khi ghi:

```
- [YYYY-MM-DD] [kênh/skill nguồn] hook=dạng-câu-hỏi thắng hook=tò-mò khoảng 2,3 lần (n=4 đợt gửi, source: xuất Page tháng 10)
- [YYYY-MM-DD] [quảng cáo] chiến dịch X=không tăng thêm, đơn khách mới/ngày không đổi qua pause test 4 tuần (n=28 ngày mỗi phía, source: đơn Shopee + worksheet pause test)
```

**Luật diễn đạt:** một prior là một chỉ dẫn mà skill sản xuất có thể áp nguyên văn. "Tiêu đề dạng câu hỏi thắng tiêu đề gợi tò mò với danh sách này" dùng được ngay; "tương tác tháng này tốt" chết trong báo cáo. Thanh ghi (đủ một trong ba): hiệu ứng ~gấp đôi với ≥ ~20 sự kiện mỗi phía; hoặc cùng hướng ở 3+ lần độc lập; hoặc dự đoán bị bác bỏ (ghi kèm nhãn "định hướng"). Không bao giờ viết prior từ kiến thức mô hình, từ một lần gửi mơ hồ duy nhất, hay viết "kênh X hiệu quả" chỉ từ số chuyển đổi của nền tảng (xem 2.5). Lượt rà soát rỗng thì ghi không mục nào và nói thẳng một dòng.

Khi sổ vượt ~50 mục: gộp các bài học bền, được xác nhận lặp lại lên mục **PRIORS** ở đầu file (một dòng mỗi bài, kèm ngày xác nhận); gộp các mục gần trùng vào mục mạnh nhất (n lớn nhất, mới nhất); chuyển mục cũ/bị thay thế vào file lưu trữ `.history/learnings.<YYYY-MM-DD>.md` trong cùng thư mục — chuyển đi, không xoá. Tài sản thắng rõ rệt so với anh em của nó (một hook, một biến thể trang) thì lưu thành **gold case** (mẫu thắng + kết quả và `n=` của nó) trong thư mục của sản phẩm để đợt sản xuất sau lấy làm mốc.

### Khuyến nghị

3–5 hành động tiếp theo, xếp theo **tác động kỳ vọng = độ lớn của chỗ rò × độ tin cậy của dữ kiện × độ rẻ của cách sửa**. Một thắng lợi vừa mà chắc chắn thắng một thắng lợi lớn đọc từ 30 lượt nhấp. Mỗi hành động ghi: bằng chứng của nó và skill nhà cụ thể sẽ thực thi (ví dụ: điểm nghẽn ở chuyển đổi trang → `landing-page`; kênh bị phán giành công → pause test ở skill này trước khi đụng ngân sách; tiền được giải phóng → quay lại `budget-planning` phân bổ lại). Hành động số 1 **bắt buộc** xử lý điểm nghẽn ở 2.4. Thứ dữ kiện chưa đủ sức kết luận thì thành khuyến nghị đo lường ("biến thể B chưa đủ lượt gửi để phán — chạy lại phép thử trước khi đổi"), không thành hành động thay đổi.

## Chế độ nhanh (Quick Mode)

Một câu hỏi hẹp trên dữ kiện đã có sẵn ("tiêu đề nào thắng?", "trang nào đang mang đơn?") thì trả lời đúng câu hỏi đó cộng **một** lưu ý quan trọng nhất (thường là cỡ mẫu), không chạy toàn bộ quy trình, không sinh file báo cáo trừ khi được yêu cầu. Nếu câu trả lời đạt thanh ghi ở Pha 4 thì vẫn ghi một mục learnings. Chế độ nhanh không được dùng để lách mẫu số: câu hỏi "kênh này có hiệu quả không" không bao giờ là câu hỏi hẹp — nó luôn cần Pha 1 và mục 2.5.

| Kích hoạt | Chế độ |
|---|---|
| Dữ kiện được đưa tới / "rà soát số này" | Thường (Pha 1–4) |
| Câu hỏi hẹp trên dữ kiện có sẵn | Nhanh |
| "Rà soát tháng" / chạy theo lịch, không tương tác | MONTHLY (không hỏi câu nào) |
| Một kênh bị nghi giành công, chi tiêu đáng kể | Thường + Pha 3 (pause test) |

## Chế độ MONTHLY — rà soát tháng

Chế độ chạy theo lịch hoặc khi được gọi "rà soát tháng". **Không hỏi câu nào, mọi quyết định đều có mặc định:**

1. **Lấy dữ kiện:** tháng lịch vừa kết thúc + tháng liền trước để so sánh, từ mọi nguồn sẵn có (file xuất người dùng để lại, số đọc từ hệ thống đơn/Page/sàn). Không có nguồn nào → viết báo cáo ngắn ghi rõ cần xuất/để lại dữ kiện gì cho lần sau, rồi dừng. Thiếu một phần là bình thường — ghi độ phủ, vẫn chạy.
2. **Chẩn đoán:** Pha 1 → 2 như thường, cộng thêm đối chiếu với báo cáo tháng trước nếu có: chênh lệch chỉ số, khuyến nghị tháng trước và việc gì trong thực tế đã làm theo (đã làm / chưa làm — bản thân điều này được báo cáo, không cằn nhằn), dự đoán nào đúng/sai.
3. **Ghi learnings:** Pha 4 như thường, gồm cả kiểm tra gộp sổ (compaction) nếu sổ đã dài.
4. **Xuất báo cáo tháng** theo khung: điểm nghẽn (một đoạn: tầng nào, con số, phân loại) → hành động khuyến nghị (xếp hạng, kèm bằng chứng + skill thực thi) → ghi chú theo kênh (mỗi kênh có dữ kiện: 2–3 chỉ số đáng kể, hướng so với tháng trước) → dự đoán đối chiếu thực tế (sai trước, đúng sau, mỗi cái một dòng; không kiểm chứng được gộp một dòng) → nguồn và giả định (tối đa ~10 dòng: đã lấy gì, thiếu gì, chất lượng dữ kiện). Tháng mỏng thì báo cáo ngắn — không độn chữ.

Chế độ này chỉ đọc và ghi file cục bộ: không đăng, không gửi, không chi, không đổi bất cứ thứ gì trên tài khoản nền tảng.

## Đầu ra của một lượt rà soát (chế độ thường)

Báo cáo gồm: tiêu đề phạm vi + kỳ; **điểm nghẽn** trước tiên; hành động khuyến nghị đã xếp hạng; ghi chú theo kênh; dự đoán đối chiếu thực tế; một đoạn **Nguồn và giả định** gọi tên mọi nguồn bằng lời thường (ví dụ: "đơn xuất từ Shopee tháng 10, báo cáo Meta xuất tay, một ảnh chụp dashboard — độ trung thực thấp nhất"); danh sách file đã ghi (báo cáo, learnings + số mục đã thêm, worksheet nếu có). Độ dài tham chiếu ~1.200–2.500 từ trong file cho một kỳ đủ dữ kiện, ngắn hơn khi dữ kiện mỏng. Ba phán quyết trung thực (rõ ràng thắng / nghiêng về / chưa biết được) là ngôn ngữ kết luận duy nhất — cấm diễn đạt kết quả mẫu nhỏ như thể đã có ý nghĩa thống kê.

## Ngữ cảnh hoá cho một sản phẩm cụ thể

Khung đo lường là tổng quát; khi rà soát cho một sản phẩm thật, mẫu số mặc định cho từng kênh phải được điền bằng dữ kiện của đúng sản phẩm đó (từ file bối cảnh của nó và, nếu có, lớp cá nhân đi kèm skill này), không vay mượn mẫu số của sản phẩm khác. Ba điểm hay bị điền ẩu nhất: mẫu số phải là số đếm doanh nghiệp tự sở hữu (đơn hàng, tin nhắn, đăng ký trong hệ thống của mình) — không lấy số "chuyển đổi" của bất kỳ nền tảng quảng cáo nào làm mẫu số; sản phẩm có mùa vụ rõ thì kỳ quanh cao điểm **không** so trực tiếp với kỳ thường — so với cùng kỳ năm trước hoặc ghi rõ không có đối chiếu mùa, và pause test phải tránh cửa sổ ngay trước cao điểm; kênh cộng đồng/nội dung thì "chuyển đổi" đáng đếm là người còn ở lại sau một khoảng giữ chân đã chốt (ví dụ 7 ngày), không phải lượt tham gia ngày đầu.

## Bản đồ references

| File | Nội dung | Khi nạp |
|---|---|---|
| `references/nguon-du-kien-va-do-phu.md` | Ba đường nhận dữ kiện, hình dạng chuẩn hoá, thứ tự ghép thực thể, bảng làm sạch mẫu số theo loại hình, mẫu khai báo độ phủ | Đầu mọi lượt rà soát |
| `references/ky-luat-mau-nho-va-diem-nghen.md` | Kỷ luật mẫu nhỏ + ví dụ đã tính, toán điểm nghẽn, tật của từng nguồn số, 3 chỉ số theo kênh, nhận diện traffic AI, tình huống đọc số, thiết kế phép thử khi `n` nhỏ | Trước Pha 2 |
| `references/worksheet-pause-test-vn.md` | Worksheet pause test bản VN: hai họ mẫu số, chuẩn hoá số +84, bảng tổng hợp, dao động bình thường, hiệu chỉnh mùa vụ VN, mẫu kế hoạch, tính tay từng bước, ví dụ đọc kết quả trọn vẹn | Khi lập kế hoạch hoặc đọc một pause test |
| `references/kiem-chung-tracking-va-an-toan-tien.md` | Bẫy kiểm chứng tracking (công cụ mù), kiến trúc đo hai đường của Meta, kỷ luật PAUSED/dry-run/đơn vị tiền VND/token | Khi kết luận dựa trên tracking Meta, hoặc khi đụng thao tác tạo/sửa quảng cáo |
| `references/mau-bao-cao-va-learnings.md` | Khung báo cáo thường + báo cáo tháng, định dạng và thanh ghi learnings, gold case, gộp sổ, ví dụ một lượt rà soát khép kín | Ở Pha 4 và chế độ MONTHLY |

## Kiểm chứng & giới hạn

- **Mốc nền Việt Nam phải tự đo.** Các khoảng "đạt được điển hình" và ví dụ số trong references phần lớn rút từ bối cảnh doanh nghiệp dịch vụ Mỹ của tài liệu nguồn — chúng là **điểm khởi đầu để đối chiếu, không phải chuẩn VN**. Doanh nghiệp VN chưa có bộ benchmark công bố tương đương; kỷ luật đúng là: dùng khoảng tham chiếu ở lượt đầu, rồi thay dần bằng khoảng dao động của chính doanh nghiệp sau 2–3 kỳ đo, và ghi ngày thay. Số nào của tác giả bộ skill gốc không có nguồn kiểm chứng được thì không xuất hiện trong skill này dưới dạng khẳng định.
- Mọi ngưỡng gắn với nền tảng (cửa sổ ghi công, thời gian dữ kiện ổn định, điều kiện chương trình lift study, ngưỡng khiếu nại email) đều **thay đổi theo thời gian**: tại thời điểm chạy việc thật, kiểm tra tài liệu chính thức của nền tảng đó; skill này chỉ giữ kỷ luật kiểm tra, không hứa con số còn đúng.
- Đo lường không sửa được vấn đề sản phẩm: nếu điểm nghẽn nằm ở offer/giá/trải nghiệm, báo cáo phải nói thẳng đó là kết luận của lượt đo, và chuyển việc sang đúng skill — không dùng thêm quảng cáo để đắp lên.
- Mẫu số cũng có thể sai (đơn test lọt, tin nhắn spam, khách mới bị đánh dấu nhầm là khách cũ). Khi mẫu số và số nền tảng cùng đáng ngờ, kết luận đúng là "chưa biết được" kèm việc cần làm sạch nguồn nào trước.

## Điểm agent hay đoán sai

- Lấy số chuyển đổi của nền tảng quảng cáo làm kết quả và ghi công cho kênh — đó là tuyên bố của nền tảng, không phải bằng chứng; chưa chốt mẫu số độc lập thì chưa được phán kênh nào hiệu quả.
- Viết "+23,7%" và "tin cậy 95%" trên số đếm hai chữ số để báo cáo trông khoa học — cấm; chỉ có ba phán quyết rõ ràng thắng / nghiêng về / chưa biết được.
- Phán một ô test thắng/thua trong vòng 72 giờ sau khi chi — dữ kiện nền tảng còn đang ghi bổ sung, phán lúc đó là phán trên số chưa ổn định.
- Chọn điểm nghẽn là tầng có con số nhỏ nhất thay vì tầng rò nặng nhất so với mức đạt được của nó — và tệ hơn, liệt kê năm vấn đề ngang hàng để né việc chọn.
- Viết prior không có `n=` và `source:`, hoặc viết "kênh X hiệu quả" chỉ từ số của nền tảng — bài học như vậy làm đợt chi sau đi sai đường một cách tự tin.
- Tự ý tạm dừng/bật lại quảng cáo trong một "lượt đo lường" — pause là quyết định của chủ doanh nghiệp sau khi thấy cái giá; agent chỉ lập kế hoạch và đọc kết quả.
- So kỳ lễ/Tết của shop quà tặng với kỳ thường rồi kết luận kênh đi xuống — mùa vụ phải được kiểm soát hoặc ghi thành hạn chế, không chôn trong kết luận.
- Trộn hai kỳ không khớp nhau của hai nguồn thành một bảng đẹp — kỳ lệch thì phân tích riêng và nói rõ, thà báo cáo xấu còn hơn báo cáo sai.
