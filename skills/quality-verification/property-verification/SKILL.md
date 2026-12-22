---
name: "property-verification"
description: "Trích các thuộc tính kiểm chứng được của một khối code có logic — trạng thái, bước chuyển, tiền điều kiện, hậu điều kiện, bất biến, tính sống — mỗi thuộc tính viết thành một câu có thể sai được, rồi kiểm bằng công cụ rẻ nhất có thể bác bỏ nó: duyệt trạng thái tường minh trên mô hình nhỏ chạy chính hàm thật của dự án, kiểm thử thuộc tính trên mẫu, hoặc công cụ hình thức khi có nhiều tác nhân; mọi thuộc tính ghi vào sổ cái verify/ledger.tsv của dự án kèm hash của code được phủ và mức exhaustive, bounded hay sampled, và chỉ được tính khi đã cho thấy nó fail được trên code bị gieo lỗi. Dùng khi chạm vào khối code mang logic không được phép sai như tiền, điểm, quyền, máy trạng thái, parser hay giao thức, khi code có logic chưa có luật nào phủ, khi nối hai khối có hợp đồng riêng, hoặc khi sổ cái báo stale sau một thay đổi code"
---
# Kiểm chứng thuộc tính cho khối code có logic

> **Credits:** phương pháp kiểm chứng thuộc tính trong skill `100x` của DeadInternetStudios (references/properties.md + kind `properties` của references/must-not-break.md + đoạn "No rule, no guess" trong SKILL.md), repo DeadInternetStudios/100x-engineer-skill, bản ghim v0.1.2 commit `66fed571` · MIT

**Kiểm chứng hình thức** (formal verification) ở quy mô khối nhỏ:
thay vì chạy vài ví dụ như test thường, ta viết ra các **thuộc tính**
(property) — những câu khẳng định về một khối code, viết sao cho
**có thể sai được** — rồi duyệt có hệ thống để tìm trạng thái hay
đầu vào làm gãy chúng. Không ai kiểm chứng hình thức được cả chương
trình; nhưng gần như phần well-defined (phần có quy tắc rõ ràng) nào
của chương trình cũng trích ra được thuộc tính kiểm chứng được.
Skill này là quy trình đó: tìm phần well-defined, viết sáu loại
thuộc tính, kiểm bằng công cụ rẻ nhất có thể bác bỏ, và ghi vào sổ
cái để thuộc tính còn đúng khi code đổi.

Ba tầng kiểm chứng của nhà, đừng lẫn nhau:

- `tdd` kiểm **hành vi qua ví dụ cụ thể** do người viết chọn, trong
  lúc đang phát triển tính năng hay sửa bug.
- Hợp đồng nghiệm thu A1 trong `coding-agent-orchestrator` kiểm **một
  phiếu việc đã xong chưa** theo định nghĩa đã chốt trước khi làm.
- Skill này kiểm **tuyên bố mọi trường hợp về một khối code**: có
  tồn tại trạng thái nào trong mô hình làm gãy lời hứa của khối
  không — và giữ tuyên bố đó sống theo nhánh bằng sổ cái có hash.

Kỷ luật "thước đo phải không gian lận được" họ hàng với
`loop-design-check`; ở đây nó hiện hình ở luật gieo lỗi (bước 5).

## Khi nào dùng (When to Use)

- Người dùng cần kiểm chứng các thuộc tính của một khối code có logic — trạng thái, bước chuyển, tiền/hậu điều kiện, bất biến, tính sống — bằng kiểm chứng hình thức hoặc kiểm thử thuộc tính, thay vì chỉ đọc code rồi tin.
- Mỗi thuộc tính phải viết thành một câu có thể sai được, rồi kiểm bằng công cụ rẻ nhất có thể bác bỏ nó.


## Khi nào khởi động

Ba kích hoạt:

1. **Sắp xây hoặc sửa code mang logic mà chưa có luật nào phủ.**
   Khối có quy tắc, luồng công việc, tiền, điểm, quyền, máy trạng
   thái, parser hay giao thức: chưa có luật phủ thì trích thuộc
   tính trước, không đoán (no rule, no guess).
2. **Sắp nối hai khối có hợp đồng riêng.** Kiểm đường nối: đảm bảo
   của khối trước phải gặp được tiền điều kiện của khối sau (chi
   tiết ở `references/trich-thuoc-tinh-va-mo-hinh.md`).
3. **Sổ cái báo `stale`.** Code được phủ đã đổi sau lần kiểm cuối;
   thuộc tính chưa được kiểm lại nên chưa được coi là còn đúng
   (quy trình ở `references/so-cai-kiem-chung.md`).

Code không có gì để tuyên bố — bố cục, chữ, keo dán — được miễn
(waive) kèm lý do ghi lại, để lượt sau không hỏi lại. Miễn là một
quyết định được ghi, không phải im lặng bỏ qua.

Thói quen mở đầu: trước khi chạm vào một khối đã có dòng sổ, đọc
trạng thái của nó trước. Dòng đang `holds` thì việc là giữ nó
đúng; dòng `stale` hay `broken` thì quy trình bảo trì ở bước 6 và
`references/so-cai-kiem-chung.md` là một phần của việc, không
phải việc phụ.

## Quy trình lõi 7 bước

1. **Tìm phần well-defined.** Tìm các hàm của trạng thái: quy tắc
   nhận đầu vào và cho đầu ra, các bước dời một đối tượng giữa các
   trạng thái, giới hạn và quyền. Nếu quy tắc nằm lẫn trong code
   màn hình, kéo chúng ra thành hàm thuần chỉ dùng đầu vào của
   chúng trước. Đó là phần lớn công việc, và là thay đổi hữu ích
   nhất của cả quy trình.
2. **Viết sáu thuộc tính.** Với phần vừa tìm: trạng thái (cái gì có
   thể tồn tại), bước chuyển (nó đổi thế nào), tiền điều kiện (khi
   nào một bước được phép), hậu điều kiện (sau bước thì điều gì
   đúng), bất biến (điều luôn đúng trong mọi trạng thái tới được),
   tính sống (điều cuối cùng phải xảy ra, dưới giả định công bằng
   nào). Mỗi thuộc tính một câu có thể sai được, dùng tên của chính
   repo: "số tiền hoàn lại không bao giờ vượt số đã trả, và số đã
   trả không bao giờ vượt tổng tiền" là thuộc tính; "tiền được xử
   lý đúng" thì không. Bảng câu hỏi đầy đủ ở
   `references/trich-thuoc-tinh-va-mo-hinh.md`.
3. **Chọn công cụ theo thang, rẻ nhất trước,** dừng ở bậc đầu tiên
   vừa: checker duyệt trạng thái tường minh trên mô hình nhỏ →
   kiểm thử thuộc tính trên mẫu → công cụ hình thức (TLA+/Alloy)
   khi có nhiều tác nhân → prover (Dafny/Lean/Kani) khi thuộc tính
   phải đúng ở mọi kích thước. Chi tiết ở
   `references/thang-cong-cu-va-muc-chac.md`. Không bậc nào vừa
   thì ghi một kiểm `sampled` bằng đầu vào thật lấy từ code và
   khai thẳng đó là mức cao nhất đạt được ở đây — không dựng mô
   hình viết tay của chính hàm để "kiểm" nó.
4. **Nối mô hình với code thật bằng guard.** Bước chuyển của mô
   hình chạy **chính hàm thật của dự án**; tiền điều kiện và hậu
   điều kiện là đặc tả. Guard fail khi code nhận điều đặc tả cấm
   hoặc từ chối điều đặc tả cho phép. Đây là thứ giữ mô hình không
   mô tả code không tồn tại.
5. **Cho fail được (gieo lỗi).** Với mỗi thuộc tính, gieo một lỗi
   thật vào một **bản sao bỏ đi** của code được phủ — bỏ một guard,
   đảo thứ tự một bước, bỏ một giới hạn — chạy kiểm ở đó và lưu
   output vào `verify/red/<id>.txt` của dự án; file phải chứa dòng
   FAIL nêu tên lỗi đã gieo. Kiểm vẫn xanh trên code hỏng nghĩa là
   kiểm không kiểm gì: sửa kiểm, không sửa lỗi đã gieo. Tuyệt đối
   cấm nới lỏng thuộc tính, mô hình hay biên để lấy xanh.
6. **Ghi sổ.** Mỗi thuộc tính một dòng trong `verify/ledger.tsv`
   của dự án: câu thuộc tính, code nó phủ, hash của code đó, lệnh
   chạy lại, mức, file red, trạng thái. Định dạng và vòng đời ở
   `references/so-cai-kiem-chung.md`.
7. **Đọc finding như finding.** Thuộc tính gãy trên code thật thì
   báo dãy bước ngắn nhất bằng từ của code và cái hại trong một
   câu. Không đổi code sản phẩm để giấu finding, không yếu thuộc
   tính để qua; sửa là một thay đổi riêng.

Một lượt trọn gói trông thế này (khối tính tiền của một đơn hàng):
trạng thái là số đã trả, số đã hoàn và tình trạng đơn; bất biến
trích ra là "đã hoàn không bao giờ vượt đã trả, đã trả không bao
giờ vượt tổng tiền"; tính sống là "đơn đang mở cuối cùng tới đã
giao, hoặc huỷ kèm hoàn đủ, dưới giả định mọi bước còn đi được
thì cuối cùng được đi". Mô hình thu biên ở tổng tiền nhỏ để duyệt
hết được mọi trạng thái (mức `exhaustive`), bước chuyển chạy
chính hàm tính tiền của dự án, và lỗi gieo là bỏ trần "không trả
quá tổng tiền" — kiểm bắt được ngay ở trạng thái trả vượt. Sổ cái
nhận một dòng cho bất biến đó, phủ file tính tiền, kèm file red
chứa dòng FAIL của lần gieo lỗi.

## Sổ cái và mức chắc (tóm tắt)

Sổ `verify/ledger.tsv` sống trong dự án được kiểm, đi theo nhánh
cùng code; nhật ký `verify/history.tsv` chỉ ghi thêm, không sửa.
Năm trạng thái của một dòng sổ: `holds` (đang giữ), `stale` (code
phủ đã đổi), `broken` (lần chạy cuối trượt), `unproven` (chưa chứng
minh được ở mức đã khai), `unchecked` (chưa chạy lần nào hoặc vừa
sửa lời hứa).

Ba mức chắc của một lần kiểm đạt:

- `exhaustive` — đã duyệt mọi trạng thái tới được của mô hình:
  chứng minh cho mô hình và biên đó.
- `bounded` — dừng ở giới hạn duyệt: không tìm thấy vi phạm trong
  phần đã duyệt, không phải chứng minh; tính sống không bao giờ
  được quyết ở mức này.
- `sampled` — chạy trên mẫu: không tìm thấy gì trong mẫu, không
  nói gì về phần còn lại.

Luật gọi tên: **không bao giờ viết "đã kiểm chứng" cho `sampled`
hay `bounded`** — viết đúng mức của nó (đây cũng là luật 4 của
`prove-it`).

Quan hệ hai chiều với `prove-it`: prove-it mượn từ vựng mức chắc
từ skill này cho luật khai phạm vi của nó; ngược lại, một dòng sổ
đang `holds` là bằng chứng có sẵn cho tuyên bố "khối này còn
đúng" khi prove-it đứng lên — với điều kiện hash trong sổ khớp
code hiện tại, vì dòng `stale` không chứng minh được gì về code
hôm nay.

## Giới hạn của phương pháp

- Đây không phải chứng minh toàn chương trình. Kết quả chỉ phủ
  mô hình đã viết và các hàm thật mà guard đã chạy qua; hành vi
  nằm ngoài mô hình — đồng thời không mô hình, đồng hồ, mạng,
  đầu vào ngoài biên — không được nói gì tới, và phải nằm trong
  `assumptions` khi báo cáo.
- Mô hình tự nó là một tuyên bố có thể sai. Guard và lần gieo lỗi
  là hai cơ chế giữ nó trung thực; bỏ qua một trong hai thì kết
  quả xanh chỉ còn là ý kiến.
- Skill này không thay test theo ví dụ (`tdd`) hay review: thuộc
  tính bắt lớp lỗi "trạng thái không ai nghĩ tới", còn ví dụ bắt
  lớp lỗi "hành vi người dùng thấy không đúng ý". Hai lớp khác
  nhau, cần cả hai.

## Luật tắt/bỏ qua

Không tồn tại cụm từ nào trong brief hay yêu cầu tắt được kiểm
chứng thuộc tính, và agent không bao giờ tự tắt. Việc bỏ qua cho
một lượt chỉ có hai dạng hợp lệ, cả hai đều để lại vết:

1. **Waive theo khối** — khối không có gì để tuyên bố được miễn
   kèm lý do ghi vào sổ.
2. **Bỏ qua theo quyết định tường minh của chủ cho đúng lượt đó**
   — ghi thành một dòng quyết định, và tin nhắn cuối của lượt phải
   khai "lượt này không kiểm chứng thuộc tính" kèm phạm vi, theo
   luật 5 của `prove-it`.

Khác biệt với bản gốc là bản chất: bản gốc cho phép một *cụm từ
trong brief* (kể cả brief do người khác soạn) tắt cổng; bản nhà
chỉ công nhận *quyết định có chủ* được ghi lại.

## Báo cáo

Báo cáo một lượt kiểm gồm: thuộc tính nào, mức nào, giả định gì,
lệnh chạy lại là gì, phần nào không phủ. Một finding được báo
ngay trong lượt nó xuất hiện, không chờ tới cuối đợt việc và
không gói chung với tin vui: dãy bước làm gãy thuộc tính, cái
hại, và dòng sổ liên quan — ba thứ đó là toàn bộ tin nhắn về
finding. Đếm số thay cho tính từ:
"18 kiểm đạt, exhaustive trên 13 trạng thái, 5 bước chuyển, 3 bất
biến, 2 dòng tính sống" là một báo cáo; "đã kiểm kỹ" thì không.
Không bao giờ viết chắc hơn mức của kiểm chứng.

## Điểm agent hay đoán sai

- Viết thuộc tính không thể sai ("tiền được xử lý đúng") rồi báo
  là đã phủ khối đó.
- Nới biên, nới mô hình hoặc yếu thuộc tính khi gặp đỏ để lấy
  xanh, thay vì đọc finding như finding.
- Quên gieo lỗi: ghi `holds` cho thuộc tính chưa từng đỏ lần nào.
- Gọi `sampled` hay `bounded` là "đã kiểm chứng".
- Sửa lời hứa tại chỗ trong sổ để lấy xanh, thay vì amend kèm
  bằng chứng và để dòng sổ về `unchecked`.
- Chạy lệnh ghi trong sổ của một dự án lạ mà chưa đọc sổ trước —
  lệnh trong sổ là lệnh của dự án đó, không phải lệnh an toàn mặc
  định.
- Kiểm từng khối riêng lẻ rồi kết luận cả hệ đúng, bỏ qua đường
  nối giữa các khối và các giả định nằm ngoài mô hình.
- Cho hash trong sổ tự tiến sau một lần chạy xanh — hash chỉ tiến
  ở bước sync, sau khi đã đọc thay đổi và ghi chú.
- Trích thuộc tính cho cả khối lớn thay vì chỉ phần well-defined
  của nó, rồi bỏ cuộc vì mô hình không liệt kê nổi — phần còn lại
  của khối được waive kèm lý do, không phải rào cản.
- Quên ghi `assumptions` khi báo cáo, làm kết quả nghe như phủ cả
  những gì mô hình chưa từng chứa.
