---
name: "canary-watch"
description: "Theo dõi một địa chỉ web sau khi phát hành, gộp bản mới hoặc nâng cấp phụ thuộc; kiểm tra trạng thái HTTP, lỗi console, tài nguyên tĩnh, phần tử nội dung cốt lõi và hiệu năng so với mốc nền đã đo trước, theo ba chế độ kiểm nhanh, trực liên tục và so sánh hai môi trường"
---
# Theo dõi trang sau phát hành

> **Credits:** affaan-m/everything-claude-code — skill `canary-watch` · MIT

Sau khi một trang hay ứng dụng web được phát hành, gộp bản rủi ro, hoặc nâng cấp phụ thuộc, đừng tin câu "chắc là ổn" — mở một vòng theo dõi đo lại chính những gì người dùng thật sẽ chạm vào, và so với mốc nền đã đo trước khi phát hành. Skill này là bản nâng cấp phương pháp cho khâu trực trang: hệ autoloop hiện tại mới kiểm tra mã HTTP, trong khi một trang trả 200 vẫn có thể hỏng ở JavaScript, mất phần tử nội dung, hay chậm đi rõ rệt.

## Khi nào dùng (When to Use)

- Người dùng vừa phát hành bản mới của một trang web, gộp bản mới, hoặc nâng cấp một phụ thuộc, và muốn theo dõi trang sau phát hành.
- Người dùng cần kiểm tra trạng thái HTTP, lỗi console, tài nguyên tĩnh, phần tử nội dung cốt lõi và hiệu năng so với mốc nền đã đo trước.
- Người dùng chọn một trong ba chế độ: kiểm nhanh một lần, trực liên tục, hoặc so sánh hai môi trường.


## Tám hạng mục kiểm tra

1. **Trạng thái HTTP** — trang có trả 200 không.
2. **Lỗi console** — có lỗi JavaScript mới nào không có ở mốc nền không (chỉ tính lỗi mới; lỗi cũ đã biết thì ghi riêng).
3. **Lỗi mạng** — các lời gọi API hỏng, phản hồi 5xx.
4. **Hiệu năng** — LCP, CLS, INP (ba chỉ số trải nghiệm trang chuẩn) so với mốc nền.
5. **Nội dung cốt lõi** — các phần tử không được phép biến mất: tiêu đề chính, điều hướng, chân trang, nút kêu gọi hành động.
6. **Sức khoẻ API** — các endpoint quan trọng có phản hồi trong ngưỡng thời gian đã định không.
7. **Tài nguyên tĩnh** — JS, CSS, ảnh, font có trả 2xx/3xx với đúng loại nội dung không.
8. **Luồng sự kiện trực tiếp (nếu có)** — endpoint event-stream có kết nối được và nhận nhịp tim đầu tiên không.

## Ba chế độ

- **Kiểm nhanh** (mặc định): chạy một lượt, báo cáo kết quả. Dùng ngay sau mỗi lần phát hành.
- **Trực liên tục**: kiểm tra mỗi N phút trong M giờ trong cửa sổ phát hành. Phải ghi rõ khoảng kiểm và thời lượng ngay khi mở vòng trực — vòng trực không có giờ kết thúc là vòng trực bị quên.
- **So sánh**: chạy cùng một bộ kiểm trên hai môi trường (bản thử và bản thật) và báo chênh lệch, dùng khi cân nhắc đẩy bản thử lên.

## Mốc nền là điều kiện bắt buộc

Không có mốc nền thì không có khái niệm "hồi quy" (trở nên tệ hơn trước). Trước lần phát hành đầu tiên, chạy một lượt kiểm và lưu kết quả làm mốc nền kèm ngày giờ và phiên bản trang. Các lượt sau so từng hạng mục với mốc đó. Khi trang thay đổi có chủ đích (thiết kế lại, đổi nội dung), đo lại mốc nền mới và ghi lý do — không lặng lẽ thay mốc để các lượt sau khỏi báo chênh lệch.

## Ngưỡng cảnh báo

| Mức | Điều kiện | Xử lý |
|---|---|---|
| Nghiêm trọng | HTTP khác 200; lỗi console mới trên 5; LCP trên 4 giây; endpoint trả 5xx; tài nguyên tĩnh trả 4xx/5xx; luồng sự kiện không kết nối được | Báo ngay theo kênh đã định cho vòng trực |
| Cảnh báo | LCP tăng trên 500 ms so với mốc; CLS trên 0,1; cảnh báo console mới; thời gian phản hồi trên gấp đôi mốc; loại nội dung của tài nguyên tĩnh đổi bất ngờ | Ghi vào báo cáo của lượt |
| Thông tin | Chênh lệch hiệu năng nhỏ; xuất hiện request mạng mới (script bên thứ ba mới?) | Chỉ ghi sổ |

## Báo cáo

Mỗi lượt ra một bảng ngắn: hạng mục, kết quả, mốc nền, chênh lệch — và một dòng kết luận duy nhất ở đầu (khoẻ, có cảnh báo, hay nghiêm trọng). Khi vòng trực chạy qua hệ autoloop, báo cáo đi vào sổ kiểm toán của hệ và chỉ nổi lên báo cáo sáng theo luật GOVERNANCE của autoloop; sự cố phía máy theo dõi (mạng của VM rớt, hub chết) phải ghi và đếm riêng, không gộp vào sự cố của trang.

## Điểm agent hay đoán sai

- Kết luận "có hồi quy" khi chưa hề có mốc nền — không mốc thì lượt đầu chỉ để lập mốc, không phán được tốt xấu so với trước.
- Đếm cả lỗi console cũ đã biết vào ngưỡng nghiêm trọng — ngưỡng chỉ tính lỗi mới so với mốc; lỗi cũ liệt kê riêng để khỏi báo động giả lặp lại.
- Mở chế độ trực liên tục mà không chốt thời lượng và khoảng kiểm tra trước — vòng trực vô hạn là bề mặt đốt tài nguyên và sinh báo cáo vô hạn.
- Chỉ kiểm tra HTTP rồi báo trang khoẻ — đúng cái thiếu sót skill này sinh ra để sửa; tối thiểu phải có thêm lỗi console, phần tử cốt lõi và tài nguyên tĩnh.
- Thay mốc nền lặng lẽ sau khi trang đổi — mốc mới phải ghi ngày và lý do đổi, nếu không mọi so sánh về sau đều vô nghĩa.
