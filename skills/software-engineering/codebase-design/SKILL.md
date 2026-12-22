---
name: "codebase-design"
description: "Lớp từ vựng và chuẩn thiết kế hình dạng module trong codebase: module sâu (bề mặt gọi đơn giản, phức tạp giấu bên trong), seam (điểm nối thay thế được), adapter, đòn bẩy và tính khu trú, kèm các phép kiểm được như phép thử xoá và 'một adapter là seam giả định, hai adapter mới là seam thật'. Dùng khi thiết kế giao diện của một module, quyết định seam đặt ở đâu, làm một cụm code nông thành sâu, thiết kế seam cho một hub công cụ (hợp đồng generator, khâu kiểm tra hai tầng), hoặc khi review và khảo sát kiến trúc cần một chuẩn thiết kế chung để tranh luận."
---
# codebase-design — Từ vựng thiết kế module sâu

> **Credits:** mattpocock/skills — codebase-design · MIT

Skill này là một *lớp từ vựng*: một bộ từ và nguyên tắc dùng chung để nói về hình dạng của code — module nào đang giấu tốt sự phức tạp, điểm nối nên đặt ở đâu, chỗ nào đang rò rỉ chi tiết ra ngoài. Nó không phải quy trình làm việc; nó là thứ ngôn ngữ mà các quy trình khác (viết test, review, khảo sát kiến trúc) dùng để tranh luận cho chính xác thay vì cãi nhau bằng trực giác.

Ý tưởng trung tâm là **module sâu** (deep module): một module có bề mặt gọi đơn giản nhưng bên trong xử lý rất nhiều việc. Ngược lại là module nông: bề mặt gọi gần như phức tạp ngang phần ruột, người gọi phải biết gần hết mọi thứ thì module đó gần như không gánh được gì thay cho ai.


## Khi nào dùng, khi nào không

Dùng khi:

- Thiết kế giao diện cho một module mới, hoặc vẽ lại giao diện của module cũ.
- Phải quyết định một điểm nối đặt ở đâu: cái gì công khai cho bên ngoài gọi, cái gì giấu bên trong.
- Một cụm nhiều module nhỏ đang gây ma sát (sửa một tính năng phải nhảy qua năm file) và cần phán đoán nên gộp/làm sâu thế nào.
- Cần một chuẩn chung để nói về thiết kế trong lúc review hoặc khảo sát kiến trúc (skill `improve-codebase-architecture` dùng đúng bộ từ này).

Không dùng để thay quy trình của các skill khác — ranh giới phải rõ:

- Skill này cung cấp **từ vựng và chuẩn thiết kế**, không cung cấp quy trình kiểm thử. Cách viết test theo lát cắt dọc, test qua giao diện công khai, là việc của `tdd`. Hai skill bổ nhau: skill này nói *hình dạng nào đáng test qua*, skill kia nói *test thì viết thế nào*.
- Skill này không phải quy trình review. Khi review thay đổi code, dùng `code-review`; bộ từ ở đây chỉ là một trong những lăng kính mà trục Chuẩn của lượt review đó có thể mượn để diễn đạt phát hiện về hình dạng module.
- Không dùng để quét nợ kỹ thuật trong code AI sinh — đó là `ai-code-debt`.

## Bộ từ vựng — dùng đúng từ, không thay bằng từ gần nghĩa

Toàn bộ giá trị của skill nằm ở kỷ luật từ ngữ: mọi người (và mọi agent) nói cùng một từ cho cùng một khái niệm. Đừng thay bằng "component", "service", "API", "boundary" — mỗi từ thay thế đều kéo theo một nghĩa khác lặng lẽ chen vào.

| Từ | Nghĩa chặt | Tránh gọi là |
|---|---|---|
| **Module** | Bất cứ thứ gì có một giao diện và một phần ruột: một hàm, một lớp, một package, hay một lát cắt chạy xuyên nhiều tầng. Từ này cố ý không gắn với kích thước. | unit, component, service |
| **Interface** (giao diện) | *Mọi thứ* người gọi phải biết để dùng module đúng: chữ ký hàm, nhưng cả bất biến phải giữ, thứ tự gọi, các kiểu lỗi, cấu hình bắt buộc, đặc tính hiệu năng. | API, signature (chỉ nói được phần chữ ký, quá hẹp) |
| **Implementation** (phần ruột) | Code nằm bên trong module. Khác với adapter: một thứ có thể là adapter nhỏ bọc phần ruột lớn, hoặc adapter lớn bọc phần ruột nhỏ. | — |
| **Depth** (độ sâu) | Lượng hành vi người gọi (hoặc test) huy động được trên mỗi đơn vị giao diện phải học. Module **sâu** khi nhiều hành vi nằm sau một giao diện nhỏ; **nông** (shallow) khi giao diện gần phức tạp ngang phần ruột. | tỉ lệ dòng code ruột / dòng giao diện (đo kiểu đó thưởng cho việc phình ruột) |
| **Seam** (điểm nối) | Chỗ mà tại đó ta thay đổi được hành vi *mà không phải sửa code ngay tại chỗ đó*; là vị trí nơi giao diện của module sống. Đặt seam ở đâu là một quyết định thiết kế riêng, tách khỏi chuyện gì nằm sau seam. | boundary (từ này đã bị "bounded context" của DDD chiếm nghĩa) |
| **Adapter** (bộ thích ứng) | Một thứ cụ thể *thỏa* một giao diện tại một seam. Từ này nói về *vai trò* (nó lấp ô nào), không nói về chất liệu bên trong. | — |
| **Leverage** (đòn bẩy) | Thứ người gọi nhận được từ độ sâu: nhiều năng lực hơn trên mỗi đơn vị giao diện phải học. Một phần ruột tốt trả lãi trên N nơi gọi và M test. | — |
| **Locality** (tính khu trú) | Thứ người bảo trì nhận được từ độ sâu: thay đổi, bug, kiến thức và việc kiểm chứng dồn vào một chỗ thay vì rải khắp các nơi gọi. Sửa một chỗ, đúng mọi nơi. | — |

Quan hệ giữa các từ: một module có đúng một giao diện; độ sâu là tính chất của module đo trên giao diện của nó; seam là nơi giao diện sống; adapter ngồi tại seam và thỏa giao diện; độ sâu sinh đòn bẩy cho người gọi và tính khu trú cho người bảo trì.

## Sâu và nông trông như thế nào

Module sâu — giao diện nhỏ, phần ruột lớn:

```
┌──────────────────┐
│ Giao diện nhỏ    │ ← ít hàm, tham số đơn giản
├──────────────────┤
│                  │
│ Phần ruột sâu    │ ← logic phức tạp giấu bên trong
│                  │
└──────────────────┘
```

Module nông — giao diện lớn, phần ruột mỏng (nên tránh):

```
┌──────────────────────────────┐
│ Giao diện lớn                │ ← nhiều hàm, tham số rối
├──────────────────────────────┤
│ Phần ruột mỏng: chỉ chuyển   │ ← gần như không gánh việc gì
│ tiếp sang nơi khác           │
└──────────────────────────────┘
```

Khi vẽ một giao diện, tự hỏi ba câu: giảm bớt được số hàm không? Đơn giản hoá được tham số không? Giấu thêm được phức tạp nào vào trong không?

## Các nguyên tắc kiểm được

Đây là phần dùng để phán xét một thiết kế cụ thể — mỗi nguyên tắc đều có cách kiểm, không phải khẩu hiệu.

- **Độ sâu là tính chất của giao diện, không phải của phần ruột.** Một module sâu vẫn có thể gồm nhiều mảnh nhỏ, thay thế được ở bên trong; chúng chỉ không thuộc giao diện. Module được phép có **seam nội bộ** (riêng cho phần ruột của nó dùng, và cho test của chính nó) bên cạnh **seam ngoài** tại giao diện. Đừng vì test dùng seam nội bộ mà phơi nó ra giao diện.
- **Phép thử xoá** (deletion test): tưởng tượng xoá module đó đi. Nếu sự phức tạp *biến mất theo*, nó chỉ là lớp chuyển tiếp — xoá thật được. Nếu sự phức tạp *xuất hiện lại ở khắp N nơi gọi*, module đó đang gánh việc thật và đáng giữ, đáng làm sâu thêm.
- **Giao diện chính là bề mặt test.** Người gọi và test đi qua cùng một seam. Nếu muốn test *xuyên qua* giao diện vào bên trong, rất có thể module đang sai hình dạng — hãy xét lại hình dạng trước khi viết test kiểu đó.
- **Một adapter là seam giả định, hai adapter mới là seam thật.** Đừng đặt seam ở nơi chưa có gì thực sự biến thiên qua nó. Một seam chỉ có một adapter là một lớp gián tiếp vô ích; khi có adapter thứ hai (điển hình: bản chạy thật + bản giả lập cho test), seam mới trả lãi.

## Thiết kế cho dễ test

Ba thói quen làm giao diện tự nhiên dễ test, không cần khung test đặc biệt:

1. **Nhận phụ thuộc vào từ ngoài, đừng tự tạo bên trong.** Hàm nhận `paymentGateway` làm tham số thì test thay bằng bản giả được; hàm tự `new StripeGateway()` bên trong thì test bị trói vào dịch vụ thật.
2. **Trả kết quả, đừng gây tác dụng phụ lên dữ liệu của người gọi.** Hàm tính và trả về giá trị thì test chỉ cần so kết quả; hàm tự sửa object truyền vào thì test phải dò trạng thái sau khi gọi.
3. **Bề mặt nhỏ.** Ít hàm hơn thì ít test hơn; ít tham số hơn thì khâu dựng dữ liệu test đơn giản hơn.

## Làm sâu một cụm module theo loại phụ thuộc

Khi một cụm module nông là ứng viên làm sâu, phân loại phụ thuộc của nó trước — loại phụ thuộc quyết định cách test module sau khi làm sâu:

| Loại phụ thuộc | Cách xử lý |
|---|---|
| **Trong cùng tiến trình** — tính toán thuần, trạng thái trong bộ nhớ, không I/O | Luôn làm sâu được: gộp các module lại và test thẳng qua giao diện mới. Không cần adapter. |
| **Thay thế được tại chỗ** — phụ thuộc có bản thay thế chạy local cho test (ví dụ database nhúng thay cho database thật) | Làm sâu được nếu bản thay thế tồn tại. Test chạy với bản thay thế; seam là seam nội bộ, không phơi ra giao diện ngoài. |
| **Xa nhưng của mình** — dịch vụ của chính mình qua biên mạng (API nội bộ, microservice) | Định nghĩa một **port** (giao diện tại seam): module sâu giữ logic, phần vận chuyển mạng được tiêm vào dưới dạng adapter. Test dùng adapter trong bộ nhớ; chạy thật dùng adapter HTTP/queue. |
| **Bên ngoài thật** — dịch vụ bên thứ ba mình không kiểm soát (cổng thanh toán, nhà cung cấp API) | Module sâu nhận phụ thuộc đó qua một port được tiêm vào; test cung cấp adapter giả lập (mock). |

Kỷ luật đi kèm khi làm sâu:

- **Test thay thế, không xếp chồng.** Test đơn vị cũ viết cho các module nông trở thành rác một khi đã có test tại giao diện của module đã làm sâu — xoá chúng, viết test mới tại giao diện. Test phải khẳng định kết quả quan sát được qua giao diện, không khẳng định trạng thái bên trong; test nào phải sửa khi phần ruột đổi (mà hành vi không đổi) là test đang nhìn xuyên giao diện.

## Thiết kế hai lần (design it twice)

Ý tưởng đầu tiên hiếm khi là giao diện tốt nhất. Khi một quyết định giao diện đủ quan trọng, mở nhiều agent phụ song song, mỗi agent nhận cùng một bài toán nhưng một ràng buộc thiết kế cực đoan khác nhau:

- Agent 1: tối thiểu hoá giao diện — tối đa 1–3 điểm vào, đòn bẩy trên mỗi điểm vào là lớn nhất.
- Agent 2: tối đa hoá linh hoạt — nhiều trường hợp dùng và đường mở rộng.
- Agent 3: tối ưu cho người gọi phổ biến nhất — trường hợp mặc định phải tầm thường dễ.
- Agent 4 (nếu hợp): thiết kế quanh port & adapter cho các phụ thuộc xuyên seam.

Mỗi agent trả về: giao diện đầy đủ (kèm bất biến, thứ tự, kiểu lỗi), ví dụ cách người gọi dùng, phần ruột giấu được gì sau seam, chiến lược phụ thuộc/adapter, và đánh đổi. Sau đó trình bày lần lượt từng phương án, so sánh bằng ba thước: **độ sâu** (đòn bẩy tại giao diện), **tính khu trú** (thay đổi dồn về đâu), **vị trí seam**. Phải kết luận bằng một khuyến nghị có lập trường — phương án nào mạnh nhất, vì sao, và có nên lai ghép phần tử của các phương án không — chứ không dừng ở việc liệt kê thực đơn cho người dùng tự chọn.

## Ví dụ áp dụng: một hub công cụ có nhiều generator và một khâu kiểm tra hai tầng

Xét một hub gồm nhiều generator cùng sinh ra một loại sản phẩm số, cộng một khâu kiểm tra chất lượng chạy được ở hai tầng (một tầng nhẹ tại chỗ, một tầng đầy đủ trên máy chủ):

- **Hợp đồng generator** là một *giao diện*: mọi generator phải thỏa cùng một hợp đồng — nhận tham số đầu vào theo một khuôn chung, trả về sản phẩm kèm siêu dữ liệu theo một khuôn chung. Người gọi chỉ học hợp đồng một lần; mỗi generator giấu toàn bộ logic riêng sau nó. Đây là module sâu theo đúng nghĩa: hợp đồng nhỏ, phần ruột của từng generator lớn. Test viết tại hợp đồng — một bộ test hợp đồng chạy cho mọi generator — thay vì test xuyên vào logic riêng của từng cái.
- **Khâu kiểm tra** là một *seam thật* vì có hai adapter thật: tầng nhẹ chạy tại chỗ (nhanh, rút gọn) và tầng đầy đủ chạy trên máy chủ (dùng dữ liệu riêng giữ ở phía máy chủ). Người gọi chỉ biết giao diện của khâu kiểm tra; việc một lần kiểm tra đi qua adapter nào là chuyện sau seam. Theo nguyên tắc hai adapter, seam này trả lãi thật — và nó cũng là nơi dữ liệu có giá trị tích luỹ được giấu sau giao diện thay vì phơi ra phía client.
- Khi một generator mới hoặc một tầng kiểm tra mới được đề xuất, câu hỏi đầu tiên theo skill này không phải "viết thế nào" mà là: nó thỏa giao diện nào, ngồi tại seam nào, và có adapter thứ hai nào biện minh cho seam mới không.

## Kiểm chứng & giới hạn

- Kiểm một thiết kế vừa vẽ bằng bốn câu: phép thử xoá cho kết quả gì? Test có viết được tại giao diện mà không nhìn xuyên vào trong không? Mỗi seam có ít nhất hai adapter (thật hoặc đã có kế hoạch cụ thể) không? Người gọi phải học bao nhiêu thứ — con số đó có giảm so với trước không?
- Bộ từ này không tự nó sinh ra thiết kế tốt; nó chỉ làm cho tranh luận về thiết kế chính xác và kiểm chứng được. Quyết định cuối vẫn là phán đoán kỹ thuật trên ngữ cảnh cụ thể.
- Đừng áp máy móc cho code nhỏ, dùng một lần: một script vài chục dòng không cần bàn về seam. Skill này trả lãi ở những chỗ sẽ sống lâu và bị sửa nhiều lần.

## Điểm agent hay đoán sai

- Thay từ theo thói quen — gọi seam là "boundary", gọi giao diện là "API", gọi module là "service" — làm mất đúng thứ skill này tồn tại để giữ: một ngôn ngữ chung không trượt nghĩa giữa các phiên và giữa các agent.
- Đặt seam khắp nơi "để sau này linh hoạt": một seam chỉ có một adapter là lớp gián tiếp vô ích; nguyên tắc là hai adapter mới biện minh được seam.
- Đo độ sâu bằng tỉ lệ dòng code (ruột càng dài càng "sâu") — độ sâu là đòn bẩy tại giao diện, không phải kích thước phần ruột; phình ruột không làm module sâu hơn.
- Viết test xuyên qua giao diện vào chi tiết bên trong rồi kết luận module khó test — bề mặt test là giao diện; thấy cần nhìn xuyên vào trong thì xét lại hình dạng module trước.
- Dùng skill này như quy trình review hoặc quy trình viết test: nó chỉ cấp từ vựng và chuẩn; review đi qua `code-review`, viết test đi qua `tdd`.
