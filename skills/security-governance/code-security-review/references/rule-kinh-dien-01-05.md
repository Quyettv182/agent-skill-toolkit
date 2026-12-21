# Rule 01–05 — secret, SQLi, XSS, IDOR, slopsquatting

> Chi tiết đầy đủ của các rule dưới đây; `rule-kinh-dien.md` giữ bản rút gọn quyết định được của mọi rule. Đọc file này khi cần dấu hiệu nhận biết đầy đủ theo ngôn ngữ, ví dụ mẫu lỗi/dạng an toàn, và các trường hợp biên của các rule dưới đây. Kỷ luật chung, thuật ngữ L1–L4 và mức nghiêm trọng nằm ở `rule-kinh-dien.md`.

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
