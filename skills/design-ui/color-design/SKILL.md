---
name: "color-design"
description: "Thiết kế và kiểm chứng màu cho giao diện, trang web, nhận diện thương hiệu và bao bì theo hệ chắt lọc từ Meta Astryx: sinh thang màu OKLCH từ một màu hạt giống bằng script kèm theo, tổ chức màu thành token ngữ nghĩa theo vai trò (bề mặt, chữ, nhấn, trạng thái) với cặp sáng/tối, áp luật nhấn (một hành động chính mỗi nhóm, màu trạng thái chỉ dùng đúng nghĩa) và kiểm tra tương phản WCAG. Dùng khi người dùng cần chọn/phối màu, xây palette thương hiệu, định theme sáng/tối, hoặc hỏi màu này có đọc được, có hợp nhau không."
---
# Thiết kế màu: palette, token ngữ nghĩa và nhấn

> **Credits:** Chắt lọc từ phần màu của meta/astryx (MIT)

_Chắt lọc và thích nghi cho Muse từ hệ màu của **Meta Astryx** (repo meta/astryx, MIT; file `LICENSE` giữ kèm thư mục này; nguồn gốc lưu ở `được lưu kèm trong thư viện cá nhân). Astryx là design system React — phần framework đó không mang sang. Phần mang sang là tri thức màu của nó, vốn không phụ thuộc framework: mô hình token ngữ nghĩa (~100 token), luật nhấn trong `docs/design/color-emphasis.md` (bản nháp thiết kế của Meta — dùng như nguyên tắc, không phải chuẩn đã phê duyệt), các do/don't trong tài liệu màu dành cho agent, và recipe sinh palette `astryx-oklch-v1` được viết lại thành script chạy được ở `scripts/palette.mjs`._

## Khi nào dùng

- Chọn hoặc xây **palette** cho một thương hiệu, gian hàng, bao bì, trang web, hoặc một Space/giao diện Muse dựng cho người dùng.
- Tổ chức màu của một giao diện thành **token ngữ nghĩa** có cặp sáng/tối thay vì rải hex tự do.
- Kiểm chứng một cặp màu: chữ này trên nền này có đọc được không, nút này có nổi đúng mức không.
- Định tông màu cho một phong cách phim trong skill `code-filmmaking` (mỗi STYLE.md có luật màu riêng — skill này hỗ trợ phần sinh thang và kiểm tương phản, luật màu của style vẫn thắng).

## Nguyên lý 1 — Màu là vai trò, không phải hình thức

- Đặt tên và suy nghĩ theo **vai trò**: bề mặt, chữ chính/phụ, nhấn, trạng thái. Không bao giờ gắn một quyết định thiết kế vào một hex trần ("nút màu #2563EB") — gắn vào vai trò ("nút dùng accent"), còn hex là giá trị mà theme cấp cho vai trò đó.
- Thứ bậc bề mặt cố định: **body → surface → card → popover**. Lớp sau phải phân biệt được với lớp trước ở cả hai chế độ sáng/tối.
- Từ vựng token đầy đủ theo họ (background / text / icon / border / on-* / overlay / status) nằm ở `references/tu-vung-token-mau.md` — đọc file đó trước khi đặt tên token cho một dự án.
- Cặp `on-*`: nội dung ngồi trên nền màu nào thì dùng token `on-` của nền đó. Dùng `on-accent` trên nền thường là lỗi.
- Mọi giá trị đều có **cặp sáng/tối**: trong CSS dùng biến tùy chỉnh ghi cả hai giá trị (cặp `[light, dark]` và cơ chế `light-dark()` như Astryx, hoặc media query `prefers-color-scheme`). Không giao một bảng màu chỉ có chế độ sáng.

## Nguyên lý 2 — Luật nhấn (từ đặc tả color-emphasis của Astryx)

- **DR1 — Tiền cảnh và nền là một quyết định.** Không chốt một màu đơn lẻ; luôn chốt cặp màu chữ + bề mặt nó ngồi lên, và kiểm cặp đó.
- **DR2 — Màu trung tính đi theo vai trò.** Lớp phủ tương tác, rãnh (track), vùng chứa và phần tử tự đóng gói phải phân biệt được với nhau ngay cả khi giá trị trung tính của chúng gần nhau.
- **DR3 — Nhấn phải hiếm.** Mỗi nhóm hành động cục bộ chỉ có **một** hành động chính được nhấn rõ; các hành động còn lại lặng hơn. Nhấn mọi thứ tức là không nhấn gì cả.
- **DR4 — Trạng thái giữ đúng hợp đồng của nó.** Màu trạng thái (info/success/warning/error) chỉ dùng cho đúng nghĩa trạng thái, và không bao giờ là tín hiệu duy nhất — giữ thêm tín hiệu phi màu (chữ, icon, vị trí) đi kèm.
- **DR5 — Lớp phủ tương tác giữ nguyên bối cảnh.** Màu hover/press là nhuốm trong suốt **kết hợp** với bề mặt bên dưới, không phải một khối đục không liên quan đè lên.
- **DR6 — Nhấn sống sót khi nén mật độ.** Khi hành động bị gộp hoặc di chuyển (màn hình hẹp, menu thu gọn), hành động chính vẫn phải nhận ra được mà không cần khuếch đại mọi thứ còn lại.
- **DR7 — Hover chỉ là phản hồi tuỳ chọn.** Đường chạm và bàn phím phải giữ nguyên nghĩa trạng thái mà không phụ thuộc vào màu hover.

## Nguyên lý 3 — Sinh thang màu bằng OKLCH, không chế bằng mắt

Khi cần một thang màu (ramp) từ một màu thương hiệu/hạt giống, dùng script kèm skill — đừng tự pha các cấp bằng mắt:

```
node được lưu kèm trong thư viện cá nhân '#B33A2B' --name retro --css
node được lưu kèm trong thư viện cá nhân '#B33A2B' --stops 21      # thang mịn 21 bậc
node được lưu kèm trong thư viện cá nhân '#B33A2B' --dark          # biến thể chế độ tối (chroma x0.85)
node được lưu kèm trong thư viện cá nhân contrast '#FFFFFF' '#B33A2B'
```

Script cài lại recipe `astryx-oklch-v1`: tone 0–100 ánh xạ sang độ sáng OKLab qua nghịch đảo CIE L*; chroma đi theo đường bao sin (thấp ở hai đầu, cao ở giữa) chuẩn hoá theo màu hạt giống; hue cam/vàng được kéo nhẹ ở tone tối; hue xanh lá/cyan bị giảm chroma ở tone cao; mọi màu đều kẹp vào gamut sRGB. Ánh xạ tone sang vai trò thường dùng: nền sáng lấy tone 90–100, bề mặt lặng 80–90, viền 60–75, nhấn chính quanh tone 40–55 (nơi màu hạt giống thường rơi), chữ trên nền sáng lấy tone 10–25. Đây là gợi ý mở đầu — quyết định cuối cùng luôn qua bước kiểm cặp ở Nguyên lý 4.

Màu trung tính (ramp xám cho body/text/border): chạy script với một màu hạt giống có chroma rất thấp (ví dụ `#8A8682` cho trung tính ấm, `#83898F` cho trung tính lạnh) để được ramp trung tính nhuốm nhẹ cùng tông với thương hiệu, thay vì xám thuần vô cảm.

## Nguyên lý 4 — Kiểm chứng bằng số trước khi giao

- Mọi cặp chữ/nền chính phải đo tương phản bằng `palette.mjs contrast`: chữ thường cần **≥ 4.5:1** (AA), chữ lớn và yếu tố đồ hoạ cần **≥ 3:1**. Không đạt thì đổi tone của một phía trong ramp (thường là làm chữ tối/sáng thêm một bậc), không đổi hue tuỳ tiện.
- Kiểm cả hai chế độ: cặp đạt ở chế độ sáng chưa chắc đạt ở chế độ tối, nhất là với màu nhấn và màu trạng thái.
- Kiểm các trạng thái rest/hover/press/focus/selected/disabled có phân biệt được với nhau không; chữ disabled vẫn phải phân biệt được với chữ secondary (DR2).
- Khi giao một palette/theme, trình bày kèm bằng chứng: bảng token → giá trị sáng/tối, và tỉ lệ tương phản của các cặp chính. Không giao bảng màu trần không có số kiểm chứng.

## Nên và không nên (từ tài liệu màu cho agent của Astryx)

**Nên**

- Dùng token ngữ nghĩa thay cho hex trần trong mọi file giao diện.
- Dựa vào thứ bậc bề mặt để tạo lớp, thay vì đổ bóng và viền tuỳ tiện.
- Màu trạng thái chỉ cho nghĩa trạng thái.

**Không nên**

- Hardcode hex — chúng không tự thích ứng với chế độ tối hay theme khác.
- Trộn màu nhấn với màu trạng thái trong cùng một ngữ cảnh.
- Dùng token `on-*` trên nền không phải cặp của nó.

## Phạm vi trung thực

Skill này là tri thức màu đã chắt lọc + một script sinh ramp/kiểm tương phản đã chạy thử trên máy này. Nó **không** cài Astryx, không tạo project React, và không thay thế việc kiểm chứng thị giác cuối cùng: khi sản phẩm là trang web/Space thật, vẫn phải render và nhìn kết quả (đúng kỷ luật của các skill dựng khác). Đặc tả color-emphasis của Meta đang ở trạng thái nháp (draft) trong repo gốc — các luật DR được dùng như nguyên tắc thiết kế tốt, không trích dẫn như chuẩn ngành đã phê duyệt.

## Điểm agent hay đoán sai

- Đoán mã hex bằng mắt thay vì sinh thang OKLCH từ một màu hạt giống bằng `scripts/palette.mjs`.
- Lấy màu nhấn (accent) làm màu chữ thân bài hoặc nền lớn — luật nhấn: một hành động chính mỗi nhóm, màu trạng thái chỉ dùng đúng nghĩa của nó.
- Chỉ làm bản sáng rồi đảo màu thành bản tối — mỗi token phải có cặp sáng/tối được định nghĩa riêng.
- Tự nhận xét "tương phản đủ" mà không đo WCAG bằng script.
