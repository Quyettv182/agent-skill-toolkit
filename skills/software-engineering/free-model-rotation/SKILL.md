---
name: "free-model-rotation"
description: "Giữ các tuyến model miễn phí (free tier) khoẻ bằng một bảng thứ tự dùng ghim cứng (vai trò → lựa chọn 1/2/3 kèm trần ngân sách và cặp làm được/không làm được), 4 luật thay đổi đo bằng số (hỏng 2 tuần liên tiếp thì giáng, khai tử thì loại ngay, model mới phải qua catalog → smoke → bench 2 tuần mới thăng), bench vi mô 3 task cố định chấm khách quan hằng tuần, và khảo sát nguồn chính thống hằng tháng để nạp pool ứng viên; kèm checklist nhận model mới với cổng cứng kiểm điều khoản cho phép mục đích dùng. Dùng khi cần chọn tuyến free cho một việc, khi một tuyến free hay lỗi/hết quota hoặc bị khai tử, khi cân nhắc nhận một model miễn phí mới, hoặc khi lập/rà bảng thứ tự dùng model. Không lo giao việc theo dự án — tầng đó thuộc coding-agent-orchestrator."
---
# Free Model Rotation: giữ các tuyến model miễn phí khoẻ bằng thứ tự ghim và luật thay đổi đo được

> **Credits:** tadshino/free-model-rotation-skill-for-ai-agents · MIT

Free tier thay đổi không báo trước: model bị khai tử, quota bị thu hẹp, chất lượng trôi dần theo thời gian. Ai vận hành việc thật trên các tuyến miễn phí sẽ luôn gặp cùng một cảnh — tuyến đang dùng bỗng hỏng giữa việc, hoặc bị một gateway tự ý đổi sang model khác kém hơn mà không ai hay. Skill này giữ cho đội tuyến miễn phí khoẻ bằng một **bảng thứ tự dùng ghim cứng** (không bao giờ auto-routing) và chỉ thay đổi thứ tự đó theo **số đo**, đồng thời giữ chi phí của chính việc kiểm tra ở mức tối thiểu.

Skill lo *vòng đời và sức khoẻ của chính các tuyến*: khảo sát tháng để nạp ứng viên, bench tuần để đo, luật thay đổi để thăng/giáng/loại. Nó không lo giao việc theo dự án — tầng đó thuộc skill điều phối (xem mục ranh giới ở cuối).


## Khi nào dùng (When to Use)

- Người dùng vận hành nhiều tuyến model miễn phí cho agent, cron hay việc lặp lại và muốn biết tuyến nào đang khoẻ, tuyến nào nên giáng hạng hoặc loại bỏ.
- Người dùng nghe tin một model miễn phí mới ra, một tuyến bị khai tử hoặc đổi điều khoản, và cần quyết có nhận vào hệ thống hay không theo một quy trình có cổng kiểm.
- Người dùng cần lập mới hoặc rà lại bảng thứ tự dùng model cho các vai trò việc (nghiên cứu, viết, kiểm chứng, vận hành) thay vì chọn model theo cảm tính từng lần.
- Một tuyến miễn phí bắt đầu hay lỗi, hết quota hoặc chất lượng tụt, và người dùng muốn xử lý theo luật thay đổi đo được thay vì vá theo sự cố.

## Nguyên tắc mở đầu (bất biến)

- **Cấm gateway auto-routing cho việc thật.** Chế độ "auto" của gateway đã từng đọc sai số liệu và tự đổi model giữa chừng với chất lượng dao động. Mọi việc gọi tên model/tuyến tường minh.
- **Cấm đổi model chính âm thầm.** Mọi thay đổi thứ tự dùng — thăng, giáng, loại, nhận mới — đều ghi vào swap log kèm ngày và lý do (bằng chứng bench hoặc log production). Không có ngoại lệ "đổi tạm rồi tính".
- **Một văn bản chính duy nhất.** Bảng thứ tự dùng (vai trò → lựa chọn 1/2/3, pool ứng viên, hai sổ log) là nguồn sự thật duy nhất về việc tuyến nào phục vụ việc nào; không để thứ tự dùng nằm rải trong nhiều tài liệu mâu thuẫn nhau.
- **Việc kiểm tra cũng phải rẻ.** Toàn bộ cơ chế đo của skill này thiết kế để tốn ít token nhất có thể: task bench cố định và ngắn, khảo sát có biên. Nếu khâu kiểm tra đốt tài nguyên ngang việc thật thì cơ chế đã hỏng mục đích.

## Bảng thứ tự dùng

Dùng template ở `references/bang-thu-tu-dung-template.md` để lập bảng. Các khối bắt buộc:

- **Bảng thứ tự chính:** mỗi vai trò/loại việc có lựa chọn 1, 2, 3 ghim cứng. Kèm hai trường của nhà mà template gốc không có: **trần ngân sách** của từng tuyến (quota/ngày, points, hạn dùng — tuyến hết trần thì dừng hoặc chuyển theo bảng, không tự mua thêm) và cặp **"làm được / không làm được hoặc chưa kiểm chứng"** cho từng tuyến (ghi cả giới hạn đã biết, ví dụ một dòng model hay rò rỉ phần suy luận vào đầu ra thì chỉ giao việc có nghiệm thu bằng kiểm thử).
- **Pool ứng viên:** model đang trong bench chờ thăng hạng, kèm cột tìm thấy qua đâu, bench từ khi nào, trạng thái.
- **Swap log và survey log:** hai sổ ghi theo thời gian — swap log cho mọi thay đổi thứ tự, survey log cho kết quả từng đợt khảo sát tháng.

## Luật thay đổi (swap rules)

Giữ nguyên các ngưỡng số sau làm mặc định; chỉ đổi ngưỡng khi có quyết định riêng ghi vào swap log.

1. **Giáng theo bench:** một tuyến hỏng toàn bộ task bench **2 tuần liên tiếp**, hoặc tỉ lệ đạt tụt rõ rệt, thì bị giáng hạng; ứng viên kế tiếp trong bảng được thăng lên thay.
2. **Loại ngay khi khai tử:** model bị khai tử (trả 404 / biến mất khỏi catalog / nhà cung cấp thông báo ngừng) thì loại khỏi bảng ngay lập tức, thứ tự còn lại dồn lên — không chờ chu kỳ bench.
3. **Giáng tạm thời theo log production:** nếu log việc thật cho thấy một tuyến chiếm đa số lỗi, giáng tạm thời tuyến đó ngay mà không chờ chu kỳ tuần, và báo cho người dùng.
4. **Đường thăng hạng của model mới:** chỉ đi qua đủ bốn bước — kiểm catalog chính thức → một lượt smoke (gọi thử tay một lần) → **bench 2 tuần** → mới được thăng vào bảng chính. Không bao giờ đưa model mới thẳng lên lựa chọn 1. Với nhà có sẵn cơ chế "phiếu thử nháp" cho tuyến mới (ở skill điều phối), phiếu thử đó đóng vai trò bước smoke; bench 2 tuần vẫn là điều kiện riêng để thăng tuyến chính.

## Bench vi mô hằng tuần (khung đo)

Bench là khoản chi định kỳ duy nhất của skill này, và phải giữ nó nhỏ:

- **3 task cố định, chấm khách quan được**, mỗi task 1–2 lượt gọi, tối đa 512 token đầu ra:
  1. *Trích xuất số:* một câu văn chứa các con số (ví dụ một câu hoá đơn) — đáp án đúng là các con số được trích đúng và đủ, kiểm bằng so khớp.
  2. *Toán số học dạng lời:* một bài toán ngắn bằng lời văn — đáp án là một con số duy nhất, kiểm bằng so khớp.
  3. *Tóm tắt chỉ-JSON:* tóm tắt một đoạn ngắn thành JSON đúng một schema cố định — kiểm bằng parse JSON và đối chiếu các trường bắt buộc.
  Task viết bằng ngôn ngữ làm việc chính của người dùng (kèm một biến thể ngôn ngữ thứ hai nếu việc thật song ngữ); một khi đã chốt thì **không đổi văn bản task** — đổi task là phá chuỗi lịch sử so sánh.
- **Nhịp:** 1 lần/tuần, chạy cho mọi tuyến trong bảng chính và pool ứng viên; trần tổng khoảng 60 lượt gọi nhỏ mỗi tuần cho toàn hệ.
- **Ghi lịch sử:** mỗi lượt ghi số task đạt, độ trễ trung vị, số lỗi theo từng tuyến, nối vào file lịch sử bench; giữ JSON thô của từng lượt chạy để đối chiếu khi tranh cãi.
- **Trạng thái kích hoạt:** skill này chốt *khung đo* (task, nhịp, định dạng lịch sử). Bộ chạy tự động (script gọi tuyến + lịch chạy nền) là một bước dựng riêng, cần duyệt riêng vì chạm quota thật; khi chưa có bộ chạy, bench chạy tay theo đúng quy trình trên vẫn hợp lệ.

## Khảo sát hằng tháng

Mỗi tháng một đợt, có biên rõ ràng:

- **Phạm vi rà:** model miễn phí mới phát hành; free tier mới mở; model/tier bị khai tử; thay đổi điều khoản — giới hạn tốc độ, điều khoản dùng thương mại, yêu cầu xác minh danh tính.
- **Kiểm nguồn chính thống:** mọi ứng viên phải đối chiếu với nguồn của chính nhà cung cấp (catalog/API chính thức, tài liệu chính thức). Không nhận model chỉ từ một bài đăng mạng xã hội hay bài tổng hợp của bên thứ ba.
- **Kết quả:** ứng viên đạt → đưa vào pool bench kèm ngày bắt đầu bench; ứng viên bị loại → ghi vào survey log kèm lý do loại, để tháng sau không rà lại từ đầu.

## Checklist nhận model mới

Một model chỉ vào được pool ứng viên khi đạt đủ 5 mục; mục 2 là **cổng cứng — không đạt là dừng, không được lược bỏ với bất kỳ lý do nào** (kể cả "model này nổi tiếng"):

- [ ] Có trong catalog/API chính thức của nhà cung cấp — kiểm trực tiếp, không qua bài đăng tổng hợp của bên thứ ba.
- [ ] **(Cổng cứng)** Điều khoản/giấy phép cho phép đúng mục đích dùng dự kiến — ghi rõ các giới hạn trial hoặc phi thương mại nếu có.
- [ ] Tới được qua gateway/tuyến hiện có bằng tên ghim tường minh (không phụ thuộc chế độ auto).
- [ ] Smoke đạt bằng ngôn ngữ làm việc, trong đó có một task trích xuất số.
- [ ] Đã vào pool bench và danh sách ứng viên trong bảng thứ tự dùng.

Phân biệt "công bố ≠ phát hành": thông báo ra mắt không có nghĩa là đã dùng được — phải kiểm có weights/API thật và gọi được thật trước khi tính là ứng viên. Checklist này là cổng cho *model/tuyến*; nó không thay cổng tiếp nhận của nhà dành cho *repo/skill* — hai cổng hai đối tượng, chỉ gặp nhau ở nguyên tắc kiểm nguồn chính thống.

## Ranh giới với các skill khác

- **Giao việc theo dự án** — bảng định tuyến theo dự án, kỷ luật worker, nghiệm thu phiếu — thuộc `coding-agent-orchestrator`. Skill này chỉ quyết tuyến nào còn đủ tư cách nằm trong bảng; orchestrator tiêu thụ bảng thứ tự, không tự quyết thăng/giáng tuyến.
- **Theo dõi trang web sau phát hành** (HTTP, console, hiệu năng so mốc nền) thuộc `canary-watch` — cùng họ "đo định kỳ so mốc" nhưng khác miền: canary đo sản phẩm đã ship, skill này đo sức khoẻ tuyến model.

## Điểm agent hay đoán sai

- Điền bảng tuyến thật vào SKILL.md "cho tiện": tuyến/model/tài khoản thật là nội dung personal — chỉ nằm ở personal overlay. Lộ bảng đó ra bề mặt ngoài là lộ cấu trúc tài khoản và quota của người dùng.
- Coi cơ chế rớt tuyến *trong một lượt gọi* (helper tự chuyển model khi gặp lỗi quota) là đã có "bảng thứ tự ghim" theo nghĩa skill này: helper lo cơ chế trong-lượt, skill này lo quản trị vòng đời giữa các tuần/tháng. Hai tầng khác nhau, thiếu tầng nào cũng hở.
- Rút ngắn đường thăng hạng model mới xuống "chạy thử một lần thấy ổn": luật là catalog → smoke → **2 tuần bench** → thăng; một lượt smoke (hay một phiếu thử nháp) chỉ thay được bước smoke.
- Lược bỏ mục kiểm điều khoản trong checklist nhận model: đó là cổng cứng, và cũng là chỗ phân biệt luân chuyển hợp lệ giữa các free tier của chính người dùng với các cách lách điều khoản — skill này chỉ đứng phía hợp lệ.
- Bật auto-routing "tạm" cho một việc gấp: việc gấp vẫn gọi tên model tường minh theo bảng; "tạm" chính là cách thứ tự dùng bị phá trong im lặng.
- Bench quá tay — dò hằng ngày, task dài, bench lại tuyến không đổi nhiều lần mỗi tuần: chính khâu kiểm tra sẽ đốt quota cần giữ cho việc thật. Đúng khung là 3 task cố định, tuần một lần.
