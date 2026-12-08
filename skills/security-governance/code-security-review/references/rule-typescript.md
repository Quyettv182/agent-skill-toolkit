# Overlay TypeScript/JavaScript — 10 rule chuyên sâu

> **Credits:** tanviet12/vbsec — rules/languages/typescript của skill vbs-scan-security (biến thể canonical) · MIT

File này là lớp chuyên sâu (overlay) cho code TypeScript/JavaScript: mỗi mục *đè* lên rule generic cùng mã trong `rule-kinh-dien.md` — phần ý định/kỷ luật chung nằm ở file đó, file này chỉ giữ phần riêng của hệ sinh thái Node (ORM, framework, thư viện) và các mẫu tìm kiếm/cách kiểm chứng đặc thù. Khi quét code TS/JS, đọc cả hai.

**Thuật ngữ (giải thích lần đầu trong file này):** **L1** = dữ liệu người dùng gửi trực tiếp qua HTTP (body/query/param/cookie/header) — nguồn vào theo framework: Express/Fastify là `req.body`, `req.query`, `req.params`; Next.js Pages API giống Express, App Router là `request.json()`, `searchParams`, `params`; NestJS là các decorator `@Body()`, `@Query()`, `@Param()`. **L2** = dữ liệu đọc từ DB rồi dùng lại (có thể do người dùng ghi trước đó). **L3** = biến môi trường/cấu hình. **L4** = hằng số trong code. **Finding** = phát hiện lỗi có đường khai thác cụ thể; chưa có đường khai thác thì chỉ là hardening note (gợi ý phòng thủ).

---

## Rule 02 — SQL-INJECTION (TS) — Tiêm nhiễm qua ORM và NoSQL

- **Mã gốc:** 02-SQL-INJECTION (overlay TypeScript).
- **Ý định:** Hệ Node có nhiều lớp truy vấn (Sequelize, Prisma, TypeORM, Knex, Mongoose), mỗi lớp có một cửa "raw" dùng sai là tiêm nhiễm; bẫy phổ biến nhất là template literal `` `SELECT ... ${input}` `` — trông như tham số hoá nhưng thực chất vẫn là nối chuỗi. Riêng Mongoose còn có tiêm nhiễm NoSQL: toán tử truy vấn (`$ne`, `$where`) chui qua body JSON.
- **Mức nghiêm trọng mặc định:** CRITICAL khi L1 chảy vào các cửa raw không binding, hoặc vào `$where`/filter Mongoose; endpoint công khai càng nặng. Hạ HIGH khi: đầu vào là L3, tên cột/`ORDER BY` đã qua whitelist regex chặt, endpoint chỉ admin có guard rõ, hoặc Mongoose đã ép kiểu (`String(input)`) + schema strict trước khi query.
- **Dấu hiệu nhận biết:**
  - Sequelize: `sequelize.query(\`...${`, `sequelize.query("..." + ...)` không kèm `replacements`/`bind`.
  - Prisma: `$queryRawUnsafe(`, `$executeRawUnsafe(` với input; `$queryRaw` dạng tagged template là an toàn *chỉ khi* biến được Prisma tự bind (không tự nối chuỗi trước).
  - TypeORM: `repo.query("..." + ...)`, `createQueryBuilder().where("..." + ...)`.
  - Mongoose: `$where: '...' + input` hoặc template; `.find({ field: req.body.field })` / `.findOne(req.body)` — body chứa `{"$ne": null}` sẽ khớp bản ghi đầu tiên (bypass đăng nhập kinh điển).
  - Knex: `knex.raw("..." + ...)`, `.whereRaw("..." + ...)`.
- **Kiểm chứng đường khai thác:**
  1. Grep các sink: `\.query\(`, `\$queryRaw`, `\$queryRawUnsafe`, `\.raw\(`, `\$where`, `\.execute\(`.
  2. Truy biến vào sink theo nguồn L1 theo framework (xem phần thuật ngữ ở đầu file).
  3. Kiểm cơ chế binding tương ứng từng ORM: Sequelize có `replacements`/`bind` không; Prisma có dùng tagged template đúng cách không; Mongoose có ép kiểu nguyên thuỷ trước khi đưa vào filter không.
  4. Với ORDER BY/tên cột: chỉ chấp nhận khi qua whitelist danh sách cố định.
- **Ví dụ mẫu lỗi:**

```typescript
// Sequelize — template literal vẫn là nối chuỗi
app.get('/users/:id', async (req, res) => {
  const [users] = await sequelize.query(
    `SELECT * FROM users WHERE id = ${req.params.id}`  // L1
  );
});
```

```typescript
// Mongoose — tiêm toán tử: body {"email":{"$ne":null},"password":{"$ne":null}}
const user = await User.findOne({ email: req.body.email, password: req.body.password });
```

- **Dạng an toàn:** Sequelize `replacements: { id }`; Prisma typed API hoặc `$queryRaw` tagged template; TypeORM QueryBuilder với tham số đặt tên (`where('u.name = :name', { name })`); Knex `.where('col', val)` hoặc `whereRaw('id = ?', [id])`; Mongoose ép `String(input)` và lọc khoá bắt đầu bằng `$` khỏi body.
- **Xử lý gợi ý:** ưu tiên API typed của ORM; cấm `$queryRawUnsafe`/`$where` với dữ liệu người dùng; tài khoản DB quyền tối thiểu.

## Rule 03 — XSS (TS) — Các "cửa thoát" render HTML thô của framework

- **Mã gốc:** 03-XSS (overlay TypeScript).
- **Ý định:** React/Vue/Angular mặc định tự escape khi hiển thị text, nhưng mỗi framework có một cửa thoát để chèn HTML thô — và đó là nơi code sinh nhanh hay đụng vào. Phía backend Node cũng dính khi tự ghép chuỗi HTML hoặc dùng cú pháp template không escape.
- **Mức nghiêm trọng mặc định:** HIGH; lên mức cao nhất khi dữ liệu vào sink là L1 (nhất là stored — lưu DB rồi hiển thị cho người khác). Hạ MEDIUM khi HTML đã qua DOMPurify với cấu hình mặc định, nội dung do admin tạo trong trình soạn thảo (vẫn cảnh báo), hoặc sink chỉ render HTML tĩnh từ hằng số/thư viện markdown tin cậy.
- **Dấu hiệu nhận biết:**
  - React: `dangerouslySetInnerHTML`. Vue: `v-html`. Angular: `bypassSecurityTrustHtml/Script/Url` (bypass Script là nặng nhất), `[innerHTML]`.
  - Backend/template: `res.send('<...>' + req...)`, EJS `<%- %>` (khác `<%= %>` đã escape), Pug `!{...}`, Handlebars `{{{...}}}`.
  - jQuery cũ: `$(el).html(input)`, `.append(htmlString)`; DOM: `document.write(`, `.innerHTML =`, `new Function(`.
- **Kiểm chứng đường khai thác:**
  1. Grep các sink trên; đọc component/handler để truy giá trị: React truy prop ← API ← đầu vào người dùng/URL; Angular truy Observable từ HttpClient; backend truy `req.body`/`req.query`.
  2. Kiểm sanitizer: có `DOMPurify.sanitize()` không; thư viện markdown có tự escape không (`marked` v4+ mặc định có).
  3. CSP `script-src 'self'` chỉ là lớp giảm nhẹ phụ, không xoá finding.
- **Ví dụ mẫu lỗi:**

```tsx
// React — nội dung bài viết từ API đưa thẳng vào sink thô
<article dangerouslySetInnerHTML={{ __html: html }} />
```

```typescript
// Express tự ghép HTML
app.get('/welcome', (req, res) => {
  res.send(`<h1>Hello ${req.query.name}</h1>`); // ?name=<script>...</script>
});
```

- **Dạng an toàn:** hiển thị bằng text binding của framework (`{value}`, `{{ value }}`); buộc render HTML thì `DOMPurify.sanitize` (bản `isomorphic-dompurify` chạy cả server) với danh sách thẻ cho phép hẹp.
- **Xử lý gợi ý:** mặc định không dùng sink thô; cookie phiên đặt `HttpOnly` để XSS không đọc được; đặt CSP qua helmet làm phòng thủ nhiều lớp.

---

## Rule 07 — MASS-ASSIGNMENT (TS) — Đổ nguyên body vào model ORM

- **Mã gốc:** 07-MASS-ASSIGNMENT (overlay TypeScript).
- **Ý định:** Các ORM/ODM của Node (Mongoose, Sequelize, TypeORM, Prisma) đều có mẫu `Model.create(data)` / `new Model(data)` mà `data` thường chính là `req.body`; `express.json()` parse mọi khoá trong body không lọc — body có thêm `role`, `isAdmin`, `balance` là leo quyền bằng một request. NestJS có DTO + class-validator nhưng không bật `whitelist: true` trong ValidationPipe thì trường thừa vẫn lọt.
- **Mức nghiêm trọng mặc định:** CRITICAL khi body chảy thẳng vào create/update và schema có trường nhạy cảm. Hạ HIGH khi: schema không có trường nhạy cảm; đã có DTO + `whitelist: true` + `forbidNonWhitelisted: true`; đã pick trường tường minh; Mongoose schema `strict: 'throw'` và trường nhạy có `select: false`.
- **Dấu hiệu nhận biết:**
  - Mongoose: `new Model(req.body)`, `.create(req.body)`, `findByIdAndUpdate(id, req.body)`, `findOneAndUpdate(..., req.body)`.
  - Sequelize: `.create(req.body)`, `.update(req.body)`, `.bulkCreate(req.body)`. TypeORM: `repo.save({ ...req.body })`, `repo.merge(x, req.body)`. Prisma: `prisma.x.create({ data: req.body })`, `update({ data: req.body })`.
  - Lan truyền: `Object.assign(target, req.body)`, `{ ...req.body }`.
  - NestJS: `@Body() body: any` hoặc tham số body không khai kiểu DTO.
- **Kiểm chứng đường khai thác:**
  1. Grep sink; đọc model/schema liệt kê trường nhạy cảm thật có.
  2. Truy cả đường gián tiếp: `const data = req.body` rồi `Model.create(data)` vẫn tính; `{ ...req.body, createdBy: userId }` không an toàn vì `role` trong body vẫn ghi đè/chen vào.
  3. Kiểm thứ tự ghi đè: `Model.create({ ...req.body, role: 'user' })` thì trường cố định ghi sau nên thắng — an toàn ở trường đó; ngược lại thì không.
- **Ví dụ mẫu lỗi:**

```typescript
app.post('/register', async (req, res) => {
  const user = new User(req.body); // body {"email":"x","password":"x","isAdmin":true}
  await user.save();
});
```

- **Dạng an toàn:** destructure/pick đúng trường cần (`const { email, password, name } = req.body`); Zod parse (tự loại trường thừa); NestJS DTO + ValidationPipe whitelist toàn cục.
- **Xử lý gợi ý:** thay đổi `role`/quyền chỉ qua endpoint admin riêng có guard, không bao giờ qua route cập nhật hồ sơ người dùng.

## Rule 08 — INSECURE-DESERIALIZATION (TS) — Giải mã/eval trong hệ Node

- **Mã gốc:** 08-INSECURE-DESERIALIZATION (overlay TypeScript).
- **Ý định:** Node có vài gói nhỏ nhưng khét tiếng về thực thi mã khi giải mã: `node-serialize` (payload chứa hàm là chạy ngay khi parse), `js-yaml` bản 3 (hàm `load` mặc định cho phép thẻ `!!js/function` tạo hàm tuỳ ý), module `vm` (hộp cát yếu, dễ thoát), và các thư viện "eval an toàn" như `notevil`, `safe-eval`, `vm2` — đều từng có CVE (lỗ hổng công khai) cho phép thoát hộp cát.
- **Mức nghiêm trọng mặc định:** CRITICAL khi dữ liệu người dùng đi vào: `serialize.unserialize(...)` của `node-serialize`; `yaml.load(...)` với js-yaml < v4; `vm.runInNewContext/runInThisContext`, `new vm.Script(code)`; `eval(...)`, `new Function(...)` với input; các thư viện eval kể trên, `vm2` phiên bản < 3.9.19. Hạ HIGH khi: js-yaml v4+ (mặc định an toàn hơn nhưng vẫn nên khai schema rõ); `JSON.parse` kèm gộp đối tượng có nguy cơ prototype pollution (ô nhiễm nguyên mẫu — khoá `__proto__` trong JSON làm thay đổi `Object.prototype` của mọi đối tượng: `Object.assign({}, JSON.parse(input))`, `_.merge(x, JSON.parse(input))`).
- **Dấu hiệu nhận biết:** `yaml\.load`, `\.unserialize\(`, `vm\.run`, `eval\(`, `new Function`, tên gói `notevil|safe-eval|node-serialize|funcster|eval-stringify|vm2` trong import hoặc `package.json`.
- **Kiểm chứng đường khai thác:**
  1. Kiểm phiên bản js-yaml trong `package.json`: v3 → CRITICAL khi load input; v4 → giảm cấp nhưng vẫn yêu cầu schema tường minh (`JSON_SCHEMA`).
  2. Truy nguồn dữ liệu vào sink (request → L1; file mà đường dẫn là L1 thì cộng dồn cả path traversal).
  3. Với `vm`: có hộp cát tách tiến trình/giới hạn bộ nhớ-thời gian không cũng không cứu được `vm`/`vm2` cũ — vẫn flag.
  4. `JSON.parse` thuần (không reviver lạ) là an toàn — chỉ xét khi có gộp sâu với `__proto__`.
- **Ví dụ mẫu lỗi:**

```typescript
import serialize from 'node-serialize';
app.post('/import', (req, res) => {
  const data = serialize.unserialize(req.body.data); // payload chứa hàm → chạy ngay
});
```

```typescript
import vm from 'vm';
app.post('/run', (req, res) => {
  vm.runInNewContext(req.body.code, {}); // thoát hộp cát qua chuỗi constructor
});
```

- **Dạng an toàn:** js-yaml v4 + `yaml.load(input, { schema: yaml.JSON_SCHEMA })`; parse JSON bằng thư viện lọc `__proto__`/`constructor` (ví dụ `secure-json-parse`).
- **Xử lý gợi ý:** bỏ hẳn `node-serialize`, `notevil`, `safe-eval`, `eval-stringify`, `funcster`; cần chạy mã không tin cậy thì dùng `isolated-vm` kèm giới hạn bộ nhớ/thời gian và không lộ global của Node — tốt nhất tách tiến trình/container; cần tính biểu thức thì dùng parser chuyên dụng (`mathjs`, `json-logic-js`).

---

## Rule 09 — SSRF (TS) — Fetch URL người dùng từ phía server Node/Next.js

- **Mã gốc:** 09-SSRF (overlay TypeScript).
- **Ý định:** App Node rất hay có tính năng "fetch URL hộ người dùng" — proxy ảnh, webhook, xem trước link, đọc RSS, chụp màn hình trang. Next.js đặc biệt nhạy vì `getServerSideProps`, route handler và API tối ưu ảnh (`/_next/image?url=...`) đều chạy phía server với quyền vào mạng nội bộ, trong khi URL thường là L1 từ query/body.
- **Mức nghiêm trọng mặc định:** HIGH; mức cao nhất khi đích chạm được metadata cloud (`169.254.169.254`) hoặc cổng admin nội bộ. Hạ MEDIUM khi: host đã khớp allowlist cố định; đã chặn dải IP riêng/loopback/link-local; dùng gói lọc SSRF (`ssrf-req-filter`, `request-filtering-agent`); outbound ép qua proxy chỉ cho IP công khai.
- **Dấu hiệu nhận biết:**
  - `fetch(url)`, `axios.get/post(url)`, `got(url)`, `http.get/https.request` với URL từ request; `searchParams.get('url'|'webhook')` trong App Router; `context.query.url` trong `getServerSideProps`.
  - Puppeteer/Playwright: `page.goto(req.body.url)` — trình duyệt headless còn đọc được cả `file://`.
  - Họ hàng: `res.redirect(req.query.next)` không kiểm — chuyển hướng mở (open redirect) phục vụ lừa đảo trên chính domain của mình.
- **Kiểm chứng đường khai thác:**
  1. Truy URL theo nguồn từng framework (Express `req.body/query`; NestJS `@Body()/@Query()`; Next.js như trên; URL webhook lưu DB gốc từ người dùng đăng ký vẫn là L1).
  2. Kiểm: có `new URL(...)` parse + đối chiếu hostname với allowlist không; có phân giải DNS rồi kiểm IP không; có chống DNS rebinding (dùng chính IP đã kiểm để kết nối — tuỳ chọn `lookup` của http agent) không; redirect có kiểm lại không.
- **Ví dụ mẫu lỗi:**

```typescript
// Next.js Pages API — proxy ảnh không kiểm đích
export default async function handler(req, res) {
  const r = await fetch(req.query.url as string); // ?url=http://localhost:6379 ...
  res.send(Buffer.from(await r.arrayBuffer()));
}
```

- **Dạng an toàn:** parse URL + allowlist hostname + chỉ `https:`; hoặc gắn agent lọc SSRF cho fetch/axios.
- **Xử lý gợi ý:** allowlist khi biết trước đích; chặn IP riêng sau phân giải DNS và cố định IP khi gọi; chuyển hướng `next` chỉ chấp nhận khi cùng origin với trang hiện tại.

## Rule 11 — CSRF (TS) — Hệ Express/NestJS/Next.js

- **Mã gốc:** 11-CSRF (overlay TypeScript).
- **Ý định:** Hệ Express có lịch sử CSRF phức tạp: gói `csurf` đã bị khai tử (deprecated) từ 2022 nhưng còn đầy repo dùng; nhiều người tưởng "dùng JWT là tự an toàn" — đúng khi JWT nằm trong header `Authorization`, **sai khi JWT nằm trong cookie** (cookie vẫn tự gửi cross-site như thường). NestJS không có CSRF mặc định; Next.js App Router Server Actions có chống CSRF tích sẵn nhưng API route (`/api/*`) thì không.
- **Mức nghiêm trọng mặc định:** HIGH khi: app dùng session/JWT-trong-cookie mà route thay đổi trạng thái không có middleware CSRF; cookie auth đặt `SameSite=None` không kèm token; NestJS controller có `@Post/@Put/@Delete` không guard CSRF; Next.js Pages API route POST dùng session cookie không kiểm token/origin. Dùng `csurf` → flag để thay thế (gói không còn bảo trì, có CVE chưa vá). Hạ MEDIUM/LOW khi: API thuần Bearer trong header; cookie `SameSite=Strict` + chỉ gọi cùng origin; Server Actions của App Router; route chỉ GET.
- **Dấu hiệu nhận biết:** `express-session`, `cookie-session`, `req.session`, `req.cookies.token` (JWT trong cookie) cạnh các route POST/PUT/DELETE mà không thấy middleware token; import `csurf`; cookie config `sameSite: 'none'`.
- **Kiểm chứng đường khai thác:**
  1. Xác định mô hình xác thực trước: cookie (cần CSRF) hay Bearer header (không cần — nhưng vẫn xét XSS).
  2. Đọc chuỗi middleware toàn cục + từng route thay đổi trạng thái: có kiểm token không, gắn ở đâu (gắn sau route là như không gắn).
  3. Đọc cấu hình cookie: `sameSite`, `secure`, `httpOnly`.
- **Ví dụ mẫu lỗi:**

```typescript
app.use(session({ secret: 'x', cookie: { sameSite: 'lax' } }));
app.post('/transfer', (req, res) => {
  doTransfer(req.session.userId, req.body.toAccount, req.body.amount);
}); // không CSRF middleware — form từ trang độc gửi kèm cookie là chuyển được tiền
```

- **Dạng an toàn:** mẫu double-submit cookie bằng `csrf-csrf` (middleware kiểm token); hoặc Bearer JWT trong header; hoặc Server Actions.
- **Xử lý gợi ý:** thay `csurf` bằng `csrf-csrf` hoặc tự sinh token theo phiên; cookie tối thiểu `httpOnly + secure + sameSite: 'lax'` (hoặc `'strict'`); lớp phụ: kiểm `Origin`/`Referer`, hoặc bắt buộc header tuỳ chỉnh `X-Requested-With` (form cross-site không gắn được header tuỳ chỉnh nên bị chặn ở preflight).

---

## Rule 14 — JWT-NONE-ALGORITHM (TS) — Thư viện jsonwebtoken

- **Mã gốc:** 14-JWT-NONE-ALGORITHM (overlay TypeScript).
- **Ý định:** Gói `jsonwebtoken` là chuẩn thực tế của Node nhưng có ba bẫy: bản < 9.0.0 khi verify không truyền `algorithms` thì chấp nhận mọi thuật toán trong header (kẻ tấn công đổi `alg` thành `none` để bỏ chữ ký); nhầm thuật toán RS256/HS256 (dùng khoá công khai RSA — vốn công khai — làm secret HMAC); và lỗi phía frontend: giải mã payload JWT trong trình duyệt để kiểm `role` rồi tưởng đó là phân quyền (chỉ là hiển thị — phân quyền thật phải ở backend).
- **Mức nghiêm trọng mặc định:** CRITICAL khi: `jwt.verify` không có tuỳ chọn `algorithms` (mọi phiên bản); `jsonwebtoken` < 9.0.0 hoặc `express-jwt` < 6.0.0 trong `package.json`; `jwt.decode`/`jws.decode` được dùng để lấy thông tin người dùng rồi tin luôn; secret ghi cứng yếu (`jwt.sign(data, 'secret')`); khoá công khai dùng làm secret HMAC; route guard phía frontend quyết định quyền truy cập dữ liệu backend. Hạ HIGH khi: đã khai `algorithms` rõ nhưng secret vẫn là chuỗi literal trong code; verify rồi nhưng không kiểm `exp`/`iss`/`aud`.
- **Dấu hiệu nhận biết:** `jwt\.verify\(`, `jwt\.sign\(`, `jwt\.decode\(`; secret là chuỗi literal ngay trong lời gọi sign/verify; đọc file `.pem` công khai cạnh verify HS; frontend: `jwtDecode(`, `atob(...token...)` để kiểm role.
- **Kiểm chứng đường khai thác:**
  1. Kiểm phiên bản `jsonwebtoken`/`express-jwt` trong `package.json` trước.
  2. Đọc từng lời gọi verify: có `algorithms: [...]` không; secret từ env hay literal; secret là khoá công khai hay khoá riêng.
  3. Mọi chỗ `decode` phải được xác nhận là chỉ để debug/hiển thị — dùng cho quyết định quyền là CRITICAL.
- **Ví dụ mẫu lỗi:**

```typescript
const payload = jwt.verify(token!, SECRET); // thiếu algorithms → chấp nhận alg=none
```

```tsx
// "Guard" phía frontend — không phải bảo mật
const { role } = jwtDecode<{ role: string }>(token!);
return role === 'admin' ? children : <Redirect to="/" />;
// backend vẫn phải verify lại từng request
```

- **Dạng an toàn:** `jwt.verify(token, process.env.JWT_SECRET!, { algorithms: ['HS256'], issuer, audience })`; RS256 thì verify bằng khoá công khai + `algorithms: ['RS256']` (chỉ một thuật toán nên không nhầm được).
- **Xử lý gợi ý:** nâng `jsonwebtoken@^9`, `express-jwt@^8`; luôn khai thuật toán tường minh; secret ≥ 256 bit random trong env; access token sống ngắn + refresh token; danh sách thu hồi token (Redis) cho tình huống đăng xuất khẩn/rò rỉ.

## Rule 15 — CORS-MISCONFIG (TS) — Gói cors của Express và các framework

- **Mã gốc:** 15-CORS-MISCONFIG (overlay TypeScript).
- **Ý định:** Viết `app.use(cors())` không tham số là phản xạ phổ biến — mặc định của gói `cors` là cho mọi origin. Nguy hiểm nhất là `origin: true` (phản chiếu origin người gọi) kèm `credentials: true`: trang độc fetch API kèm cookie của nạn nhân và đọc được response. NestJS `app.enableCors()` không tham số và Fastify `origin: true` cùng một họ lỗi.
- **Mức nghiêm trọng mặc định:** HIGH, lên mức cao nhất khi kèm `credentials: true` trên app có xác thực cookie. Các dạng: `cors()` không tham số trên app có session; `cors({ origin: true, credentials: true })`; regex origin thiếu neo cuối (`/\.example\.com/` khớp cả `evil.example.com.attacker.com`); hàm whitelist dùng `.includes('example.com')` (chuỗi con — `evil-example.com.attacker.com` vẫn chứa); Next.js đặt header `Access-Control-Allow-Origin: *` cho route có cookie. Hạ MEDIUM/LOW khi: `origin: '*'` cho API công khai thuần không cookie không dữ liệu nhạy cảm; whitelist mảng cố định; đã có SameSite cookie + Bearer JWT (đòn CORS yếu đi nhiều).
- **Dấu hiệu nhận biết:** `app.use(cors())`, `origin: true`, `origin: '*'`, `credentials: true`, `\.enableCors\(\s*\)`, gán tay header `Access-Control-Allow-Origin` = `*` hoặc = `req.headers.origin`.
- **Kiểm chứng đường khai thác:**
  1. Đọc object tuỳ chọn: `origin`, `credentials`, `methods`, `allowedHeaders`.
  2. Xác định mô hình xác thực: cookie session/token-trong-cookie → cấu hình sai là nặng nhất; Bearer header → vẫn rò thông tin nhưng không leo thang xác thực.
  3. Kiểm cách khớp origin: mảng khớp tuyệt đối = an toàn; regex có neo `^...$` = an toàn; regex không neo hoặc `.includes()` = không an toàn; hàm callback luôn trả `true` = phản chiếu = không an toàn.
- **Ví dụ mẫu lỗi:**

```typescript
app.use(cors({
  origin: /\.example\.com/,   // thiếu neo → khớp evil.example.com.attacker.com
  credentials: true,
}));
```

- **Dạng an toàn:** `origin: ['https://app.example.com', ...]` khớp tuyệt đối + credentials; hoặc regex có neo hai đầu `^https:\/\/([a-z0-9-]+\.)?example\.com$`.
- **Xử lý gợi ý:** danh sách origin đọc từ env (`CORS_ORIGINS` tách dấu phẩy); tách API công khai (`*`, không credentials) khỏi API riêng (allowlist + credentials); giới hạn methods/headers và `maxAge` preflight hợp lý.

---

## Rule 17 — VERBOSE-ERROR-DEBUG-MODE (TS) — Lộ stack/SQL/source phía Node

- **Mã gốc:** 17-VERBOSE-ERROR-DEBUG-MODE (overlay TypeScript).
- **Ý định:** App Node có nhiều "trợ lý debug" làm lộ stack trace, câu SQL, body request, đường dẫn file trên môi trường thật: gói `errorhandler` (chính tài liệu của nó ghi không dùng cho production), `morgan('dev')` ghi chi tiết request, Sequelize/Prisma bật log truy vấn, NestJS exception filter trả `exception.stack` về response, Next.js `productionBrowserSourceMaps: true` phát hành cả mã nguồn gốc cho người dùng đọc ngược logic nghiệp vụ.
- **Mức nghiêm trọng mặc định:** HIGH khi: `app.use(errorhandler())` không bọc điều kiện môi trường; handler/filter lỗi trả `err.stack` hoặc nguyên đối tượng `err` về response; Sequelize `logging: console.log` hoặc Prisma `log: ['query', ...]` chạy trên production (log SQL kèm giá trị — ai đọc được log tập trung là đọc được dữ liệu); `process.env.DEBUG = '*'` ghi cứng; source map production bật. Hạ MEDIUM/LOW khi chi tiết chỉ nằm trong nhánh `NODE_ENV === 'development'`, response lỗi là thông điệp chung + log phía server, hoặc qua Sentry/Datadog có tự che dữ liệu nhạy cảm.
- **Dấu hiệu nhận biết:** import `errorhandler`; `morgan('dev')`; `logging: console` trong cấu hình Sequelize; `log:` trong `PrismaClient`; `res.status(...).json({ ..., stack })`, `exception.stack` trong filter NestJS; `productionBrowserSourceMaps: true` trong `next.config.*`.
- **Kiểm chứng đường khai thác:**
  1. Kiểm từng middleware debug có được bọc `if (NODE_ENV !== 'production')` không.
  2. Đọc body response của error handler/filter: chứa stack/message đầy đủ/body request không.
  3. Kiểm cấu hình log của ORM theo môi trường; `console.error(err)` trong handler không lộ qua HTTP nhưng lộ qua log — nếu log đẩy lên dịch vụ ngoài thì vẫn tính.
- **Ví dụ mẫu lỗi:**

```typescript
app.use((err: Error, req: Request, res: Response, next: NextFunction) => {
  res.status(500).json({
    error: err.message,
    stack: err.stack,   // lộ đường dẫn file + phiên bản thư viện
    request: req.body,  // lộ cả dữ liệu người dùng gửi
  });
});
```

- **Dạng an toàn:** nhánh production trả `{ error: 'Internal server error', requestId }`, log đầy đủ phía server bằng logger có cấu trúc (pino/winston) kèm che dữ liệu nhạy cảm.
- **Xử lý gợi ý:** tắt log truy vấn trên production hoặc chuyển vào logger có redaction; Next.js giữ `productionBrowserSourceMaps: false` (cần cho Sentry thì tải riêng rồi xoá bản công khai); `app.disable('x-powered-by')` hoặc dùng helmet.

## Rule 21 — COMMAND-INJECTION (TS) — child_process và shell

- **Mã gốc:** 21-COMMAND-INJECTION (overlay TypeScript).
- **Ý định:** `child_process` có hai họ: `exec`/`execSync` (và `spawn('sh', ['-c', ...])`) chạy *qua shell* — ký tự đặc biệt (`;`, `|`, `$()`, backtick, `&&`) trong input được shell phân tích thành lệnh mới; `execFile`/`spawn(cmd, [args])` *không qua shell* — mỗi tham số đi riêng, an toàn hơn hẳn. Viết `` exec(`ping ${host}`) `` bằng template literal là mẫu lỗi kinh điển.
- **Mức nghiêm trọng mặc định:** CRITICAL khi input người dùng đi vào `exec`/`execSync`, `spawn('sh'|'bash'|'/bin/sh', ['-c', ...])`, `shelljs.exec`, hoặc template/nối chuỗi lệnh; kể cả `execFile` cũng nguy hiểm nếu *chính tên chương trình* do người dùng kiểm soát. Hạ HIGH khi: `execFile` với chương trình cố định và tham số là input (tham số không qua shell nhưng vẫn có thể tiêm cờ — ví dụ URL bắt đầu bằng `--upload-pack=...` khi gọi `git clone`); đã whitelist regex chặt trước khi ghép; endpoint chỉ admin. MEDIUM/LOW khi lệnh hoàn toàn từ hằng số/cấu hình, hoặc chạy trong hộp cát mạnh (gVisor/Firecracker — giảm chứ không xoá rủi ro).
- **Dấu hiệu nhận biết:** import `child_process`; `.exec(`, `.execSync(` với chuỗi/template; `spawn(... { shell: true })`; `shell\.exec(`; ngược lại `execFile(` với chương trình cố định + mảng tham số là dấu hiệu an toàn cần xác nhận thêm.
- **Kiểm chứng đường khai thác:**
  1. Đọc lời gọi: tham số là chuỗi (qua shell) hay mảng (không qua shell).
  2. Truy nguồn từng đoạn: L1 (request), L2 (DB), L3 (env).
  3. Kiểm whitelist đầu vào và tuỳ chọn `shell` (mặc định false mới an toàn).
  4. Với `execFile`: kiểm tham số người dùng có thể bắt đầu bằng `-` để thành cờ của chương trình đích không — cần dấu tách `--` hoặc whitelist.
- **Ví dụ mẫu lỗi:**

```typescript
import { exec } from 'child_process';
app.get('/ping', (req, res) => {
  exec(`ping -c 1 ${req.query.host as string}`, (err, stdout) => {
    res.json({ output: stdout });
  });
}); // ?host=1.1.1.1;cat /etc/passwd
```

- **Dạng an toàn:** `execFile('ping', ['-c', '1', host])` sau whitelist `/^[a-z0-9.-]+$/` cho host; `spawn('convert', [input, '-resize', '100x100', output])` kèm kiểm đường dẫn riêng (path traversal là rule khác).
- **Xử lý gợi ý:** quy tắc vàng — có input người dùng thì chỉ dùng `execFile`/`spawn` dạng mảng, không dùng `exec`; chèn `--` trước tham số người dùng khi chương trình hỗ trợ; thay lệnh ngoài bằng thư viện Node khi có (xử lý ảnh bằng `sharp`, giải nén bằng `tar`/`archiver`, git bằng `simple-git`); đặt `timeout` + `maxBuffer`; bỏ `shelljs` khỏi code production; tiến trình worker chạy quyền thấp/container.
