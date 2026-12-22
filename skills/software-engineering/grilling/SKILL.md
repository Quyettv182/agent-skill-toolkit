---
name: "grilling"
description: "Phỏng vấn truy vấn người dùng trước khi làm để gỡ hết các quyết định còn mơ hồ trong một kế hoạch, bản đặc tả hoặc ý tưởng: đi theo cây thiết kế, mỗi vòng chỉ hỏi những quyết định đã đủ tiền đề kèm đáp án gợi ý, việc tra sự thật giao cho agent phụ còn quyết định để người dùng chốt; có hai chế độ — không lưu vết, hoặc lưu vết vào sổ thuật ngữ và bản ghi quyết định qua skill domain-modeling. Dùng khi sắp bắt đầu xây dựng, sắp viết phiếu điều phối, hoặc sắp chốt đặc tả mà còn nhiều điểm chưa rõ hình"
---
# Phỏng vấn truy vấn trước khi làm (grilling)

> **Credits:** mattpocock/skills — `grilling` + `grill-me` + `grill-with-docs` · MIT

Trước khi bắt tay làm một việc lớn, phần nguy hiểm nhất không phải phần khó — mà là phần *chưa ai quyết* nhưng ai cũng tưởng đã rõ. Skill này là một nghi thức phỏng vấn có kỷ luật để lôi hết những quyết định chưa chốt đó ra ánh sáng *trước khi* viết đặc tả, viết phiếu hay bắt đầu xây dựng: agent hỏi dồn theo một thứ tự có logic, người dùng chỉ việc trả lời, và phiên chỉ kết thúc khi không còn quyết định nào bị bỏ mặc trong im lặng.

## Hai khái niệm lõi (giải thích bằng lời thường)

- **Cây thiết kế (design tree):** mọi kế hoạch đều là một cây quyết định. Quyết định gốc (ví dụ "hub nhận file đầu vào dạng nào") kéo theo các quyết định con ("vậy kiểm tra lỗi file ở đâu", "giới hạn dung lượng bao nhiêu"), và mỗi quyết định con lại kéo theo con của nó. Hỏi lan man là hỏi lá trước khi chốt cành; skill này bắt agent vẽ cây ra và đi theo cây.
- **Frontier (tuyến đầu):** tại bất kỳ thời điểm nào, chỉ một số quyết định là *hỏi được ngay* — những quyết định mà mọi tiền đề của chúng đã được chốt xong. Quyết định còn chờ một quyết định khác chưa trả lời thì chưa thuộc frontier, hỏi sớm chỉ nhận được câu trả lời đoán mò. Mỗi vòng phỏng vấn chỉ hỏi đúng frontier hiện tại; trả lời xong một vòng, frontier tự mở rộng ra vòng tiếp theo.

## Khi nào dùng, khi nào không

Dùng khi:

- Sắp bắt đầu xây dựng một thứ có nhiều quyết định kỹ thuật chưa chốt nằm dưới các điểm đã chốt ở tầng cao — điển hình là chuẩn bị build một sản phẩm phần mềm lớn: PRD đã chốt các điểm quyết định ở tầng cao, nhưng dưới mỗi điểm còn hàng loạt quyết định nhỏ (hình dạng dữ liệu, xử lý lỗi, giới hạn) chưa ai đụng tới.
- Sắp viết phiếu giao việc cho tuyến điều phối (`coding-agent-orchestrator`): phiếu mơ hồ sinh ra vòng sửa; phỏng vấn trước để phiếu có đủ phạm vi, phạm vi cấm và tiêu chí nghiệm thu.
- Sắp chốt một bản đặc tả (spec) hoặc một quyết định sản phẩm lớn, và người dùng nói kiểu "làm X đi" mà hình dạng của X chưa rõ.
- Người dùng chủ động yêu cầu "grill", "hỏi truy vấn", "phỏng vấn tôi về việc này".

Không dùng khi: việc đã rõ phạm vi và chỉ còn khâu thực thi; việc nhỏ dưới ngưỡng tự làm của điều phối; hoặc khi cần *tổng hợp lại* một cuộc thảo luận đã xong thành tài liệu — đó là việc của `to-prd`, chiều thời gian ngược với skill này (skill đó nhìn về quá khứ, skill này nhìn về tương lai). Cũng không dùng để kiểm chứng một đầu ra đã tồn tại — đó là `santa-method`.

## Hai chế độ

Bản gốc có ba skill rời; bản nhà gộp thành một skill với hai chế độ, chọn lúc bắt đầu phiên và nói rõ cho người dùng:

- **Chế độ không lưu vết** (từ `grill-me`): phỏng vấn thuần, không ghi file nào. Hợp với việc một lần, quyết định nhỏ, hoặc khi người dùng chỉ muốn mài sắc suy nghĩ. Kết quả sống trong cuộc hội thoại và trong đầu ra cuối cùng (spec, phiếu) mà thôi.
- **Chế độ lưu vết** (từ `grill-with-docs`): vừa phỏng vấn vừa ghi lại những gì được chốt vào hồ sơ của dự án theo kỷ luật của skill `domain-modeling`: thuật ngữ được mài sắc thì cập nhật vào GLOSSARY (sổ thuật ngữ của dự án) ngay tại chỗ, quyết định đủ ba tiêu chí thì mở ADR (bản ghi quyết định kiến trúc). Hợp với dự án dài hơi có nhiều phiên làm việc — một sản phẩm đang build qua nhiều đợt là trường hợp điển hình, vì vốn quyết định của nó cần sống lâu hơn một cuộc trò chuyện.

Mặc định khi người dùng không nói: dự án đã có thư mục tài liệu riêng và dự kiến nhiều phiên thì đề xuất chế độ lưu vết; còn lại dùng không lưu vết. Đừng tự ghi file khi đang ở chế độ không lưu vết.

## Khung & phương pháp

**Phân chia lao động cứng:** việc tra *sự thật* là việc của agent, việc ra *quyết định* là việc của người dùng. Nếu một câu hỏi ở frontier cần một sự thật từ môi trường (file hiện có ghi gì, thư viện nào hỗ trợ gì, bản ghi cũ đã chốt gì), agent tự đi tra — giao cho một agent phụ với ngữ cảnh mới để không làm loãng phiên phỏng vấn — chứ không bao giờ hỏi người dùng thứ mình tự tra được. Việc tra cứu đang chạy được tính là một tiền đề chưa chốt: chỉ các câu hỏi phụ thuộc vào nó mới phải chờ, phần còn lại của frontier vẫn hỏi ngay trong vòng này.

**Định dạng một vòng hỏi:** hỏi *toàn bộ* frontier trong một vòng, đánh số từng câu, mỗi câu kèm đáp án gợi ý của agent. Soạn câu hỏi sao cho trả lời "đồng ý" nghĩa là chấp nhận đáp án gợi ý — người dùng lướt nhanh qua các câu dễ và chỉ dừng ở câu họ muốn sửa.

```text
❓ Q1 - <tiêu đề câu hỏi>: <nội dung câu hỏi, có thể nhiều đoạn, kèm các lựa chọn nếu có>

➡️ <đáp án gợi ý của agent, kèm lý do ngắn>

---

❓ Q2 - <tiêu đề câu hỏi>: <...>

➡️ <đáp án gợi ý>
```

**Tính lại frontier sau mỗi vòng:** câu trả lời của người dùng làm thay đổi cây — quyết định vừa chốt mở khoá các quyết định con từng bị chặn, và đôi khi đẻ ra nhánh mới không ai thấy trước. Trước vòng hỏi tiếp theo, agent phải tính lại frontier từ cây hiện tại, không hỏi theo danh sách chuẩn bị sẵn từ đầu phiên.

**Điều kiện dừng:** phiên xong khi frontier rỗng — mọi nhánh của cây đã được thăm, không còn quyết định nào bị giả định ngầm. Khi đó agent tóm tắt lại toàn bộ các quyết định đã chốt (và, ở chế độ lưu vết, những gì đã ghi vào GLOSSARY/ADR), rồi *chờ người dùng xác nhận đã đạt hiểu biết chung* mới chuyển sang hành động. Không tự ý bắt đầu build hay viết phiếu ngay trong đà của phiên phỏng vấn.

## Đoạn chốt phiên: phương án → định cỡ → spec viết → tự rà → cổng duyệt

_(Thích nghi 2026-11-27 từ trình tự chốt của `brainstorming` trong superpowers — xem dấu nguồn. Đã gỡ toàn bộ phần phụ trợ trực quan và quy ước đường dẫn của bản gốc; nơi lưu spec theo quy ước tài liệu của chính dự án.)_

Phỏng vấn xong (frontier rỗng, người dùng đã xác nhận hiểu biết chung) mới là hết nửa việc: các quyết định đã chốt bằng miệng vẫn phải thành một **bản spec viết mà một người xây giỏi có thể lập kế hoạch từ đó mà không cần hỏi lại**. Đoạn chốt chạy đúng thứ tự sau, không nhảy bước:

1. **Trình các phương án.** Trước khi viết bất cứ thứ gì, dành một tin nhắn riêng trình 2–3 phương án xây thật: mỗi phương án phác đủ cụ thể để hình dung được, kèm đánh đổi của nó, và loại thẳng các phương án yếu (đi ngược lý do làm việc này, hoặc bị trạng thái hiện tại của dự án loại trừ). Đề xuất một phương án và nói rõ vì sao. Nếu thực tế chỉ có một đường hợp lý, nói thẳng điều đó trong chính tin nhắn này kèm lý do các đường khác không hợp — đừng bịa phương án thứ hai cho đủ số.
2. **Định cỡ việc.** Nói bằng lời thường việc này to cỡ nào, người dùng có quyền đổi cỡ:
   - *Thay đổi nhỏ:* spec ngắn — những gì đã bàn, viết xuống, mỗi mục một hai dòng.
   - *Dự án:* spec đầy đủ theo bước 3.
   Cả hai cỡ đều có mục **Phương án**: các phương án đã xét, đánh đổi từng cái, phương án được chọn và vì sao — người dùng chọn trong hội thoại, trước khi spec được viết. Nếu việc phình ra giữa chừng, dừng, nói rõ và nâng cỡ. Nếu hoá ra đây là nhiều dự án độc lập, thống nhất thứ tự và phỏng vấn từng dự án một.
3. **Viết spec.** Một tài liệu thuần chữ, đủ cho người xây lập kế hoạch mà không quay lại hỏi: ý định và lý do; mục tiêu, phi mục tiêu, phản mục tiêu (kết quả nào thì dù "đúng yêu cầu" vẫn tính là hỏng); ràng buộc; mục Phương án ở bước 2; các quyết định về *cách làm* đúng như đã chốt — quyết định nào là của agent tự đưa ra thì ghi là quyết định của agent, không ghi như thể người dùng đã đồng ý; và phần để mở cho người xây tự quyết. Nơi lưu: theo quy ước tài liệu của dự án (gói tài liệu của goal, thư mục spec của dự án) — nêu rõ đường dẫn khi giao.
4. **Tự rà spec, rồi builder check.** Trước hết tự rà: spec có mâu thuẫn nội bộ không, có quyết định nào đã chốt trong phiên mà chưa vào giấy không, cỡ spec có khớp cỡ việc không. Với spec cỡ dự án, thêm một lượt **builder check** (rà bằng mắt người xây): phóng một subagent ngữ cảnh tươi với mẫu prompt ở `references/builder-check-prompt.md` — nó đóng vai người phải xây theo spec và chỉ được hỏi những chỗ đoán sai thì hậu quả đáng kể. Báo trước cho người dùng là sẽ có một người rà độc lập đọc spec trước, và agent có thể quay lại đúng một vòng câu hỏi. Phân câu hỏi nó trả về thành ba đống:
   - *Đã có đáp án* trong hội thoại hoặc trong dự án: tự bổ sung đáp án vào spec.
   - *Nhỏ:* người xây giỏi tự quyết được mà không đổi thứ được xây: agent tự quyết, ghi vào spec là quyết định của agent.
   - *Của người dùng:* chỉ người dùng trả lời được và đáp án đổi thứ được xây: mang đúng đống này hỏi trong **một tin nhắn**, quan trọng nhất trước.
   Cập nhật spec theo các trả lời, rồi mới giao, kèm danh sách ngắn các quyết định agent đã tự đưa để người dùng rà soát trong lúc đọc. Builder check chỉ sinh đúng một vòng hỏi như vậy. Spec cỡ thay đổi nhỏ bỏ qua builder check, đi thẳng từ tự rà tới cổng duyệt.
5. **Cổng duyệt — cứng.** Chưa có duyệt của người dùng trên bản spec (ngắn hay đầy đủ) thì **chưa xây gì cả**: "xây" gồm viết code sản phẩm, dựng khung dự án, cài phụ thuộc, và cả viết phiếu giao việc theo spec đó. Đọc và khám phá thì luôn được phép. Hai ngoại lệ duy nhất: người dùng đã chủ động bỏ qua vòng phỏng vấn (khi đó cổng cũng bỏ theo — đó là quyết định của họ, không phải của agent), và bản dựng thử (spike) đã được người dùng duyệt riêng — nó giữ nhãn đồ thử, và việc giữ lại sản phẩm của nó là một yêu cầu mới phải qua lại cổng này.

Sau cổng duyệt, đầu ra tiếp theo là việc của các skill khác (tách phiếu qua `coding-agent-orchestrator`, hoặc tổng hợp PRD qua `to-prd`) — đoạn chốt này không tự chứa chúng.

## Quy trình

1. **Nêu việc và chọn chế độ.** Xác nhận đối tượng phỏng vấn (kế hoạch, spec, ý tưởng nào) và chế độ lưu vết hay không.
2. **Dựng cây nháp.** Từ những gì đã biết (tài liệu dự án, hội thoại trước), phác cây quyết định: quyết định gốc, các nhánh con thấy được. Đây là bản đồ làm việc, sẽ sửa liên tục — không trình nó như kết quả.
3. **Vòng hỏi.** Tính frontier, hỏi cả frontier theo định dạng trên, chờ trả lời. Câu nào cần sự thật thì phóng agent phụ tra cứu song song, đánh dấu câu phụ thuộc là đang chờ.
4. **Ghi vết (nếu ở chế độ lưu vết).** Ngay khi một thuật ngữ hay quyết định được chốt trong vòng, cập nhật GLOSSARY/ADR theo `domain-modeling` — ghi tại chỗ, không dồn cuối phiên.
5. **Lặp lại** bước 3–4 cho tới khi frontier rỗng.
6. **Chốt phiên.** Tóm tắt các quyết định đã chốt, các điểm người dùng cố ý để mở (nếu có, ghi rõ là để mở có chủ đích). Người dùng xác nhận đã đạt hiểu biết chung xong thì chạy **đoạn chốt phiên** ở mục ngay trên (phương án → định cỡ → viết spec → tự rà/builder check → cổng duyệt) — spec chưa qua cổng duyệt của người dùng thì chưa tách phiếu, chưa bắt đầu làm.

## Kiểm chứng & giới hạn

- Phiên phỏng vấn tốt được đo bằng: sau phiên, khi bắt tay làm, còn bao nhiêu lần phải quay lại hỏi "ý anh là thế nào". Con số đó càng gần 0 càng tốt; nếu vẫn nhiều, cây dựng chưa đúng chỗ mơ hồ thật.
- Skill này gỡ *quyết định*, không gỡ *sự thật chưa biết*: nếu một nhánh của cây phụ thuộc vào thực nghiệm (ví dụ hành vi thật của một seam khi chạy thử), ghi nó là điểm chờ thực nghiệm chứ không ép người dùng quyết thay cho dữ kiện.
- Frontier rỗng là điều kiện cần, chưa phải đủ: người dùng vẫn có thể đổi ý sau phiên. Giá trị của phiên là biến các giả định ngầm thành quyết định có ghi lại (nhất là ở chế độ lưu vết), không phải khoá cứng tương lai.
- Đáp án gợi ý của agent là để tăng tốc, không phải để dẫn dụ: câu nào agent không có cơ sở gợi ý thì nói thẳng "câu này tôi không có gợi ý tốt" thay vì bịa một đáp án nghe hợp lý.

## Điểm agent hay đoán sai

- Hỏi dồn một danh sách dài câu hỏi không liên quan theo kiểu bảng khảo sát — sai hẳn phương pháp: chỉ hỏi frontier, câu còn chờ tiền đề thì để vòng sau, dù nó quan trọng đến đâu.
- Hỏi người dùng những sự thật tự tra được (file ghi gì, thư viện hỗ trợ gì) — việc tra cứu là của agent và agent phụ; hỏi thế là đẩy việc của mình sang người dùng.
- Trả lời hộ người dùng bằng đáp án gợi ý khi họ im lặng hoặc trả lời cho qua — đáp án gợi ý chưa được xác nhận thì vẫn là quyết định chưa chốt, frontier chưa rỗng.
- Kết thúc phiên khi cây còn nhánh chưa thăm vì "chắc phần đó hiển nhiên" — phần "hiển nhiên" chưa nói ra chính là thứ skill này sinh ra để bắt.
- Vừa phỏng vấn vừa lén bắt đầu triển khai (viết code, tạo file đầu ra) trước khi người dùng xác nhận hiểu biết chung — phiên phỏng vấn kết thúc bằng xác nhận, không bằng hành động tự phát.
- Ở chế độ lưu vết mà dồn mọi ghi chép xuống cuối phiên — GLOSSARY/ADR phải cập nhật tại chỗ khi quyết định được chốt, dồn cuối là mất vết.
- Phỏng vấn xong là lao vào làm hoặc tách phiếu ngay, bỏ qua đoạn chốt — quyết định chốt bằng miệng chưa phải spec; phải qua trình phương án, định cỡ, viết spec, tự rà (cỡ dự án thì thêm builder check) và cổng duyệt của người dùng theo mục "Đoạn chốt phiên".
- Giao spec cỡ dự án mà chưa qua builder check, hoặc mang toàn bộ câu hỏi của builder check ra hỏi người dùng — chỉ đống "của người dùng" mới được hỏi, trong đúng một tin nhắn; hai đống còn lại agent tự xử và ghi lại.
- Viết spec rồi ghi các quyết định tự đưa của agent như thể người dùng đã chốt — quyết định của ai phải ghi đúng tên người đó, kèm danh sách các quyết định tự đưa khi giao spec.
