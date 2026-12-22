---
name: "wayfinder"
description: "Lập và đi qua một bản đồ phiếu quyết định trên GitHub Issues cho một nỗ lực lớn hơn một phiên làm việc: một issue bản đồ làm mục lục, mỗi issue con là một quyết định cần giải (không phải lát việc thực thi), giải tối đa một phiếu mỗi phiên cho tới khi đường tới đích rõ hết. Chỉ chạy khi người dùng gọi đích danh, và chỉ khi quy ước tracker đã chốt trước (với nhà này tracker là GitHub Issues của repo dự án). Không áp cho nỗ lực mà sương mù đã tan và spec đã chốt, như một dự án đã chốt spec đợt này; dành cho nỗ lực lớn tiếp theo chưa rõ đường đi."
---
# wayfinder — Bản đồ phiếu quyết định cho nỗ lực lớn hơn một phiên

> **Credits:** mattpocock/skills — wayfinder · MIT

Một ý tưởng lớn vừa tới, lớn hơn một phiên làm việc có thể ôm hết, và đường từ đây tới đích còn mờ. Skill này không lao vào đích; nó *tìm đường*: vẽ đường đi thành một bản đồ chung gồm các **phiếu quyết định** — mỗi phiếu là một câu hỏi mà đáp án của nó là một quyết định, không phải một lát việc để thực thi — rồi giải từng phiếu một cho tới khi đường rõ hết và không còn gì phải quyết trước khi bắt tay làm thật.

**Tính chất gọi:** skill chỉ-người-gọi. Chỉ chạy khi người dùng gọi đích danh; không tự kích hoạt.

## Khi nào dùng (When to Use)

- Người dùng gọi đích danh skill này cho một nỗ lực lớn hơn một phiên làm việc, cần lập và đi qua một bản đồ phiếu quyết định (GitHub Issues): một issue bản đồ làm mục lục, mỗi issue con là một quyết định cần giải.
- Chỉ chạy khi quy ước tracker đã chốt trước; giải tối đa một phiếu mỗi phiên cho tới khi đường tới đích rõ hết.


## Điều kiện cứng — đọc trước khi làm bất cứ thứ gì

Bốn điều kiện này là một phần của skill, không phải lời khuyên:

1. **Chỉ dùng khi quy ước tracker đã chốt trước.** Với nhà này, tracker là **GitHub Issues của repo dự án** — bản đồ là một issue trên repo đó, phiếu là các issue con của nó, nhãn dùng tiền tố `wayfinder:`. Chưa chốt được repo nào, nhãn nào, dạng issue bản đồ nào thì dừng và chốt các thứ đó với người dùng trước; không lập bản đồ lơ lửng không tracker.
2. **Không phụ thuộc và không cài `setup-matt-pocock-skills`.** Skill cấu hình tiền đề của repo gốc không được thích nghi, không được cài, không được tham chiếu như một bước chuẩn bị. Quy ước tracker của nhà nằm ngay trong skill này (mục trên) là đủ.
3. **Không áp ngược vào nỗ lực mà sương mù đã tan.** Nếu đường đi đã rõ — spec đã chốt, phiếu việc đã tách — thì đi thẳng đường spec → phiếu → điều phối như bình thường, wayfinder không thêm giá trị gì. Ví dụ cụ thể: một dự án hub công cụ đã chốt xong toàn bộ spec (PRD và các điểm quyết định đã đóng, phiếu việc đã tách hết) thì *không* dùng wayfinder cho nó; skill này dành cho nỗ lực lớn **tiếp theo** mà đường đi còn chưa nhìn rõ.
4. **Mỗi phiếu quyết định phải có đủ bốn phần:** câu hỏi, bối cảnh, các phương án đang thấy, và một chỗ ghi quyết định kèm lý do khi đóng (mẫu phiếu ở mục dưới). Phiếu thiếu bối cảnh hoặc thiếu phương án thì chưa phải phiếu — bổ sung trước khi nó được coi là nằm trên tuyến đầu.

## Các khái niệm, nói bằng lời thường

- **Đích đến** (destination): thứ mà cuối bản đồ phải tới được — một bản spec để bàn giao, một quyết định để khoá trước khi lập kế hoạch, hay một thay đổi cụ thể tại chỗ. Đích đến cố định phạm vi của toàn bộ nỗ lực, nên nó được chốt đầu tiên, trước mọi phiếu.
- **Bản đồ** (map): một issue duy nhất trên GitHub của repo dự án, gắn nhãn `wayfinder:map`. Nó là *mục lục*, không phải kho chứa: nó liệt kê các quyết định đã giải và trỏ tới phiếu giữ chi tiết; một quyết định chỉ sống ở đúng một nơi — phiếu của nó. Bản đồ không bao giờ kể lại nội dung phiếu, chỉ tóm một dòng rồi dẫn link.
- **Phiếu quyết định** (ticket): một issue con của bản đồ. Mỗi phiếu cỡ vừa một phiên làm việc của agent. Phiếu *mở* không được liệt kê trong thân bản đồ — chúng là các issue con đang mở, tìm bằng truy vấn.
- **Tuyến đầu** (frontier): tập hợp các phiếu đang mở, không bị phiếu nào khác chặn, và chưa ai nhận. Đây là mép của phần đường đã nhìn rõ — chỉ phiếu ở tuyến đầu mới lấy làm được ngay.
- **Chặn** (blocking): quan hệ phụ thuộc giữa các phiếu. Dùng quan hệ phụ thuộc gốc của GitHub Issues (mối quan hệ "blocked by" giữa các issue) để tuyến đầu tự hiện ra trong giao diện của GitHub; chỉ khi không dùng được quan hệ gốc mới ghi quy ước chặn trong thân phiếu. Một phiếu hết bị chặn khi mọi phiếu chặn nó đã đóng.
- **Nhận phiếu** (claim): gán phiếu cho người đang lái bản đồ, làm *trước tiên*, trước mọi việc khác, để các phiên chạy song song bỏ qua nó. Phiếu mở mà chưa ai được gán là phiếu chưa ai nhận.
- **Sương mù chiến tranh** (fog of war): phần đường chưa nhìn rõ — những quyết định và cuộc điều tra biết là sẽ tới nhưng chưa nêu thành câu hỏi sắc nét được, vì chúng treo trên các câu hỏi còn đang mở. Giải một phiếu thì sương mù phía trước nó tan đi một đoạn.

**Gọi bằng tên, không gọi bằng số.** Mọi bản đồ và phiếu đều có tên: tiêu đề issue của chúng. Trong mọi thứ người đọc nhìn thấy (lời kể, mục Decisions so far của bản đồ), gọi chúng bằng tên — tên bọc link tới issue. Một bức tường toàn `#42, #43, #44` là không đọc được.

## Lập kế hoạch, không thực thi

Mặc định của skill này là *lập kế hoạch*: mỗi phiếu giải một quyết định, và bản đồ hoàn thành khi đường đã rõ, không còn gì phải quyết trước khi ai đó bắt tay làm. Cảm giác muốn "làm luôn cho xong" thường là tín hiệu đã đi tới mép bản đồ và đến lúc bàn giao. Một nỗ lực có thể ghi đè mặc định này trong mục Notes của bản đồ (mang cả khâu thực thi vào bản đồ), nhưng không ghi thì chỉ sinh quyết định, không sinh sản phẩm.

## Thân bản đồ

Toàn cảnh ở độ phân giải thấp, nạp một lần mỗi phiên. Các phiếu đang mở không liệt kê ở đây.

```markdown
## Destination

<đạt cuối bản đồ trông như thế nào: spec, quyết định hay thay đổi mà nỗ lực này
đang tìm đường tới. Một hai dòng; mọi phiên đều định hướng theo nó trước khi chọn phiếu.>

## Notes

<lĩnh vực; các skill mọi phiên nên tham khảo; sở thích đứng riêng cho nỗ lực này>

## Decisions so far

<!-- mục lục: mỗi phiếu đã đóng một dòng, đủ để phán đoán liên quan, link dẫn tới chi tiết -->

- [<tên phiếu đã đóng>](link): <tóm tắt đáp án một dòng>

## Not yet specified

<!-- sương mù trong phạm vi: chưa nêu thành phiếu được; sẽ tốt nghiệp khi tuyến đầu tiến lên -->

## Out of scope

<!-- việc đã consciously loại khỏi nỗ lực này; đã đóng, không bao giờ tốt nghiệp -->
```

## Mẫu phiếu quyết định

```markdown
## Câu hỏi

<quyết định hoặc cuộc điều tra mà phiếu này giải>

## Bối cảnh

<vì sao câu hỏi này tồn tại, nó treo trên quyết định nào đã giải, ràng buộc nào đang áp>

## Các phương án đang thấy

<phương án A / B / C kèm đánh đổi đã biết; chưa thấy phương án nào thì ghi rõ
"chưa thấy, một phần việc của phiếu là tìm phương án">

## Quyết định

<!-- chỉ điền khi đóng phiếu: quyết định đã chốt + lý do, một vài dòng.
Đáp án đầy đủ nằm ở bình luận kết luận trên issue; mục này trên thân phiếu
là bản ghi rút gọn để người mở phiếu thấy ngay. -->
```

Mỗi phiếu mang đúng một nhãn loại: `wayfinder:research`, `wayfinder:prototype`, `wayfinder:grilling` hoặc `wayfinder:task`, cộng nhãn của bản đồ là `wayfinder:map`. Nhãn `wayfinder:` là nhãn duy nhất bản đồ và các phiếu mang — không gắn thêm nhãn phân loại việc thực thi kiểu "ready-for-agent", vì chúng là quyết định, không phải việc triển khai. Loại phiếu đọc ở *nhãn*, không suy từ thân phiếu (thân phiếu không tự khai loại).

## Bốn loại phiếu

Mỗi phiếu thuộc một trong hai chế độ: **HITL** (human in the loop — làm *cùng* người dùng, người dùng tự nói phần của mình) hoặc **AFK** (agent tự lái một mình). Phiếu HITL chỉ giải được qua trao đổi trực tiếp đó; agent không bao giờ đóng vai thay phần của người dùng — một agent tự hỏi tự trả lời trong phiếu grilling là đã phá vỡ loại phiếu.

- **Research** (AFK — agent tự làm): đọc tài liệu, API bên thứ ba, hoặc nguồn tri thức ngoài thư mục làm việc để lấy một sự thật mà một quyết định đang chờ. Giải bằng agent phụ ngữ cảnh mới chạy skill `research`. Dùng khi tri thức cần thiết nằm ngoài repo hiện tại.
- **Prototype** (HITL): nâng độ nét của cuộc bàn bằng một vật cụ thể rẻ và thô để phản ứng vào — dàn ý, bản nháp, đoạn code/logic mẫu — dùng skill `prototype` của nhà nếu có, hoặc làm trực tiếp. Vật mẫu được *link* từ phiếu, không dán vào phiếu. Dùng khi câu hỏi cốt lõi là "nó nên trông thế nào / hành xử thế nào".
- **Grilling** (HITL): hội thoại truy vấn. Loại mặc định. Chạy skill `grilling` để đi cây quyết định, và `domain-modeling` để cập nhật GLOSSARY/ADR khi quyết định kết tinh.
- **Task** (HITL hoặc AFK): việc tay chân phải xong *trước khi* một quyết định được đưa ra — không có gì để quyết, để mẫu hoá hay để nghiên cứu, nhưng cuộc bàn bị chặn tới khi nó xong (đăng ký một dịch vụ để phán đoán API của nó, cấp quyền truy cập, di chuyển dữ liệu để nhìn được hình dạng của nó). Đây là loại duy nhất *làm* thay vì *quyết*, và nó xứng đáng có mặt vì nó mở khoá một quyết định, không phải vì nó giao đích đến. Agent tự lái phần nó làm được (AFK); phần còn lại giao người dùng một danh sách kiểm chính xác (HITL). Đóng khi việc xong; đáp án ghi lại việc đã làm và các sự thật phát sinh (vị trí credential — chỉ vị trí, không ghi giá trị; URL mới; số dòng dữ liệu) mà các phiếu sau dựa vào.

## Sương mù: khi nào là phiếu, khi nào chưa

Bản đồ *cố ý* không hoàn chỉnh: đừng vẽ phần chưa nhìn thấy. Mục **Not yet specified** của bản đồ là nơi ghi cái nhìn mờ đó: câu hỏi đang nghi ngờ, vùng cần quay lại sau. Mọi thứ trong đó đều thuộc phạm vi, chỉ là chưa đủ sắc để thành phiếu; một mảng sương mù có thể tốt nghiệp thành vài phiếu, hoặc không thành phiếu nào, khi tuyến đầu chạm tới nó.

Phép thử **sương mù hay phiếu** nằm ở chỗ: *ngay lúc này có nêu được câu hỏi một cách chính xác không* — không phải có trả lời được không.

- **Thành phiếu** khi câu hỏi đã sắc nét, kể cả khi nó đang bị chặn và chưa động vào được.
- **Ở lại Not yet specified** khi chưa diễn đạt sắc nét được. Đừng cắt sương mù thành từng miếng cỡ phiếu từ trước: nó thô hơn một phiếu.

Not yet specified không chứa: thứ đã quyết (nằm ở Decisions so far), thứ đã là phiếu đang sống, và thứ ngoài phạm vi (mục dưới).

## Ngoài phạm vi

Sương mù chỉ tụ *về phía đích đến*. Đích đến cố định phạm vi, nên việc nằm ngoài đích là **out of scope**: nó không phải sương mù và không thuộc Not yet specified. Nó có mục riêng **Out of scope** trên bản đồ — việc đã chủ động loại khỏi nỗ lực *này*.

Việc ngoài phạm vi không bao giờ tốt nghiệp (tuyến đầu dừng ở đích đến); nó chỉ quay lại nếu đích đến được vẽ lại, và khi đó là một nỗ lực mới, không phải tiếp nối. Loại một thứ ra khỏi phạm vi là một hành động định phạm vi, không phải một bước trên đường đi. Khi một phiếu đã tồn tại hoá ra nằm quá đích (bị đưa vào nhầm lúc lập bản đồ, hoặc bị một đáp án phơi bày), **đóng phiếu đó** và để lại đúng một dòng trong Out of scope: tóm tắt + vì sao ngoài phạm vi + link tới phiếu đã đóng. Nó không vào Decisions so far — mục đó ghi con đường đã thật sự đi; một biên phạm vi không phải một bước đi.

## Chế độ 1 — Lập bản đồ

Người dùng gọi với một ý tưởng còn lỏng.

1. **Chốt đích đến.** Chạy `grilling` + `domain-modeling` để ghim nỗ lực này đang tìm đường tới cái gì: spec, quyết định, hay thay đổi. Đích đến cố định phạm vi nên nó được chốt trước tiên.
2. **Quét tuyến đầu.** Grilling lần nữa, lần này theo *chiều rộng*: rải khắp không gian thay vì đào sâu một sợi, làm lộ các quyết định đang mở và các bước lấy được ngay. **Nếu vòng này không lộ ra sương mù nào** — đường tới đích đã rõ, toàn bộ hành trình nhỏ vừa một phiên — thì không cần bản đồ. Dừng và hỏi người dùng muốn tiến hành thế nào.
3. **Tạo bản đồ** (issue gắn nhãn `wayfinder:map`): Destination và Notes điền sẵn, Decisions so far để trống, sương mù phác vào Not yet specified.
4. **Tạo các phiếu nêu được ngay lúc này** thành issue con của bản đồ, rồi nối các cạnh chặn trong một *lượt thứ hai* (issue cần có id trước khi tham chiếu nhau được). Viết tham chiếu chéo cũng trong lượt hai, bằng id thật — mã giữ chỗ kiểu `#<n>` sẽ tự link tới một issue không liên quan. Việc nối cạnh phân các phiếu thành tuyến đầu và bị chặn; mọi thứ chưa nêu được ở lại trong sương mù.
5. **Phóng các agent phụ nghiên cứu.** Với mỗi phiếu research vừa tạo, mở một agent phụ ngữ cảnh mới chạy `research` để giải nó song song, ghi phát hiện lên một nhánh dùng một lần `research/<tên>` kèm con trỏ ngữ cảnh từ phiếu. Đẩy nhánh lên nhưng không mở PR: nhánh đó không bao giờ được gộp.
6. Dừng: lập bản đồ là việc của một phiên; nó không tự giải phiếu nào bằng tay trong cùng phiên đó.

## Chế độ 2 — Đi qua bản đồ

Người dùng gọi với một bản đồ (link hoặc số issue). Phiếu là *tuỳ chọn*: không nêu phiếu thì agent tự chọn quyết định tiếp theo.

**Trần cứng: mỗi phiên giải tối đa một phiếu**, ngoại lệ duy nhất là phiếu research (được chạy song song theo lô như ở bước 5 của chế độ lập bản đồ).

1. Nạp **bản đồ**: cái nhìn độ phân giải thấp, không nạp thân mọi phiếu.
2. Chọn phiếu: người dùng nêu phiếu nào thì dùng phiếu đó; không thì lấy phiếu đầu tiên trên tuyến đầu theo thứ tự. **Nhận phiếu**: gán cho người đang lái bản đồ trước mọi việc khác.
3. Giải phiếu theo loại mà nhãn `wayfinder:<loại>` của nó nêu. **Phóng to khi cần**: lấy thân đầy đủ của bất kỳ phiếu liên quan hoặc đã đóng nào theo nhu cầu; chạy các skill mà mục Notes của bản đồ nêu tên. Phân vân thì chạy `grilling` + `domain-modeling`.
4. Ghi lại cách giải: đăng đáp án thành **bình luận kết luận**, **đóng** issue, và **thêm một con trỏ ngữ cảnh** vào mục Decisions so far của bản đồ (tên phiếu + tóm tắt một dòng + link). Điền đồng thời mục Quyết định trên thân phiếu theo mẫu.
5. Thêm các phiếu mới lộ ra (tạo-rồi-nối-cạnh); cho tốt nghiệp bất kỳ mảng sương mù nào đáp án vừa làm cho nêu được, và xoá mảng đó khỏi Not yet specified để nó chỉ sống ở phiếu mới của nó. Nếu đáp án phơi bày một phiếu (phiếu này hoặc phiếu khác) nằm quá đích đến, **loại nó ra khỏi phạm vi** thay vì giải nó trên đường đi. Nếu quyết định làm mất hiệu lực các phần khác của bản đồ, cập nhật hoặc xoá các phiếu đó.

Người dùng có thể chạy các phiếu không bị chặn song song nhau, nên hãy kỳ vọng các phiên khác đang sửa tracker đồng thời — đọc lại trạng thái phiếu trước khi ghi.

## Bàn giao khi bản đồ thông

Khi không còn phiếu mở và sương mù đã tan hết, bản đồ đã xong việc của nó. Đầu ra của nỗ lực lúc này là tập hợp quyết định đã khoá — điểm đến tiếp theo là khâu viết spec (qua `to-prd` hoặc quy trình spec của dự án) rồi tách phiếu việc và điều phối thực thi như đường bình thường của nhà. Wayfinder *không* tự nhảy vào build, không tự tách phiếu thực thi, và không tự giao việc cho coding agent.

## Kiểm chứng & giới hạn

- Kiểm một bản đồ đang sống bằng ba câu: đích đến còn đúng không (hay đã bị vẽ lại mà bản đồ chưa cập nhật)? Tuyến đầu tính theo quan hệ chặn có khớp trạng thái issue thật không? Có quyết định nào đã giải mà chưa xuất hiện trong Decisions so far không?
- Skill phụ thuộc hoàn toàn vào kỷ luật dùng tracker: nếu các phiên không đóng phiếu kèm bình luận kết luận, bản đồ thối rất nhanh thành một danh sách issue không ai tin. Thấy dấu hiệu đó thì dừng và dọn bản đồ trước khi giải tiếp.
- Với nỗ lực chỉ cần hai ba quyết định, bản đồ là quá tay — grilling một phiên là đủ. Skill này chỉ trả lãi khi số quyết định và độ mờ đều lớn.

## Điểm agent hay đoán sai

- Lập bản đồ cho một nỗ lực mà đường đã rõ (spec đã chốt, phiếu đã tách) — đó là áp ngược vào nơi sương mù đã tan, điều kiện cứng số 3 cấm thẳng; một dự án đã rõ đường như vậy là ví dụ phải tránh, không phải mẫu để bắt chước.
- Bỏ qua chốt quy ước tracker hoặc lén dựa vào `setup-matt-pocock-skills` để "cấu hình nhanh" — skill đó bị cấm phụ thuộc và cấm cài, quy ước nằm trong chính skill này.
- Tự trả lời phần của người dùng trong phiếu HITL (tự hỏi tự đáp ở phiếu grilling rồi đóng phiếu) — phiếu HITL chỉ đóng qua trao đổi trực tiếp với người dùng.
- Gọi phiếu bằng số issue trong lời kể và trong Decisions so far — luôn gọi bằng tên, tên bọc link; số trần trụi là không đọc được và dễ trỏ nhầm.
- Biến phiếu quyết định thành lát việc thực thi (gắn nhãn kiểu ready-for-agent, viết phiếu kiểu "làm tính năng X") — phiếu của bản đồ là câu hỏi chờ quyết định; việc thực thi thuộc đường spec → phiếu → điều phối sau khi bản đồ thông.
- Giải hai phiếu trong một phiên vì "cả hai đều nhẹ" — trần là một phiếu mỗi phiên, ngoại lệ duy nhất là research; phá trần làm mất tính kiểm chứng của từng quyết định.
