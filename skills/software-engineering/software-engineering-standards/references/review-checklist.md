# Checklist Architecture Review

Dùng khi review thiết kế hoặc PR. Chỉ đánh giá các mục liên quan đến thay đổi; ghi "N/A" cho mục không áp dụng thay vì ép thêm pattern. Với mỗi mục fail, nêu vị trí cụ thể (`file:line`), vì sao là vấn đề, và đề xuất sửa tối thiểu.

## Architecture

- [ ] Kiến trúc phù hợp quy mô và NFR.
- [ ] Boundary và ownership của module rõ ràng.
- [ ] Dependency direction hợp lý.
- [ ] Không có circular dependencies.
- [ ] Không có abstraction không cần thiết.
- [ ] ADR được tạo cho quyết định quan trọng.
- [ ] Sơ đồ kiến trúc phản ánh thực tế.

## Reliability

- [ ] Network call có timeout/deadline.
- [ ] Retry có giới hạn và phân loại lỗi.
- [ ] Backoff/jitter được cân nhắc.
- [ ] Side-effecting operation có idempotency phù hợp.
- [ ] Có circuit breaker/bulkhead khi rủi ro yêu cầu.
- [ ] Queue có giới hạn và DLQ khi cần.
- [ ] Có backpressure/load shedding khi workload có nguy cơ quá tải.
- [ ] Fallback không che giấu dữ liệu sai.

## Routing và Messaging

- [ ] Routing rule rõ ràng, có default/error route.
- [ ] Có authorization cho route nhạy cảm.
- [ ] Message có schema/versioning.
- [ ] Consumer chịu được duplicate nếu delivery có thể lặp.
- [ ] Có correlation/trace ID.
- [ ] Có quy trình xử lý message lỗi và replay.

## Data

- [ ] Data ownership rõ ràng.
- [ ] Transaction boundary hợp lý.
- [ ] Consistency model được xác định.
- [ ] Cache invalidation có chiến lược.
- [ ] Migration có kế hoạch rollback/forward-fix.
- [ ] Không dùng CQRS/Event Sourcing nếu không có lý do.

## Security

- [ ] Authentication và authorization đúng.
- [ ] Input được validate.
- [ ] Secrets không nằm trong source.
- [ ] Logs không lộ dữ liệu nhạy cảm.
- [ ] Dependency được kiểm tra.
- [ ] Threat model phù hợp mức độ rủi ro.

## Testing và Operations

- [ ] Unit/integration/contract/E2E tests phù hợp.
- [ ] Test failure path.
- [ ] Architecture rules có automated checks khi có thể.
- [ ] Có logs, metrics và tracing cần thiết.
- [ ] Có health checks phù hợp.
- [ ] Có deployment/rollback strategy.
- [ ] Có SLI/SLO cho dịch vụ quan trọng.
