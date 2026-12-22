---
name: "churn-prevention"
description: "Xây hệ thống giữ chân khách hàng chạy liên tục cho doanh nghiệp nhỏ Việt Nam: phân nhánh theo mô hình kinh doanh, bảng tín hiệu sắp mất khách đo bằng dữ liệu thật có (đơn hàng, tin nhắn, Zalo OA), mốc can thiệp trước khi mất, khảo sát lý do rời đi và bảng map lý do sang ưu đãi, chuỗi kéo lại hai kênh, kỷ luật ưu đãi và quy tắc đo trung thực. Dùng khi khách không quay lại, tỉ lệ mua lại thấp, muốn kéo khách cũ về, hoặc muốn thiết kế luồng giữ khách trước các dịp mua lặp lại như sinh nhật, kỷ niệm, lễ tết"
---
# Giữ chân khách hàng — hệ thống, không phải chiến dịch

> **Credits:** minhnv0807/ai-business-skills — skill `69-giu-chan-khach-hang` + coreyhaines31/marketingskills — skill `churn-prevention` (hạt nhân khảo sát lý do rời) · MIT
> **Dấu nguồn (đợt bổ sung):** boringmarketer/boring-marketing-skills — skill `email-sequences` (khung chuỗi giữ chân + preflight kỹ thuật gửi) + `speed-to-lead` (nhịp đuổi báo giá và nhắn lại khi lỡ liên hệ) · MIT · Rút mảng 2026-11-24 · Hồ sơ: được lưu kèm trong thư viện cá nhân

Giữ được một khách cũ rẻ hơn nhiều so với mua một khách mới — nhưng chỉ khi giữ chân là một *hệ thống chạy liên tục*: nhận tín hiệu sớm → can thiệp đúng lúc → khách vẫn rời thì hỏi cho ra lý do → kéo lại bằng đề nghị khớp đúng lý do đó. Làm rời rạc theo đợt khuyến mãi không phải giữ chân, đó là giảm giá định kỳ.


## Khi nào dùng, khi nào không

Dùng khi: tỉ lệ mua lại thấp hoặc đang tụt; khách mua một lần rồi mất hút; muốn dựng luồng nhắc/kéo khách trước các dịp mua lặp lại; muốn biết khách rời vì lý do gì thay vì đoán.

Ngữ cảnh mẫu — một thương hiệu quà tặng: khách không mua liên tục, họ mua theo *dịp tặng quà* lặp lại hằng năm (sinh nhật người yêu, kỷ niệm, Valentine, 8/3, 20/10, Giáng sinh, Tết). Với ngành này, "mất khách" không nhìn thấy qua tần suất mua thưa — mà qua việc khách từng mua cho một dịp năm ngoái nhưng năm nay dịp đó đến gần mà họ không quay lại. Hệ thống dưới đây đặt mốc can thiệp *trước dịp*, không chờ qua dịp mới kéo.

Không dùng cho: thiết kế gói bán cho khách mới (việc của `offers`); viết nội dung chuỗi email thuần tuý; thu hồi thanh toán thẻ thất bại tự động — doanh nghiệp nhỏ VN thu tiền qua chuyển khoản, COD, ví điện tử, không có bề mặt đó.

## Thu thập thông tin trước (tối đa 4 câu)

1. **Mô hình kinh doanh là gì, chu kỳ mua lại bình thường bao lâu?** Mua một lần/thưa, gói nhiều buổi, thẻ thành viên, hay thuê bao định kỳ? Với ngành quà tặng: khách thường quay lại theo dịp nào?
2. **Tỉ lệ mua lại hiện tại bao nhiêu?** Chưa đo được thì nói rõ — đo trước khi làm bất cứ thứ gì khác.
3. **Đã biết lý do khách rời chưa?** Có đang hỏi không, hỏi bằng cách nào, thu được gì?
4. **Có kênh nào chạm lại được khách cũ?** Zalo OA, email, điện thoại, nhóm khách hàng — kênh nào thật sự có người đọc?

## Khung & phương pháp

### Nguyên tắc nền

1. **Phân nhánh theo mô hình kinh doanh trước.** Định nghĩa "mất khách", tín hiệu sớm, mốc can thiệp và loại ưu đãi đều phụ thuộc mô hình. Làm ngược thứ tự là làm sai.
2. **Tín hiệu phải đo được bằng dữ liệu doanh nghiệp nhỏ thật có:** lịch sử đơn hàng, lịch hẹn, tin nhắn, tỉ lệ mở Zalo OA, đánh giá trên sàn. Không dùng các chỉ số kiểu phần mềm (tần suất đăng nhập, mức dùng tính năng) — shop không có hệ thống đó.
3. **Can thiệp trước khi mất rẻ hơn kéo lại sau khi mất.** Ưu tiên ngân sách và công sức cho mốc can thiệp sớm; chuỗi kéo lại (win-back) chỉ là tuyến sau.
4. **Ưu đãi phải khớp lý do.** Giảm giá không cứu được người không còn nhu cầu; hướng dẫn lại không cứu được người thấy đắt.
5. **Kỷ luật ưu đãi là để bảo vệ chính mình.** Giảm sâu dạy khách học cách doạ nghỉ để được giảm — lúc đó shop đã tự tạo ra một kênh xin giảm giá.
6. **Đo trung thực.** Khách "giữ được" mà 30 ngày sau vẫn rời thì **không tính là giữ được**.

### Bước 1 — Phân nhánh mô hình

| Mô hình | "Mất khách" nghĩa là | Mốc thời gian làm chuẩn | Tín hiệu sớm nhất |
|---|---|---|---|
| Mua thưa / theo dịp (quà tặng, thời trang, đồ gia dụng) | Qua ~2 chu kỳ mua riêng của khách đó, hoặc qua một dịp họ từng mua mà không quay lại | Chu kỳ tính từ lịch sử của chính khách đó + lịch dịp trong năm | Ngừng mở tin Zalo OA; dịp quen thuộc đến gần mà chưa có đơn |
| Gói nhiều buổi (spa, nha khoa, khoá học) | Bỏ dở giữa gói — còn buổi chưa dùng | Số buổi còn lại + ngày từ buổi gần nhất | Đổi lịch ≥ 2 lần, vắng một buổi đã đặt |
| Thẻ thành viên / gói hạn mức | Hết hạn không gia hạn | Ngày hết hạn | Mức sử dụng thấp bất thường ở nửa sau kỳ |
| Thuê bao định kỳ (dịch vụ tháng) | Không gia hạn hoặc báo dừng | Ngày đến kỳ | Hỏi về điều khoản huỷ, giảm tương tác |

### Bước 2 — Bảng tín hiệu sắp mất khách

| # | Tín hiệu | Cách đo (không cần hệ thống phức tạp) | Mức rủi ro |
|---|---|---|---|
| 1 | Số ngày từ lần mua cuối vượt chu kỳ riêng của khách đó | Ngày hiện tại ÷ chu kỳ trung bình của chính khách đó; rủi ro cao khi > 1,5 lần | Cao |
| 2 | Dịp khách từng mua đang đến gần (còn ~3–4 tuần) mà chưa quay lại | Đối chiếu đơn năm trước theo dịp với danh sách khách chưa mua lại | Cao (riêng ngành dịp) |
| 3 | Ngừng mở tin Zalo OA | Tỉ lệ đọc broadcast của riêng khách đó về 0 qua 2–3 lần gửi | Trung bình — cần kết hợp tín hiệu khác |
| 4 | Vắng buổi đã đặt / đổi lịch liên tiếp | Sổ lịch hẹn | Rất cao — hành động ngay |
| 5 | Phàn nàn hoặc đánh giá thấp | Tin nhắn, đánh giá sàn, phản hồi cho nhân viên | Rất cao — hành động ngay |
| 6 | Giảm quy mô đơn (giá trị hoặc số lượng tụt rõ) | So 2–3 đơn gần nhất với trung bình của chính khách đó | Trung bình |

Quy tắc đọc: một tín hiệu đơn lẻ chưa đủ kết luận, trừ tín hiệu 4 và 5. Hai tín hiệu cùng lúc → xếp nhóm rủi ro cao.

### Bước 3 — Can thiệp trước khi mất

Mỗi tín hiệu gắn một mốc kích hoạt, ghi rõ: ai làm, làm gì, qua kênh nào.

| Kích hoạt | Can thiệp | Kênh |
|---|---|---|
| Vượt 1,0 lần chu kỳ / dịp còn ~4 tuần | Nhắc nhẹ, không bán gì: gợi ý dịp sắp tới, mẹo chọn quà, nhắc hạn dùng buổi còn lại | Zalo OA (tự động) |
| Vượt 1,5 lần chu kỳ / dịp còn ~2 tuần | Mời quay lại với lý do cụ thể cho riêng khách đó (dịp của họ, mẫu mới hợp dịp) | Zalo OA + gọi nếu khách giá trị cao |
| Vắng buổi đã đặt | Gọi hỏi lý do thật, đặt lại lịch ngay trong cuộc gọi, trong 24 giờ | Điện thoại |
| Phàn nàn / đánh giá thấp | Người có thẩm quyền liên hệ trực tiếp, không trả lời mẫu, trong 24 giờ | Điện thoại |
| Thẻ/gói sắp hết hạn (trước 14 ngày và 3 ngày) | Nhắc hạn + tổng kết giá trị đã dùng + đề nghị gia hạn | Zalo OA + email |

Can thiệp sớm **không bắt đầu bằng ưu đãi** — bắt đầu bằng giúp đỡ hoặc nhắc việc. Ưu đãi chỉ xuất hiện khi khách đã nói ra vấn đề; nếu không, shop đang dạy khách đang khoẻ mạnh thói quen chờ giảm giá.

### Bước 4 — Khảo sát lý do rời + bảng lý do → ưu đãi

Đây là hạt nhân lấy từ skill `churn-prevention`: luồng giữ khách chuẩn là *kích hoạt → khảo sát → ưu đãi theo lý do → xác nhận*. Khảo sát quyết định ưu đãi, không phải ngược lại.

Thiết kế khảo sát:
- **Một câu hỏi, 5–8 lựa chọn**, cho phép ghi thêm bằng chữ. Hơn 8 lựa chọn thì khách chọn bừa.
- Đặt câu hỏi kiểu "để chúng tôi làm tốt hơn", không kiểu "tại sao bạn bỏ đi".
- Hỏi **trước khi** hiện ưu đãi — câu trả lời quyết định nên đề nghị gì.
- Xếp lựa chọn hay gặp lên đầu; rà lại thứ tự mỗi quý.

| Lý do khách khai | Đề nghị chính | Đề nghị dự phòng | Không làm |
|---|---|---|---|
| Quá đắt | Giảm giá trong giới hạn kỷ luật | Gợi ý gói/sản phẩm nhỏ hơn | Hạ giá vĩnh viễn |
| Không dùng đến / chưa dùng hết | Tạm dừng, bảo lưu | Hướng dẫn lại + hẹn lịch cụ thể | Giảm giá — không giải quyết vấn đề |
| Thiếu thứ cần | Lộ trình: khi nào có, giải pháp thay thế tạm thời | Giới thiệu phương án tạm | Hứa thứ chưa chắc làm được |
| Bận tạm thời | Tạm dừng, hẹn mốc quay lại cụ thể | Giảm tần suất | Ép đặt lịch/mua ngay |
| Chất lượng không như kỳ vọng | Người có thẩm quyền liên hệ, xử lý cụ thể | Làm lại / bù | Chuyển thẳng sang giảm giá — đó là mua sự im lặng |
| Chuyển sang bên khác | Hỏi một câu: bên đó hơn ở điểm nào, ghi lại | Đề nghị cụ thể nếu bù được chênh lệch | Nói xấu đối thủ |
| Đã hết nhu cầu / đóng cửa | **Không chào gì cả.** Cảm ơn, giữ cửa mở | — | Gửi bất kỳ ưu đãi nào |

Ở mọi bước, nút "vẫn tiếp tục huỷ/ngừng" phải nhìn thấy rõ, cùng cỡ chữ, không giấu dưới màu nhạt, không bắt qua ba màn hình mới hiện. Giữ khách bằng cách làm khó việc rời đi là cách nhanh nhất đổi một khách rời lấy một bài đánh giá xấu.

### Bước 5 — Kỷ luật bắt buộc (không ngoại lệ)

- **Không giảm quá 30%.** Sâu hơn là dạy khách doạ nghỉ để được giảm.
- **Tối đa 2 ưu đãi mỗi lần:** một chính, một dự phòng. Nhiều hơn là bẫy lựa chọn.
- **Tạm dừng tối đa 3 tháng.** Dài hơn thì tỉ lệ quay lại gần như bằng không, lại mất chỗ trong danh sách chăm sóc.
- **Không lặp lại cùng một ưu đãi** cho người đã nhận rồi lại đòi nghỉ — ghi lại ai đã nhận gì.
- **Khách nói đã hết nhu cầu thì dừng hẳn:** không chuỗi kéo lại, không ưu đãi.

### Bước 6 — Chuỗi kéo lại gắn với lý do đã khai

Chỉ chạy cho người đã rời thật và **đã khai lý do**. Nội dung phải trả lời đúng lý do đó — chuỗi chung chung gửi cho tất cả là cách nhanh nhất để mất quyền gửi tiếp. Khung 4 điểm chạm (điều chỉnh theo chu kỳ ngành):

| Điểm chạm | Nội dung | Kênh |
|---|---|---|
| 1 | Cảm ơn + xác nhận đã ghi nhận lý do. Không bán gì | Zalo OA hoặc email |
| 2 | Điều đã thay đổi, liên quan **trực tiếp** đến lý do họ khai | Email (dài hơn, có bằng chứng) |
| 3 | Đề nghị quay lại cụ thể, có hạn, khớp lý do | Zalo OA (ngắn, có nút) |
| 4 | Đóng vòng: hỏi còn muốn nhận tin nữa không | Email |

Phối hợp hai kênh: tối đa **2 tin Zalo OA mỗi tuần** (vượt ngưỡng này tỉ lệ huỷ theo dõi tăng nhanh hơn tỉ lệ quay lại); tin cuối chỉ gửi cho người đã bấm ở các điểm chạm trước — người im lặng hoàn toàn đã trả lời bằng sự im lặng; email chứa nội dung dài và bằng chứng, Zalo chứa đề nghị ngắn và nút hành động; không gửi hai kênh cùng một ngày cho cùng một người. Lý do "chất lượng không như kỳ vọng" và "đã hết nhu cầu" **không đưa vào chuỗi kéo lại** — trường hợp đầu cần người thật xử lý, trường hợp sau cần được để yên.

### Bước 7 — Đo 3 chỉ số với quy tắc trung thực

| Chỉ số | Công thức | Cách đọc |
|---|---|---|
| Tỉ lệ mua lại | Khách có giao dịch lại trong kỳ ÷ khách đủ điều kiện mua lại trong kỳ | Chỉ số sức khoẻ nền |
| Tỉ lệ giữ được | Khách đã vào luồng rời mà ở lại ÷ tổng khách vào luồng rời | Chỉ chốt sau độ trễ 30 ngày (quy tắc dưới) |
| Tỉ lệ kéo lại | Khách đã rời quay lại mua ÷ khách nhận chuỗi kéo lại | Đo **riêng theo từng lý do** — số trung bình chung không nói lên điều gì |

Quy tắc trung thực khi báo cáo:
- Chốt số "giữ được" với **độ trễ 30 ngày**: giữ được mà 30 ngày sau vẫn rời thì không tính.
- Ghi riêng hai loại: giữ được **có ưu đãi** và giữ được **không ưu đãi**. Nếu gần như mọi ca đều cần ưu đãi, vấn đề nằm ở sản phẩm hoặc giá — không nằm ở luồng giữ chân.
- Nếu chuỗi kéo lại chỉ hiệu quả với một lý do duy nhất, đừng đốt tiền chạy nó cho các lý do còn lại.

## Tầng thực thi — ma trận sự kiện → chuỗi tin (đợt bổ sung 2026-11-24)

Các bước 1–7 ở trên quyết định *giữ ai, vì lý do gì*. Tầng này là phần thực thi rút từ `email-sequences` và `speed-to-lead`: mỗi sự kiện của khách gắn với đúng một chuỗi tin, có nhịp ngày và quy tắc dừng viết sẵn. Hai nguyên tắc xuyên suốt lấy từ nguồn: **nhịp dồn trước, giãn sau** (lúc khách vừa có hành động là lúc họ chú ý nhất — các điểm chạm đầu sát nhau, càng về sau càng thưa) và **mọi bước đều dừng ngay khi khách trả lời, đặt lịch, hoặc mua** — chuỗi không bao giờ chạy tiếp trên đầu một cuộc hội thoại đang sống.

Khác biệt kênh so với bản gốc (bản gốc lấy email làm kênh chính): ở VN khách gần như không đọc email marketing, nên kênh mang chính là **Zalo OA và tin nhắn Page (Messenger)**; SMS brandname dùng cho tin giao dịch và nhắc hẹn cần độ chắc chắn; Telegram chỉ hợp với cộng đồng đã tự chọn kênh đó (ví dụ kênh deal); email lui về vai phụ — chứa nội dung dài, bằng chứng và báo giá viết thành văn bản khi cần một bản ghi. Cấu trúc nhịp và quy tắc dừng của nguồn giữ nguyên, chỉ đổi kênh mang.

### Ma trận sự kiện → chuỗi

| Sự kiện kích hoạt | Chuỗi | Nhịp điểm chạm | Kênh chính | Quy tắc dừng |
|---|---|---|---|---|
| Vừa đăng ký / vừa nhận quà miễn phí (lead magnet, đăng ký kênh) | Chào mừng (welcome): giao đúng thứ đã hứa → một thắng nhanh dùng được ngay → câu chuyện/kết nối → bắc cầu sang offer | Ngày 0 – 2 – 4 – 6, tối đa 4 tin | Zalo OA hoặc Telegram (theo kênh khách đã đăng ký) | Mua hàng, hoặc trả lời là chuyển người thật |
| Vừa mua xong | Sau mua: xác nhận + hướng dẫn dùng tốt → hỏi thăm lần dùng đầu → xin review (xem hàng riêng dưới) → gợi ý mua tiếp theo dịp/chu kỳ | Ngày 0 – 2/3 – 7 – theo chu kỳ riêng của khách | Zalo OA | Khách phàn nàn → rời chuỗi, sang xử lý ở Bước 3 |
| Bỏ giỏ / chưa hoàn tất thanh toán | Nhắc giỏ: nhắc nhẹ kèm tóm tắt giỏ → trả lời vướng mắc hay gặp (phí ship, đổi trả, thanh toán) → nhắc cuối kèm hạn thật nếu có | ~1 giờ – ngày 1 – ngày 3 | Tin nhắn Page hoặc Zalo OA | Thanh toán, hoặc qua 3 điểm chạm thì dừng hẳn — không nuôi thành chuỗi dài |
| Đã nhận báo giá, chưa chốt | Đuổi báo giá: đi kèm báo giá → nhắn kiểm tra đã xem chưa → nội dung hữu ích trả lời đúng vướng mắc lớn nhất của loại việc đó → gọi + nhắn giữ chỗ/hạn báo giá → tin đóng hồ sơ | Ngày 0 – 1 – 3 – 7 – 14 | Báo giá bằng văn bản qua Zalo/email; các điểm chạm còn lại là tin nhắn Zalo/Page | Khách chốt, từ chối, hoặc trả lời bất kỳ — tin ngày 14 là điểm chạm cuối, không có ngày 15 |
| Lỡ liên hệ (cuộc gọi nhỡ, tin nhắn chưa ai trả lời trong giờ làm) | Nhắn lại: tin nhắn tự động nhận lỗi lỡ liên hệ kèm câu hỏi mở → người thật tiếp quản | Tin đầu trong ~1–2 phút; quá 15 phút chưa có người tiếp quản thì leo thang cho người phụ trách | Zalo OA / tin nhắn Page (thay cho SMS tự động kiểu Mỹ) | Khách trả lời — từ đó là hội thoại người thật, không còn tin mẫu |
| Vắng buổi đã đặt / đổi lịch liên tiếp | Đặt lại lịch (đã có ở Bước 3 — tầng này chỉ chốt nhịp): gọi trong 24 giờ, không đặt được thì để lại một tin nhắn kèm 2–3 khung giờ cụ thể để khách chọn | Trong 24 giờ – nhắc lại 1 lần sau 2 ngày nếu chưa chốt | Điện thoại trước, tin nhắn sau | Đặt lại được lịch, hoặc khách nói rõ lý do — ghi vào hồ sơ, không nhắn lần ba |
| Vừa được hỗ trợ / xử lý phàn nàn xong | Đóng ca hỗ trợ: xác nhận vấn đề đã xử lý xong → hỏi lại sau vài ngày xem còn vướng không | Ngày 0 – ngày 3/4 | Kênh khách đã dùng khi liên hệ | Khách xác nhận ổn, hoặc mở lại ca → về quy trình xử lý, ra khỏi chuỗi |
| Đơn đã giao / việc đã xong tốt | Xin review: một tin kèm link đánh giá → một lần nhắc nhẹ duy nhất | Trong vài giờ sau khi giao/xong – nhắc ngày 2–3 | Zalo OA | Đã đánh giá, hoặc đã nhắc 1 lần — **xin mọi khách, không lọc khách vui mới xin** |
| Im lặng 90–180 ngày (không mở tin, không mua, không tương tác) | Kích hoạt lại trước khi xoá: nội dung tốt nhất gần đây → hỏi thẳng còn muốn nhận tin không → thông báo dừng gửi | 3 điểm chạm trong ~2–3 tuần | Zalo OA; email nếu là danh sách email | Hết 3 điểm chạm mà vẫn im lặng → **gỡ khỏi danh sách gửi thật**, không giữ lại "để sau này gửi tiếp" |
| Dịp quen thuộc / mùa vụ đang đến | Theo mùa: gợi ý + checklist hữu ích theo dịp → mẫu mới/dịch vụ hợp dịp → nhắc hạn chót thật (hạn đặt, hạn giao) | 3 điểm chạm trong ~4–6 tuần trước dịp | Zalo OA | Hết dịp là hết chuỗi; khách đã mua cho dịp đó thì ra khỏi chuỗi ngay |

Chuỗi kéo lại khách đã rời (win-back) không nằm lại ở bảng này — nó chạy theo Bước 6, vì nội dung của nó phải khớp lý do đã khai, không khớp sự kiện. Chuỗi kích hoạt lại ở bảng trên chỉ dành cho khách *im lặng* chưa từng khai lý do; khách đã khai lý do thì đi đường Bước 6, khách đã nói hết nhu cầu thì không vào bất kỳ chuỗi nào.

### Kỷ luật nhịp dùng chung cho mọi chuỗi

- **Một tin, một việc, một nút hành động.** Tin giữ chân chứa hai đề nghị là tin không có đề nghị nào.
- **Người gửi phải là một người có tên** (chủ shop hoặc nhân viên phụ trách thật), không phải "đội ngũ chăm sóc" vô danh — tin vô danh bị đọc như tin rác.
- **Đo hiệu quả chuỗi bằng hành động** (trả lời, đặt lịch, mua lại), không bằng tỉ lệ mở tin: các app thư và Zalo đều làm số "đã mở" nhiễu, phán quyết dựa trên nó là phán quyết trên số giả.
- **Danh sách im lặng là nguồn sinh phàn nàn lớn nhất.** Trước mỗi đợt gửi diện rộng, lọc bỏ nhóm 90–180 ngày không tương tác (đưa họ qua chuỗi kích hoạt lại ở trên hoặc gỡ hẳn) thay vì gửi cho toàn bộ danh sách.

### Kỷ luật chống spam — trần cứng

- **Trần tần suất:** tối đa 2 tin Zalo OA mỗi tuần cho cùng một khách tính trên *tất cả* các chuỗi cộng lại (nới từ kỷ luật ở Bước 6 thành luật chung) — khách nằm trong hai chuỗi cùng lúc thì ưu tiên chuỗi gắn với sự kiện gần nhất, chuỗi còn lại tạm dừng. Tin giao dịch thuần (xác nhận đơn, mã vận đơn, nhắc lịch hẹn đã đặt) không tính vào trần này, nhưng không được mượn danh nghĩa giao dịch để nhét nội dung bán hàng.
- **Tôn trọng từ chối ngay lập tức:** khách huỷ theo dõi, chặn, hoặc nhắn bất kỳ biến thể nào của "đừng gửi nữa" → dừng mọi chuỗi với khách đó ngay, ghi lại để không danh sách nào khác nạp lại. Không tin "xác nhận đã huỷ" kèm thêm một đề nghị cuối.
- **Giờ gửi:** chỉ gửi trong khung giờ khách thường thức và làm việc (khoảng 8h–21h); tin nhắc hẹn sáng sớm là ngoại lệ duy nhất và chỉ khi khách đã đặt hẹn đó.
- **Nghĩa vụ pháp lý:** tin nhắn quảng cáo ở VN chịu kỷ luật của Nghị định 91/2020 về chống tin nhắn rác, thư điện tử rác (đồng ý trước, định danh người gửi, cơ chế từ chối, giới hạn tần suất SMS) — khi cần khẳng định một điểm cụ thể có đúng luật không, đối chiếu qua `vn-law-check` trước khi chạy, không tự kết luận từ skill này.

### Preflight kỹ thuật gửi (chỉ khi thật sự dùng email hoặc SMS brandname)

Phần này là chuẩn kỹ thuật toàn cầu của nguồn, giữ kèm ngưỡng: trước đợt gửi email đầu tiên từ một tên miền, kiểm tra đủ ba bản ghi **SPF, DKIM, DMARC** (DMARC tối thiểu `p=none` và tên miền gửi phải khớp căn chỉnh với SPF/DKIM) — thiếu thì thư vào spam bất kể nội dung hay. **Tỉ lệ bị báo spam (complaint) phải dưới 0,10%; chạm 0,30% là fail cứng** theo ngưỡng thực thi của Gmail/Yahoo — vượt là tên miền bị chặn giảm phân phối cả đợt. Tên miền mới phải tăng lượng gửi dần trong 2–4 tuần (bắt đầu vài trăm thư/ngày vào nhóm tương tác nhất), không gửi bùng nổ ngay ngày đầu. Với SMS brandname: tên brandname phải đăng ký trước với nhà mạng và nội dung phải qua kiểm duyệt mẫu theo quy định VN — chi tiết pháp lý trỏ `vn-law-check` như trên. Không có tên miền gửi thật thì không chạy preflight và không bịa kết quả — chỉ ghi một dòng nhắc kiểm tra ba bản ghi trên tên miền thật trước khi gửi.

## Kiểm chứng & giới hạn

- Chưa có tỉ lệ mua lại đo được thì mọi mốc can thiệp chỉ là đoán — đo nền trước (phân tích đoàn hệ khách theo thời gian mua) rồi mới đặt ngưỡng.
- Các ngưỡng trong skill này (1,5 lần chu kỳ, 30 ngày, 30%) là mốc khởi điểm từ hai repo nguồn, **chưa kiểm chứng trên dữ liệu thật của shop** — chạy một kỳ, đối chiếu kết quả thật rồi hiệu chỉnh.
- Skill này quyết định *gửi cho ai, vì lý do gì, lúc nào*; nội dung chuỗi email/Zalo cụ thể viết ở khâu nội dung riêng. Ưu đãi giữ chân cũng là một gói chào hàng — thiết kế theo chuẩn của `offers`, đừng né thành "giảm vài phần trăm".
- Khách được giữ lại và hài lòng là nguồn giới thiệu tốt nhất — nối tiếp sang `influencer-marketing` thay vì để nguội.

## Điểm agent hay đoán sai

- Dùng chỉ số kiểu phần mềm (tần suất đăng nhập, mức dùng tính năng) làm tín hiệu cho shop bán lẻ — shop không có dữ liệu đó; tín hiệu thật nằm ở đơn hàng, tin nhắn, lịch hẹn, đánh giá.
- Bắt đầu can thiệp bằng giảm giá — dạy khách chờ giảm; can thiệp sớm là nhắc việc và giúp đỡ, ưu đãi chỉ đến sau khi khách nói ra lý do.
- Giảm sâu hơn 30% hoặc chất đống nhiều ưu đãi để "chắc ăn giữ được" — phá kỷ luật, tạo kênh xin giảm giá và bẫy lựa chọn.
- Đếm khách là "giữ được" ngay tại thời điểm họ đồng ý ở lại — phải qua độ trễ 30 ngày, và phải tách giữ-có-ưu-đãi khỏi giữ-không-ưu-đãi khi báo cáo.
- Kéo lại cả khách đã nói hết nhu cầu, hoặc gửi chuỗi chung một nội dung cho mọi lý do rời — mất quyền gửi tiếp và làm phiền người đã rời êm.
- Dựng chuỗi tin mà không viết quy tắc dừng cho từng bước, hoặc để chuỗi chạy tiếp sau khi khách đã trả lời — tin mẫu đè lên hội thoại thật là lỗi vận hành, không phải lỗi câu chữ; và coi email là kênh giữ chân chính ở VN — khung nhịp của email giữ được, kênh mang phải là Zalo OA/tin nhắn Page.
- Gửi diện rộng cho toàn bộ danh sách gồm cả nhóm im lặng 90–180 ngày, hoặc phán hiệu quả chuỗi bằng tỉ lệ mở tin — nhóm im lặng là nguồn phàn nàn lớn nhất và số mở tin đã bị các app thư làm nhiễu; đo bằng trả lời, đặt lịch, mua lại.
