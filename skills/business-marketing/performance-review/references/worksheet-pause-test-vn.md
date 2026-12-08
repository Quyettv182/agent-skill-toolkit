# Worksheet pause test — bản Việt Nam

Nạp file này khi lập kế hoạch hoặc đọc kết quả một pause test (Pha 3 của `performance-review`), đặc biệt khi làm bằng tay trên bảng tính hoặc giao phương pháp cho người khác. Bản gốc của bộ nguồn tính bằng nhật ký cuộc gọi của doanh nghiệp dịch vụ Mỹ; bản này giữ nguyên phương pháp và thay bề mặt dữ kiện thành bối cảnh Việt Nam: **số điện thoại +84, mẫu số là đơn sàn Shopee/TikTok cộng tin nhắn Telegram/Page**. Mọi con số trong ví dụ là minh hoạ.

## 1. Hai họ mẫu số ở Việt Nam

**Họ A — doanh nghiệp bán online (mặc định của nhà).** Mẫu số là dữ kiện doanh nghiệp tự sở hữu trên các bề mặt bán và liên hệ:

| Thước đo | Nguồn | Ghi chú |
|---|---|---|
| Đơn khách mới/ngày | Xuất đơn Shopee + TikTok Shop (+ trang bán riêng nếu có) | Tách khách mới/khách quay lại theo định danh khách của sàn; bỏ đơn test, đơn huỷ, đơn hoàn |
| Tin nhắn bắt đầu hội thoại thật/ngày | Facebook Page (hộp thư), Zalo OA, Telegram của kênh | Đếm hội thoại *mới* có nội dung mua hàng/hỏi dịch vụ; bỏ tin nhắn spam, tin tự động, hội thoại nội bộ |
| Thành viên/khách mới thật/ngày (kênh nội dung) | Telegram (kênh nội dung của doanh nghiệp), danh sách đăng ký | Trừ bot/tài khoản ảo nhận diện được; với kênh deal, đếm thêm người còn ở lại sau 7 ngày |

**Họ B — doanh nghiệp có địa điểm, khách gọi điện.** Giữ bốn thước đo của bản gốc: cuộc gọi đến thô/ngày; **cuộc gọi đến được nghe máy từ 30 giây trở lên trên số công khai/ngày** (thước đo tốt nhất — lọc được spam, gọi nhầm, cúp máy sớm); người gọi duy nhất/ngày; lượt bấm gọi từ hồ sơ Google Business Profile/ngày (đây là bề mặt chiến dịch hay giành công nhất nên bắt buộc có mặt trong bảng). Thêm khi dữ kiện cho phép: người gọi *mới* (số chưa từng xuất hiện trong nhật ký) và đơn/việc đã chốt mỗi tuần — thước đo tiền, chậm và nhiễu hơn.

## 2. Lấy các bản xuất

| Nguồn | Xuất gì | Ở đâu |
|---|---|---|
| Shopee / TikTok Shop | Mọi đơn trong 60+ ngày trước phép thử đến hết phép thử, có ngày tạo, trạng thái, định danh khách | Trung tâm người bán → quản lý đơn → xuất dữ liệu |
| Facebook Page / Zalo OA / Telegram | Số hội thoại mới theo ngày cùng khoảng ngày (đọc tay từ thống kê của Page/OA hoặc đếm trong hộp thư) | Meta Business Suite / trang quản trị Zalo OA / thống kê kênh Telegram |
| Nền tảng quảng cáo | Chi tiêu và chuyển đổi tự báo **theo ngày** của đúng chiến dịch bị nghi, cùng khoảng ngày | Ads Manager → chia nhỏ theo ngày (breakdown by day) |
| Điện thoại (Họ B) | Mọi cuộc gọi cả hai chiều, mọi số máy, 60+ ngày trước phép thử đến hết | Lịch sử cuộc gọi/xuất báo cáo của tổng đài (VoIP) hoặc nhà mạng; nhật ký điện thoại nếu quy mô nhỏ |
| Google Business Profile (Họ B) | Lượt bấm gọi theo ngày hoặc tuần, cùng khoảng ngày | Mục Hiệu suất (Performance) của hồ sơ; không xuất được thì ghi tay |

## 3. Làm sạch — riêng phần số điện thoại +84

1. Chỉ giữ liên hệ/đơn thật theo định nghĩa mẫu số đã chọn; bỏ đơn test/huỷ/hoàn, bỏ tin nhắn spam và hội thoại nội bộ.
2. **Chuẩn hoá số điện thoại về 9 chữ số cuối:** bỏ mọi ký tự không phải số; nếu số bắt đầu bằng `84` và dài 11 chữ số thì bỏ `84`; nếu bắt đầu bằng `0` và dài 10 chữ số thì bỏ `0`. Ví dụ `+84 912 345 678`, `0912 345 678` và `84912345678` đều về cùng một khoá `912345678`. Người gọi duy nhất và người gọi mới đều đếm theo khoá này.
3. Họ B: bỏ số nội bộ, số nhà cung cấp và danh sách spam đã biết; đánh dấu cuộc "thật" khi được nghe máy và kéo dài từ 30 giây trở lên. Đừng tin bộ phân loại cuộc gọi tự động cho đến khi kiểm tra độ phủ của nó (từng có trường hợp bộ phân loại gắn nhãn "không chắc chắn" cho mọi cuộc gọi trong tháng — dữ kiện như vậy không đỡ nổi bất kỳ so sánh nào).
4. Giờ trong bản xuất của tổng đài/nhà mạng có thể theo UTC — **đổi về giờ Việt Nam (UTC+7)** trước khi cắt theo ngày, nếu không cuộc gọi 19h tối sẽ bị tính sang ngày hôm sau.
5. Thêm cột ngày, thứ trong tuần, và cửa sổ (trước / trong / sau) cho từng dòng.

## 4. Bảng tổng hợp

Một hàng cho mỗi cửa sổ. Giá trị theo ngày = tổng chia cho số ngày trong cửa sổ, tính cả ngày bằng 0.

| Cửa sổ | Số ngày | Đơn khách mới/ngày | Tin nhắn thật/ngày | Người liên hệ duy nhất/ngày | Chuyển đổi nền tảng tự báo/ngày |
|---|---|---|---|---|---|
| Trước | 28 | (minh hoạ) 12,4 | 8,1 | 15,2 | 9,0 |
| Trong lúc tắt | 28 | | | | 0 |
| Sau (bật lại) | 28 | | | | |

Họ B thay ba cột giữa bằng: cuộc gọi đến/ngày, cuộc gọi thật (nghe máy, 30 giây+)/ngày, người gọi duy nhất/ngày, lượt bấm gọi GBP/ngày. Người liên hệ duy nhất/ngày: đếm số khoá điện thoại (hoặc định danh khách) phân biệt theo từng ngày rồi lấy trung bình trên cửa sổ.

## 5. Khoảng dao động bình thường

Chia cửa sổ "trước" thành các tuần trọn. Tính trung bình thước đo chính theo ngày cho từng tuần. Tuần thấp nhất và cao nhất là **khoảng dao động bình thường**. Ví dụ: các tuần 6,8 — 7,9 — 7,1 — 8,2 liên hệ thật/ngày cho khoảng dao động 6,8–8,2. Cửa sổ tắt ở mức 7,4 nằm trong khoảng: **không phát hiện thay đổi**. Cửa sổ tắt ở 5,1 nằm hẳn ngoài khoảng: có thay đổi thật cần đọc tiếp.

## 6. Hiệu chỉnh mùa vụ (khi dữ kiện vươn tới năm trước)

Dự kiến trong lúc tắt = "trước" năm nay × ("trong" năm ngoái ÷ "trước" năm ngoái), tính trên cùng các tuần tương ứng.

Ví dụ: năm ngoái hai cửa sổ tương ứng đạt 7,0 và 7,7 liên hệ thật/ngày — mùa vụ tăng 10%. Năm nay cửa sổ trước là 7,5, nên mùa vụ dự đoán cửa sổ tắt là 8,25. Nếu cửa sổ tắt thực tế là 7,4, chiến dịch có thể đáng giá khoảng 0,85 liên hệ/ngày — vẫn nhỏ so với tuyên bố 4/ngày của nền tảng, và phải đối chiếu khoảng dao động bình thường trước khi hành động theo nó.

**Riêng bối cảnh Việt Nam:** mùa vụ ở đây không chỉ là thời tiết. Các đỉnh mua sắm theo lịch dịp (Valentine, 8/3, 20/10, 20/11, Tết, các đợt sale lớn của sàn như 9.9, 11.11, 12.12) làm mẫu số nhảy bậc. Cửa sổ pause test **không được chứa** các đỉnh này ở một phía mà phía kia không có; nếu bắt buộc chạy gần dịp, dùng đối chiếu cùng kỳ năm trước theo đúng mục này và ghi hạn chế vào bản đọc kết quả.

## 7. Chi phí cho mỗi kết quả tăng thêm

Chi phí cho mỗi kết quả tăng thêm = chi tiêu tháng ÷ (kết quả thật mất mỗi ngày × 30).

Giá trị của một kết quả = tỉ lệ chốt × lãi gộp trung bình của một đơn/việc.

Giữ chiến dịch khi chi phí cho mỗi kết quả tăng thêm **thấp hơn** giá trị của một kết quả, chừa biên cho sai số. Ví dụ minh hoạ: chi $15.000/tháng và mất 0,85 liên hệ thật/ngày → khoảng $588 cho mỗi liên hệ tăng thêm. Ở tỉ lệ chốt 35% và lãi gộp $1.500/đơn, một liên hệ đáng giá $525 → chiến dịch **không** tự trả được tiền ở mức hiệu quả này, dù nó có mang liên hệ thật. (Con số minh hoạ — thay bằng số thật của doanh nghiệp khi đọc kết quả.)

## 8. Mẫu kế hoạch (chép vào file đầu ra trước khi tắt)

```
Chiến dịch: <tên>                    Chi tiêu tháng: <số tiền>₫
Tuyên bố nền tảng: <n> chuyển đổi trong <khoảng ngày> = <n>/ngày
Thước đo: đơn khách mới/ngày, tin nhắn thật/ngày (Page/Zalo/Telegram),
          người liên hệ duy nhất/ngày, [người mới/ngày], [đơn chốt/tuần]
Nguồn mẫu số: <xuất Shopee ngày… / nhật ký tổng đài…>  Đã loại: <số dòng> (test, huỷ, spam, nội bộ)
Trước: <ngày> đến <ngày>   Trong: <ngày> đến <ngày>   Sau: <ngày> đến <ngày>
Quy tắc quyết định viết trước: Nếu thước đo chính rơi dưới <tuần thấp nhất của cửa sổ trước>
  và người liên hệ duy nhất cũng rơi, chiến dịch mang khách thật: bật lại.
  Nếu cả hai nằm trong <thấp> đến <cao>, giữ tắt và chuyển ngân sách sang <đích>.
  Ngoài hai trường hợp trên: chạy lại với cửa sổ dài hơn.
Chủ doanh nghiệp đã duyệt tạm dừng: <tên>, <ngày>
Nhật ký thay đổi trong cửa sổ: <giá, giờ hoạt động, nhân sự, đợt xin review,
  quảng cáo khác, dịp lễ/sale sàn, sự kiện bất thường — ghi khi xảy ra>
```

## 9. Tính tay từng bước (khi không dùng công cụ)

1. Lấy các bản xuất theo mục 2, đặt cạnh nhau theo cùng trục ngày. Ngày nào thiếu dữ kiện thì ghi "thiếu", không điền 0 thay cho thiếu — 0 thật và không-có-dữ-kiện là hai điều khác nhau, trộn chúng làm méo mọi trung bình.
2. Làm sạch theo mục 3. Đếm và ghi lại số dòng đã loại theo từng lý do (test/huỷ/spam/nội bộ) — con số này vào ghi chú nguồn của bản đọc kết quả.
3. Cộng thước đo theo ngày cho từng nguồn. Với người liên hệ duy nhất: liệt kê khoá điện thoại/định danh khách phân biệt của ngày đó, đếm, rồi mới sang ngày tiếp.
4. Cắt ngày vào ba cửa sổ theo mẫu kế hoạch ở mục 8. Kiểm tra mỗi cửa sổ gồm trọn tuần (số ngày chia hết cho 7); lệch thì dịch biên cửa sổ, không cắt tuần lẻ.
5. Tính trung bình/ngày cho từng thước đo ở từng cửa sổ, điền vào bảng mục 4.
6. Tính khoảng dao động bình thường theo mục 5 từ cửa sổ "trước".
7. Nếu có dữ kiện năm trước: tính dự kiến mùa vụ theo mục 6 và ghi cả hai con số (thô và đã hiệu chỉnh) cạnh nhau — không thay con số thô bằng con số hiệu chỉnh.
8. Đọc phán quyết theo bốn trường hợp ở Pha 3 của SKILL.md, áp đúng quy tắc quyết định đã viết trước. Quy tắc viết trước không khớp trường hợp thực tế thì phán "chưa biết được" và ghi quy tắc mới cho lần chạy lại — không sửa quy tắc giữa chừng để vừa kết quả.
9. Nếu có mức rơi thật: tính chi phí cho mỗi kết quả tăng thêm theo mục 7 và so với giá trị một kết quả.
10. Viết bản đọc kết quả: bảng ba cửa sổ, khoảng dao động, phán quyết, chi phí tăng thêm (nếu có), các hạn chế, ngày kiểm lại. Kèm một dòng dự thảo learnings theo định dạng của `performance-review` để lượt rà soát tháng kế tiếp xét ghi vào sổ.

## 10. Ví dụ đọc kết quả trọn vẹn (minh hoạ)

Bối cảnh: shop quà tặng chạy chiến dịch thương hiệu trên một nền tảng; nền tảng tự báo 9,0 chuyển đổi/ngày. Chủ shop duyệt tắt 4 tuần. Sale sàn 11.11 rơi vào tuần 2 của cửa sổ "trước" nên cửa sổ được dịch sang 4 tuần sạch ngay trước đó, và đợt sale được ghi vào nhật ký thay đổi của kỳ rà soát chứ không vào cửa sổ đo.

| Cửa sổ | Đơn khách mới/ngày | Tin nhắn thật/ngày | Người liên hệ duy nhất/ngày | Tự báo/ngày |
|---|---|---|---|---|
| Trước (28 ngày) | 12,4 | 8,1 | 15,2 | 9,0 |
| Trong lúc tắt (28 ngày) | 12,1 | 8,4 | 14,8 | 0 |
| Sau, bật lại (28 ngày) | 12,6 | 8,0 | 15,5 | 8,7 |

Khoảng dao động tuần của cửa sổ trước (đơn khách mới/ngày): 11,3 — 13,0 — 12,2 — 12,9 → khoảng bình thường 11,3–13,0. Cửa sổ tắt ở 12,1: nằm trong khoảng. Người liên hệ duy nhất cũng nằm trong khoảng của nó. Phán quyết theo quy tắc viết trước: **không phát hiện thay đổi** — chiến dịch không tăng thêm ở mức đo được, dù nền tảng nhận công 9,0/ngày (tức khoảng 270 "chuyển đổi" trong tháng tắt mà mẫu số không hề rơi). Quyết định: giữ tắt, chuyển ngân sách sang ô test ý định mua; kiểm lại ở kỳ rà soát hai tháng sau hoặc khi tổng chi quảng cáo thay đổi lớn. Hạn chế ghi kèm: thước đo là đơn và tin nhắn, chưa tách được đơn do khách cũ quay lại qua đường khác; mùa vụ hai cửa sổ kề nhau nên rủi ro mùa thấp, nhưng chưa có đối chiếu năm trước.

## 11. Các biến thể

- **Tìm kiếm tên thương hiệu:** chỉ tắt chiến dịch thương hiệu, để nguyên phần còn lại. Đo cùng các thước đo trên, cộng lượt nhấp tự nhiên vào từ khoá thương hiệu từ Search Console. Nếu doanh nghiệp đứng đầu tự nhiên cho chính tên mình và không đối thủ nào đấu giá vào tên đó, chiến dịch thương hiệu thường đang mua những lượt nhấp vốn miễn phí.
- **Meta/TikTok:** tắt chiến dịch và dùng cùng thước đo điện thoại/tin nhắn/đơn. Cửa sổ ghi công của các nền tảng này gồm cả chuyển đổi xem-qua (người chỉ lướt qua quảng cáo rồi tự đến) — đó chính là phần giành công mà phép thử này sinh ra để bắt.
- **Theo khu vực:** tắt ở một số tỉnh/thành, giữ ở số khác; mẫu số chia theo **địa chỉ giao hàng/địa chỉ việc**, tuyệt đối không suy khu vực từ đầu số điện thoại di động (người dùng giữ số khi chuyển tỉnh).
- **Nửa ngân sách:** khi chủ doanh nghiệp không chịu tắt hẳn. Kết quả đọc yếu hơn hẳn — mức rơi kỳ vọng nhỏ đi một nửa trong khi dao động bình thường không đổi — ghi rõ hạn chế này vào kế hoạch trước khi chạy.
