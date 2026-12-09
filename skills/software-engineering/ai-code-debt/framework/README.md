# BỘ KHUNG GỠ NỢ KỸ THUẬT AI

Bộ khung dùng lại cho các sản phẩm/tool sau này, rút ra từ một pilot gỡ nợ thật ngày 2026-11-02 (chi tiết nguồn gốc ở personal overlay của skill).

## Thành phần

| File | Dùng để |
|---|---|
| `PLAYBOOK.md` | Quy trình 5 bước: đóng băng nguồn → phân loại nợ 10 lớp → sửa theo lớp kèm test → đồng bộ tài liệu → bàn giao có mapping |
| `CHECKLIST.md` | Checklist quét theo 10 lớp: bảo mật, dữ liệu bền, cấu hình, đúng đắn logic, phục hồi lỗi, hiệu năng, nhất quán tài liệu, kiểm thử được, vệ sinh, giấy phép |
| `templates/config-env.js` | Cấu hình qua env, token quản trị sinh an toàn, so token chống timing attack |
| `templates/atomic-json-store.js` | Lưu JSON nguyên tử (tmp + rename), bản .bak, nạp dự phòng, móc cắt tỉa |
| `templates/sanitize-vi.js` | Làm sạch văn bản tiếng Việt, khớp từ khoá theo token trọn từ, lọc URL avatar, escapeHtml |
| `templates/settings-schema.js` | Settings có schema thay cho spread tự do |
| `templates/rpc-guard.js` | Phân tầng PUBLIC/CONTROL cho RPC, CORS allowlist, chặn SSRF theo host |
| `templates/worker-supervisor.js` | Tiến trình con thường trú có tự restart với backoff, giao thức JSON từng dòng |
| `templates/event-aggregator.js` | Gộp sự kiện tần suất cao, broadcast state có coalesce, memo render theo chữ ký |
| `templates/env.example` | Mẫu khai báo biến môi trường |
| `tests/templates.test.js` | 5 test kiểm chứng các template — chạy `node --test tests/templates.test.js` |

## Pilot đã áp dụng

Một repo RPC live đã gỡ nợ bằng bộ khung này: 38 bản vá, 8/8 test đạt, boot test xác nhận method điều khiển bị chặn khi thiếu token (401), SSRF bị chặn, settings bị kẹp đúng schema, state ghi nguyên tử có .bak. Chi tiết nguồn gốc (tên repo, đường dẫn bản gỡ nợ, bảng mapping đầy đủ) ở personal overlay của skill.

## Cách dùng cho sản phẩm tiếp theo

1. Đọc PLAYBOOK, quét CHECKLIST trên codebase mới, ghi phát hiện theo từng lớp.
2. Copy template tương ứng vào dự án, đổi tên/hằng số cho khớp miền nghiệp vụ.
3. Viết test bắt lỗi cũ trước khi sửa, sửa xong chạy lại toàn bộ test.
4. Đóng gói bàn giao bằng bảng mapping như pilot.

Kỹ năng Muse tương ứng: `ai-code-debt` — các phiên làm việc sau có thể tìm thấy qua tìm kiếm kỹ năng khi gặp codebase do AI sinh.
