# Dữ liệu cấu trúc và thực thể doanh nghiệp

> **Credits:** rút từ `references/schema-and-entity.md` của skill `site-audit`, boringmarketer/boring-marketing-skills · MIT

Nạp file này trước khi đề xuất bất kỳ markup nào, và khi một finding chạm dữ liệu cấu trúc, tên doanh nghiệp, hay số điện thoại. Phán đoán nền: markup chỉ giúp ở nơi trang đã nói điều đó, và một doanh nghiệp tự mô tả mình giống hệt nhau ở mọi nơi thì dễ được công cụ tìm kiếm và câu trả lời AI nhận diện đúng hơn.

## Loại markup nào đáng đề xuất

Chỉ đề xuất một loại khi nội dung trang đỡ được nó. Markup khẳng định điều trang không hiển thị thì tệ hơn không có.

| Loại | Đề xuất khi | Bỏ qua khi |
|---|---|---|
| Organization, hoặc LocalBusiness và các loại con của nó (Store, Restaurant, Dentist, Plumber, LegalService…) | Luôn luôn, một lần, trên trang chủ (và trang liên hệ với doanh nghiệp địa phương) | Không bao giờ bỏ qua; đây là khối duy nhất đáng thêm ở mọi nơi nó thiếu |
| WebSite | Trang chủ; nó đặt tên cho site | Hiếm khi quan trọng tự thân |
| BreadcrumbList | Site có đường dẫn điều hướng (breadcrumb) thật hiển thị trên trang | Không có vệt breadcrumb nhìn thấy được |
| Article / BlogPosting | Trang biên tập có tiêu đề, ngày và tác giả | Trang dịch vụ và sản phẩm |
| Product kèm Offer | Trang bán một sản phẩm với giá hiển thị | Trang danh mục, trang dịch vụ không có giá cố định |
| Service | Trang dịch vụ nêu tên dịch vụ, khu vực và nhà cung cấp | Dùng thay cho nội dung trang thật |
| FAQPage | Câu hỏi và trả lời hiển thị ngay trên trang đó | Câu hỏi bị ẩn khỏi khách, hoặc viết chỉ để cho markup. Kết quả giàu FAQ đã bị gỡ, nên giá trị của nó là cấu trúc hỏi–đáp sạch, không phải một tính năng tìm kiếm |
| Event, Recipe, VideoObject, JobPosting | Trang chính là thứ đó | Mọi trường hợp còn lại |
| HowTo | Đừng thêm | Kết quả giàu đã kết thúc năm 2023; markup sẵn có cứ để yên trừ khi nó hỏng |
| AggregateRating / Review về chính doanh nghiệp | Đừng thêm | Google không hiện sao cho review doanh nghiệp tự đăng về mình, và một điểm số cố định không bao giờ đổi trông như giả |

Ưu tiên sửa cái đang có hơn thêm cái mới. Trang có JSON-LD hỏng thì không nhận được gì từ nó; sửa cú pháp trước mọi thứ (Google Rich Results Test và Schema Markup Validator đều chỉ được dòng gây lỗi).

## Khối khai báo doanh nghiệp

Khối trên trang chủ nêu tên doanh nghiệp một lần, đúng cách nó được nêu ở mọi nơi khác. Chỉ điền từ sự kiện chủ site xác nhận hoặc site và Google Business Profile đã hiển thị. Không bao giờ bịa hồ sơ, năm thành lập hay địa chỉ.

```json
{
  "@context": "https://schema.org",
  "@type": "Store",
  "name": "<tên doanh nghiệp chính xác, như trên Google Business Profile>",
  "url": "https://<domain>/",
  "logo": "https://<domain>/<file logo>",
  "telephone": "<số điện thoại chính, dạng +84…>",
  "address": {"@type": "PostalAddress", "streetAddress": "<số nhà, đường>", "addressLocality": "<quận/huyện hoặc thành phố>", "addressRegion": "<tỉnh/thành phố>", "addressCountry": "VN"},
  "areaServed": ["<khu vực phục vụ>", "<khu vực phục vụ>"],
  "sameAs": ["<URL Google Business Profile>", "<Facebook Page>", "<Zalo OA nếu có>", "<hồ sơ thật khác>"]
}
```

Doanh nghiệp phục vụ theo khu vực mà không tiếp khách tại địa chỉ (thợ sửa chữa, giao hàng) có thể bỏ phần đường cụ thể và giữ quận/huyện, thành phố. Doanh nghiệp phần mềm/trực tuyến dùng Organization và bỏ địa chỉ. Với doanh nghiệp VN, `sameAs` thực tế nhất là Google Business Profile, Facebook Page và Zalo Official Account — chỉ liệt kê hồ sơ *đang tồn tại thật* của chính doanh nghiệp.

## Nhất quán thực thể

Công cụ tìm kiếm và câu trả lời AI quyết định một cái tên chỉ doanh nghiệp nào từ những nơi nó xuất hiện. Audit chỉ gắn cờ được những lệch lạc nhìn thấy trên site; danh sách sửa nên yêu cầu chủ site kiểm tra phần còn lại.

- **Một tên.** Cùng một cách viết trong thẻ title, markup doanh nghiệp, footer, Google Business Profile và các danh bạ. "Sổ Tay Hoa Giấy" ở nơi này và "Sổ Tay Hoa Giấy Long Biên" ở nơi khác, nếu không phải chủ đích phân biệt cơ sở, sẽ đọc thành hai doanh nghiệp khác nhau với máy.
- **Một số điện thoại chính.** Audit liệt kê mọi số tìm thấy trong liên kết chạm-để-gọi và trong markup. Nhiều số có thể là cố ý (số theo dõi cuộc gọi, các cơ sở khác nhau) — hỏi trước khi gọi là lỗi. Số trong markup phải khớp Google Business Profile.
- **sameAs chỉ trỏ hồ sơ thật.** Liệt kê Google Business Profile, các trang mạng xã hội và danh bạ của chính doanh nghiệp đang tồn tại hôm nay. Một sameAs trỏ tới hồ sơ không tồn tại, hoặc của người khác, là cách duy nhất markup này gây hại thật.
- **Trùng tên.** Khi doanh nghiệp trùng tên với một công ty khác hoặc một từ thông dụng, markup nhất quán và một trang Giới thiệu nói rõ doanh nghiệp làm gì, ở đâu, từ bao giờ, quan trọng hơn bình thường. Việc kiểm tra câu trả lời AI phân giải cái tên đó thế nào là việc của `ai-search`.
