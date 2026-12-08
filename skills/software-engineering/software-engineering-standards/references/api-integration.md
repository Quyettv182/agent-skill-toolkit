# API & Integration Standards

Mục lục: REST API · OpenAPI · AsyncAPI & Schema Registry · GraphQL & gRPC · Webhook

---

## REST API

- Resource-oriented URL.
- HTTP method đúng ngữ nghĩa.
- Status code phù hợp.
- Validation ở boundary.
- Error response nhất quán.
- Pagination, filtering và sorting có quy ước.
- Idempotency cho thao tác cần chống gửi lặp.
- Authentication và authorization ở mọi endpoint phù hợp.
- Không để lộ stack trace hoặc thông tin nội bộ.

## OpenAPI

Dùng OpenAPI làm contract có thể đọc bởi máy cho REST API. Spec phải đồng bộ implementation; ưu tiên contract-first khi nhiều team/client cần phối hợp.

## AsyncAPI và Schema Registry

Dùng AsyncAPI mô tả message-driven API khi phù hợp. Quản lý schema evolution và compatibility cho event/message.

## GraphQL và gRPC

- **GraphQL:** Hữu ích khi client cần truy vấn linh hoạt; cần kiểm soát query complexity, depth, authorization và N+1.
- **gRPC:** Hữu ích cho giao tiếp service-to-service hiệu quả và contract protobuf; cần quản lý deadline, retry và compatibility.

## Webhook

- Xác minh chữ ký.
- Có timestamp/replay protection.
- Retry có giới hạn.
- Consumer idempotent.
- Có event ID và delivery ID.
- Không giả định webhook đến đúng thứ tự hoặc chỉ một lần.
