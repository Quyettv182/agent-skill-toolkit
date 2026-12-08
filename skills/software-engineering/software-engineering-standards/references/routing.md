# Routing & Traffic Management Patterns

Quyết định request hoặc message được chuyển đến đâu và theo chính sách nào.

Mục lục: Router · Content-Based Router · API Gateway · Reverse Proxy · Load Balancer · Service Discovery · Weighted Routing · Canary & Blue-Green · Sticky Session & Consistent Hashing · Intelligent Routing

---

## Router

Chọn đích xử lý dựa trên route, loại request, metadata, tenant, capability hoặc chính sách.

**Cần xác định:**
- Routing key.
- Quy tắc ưu tiên.
- Hành vi khi không có route.
- Fallback route.
- Khả năng quan sát quyết định routing.
- Quy tắc bảo mật, tránh người dùng tự chọn đích trái quyền.

## Content-Based Router

Định tuyến dựa trên nội dung message hoặc request, ví dụ loại sự kiện, loại hồ sơ hoặc trạng thái nghiệp vụ.

Phải validate payload trước khi routing và có hành vi rõ ràng cho message không nhận diện được.

## API Gateway

Cổng vào tập trung có thể thực hiện:
- Authentication và policy enforcement.
- Routing.
- Rate limiting.
- Request/response transformation.
- Logging và tracing.
- API version routing.

Không biến Gateway thành nơi chứa toàn bộ business logic.

## Reverse Proxy

Nhận request từ client và chuyển tiếp đến upstream. Có thể hỗ trợ TLS termination, caching, compression và routing.

## Load Balancer

Phân phối request giữa nhiều instance.

**Chiến lược:** Round Robin · Weighted Round Robin · Least Connections · Least Response Time · Consistent Hashing · Random hoặc Power of Two Choices.

Chọn thuật toán theo workload, session affinity, trạng thái instance và khả năng của hạ tầng.

## Service Discovery

Tìm địa chỉ instance/service đang hoạt động qua DNS, registry hoặc nền tảng orchestration. Cần xử lý cache stale, health state và thay đổi endpoint.

## Weighted Routing

Phân phối traffic theo trọng số giữa các backend, model, provider hoặc phiên bản.

Phải xác định rõ trọng số là tỷ lệ mục tiêu hay bảo đảm tuyệt đối; trong hệ phân tán thực tế có thể dao động theo thống kê.

## Canary Routing và Blue-Green

- **Canary:** Chuyển một phần traffic sang phiên bản mới, tăng dần nếu metrics tốt.
- **Blue-Green:** Duy trì hai môi trường và chuyển traffic giữa chúng.

Cần có tiêu chí rollback, health metrics và database migration tương thích.

## Sticky Session và Consistent Hashing

- **Sticky Session** giữ client ở cùng backend; hạn chế khả năng cân bằng tải và failover.
- **Consistent Hashing** ánh xạ key đến node ổn định hơn khi số node thay đổi; hữu ích cho cache/sharding.

## Intelligent Routing

Chọn đích theo latency, cost, availability, capability, region, model quality hoặc policy.

**Nếu routing AI/model:**
- Định nghĩa tiêu chí đo lường.
- Không chỉ chọn model đắt nhất.
- Có timeout, retry và fallback rõ ràng.
- Kiểm tra quyền truy cập dữ liệu và region.
- Theo dõi cost, latency, error rate và chất lượng đầu ra.
- Tránh vòng lặp routing giữa các router.
