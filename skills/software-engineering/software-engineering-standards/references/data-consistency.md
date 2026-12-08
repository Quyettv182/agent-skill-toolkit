# Data & Consistency Patterns

Mục lục: Cache-Aside · Read-Through / Write-Through / Write-Behind · Cache Stampede Protection · Idempotency · CQRS · Event Sourcing · Materialized View · Optimistic & Pessimistic Locking · Sharding & Read Replicas · Data Ownership

---

## Cache-Aside

Ứng dụng đọc cache trước; cache miss thì đọc database và cập nhật cache. Cần TTL, invalidation và xử lý cache stampede.

## Read-Through / Write-Through / Write-Behind

- **Read-Through:** Cache layer nạp dữ liệu khi miss.
- **Write-Through:** Ghi qua cache layer và đồng bộ storage theo chính sách.
- **Write-Behind:** Ghi cache trước rồi ghi storage bất đồng bộ; cần chấp nhận và xử lý rủi ro mất dữ liệu.

Không mặc định các chiến lược này đảm bảo consistency giống nhau.

## Cache Stampede Protection

Dùng request coalescing, lock có giới hạn, jitter TTL hoặc stale-while-revalidate để tránh nhiều request cùng tải một key hết hạn.

## Idempotency

Một thao tác được gửi lặp lại nhưng không gây hiệu ứng nghiệp vụ lặp ngoài dự kiến.

**Áp dụng cho:** Payment · Order creation · Job submission · Webhook · Message consumer · Tool call có side effect.

**Cơ chế thường gồm:** idempotency key, scope, trạng thái xử lý, kết quả đã lưu và thời hạn lưu key. Phải xử lý trường hợp **hai request cùng key đến đồng thời**.

## CQRS

Tách mô hình đọc và ghi khi có nhu cầu về scale, mô hình dữ liệu hoặc độ phức tạp khác nhau. CQRS **không** bắt buộc phải dùng hai database hoặc Event Sourcing.

## Event Sourcing

Lưu chuỗi event làm nguồn sự thật, dựng trạng thái bằng cách replay. Cần snapshot, event versioning, migration/upcasting, replay safety và tooling vận hành. Chỉ dùng khi lợi ích audit/history/domain semantics đáng với độ phức tạp.

## Materialized View

Lưu dữ liệu đã tổng hợp để truy vấn nhanh. Cần chính sách refresh, eventual consistency và rebuild.

## Optimistic và Pessimistic Locking

- **Optimistic Locking:** Kiểm tra version khi commit, phù hợp xung đột thấp.
- **Pessimistic Locking:** Khóa tài nguyên trong lúc xử lý, phù hợp khi xung đột cao và transaction ngắn.

## Sharding và Read Replicas

- **Sharding** chia dữ liệu theo partition key; cần tránh hot partition và có kế hoạch rebalancing.
- **Read replica** tăng khả năng đọc nhưng có thể replication lag; không dùng cho read-after-write cần consistency mạnh nếu chưa có cơ chế phù hợp.

## Data Ownership

Trong modular monolith hoặc microservices, mỗi module/service phải sở hữu dữ liệu của mình. Tránh truy cập trực tiếp bảng nội bộ của module khác. Dùng API, application boundary hoặc event/contract phù hợp.
