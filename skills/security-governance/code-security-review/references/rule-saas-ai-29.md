## Rule 29 — SENSITIVE-DATA-IN-LOGS · Trần: HIGH · CWE-532, CWE-117, CWE-779 · OWASP A09:2021

> Chi tiết thực thi của rule 29: kiểm chứng từng bước, mẫu tìm kiếm, ví dụ flag/không flag, hướng sửa. Ý định, mức nghiêm trọng, khi nào không tạo finding, đối chiếu và thuật ngữ nằm ở `rule-saas-ai.md` — đọc file đó trước để quyết định rule/mức. Mẫu tìm kiếm chỉ là gợi ý tìm ứng viên, không chạy nguyên văn, không phải bằng chứng. Đọc kèm `phuong-phap.md` (L1–L4, kỷ luật finding).

### Cách kiểm chứng (theo thứ tự)

1. **Tìm điểm ghi chung** trước: middleware log request, dispatcher RPC / tool, interceptor HTTP client, handler lỗi toàn cục, hàm `audit()`.
2. **Xác định cái gì được ghi**: nguyên body? nguyên struct? header? Có hàm che không, che theo allowlist hay theo tên khoá?
3. **Đối chiếu endpoint nhạy** sau điểm ghi đó: đăng nhập, reset, 2FA, lương, thuế, thanh toán. Bộ lọc có bắt được tên trường nhạy không (`amount`, `tax_code`, `code` không giống secret).
4. **Log lỗi**: `log(err)` với lỗi từ adapter ngoài. Lỗi đó chứa gì (địa chỉ nhận, URL có token, body)?
5. **Ai đọc được**: log file / stdout hay bảng nhật ký có màn xem (vai nào).
6. **Độ tin của nhật ký**: grep `UPDATE` / `DELETE` trên bảng nhật ký; đọc GRANT trong migration; khoá nối sự kiện lấy từ đâu.
7. **Log injection**: chỉ khi logger ghi dòng chữ tự do và giá trị đến từ request.
8. Finding nêu: trường nào, ghi ở đâu, ai đọc được mà lẽ ra không được.

### Mẫu tìm kiếm (gợi ý)

```
# Điểm ghi chung
(log|logger|slog|zap|logrus)\.\w+\(.*(Body|body|payload|params|args|headers?|req\b|request\b)
console\.(log|info|error)\(.*(req\.body|req\.headers|JSON\.stringify)     # TS / JS
(logging|logger)\.\w+\(.*(request\.(data|body|POST|headers)|kwargs)       # Python
%\+v|%#v|json\.Marshal\(.*(req|input|params)                              # Go: in nguyên struct
audit|activity_log|call_log

# Trường nhạy đi vào log
(log|logger|console|logging)\S*\(.*(password|secret|token|otp|cvv|card|authorization|cookie|salary|tax)

# Lỗi bên thứ ba, id do client gửi
X-Request-I[Dd]|X-Correlation-I[Dd]|traceparent

# Nhật ký sửa được
(UPDATE|DELETE FROM)\s+\w*(audit|activity|history|log)\w*
GRANT\s+ALL|GRANT .*(UPDATE|DELETE).* ON
```

### Ví dụ

**Flag:**

```go
// Dispatcher chung ghi nguyên tham số; chỉ bỏ khoá tên giống secret → HIGH
func (d *Dispatcher) Call(ctx context.Context, name string, args map[string]any) (any, error) {
    safe := dropKeys(args, "password", "token")
    d.calls.Insert(ctx, name, mustJSON(safe))   // tool nhập lương: {"employee_id":7,"gross":42000000,"tax_code":"..."} nằm nguyên
    return d.tools[name].Run(ctx, args)
}
```

```typescript
// Log body của mọi request, gồm /login và /reset-password → HIGH
app.use((req, _res, next) => { logger.info('req', { path: req.path, body: req.body }); next(); });
```

```python
# Log injection: username có "\n2026-01-01 INFO login ok user=admin" → MEDIUM
logging.info("login failed user=" + request.form["username"])

# Khoá nối sự kiện kiểm toán lấy từ header client → MEDIUM
audit.write(correlation_id=request.headers.get("X-Request-Id"), action="export")
```

**Không flag:**

```go
// Chỉ ghi khung: định danh, kỳ, số phần tử
d.calls.Insert(ctx, name, fmt.Sprintf(`{"period":%q,"rows":%d,"bytes":%d}`, in.Period, len(in.Rows), size))
```

```typescript
logger.info('login failed', { userId: user.id, reason: 'bad_password' });   // không có mật khẩu
logger.info('card saved', { last4: card.number.slice(-4) });
```

### Hướng sửa

1. **Allowlist, không blocklist**: mỗi endpoint / tool khai trường nào được ghi; mặc định chỉ ghi khung (định danh, số phần tử, kích thước). Endpoint lạ chỉ ghi kích thước.
2. Lọc theo tên khoá chỉ là lớp thứ hai.
3. Adapter ngoài (thư, thanh toán) che email / token trong lỗi trước khi trả lên; tầng trên chỉ log mã lỗi + id.
4. Nhật ký chỉ nhận giá trị vô hướng, cắt theo độ dài cột; giá trị lồng ghi "có đổi".
5. Dùng logger có cấu trúc; nếu ghi dòng chữ thì thay ký tự xuống dòng / điều khiển bằng khoảng trắng.
6. Id kiểm toán do server sinh; id của client lưu ở trường riêng, đã giới hạn độ dài và ký tự.
7. User DB của app chỉ `INSERT` / `SELECT` trên bảng nhật ký; kiểm quyền lúc khởi động.
8. Sự kiện kích hoạt từ ngoài có trần theo tài khoản / ngày.
9. Test: gọi endpoint với giá trị đánh dấu rồi tìm giá trị đó trong log và bảng nhật ký, phải không thấy.

Đã lỡ ghi secret vào log: **xoay secret**, không chỉ xoá dòng log.
