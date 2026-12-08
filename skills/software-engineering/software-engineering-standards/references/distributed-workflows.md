# Distributed Workflow Patterns

Mục lục: Saga · Compensation · Workflow Engine · Checkpoint & Resume · Human-in-the-Loop

---

## Saga

Quản lý một nghiệp vụ nhiều bước qua nhiều service bằng các local transaction và compensation khi cần.

- **Choreography:** Các participant phản ứng với event.
- **Orchestration:** Một coordinator điều phối các bước.

Cần state machine, timeout, retry, idempotency, compensation và khả năng resume.

## Compensation

**Không phải** rollback database xuyên service. Đây là hành động nghiệp vụ bù, ví dụ hoàn tiền hoặc hủy giữ chỗ. Compensation có thể thất bại và cần retry/điều tra.

## Workflow Engine

Quản lý workflow dài hạn, trạng thái, timer, retry, signal, human approval và recovery. Chỉ đưa workflow engine vào khi quy trình đủ phức tạp để biện minh cho chi phí.

## Checkpoint & Resume

Lưu tiến độ tại các mốc an toàn để tiếp tục sau crash hoặc gián đoạn. Checkpoint phải nhất quán với side effects đã thực hiện.

## Human-in-the-Loop

Dừng ở bước cần phê duyệt hoặc quyết định của con người. Cần lưu người duyệt, thời điểm, dữ liệu được duyệt, lý do và khả năng hết hạn/hủy yêu cầu.
