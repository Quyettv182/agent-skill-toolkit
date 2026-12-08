# Agentic AI Patterns

Dành cho hệ thống sử dụng nhiều AI Agent, tool và workflow. Cần phân biệt pattern của agent với pattern kiến trúc phần mềm truyền thống.

Mục lục: Agent Router · Orchestrator/Supervisor · Planner-Executor · Handoff · Reflection/Critic · Tool Routing · Human-in-the-Loop · Context & Memory Management · Multi-Agent Collaboration

---

## Agent Router

Chọn agent phù hợp với nhiệm vụ dựa trên capability, policy, workload hoặc context.

**Cần:**
- Registry capability rõ ràng.
- Routing rule có thể giải thích.
- Timeout và fallback.
- Giới hạn vòng lặp handoff.
- Kiểm tra quyền tool và dữ liệu.
- Theo dõi cost, latency, success rate.

## Orchestrator / Supervisor

Một agent hoặc workflow controller phân rã nhiệm vụ, giao việc, theo dõi và tổng hợp kết quả. Tránh supervisor trở thành bottleneck hoặc single point of failure nếu hệ thống yêu cầu độ sẵn sàng cao.

## Planner-Executor

Tách lập kế hoạch khỏi thực thi. Kế hoạch cần có bước, điều kiện hoàn tất, rủi ro và cách xác minh. Executor không được tự mở rộng phạm vi ngoài quyền hạn.

## Handoff

Chuyển quyền xử lý giữa agent hoặc giữa agent và con người. Phải truyền đủ task context, trạng thái, kết quả đã xác minh và các ràng buộc; tránh truyền toàn bộ lịch sử không cần thiết.

## Reflection / Critic

Agent đánh giá kết quả hoặc một agent khác review. Reflection **không** thay thế kiểm chứng bằng test, dữ liệu hoặc nguồn đáng tin cậy.

## Tool Routing

Chọn tool theo capability và policy. Tool có side effect phải có xác nhận/quyền phù hợp, idempotency khi cần và audit log.

## Human-in-the-Loop

Yêu cầu con người phê duyệt hành động rủi ro, giao dịch, thay đổi production, xóa dữ liệu hoặc quyết định có tác động lớn.

## Context và Memory Management

- Chỉ đưa context liên quan vào mỗi agent.
- Phân biệt dữ kiện, giả định, kết luận và dữ liệu chưa xác minh.
- Ghi nguồn gốc và thời điểm của thông tin quan trọng.
- Có chính sách retention và privacy.
- Tránh ghi nhớ secret hoặc dữ liệu nhạy cảm không cần thiết.
- Có cơ chế tóm tắt, checkpoint và khôi phục.

## Multi-Agent Collaboration

Dùng nhiều agent khi có thể phân chia công việc độc lập hoặc cần góc nhìn chuyên môn khác nhau. Tính cả chi phí điều phối, xung đột file, duplicate work và tổng token/cost. Không tăng số agent chỉ để tăng cảm giác song song.
