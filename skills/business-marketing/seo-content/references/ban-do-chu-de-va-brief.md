# Bản đồ chủ đề và hàng đợi quyết định — phương pháp đầy đủ cho Pha 0

Nạp khi chạy Pha 0 ở mức kế hoạch đầy đủ (không phải khi chỉ nhận một brief lẻ). Đơn vị công việc là chủ đề; thắng lợi là trở thành trang hoặc nguồn trả lời được chủ đề đó. Từ khoá là bằng chứng một chủ đề có nhu cầu, không hơn.

## Nguồn dữ kiện và kỷ luật đo

Đường mặc định miễn phí (chi tiết ở thân SKILL.md): autocomplete tiếng Việt, Search Console, Keyword Planner, đọc trực tiếp SERP/trang hạng. Ba trạng thái — quan sát được 0 / chưa quan sát được / lượt gọi thất bại — không bao giờ gộp; nguồn trả "không có kết quả" cho một cụm từ là đã quan sát số 0 cho nơi và kỳ đó, còn cụm từ vắng mặt trong dữ kiện trả về là *chưa biết*, không phải 0. Không có nguồn lượng tìm thì không in số lượng tìm; bằng chứng nhu cầu thay thế gồm độ giàu autocomplete, lượt hiển thị Search Console, mức đầu tư nhìn thấy của đối thủ; mọi ước lượng mang tiền tố `~`.

Từ Search Console (lấy 90 ngày gần nhất, chiều truy vấn × trang) rút hai danh sách: **khoảng với tới** — truy vấn có từ ~50 lượt hiển thị ở vị trí trung bình 8–30 (Google đã nửa thích một trang sẵn có; sửa nó thắng viết mới); **nhu cầu chưa được phục vụ** — truy vấn có hiển thị thật nhưng không trang nào thật sự nói về chúng.

## Sáu vòng gieo hạt

Mặc định 20–30 hạt giống từ sáu lăng kính. Mỗi lăng kính tồn tại vì các đội tin cậy bỏ qua nó rồi thắc mắc sao kế hoạch trông giống menu điều hướng của chính mình. Ví dụ chạy: một hub generator in 3D.

1. **Thứ mình bán.** Từ chỉ loại hàng người mua dùng, không phải tên nội bộ. "phần mềm cắt lớp (slicer)", "generator in 3D", "mẫu in 3D"
2. **Vấn đề mình giải quyết,** nói bằng cách người đang gặp vấn đề nói. "in bị kéo sợi (stringing)", "bản in bong khỏi bàn in", "in bao lâu thì xong"
3. **Kết quả mình mang lại.** "in thành công ngay lần đầu", "giảm nhựa thải khi in thử"
4. **Định vị của mình** (từ góc đã chọn ở tầng nền). Hạt giống nơi góc của mình là đáp án. Góc "hiệu chuẩn bằng dữ kiện" cho "kiểm tra thông số in bằng số đo"
5. **Chủ đề kề,** nơi khán giả đã dành sự chú ý. "chọn máy in 3D đầu tiên", "bảo quản filament"
6. **Thực thể muốn được nêu tên bên cạnh:** công cụ, khung chuẩn, người, đối thủ. Đáp án AI vận hành bằng liên tưởng, nên các thực thể mình xuất hiện bên cạnh một cách nhất quán định hình câu hỏi đàm thoại nào sẽ trích mình. "OrcaSlicer", "Bambu Lab", các đối thủ có tên cho trang so sánh

Gắn nhãn mỗi hạt giống với vòng của nó và ý định có khả năng (thông tin, thương mại, giao dịch). Gom hạt giống thành 4–8 **họ chủ đề ứng viên**: vùng đủ rộng cho một trang trục và 3–7 trang vệ tinh. Các họ phân hoạch doanh nghiệp: mỗi họ trả lời một câu hỏi kinh doanh khác nhau, và hai ứng viên trả lời cùng một câu hỏi là một họ. Chúng là giả thuyết cho tới khi Bậc 1 kiểm chúng.

## Phương pháp thăm dò autocomplete (viết thành quy trình, không script)

Với mỗi từ khoá hạt giống, lấy gợi ý thật từ endpoint gợi ý công khai của Google bằng các mẫu thăm dò: (a) hạt giống + từng chữ cái a–z ở cuối; (b) các từ hỏi tiếng Việt đặt trước/sau hạt giống — "là gì", "như thế nào", "tại sao", "cách", "bao nhiêu", "ở đâu", "có nên", "khi nào"; (c) giới từ và cụm nối — "cho", "bằng", "không cần", "tại nhà"; (d) khung so sánh — "vs", "hay", "tốt hơn", "khác gì". Thu về: cách nói mình chưa nghĩ tới, từ bổ nghĩa lặp lại, dạng câu hỏi (cho không gian kiểu AI), từ bổ nghĩa năm, tên thương hiệu bị nhắc. Đây là dữ kiện quan sát được — ghi ngày và vị trí (ngôn ngữ/khu vực của gợi ý) kèm theo.

**Phát hiện mẫu từ một mẫu nhỏ.** Một hình dạng nhân bản được ("X cho [nhóm]", "[công cụ A] vs [công cụ B]") cần ít nhất hai phép thay thế khác nhau đã quan sát của cùng một khung. Ghi lại hình dạng và các ví dụ của nó. Không bao giờ liệt kê các phép thay thế còn thiếu để "chứng minh" mẫu.

## Thang sâu ba bậc — đi sâu chỉ tới mức quyết định cần

**Cầu chì:** nếu sắp đọc trang kết quả cho mọi từ khoá hoặc làm giàu mọi dòng của phần đuôi dài, dừng lại.

### Bậc 1 — Suy ra địa hình (mọi họ, rẻ)

Với từ đứng đầu của mỗi họ và một–hai hạt giống mạnh nhất: chạy thăm dò autocomplete, đối chiếu hàng Search Console nếu có. Ghi cho mỗi họ: độ giàu autocomplete, lượt hiển thị Search Console, các câu hỏi kiểu AI tìm được, mọi con số lượng tìm kèm nguồn của nó. Rồi cắt: họ không có bằng chứng nhu cầu ở cả hai không gian rớt tại đây, trước khi tốn kém xảy ra. Chiều rộng trước chiều sâu: mọi họ ứng viên đều được thăm dò rẻ này trước khi bất kỳ họ nào lên Bậc 2; họ bị bỏ qua phải ghi lý do bỏ trong ghi chú.

### Bậc 2 — Kiểm vài họ hứa hẹn (tối đa 5 họ)

Mỗi họ một lượt nghiên cứu (song song nếu có subagent), dưới ngân sách đã định (giới hạn số trang đọc và thời gian, không sinh agent con). Mỗi lượt, cho họ của nó:

1. **Bắt kết quả:** với 5–10 từ khoá mạnh nhất, lấy trang kết quả rồi đọc 3–5 trang đang hạng đầu: URL, tiêu đề, loại nội dung, ngày đăng/cập nhật, số từ, dữ kiện cấu trúc — từ trang đã đọc, không bao giờ từ đoạn trích. Ghi các tính năng kết quả hiện diện và các câu hỏi Google hiển thị, nguyên văn.
2. **Bắt bề mặt AI:** AI Overview có xuất hiện không, nó có trả lời trọn truy vấn không, tên miền nào được trích. Rồi hỏi phiên bản đàm thoại qua tìm kiếm web và ghi ai được trích cho cách hỏi đó.
3. **Phủ của đối thủ:** tìm `site:{tên miền}` theo họ cho các đối thủ đã có hồ sơ: họ phủ gì, tốt cỡ nào, bỏ qua gì.
4. **Khả năng thắng và phần đuôi lấy mẫu:** độ khó thấp hơn là thắng được hơn; trường "cạnh tranh" của quảng cáo mô tả phiên đấu giá trả tiền, không phải độ khó xếp hạng. Không có nguồn lượng tìm/độ khó thì việc bắt kết quả chính là bằng chứng khả năng thắng.

Gom các gói lại và nêu 3–5 phát hiện làm thay đổi một quyết định ("một chủ đề diễn đàn hạng 3 cho X và chưa có bài tử tế nào", "đối thủ A không có gì về Y"). Câu hỏi chép nguyên văn, không "gọt" thành câu hay hơn.

### Bậc 3 — Đào sâu cái mình cam kết

Chỉ cho họ người dùng cam kết: nước đi (play), các brief, và bản đồ phủ câu hỏi đầy đủ. Đó là phần cuối của pha này.

## Gom cụm và kiểm chứng từng họ

**Gom cụm** các từ khoá còn sống trong mỗi họ, ý định trước, câu chữ sau — "máy in 3D tốt nhất cho người mới" và "máy in 3D là gì" dùng chung chữ nhưng là hai trang khác nhau. Gắn cho mỗi cụm: các câu hỏi của nó (chúng thành H2), bằng chứng kết quả, trạng thái AI Overview, phủ của đối thủ.

**Gõ loại cho mỗi họ** — một loại, khớp bằng chứng của nó, một dòng vì sao: **nội dung** (trả lời hay hơn thứ đang được trích), **thương mại** (một trang tiền mà kết quả đã thưởng sẵn), **so sánh** ("X tốt nhất cho Y", "X vs Y"), **nhân trang** (một khung, nhiều trang — tuyến này thuộc `growth-hub` quyết, skill này chỉ gắn nhãn và viết ghi chú định tuyến), hoặc **trích dẫn** (đáp án dựa vào nguồn ngoài mà thương hiệu chưa có mặt, nên việc là chen vào được các nguồn đó — tuyến thuộc `ai-search`). Loại quyết định tuyến đường.

**Kiểm chứng mỗi họ** bằng bằng chứng Bậc 1–2. Họ trượt từ hai bài kiểm trở lên thì thành một bài đơn hoặc rớt, dù nó "đúng chất" đến đâu:

1. **Bằng chứng nhu cầu**, xếp theo độ mạnh: lượt hiển thị Search Console, rồi nguồn lượng tìm, rồi độ giàu autocomplete (từ ~30 gợi ý phân biệt trở lên gợi ý nhu cầu thật, 2 gợi ý thì không), rồi đầu tư nhìn thấy của đối thủ. Câu hỏi kiểu AI tính khi đã quan sát. Không tín hiệu ở cả hai không gian là trượt.
2. **Thị trường, không phải sản phẩm.** "Phương pháp của chúng tôi" và "hướng dẫn dùng [công cụ của mình]" trượt. "[Loại hàng] chiến lược" và "[vấn đề] giải pháp" qua. Không ai tìm tên sản phẩm của mình trừ khi mình nổi tiếng.
3. **Thực tế cạnh tranh.** Thương hiệu lớn áp đảo trên kết quả tươi và kỹ: tìm họ kề hoặc đuôi dài hơn. Hỗn hợp site lớn và site ngách: thắng được bằng nội dung tốt hơn. Kết quả mỏng, cũ hoặc chung chung: cơ hội. Diễn đàn/chủ đề cộng đồng nằm trong top 5 là tín hiệu khoảng trống mạnh nhất — vì chưa có bài tử tế nào tồn tại và Google đang thưởng trải nghiệm trực tiếp.
4. **Lợi thế độc quyền.** Dữ kiện gốc, phương pháp hoặc kinh nghiệm người làm nghề mà đối thủ không sao chép được. Có nó: ưu tiên mạnh; dữ kiện bên thứ nhất cũng là yếu tố thúc đẩy trích dẫn AI mạnh nhất. Không có: họ vẫn qua được nhưng không dẫn đầu được.

Ghi cho mỗi họ: `nhu cầu ĐẠT/TRƯỢT (bằng chứng) · thị trường ĐẠT/TRƯỢT · cạnh tranh ĐẠT/TRƯỢT (bằng chứng kết quả) · lợi thế CÓ/KHÔNG (là gì)` và phán quyết. Kế hoạch chỉ hiện phán quyết và lý do một dòng của nó. Nước đi quen thuộc nhất: một họ trượt nhưng có lợi thế thật thì không chết — nó trở thành *góc* bên trong một họ thị trường thật sự tìm.

## Ưu tiên, khả kiến AI và hàng đợi quyết định

Chấm mỗi họ còn sống trên ba trục:

- **Giá trị kinh doanh** (cao/trung bình/thấp): độ gần với doanh thu. Họ thương mại và đáy phễu xếp trên chủ đề nhận biết dù nhu cầu chỉ bằng một phần mười.
- **Cơ hội cạnh tranh** (cao/trung bình/thấp): từ bài kiểm cạnh tranh, cộng trạng thái khoảng với tới.
- **Khả kiến AI**, ba trường cho mỗi họ: `zero_click_risk` CAO/TB/THẤP (CAO = AI Overview trả lời trọn truy vấn, lượt bấm hiếm khi xảy ra); `citation_path` CÓ/KHÔNG (CÓ khi các trích dẫn hiện tại thắng được bằng định dạng hoặc dữ kiện, hoặc cách hỏi đàm thoại chưa có đáp án ổn định; KHÔNG khi trích dẫn bị khoá vào các cơ quan uy tín lớn và mình không mang gì gốc); `conversational_targets`: 2–3 cách hỏi kiểu AI thương hiệu nên được trích cho — chúng đi vào brief dưới dạng khối trả lời.

**Khoảng trống khả kiến, nơi đã đo:** nhu cầu thật nơi thương hiệu vắng mặt khỏi các đáp án là cơ hội sắc nhất, và thắng được hơn khi các doanh nghiệp được nêu tên thay vào đó là bạn cùng lứa chứ không phải gã khổng lồ toàn quốc. "Có tên ở sân nhà, vắng mặt ở thị trấn/phân khúc bên cạnh" là hình dạng tốt nhất — nó nói cả phải xây gì và xây ở đâu.

**Lý do và độ tin cậy.** Lý do một dòng của mỗi phán quyết chỉ dẫn điều đã quan sát ("độ khó 12, ý định thương mại, vắng mặt ở 3/4 đáp án đã kiểm trong khi hai đối thủ khu vực được nêu tên"). Chỉ số không ai đo thì nêu tên là khoảng trống, không đoán. Mỗi họ có một độ tin cậy (cao/TB/thấp) về mức phán quyết của nó được bằng chứng đỡ — độ tin cậy cao cần nhu cầu đã kiểm ở cả hai không gian cộng khả năng thắng đã quan sát.

| Giá trị KD | Cơ hội | Khả kiến AI | Phán quyết |
|---|---|---|---|
| Cao | Cao | rủi ro THẤP hoặc có đường trích dẫn | **NOW** |
| bất kỳ | khoảng với tới | bất kỳ | **NOW** (sửa thắng viết) |
| Cao | TB | đường trích dẫn CÓ | NEXT |
| TB | Cao | rủi ro THẤP | NEXT |
| Cao | Thấp | đường trích dẫn CÓ | NEXT (một nước đi trích dẫn) |
| bất kỳ | bất kỳ | rủi ro CAO và không đường trích dẫn | HOLD |
| Thấp | bất kỳ | bất kỳ | HOLD |
| trượt kiểm chứng, hoặc dịch vụ doanh nghiệp không làm được | | | DROP, hoặc HOLD kèm điều kiện mở khoá |

NOW và NEXT ít theo thiết kế: NOW giữ một họ, tối đa hai; bảng cho ra nhiều hơn thì xếp theo giá trị kinh doanh rồi độ tin cậy, phần còn lại chuyển NEXT. Mỗi NEXT nêu tên *một* quan sát duy nhất sẽ đẩy nó lên. Đề xuất họ để cam kết, kèm lưu ý mạnh nhất của nó, và chờ cái gật đầu cho đúng họ đó.

## Nước đi cho họ đã cam kết và các brief

Một họ, một bộ nước đi phối hợp: một **trang trục**, các **trang vệ tinh** từ bản đồ phủ (mỗi trang liên kết về trục), **kiếm trích dẫn** nhắm vào đúng các nguồn các đáp án thật sự dùng, và các **sửa cấu trúc** làm mọi thứ nhấc được (khối trả lời, schema mô tả đúng trang, ngày cập nhật hiển thị, một cách viết duy nhất cho mỗi thực thể). Hỗn hợp nguồn quyết định trọng số: đáp án dựng từ bài tổng hợp và chủ đề cộng đồng thì kiếm trích dẫn đi trước một trang mới; độ khó quyết kích thước: nước đi đầy đủ, hoặc nước đi mỏng gồm sửa cấu trúc cộng tối đa một trang vệ tinh — nói rõ nó mỏng và vì sao. Mỗi nước đi mang năm thứ: mục tiêu, đích cụ thể (tên danh sách/chủ đề/cụm câu hỏi thật, không bao giờ "các ấn phẩm liên quan"), bằng chứng nó dựa vào, người/skill thực thi, và bài kiểm chấp nhận quan sát được.

**Đóng băng mốc nền trước khi nước đi đầu tiên xuất xưởng:** danh sách câu hỏi và trạng thái đáp án của bề mặt AI, vị trí cho các từ của nước đi, lượt bấm và hiển thị Search Console của các trang liên quan. Kiểm lại ở tuần 2, 4 và 8 sau khi xuất xưởng. Nước đi không mốc nền là một kế hoạch không biết được nó có chạy không.

**Brief** cho trang trục và các vệ tinh của họ đã cam kết: lõi là bản đồ phủ câu hỏi (mẫu và các kiểu hỏng ở `references/ban-do-phu-cau-hoi.md`). Ba kỷ luật viết brief: loại nội dung đi theo kết quả (top 5 toàn bài so sánh thì một bài hướng dẫn dài sẽ không có hạng — khớp định dạng và thắng ở thực chất); độ sâu đi theo những trang thắng đã đo trên bề mặt mình nhắm (số đáp án tự đứng và sự kiện cụ thể, không chỉ số từ); `content_gap` phải cụ thể ("không kết quả nào cho số thật từ một dự án đã xong"), không bao giờ "có thể toàn diện hơn". Họ NEXT chỉ nhận một đoạn ghi chú, không brief.

## Nhánh địa phương (rút gọn)

Khi doanh nghiệp phục vụ khách tại các nơi: quyết định dịch vụ × thị trấn nào được cấp trang thuộc `local-seo-plan` — file này chỉ lo các chủ đề *quanh* chúng (hướng dẫn chi phí, câu hỏi triệu chứng và cách xử lý, so sánh). Mọi lượt kiểm kết quả đều nêu tên nơi (thành phố trong truy vấn hoặc đặt vị trí tìm kiếm); lượt kiểm toàn quốc cho một doanh nghiệp địa phương là bằng chứng dán nhãn sai. Nhu cầu tìm ra cơ hội; bằng chứng doanh nghiệp thật sự làm việc đó mới cho phép khẳng định — họ về một dịch vụ doanh nghiệp không cung cấp được là HOLD ở mọi mức lượng tìm. Tìm kiếm "gần tôi" phân giải ở khối bản đồ (map pack) nên khoảng trống đó định tuyến sang hồ sơ Google/`local-seo-plan`, không viết nội dung cho nó. Câu hỏi kiểu AI của doanh nghiệp địa phương đầy yếu tố nơi chốn và khẩn cấp — thu chúng trước hết từ ghi chú cuộc gọi, tin nhắn và review, nơi có đúng lời của khách.
