---
name: "handoff"
description: "Nén đoạn hội thoại hiện tại thành một tài liệu bàn giao để một phiên làm việc hoặc một đoạn chat khác tiếp quản trơn tru: trạng thái đã kiểm chứng, việc còn dở, đường dẫn artifact, ranh giới được phép và bước tiếp theo cụ thể. Dùng khi người dùng muốn tách chủ đề sang đoạn chat phụ, chuyển việc giữa các phiên, hoặc nói 'bàn giao', 'handoff', 'tóm tắt để chat khác làm tiếp'."
---
# Bàn giao phiên làm việc (handoff)

> **Credits:** Thích nghi từ skill `handoff` của Matt Pocock (MIT) trong kho VAS (huytran1120/vie-agentic-skills)

_Thích nghi cho Muse từ skill `handoff` của Matt Pocock (repo mattpocock/skills, MIT) trong kho VAS `được lưu kèm trong thư viện cá nhân Điểm khác với bản gốc: bản gốc lưu tài liệu bàn giao vào thư mục tạm riêng tư; bản này ưu tiên đích bền mà người dùng đang dùng (thư mục dự án, gói tài liệu, hoặc đoạn chat phụ của Muse) vì việc của người dùng chạy dài qua nhiều phiên._

## Khi nào dùng

- Người dùng muốn tách một chủ đề sang đoạn chat phụ và chuyển toàn bộ ngữ cảnh qua đó (đúng tình huống đã làm với đoạn chat "recraft").
- Một phiên làm việc sắp kết thúc nhưng việc còn dở, cần phiên sau tiếp quản không mất mát.
- Chuyển một phần việc cho một agent khác (subagent, coding agent) kèm toàn bộ ngữ cảnh cần thiết.

## Nội dung tài liệu bàn giao

Tài liệu bàn giao tóm tắt đoạn hội thoại để một agent mới tiếp tục được việc. Bắt buộc có:

- **Trạng thái đã kiểm chứng**: việc đã xong kèm bằng chứng (số test đã chạy, đường dẫn file, commit/branch chính xác, kết quả đo thật). Phân biệt rõ kết quả đã quan sát với giả định.
- **Việc chưa xong**: danh sách cụ thể, kèm trạng thái từng việc và điều đang chặn (nếu có).
- **Artifact liên quan**: đường dẫn tuyệt đối tới file, thư mục dự án, gói tài liệu; branch/commit nếu là repo Git.
- **Ranh giới được phép**: những gì phiên nhận không được tự làm (đăng nhập, chi tiền, gửi tin ra ngoài, mở lại các quyết định người dùng đã gác lại...). Ghi nguyên các ranh giới đang hiệu lực trong hội thoại.
- **Bước tiếp theo cụ thể**: một hành động kế tiếp rõ ràng nhất, không phải một thực đơn lựa chọn.
- **Skill gợi ý**: một mục liệt kê các skill mà agent nhận nên gọi cho việc tiếp theo (tên skill trong Muse, ví dụ `coding-agent-orchestrator`, `ai-code-debt`).

## Nguyên tắc

- **Không lặp nội dung đã nằm ở artifact khác.** PRD, plan, spec, commit, diff đã có sẵn thì trích dẫn bằng đường dẫn/URL, không chép lại vào tài liệu bàn giao.
- **Khử thông tin nhạy cảm.** Không đưa mật khẩu, API key, token, mã một lần hay dữ liệu cá nhân không cần cho việc tiếp quản vào tài liệu bàn giao. Chỉ ghi nơi cất (ví dụ "key nằm trong Secure Vault") nếu việc tiếp theo cần biết.
- **Tài liệu bàn giao không tự nó uỷ quyền** nhắn tin hay giao việc cho agent khác. Việc gửi là hành động riêng, chỉ làm khi người dùng yêu cầu.

## Đích lưu và cách gửi trong Muse

Theo thứ tự ưu tiên:

1. Người dùng nêu đích cụ thể thì theo đúng đích đó.
2. Việc thuộc một dự án/gói tài liệu có sẵn: lưu file `HANDOFF.md` (hoặc `ban-giao.md`) vào thư mục gốc của gói, để cạnh README của gói.
3. Người dùng muốn mở đoạn chat phụ cho chủ đề: tạo chat bằng `chat.create` (chế độ fork khi ngữ cảnh đoạn chat hiện tại liên quan) rồi gửi nội dung bàn giao bằng `chat.send_message` vào chat đó — nội dung gửi chính là tài liệu bàn giao, viết gọn nhưng đủ các mục ở trên.
4. Chỉ khi không có đích bền nào phù hợp mới lưu vào thư mục tạm riêng tư và báo rõ đường dẫn tuyệt đối kèm lưu ý thư mục tạm có thể bị hệ điều hành dọn.

- Nếu người dùng kèm mô tả trọng tâm của phiên tiếp theo (ví dụ "phiên sau tập trung vào Phase 2"), coi đó là định hướng và cắt tài liệu bàn giao theo trọng tâm đó.
- Sau khi gửi/lưu, báo người dùng: đích ở đâu, và đoạn chat/nguồn gốc từ nay tập trung vào gì (nếu có tách chủ đề).

## Điểm agent hay đoán sai

- Bàn giao vào thư mục tạm — đích bàn giao phải bền: file trong gói dự án, hoặc một đoạn chat phụ được tạo và gửi nội dung sang.
