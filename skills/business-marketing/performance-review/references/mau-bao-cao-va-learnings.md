# Mẫu báo cáo và sổ learnings

Nạp file này ở Pha 4 của `performance-review` (ghi learnings, viết báo cáo) và trong chế độ MONTHLY. Mọi tên, con số trong mẫu là minh hoạ.

## 1. Khung báo cáo rà soát (chế độ thường)

```markdown
## RÀ SOÁT HIỆU QUẢ: <phạm vi — chiến dịch / kênh / kỳ>
<ngày> · rà soát cho <mục đích một dòng>

### Điểm nghẽn
<Một đoạn: tầng nào rò nặng nhất so với mức đạt được của nó, con số của kỳ,
phân loại — vấn đề traffic / chuyển đổi / offer. Đây là tiêu đề của toàn bộ chẩn đoán.>

### Hành động khuyến nghị
1. <Hành động xử lý điểm nghẽn — bằng chứng một dòng + skill thực thi>
2. <Hành động — bằng chứng + skill>
3. <Hành động hoặc khuyến nghị đo lường — bằng chứng + skill>
(tối đa 5; mỗi hành động phải chạy được ngay mà không cần nghĩ thêm)

### Ghi chú theo kênh
- <Kênh>: <2–3 chỉ số đáng kể, hướng so với kỳ trước, phán bằng ngôn ngữ
  ba phán quyết: rõ ràng thắng / nghiêng về / chưa biết được>

### Dự đoán đối chiếu thực tế
- Sai: <dự đoán nào bị bác bỏ, dữ kiện nào bác bỏ nó> (liệt kê trước)
- Đúng: <dự đoán nào được xác nhận>
- Không kiểm chứng được: <gộp một dòng — cái nào không có dữ kiện chạm tới, vì sao>

### Nguồn và giả định
<Tối đa ~10 dòng theo mẫu ở references/nguon-du-kien-va-do-phu.md, mục 5>

### File đã ghi
- <đường dẫn báo cáo> · learnings: +<n> mục · <worksheet/gold case nếu có>
```

## 2. Khung báo cáo tháng (chế độ MONTHLY)

```markdown
## RÀ SOÁT HIỆU QUẢ THÁNG: <Tháng YYYY>
<ngày> · bản đọc tháng, so với <tháng trước>

### Điểm nghẽn
<Một đoạn như trên>

### Hành động khuyến nghị
<Xếp hạng như trên; hành động số 1 xử lý điểm nghẽn>

### Khuyến nghị tháng trước: đã làm / chưa làm
- <Khuyến nghị> — <đã làm: bằng chứng trong dữ kiện kỳ này / chưa làm: ghi nhận, không cằn nhằn>

### Ghi chú theo kênh
<Như khung thường, thêm hướng thay đổi so với tháng trước cho từng kênh có dữ kiện>

### Dự đoán đối chiếu thực tế
<Sai trước, đúng sau, mỗi cái một dòng; không kiểm chứng được gộp một dòng>

### Nguồn và giả định
<Tối đa ~10 dòng>
```

Tháng mỏng thì báo cáo ngắn tương ứng. Không độn chữ cho đủ khung: mục nào không có dữ kiện thì ghi một dòng "không có dữ kiện kỳ này" rồi đi tiếp.

## 3. Sổ learnings — định dạng và thanh ghi

Vị trí: file learnings của sản phẩm theo quy ước của `product-marketing` (trong thư mục goal của sản phẩm). Cấu trúc ba mục: `## Điều có hiệu quả`, `## Điều không hiệu quả`, `## Hiểu biết về khách`; khi sổ dài, thêm `## PRIORS` ở đầu file (xem mục 5).

Định dạng một mục — bắt buộc đủ bốn thành phần: **ngày, nguồn phát sinh, phát biểu dạng chỉ dẫn, bằng chứng kèm `n=` và `source:`**:

```
- [2026-10-31] [quảng cáo] hook video dạng đố vui thắng hook giới thiệu sản phẩm
  khoảng 2,1 lần về CPA (n=214 lượt nhấp, source: Meta xuất tay đợt ra mắt sản phẩm mới)
- [2026-10-31] [nội dung] trang dạng so sánh kiếm được traffic từ AI;
  trang hướng dẫn thì không (n=6 trang, source: phân tích web tháng 10)
- [2026-11-30] [quảng cáo] chiến dịch thương hiệu = không tăng thêm, đơn khách
  mới/ngày không đổi qua pause test 4 tuần (n=28 ngày mỗi phía, source: đơn
  Shopee + worksheet pause test tháng 11)
```

**Thanh ghi** — đạt ít nhất một trong ba mới vào sổ; dưới thanh thì ở lại báo cáo dạng quan sát:

1. Hiệu ứng khoảng gấp đôi trở lên, với ít nhất ~20 sự kiện mỗi phía của sự kiện hiếm hơn; hoặc
2. Cùng một hướng ở 3+ lần độc lập (đợt gửi, bài đăng, tuần); hoặc
3. Một dự đoán bị bác bỏ — luôn ghi, đánh dấu `(định hướng)` nếu bằng chứng còn mỏng.

Ba ví dụ **không đạt thanh**, phải ở lại báo cáo:

- "Tương tác tháng này tốt" — không chỉ dẫn, không `n=`, không `source:`.
- "Biến thể B thắng" từ 8 đơn so với 6 đơn — dưới ngưỡng sự kiện, chênh lệch nằm trong nhiễu.
- "Kênh X hiệu quả" chép từ cột chuyển đổi của nền tảng — chưa qua đối chiếu mẫu số (SKILL.md mục 2.5).

Dự thảo bài học do các skill khác để lại trong ghi chú của một chiến dịch là **ứng viên**: chỉ vào sổ khi đạt thanh trên. Báo cáo không dán lại nội dung learnings — phần File đã ghi chỉ nêu số mục đã thêm.

## 4. Gold case — mẫu thắng được lưu làm mốc

Khi một tài sản thắng rõ rệt anh em của nó theo cùng thanh ghi (một hook, một tiêu đề, một biến thể trang), lưu nó thành gold case trong thư mục của sản phẩm:

```markdown
# Gold case: <tên tài sản> — <ngày>
## Cái đã chạy
<Nội dung/bản sao của tài sản thắng, nguyên văn>
## Vì sao nó thắng (bằng chứng)
<Kết quả và n= của nó, đối thủ nó thắng, kỳ đo>
## Điều rút ra cho lần sau
<Một đến ba dòng dạng chỉ dẫn>
```

Đợt sản xuất sau của skill đã tạo ra tài sản đó đọc gold case làm mốc phải vượt. Mẫu (pattern) rút ra từ gold case đi vào learnings như mục 3; gold case giữ **bản thắng cụ thể**, learnings giữ **luật rút ra** — hai thứ không thay nhau.

## 5. Gộp sổ (compaction) khi learnings dài

Khi sổ vượt khoảng 50 mục, lượt rà soát (thường là lượt MONTHLY) chạy nghi thức gộp:

1. **Thăng hạng:** bài học bền, được xác nhận lặp lại nhiều lần → rút lên mục `## PRIORS` ở đầu file, một dòng mỗi bài, kèm các ngày xác nhận. PRIORS là phần các skill sản xuất đọc trước tiên.
2. **Gộp trùng:** các mục gần trùng nhau gộp vào mục mạnh nhất (n lớn nhất, mới nhất); mục bị gộp bỏ khỏi thân sổ.
3. **Lưu trữ:** mục cũ hoặc bị thay thế bởi bằng chứng mới hơn → chuyển sang `.history/learnings.<YYYY-MM-DD>.md` trong cùng thư mục. **Chuyển, không xoá** — lịch sử phán sai là dữ kiện.
4. Ghi việc gộp sổ vào dòng File đã ghi của báo cáo kỳ đó.

## 6. Ví dụ một lượt rà soát khép kín (minh hoạ)

- **Đầu vào:** xuất đơn Shopee tháng 10 (đơn khách mới/ngày 12,4), báo cáo Meta xuất tay (chiến dịch thương hiệu tự báo 9,0 chuyển đổi/ngày), tin nhắn Page (8,1 hội thoại thật/ngày).
- **Đối chiếu mẫu số:** tổng đơn khách mới của shop là 12,4/ngày; riêng chiến dịch thương hiệu nhận công 9,0 — tức tuyên bố chiếm gần ba phần tư toàn bộ doanh nghiệp trong khi Page và tìm kiếm tự nhiên vẫn đang chạy. Tuyên bố không hợp lý ở mặt tổng.
- **Thí nghiệm:** pause test 4 tuần cho chiến dịch thương hiệu (chủ shop duyệt ngày 03/11, quy tắc quyết định viết trước, nhật ký thay đổi trống ngoài một đợt sale sàn 11.11 đã được ghi và loại khỏi cửa sổ đọc chính).
- **Kết quả:** đơn khách mới/ngày trong lúc tắt = 12,1, nằm trong khoảng dao động tuần 11,3–13,0 của cửa sổ trước → **không phát hiện thay đổi**; phán quyết: chiến dịch không tăng thêm ở mức đo được.
- **Learnings:** một mục như ví dụ thứ ba ở mục 3 trên đây.
- **Khuyến nghị số 1:** giữ tắt chiến dịch thương hiệu, chuyển ngân sách sang ô test ý định mua (skill thực thi: `budget-planning` phân bổ lại, đợt test sau đo tiếp bằng skill này). Ngày kiểm lại: kỳ rà soát tháng 12.
