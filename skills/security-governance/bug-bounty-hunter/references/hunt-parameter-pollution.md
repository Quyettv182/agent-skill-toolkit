---
name: hunt-parameter-pollution
description: "HTTP Parameter Pollution (HPP — trùng lặp tham số): gửi cùng một tên tham số nhiều lần (query, body, JSON, cookie, header) để khai thác việc các lớp trong chuỗi xử lý — CDN, WAF, API gateway, backend, framework — chọn giá trị thắng khác nhau (đầu, cuối, nối chuỗi, mảng). Dùng khi bề mặt có nhiều lớp trung gian, khi gateway kiểm tra một giá trị còn backend dùng giá trị khác, hoặc khi cần đưa payload qua lớp lọc chỉ soi một bản sao của tham số. Finding chỉ đứng vững khi chênh lệch đó chạm tới quyết định bảo mật thật (phân quyền, định danh đối tượng, redirect OAuth, giá trị giao dịch)."
sources: claude-red (MIT), public_research
---

> **Ghi công:** Chắt lọc và viết lại bằng lời nhà từ skill `offensive-parameter-pollution`
> của Claude-Red (SnailSploit / Kai Aizen, https://github.com/SnailSploit/Claude-Red),
> commit ghim `6196ba74`, giấy phép MIT — xem `LICENSE-claude-red.txt` ở gốc skill. Không
> chép nguyên văn. Bảng hành vi parser và hai CVE trích dẫn của bản gốc có lỗi kỹ thuật,
> đã sửa/loại khi kiểm chứng (ghi trong hồ sơ intake) — bài học kèm theo: bảng tra cứu
> loại này luôn phải đo lại trên mục tiêu thật.

## Cổng phạm vi

Chỉ dùng bên trong phiên có hồ sơ engagement đầy đủ (Bước 0 của SKILL.md), trên tài sản
thuộc danh sách được phép. HPP tự nó không phải finding: trùng lặp tham số mà mọi lớp
xử lý nhất quán, hoặc chênh lệch không chạm quyết định bảo mật nào, là hành vi bình
thường của HTTP — nộp lên sẽ bị đóng "không áp dụng". Finding là *hệ quả* của chênh
lệch (vượt phân quyền, IDOR qua gateway, redirect OAuth bị lái, lọc bị bỏ qua để chạm
lớp injection phía sau), và báo cáo phải chỉ rõ lớp nào chọn giá trị nào.

## Cơ chế: ai thắng khi tham số trùng tên

Khi cùng một tên tham số xuất hiện nhiều lần, mỗi công nghệ chọn một cách. Bảng dưới là
xu hướng mặc định đã sửa đúng — nhưng phiên bản, cấu hình và middleware đổi được hành
vi, nên bảng chỉ để đặt giả thuyết, kết luận phải đo trên mục tiêu:

| Stack | Mặc định khi trùng tên |
|---|---|
| PHP/Apache | Giá trị **cuối** thắng |
| JSP/Tomcat, Servlet | `getParameter` lấy giá trị **đầu** |
| ASP.NET/IIS | **Nối bằng dấu phẩy** (`a,b`) khi đọc qua `Request.QueryString`/`Form` |
| Perl CGI.pm | Ngữ cảnh scalar lấy **đầu**; ngữ cảnh list lấy tất cả |
| Python/Flask (Werkzeug) | `request.args.get` lấy **đầu**; `getlist` lấy tất cả (MultiDict) |
| Node Express | Cả `querystring` lẫn `qs` đều gom thành **mảng** khi trùng tên không ngoặc; `qs` còn hiểu cú pháp ngoặc `a[b]=1`, `a[]=1` |
| Spring MVC/Boot | Binder thường gom thành **list** nếu trường đích là collection; trường scalar lấy giá trị đầu hoặc lỗi tuỳ cấu hình |
| JSON trùng key | Hầu hết parser lấy **cuối**; một số gateway/WAF từ chối hoặc lấy đầu — chênh lệch nằm ở đó |
| Cookie trùng tên | Trình duyệt gửi cả hai; server/proxy chọn đầu/cuối/nối tuỳ stack — đo riêng |

Điểm săn thật không nằm ở bảng này mà ở **chuỗi lớp**: CDN → WAF → API gateway → backend
→ framework. Chỉ cần một lớp kiểm tra giá trị A trong khi lớp quyết định dùng giá trị B
là có cửa. Bề mặt nhiều lớp (gateway + microservice, WAF + origin khác stack, BFF +
API nội bộ) đáng đo trước bề mặt một lớp.

## Phương pháp đo (làm trước mọi thử khai thác)

1. **Baseline:** request lành tính một tham số, ghi thân response làm mốc (quy tắc
   body-diff). Chọn tham số mà giá trị của nó *quan sát được* trong response (tìm kiếm,
   lọc, định danh đối tượng của chính tài khoản test) để biết giá trị nào đã thắng.
2. **Trùng tên hai giá trị phân biệt được:** `?param=AAA&param=BBB` với hai marker ngẫu
   nhiên dài, không trùng nội dung trang. Đọc thân response: marker nào xuất hiện, cả
   hai nối phẩy, hay lỗi mảng — đó là hành vi của lớp quyết định.
3. **Đảo thứ tự:** `?param=BBB&param=AAA`. Nếu kết quả đổi theo thứ tự thì lớp quyết
   định chọn đầu hoặc cuối; nếu không đổi thì nó nối/gom hoặc một lớp trung gian đã
   chuẩn hoá mất một bản sao.
4. **Tách lớp kiểm tra khỏi lớp quyết định:** đặt giá trị lành tính ở vị trí lớp lọc
   thường soi (thường là bản đầu) và giá trị thử ở vị trí còn lại, rồi đảo ngược. Chỉ
   khi một chiều bị chặn còn chiều kia qua và chạm backend mới có chênh lệch khai thác
   được — ghi cặp request/response làm bằng chứng.
5. **Mở rộng nguồn tham số:** cùng tên xuất hiện ở query + body (hybrid), cookie trùng
   tên, header trùng tên, JSON trùng key. Nhiều framework có thứ tự ưu tiên nguồn
   (ví dụ body thắng query) khác với thứ tự gateway/WAF soi.

Mỗi phép đo ghi lại: tham số, hai giá trị, thứ tự, kết quả quan sát ở thân response.
Đó là bản đồ "ai thắng" của mục tiêu — tài sản của phiên, dùng lại cho mọi lớp khác.

## Bề mặt và biến thể đáng thử

- **Query/body trùng tên** — dạng gốc, đo theo phương pháp trên.
- **Hybrid query + body:** `POST /path?role=user` với body `role=admin` (và đảo lại).
  Cửa khi lớp phân quyền đọc một nguồn, logic nghiệp vụ đọc nguồn kia.
- **JSON trùng key:** `{"id":"123","id":"456"}`. Cửa khi gateway validate theo schema
  bằng parser lấy đầu/từ chối, backend lấy cuối — hoặc ngược lại. Kèm biến thể khác
  kiểu: `{"id":123,"id":"456"}` khi một lớp ép kiểu còn lớp kia không.
- **Cookie/header trùng tên:** `Cookie: session=A; session=B`, hai dòng `X-Role`. Cửa
  khi proxy chuẩn hoá một kiểu, app đọc kiểu khác. Header `Transfer-Encoding` trùng
  lặp thuộc họ request smuggling — chuyển sang `hunt-http-smuggling.md`, không xử ở đây.
- **Ký hiệu mảng:** `param[]=a&param[]=b`, `param[0]=a&param[1]=b`, trộn
  `param=a&param[]=b`. Cửa khi một lớp thấy scalar (qua kiểm tra) còn lớp kia thấy mảng
  (đi vào nhánh xử lý khác, lỗi ép kiểu, hoặc vòng lặp qua từng phần tử gồm phần tử
  độc). Đặc biệt đáng thử ở stack PHP (mong ngoặc) đứng sau gateway Node/Java (không
  mong ngoặc) và ngược lại.
- **Che tên tham số (cloaking):** `par%61m` (mã hoá một ký tự trong tên), `PARAM` khác
  hoa/thường, double-encode `par%2561m`. Chỉ có cửa khi một lớp giải mã/chuẩn hoá tên
  còn lớp kia so khớp nguyên văn. Ký tự đồng hình unicode (α Hy Lạp thay a) gần như
  không bao giờ được backend chuẩn hoá thành tên gốc — xác suất rất thấp, thử một lượt
  rồi bỏ. Null byte trong tên (`param%00`) là di sản stack cũ, tương tự.
- **GraphQL:** alias hàng loạt (`a: user(id:1) b: user(id:2)…`) và batch mutation là
  lạm dụng batching/rate-limit, không phải HPP — thuộc `hunt-graphql.md`. Lưu ý sửa
  lỗi bản gốc: khai báo trùng biến `query ($id: Int!, $id: Int!)` là GraphQL không hợp
  lệ, server đúng chuẩn sẽ từ chối; trùng key trong object `variables` dạng JSON thì
  quay về quy tắc JSON trùng key ở trên.

## Hệ quả khai thác được (kèm điều kiện để từng dạng đứng vững)

- **Gateway kiểm tra đầu, backend dùng cuối (hoặc ngược lại) → IDOR/vượt phân quyền:**
  `/api/user?id=<của mình>&id=<của tài khoản test thứ hai>`. Điều kiện: hai lớp thật
  sự chọn khác nhau — chứng minh bằng dữ liệu của tài khoản test thứ hai xuất hiện,
  không suy từ mã trạng thái. Đây là dạng HPP có giá trị bounty cao nhất hiện nay vì
  kiến trúc gateway + microservice phổ biến.
- **WAF soi một bản, backend xử lý bản kia → đưa payload injection qua lọc:** điều kiện
  như mục đo bước 4; finding chính thuộc lớp injection phía sau (`hunt-waf-bypass.md`
  giữ kỷ luật kết luận cho phần vượt lọc).
- **OAuth `redirect_uri` trùng lặp:** authorization server validate một bản, bước cấp
  code/token dùng bản kia → lái redirect. Điều kiện: cả hai bản đều tới được logic xử
  lý; nhiều IdP hiện đại từ chối thẳng tham số trùng — kết quả từ chối cũng là độ phủ,
  ghi lại. Chi tiết luồng ở `hunt-oauth.md`.
- **Giá/số lượng trùng lặp ở checkout:** chỉ là finding khi server *tin* giá từ client
  ở một trong hai bản sao — gốc lỗi khi đó là logic nghiệp vụ (`hunt-business-logic.md`),
  HPP chỉ là cách đưa giá trị qua lớp kiểm tra. Nếu server tự tính giá thì trùng lặp
  vô hại.
- **Token CSRF trùng lặp:** chỉ có cửa khi lớp validate token và lớp thực thi đọc hai
  bản sao khác nhau; validate nghiêm trên bất kỳ bản nào cũng đủ chặn. Đừng mặc định
  đây là bypass — đo trước, và phần lớn trường hợp sẽ âm.
- **Tham số chia sẻ mạng xã hội (`u`, `url`, `text`):** trùng lặp lái nội dung chia sẻ
  về URL khác — hệ quả thấp, thường xếp cùng họ open redirect (`hunt-open-redirect.md`);
  chỉ đáng nộp khi chương trình tính hạng mục đó.

Hai CVE bản gốc trích làm "trường hợp HPP thật" đã bị loại khi kiểm chứng: CVE-2021-41773
là path traversal của Apache qua đoạn đường dẫn mã hoá, CVE-2018-8033 là deserialization
XML-RPC của Apache OFBiz — cả hai không phải parameter pollution. Không trích chúng
trong báo cáo.

## Kỷ luật kết luận và khuyến nghị sửa (cho phần Recommendation của báo cáo)

- Bằng chứng tối thiểu: baseline một tham số, request trùng tên cho thấy lớp quyết định
  dùng giá trị thứ hai, và hệ quả bảo mật quan sát được ở thân response (dữ liệu tài
  khoản test kia, payload chạm backend). Thiếu mảnh thứ ba thì chưa có finding.
- Nêu rõ trong báo cáo: lớp nào chọn giá trị nào, đo bằng cách nào — triager tái hiện
  được chênh lệch thì finding đứng vững; chỉ nói "gửi trùng tham số thấy khác" thì không.
- Khuyến nghị sửa chuẩn để đề xuất: từ chối hoặc chuẩn hoá tham số trùng tên ngay tại
  biên (CDN/gateway) và ghi log; một parser duy nhất cho mọi lớp; schema validation từ
  chối key JSON trùng và trường ngoài khai báo; giới hạn alias/batch cho GraphQL. Đây là
  phần làm báo cáo có giá trị với hãng, không chỉ là PoC.
