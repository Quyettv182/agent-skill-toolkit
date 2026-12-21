---
name: hunt-waf-bypass
description: "Vượt WAF (Web Application Firewall — tường lửa ứng dụng web) trong phiên săn: nhận diện WAF theo vendor qua cookie/header/trang chặn, rồi đưa payload của lớp lỗ hổng thật (SQLi, XSS…) qua lớp lọc bằng biến thể cú pháp/mã hoá/giao thức. Nguyên tắc nhà: bypass WAF tự nó không phải finding — chỉ có giá trị khi chain tới lỗ hổng thật phía sau và chứng minh được tác động. Dùng khi payload chuẩn bị WAF chặn (403/trang challenge) nhưng bề mặt phía sau vẫn đáng test, hoặc khi nghi ngờ chênh lệch parser giữa WAF và backend."
sources: claude-red (MIT), public_research
---

> **Ghi công:** Chắt lọc và viết lại bằng lời nhà từ skill `offensive-waf-bypass` của
> Claude-Red (SnailSploit / Kai Aizen, https://github.com/SnailSploit/Claude-Red), commit
> ghim `6196ba74`, giấy phép MIT — xem `LICENSE-claude-red.txt` ở gốc skill. Không chép
> nguyên văn; phần tradecraft scraping/bot-evasion của bản gốc (IP dân cư, trình duyệt
> headless tàng hình, dịch vụ giải CAPTCHA, giả vân tay trình duyệt/TLS, mô phỏng hành vi
> người) bị loại theo ranh giới nhà. Vài ví dụ kỹ thuật của bản gốc đã được sửa khi kiểm
> chứng (ghi trong hồ sơ intake).

## Cổng phạm vi (đọc trước khi dùng bất kỳ kỹ thuật nào dưới đây)

Mọi kỹ thuật trong file này chỉ dùng **bên trong một phiên có hồ sơ engagement đầy đủ
(Bước 0 của SKILL.md)** và trên tài sản thuộc danh sách được phép của phiên đó. Ba ranh
giới cứng riêng cho lớp này:

1. **Bypass không phải finding.** Vượt qua WAF mà không chạm được lỗ hổng thật phía sau
   (injection, IDOR, logic…) thì không có gì để nộp — hầu hết chương trình đóng dạng này
   là "không áp dụng". Mục tiêu của lớp này là *đưa payload của lớp khác tới được backend*,
   rồi finding thuộc về lớp đó, kèm ghi chú WAF đã bị vượt bằng cách nào.
2. **Origin trực tiếp chỉ khi origin nằm trong scope.** Tìm IP thật của máy chủ gốc sau
   CDN/WAF rồi gọi thẳng là test một tài sản khác với tài sản được liệt kê. Origin không
   có tên trong danh sách được phép → dừng, kể cả khi tìm thấy dễ. Nếu chương trình ghi
   rõ cấm vượt CDN/WAF thì toàn bộ file này không áp dụng cho phiên đó.
3. **Không tấn công hạ tầng lọc.** Kỹ thuật quá tải bộ đệm kiểm tra (nhồi tham số khổng
   lồ để WAF bỏ qua phần đuôi — "8k bypass"), ép WAF timeout, hay phân mảnh gói tin để
   làm lệch tái lắp ráp đều kề cận DoS và thường bị policy cấm tường minh. Không dùng.
   Tương tự: không giải CAPTCHA bằng dịch vụ, không xoay IP để né rate-limit — rate-limit
   của chương trình phải tôn trọng kể cả khi chương trình không ghi rõ (nguyên tắc nền 4).

## Nhận diện WAF đang đứng trước mục tiêu

Biết vendor nào đang lọc thì mới chọn biến thể đúng họ parser của nó. Tín hiệu thụ động
(đọc từ response bình thường, không cần gửi payload):

| Vendor | Dấu hiệu thường gặp |
|---|---|
| Cloudflare | Cookie `__cf_bm`, `cf_clearance`; đường dẫn `/cdn-cgi/`; trang challenge JS; object `_cf_chl_opt` trong trang |
| Imperva/Incapsula | Header `X-CDN: Incapsula`; cookie `visid_incap_*`, `incap_ses_*` |
| Sucuri | Header `X-Sucuri-ID`, `X-Sucuri-Cache` |
| Akamai | Header `Server: AkamaiGHost`; cookie `_abck`, `bm_sz` |
| Fastly | Header `X-Served-By`, `X-Cache` kèm mã POP; Next-Gen WAF có `fastly-debug-*` khi bật debug |
| ModSecurity / Coraza | Trang chặn mặc định của rule set (OWASP CRS: mã lỗi 403 kèm ID rule khi lộ), header `Server` của Apache/Nginx phía sau |
| AWS WAF | Trang chặn mặc định dạng JSON/text của AWS; **lưu ý:** cookie `AWSALB`/`AWSALBCORS` là cookie dính phiên của load balancer, không phải dấu hiệu của AWS WAF |

Hai mô hình lọc quyết định cách vượt: **mô hình âm** (blacklist chữ ký — chặn mẫu đã
biết; biến thể cú pháp/mã hoá có cửa) và **mô hình dương** (allowlist — chỉ cho qua mẫu
đã khai; biến thể payload gần như vô ích, cửa nằm ở chênh lệch parser hoặc bề mặt chưa
được khai trong allowlist, ví dụ endpoint API mới, GraphQL, WebSocket).

Xác nhận WAF thật sự đang chặn (không phải backend tự trả 403): gửi baseline lành tính
rồi cùng request kèm một chuỗi mẫu vô hại kiểu chữ ký (ví dụ `?q=<script>`) và so sánh
thân response — trang chặn/challenge của vendor, mã lỗi riêng, hoặc header thay đổi là
bằng chứng lớp lọc đã can thiệp. Ghi lại cặp request/response này: nó là baseline cho
mọi khẳng định "đã vượt" sau đó, và khẳng định vượt phải dựa trên hiệu số thân so với
baseline (quy tắc body-diff của SKILL.md), không dựa trên mã trạng thái.

## Vượt ở tầng payload — SQLi

Chỉ áp dụng khi đã có đầu mối injection thật (xem `hunt-sqli.md`); các biến thể dưới đây
là cách viết lại cùng một payload cho qua chữ ký, theo thứ tự thử từ rẻ tới đắt:

- **Hoa/thường và khoảng trắng thay thế:** `SeLeCt`, tab/newline/`/**/` thay dấu cách
  (`UNION/**/SELECT`). Lưu ý sửa lỗi kinh điển: chèn comment *giữa* từ khoá
  (`UN/**/ION`) biến nó thành hai token riêng trong MySQL, không còn là `UNION` — comment
  chỉ thay được khoảng trắng, không nối được từ khoá bị cắt.
- **Mã hoá từng lớp:** URL-encode một phần hoặc toàn bộ từ khoá; double-encode
  (`%252f`) khi nghi ngờ backend giải mã hai lần mà WAF giải một lần — và ngược lại,
  nếu WAF giải hai lần còn backend một lần thì payload tới backend vẫn còn mã hoá, vô
  dụng. Xác định số lớp giải mã của từng phía bằng marker trước khi kết luận.
- **Biểu diễn thay thế:** số `1` → `1-0`, `CHAR(49)`; chuỗi nối theo dialect
  (MySQL `CONCAT('a','b')`, Oracle `'a'||'b'`, MSSQL `'a'+'b'`). Hex literal
  (`0x53454C...`) chỉ thay được *chuỗi* trong MySQL, không thay được từ khoá.
- **Cú pháp JSON trong SQL** (nghiên cứu Team82, 2022): parser WAF đời cũ không nhận
  diện biểu thức JSON nên cho qua, ví dụ MySQL `' OR JSON_EXTRACT('{"a":1}','$.a')=1-- -`.
  Các vendor lớn đã vá từ 2022 — chỉ còn cửa với rule set cũ/tự chế; thử một lần, không
  đào sâu. (CVE-2023-50969 là chuyện khác: header `Content-Encoding` trùng lặp làm
  Imperva bỏ qua kiểm tra — thuộc nhóm chênh lệch parser ở mục giao thức dưới đây.)
- **Tamper script của sqlmap** là cơ chế đóng gói sẵn các biến thể trên; dùng khi chương
  trình cho phép automation và trong giới hạn rate-limit. Tự viết biến thể tay vẫn rẻ hơn
  cho việc xác nhận một đầu mối cụ thể.

## Vượt ở tầng payload — XSS

Nguyên tắc như SQLi: lớp này chỉ đưa payload của `hunt-xss.md` qua lọc; finding là XSS.
Biến thể đáng thử khi chữ ký chặn mẫu chuẩn:

- **Đổi thẻ/event:** `<svg onload=...>`, `<details open ontoggle=...>`, `<body onload=...>`
  thay cho `<script>`/`<img onerror>` đã bị chặn chữ ký.
- **Che tên hàm:** `window['al'+'ert'](1)`, `setTimeout('al'+'ert(1)')`; trong ngữ cảnh
  JavaScript thuần, escape unicode trong định danh (`al\u0065rt`) là hợp lệ theo đặc tả
  ECMAScript — nhưng chỉ trong ngữ cảnh JS, không có tác dụng ở ngữ cảnh HTML.
- **Mutation XSS (mXSS):** khi phía sau có sanitizer tự chế, chênh lệch cách trình duyệt
  parse lại HTML đã "làm sạch" (điển hình quanh `<noscript>`, foreign content như
  SVG/MathML) có thể hồi sinh payload. Đây là lỗi của sanitizer, không phải của WAF —
  ghi finding theo lớp XSS kèm điều kiện sanitizer cụ thể.
- **CSP không phải WAF:** nếu payload qua được nhưng CSP chặn thực thi, cửa nằm ở gadget
  trên origin được allowlist (endpoint JSONP, DOM clobbering) — thuộc `hunt-xss.md`/
  `hunt-dom.md`, không đào ở đây. Hai mẫu hay bị trích sai: `background-image:
  url('javascript:...')` không thực thi ở trình duyệt hiện đại; `data:text/html` bị chặn
  điều hướng cấp cao nhất ở Chrome hiện đại — đừng tốn phiên vào chúng.

## Chênh lệch parser ở tầng giao thức

Nhóm này khai thác việc WAF và backend *hiểu request khác nhau*, không phải che payload:

- **Header trùng lặp:** gửi hai header cùng tên với giá trị khác nhau
  (`Content-Encoding`, `X-Forwarded-For`, header tuỳ biến của app) và quan sát phía nào
  thắng ở backend so với phía WAF kiểm tra. Cùng họ với parameter pollution — xem
  `hunt-parameter-pollution.md` cho phương pháp đo "ai thắng" theo từng lớp.
- **Header tin cậy giả mạo:** app sau reverse proxy cấu hình sai thường tin
  `X-Forwarded-For`/`X-Forwarded-Host`/`X-Real-IP`/`Forwarded`. Tác động thật khi tin:
  vượt kiểm tra IP nội bộ, đầu độc link đặt lại mật khẩu (thuộc `hunt-host-header.md`/
  `hunt-forgot-password.md`). Sửa một khẳng định sai hay gặp: giả `X-Forwarded-For`
  thành IP metadata đám mây **không** tự nó tạo SSRF — chỉ thành SSRF khi app dùng giá
  trị header đó làm URL đích để gọi ra.
- **Method và khoảng trắng lạ:** method viết thường/hỗn hợp (`gEt`), tab trước method —
  một số stack cũ (Apache/IIS đời cũ) xử lý khác WAF. Xác suất thấp trên stack hiện đại;
  thử rẻ một lượt rồi bỏ.
- **HTTP/2 `:authority` lệch SNI:** HTTP/2 thay `Host` bằng pseudo-header `:authority`;
  WAF/proxy parse HTTP/2 không kỹ có thể không đối chiếu `:authority` với SNI của TLS.
  Chỉ có ý nghĩa khi chương trình cho phép test nhiều host ảo trên cùng hạ tầng và cả
  hai host đều trong scope; ngoài điều kiện đó là test tài sản ngoài danh sách.
- **HTTP/3/QUIC:** nếu origin quảng bá HTTP/3 qua `Alt-Svc` mà lớp lọc chỉ kiểm tra sâu
  HTTP/1.1–2, cùng payload qua HTTP/3 có thể không bị soi. Kiểm chứng bằng cặp
  baseline/payload như mọi khẳng định vượt khác; nhiều CDN hiện đại đã kiểm tra cả QUIC
  nên đừng mặc định có cửa.

## Kỷ luật kết luận cho lớp này

- Mỗi khẳng định "đã vượt" cần ba mảnh bằng chứng: baseline lành tính, request bị chặn,
  request biến thể tới được backend (hiệu số thân chứng minh backend đã xử lý, ví dụ
  marker phản chiếu hoặc lỗi SQL của backend thay vì trang chặn của WAF).
- Biến thể thành công một lần chưa phải kết luận: gửi lại để loại trừ WAF học theo phiên
  (một số WAF nới lỏng sau challenge thành công) và ghi rõ biến thể nào, ở tham số nào.
- Khi nộp, finding chính là lỗ hổng phía sau; phần WAF viết thành điều kiện tiên quyết
  trong bước tái hiện, kèm cặp request bị chặn/được qua. Nếu chương trình có hạng mục
  riêng cho bypass kiểm soát bảo mật thì nộp theo hạng mục đó, không thổi phồng mức độ
  của lỗ hổng phía sau.
- Kết quả âm cũng ghi chép: vendor nào, biến thể nào đã thử, bị chặn ở đâu — đó là độ
  phủ của phiên và là dữ kiện cho phiên sau trên cùng chương trình.
