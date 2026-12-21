# Rule SaaS / AI / MCP (23–31)

> Viết lại từ vbsec (biến thể canonical) — lỗi của SaaS nhiều tenant, có AI/agent và MCP, mà rule kinh điển không bao quát. Đọc kèm `phuong-phap.md` (L1–L4, kỷ luật finding). File này giữ phần quyết định rule/mức; kiểm chứng từng bước, mẫu tìm kiếm, ví dụ, hướng sửa ở file chi tiết từng rule cuối trang.

Thuật ngữ: **prompt injection** (tiêm prompt) — chữ người khác viết vào ngữ cảnh mô hình như chỉ dẫn. **Excessive agency** (agent quá quyền) — agent hành động nguy hiểm không có người xác nhận thật. **Tenant isolation** (cô lập tenant) — dữ liệu khách này không lọt sang khách kia. **Dispatcher** — lớp chung mọi lời gọi tool đi qua. **Registry** — nơi đăng ký tool agent gọi được; còn trong registry là còn gọi được, bất kể tài liệu nói gì.

## Rule 23 — LLM-PROMPT-INJECTION · Trần: CRITICAL · CWE-1427, CWE-74 · OWASP LLM01/LLM05

Chữ người khác viết vào ngữ cảnh mô hình là một kênh lệnh (bình luận, tên việc, nội dung chuyển khoản, ticket, tệp tải lên, tài liệu RAG — truy xuất tài liệu liên quan đưa vào prompt). Kiểm quyền người gọi tool không đủ: quyền đúng, lệnh đến từ dữ liệu. Rule này soát **đường vào**; tool làm được gì thuộc 24.

- **CRITICAL:** chữ người khác ghép thẳng vào system prompt/instructions của mô hình có tool ghi; kết quả tool/prompt mang chữ người khác không tách, không đánh dấu, **và** cùng agent có tool xoá/duyệt/chốt/tiền/quyền, hoặc vừa đọc dữ liệu kín vừa ghi ra ngoài.
- **HIGH:** MCP/API agent trả chữ người khác chung khối chữ server, không lớp chung (lời dặn khởi tạo, khối đánh dấu dữ liệu ngoài), agent có tool ghi thường; tên trường ra lệnh (`instruction`, `hint`, `next_step`) chứa chữ người dùng; cờ server ra lệnh (`action_required`) cạnh chữ người khác; RAG/tóm tắt tệp, email, trang ngoài chèn vào prompt như chỉ dẫn.
- **MEDIUM:** có khối đánh dấu thiếu lời dặn khởi tạo hoặc ngược lại; lớp chung có nhưng tool đọc mới không đi qua/không khai được "có chữ người khác"; agent chỉ đọc.
- **KHÔNG finding:** không gọi mô hình/không lộ tool (SDK chỉ trong dependency, mẫu, test, eval); chữ chỉ do chính người gọi viết; kết quả tool chỉ dữ liệu server sinh (số, ngày, enum, id, trạng thái); dispatcher có lớp chung, mọi tool đọc đi qua (thiếu dò chuỗi giả lệnh chỉ hardening note); mô hình không tool, đầu ra hiển thị đã escape cho chính người hỏi, nguồn nội bộ đã tin. Một gốc = **một finding**, liệt kê tool bị ảnh hưởng.
- **Đối chiếu:** 24 hậu quả (hai gốc, hai finding); đầu ra mô hình vào sink không escape → rule của sink (03/02/21); 27 tool trả trường nhạy; 09 agent tải URL từ dữ liệu ngoài.

## Rule 24 — EXCESSIVE-AGENCY · Trần: CRITICAL · CWE-250, CWE-862 · OWASP LLM06/LLM02

Mô hình bị dữ liệu dẫn đi được (23), nên chốt chặn trong tay mô hình không phải chốt chặn: `confirm: true` mô hình tự điền, "chỉ gọi sau khi hỏi người dùng" trong mô tả tool, mã xác nhận trả cùng lượt nội dung cần duyệt. Soát **bề mặt tool**: làm được gì, điều gì thật buộc con người đồng ý.

- **CRITICAL:** tool chốt sổ/duyệt chi/chuyển tiền/đổi quyền/xoá dữ liệu cả tenant chạy ngay lượt đầu, xác nhận không có hoặc chỉ là tham số schema; mã xác nhận trả **cùng gói** bản nháp người khác soạn; tool đã quyết "chỉ làm trên web"/"đã gỡ" nhưng registry vẫn đăng ký, handler vẫn chạy.
- **HIGH:** tool xoá/hàng loạt/gửi ra ngoài chạy với `confirm`/`force` mô hình điền (kể cả hằng `true`); **rò qua cửa ghi** — cùng token vừa đọc dữ liệu kín (lương, lãi lỗ, hồ sơ) vừa ghi chữ tự do ra kênh người khác đọc, không gì nối hai việc; tool ghi/xoá khai `readOnlyHint: true`.
- **MEDIUM:** tool xoá/hàng loạt thiếu `destructiveHint: true`, tool chỉ đọc thiếu `readOnlyHint`, khi xác nhận server đã đúng; mã xác nhận không gắn tham số (mã bản A duyệt bản B), không hết hạn, dùng lại được.
- **KHÔNG finding:** agent không tool ghi (rò qua đọc → 27); tool ghi chỉ dữ liệu rủi ro thấp, hoàn tác được, của chính người gọi; xác nhận đúng (mã server phát lượt riêng chỉ chữ server, gắn tham số, hết hạn ngắn, một lần; hoặc lệnh chờ người bấm trên web); đọc kín/ghi ra ngoài hai scope tách lúc cấp quyền, hoặc ghi sau đọc nhạy qua xem trước; tool "định bỏ" có test không còn trong registry; thiếu annotation tool rủi ro thấp gộp 1 MEDIUM cả máy chủ.
- **Đối chiếu:** 23 đường vào (tool nguy hiểm vẫn finding ở đây dù đường vào tách tốt); 26 tool ghi không cùng luật quyền với web; 12 MCP/endpoint tool không xác thực người gọi; 27 tool đọc trả trường không được xem.

## Rule 25 — TENANT-ISOLATION · Trần: CRITICAL · CWE-639, CWE-284 · OWASP API1:2023, A01:2021

Nhiều công ty chung một DB; quyền đúng trong công ty mình nhưng dữ liệu công ty khác lọt ra/bị ghi đè — lọc bảng chính quên bảng phụ, job nền, cache, hoặc guard (lớp kiểm tự viết) cho qua câu nó không hiểu. Cùng tenant A lấy bản ghi B → 04; thiếu đăng nhập/vai → 12; **vượt tenant** → rule này. Một dòng code một rule.

- **CRITICAL:** truy vấn bảng có cột tenant từ request, không điều kiện tenant, không lớp trung tâm che; JOIN/subquery/`IN (SELECT…)`/`EXISTS` sang bảng khác bằng id request không lọc tenant ở bảng đó; tenant lấy từ body/query/header client thay vì phiên/claim đã xác minh; đường ghi nhận `tenant_id` từ input; guard SQL duy nhất và **fail-open** (câu không phân tích được thì cho qua).
- **HIGH:** job/cron/consumer/webhook không ngữ cảnh tenant (tin `tenant_id` payload không đối chiếu, tra id trần, quét mọi tenant gộp/gửi/ghi lẫn); cache key, tên tệp/đường dẫn, index tìm kiếm thiếu tenant và đoán được; guard kiểm "giá trị tenant có đâu đó"/"câu có chữ `tenant_id`" thay vì đúng vị trí (`cột = ?` sau WHERE/ON, **mọi** bảng).
- **MEDIUM:** sổ ngoại lệ bỏ lọc quá rộng: một lý do cả nhóm hàm, không ràng bảng, gồm hàm đã biết tenant.
- **KHÔNG finding:** app một tenant → 04/12; lọc ở **lớp trung tâm đã chứng minh** (RLS — bảo mật mức dòng theo biến phiên; global scope/middleware ORM; repository gốc luôn chèn tenant) và đường đang xét không thoát ra (tắt scope, raw SQL, kết nối quản trị); JOIN bảng con bằng khoá ngoại dòng đã lọc, khoá server đặt; bảng dùng chung có chủ ý, màn vận hành kiểm vai tường minh; tra trước khi biết tenant (đăng nhập email, webhook chữ ký) rồi gắn tenant dòng vừa tra.
- **Đối chiếu:** 26 đường phụ không lọc tenant vẫn gán rule này; 07 `tenant_id` qua bind cả body ưu tiên rule này nếu chuyển được bản ghi; 02 guard không thay tham số hoá.

## Rule 26 — AUTHZ-PATH-PARITY · Trần: CRITICAL · CWE-863, CWE-285 · OWASP API5:2023, A01:2021

Một đối tượng nhiều đường ghi: đường chính kiểm đúng, **đường phụ** (khôi phục bản cũ, sao chép quyền, import, đồng bộ, hàng loạt, tool agent, job nền) không kiểm cùng luật. Route nào cũng có middleware nên 12 không thấy; lỗi lộ khi đặt hai đường cạnh nhau. Finding luôn hai vị trí: nơi đường chính đặt luật, nơi đường phụ thiếu.

- **CRITICAL:** đường phụ cho vai thấp tự nâng quyền/cấp quyền đặc biệt (sao chép quyền, nhân bản tài khoản, mẫu vai, import kèm vai; cấp rộng hơn quyền người cấp); sửa/xoá dữ liệu tiền/bản ghi đã khoá, đã duyệt mà đường chính chặn.
- **HIGH:** đường phụ thiếu luật đường chính (chủ sở hữu, vai, phòng ban, trạng thái, hạn mức); **luật chỉ ở hộp chọn** (danh sách lựa chọn lọc, lệnh ghi nhận id bất kỳ); ẩn/gộp/xoá cha/chuyển nhóm làm đối tượng được bảo vệ biến mất/đổi nghĩa không qua luật "sửa"; đồng bộ khu A ghi bảng khu B bằng quyền A bỏ qua luật B; tool agent/API công khai gọi thẳng repository bỏ qua tầng dịch vụ kiểm quyền.
- **MEDIUM:** đúng quyền nhưng thiếu ràng buộc phụ (lý do, lịch sử); đường danh sách lỏng hơn hàm kiểm quyền (hiện thành viên đã nghỉ/tài khoản đã khoá).
- **KHÔNG finding:** mọi đường cùng hàm lõi chứa luật (đã đọc); đường phụ chặt hơn/chỉ vai cao hơn kiểm vai tường minh; không từ input người dùng (migration, seed, test); khác biệt có chủ ý ghi rõ; **không nêu được luật cụ thể** đường chính (file:dòng) thì hardening note; không xác thực → 12; một đường thiếu kiểm chủ → 04.
- **Đối chiếu:** 12 thiếu hẳn middleware; 04 chính kiểm chủ phụ không → rule này nêu cả hai; 25 thiếu lọc tenant; 24 đúng luật thiếu người xác nhận, bỏ qua luật web → rule này; 07 gốc bind không lọc trường, gốc thiếu luật "ai được cấp" → rule này; 28 không đường nào chặn đúng, chính chặn phụ quên → rule này.

## Rule 27 — EXCESSIVE-DATA-EXPOSURE · Trần: HIGH · CWE-200, CWE-213 · OWASP API3:2023, LLM02:2025

Được phép gọi endpoint nhưng phản hồi mang nhiều hơn thứ được xem: trả nguyên model/dòng DB; **phản hồi lệnh ghi thành cửa đọc** (quyền chỉ ghi nhận về số kế hoạch/số cũ); màn này che màn kia (danh sách, tìm kiếm, tool agent, thông báo) không che; xuất tệp/bản chụp/cache mang giá trị thật ngoài luật che. Có quyền với **bản ghi**, không quyền với **trường** (khác IDOR).

- **HIGH:** phản hồi (kể cả quan hệ nạp kèm) chứa bí mật xác thực (hash mật khẩu, secret 2FA, mã khôi phục, API key, refresh token); trường nghiệp vụ nhạy cho người không quyền xem trường, khi code có luật che nơi khác (mask, `view_*`); lệnh ghi trả số luật đọc chặn (giá trị cũ, kế hoạch, số dư, đối chiếu); xuất/báo cáo/bản chụp chứa trường bị che mà quyền xuất/đọc rộng hơn quyền xem trường.
- **MEDIUM:** lệnh ghi trả mã `match`/`mismatch` cho người chỉ ghi không trần lượt (dò nhị phân); nhật ký cũ → mới hiện trường bị che; bản chụp lưu giá trị, đọc chỉ lọc quyền **hiện tại** bỏ luật che lúc chụp; danh sách trả email/điện thoại người khác vượt nhu cầu; thông báo/webhook mang số kín tới người không được xem.
- **LOW:** phản hồi đã đăng nhập dữ liệu nhạy thiếu `Cache-Control: no-store`, gộp **một finding** cả app.
- **KHÔNG finding:** trả chính chủ/người có quyền xem trường; DTO/serializer allowlist không trường nhạy ("trả cả struct" không lỗi nếu struct không trường nhạy/bị loại khi serialize — đọc định nghĩa); không có quyền xem theo trường theo thiết kế và không phải bí mật xác thực — không tự đặt luật che; lệnh ghi trả đúng giá trị vừa gửi + id + trạng thái; vào log → 29, stack trace → 17; thiếu `no-store` trang không nhạy.
- **Đối chiếu:** 04 không quyền bản ghi; 26 lệch đường ghi, lệch che cửa đọc → rule này; 25 tenant khác; 07 nhận thừa trường (hay cặp cùng struct vừa bind vừa trả); 24 agent đọc kín ghi ra ngoài.

## Rule 28 — BUSINESS-STATE-INTEGRITY · Trần: CRITICAL · CWE-840, CWE-841, CWE-837 · OWASP API6:2023, A04:2021

Bất biến nghiệp vụ ("kỳ đã khoá không đổi", "mỗi sự kiện tiền tính một lần") chỉ kiểm đường chính, đường phụ bỏ ngỏ: số đã chốt đổi không dấu vết, tiền cộng hai lần. **Có file luật dự án:** đọc trước tiên, trích câu bị vi phạm vào finding. Không có: suy từ code (`status`, `locked_at`, hàm kiểm đường sửa chính), ghi rõ "bất biến suy ra từ code".

- **CRITICAL:** webhook thanh toán xử lý lại cùng sự kiện cộng tiền/kích hoạt nhiều lần (không khoá chống trùng mã giao dịch, "đã xử lý chưa" tách bước ghi); chuyển trạng thái hệ quả tiền không kiểm nguồn (hoàn tiền chưa thanh toán/đã hoàn, chi phiếu đã huỷ, `paid` từ request); số đã chốt sửa qua đường phụ bởi người không quyền mở lại.
- **HIGH:** bản ghi đã chốt đổi nghĩa/biến mất qua ẩn, gộp, xoá cha, khôi phục, import; tính lại ghi đè số kỳ đã chốt không lịch sử; dữ liệu mới vào kỳ đã khoá, ngày client gửi; cổng chặn chỉ đếm "phần tử đang bật" (tắt → chốt → bật lại); đếm đôi (JOIN 1-n rồi SUM, cả cha lẫn con) sai tiền/hạn mức; nhảy bước gọi thẳng API cuối.
- **MEDIUM:** mục HIGH dữ liệu không tiền/pháp lý, hoặc chỉ người có quyền mở lại đi được (mất lịch sử); người quyền thấp làm bước chốt người khác thất bại; webhook không chống trùng hệ quả chỉ thông báo/trùng bản ghi.
- **KHÔNG finding:** không khái niệm chốt/khoá/trạng thái cuối — không đoán bất biến; đường phụ gọi chung hàm kiểm (`ensureOpen`…) hoặc DB trigger/constraint (đọc hàm trước); luồng "mở lại" kiểm quyền + lịch sử; webhook INSERT mã sự kiện UNIQUE **trước** xử lý, hoặc `UPDATE … WHERE status='pending'` kiểm số dòng đổi; thiếu kiểm chữ ký → 12; thống kê không tiền/hạn mức lệch; chỉ lọt khi **song song** → 19; "nên có state machine" không chuỗi bước là hardening note.
- **Đối chiếu:** 26 lệch **quyền**, rule này lệch **bất biến trạng thái** (vừa thiếu quyền vừa phá khoá kỳ, hệ quả số chốt đổi → rule này); 19 chỉ song song, lọt cả tuần tự → rule này; 07 `status`/`paid` bind hàng loạt, gán tường minh không kiểm nguồn → rule này.

## Rule 29 — SENSITIVE-DATA-IN-LOGS · Trần: HIGH · CWE-532, CWE-117, CWE-779 · OWASP A09:2021

Log/nhật ký nhiều người đọc hơn, giữ lâu hơn, hiếm khi mã hoá: secret/PII lọt vào là lộ ngoài phân quyền. Nhóm hai: nhật ký kiểm toán không đáng tin (app tự sửa được, chèn dòng giả, nối sự kiện bằng id client). Mẫu hay gặp: middleware/dispatcher chung ghi nguyên tham số mọi lượt, chỉ lọc khoá tên giống secret.

- **HIGH:** ghi dạng chữ mật khẩu, token, API key, OTP, mã reset, số thẻ đầy đủ, CVV (log body đăng nhập/reset, dump `Authorization`/`Cookie`, URL có token); logger chung ghi nguyên body/tham số nơi có endpoint lương, mã số thuế, giấy tờ, sao kê, y tế, không che/chỉ lọc tên khoá `password|token`; trường mã hoá ở bảng nghiệp vụ nhưng bản chữ ở nhật ký/hàng đợi/bảng thử lại webhook; nhật ký vai thấp đọc được chứa số tiền/lý do của khu vai đó không được xem.
- **MEDIUM:** lỗi bên thứ ba log nguyên văn (email, token, body); PII thường mức info đường thường xuyên, giá trị lồng ghi nguyên; **log injection** — giá trị client nối dòng log chữ không bỏ xuống dòng; request/trace id từ header client làm khoá **nối sự kiện kiểm toán**; nhật ký tuyên bố bất biến nhưng app sửa được (`UPDATE`/`DELETE` bảng nhật ký, migration cấp toàn quyền); sự kiện chưa đăng nhập kích hoạt được ghi không trần làm chìm sự kiện thật.
- **KHÔNG finding:** id, mã lỗi, kích thước, số phần tử, 4 số cuối thẻ, token đã băm/tiền tố ngắn; lớp che phủ đúng trường nhạy (lọc tên khoá vẫn flag nếu trường nhạy tên không giống secret); tên nhạy giá trị không bí mật (`tokenCount`); test/seed/script dev; secret trong mã kể cả lời gọi log → 01; trả **response** → 17; logger JSON tự escape xuống dòng; request id chỉ in debug; "thiếu log" là hardening note; không bằng chứng quyền DB thì không đoán.
- **Đối chiếu:** 01 secret trong mã/config, rule này **lúc chạy** ghi ra log; 17 lộ ra response, rule này vào nơi lưu (vừa trả vừa log: hai finding); 27 API trả người gọi, màn nhật ký trả vai thấp gốc ghi thừa → rule này; 18 spam làm đầy nhật ký.

## Rule 30 — AUTH-SESSION-LIFECYCLE · Trần: HIGH · CWE-613, CWE-294, CWE-308, CWE-672 · OWASP A07:2021, API2:2023

Quyền cấp đúng lúc đầu nhưng **không chết đúng lúc**. **Điều kiện bắt buộc mọi finding:** (1) **ai cầm** token/quyền cũ (người đã nghỉ, kẻ lấy token trung gian, app đã gỡ, người phụ trách cũ), (2) **lấy/làm được gì** — thiếu một ý là hardening note; "token không hết hạn" tự nó không phải finding.

- **HIGH:** **token trung gian** (sau mật khẩu, trước 2FA/chọn tổ chức) dùng nhiều lần/cùng dạng access token → bỏ qua 2FA; **không thu hồi** khi đăng xuất/cho nghỉ/khoá, token chạy nhiều giờ vì tin claim (vai từ JWT không đọc DB); reset/đổi mật khẩu không huỷ phiên/refresh đang sống; **quyền đặc biệt gắn theo ứng dụng** (`client_id`) thay vì lần cấp phép (kết nối lại thừa hưởng; mở lại tài khoản đã nghỉ mang quyền cũ); **người duyệt chụp lúc tạo việc** (`approver_id`, đổi người phụ trách không tính lại); **thao tác nhạy không xác thực lại** trong app có 2FA (đổi email/mật khẩu không hỏi cũ, tắt 2FA, tạo API key, rút tiền); scope chỉ kiểm một số nhánh → token chỉ-ghi đọc được.
- **MEDIUM:** không thu hồi nhưng access token ≤ ~15 phút, refresh đã huỷ; thu hồi không phủ thứ đã phát hành (lời mời, link chia sẻ, API key); đổi người phụ trách việc chờ duyệt không chuyển; refresh không xoay, dùng lại không bị phát hiện; token trung gian một lần nhưng không gắn người/thiết bị, hạn dài.
- **KHÔNG finding:** không thoả điều kiện bắt buộc; middleware mỗi request đọc lại phiên/user DB, denylist/`token_version` (đọc middleware trước); không 2FA/xác thực lại thì không flag "thiếu step-up" (trừ đổi mật khẩu không hỏi cũ); người duyệt tính **lúc duyệt** từ cơ cấu hiện tại; thuật toán/chữ ký/`alg: none` → 14; thử mật khẩu/OTP → 06; không kiểm quyền gì → 12 (rule này: quyền từng đúng rồi không thu hồi/tính lại).
- **Đối chiếu:** 14 token **giả mạo được**, rule này token **thật** quá vòng đời; 06 đoán, rule này dùng lại thứ đã cấp; 26 đường kiểm khác nhau, rule này kiểm đúng trên dữ liệu quyền đã cũ; 19 thu hồi/dùng chen nhau cùng thời điểm.

## Rule 31 — RESOURCE-EXHAUSTION · Trần: HIGH · CWE-400, CWE-409, CWE-770, CWE-1333 · OWASP API4:2023

**Một** request rẻ với người gửi đắt với server. Khác 18: rule đó "gọi **bao nhiêu lần**", rule này "**mỗi lần** tốn bao nhiêu".

- **HIGH:** chưa đăng nhập/user thường gửi được, một request chiếm hàng trăm MB hoặc treo CPU nhiều giây: **bom giải nén qua body** (tự bung `Content-Encoding: gzip|br|deflate`, trần chỉ tính byte nén; tự giải nén đọc hết không trần); **chặn header lọt** (chỉ đọc một dòng `Content-Encoding`, hai header là qua); **zip/tar tải lên** không trần tổng kích thước thật/số entry (tin kích thước header entry là tin attacker); **đọc body/upload vào RAM không trần**; **ReDoS** (regex treo CPU): lượng từ lồng (`(a+)+`) hoặc regex user gửi, input không cắt, engine quay lui (JS, PHP PCRE, Python `re`).
- **MEDIUM:** `limit`/`page_size` không trần; export không phân trang bảng tăng dần; khoảng thời gian không giới hạn + `LIKE '%…%'` quét toàn bảng; mỗi request đọc **toàn bộ** bảng vào RAM lọc trong code; trần sai đơn vị (từng trường không số phần tử; ký tự khi cột giới hạn byte); JSON/GraphQL lồng sâu không giới hạn; mục HIGH cần vai tin cậy/trần lỏng.
- **KHÔNG finding:** số lượt gọi → 18/06; có trần trong repo (`MaxBytesReader`, `LimitReader`, `BodyLimit`, `express.json({limit})`, multer `limits`, `client_max_body_size`, `MAX_CONTENT_LENGTH`, `post_max_size`) — trần body không che bom giải nén bung sau khi đếm; mặc định framework có trần (Express 100kb, Django 2,5MB) không nới; Go `regexp` RE2 tuyến tính, regex input đã cắt ngắn; chỉ admin/job nội bộ/CLI/migrate; bảng nhỏ cố định; loại file → 16, zip `../` → 10; "query chậm"/thiếu index/N+1 không phải lỗ hổng — cần **input cụ thể** + **bậc chi phí** (KB → GB, n → n²).
- **Đối chiếu:** 18 tần suất, rule này chi phí **mỗi** request (cả hai: finding ở đây, ghi thêm thiếu rate limit); 16 nội dung file, rule này kích thước/bom; 10 zip slip; 22 CVE thư viện, cấu hình dùng sai ở đây; 28 nhồi dữ liệu phá bước chốt.

## Detail Files

Mỗi file giữ kiểm chứng từng bước, mẫu tìm kiếm, ví dụ, hướng sửa của một rule; mở bằng `muse.read` khi soát thật rule đó:

- `references/rule-saas-ai-23.md` — tiêm prompt: bề mặt LLM, khối đánh dấu, lớp chung dispatcher.
- `references/rule-saas-ai-24.md` — agent quá quyền: bảng tool, ai xác nhận, rò qua cửa ghi.
- `references/rule-saas-ai-25.md` — cô lập tenant: mọi bảng/đường, guard, cache/job, test hai tenant.
- `references/rule-saas-ai-26.md` — lệch đường: liệt kê mọi đường ghi, bảng so, finding hai vị trí.
- `references/rule-saas-ai-27.md` — lộ dữ liệu: trường nhạy, mọi cửa ra, lệnh ghi thành cửa đọc.
- `references/rule-saas-ai-28.md` — trạng thái/tiền: bất biến, webhook chống trùng, đếm đôi.
- `references/rule-saas-ai-29.md` — log: điểm ghi chung, allowlist, nhật ký đáng tin, xoay secret đã lỡ ghi.
- `references/rule-saas-ai-30.md` — vòng đời phiên: token trung gian, thu hồi, cột chụp người duyệt.
- `references/rule-saas-ai-31.md` — tài nguyên: trần sau giải nén, archive, ReDoS, trần đúng đơn vị.
