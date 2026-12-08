# Nguồn dữ kiện, chuẩn hoá và độ phủ

Nạp file này ở đầu mỗi lượt rà soát (trước Pha 1 của `performance-review`). Nó chi tiết hoá cách nhận dữ kiện ở mọi dạng, chuẩn hoá về một hình dạng chung, ghép thực thể về đúng thứ đã sản xuất, và khai báo độ phủ — phần việc quyết định một bản chẩn đoán có đáng tin hay không.

## 1. Ba đường nhận dữ kiện

### 1.1. File xuất và bảng tính

Nhận diện nguồn bằng cột dữ liệu, không bằng tên người dùng gọi:

| Cột trông giống | Nguồn |
|---|---|
| truy vấn/trang, lượt nhấp, lượt hiển thị, CTR, vị trí | Google Search Console |
| nguồn/phương tiện/chiến dịch, phiên, sự kiện chính | Công cụ phân tích web (GA4) |
| tên quảng cáo/nhóm quảng cáo, số tiền đã chi, kết quả, CPM, CTR | Meta Ads / TikTok Ads |
| ngày, mã đơn, định danh khách, số tiền, khách mới/khách quay lại | Hệ thống đơn của sàn (Shopee/TikTok Shop) hoặc trang bán riêng |
| ngày/giờ, chiều gọi, trạng thái/kết quả, thời lượng, số gọi đến | Nhật ký điện thoại/tổng đài |
| ngày, lead, nguồn, trạng thái chốt | CRM hoặc bảng theo dõi lead |
| tiêu đề/chủ đề, người nhận, lượt nhấp, huỷ đăng ký | Báo cáo đợt gửi email/tin nhắn |

Xử lý file bị "làm bẩn" bởi bảng tính: số thập phân phẩy kiểu Việt Nam, số viết tắt ("1,2K"), ngày tháng đảo định dạng, cột bị gộp. Làm sạch xong ghi **một dòng** đã giả định gì vào ghi chú nguồn. Cột nào không diễn giải được thì loại khỏi phân tích — không đoán nghĩa của cột.

### 1.2. Ảnh chụp màn hình

Độ trung thực thấp nhất trong mọi nguồn. Kỷ luật:

- Chép **đúng** số đọc được; không nội suy. Số bị che một phần là `CHƯA RÕ`, không phải số ước lượng.
- Ghi lại khoảng ngày hiển thị trên ảnh; không thấy khoảng ngày thì hỏi (chế độ thường) hoặc đánh dấu kỳ `không rõ` (chế độ MONTHLY).
- Nói rõ một lần trong ghi chú nguồn, bằng lời thường, rằng một phần dữ kiện đến từ ảnh chụp nên độ tin cậy thấp nhất.

### 1.3. Đọc trực tiếp từ hệ thống (chỉ đọc)

Khi có quyền truy cập chỉ-đọc vào hệ thống đơn, Page, sàn hoặc công cụ phân tích: chỉ dùng thao tác đọc/báo cáo. Cửa sổ mặc định: 28 ngày gần nhất cộng 28 ngày liền trước để so sánh; chế độ MONTHLY dùng tháng lịch. Nguồn nào không truy cập được thì bỏ qua lặng lẽ trong lúc làm và khai báo **một lần** trong ghi chú độ phủ — không để sự vắng mặt của một nguồn giả dạng thành một kết quả bằng 0.

## 2. Hình dạng chuẩn hoá

Mọi dữ kiện, từ mọi đường, đổ về một hình dạng: **một hàng cho mỗi thực thể × chỉ số × kỳ**. Đây là dữ kiện làm việc — lưu vào file ghi chú của lượt rà soát trong thư mục của sản phẩm, không dán nguyên vào báo cáo.

```
| nguồn | kỳ | thực thể | ghép về | chỉ số | giá trị | cờ |
| sàn-shopee | 2026-10-01..10-31 | đơn khách mới | toàn shop | đơn/ngày | 12,4 | |
| meta-xuat-tay | 2026-10-01..10-31 | MA-H3-B-… | chiến dịch ra mắt sản phẩm mới · ô H3-B | CPA tự báo | $86 | chờ-72h |
| page | 2026-10-01..10-31 | hội thoại mới | toàn Page | tin nhắn/ngày | 8,1 | |
```

Cờ thường gặp: `CHƯA RÕ` (đọc từ ảnh chụp), `chờ-72h` (số nền tảng chưa ổn định), `kỳ-lệch` (kỳ của nguồn này không khớp kỳ chuẩn của lượt rà soát).

## 3. Ghép thực thể về thứ đã sản xuất

Đo lường chỉ có ý nghĩa khi số quay về được đúng thứ đã làm ra nó. Thứ tự ghép, cơ học, không sáng tạo:

1. **Tham số chiến dịch (UTM / mã chiến dịch)** → thư mục/tài liệu của chiến dịch đó.
2. **Mã ô test** trong tên quảng cáo/tài sản (theo quy ước đặt tên của `budget-planning`/`creative`) → đúng ô trong ma trận test.
3. **Đường dẫn URL** → tài liệu nội dung tương ứng, rồi tới cụm chủ đề sở hữu nó trong bản đồ chủ đề.
4. **Tiêu đề/chủ đề đợt gửi** → danh sách biến thể trong tài liệu của chuỗi gửi đó.
5. **Dự phòng mờ** → sổ đăng ký tài sản (assets) theo tên và độ gần ngày.

Hàng không ghép được giữ nhãn `KHÔNG GHÉP ĐƯỢC` trong phân tích; **không bao giờ ép ghép**. Tỉ lệ không ghép được trên khoảng một phần ba tổng số hàng là một phát hiện độc lập, viết bằng lời thường trong báo cáo: một phần quảng cáo không truy vết được về kế hoạch, đợt sau phải đặt tên theo quy ước trước khi chạy. Đây là lý do các skill sản xuất phải giữ kỷ luật đặt tên — đo lường là nơi kỷ luật đó được thu hoạch.

## 4. Kỷ luật kỳ

- Chỉ so các cửa sổ **giống nhau về bản chất**: cùng độ dài, cùng cấu trúc ngày trong tuần, cùng vị trí mùa vụ — hoặc ghi rõ điểm khác và hạ độ tin cậy của kết luận.
- Nguồn lệch kỳ nhau (xuất sàn 30 ngày cạnh báo cáo ads 7 ngày) thì phân tích riêng và nói rõ trong báo cáo. **Không bao giờ trộn** hai kỳ thành một con số.
- Kỳ chứa đỉnh mùa vụ (lễ, Tết, đợt sale sàn) phải được gắn cờ ngay từ bước nhận dữ kiện — nó ảnh hưởng mọi so sánh về sau (xem worksheet pause test, mục 6).

## 5. Mẫu số theo loại hình — bảng làm sạch gộp

| Loại hình | Mẫu số | Làm sạch quyết định đáp án |
|---|---|---|
| Bán online (sàn/web) | Đơn khách mới/ngày | Tách khách mới/khách quay lại theo định danh khách; bỏ đơn test, đơn huỷ, đơn hoàn trả; đơn giao thất bại rồi đặt lại chỉ đếm một lần |
| Có địa điểm, khách gọi điện | Cuộc gọi đến được nghe máy ≥30 giây trên số công khai/ngày; người gọi duy nhất/ngày; lượt bấm gọi từ hồ sơ Google/ngày | Bỏ số nội bộ/nhà cung cấp/spam; khử trùng cuộc chuyển tiếp; đổi giờ về giờ địa phương; không dùng bộ phân loại tự động khi chưa kiểm độ phủ của nó |
| Có địa điểm, khách nhắn tin (bản VN phổ biến hơn) | Hội thoại mới thật/ngày trên Page/Zalo OA; cuộc gọi nhỡ được nhắn lại trong ngày | Bỏ hội thoại spam, hội thoại nội bộ, tin tự động; một khách nhắn hai kênh trong cùng ngày vẫn là một người liên hệ khi tính "người liên hệ duy nhất" |
| Thu lead có CRM/bảng theo dõi | Lead tạo mới và deal thắng/tuần, theo trường nguồn | Khử trùng liên hệ theo số điện thoại chuẩn hoá (+84, xem worksheet); kiểm tra trường nguồn được điền cho phần lớn bản ghi trước khi chia theo nguồn — trường nguồn trống một nửa thì bảng chia nguồn là rác |
| Kênh nội dung/đăng ký | Người đăng ký/tham gia mới thật/ngày; người còn ở lại sau 7 ngày | Trừ bot/tài khoản ảo nhận diện được; lượt tham gia vì một đợt kéo chéo phải gắn cờ đợt đó, không tính vào tốc độ tăng "tự nhiên" |

Nguyên tắc chung khi làm sạch mẫu số: **mọi quyết định loại/trừ đều ghi lại kèm số lượng** (loại bao nhiêu dòng, vì lý do gì) vào ghi chú nguồn. Một mẫu số đã làm sạch mà không ai truy lại được cách làm sạch thì cũng chỉ là một con số tự báo khác.

## 6. Khai báo độ phủ

Mọi báo cáo rà soát đều kết thúc phần dữ kiện bằng một ghi chú **Nguồn và giả định** (tối đa ~10 dòng, lời thường) gồm:

- Đã lấy được nguồn nào, kỳ nào, bằng đường nào (xuất file / ảnh chụp / đọc trực tiếp).
- Nguồn nào thiếu, thiếu vì sao (không có quyền, chưa xuất, nền tảng chưa ổn định số).
- Chất lượng dữ kiện: phần nào là số cứng (hệ thống đơn), phần nào là ước lượng (số mô hình hoá, ảnh chụp).
- Giả định đã dùng khi làm sạch, mỗi giả định một dòng.
- Nếu một bài học cũ trong sổ learnings làm thay đổi cách đọc kỳ này, nêu nó ở đây — chỉ khi nó thật sự thay đổi.

Độ phủ một phần là bình thường và chấp nhận được. Độ phủ bị giấu mới là lỗi: một bản rà soát im lặng về nguồn thiếu sẽ làm người đọc tưởng kết luận dựa trên toàn bộ bức tranh.
