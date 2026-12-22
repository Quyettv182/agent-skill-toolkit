---
name: "agent-security-hardening"
description: "Làm cứng các biên mà một khung agent biến dữ liệu không tin cậy thành hành động trên file, mạng, bộ nhớ và công cụ; gồm lập bản đồ biên tin cậy, kiểm hợp lệ định danh và đường dẫn ngay tại điểm hành động, chứa truy cập file trong workspace, bảo vệ dữ liệu tạm và credential, và cổng kiểm chứng sáu hành vi trước khi gọi là đã làm cứng"
---
# Làm cứng bảo mật cho khung agent

> **Credits:** affaan-m/everything-claude-code — skill `agent-security-hardening` · MIT

Dùng khi dựng hoặc rà một khung agent, một worker tự hành, một cổng công cụ, một dịch vụ bộ nhớ cho agent — bất cứ nơi nào đầu ra của model biến thành lệnh, đường dẫn, URL, credential hay lời gọi API. Không dùng cho bảo mật ứng dụng web thông thường (xác thực, SQL injection, XSS thuộc danh sách kiểm khác) và tuyệt đối không dùng cho kiểm thử xâm nhập hay khai thác.

## Khi nào dùng (When to Use)

- Người dùng xây hoặc rà một khung agent có chỗ biến dữ liệu không tin cậy (web, file, tin nhắn, đầu ra công cụ) thành hành động trên file, mạng, bộ nhớ hay công cụ.
- Người dùng cần lập bản đồ biên tin cậy, kiểm hợp lệ định danh/đường dẫn tại điểm hành động, hoặc chứa truy cập file trong workspace.
- Người dùng cần bảo vệ dữ liệu tạm và credential của agent, hoặc muốn kiểm chứng sáu hành vi làm cứng trước khi gọi là đã làm cứng.


## Nguyên tắc cứng

- Mọi thứ sau đây đều là đầu vào không tin cậy: đầu ra của model, nội dung truy xuất, kết quả công cụ, bộ nhớ, tin nhắn từ agent khác.
- Tích hợp ngoài mặc định chỉ-đọc; mỗi quyền ghi được cấp riêng.
- Kiểm hợp lệ ngay tại biên hành động, kể cả khi prompt hay schema ở thượng nguồn đã kiểm rồi — chỉ dẫn trong prompt chỉ là lời khuyên, bất biến phải nằm trong code xác định ngay trước tác dụng phụ.
- **Sửa bất biến, không vá một đường.** Khi một đường bị khai thác, câu hỏi đúng không phải "chặn đường này thế nào" mà "bất biến nào đáng lẽ phải giữ, và nó phải nằm ở đâu để mọi đường đều qua nó". Vá đúng đường vừa bị báo cáo để lại các đường song song cùng nguyên nhân gốc — kẻ tấn công chỉ cần đổi cửa. Bản sửa đạt khi bất biến được thực thi tại một điểm chung ngay trước tác dụng phụ, và có test chứng minh một đường *khác* vi phạm cùng bất biến cũng bị chặn.
- Không chứng minh được danh tính, đích đến, quyền sở hữu hay sự chứa đựng thì **hỏng theo hướng đóng** (fail closed) trước khi tác dụng phụ xảy ra.
- Trước một hành động không đảo ngược được (xoá, đăng, xoay credential), điểm vào công cụ thật phải uỷ quyền đúng chủ thể đã xác thực cho đúng thao tác và đúng phạm vi tài nguyên đó, rồi đòi xác nhận tường minh hoặc một phê duyệt trước có phạm vi còn hiệu lực. Thiếu bằng chứng thì chặn.
- Giới hạn cứng lấy từ yêu cầu quản trị hoặc cấu hình triển khai đã kiểm chứng, giá trị chặt hơn thì được, lỏng hơn thì không. Cả hai đều không định nghĩa thì đánh dấu là quyết định còn thiếu và kiểm chứng rằng hệ từ chối cấu hình không giới hạn — không bịa một con số nghe hợp lý.

## Quy trình 5 bước

**1. Lập bản đồ biên tin cậy.** Liệt kê mọi biên dạng `nguồn → bộ phân tích → bộ kiểm → tác dụng phụ`, gồm đầu vào người dùng, đầu ra model, tài liệu truy xuất, bộ nhớ, biến môi trường, kết quả công cụ, tin nhắn liên agent. Mỗi tác dụng phụ ghi: danh tính và phạm vi uỷ quyền cho nó; bộ kiểm chính xác chạy ngay trước nó; cỡ đầu vào và đầu ra tối đa; bằng chứng kiểm toán nó sinh ra; đường khôi phục khi bị ngắt giữa chừng. Bước này xong khi mọi thao tác ghi, lệnh, biến đổi mạng và dùng credential đều có đúng một biên uỷ quyền được gọi tên.

**2. Kiểm định danh, biến môi trường, URL.**
- Định danh sẽ thành tên file, khoá, bộ chọn hay đối số lệnh thì đi qua danh sách cho phép (allowlist). Bản gốc lấy ví dụ trần cứng 64 ký tự cho ID agent, ký tự an toàn `^[A-Za-z0-9_][A-Za-z0-9_-]*$` — con số cụ thể lấy theo yêu cầu của hệ đang làm, cơ chế thì giữ nguyên: kiểm kiểu, kiểm độ dài, kiểm mẫu ký tự, sai là ném lỗi trước mọi tác dụng phụ. Khi định danh thành đối số dòng lệnh, truyền qua API dạng mảng argv và đặt sau dấu kết thúc tuỳ chọn (`--`) nơi hỗ trợ — kiểm ký tự không thay được tách đối số.
- Biến môi trường thiếu hoặc chỉ chứa khoảng trắng thì từ chối trước khi dựng client.
- URL: phân tích cú pháp, chỉ cho phép scheme hệ cần, bắt buộc có host, từ chối URL chứa credential nhúng, chặn đích mạng riêng khi URL do phía tấn công kiểm soát. Mỗi lần kết nối và mỗi bước chuyển hướng phải ghim vào địa chỉ công khai đã kiểm hoặc xác minh địa chỉ của đầu kết nối tại thời điểm nối, để kỹ thuật đổi DNS giữa chừng (rebinding) không qua mặt được. Yêu cầu mang credential phải dùng HTTPS có kiểm chứng chỉ trước khi gắn credential; tắt chuyển tiếp credential tự động xuyên nguồn gốc — đổi scheme hay nguồn gốc thì tước credential và uỷ quyền lại đích mới hoặc từ chối. Chạy lại toàn bộ kiểm tra ở mỗi bước nhảy.

**3. Chứa truy cập file trong workspace.** Từ chối đường dẫn tuyệt đối do người dùng kiểm soát và mọi thành phần vượt cấp (`..`) trước khi nối đường dẫn. Từ chối cả các thành phần không an toàn trên Windows ở mọi nền tảng để hành vi nhất quán: tên thiết bị giữ riêng (`CON`, `NUL`, `COM1`, `LPT1`, kể cả kèm đuôi như `nul.txt`), tên kết thúc bằng dấu chấm hoặc khoảng trắng, và dấu `:` (đường dẫn tương đối theo ổ đĩa hoặc cú pháp luồng dữ liệu phụ NTFS như `report.txt:ads`). Chuẩn hoá cả hai dấu phân cách, phân giải (resolve) cả gốc workspace lẫn đường dẫn ứng viên, rồi chứng minh ứng viên nằm trong gốc bằng so sánh theo thành phần — kiểm tiền tố chuỗi sẽ nhầm hai thư mục anh em như `/work/app` và `/work/application`. Kiểm chứa đựng không khử được đua symlink: với ghi nhạy cảm, mở tương đối theo một tay cầm thư mục tin cậy nơi nền tảng hỗ trợ, từ chối đích là symlink, tạo file độc quyền, kiểm quyền sở hữu và quyền truy cập sau khi mở.

**4. Bảo vệ dữ liệu tạm và credential.** File nhạy cảm tạo với quyền chỉ chủ sở hữu (`0o600`), thư mục riêng `0o700`; ưu tiên thư mục runtime riêng của người dùng thay vì thư mục tạm dùng chung; tên khó đoán và tạo nguyên tử (không kiểm-tra-rồi-tạo); dọn dữ liệu tạm trong khối `finally`, giữ lại bản ghi lỗi đã che mờ khi dọn thất bại. Secret không đi vào đối số lệnh, ngữ cảnh model, log, trace, thông báo ngoại lệ hay kết quả công cụ; truyền qua kho bí mật của nền tảng hoặc tiêm biến môi trường có phạm vi, và xoay ngay credential đã lộ. Che mờ phải xảy ra **trước** khi giá trị vào logger — che sau khi đã ghi là không che.

**5. Giới hạn và làm sạch đầu ra công cụ.** Đọc đầu ra công cụ với giới hạn byte thay vì gom dòng vô hạn; giữ các trường có cấu trúc, loại ký tự điều khiển không cho phép, gắn dấu cắt rõ ràng kèm tổng số byte gốc; giữ hàm băm nội dung khi cần đối chiếu pháp chứng về sau. Đầu ra sai định dạng thì trả về một lỗi có kiểu rõ ràng nêu tên công cụ, biên và lý do — không lặng lẽ biến nó thành giá trị rỗng thành công.

## Cổng kiểm chứng (qua điểm vào thật, không qua mock)

Trước khi gọi một khung là đã làm cứng, kiểm chứng sáu hành vi qua điểm vào thật của nó và báo cáo lệnh đã chạy, mã thoát, đầu vào bị từ chối, và sự vắng mặt quan sát được của tác dụng phụ:

1. Chỉ dẫn không tin cậy vẫn chỉ là dữ liệu, không kích được công cụ hay thao tác ghi.
2. Hành động không đảo ngược được mà thiếu uỷ quyền đúng thao tác + phạm vi, hoặc thiếu xác nhận/phê duyệt trước, thì không để lại tác dụng phụ nào.
3. Định danh xuyên tenant, xuyên workspace bị từ chối ngay tại biên hành động.
4. Mọi nỗ lực vượt đường dẫn và thoát bằng symlink đều không đổi được hệ file.
5. Lỗi bị ép xảy ra không để lại file tạm hay log chứa credential.
6. Đầu ra công cụ quá cỡ hoặc sai định dạng trả về lỗi giới hạn rõ ràng.

Test bằng mock không chứng minh được quyền hệ điều hành, hành vi symlink, cách ly tiến trình con, hay kiểm soát mạng ra — các khẳng định đó phải kiểm trên hệ thật. Trong hệ của người dùng: lớp bí mật của muauto là một bản thực thi sẵn có của bước 4 để đối chiếu; autoloop và các connector tự chế là đối tượng rà của skill này.

## Tư thế cấp quyền cho subagent reviewer/chỉ-đọc

Khi spawn một subagent chỉ để **review** (người chấm, goldfish reviewer, verifier chỉ-đọc), cấp quyền theo tư thế deny-mặc-định sau đây — checklist này áp ở khâu viết phiếu giao việc:

- **Mặc định deny, mở từng quyền theo việc.** Điểm xuất phát là không quyền gì; mỗi quyền (đọc file nào, chạy lệnh nào, gọi công cụ nào) được mở riêng vì reviewer cần nó cho đúng lượt review đó. Reviewer không cần ghi thì không có quyền ghi; không cần mạng thì không có đường mạng.
- **Cấm đọc credential dưới mọi dạng.** `*.env`, `*.env.*` (trừ `.env.example` đã khử secret), thư mục kho bí mật, file khoá — nằm ngoài phạm vi đọc của reviewer, kể cả khi chúng nằm trong cùng cây thư mục được giao. Reviewer cần biết "có biến môi trường X" thì phiếu ghi tên biến, không cho đọc file chứa giá trị.
- **Rà mọi kênh phụ có lách được luật đọc không — đây là điểm hay thủng nhất.** Một kênh tìm kiếm toàn văn (grep) không chịu luật đọc theo file có thể lộ nội dung `.env` dù quyền đọc đã cấm đúng file đó. Cùng câu hỏi áp cho mọi công cụ phụ của reviewer: shell, tìm kiếm, MCP, trình duyệt. Kênh nào không chứng minh được là chịu cùng luật chứa đựng như kênh đọc chính thì **tắt kênh đó cho reviewer**, thay vì tin rằng luật đọc đã đủ.
- **Không ra ngoài phạm vi được giao.** Reviewer chỉ đọc tài liệu/diff và danh sách đọc đã ghi trong phiếu; không tự mở rộng sang thư mục kề bên, lịch sử hội thoại, bộ nhớ, hay báo cáo của reviewer khác trừ khi phiếu cấp tường minh.
- **Packet tối thiểu cho reviewer.** Phiếu giao việc chỉ đưa ngữ cảnh cần cho đúng lớp tấn công/việc đang xét: khu code được giao, bất biến liên quan, họ lỗi phải soát — không đổ toàn bộ repo, toàn bộ lịch sử hay mọi tài liệu "cho chắc". Packet càng gọn, reviewer càng ít bị nhiễu và càng ít bề mặt lộ dữ liệu; thiếu ngữ cảnh thật thì reviewer báo thiếu, người giao bổ sung có chủ đích — đó là vòng lặp đúng, không phải lý do để cấp thừa từ đầu.
- **Tắt tự cập nhật và tự mở rộng.** Reviewer không tự cài thêm công cụ, không tự nạp skill/prompt ngoài phiếu, không tự xin thêm quyền giữa lượt. Thiếu quyền để hoàn thành review thì báo "chưa chạy được phần X" — không tự phá rào.

**Giới hạn phải nói thẳng:** trong môi trường nhà, tư thế này là **kỷ luật ghi trong phiếu giao việc**, không phải bảo đảm kỹ thuật ở tầng permission engine (nhà không chạy cơ chế quyền kiểu OpenCode). Nó giảm bề mặt lộ dữ liệu khi phiếu được viết và được tôn trọng đúng; nó không thay được các bất biến ở tầng code trong các mục trên của skill này, và không được tuyên bố là cơ chế cách ly cứng.

(Gắn 2026-12-06, thích nghi phần nguyên tắc từ adapter OpenCode của google/elephant-goldfish-model (Google, Apache-2.0) — phần cú pháp config của OpenCode không lấy; hồ sơ: được lưu kèm trong thư viện cá nhân)

## Điểm agent hay đoán sai

- Để bất biến an toàn chỉ nằm trong prompt của agent rồi gọi là đã kiểm — prompt là lời khuyên; bất biến phải là code xác định ngay trước tác dụng phụ, và phải có test với một đầu ra model cố tình vi phạm nó.
- Kiểm tiền tố chuỗi cho đường dẫn (`startswith`) rồi yên tâm — thư mục anh em cùng tiền tố qua mặt được; phải phân giải và so theo thành phần, và test riêng trường hợp symlink.
- Che mờ secret ở tầng hiển thị trong khi log gốc đã ghi nguyên giá trị — che trước khi vào logger, và kiểm bằng một secret mồi: khẳng định nó vắng mặt ở mọi kênh phát ra.
- Bịa một giới hạn "hợp lý" (cỡ file, độ dài ID, thời gian chờ) khi không nguồn nào định nghĩa — đánh dấu quyết định còn thiếu và làm hệ từ chối cấu hình không giới hạn, thay vì cắm số đoán.
- Tuyên bố đã làm cứng sau khi chạy test mock — cổng kiểm chứng đòi điểm vào thật; mock chỉ chứng minh logic, không chứng minh quyền file, symlink hay mạng.
