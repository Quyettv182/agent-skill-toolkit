# Chế độ bài dài rút gọn — tài sản neo

Đây là bản rút gọn của skill `long-form-article` trong gói nguồn: giữ khung 12 phần, thang nguồn và cổng hai lớp; bỏ các phần gắn với nền tảng Mỹ (X Article, LinkedIn article) và tầng ảnh sinh bởi model ngoài. Dùng khi cần **một bài dài mà người đọc đọc hết, lưu lại và làm theo được** — bài neo cho blog, hướng dẫn khách hàng cho một shop, bài chuyên sâu làm tài sản cho một kênh chuyên đề, trang nội dung cho hub.

Độ dài chỉ xứng đáng khi người đọc nhắc lại được luận điểm, kiểm chứng được mọi con số và làm được một việc trong tuần này. Thiếu ba thứ đó, 4.000 chữ chỉ là một bài blog độn bông.

## Ba hình dạng, một xương sống

Bài dài của nhà có ba hình dạng: **playbook cơ hội** (cho người làm nghề), **hướng dẫn cách làm** (cho người dùng/người mua), **hướng dẫn khách hàng** (một doanh nghiệp viết cho khách của mình). Xương sống 12 phần chung; các phần biến đổi theo hình dạng ở bảng trong mục cấu trúc. Ba phần không bao giờ cắt ở mọi hình dạng: luận điểm + thời gian đọc, toàn bộ ý tưởng trong vài bước, và "cái gì sẽ hỏng".

## Quy trình rút gọn — 5 bước

**Bước 1 — Bản brief.** Lấy đáp án từ cuộc trò chuyện trước, chỉ hỏi phần thiếu, tối đa bốn câu trong một tin nhắn:
- **Luận điểm, một câu nói thẳng người đọc nhắc lại được.** Bài kiểm: nói cho một người trong ngành nghe; nếu họ hỏi "rồi tôi làm gì?" thì đó là chủ đề, chưa phải luận điểm.
- **Người đọc, và việc họ làm được sau khi đọc** — một hành động cụ thể, trong tuần này.
- **Kênh đăng** (blog là mặc định; số ấn phẩm đào sâu trên Telegram là biến thể ngắn hơn, xem `an-pham-telegram.md`).
- **Người viết được phép nói gì về mình:** uy tín, con số, câu chuyện nào in ra được. Mặc định không nêu tên khách hàng.
- **Bài dài cũ của cùng tác giả về cùng lĩnh vực** (nếu có): bài mới phải có góc, tiêu đề và cấu trúc riêng — xem luật phần tiếp nối ở cuối file.

**Tiêu đề** gọi tên kết quả của người đọc bằng lời thường. Tiêu đề nêu phương pháp của tác giả thay vì kết quả của người đọc đọc như chuyện nội bộ. Đề xuất ba, khuyến nghị một.

**Bước 2 — Nghiên cứu theo thang nguồn.** Mọi con số vào một file nguồn riêng: nguồn, ngày công bố, ngày truy cập, đường link, con số chính xác như nguồn viết, cỡ mẫu. Thang tin cậy (dùng bậc cao nhất có con số cần):

1. **Dữ kiện gốc của chính mình:** số đếm tay thật từ vận hành của shop/kênh ("đếm 214 đơn tháng 10, có 31 đơn khách ghi lý do tặng sinh nhật") — dòng thuyết phục nhất trong bài và dễ giả nhất, nên mọi số đếm tay phải được chủ nguồn xác nhận.
2. **Nguồn chính thống VN:** Tổng cục Thống kê, bộ/ngành, văn bản chính thức, báo cáo của các tổ chức nghiên cứu có phương pháp công bố.
3. **Nghiên cứu độc lập lớn và hiệp hội ngành:** ghi cỡ mẫu khi nó quan trọng.
4. **Dữ kiện nhà bán / nền tảng (vendor data):** báo cáo của sàn TMĐT, nền tảng quảng cáo, công ty công cụ về chính khách hàng của họ — dùng được, luôn gắn nhãn "(dữ kiện nhà bán)" kèm cỡ mẫu nếu có. Lưu ý: dữ kiện sàn về người bán trên sàn đó là khảo sát người đã bị thuyết phục — ghi rõ thiên lệch này khi dùng.
5. **Nguồn tổng hợp (báo chí viết lại, blog tóm tắt):** chỉ để lần về nguồn gốc. Chuỗi trích dẫn (blog trích blog trích một nghiên cứu cũ) phải lần tới gốc hoặc bỏ con số.

Kỷ luật trích: trong bài, nguồn ghi dạng tên thường trong ngoặc, không nhúng link vào câu — "(Tổng cục Thống kê, 2025)", "(Báo cáo thị trường của sàn X, 2026, dữ kiện nhà bán)". Trích con số đúng như nguồn viết: nguồn nói "có thể" thì bài không nói "sẽ"; nguồn nói "tối đa" thì bài giữ "tối đa" hoặc không dùng. Con số không có nguồn: cắt, hoặc đánh dấu **[cần xác nhận]** và đưa vào danh sách trình chủ nguồn — không dấu nào được ở lại trong bản đăng. Thời gian đọc ước lượng: số từ chia ~240, làm tròn, ghi ở mở bài.

**Bước 3 — Dàn ý 12 phần rút gọn.** Viết dàn ý trước khi viết văn: các tiêu đề con, một dòng nhiệm vụ cho mỗi phần, con số nào nằm ở đâu, uy tín của tác giả nằm ở đâu (giữa bài, bên trong một luận điểm nó đỡ — không bao giờ ở mở bài). Trình dàn ý + tiêu đề khuyến nghị trong một tin nhắn, lấy một cái gật đầu rồi mới viết. Một dàn ý chốt kỹ tiết kiệm nhiều vòng sửa hơn bất kỳ lượt biên tập nào.

| # | Phần | Nhiệm vụ | Bài kiểm xoá |
|---|---|---|---|
| 1 | Luận điểm + thời gian đọc | Hai câu để người đọc quyết định bài có dành cho họ; một dòng bài gồm gì, đọc bao lâu | Không bao giờ cắt |
| 2 | Độ lớn của khoảng trống | 2–3 con số có tên nguồn về độ lớn của vấn đề, rồi sự tương phản tạo thành khoảng trống | Chỉ cắt ở hướng dẫn ngắn mà người đọc đã thấm vấn đề |
| 3 | Toàn bộ ý tưởng trong vài bước | Cả bài nén thành danh sách đánh số ngắn, ngay sau phần 2 | Không bao giờ cắt |
| 4 | Chúng ta đến đây bằng cách nào | 4–5 thời kỳ, mỗi thời kỳ một nhãn đậm + hai câu, rồi xu hướng nằm dưới tất cả | Cắt ở hướng dẫn khách hàng, trừ khi lịch sử làm đổi quyết định (đổi luật, đổi chính sách) |
| 5 | Vì sao là khán giả này / vì sao là bây giờ | 5–6 lý do đánh số, mỗi lý do: khẳng định đậm + một con số có nguồn + một hệ quả nói thẳng; kèm một bảng tự chấm cho người đọc và một câu chuyện thật | Ở hướng dẫn cách làm: rút còn 3 lý do; không bao giờ cắt phần hệ quả |
| 6 | Nên chào bán / chọn cái gì | Bán kết quả, không bán công cụ. Thực đơn 4–6 lựa chọn, mỗi lựa chọn: hợp với ai, vận hành thế nào, một ví dụ thật công khai để người đọc tự xem | Không cắt ở playbook |
| 7 | Bài toán tiền — "phép tính, không phải lời hứa" | Giá thị trường (có nguồn) đối chiếu chi phí làm ra (liệt kê từng khoản); một ví dụ tính tròn số, gắn nhãn rõ; hai quy tắc; và một câu thừa nhận khoảng hở sẽ hẹp dần theo thời gian | Cắt ở hướng dẫn khách hàng không có quyết định tiền |
| 8 | Cách làm | Phần chuẩn bị (thư mục/công cụ/checklist), rồi các bước đánh số — mỗi bước có một prompt chép được hoặc một hành động chính xác — rồi một kết quả tự làm thật với số đếm thật | Không bao giờ cắt |
| 9 | Giữ cho nó chạy | Vài con số kiểm mỗi tuần và nhịp quanh chúng | Cắt ở hướng dẫn khách hàng; giữ ở playbook và hướng dẫn cách làm |
| 10 | Cái gì sẽ hỏng | 6–7 kiểu hỏng trung thực, mỗi kiểu mở đầu đậm — gồm cả "tin vào con số tiêu đề" (chính dữ kiện nhà bán đã trích) | Không bao giờ cắt |
| 11 | Bắt đầu trong tuần này | Danh sách thứ Hai–thứ Sáu, hoặc năm hành động đầu tiên kèm mốc giờ | Không bao giờ cắt |
| 12 | Câu kết | Một dòng cuối cụ thể bằng giọng tác giả — một hình ảnh, không phải một bài học đạo đức. Nếu tác giả bán gì, một đoạn ngắn sau vạch ngăn, mỗi link một dòng | Không bao giờ cắt |

Luật viết khi dựng bài: không hứa hẹn thu nhập (bài toán tiền luôn gắn nhãn "phép tính, không phải lời hứa" và đẩy người đọc về con số của chính họ); các bước/prompt chép được đặt trong khối riêng, có `[chỗ điền]` trong ngoặc vuông, và mọi prompt đều phải chạy thử một lần trước khi bài được gọi là xong; link đặt ở nơi người đọc sẽ hành động, tối đa một link mỗi đoạn; uy tín tác giả ở giữa bài trong một dòng, nằm trong luận điểm nó chứng minh.

**Bước 4 — Cổng hai lớp.**

*Lớp 1, quét cơ học* (làm bằng đọc/grep trên file bài, không có script): số từ và thời gian đọc ước lượng; mọi dấu **[cần xác nhận]**/TODO/chỗ trống còn sót; mọi đoạn chứa con số mà không có nguồn trong ngoặc; mọi đoạn chứa hơn một link; danh sách tiêu đề con để kiểm tra đọc lướt (người chỉ đọc tiêu đề con có nắm được toàn bộ lập luận không). Sửa hết những gì quét thấy trước khi sang lớp 2.

*Lớp 2, chấm 6 chiều* (thầm, thang 1–5):

| Chiều | 5 trông thế nào |
|---|---|
| Luận điểm | Người đọc nhắc lại được sau phần mở; mọi phần đều phục vụ nó |
| Bằng chứng | Mọi con số có nguồn có tên + ngày; dữ kiện nhà bán có nhãn; số đếm tay là thật |
| Tính dùng được | Người đọc hành động được trong tuần này; prompt và các bước đã chạy thử và chạy được |
| Trung thực | Phần "cái gì sẽ hỏng" là thật, không hứa hẹn gì, có cảnh báo dữ kiện nhà bán |
| Nói thẳng | Đọc như một người đang giải thích; sạch dấu hiệu văn AI theo danh sách của `brand-voice` |
| Hình dạng | Người đọc lướt nắm được toàn bộ lập luận từ tiêu đề con + danh sách vài bước |

Ngưỡng giao: 25/30 và không chiều nào dưới 4. Dưới ngưỡng: viết lại chiều yếu nhất, chấm lại, tối đa 3 vòng. Điểm yếu sống sót qua vòng 3 thì nói một dòng trong ghi chú nguồn. Điểm không bao giờ hiện cho tác giả. Thêm một lượt **mắt tươi** khi bài quan trọng: đưa cho một lượt đọc độc lập chỉ cầm brief và bản thảo, hỏi người lạ sẽ vấp ở đâu, khẳng định nào chạy quá nguồn, link/prompt nào hứa quá. Mọi dòng **[cần xác nhận]** gom thành một danh sách trình tác giả; không dòng nào ở lại trong file sẽ đăng.

**Bước 5 — Chuẩn bị đăng và băm.** Bài dài kết thúc ở **bản thảo hoàn chỉnh chưa đăng** — tác giả là người đăng, không ngoại lệ. Ngay khi bài chốt, chạy chế độ Băm của SKILL.md để ra các mảnh phân phối cho các kênh đang vận hành trong cùng đợt; bài neo không có mảnh phân phối là bài neo chết.

## Phần tiếp nối của một bài cũ

Khi tác giả đã đăng một bài dài cùng lĩnh vực, bài tiếp theo nhận một góc hẹp hơn, không phải bản chạy lại: một ví dụ làm thật đi từ đầu đến cuối, một vai trong mỗi phần, hoặc một bước khó đào sâu. Một dòng trỏ về bài cũ là đủ. Chép lại số liệu khoảng trống, phần thời kỳ hay danh sách bắt đầu-tuần của bài cũ khiến người đọc có cảm giác đã đọc rồi — và họ đúng.
