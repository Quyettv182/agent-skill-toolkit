---
name: "skill-stocktake"
description: "Kiểm kê định kỳ toàn bộ bộ skill tự chế theo hai chế độ quét nhanh phần vừa đổi và kiểm kê toàn bộ, chấm từng skill bằng agent phụ theo lô với các phán quyết giữ, cải thiện, cập nhật, gộp hoặc cho nghỉ kèm lý do tự chứa đủ để quyết định; mọi thao tác gộp và cho nghỉ đều chờ người dùng duyệt"
---
# Kiểm kê chất lượng bộ skill

> **Credits:** affaan-m/everything-claude-code — skill `skill-stocktake` · MIT

Một bộ skill lớn dần sẽ mục từ bên trong: skill trùng nhau, tham chiếu kỹ thuật hết hạn, skill không còn việc nào gọi tới. Skill này là vòng kiểm kê định kỳ cho bộ skill tự chế của người dùng ở `được lưu kèm trong thư viện cá nhân chấm mù như nhau cho mọi skill bất kể nguồn gốc. Bản gốc dùng ba script shell của nó; bản thích nghi làm bằng các lệnh kiểm kê thông thường (liệt kê thư mục, thời gian sửa, so nội dung) — không mang script của ECC sang.

## Khi nào dùng (When to Use)

- Người dùng muốn kiểm kê định kỳ toàn bộ bộ skill tự chế: quét nhanh phần vừa đổi, hoặc kiểm kê toàn bộ.
- Cần phán quyết cho từng skill — giữ, cải thiện, cập nhật, gộp hoặc cho nghỉ — kèm lý do tự chứa đủ để quyết định; thao tác gộp và cho nghỉ chờ người dùng duyệt.


## Hai chế độ

| Chế độ | Khi nào | Phạm vi |
|---|---|---|
| Quét nhanh | Đã có kết quả kiểm kê trước | Chỉ các skill đổi nội dung kể từ lần trước (so thời gian sửa và nội dung với bản ghi cũ) |
| Kiểm kê toàn bộ | Lần đầu, hoặc khi người dùng yêu cầu, hoặc sau một đợt thêm nhiều skill | Toàn bộ bộ skill |

## Pha 1 — Kiểm kê

Liệt kê mọi thư mục skill trong `được lưu kèm trong thư viện cá nhân kèm thời gian sửa của SKILL.md và số dòng. Công bố rõ danh sách đã quét ở đầu báo cáo. Tần suất sử dụng: hệ của Muse không ghi sẵn nhật ký dùng skill đáng tin cậy — khi không đo được thì ghi **chưa đo được** trong bảng kiểm kê. Số lần dùng bằng 0 chỉ có nghĩa khi có nguồn đo thật ghi vậy; thiếu dữ liệu sử dụng không bao giờ là bằng chứng để cho một skill nghỉ.

Với quét nhanh: đối chiếu với file kết quả lần trước (lưu tại `được lưu kèm trong thư viện cá nhân); skill nào không đổi thì mang phán quyết cũ sang nhưng phải diễn lại lý do gốc, không ghi "không đổi" trơ trụi.

## Pha 2 — Chấm theo lô

Giao từng lô khoảng 20 skill cho một agent phụ chấm, kèm toàn bộ danh mục (để đối chiếu trùng lặp) và danh sách kiểm dưới đây. Mỗi skill được chấm theo:

- Có trùng nội dung với skill khác không (nêu tên skill kia và phần trùng).
- Có trùng với những gì đã nằm trong MEMORY.md hay AGENTS.md không — skill không được là bản sao của luật nhà đã có chỗ đứng.
- Các tham chiếu kỹ thuật (tên công cụ, cờ lệnh, API, đường dẫn) còn đúng không — kiểm chứng bằng tra cứu khi nghi ngờ.
- Tần suất sử dụng, chỉ khi đo được; không đo được thì ghi chưa đo được.

Phán quyết thuộc đúng một trong năm loại, kèm lý do tự chứa (đọc lý do là quyết được, không cần mở lại skill):

| Phán quyết | Nghĩa |
|---|---|
| Giữ | Hữu ích và còn đúng |
| Cải thiện | Đáng giữ nhưng có thay đổi cụ thể cần làm (nêu đúng mục nào, sửa gì) |
| Cập nhật | Tham chiếu kỹ thuật đã hết hạn (kèm nguồn kiểm chứng) |
| Gộp vào [X] | Trùng đáng kể với skill X — nêu tên đích và phần nội dung cần chuyển sang |
| Cho nghỉ | Chất lượng thấp, hết hạn, hoặc chi phí giữ lớn hơn giá trị — nêu khuyết điểm cụ thể và thứ gì đang gánh thay nhu cầu đó |

Chất lượng lý do là bắt buộc: "trùng với X" là lý do hỏng; lý do đạt phải nói được trùng ở phần nào, phần nào còn độc nhất, và hậu quả khi bỏ. Chấm là phán đoán tổng thể trên bốn chiều: làm được ngay (có bước, lệnh, ví dụ cụ thể không), vừa phạm vi (tên, điều kiện kích hoạt và nội dung có khớp nhau, không quá rộng hay quá hẹp), độc nhất (giá trị không thay được bằng skill khác hay luật nhà), còn thời sự (tham chiếu kỹ thuật còn chạy trong môi trường hiện tại).

## Pha 3 — Bảng tổng kết

| Skill | Phán quyết | Lý do |
|---|---|---|

## Pha 4 — Củng cố (chỉ khi người dùng duyệt từng mục)

- **Cho nghỉ / Gộp**: trình bày từng mục với ba thứ — vấn đề cụ thể tìm thấy; thứ gì gánh thay nhu cầu đó (skill đích và phần nội dung chuyển sang, nếu gộp); tác động lan (skill khác, MEMORY.md hay quy trình nào đang trỏ tới skill này). Người dùng duyệt mới được động vào file.
- **Cải thiện**: đề xuất thay đổi cụ thể kèm lý do và kích thước đích nếu liên quan (ví dụ cắt từ bao nhiêu dòng xuống bao nhiêu, xoá đúng mục nào trùng).
- **Cập nhật**: trình bày nội dung mới kèm nguồn đã kiểm chứng.
- Nhân tiện kiểm luôn độ dài MEMORY.md; nếu phình quá, đề xuất nén riêng — không tự nén.

## Điểm agent hay đoán sai

- Đối xử "chưa đo được tần suất" như "không ai dùng" rồi đề xuất cho nghỉ — bản gốc cảnh báo đúng điều này; thiếu dữ liệu đo không phải bằng chứng.
- Ghi lý do kiểu "không đổi", "đã thay thế", "quá dài" — lý do phải tự chứa và đủ để quyết; xem yêu cầu chất lượng lý do ở Pha 2.
- Tự cho nghỉ hoặc tự gộp skill ngay trong vòng kiểm kê — kiểm kê chỉ phán quyết và đề xuất; động vào file chờ duyệt từng mục ở Pha 4.
- Chấm thiên vị skill do nhà viết so với skill thích nghi từ bên ngoài — cùng một danh sách kiểm cho mọi skill, không rẽ nhánh theo nguồn gốc.
- Chạy kiểm kê toàn bộ mỗi lần cho nhanh tay — đã có kết quả cũ thì quét nhanh phần đổi; toàn bộ chỉ khi có lý do.
