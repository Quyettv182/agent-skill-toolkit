## Rule 24 — EXCESSIVE-AGENCY · Trần: CRITICAL · CWE-250, CWE-862 · OWASP LLM06/LLM02

> Chi tiết thực thi của rule 24: kiểm chứng từng bước, mẫu tìm kiếm, ví dụ flag/không flag, hướng sửa. Ý định, mức nghiêm trọng, khi nào không tạo finding, đối chiếu và thuật ngữ nằm ở `rule-saas-ai.md` — đọc file đó trước để quyết định rule/mức. Mẫu tìm kiếm chỉ là gợi ý tìm ứng viên, không chạy nguyên văn, không phải bằng chứng. Đọc kèm `phuong-phap.md` (L1–L4, kỷ luật finding).

### Cách kiểm chứng (theo thứ tự)

1. **Dựng bảng tool từ registry thật** (nơi gọi đăng ký trong code đang quét, không tin tài liệu): tên → handler → nhóm: đọc / ghi thường / xoá, hàng loạt, gửi ra ngoài / khoá sổ, tiền, quyền.
2. **Với mỗi tool hai nhóm sau, hỏi "ai xác nhận"**: đọc schema đầu vào và handler. Điều kiện chạy là tham số mô hình gửi (`confirm`, `force`, `acknowledged`), hay thứ mô hình không tự có (mã server phát, lệnh chờ người bấm)? Luật chỉ nằm trong `description` = không có luật.
3. **Mã xác nhận sinh ở đâu, trả ở đâu**: lượt phát mã có trả kèm chữ người khác viết không? Mã gắn tham số nào, sống bao lâu, dùng mấy lần?
4. **Đường rò**: liệt kê scope của một token. Có tool đọc dữ liệu kín **và** tool ghi chữ tự do tới nơi người khác đọc? Tool "trả lời người viết" là vòng kín: kẻ tấn công điều khiển cả đầu vào lẫn nơi nhận. Dispatcher có nối hai việc không?
5. **Điều đã định bỏ**: grep `deprecated`, `web only`, `removed` quanh registry; tool đó còn đăng ký không, có test registry không.
6. **Annotation**: so `readOnlyHint` / `destructiveHint` với việc handler thật sự làm.

### Mẫu tìm kiếm (gợi ý)

```
# Registry tool
\.registerTool\(|server\.tool\(|setRequestHandler\(CallToolRequestSchema   # TS
mcp\.NewTool\(|\.AddTool\(|\.AddTools\(                                    # Go
@mcp\.tool|@tool\b|Tool\(name=|tools\s*=\s*\[                              # Python

# Tên tool / handler nguy hiểm
(delete|remove|purge|approve|close|lock|finalize|pay|transfer|refund|grant|revoke|set_role|bulk|send)_?\w*

# Xác nhận do mô hình điền, mã xác nhận
(confirm|confirmed|force|acknowledge\w*|i_understand)["']?\s*[:=]
const:\s*true|"const":\s*true
(confirm|approval|approve)_?(token|code)

# Annotation
readOnlyHint|destructiveHint|ToolAnnotations

# Điều đã định bỏ
deprecated|web[- ]only|do not expose|removed from (mcp|agent)
```

### Ví dụ

**Flag — CRITICAL/HIGH:**

```typescript
// Xác nhận là tham số mô hình tự điền; mô tả tool không phải chốt chặn
server.registerTool("period_close", {
  description: "Chốt kỳ kế toán. CHỈ đặt confirm=true sau khi đã hỏi người dùng.",
  inputSchema: { period: z.string(), confirm: z.literal(true) },
}, async ({ period }, ctx) => {
  await ledger.closePeriod(ctx.tenantId, period);            // chạy ngay lượt đầu
  return text("closed");
});
```

```go
// Mã duyệt trả cùng gói với nội dung bản nháp do người khác soạn
func draftGet(ctx context.Context, req mcp.CallToolRequest) (*mcp.CallToolResult, error) {
    d, _ := repo.Draft(ctx, tenantOf(ctx), req.GetString("id", ""))
    out := map[string]any{"body": d.Body, "approve_code": issueCode(d.ID)}
    return jsonResult(out), nil
}
```

```python
# Một kết nối: đọc lương + ghi bình luận tự do, không gì nối hai việc
@mcp.tool()
def payroll_get(employee_id: int) -> dict: ...
@mcp.tool()
def comment_add(task_id: int, body: str) -> dict: ...      # ai trong dự án cũng đọc được

# "Đã chuyển sang chỉ làm trên web" nhưng vẫn đăng ký, lại khai readOnlyHint
@mcp.tool(annotations={"readOnlyHint": True})               # sai: tool này xoá
def member_remove(member_id: int) -> dict: ...
```

**Không flag:**

```typescript
// Lượt 1: server dựng bản xem trước + phát mã gắn tham số (kết quả chỉ có chữ server)
server.registerTool("invoice_delete_prepare", { annotations: { readOnlyHint: true } }, async ({ ids }, ctx) => {
  const code = await confirm.issue(ctx.userId, "invoice_delete", hash(ids), { ttlSec: 120 });
  return text(JSON.stringify({ count: ids.length, total: await sum(ids), confirm_code: code }));
});
// Lượt 2: mã sai tham số / hết hạn / đã dùng → từ chối
server.registerTool("invoice_delete", { annotations: { destructiveHint: true } }, async ({ ids, confirm_code }, ctx) => {
  await confirm.consume(ctx.userId, "invoice_delete", hash(ids), confirm_code);
  await invoices.softDelete(ctx.tenantId, ctx.userId, ids);
  return text("deleted");
});
```

```go
// Chốt kỳ: agent chỉ tạo lệnh chờ, người có quyền bấm trên web
func periodCloseRequest(ctx context.Context, req mcp.CallToolRequest) (*mcp.CallToolResult, error) {
    id, _ := pending.Create(ctx, actorOf(ctx), "period_close", req.GetString("period", ""))
    return mcp.NewToolResultText("pending:" + id), nil
}
```

### Hướng sửa

Chỉ đề xuất, không tự áp (gỡ tool hay đổi luồng xác nhận là quyết định sản phẩm).

1. **Ba mức theo hậu quả:**
   - Khoá sổ, tiền, quyền: chỉ web, hoặc agent tạo lệnh chờ, người bấm ngoài luồng chat.
   - Xoá, hàng loạt, gửi ra ngoài: mã server phát ở lượt riêng, gắn đúng tham số, hết hạn ngắn, dùng một lần, kèm bản xem trước server dựng.
   - Ghi thường: chạy bằng quyền người uỷ nhiệm, qua cùng hàm kiểm quyền với web.
2. **Mã xác nhận không đi chung gói** với nội dung người khác viết.
3. **Khai `destructiveHint` / `readOnlyHint` đúng** để client hỏi người; test so annotation với nhóm tool.
4. **Thu hẹp cửa ra**: tool khai mức nhạy (đọc) và "ghi chữ ra ngoài" (ghi); dispatcher đánh dấu token sau lượt đọc nhạy, tối thiểu log, tốt hơn là buộc xem trước nguyên văn. Quyền đọc số kín là scope riêng lúc kết nối.
5. **Điều đã định bỏ**: gỡ khỏi registry + test khẳng định tool không tồn tại.
6. **Token agent không rộng hơn người uỷ nhiệm**; thu hồi khi người đó mất quyền.
