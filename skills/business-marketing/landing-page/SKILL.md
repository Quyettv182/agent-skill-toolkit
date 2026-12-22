---
name: "landing-page"
description: "Thiết kế kiến trúc chuyển đổi cho landing page: chọn section theo loại offer và mức nhận thức của khách (giữ/cắt có lý do), kỷ luật khớp lời hứa giữa quảng cáo và màn hình đầu trang, kiểm tra 5 giây, ngân sách ma sát, quy trình teardown mổ một trang có sẵn thành kế hoạch sửa xếp theo đòn bẩy, và checklist màn hình đầu bản Việt Nam (nút Zalo/Messenger ngang hàng nút gọi, giá VND rõ). Khâu dựng trang thật trỏ sang hệ skill FE của nhà. Dùng khi cần lên kiến trúc cho một trang đích của quảng cáo/chiến dịch, khi quảng cáo có click mà không ra đơn hay liên hệ, khi cần mổ một landing page đang chạy không chuyển đổi, hoặc kiểm nhanh màn hình đầu của một trang trên điện thoại"
---
# Landing page — kiến trúc chuyển đổi, khớp lời hứa và teardown

> **Credits:** boringmarketer/boring-marketing-skills — skill `landing-page` + `first-screen-check` (chỉ rút kiến trúc chuyển đổi, kỷ luật khớp lời hứa, teardown và checklist màn hình đầu; chuẩn build trang của bản gốc đã bỏ theo hồ sơ lọc) · MIT

Một landing page là một lập luận có URL: khách lạ tới với một lời hứa trong đầu, và trang phải trả lời đúng thứ tự các câu hỏi của một người hoài nghi — *đây là gì → có phải cho tôi không → nó có thật sự hiệu quả không → có gì khuất tất không → giờ tôi làm gì* — trước khi họ quay lại trang kết quả. Skill này sở hữu **kiến trúc của lập luận đó**: trang gồm những section nào, theo thứ tự nào, màn hình đầu nói gì, và trang tốn bao nhiêu "ma sát" trước khi khách hành động. "Xong việc" nghĩa là: một bản kiến trúc mà mỗi section có đúng một việc và một lý do tồn tại, màn hình đầu qua được bài kiểm 5 giây trên điện thoại, và lời hứa của quảng cáo xuất hiện nguyên văn trên trang.

Thuật ngữ dùng trong skill, giải thích lần đầu:

- **Section:** một khối nội dung của trang (khối mở đầu, khối vấn đề, khối bằng chứng, khối offer, khối FAQ…). Trang được bàn theo đơn vị section vì quyết định giữ/cắt/thêm diễn ra ở đơn vị này.
- **Màn hình đầu (above the fold):** phần trang khách thấy ngay khi mở, chưa cuộn — trên điện thoại khoảng một màn hình 375–390px chiều rộng. Hầu hết khách không cuộn; màn hình đầu phải tự nó bán được.
- **Mức nhận thức (awareness level):** thang 1–5 của Schwartz về việc khách đã biết gì trước khi tới trang — 1: chưa biết mình có vấn đề; 3: biết giải pháp tồn tại, đang so sánh; 5: biết rõ sản phẩm, chỉ cần lý do chốt. Mức này do brief copy xác định (xem `direct-response-copy` và `product-marketing`), skill này chỉ dùng nó để chọn section.
- **Promise match (khớp lời hứa):** màn hình đầu lặp lại *nguyên văn* lời hứa mà quảng cáo/nguồn dẫn đã nói với khách, thay vì diễn đạt lại bằng chữ khác.
- **Ngân sách ma sát (friction budget):** tổng "điểm gây ngần ngại" mà trang được phép bắt khách trả trước khi hành động — đếm bằng số trường form, số bước, số quyết định cạnh tranh và số lối thoát. Mỗi điểm đều tốn tỉ lệ chuyển đổi, nên phải được *cấp ngân sách* có chủ đích thay vì tích lũy vô thức.
- **Teardown:** mổ một trang đang chạy, chấm từng section theo cùng bộ nguyên tắc kiến trúc, và xuất ra kế hoạch sửa xếp theo đòn bẩy (việc nào sửa trước thì mọi việc sau mới có ý nghĩa).

## Ranh giới với các skill kề — đọc trước

| Việc | Skill sở hữu |
|---|---|
| Câu chữ trên trang (headline, đoạn văn, CTA) | `direct-response-copy` — skill này không viết lại copy; copy yếu thì gửi về cổng của nó |
| Offer có đúng và lời hứa có bằng chứng không | `offers` — claim gate của nó là cổng ra của mọi offer; skill này chỉ *đặt* lời hứa lên trang, không tự kiểm chứng lời hứa |
| Giọng văn của trang | `brand-voice` |
| **Dựng trang thật (code, màu, layout, chuyển động)** | **Hệ skill FE của nhà: `scrapbook-web-design`, `video-ui-design`, `color-design`, `motion-design`** — skill này KHÔNG chứa chuẩn build, token màu hay framework nào |
| Chấm độ "nhìn AI" của giao diện sau khi dựng | `ui-scoring` |
| Đo trang có hiệu quả thật sau khi chạy | `performance-review` (mẫu số độc lập); ngân sách và quy tắc test thuộc `budget-planning` |

Quy tắc phối hợp: kiến trúc chốt xong mới dựng; dựng xong phải đối chiếu lại với kiến trúc (mục Kiểm chứng sau dựng ở dưới). Nếu giữa chừng phát hiện offer rỗng hoặc copy không qua cổng, dừng và chuyển về đúng skill — không tự vá bằng cách thêm section.

## Khi nào dùng, khi nào không

Dùng khi: có quảng cáo/chiến dịch cần một trang đích riêng; copy đã duyệt mà chưa có kiến trúc trang; quảng cáo có click nhưng không ra đơn/liên hệ; một trang đang chạy không chuyển đổi và cần biết sửa gì trước; cần kiểm nhanh màn hình đầu của trang mình (hoặc trang đối thủ, ở mức quan sát công khai) trên điện thoại.

Không dùng khi: trang chưa có offer chốt (về `offers` trước); việc là viết câu chữ từ số 0 (đó là `direct-response-copy`, skill này nhận copy ở đầu vào); việc là dựng một website nhiều trang/ứng dụng web (hệ skill FE + skill dự án tương ứng); việc là đo hiệu quả sau chi (về `performance-review`).

## Ba chế độ

| Tình huống | Chế độ | Đường đi |
|---|---|---|
| Copy đã duyệt, chưa có trang | **KIẾN TRÚC** | Chốt việc của trang → bảng giữ/cắt section → ngân sách ma sát → bàn giao dựng |
| Trang đang chạy, không chuyển đổi | **TEARDOWN** | Đọc trang thật → chấm từng section → kế hoạch sửa xếp theo đòn bẩy (`references/teardown-quy-trinh.md`) |
| Chỉ cần soi màn hình đầu (trang mình, trang đích của quảng cáo, hoặc trang đối thủ công khai) | **KIỂM MÀN HÌNH ĐẦU** | Chạy checklist 9 điểm bản VN (`references/checklist-man-hinh-dau-vn.md`) → danh sách lỗi xếp hạng + một việc sửa trước |

Chế độ KIẾN TRÚC giả định copy đã qua `direct-response-copy`. Nếu chưa có copy: ghi rõ trong bản kiến trúc là "kiến trúc khung, chờ copy", chốt việc của trang và danh sách section kèm việc của từng section, rồi mới gọi copy — đừng để người dựng trang tự bịa chữ lấp chỗ trống.

**Trang đã live thì không ghi đè lặng lẽ.** Khi sửa một trang đang chạy: lưu bản cũ (file hoặc ảnh chụp toàn trang) trước khi sửa, và ghi trong ghi chú là sửa trên bản nào. Một trang đang nhận traffic trả tiền bị thay không dấu vết là mất luôn mốc đối chiếu cho `performance-review`.

## Luật cứng

1. **Một section, một việc.** Mỗi section trả lời đúng một câu hỏi của khách. Section làm hai việc thì không việc nào xong. Bài kiểm xoá: bỏ section đi mà chuỗi lập luận không gãy thì bỏ — trang hỏng vì tích lũy nhiều hơn vì thiếu.
2. **Promise match là nguyên văn.** Diễn đạt lại bằng chữ đồng nghĩa vẫn tính là *không khớp*: khách quét tìm đúng cụm từ họ vừa bấm vào, không đọc để hiểu ý tương đương. Quảng cáo sai sự thật thì sửa quảng cáo, không sửa trang cho khớp với lời hứa sai.
3. **Không bịa bằng chứng.** Chưa có khách thật thì không có section testimonial; số "đã có N người dùng" phải là số thật đếm được. Bằng chứng yếu (đánh giá thấp, ít review) thì không trưng lên màn hình đầu — sửa nguồn bằng chứng trước, trưng sau.
4. **Mọi lời hứa trên trang phải qua claim gate** của `offers`. Trang là nơi lời hứa bị khách *kiểm chứng bằng tiền*, nên một claim chưa qua cổng xuất hiện trên trang còn tệ hơn trong bản nháp offer.
5. **Kiến trúc cho màn hình điện thoại trước.** Phần lớn traffic trả tiền mở trang trên điện thoại. Headline quấn thành năm dòng trên 375px không còn là headline; form phải với tới được bằng ngón cái không cần phóng to. Bản desktop là lượt nâng cấp sau.

## Pha kiến trúc

### Bước 1 — Chốt việc của trang trước khi liệt kê section

Danh sách section chép từ "landing page thường có gì" là cách trang cho traffic lạnh (khách chưa từng nghe tới sản phẩm, đến từ quảng cáo) kết thúc với một thanh điều hướng đầy lối thoát, và trang chờ ra mắt (waitlist) kết thúc với testimonial chưa ai cho. Việc của trang suy ra từ **loại offer × mức nhận thức của nguồn traffic**, tra ở `references/bang-section-va-khung-trang.md`:

- Mỗi loại trang (offer cho traffic lạnh, trang cho danh sách ấm, waitlist, trang nhận lead magnet, trang giá cao/đặt lịch tư vấn, trang dịch vụ địa phương) có một bộ section *giữ* và một bộ *cắt* riêng — cắt quan trọng ngang giữ: trang cho danh sách ấm (khách từ email/Page đã tin sẵn) mà lặp lại khối giáo dục vấn đề thì đọc như nhồi chữ; trang waitlist có section giá và FAQ dài là tự làm khó mình khi chưa có gì để trả lời.
- Traffic trộn nhiều nguồn: kiến trúc theo **segment lạnh nhất mà mình đang trả tiền mua**. Khách ấm lướt qua phần giáo dục được; khách lạnh không bỏ qua được phần không tồn tại.

Ghi vào file kiến trúc (lưu trong thư mục tài liệu của goal/dự án): việc của trang, việc của từng section giữ lại, ngân sách ma sát, và **những gì đã cắt kèm lý do**. Phần "đã cắt kèm lý do" là thứ giúp lượt sửa sau không vô tình thêm lại đúng thứ đã bị loại có chủ đích.

### Bước 2 — Khung mặc định cho trang offer traffic lạnh

Với trang bán hàng cho traffic lạnh từ quảng cáo, khung 8 section đã kiểm chứng ở `references/bang-section-va-khung-trang.md` là điểm bắt đầu: hero → (trạng thái sau chuyển đổi) → vấn đề–khuấy sâu → chồng giá trị → bằng chứng xã hội → hành trình biến đổi → CTA phụ → footer gọn. Ba chi tiết hay bị mất khi chép khung này: section "sau chuyển đổi" là *cùng một trang ở trạng thái đã mua* (danh sách những gì khách nhận được đặt ở đó giết cảm giác hối hận sau mua); "hành trình biến đổi" phải **theo trình tự thời gian** (thắng nhanh → tích lũy → lợi thế → bước nhảy), mỗi chặng trả lời "rồi sao nữa?" — nó không phải danh sách tính năng; CTA phụ đặt ở cuối đóng khung dạng câu hỏi ("Sẵn sàng để…?") vì tới độ sâu cuộn đó khách đã nghe hết bài chào hàng, hỏi thắng nhắc lại.

### Bước 3 — Thứ bậc thông điệp và bài kiểm 5 giây

Hầu hết khách không cuộn, nên **headline + dòng phụ + nút CTA phải tự mang toàn bộ lập luận**: đây là gì, cho ai, làm gì tiếp theo. Bài kiểm 5 giây: cho một người lạ xem duy nhất màn hình đầu trong 5 giây rồi hỏi lại ba câu đó — trả lời thiếu một câu là trang hỏng, dù section thứ tư có hay đến đâu. Mọi thứ dưới màn hình đầu chỉ phục vụ thiểu số cần thuyết phục thêm; nó *đỡ* lập luận, không *là* lập luận.

Cùng nguyên tắc lặp lại bên trong từng section: người lướt chỉ đọc tiêu đề section và các dòng in đậm vẫn phải nắm được một bản nén mạch lạc của toàn bộ bài chào hàng. Viết dàn tiêu đề trước, đọc riêng dàn đó, kiểm tra nó còn bán được không.

### Bước 4 — Promise match: màn hình đầu lặp lại lời hứa

Khách từ quảng cáo tới trang mang theo đúng một cụm từ của quảng cáo và quét tìm nó. Headline, hoặc dòng ngay dưới headline, lặp lại lời hứa đó **nguyên văn**, trên màn hình đầu ở bề rộng điện thoại. Quảng cáo nói "Miễn phí cho nhóm dưới 10 người" thì hero phải có câu đó, không phải "Gói giá mềm cho nhóm đang lớn". Quảng cáo nói "Thay bình nước nóng trong ngày" thì trang phải có những chữ đó, không phải "Dịch vụ nhanh, đáng tin cậy".

- Mặc định: **một trang (hoặc một biến thể headline) cho mỗi lời hứa quảng cáo khác nhau**. Ba nhóm quảng cáo hứa ba điều khác nhau mà cùng đổ về một trang thì trang đó khớp với cả ba ở mức không điều nào.
- Ghi nguyên văn câu quảng cáo vào file kiến trúc, đặt cạnh headline, để lượt kiểm chứng sau dựng đối chiếu được từng chữ.
- Nếu doanh nghiệp không giữ được lời hứa (quảng cáo nói phục vụ 24/7 nhưng 2 giờ sáng không ai nghe máy; "miễn phí" có điều kiện giấu): sửa quảng cáo. Trang khớp với một lời hứa sai chỉ chuyển chi phí từ quảng cáo sang niềm tin.

### Bước 5 — Đặt bằng chứng cạnh lời hứa của nó

Bằng chứng bị nhốt trong một section testimonial riêng là bằng chứng khách bỏ qua. Nguyên tắc đặt: lời hứa về kết quả đi kèm số liệu/case cụ thể ngay bên cạnh; giá đi kèm testimonial nhắc tới giá trị; nút CTA đi kèm yếu tố gỡ rủi ro (bảo đảm, điều kiện đổi trả thật) và dòng "đã có N khách" (N thật); lời hứa cơ chế táo bạo đi kèm nguồn dẫn ngay trong dòng. **Phần tử bằng chứng mạnh nhất của trang đặt gần CTA đầu tiên** — đó là điểm nghi ngờ đạt đỉnh. Hàng logo đối tác chỉ đáng chỗ khi các tên đó quen thuộc với *đúng khán giả này*; sáu logo lạ đọc như chữ lấp chỗ trống.

### Bước 6 — Ngân sách ma sát

Mỗi trường form, mỗi cú bấm thêm, mỗi quyết định cạnh tranh đều tốn chuyển đổi. Cấp ngân sách tường minh theo bốn loại, và ghi con số vào file kiến trúc làm mốc đối chiếu cho teardown sau này:

- **Trường form:** chỉ những gì bước tiếp theo *thật sự cần*. Trang nhận lead magnet (tài liệu/quà miễn phí đổi lấy liên hệ) cần một kênh liên hệ là đủ; form tư vấn bán hàng có thể thật sự cần quy mô công ty để chia người phụ trách — bài kiểm là "bước sau có dùng trường này không", không phải "CRM có thích không".
- **Số bước:** bấm → form → xác nhận là ba lối thoát. Gộp được thì gộp; trang có việc là thu liên hệ thì đặt form ngay trên trang thay vì giấu sau một nút.
- **Quyết định:** một CTA chính, lặp lại, thay vì ba offer khác nhau cạnh tranh nhau. Link phụ (tài liệu, chi tiết giá) chỉ có mặt khi việc của trang là mua cân nhắc (giá cao, chu kỳ quyết định dài).
- **Lối thoát:** link điều hướng và link footer là lối ra. Trang cho traffic lạnh chỉ giữ logo và CTA, không giữ menu.

### Bước 7 — Trang dịch vụ/doanh nghiệp địa phương (bản VN)

Với doanh nghiệp dịch vụ có khách tới tận nơi hoặc phục vụ theo khu vực (sửa chữa, nha khoa, vệ sinh, làm đẹp, cho thuê…), việc đầu tiên là chọn đúng **loại trang theo độ khẩn và cỡ việc** — chi tiết khung section cho từng loại ở `references/bang-section-va-khung-trang.md`:

| Tình huống của khách | Loại trang | Hành động chính |
|---|---|---|
| Việc hỏng ngay, cần xử lý hôm nay (mất điện nước, khoá cửa, đau răng cấp) | **Trang gọi/nhắn trước** | Nút gọi và nút nhắn Zalo/Messenger ở màn hình đầu |
| Việc định kỳ, giá đã biết (vệ sinh định kỳ, bảo dưỡng, khám thường) | **Trang đặt lịch** | Chọn khu vực → chọn giờ → để lại liên hệ |
| Việc lớn, phải cân nhắc (thay thiết bị lớn, sửa nhà, cấy ghép) | **Trang báo giá** | Form ngắn xin khảo sát/báo giá miễn phí |

Hai hiệu chỉnh theo hành vi VN (chi tiết ở mục 6 của hồ sơ lọc): **kênh liên hệ chính là nhắn tin, không phải gọi điện** — nút Zalo và Messenger đứng ngang hàng nút gọi ở màn hình đầu, và đường phụ cho người không tiện liên hệ ngay là form ngắn hoặc nút nhắn, không phải "để lại số chờ gọi lại" kiểu Mỹ. Và **giá phải rõ bằng VND**: khoảng giá thật hoặc cách tính giá viết thành lời ngay trên trang; giá bịa trong FAQ hay dữ liệu cấu trúc sẽ bị khách đối chiếu khi báo giá thật và bị các hệ AI trả lời trích lại nguyên văn — đó là lỗi niềm tin, không phải lỗi trình bày.

## Khâu dựng trang — bàn giao cho hệ skill FE của nhà

Skill này kết thúc ở bản kiến trúc + copy đã duyệt. Việc biến chúng thành trang thật thuộc hệ skill FE của nhà, và **mọi chuẩn dựng trang của bộ skill gốc (HTML một file, Next.js, token màu mặc định của tác giả) đã bị bỏ ở hồ sơ lọc — không dùng lại dưới bất kỳ dạng nào**:

- Bố cục, nhịp thị giác, mẫu trang: `scrapbook-web-design` / `video-ui-design` theo đúng miền của trang.
- Màu và token ngữ nghĩa, cặp sáng/tối, tương phản: `color-design`.
- Chuyển động và micro-interaction: `motion-design`.
- Sau khi dựng: `ui-scoring` chấm độ "nhìn AI"; trang của một hub công cụ còn chịu thêm cổng của `growth-hub` nếu là trang generator.

Bản bàn giao cho khâu dựng gồm: file kiến trúc (việc của trang, danh sách section + việc của từng section, ngân sách ma sát, câu quảng cáo nguyên văn cần khớp), file copy đã duyệt, và checklist kiểm chứng sau dựng dưới đây. Copy được ánh xạ 1:1 lên section plan, nguyên văn — một section đọc yếu giữa lúc dựng thì quay về `direct-response-copy`, không tự viết lại trong lúc dựng.

### Kiểm chứng sau dựng (bắt buộc, trước khi coi là xong)

1. **Đối chiếu chữ:** trích văn bản của trang đã dựng và diff với file copy đã duyệt — headline, dòng phụ, giá, nhãn CTA, các dòng gỡ ma sát phải khớp nguyên văn. Lệch là lỗi của khâu dựng: sửa bản dựng, không sửa copy.
2. **Bài kiểm 5 giây ở bề rộng 375px** trên bản dựng thật (không phải trên bản thiết kế desktop).
3. **Promise match:** câu quảng cáo ghi trong file kiến trúc xuất hiện nguyên văn trên màn hình đầu.
4. **Số đếm ma sát khớp ngân sách:** số section, số trường form, số link thoát của bản dựng bằng đúng con số trong file kiến trúc; lệch phải có lý do ghi lại.
5. **Trang địa phương:** chạy lại checklist màn hình đầu VN (references) trên ảnh chụp điện thoại của bản dựng.

Chạy các kiểm này lặng lẽ, sửa và kiểm lại (thường hai lượt là yên), chỉ trình trang đã đạt; phần nào chưa đạt thì ghi một dòng trong ghi chú bàn giao. Nếu trang có hai biến thể copy đã duyệt để test A/B: kỷ luật đọc kết quả thuộc `budget-planning`/`performance-review` — dưới ~1.000 khách/tuần chỉ những biến thể khác biệt lớn mới cho kết quả đọc được, biến thể chỉ khác nhau chút ít trên mẫu nhỏ là đọc nhiễu.

## TEARDOWN và KIỂM MÀN HÌNH ĐẦU — tóm tắt

**TEARDOWN** áp cùng bộ nguyên tắc kiến trúc lên quyết định của người khác: đọc trang thật (ghi rõ đọc trang live ngày nào, hay chỉ làm việc từ copy được dán — trường hợp sau phải nói thẳng là không chấm được phần hiển thị), chốt việc của trang trước khi chấm từng section (một trang "thất bại" thường là *sai việc của trang so với nguồn traffic*, và phát hiện đó đứng trên mọi sửa chữa cấp section), rồi ra kế hoạch sửa **xếp theo đòn bẩy chứ không theo thứ tự trang**: thứ bậc thông điệp trước (headline sai thì chặn mọi sửa chữa khác), rồi chọn section (cắt/thêm/đảo thứ tự), rồi vị trí bằng chứng, rồi ma sát, cuối cùng mới là trau chuốt câu chữ. Quy trình đầy đủ ở `references/teardown-quy-trinh.md`.

**KIỂM MÀN HÌNH ĐẦU** là teardown thu hẹp vào một màn hình: 9 câu hỏi khách tự hỏi trong vài giây đầu — trang có đúng lời hứa nguồn dẫn không, liên hệ được ngay không (Zalo/Messenger/gọi ngang hàng), có đúng loại hình và khu vực không, có đáng tin không, không tiện liên hệ ngay thì có đường phụ không, có lý do hành động hôm nay không, giá có rõ bằng VND không, có gì che màn hình không, trang có hiện nhanh trên điện thoại không. Kèm theo là nhóm lỗi dưới màn hình đầu phá niềm tin chậm (giá bịa trong dữ liệu cấu trúc, điểm đánh giá tự ghi cứng, link cũ dẫn vào trang lỗi, ảnh nặng nhiều MB, số liên hệ lệch nhau giữa các bề mặt). Toàn bộ checklist chi tiết, cách kiểm và các trường hợp biên ở `references/checklist-man-hinh-dau-vn.md`.

## Đầu ra

Lưu trong thư mục tài liệu của goal/dự án đang làm (không tạo cây thư mục riêng theo quy ước của bộ skill gốc):

- `kien-truc-trang.md` — việc của trang, section plan kèm việc của từng section, ngân sách ma sát (4 con số), câu quảng cáo nguyên văn cần khớp, danh sách đã cắt kèm lý do.
- `teardown.md` — (chế độ TEARDOWN/KIỂM MÀN HÌNH ĐẦU) danh sách lỗi xếp hạng, mỗi lỗi gồm: khách thấy gì (trích nguyên văn hoặc trỏ ảnh chụp), vì sao tốn chuyển đổi bằng lời thường, cách sửa cụ thể, ước lượng công sức; một mục **Sửa trước** duy nhất lên đầu.
- `ghi-chu-trang.md` — bằng chứng đã thu (ngày đọc trang, đọc live hay từ copy dán, ảnh chụp nếu có), kết quả các lượt kiểm chứng sau dựng, giả định đã dùng.

Báo cáo trong chat: tiêu đề, phần việc chính (trang đã kiến trúc/teardown xong nói gì, sửa trước là gì), danh sách file, rồi một đoạn **Nguồn và giả định** tối đa 10 dòng. Độ dài tham chiếu: bản kiến trúc gọn trong 1–2 trang; kế hoạch teardown ~1.200–2.500 từ khi dữ kiện đầy đủ, ngắn hơn khi chỉ có copy dán.

## Bản đồ references

| File | Nội dung | Khi nạp |
|---|---|---|
| `references/bang-section-va-khung-trang.md` | Bảng loại offer × mức nhận thức → giữ/cắt section cho 6 loại trang; khung 8 section mặc định cho traffic lạnh; khung section cho 3 loại trang địa phương; trang cảm ơn sau form/đặt lịch | Đầu Pha kiến trúc, mọi lượt |
| `references/checklist-man-hinh-dau-vn.md` | Checklist màn hình đầu 9 điểm bản VN (chi tiết cách kiểm, điều kiện đạt, trường hợp biên cho từng điểm) + nhóm lỗi phá niềm tin dưới màn hình đầu + thứ tự xếp hạng khi báo cáo | Chế độ KIỂM MÀN HÌNH ĐẦU; kiểm chứng sau dựng cho trang địa phương |
| `references/teardown-quy-trinh.md` | Quy trình teardown 4 bước: thu bằng chứng, chốt việc của trang, chấm từng section, viết kế hoạch sửa xếp theo đòn bẩy; khung báo cáo mẫu | Chế độ TEARDOWN |

## Kiểm chứng & giới hạn

- **Số liệu của bộ skill gốc không đi vào skill này dưới dạng khẳng định.** Các tỉ lệ kiểu "hầu hết doanh nghiệp chạy quảng cáo hứa 24/7 không ghi điều đó ở màn hình đầu" là mẫu tự chọn của tác giả (doanh nghiệp dịch vụ Mỹ, tháng 11/2026) — chỉ dùng làm *giả thuyết đi tìm lỗi trước*, không trích làm chuẩn VN. Tương tự, mức "thêm một trường form tốn hai chữ số phần trăm chuyển đổi" chỉ đáng tin ở chiều hướng, độ lớn phải tự đo bằng `performance-review` trên traffic của mình.
- **Bài kiểm 5 giây là phán đoán có kỷ luật, không phải đo lường.** Nó bắt lỗi thứ bậc thông điệp rõ ràng; nó không thay được dữ kiện hành vi thật khi trang đã có traffic.
- **Độ phủ phải khai báo.** Đọc trang bằng bản chụp điện thoại khác đọc HTML thô: popup, bong bóng chat và phần tử nạp bằng JavaScript chỉ thấy được trên bản chụp/bản render. Mọi báo cáo teardown/kiểm màn hình đầu phải ghi rõ mình đứng trên bằng chứng nào, và phần nào *không kiểm được* — không kết luận "không có" về thứ mình không nhìn thấy.
- **Kiến trúc không cứu được offer rỗng.** Nếu teardown cho thấy vấn đề gốc là offer/lời hứa (không phải cấu trúc trang), kết luận đúng là chuyển việc về `offers`/`direct-response-copy` — sắp xếp lại section cho một offer yếu chỉ tốn công dựng.

## Điểm agent hay đoán sai

- Chép danh sách section "chuẩn landing page" cho mọi trang mà không chốt việc của trang từ loại offer × mức nhận thức — đó chính là lỗi skill này tồn tại để chặn; bảng giữ/cắt có lý do mới là đầu ra, không phải khung 8 section áp nguyên cho mọi trường hợp.
- Diễn đạt lại lời hứa quảng cáo bằng chữ "hay hơn" ở headline rồi tự chấm là khớp — promise match là nguyên văn từng chữ; khách quét tìm cụm từ họ đã bấm, không đọc hiểu ý tương đương.
- Tự mang chuẩn build của bộ skill gốc (HTML một file/Next.js/token màu của tác giả) vào khâu dựng — đã bị cắt ở hồ sơ lọc; dựng trang là việc của hệ skill FE của nhà, skill này chỉ bàn giao kiến trúc + copy + checklist kiểm chứng.
- Bịa testimonial, số người dùng hoặc khoảng giá "cho đủ section" khi doanh nghiệp chưa có — vi phạm luật cứng 3 và claim gate; section thiếu bằng chứng thì cắt section, không lấp bằng chứng giả.
- Teardown xếp lỗi theo thứ tự xuất hiện trên trang thay vì theo đòn bẩy — sửa lỗi câu chữ ở section 4 trong khi headline sai vẫn đứng đầu danh sách là trình bày cho đẹp, không phải kế hoạch sửa.
- Kết luận về màn hình đầu từ HTML thô như thể đã nhìn thấy bản render (popup/bong bóng chat/nút dính chỉ lộ trên bản chụp) — phải khai báo độ phủ và hạ độ chắc của kết luận tương ứng.
- Thêm trường form "để CRM đầy đủ" hoặc giữ menu điều hướng đầy đủ trên trang traffic lạnh cho "trông chuyên nghiệp" — cả hai đều là ma sát và lối thoát không được cấp ngân sách; muốn giữ phải ghi lý do vào file kiến trúc.
