# Architecture & Design

Mục lục: 1. Nguyên tắc thiết kế · 2. Architecture styles · 3. Lựa chọn mặc định · 4. C4 & tài liệu kiến trúc · 5. GoF patterns · 6. Enterprise/Application patterns

---

## 1. Nguyên tắc thiết kế

- **SOLID:** Single Responsibility, Open/Closed, Liskov Substitution, Interface Segregation, Dependency Inversion.
- **DRY:** Tránh lặp lại cùng một *kiến thức* hoặc *quy tắc nghiệp vụ*. Không trừu tượng hóa chỉ vì hai đoạn code trông giống nhau.
- **KISS:** Ưu tiên giải pháp dễ hiểu và dễ bảo trì.
- **YAGNI:** Không xây dựng tính năng hoặc abstraction chưa có nhu cầu thực tế.
- **Separation of Concerns:** Tách các mối quan tâm khác nhau.
- **High Cohesion:** Các thành phần trong cùng module phục vụ một mục đích nghiệp vụ hoặc kỹ thuật liên quan.
- **Low Coupling:** Hạn chế phụ thuộc không cần thiết giữa module.
- **Composition over Inheritance:** Ưu tiên composition khi giúp thay đổi hành vi linh hoạt hơn.
- **Explicit over Implicit:** Ưu tiên hành vi, dependency và side effect rõ ràng.
- **Fail Fast:** Phát hiện trạng thái không hợp lệ sớm.
- **Principle of Least Privilege:** Chỉ cấp quyền tối thiểu cần thiết.
- **Design for Failure:** Giả định rằng network, dependency và tiến trình có thể lỗi.

(Các quy tắc "không được làm" khi áp dụng nguyên tắc nằm trong SKILL.md §1.)

## 2. Architecture styles

Nhóm quyết định cấu trúc cấp hệ thống, ranh giới module, dependency và cách triển khai.

| Kiến trúc | Mô tả | Phù hợp khi | Cần thận trọng |
|---|---|---|---|
| Layered Architecture | Chia Presentation, Application, Domain, Infrastructure hoặc các tầng tương đương | CRUD, ứng dụng nhỏ/vừa, team cần cấu trúc dễ hiểu | Layering quá cứng hoặc xuyên tầng tùy tiện |
| Clean Architecture | Business rules nằm ở lõi; dependency hướng vào trong | Nghiệp vụ cần độc lập framework và hạ tầng | Tạo quá nhiều abstraction cho ứng dụng đơn giản |
| Hexagonal Architecture | Core giao tiếp với thế giới ngoài qua ports và adapters | Nhiều tích hợp, cần thay adapter hoặc test độc lập | Định nghĩa port không có ý nghĩa nghiệp vụ |
| Onion Architecture | Domain ở trung tâm, dependency hướng vào lõi | Hệ thống domain-centric | Nhầm lẫn giữa layer và module |
| Modular Monolith | Một đơn vị deploy, nhiều module có ranh giới rõ | Phần lớn ứng dụng nghiệp vụ vừa và nhiều dự án lớn giai đoạn đầu | Module chỉ là thư mục, không có boundary thực |
| Microservices | Các service độc lập về triển khai và vận hành | Có nhu cầu scale/deploy/team ownership độc lập | Chi phí network, observability, security và distributed data |
| Event-Driven Architecture | Thành phần phản ứng với event | Tích hợp bất đồng bộ, giảm coupling thời gian | Event schema, ordering, duplicate, eventual consistency |
| Serverless | Chạy workload trên nền tảng quản lý hạ tầng | Workload theo sự kiện hoặc tải biến động | Vendor lock-in, cold start, giới hạn runtime |
| Service-Based Architecture | Chia hệ thống thành một số service lớn hơn microservice | Cần phân chia deploy nhưng chưa cần microservice nhỏ | Ranh giới service không rõ |

## 3. Khuyến nghị lựa chọn mặc định

- **Dự án nhỏ:** Layered Architecture hoặc cấu trúc đơn giản có module.
- **Ứng dụng nghiệp vụ vừa:** Modular Monolith.
- **Nghiệp vụ phức tạp:** Modular Monolith kết hợp DDD và Hexagonal/Clean Architecture tại các boundary cần thiết.
- **Microservices:** Chỉ chọn khi có lý do cụ thể về ownership, deployment, scaling, isolation hoặc tổ chức team.
- **Event-driven:** Chọn khi bất đồng bộ và phát sự kiện đem lại lợi ích rõ ràng; không dùng event chỉ để thay lời gọi hàm thông thường.

Không có kiến trúc "tốt nhất" cho mọi dự án. Lựa chọn phải dựa trên functional requirements, NFR, năng lực team, chi phí vận hành và mức độ phức tạp chấp nhận được.

## 4. C4 Model và tài liệu kiến trúc

Dùng C4 để mô tả hệ thống ở các mức:

1. **System Context:** Hệ thống, người dùng và hệ thống bên ngoài.
2. **Container:** Ứng dụng, service, database, message broker.
3. **Component:** Thành phần bên trong container.
4. **Code:** Chi tiết code khi thực sự cần.

Dùng arc42 hoặc cấu trúc tương đương để ghi nhận bối cảnh, ràng buộc, chiến lược, building blocks, runtime, deployment, quyết định và rủi ro.

Không tạo sơ đồ chỉ dựa trên suy đoán. Sơ đồ phải phản ánh implementation hoặc được ghi rõ là **thiết kế mục tiêu**.

## 5. GoF Design Patterns

### Creational

| Pattern | Mục đích |
|---|---|
| Factory Method | Ủy quyền việc tạo object cho implementation phù hợp |
| Abstract Factory | Tạo các họ object liên quan |
| Builder | Tạo object phức tạp theo từng bước |
| Prototype | Tạo object bằng cách sao chép prototype |
| Singleton | Đảm bảo một instance trong phạm vi xác định |

Singleton cần thận trọng vì có thể tạo global state, khó test và gây coupling.

### Structural

| Pattern | Mục đích |
|---|---|
| Adapter | Chuyển đổi interface không tương thích |
| Bridge | Tách abstraction khỏi implementation |
| Composite | Xử lý object đơn và nhóm object thống nhất |
| Decorator | Bổ sung hành vi mà không sửa object gốc |
| Facade | Cung cấp interface đơn giản cho subsystem phức tạp |
| Flyweight | Chia sẻ dữ liệu dùng chung để giảm bộ nhớ |
| Proxy | Đại diện hoặc kiểm soát truy cập đến object khác |

### Behavioral

| Pattern | Mục đích |
|---|---|
| Chain of Responsibility | Chuyển request qua chuỗi handler |
| Command | Đóng gói hành động thành object |
| Interpreter | Biểu diễn và thực thi ngôn ngữ/quy tắc nhỏ |
| Iterator | Duyệt collection mà không lộ cấu trúc |
| Mediator | Giảm liên kết trực tiếp giữa các thành phần |
| Memento | Lưu và khôi phục trạng thái |
| Observer | Thông báo khi trạng thái thay đổi |
| State | Thay đổi hành vi theo trạng thái |
| Strategy | Hoán đổi thuật toán |
| Template Method | Định nghĩa khung thuật toán với bước có thể override |
| Visitor | Thêm thao tác lên cấu trúc object |

## 6. Enterprise/Application Patterns

- **Dependency Injection:** Cung cấp dependency từ bên ngoài.
- **Repository:** Tách logic nghiệp vụ khỏi chi tiết truy cập dữ liệu.
- **Unit of Work:** Theo dõi thay đổi và phối hợp commit trong một đơn vị công việc.
- **Specification:** Đóng gói điều kiện nghiệp vụ có thể kết hợp/tái sử dụng.
- **Service Layer:** Điều phối use case ở tầng ứng dụng.
- **DTO:** Định nghĩa dữ liệu trao đổi qua boundary.
- **Mapper:** Chuyển đổi giữa các mô hình dữ liệu.
- **Transaction Script:** Tổ chức nghiệp vụ theo từng thủ tục/use case.
- **Active Record:** Object chứa cả dữ liệu và hành vi persistence; phù hợp một số framework nhưng cần cân nhắc coupling.
