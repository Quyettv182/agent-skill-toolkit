# Testing và Architecture Fitness Functions

Mục lục: Testing Pyramid · Architecture Fitness Functions · Công cụ tham khảo

(Definition of Done nằm trong SKILL.md §6.)

---

## Testing Pyramid

- **Unit Tests:** Nhiều, nhanh, kiểm tra logic nhỏ.
- **Integration Tests:** Kiểm tra database, queue, API và boundary thực.
- **Contract Tests:** Kiểm tra tính tương thích giữa provider/consumer.
- **End-to-End Tests:** Kiểm tra luồng người dùng quan trọng; giữ số lượng hợp lý.
- **Performance/Load Tests:** Kiểm tra latency, throughput và giới hạn tải.
- **Security Tests:** SAST, DAST, dependency scanning và kiểm thử theo rủi ro.

Test cả failure path, không chỉ happy path.

## Architecture Fitness Functions

Chuyển quy tắc kiến trúc thành kiểm tra tự động, ví dụ:

- Domain không import Infrastructure.
- Không có circular dependency.
- Module không truy cập private internals của module khác.
- Controller không chứa business logic phức tạp.
- Mọi endpoint nhạy cảm có authorization.
- Mọi outbound HTTP call có timeout.
- Consumer message có cơ chế idempotency phù hợp.
- Không có secret trong repository.
- API contract không bị breaking change ngoài kế hoạch.

## Công cụ tham khảo

| Công cụ | Dùng cho |
|---|---|
| ArchUnit | Java architecture tests |
| dependency-cruiser | JavaScript/TypeScript dependency rules |
| ESLint | JavaScript/TypeScript linting và import constraints |
| NetArchTest | .NET architecture tests |
| Testcontainers | Integration test với dependency thực |
| Pact | Consumer-driven contract testing |
| Playwright | Browser/E2E testing |
| SonarQube | Static analysis và code quality |

Công cụ cụ thể phụ thuộc ngôn ngữ và stack. Không áp đặt một công cụ cho mọi repository — ưu tiên công cụ repo đang dùng.
