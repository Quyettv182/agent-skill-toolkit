---
name: "to-prd"
description: "Tổng hợp chính đoạn hội thoại đang diễn ra thành một PRD hoàn chỉnh theo mẫu chuẩn (vấn đề, giải pháp, user stories, quyết định triển khai, quyết định kiểm thử, ngoài phạm vi) và lưu thành file trong workspace dự án hoặc gói tài liệu của goal, không phỏng vấn lại người dùng. Dùng khi người dùng nói 'viết PRD', 'tổng hợp thành tài liệu yêu cầu' sau một hồi thảo luận."
---
# Chuyển đoạn hội thoại thành PRD

> **Credits:** Thích nghi từ skill `to-prd` của Matt Pocock (MIT) trong kho VAS (huytran1120/vie-agentic-skills)

_Thích nghi cho Muse từ skill `to-prd` của Matt Pocock (repo mattpocock/skills, MIT) trong kho VAS `được lưu kèm trong thư viện cá nhân Điểm khác với bản gốc: bản gốc đăng PRD lên issue tracker và gắn nhãn triage; bản này lưu PRD thành file trong workspace theo khuôn gói tài liệu của người dùng, và chỉ đăng lên GitHub khi được yêu cầu riêng._

## Khi nào dùng

- Khi người dùng đã thảo luận đủ một tính năng/sản phẩm trong đoạn chat và muốn chốt thành PRD, thay vì bắt đầu một vòng hỏi đáp mới.
- Điểm cốt lõi của skill này: **không phỏng vấn lại**. Chỉ tổng hợp những gì đã biết từ hội thoại và từ codebase/tài liệu hiện có. Thiếu thông tin thì ghi vào mục "Further Notes" như một điểm mở, không bịa.

## Quy trình

1. **Đọc lại ngữ cảnh.** Đọc lại đoạn hội thoại, và nếu PRD thuộc một goal có sẵn, đọc `GOAL.md` trong `được lưu kèm trong thư viện cá nhân<goal-slug>/` cùng các file liên quan trong `files/` của goal đó. Nếu có repo code, khám phá repo để hiểu trạng thái hiện tại, dùng từ vựng nghiệp vụ của dự án trong suốt PRD và tôn trọng các quyết định kiến trúc đã ghi (ADR, SPEC các phiên bản trước).

2. **Phác các đường nối kiểm thử (seams).** Xác định các điểm mà tính năng sẽ được kiểm thử. Ưu tiên seam có sẵn hơn seam mới, dùng seam ở tầng cao nhất có thể; càng ít seam càng tốt, lý tưởng là một. Nếu phải tạo seam mới, đề xuất ở điểm cao nhất. Nêu các seam này cho người dùng xác nhận trước khi viết, trừ khi hội thoại đã chốt rõ.

3. **Viết PRD theo mẫu dưới đây** và lưu thành file Markdown:
   - Dự án đã có gói tài liệu theo khuôn chua-online: lưu vào thư mục `spec/` của gói (đặt tên dạng `PRD-<tên>-v1.md`, tăng version khi sửa).
   - Dự án thuộc goal: lưu vào `được lưu kèm trong thư viện cá nhân<goal-slug>/files/`.
   - Trường hợp khác: lưu cạnh tài liệu dự án hiện có và báo rõ đường dẫn.
   - Chỉ đăng lên issue tracker (GitHub Issues qua connector GitHub) khi người dùng yêu cầu riêng; khi đó gắn nhãn cho agent xử lý tiếp theo cách repo đang dùng.
   - Nếu hội thoại được tổng hợp là một phiên phỏng vấn `grilling`, hoặc PRD này đóng vai trò bản spec để xây theo: trước khi coi là chốt, cho nó qua đoạn chốt của skill `grilling` (mục "Đoạn chốt phiên": tự rà, builder check với spec cỡ dự án, và cổng duyệt của người dùng) — quy trình đó sống ở `grilling`, không chép lại ở đây.

## Mẫu PRD

### Problem Statement

Vấn đề người dùng đang gặp, viết từ góc nhìn của người dùng.

### Solution

Giải pháp, viết từ góc nhìn của người dùng.

### User Stories

Một danh sách DÀI, đánh số, mỗi story theo khuôn:

1. As a <actor>, I want a <feature>, so that <benefit>

Ví dụ: "As a mobile bank customer, I want to see balance on my accounts, so that I can make better informed decisions about my spending".

Danh sách phải thật rộng, bao phủ mọi khía cạnh của tính năng đã thảo luận.

### Implementation Decisions

Các quyết định triển khai đã chốt, gồm: module sẽ xây/sửa, giao diện của các module đó, làm rõ kỹ thuật từ người dùng, quyết định kiến trúc, thay đổi schema, hợp đồng API, tương tác cụ thể.

**Không** ghi đường dẫn file cụ thể hay đoạn code — chúng lỗi thời rất nhanh.

Ngoại lệ: nếu một prototype cho ra đoạn mã diễn đạt một quyết định chính xác hơn văn xuôi (state machine, reducer, schema, hình dạng kiểu dữ liệu), nhúng đoạn đó vào quyết định liên quan và ghi chú ngắn là nó đến từ prototype; chỉ giữ phần giàu quyết định, không giữ cả bản demo chạy được.

### Testing Decisions

Các quyết định kiểm thử đã chốt, gồm: mô tả thế nào là test tốt (chỉ kiểm hành vi bên ngoài, không kiểm chi tiết triển khai), module nào sẽ được test, và tiền lệ test tương tự trong codebase.

### Out of Scope

Những gì nằm ngoài phạm vi của PRD này.

### Further Notes

Ghi chú thêm, gồm các điểm mở chưa chốt trong hội thoại — ghi thẳng là chưa chốt, không tự quyết thay người dùng.

## Sau khi viết

- Báo người dùng đường dẫn file PRD và tóm tắt ngắn: số user stories, các quyết định lớn, các điểm còn mở.
- Nếu dự án dùng skill `coding-agent-orchestrator`, bước tự nhiên tiếp theo là tách PRD thành các phiếu trong `TASKS/` — nhưng chỉ làm khi người dùng yêu cầu.

## Điểm agent hay đoán sai

- Tự đăng PRD lên issue tracker hoặc GitHub — bản thích nghi đã bỏ bước đó; chỉ đăng khi được yêu cầu riêng.
