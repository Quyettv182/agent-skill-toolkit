# Mẫu prompt: builder check (rà spec bằng mắt người xây)

> **Ghi công:** Thích nghi từ `builder-check-prompt.md` của skill `brainstorming` trong bộ superpowers (obra/superpowers) của Jesse Vincent / Prime Radiant, giấy phép MIT · Bản nguồn: superpowers v7.0.2, commit `22f0b463e7a5e579904dd6211a520321035526f7` · Thích nghi 2026-11-27. Đã viết lại theo kỷ luật nhà; cách dùng và cách xử lý kết quả nằm ở mục "Đoạn chốt phiên" trong `SKILL.md` của skill `grilling`.

Dùng mẫu này để phóng một subagent với ngữ cảnh tươi (chưa tham gia phiên phỏng vấn, không biết các quyết định đã chốt bằng miệng) đọc bản spec viết, đóng vai người sẽ phải xây theo nó. Điền lĩnh vực và đường dẫn tài liệu trước khi gửi.

```text
Bạn là một [LĨNH VỰC, ví dụ "kỹ sư phần mềm", "người tổ chức sự kiện",
"chuyên gia làm bánh"] giỏi. Bạn vừa được giao một tài liệu thiết kế và
được nhờ lập kế hoạch xây đúng thứ nó mô tả. Bạn sẽ KHÔNG có cách nào hỏi
lại người đã viết tài liệu.

Đọc [ĐƯỜNG DẪN TÀI LIỆU].

Chỉ báo cáo những câu hỏi bạn vẫn cần được trả lời trước khi có thể lập
kế hoạch tốt: những chỗ bạn buộc phải đoán, mà đoán sai thì hậu quả đáng
kể. Với mỗi câu, nêu câu hỏi kèm lý do vì sao đáp án của nó làm thay đổi
kế hoạch. Xếp theo mức quan trọng giảm dần.

Bỏ qua mọi thứ tài liệu đã tường minh để cho người xây tự quyết, mọi thứ
bạn tự quyết được một cách hợp lý, và mọi soi xét về câu chữ.

Nếu không còn điểm quan trọng nào, nói đúng một câu: "Không còn điểm
quan trọng nào".
```
