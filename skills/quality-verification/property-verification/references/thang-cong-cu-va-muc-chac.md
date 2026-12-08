# Thang công cụ và mức chắc

Reference của skill `property-verification`: bốn bậc công cụ để
kiểm một thuộc tính, rẻ nhất trước; nghĩa chính xác của một lần
kiểm đạt ở từng mức; và mẫu câu báo cáo theo mức. Nguyên tắc chọn:
dùng công cụ rẻ nhất **có thể bác bỏ** thuộc tính, và dừng ở bậc
đầu tiên vừa — không leo thang vì công cụ cao nghe chắc hơn.

Bảng chọn nhanh theo đặc điểm của khối và thuộc tính:

| Đặc điểm | Bậc |
|---|---|
| Mô hình liệt kê được (trạng thái hữu hạn, biên nhỏ còn giữ hình dạng quy tắc) | 1 — duyệt trạng thái |
| Miền đầu vào lớn, liệt kê không tới, nhưng sinh mẫu được | 2 — kiểm trên mẫu |
| Mối nguy là thứ tự sự kiện giữa nhiều tác nhân | 3 — TLA+/Alloy |
| Thuộc tính phải đúng ở mọi kích thước đầu vào | 4 — prover |
| Không bậc nào chạy được trong môi trường dự án | `sampled` bằng đầu vào thật từ code, khai thẳng |

## Bậc 1 — Checker duyệt trạng thái tường minh

Một checker liệt kê mọi trạng thái tới được của một mô hình nhỏ
và kiểm thuộc tính trên từng trạng thái, với bước chuyển chạy
chính hàm thuần thật của dự án (đặc tả mô hình ở
`references/trich-thuoc-tinh-va-mo-hinh.md`). Mức nó cho:
`exhaustive` khi duyệt hết, `bounded` khi chạm trần duyệt.

- Vừa khi: mô hình đủ nhỏ để liệt kê — cỡ vài nghìn tới vài trăm
  nghìn trạng thái — và quy tắc đã tách thành hàm thuần.
- Không vừa khi: không gian trạng thái bùng nổ (số tiền tùy ý,
  chuỗi tùy ý) dù đã thu biên hợp lý.
- Lưu ý đợt này: nhà chưa có checker dùng chung; khi cần bậc này,
  agent tự viết checker cục bộ cho dự án theo đặc tả trường, và
  checker đó sống trong dự án như một phần của bộ kiểm.

## Bậc 2 — Kiểm thử thuộc tính trên mẫu (property tests)

Sinh đầu vào theo generator (có hạt giống — seed — để lỗi lặp
lại được y hệt), chạy thuộc tính trên các mẫu đó. Đây là bậc của
các quy tắc trên miền đầu vào lớn mà liệt kê không tới được: toán
tiền tệ trên số nguyên xu với số tiền bất kỳ là ví dụ điển hình.
Mức nó cho: luôn là `sampled`, dù chạy bao nhiêu mẫu.

## Bậc 3 — Công cụ hình thức về thứ tự sự kiện

TLA+ với TLC, Alloy, hay Apalache: viết mô hình từ code, mỗi bước
ghi rõ nó đại diện cho file và hàm nào, lệnh chạy ghi vào sổ.
Dùng khi mối nguy nằm ở **thứ tự sự kiện giữa nhiều tác nhân** —
khóa, hàng đợi, giao thức, đồng thời — thứ mà mô hình một khối
không chứa. Điều kiện: công cụ phải cài và chạy được trong môi
trường của dự án.

## Bậc 4 — Prover và trình kiểm ở mức code

Dafny, Lean, Kani, Frama-C: cho thuộc tính phải đúng **ở mọi kích
thước** đầu vào, nơi mẫu và liệt kê hữu hạn đều không đủ. Chỉ
dùng khi đội của dự án cài và chạy được công cụ — một prover
không ai trong dự án vận hành được là một tuyên bố không ai kiểm
lại được.

## Chi phí thật của từng bậc

Bậc 1 tốn thời gian mô hình hoá, không tốn thời gian máy: phần
lớn công sức là tách hàm thuần và viết sáu thuộc tính, duyệt thì
rẻ. Bậc 2 tốn công viết generator tử tế — generator chỉ sinh
trường hợp dễ là một cách tự lừa ở mức `sampled`. Bậc 3 và 4 tốn
công học công cụ và giữ mô hình sống song song với code; chỉ trả
chi phí đó khi dự án có người vận hành được công cụ lâu dài.
Khi tính chi phí, tính cả bảo trì: một kiểm không ai chạy lại
được sau ba tháng là một tuyên bố đã chết, dù ngày nó viết ra có
chắc tới đâu.

## Kỷ luật riêng của từng mức

- **Nới trần ở bậc 1 là một quyết định, không phải mặc định.**
  Chạm trần thì lần kiểm là `bounded`; muốn lên `exhaustive`
  thì thu biên có lý do (miền nhỏ còn giữ hình dạng quy tắc) hoặc
  chấp nhận chi phí duyệt lớn hơn — và ghi biên cuối cùng vào
  sổ. Không lặng lẽ tăng trần cho tới khi máy chạy nổi rồi gọi
  đó là exhaustive trên miền gốc.
- **Seed ở bậc 2 là một phần của bằng chứng.** Generator phải có
  seed cố định ghi kèm kết quả, để một mẫu làm trượt thuộc tính
  chạy lại được y hệt. Mẫu trượt mà không tái hiện được thì chưa
  phải finding — và cũng chưa được xoá đi như nhiễu.
- **Leo thang có điểm dừng.** Khi bậc đang dùng đã bác bỏ được
  thuộc tính nếu nó sai (tức kiểm có răng, đã gieo lỗi qua), leo
  lên bậc cao hơn chỉ đáng khi mức chắc hiện tại không đủ cho
  quyết định sắp dựa vào nó — ví dụ thuộc tính sắp thành tiêu
  chí nghiệm thu của một phiếu trunk. Leo thang vì "cho chắc"
  không có quyết định nào chờ ở đầu kia là chi phí không chủ.

## Khi không bậc nào vừa

Ghi vào sổ một kiểm `sampled` bằng **đầu vào thật lấy từ code**
(các trường hợp biên có thật trong dữ liệu và test sẵn có), và
khai thẳng đó là mức cao nhất đạt được ở đây. Không bao giờ dựng
một mô hình viết tay của chính hàm để "kiểm" nó — mô hình đó chỉ
phản chiếu điều người viết đã tin.

## Nghĩa của một lần kiểm đạt

- **`exhaustive`** — mọi trạng thái tới được của mô hình đã được
  duyệt. Thuộc tính giữ cho mô hình này, các giá trị tham số này,
  kích thước này. Mô hình tự nó là một tuyên bố về phần mềm, nên
  phần được chứng minh là mô hình cộng các hàm thật mà guard và
  hậu điều kiện đã chạy qua.
- **`bounded`** — quá trình duyệt dừng ở giới hạn (số trạng thái
  hoặc độ sâu). Không tìm thấy vi phạm trong phần đã duyệt. Đây
  không phải chứng minh, và tính sống **không bao giờ** được
  quyết ở mức này — checker phải nói rõ "chưa quyết".
- **`sampled`** — các trường hợp ngẫu nhiên hoặc chọn tay. Đạt
  nghĩa là không tìm thấy gì trong các trường hợp đó, và không
  nói gì về phần còn lại.

Mọi báo cáo đều kèm **giả định**: mô hình bỏ ngoài những gì —
người gọi đồng thời không mô hình, đồng hồ, mạng, các giá trị
không thử. Mọi dòng tính sống chỉ giữ dưới giả định công bằng đã
nêu của nó.

## Mẫu câu báo cáo theo mức

- Exhaustive: "Thuộc tính X đạt, exhaustive trên N trạng thái của
  mô hình M (biên: …), giả định: …; lệnh chạy lại: …"
- Bounded: "Thuộc tính X không tìm thấy vi phạm trong N trạng
  thái đã duyệt (trần …), mức bounded — chưa phải chứng minh;
  tính sống chưa quyết."
- Sampled: "Thuộc tính X đạt trên N mẫu (seed …), mức sampled —
  không nói gì về phần chưa thử; miền chưa phủ: …"

Không bao giờ viết "đã kiểm chứng" hay "verified" cho một kiểm
`sampled` hay `bounded`. Viết đúng mức của nó, như luật 4 của
`prove-it` đòi.

Khi một thuộc tính có hai kiểm ở hai mức khác nhau (ví dụ mô hình
thu biên ở bậc 1 cho `exhaustive`, miền đầy đủ ở bậc 2 cho
`sampled`), ghi hai dòng sổ riêng — một dòng một mức. Gộp chúng
thành một dòng lấy mức cao hơn là gian lận thước đo.
