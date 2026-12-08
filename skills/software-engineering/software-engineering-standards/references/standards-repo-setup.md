# Dựng Standards Repository dùng chung & lộ trình triển khai

Chỉ đọc file này khi người dùng muốn dựng một repository tiêu chuẩn dùng chung cho nhiều dự án, hoặc tích hợp bộ tiêu chuẩn vào một dự án.

Mục lục: 1. Cấu trúc repository tiêu chuẩn · 2. Tích hợp vào dự án · 3. Lộ trình triển khai · 4. Chỉ số nên theo dõi

---

## 1. Cấu trúc repository tiêu chuẩn

Đề xuất repository dùng chung: `company-engineering-standards`.

```text
company-engineering-standards/
├── README.md
├── AGENTS.md
├── CLAUDE.md
├── VERSION
│
├── 01-architecture/
│   ├── architecture-principles.md
│   ├── architecture-selection.md
│   ├── layered-architecture.md
│   ├── clean-architecture.md
│   ├── hexagonal-architecture.md
│   ├── modular-monolith.md
│   ├── microservices.md
│   ├── event-driven-architecture.md
│   └── c4-model.md
│
├── 02-design-principles/
│   ├── solid.md
│   ├── dry-kiss-yagni.md
│   ├── cohesion-coupling.md
│   └── dependency-management.md
│
├── 03-design-patterns/
│   ├── creational/
│   ├── structural/
│   ├── behavioral/
│   └── enterprise-application/
│
├── 04-resilience-patterns/
│   ├── retry.md
│   ├── backoff-jitter.md
│   ├── timeout-deadline.md
│   ├── circuit-breaker.md
│   ├── fallback.md
│   ├── bulkhead.md
│   ├── rate-limiter.md
│   ├── backpressure.md
│   ├── load-shedding.md
│   └── health-check.md
│
├── 05-routing-patterns/
│   ├── router.md
│   ├── content-based-router.md
│   ├── api-gateway.md
│   ├── reverse-proxy.md
│   ├── load-balancer.md
│   ├── service-discovery.md
│   ├── weighted-routing.md
│   ├── canary-routing.md
│   └── intelligent-routing.md
│
├── 06-messaging-patterns/
│   ├── request-response.md
│   ├── message-queue.md
│   ├── pub-sub.md
│   ├── competing-consumers.md
│   ├── scatter-gather.md
│   ├── dead-letter-queue.md
│   ├── outbox.md
│   └── inbox.md
│
├── 07-data-patterns/
│   ├── cache-aside.md
│   ├── cache-invalidation.md
│   ├── idempotency.md
│   ├── cqrs.md
│   ├── event-sourcing.md
│   ├── materialized-view.md
│   ├── optimistic-locking.md
│   └── data-ownership.md
│
├── 08-distributed-workflows/
│   ├── saga.md
│   ├── orchestration.md
│   ├── choreography.md
│   ├── compensation.md
│   ├── workflow-engine.md
│   └── checkpoint-resume.md
│
├── 09-api-integration/
│   ├── rest-api.md
│   ├── openapi.md
│   ├── asyncapi.md
│   ├── graphql.md
│   ├── grpc.md
│   └── webhook.md
│
├── 10-security/
│   ├── security-principles.md
│   ├── owasp-asvs.md
│   ├── authentication-authorization.md
│   ├── secrets-management.md
│   └── threat-modeling.md
│
├── 11-testing-quality/
│   ├── testing-strategy.md
│   ├── unit-testing.md
│   ├── integration-testing.md
│   ├── contract-testing.md
│   ├── e2e-testing.md
│   └── architecture-fitness-functions.md
│
├── 12-devops-observability/
│   ├── twelve-factor.md
│   ├── ci-cd.md
│   ├── docker.md
│   ├── observability.md
│   ├── slo-sli.md
│   └── disaster-recovery.md
│
├── 13-agentic-ai/
│   ├── agent-router.md
│   ├── orchestrator-supervisor.md
│   ├── planner-executor.md
│   ├── handoff.md
│   ├── reflection.md
│   ├── tool-routing.md
│   ├── human-in-the-loop.md
│   └── context-memory.md
│
├── templates/
│   ├── ADR.md
│   ├── ARCHITECTURE.md
│   ├── FEATURE-SPEC.md
│   ├── TECHNICAL-DESIGN.md
│   └── SECURITY-REVIEW.md
│
├── checklists/
│   ├── architecture-review.md
│   ├── code-review.md
│   ├── security-review.md
│   ├── reliability-review.md
│   └── release-readiness.md
│
└── references/
    └── github-resources.md
```


## 2. Tích hợp vào dự án

Trong mỗi repository dự án:
- Có `AGENTS.md` tại root (nền: `assets/AGENTS-template.md`).
- Có `CLAUDE.md` ngắn gọn, tham chiếu `AGENTS.md` và các quy tắc Claude-specific nếu cần.
- Có thư mục `docs/architecture/` lưu C4, ADR và tài liệu thực tế.
- Có các architecture tests và CI checks phù hợp stack.
- Ghi rõ phiên bản của standards repository được dự án sử dụng.

Không nên buộc agent đọc toàn bộ thư viện trong mọi task. Root instruction chỉ nên nêu nguyên tắc và chỉ dẫn file nào cần đọc theo loại công việc.

## 3. Lộ trình triển khai

### Giai đoạn 1: Foundation

1. Tạo standards repository.
2. Chọn nguyên tắc nền tảng và architecture decision process.
3. Viết `AGENTS.md`, `CLAUDE.md`.
4. Chuẩn hóa ADR, C4 và pattern template.
5. Chọn một dự án thử nghiệm.
6. Đo số lần AI vi phạm rule và chi phí sửa lỗi.

### Giai đoạn 2: Enforcement

1. Chuyển các rule quan trọng thành lint/static checks.
2. Bổ sung architecture tests.
3. Tích hợp security và dependency scanning.
4. Đưa checks vào CI/CD.
5. Tạo architecture/code/security review workflow.
6. Định kỳ rà soát false positives và ngoại lệ.

### Giai đoạn 3: AI Engineering Platform

1. Xây dựng các agent chuyên trách khi có nhu cầu.
2. Tạo skills/workflows đọc đúng tiêu chuẩn theo task.
3. Quản lý phiên bản standards dùng chung.
4. Theo dõi chất lượng, lỗi, cost và hiệu suất agent.
5. Cập nhật tiêu chuẩn qua ADR và feedback từ dự án.

## 4. Chỉ số nên theo dõi

- Tỷ lệ pull request vượt qua quality gates lần đầu.
- Số architecture violations theo thời gian.
- Tỷ lệ test pass và flaky tests.
- Số lỗi production do retry, duplicate hoặc consistency.
- Mean Time to Detect (MTTD) và Mean Time to Recover (MTTR).
- Tỷ lệ ADR được cập nhật khi kiến trúc thay đổi.
- Chi phí AI trên mỗi thay đổi được chấp nhận.
- Tỷ lệ thay đổi do AI tạo ra phải sửa lại vì vi phạm convention.

Không dùng số lượng pattern được áp dụng làm thước đo chất lượng kiến trúc.
