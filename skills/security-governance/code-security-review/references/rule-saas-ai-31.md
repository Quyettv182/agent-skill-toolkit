## Rule 31 — RESOURCE-EXHAUSTION · Trần: HIGH · CWE-400, CWE-409, CWE-770, CWE-1333 · OWASP API4:2023

> Chi tiết thực thi của rule 31: kiểm chứng từng bước, mẫu tìm kiếm, ví dụ flag/không flag, hướng sửa. Ý định, mức nghiêm trọng, khi nào không tạo finding, đối chiếu và thuật ngữ nằm ở `rule-saas-ai.md` — đọc file đó trước để quyết định rule/mức. Mẫu tìm kiếm chỉ là gợi ý tìm ứng viên, không chạy nguyên văn, không phải bằng chứng. Đọc kèm `phuong-phap.md` (L1–L4, kỷ luật finding).

### Cách kiểm chứng (theo thứ tự)

1. **Tìm trần toàn cục trước**: cấu hình server, middleware body limit, proxy trong repo. Trần tính trên byte nén hay đã bung?
2. **Body nén**: framework có tự giải nén không (middleware `decompress`)? Sau khi bung có giới hạn đọc không? Chặn bằng header thì đọc mọi dòng hay một dòng?
3. **Archive**: vòng lặp entry có cộng dồn byte **thực đọc** và dừng ở trần không; có trần số entry không.
4. **Đọc vào RAM**: mỗi lần đọc toàn bộ trên input từ ngoài — trần ở đâu?
5. **Phân trang**: `limit` từ query tới SQL có qua `min(limit, MAX)` không?
6. **Regex**: engine gì; có lượng từ lồng không; input dài tối đa bao nhiêu.
7. **Quét toàn bảng**: `findAll()` / `SELECT *` không WHERE rồi lọc trong code.
8. Finding ghi: ai gửi được, input cỡ nào, server tốn gì.

### Mẫu tìm kiếm (gợi ý)

```
# Giải nén
Content-Encoding|gzip\.NewReader|brotli|zlib\.(decompress|gunzip)|gzdecode|gzuncompress
zip\.(NewReader|OpenReader)|tar\.NewReader|ZipArchive|extractTo|zipfile|tarfile|extractall|adm-zip|yauzl

# Đọc không trần
io\.ReadAll|ioutil\.ReadAll|c\.Body\(\)|BodyParser            # Go
req\.on\(.data.|express\.(json|raw)\(\)|multer\(\s*\)          # TS / JS
php://input|getContent\(\)                                   # PHP
request\.(body|data|get_data)|\.read\(\)                      # Python

# Trần (an toàn)
MaxBytesReader|LimitReader|BodyLimit|limits?\s*:|client_max_body_size|MAX_CONTENT_LENGTH|post_max_size

# Phân trang, quét bảng
(limit|page_?size|per_?page|take)\s*[:=]+.*(req\.|r\.URL|c\.Query|\$request|\$_GET|request\.(args|GET))
findAll\(\s*\)|::all\(\)|\.objects\.all\(\)|SELECT \* FROM \w+\s*["'`;)]

# Regex
\([^)]*[+*][^)]*\)[+*]                        # lượng từ lồng
new RegExp\(.*(req|input|query)|re\.(compile|match|search)\(.*request
```

### Ví dụ

**Flag:**

```go
// Fiber: BodyLimit 1MB tính byte nén; c.Body() tự bung gzip / br không trần → HIGH (webhook công khai)
app := fiber.New(fiber.Config{BodyLimit: 1 << 20})
app.Post("/hooks/inbound", func(c *fiber.Ctx) error {
    var ev Event
    return json.Unmarshal(c.Body(), &ev)
})

// "Đã chặn" nhưng chỉ xem dòng header đầu; gửi 2 dòng Content-Encoding là lọt → HIGH
if string(c.Request().Header.Peek("Content-Encoding")) != "" { return c.SendStatus(415) }
```

```python
# Giải nén zip tải lên: không trần tổng kích thước, số file → HIGH
with zipfile.ZipFile(request.files["archive"]) as z:
    z.extractall(workdir)
```

```typescript
// limit từ client không trần → MEDIUM
const rows = await repo.find({ where: { orgId }, take: Number(req.query.limit) });

// ReDoS: lượng từ lồng trên input không cắt → HIGH
if (/^([a-zA-Z0-9]+\s?)+$/.test(req.body.name)) { /* ... */ }
```

**Không flag:**

```go
r.Body = http.MaxBytesReader(w, r.Body, 1<<20)
zr, _ := gzip.NewReader(r.Body)
data, err := io.ReadAll(io.LimitReader(zr, 8<<20+1))   // trần sau giải nén
if len(data) > 8<<20 { http.Error(w, "too large", 413); return }
```

```typescript
const take = Math.min(Number(req.query.limit) || 20, 100);
app.use(express.json({ limit: '200kb' }));
```

```go
var slug = regexp.MustCompile(`^([a-z0-9]+-?)+$`)   // Go RE2: tuyến tính
```

### Hướng sửa

1. **Trần sau giải nén**: bọc reader đã bung bằng giới hạn đọc / đếm byte thực đọc; vượt thì 413. Client của mình không gửi body nén → từ chối mọi request có `Content-Encoding` khác `identity`, duyệt **mọi** dòng header, đặt trước mọi route.
2. **Archive**: trần tổng byte thực giải nén, số entry, kích thước mỗi entry, độ sâu; giải nén theo luồng, dừng ngay khi vượt.
3. **Body / upload**: trần ở cả proxy lẫn app; stream ra đĩa / object storage thay vì RAM.
4. **Phân trang**: `min(limit, MAX)` ở server, mặc định nhỏ; export chạy job nền, stream theo lô.
5. **Khoảng thời gian**: giới hạn độ rộng, bắt buộc cận dưới.
6. **Regex**: bỏ lượng từ lồng, cắt độ dài input trước khi so; engine tuyến tính (RE2) cho mẫu từ user; đặt timeout.
7. **Trần đúng đơn vị**: đo byte sau mã hoá theo cột đích; trần cả số phần tử lẫn tổng kích thước, kiểm ở cửa ghi.
8. Test gửi byte HTTP thô (hai dòng header, chữ thường) và payload nén tỷ lệ cao.
