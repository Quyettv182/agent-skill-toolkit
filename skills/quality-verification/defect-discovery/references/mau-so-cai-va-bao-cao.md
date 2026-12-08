# Mẫu sổ cái, gói bàn giao và báo cáo 4 pha

> Reference của skill `defect-discovery`. Các mẫu ở đây là dạng điền-thật dùng trong một lượt rà soát: giữ kết quả trong một thư mục sổ ở workspace của đối tượng, dạng `code-audit-YYYYMMDD/`. Mọi mẫu đều theo luật chung của quy trình: một ô trống trong sổ là chưa xong; số lượng luôn nêu theo hai lớp đếm (mục có bằng chứng / hồ chưa xác nhận); và mọi bản ghi hoàn thành phải được đọc lại tới dòng cuối kèm tổng số byte và nội dung phần đuôi trước khi tuyên bố trọn.

## 1. Sổ hàm đã đổi (changed-function ledger)

Dựng đầy đủ cho mọi hàm mới thêm hoặc đã đổi trong diff — không chỉ các hàm gây chú ý. Hợp đồng của mỗi hàm ghi như một mệnh đề; docstring và comment là *nguồn của mệnh đề*, không phải bằng chứng. Điều kiện hoàn thành: mọi dòng có đủ ba cột cuối (hợp đồng / ca biên / kết quả).

| # | Hàm (file:dòng) | Hợp đồng dạng mệnh đề (đầu vào chấp nhận · xử lý khi từ chối · khoảng giá trị trả về · exception được phép rò · bất biến duy trì) | Thao tác theo thứ tự tính giá trị (cộng/biến đổi/so sánh/tham chiếu/lời gọi trước điều kiện, gồm phạm vi ngắn mạch và bắt exception) | Ca biên đã suy (rỗng · min · max · ngay trước/đúng tại/ngay sau biên · tổ hợp vượt khoảng biểu diễn) | Kết quả tính thử |
|---|---|---|---|---|---|
| 1 |  |  |  |  |  |

Ghi chú vận hành:

- Ca biên suy từ *kiểu và thao tác* của chính hàm, không suy từ ca mẫu mà thay đổi mô tả.
- Một dòng thiếu ca biên hoặc kết quả thì cả sổ chưa xong; không đóng mục bằng thành công của ca đại diện.
- Sổ này là đầu vào cho lượt đọc thứ hai theo hướng thất bại và cho xử lý từng đối tượng liệt kê ở Bước 1.

## 2. Sổ phụ thuộc (dependency ledger)

Đi cặp với sổ hàm đã đổi. Với các hàm và lớp *không đổi* mà thay đổi tham chiếu tới, viết tóm tắt hợp đồng bằng câu tuyên bố ngắn và chốt chúng làm tiền đề phân xử. Điều kiện hoàn thành giống sổ hàm đã đổi: một ô trống là chưa xong.

| # | Hàm/lớp không đổi (file:dòng) | Đầu vào chấp nhận | Giá trị trả về | Thay đổi trạng thái | Exception | Danh tính phạm vi và thực thể |
|---|---|---|---|---|---|---|
| 1 |  |  |  |  |  |  |

## 3. Sổ rà soát của Pha 1 (audit ledger)

Một file cho cả lượt đạo xuất, giữ các bản ghi sau:

- **Định nghĩa tập đối tượng:** đã gồm gì / đã loại gì và vì sao; chế độ đã khai (1 hay 2); lượt đầu là lần theo hành vi hay quét trích xuất theo lớp.
- **Tài liệu mô hình kỳ vọng:** mục đích thay đổi, hành vi trước, hành vi kỳ vọng sau, khoảng sai lệch chấp nhận được.
- **Mức độ hiểu theo vùng:** Full / Focused / Partial / Shallow (Shallow gập vào vùng chưa kiểm chứng khi báo cáo).
- **Đầu ra liệt kê cơ học (Bước 1):** đầu ra thật của grep/liệt kê, kèm một dòng "vùng liệt kê có thể bỏ sót (âm tính giả)".
- **Dòng xử lý cho từng đối tượng liệt kê:** mỗi đối tượng một dòng riêng (cấm gộp vào finding hay hồ sơ kiểm chứng khác), mang đúng dạng bằng chứng loại câu hỏi của nó đòi:
  - *Tham chiếu:* liệt kê các vị trí gán của mối nối, hoặc kết quả phân giải bằng thực thi (đối chiếu tĩnh một mình không tính là xử lý).
  - *Điều kiện từ chối:* kết quả tính riêng điều kiện đó tại các đầu vào biên (kết quả của điều kiện khác cùng hàm không thay thế được).
  - *Tập lưu giữ:* liệt kê vị trí thêm vào và vị trí xoá; vắng vị trí xoá tự nó đăng ký thành finding (không để thành "chưa kiểm chứng").
  - *Câu hỏi tồn tại* (mối nối, đường xoá, đường tới được có tồn tại không): chốt được từ code, nên "không có tư liệu nên chưa kiểm chứng" không được chấp nhận làm xử lý; chỉ các câu hỏi lệ thuộc sự tồn tại thật của môi trường hay sản phẩm thật mới được để chưa kiểm chứng vì thiếu tư liệu.
  - *Độ phủ:* kết quả dựng tập cần thiết một cách độc lập (từ phụ thuộc thật, lời gọi và lần đọc đầu vào — không từ danh sách đối tượng đang kiểm chứng, sổ đăng ký hay bảng khoá) và xác nhận nó được chứa trong tập đối tượng; khớp giá trị ghi với vật thật (gồm khớp hash và byte) là bằng chứng cho một câu hỏi khác, không tính là xử lý độ phủ.
- **Đánh giá vòng tin cậy liệt kê:** với các ứng viên đã liệt kê và phân tích, phía phân xử ghi "hữu ích / nhiễu"; mẫu liệt kê tỉ lệ nhiễu cao thì sửa hoặc cho nghỉ.
- **Thứ tự đọc:** thứ tự đã đọc, vị trí từng vùng (nửa đầu / nửa sau), vùng nửa sau có thành đối tượng của lượt hai không.
- **Hồ sơ kiểm chứng của từng khẳng định:** khẳng định / vết lần xuôi / lần tìm phản ví dụ / kết luận và điểm chưa xác nhận.
- **Bảng phân tuyến:** vùng + góc nhìn (người dùng / người vận hành / kẻ tấn công / người sửa sau này / người dùng hạ lưu) cho từng tuyến; điều kiện bắt đầu lượt đầu: "tư liệu và ngữ cảnh đã sẵn sàng".
- **Kiểm kê tính chẩn đoán được (§1.6):** mỗi nút khung tập đối tượng của kiểm cuối phân loại đọc-được / đọc-được-một-phần / không-đọc-được; nút không đọc được hoặc đã nhận bản ghi bổ sung (bản ghi không tốn theo vận hành, nêu tên đầu vào thiếu hay điều kiện đang chờ, và xây vào sản phẩm phát hành vĩnh viễn) hoặc mang lý do đã nêu.

## 4. Mẫu finding

Mỗi finding đăng ký ngay khi quan sát được, trước phân loại và trước đánh giá tác động:

```
ID: <số hiệu ổn định, không đánh số lại>
Vị trí: <file:dòng hoặc cơ chế>
Lớp lỗi: <mục của ma trận, hoặc "ngoài ma trận">
Trục hình dạng (Chế độ 2): <có lan thành dừng toàn hệ thống / tiến trình phụ dừng lõi / trạng thái chưa kiểm chứng bị coi đã chốt / không>
Phán quyết tồn tại: <điều kiện xảy ra · cơ chế · sai lệch so với kỳ vọng · căn cứ>
Bằng chứng: <test tái hiện đỏ / đoạn code trích / dấu thời gian log / kết quả đo — hoặc "chưa có" → hồ chưa xác nhận>
Tái hiện: <quy trình tái hiện, hoặc lý do không tái hiện được>
Phân loại: <hồi quy / tiềm ẩn — phán bằng đối chiếu phía nền, không bằng ấn tượng>
Đánh giá tác động (trường riêng, phán quyết riêng): <…>
Kiểm thăng hạng lúc phát sinh: <đã chứng minh / đóng bằng đo lường / chưa xác nhận>
Kiểm tổ hợp lúc phát sinh: <…>
Kiểm bản sửa sẵn có: <chưa có / trùng với bản sửa X / khác lỗi cùng vị trí với bản sửa X>
Trạng thái: <ứng viên / đã thăng / đóng-không-phải-lỗi (kèm một trong ba căn cứ đóng) / …>
```

Đóng một mục là không-phải-lỗi chỉ bằng một trong ba: bác bỏ cơ chế, sửa cách hiểu hợp đồng, hoặc căn cứ được đặc tả cho phép. Độ nhỏ của tác động không đóng được mục; trường hợp đó ghi "có lỗi, ưu tiên thấp (kèm đánh giá tác động)".

## 5. Gói bàn giao Pha 1 → Pha 2

Gói thiếu một thành phần là gói chưa trọn; phía nhận trả lại và ghi thiếu sót là lỗi đạo xuất.

- [ ] **Tập đối tượng đã liệt kê, nối bằng chứng** — mỗi mục một tạo tác bằng chứng; mục thiếu bằng chứng tách vào hồ chưa xác nhận; số lượng nêu theo hai lớp.
- [ ] **Hồ sơ cổng ứng viên** cho từng mục đã thăng — kết quả kiểm bản sửa sẵn có (trùng lặp tìm thấy hoặc phân biệt cùng-vị-trị) và bản ghi thăng hạng/tổ hợp ba lớp.
- [ ] **Tuyên bố độ phủ** — phương pháp đã dùng + khoảng phủ từng phương pháp; phương pháp không dùng + lý do; vùng chưa kiểm chứng + thứ cần để khép; bản ghi định nghĩa tập đối tượng (gồm gì, loại gì, vì sao).
- [ ] **Kiểm kê tính chẩn đoán được** — mọi nút phân loại ba mức, kèm bản ghi đã thêm hoặc lý do của từng nút không đọc được.

## 6. Bản ghi Pha 2 (chuẩn bị)

- **Tập đối tượng đã chốt:** thân danh sách (chỉ mục có bằng chứng) và hồ chưa xác nhận, đếm khớp cơ học hai lớp với thân danh sách; số hiệu mục ổn định; thay đổi danh sách dạng diff.
- **Lớp lỗi hành vi:** kiểm kê đại lượng quan sát được (con trỏ tiến trình, trường độ trễ, bộ đếm, dấu thời gian), mỗi đại lượng đã thành mục kèm tiêu chí chấp nhận dạng đo trên dạng cuối (tách hình dạng bình thường khỏi bệnh lý), hoặc bị loại kèm lý do.
- **Đặc tả vật liệu theo từng đề xuất:** đầu vào/trạng thái fixture phải trình được, đại lượng quan sát phải phơi ra, khoảng thực thi driver phải phủ.
- **Kiểm phụ thuộc hợp đồng:** liệt kê luồng bằng chứng giữa các thành phần cho các bản sửa đổi cổng/điều kiện chứng minh/phán quyết độ phủ; xác nhận không chu trình; các diễn đạt lại mục đích → điều kiện chấp nhận có bị yếu đi thì nêu thành mục phán quyết.
- **Danh sách phản ví dụ đóng băng:** mọi phản ví dụ tích luỹ (lỗi đã tái hiện, khẳng định đã bác bỏ, lỗi thoát đã phân tích) + tập hồi quy vĩnh viễn (test đỏ trên bản lỗi, xanh trên bản sửa; lỗi không tái hiện được thì lý do thay test).
- **Định nghĩa đạt:** suy từ mục đích chính; mọi con số mới có suy dẫn từ cấu trúc hoặc đo thật; không cổng tự chế.
- **Danh sách mục cần phán quyết:** gom một lần cho mọi pha còn lại.

## 7. Bản ghi Pha 3 (sửa)

- **Bản ghi triển khai theo gói:** thay đổi nhỏ nhất đóng đầu-cuối trên khoảng nào; cơ chế mới (nếu có) kèm 4 điều kiện nhận vào; phạm vi theo dạng anh em của nguyên nhân gốc; test ghim ngữ nghĩa cũ bị quét vào phạm vi.
- **Probe chấp nhận dựng trước sửa:** mỗi mục có probe chạy trên cây chưa sửa, tập đỏ ghi lại; probe không đỏ trên dạng hỏng đã sửa/thay trước khi viết.
- **Vật liệu xây dựng của phía sửa:** probe/test dùng để mài (ghi rõ: không phải phán quyết, không trích làm nghiệm thu).
- **Yêu cầu vật liệu phát sinh:** vật liệu nào, dạng nào, cho phán quyết nào; đã cấp trong một đợt hay chưa.
- **Lượt đối kháng giai đoạn đề xuất:** dạng đã dùng (review ngoài / phía giám sát tự thực thi kèm ghi giảm độc lập), độ lệch so với kế hoạch tác giả và lý do nhận theo từng điểm; điểm chưa quyết trong thiết kế đã quyết hay đã ghi giới hạn chấp nhận; trích xuất bài học theo sự kiện khi review bắt được kế hoạch tốt hơn.
- **Đóng băng ứng viên:** điểm đóng băng, số cơ chế của chương trình tại điểm đóng băng kèm lý do nếu tăng.

## 8. Bản ghi Pha 4 (kiểm cuối)

- **Điều tra khung:** khung đã sinh (5 khung đứng, cộng/trừ kèm lý do), tổng số ô từng khung, ô đã phán, danh sách ô chưa phán.
- **Chân tương đương vi phân:** tập đối tượng phủ sinh cơ học; mọi khác biệt phân loại có ý đồ (lần về mục sửa) / không ý đồ (finding); vùng dùng quan hệ biến hình thay oracle và lý do; phần dư chưa kiểm chứng có tên.
- **Lượt đối kháng nhắm khung:** khung bị tấn công, chiều bị cho là sinh quá hẹp, kết quả.
- **Bước tấn công trước khi đóng:** mục ngoài tập đối tượng đã thử dựng (trạng thái / chu trình chờ / điểm phát / lần đọc định danh / hình dạng đầu vào), do ngữ cảnh không sinh tập đối tượng thực hiện; kết quả — dựng được (quay lại sinh lại tập đối tượng) hoặc không dựng được kèm các lần thử đã ghi.
- **Bản ghi hội tụ:** theo từng nhóm — finding mới phân loại chiều mới / dạng mới / đóng; lỗi đưa vào kèm mẫu số theo phiên bản đóng băng (dư mở đầu, thêm, đóng, mở lại, đưa vào theo gói; nháp đầu và lượt sửa đếm riêng; nguồn gốc không biết đếm riêng); mỗi finding về sau ghi hai trục nguồn gốc × vì sao qua được.
- **Phán quyết theo giai đoạn:** Giai đoạn 1 đóng phạm vi sửa / Giai đoạn 2 sẵn sàng hành vi / Giai đoạn 3 sẵn sàng vận hành thật — kết quả chưa thực thi, không so được, không quyết được ghi lớp riêng, không cộng thành không.

## 9. Mẫu báo cáo tổng (4 pha)

```
# Báo cáo rà soát <đối tượng> — <ngày>
Chế độ: <1 diff review / 2 toàn codebase> · Phạm vi: <định nghĩa tập đối tượng: gồm gì, loại gì, vì sao>

## Finding
<danh sách theo mẫu finding ở mục 4, kèm mức nghiêm trọng và (Chế độ 2) trục hình dạng>

## Phương pháp và độ phủ
- Phương pháp đã dùng + khoảng phủ từng phương pháp: <…>
- Lượt đầu: <lần theo hành vi / quét trích xuất theo lớp + danh sách lớp nếu là trích xuất>
- Phương pháp KHÔNG dùng + lý do: <…>
- Phân biệt: <n finding từ ước lượng tĩnh / m finding chứng minh bằng chạy thật; hiệu quả kiểm chứng động nêu bằng số và nội dung lỗi duy nhất xác nhận kèm quy trình tái hiện; số liệu phủ nếu có ghi "giá trị tham khảo cho vùng đã tới">
- Mức độ hiểu theo vùng: <…; vùng Shallow đã gập vào vùng chưa kiểm chứng>
- Đếm theo loại: <x lỗi chức năng / y lỗi khả-năng-tiến-hoá>

## Vùng chưa kiểm chứng
<vùng + thứ cần để khép từng vùng; không làm tròn thành "không vấn đề">

## Bản ghi pha (chương trình sửa)
- Pha 2: <tập đối tượng chốt hai lớp đếm · yêu cầu vật liệu đã nêu/đã cấp · mục phán quyết và xử lý>
- Pha 4: <điều tra khung: khung đã sinh, tổng ô, ô đã phán, ô chưa phán · kết quả bước tấn công trước khi đóng>
- Hội tụ: <phân loại theo nhóm · lỗi đưa vào kèm mẫu số và trục nguồn gốc>
- Điểm cố định: <hành vi tham chiếu, danh sách mục đã đóng, quyết định đã ghi, bất biến lõi> + <mọi thay đổi phạm vi đã chấp nhận so với nó>

## Đọc lại bản ghi
<đã đọc lại tới dòng cuối: tổng số byte = …, nội dung phần đuôi = "…">
```

Giữ toàn bộ sổ và báo cáo trong thư mục `code-audit-YYYYMMDD/` ở workspace của đối tượng. Nếu có thiếu sót quy cho cách làm của chính phía rà soát, đăng ký nó vào bản ghi cải tiến vận hành.
