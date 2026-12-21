# Rule 11–15 — CSRF, access control, password hashing, JWT, CORS

> Chi tiết đầy đủ của các rule dưới đây; `rule-kinh-dien.md` giữ bản rút gọn quyết định được của mọi rule. Đọc file này khi cần dấu hiệu nhận biết đầy đủ theo ngôn ngữ, ví dụ mẫu lỗi/dạng an toàn, và các trường hợp biên của các rule dưới đây. Kỷ luật chung, thuật ngữ L1–L4 và mức nghiêm trọng nằm ở `rule-kinh-dien.md`.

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
