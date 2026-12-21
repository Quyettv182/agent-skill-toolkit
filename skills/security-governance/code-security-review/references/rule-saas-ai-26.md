## Rule 26 — AUTHZ-PATH-PARITY · Trần: CRITICAL · CWE-863, CWE-285 · OWASP API5:2023, A01:2021

> Chi tiết thực thi của rule 26: kiểm chứng từng bước, mẫu tìm kiếm, ví dụ flag/không flag, hướng sửa. Ý định, mức nghiêm trọng, khi nào không tạo finding, đối chiếu và thuật ngữ nằm ở `rule-saas-ai.md` — đọc file đó trước để quyết định rule/mức. Mẫu tìm kiếm chỉ là gợi ý tìm ứng viên, không chạy nguyên văn, không phải bằng chứng. Đọc kèm `phuong-phap.md` (L1–L4, kỷ luật finding).

### Cách kiểm chứng (BẮT BUỘC theo thứ tự)

1. **Chọn đối tượng đáng soát**: bảng quyền / vai / thành viên, tiền, bản ghi có trạng thái khoá / duyệt, cấu hình dùng chung. Ưu tiên nơi code đã có luật tường minh (`if !isOwner`, `status == "locked"`, `canGrant(...)`): có luật mới có thứ để lệch.
2. **Liệt kê MỌI đường ghi tới đối tượng.** Grep tên bảng, hàm repository, model trên toàn repo. Các loại: web handler; API công khai; hàng loạt; import; khôi phục / hoàn tác; sao chép / nhân bản / mẫu; đồng bộ từ module khác; tool agent / MCP; job / consumer; webhook. Ẩn, gộp, xoá cha, chuyển nhóm cũng là ghi.
3. **Lập bảng so**: mỗi đường → luật kiểm ở đâu (route / handler / lõi / không có) → bằng danh tính nào (người gọi thật hay hệ thống). Đường chính là chuẩn.
4. **Luật ở tầng nào**: hàm ghi lõi mọi đường đi qua → an toàn. Handler hoặc frontend → đọc từng đường còn lại, không đoán theo tên.
5. **Hộp chọn so với lệnh ghi**: lệnh ghi có xác minh id gửi lên bằng **cùng hàm** lọc của danh sách không?
6. **Đường chép**: có mang quyền đặc biệt không? Người bấm có được cấp loại quyền đó, có cấp vượt quyền của mình không?
7. **Viết finding**: mỗi đường lệch một finding, nêu (a) đường chính + luật, file:dòng; (b) đường phụ thiếu, file:dòng; (c) vai nào làm được gì mà luật cấm. Thiếu (a) → không tạo finding.

Quét theo diff: vẫn tìm các đường còn lại ngoài diff để so (đọc rộng, chỉ báo lỗi trong phạm vi).

### Mẫu tìm kiếm (gợi ý)

```
# Động từ của đường phụ
restore|undo|revert|clone|duplicate|replicate|copy_?(from|perm|role)|template
import|bulk|batch|sync|cascade|merge|archive|hide|move|reassign|recalc

(router|app)\.(post|put|patch|delete)\([^)]*(restore|copy|clone|import|bulk|sync)   # TS
def (restore|clone|copy|import_|bulk_|sync_)\w*\(|bulk_create\(|bulk_update\(       # Python
\.registerTool\(|mcp\.NewTool\(|@mcp\.tool                                          # tool agent

# Mọi nơi ghi vào bảng đang xét (thay <table>, <Model>)
(INSERT INTO|UPDATE|DELETE FROM)\s+<table>|<Model>(\.objects)?\.(create|update|save|delete)

# Luật ở đường chính
isOwner|is_owner|canGrant|can_grant|authorize\(|status\s*[!=]=+\s*["'](locked|closed|approved)

# Luật chỉ ở frontend / danh sách chọn
:disabled=|options\.filter\(|/options|/choices
```

### Ví dụ

**Flag — CRITICAL/HIGH:**

```go
// Đường chính: chỉ chủ được cấp quyền xem tài chính
func (s *PermService) Save(ctx context.Context, actor Actor, target int64, perms []string) error {
    if contains(perms, "finance.view") && !actor.IsOwner { return ErrForbidden }
    return s.repo.Replace(ctx, actor.TenantID, target, perms)
}

// Đường phụ: quản lý bấm "sao chép quyền" → chép nguyên bộ, mang finance.view sang người mới
func (s *PermService) CopyFrom(ctx context.Context, actor Actor, from, to int64) error {
    if !actor.IsManager { return ErrForbidden }
    perms, _ := s.repo.List(ctx, actor.TenantID, from)
    return s.repo.Replace(ctx, actor.TenantID, to, perms)
}
```

```typescript
// Đường chính chặn sửa hoá đơn đã khoá
router.patch("/invoices/:id", auth, async (req, res) => {
  const inv = await invoices.get(req.tenantId, req.params.id);
  if (inv.status === "locked") return res.status(409).end();
  /* ... */
});
// Đường phụ: khôi phục phiên bản cũ ghi đè chính hoá đơn đó, không kiểm trạng thái
router.post("/invoices/:id/versions/:v/restore", auth, async (req, res) => {
  const old = await versions.get(req.tenantId, req.params.id, req.params.v);
  await invoices.overwrite(req.tenantId, req.params.id, old.data);
  res.json({ ok: true });
});
```

```python
# Hộp chọn lọc theo phòng của người gọi…
def approver_options(request):
    return JsonResponse(list(visible_approvers(request.user).values("id", "name")), safe=False)

# …lệnh ghi nhận id bất kỳ
def task_create(request):
    Task.objects.create(tenant=request.tenant, approver_id=request.POST["approver_id"], ...)
```

**Không flag:**

```go
// Luật nằm ở hàm ghi lõi; mọi đường (lưu, chép, import, tool agent) đều đi qua
func (s *PermService) write(ctx context.Context, actor Actor, target int64, perms []string) error {
    for _, p := range perms {
        if special[p] && !actor.IsOwner { return ErrForbidden }
        if !actor.Has(p) { return ErrGrantBeyondOwn }
    }
    return s.repo.Replace(ctx, actor.TenantID, target, perms)
}
func (s *PermService) CopyFrom(ctx context.Context, actor Actor, from, to int64) error {
    perms, _ := s.repo.List(ctx, actor.TenantID, from)
    return s.write(ctx, actor, to, withoutSpecial(perms))   // đường chép mặc định bỏ quyền đặc biệt
}
```

### Hướng sửa

Chỉ đề xuất, không tự áp (thêm kiểm quyền bằng máy dễ chặn nhầm người dùng thật).

1. **Đưa luật xuống hàm ghi lõi** mà mọi đường đi qua; handler, tool agent, job chỉ gọi hàm đó. Không để repository ghi thẳng lộ ra ngoài tầng dịch vụ.
2. **Luật cấp quyền gồm hai vế**: ai được cấp loại quyền này, và không cấp vượt quyền của người cấp. Đường chép mặc định bỏ quyền đặc biệt và nói rõ trên giao diện.
3. **Danh sách chọn và lệnh ghi dùng chung một hàm**: lệnh ghi xác minh id gửi lên bằng đúng hàm lọc của danh sách.
4. **Liệt kê mọi thao tác làm bản ghi đã khoá biến mất hoặc đổi nghĩa** (ẩn, gộp, xoá cha, khôi phục, tính lại) và cho đi qua cùng hàm kiểm.
5. **Đồng bộ liên khu**: khoá dòng trạng thái của khu đích trước khi ghi; khu đích đang cần kiểm soát thì chỉ gắn cờ "cần xem lại" cho người có quyền ở đó.
6. **Test theo hệ quả, không theo tên API**: mỗi hàm ghi vào bảng quyền có ca "người mẫu có quyền đặc biệt"; mỗi đường ghi vào bản đã khoá có ca "vai thấp gọi → từ chối".
