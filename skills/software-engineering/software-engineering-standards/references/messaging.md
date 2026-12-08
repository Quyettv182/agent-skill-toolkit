# Messaging & Communication Patterns

Mục lục: Request-Response · Message Queue · Publish-Subscribe · Competing Consumers · Request-Reply qua Messaging · Scatter-Gather · Dead Letter Queue · Outbox · Inbox · Event Notification / Event-Carried State Transfer / Event Sourcing

---

## Request-Response

Giao tiếp đồng bộ, caller chờ response. Dùng khi cần kết quả ngay và latency có thể kiểm soát.

## Message Queue

Producer gửi message vào queue; consumer xử lý độc lập.

**Cần thiết kế:**
- Acknowledgement.
- Visibility timeout/lease.
- Retry/redelivery.
- Ordering nếu cần.
- Idempotent consumer.
- Dead Letter Queue.
- Queue retention và capacity.

## Publish-Subscribe

Publisher phát event, nhiều subscriber nhận độc lập. Cần quản lý schema, versioning, duplicate và consumer lag.

## Competing Consumers

Nhiều worker cùng đọc một queue để tăng throughput. Cần xác định ordering, concurrency và idempotency.

## Request-Reply qua Messaging

Gắn correlation ID và reply channel/queue. Phải có timeout, xử lý response đến muộn và dọn dẹp correlation state.

## Scatter-Gather

Gửi yêu cầu đến nhiều thành phần rồi tổng hợp kết quả. Cần deadline, partial result policy, giới hạn fan-out và xử lý lỗi từng nhánh.

## Dead Letter Queue (DLQ)

Đưa message không thể xử lý sau chính sách retry vào vùng cách ly.

**DLQ phải có:**
- Lý do thất bại.
- Số lần xử lý.
- Timestamp và correlation ID.
- Quy trình inspect, replay hoặc discard có kiểm soát.
- Cảnh báo khi DLQ tăng bất thường.

Không tự động replay toàn bộ DLQ mà chưa xác định nguyên nhân.

## Outbox Pattern

Ghi business data và event record trong **cùng transaction database**. Một publisher riêng phát event từ outbox.

Giúp tránh tình huống database commit thành công nhưng publish event thất bại. Consumer vẫn phải hỗ trợ duplicate.

## Inbox Pattern

Lưu message ID đã xử lý để chống xử lý trùng. Cần xác định retention và transaction boundary.

## Event Notification, Event-Carried State Transfer và Event Sourcing

- **Event Notification:** Thông báo rằng điều gì đó đã xảy ra.
- **Event-Carried State Transfer:** Event mang dữ liệu cần thiết để consumer cập nhật local view.
- **Event Sourcing:** Lưu event làm nguồn sự thật cho trạng thái (chi tiết: `data-consistency.md`).

Ba khái niệm này không đồng nghĩa. Event Sourcing phức tạp hơn publish/subscribe thông thường.
