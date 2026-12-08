# Security Standards

Mục lục: Security by Design · Các khu vực cần kiểm soát · Quy tắc cho AI Coding Agent

---

## Security by Design

- Least Privilege.
- Defense in Depth.
- Secure Defaults.
- Zero Trust khi phù hợp.
- Threat Modeling.
- Data Minimization.
- Secure Failure.
- Auditability.

## Các khu vực cần kiểm soát

- Authentication.
- Authorization (RBAC/ABAC khi phù hợp).
- Session management.
- Secrets management.
- Input validation và output encoding.
- SQL/NoSQL/command injection.
- SSRF.
- CSRF.
- XSS.
- File upload.
- Dependency/supply-chain security.
- Encryption in transit và at rest.
- Logging và PII protection.
- Backup, restore và disaster recovery.

## Quy tắc cho AI Coding Agent

1. Không ghi secret vào source code, prompt, log hoặc test fixture.
2. Không tắt security control để làm test chạy qua.
3. Không tự ý hạ phiên bản dependency để né lỗi bảo mật.
4. Không thêm dependency chưa đánh giá nguồn gốc và giấy phép.
5. Không bỏ qua authorization ở business layer.
6. Không log token, password, private key hoặc dữ liệu cá nhân không cần thiết.
7. Báo cáo rõ security finding và giới hạn kiểm tra.
