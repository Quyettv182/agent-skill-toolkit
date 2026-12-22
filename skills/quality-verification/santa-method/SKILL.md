---
name: "santa-method"
description: "Kiểm chứng một đầu ra quan trọng bằng hai người chấm độc lập dùng chung một thang chấm, cả hai cùng đạt mới cho qua, không đạt thì sửa rồi chấm lại bằng người chấm mới, tối đa ba vòng rồi đưa lên người dùng quyết"
---
# Kiểm chứng đối kháng hai người chấm

> **Credits:** affaan-m/everything-claude-code — skill `santa-method` · MIT

Một đầu ra quan trọng được hai người chấm độc lập — không nhìn thấy bài chấm của nhau — chấm theo cùng một thang. Cả hai cùng cho đạt mới được coi là qua; một trong hai bắt được lỗi thì lỗi đó là thật, vì điểm mù của người này chính là thứ phương pháp này sinh ra để khử. Người tạo ra đầu ra không bao giờ tự chấm đầu ra của mình, vì người chấm mang đúng thiên kiến và lỗ hổng kiến thức đã sinh ra lỗi đó.

## Khi nào dùng, khi nào không

Dùng khi đầu ra sẽ tới tay người khác hoặc khó rút lại: nội dung sắp đăng, tài liệu cho đối tác, bản phát hành sắp giao, phân tích có nhiều con số và khẳng định dễ bịa, văn bản nhạy cảm về thương hiệu hay pháp lý.

Không dùng cho bản nháp nội bộ, nghiên cứu khám phá, và những việc đã có kiểm chứng xác định (build, test, lint chạy được thì để máy kiểm — skill này chỉ lo phần ngữ nghĩa mà máy không phán được, như đúng sự thật, bịa đặt, mâu thuẫn nội bộ).

## Bốn pha

**Pha 1 — Tạo.** Làm đầu ra như bình thường. Skill này là lớp kiểm chứng sau khi tạo, không thay cách tạo.

**Pha 2 — Hai người chấm độc lập.** Mở hai agent phụ chạy song song (dùng cơ chế giao việc cho agent phụ của Muse), mỗi người nhận đúng ba thứ: bản đặc tả việc gốc, đầu ra cần chấm, và thang chấm. Ba bất biến:

- Hai người chấm không thấy bài của nhau, không thấy lịch sử tranh luận đã sinh ra đầu ra.
- Cùng một thang chấm cho cả hai, không chỉnh thang giữa chừng.
- Ưu tiên hai họ model khác nhau khi hệ có sẵn — ví dụ một người chấm qua tuyến Gemini và một qua tuyến AMD DeepSeek ở ngữ cảnh hoàn toàn mới — vì hai người chấm cùng một họ model có thể mù cùng một chỗ. Đây là điểm bản thích nghi mạnh hơn bản gốc.

Mỗi người chấm trả về kết quả có cấu trúc, không trả văn xuôi: kết luận ĐẠT hoặc KHÔNG ĐẠT; từng tiêu chí kèm đạt/không và bằng chứng cụ thể (trích đúng chỗ sai); danh sách lỗi chặn (bắt buộc sửa) tách khỏi gợi ý (không chặn). Lời dặn trong phiếu chấm luôn là đối kháng: "Việc của bạn là tìm ra vấn đề, không phải phê duyệt."

**Pha 3 — Cổng kết luận.** Cả hai ĐẠT mới qua. Chỉ một người ĐẠT vẫn là không qua. Gộp lỗi chặn của cả hai, khử trùng lặp, giữ nguyên văn bằng chứng.

**Pha 4 — Vòng sửa.** Sửa đúng các lỗi chặn đã nêu, không sửa lan sang phần không bị nêu. Chấm lại bằng hai người chấm MỚI hoàn toàn (người cũ mang neo thiên kiến từ vòng trước). Tối đa 3 vòng; hết 3 vòng mà chưa qua thì dừng và đưa lên người dùng kèm danh sách lỗi còn tồn — không tự nới thang, không tự tuyên bố đạt.

## Thang chấm là đầu vào quan trọng nhất

Thang mơ hồ cho ra bài chấm mơ hồ. Mọi tiêu chí phải có điều kiện đạt/không đo được. Thang khởi điểm, tuỳ việc mà cắt bớt hoặc thêm:

| Tiêu chí | Đạt khi | Dấu hiệu trượt |
|---|---|---|
| Đúng sự thật | Mọi khẳng định kiểm chứng được với nguồn hoặc tài liệu gốc | Số liệu bịa, phiên bản sai, API không tồn tại |
| Không bịa đặt | Không có thực thể, trích dẫn, đường link, nguồn nào được dựng lên | Link tới trang không có, câu nói gán cho người chưa từng nói |
| Đầy đủ | Mọi yêu cầu trong đặc tả đều có mặt | Thiếu mục, bỏ qua trường hợp biên đã nêu |
| Tuân thủ ràng buộc | Qua hết ràng buộc riêng của dự án (điều cấm, giọng, quy định) | Dùng từ bị cấm, sai giọng thương hiệu |
| Nhất quán nội bộ | Không tự mâu thuẫn | Mục A nói X, mục B nói ngược X |
| Đúng kỹ thuật | Code chạy được, lập luận chắc | Lỗi cú pháp, khẳng định độ phức tạp sai |

## Lô lớn: chấm mẫu theo tầng

Khi đầu ra là một lô hơn trăm mục, chấm từng mục là không kham nổi. Chấm ngẫu nhiên 10–15% của lô (tối thiểu 5 mục); phân loại lỗi theo kiểu; nếu lộ mẫu lỗi hệ thống thì sửa theo mẫu đó cho cả lô rồi chấm mẫu lại từ đầu. Mẫu sạch thì cả lô qua.

## Các kiểu hỏng đã biết

| Kiểu hỏng | Triệu chứng | Thuốc |
|---|---|---|
| Vòng lặp vô hạn | Mỗi vòng sửa lại phát sinh lỗi mới | Trần 3 vòng, hết thì đưa lên người |
| Đóng dấu cao su | Cả hai người chấm cho đạt mọi thứ | Lời dặn đối kháng trong phiếu; thang có điều kiện đo được |
| Trôi sang chủ quan | Người chấm bắt lỗi gu thay vì lỗi thật | Thang chỉ gồm tiêu chí khách quan |
| Sửa chỗ này hỏng chỗ kia | Sửa lỗi A sinh lỗi B | Người chấm mới mỗi vòng sẽ bắt được |
| Hai người cùng mù | Cả hai bỏ sót cùng một lỗi | Khác họ model; việc hệ trọng thêm người chấm thứ ba hoặc người dùng chấm điểm |

Chi phí tham chiếu: một vòng kiểm chứng tốn khoảng 2–3 lần chi phí tạo đầu ra; chấm mẫu kéo xuống còn khoảng 15–20% cho lô lớn. Ghi lại tỉ lệ qua ngay vòng 1 và số vòng trung bình để biết chất lượng khâu tạo đang lên hay xuống.

## Điểm agent hay đoán sai

- Tự chấm đầu ra của chính mình rồi báo đạt — vi phạm đúng nguyên lý của skill; người chấm phải là agent phụ độc lập, không phải một lượt tự đọc lại trong cùng ngữ cảnh.
- Cho qua khi chỉ một trong hai người chấm đạt, với lý do lỗi còn lại "chắc không nghiêm trọng" — cổng là cả hai cùng đạt, không có tín chỉ từng phần.
- Dùng lại người chấm cũ cho vòng sau — họ đã neo vào bài chấm trước; mỗi vòng là người chấm mới.
- Chạy skill này lên việc đã có test/build xác định được đúng sai — phí hai lượt chấm cho thứ máy phán được rẻ hơn; chạy kiểm chứng xác định trước, skill này sau.
- Nới thang chấm giữa vòng sửa để đầu ra qua được — thang là hằng số của cả quá trình; muốn đổi thang thì bắt đầu lại từ pha 2 và nói rõ với người dùng.
