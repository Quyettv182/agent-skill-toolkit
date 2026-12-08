# Trích thuộc tính và đặc tả mô hình

Reference của skill `property-verification`: cách nhận diện phần
well-defined của một khối code, bảng sáu câu hỏi để trích thuộc
tính, đặc tả trường của mô hình checker, luật guard nối mô hình
với code thật, và cách mở từ một khối lên hệ nhiều khối.

## 1. Nhận diện phần well-defined

Thuộc tính chỉ trích được từ phần code có quy tắc rõ ràng. Dấu hiệu
nhận diện "hàm của trạng thái":

- Quy tắc nhận đầu vào và cho đầu ra xác định: tính tiền, tính
  điểm, quyết định quyền, phân tích cú pháp.
- Các bước dời một đối tượng giữa các trạng thái có tên: đơn hàng
  mở → đã trả → đã giao; phiên nháp → đã duyệt → đã xuất bản.
- Giới hạn và ngưỡng: trần số tiền, số lần thử tối đa, hạn ngạch.
- Quyền và tiền điều kiện: ai được làm bước này, khi nào.

Nếu quy tắc nằm lẫn trong code màn hình hay code khung giao diện,
kéo chúng ra thành hàm thuần — hàm chỉ dùng đầu vào của nó, không
đọc trạng thái toàn cục, không tự chạm cơ sở dữ liệu hay mạng —
trước khi viết thuộc tính. Việc kéo này thường là thay đổi hữu ích
nhất của cả lượt kiểm: nó làm quy tắc kiểm được, bằng bất kỳ công
cụ nào.

Mọi tên trong thuộc tính và mô hình dùng từ vựng của chính repo:
tên trạng thái, tên bước, tên trường như code gọi chúng. Thuộc
tính viết bằng từ lạ là thuộc tính sẽ không ai bảo trì.

## 2. Bảng sáu câu hỏi

Với phần vừa tìm, trả lời từng câu bằng một câu thường cho mỗi
mục, và biết mỗi câu đi vào đâu trong mô hình:

| Câu hỏi | Viết gì | Đi vào đâu trong mô hình |
|---|---|---|
| Trạng thái. Cái gì có thể tồn tại? | Hình dạng của trạng thái và các giá trị mỗi trường được phép mang | `init` và đối tượng trạng thái |
| Bước chuyển. Nó đổi thế nào? | Mỗi bước làm đổi trạng thái, và các giá trị nó được thử với | `actions[]` với `params` và `apply` |
| Tiền điều kiện. Khi nào một bước được phép? | Điều kiện để mỗi bước được chạy | `pre` của action; checker chạy code thật trên cả trường hợp được phép lẫn bị từ chối |
| Hậu điều kiện. Sau bước thì điều gì đúng? | Bước đó đảm bảo gì về kết quả, và nó để yên những gì | `post` của action |
| Bất biến. Điều gì luôn đúng? | Các sự thật đúng trong mọi trạng thái tới được | `invariants[]` |
| Tính sống. Điều gì cuối cùng phải xảy ra, dưới giả định nào? | "Từ mọi trạng thái mà A đúng, B sẽ tới được", kèm tính công bằng nó cần | `liveness[]`, `terminal` và `assumptions` |

Mỗi câu viết thành điều **có thể sai được**. Kiểm tra nhanh: nếu
không tưởng tượng nổi một thay đổi code làm câu đó thành sai, câu
đó chưa phải thuộc tính — viết lại cho tới khi tưởng tượng được.

## 3. Đặc tả trường của mô hình

Mô hình là một đặc tả bằng dữ liệu, đủ để agent tự viết một
checker cục bộ cho dự án khi cần (đợt này không mang theo checker
dùng chung nào). Các trường:

| Trường | Vai trò |
|---|---|
| `name` | Tên mô hình, thường là tên khối + biên (ví dụ "luồng đơn hàng, tổng tiền 3") |
| `assumptions` | Các giả định mô hình bỏ ngoài: đồng thời, đồng hồ, mạng, miền giá trị không thử. Mọi kết quả in kèm các giả định này |
| `init` | Hàm cho trạng thái bắt đầu; trạng thái là dữ liệu thuần kiểu JSON, vì trạng thái được so sánh và khử trùng dưới dạng văn bản |
| `actions[]` | Danh sách bước chuyển; mỗi action có các trường con dưới đây |
| `actions[].params` | Các giá trị tham số mà bước được thử với — biên của mô hình nằm ở đây |
| `actions[].pre` | Tiền điều kiện: điều kiện để bước được phép chạy trên một trạng thái |
| `actions[].apply` | Chính hàm thật của dự án (hàm thuần), không phải bản viết lại |
| `actions[].post` | Hậu điều kiện: hàm nhận (trạng thái trước, trạng thái sau, tham số) và khẳng định điều bước đảm bảo |
| `invariants[]` | Các khẳng định được kiểm trên mọi trạng thái tới được |
| `liveness[]` | Mỗi mục: `from` (điều kiện xuất phát), `to` (điều kiện đích), `fairness` (giả định công bằng cần để kết luận) |
| `terminal` | Điều kiện trạng thái được phép dừng ở đó |

Ngữ nghĩa vận hành mà checker nào cũng phải giữ:

- Checker chạy `apply` thật trên **mọi** trạng thái tới được và
  mọi tham số đã khai — kể cả trường hợp `pre` nói không được
  phép. Code phải nhận khi `pre` đúng, và phải từ chối (ném lỗi,
  hoặc trả trạng thái nguyên vẹn) khi `pre` sai.
- Một bước mà code nhận **trái** đặc tả vẫn được đi tiếp trong
  quá trình duyệt và được đánh dấu, để bất biến phán xử hành vi
  thật của code chứ không phán xử hành vi đặc tả mong muốn.
- `post` được kiểm trên mọi bước chuyển mà quá trình duyệt tìm
  được; `invariants` trên mọi trạng thái tới được.
- Tính sống chỉ được quyết khi quá trình duyệt là `exhaustive`.
  Công bằng `strong` nghĩa là: bước nào còn có thể đi thì cuối
  cùng sẽ được đi, nên một lượt chạy chỉ có thể tránh đích mãi
  bằng cách kẹt lại. Công bằng `none` tính cả vòng lặp có thể
  thoát mà không bao giờ thoát là không tới đích.
- Trạng thái không thỏa `terminal` mà không còn bước nào đi được
  là **deadlock** — một finding, không phải trạng thái dừng hợp
  lệ.
- Trần duyệt (số trạng thái tối đa, độ sâu tối đa) là một phần
  của biên: chạm trần thì mức của lần kiểm là `bounded`, không
  phải `exhaustive`. Mô hình phải đủ nhỏ để duyệt hết: cỡ vài
  nghìn tới vài trăm nghìn trạng thái.

## 4. Chọn tham số và biên của mô hình

Biên nằm ở `params` và ở miền giá trị của trạng thái, và chọn biên
là một quyết định phải ghi lại được:

- Luôn thử các giá trị biên của mỗi tham số: 0, 1, giá trị lớn
  nhất được phép, và giá trị đầu tiên bị cấm. Lỗi sống ở biên,
  không sống ở giữa miền.
- Thu miền tới mức nhỏ nhất còn giữ được hình dạng của quy tắc:
  tổng tiền 3 thay vì 100 vẫn bắt được lỗi "trả quá tổng", và giữ
  không gian trạng thái trong tầm liệt kê được. Thu quá tay —
  miền chỉ còn một giá trị — là tự làm mô hình mất răng.
- Mỗi lần nới biên mà số trạng thái vẫn trong trần, mức chắc tăng
  thật; ghi biên đã dùng vào dòng sổ (qua câu thuộc tính hoặc ghi
  chú sync), vì "exhaustive" không kèm biên là một khẳng định
  thiếu một nửa.

## 5. Ví dụ trọn gói — luồng đơn hàng

Một khối tính tiền và giao hàng của đơn hàng, trích theo bảng sáu
câu hỏi:

- **Trạng thái:** đơn có `total` (tổng tiền), `paid` (đã trả),
  `refunded` (đã hoàn), `status` thuộc {mở, đã trả, đã giao, đã
  huỷ}. `init` là đơn mới: chưa trả, chưa hoàn, đang mở.
- **Bước chuyển:** trả tiền (tham số là số tiền), giao hàng, giao
  thành công, huỷ, hoàn tiền — `apply` là chính các hàm của dự
  án.
- **Tiền điều kiện:** trả tiền chỉ khi đơn đang mở và số tiền
  nguyên dương, không làm `paid` vượt `total`; giao hàng chỉ khi
  đã trả đủ; hoàn tiền chỉ khi đã huỷ và còn tiền chưa hoàn.
- **Hậu điều kiện:** sau trả tiền, `paid` tăng đúng bằng số tiền
  và không trường nào khác đổi; sau hoàn tiền, `refunded` bằng
  `paid`.
- **Bất biến:** `refunded` không bao giờ vượt `paid`, `paid`
  không bao giờ vượt `total`, trong mọi trạng thái tới được.
- **Tính sống:** từ mọi trạng thái, đơn cuối cùng tới đã giao,
  hoặc đã huỷ kèm hoàn đủ — dưới công bằng mạnh. `terminal` là
  hai trạng thái đó.
- **Giả định:** số tiền là đơn vị nguyên từ 1 tới tổng tiền; một
  đơn tại một thời điểm, không người gọi đồng thời.

Mô hình này nhỏ (tổng tiền thu ở 3) nên duyệt hết được mọi trạng
thái: mức `exhaustive`. Cùng thuộc tính trên tổng tiền thật 100
thì không gian bùng nổ — khi đó hoặc giữ mô hình thu biên cho
bất biến (bất biến không phụ thuộc độ lớn của tổng), hoặc xuống
bậc 2 kiểm trên mẫu cho miền đầy đủ, và ghi cả hai mức riêng
trong sổ.

## 6. Luật guard — nối mô hình với code thật

Trong mô hình, `apply` là hàm thật và `pre`/`post` là đặc tả.
Các khẳng định guard fail trong hai trường hợp: code **nhận**
điều đặc tả cấm, hoặc code **từ chối** điều đặc tả cho phép. Đây
là cơ chế giữ mô hình không trôi khỏi code: mô hình sai thì guard
đỏ, và đỏ đó là finding về mô hình, phải sửa mô hình từ code —
không sửa code cho khớp mô hình sai, trừ khi chính finding cho
thấy code là phía sai (khi đó nó là bug, báo như finding thường).

Khi dùng công cụ khác checker duyệt trạng thái (TLA+, Alloy,
prover), luật tương đương: mỗi bước trong mô hình phải ghi rõ nó
đại diện cho file và hàm nào trong code thật, và tên đó đi vào
sổ cái cùng lệnh chạy.

## 7. Khối và đường nối

Một chương trình lớn không kiểm trong một mô hình. Cắt thành các
khối nhỏ, mỗi khối một hợp đồng: nó cần gì và nó đảm bảo gì. Mỗi
khối có thuộc tính riêng, dòng sổ riêng, lần chạy đỏ riêng. Khi
có từ hai khối trở lên, làm thêm ba việc:

1. **Kiểm đường nối.** Nơi khối A trao một giá trị cho khối B,
   đảm bảo của A phải gặp được tiền điều kiện của B. Trong mô
   hình hệ thống, đó chính là `pre` của B, và guard fail khi code
   thật không đồng ý.
2. **Viết mô hình hệ thống.** Một mô hình mà các bước của nó gọi
   hàm thật của nhiều khối, theo đúng thứ tự sản phẩm dùng chúng.
   Thêm các thuộc tính chỉ tồn tại xuyên khối, ví dụ "tiền vào
   bằng tiền ra".
3. **Cho hệ thống một dòng sổ riêng,** phủ mọi khối mà mô hình
   hệ thống gọi — để thay đổi ở bất kỳ khối nào cũng làm dòng đó
   `stale`.

Và khai giả định: mô hình hệ thống bỏ ngoài những gì (người gọi
đồng thời, đồng hồ, mạng) thì ghi vào `assumptions` của nó. Khối
đã kiểm cộng đường nối đã kiểm **không** phải bằng chứng về hành
vi mà mô hình chưa từng chứa.
