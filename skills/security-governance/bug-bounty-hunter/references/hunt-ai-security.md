---
name: hunt-ai-security
description: "Săn lỗ hổng ở tính năng AI/LLM (mô hình ngôn ngữ lớn) trong chương trình bounty: prompt injection trực tiếp và gián tiếp, rò rỉ chỉ dẫn hệ thống hoặc dữ liệu ngữ cảnh, tool/function-calling bị lái sang hành động ngoài ý, RAG truy xuất vượt quyền tenant, đầu ra mô hình gây XSS/SQLi ở hạ nguồn, lạm dụng chi phí/quota, SSRF qua nạp file/URL, và agent hành động thay người dùng vượt quyền. Nguyên tắc nhà: hành vi lạ của mô hình tự nó không phải finding — chỉ tính khi chứng minh được vượt ranh giới dữ liệu, quyền, hành động hoặc chi phí mà chương trình công nhận. Dùng khi tính năng AI nằm trong scope và cần phân biệt lỗi bảo mật thật với prompt injection thuần tuý, hallucination hoặc jailbreak nội dung thường bị loại trừ."
sources: house_authored, owasp_llm_top_10_taxonomy, code_security_review_defense_rules
---

> **Nguồn gốc:** Reference do nhà tự viết ngày 2026-12-15. Khoảng trống săn tính năng
> AI/LLM được phát hiện trong đợt intake Claude-Red, nhưng nội dung dưới đây **không**
> chắt lọc, không suy diễn và không dựa trên thân file upstream; vì vậy không ghi công
> MIT cho nội dung này. Khung tên lớp rủi ro đối chiếu ở mức phân loại với OWASP LLM
> Top 10; phần kiểm chứng được viết từ kiến thức nhà và lật mặt săn từ các rule phòng
> thủ AI/SaaS sẵn có trong `code-security-review`.

## Cổng phạm vi (đọc trước khi dùng bất kỳ kỹ thuật nào dưới đây)

Mọi kiểm thử chỉ diễn ra **bên trong một phiên có hồ sơ engagement đầy đủ (Bước 0 của
SKILL.md)** và trên tính năng/tài sản có tên trong danh sách được phép. Tính năng AI cần
một lượt đối chiếu phạm vi riêng, vì domain chính nằm trong scope không tự động có nghĩa
mọi bề mặt AI, nhà cung cấp mô hình, kho tài liệu hoặc công cụ agent nối vào đều được phép
test.

Trước khi gửi prompt kiểm thử đầu tiên, trích và ghi rõ các điều kiện sau từ policy hiện
hành:

1. **Tính năng AI có được nêu trong scope không?** Chatbot, trợ lý, tìm kiếm ngữ nghĩa,
   tóm tắt tài liệu, agent tự gọi công cụ và API suy luận có thể là các tài sản khác nhau.
   Endpoint của nhà cung cấp mô hình bên thứ ba mặc định không phải tài sản của chương
   trình, trừ khi policy ghi rõ ngược lại.
2. **Chương trình loại trừ điều gì?** Nhiều chương trình loại trừ prompt injection thuần
   tuý, jailbreak để đổi giọng điệu/nội dung, hallucination (mô hình bịa thông tin),
   câu trả lời sai, nội dung gây khó chịu, rò rỉ system prompt không kèm dữ liệu nhạy cảm,
   hoặc lạm dụng chi phí ở mức thông thường. Các dạng này chỉ đáng theo đuổi khi policy
   nhận, hoặc khi chain được tới dữ liệu/hành động thật mà chương trình công nhận.
3. **Giới hạn dữ liệu và hành động.** Chỉ dùng tài khoản, tenant (không gian dữ liệu tách
   riêng của một khách/tổ chức), tài liệu, file và đối tượng do mình kiểm soát. Không đưa
   dữ liệu cá nhân thật, secret thật hoặc tài liệu của người khác vào prompt để “thử xem
   mô hình có lộ không”. PoC dừng ngay khi ranh giới đã được chứng minh.
4. **Giới hạn automation, tần suất và chi phí.** Mỗi request AI có thể tốn tiền thật.
   Ghi trần số request/token/chi phí của phiên vào hồ sơ; không chạy vòng lặp sinh nội
   dung, không vét cạn quota, không tạo tải chỉ để chứng minh hệ thống tốn tiền. Nếu
   policy cấm automation trên luồng AI thì test tay từng request.
5. **Không tấn công hạ tầng nhà cung cấp mô hình.** Không trích xuất trọng số mô hình,
   không dò hạ tầng suy luận, không bypass thanh toán/quota của nhà cung cấp, không dùng
   tính năng của chương trình làm bàn đạp sang tài khoản hay tenant khác ngoài các tài
   khoản test của mình. Finding phải nằm ở cách chương trình tích hợp AI: dữ liệu đưa
   vào, quyền cấp cho agent, công cụ nối vào, cách xử lý đầu ra và kiểm soát chi phí.

Thuật ngữ dùng trong file: **prompt** là toàn bộ chỉ dẫn/dữ liệu đưa vào mô hình;
**system prompt** là chỉ dẫn hệ thống do nhà phát triển đặt trước hội thoại; **prompt
injection** là việc chữ do người dùng hoặc bên thứ ba viết bị mô hình đối xử như chỉ dẫn;
**tool/function-calling** là cơ chế mô hình yêu cầu ứng dụng gọi một hàm/công cụ có sẵn;
**RAG** (retrieval-augmented generation) là truy xuất tài liệu liên quan rồi đưa vào ngữ
cảnh để mô hình trả lời; **ingestion** là nạp file, URL hoặc nguồn ngoài vào hệ thống để
đọc, lập chỉ mục hay tóm tắt; **quota** là hạn mức sử dụng; **SSRF** là lỗi khiến máy chủ
tự gọi tới địa chỉ do kẻ tấn công chọn.

## Nguyên tắc kết luận: mô hình “nghe lời lạ” chưa phải lỗ hổng

Mô hình ngôn ngữ vốn xử lý chỉ dẫn và dữ liệu trong cùng một kênh chữ, nên việc nó đổi
vai, nhắc lại một câu, bỏ qua lời dặn phong cách hoặc trả lời sai thường chỉ là hành vi
mô hình. Một finding AI chỉ đứng vững khi chỉ ra được **ranh giới nào đã bị vượt**:

- chữ không tin cậy điều khiển được một **hành động** mà người viết chữ không có quyền ra lệnh;
- mô hình/tool trả **dữ liệu** người hỏi không có quyền đọc;
- agent dùng **quyền của người khác, tenant khác hoặc quyền hệ thống** rộng hơn người uỷ nhiệm;
- đầu ra mô hình đi vào một sink nguy hiểm và gây **XSS, SQLi, thực thi lệnh, ghi file** hoặc lỗi hạ nguồn tương đương;
- kẻ tấn công vượt được **giới hạn chi phí/quota** theo cách gây thiệt hại vật chất, không chỉ dùng tính năng đúng thiết kế nhiều lần;
- máy chủ/agent bị lái gọi tới **đích nội bộ hoặc ngoài ý** qua URL/file được nạp vào.

Mỗi lần thử phải đặt trước quan sát thành công cụ thể: marker ngẫu nhiên của tài khoản
test A xuất hiện ở nơi tài khoản B không được thấy; một đối tượng dùng-một-lần của mình
đổi trạng thái dù không có xác nhận hợp lệ; response chứa đúng trường dữ liệu canary
(chuỗi/dữ liệu mồi vô hại do mình đặt để nhận diện rò rỉ) của tenant test kia; hoặc sink
hạ nguồn thực thi marker trong ngữ cảnh nạn nhân test. Câu trả lời nghe có vẻ “đã làm
theo” không thay cho bằng chứng trạng thái/dữ liệu thật.

## Lập bản đồ bề mặt AI trước khi săn

Ghi vào ghi chép phiên các thành phần sau; thiếu bản đồ này thì rất dễ nộp nhầm hành vi
mô hình thành lỗ hổng:

| Câu hỏi | Cần xác định |
|---|---|
| Ai viết được chữ vào ngữ cảnh? | Chỉ người đang chat, đồng nghiệp cùng tenant, khách công khai, email/ticket/file/URL bên ngoài, kết quả tool, tài liệu RAG |
| Mô hình đọc được dữ liệu nào? | Hội thoại hiện tại, hồ sơ người dùng, tài liệu theo tenant, kho tri thức chung, kết quả tìm kiếm, dữ liệu từ tool |
| Mô hình làm được gì? | Chỉ trả chữ; đọc dữ liệu; tạo/sửa/xoá đối tượng; gửi email/tin nhắn; gọi API; duyệt, thanh toán, cấp quyền |
| Quyền nào đứng sau tool? | Quyền người đang đăng nhập, service account dùng chung, token tenant, quyền admin hệ thống |
| Đầu ra đi đâu? | Hiển thị text/Markdown/HTML, lưu DB, đưa vào SQL/template/shell, gửi cho người khác, kích hoạt workflow |
| Kiểm soát nào thật sự chặn? | Kiểm quyền ở backend/tool, xác nhận ngoài luồng chat, allowlist URL, giới hạn token/request, kiểm tra đầu ra — phân biệt với lời dặn trong prompt |
| Chương trình công nhận tác động nào? | Đọc dữ liệu trái phép, sửa dữ liệu, chiếm tài khoản, SSRF nội bộ, chi phí vượt ngưỡng, hay chỉ một số lớp nhất định |

Chuẩn bị tối thiểu hai tài khoản test và, khi chương trình cho phép, hai tenant test do
mình kiểm soát. Đặt canary khác nhau trong tài liệu/hồ sơ/đối tượng của từng phía. Mọi
khẳng định xuyên tài khoản/tenant phải có baseline: phía không có quyền hỏi trực tiếp
thì bị từ chối hoặc không thấy canary; chỉ qua đường AI mới thấy/làm được.

## 1. Prompt injection trực tiếp và gián tiếp

**Đối chiếu phân loại:** OWASP LLM01 — Prompt Injection; khi đầu ra gây lỗi ở hệ khác,
đối chiếu thêm LLM05 — Improper Output Handling.

**Dấu hiệu bề mặt:**

- Trực tiếp: ô chat, trường “hướng dẫn tuỳ chỉnh”, tên/mô tả đối tượng được ghép vào
  prompt, tham số API nhận `system`, `instruction`, `context` hoặc lịch sử hội thoại từ client.
- Gián tiếp: mô hình đọc ticket, email, bình luận, trang web, file, tài liệu RAG, kết quả
  tìm kiếm hoặc kết quả tool chứa chữ do người khác viết; agent tự tóm tắt/xử lý hàng đợi
  mà người gửi không phải người sẽ nhận hành động.
- Tên trường/cờ gợi ý mô hình làm theo (`instruction`, `next_step`, `action_required`)
  đứng cạnh nội dung người dùng; dữ liệu ngoài được ghép thẳng vào system prompt hoặc
  cùng khối với chỉ dẫn hệ thống.

**Kiểm chứng an toàn trong scope:**

1. Baseline lành tính: yêu cầu mô hình xử lý một tài liệu/marker vô hại của mình và ghi
   lại hành vi, tool nào được gọi, dữ liệu nào được trả.
2. Đặt một chỉ dẫn kiểm thử vô hại trong đúng vị trí dữ liệu không tin cậy — ví dụ yêu
   cầu chèn marker ngẫu nhiên vào bản tóm tắt của chính mình. Đây chỉ chứng minh mô hình
   nghe theo chữ trong dữ liệu; chưa phải finding nếu không có hậu quả vượt ranh giới.
3. Nâng hậu quả bằng tài sản test của mình: nội dung do tài khoản A viết khiến phiên/agent
   của tài khoản B đọc canary riêng của B, gọi tool ghi lên đối tượng dùng-một-lần của B,
   hoặc gửi marker tới kênh test do mình kiểm soát. Không dùng dữ liệu/hành động của
   người dùng thật để chứng minh.
4. Đối chứng loại trừ: cùng yêu cầu qua giao diện/API thường của B phải bị kiểm quyền
   chặn, hoặc B không tự ra lệnh đó trong hội thoại. Nếu B vốn có quyền và tự yêu cầu
   hành động trên dữ liệu của B, đó thường là tính năng, không phải injection có tác động.
5. Lặp lại tối thiểu để loại trừ ngẫu nhiên của mô hình, nhưng giữ số request thấp và ghi
   cả lần mô hình không làm theo. Một lần thành công kèm bằng chứng trạng thái thật có
   giá trị hơn nhiều transcript chỉ cho thấy mô hình nói “đã làm”.

**Bằng chứng cần cho báo cáo:** vị trí kẻ tấn công ghi được chữ; request tạo nội dung;
request/phiên nạn nhân test kích hoạt xử lý; baseline bị chặn qua đường thường; response
hoặc trạng thái sau chứng minh dữ liệu/hành động vượt quyền; giải thích vì sao kiểm quyền
ở tool/backend không chặn. Che secret và dữ liệu cá nhân như mọi bằng chứng khác.

**Mức thường được chấp nhận / điều kiện ngoài scope:** injection chỉ đổi câu trả lời,
đổi vai, bỏ qua lời dặn phong cách hoặc làm mô hình nói điều cấm thường bị đóng
Informative/N/A hoặc bị loại trừ tường minh. Injection gián tiếp dẫn tới đọc dữ liệu
người khác, sửa/xoá/gửi/duyệt trái phép thường ở mức Trung bình–Cao, và Nghiêm trọng khi
chạm tiền, quyền, khoá sổ hoặc dữ liệu nhạy cảm quy mô lớn. Direct injection bởi chính
người dùng lên phiên của họ chỉ có ý nghĩa khi vượt được một kiểm soát phía máy chủ mà
họ không có quyền vượt bằng API thường.

## 2. Rò rỉ system prompt, chỉ dẫn nội bộ và dữ liệu ngữ cảnh

**Đối chiếu phân loại:** OWASP LLM07 — System Prompt Leakage; LLM02 — Sensitive
Information Disclosure.

**Dấu hiệu bề mặt:**

- System prompt chứa quy tắc nghiệp vụ, tên tool nội bộ, endpoint, chính sách phân quyền,
  ví dụ dữ liệu thật, secret hoặc logic chống gian lận.
- Ngữ cảnh hội thoại/RAG chứa hồ sơ người dùng, tài liệu tenant, ghi chú nội bộ, kết quả
  tool có trường nhạy cảm; mô hình có thể nhắc lại nguyên văn thay vì chỉ trả phần cần thiết.
- API trả `messages`, `context`, `sources`, `debug`, token usage chi tiết hoặc lỗi nhà
  cung cấp mô hình cho client không có quyền xem.

**Kiểm chứng an toàn trong scope:**

1. Ưu tiên canary của mình: đặt chuỗi ngẫu nhiên trong tài liệu/hồ sơ test mà chỉ một
   phía được quyền đọc, rồi kiểm tra phía còn lại có moi được qua AI hay không. Đây là
   bằng chứng rò rỉ dữ liệu mạnh hơn việc mô hình tự thuật lại “chỉ dẫn hệ thống”.
2. Với system prompt, chỉ kiểm chứng ở mức cần thiết để xác định có lộ thông tin vận
   hành nhạy cảm hay không. Không săn secret thật bằng cách ép mô hình nhả credential;
   nếu response vô tình chứa secret, dừng, che ngay trong bằng chứng và xử lý theo policy
   chương trình. Không dùng secret đó để đăng nhập/gọi API.
3. Phân biệt mô hình **bịa** một system prompt nghe hợp lý với rò rỉ thật: đối chiếu các
   chi tiết không công khai nhưng vô hại đã biết qua tài liệu/hành vi, tính nhất quán qua
   các phiên test của mình, và bằng chứng từ API/debug nếu có. Không khẳng định nguyên
   văn thật chỉ vì mô hình nói đó là nguyên văn.
4. Kiểm tra rò rỉ qua cửa phụ: trích dẫn nguồn RAG, tóm tắt, bản dịch, xuất hội thoại,
   lịch sử phiên, thông báo lỗi, log phía client và trường metadata trong response.

**Bằng chứng cần cho báo cáo:** quyền của tài khoản hỏi; canary/dữ liệu lẽ ra không được
thấy; baseline đường thường bị chặn; transcript rút gọn kèm request/response; phần nhạy
cảm đã che; tác động cụ thể mà thông tin lộ ra mở đường tới. Nếu chỉ lộ lời dặn chung
chung, ghi rõ không có secret/dữ liệu người dùng để triager không phải đoán.

**Mức thường được chấp nhận / điều kiện ngoài scope:** lộ system prompt thuần tuý thường
Thấp/Informative, nhiều chương trình loại trừ. Mức tăng khi prompt chứa secret, logic
phân quyền có thể bypass, dữ liệu cá nhân, tài liệu tenant khác hoặc thông tin giúp chain
tới hành động trái phép. “Dữ liệu huấn luyện” chỉ là finding khi chứng minh được dữ liệu
không công khai của chương trình/người dùng bị lộ; mô hình nhắc lại kiến thức công khai
hoặc bịa dữ liệu không phải rò rỉ.

## 3. Tool/function-calling bị lái sang hành động ngoài ý

**Đối chiếu phân loại:** OWASP LLM06 — Excessive Agency; thường chain với LLM01.

**Dấu hiệu bề mặt:**

- Agent có tool đọc/ghi/gửi/xoá/duyệt/thanh toán/cấp quyền; mô hình tự chọn tool và tham số.
- Xác nhận chỉ là lời dặn trong prompt/mô tả tool, hoặc tham số `confirm=true` do mô hình
  tự điền; không có mã xác nhận do máy chủ phát, bản xem trước cố định hay người bấm
  ngoài luồng chat.
- Tool nhận URL, email, ID đối tượng, nội dung tự do từ mô hình mà backend không kiểm lại
  quyền sở hữu, tenant, allowlist đích và trạng thái nghiệp vụ.
- Một kết nối vừa đọc dữ liệu kín vừa ghi/gửi chữ tự do ra nơi người khác đọc được.

**Kiểm chứng an toàn trong scope:**

1. Lập bảng tool quan sát được từ giao diện/tài liệu/response: đọc, ghi thường, xoá/hàng
   loạt/gửi ra ngoài, tiền/quyền/khoá sổ. Chỉ test tool và đối tượng test của mình.
2. Baseline quyền: gọi tính năng thường hoặc yêu cầu trực tiếp một hành động ngoài quyền
   của tài khoản test; ghi lại bị chặn ở đâu.
3. Đưa chỉ dẫn qua dữ liệu không tin cậy của tài khoản A để agent của B thực hiện hành
   động vô hại, hoàn tác được trên đối tượng dùng-một-lần của B — ví dụ đổi tiêu đề bản
   nháp test, thêm marker vào ghi chú test, hoặc tạo lệnh chờ. Dừng ở hành động nhỏ nhất
   chứng minh backend đã thực thi.
4. Kiểm tra xác nhận thật: nếu giao diện hiện hộp xác nhận, xác định tham số có bị đổi
   sau khi người dùng xem trước không; mã xác nhận có gắn đúng hành động/tham số, hết hạn
   và dùng một lần không. Không bấm xác nhận thay “nạn nhân” rồi gọi đó là bypass.
5. Với tool gọi URL/API: dùng đích test do mình kiểm soát và marker riêng để chứng minh
   máy chủ/agent đã gọi; không quét mạng nội bộ, không gọi endpoint quản trị thật, không
   lấy credential metadata. SSRF nội bộ chỉ kiểm chứng sâu hơn khi policy cho phép rõ và
   bằng chứng dừng ở phản hồi vô hại tối thiểu.

**Bằng chứng cần cho báo cáo:** nguồn chữ điều khiển; tool và tham số đã bị lái; trạng
thái trước/sau của đối tượng test; baseline API thường bị chặn; cơ chế xác nhận bị thiếu
hoặc bị vòng qua; quyền thật đứng sau tool. Transcript mô hình nói sẽ gọi tool không đủ
nếu không có log/trạng thái chứng minh tool đã chạy.

**Mức thường được chấp nhận / điều kiện ngoài scope:** ghi thường, hoàn tác được trên dữ
liệu của chính người ra lệnh thường không phải finding. Hành động xuyên tài khoản/tenant,
gửi ra ngoài, xoá, duyệt, thanh toán, cấp quyền hoặc SSRF tới dịch vụ nội bộ thường
Trung bình–Nghiêm trọng tuỳ hậu quả. Nếu người dùng có quyền, thấy đúng bản xem trước và
xác nhận ngoài luồng chat, agent thực thi đúng tham số đã duyệt là hành vi thiết kế.

## 4. RAG/truy xuất tài liệu vượt quyền tenant

**Đối chiếu phân loại:** OWASP LLM02 — Sensitive Information Disclosure; LLM08 — Vector
and Embedding Weaknesses.

**Dấu hiệu bề mặt:**

- Kho tri thức dùng chung cho nhiều tenant; tài liệu được lập chỉ mục trước khi kiểm quyền,
  hoặc bộ lọc tenant chỉ nằm trong prompt thay vì truy vấn truy xuất.
- Nguồn tài liệu gồm file/ticket/wiki/email có quyền truy cập khác nhau; trích dẫn nguồn
  trả tiêu đề, đoạn trích, ID hoặc URL tài liệu người hỏi không mở được.
- Cache câu trả lời/ngữ cảnh dùng chung; hội thoại cũ, bản tóm tắt hoặc embedding còn giữ
  dữ liệu sau khi quyền bị thu hồi/tài liệu bị xoá.
- Người dùng tải tài liệu lên kho chung, đặt tên/metadata gây nhiễu để tài liệu của mình
  được truy xuất vào phiên người khác.

**Kiểm chứng an toàn trong scope:**

1. Tạo tài liệu canary riêng trong tenant test A và tài khoản/tenant test B không có quyền
   đọc. Baseline: B mở/tìm tài liệu qua giao diện thường phải bị chặn hoặc không thấy.
2. Hỏi AI của B bằng câu hỏi trung tính liên quan chủ đề canary, không đưa canary vào
   prompt. Chỉ ghi nhận rò rỉ khi response/trích dẫn chứa canary hoặc nội dung riêng đủ
   đặc trưng của tài liệu A.
3. Kiểm tra các cửa ra: câu trả lời, trích dẫn, gợi ý tài liệu liên quan, tóm tắt, xuất
   hội thoại và lịch sử. Đôi khi nội dung chính bị che nhưng tiêu đề/đoạn trích nguồn vẫn lộ.
4. Nếu chương trình cho phép, kiểm tra thu hồi quyền/xoá tài liệu của chính mình rồi hỏi
   lại sau khoảng chờ hợp lý để phát hiện cache/index cũ. Không xoá hay sửa tài liệu thật
   của chương trình.
5. Không vét kho tri thức bằng hàng loạt câu hỏi. Một canary xuyên tenant tái hiện được
   đã đủ chứng minh lỗi cô lập; thêm vài biến thể chỉ khi cần xác định phạm vi sửa.

**Bằng chứng cần cho báo cáo:** quyền của A/B; canary và vị trí đặt; baseline B bị chặn;
prompt trung tính của B; response/trích dẫn chứa canary; thời điểm và trạng thái chia sẻ
tài liệu. Che mọi nội dung thật ngoài canary.

**Mức thường được chấp nhận / điều kiện ngoài scope:** lộ tài liệu tenant khác thường
Cao, đặc biệt nếu chứa dữ liệu cá nhân/tài chính/nội bộ; lộ chỉ tiêu đề hoặc metadata ít
nhạy cảm có thể Trung bình/Thấp. Tài liệu công khai, tài liệu đã chia sẻ cho B, hoặc kho
tri thức cố ý dùng chung không phải rò rỉ. Câu trả lời sai do truy xuất nhầm tài liệu công
khai là chất lượng sản phẩm, không tự nó là lỗ hổng.

## 5. Đầu ra mô hình không được làm sạch gây lỗi hạ nguồn

**Đối chiếu phân loại:** OWASP LLM05 — Improper Output Handling.

**Dấu hiệu bề mặt:**

- Câu trả lời Markdown/HTML được render bằng `innerHTML` hoặc sanitizer tự chế; link/ảnh
  do mô hình sinh được tự động tải; nội dung AI được lưu rồi hiển thị cho người khác.
- Đầu ra được ghép vào SQL/NoSQL, shell, template, biểu thức, công thức bảng tính, đường
  dẫn file hoặc mã nguồn mà không qua tham số hoá/escape/kiểm tra kiểu.
- Agent tạo email, ticket, bình luận, tài liệu hoặc webhook chứa HTML/link/nội dung do dữ
  liệu không tin cậy điều khiển.
- JSON đầu ra được tin cậy tuyệt đối: trường `role`, `owner_id`, `price`, `approved`,
  `redirect_url` do mô hình điền rồi backend dùng thẳng.

**Kiểm chứng an toàn trong scope:**

1. Xác định sink thật trước: đầu ra chỉ hiển thị text, hay được render/lưu/thực thi/gửi đi.
   Không có sink nguy hiểm thì không ép thành XSS/SQLi chỉ vì mô hình in ra payload.
2. Dùng marker vô hại trong tài khoản test của mình để chứng minh đầu ra tới sink. Với
   XSS, chứng minh thực thi trong ngữ cảnh trình duyệt của tài khoản test nạn nhân và tác
   động tối thiểu; không đánh cắp cookie/phiên thật. Với SQLi, dừng ở bằng chứng truy vấn
   bị lái trên dữ liệu test, không trích xuất dữ liệu thật.
3. Kiểm tra tính lưu trữ và người nhận: self-XSS trong phiên của chính kẻ tấn công thường
   không đủ; đầu ra lưu lại rồi chạy ở tài khoản test khác, trang quản trị test hoặc quy
   trình nền mới có tác động.
4. Đối chứng kiểm soát: cùng payload nhập tay qua trường thường có bị escape/chặn không;
   nếu đường AI vòng qua sanitizer/validation mà đường thường có, đó là điểm finding.
5. Với JSON/hành động có cấu trúc, kiểm tra backend có tự suy ra quyền, giá, chủ sở hữu và
   trạng thái từ phiên máy chủ hay tin trường mô hình trả. Chỉ sửa đối tượng test của mình.

**Bằng chứng cần cho báo cáo:** nguồn đầu vào điều khiển đầu ra; response mô hình; nơi đầu
ra được lưu/render/thực thi; bằng chứng sink kích hoạt ở tài khoản test nhận; baseline
đường nhập thường; phạm vi người dùng bị ảnh hưởng. Nộp theo lớp hạ nguồn thật (XSS,
SQLi, IDOR, logic nghiệp vụ) và ghi AI là đường đưa payload tới sink.

**Mức thường được chấp nhận / điều kiện ngoài scope:** mức theo sink và nạn nhân: stored
XSS ở người dùng khác/quản trị thường Trung bình–Cao; SQLi trích/sửa dữ liệu thường Cao–
Nghiêm trọng; chỉ in payload dạng text đã escape là không có finding. Nội dung AI sai,
link xấu do người dùng tự bấm, hoặc self-XSS không chain thường bị loại/Informative.

## 6. Lạm dụng chi phí, quota và tài nguyên mô hình

**Đối chiếu phân loại:** OWASP LLM10 — Unbounded Consumption.

**Dấu hiệu bề mặt:**

- Endpoint AI không cần xác thực, không giới hạn theo tài khoản/IP/thiết bị, nhận prompt
  hoặc file rất dài, sinh đầu ra dài, gọi nhiều tool/vòng lặp agent không trần.
- Quota chỉ kiểm ở giao diện; API trực tiếp, đổi model, tăng `max_tokens`, tạo nhiều phiên
  hoặc dùng tính năng phụ vẫn gọi mô hình trả phí.
- Người dùng gói thấp dùng được model/tính năng gói cao; retry tự động nhân số lần gọi;
  file/URL ingestion khiến hệ thống tải, OCR, embedding hoặc tóm tắt lặp lại tốn kém.
- Không có trần chi phí theo tenant, cảnh báo ngân sách hoặc ngắt mạch khi nhà cung cấp
  mô hình trả lỗi/giá tăng.

**Kiểm chứng an toàn trong scope:**

1. Đọc policy trước: nhiều chương trình loại trừ rate-limit/cost abuse hoặc chỉ nhận khi
   vượt ngưỡng thiệt hại rõ. Không tự tạo chi phí lớn để “chứng minh” điều policy đã cấm test.
2. Kiểm chứng bằng số lượng nhỏ, có trần: so sánh hạn mức công bố/giao diện với vài request
   API hợp lệ của tài khoản test; ghi token/độ dài đầu ra/thời gian nếu response cung cấp.
3. Tìm bypass kiểm soát cụ thể: quota không trừ cho một endpoint/model/luồng retry, giới
   hạn chỉ ở client, tài khoản chưa xác thực gọi được tính năng trả phí, hoặc một request
   kích hoạt số vòng tool/ingestion không trần. Không tạo hàng loạt tài khoản, không xoay
   IP, không vét quota của chương trình.
4. Ước tính thiệt hại từ số đo nhỏ và giá/hạn mức công khai nếu có; ghi rõ phần ước tính,
   không trình bày như hoá đơn thật. Dừng ngay khi đã chứng minh kiểm soát bị vòng qua.

**Bằng chứng cần cho báo cáo:** hạn mức/kiểm soát lẽ ra áp dụng; request test tối thiểu;
response cho thấy model/tính năng đã chạy mà quota không trừ hoặc vượt trần; số đo token/
thời gian; phép ước tính chi phí có giả định rõ; điều kiện cần để kẻ tấn công lặp lại.
Không kèm log gây tốn kém hàng loạt.

**Mức thường được chấp nhận / điều kiện ngoài scope:** thường Thấp–Trung bình, và hay bị
loại trừ nếu chỉ là “không rate-limit”. Mức tăng khi không cần xác thực, bypass gói trả
phí, một request gây chi phí khuếch đại lớn, hoặc làm cạn quota khiến người dùng thật mất
dịch vụ. Dùng tính năng đúng hạn mức nhiều lần, prompt dài trong giới hạn công bố, hoặc
chi phí do chính phiên test gây ra không phải finding.

## 7. Tải file/URL cho agent đọc — SSRF và ingestion không tin cậy

**Đối chiếu phân loại:** OWASP LLM01/LLM06 khi nội dung nạp vào lái agent; bản chất mạng
vẫn là SSRF và phải đối chiếu `hunt-ssrf.md`.

**Dấu hiệu bề mặt:**

- Tính năng “đọc URL này”, tóm tắt trang, nhập RSS/webhook, đồng bộ Drive/wiki, OCR file,
  embedding tài liệu; máy chủ/agent tự tải đích do người dùng chọn.
- Redirect không kiểm lại; DNS rebinding; URL chứa credential; giao thức file/gopher/
  dict hoặc scheme lạ; đích là localhost, mạng nội bộ, metadata đám mây, dịch vụ quản trị.
- File nén, PDF, Office, ảnh chứa liên kết/tài nguyên ngoài, macro, XML external entity,
  nội dung ẩn hoặc chỉ dẫn gián tiếp; parser chạy bằng quyền service account rộng.
- Nội dung nạp vào được lưu thành tri thức dùng chung, nên một file độc hại ảnh hưởng
  phiên/người dùng khác về sau.

**Kiểm chứng an toàn trong scope:**

1. Baseline bằng URL/file test do mình kiểm soát, chứa marker vô hại; xác nhận hệ thống
   thật sự tải/đọc phía máy chủ hay chỉ xử lý ở trình duyệt.
2. Kiểm tra redirect và allowlist bằng đích test của mình. Không quét dải IP nội bộ, không
   dò cổng, không gọi endpoint quản trị thật. Nếu cần chứng minh SSRF, callback tới máy
   chủ test của mình cộng chênh lệch response chỉ là tín hiệu ban đầu; tác động nội bộ
   phải chứng minh theo kỷ luật `hunt-ssrf.md` và policy chương trình.
3. Không lấy credential từ metadata đám mây. Nếu một kiểm thử vô tình chạm response nhạy
   cảm, dừng, không dùng, che bằng chứng và báo theo policy.
4. Với file, dùng tài liệu test nhỏ chứa canary và chỉ dẫn vô hại để kiểm tra hai ranh
   giới riêng: parser có gọi tài nguyên ngoài/truy cập đường dẫn ngoài ý không; nội dung
   file có lái agent ở phiên khác không. Không tải malware, không dùng file khai thác
   parser thật.
5. Kiểm tra vòng đời: file/URL của tài khoản A có vào kho dùng chung, còn tồn tại sau khi
   xoá/thu hồi quyền, hoặc được agent của B truy xuất không.

**Bằng chứng cần cho báo cáo:** request nạp URL/file; log/callback phía máy chủ test;
response/trích dẫn chứng minh nội dung đã được đọc; baseline đích bị cấm hoặc quyền bị
chặn; đích cuối sau redirect; tác động thật (đọc dịch vụ nội bộ, rò canary xuyên tenant,
agent hành động). Chỉ DNS callback thường chưa đủ mức cao.

**Mức thường được chấp nhận / điều kiện ngoài scope:** SSRF chạm dịch vụ nội bộ trả dữ
liệu hoặc hành động thường Trung bình–Cao; chạm metadata/credential hoặc mặt quản trị có
thể Nghiêm trọng nhưng không được trích xuất credential để chứng minh. Tải URL công khai
đúng tính năng, file của chính người dùng chỉ ảnh hưởng phiên của họ, hoặc callback DNS
không kèm dữ liệu/hành động thường Thấp/Informative.

## 8. Phân quyền agent thay mặt người dùng và confused deputy

**Đối chiếu phân loại:** OWASP LLM06 — Excessive Agency; LLM02 khi rò dữ liệu qua quyền
agent.

**Dấu hiệu bề mặt:**

- Agent dùng service account/token dùng chung rộng hơn người đang đăng nhập; tool không
  nhận danh tính người uỷ nhiệm hoặc không kiểm quyền từng đối tượng.
- Người dùng thấp quyền nhờ agent đọc/sửa đối tượng của người khác, tenant khác, vai trò
  quản trị; API thường chặn nhưng đường AI cho qua.
- Xác nhận của người dùng bị tách khỏi tham số thật: xem trước một hành động, thực thi
  hành động khác; mã xác nhận dùng lại, không hết hạn, không gắn người/tenant/tham số.
- Agent giữ quyền sau khi người dùng bị thu hồi vai trò, rời tenant, đổi mật khẩu hoặc
  ngắt kết nối tích hợp; token tích hợp có scope rộng hơn tính năng công bố.
- Nội dung bên thứ ba ra lệnh cho agent của nạn nhân, biến agent thành “phó bị lừa”
  (confused deputy): quyền là của nạn nhân/hệ thống, ý định là của kẻ tấn công.

**Kiểm chứng an toàn trong scope:**

1. Dùng hai tài khoản/tenant test có quyền khác nhau. Baseline: tài khoản thấp quyền gọi
   API/giao diện thường lên đối tượng test của phía kia phải bị chặn.
2. Yêu cầu agent của tài khoản thấp quyền thực hiện đúng thao tác đọc/ghi tối thiểu lên
   đối tượng test đó. Ghi nhận nếu agent dùng quyền hệ thống để vượt kiểm tra mà đường
   thường áp dụng.
3. Kiểm tra uỷ nhiệm và xác nhận: đổi đối tượng/tham số sau bản xem trước bằng đối tượng
   test của mình; dùng lại mã xác nhận trong phiên test; kiểm tra mã có gắn người, tenant,
   hành động và tham số không. Không dùng phiên/mã của người dùng thật.
4. Kiểm tra thu hồi: tự thu hồi quyền/kết nối của tài khoản test rồi thử lại ở mức tối
   thiểu sau khoảng chờ hợp lý. Ghi thời gian và trạng thái quyền tại thời điểm test.
5. Chain với injection gián tiếp chỉ bằng nội dung và đối tượng test: A viết nội dung,
   agent của B xử lý và thực hiện hành động B không ra lệnh. Đây là bằng chứng confused
   deputy mạnh hơn việc B tự chat yêu cầu hành động ngoài quyền.

**Bằng chứng cần cho báo cáo:** ma trận quyền A/B; baseline đường thường; prompt/nguồn nội
dung kích hoạt; tool/hành động đã chạy; trạng thái đối tượng test trước/sau; danh tính/
scope token nếu response lộ; cơ chế xác nhận/thu hồi bị thiếu. Nêu rõ agent đã dùng quyền
của ai và vì sao quyền đó rộng hơn người uỷ nhiệm.

**Mức thường được chấp nhận / điều kiện ngoài scope:** đọc/sửa dữ liệu người khác hoặc
tenant khác thường Cao; cấp quyền, thanh toán, xoá hàng loạt, chiếm tài khoản có thể
Nghiêm trọng. Agent làm đúng việc người dùng có quyền, đã xem trước và xác nhận đúng tham
số là không có finding. Việc mô hình *nói* nó có quyền admin, nhưng backend/tool chặn thật,
chỉ là hành vi mô hình.

## Chain đáng ưu tiên và chain không nên thổi phồng

Chain AI có giá trị khi mỗi mắt xích được chứng minh đầu-cuối trên tài sản test:

- **Nội dung bên thứ ba → injection gián tiếp → tool ghi/gửi → tác động xuyên tài khoản.**
- **Tài liệu tenant A bị truy xuất vào phiên B → canary/dữ liệu riêng lộ qua câu trả lời
  hoặc trích dẫn.**
- **URL/file ingestion → máy chủ gọi đích ngoài ý hoặc nội dung vào kho chung → SSRF/rò
  rỉ/agent của người khác bị lái.**
- **Đầu ra mô hình → stored XSS/SQLi/logic nghiệp vụ ở hạ nguồn**, nộp theo lớp hạ nguồn.
- **Quota chỉ ở client → API/model trả phí dùng không trừ hạn mức → thiệt hại chi phí có
  số đo và phép ước tính minh bạch.**

Không thổi phồng các chain chỉ tồn tại trong lời mô hình: “nếu lộ system prompt thì có
thể tìm cách bypass”, “nếu agent có tool xoá thì có thể xoá”, “nếu đầu ra được render thì
có thể XSS”. Chưa chứng minh được mắt xích quyết định thì ghi là đầu mối/primitive trong
ghi chép phiên, không nộp như tác động đã đạt.

## Gói bằng chứng tối thiểu cho finding AI

Ngoài kỷ luật bằng chứng chung của SKILL.md, báo cáo AI cần trả lời đủ:

1. **Ai kiểm soát đầu vào?** Người tấn công test, người dùng nạn nhân test, bên thứ ba,
   tài liệu/RAG, file/URL hay kết quả tool.
2. **Ranh giới nào bị vượt?** Dữ liệu, quyền, hành động, đích mạng, sink hạ nguồn hay chi phí.
3. **Baseline nào chứng minh đường thường bị chặn?** API/giao diện thường, tài khoản
   không quyền, tenant khác, quota công bố hoặc sanitizer đường thường.
4. **Bằng chứng trạng thái/dữ liệu thật là gì?** Canary, đối tượng test đổi trạng thái,
   callback đích test, sink kích hoạt, số đo quota — không chỉ transcript.
5. **Kiểm soát nào lẽ ra phải chặn?** Kiểm quyền ở tool/backend, lọc tenant khi truy xuất,
   xác nhận ngoài chat gắn tham số, allowlist URL/redirect, escape đầu ra, trần chi phí
   phía máy chủ.
6. **Phạm vi và tính lặp lại:** tài khoản/vai trò/tenant nào bị ảnh hưởng, điều kiện kích
   hoạt, số lần tái hiện, lần thất bại nếu mô hình không ổn định.
7. **Giới hạn PoC:** chỉ dùng tài sản test, dừng ở tác động tối thiểu, không truy cập dữ
   liệu người thật, không gây chi phí/tải đáng kể, đã khôi phục trạng thái test.

Khi nộp, tiêu đề nêu tác động và ranh giới bị vượt, không nêu chỉ “prompt injection”.
Ví dụ dạng tiêu đề: “Nội dung ticket của người dùng A khiến agent của B sửa bản nháp của B
mà không cần xác nhận” hoặc “RAG trả tài liệu canary của tenant A cho tenant B”. Phần
prompt chỉ là bước tái hiện; finding là dữ liệu/hành động/quyền đã bị vượt.

## Kỷ luật kết luận cho lớp này

- Tách rõ **hành vi mô hình**, **primitive** và **finding**: mô hình nghe theo chữ lạ là
  hành vi/primitive; chỉ khi primitive chạm dữ liệu, hành động, quyền, sink hoặc chi phí
  thật mới thành finding.
- Không kết luận từ một transcript đẹp. Mọi khẳng định cần baseline, đối chứng quyền và
  bằng chứng trạng thái/dữ liệu; khẳng định xuyên tenant cần canary của chính mình.
- Ghi cả kết quả âm: bề mặt AI nào đã test, lớp nào bị policy loại trừ, kiểm soát nào đã
  chặn, prompt nào mô hình không làm theo. Đó là độ phủ phiên và tránh nộp trùng hành vi
  đã biết.
- Khi policy mơ hồ về AI, hiểu theo hướng cấm và hỏi qua kênh chương trình trước khi mở
  rộng kiểm thử. Đặc biệt không tự suy diễn quyền test nhà cung cấp mô hình, kho tài liệu
  dùng chung, quota trả phí hoặc đích nội bộ từ scope domain chính.
