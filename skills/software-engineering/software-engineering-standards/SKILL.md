---
name: "software-engineering-standards"
description: "Bộ tiêu chuẩn kỹ thuật phần mềm và quy trình ra quyết định cho AI coding agent: chọn kiến trúc và pattern tương xứng (giải pháp đơn giản nhất trước), rồi giải thích, kiểm chứng và ghi lại quyết định. Phủ kiến trúc (modular monolith vs microservices, clean/hexagonal), resilience (retry, backoff, timeout, circuit breaker, fallback, bulkhead, rate limit), messaging (queue, DLQ, outbox), nhất quán dữ liệu (idempotency, caching, CQRS, event sourcing), saga, API/webhook và quy tắc bảo mật, testing và fitness functions, observability/CI-CD, agentic AI patterns, mẫu ADR và checklist review kiến trúc. Dùng khi chọn kiến trúc, review kiến trúc, có nên dùng microservices, có nên retry/cache/tách service/thêm pattern, tích hợp API/payment/queue bên thứ ba, review PR về kiến trúc/độ tin cậy, viết ADR hoặc soạn quy tắc AGENTS.md. Không dùng cho rà soát bảo mật sâu (đi code-security-review), gỡ nợ kỹ thuật code AI (đi ai-code-debt), săn lỗi (đi defect-discovery) hay thiết kế hệ thống kiểu phỏng vấn."
---

# Software Engineering Standards cho AI Coding Agents

> **Credits:** mduongvandinh/software-engineering-standards-for-ai-coding-agents (MIT)

> **Nguyên tắc cốt lõi:** Đây là thư viện tham chiếu và bộ quy tắc ra quyết định, **không phải** danh sách pattern bắt buộc phải áp dụng. Chọn giải pháp **đơn giản nhất** đáp ứng yêu cầu, nêu rõ giả định và trade-off, rồi kiểm chứng bằng test và công cụ tự động.

Mục tiêu của skill: giúp agent hiểu các lựa chọn kiến trúc/pattern, xác định vấn đề **trước** khi chọn giải pháp, biết khi nào nên và **không nên** dùng một pattern, kết hợp pattern mà không gây tác dụng phụ, viết code khớp kiến trúc hiện hữu, kiểm tra tuân thủ bằng test/linter/CI, và ghi lại quyết định để người đến sau hiểu bối cảnh.

## Ranh giới với các skill khác trong thư viện

Skill này là tầng **tiêu chuẩn ra quyết định kiến trúc và kỷ luật tương xứng** — nó trả lời "nên chọn gì, ở mức nào, và ghi lại quyết định ra sao". Nó không thay các skill chuyên sâu sau; gặp đúng việc của chúng thì chuyển sang:

- **Rà soát bảo mật sâu** (quét lỗ hổng, rà soát an ninh code) → `code-security-review`. File `references/security.md` trong skill này chỉ là quy tắc bảo mật ở mức quyết định thiết kế.
- **Gỡ nợ kỹ thuật trong code do AI sinh ra** → `ai-code-debt`.
- **Săn lỗi tiềm ẩn trong codebase** (rà soát để tìm và sửa lỗi) → `defect-discovery`.
- **Điều phối nhiều coding agent** làm một dự án → `coding-agent-orchestrator`.
- **Kiểm chứng một đầu ra quan trọng bằng hai người chấm độc lập** → `santa-method`.

## 0. Tương xứng trước tiên (đọc phần này trước khi làm gì khác)

Rủi ro lớn nhất khi dùng một thư viện ~80 pattern là **áp dụng quá tay**: thêm layer, interface, queue, circuit breaker, ADR… cho một thay đổi nhỏ. Điều đó đi ngược lại chính tinh thần của bộ tiêu chuẩn. Vì vậy, phân loại task trước:

| Loại thay đổi | Ví dụ | Cần làm |
|---|---|---|
| **Nhỏ / cục bộ** | Thêm field, sửa bug trong 1 module, CRUD endpoint theo convention sẵn có | Theo convention của repo, viết/cập nhật test, chạy checks, báo cáo trung thực (Definition of Done). **Không** thêm pattern, abstraction hay ADR. |
| **Có tích hợp / side effect** | Gọi API bên thứ ba, payment, webhook, queue consumer, cache | Như trên + trả lời các câu hỏi ở §3 về timeout, retry, idempotency; đọc reference tương ứng. |
| **Lớn / dài hạn** | Đổi kiến trúc, tách service, chọn datastore, workflow nhiều service, thay đổi contract | Chạy đủ workflow §2, so sánh phương án (gồm phương án đơn giản nhất), cân nhắc ADR, trình bày plan trước khi code. |

Khi người dùng hỏi "có nên dùng X không?", câu trả lời "không cần, vì…" là một câu trả lời hợp lệ và thường là câu trả lời đúng. Không dùng số lượng pattern được áp dụng làm thước đo chất lượng.

## 1. Thứ tự ưu tiên và mức độ quy tắc

**Khi chỉ dẫn mâu thuẫn, ưu tiên theo thứ tự:**

1. Yêu cầu cụ thể của người dùng và các ràng buộc pháp lý/bảo mật.
2. Quy tắc bảo mật và an toàn của tổ chức.
3. Quyết định kiến trúc đã được phê duyệt trong ADR.
4. Quy tắc riêng của repository/dự án (`AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `.agents/rules/`, convention).
5. Bộ tiêu chuẩn dùng chung này.
6. Best practices chung và sở thích cá nhân của AI.

Không tự ý ghi đè ADR đã được chấp thuận. Nếu ADR đã lỗi thời hoặc không còn phù hợp, **đề xuất ADR thay thế**.

**Ba mức độ quy tắc** — gắn nhãn khi khuyến nghị:

- **REQUIRED:** Bắt buộc vì liên quan đến an toàn, bảo mật, tính đúng đắn hoặc quy định dự án.
- **RECOMMENDED:** Nên áp dụng khi phù hợp; có thể chọn phương án khác nếu giải thích được.
- **CONDITIONAL:** Chỉ áp dụng khi điều kiện kỹ thuật/nghiệp vụ cụ thể tồn tại.

Không coi mọi pattern được liệt kê là REQUIRED.

**Quy tắc áp dụng nguyên tắc thiết kế:**

1. Không tạo interface cho mọi class một cách máy móc.
2. Không tạo thêm layer nếu layer đó không có trách nhiệm rõ ràng.
3. Không tách microservice chỉ vì muốn codebase trông hiện đại.
4. Không áp dụng CQRS, Event Sourcing, Saga hoặc distributed transaction nếu chưa có nhu cầu.
5. Không tối ưu hiệu năng trước khi có số liệu hoặc yêu cầu đo lường được.
6. Không hy sinh tính đúng đắn dữ liệu để đổi lấy tối ưu hiệu năng thiếu căn cứ.
7. Ưu tiên khả năng đọc, debug và vận hành trong dài hạn.

## 2. Workflow cho thay đổi lớn

**Trước khi triển khai:**

1. Đọc yêu cầu và xác định mục tiêu nghiệp vụ.
2. Thu thập functional requirements và NFR.
3. Kiểm tra repository, kiến trúc hiện tại và convention (đọc `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `.agents/rules/`, `docs/architecture/`, ADR nếu có).
4. Xác định module/boundary bị ảnh hưởng.
5. Xác định failure modes và security implications.
6. Đưa ra phương án, **bao gồm phương án đơn giản nhất**.
7. So sánh trade-off: complexity, cost, latency, reliability, maintainability.
8. Ghi rõ giả định và thông tin còn thiếu.
9. Tạo ADR nếu quyết định có ảnh hưởng dài hạn (mẫu: `assets/ADR-template.md`).
10. Chỉ triển khai sau khi đáp ứng yêu cầu phê duyệt của dự án.

**Sau triển khai:**

1. Chạy test và quality checks.
2. Kiểm tra dependency và boundary.
3. Kiểm tra timeout/retry/idempotency cho integration.
4. Kiểm tra logs, metrics, tracing và alert nếu cần.
5. Cập nhật tài liệu.
6. Báo cáo kết quả, rủi ro còn lại và test đã chạy.

## 3. Câu hỏi trước khi chọn pattern

- Vấn đề thực sự cần giải quyết là gì?
- Đây là lỗi tạm thời, lỗi vĩnh viễn hay lỗi nghiệp vụ?
- Hệ thống có thể chấp nhận eventual consistency không?
- Request có side effect không?
- Có idempotency không?
- Có deadline/timeout tổng không?
- Có nguy cơ retry storm hoặc queue growth không?
- Pattern làm tăng bao nhiêu thành phần và trạng thái?
- Có cách đơn giản hơn không?
- Làm sao kiểm thử và quan sát hành vi?

## 4. Khi đề xuất một pattern, trình bày tối thiểu

1. Vấn đề cần giải quyết.
2. Pattern được chọn và lý do.
3. Pattern thay thế đã cân nhắc.
4. Điều kiện **không** nên dùng.
5. Side effects và failure modes.
6. Cách test.
7. Metrics/logs cần theo dõi.

## 5. Không được làm

- Không áp dụng pattern chỉ vì tên pattern xuất hiện trong tài liệu.
- Không tự ý chuyển monolith thành microservices.
- Không retry vô hạn.
- Không retry thao tác ghi không idempotent.
- Không dùng fallback che giấu dữ liệu sai.
- Không dùng queue để né thiết kế transaction.
- Không tạo thêm agent nếu không có lợi ích rõ ràng.
- Không tự nhận đã kiểm tra bảo mật toàn diện khi chỉ chạy một linter.
- Không ghi secret vào source code, prompt, log hoặc test fixture; không tắt security control để test chạy qua (chi tiết: `references/security.md`).

## 6. Definition of Done

Một thay đổi chỉ được coi là hoàn tất khi:

- Code đáp ứng yêu cầu.
- Test liên quan đã chạy và kết quả được báo cáo.
- Lint/build/static checks đạt, hoặc ngoại lệ được nêu rõ.
- Security implications đã được xem xét.
- Architecture boundaries không bị vi phạm.
- Tài liệu/API/ADR được cập nhật nếu cần.
- Không để lại TODO quan trọng mà không ghi nhận.

**Không tuyên bố test đã pass nếu chưa thực sự chạy.** Nếu không chạy được (thiếu môi trường, thiếu quyền), nói rõ là chưa chạy và vì sao.

## 7. Đọc reference nào

Chỉ đọc file liên quan đến task — không cần đọc toàn bộ thư viện.

| Task liên quan đến | Đọc |
|---|---|
| Chọn kiến trúc, SOLID/DRY/KISS/YAGNI, GoF & enterprise patterns, C4 | `references/architecture-design.md` |
| Retry, backoff, timeout, circuit breaker, fallback, bulkhead, rate limit, backpressure, health check | `references/resilience.md` |
| Router, API gateway, reverse proxy, load balancer, service discovery, canary/blue-green, routing model AI | `references/routing.md` |
| Queue, pub/sub, competing consumers, DLQ, outbox/inbox, event types | `references/messaging.md` |
| Cache, idempotency, CQRS, event sourcing, locking, sharding/replica, data ownership | `references/data-consistency.md` |
| Saga, compensation, workflow engine, checkpoint, human approval | `references/distributed-workflows.md` |
| REST, OpenAPI, AsyncAPI, GraphQL, gRPC, webhook | `references/api-integration.md` |
| Hợp đồng lệnh CLI cho agent: doctor --json, discovery/resolve, write hẹp, raw escape hatch, companion skill | `references/hop-dong-lenh-cli.md` |
| Security by design, khu vực cần kiểm soát, quy tắc bảo mật cho AI agent | `references/security.md` |
| Testing pyramid, architecture fitness functions, công cụ | `references/testing-quality.md` |
| Twelve-Factor, observability, SLI/SLO, CI/CD, IaC | `references/devops-observability.md` |
| Hệ thống nhiều AI agent: router, supervisor, planner-executor, handoff, tool routing, memory | `references/agentic-ai.md` |
| Phối hợp pattern theo tình huống, phân biệt nhóm pattern, các cặp khái niệm dễ nhầm | `references/pattern-selection.md` |
| Review kiến trúc / PR theo checklist | `references/review-checklist.md` |
| Dựng repository standards dùng chung, lộ trình triển khai, chỉ số theo dõi | `references/standards-repo-setup.md` |
| Link GitHub/tài liệu tham khảo bên ngoài | `references/sources.md` |

**Templates (copy rồi điền):**

- `assets/ADR-template.md` — lưu tại `docs/architecture/decisions/NNNN-short-title.md`.
- `assets/pattern-template.md` — mẫu mô tả một pattern trong thư viện.
- `assets/AGENTS-template.md` — Engineering Constitution, dùng làm nền cho `AGENTS.md` của dự án (Codex và Antigravity đọc trực tiếp file này). `CLAUDE.md` hoặc `GEMINI.md` nên ngắn gọn và tham chiếu `AGENTS.md` thay vì sao chép, để tránh nhiều nguồn bị lệch nhau.

## Về thư mục evals

Thư mục `evals/` được giữ nguyên trạng từ bản gốc làm **tham chiếu thiết kế mẫu test hành vi cho skill** (3 test case: thay đổi nhỏ không over-engineering, retry thanh toán phải có idempotency, tư vấn không vội tách microservices — mỗi case có prompt, fixture và graders). Đây là mẫu thiết kế evals mà thư viện nhà chưa từng có; khi cần dựng evals cho một skill kỹ thuật khác, đọc cấu trúc ở đây trước.

- Chạy evals nghĩa là cho một coding agent làm thật test case rồi chấm bằng graders. Việc này **không phát sinh tiền mới**: nhà đã có sẵn các route model trong gói đang dùng (Muse, Antigravity qua hạn mức AI Pro, Codex qua gói ChatGPT Business) — chỉ tiêu hao hạn mức của các route đó, chạy một case là việc nhỏ. Lệnh gốc `claude plugin eval` cần Claude Code đã đăng nhập, mà Claude Code trên máy nhà chưa đăng nhập (gói Claude của người dùng không kèm Claude Code) — nên khi chạy evals, thực thi case qua Antigravity/Codex/Muse theo đúng prompt + fixture + graders của case, không phụ thuộc lệnh gốc.
- Hai file `place-files.sh` và các fixture `.py` trong evals là **vật liệu test**, không phải mã vận hành của skill; chỉ dùng trong ngữ cảnh chạy evals.

## 8. Báo cáo cuối task

Kết thúc bằng một tóm tắt ngắn gồm: file đã thay đổi, những gì đã xác minh (lệnh nào đã chạy, kết quả thật), quyết định/pattern đã chọn kèm lý do (nếu có), giả định, và rủi ro còn lại. Phân biệt rõ dữ kiện đã kiểm chứng với giả định.

---

**Tinh thần chung:** AI được tự do lựa chọn giải pháp kỹ thuật trong phạm vi ràng buộc, nhưng phải giải thích được quyết định, chứng minh tính đúng đắn và chịu sự kiểm tra tự động. Chất lượng phần mềm được đánh giá bằng mức độ đáp ứng nghiệp vụ, tính đúng đắn, khả năng bảo trì, bảo mật, độ tin cậy và chi phí vận hành — không phải số lượng kiến trúc hay pattern được dùng.

## Điểm agent hay đoán sai

- **Áp pattern quá tay cho thay đổi nhỏ:** thấy thư viện có ~80 pattern là muốn dùng — đúng điều §0 chống lại. Thay đổi nhỏ/cục bộ thì theo convention, viết test, báo cáo; không thêm layer, interface, queue hay ADR.
- **Coi số pattern áp dụng là thước đo chất lượng:** chất lượng đo bằng đáp ứng nghiệp vụ, tính đúng đắn, bảo trì, bảo mật, độ tin cậy và chi phí vận hành — không phải số kiến trúc đã dùng. Câu trả lời "không cần dùng X, vì…" thường là câu trả lời đúng.
- **Tự ý ghi đè ADR đã duyệt:** ADR đã được chấp thuận thì không sửa/ghi đè lặng lẽ; thấy lỗi thời thì đề xuất ADR thay thế và để người dùng quyết.
- **Tuyên bố test đạt khi chưa chạy thật:** chưa chạy được thì nói rõ chưa chạy và vì sao (thiếu môi trường, thiếu quyền) — không báo cáo kết quả tưởng tượng, kể cả khi code "trông đúng".
- **Dùng skill này thay cho `code-security-review`:** khi việc là rà soát bảo mật sâu, file `references/security.md` không đủ — chuyển đúng skill chuyên sâu thay vì tự nhận đã kiểm tra bảo mật toàn diện.
- **Chạy evals sai route hoặc tự ý chạy install.sh:** evals chạy qua các route model sẵn có của nhà (Antigravity/Codex/Muse) và chỉ tốn hạn mức, nhưng vẫn là việc phải được người dùng gật ở lượt đó vì nó chiếm hạn mức và thời gian máy; `install.sh` của bản gốc không nằm trong bản nhà và không được dùng làm đường cài — bản nhà đã sao chép thủ công vào thư viện.
