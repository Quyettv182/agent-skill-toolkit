---
name: "regex-vs-llm-structured-text"
description: "Khung quyết định và đường ống lai để bóc dữ liệu từ văn bản có cấu trúc lặp như nhãn hàng, hoá đơn, biểu mẫu, đề thi; luật khớp mẫu xử lý phần lớn trường hợp một cách rẻ và xác định, bộ chấm độ tin cậy chỉ đẩy phần ít còn lại lên model"
---
# Bóc dữ liệu có cấu trúc: luật cứng trước, model sau

> **Credits:** affaan-m/everything-claude-code — skill `regex-vs-llm-structured-text` · MIT

Khi phải bóc dữ liệu từ văn bản có mẫu lặp (nhãn hàng, hoá đơn, biểu mẫu, đề thi, bảng), đừng gửi tất cả cho model. Luật khớp mẫu (regex — biểu thức khớp ký tự, chạy bằng code thường, rẻ và cho cùng một kết quả mỗi lần) xử lý được phần lớn trường hợp; model chỉ nên chạm vào phần ít ỏi mà luật không chắc. Bản gốc đo trên một đường ống thật 410 mục: luật xử lý đúng 98%, chỉ 2% phải gọi model, tiết kiệm khoảng 95% chi phí so với gửi hết cho model — đó là số của tác giả, dùng làm tham chiếu chứ không phải cam kết cho dữ liệu của mình.

## Khi nào dùng (When to Use)

- Người dùng cần bóc dữ liệu từ văn bản có cấu trúc lặp: nhãn hàng, hoá đơn, biểu mẫu, đề thi.
- Người dùng phân vân phần nào nên xử lý bằng luật khớp mẫu (rẻ, xác định), phần nào đẩy lên model — skill cho khung quyết định và đường ống lai, với bộ chấm độ tin cậy chỉ đẩy phần ít còn lại lên model.


## Cây quyết định

```
Định dạng có nhất quán và lặp lại không?
├── Có (trên 90% theo cùng một mẫu) → bắt đầu bằng luật cứng
│   ├── Luật xử lý được từ 95% trở lên → xong, không cần model
│   └── Luật xử lý dưới 95% → thêm model cho riêng phần hụt
└── Không (văn bản tự do, biến thiên lớn) → dùng model ngay từ đầu
```

## Đường ống bốn chặng

```
Văn bản nguồn
  → [1 Bộ bóc bằng luật]     trích cấu trúc, phần lớn trường hợp xong ở đây
  → [2 Bộ làm sạch]          bỏ nhiễu như số trang, ký tự rác của OCR, dấu thừa
  → [3 Bộ chấm độ tin cậy]   gắn cờ các mục đáng ngờ kèm lý do
      ├── tin cậy cao → xuất thẳng
      └── tin cậy thấp → [4 Bộ kiểm bằng model] chỉ sửa đúng các mục bị gắn cờ
```

**Chặng 3 là chặng hay bị bỏ nhất và quan trọng nhất.** Chấm độ tin cậy bằng luật rẻ: mỗi dấu hiệu xấu trừ điểm và ghi lý do — thiếu trường bắt buộc (trừ nặng nhất), số lựa chọn ít bất thường, trường quá ngắn, giá trị mâu thuẫn nhau, ký tự lạ của OCR. Ngưỡng mặc định 0,95: dưới ngưỡng thì đi tiếp lên chặng 4. Ngưỡng là quyết định của từng dự án, ghi vào hồ sơ dự án chứ không để mặc định trôi.

**Chặng 4 dùng tuyến model rẻ nhất đủ sức** — với hệ của người dùng là model lá trong vòng xoay Gemini miễn phí — và chỉ đưa cho nó đúng mục bị gắn cờ kèm đoạn văn gốc của mục đó, yêu cầu trả về bản trích đã sửa dạng có cấu trúc hoặc xác nhận "đúng" nếu bản trích đã đúng. Không đưa cả tài liệu, không đưa các mục đã tin cậy cao.

## Áp vào việc của người dùng

- **App mua sắm thông minh (đọc nhãn thực phẩm):** bộ máy luật v1.3 hiện có chính là chặng 1–2. Skill này bổ sung chặng 3–4 còn thiếu: gắn cờ các nhãn mà luật không chắc (thiếu hạn sử dụng, thành phần đọc không hết, hai trường mâu thuẫn) và chỉ đẩy đúng các nhãn đó lên model, kèm sổ đo tỉ lệ luật xử lý được để biết bộ luật đang mạnh lên hay yếu đi theo từng đợt dữ liệu thật.
- **Đề luyện TOEIC:** câu hỏi trắc nghiệm là văn bản mẫu lặp điển hình — số câu, các lựa chọn A–D, đáp án — bóc bằng luật gần như trọn vẹn; model chỉ xử câu bị lỗi định dạng.
- **Hoá đơn, biên lai, biểu giá:** cùng một đường ống; trường tiền và ngày tháng là nơi chấm độ tin cậy phải khắt khe nhất vì sai số ở đó đắt nhất.

## Kỷ luật

- Bắt đầu bằng luật kể cả khi luật chưa hoàn hảo — có một mốc nền để cải tiến còn hơn không có gì đo được.
- Không bao giờ sửa trực tiếp lên đối tượng đã bóc; khâu làm sạch và kiểm chứng luôn trả về bản mới, để còn đối chiếu được bản trước và sau.
- Viết test cho bộ bóc theo đúng mẫu đã biết trước, rồi mới tới các trường hợp biên; mỗi lỗi thật gặp ngoài đời thêm thành một test.
- Ghi sổ đo sau mỗi đợt chạy: tỉ lệ luật xử lý được, số mục bị gắn cờ, số lần gọi model. Ba con số này là sức khoẻ của đường ống.

## Chống mẫu

- Gửi toàn bộ văn bản cho model khi luật xử lý được trên 95% — đắt và chậm vô ích, lại mất tính xác định.
- Dùng luật cho văn bản tự do biến thiên lớn — luật sẽ gãy liên tục và việc vá luật tốn hơn gọi model.
- Bỏ qua chặng chấm độ tin cậy và hy vọng luật "chắc là đúng" — lỗi sẽ lọt im lặng vào dữ liệu.
- Để model ở chặng 4 ghi đè cả các mục không bị gắn cờ — nó chỉ được chạm đúng phần được giao.

## Điểm agent hay đoán sai

- Mặc định gửi hết cho model vì "cho chắc" — ngược đúng nguyên lý của skill; chắc nhất là luật xác định cộng cờ tin cậy, không phải model đọc tất cả.
- Bịa ngưỡng tin cậy hoặc tỉ lệ xử lý được thay vì đo trên dữ liệu thật của dự án — số 98% và 95% trong skill này là số của tác giả trên dữ liệu của họ, không phải của mình.
- Gắn cờ mà không ghi lý do — cờ không lý do khiến chặng 4 không biết phải kiểm cái gì và người đọc sổ không rút được bài học cho bộ luật.
- Vá luật ngay trong lúc đang chạy một đợt bóc lớn mà không ghi lại — bộ luật đổi giữa chừng làm kết quả hai nửa đợt không so sánh được; ghi phiên bản luật vào sổ đo của đợt.
