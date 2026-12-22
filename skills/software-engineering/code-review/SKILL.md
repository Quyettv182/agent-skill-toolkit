---
name: "code-review"
description: "Review thay đổi code theo hai trục độc lập chạy song song bằng subagent: trục Chuẩn (code có đúng chuẩn mực đã ghi của repo và có mùi code Fowler không) và trục Spec (code có làm đúng phiếu việc/spec gốc không). Dùng khi người dùng muốn review một branch, một PR hoặc thay đổi từ một điểm cố định. Cũng chứa kỷ luật phía nhận code review: kiểm chứng từng phản hồi trước khi làm theo, cấm đồng ý lấy lệ — dùng khi chính mình hoặc worker của mình nhận phản hồi review và phải quyết định làm theo tới đâu."
---
# Review hai trục: Chuẩn và Spec

> **Credits:** Thích nghi từ skill `code-review` của Matt Pocock (MIT) trong kho VAS (huytran1120/vie-agentic-skills)

_Thích nghi cho Muse từ skill `code-review` của Matt Pocock (repo mattpocock/skills, MIT) trong kho VAS `được lưu kèm trong thư viện cá nhân Bản quyền gốc giữ ở file `UPSTREAM-LICENSE.txt` kèm thư mục này._

## Khi nào dùng

- Dùng khi người dùng muốn review một branch, một PR, hoặc toàn bộ thay đổi kể từ một điểm cố định (commit, branch, tag) trong một repo Git.
- Đặc biệt hợp với vòng nghiệm thu của skill `coding-agent-orchestrator`: sau khi một coding agent giao việc trên branch `agent/<agent>-<task-id>`, review branch đó trước khi gộp.

## Nguyên tắc cốt lõi

Review theo **hai trục độc lập, chạy song song, báo cáo tách bạch, không trộn xếp hạng**:

- **Chuẩn (Standards)**: code có tuân theo chuẩn mực đã ghi của repo không, và có "mùi code" kinh điển không.
- **Spec**: code có thực hiện đúng và đủ phiếu việc / spec gốc không, có làm thừa ngoài phạm vi không.

Một thay đổi có thể đạt trục này mà trượt trục kia. Gộp hai trục thành một điểm số duy nhất sẽ che mất điều đó, nên tuyệt đối không gộp.

## Quy trình

### 1. Ghim điểm cố định

- Điểm cố định là thứ người dùng nêu (SHA, tên branch, tag, `main`, `HEAD~5`...). Chưa nêu thì hỏi đúng một câu đó.
- Kiểm tra điểm cố định resolve được (`git rev-parse <điểm>`) và diff không rỗng trước khi gọi subagent; ref sai hoặc diff rỗng phải dừng ở đây.
- Lệnh diff dùng ba chấm để so với merge-base: `git diff <điểm>...HEAD`. Ghi kèm danh sách commit: `git log <điểm>..HEAD --oneline`.

### 2. Tìm nguồn spec

Tìm theo thứ tự, dừng ở nguồn đầu tiên thấy:

1. Phiếu việc trong thư mục `TASKS/` của repo hoặc của gói dự án.
2. File spec: `SPEC*.md` trong thư mục dự án, thư mục `spec/` của gói tài liệu, hoặc `GOAL.md` của goal liên quan.
3. Tham chiếu issue trong commit message (`#123`, `Closes #45`) — đọc qua connector GitHub nếu đã kết nối.
4. Đường dẫn người dùng đưa trực tiếp.
5. Không thấy gì: hỏi người dùng spec ở đâu. Nếu không có spec, bỏ qua trục Spec và ghi rõ "không có spec" trong báo cáo.

### 3. Tìm nguồn chuẩn

- Quét repo tìm mọi file ghi cách viết code: `AGENTS.md`, `CONTRIBUTING.md`, `CODING_STANDARDS.md`, file cấu hình lint/format của dự án. Có file chuẩn thì bắt buộc đưa vào danh sách.
- Cộng thêm **nền mùi code Fowler** dưới đây, áp dụng kể cả khi repo không ghi chuẩn nào. Hai luật ràng buộc:
  - **Chuẩn của repo thắng**: repo ghi nhận điều gì thì điều đó không bị tính là mùi.
  - **Mùi luôn là phán đoán, không phải vi phạm cứng**: ghi nhãn dạng "có thể là Feature Envy", và bỏ qua những gì công cụ lint/format đã tự kiểm.

Nền mùi code (cái gì → sửa thế nào), đối chiếu với diff:

- **Mysterious Name**: tên hàm/biến/kiểu không nói lên nó làm gì → đổi tên; không tìm được tên trung thực thì thiết kế đang mờ.
- **Duplicated Code**: cùng một hình logic xuất hiện ở nhiều chỗ trong thay đổi → trích phần chung, gọi từ cả hai nơi.
- **Feature Envy**: một method với vào dữ liệu của object khác nhiều hơn của chính nó → chuyển method sang chỗ dữ liệu nó "ghen tị".
- **Data Clumps**: cùng vài field/tham số luôn đi cùng nhau → đóng gói thành một kiểu riêng.
- **Primitive Obsession**: dùng primitive/string thay cho một khái niệm nghiệp vụ đáng có kiểu riêng → tạo kiểu nhỏ cho khái niệm đó.
- **Repeated Switches**: cùng một switch/if-cascade trên cùng một kiểu lặp lại → thay bằng polymorphism hoặc một map dùng chung.
- **Shotgun Surgery**: một thay đổi logic buộc sửa rải rác nhiều file → gom những gì cùng thay đổi vào một module.
- **Divergent Change**: một file/module bị sửa vì nhiều lý do không liên quan → tách để mỗi module thay đổi vì một lý do.
- **Speculative Generality**: trừu tượng, tham số, hook thêm vào cho nhu cầu spec không có → xoá, inline lại cho đến khi có nhu cầu thật.
- **Message Chains**: chuỗi gọi dài `a.b().c().d()` mà caller không nên phụ thuộc → giấu sau một method trên object đầu tiên.
- **Middle Man**: class/hàm gần như chỉ uỷ nhiệm tiếp → cắt, gọi thẳng đích thật.
- **Refused Bequest**: subclass phớt lờ hoặc ghi đè phần lớn thứ nó thừa kế → bỏ thừa kế, dùng composition.

### 4. Chạy hai subagent song song

- Dùng `subagent.spawn` gọi **cả hai trong cùng một lượt** để hai trục không nhiễm ngữ cảnh của nhau.
- Prompt cho subagent trục Chuẩn gồm: lệnh diff và danh sách commit đầy đủ; danh sách file nguồn chuẩn ở bước 3 **cộng toàn văn nền mùi code ở bước 3** (subagent không tự thấy được nền này); và brief: "Báo cáo theo từng file/hunk: (a) mọi chỗ diff vi phạm chuẩn đã ghi — trích dẫn file chuẩn và điều khoản; (b) mọi mùi nền phát hiện — nêu tên mùi và trích hunk. Phân biệt vi phạm cứng (chỉ dành cho chuẩn đã ghi) với phán đoán (mùi luôn là phán đoán; chuẩn repo ghi nhận thì thắng nền). Bỏ qua những gì công cụ đã tự kiểm. Dưới 400 chữ."
- Prompt cho subagent trục Spec gồm: lệnh diff và danh sách commit; đường dẫn hoặc nội dung spec; và brief: "Báo cáo: (a) yêu cầu spec đòi mà thiếu hoặc làm dở; (b) hành vi trong diff mà spec không đòi (làm thừa phạm vi); (c) yêu cầu trông như đã làm nhưng cách làm có vẻ sai. Mỗi phát hiện trích đúng dòng spec. Dưới 400 chữ."
- Không có spec thì bỏ subagent trục Spec và ghi chú trong báo cáo cuối.

### 5. Tổng hợp

- Trình bày hai báo cáo dưới hai đề mục `## Chuẩn` và `## Spec`, nguyên văn hoặc chỉ gọt nhẹ. **Không trộn, không xếp hạng lại** giữa hai trục.
- Kết bằng một dòng tổng kết: số phát hiện mỗi trục, và vấn đề nặng nhất *trong từng trục* (nếu có). Không chọn một "vấn đề nặng nhất chung" xuyên trục.
- Đây là bước review, chưa phải lệnh sửa. Chỉ sửa code khi người dùng yêu cầu sau khi xem báo cáo.

## Phía nhận review (đối trọng với hai trục ở trên)

Các mục trên lo phía **đi review** một thay đổi của người khác. Khi chiều ngược lại xảy ra — chính mình hoặc worker của mình **nhận** phản hồi review (từ báo cáo hai trục của skill này, từ người dùng, hay từ reviewer ngoài) và phải quyết định làm theo tới đâu — áp kỷ luật ở `references/nhan-code-review.md`. Ba luật lõi của phía nhận:

- **Báo cáo review là đầu vào, không phải mệnh lệnh tự động thi hành.** Từng phát hiện — kể cả phát hiện của chính hai trục trong skill này — phải qua kiểm chứng với codebase thật trước khi thành thay đổi code: đọc → hiểu → kiểm chứng → đánh giá → phản hồi → làm từng ý một, test sau mỗi ý.
- **Cấm đồng ý lấy lệ và cảm ơn rỗng.** Không "đúng rồi!", không "ý hay!". Xác nhận bằng nội dung kỹ thuật cụ thể hoặc bằng diff đã sửa; ý sai thì phản biện bằng bằng chứng, ý chưa rõ thì dừng toàn bộ và hỏi trước khi làm bất kỳ ý nào.
- **Phân biệt nguồn:** phản hồi từ người dùng/main agent thì tin cậy nhưng vẫn hỏi khi phạm vi chưa rõ; phản hồi từ reviewer ngoài thì hoài nghi nhưng kiểm tra cẩn thận, và luôn qua phép thử YAGNI (đừng xây thứ chưa ai cần) với các ý "làm cho đàng hoàng".

## Điểm agent hay đoán sai

- Gộp hai trục Chuẩn và Spec thành một lần review — phải chạy hai subagent song song, mỗi trục một.
- Lấy spec từ trí nhớ thay vì đọc từ `TASKS/`, `SPEC*.md`, `GOAL.md` của dự án.
- Nhận phản hồi review là làm theo ngay cả chùm, kèm câu đồng ý lấy lệ — phía nhận có kỷ luật riêng ở `references/nhan-code-review.md`: kiểm chứng từng ý với codebase trước, ý chưa rõ thì dừng toàn bộ để hỏi, sửa từng ý một và test sau mỗi ý.
