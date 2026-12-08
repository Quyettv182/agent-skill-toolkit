# DevOps, Observability và Reliability Engineering

Mục lục: Twelve-Factor App · Observability · SLI/SLO/Error Budget · CI/CD · Infrastructure as Code

---

## Twelve-Factor App

Tham khảo các nguyên tắc về codebase, dependencies, config, backing services, build/release/run, processes, port binding, concurrency, disposability, dev/prod parity, logs và admin processes. Áp dụng linh hoạt theo nền tảng hiện đại; không coi mọi yếu tố là luật cứng cho mọi workload.

## Observability

Ba tín hiệu cơ bản:
- **Logs:** Sự kiện có cấu trúc.
- **Metrics:** Số liệu định lượng.
- **Traces:** Đường đi của request qua nhiều thành phần.

Dùng correlation ID/trace ID xuyên boundary. Không đưa dữ liệu nhạy cảm vào telemetry.

## SLI, SLO và Error Budget

- **SLI:** Chỉ số phản ánh chất lượng dịch vụ.
- **SLO:** Mục tiêu chất lượng trong khoảng thời gian.
- **SLA:** Cam kết dịch vụ với bên liên quan/khách hàng.
- **Error Budget:** Mức lỗi có thể chấp nhận theo SLO.

Định nghĩa theo trải nghiệm người dùng, không chỉ theo CPU/RAM.

## CI/CD

Pipeline nên có:
1. Formatting và lint.
2. Unit tests.
3. Build.
4. Integration/contract tests phù hợp.
5. Static analysis và dependency/security scan.
6. Architecture checks.
7. Artifact packaging.
8. Deployment theo môi trường.
9. Smoke test và rollback strategy.

## Infrastructure as Code

Quản lý hạ tầng bằng code khi phù hợp; review thay đổi, kiểm soát state, secrets, drift và quyền triển khai.
