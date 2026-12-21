## Rule 27 — EXCESSIVE-DATA-EXPOSURE · Trần: HIGH · CWE-200, CWE-213 · OWASP API3:2023, LLM02:2025

> Chi tiết thực thi của rule 27: kiểm chứng từng bước, mẫu tìm kiếm, ví dụ flag/không flag, hướng sửa. Ý định, mức nghiêm trọng, khi nào không tạo finding, đối chiếu và thuật ngữ nằm ở `rule-saas-ai.md` — đọc file đó trước để quyết định rule/mức. Mẫu tìm kiếm chỉ là gợi ý tìm ứng viên, không chạy nguyên văn, không phải bằng chứng. Đọc kèm `phuong-phap.md` (L1–L4, kỷ luật finding).

### Cách kiểm chứng (theo thứ tự)

1. **Lập danh sách trường nhạy.** Bí mật xác thực: luôn nhạy. Trường nghiệp vụ: tìm nơi code **đã che** (hàm `mask*`, `canView*`, quyền `view_salary`, nhánh gán `null` theo vai) hoặc context dự án: mỗi nơi che cho biết một trường có luật xem.
2. **Với mỗi trường nhạy, liệt kê mọi cửa ra**: chi tiết, danh sách, tìm kiếm, xuất tệp, báo cáo, bản chụp / cache, thông báo, webhook, kết quả tool agent, nhật ký thay đổi, và **phản hồi của mọi lệnh ghi**. Cửa không gọi hàm che = ứng viên.
3. **Soát riêng lệnh ghi.** Có vai / token chỉ ghi không? Phản hồi gồm gì ngoài id + trạng thái? Có qua cùng hàm che của đường đọc không? Rà **mọi** lệnh ghi của khu.
4. **Soát serialize.** Handler trả thẳng entity / dòng DB (`SELECT *`, `RETURNING *`)? Đọc struct / model: tag JSON, danh sách ẩn, quan hệ nạp kèm (`user` lồng trong `comment`).
5. **Bản chụp và xuất.** Lưu giá trị hay tham chiếu? Quyền đọc bản chụp / tệp xuất so với quyền xem trường.
6. **Nêu ai thấy gì**: vai X gọi Y nhận trường Z mà luật ở file:dòng chặn. Không chỉ ra được người nhận thiếu quyền → không tạo finding.
7. **Header cache**: xem middleware chung trước khi kết luận thiếu.

### Mẫu tìm kiếm (gợi ý)

```
# Trả thẳng model / dòng DB
json\.NewEncoder\(\w+\)\.Encode\(|json:"(password|hash|secret|salary|tax)              # Go
res\.(json|send)\(\s*(user|row|rows|result|saved|updated|record)|RETURNING \*          # TS
model_to_dict\(|fields\s*=\s*["']__all__|jsonify\(\w+\)|\.dict\(\)|\.model_dump\(\)     # Python
SELECT \*

# Tên trường nhạy
password_?hash|totp_?secret|recovery_?code|api_?key|refresh_?token
salary|payroll|tax_?(id|code)|bank_?account|cost_?price|budget|balance

# Nơi đã che (nguồn của luật)
mask\w*\(|redact\w*\(|canView\w*|can_view_\w+|view_(salary|finance)

# Xuất / bản chụp / header
export|csv\.NewWriter|xlsx|to_csv|snapshot|Cache-Control|no-store
```

### Ví dụ

**Flag — HIGH/MEDIUM:**

```go
// Trả nguyên struct: password_hash, totp_secret, salary cho mọi thành viên
type Employee struct {
    ID           int64  `json:"id"`
    Name         string `json:"name"`
    PasswordHash string `json:"password_hash"`
    TOTPSecret   string `json:"totp_secret"`
    Salary       int64  `json:"salary"`
}
func (h *Handler) ListEmployees(w http.ResponseWriter, r *http.Request) {
    rows, _ := h.repo.List(r.Context(), tenantOf(r))
    json.NewEncoder(w).Encode(rows)
}
```

```typescript
// Lệnh ghi thành cửa đọc: token chỉ ghi nhận về số kế hoạch và số kỳ trước
router.put("/actuals/:lineId", requireScope("actuals:write"), async (req, res) => {
  const saved = await actuals.upsert(req.tenantId, req.params.lineId, req.body.amount);
  const line = await budget.line(req.tenantId, req.params.lineId);      // đường đọc cần budget:read
  res.json({ ...saved, planned: line.planned, previous: line.lastPeriod, variance: saved.amount - line.planned });
});
```

```python
# Màn chi tiết che lương theo quyền, đường xuất thì không
def employee_detail(request, pk):
    e = get_employee(request, pk)
    return JsonResponse(mask_salary(e, request.user))

def export_employees(request):                     # mọi trưởng nhóm đều có quyền xuất
    rows = Employee.objects.filter(tenant=request.tenant).values()
    return csv_response(rows)                      # salary, tax_code ra nguyên
```

**Không flag:**

```go
// DTO liệt kê trường; lương chỉ điền khi người gọi được xem, kèm cờ "đã che"
type EmployeeDTO struct {
    ID           int64  `json:"id"`
    Name         string `json:"name"`
    Salary       *int64 `json:"salary,omitempty"`
    SalaryMasked bool   `json:"salary_masked"`
}
```

```typescript
// Lệnh ghi chỉ trả định danh + trạng thái + chính giá trị vừa gửi
res.json({ id: saved.id, status: "saved", amount: saved.amount });
```

```python
class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ["id", "name", "avatar_url"]          # allowlist, không có trường nhạy
```

### Hướng sửa

Chỉ đề xuất, không tự áp (đổi hình dạng phản hồi có thể làm hỏng client; luật che là luật nghiệp vụ).

1. **DTO / serializer allowlist cho mọi phản hồi**; không trả entity. Bí mật xác thực loại ở tầng model.
2. **Một hàm che ở lõi** nhận (bản ghi, người gọi), mọi cửa ra đều gọi: chi tiết, danh sách, xuất, tool agent, thông báo. API trả cờ "trường bị che" để client không nhầm "che" với "trống".
3. **Phản hồi lệnh ghi đi qua cùng luật đọc** của người gọi: không đọc được thì chỉ trả id + trạng thái; cảnh báo không kèm số. Buộc phải trả mã so sánh cho người chỉ ghi thì đặt trần lượt ghi cùng ô.
4. **Ghi một phần** (PATCH, tool "chỉ gửi ô đổi"): trường người gọi không được xem thì bỏ đầu vào, giữ giá trị DB; nhật ký cũ → mới chỉ ghi trường người đó được xem.
5. **Bản chụp / xuất**: lưu tham chiếu rồi đọc lại qua cửa có luật che; buộc lưu giá trị thì lưu kèm kết quả luật che lúc chụp. Quyền xuất không rộng hơn quyền xem trường.
6. **`Cache-Control: no-store`** ở middleware chung cho mọi phản hồi đã đăng nhập.
7. **Test**: vai không có quyền xem → mọi cửa ra không có trường đó; kết nối chỉ ghi → phản hồi không có số nào khác giá trị nó gửi.
