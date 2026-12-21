## Rule 28 — BUSINESS-STATE-INTEGRITY · Trần: CRITICAL · CWE-840, CWE-841, CWE-837 · OWASP API6:2023, A04:2021

> Chi tiết thực thi của rule 28: kiểm chứng từng bước, mẫu tìm kiếm, ví dụ flag/không flag, hướng sửa. Ý định, mức nghiêm trọng, khi nào không tạo finding, đối chiếu và thuật ngữ nằm ở `rule-saas-ai.md` — đọc file đó trước để quyết định rule/mức. Mẫu tìm kiếm chỉ là gợi ý tìm ứng viên, không chạy nguyên văn, không phải bằng chứng. Đọc kèm `phuong-phap.md` (L1–L4, kỷ luật finding).

### Cách kiểm chứng (theo thứ tự)

1. **Lập danh sách bất biến**: từ file luật; không có thì grep cột trạng thái / khoá, đọc hàm kiểm của đường sửa chính.
2. **Liệt kê mọi đường ghi** vào bảng có bất biến và bảng cha / con: handler, import, job, đồng bộ, khôi phục, gộp, tính lại, tool của agent. So từng đường với hàm kiểm của đường chính. Hỏi theo hệ quả ("sau thao tác này số đã chốt có đổi không?"), không theo tên API.
3. **Cổng chặn**: câu đếm điều kiện có lọc `enabled` / `deleted_at IS NULL` không? Ai tắt được phần tử?
4. **Kỳ khoá**: ngày của bản ghi mới lấy từ đâu; server có so với kỳ khoá không; import có qua cùng chỗ kiểm?
5. **Webhook**: tìm khoá chống trùng; kiểm và ghi có nguyên tử không? Nhà cung cấp tự gửi lại khi timeout, không cần attacker.
6. **Chuyển trạng thái**: mỗi `SET status = X` có `WHERE status IN (nguồn hợp lệ)` hoặc kiểm trong cùng transaction không?
7. **Tổng tiền**: câu SUM có JOIN bảng 1-n làm một dòng ra hai lần không?
8. Finding nêu: bất biến nào, đường nào, vai nào, chuỗi bước, hệ quả.

### Mẫu tìm kiếm (gợi ý)

```
# Bất biến và hàm kiểm
locked_at|closed_at|is_locked|is_closed|finalized|posted_at|period_lock
status\s*(==|===|=|!=)\s*['"](closed|locked|paid|approved|posted|issued|final)
(ensure|assert|check)_?(Open|NotLocked|Editable)

# Đường phụ
(func|function|def|async)\s.*(restore|revert|merge|archive|hide|bulk|import|sync|recalc|recompute|backfill)

# Webhook và chuyển trạng thái
webhook|callback|ipn|notify_url
idempotency|event_id|ON CONFLICT|INSERT IGNORE|ON DUPLICATE
UPDATE\s+\w+\s+SET\s+status\s*=        # có WHERE status = nguồn không?
\.(status|state)\s*=\s*(req|request|body|input)

# Đếm đôi
SUM\(.*JOIN\s+\w*(tag|label|group|categor|item|line)
```

### Ví dụ

**Flag:**

```go
// Đường chính có kiểm kỳ khoá
func (s *EntryService) Update(ctx context.Context, e Entry) error {
    if err := s.periods.EnsureOpen(ctx, e.PostedOn); err != nil { return err }
    return s.repo.Update(ctx, e)
}
// Đường phụ: khôi phục phiên bản cũ ghi thẳng, không kiểm kỳ → HIGH
func (s *EntryService) RestoreVersion(ctx context.Context, id, ver int64) error {
    old, _ := s.versions.Get(ctx, id, ver)
    return s.repo.Update(ctx, old.Entry)
}
```

```typescript
// Webhook thanh toán: kiểm và ghi tách rời, không khoá chống trùng → CRITICAL
app.post('/hooks/payment', verifySignature, async (req, res) => {
  const order = await Order.findByPk(req.body.order_id);
  await Wallet.increment('balance', { by: req.body.amount, where: { userId: order.userId } });
  await order.update({ status: 'paid' });        // gửi lại sự kiện → cộng lần hai
  res.sendStatus(200);
});
```

```php
// Cổng chặn chỉ đếm mục đang bật → tắt mục chưa rà rồi chốt → HIGH
$pending = Item::where('period_id', $id)->where('enabled', 1)->where('reviewed', 0)->count();
if ($pending === 0) { $period->update(['closed_at' => now()]); }
```

```python
# Đếm đôi: hoá đơn có 2 nhãn ra 2 dòng → tổng công nợ sai → HIGH
total = db.execute("""SELECT SUM(i.amount) FROM invoices i
    JOIN invoice_tags t ON t.invoice_id = i.id WHERE i.customer_id = %s""", [cid])
```

**Không flag:**

```typescript
// INSERT mã sự kiện vào cột UNIQUE trước, trùng thì dừng
try { await ProcessedEvent.create({ eventId: req.body.id }); }
catch (e) { if (isUniqueViolation(e)) return res.sendStatus(200); throw e; }
```

```go
// Chuyển trạng thái có điều kiện nguồn + kiểm số dòng đổi
res, _ := tx.Exec(`UPDATE refunds SET status='done' WHERE id=? AND status='approved'`, id)
if n, _ := res.RowsAffected(); n == 0 { return ErrInvalidState }
```

### Hướng sửa

Chỉ đề xuất, không tự áp (nhóm logic: sửa máy dễ chặn nhầm thao tác hợp lệ).

1. Một hàm ghi duy nhất cho bảng có bất biến; mọi đường (sửa, ẩn, gộp, khôi phục, import, tính lại, tool agent) đi qua hàm đó. Hàm tự so cũ – mới và ghi lịch sử khi giá trị đã chốt đổi, bất kể ai gọi.
2. Kỳ khoá kiểm ở tầng ghi theo ngày của bản ghi (server tính), không ở form.
3. Cổng chặn đếm cả phần tử đang tắt nhưng đã từng đủ điều kiện, hoặc cấm tắt khi còn việc chặn.
4. Webhook: bảng sự kiện đã xử lý có UNIQUE theo mã của nhà cung cấp, INSERT trước rồi xử lý trong cùng transaction.
5. Chuyển trạng thái bằng `UPDATE … WHERE status = <nguồn>` và kiểm số dòng đổi.
6. Tổng tiền: SUM trên bảng gốc, lọc nhóm bằng `EXISTS` thay vì JOIN 1-n.
7. Test theo hệ quả: chốt kỳ, chạy từng đường phụ, số đã chốt phải giữ nguyên.
