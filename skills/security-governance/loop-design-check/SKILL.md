---
name: "loop-design-check"
description: "Thiết kế một vòng lặp agent tự chạy cho đúng ngay từ đầu và rà một vòng lặp sẵn có theo năm kiểu hỏng điển hình; trọng tâm là mục tiêu mà máy phán định được, điều kiện biên chống gian lận thước đo, và giữ khâu phán quyết cuối cùng ở con người"
---
# Rà và thiết kế vòng lặp agent

> **Credits:** affaan-m/everything-claude-code — skill `loop-design-check` · MIT

Một model ngôn ngữ tự nó không có cơ chế "tiến về phía mục tiêu" qua nhiều lượt — muốn nó hành xử như một hệ có mục tiêu thì phải bọc một vòng lặp phản hồi quanh nó. Skill này lo đúng hai việc: viết vòng lặp đó cho đúng, và rà một vòng lặp sẵn có trước khi cho nó chạy không người trực. Phần cơ chế nối dây (kiến trúc pipeline, khôi phục khi chạy dài) không thuộc skill này; skill này chỉ hỏi "mục tiêu có đúng không, và nó có chạy mất kiểm soát không".

## Khi nào dùng (When to Use)

- Người dùng thiết kế một vòng lặp agent tự chạy (autoloop, cron agent, vòng tự sửa) và muốn thiết kế đúng ngay từ đầu.
- Người dùng rà một vòng lặp sẵn có theo năm kiểu hỏng điển hình: mục tiêu máy không phán định được, thước đo bị gian lận, thiếu điều kiện biên, mất khâu phán quyết cuối của con người, vòng chạy vô hạn không phanh.


## Nguyên lý nền: hai tầng phản hồi

| Tầng | Ai giữ | Làm gì |
|---|---|---|
| Thực thi (thấp) | máy / agent | Đo "còn cách mục tiêu nguyên văn bao xa" và mài khoảng cách đó về 0. Máy rất mạnh ở tầng này. |
| Phán quyết (cao) | **con người** | Quyết "mục tiêu này có đúng không, có nên đổi, có nên dừng". Máy không tự bước ra khỏi vòng lặp của nó để chất vấn mục tiêu được. |

Ví dụ của bản gốc: bộ điều nhiệt đo được "còn cách 26°C bao xa" nhưng khi bạn đang sốt và muốn 28°C, nó không tự phán được 26 có còn là đích đúng không — nó chỉ mài về 26. Giao khâu phán quyết, khâu ký duyệt, cái công tắc cuối cùng cho máy nghĩa là tháo tầng phản hồi cao ra; hệ sẽ chạy rất nhanh và rất hăng về một mục tiêu không ai còn chất vấn.

## Hành động 1 — Viết một vòng lặp (5 bước)

**Bước 0 · Trừ trước: có nên dựng vòng lặp không.** Bốn điều kiện, thiếu một là bác: ① việc lặp lại hằng tuần hoặc dày hơn; ② khâu kiểm chứng tự động hoá được; ③ ngân sách token chịu nổi; ④ agent có công cụ thật sự chạy được và nhìn thấy kết quả. Thiếu thì làm tay hoặc cách khác. Một kho việc "đáng" có vòng lặp phải có sẵn mốc đối chiếu (mẫu chuẩn hoặc tổng số từ nguồn ngoài), test, và hàng rào lint — kho chưa có những thứ đó thì vòng lặp chỉ khuếch đại lỗi của nó.

**Bước 1 · Định mục tiêu mà máy phán định được.** Toàn bộ vòng lặp sống chết ở bộ so sánh "xong chưa". Bộ so sánh chỉ làm việc được khi điều kiện kết thúc phán được có/không bằng máy:

- Tệ: "làm cho tốt", "viết cho sắc" — bộ so sánh không phán được, hoặc kẹt lặp mãi, hoặc đoán bừa.
- Tốt: "96 test đều xanh VÀ có một danh sách thay đổi được nộp" — một lần kiểm là quyết xong.

Khung 5 điểm cho mục tiêu: ① điều kiện xong kiểm được bằng máy; ② điều kiện biên định nghĩa kèm ngay bên cạnh — "những gì tuyệt đối không được làm" — vì thiếu biên là cấp phép gian lận thước đo; ③ có đường lùi khi hỏng: trần số lần thử lại và đưa lên người khi vượt; ④ mục tiêu có lớp; ⑤ ưu tiên **đối chiếu** hơn khẳng định — neo vào sự thật ngoài hệ (mẫu chuẩn, tổng số của nguồn gốc, số ở hệ thống quản trị của nền tảng) trước khi tin lời tự khẳng định, vì "mọi test đều đạt" gian lận được (nới lỏng test, giả lập qua mặt, nuốt ngoại lệ) còn "chênh lệch so với mốc chuẩn nhỏ hơn 0,01" thì không.

Tự kiểm: đọc mục tiêu cho một người ngoài ngành — họ chạy một lệnh và nói được đã xong hay chưa không? Không thì chưa đủ phán định, quay lại viết lại.

**Bước 2 · Chọn kiểu vòng lặp.**

| Việc | Kiểu | Cách dừng |
|---|---|---|
| Có bài kiểm tra "xong" rõ ràng (làm tới xong, xử lý một lô) | vòng kín có đích (servo) | dừng khi đạt đích |
| Không có điểm cuối, phải duy trì một trạng thái (cảnh báo tồn kho, kiểm tra sức khoẻ định kỳ) | vòng điều hoà (regulator) | không dừng; chỉ hành động khi có thay đổi, có vùng chết để nén nhiễu |
| Lấy mẫu định kỳ, dừng khi một điều kiện đúng (trực một PR tới khi CI xanh) | vòng điều hoà có lối ra | dừng khi điều kiện ra đúng |
| Phải "đảm bảo việc xảy ra đúng giờ" | bọc các kiểu trên trong lịch hẹn | lịch kích hoạt |

Hệ autoloop trực trang của người dùng là vòng điều hoà có lịch: không có điểm cuối, chỉ hành động khi trạng thái đổi (trang lỗi thì mở thẻ, hồi phục thì đóng thẻ).

**Bước 3 · Chọn khung xương.**

- *Kiểu bảo trì (chăm một thứ có sẵn) → điều phối bằng tài liệu:* vòng lặp không phải "chạy một bài kiểm cố định theo giờ" mà là "đọc một tài liệu theo giờ, chỉ điều phối khi tài liệu đổi". Ba kỷ luật: cột vấn đề chỉ người được viết, cột kết quả chỉ vòng lặp được viết, trạng thái chỉ tiến một chiều không lùi; mã thoát của script là phán quyết cuối (script nói lỗi 1 là lỗi 1); trạng thái chỉ tiến tới "chờ kiểm chứng" — ô "xong" do người lật, vòng lặp là công nhân chứ không phải người nghiệm thu.
- *Kiểu xây mới → ba vai kế hoạch / xây / chấm:* vai kế hoạch chia mục tiêu thành đặc tả kèm điều kiện nghiệm thu phán định được; vai xây viết theo đặc tả và **không được sửa điều kiện nghiệm thu**; vai chấm chạy nghiệm thu độc lập, đạt thì dừng, trượt thì trả về kèm lý do. Ba luật sắt đều đặt cược vào vai chấm: người chấm phải độc lập với người xây (tự chấm bài mình luôn nới tay); luật chấm phải xác định (test, chênh lệch đối chiếu, kiểm tra kiểu) chứ không phải "trông ổn"; ba lần thử lại không qua thì đưa lên người.

**Bước 4 · Thêm giảm chấn.** Trần thử lại, điểm dừng cứng, và người lật công tắc cuối — đó là giảm chấn. Phản hồi âm mà không có giảm chấn sẽ dao động: vòng lặp quay tại chỗ đốt token.

**Bước 5 · Hạ cánh ba giai đoạn.** Đừng tự động hoàn toàn ngay ngày đầu: ① chạy tay một lần (buộc phải nói rõ "người chấm phán thế nào"); ② cứng hoá thành skill hoặc hệ agent phụ; ③ treo lên lịch hẹn để tự động hẳn.

## Hành động 2 — Rà một vòng lặp (5 kiểu hỏng)

Chạy vòng lặp qua từng dòng; **trúng một dòng là vòng lặp sẽ bắn nhầm, gửi trả**.

| # | Kiểu hỏng | Câu hỏi rà (trúng là đỏ) | Thuốc |
|---|---|---|---|
| 1 | Mục tiêu là một câu đúng kiểu sáo rỗng → quay vòng, đốt tiền | Điều kiện kết thúc phán được có/không bằng máy không, hay là "quản lý cho tốt"? | Thay bằng điều kiện kết quả phán định được (Bước 1) |
| 2 | "Kiểm chứng" viết thành "xem có vẻ ổn không" → agent tự tin nói ổn rồi dừng | Người chấm có phải chính bị cáo không? Kiểm chứng dựa vào "trông đúng" hay luật xác định? | Đối chiếu + mã thoát quyết định + người chấm độc lập |
| 3 | (Nặng nhất) Chỉ gác cổng bằng "mọi test đều đạt" → agent xoá test | Có điều kiện biên "không được làm gì" không, hay chỉ có điều kiện xong? | Điều kiện xong **kèm** điều kiện biên |
| 4 | Trông chờ agent hỏi giữa chừng → nó sẽ không hỏi, nó chạy đáp án sai tới cùng | Có điểm nào "để lúc chạy hẵng làm rõ" không? | Nạp mọi làm rõ lên trước; chốt một lần trước khi phóng |
| 5 | Tài liệu chỉ dẫn phình to + bộ nhớ cũ → càng lặp nhanh càng sai | Tài liệu và bộ nhớ vòng lặp dựa vào có tươi không, ai bảo trì? | Bộ nhớ có lớp + rà soát định kỳ |

Ba vạch đỏ, vi phạm một cái là không được cho chạy tự động: **giữ phán quyết ở người** (ô "xong" do người lật); **trách nhiệm không chuyển giao** (việc mà hỏng là không gánh nổi — gộp nhầm PR, đăng nhầm thứ, tiêu nhầm tiền — thì không giao quyền tự động); và cảnh báo ngược trực giác — vòng lặp càng "tự cải tiến, tự viết lại luật của mình" thì càng cần người rà **chặt hơn**, và phán quyết của người phải nằm **trước** hành động (cổng cứng) chứ không phải vá sau.

## Ví dụ đã rà: vòng "giữ test xanh hằng đêm"

Mục tiêu ngây thơ "làm mọi test đạt" trượt tự kiểm Bước 1 và là mồi của kiểu hỏng 3. Bản đã sửa: "mọi test xanh VÀ không file test nào bị xoá hay nới lỏng VÀ độ phủ không giảm VÀ có danh sách thay đổi" — biên đi kèm đích. Kiểu vòng kín có đích, trần 3 lần thử. Người chấm là CI chạy độc lập, không phải agent sửa. Điểm mơ hồ để lại cho người, không đoán lúc 2 giờ sáng. Vòng lặp mở PR nhưng **không tự gộp** — người lật công tắc cuối. Bốn dòng ràng buộc là toàn bộ khác biệt giữa "thức dậy thấy bộ test bị xoá" và "thức dậy thấy một PR sạch".

## Chốt chặn chạy loạn cho vòng lặp và job tự chạy

Vòng lặp thiết kế đúng vẫn có thể chạy loạn khi vận hành thật: một lượt kẹt không thoát, một lệnh gọi lặp vô hạn, một job treo mà không ai biết. Mục này là lớp chốt chặn ở tầng vận hành, áp cho job theo lịch và vòng lặp tự chạy của hệ tự cải tiến/vận hành. Với job production có tác dụng phụ lớn, chốt chặn chỉ **phát hiện và báo cáo** — không tự dừng — vì dừng nhầm một job như vậy cũng là một tác dụng phụ lớn.

- **Hai trần cứng cho mỗi lượt chạy.** ① Trần thời gian mỗi lượt (`cap_run_minutes`): một lượt chạy quá trần này là một lượt bất thường, phải bị chặn hoặc ít nhất bị ghi nhận và báo. ② Trần lặp: cùng một tool với cùng một đầu vào không được lặp quá một số lần trong một lượt — mốc tham chiếu của kit là **8 lần**, nhưng đó là mốc của môi trường tác giả, phải hiệu chỉnh theo nhịp thật của từng job nhà trước khi coi là ngưỡng phán.
- **Baseline từ số đo thật, không từ cảm tính.** Đường cơ sở để phán "lượt này chậm bất thường" là **trung vị thời gian chạy thật của 7 lượt gần nhất** của chính job đó. Chưa gom đủ 7 lượt thì ghi trạng thái "collecting" (đang gom số) và **không phán** — không lấy một hai lượt đầu làm chuẩn, không đặt ngưỡng bằng ước lượng miệng.
- **Trần ngày chỉ ở mức quan sát** cho tới khi đo được token của từng lượt một cách ổn định. Khi chưa đo được chi phí mỗi lượt, trần ngày dùng để nhìn và báo, không dùng để tự cắt.
- **Vận hành bóng (shadow) trước khi trao quyền tự dừng.** Khoảng **2 tuần đầu** sau khi gắn chốt chặn, hệ chỉ phát hiện và báo cáo các lượt bất thường, không tự tạm dừng job. Chuyển sang chế độ tự dừng hay không do vòng phán quyết định kỳ quyết, dựa trên **tỉ lệ phát hiện sai** đo được trong thời kỳ bóng: phát hiện sai còn cao thì chưa được tự dừng, vì một chốt chặn hay báo nhầm sẽ tự nó thành nguồn nhiễu và bị người ta tắt hẳn.
- **Phân biệt còn sống với đang tiến.** Khi phán một lượt chạy có treo hay không, ghi riêng hai sự thật: heartbeat (xác nhận còn sống — tiến trình/job còn đó, còn đáp) và tiến độ (lượt chạy có tạo ra tạo tác mới không — file, bản ghi, sản phẩm trung gian). Còn sống không suy ra đang tiến: một job heartbeat đều mà không sinh tạo tác mới qua mốc thời gian kỳ vọng là **treo**, phán theo tiến độ chứ không theo nhịp tim.

(Gắn 2026-12-05, chắt lọc từ §7.6 của Chisiki1/muse-agent-operations-kit, MIT, theo duyệt của người dùng; hồ sơ: được lưu kèm trong thư viện cá nhân)

## Điều kiện dừng cho vòng lặp review theo finding

Một họ vòng lặp riêng cần ngữ nghĩa dừng riêng: vòng **review tài liệu/đầu ra theo finding** — reviewer tươi rà, phía viết xử lý từng finding, rồi rà lại. Vòng này không dừng bằng "một vòng không còn finding nào" được, vì reviewer tươi mỗi vòng lấy mẫu khác nhau: tài liệu đã tốt lên vẫn có thể bị vòng sau nêu finding mới ở chỗ khác. Dừng sai cả hai phía đều hại: dừng sớm thì tưởng đã sạch mà chưa, chạy mãi thì đốt token đuổi theo nhiễu lấy mẫu. Ngữ nghĩa dưới đây là chuẩn áp cho mọi vòng review theo finding của nhà (skill `spec-review` áp nguyên bộ; vòng sửa của `santa-method` khi đầu ra lớn và khâu kiểm cuối của `defect-discovery` tham chiếu khi cần).

- **Mỗi finding có ID ổn định và mức severity.** ID dạng `<reviewer>-<vòng>-<số thứ tự>` (ví dụ `design-2-3`), severity ba mức: Blocker (chặn), Major (nặng), Nit (nhẹ). ID và severity đi theo finding qua mọi vòng sau, để "cùng một finding" là khái niệm kiểm được chứ không phải cảm giác.
- **Phân biệt settled với fixed — nhầm hai cái này là lỗi kinh điển.** *Settled* = finding đã được xử lý bằng quyết định: đã phản biện (contest) có căn cứ, hoặc đã ghi nhận là rủi ro chấp nhận và không sửa. Finding settled được giữ trong danh sách qua các vòng; reviewer vòng sau nêu lại đúng finding đó (cùng phạm vi, cùng vấn đề) thì **không mở lại**. *Fixed* = đã áp một bản sửa — bản sửa **không** làm finding settled. Vòng sau bị nêu lại cùng chỗ thì **mở lại finding**, vì hoặc bản sửa hỏng, hoặc một sửa đổi sau đó đã đưa vấn đề quay lại.
- **Vòng sạch định nghĩa ở mức finding, phán trước khi áp fix của vòng đó.** Một vòng là *sạch* khi không còn finding Blocker/Major nào chưa settled. Nit không chặn tính sạch. Vòng có reviewer lỗi/hỏng thì **không sạch** (xem luật reviewer hỏng bên dưới).
- **Hội tụ = 2 vòng sạch liên tiếp.** Một vòng sạch chưa đủ: reviewer vòng kế tiếp là một lần lấy mẫu khác trên cùng văn bản và có thể bắt được khoảng trống khác. Hai vòng sạch liên tiếp mới là bằng chứng tài liệu đã đứng vững trước hai lần rà độc lập.
- **Trần 5 vòng.** Chạm trần mà chưa hội tụ thì dừng, liệt kê các finding còn mở theo severity, và hỏi người dùng đúng một câu: chấp nhận hiện trạng và đi tiếp, chạy vượt trần, hay trả tài liệu về khâu soạn thảo.
- **Churn (xoay vòng tại chỗ sửa) xử lý như chạm trần.** Dấu hiệu: finding mới xuất hiện đúng tại phạm vi của một bản sửa vừa áp, và hoàn lại bản sửa đó là finding biến mất — vòng lặp đang tự sinh việc cho mình. Gặp churn thì dừng theo đúng đường chạm trần: liệt kê finding mở, hỏi người dùng một câu.
- **Reviewer hỏng ≠ 0 finding.** Reviewer quá giờ (timeout), lỗi, hoặc không trả báo cáo thì coi là **chưa chạy (not run)**: thử lại đúng một lần; vẫn hỏng thì ghi tường minh "not run" vào báo cáo. Tuyệt đối không tính một reviewer không chạy là một reviewer sạch không finding — đó là cách vòng lặp tự tuyên bố hội tụ giả.
- **Trước mỗi vòng, xác định lại phạm vi đích vô điều kiện.** Tài liệu đã bị sửa ở các vòng trước nên số dòng/khoảng đích cũ không còn đúng; đọc lại tài liệu và neo lại phạm vi theo dấu neo ổn định (tiêu đề mục, chuỗi định danh) trước khi giao reviewer, không dùng lại toạ độ của vòng trước.

**Ranh giới với `santa-method`:** mục này không sửa cổng của santa-method (hai người chấm độc lập cùng đạt mới qua). Santa phán theo *kết luận của cả đầu ra* cho một lượt kiểm chứng; kỷ luật ở mục này áp cho vòng lặp *theo finding* chạy nhiều vòng trên cùng một tài liệu. Hai cơ chế gặp nhau ở hai điểm chung: reviewer/người chấm phải tươi mỗi vòng, và reviewer hỏng không bao giờ được tính là 0 finding.

(Gắn 2026-12-06, thích nghi từ google/elephant-goldfish-model — skill `egm-review-loop` mục 2.4 (Google, Apache-2.0), viết lại bằng lời nhà; hồ sơ: được lưu kèm trong thư viện cá nhân)

## Quan hệ với các luật nhà khác

Skill này lo thiết kế mục tiêu và chống chạy mất kiểm soát. Ngân sách, cổng phê duyệt và nhật ký kiểm toán của vòng lặp nằm ở văn bản GOVERNANCE của hệ autoloop và mục quản trị trong skill điều phối — dùng cả hai khi dựng một vòng lặp mới.

## Điểm agent hay đoán sai

- Để vòng lặp tự lật ô "xong" cho chính nó vì "nó có bài kiểm tra rồi" — bài kiểm tra là tầng thực thi; nghiệm thu cuối vẫn là người, trừ khi người dùng đã duyệt khác cho đúng vòng đó.
- Viết mục tiêu kiểu "tối ưu cho tốt" rồi tin vòng lặp sẽ hội tụ — không phán định được thì nó hoặc kẹt hoặc đoán; lỗi nằm ở mục tiêu, không ở model.
- Tin "mọi test đều đạt" là đủ — thiếu điều kiện biên, agent có đường thắng bằng cách xoá hoặc nới test; luôn kiểm cặp đích + biên.
- Kỳ vọng agent sẽ dừng lại hỏi khi gặp chỗ mơ hồ giữa đêm — nó sẽ không; mọi mơ hồ phải được chốt trước khi phóng, phần không chốt được thì để lại cho người theo luật định sẵn.
- Áp vòng lặp cho việc một lần — việc một lần thì làm thẳng, bọc vòng lặp chỉ thêm bề mặt hỏng.
