# Tổng hợp và chấm tín hiệu

Reference này phục vụ Bước 3 và Bước 5 của khung lõi trong `SKILL.md`:
cách chấm bằng chứng theo tín hiệu tương tác, cách tổng hợp theo cụm, và
khung phán đoán riêng của chế độ gợi ý. Hợp đồng đầu ra ở `SKILL.md` có
thẩm quyền cao hơn mọi mẫu trình bày trong file này.

## 1. Chiến lược cụm-trước

Tổng hợp diễn ra theo thứ tự cố định:

1. **Theo cụm trước.** Mỗi cụm là một câu chuyện. Viết câu chuyện của
   từng cụm từ các mục trong cụm, dẫn đầu bằng các cụm đa nguồn (cùng một
   câu chuyện xuất hiện độc lập trên nhiều nền tảng) — đó là bằng chứng
   tin cậy nhất của lượt chạy.
2. **Xuyên cụm sau.** Chỉ sau khi từng cụm đã rõ mới rút các mẫu hình
   chạy xuyên nhiều cụm (cùng một phàn nàn lặp lại ở ba câu chuyện khác
   nhau, một sự dịch chuyển cảm xúc chung). Mẫu hình xuyên cụm phải chỉ
   được về các cụm cụ thể làm bằng chứng, không đứng một mình.
3. **Trích "tiếng nói cộng đồng".** Trong mỗi cụm, bình luận đỉnh (được
   cộng đồng trong chính bài đó bình chọn cao nhất) và các bài đăng nổi
   bật của chính chủ thể là ứng viên trích dẫn nguyên văn. Toàn báo cáo
   tối đa khoảng sáu trích dẫn nổi bật đặt riêng dòng; trích dẫn khác ở
   lại trong thân đoạn kèm nguồn. Không trích bình luận yếu hay lạc đề
   chỉ để đủ số.

**Thẻ bất định phải sống sót qua khâu viết.** Cụm gắn thẻ `single-source`
(chỉ một nguồn) thì đoạn của nó nói rõ điều đó và giữ giọng dè dặt; cụm
`thin-evidence` (bằng chứng mỏng) chỉ được nhắc kèm cảnh báo, không được
nâng thành kết luận hay mẫu hình. Viết lại cho mượt mà không được phép
xoá thẻ bất định.

## 2. Trọng số theo nguồn và theo tín hiệu

- Nguồn **có tín hiệu tương tác** (Reddit, X, YouTube — nơi cộng đồng tự
  bình chọn cái đáng đọc) nặng hơn nguồn **không có tín hiệu** (tìm kiếm
  web thường): một thread được upvote cao là cộng đồng đã lọc giúp một
  vòng; một trang web đứng cao trong kết quả tìm kiếm thì chưa ai lọc.
  Ngoại lệ duy nhất: ở chế độ so sánh/gợi ý, một bài phân tích dài và sâu
  có trọng số ngang dữ liệu xã hội.
- Trong một bài, **bình luận đỉnh có thể nặng hơn thống kê của bài cha**:
  phản ứng được bình chọn cao nhất thường là nơi cộng đồng nói thật nhất.
- **Trọng số cụm trả lời:** khi nhiều người độc lập cùng khuyên một thứ
  trong cùng một thread hỏi-đáp (ai đó hỏi "dùng gì thay X?" và các trả
  lời độc lập hội tụ về cùng một đáp án), đó là dạng chứng thực cộng đồng
  mạnh nhất — nêu tường minh trong báo cáo, kèm thread gốc làm nguồn.
- **Bài đăng của chính chủ thể là bằng chứng hạng nhất** với chủ đề là
  người/công ty: tiếng nói của chính họ trong cửa sổ nặng hơn tường thuật
  của bên thứ ba về họ. Tương tác lặp lại giữa chủ thể và một tài khoản
  khác (trả lời, nhắc tên qua lại) là tín hiệu quan hệ đáng ghi nhận kể
  cả khi tương tác từng lần rất nhỏ.
- **Số sống thắng số bị trích lại**: số sao GitHub, tỉ lệ thị trường và
  mọi con số đọc trực tiếp được từ nguồn gốc trong lượt chạy này luôn
  thắng cùng con số đó khi nó xuất hiện trong bài viết của bên thứ ba.

## 3. Kỷ luật số đếm trong văn xuôi

Số tương tác (like, upvote, lượt xem, điểm) dùng để **chọn** bằng chứng,
hiếm khi để **nói**. Trong thân báo cáo, chỉ in một con số khi chính độ
lớn của nó là phát hiện: một phép so sánh ("gấp khoảng bốn lần lượt thích
của bài kế tiếp"), một tương phản, hoặc một bất ngờ. Ngoài các trường hợp
đó, dùng từ chỉ hạng ("bình luận được bình chọn cao nhất", "thread lớn
nhất tháng") hoặc bỏ hẳn con số. Con số nào ở lại thì làm tròn và chỉ
một con số tại một chỗ. Ba ngoại lệ không áp luật này: tỉ lệ % của thị
trường dự đoán, con số quy mô của thực thể (số sao, số người dùng) khi nó
là dữ kiện so sánh, và số đếm tin tuyển/hồ sơ ở hai chế độ tín hiệu theo
mẫu của hai reference đó.

## 4. Kỷ luật thị trường dự đoán (Polymarket)

Thị trường dự đoán là nơi người ta đặt tiền thật vào một kết quả — tỉ lệ
của nó cắt xuyên qua ý kiến suông và là một trong số ít tín hiệu "tiền
thật" đọc công khai được. Kỷ luật khi dùng:

- **Ưu tiên thị trường cấu trúc/dài hạn** hơn thị trường hạn chót gần:
  tỉ lệ vô địch cả mùa đáng tin hơn tỉ lệ thắng một trận tuần này; thay
  đổi chế độ đáng tin hơn một hạn chót tấn công gần; IPO/cột mốc lớn
  đáng tin hơn cập nhật nhỏ.
- Khi chủ đề là một kết quả trong một thị trường nhiều kết quả, nêu **tỉ
  lệ của chính kết quả đó kèm biến động điểm %** trong cửa sổ — không
  nói chung chung "Polymarket có thị trường về việc này".
- **Chỉ in tỉ lệ %.** Không bao giờ in khối lượng tiền, thanh khoản hay
  số tiền đặt — kể cả khi đọc được. Đây là luật cứng, không có ngoại lệ
  trình bày.
- Thị trường liên quan trực tiếp tới một câu chuyện trong báo cáo thì tỉ
  lệ của nó đi kèm đoạn câu chuyện đó; đoạn văn nói thị trường đang định
  giá điều gì, con số nằm ở dòng tỉ lệ riêng, không lặp lại trong câu chữ.

## 5. Chế độ gợi ý — chấm theo chất lượng tín hiệu

Bệnh chết người của truy vấn gợi ý là **đếm số lần nhắc thay cho phán
đoán**: tần suất xuất hiện thưởng cho cái đã phổ biến sẵn, hiếm khi là
cái thật sự được khuyên dùng. Trước khi xếp hạng, tách hai đống:

- **Tồn tại** (exists): nhắc tới mô tả thuần, nội dung quảng cáo, quán
  tính từ tài liệu huấn luyện, giáo trình khoá học, bài "học X trước"
  không có gì đặt cược. Đống này chỉ được vào mục "Cũng được nhắc tới" ở
  cuối, mỗi mục một dòng lý do vì sao nó là nhắc-tới chứ không phải
  được-chọn.
- **Được khuyên** (recommended): lựa chọn có lý do từ tiếng nói có thứ
  đặt cược vào kết quả — người thực hành đang dùng thật, chuyên gia đã
  chuyển đổi, nghiên cứu trường hợp có số đo. Chỉ đống này được xếp hạng
  ở phần chính.

**Bảng trọng số chất lượng tín hiệu** (giữ sát ý khung gốc của
recommendations.md trong repo nguồn, ghi công ở dấu nguồn của `SKILL.md`):

| Bậc | Loại tín hiệu | Trọng số |
|---|---|---|
| 1 | Lời chứng người thực hành — "tôi đang dùng X và đây là lý do", kèm lý do cụ thể, số phiên bản, chi tiết quy trình | 5 |
| 2 | Chuyên gia đổi phe / động thái của người có thẩm quyền — người trong ngành công khai chuyển sang, chọn, hoặc hậu thuẫn một lựa chọn | 4 |
| 3 | Tuyên bố đo được — con số cụ thể, benchmark, bằng chứng đã chạy thật ở quy mô (ví dụ "giảm 43,7% độ trễ", "đang chạy production tại A và B") | 4 |
| 4 | So sánh có lý do — phân tích đặt cạnh nhau, nêu rõ đánh đổi | 3 |
| 5 | Mẫu lặp qua nhiều nguồn độc lập — nhiều tiếng nói không liên quan hội tụ về cùng một lựa chọn | 2 |
| 6 | Nhắc tới mô tả thuần — "X là một framework" (nói về sự tồn tại, không phải lời khuyên) | 1 |
| 7 | Quảng cáo / câu caption khoá học — "comment CODE để nhận khoá của tôi" | 0 — loại hẳn, không đếm |

Ba luật xếp hạng đi kèm bảng:

- **Dẫn đầu bằng biến động 30 ngày, không phải vị thế vốn có.** Cái thú
  vị là chuyển động: ai đang chuyển sang, tín hiệu ngược dòng nào mới
  xuất hiện. Kẻ dẫn đầu cố hữu mà không có chuyển động gì trong cửa sổ
  là mục chân trang, không phải tiêu đề.
- **Chia câu hỏi con khi bằng chứng ủng hộ.** Truy vấn gợi ý thường tách
  thành 2–4 câu hỏi con theo trường hợp dùng (tốt nhất cho production,
  tốt nhất để học, tốt nhất theo benchmark…). Đừng ép mọi lựa chọn vào
  một bảng xếp hạng duy nhất nếu các trường hợp dùng thật sự khác nhau.
- **Mỗi mục bắt buộc có dòng "Tiếng nói"** nêu nguồn thật của chính lượt
  chạy này (tài khoản, cộng đồng, ấn phẩm). Không có tiếng nói truy vết
  được thì mục đó không lên bảng. Không bao giờ bịa tiếng nói, và không
  bắt buộc phải có nguồn X mới trình bày được gợi ý có nguồn khác đỡ.
- **Đọc cả phản tín hiệu.** Nếu trong bằng chứng có tiếng nói cảnh báo
  chính thước đo này bị lệch (ví dụ "mọi người chọn X vì dữ liệu huấn
  luyện thiên về X chứ không phải vì X tốt nhất"), phải nêu cảnh báo đó
  trong báo cáo — nó là dữ kiện về độ tin cậy của toàn bộ bảng xếp hạng.
- **Stress-test lựa chọn đầu bảng** trước khi chốt: "bằng chứng của lượt
  chạy này có bảo vệ được lựa chọn này trước một chuyên gia hoài nghi
  không?" Không bảo vệ được thì xếp hạng lại.

## 6. Mẫu đầu ra

**Mẫu xung nhịp chuẩn** (sau khi đã áp Hợp đồng đầu ra ở `SKILL.md`):

```
Xung nhịp 30 ngày: {chủ đề} — cửa sổ {ngày bắt đầu} đến {ngày kết thúc}

**{Tiêu đề cụm 1 — câu chuyện lớn nhất}** — {1–3 câu: cộng đồng đang nói
gì, theo {nguồn kèm URL}}. {Trích dẫn bình luận đỉnh nếu có, kèm nguồn.}

**{Tiêu đề cụm 2}** — {nội dung, kèm nguồn}. {Dòng tỉ lệ thị trường dự
đoán nếu thị trường liên quan trực tiếp.}

...

Mẫu hình chính:
1. {Mẫu hình xuyên cụm} — theo {nguồn mạnh nhất}
2. {Mẫu hình} — theo {nguồn}

Phần chưa phủ được:
- {Nguồn/trạng thái: lỗi, không đọc được, ngoài phạm vi}
- {Tín hiệu không đọc được và giới hạn nó áp lên kết luận}
```

**Mẫu gợi ý:**

```
{Chủ đề} — gợi ý theo tín hiệu cộng đồng, cửa sổ 30 ngày

**{Lựa chọn 1}** — {một dòng vì sao nó đứng đầu, dựa trên tín hiệu mạnh
nhất}
- Bằng chứng: {lời chứng / con số đo được / động thái chuyên gia — trích
  đúng tín hiệu thật}
- Hợp nhất cho: {trường hợp dùng cụ thể}
- Tiếng nói: {nguồn thật của lượt chạy}

**{Lựa chọn 2}** — {cùng khuôn}

Cũng được nhắc tới (tồn tại, không được khuyên): {từng mục một dòng lý
do}.

Phần chưa phủ được: {như mẫu chuẩn}
```

Tiêu đề đoạn phải cụ thể và có tính tin tức ("Bản BULLY ra mắt và đang
chiếm sóng", "Người dùng châu Âu quay lưng sau bản cập nhật giá"), không
chung chung ("Ra mắt album", "Cập nhật tour"). Tự kiểm trước khi chốt
báo cáo: phần thân có khớp với cái bằng chứng *thật sự nói* không — nếu
thấy mình đang chiếu kiến thức nền của bản thân thay cho bằng chứng của
lượt chạy, viết lại đoạn đó.
