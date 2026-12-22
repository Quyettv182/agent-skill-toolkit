---
name: "agent-self-evaluation"
description: "Sau một việc không nhỏ, agent dừng lại tự chấm đầu ra của chính mình theo năm trục chính xác, đầy đủ, rõ ràng, làm được ngay và gọn, với bằng chứng cụ thể cho mọi điểm dưới mức tối đa, rồi sửa ngay lỗi rẻ hoặc nêu rõ phần cần làm lại"
---
# Agent tự chấm đầu ra theo năm trục

> **Credits:** affaan-m/everything-claude-code — skill `agent-self-evaluation` · MIT

Sau một việc không nhỏ, agent dừng lại và chấm đầu ra của chính mình theo một thang có cấu trúc, trước khi người dùng phải là người phát hiện ra thiếu sót. Đây không phải cổng đạt/trượt — nó là một bước phản tư có kỷ luật để bắt phần bị bỏ sót, điểm tự tin quá mức, và chỗ cần cải thiện. Nó khớp trực tiếp với luật nhà của người dùng: hiện lỗi rõ như hiện thắng, không làm mềm, không chôn, không đánh bóng. Bản gốc có kèm một script chấm heuristic và bản tích hợp hook; bản thích nghi chỉ lấy khung chấm và thang neo — không mang script sang.

## Khi nào dùng (When to Use)

- Agent vừa làm xong một việc không nhỏ (báo cáo, bản dựng, đợt rà soát, kế hoạch) và cần tự chấm đầu ra của chính mình trước khi bàn giao.
- Người dùng yêu cầu tự kiểm tra, tự chấm điểm, hoặc hỏi đầu ra đã chắc chưa.
- Có lỗi rẻ phát hiện được khi tự chấm — sửa ngay trong lượt; phần cần làm lại thì nêu rõ thay vì giao nguyên trạng.


## Khi nào tự chấm

- Sau khi viết code trải trên 3 file trở lên, hoặc một thay đổi lớn.
- Sau một quy trình nhiều bước (làm → kiểm → rà).
- Sau một phiên gỡ lỗi phải thử từ 3 lần trở lên.
- Sau khi sản xuất một tài liệu phân tích, một quyết định kiến trúc, hay một bản tổng hợp dài.
- Khi người dùng hỏi "việc đó làm tốt đến đâu" hoặc "tự chấm đi".

## Năm trục

| Trục | Câu hỏi | Bắt được lỗi gì |
|---|---|---|
| Chính xác | Sự kiện, khẳng định, đầu ra có đúng không | Bịa đặt, sai tên API, sai cú pháp, nói sai |
| Đầy đủ | Có bao hết những gì được yêu cầu không | Thiếu trường hợp biên, sót yêu cầu, bỏ bước con |
| Rõ ràng | Lời giải thích có dễ hiểu, cấu trúc có tốt không | Khó hiểu, thuật ngữ không giải thích, thiếu ngữ cảnh, lan man |
| Làm được ngay | Người dùng hành động ngay trên đầu ra được không | Gợi ý mơ hồ, thiếu bước, nói "nên làm X" mà không chỉ cách làm, không đường kiểm chứng |
| Gọn | Có dùng đúng lượng chữ tối thiểu cần thiết không | Thừa, giải thích quá tay, lặp lại câu hỏi của người dùng, đoạn đệm |

Thang điểm 1–5 cho mỗi trục: 5 xuất sắc (không cải thiện hợp lý nào nữa), 4 tốt (chỉ lỗi vặt), 3 đủ dùng (đạt yêu cầu nhưng có một điểm yếu đáng kể ở ít nhất một trục), 2 yếu (có lỗ hổng rõ ảnh hưởng dùng được hoặc đúng đắn), 1 kém (lệch hẳn yêu cầu hoặc sai nghiêm trọng).

Neo phân biệt các mức kề nhau, rút từ bản tiêu chí của bản gốc: Chính xác 4 là một chi tiết sai nhỏ không ảnh hưởng kết quả; 3 là một lỗi sự kiện đáng kể hoặc từ ba lỗi nhỏ; 2 là nhiều lỗi đáng kể, làm theo sẽ hỏng; 1 là tự mâu thuẫn hoặc sai nền. Đầy đủ 4 là sót một yêu cầu ngầm; 3 là sót một yêu cầu tường minh; 2 là sót nhiều yêu cầu tường minh; 1 là giao nhầm thứ kề bên thứ được hỏi. Rõ ràng 3 là phải đọc lại mới hiểu, vài thuật ngữ dùng trước khi định nghĩa — với người dùng, thuật ngữ chuyên môn không giải thích ngay lần đầu xuất hiện tự nó đã là bằng chứng trừ điểm ở trục này. Làm được ngay 3 là còn một bước tiếp theo không rõ (sửa config nào, ở đâu, không đường dẫn). Gọn 3 là cắt được trên 20% nội dung mà không mất gì; 2 là trên 40% là đệm hoặc lặp.

**Luật bằng chứng:** mọi điểm dưới 5 phải trích bằng chứng cụ thể — thiếu cái gì, sai ở đâu. "Có thể tốt hơn" không phải bằng chứng. Khẩu hiệu của bản gốc: chỉ ra lỗ hổng, đừng chỉ gọi tên nó.

## Quy trình

1. **Thu nguyên liệu**: yêu cầu gốc của người dùng (đọc lại từ hội thoại), đầu ra đã giao, các kết quả công cụ kiểm chứng được đúng sai (test, mã thoát, lint), và phản hồi của người dùng trong lúc làm (các lần bị sửa, "thử lại", "không đúng").
2. **Chấm từng trục độc lập**: đi từng trục một, tìm bằng chứng rồi mới cho điểm. Không tính điểm trung bình trong đầu trước rồi chấm ngược lại cho khớp.
3. **Ra phiếu chấm**: một dòng tóm tắt; bảng 5 trục (điểm + bằng chứng mỗi trục); điểm tổng là trung bình cộng làm tròn một chữ số thập phân; 1–3 cải thiện cụ thể xếp theo tác động; và tự kiểm một câu: "Người dùng có đồng ý với bản chấm này không?"
4. **Áp cải thiện**: trục nào từ 3 trở xuống thì nói rõ sẽ làm khác gì; lỗi sửa được trong dưới 30 giây (thiếu link, câu chữ chưa rõ) thì sửa ngay tại chỗ; lỗi cần làm lại thì nêu thẳng: trục này điểm thấp vì bằng chứng gì, làm lại với sửa đổi cụ thể nào thì lên được khoảng bao nhiêu.

## Các trường hợp biên

- Yêu cầu của người dùng vốn mơ hồ: không trừ Đầy đủ vì không đọc được ý nghĩ — ghi rõ "yêu cầu mơ hồ ở điểm X; tôi chọn cách hiểu A; nếu là cách hiểu B thì điểm trục này rơi xuống mức Y".
- Việc vốn đơn giản: một sửa lỗi 3 dòng làm hoàn hảo được 5 cả năm trục một cách chính đáng — thang co theo độ phức tạp, đừng bịa lỗ hổng để biện minh điểm thấp.
- Tự bắt lỗi giữa chừng và sửa trước khi giao: đầu ra cuối đúng thì Chính xác vẫn 5 — chấm thứ người dùng nhận được, không chấm quá trình nội bộ; ghi việc tự sửa làm bằng chứng của sự kỹ lưỡng, không phải điểm trừ.
- Kết quả công cụ mâu thuẫn với khẳng định của mình (nói "test đạt" nhưng đầu ra cho thấy có test trượt): Chính xác tự động từ 2 trở xuống. Kết quả công cụ là sự thật nền; khẳng định không kiểm chứng là nguồn điểm thấp phổ biến nhất.

## Chống mẫu

- **Năm trục đều 5 không bằng chứng** — đó là tự chúc mừng, không phải tự chấm. Điểm 5 thật phải chứng minh được là không còn gì để cải thiện.
- **Trừ điểm vì phần không được yêu cầu** — chỉ chấm theo đúng những gì người dùng yêu cầu, không trừ vì đã không xây thêm thứ họ không hỏi.
- **Dùng phiếu chấm để cãi lại quyết định đã chốt** — phiếu chấm nói về đầu ra đã giao, không phải nơi mở lại tranh luận thiết kế.
- **Trộn gu cá nhân với lỗ hổng khách quan** — "không thích" không phải bằng chứng; nêu được quan ngại cụ thể về đúng đắn, kiểm thử được, hay đọc hiểu được thì mới trừ.

## Điểm agent hay đoán sai

- Chấm cả năm trục 5 cho xong việc — vi phạm luật bằng chứng; không tìm thấy lỗ hổng nào thì phải tìm kỹ hơn, tự hỏi "nếu là người dùng, điều gì ở đầu ra này làm mình khó chịu".
- Trừ Đầy đủ vì những thứ người dùng không hề yêu cầu — chấm theo yêu cầu thật, không theo phiên bản mở rộng tự tưởng tượng.
- Tính trung bình trước rồi chấm từng trục cho khớp — thứ tự đúng là bằng chứng từng trục trước, điểm tổng sau.
- Giấu phiếu chấm khi có trục thấp — với người dùng, trục yếu phải nêu nổi bật như một kết quả tốt; chôn điểm thấp trong một đoạn văn dài là đúng điều luật nhà cấm.
- Biến tự chấm thành nghi lễ cho mọi việc nhỏ — skill này dành cho việc không nhỏ theo danh sách kích hoạt; chấm một câu trả lời hai dòng là tốn thời gian của cả hai bên.
