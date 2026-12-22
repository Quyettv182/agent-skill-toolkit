---
name: "diagnosing-bugs"
description: "Chẩn đoán một bug cụ thể đang sống theo vòng 6 pha có cổng cứng: dựng vòng phản hồi làm bug đỏ được một cách đáng tin, thu hẹp ca tái hiện, nêu giả thuyết bác bỏ được, đo đạc, sửa kèm test hồi quy, rồi dọn dẹp; chưa có vòng phản hồi đỏ được thì cấm sang pha sau. Dùng khi có một bug khó, lỗi chập chờn, hoặc hồi quy hiệu năng cần tìm nguyên nhân tận gốc — không dùng để quét nợ kỹ thuật nói chung, việc đó thuộc skill ai-code-debt"
---
# Chẩn đoán bug theo vòng có cổng (diagnosing-bugs)

> **Credits:** mattpocock/skills — `diagnosing-bugs` · MIT

Skill này lo đúng một việc: tìm nguyên nhân tận gốc của **một bug cụ thể đang sống** — một hành vi sai cụ thể, một lỗi chập chờn, một hồi quy hiệu năng (hiệu năng tụt so với trước) — bằng một vòng chẩn đoán 6 pha có cổng cứng giữa các pha. Khác `ai-code-debt`: skill đó quét và sửa *nợ kỹ thuật điển hình trong code do AI sinh, trước khi dùng thật* — đối tượng là cả một lượt code và các mẫu lỗi quen thuộc. Skill này thì ngược lại: code đã chạy, một triệu chứng cụ thể đang xảy ra, và chưa ai biết vì sao.

Toàn bộ sức mạnh của vòng nằm ở Pha 1. Nếu có một tín hiệu đạt/trượt *chặt* cho đúng bug này — một lệnh chạy là bug hiện nguyên hình — thì nguyên nhân sẽ bị tìm ra, vì mọi pha sau chỉ là tiêu thụ tín hiệu đó. Không có tín hiệu đó, nhìn code bao lâu cũng vô ích.

Trước khi khám phá codebase, đọc GLOSSARY của dự án (nếu có, theo `domain-modeling`) để nắm mô hình các module liên quan, và xem các ADR trong khu vực sắp đụng vào.

## Che secret khi trưng kết quả

Skill này bắt agent trưng lệnh, output và các vật phẩm bắt được (log, trace, ảnh chụp) cho người dùng và đôi khi cho người khác xem. **Che mọi secret trước khi trưng**: thay bằng `<REDACTED>`. Dựng vòng phản hồi đọc credential từ biến môi trường, để secret ở trong môi trường chứ không lọt vào thứ được trưng ra. Vật phẩm bắt được thường chứa header xác thực — chỉ trích đúng những dòng mang tín hiệu chẩn đoán. Nếu output đã che mà vẫn không đủ để chẩn đoán, nói thẳng điều đó và hỏi người dùng, thay vì trưng bản chưa che.

## Khi nào dùng, khi nào không

Dùng khi: người dùng báo một thứ cụ thể bị hỏng, ném lỗi, chạy sai hoặc chậm; bug khó, đã thử sửa mò không trúng; bug chập chờn (lúc có lúc không); hiệu năng tụt mà không rõ mốc.

Không dùng khi: lỗi đã rõ nguyên nhân từ thông báo lỗi (sửa thẳng, đừng dựng nghi thức); việc là quét/rà một lượt code mới sinh tìm nợ kỹ thuật (đó là `ai-code-debt`); việc là review một diff (đó là `code-review`). Bỏ qua một pha chỉ khi nêu được lý do rõ ràng, không bỏ qua lặng lẽ.

## Pha 1 — Dựng vòng phản hồi (cổng cứng)

Vòng phản hồi (feedback loop) là một cách chạy hệ thống sao cho bug *tự nó* cho ra tín hiệu đạt/trượt rõ ràng: chạy một lệnh, bug có mặt thì kết quả "đỏ", bug hết thì "xanh". Đây là pha đáng dồn công nhất — hãy hung hăng, sáng tạo, không bỏ cuộc sớm.

Các cách dựng, theo thứ tự thường dùng:

1. **Test đang trượt** ở seam (điểm nối kiểm thử được) chạm tới bug: unit, integration, hay end-to-end.
2. **Script curl/HTTP** gọi vào server dev đang chạy.
3. **Gọi CLI** với một đầu vào cố định, so output với ảnh chụp chuẩn đã biết là đúng.
4. **Script trình duyệt headless** lái giao diện và khẳng định trên DOM/console/network.
5. **Phát lại một trace đã bắt.** Lưu một request/payload/log sự kiện thật ra đĩa; phát lại qua đường code trong cô lập.
6. **Harness tạm.** Dựng một lát tối thiểu của hệ thống (một service, các phụ thuộc giả) chạm tới đường code của bug bằng một lời gọi hàm.
7. **Vòng property/fuzz.** Nếu bug là "đôi khi output sai", chạy 1.000 đầu vào ngẫu nhiên và tìm mẫu trượt.
8. **Harness chia đôi (bisection).** Nếu bug xuất hiện giữa hai trạng thái đã biết (commit, bộ dữ liệu, phiên bản), tự động hoá "khởi động ở trạng thái X, kiểm tra, lặp lại" để chạy được kiểu `git bisect run`.
9. **Vòng vi sai (differential).** Chạy cùng một đầu vào qua bản cũ và bản mới (hoặc hai cấu hình) và so output.
10. **Script bash có người trong vòng.** Phương án cuối: nếu bắt buộc phải có người bấm, lái *người đó* bằng một script có cấu trúc để vòng vẫn khép kín, output của họ chảy ngược về agent.

**Siết vòng.** Có vòng rồi thì coi vòng là sản phẩm và siết nó: nhanh hơn được không (cache khâu dựng, bỏ init không liên quan, thu hẹp phạm vi test)? Tín hiệu sắc hơn được không (khẳng định đúng triệu chứng cụ thể, không chỉ "không sập")? Tất định hơn được không (ghim thời gian, ghim hạt giống ngẫu nhiên, cô lập filesystem, đóng băng mạng)? Một vòng 30 giây mà chập chờn thì gần như không có vòng; một vòng 2 giây tất định là siêu năng lực gỡ lỗi.

**Bug không tất định:** mục tiêu không phải tái hiện sạch, mà là *tăng tỉ lệ tái hiện*. Lặp tác nhân kích hoạt 100 lần, chạy song song, thêm tải, thu hẹp cửa sổ thời gian, chèn sleep. Bug trượt 50% thì chẩn đoán được; 1% thì không — cứ nâng tỉ lệ cho tới khi chẩn đoán được.

**Khi thật sự không dựng nổi vòng:** dừng lại và nói thẳng. Liệt kê những gì đã thử. Xin người dùng một trong ba: (a) quyền truy cập môi trường tái hiện được bug, (b) một vật phẩm đã bắt và đã che secret (file HAR, dump log, core dump, bản quay màn hình có mốc thời gian), hoặc (c) phép gắn đo đạc tạm thời trên môi trường thật. **Không** được sang pha giả thuyết khi chưa có vòng.

### Tiêu chí hoàn thành Pha 1 — cổng cứng

Pha 1 chỉ xong khi vòng **chặt** và **đỏ được**: nêu được *một lệnh* (đường dẫn script, lệnh chạy test, một curl) mà agent *đã tự chạy ít nhất một lần* — trưng lệnh và output của nó (đã che secret) — và lệnh đó:

- **Đỏ được:** lái đúng đường code của bug và khẳng định đúng *triệu chứng người dùng mô tả*, nên nó đỏ khi bug còn và xanh khi bug hết. "Chạy không báo lỗi" là chưa đủ — nó phải *bắt được đúng bug này*.
- **Tất định:** cùng một phán quyết mỗi lần chạy (với bug chập chờn: tỉ lệ tái hiện cao đã ghim, như trên).
- **Nhanh:** tính bằng giây, không phải phút.
- **Agent tự chạy được:** chạy không cần trông; có người trong vòng thì chỉ qua script có cấu trúc ở cách 10.

Nếu thấy mình đang đọc code để xây lý thuyết trước khi lệnh này tồn tại — **dừng lại**: nhảy thẳng tới giả thuyết chính là kiểu hỏng mà skill này sinh ra để ngăn. Chưa có lệnh đỏ được thì chưa có Pha 2.

## Pha 2 — Tái hiện và thu hẹp

Chạy vòng. Xem nó đỏ đúng như bug xuất hiện. Xác nhận:

- Vòng cho ra đúng kiểu hỏng *người dùng mô tả*, không phải một kiểu hỏng khác tình cờ ở gần đó. Sai bug thì sai thuốc.
- Kiểu hỏng tái hiện được qua nhiều lần chạy (hoặc, với bug không tất định, ở tỉ lệ đủ cao để chẩn đoán).
- Đã bắt được triệu chứng chính xác (thông báo lỗi, output sai, thời gian chậm) để các pha sau kiểm chứng thuốc sửa có trị đúng triệu chứng đó không.

**Thu hẹp (minimise):** có ca đỏ rồi, cắt ca tái hiện xuống *kịch bản nhỏ nhất vẫn còn đỏ*. Cắt đầu vào, nơi gọi, cấu hình, dữ liệu, bước — mỗi lần cắt một thứ, chạy lại vòng sau mỗi lần cắt, chỉ giữ những gì còn chịu lực cho kiểu hỏng. Lý do đáng làm: ca tối thiểu thu hẹp không gian giả thuyết ở Pha 3 và trở thành test hồi quy sạch ở Pha 5. Pha này xong khi *mọi phần tử còn lại đều chịu lực*: bỏ bất kỳ phần tử nào là vòng chuyển xanh. Chưa tái hiện *và* thu hẹp xong thì chưa sang pha sau.

## Pha 3 — Giả thuyết phải bác bỏ được

Sinh **3–5 giả thuyết đã xếp hạng** trước khi kiểm bất kỳ giả thuyết nào. Sinh một giả thuyết duy nhất sẽ neo vào ý tưởng nghe hợp lý đầu tiên.

Mỗi giả thuyết phải **bác bỏ được** (falsifiable — nói rõ quan sát nào sẽ giết nó), bằng cách nêu dự đoán của nó:

> Mẫu: "Nếu <X> là nguyên nhân, thì <thay đổi Y> sẽ làm bug biến mất / <thay đổi Z> sẽ làm bug nặng hơn."

Không nêu được dự đoán thì giả thuyết chỉ là cảm giác: loại bỏ hoặc mài sắc lại.

**Trình danh sách đã xếp hạng cho người dùng trước khi kiểm.** Họ thường có kiến thức miền làm thứ hạng đổi ngay lập tức ("vừa triển khai thay đổi ở mục 3 xong"), hoặc biết những giả thuyết đã loại trừ rồi. Đây là điểm kiểm rẻ mà tiết kiệm nhiều thời gian. Đừng chặn việc ở đây: người dùng vắng mặt thì cứ đi theo thứ hạng của mình.

## Pha 4 — Đo đạc

Mỗi phép dò phải ánh xạ tới một dự đoán cụ thể của Pha 3. **Thay một biến mỗi lần.**

Thứ tự ưu tiên công cụ:

1. **Debugger / kiểm tra REPL** nếu môi trường hỗ trợ — một điểm dừng thắng mười dòng log.
2. **Log có chủ đích** tại các biên phân biệt được các giả thuyết.
3. Không bao giờ "log tất cả rồi grep".

**Gắn tiền tố duy nhất cho mọi log gỡ lỗi**, ví dụ `[DEBUG-a4f2]`. Khâu dọn dẹp cuối vòng sẽ là một lần grep duy nhất. Log không gắn tiền tố thì sống sót; log có gắn tiền tố thì chết đúng hẹn.

**Nhánh hiệu năng:** với hồi quy hiệu năng, log thường là công cụ sai. Thay vào đó: lập một phép đo nền (harness đo thời gian, profiler, kế hoạch truy vấn), rồi chia đôi theo mốc. Đo trước, sửa sau.

## Pha 5 — Sửa và test hồi quy

Viết test hồi quy **trước** khi sửa, nhưng chỉ khi tồn tại một **seam đúng**.

Seam đúng là seam mà test vận động đúng *mẫu bug thật* như nó xảy ra tại nơi gọi. Nếu seam duy nhất có sẵn quá nông (test một nơi gọi trong khi bug cần nhiều nơi gọi; unit test không dựng lại được chuỗi đã kích hoạt bug), test hồi quy ở đó chỉ cho sự tự tin giả.

**Nếu không tồn tại seam đúng, đó tự nó là phát hiện.** Ghi lại. Kiến trúc của codebase đang ngăn bug này bị khoá chết. Gắn cờ cho pha sau.

Nếu có seam đúng:

1. Biến ca tái hiện đã thu hẹp thành một test đang trượt tại seam đó.
2. Xem nó trượt. Nếu đã ép nó đỏ bằng cách đột biến code hoặc dữ liệu mẫu, diff với một bản sạch để chứng minh đột biến đã hạ cánh trước khi tin nó.
3. Áp thuốc sửa.
4. Xem nó đạt.
5. Chạy lại vòng phản hồi Pha 1 trên kịch bản gốc (chưa thu hẹp).

## Pha 6 — Dọn dẹp

Bắt buộc trước khi tuyên bố xong:

- Ca tái hiện gốc không còn tái hiện (chạy lại vòng Pha 1).
- Test hồi quy đạt (hoặc việc không có seam đúng đã được ghi lại).
- Toàn bộ đo đạc `[DEBUG-...]` đã gỡ (grep theo tiền tố).
- Các bản mẫu tạm đã xoá (hoặc chuyển vào một vị trí gỡ lỗi được đánh dấu rõ).
- Giả thuyết hoá ra đúng được nêu trong thông điệp commit / PR, để người gỡ lỗi sau học được.

## Kỹ thuật hỗ trợ theo pha (trong `references/`)

Khung 6 pha ở trên là luật chạy; ba kỹ thuật dưới đây là đồ nghề cắm vào đúng pha của chúng — đọc file tương ứng khi tới pha đó, đừng nạp cả ba từ đầu:

- **Truy vết nguyên nhân gốc** (`references/truy-vet-nguyen-nhan-goc.md`) — **Pha 3 và Pha 4.** Đi ngược chuỗi lời gọi từ điểm nổ về điểm kích hoạt đầu tiên để giả thuyết ở Pha 3 có căn cứ, và gắn stack trace trước thao tác nguy hiểm khi Pha 4 không truy ngược bằng đọc code được. Kèm script `references/find-polluter.sh` cho trường hợp không biết test nào gây ô nhiễm trạng thái (phục vụ thu hẹp ở Pha 2 — đọc ghi chú ở đầu file script trước khi chạy, vì chạy nó là chạy test suite của dự án đích).
- **Kiểm chứng nhiều lớp** (`references/kiem-chung-nhieu-lop.md`) — **Pha 5.** Sau khi sửa tại nguyên nhân gốc, đặt kiểm tra ở mọi lớp dữ liệu đi qua (cửa vào, logic nghiệp vụ, chốt chặn môi trường, đo đạc thường trực) để bug không thể quay lại về mặt cấu trúc. Thứ tự bắt buộc: sửa tại gốc trước, bịt lớp sau.
- **Chờ theo điều kiện** (`references/cho-theo-dieu-kien.md`) — **Pha 1 và Pha 5.** Thay mọi `sleep`/độ trễ đoán mò trong vòng phản hồi và trong test hồi quy bằng phép chờ đúng điều kiện cần, có timeout rõ ràng — điều kiện để vòng Pha 1 tất định và test hồi quy không tự thành test chập chờn mới.

## Kiểm chứng & giới hạn

- Vòng chẩn đoán thành công khi: nguyên nhân gốc được nêu thành một câu kiểm chứng được, thuốc sửa làm ca gốc hết đỏ, và có test hồi quy (hoặc ghi nhận thiếu seam) để bug không quay lại lặng lẽ.
- Skill này không hứa tìm ra mọi bug: bug phụ thuộc môi trường không truy cập được, hoặc phần cứng/robot thật không có mặt (ví dụ lệnh trạm của ECOVACS rebuild chưa kiểm được trên robot thật), thì đầu ra đúng của vòng là danh sách đã thử + thứ cần xin người dùng, không phải một giả thuyết ăn may.
- Chi phí của vòng tỉ lệ với Pha 1: bug càng khó tái hiện, Pha 1 càng đắt — và càng không được phép bỏ qua, vì mọi pha sau đều vô nghĩa nếu tín hiệu đỏ không đáng tin.

## Điểm agent hay đoán sai

- Nhảy thẳng vào đọc code và nêu giả thuyết khi chưa có vòng phản hồi đỏ được — đây là kiểu hỏng trung tâm mà skill này cấm; chưa qua cổng Pha 1 thì chưa có Pha 2.
- Dựng một vòng chỉ "chạy không lỗi" rồi coi là tái hiện — vòng phải khẳng định đúng triệu chứng người dùng mô tả và bắt được đúng bug này, sai bug là sai thuốc.
- Chỉ sinh một giả thuyết rồi kiểm ngay — neo vào ý đầu tiên nghe hợp lý; phải sinh 3–5 giả thuyết bác bỏ được, xếp hạng, rồi mới kiểm.
- Rải log khắp nơi không gắn tiền tố — đo đạc phải ánh xạ từng dự đoán, thay một biến mỗi lần, và log gỡ lỗi phải mang tiền tố duy nhất để dọn bằng một lần grep.
- Ép viết test hồi quy ở một seam quá nông để "có test cho đủ thủ tục" — seam sai cho tự tin giả; không có seam đúng thì ghi nhận đó là phát hiện về kiến trúc, đừng bịa test.
- Trưng output/log gỡ lỗi nguyên trạng — mọi secret phải được che thành `<REDACTED>` trước khi trưng, kể cả trong header và vật phẩm bắt được.
- Tuyên bố xong khi chưa chạy lại ca gốc và chưa dọn đo đạc tạm — Pha 6 là bắt buộc, không phải phần trang trí.
- Sửa ngay tại điểm nổ (dòng code ném lỗi, tầng cuối của chuỗi gọi) rồi coi là xong — điểm nổ là nơi lỗi lộ, hiếm khi là nơi lỗi sinh; phải truy vết về điểm kích hoạt đầu tiên theo `references/truy-vet-nguyen-nhan-goc.md` trước khi chốt thuốc sửa.
- Để `sleep`/độ trễ cố định đoán mò trong vòng phản hồi hoặc test hồi quy vì "chạy trên máy này vẫn qua" — đó là điều kiện đua tự tạo; phải chờ theo điều kiện theo `references/cho-theo-dieu-kien.md`, trừ ngoại lệ hành vi-theo-thời-gian có ghi chú tại chỗ.
- Đặt một điểm kiểm tra dữ liệu duy nhất sau khi sửa bug dữ liệu hỏng rồi tuyên bố bug không quay lại được — một lớp bị vòng qua bởi đường gọi khác hoặc mock; phải kiểm chứng nhiều lớp và thử xuyên từng lớp theo `references/kiem-chung-nhieu-lop.md`.
