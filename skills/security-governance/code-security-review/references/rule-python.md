# Overlay Python — 9 rule chuyên sâu

> **Credits:** tanviet12/vbsec — rules/languages/python của skill vbs-scan-security (biến thể canonical) · MIT

File này là lớp chuyên sâu (overlay) cho code Python: mỗi mục *đè* lên rule generic cùng mã trong `rule-kinh-dien.md` — phần ý định/kỷ luật chung nằm ở file đó, file này giữ phần riêng của hệ sinh thái Python (Django/Flask/FastAPI, SQLAlchemy, PyJWT…) và mẫu tìm kiếm/cách kiểm chứng đặc thù. Khi quét code Python, đọc cả hai.

**Thuật ngữ (giải thích lần đầu trong file này):** **L1** = dữ liệu người dùng gửi trực tiếp — theo framework: Django là `request.GET`, `request.POST`, `request.body`, tham số trên URL của view; Flask là `request.args`, `request.form`, `request.json`, `request.files`, `request.cookies`; FastAPI là tham số path/query/body của hàm xử lý. **L2** = dữ liệu đọc từ DB rồi dùng lại (có thể do người dùng ghi trước đó). **L3** = biến môi trường/cấu hình. **L4** = hằng số trong code. **Finding** = phát hiện lỗi có đường khai thác cụ thể; chưa có đường khai thác thì chỉ là hardening note (gợi ý phòng thủ).

---

## Rule 02 — SQL-INJECTION (Python) — f-string trong truy vấn và tiêm toán tử ORM

- **Mã gốc:** 02-SQL-INJECTION (overlay Python).
- **Ý định:** Python có nhiều đường truy vấn (SQLAlchemy, Django ORM, psycopg2, mysql.connector, asyncpg) và đường nào cũng có lối thoát "raw": `text()`, `.raw()`, `.extra()`, `cursor.execute` — code sinh nhanh hay nhét f-string `f"SELECT ... {user_id}"` vào đó, trông như tham số hoá nhưng là nối chuỗi. Riêng Django còn tiêm toán tử qua `.filter(**dict)`: dict lấy từ request chứa khoá kiểu `username__regex` hoặc `is_staff` là truy vấn bị điều khiển.
- **Mức nghiêm trọng mặc định:** CRITICAL khi f-string/`.format()`/`%`/nối `+` nằm trong `cursor.execute`, `text()`, `.raw()`, `.extra(where=...)` với dữ liệu L1, hoặc `.filter(**dict)` với dict từ request; endpoint công khai (không decorator đăng nhập/dependency xác thực) càng nặng. Hạ HIGH khi: đầu vào là L3; tên cột/bảng qua whitelist trước khi ghép; endpoint chỉ admin có guard rõ; đã ép kiểu bằng Pydantic/`int(...)` trước khi truy vấn.
- **Dấu hiệu nhận biết:**
  - `cursor.execute(f"`, `cursor.execute("..." %`, `cursor.execute("..." +`, `"{...}".format(` cạnh execute.
  - `text(f"`, `session.execute(f"`, `db.execute(f"`; Django `.raw(f"`, `.extra(where=[f"`.
  - `.filter(**request.GET` / `.filter(**request.POST` / `.get(**request...`.
  - Chuỗi f-string chứa từ khoá SELECT/INSERT/UPDATE/DELETE gần lời gọi thực thi.
- **Kiểm chứng đường khai thác:**
  1. Grep các sink trên; truy biến từ nguồn L1 theo framework (xem thuật ngữ đầu file).
  2. Kiểm binding đúng chuẩn từng thư viện: psycopg2 dùng `%s` + tuple tham số; SQLAlchemy `text("... :id")` kèm dict params; Django `.raw("... %s", [id])`.
  3. Với `.filter(**dict)`: dict có qua lọc tên trường theo whitelist chưa.
- **Ví dụ mẫu lỗi:**

```python
# Flask + SQLAlchemy text() với f-string
result = db.session.execute(
    text(f"SELECT * FROM users WHERE id = {request.args.get('id')}")  # L1
)
```

```python
# Django — tiêm toán tử qua **dict: filters = {"is_staff": true, ...}
users = User.objects.filter(**filters)
```

- **Dạng an toàn:** ORM typed API (`.filter(username=...)` — ORM tự escape); `.raw` với binding vị trí `%s`; whitelist tên cột cho `ORDER BY`.
- **Xử lý gợi ý:** không bao giờ `.filter(**dict)` với dict thô từ request — lọc tên trường theo whitelist; khai kiểu tham số bằng Pydantic/form để ép kiểu từ cổng vào; tài khoản DB quyền tối thiểu.

## Rule 07 — MASS-ASSIGNMENT (Python) — `**request` vào model và `fields = '__all__'`

- **Mã gốc:** 07-MASS-ASSIGNMENT (overlay Python).
- **Ý định:** Code Python hay viết `User(**request.json)` hoặc ModelForm với `fields = '__all__'` — đẩy nguyên payload vào model thay vì khai trường được phép. Django đặc biệt nguy vì model `User` có sẵn `is_staff`/`is_superuser`. FastAPI/Pydantic mặc định bỏ qua trường thừa (an toàn) nhưng code sinh nhanh hay đặt `extra="allow"` cho "linh hoạt", hoặc nhận thẳng `dict` thay vì BaseModel — mất luôn lớp lọc.
- **Mức nghiêm trọng mặc định:** CRITICAL khi: ModelForm `fields = '__all__'` hoặc `exclude = []`; `Model(**request.POST)`, `.objects.create(**request...)`, `.update(**request.data)`; Flask/SQLAlchemy `User(**request.json)`; Pydantic `extra="allow"` hoặc handler nhận `dict`; và model có trường nhạy (`is_admin`, `is_staff`, `is_superuser`, `role`, `balance`, `owner_id`, `tenant_id`). Hạ HIGH khi: đã whitelist trường rõ nhưng thiếu vài trường cần; endpoint admin-only có decorator kiểm vai trò; model không có trường nhạy; đã `pop()` các trường nhạy trước khi gán.
- **Dấu hiệu nhận biết:** `**request.(POST|GET|data|json)` cạnh create/update; `fields = '__all__'`; `extra = "allow"` trong `model_config`/`class Config`; chữ ký handler dạng `data: dict`; vòng lặp `for k, v in request.json.items(): setattr(obj, k, v)`.
- **Kiểm chứng đường khai thác:**
  1. Grep sink; xác định model nhận dữ liệu và kiểm models.py có trường nhạy không.
  2. Truy nguồn dict: từ request trực tiếp (L1) hay đã qua serializer/form/Pydantic có whitelist.
  3. Với DRF (Django REST Framework): `serializer.fields` có liệt kê tường minh và `read_only_fields` cho trường quyền không; với Pydantic: `extra` là `"forbid"`/`"ignore"` hay `"allow"`.
- **Ví dụ mẫu lỗi:**

```python
class UserForm(ModelForm):
    class Meta:
        model = User
        fields = '__all__'  # POST thêm is_staff=1 là thành quản trị

@app.post('/users')
def create_user():
    user = User(**request.json)  # {"email": "x", "is_admin": true}
```

- **Dạng an toàn:** `fields = ['first_name', 'last_name', 'email']`; Pydantic `extra="forbid"`; lọc dict qua tập trường an toàn trước khi `User(**clean)`; DRF `read_only_fields = ['is_staff', 'is_superuser']`.
- **Xử lý gợi ý:** luôn whitelist trường; cập nhật hàng loạt chỉ định từng trường tường minh; kết hợp kiểm sở hữu (Rule 04) — `user_id` không bao giờ được lấy từ request để gán.

---

## Rule 08 — INSECURE-DESERIALIZATION (Python) — pickle, yaml.load, eval

- **Mã gốc:** 08-INSECURE-DESERIALIZATION (overlay Python).
- **Ý định:** Python có họ lỗ hổng giải mã nguy hiểm hơn hẳn các ngôn ngữ khác: `pickle.loads()` thực thi mã tùy ý *theo thiết kế* (chính tài liệu Python cảnh báo không bao giờ giải mã dữ liệu từ nguồn không tin cậy). Cùng họ: `marshal`, `dill`, `jsonpickle`, `shelve`, và `yaml.load` không kèm SafeLoader (payload `!!python/object/apply:os.system` là chạy lệnh). Code sinh nhanh hay dùng pickle cho cache/phiên/hàng đợi (Celery)/mô hình ML rồi load lại từ Redis/file/mạng mà không kiểm nguồn.
- **Mức nghiêm trọng mặc định:** CRITICAL khi dữ liệu không tin cậy đi vào: `pickle.loads/load`, `marshal.loads`, `dill.loads`, `jsonpickle.decode`, `yaml.load` không có `Loader=SafeLoader`, `shelve.open` với đường dẫn người dùng kiểm soát, `eval`/`exec`/`compile + exec` trên input, Celery cấu hình `task_serializer='pickle'`/`accept_content` chứa `'pickle'` (ai đăng được vào hàng đợi là thực thi mã trên worker), Django `SESSION_SERIALIZER` dạng PickleSerializer. Hạ HIGH khi: có kiểm chữ ký HMAC đúng chuẩn trước khi giải mã; dữ liệu trong fixture test rõ ràng. `yaml.load` *có* SafeLoader thực chất là an toàn — không flag.
- **Dấu hiệu nhận biết:** `pickle\.loads?\(`, `cPickle`, `marshal\.loads?\(`, `yaml\.load\(` không kèm SafeLoader, `dill\.loads?\(`, `jsonpickle\.decode\(`, `shelve\.open\(`, `eval\(request\.`, `exec\(request\.`, cấu hình Celery/session chứa chữ `'pickle'`.
- **Kiểm chứng đường khai thác:**
  1. Truy nguồn bytes: L1 (body/file/cookie) → CRITICAL ngay; L2 (Redis/queue) → xem ai ghi được vào đó; L3 (file cấu hình local tĩnh) → giảm mạnh.
  2. Kiểm lớp bảo vệ: YAML có SafeLoader không; pickle có HMAC kiểm trước (`hmac.compare_digest`) không; Celery có `accept_content = ['json']` không; backend phiên của Django/Flask là JSON hay pickle.
- **Ví dụ mẫu lỗi:**

```python
@app.post('/import')
def import_data():
    data = pickle.loads(request.data)  # L1 → RCE
```

```python
config = yaml.load(request.FILES['config'].read())  # thiếu SafeLoader → RCE qua thẻ python/object
```

- **Dạng an toàn:** `yaml.safe_load(...)`; `json.loads(...)`; `ast.literal_eval(...)` cho biểu thức literal; pickle kèm HMAC kiểm trước khi load.
- **Xử lý gợi ý:** thay pickle bằng JSON (hoặc msgpack/protobuf) cho mọi dữ liệu qua mạng/lưu trữ không tin cậy; YAML luôn `safe_load`; Celery bắt buộc serializer JSON; Django giữ serializer phiên JSON (mặc định); mô hình ML tải từ ngoài ưu tiên định dạng `safetensors` thay cho pickle/`.pt`; cần tính biểu thức thì dùng `ast.literal_eval` hoặc thư viện hộp cát (`asteval`, `simpleeval`).

## Rule 09 — SSRF (Python) — requests/httpx và chuyển hướng mở

- **Mã gốc:** 09-SSRF (overlay Python).
- **Ý định:** Tính năng "fetch URL", webhook, "nhập từ URL", đọc RSS bằng `requests`/`urllib`/`httpx`/`aiohttp` mà không kiểm đích — kẻ tấn công trỏ vào metadata cloud (`169.254.169.254`) lấy khoá IAM, hoặc dịch vụ nội bộ (`localhost:6379` Redis…). Họ hàng gần: chuyển hướng mở (open redirect) — `redirect(request.args['next'])` không kiểm host, biến domain của mình thành bệ phóng lừa đảo.
- **Mức nghiêm trọng mặc định:** HIGH (mức trần của rule) khi URL L1 — kể cả URL lưu trong DB mà gốc là người dùng nhập lúc đăng ký webhook/feed — đi vào `requests.*`, `urllib.request.urlopen`, `httpx.*`, `aiohttp`, `urlretrieve` không kiểm; hoặc redirect theo tham số `next` không kiểm. App chạy trên AWS/GCP/Azure (có metadata endpoint) làm hậu quả nặng thêm. Hạ MEDIUM khi: URL từ cấu hình/env do admin đặt (L3); đã allowlist host; đã chặn IP riêng/loopback trước khi gọi; endpoint chỉ admin có guard rõ.
- **Dấu hiệu nhận biết:** lời gọi HTTP client mà tham số đầu là biến từ request hoặc f-string chứa request; `redirect(request.`, `HttpResponseRedirect(request.`, `RedirectResponse(... request.`; chuỗi `169.254.169.254`/`metadata.google.internal` xuất hiện trong code là cờ đỏ riêng.
- **Kiểm chứng đường khai thác:**
  1. Truy URL cả đường vòng qua DB (webhook/feed đã lưu).
  2. Kiểm đủ: scheme chỉ `http/https`; host qua allowlist hoặc phân giải DNS rồi kiểm IP bằng `ipaddress` (`is_private`, `is_loopback`, `is_link_local`, `is_reserved`); redirect — `allow_redirects=False` hoặc kiểm lại sau mỗi bước nhảy.
  3. Với open redirect: Django phải dùng `url_has_allowed_host_and_scheme()`; Flask/FastAPI phải tự whitelist host.
- **Ví dụ mẫu lỗi:**

```python
@app.post('/fetch')
def fetch_url():
    r = requests.get(request.json['url'], timeout=5)  # L1 → SSRF
    return jsonify(content=r.text[:1000])
```

```python
@app.route('/login')
def login():
    if authenticated:
        return redirect(request.args.get('next', '/'))  # ?next=https://evil.com
```

- **Dạng an toàn:** allowlist host bằng `urlparse(url).hostname`; hàm kiểm IP sau phân giải DNS như trên; Django redirect qua `url_has_allowed_host_and_scheme`.
- **Xử lý gợi ý:** kiểm URL nhiều tầng (scheme → host → IP sau DNS); tắt follow redirect mặc định; dùng thư viện chuyên chống SSRF hoặc proxy ra ngoài có chính sách; tắt IMDSv1 trên AWS làm phòng thủ hạ tầng.

---

## Rule 11 — CSRF (Python) — csrf_exempt và framework không tích sẵn

- **Mã gốc:** 11-CSRF (overlay Python).
- **Ý định:** Ba framework ba số phận: Django bật sẵn CSRF middleware nhưng code sinh nhanh hay gắn `@csrf_exempt` "để test cho dễ" rồi quên gỡ; Flask *không* có CSRF tích sẵn — phải dùng Flask-WTF hoặc tự sinh token, và thường bị bỏ qua luôn; FastAPI cũng không có — nhiều người tưởng JWT-trong-cookie là an toàn trong khi cookie vẫn tự gửi cross-site như thường.
- **Mức nghiêm trọng mặc định:** HIGH khi: Django `@csrf_exempt` trên view thay đổi trạng thái (nhất là chuyển tiền/đổi mật khẩu/đổi email), settings thiếu `CsrfViewMiddleware`, hoặc `CSRF_TRUSTED_ORIGINS` chứa `'*'`/quá rộng; Flask có endpoint POST dùng session mà không CSRFProtect/token, hoặc `WTF_CSRF_ENABLED = False` trên production; FastAPI xác thực bằng cookie không token + `SameSite` lỏng; cookie phiên đặt `SameSite='None'` không kèm token; DRF dùng SessionAuthentication nhưng view exempt CSRF. Hạ MEDIUM khi: xác thực bằng Bearer token trong header (miễn CSRF theo thiết kế); endpoint chỉ đọc; có kiểm `Origin`/`Referer` rõ ràng; cookie `SameSite=Strict`.
- **Dấu hiệu nhận biết:** `@csrf_exempt`, `csrf_exempt(`, `@csrf.exempt`; `WTF_CSRF_ENABLED = False`; `SESSION_COOKIE_SAMESITE = 'None'`; `CSRF_COOKIE_SECURE = False`; DRF `authentication_classes = []` cạnh view ghi.
- **Kiểm chứng đường khai thác:**
  1. Xác định mô hình xác thực: cookie/phiên (cần CSRF) hay Bearer header (không cần).
  2. Đọc settings: middleware CSRF có mặt không; trusted origins có `'*'` không; thuộc tính cookie phiên.
  3. Kiểm form/AJAX thật: form có `{% csrf_token %}`/`{{ form.csrf_token }}`; AJAX có gửi header `X-CSRFToken` không.
- **Ví dụ mẫu lỗi:**

```python
@csrf_exempt
def transfer_money(request):
    Transfer.objects.create(
        from_user=request.user,
        to=request.POST['to'], amount=request.POST['amount'])
    return JsonResponse({'ok': True})
# trang độc chứa form tự gửi + phiên đăng nhập của nạn nhân = chuyển tiền hộ
```

- **Dạng an toàn:** Django mặc định (middleware bật, `SESSION_COOKIE_SAMESITE='Lax'`, `CSRF_COOKIE_SECURE=True`); Flask bật `CSRFProtect(app)`; FastAPI dùng `fastapi-csrf-protect` hoặc chuyển hẳn sang JWT trong header.
- **Xử lý gợi ý:** không bao giờ exempt view thay đổi trạng thái — webhook cần exempt thì thay bằng kiểm chữ ký HMAC của nhà cung cấp (ví dụ Stripe-Signature); SPA đọc token từ cookie và gửi qua header; cookie cứng hoá `httponly + secure + samesite='Lax'`; phương án tự làm: double-submit cookie (token trong cookie phải khớp token trong header).

## Rule 14 — JWT-NONE-ALGORITHM (Python) — PyJWT và secret mặc định

- **Mã gốc:** 14-JWT-NONE-ALGORITHM (overlay Python).
- **Ý định:** Thư viện phổ biến là PyJWT. Trước bản 2.0, `jwt.decode(token, key)` mặc định chấp nhận mọi thuật toán kể cả `none`; bản mới bắt buộc khai `algorithms` nhưng code mẫu cũ vẫn được chép lại khắp nơi. Hai lỗi kèm theo: secret mặc định yếu (`os.environ.get('JWT_SECRET', 'secret')` — thiếu env trên production là rơi về `'secret'` ai cũng đoán được) và nhầm thuật toán RS256/HS256 (khoá công khai RSA bị dùng làm secret HMAC).
- **Mức nghiêm trọng mặc định:** CRITICAL khi: `jwt.decode` không có `algorithms=[...]`; danh sách chứa `'none'`; PyJWT < 2.0 không ghim thuật toán; secret ghi cứng (`'secret'`, `'changeme'`) hoặc fallback yếu; decode truyền khoá công khai mà cho cả `["HS256", "RS256"]`; tin payload chưa kiểm (`get_unverified_header/claims`, `options={"verify_signature": False}`) để phân quyền; Django `SECRET_KEY` còn nguyên tiền tố mẫu `django-insecure-`. `python-jose`/`authlib` cùng mẫu lỗi. Hạ HIGH khi secret yếu chỉ nằm trong file test rõ ràng, hoặc frontend giải mã chỉ để hiển thị.
- **Dấu hiệu nhận biết:** `jwt\.decode\(`, `jwt\.encode\(`, `get_unverified`, `verify_signature: False`; `JWT_SECRET = '...'` chuỗi đọc được; `os.environ.get('JWT_SECRET', '...')`; `from jose import jwt`; `requirements.txt` có `PyJWT==1.` hoặc `PyJWT<2`.
- **Kiểm chứng đường khai thác:**
  1. Grep các sink; đọc hàm verify: biến khoá từ đâu — env (mặc định là gì), hằng số, hay file cấu hình (file đó có trong .gitignore không — chéo Rule 01).
  2. Kiểm phiên bản PyJWT trong requirements/pyproject.
  3. Truy đường verify của middleware/dependency: có kiểm hết hạn `exp`, nhà phát hành `iss` không.
- **Ví dụ mẫu lỗi:**

```python
def get_user_from_token(token):
    payload = jwt.decode(token, JWT_SECRET)  # PyJWT <2: chấp nhận alg=none
    return payload['user_id']

JWT_SECRET = os.environ.get('JWT_SECRET', 'secret')  # fallback yếu
```

- **Dạng an toàn:** `jwt.decode(token, key, algorithms=["HS256"])` với secret lấy bắt buộc từ env (`os.environ['JWT_SECRET']`, thiếu là lỗi khởi động) dài ≥ 32 ký tự; RS256 thì chỉ `algorithms=["RS256"]` với khoá công khai; kèm `options={"require": ["exp", "iat", "iss"]}`.
- **Xử lý gợi ý:** ghim `PyJWT>=2.4.0`; không bao giờ tin `get_unverified_*` cho phân quyền; dịch vụ chỉ verify thì dùng khoá công khai bất đối xứng; hỗ trợ xoay khoá qua `kid` trong header; Django `SECRET_KEY` lấy từ env, không để mặc định mẫu.

---

## Rule 15 — CORS-MISCONFIG (Python) — Flask-CORS, Django cors-headers, FastAPI CORSMiddleware

- **Mã gốc:** 15-CORS-MISCONFIG (overlay Python).
- **Ý định:** Code Python hay cấu hình CORS kiểu "cho qua hết để frontend chạy được": `CORS(app)` không tham số (Flask), `CORS_ALLOW_ALL_ORIGINS = True` (Django), `allow_origins=["*"]` (FastAPI). Chết người nhất là kèm `allow_credentials=True`: trình duyệt gửi cookie sang bất kỳ origin nào mà server phản chiếu lại. Lỗi tinh vi hơn: regex thiếu neo cuối (`r".*\.example\.com"`) khớp cả `evil.com.example.attacker.com`.
- **Mức nghiêm trọng mặc định:** HIGH khi: `CORS(app)` không tham số kèm credentials, hoặc `supports_credentials=True` với `origins='*'`; Django `CORS_ALLOW_ALL_ORIGINS = True` + `CORS_ALLOW_CREDENTIALS = True`, regex origins thiếu neo `$` hoặc rộng kiểu `^https?://.*`; FastAPI `allow_origins=["*"]` + `allow_credentials=True` (trình duyệt sẽ từ chối combo này, nhưng code hay tự phản chiếu origin từ header để "né" — khi đó là HIGH thật); phản chiếu `Origin` header về response không kiểm. Hạ MEDIUM khi `allow_origins=["*"]` nhưng `allow_credentials=False` (lộ dữ liệu công khai, không trộm được cookie); endpoint không trả dữ liệu nhạy cảm thì không flag.
- **Dấu hiệu nhận biết:** `CORS(app)` không đối số; `CORS_ALLOW_ALL_ORIGINS = True` / `CORS_ORIGIN_ALLOW_ALL = True` (tên cũ); `CORSMiddleware` với `allow_origins=["*"]`; gán tay `response.headers['Access-Control-Allow-Origin'] = '*'` hoặc `= request.headers['Origin']`.
- **Kiểm chứng đường khai thác:**
  1. Xác định combo: origin (`*`/phản chiếu/whitelist) × credentials (bật/tắt) × độ nhạy của API (có xác thực cookie và trả dữ liệu người dùng không).
  2. Kiểm regex origins có neo cả `^` và `$` không; cấu hình production có tách khỏi dev không (chỉ nới khi `DEBUG` thì phải chắc DEBUG tắt trên production — chéo Rule 17).
- **Ví dụ mẫu lỗi:**

```python
# Django — combo nguy hiểm trong settings.py
CORS_ALLOW_ALL_ORIGINS = True
CORS_ALLOW_CREDENTIALS = True
# trang độc fetch /api/me kèm cookie là đọc được thông tin cá nhân
```

```python
# Flask — phản chiếu origin không kiểm
@app.after_request
def add_cors(response):
    response.headers['Access-Control-Allow-Origin'] = request.headers.get('Origin')
    response.headers['Access-Control-Allow-Credentials'] = 'true'
    return response
```

- **Dạng an toàn:** whitelist origin cụ thể cho cả ba framework; Django regex neo hai đầu `r"^https://[\w-]+\.example\.com$"`; wildcard thuần (không credentials) chỉ cho API công khai.
- **Xử lý gợi ý:** danh sách origin đọc từ env, tách dev/prod; phản chiếu origin chỉ khi origin nằm trong whitelist và kèm header `Vary: Origin` (để cache không trộn response giữa các origin); methods/headers cũng whitelist, không `["*"]` khi có credentials; tách `/api/public/*` (mở) khỏi `/api/me/*` (whitelist); kiểm thử bằng `curl` với header `Origin: https://evil.com`.

## Rule 17 — VERBOSE-ERROR-DEBUG-MODE (Python) — DEBUG=True và Werkzeug console

- **Mã gốc:** 17-VERBOSE-ERROR-DEBUG-MODE (overlay Python).
- **Ý định:** Đây là lỗi phổ biến nhất của code Python sinh nhanh vì cả ba framework đều có một cờ debug đơn giản và code mẫu "hello world" thường bật sẵn: Flask `debug=True` mở **Werkzeug debugger console** tại `/console` — chạy Python tuỳ ý trên server (mã PIN bảo vệ console từng bị suy ra từ thông tin máy chủ rò rỉ); Django `DEBUG=True` dựng trang lỗi chứa toàn bộ traceback + mã nguồn + settings (gồm `SECRET_KEY`, mật khẩu DB) + biến môi trường + câu SQL; FastAPI `debug=True` trả traceback trong response; SQLAlchemy `echo=True` ghi mọi câu SQL kèm giá trị ra log.
- **Mức nghiêm trọng mặc định:** HIGH (mức trần của rule) khi ở file được deploy: `app.run(debug=True)`, `app.config['DEBUG'] = True` không guard env, `DEBUG = True` trong settings.py không guard (kèm `ALLOWED_HOSTS = ['*']` càng nặng vì mọi host đều kích được trang debug), `FastAPI(debug=True)`, handler trả `traceback.format_exc()` vào response, `create_engine(..., echo=True)`, còn sót `breakpoint()`/`pdb.set_trace()` trong code đã commit (request treo + shell debug trên production), debug-toolbar bật với `INTERNAL_IPS = ['*']`. Hạ MEDIUM khi DEBUG lấy từ env với mặc định tắt (`os.environ.get('DJANGO_DEBUG', 'False')`), traceback chỉ vào log/Sentry, handler lỗi trả thông điệp chung.
- **Dấu hiệu nhận biết:** `debug\s*=\s*True`, `DEBUG\s*=\s*True`, `traceback\.format_exc` trong return/jsonify/response, `echo\s*=\s*True` cạnh create_engine, `breakpoint()`, `import pdb`, `DebuggedApplication(`, `django_debug_toolbar` trong INSTALLED_APPS.
- **Kiểm chứng đường khai thác:**
  1. Xác định file chứa cờ debug có phải điểm vào/cấu hình production không (có dấu hiệu gunicorn/uwsgi, Dockerfile) hay chỉ script local trong `if __name__ == '__main__'` — vẫn flag nếu file đó chính là file chạy server.
  2. Kiểm guard: lấy từ env không, mặc định là gì.
  3. Chéo Rule 01/14: `SECRET_KEY` ghi cứng + `DEBUG=True` nghĩa là secret lộ qua trang lỗi.
- **Ví dụ mẫu lỗi:**

```python
if __name__ == '__main__':
    app.run(host='0.0.0.0', debug=True)  # /console → chạy Python tuỳ ý
```

```python
@app.exception_handler(Exception)
async def handler(request, exc):
    return JSONResponse({
        "error": str(exc),
        "trace": traceback.format_exc(),  # lộ đường dẫn, biến, env
    }, status_code=500)
```

- **Dạng an toàn:** DEBUG đọc từ env mặc định `'False'`; `ALLOWED_HOSTS` liệt kê host thật; handler lỗi ghi log/Sentry phía server và trả `{"error": "Internal server error"}`.
- **Xử lý gợi ý:** production chạy qua gunicorn/uwsgi, không `app.run(debug=True)`; tách class cấu hình Prod/Dev theo env; `echo=False` trên production; chặn `breakpoint()`/`pdb` bằng hook tiền commit (hook `debug-statements`) và quét tĩnh (bandit) trong CI; nếu buộc debug từ xa thì tắt eval console (`use_evalex=False`) — và tốt nhất là không bật.

## Rule 21 — COMMAND-INJECTION (Python) — subprocess shell=True, eval và SSTI

- **Mã gốc:** 21-COMMAND-INJECTION (overlay Python).
- **Ý định:** Python có nhiều API shell "thuận tiện" học từ tutorial: `os.system`, `os.popen`, `subprocess` với `shell=True` — ghép f-string vào là thực thi mã từ xa. Hai biến tướng cùng họ: `eval`/`exec` trên input (RCE trực tiếp) và **SSTI** (server-side template injection — tiêm nhiễm mẫu phía server): `Template(user_input).render()` của Jinja2/Django cho phép thoát khỏi ngữ cảnh mẫu để chạm vào `os.system` qua chuỗi thuộc tính nội bộ của Python.
- **Mức nghiêm trọng mặc định:** CRITICAL khi: `subprocess.(run|call|check_output|check_call|Popen)` với `shell=True` và input L1; `os.system`/`os.popen` chứa biến L1; lệnh xây bằng f-string/nối chuỗi; `eval`/`exec`/`compile` trên input; `__import__(tên_từ_request)`; Jinja2 `Template(input).render(...)` hoặc `render_template_string(f"...{input}")`, Django `Template(input)` trực tiếp (không qua loader); `os.exec*` với tham số L1 chưa kiểm; `executable=` lấy từ L1. Hạ HIGH khi: dạng danh sách tham số + `shell=False` (thường an toàn); input đã whitelist regex `^[a-zA-Z0-9_-]+$`; đã `shlex.quote()` (giảm rủi ro nhưng không thay thế dạng danh sách); `ast.literal_eval` (an toàn — chỉ đọc literal); template qua file cố định với autoescape bật.
- **Dấu hiệu nhận biết:** `shell\s*=\s*True` cạnh subprocess; `os\.system\(`, `os\.popen\(`; `eval\(`, `exec\(`; `__import__\(`; `Template\(\s*(request\.|f["'])`, `\.from_string\(\s*request\.`; `render_template_string` với chuỗi f-string.
- **Kiểm chứng đường khai thác:**
  1. Grep các sink; truy tham số lệnh từ request/tên file tải lên/bản ghi DB có gốc L1.
  2. Phân biệt `shell=True` (luôn nguy khi có L1) với dạng danh sách `shell=False` (kiểm riêng nguy cơ path traversal trên tham số file — Rule 10).
  3. Kiểm lớp giảm nhẹ: `shlex.quote` có bọc *mọi* biến không; whitelist có áp trước khi vào lệnh không; template có autoescape và template là file cố định hay chuỗi người dùng.
- **Ví dụ mẫu lỗi:**

```python
@app.post('/ping')
def ping():
    host = request.json['host']  # L1
    return subprocess.run(f"ping -c 1 {host}", shell=True,
                          capture_output=True, text=True).stdout
# host = "8.8.8.8; cat /etc/passwd"
```

```python
from jinja2 import Template
@app.post('/render')
def render():
    return Template(request.form['template']).render(name='User')  # SSTI → RCE
```

- **Dạng an toàn:** `subprocess.run(['ping', '-c', '1', host])` (dạng danh sách, không shell) sau whitelist định dạng; `ast.literal_eval` cho biểu thức; Jinja2 nạp template từ file cố định với autoescape, dữ liệu người dùng chỉ là biến render.
- **Xử lý gợi ý:** luôn dạng danh sách + `shell=False`, bỏ hẳn `os.system`/`os.popen`; không bao giờ `eval`/`exec` với input (cần tính toán thì `ast.literal_eval`/`simpleeval`); không bao giờ dựng `Template` từ chuỗi người dùng; đặt `timeout` cho subprocess, làm sạch env truyền xuống (không kế thừa secret), chạy trong container/quyền thấp nếu xử lý nội dung không tin cậy; quét tĩnh bằng bandit (bắt `shell=True`, `os.system`, `eval`, tắt autoescape) trong CI.
