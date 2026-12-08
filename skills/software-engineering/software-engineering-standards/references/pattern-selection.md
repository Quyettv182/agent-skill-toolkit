# Pattern Selection: phối hợp, phân nhóm và các cặp dễ nhầm

Mục lục: 1. Ví dụ phối hợp pattern theo tình huống · 2. Phân biệt các nhóm pattern · 3. Những cặp khái niệm không được nhầm lẫn

---

## 1. Ví dụ phối hợp pattern

Đây là các tổ hợp *có thể cần* — vẫn phải trả lời các câu hỏi ở SKILL.md §3 trước khi áp dụng.

| Tình huống | Pattern có thể cần | Lưu ý |
|---|---|---|
| API bên thứ ba chập chờn | Timeout + Retry + Backoff + Circuit Breaker | Retry có giới hạn, chỉ lỗi tạm thời |
| Thanh toán timeout | Idempotency + Timeout + Reconciliation | Không retry mù thao tác ghi |
| Worker xử lý message lỗi | Retry + DLQ + Idempotent Consumer | Giới hạn redelivery |
| Nhiều model AI | Router + Timeout + Fallback + Rate Limiter | Theo dõi chất lượng và chi phí |
| Workflow nhiều service | Saga + Outbox + Idempotency | Compensation không phải rollback tức thời |
| Hệ thống quá tải | Backpressure + Load Shedding + Bulkhead | Có ưu tiên workload |
| Deploy phiên bản mới | Canary + Observability + Rollback | Định nghĩa ngưỡng rollback trước |

## 2. Phân biệt các nhóm pattern

| Nhóm | Câu hỏi chính | Ví dụ | Reference |
|---|---|---|---|
| Architecture Styles/Patterns | Toàn hệ thống được cấu trúc thế nào? | Modular Monolith, Microservices, Hexagonal | `architecture-design.md` |
| Design Principles | Nguyên tắc nào định hướng thiết kế? | SOLID, KISS, YAGNI | `architecture-design.md` |
| Code Design Patterns | Tổ chức object/class và hành vi ra sao? | Factory, Strategy, Adapter | `architecture-design.md` |
| Resilience Patterns | Hệ thống chịu lỗi thế nào? | Retry, Circuit Breaker, Bulkhead | `resilience.md` |
| Routing Patterns | Request/message đi đâu? | Router, Load Balancer, API Gateway | `routing.md` |
| Messaging Patterns | Thành phần trao đổi thông điệp ra sao? | Pub/Sub, Queue, Outbox | `messaging.md` |
| Data Patterns | Dữ liệu được lưu, đọc và đồng bộ thế nào? | Cache-Aside, CQRS, Idempotency | `data-consistency.md` |
| Distributed Workflow Patterns | Quy trình nhiều bước được điều phối thế nào? | Saga, Orchestration, Compensation | `distributed-workflows.md` |
| Agentic AI Patterns | Các AI Agent phối hợp và dùng tool ra sao? | Supervisor, Planner-Executor, Handoff | `agentic-ai.md` |

## 3. Những cặp khái niệm không được nhầm lẫn

1. **Retry ≠ Circuit Breaker:** Retry thử lại; Circuit Breaker ngừng gọi dependency đang lỗi.
2. **Fallback ≠ Retry:** Retry thử lại cùng hướng; Fallback chuyển sang phương án thay thế.
3. **Router ≠ Load Balancer:** Router quyết định đích theo rule; Load Balancer phân phối tải giữa các đích tương đương.
4. **API Gateway ≠ Reverse Proxy:** API Gateway thường có policy và API-level capabilities; reverse proxy là khái niệm proxy tổng quát hơn.
5. **Queue ≠ Pub/Sub:** Queue thường phân phối công việc cho consumer; Pub/Sub phát sự kiện đến các subscriber.
6. **Saga ≠ Distributed ACID Transaction:** Saga dùng local transaction và compensation, không tạo rollback ACID toàn cục.
7. **CQRS ≠ Event Sourcing:** Có thể dùng CQRS mà không dùng Event Sourcing.
8. **Idempotency ≠ Exactly-once Delivery:** Idempotency giúp xử lý lặp an toàn; exactly-once end-to-end rất khó bảo đảm trong hệ phân tán.
9. **Health Check ≠ Observability:** Health check cho biết trạng thái; observability giúp hiểu nguyên nhân và hành vi.
10. **Agent Router ≠ Agent Orchestrator:** Router chọn agent; orchestrator quản lý quy trình phối hợp.
