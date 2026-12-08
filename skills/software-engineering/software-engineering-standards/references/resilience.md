# Resilience & Reliability Patterns

Giúp hệ thống chịu lỗi, phục hồi và tránh lỗi lan truyền. Đặc biệt quan trọng với distributed systems, API tích hợp, job queue và hệ thống nhiều agent.

Mục lục: Retry · Backoff & Jitter · Circuit Breaker · Timeout & Deadline · Fallback · Bulkhead · Rate Limiter · Load Shedding & Backpressure · Health Check · Hedged Requests

---

## Retry

**Mục đích:** Thử lại thao tác thất bại do lỗi tạm thời.

**Dùng khi:**
- Lỗi mạng tạm thời.
- Service tạm thời unavailable.
- Một số phản hồi rate limit hoặc lỗi server có thể phục hồi.
- Hệ thống queue có chính sách redelivery.

**Không dùng khi:**
- Input không hợp lệ.
- Lỗi authorization/authentication không thể tự phục hồi.
- Lỗi nghiệp vụ vĩnh viễn.
- Thao tác không idempotent và không có cơ chế chống tác động lặp.

**Quy tắc triển khai:**
- Retry có giới hạn số lần.
- Dùng exponential backoff.
- Thêm jitter để tránh nhiều client retry đồng loạt.
- Có deadline/overall timeout.
- Phân loại lỗi retryable và non-retryable.
- Tôn trọng `Retry-After` nếu giao thức và dịch vụ hỗ trợ.
- Không retry đồng thời ở nhiều tầng mà không tính tổng số lần thử.
- Ghi nhận số lần retry và nguyên nhân.

Ví dụ lịch backoff minh họa: 0.5s, 1s, 2s, 4s, cộng jitter; giá trị thực tế phải dựa vào SLA và giới hạn của dependency.

**Kết hợp:** Timeout, Idempotency, Circuit Breaker, Rate Limiter, Dead Letter Queue.

## Exponential Backoff và Jitter

- **Exponential Backoff:** tăng thời gian chờ theo cấp số nhân giữa các lần thử.
- **Jitter:** thêm độ ngẫu nhiên để phân tán thời điểm retry.
- Full Jitter hoặc Equal Jitter có thể được lựa chọn tùy thư viện và mục tiêu.

Không dùng backoff vô hạn. Tổng thời gian retry phải nằm trong deadline của request hoặc workflow.

## Circuit Breaker

**Mục đích:** Tạm ngừng gọi dependency đang lỗi để tránh làm cạn tài nguyên và tạo lỗi dây chuyền.

**Trạng thái:**
- **Closed:** Cho phép request đi qua, theo dõi lỗi.
- **Open:** Từ chối hoặc chuyển fallback mà không gọi dependency.
- **Half-Open:** Cho phép một số probe request để kiểm tra phục hồi.

**Cần cấu hình:**
- Điều kiện mở circuit.
- Cửa sổ đo và ngưỡng lỗi.
- Thời gian open.
- Số probe ở half-open.
- Hành vi fallback.
- Metrics và logs.

Circuit Breaker **không** thay thế Retry hoặc Timeout.

## Timeout và Deadline

- Đặt timeout cho mọi network call có thể treo.
- Phân biệt connection timeout, request/response timeout và overall deadline.
- Truyền deadline qua các service khi phù hợp.
- Hủy tác vụ khi caller đã hết thời gian chờ nếu có thể.
- Không đặt timeout độc lập cộng dồn vượt quá deadline của request cha.

## Fallback

**Mục đích:** Cung cấp phương án thay thế khi đường xử lý chính không khả dụng.

**Ví dụ:**
- Dùng cache/stale data khi nguồn chính lỗi.
- Chuyển sang model/provider dự phòng.
- Trả kết quả suy giảm có thông báo.
- Đưa tác vụ vào hàng đợi để xử lý sau.

Fallback phải đảm bảo không tạo ra dữ liệu sai mà người dùng tưởng là dữ liệu chính xác. Cần ghi rõ trạng thái **degraded**.

## Bulkhead

Cô lập tài nguyên theo dependency, tenant, workload hoặc loại tác vụ để một nhóm lỗi không chiếm hết thread, connection hay worker.

**Triển khai bằng:**
- Thread pool riêng.
- Connection pool riêng.
- Semaphore/concurrency limit.
- Queue riêng.
- Resource quota theo tenant.

## Rate Limiter

Giới hạn tốc độ request theo user, API key, tenant, IP, service hoặc dependency.

**Thuật toán phổ biến:** Fixed Window · Sliding Window · Token Bucket · Leaky Bucket.

**Cần xác định:**
- Phạm vi áp dụng.
- Burst allowance.
- Hành vi khi vượt giới hạn.
- Header phản hồi.
- Đồng bộ counter nếu chạy nhiều instance.

## Load Shedding và Backpressure

- **Load Shedding:** Chủ động từ chối workload không thiết yếu khi quá tải.
- **Backpressure:** Điều tiết tốc độ producer theo khả năng consumer.
- Ưu tiên tác vụ quan trọng, giới hạn queue và concurrency.
- Không để queue tăng vô hạn.

## Health Check

- **Liveness:** Tiến trình còn sống hay không.
- **Readiness:** Instance có sẵn sàng nhận traffic không.
- **Startup Probe:** Ứng dụng đã khởi tạo xong chưa.

Không để health check phụ thuộc quá nhiều vào mọi dịch vụ bên ngoài, khiến một dependency lỗi làm toàn bộ instance bị đánh dấu không khỏe nếu điều đó không phản ánh readiness thực tế.

## Hedged Requests

Gửi bản sao request sau một ngưỡng chờ để giảm tail latency; chỉ dùng khi có thể kiểm soát chi phí và tránh tác dụng phụ trùng lặp. Không phù hợp với thao tác ghi không idempotent.
