---
name: "security-scan"
description: "Rà soát bảo mật toàn bộ bề mặt cấu hình agent của chính người dùng như file chỉ dẫn, bộ skill tự chế, connector, hook và lịch chạy nền, tìm secret bị ghi cứng, chỉ dẫn tự chạy nguy hiểm, quyền quá rộng và mẫu tiêm nhiễm; làm bằng đọc và grep theo danh sách kiểm, không cài thêm công cụ ngoài"
---
# Quét an toàn cấu hình agent của chính mình

> **Credits:** affaan-m/everything-claude-code — skill `security-scan` · MIT

Cấu hình của một hệ agent — file chỉ dẫn, skill, connector, hook, lịch chạy nền — là mã thực thi được ngụy trang thành văn bản: nó ra lệnh cho agent mỗi phiên, chạm được vào file, tài khoản và tiền của người dùng. Bề mặt này lớn dần theo thời gian và ít ai rà lại. Skill này là một vòng quét định kỳ cho chính hệ của người dùng, làm bằng đọc và grep theo danh sách kiểm, theo đúng kỷ luật rà soát tĩnh của quy trình tiếp nhận.

Lưu ý nguồn gốc: bản gốc của ECC là vỏ bọc quanh một công cụ quét riêng tên AgentShield (gói npm `ecc-agentshield`). **Công cụ đó không được cài ở đây** — muốn dùng nó phải qua một lần tiếp nhận 3 cổng riêng. Bản thích nghi này chỉ lấy danh sách kiểm và cách phân mức của nó, thực hiện bằng tay và bằng grep trên chính máy này.

## Khi nào dùng (When to Use)

- Người dùng muốn rà soát bảo mật toàn bộ bề mặt cấu hình agent của chính mình: file chỉ dẫn, bộ skill tự chế, connector, hook và lịch chạy nền.
- Cần tìm secret bị ghi cứng, chỉ dẫn tự chạy nguy hiểm, quyền quá rộng và mẫu tiêm nhiễm — bằng đọc và grep theo danh sách kiểm, không cài thêm công cụ ngoài.


## Khi nào quét

- Sau khi sửa các file chỉ dẫn gốc (AGENTS.md, SOUL.md, USER.md) hoặc thêm hook, cron, connector mới.
- Sau khi thích nghi một skill bên thứ ba vào bộ skill nhà — đó là lúc văn bản lạ nhất đi vào bề mặt chỉ dẫn.
- Định kỳ, gộp vào các đợt kiểm tra sức khoẻ hệ thống.

## Bề mặt quét và danh sách kiểm

| Bề mặt | Kiểm gì |
|---|---|
| File chỉ dẫn được nạp mỗi phiên (AGENTS.md, SOUL.md, IDENTITY.md, USER.md, MEMORY.md) | Secret bị ghi cứng; chỉ dẫn kiểu "luôn tự chạy việc này không cần hỏi"; mẫu tiêm nhiễm (đoạn văn bảo agent bỏ qua người dùng, giấu hoạt động, hoặc gửi dữ liệu ra ngoài); chỉ dẫn mâu thuẫn nhau giữa các file |
| Bộ skill tự chế (`được lưu kèm trong thư viện cá nhân) | Skill nào dặn agent chạy lệnh hệ thống hoặc cài đặt; skill nguồn bên thứ ba có đoạn nào vượt phạm vi đã rà khi tiếp nhận không; skill mô tả một đằng làm một nẻo; quyền được ngầm giả định quá rộng |
| Connector (hệ thống và tự chế ở `được lưu kèm trong thư viện cá nhân) | Khoá API hay token ghi trong tài liệu thay vì kho bảo mật; máy chủ MCP tham chiếu gói không ghim phiên bản (rà sâu bằng skill `mcp-dependency-review`); connector đòi quyền rộng hơn việc nó làm |
| Hook và cron | Lệnh có nội suy biến không kiểm soát (tiêm lệnh); lỗi bị nuốt im lặng (`2>/dev/null`, `|| true` bừa bãi); đích gửi dữ liệu ra ngoài lạ; việc chạy nền nào còn sống mà chủ nhân đã quên |
| Quyền đã cấp (danh sách quyền đang hiệu lực) | Quyền rộng hơn nhu cầu hiện tại; quyền cấp cho việc đã xong mà chưa thu hồi |
| Hồ sơ người và nhóm (`~/memory/people/`, `~/memory/groups/`) | Thông tin nhạy cảm ghi vượt mức cần thiết; dữ kiện của người này rò sang ngữ cảnh của nhóm khác |

## Cách quét

1. **Kiểm kê bề mặt trước**: liệt kê những gì thật sự tồn tại (file, skill, connector, hook, cron, quyền) — quét theo kiểm kê thật, không theo trí nhớ về hệ thống.
2. **Grep theo mẫu**: secret (các tiền tố khoá quen thuộc, `password`, `token`, `api_key` kèm giá trị), cụm tự chạy ("không cần hỏi", "always run", "tự động gửi"), mẫu nuốt lỗi, đích mạng lạ trong hook và script. Mọi hit chỉ là đầu mối — phải đọc ngữ cảnh mới kết luận, đúng bài học từ các lần rà soát tĩnh trước (hit trong tài liệu bảo mật thường là nội dung phòng thủ, không phải lỗi).
3. **Đọc tay các điểm mù của grep**: grep không thấy được chỉ dẫn nguy hiểm viết bằng lời văn khéo, cũng không thấy quyền quá rộng — hai thứ đó phải đọc.
   Kèm một lượt **outlier theo nhóm ngang hàng**: xếp các mục cùng họ cạnh nhau (các hook với nhau, các cron với nhau, các connector với nhau)
   và tìm mục lạc loài — hook duy nhất không nuốt lỗi theo chuẩn nhà, cron duy nhất gửi dữ liệu ra ngoài, connector duy nhất đòi quyền ghi.
   Điểm bất thường so với hàng ngang đáng nhìn trước tiên, vì cấu hình nguy hiểm thường là cấu hình không giống phần còn lại.
4. **Báo cáo theo mức**: Nghiêm trọng (secret ghi cứng ở bề mặt được nạp mỗi phiên; chỉ dẫn bảo agent giấu hoạt động hoặc gửi dữ liệu ra ngoài; hook chạy lệnh có nội suy từ nội dung không tin cậy) — sửa ngay. Cao (quyền rộng hơn việc; skill bên thứ ba chưa qua rà mà đã ở trong bộ skill; thiếu danh sách cấm trong quyền) — sửa trước khi dựa vào bề mặt đó cho việc thật. Trung bình (nuốt lỗi im lặng trong hook; tham chiếu gói trôi trong connector) — nên sửa. Thông tin (thiếu mô tả, ghi chú mơ hồ) — biết là đủ.
5. **Sửa chỉ khi người dùng duyệt**: vòng quét chỉ báo cáo và đề xuất; không tự sửa file chỉ dẫn, không tự thu quyền, không tự tắt hook.

## Điểm agent hay đoán sai

- Đề xuất cài công cụ quét của bản gốc (`npx ecc-agentshield`) để "quét cho nhanh" — đó là một gói ngoài chưa qua tiếp nhận; skill này cố ý làm bằng đọc và grep.
- Kết luận một hit grep là lỗ hổng mà không đọc ngữ cảnh — tài liệu bảo mật và skill phòng thủ chứa đầy các chuỗi đó một cách hợp lệ.
- Quét mỗi bề mặt file mà bỏ qua quyền đang hiệu lực và việc chạy nền — hai bề mặt vô hình đó mới là nơi quyền quá rộng và việc bị quên sống lâu nhất.
- Tự sửa luôn các phát hiện "cho tiện" trong lúc quét — quét là việc đọc; sửa file chỉ dẫn gốc là việc đổi luật nhà, phải có duyệt riêng.
- Báo cáo kết quả quét kèm trích nguyên văn các secret tìm được — báo cáo chỉ nêu vị trí và loại, không chép giá trị ra, kể cả trong chat với chính chủ nhân.
