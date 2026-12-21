## Rule 25 — TENANT-ISOLATION · Trần: CRITICAL · CWE-639, CWE-284 · OWASP API1:2023, A01:2021

> Chi tiết thực thi của rule 25: kiểm chứng từng bước, mẫu tìm kiếm, ví dụ flag/không flag, hướng sửa. Ý định, mức nghiêm trọng, khi nào không tạo finding, đối chiếu và thuật ngữ nằm ở `rule-saas-ai.md` — đọc file đó trước để quyết định rule/mức. Mẫu tìm kiếm chỉ là gợi ý tìm ứng viên, không chạy nguyên văn, không phải bằng chứng. Đọc kèm `phuong-phap.md` (L1–L4, kỷ luật finding).

### Cách kiểm chứng (theo thứ tự)

1. **Dựng mô hình tenant**: tên cột, tenant hiện tại lấy từ đâu, lớp trung tâm nào (middleware, scope, RLS, guard). Đọc lớp đó trước.
2. **Liệt kê bảng có cột tenant** (migration / schema / model); bảng con không có cột thì thuộc tenant qua bảng cha nào.
3. **Soát từng truy vấn trong phạm vi**: với **mỗi** bảng trong `FROM`, `JOIN`, subquery, `EXISTS`, `IN (SELECT)`, `UNION`: có điều kiện tenant đúng vị trí, hoặc neo bằng khoá ngoại từ dòng đã lọc? Id từ request dùng cho bảng phụ đã xác minh thuộc tenant chưa? Cả đường ghi (INSERT gắn id cha của công ty khác).
4. **Đường không có request**: job, cron, consumer, webhook, CLI. Tenant đến từ đâu, payload có được đối chiếu lại không?
5. **Ngoài SQL**: cache key, đường dẫn lưu trữ, tên tệp xuất, index tìm kiếm, kênh realtime: chỗ dựng khoá có tenant không?
6. **Guard tự viết**: đọc nhánh mặc định / lỗi phân tích. Câu lạ (gọi thủ tục, chuỗi động) trả "không có bảng" → cho qua? Khớp theo vị trí và phép so, hay chỉ "có xuất hiện"? Ngoại lệ có ràng bảng không?
7. **Nêu đường khai thác**: người công ty B gửi gì để chạm dòng công ty A; không nêu được → không tạo finding.

### Mẫu tìm kiếm (gợi ý)

```
# SQL: đọc cả câu
JOIN\s+\w+|IN\s*\(\s*SELECT|EXISTS\s*\(\s*SELECT

# Thoát lớp trung tâm
\.Unscoped\(\)|db\.(Raw|Exec|Query|QueryRow)\(|\.Joins\(        # Go
\$queryRaw|\$executeRaw|createQueryBuilder|\.leftJoin\(          # TS
withoutGlobalScope|DB::(raw|select|statement|table)\(|->join\(   # PHP
\.raw\(|\.extra\(|session\.execute\(|text\(["']                  # Python

# Tenant lấy từ client
(req\.(body|query|headers)|r\.Header|\$request->(input|header)|request\.(json|args|headers)).{0,40}(tenant|company|org)

# Cache key, tệp
(cache|redis|Cache::)\.?\w*(Get|Set|get|set|remember)\(
PutObject|Storage::put|upload_fileobj

# Guard fail-open / khớp lỏng
default:\s*return\s+(nil|true)|len\(tables\)\s*==\s*0
```

### Ví dụ

**Flag — CRITICAL/HIGH:**

```go
// Lọc tenant ở invoices, JOIN sang payments bằng id từ request mà không lọc
rows, _ := db.Query(`
    SELECT i.id, i.total, p.amount, p.bank_ref
    FROM invoices i
    JOIN payments p ON p.id = ?            -- payment_id của công ty khác vẫn nối được
    WHERE i.tenant_id = ? AND i.id = ?`, paymentID, tenantID, invoiceID)
```

```typescript
// Cache key thiếu tenant
const key = `report:${reportType}:${month}`;
const hit = await redis.get(key);
if (hit) return res.json(JSON.parse(hit));       // công ty B nhận báo cáo công ty A
```

```python
# Consumer tin tenant_id trong payload, tra bản ghi bằng id trần
@shared_task
def send_invoice_email(invoice_id, tenant_id):
    inv = Invoice.objects.get(id=invoice_id)
    mailer.send(tenant_settings(tenant_id).sender, inv.customer_email, render(inv))
```

```go
// Guard tự viết: không bóc được bảng thì cho qua; khớp "có giá trị ở đâu đó"
func checkTenant(sql string, args []any, tenant int64) error {
    tables := parseTables(sql)             // CALL, PREPARE, chuỗi động → rỗng
    if len(tables) == 0 { return nil }     // fail-open
    for _, a := range args { if a == tenant { return nil } }   // trùng số tình cờ cũng qua
    return errMissingTenant
}
```

**Không flag:**

```go
// Bảng con neo bằng khoá ngoại của dòng đã lọc tenant
rows, _ := db.Query(`
    SELECT l.description, l.amount
    FROM invoices i JOIN invoice_lines l ON l.invoice_id = i.id
    WHERE i.tenant_id = ? AND i.id = ?`, tenantID, invoiceID)
```

```sql
-- RLS đã chứng minh: policy + biến phiên đặt ở middleware mỗi request
CREATE POLICY tenant_rw ON invoices USING (tenant_id = current_setting('app.tenant_id')::bigint);
```

```python
# Tra trước khi biết tenant, rồi gắn tenant của dòng vừa tra
user = User.objects.get(email=email)              # đăng nhập: chưa có tenant
memberships = Membership.objects.filter(user=user, tenant_id=chosen_tenant, active=True)
```

```typescript
const key = `t:${ctx.tenantId}:report:${reportType}:${month}`;   // khoá có tenant
```

### Hướng sửa

Chỉ đề xuất, không tự áp (thêm điều kiện tenant sai chỗ có thể chặn nhầm dữ liệu thật).

1. **Lọc ở lớp trung tâm**: RLS hoặc scope bắt buộc trong repository; đường thoát (tắt scope, raw) phải có lý do ghi theo từng hàm, ràng bảng.
2. **Mỗi bảng trong câu đều có điều kiện tenant** hoặc neo bằng khoá ngoại; id từ request cho bảng phụ thì xác minh thuộc tenant trước khi dùng.
3. **Tenant luôn từ phiên / claim đã xác minh**, không từ body, query, header. Đường ghi bỏ `tenant_id` khỏi input.
4. **Job / consumer**: payload mang tenant, handler tra lại bản ghi bằng (tenant, id), dựng ngữ cảnh tenant như một request.
5. **Cache, tệp, index, kênh**: tiền tố tenant trong mọi khoá, dựng bằng một hàm chung.
6. **Guard tự viết**: không hiểu = chặn hoặc đòi ngoại lệ tường minh; khớp theo vị trí (`cột = ?` sau `WHERE` / `ON`, mọi bảng); có bộ mẫu "câu không hiểu" phải đỏ.
7. **Test hai tenant** dùng id không trùng nhau (không A=1, B=2), mỗi endpoint và mỗi job có ca "công ty B gọi bằng id của công ty A → 404".
