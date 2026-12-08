# Chế độ so sánh

Đọc khi truy vấn là so sánh ("A vs B") hoặc khi người dùng muốn biết đối
thủ của một chủ thể là ai. Chế độ này so **tiếng nói cộng đồng** về các
thực thể trong cửa sổ 30 ngày — không so offer, giá hay định vị; việc đó
thuộc về `competitor-profiling`. Khung lõi và Hợp đồng đầu ra ở `SKILL.md` vẫn
áp đầy đủ; file này chỉ thêm giao thức đối xứng, giao thức phát hiện đối
thủ và mẫu đầu ra so sánh.

## 1. Giao thức đối xứng

Nguyên tắc nền: **mỗi thực thể chạy cùng một quy trình** — phân giải
thực thể riêng (mục 4 ở `references/ma-tran-nguon-va-ke-hoach.md`), cùng
ma trận nguồn, cùng cửa sổ, cùng kỷ luật chấm tín hiệu. Ba hệ quả:

- Kế hoạch truy vấn có một bộ truy vấn con cho mỗi thực thể, đối xứng về
  cấu trúc; câu tìm kiếm của mỗi thực thể kèm hạng mục sản phẩm của nó.
- **Bằng chứng của một phía mỏng hơn hẳn là tín hiệu lỗi quy trình,
  không phải kết luận.** Nếu một thực thể cho ra ít bằng chứng hơn hẳn
  các thực thể còn lại, giả thuyết đầu tiên phải là bước phân giải của
  thực thể đó chưa đúng hoặc chưa đủ (sai tài khoản, thiếu cộng đồng,
  neo sai) — làm lại bước phân giải trước khi được phép kết luận "cộng
  đồng ít nói về phía này".
- Sau các lượt theo thực thể, chạy hai tìm kiếm bổ sung đối đầu trực
  tiếp: "{A} vs {B} comparison" và "{A} vs {B} which is better" (đi
  trong ngân sách bổ sung ở Bước 3) — chúng bắt các bài đối đầu mà lượt
  theo từng thực thể có thể bỏ sót. Bài phân tích đối đầu dài và sâu có
  trọng số ngang dữ liệu xã hội trong chế độ này.

## 2. Phát hiện đối thủ (khi người dùng chưa nêu tên)

Giao thức bốn bước:

1. **Tìm phát hiện** qua lượt tìm kiếm tách biệt: "{topic} competitors"
   và "{topic} alternatives". Lấy mặc định **2 đối thủ ngang hàng** —
   cộng chủ thể thành so sánh ba bên.
2. **Phân giải thực thể cho cả chủ thể lẫn từng đối thủ**, cùng một
   chuẩn như nhau.
3. **Dựng chủ đề dạng "A vs B vs C"** và chạy giao thức đối xứng.
4. Trong lúc gom cộng đồng cho mỗi thực thể, cộng thêm 2–3 **cộng đồng
   ngang hàng theo ngành** — nơi thảo luận kỹ thuật của cả ngành diễn ra
   chứ không chỉ của một sản phẩm: nguồn tìm tươi trong lượt chạy đi
   trước, cộng đồng ngang hàng cộng sau theo thứ tự liên quan, khử trùng
   không phân biệt hoa thường, trần tổng 10 cộng đồng mỗi thực thể.
   Ngành chưa từng gặp thì ngoại suy theo cùng tinh thần: chọn 2–3 cộng
   đồng liên sản phẩm sôi động nhất nơi người dùng của ngành đó trao đổi
   kỹ thuật. Không dùng bảng cộng đồng cố định — cộng đồng phải được tìm
   tươi trong lượt chạy.

Kỷ luật cứng: **không có nguồn phát hiện thì hỏi người dùng nêu tên đối
thủ — tuyệt đối không tự bịa đối thủ.** Một đối thủ bịa ở bước này làm
toàn bộ báo cáo thành hư cấu có trích dẫn.

## 3. Đối chiếu pitch với xung nhịp

Mỗi thực thể được mô tả như **nó tự giới thiệu hôm nay** — theo định vị
đọc từ trang chính chủ trong chính lượt chạy này (khối phân giải ở
reference nguồn và kế hoạch), không bao giờ từ trí nhớ. Từ đó, một phép
đối chiếu được phép, với ba điều kiện chặt:

- Chỉ khi bằng chứng của tháng này **trực tiếp** chạm tới định vị: ủng
  hộ một tuyên bố cụ thể, phản bác một tuyên bố cụ thể, hoặc cuộc trò
  chuyện đang xoay đúng quanh mặt đất mà định vị chiếm. Khi đó viết
  **một câu** trong mục của thực thể đó, neo vào mục bằng chứng thật có
  tương tác tốt, nêu tên bề mặt nó xuất hiện mà không gắn con số.
- Xung nhịp **không liên quan** tới định vị (đúng thực thể nhưng bàn
  chuyện định vị không nói tới) thì **im lặng** — không viết gì về định
  vị cho thực thể đó. Một kết nối gượng ép tệ hơn sự im lặng.
- **Khớp độ cao:** kiểm tuyên bố *cụ thể* ("không cần cấu hình", "nhanh
  nhất", một con số uptime) bằng thread *cụ thể*; không bao giờ chấm một
  khẩu hiệu rộng ("hạ tầng tài chính") bằng một thread lẻ — nó quá rộng
  để trúng hay trượt. Mọi phát biểu giữ trong khung cửa sổ ("cuộc trò
  chuyện tháng này"), không dùng động từ xu hướng dài hạn mà một cửa sổ
  30 ngày không đỡ nổi ("đang thua trong cuộc chiến tường thuật").
  Không đọc được định vị trong lượt chạy thì bỏ cả hai cách dùng cho
  thực thể đó — không bù bằng trí nhớ.

## 4. Mẫu đầu ra so sánh

```
# {A} vs {B} [vs {C}]: Cộng đồng nói gì — cửa sổ 30 ngày

## Phán quyết nhanh

{Một đoạn: các thực thể này là đối thủ trực tiếp hay các lớp của cùng
một chồng (stack — tập hợp các công cụ được dùng chồng lên nhau cho một
việc)? Ai đang trội, ai đang thách thức? Nêu con số quy mô so sánh được
của từng thực thể ngay trong đoạn (số sao sống, số người dùng công khai).
Kết bằng một trích dẫn cộng đồng tiêu biểu nắm được cách cộng đồng nhìn
mối quan hệ này, kèm nguồn.}

## {Thực thể 1}

**Cảm xúc cộng đồng:** {Tích cực / Trộn / Tiêu cực / Nhiệt / …} ({số}
lượt nhắc trở lên trên {danh sách nguồn})

{Câu đối chiếu pitch–xung nhịp một câu, chỉ khi mục 3 cho phép; không
có thì bỏ hẳn, không để dòng giữ chỗ.}

**Điểm mạnh (cộng đồng khen)**
- {Điểm cụ thể, kèm nguồn cho từng điểm}
- …

**Điểm yếu (phàn nàn phổ biến)**
- {Phàn nàn cụ thể, kèm nguồn}
- …

## {Thực thể 2}

{Cùng khuôn.}

## Đối đầu

| Trục | {Thực thể 1} | {Thực thể 2} | {Thực thể 3} |
|---|---|---|---|
| Nó là gì | … | … | … |
| {Trục phù hợp loại chủ đề: triết lý, kỹ năng, bộ nhớ, bảo mật, hợp nhất cho…} | … | … | … |
| Hợp nhất cho | … | … | … |

## Kết luận chọn

**Chọn {Thực thể 1} nếu** {trường hợp dùng / hồ sơ thoải mái / đánh đổi
cụ thể}. {Một câu đỡ bằng bằng chứng, kèm nguồn.}

**Chọn {Thực thể 2} nếu** {…}

## Hệ sinh thái đang hội tụ

{Một đoạn: mẫu hình kết hợp nào cộng đồng đang hội tụ về (dùng A cho
việc này, B cho việc kia), kèm nguồn cụ thể. Nếu dữ liệu không ủng hộ
một mẫu hội tụ nào, viết thẳng "Chưa thấy mẫu hội tụ nào kết tinh trong
cửa sổ này" thay vì bịa.}

Phần chưa phủ được: {theo Hợp đồng đầu ra}
```

Quy tắc điền bảng đối đầu: mỗi ô 5–15 từ; hàng "Nó là gì" bám định vị đã
đọc trong lượt chạy; trục không áp dụng cho loại chủ đề này thì ghi
"không áp dụng" hoặc thay bằng trục hợp loại — không bao giờ bịa số cho
đủ bảng. Không gắn số like/upvote/lượt xem vào trích dẫn và ghi nguồn
trong mẫu này (kỷ luật số đếm ở reference tổng hợp); con số quy mô của
thực thể thì ở lại vì chúng là dữ kiện so sánh.

Không dùng cho chế độ này: nhãn văn xuôi "What I learned:" của mẫu
chuẩn, đoạn dẫn đầu in đậm kiểu mẫu chuẩn thay cho các mục trên, và danh
sách "mẫu hình chính" đánh số — chế độ so sánh đã có Điểm mạnh/Điểm yếu
theo thực thể và đoạn hội tụ làm phần tổng hợp của nó.
