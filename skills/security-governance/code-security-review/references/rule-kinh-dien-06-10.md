# Rule 06–10 — brute-force, mass assignment, deserialization, SSRF, path traversal

> Chi tiết đầy đủ của các rule dưới đây; `rule-kinh-dien.md` giữ bản rút gọn quyết định được của mọi rule. Đọc file này khi cần dấu hiệu nhận biết đầy đủ theo ngôn ngữ, ví dụ mẫu lỗi/dạng an toàn, và các trường hợp biên của các rule dưới đây. Kỷ luật chung, thuật ngữ L1–L4 và mức nghiêm trọng nằm ở `rule-kinh-dien.md`.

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
