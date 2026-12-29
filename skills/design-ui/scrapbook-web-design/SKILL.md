---
name: scrapbook-web-design
description: "Thiết kế và dựng website, landing page hoặc trang thương hiệu cho mảng scrapbook, journaling và paper crafts với thẩm mỹ giấy và vẽ tay (kết cấu giấy, nét mực, sticker, băng washi) dựa trên hai thư viện React MIT là Looseleaf (123 component + 61 block gồm Checkout, Pricing, Notes) và Sketchbook UI. Dùng khi người dùng muốn làm website kênh bán riêng cho shop scrapbook, trang giới thiệu sản phẩm giấy, landing cho chiến dịch, hoặc bất kỳ trang web nào cần giao diện như một cuốn sổ tay vẽ tay. Không dùng cho giao diện app AI/video (thuộc skill video-ui-design) hay việc chọn màu thuần tuý (thuộc skill color-design)."
---

# Làm website scrapbook phong cách sổ tay vẽ tay

> **Credits:** Chắt lọc từ phân tích 7 thư viện UI (chính: Looseleaf và Sketchbook UI, đều MIT — chỉ phân tích từ xa, chưa tải về) · Tạo 2026-11-09

_Chắt lọc và thích nghi cho Muse từ hai thư viện React mã nguồn mở cùng một thẩm mỹ "trang web như cuốn sổ tay": **Looseleaf** (kevintngo/looseleaf, MIT — "shadcn/ui, drawn by hand", 123 component + 61 block, v0.2.0 tại ngày kiểm 2026-11-09) và **Sketchbook UI** (sarthakrawat-1/sketchbook-ui, MIT, 20 component). Phân tích gốc đã kiểm chứng: `được lưu kèm trong thư viện cá nhân Cả hai đều theo mô hình registry kiểu shadcn: cài là chép source vào project, code thuộc về mình — không phụ thuộc runtime của tác giả._

## Khi nào dùng

- Dựng **website kênh bán riêng** cho shop scrapbook/journaling: trang chủ, danh mục, trang sản phẩm, giỏ hàng, checkout.
- Landing page cho một bộ sưu tập, kit theo mùa, hoặc chiến dịch của mảng scrapbook.
- Trang nội dung kiểu nhật ký/sổ tay (góc journaling, hướng dẫn, câu chuyện thương hiệu).
- Bất kỳ trang web nào người dùng muốn có diện mạo giấy + vẽ tay thay vì giao diện phẳng phổ thông.
- Trang landing/kể chuyện cuộn trang cần chiều sâu parallax 2.5D (lớp tiền cảnh trượt qua tiêu đề): đọc `references/parallax-25d-tach-lop-qa-tuong-phan.md` — kế hoạch ba mặt phẳng sâu, làm sạch lớp RGBA, QA tương phản theo pixel; sinh ảnh qua Flow, không transparency gốc nên phải đo lại viền alpha.

## Chọn thư viện

**Mặc định: Looseleaf.** Lý do: quy mô áp đảo (123 component so với 20), có sẵn **61 block trọn trang** gồm Checkout, Pricing, Landing hero, Notes app, Dashboard, Inbox, Settings — đủ khung cho một website bán hàng; giữ nguyên API và cấu trúc file của shadcn nên không phải học hệ mới; có engine mực (ink engine) vẽ mọi trạng thái bằng SVG cùng một nét bút, 5 loại bút (felt-tip, ballpoint, pencil, marker, highlighter), nhiều loại giấy (kẻ dòng, caro, kraft, tracing, mép xé, băng washi).

**Chọn Sketchbook UI khi:** project cần nhẹ (<70 kB gzip, không phụ thuộc runtime ngoài React), không dùng Tailwind, hoặc chỉ cần vài component điểm xuyết. Đánh đổi: mới 20 component, đang beta, **chưa có dark mode**, chưa có gói npm (chép `src/components/` + `src/lib/` + globals.css vào project, bọc app trong `<SketchProvider>`).

**Rủi ro phải nói rõ khi dùng Looseleaf:** repo mới tạo 2026-11-01, phiên bản v0.2.0, một tác giả. Giảm rủi ro bằng chính mô hình của nó: source đã chép vào project là của mình, nên tác giả dừng bảo trì cũng không làm site chết; ghim phiên bản registry đã lấy, không tự cập nhật hàng loạt giữa chừng.

## Cách cài (Looseleaf, đã kiểm từ tài liệu chính thức)

_Ghim phiên bản: CLI shadcn đã ghim ở `4.23.0` (kiểm chứng trên npm registry ngày 2026-11-23, theo phát hiện của vòng quét security-scan) — không quay lại dùng `@latest`; muốn nâng phiên bản thì kiểm chứng và sửa số ghim có chủ đích._

Điều kiện: project React 19 + Tailwind CSS v4, đã chạy `npx shadcn@4.23.0 init`.

```bash
# Đăng ký namespace một lần cho mỗi project
npx shadcn@4.23.0 registry add "@looseleaf=https://kevintngo.github.io/looseleaf/r/{name}.json"

# Lấy cả bộ (theme, font, ink engine, mọi component)
npx shadcn@4.23.0 add @looseleaf/looseleaf

# Hoặc cài lẻ / lấy block
npx shadcn@4.23.0 add @looseleaf/button
npx shadcn@4.23.0 add @looseleaf/login-01
```

Bọc app bằng `InkProvider` từ `@/lib/ink/react` (kèm `TooltipProvider` và `Toaster`). Mọi token là biến CSS `--ll-*`; tên ngữ nghĩa của shadcn (`--background`, `--primary`...) alias sang các biến này, ghi đè ở đó khi cần chỉnh tông.

## Luật phong cách

- **Một bàn tay, một buổi vẽ.** Toàn site dùng cùng một hệ nét (một loại bút chủ đạo, một độ rung/wobble thống nhất). Trộn nhiều cường độ vẽ tay khác nhau là lỗi làm site trông như lắp ghép.
- **Giấy là nền, không phải trò đùa.** Chọn 1–2 loại giấy làm nền chính (ví dụ giấy kẻ dòng cho vùng nội dung, giấy kraft cho dải nhấn). Vùng giá tiền, form checkout, thông tin giao hàng giữ nền sạch và tương phản cao — thẩm mỹ phục vụ mua hàng, không cản mua hàng.
- **Vẽ tay lùi lại ở điểm quyết định.** Nút mua, giá, chọn biến thể, form thanh toán: giữ chữ rõ, tương phản đạt chuẩn (kiểm bằng skill `color-design`), hiệu ứng rung/tilt chỉ ở mức trang trí nhẹ. Độ "sketch" cao dành cho hero, tiêu đề mục, góc nhật ký.
- **Màu đi qua skill `color-design`.** Palette của site (mực terracotta của Looseleaf là một gợi ý tông ấm hợp giấy) phải được tổ chức thành token ngữ nghĩa có cặp sáng/tối và kiểm tương phản WCAG trước khi giao — không rải hex tự do.
- **Chữ và dấu tiếng Việt là điểm phải kiểm trước tiên.** Font tay đi kèm (Kevin Sans với 3 vai trò hand/script/type) **chưa được kiểm chứng về glyph tiếng Việt** — trước khi chốt font cho site tiếng Việt, render thử một đoạn có đủ dấu (ă, â, ê, ô, ơ, ư, đ và các dấu thanh) ở cả 3 vai trò. Thiếu glyph thì thay bằng font tay có hỗ trợ tiếng Việt cho vai trò đó và giữ nguyên hệ thống vai trò, đừng để trình duyệt tự thay font từng chữ.

## Khung trang cho website bán hàng scrapbook

1. **Trang chủ:** hero kiểu trang sổ mở (tiêu đề script + sticker + băng washi), dải bộ sưu tập, sản phẩm nổi bật dạng lưới thẻ giấy.
2. **Danh mục / sản phẩm:** lưới thẻ, bộ lọc; trang chi tiết có ảnh lớn, chọn biến thể, giá và nút mua nổi bật nhất trang.
3. **Giỏ hàng + checkout:** dùng block Checkout của Looseleaf làm khung; thông tin giao hàng/thanh toán theo đúng thói quen mua sắm của thị trường đích (COD, chuyển khoản, ví) — phần nghiệp vụ lấy từ skill `agency-cross-border-e-commerce-specialist`, skill này chỉ lo diện mạo.
4. **Góc nhật ký:** block Notes cho bài hướng dẫn journaling, ý tưởng trang trí, câu chuyện sản phẩm — đây là phần biến website thành kênh nội dung, đúng vòng lặp nội dung của mảng scrapbook.
5. **Tin cậy:** chính sách đổi trả, giao hàng, liên hệ — trình bày như ghi chú tay nhưng chữ phải đọc rõ.

## Nếu điểm đến là Space/mockup của Muse thay vì project React thật

Không cài thư viện vào Space. Thay vào đó mô phỏng thẩm mỹ bằng CSS/SVG trong artifact: nền giấy (màu ấm + vân nhẹ), viền vẽ tay bằng SVG path không đều, chi tiết washi/sticker bằng phần tử xoay nhẹ, font tay có hỗ trợ tiếng Việt. Giữ nguyên các luật phong cách ở trên — bản mockup đúng tinh thần là đủ để người dùng duyệt hướng trước khi dựng bản React thật.

## Kiểm trước khi giao

- Đủ dấu tiếng Việt ở mọi font được dùng, trên cả tiêu đề và nội dung.
- Tương phản chữ/nền ở giá, nút mua, form: đạt AA (dùng script của `color-design`).
- Luồng mua trọn: danh mục → sản phẩm → giỏ → checkout chạy được, không có bước nào bị hiệu ứng vẽ tay làm khó bấm trên mobile.
- Xem thử ở khung hình điện thoại tầm trung: khách Shopee/Facebook chủ yếu vào bằng điện thoại; hiệu ứng SVG nhiều phải vẫn mượt và tải nhanh.
- Ghi lại trong project: phiên bản Looseleaf/Sketchbook đã lấy source, ngày lấy, và những component đã sửa tay — để lần cập nhật sau biết mình đang đứng ở đâu.

## Điểm agent hay đoán sai

- Chọn font vẽ tay mà không kiểm tra ký tự tiếng Việt có dấu — font của Looseleaf (Kevin Sans) chưa được kiểm chứng cho tiếng Việt.
- Để phong cách vẽ tay lấn vào khu vực giá, nút mua và checkout — ở đó nét vẽ tay phải lùi lại để giữ dễ đọc và tin cậy.
- Coi Looseleaf là thư viện ổn định lâu năm — nó mới v0.2.0 (2026-11); khi dùng thật phải ghim phiên bản, và mã nguồn đã sao chép vào dự án là của mình.
