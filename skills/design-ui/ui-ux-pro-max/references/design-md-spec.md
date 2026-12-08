# Đặc tả DESIGN.md — chuẩn Google Labs (chuẩn nhà duy nhất)

> **Credits:** Viết lại bằng lời nhà từ pbakaus/impeccable (Apache-2.0), file `reference/document.md` và agent `impeccable-documenter.md`, bám đặc tả DESIGN.md chính thức của Google Labs

`DESIGN.md` là file đặt tại thư mục gốc của project, ghi lại hệ thống thiết kế thị giác hiện hành của project đó để mọi agent/lần sửa sau bám theo cùng một hệ. File này là **chuẩn nhà duy nhất** cho `DESIGN.md`: mọi project của nhà đều xuất `DESIGN.md` theo đặc tả này — kể cả khi trang được dựng bằng flow của skill `hallmark` và flow đó có bước khoá hệ thống riêng, bản khoá cuối cùng vẫn xuất theo spec này, không duy trì định dạng `DESIGN.md` thứ hai.

## 1. Cấu trúc tổng thể

Một `DESIGN.md` gồm hai lớp:

1. **Frontmatter YAML** (tuỳ chọn về hình thức, bắt buộc về kỷ luật khi có token): mang các token thiết kế ở dạng máy-đọc-được (machine-readable design token — giá trị thiết kế như màu, cỡ chữ, bo góc, được ghi ở định dạng có cấu trúc để công cụ đọc trực tiếp).
2. **Thân markdown:** tối đa **8 mục theo thứ tự cố định** (mục 3 dưới đây), dùng đúng tiêu đề canonical (tiêu đề chuẩn cố định) để file mang đi được giữa các công cụ nhận biết `DESIGN.md`.

**Nguyên tắc nền — token là normative, văn xuôi là ngữ cảnh.** *Normative* nghĩa là có giá trị chuẩn bắt buộc tuân theo: khi frontmatter và văn xuôi mâu thuẫn, **frontmatter thắng**. Văn xuôi chỉ giải thích cách áp token, không định nghĩa lại giá trị token bằng một giá trị khác. Không ghi cùng một token ở hai nơi với hai giá trị khác nhau — đó là tách nguồn sự thật (split source of truth) và bị cấm.

Mục nào không liên quan thì **bỏ hẳn**, không bịa nội dung cho đủ; các mục có mặt giữ đúng thứ tự canonical. Mục lạ ngoài 8 mục này vẫn được định dạng bảo toàn khi đọc, nhưng hướng dẫn thị giác mới phải ưu tiên cấu trúc canonical mỗi khi vừa.

## 2. Frontmatter: lược đồ token

Mẫu rút gọn:

```yaml
---
name: <tên project>
description: <một dòng mô tả ngắn>
colors:
  primary: "#b8422e"
  neutral-bg: "#faf7f2"
  # một mục cho mỗi màu đã trích; key = slug mô tả
typography:
  display:
    fontFamily: "Cormorant Garamond, Georgia, serif"
    fontSize: "4.5rem"
    fontWeight: 300
    lineHeight: 1
    letterSpacing: "0em"
  body:
    # ...
rounded:
  sm: "4px"
  md: "8px"
spacing:
  sm: "8px"
  md: "16px"
components:
  button-primary:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.neutral-bg}"
    rounded: "{rounded.sm}"
    padding: "16px 48px"
  button-primary-hover:
    backgroundColor: "{colors.primary-deep}"
---
```

Luật của frontmatter:

- **Năm nhóm token được phép ở tầng trên cùng:** `colors`, `typography`, `rounded`, `spacing`, `components` — cộng hai trường mô tả `name` và `description`. Không tự chế nhóm token ngoài lược đồ này (không đặt `motion:`, `breakpoints:`, `shadows:` ở tầng trên cùng); dữ liệu không vừa lược đồ thì ghi ở thân markdown, gắn với mục/component mà nó ảnh hưởng.
- **Tham chiếu token** dùng cú pháp `{path.to.token}` (ví dụ `{colors.primary}`, `{rounded.md}`). Component được tham chiếu tới token nguyên thuỷ (primitive); token nguyên thuỷ không tham chiếu lẫn nhau.
- **Màu chấp nhận mọi chuỗi màu CSS hợp lệ.** Hex là mặc định khuyến nghị vì tính mang đi được; nhưng nếu project đang lấy một giá trị `rgb()` / `hsl()` / `oklch()` / màu gamut rộng làm nguồn chuẩn thì giữ nguyên giá trị đó — không chuyển đổi chỉ để "đẹp hồ sơ".
- **Token con của component giới hạn ở 8 thuộc tính:** `backgroundColor`, `textColor`, `typography`, `rounded`, `padding`, `size`, `height`, `width`. Những thứ ngoài bộ này (bóng đổ, chuyển động, vòng focus, backdrop-filter…) không nhét vào frontmatter; ghi ở thân markdown trong mục tương ứng.
- **Khoá thang đo (scale key) để mở:** dùng đúng tên thang project đang dùng (`sm`/`md`/`lg`, tên riêng của project, hay bậc số) — không đổi tên về mặc định của một thư viện nào.
- **Biến thể là quy ước đặt tên, không phải lược đồ:** `button-primary` / `button-primary-hover` / `button-primary-active` là các khoá anh em ngang hàng.
- **Typography là một object theo vai trò** (`display`, `headline`, `title`, `body`, `label`…): chỉ ghi thuộc tính có thật của project (`fontFamily`, `fontSize`, `fontWeight`, `lineHeight`, `letterSpacing`, `fontFeature`, `fontVariation`).
- **Khoá màu đặt bằng slug mô tả** theo sắc/vai trò (ví dụ `oxblood-deep`), không đặt theo tên bậc chung chung kiểu `blue-800`; nhóm màu trong thân bài theo vai trò Primary / Secondary / Tertiary / Neutral — project chỉ có một màu nhấn thì chỉ ghi Primary + Neutral, không bịa Secondary/Tertiary.
- Frontmatter phải gọn: mọi mục trong đó phải ứng với một token project **thật sự đang dùng**. Thang rỗng và token bịa làm bẩn đặc tả.

## 3. Thân markdown: 8 mục theo thứ tự cố định

Đúng thứ tự này, đúng tiêu đề này (không đổi tên dù chỉ hơi khác — công cụ đọc file dựa vào tiêu đề chính xác; "Colors" chứ không phải "Color Palette & Roles", "Typography" chứ không phải "Typography Rules"):

1. `## Overview`
2. `## Colors`
3. `## Typography`
4. `## Layout`
5. `## Elevation & Depth`
6. `## Shapes`
7. `## Components`
8. `## Do's and Don'ts`

Phân bổ nội dung: bố cục responsive thuộc `Layout`; chiều sâu/bóng thuộc `Elevation & Depth`; bo góc và ngôn ngữ hình khối thuộc `Shapes`; hành vi từng component thuộc `Components`; hướng dẫn chuyển động ghi cùng hệ/component mà nó ảnh hưởng, không tách mục riêng.

Khung thân bài chuẩn (rút gọn từ spec):

```markdown
# Design System: [Tên project]

## Overview

**Creative North Star: "[Ẩn dụ đặt tên cho cả hệ, để trong ngoặc kép]"**

[2–3 đoạn mô tả toàn cảnh: cá tính, mật độ, triết lý thẩm mỹ — đi từ North Star ra ngoài.
Chỉ nêu các anti-reference (hình mẫu thị giác đã xác nhận là phải tránh) đã được xác nhận.
Kết bằng danh sách **Key Characteristics:** dạng gạch đầu dòng.]

## Colors

[Một câu mô tả tính cách bảng màu.]

### Primary
- **[Tên mô tả]** (#HEX / oklch(...)): [Dùng ở đâu và vì sao — cụ thể theo ngữ cảnh, không chỉ nêu vai trò.]

### Secondary (tuỳ chọn; bỏ nếu project chỉ có một màu nhấn)
### Tertiary (tuỳ chọn)
### Neutral
- **[Tên mô tả]** (#HEX): [Vai trò chữ / nền / viền / đường chia.]

### Named Rules (tuỳ chọn)
**The [Tên luật] Rule.** [Một mệnh lệnh ngắn, dứt khoát.]

## Typography

**Display Font:** [Họ chữ] (kèm [fallback])
**Body Font:** [Họ chữ] (kèm [fallback])
**Label/Mono Font:** [Họ chữ, nếu khác]

**Character:** [1–2 câu về tính cách của cặp chữ.]

### Hierarchy
- **Display** ([weight], [size/clamp], [line-height]): [Mục đích; xuất hiện ở đâu.]
- **Headline** / **Title** / **Body** / **Label**: [tương tự; Body ghi cả độ dài dòng tối đa nếu liên quan, ví dụ 65–75ch.]

## Layout

[Mô hình lưới/không gian, hành vi container, mật độ, thay đổi theo responsive, nhịp khoảng cách.
Chỉ ghi số đo chính xác khi đã quan sát được.]

## Elevation & Depth

[Một đoạn: hệ dùng bóng đổ, phân lớp bằng sắc độ (tonal layering), hay kết hợp?
Nếu không dùng bóng, nói rõ và mô tả cách tạo chiều sâu thay thế.]

### Shadow Vocabulary (nếu có)
- **[Tên vai trò]** (`box-shadow: [giá trị chính xác]`): [Khi nào dùng.]

## Shapes

[Ngôn ngữ hình khối: chiến lược bo góc, viền, cắt xén (clipping), và mọi hình bóng/silhouette lặp lại.]

## Components

Mỗi component mở đầu bằng một dòng tính cách, rồi ghi hình khối, gán màu, các trạng thái và hành vi đặc trưng.
Các nhóm thường gặp: Buttons, Chips, Cards / Containers, Inputs / Fields, Navigation,
và một component dấu ấn (signature component) nếu project có component riêng định hình hệ.

## Do's and Don'ts

Luật chắn (guardrail) cụ thể, bám vào bản đã triển khai thật hoặc quyết định đã xác nhận của người dùng.
Mỗi dòng mở đầu bằng "Do" hoặc "Don't", chỉ kèm số đo chính xác khi đã xác lập.
Không biến một khái niệm/chiến lược của một bề mặt cụ thể thành cấm kỵ toàn hệ.
```

## 4. Quy trình documenter — sinh từ artifact đã ship, không sinh từ ý định

Đây là kỷ luật cốt lõi của chuẩn này, lấy từ agent `documenter` của Impeccable:

- **Sự thật nền là artifact đã ship (shipped artifact — bản đã dựng/giao thật).** Mọi token và luật ghi vào `DESIGN.md` phải có bằng chứng trong code/bản dựng đã hoàn thành, không lấy từ kế hoạch hay ý định ban đầu. Viết hệ thống *sau* khi dựng xong là có chủ đích: một cuốn luật viết trước khi dựng sẽ bị đem ra chống lại thực tế thay vì mô tả thực tế. Khi bản dựng và hướng thiết kế ban đầu lệch nhau, **bản dựng thắng**, và văn xuôi có thể ghi nhận chỗ lệch đó.
- **Khi nào chạy quy trình này:** (a) bản dựng đầu tiên của một hệ mới đã xong và các quyết định tạm cần được "đóng băng" thành hệ; (b) project có hệ thị giác nhất quán đang chạy nhưng chưa có `DESIGN.md`; (c) `DESIGN.md` hiện có đã cũ, hệ đã trôi (drift) khỏi nó; (d) trước một đợt redesign lớn, để chụp lại trạng thái hiện hành làm mốc đối chiếu.
- **Chế độ seed (hạt giống) cho project chưa có gì để trích:** khi chưa có code/token/bản render nào, `DESIGN.md` chỉ là bản seed định hướng — frontmatter tối thiểu chỉ có `name` và `description`, thân bài ghi hướng đã chốt và đánh dấu trung thực những gì chưa quyết bằng `[to be resolved during implementation]`, bỏ hẳn mục `Components`, đầu file mang dòng đánh dấu seed. Không giả vờ token triển khai đã tồn tại. Khi đã có code, chạy lại quy trình trích xuất để thay seed bằng bản đầy đủ. Nếu bản quét thấy đã có hệ đang chạy nhất quán thì không lặng lẽ chuyển sang seed — hệ hiện hành thắng.
- **Không ghi đè lặng lẽ:** nếu `DESIGN.md` đã tồn tại, phải cho người dùng thấy file hiện có trước và để họ chọn một trong ba: **refresh** (làm mới theo bản dựng), **overwrite** (ghi đè), hoặc **merge** (gộp — giữ các quyết định hiện hành đã xác nhận và đối chiếu với bản dựng). Chưa có lựa chọn thì chưa viết. Ngoại lệ duy nhất: bản dựng đầu tiên trên một seed do chính người dùng đã chốt trước đó — khi đó lựa chọn mặc định là refresh, không cần hỏi lại.
- **Không phong thánh (canonize) lỗi thành luật:** hai cách một luật ghi sai hay gặp — (1) một điều cấm lại cấm đúng thủ pháp mà chính hệ đang dùng như vật liệu gốc của nó; (2) một giá trị được ghi vào chỉ để hợp thức hoá một khiếm khuyết. Kiểm mọi điều cấm đối chiếu với vật liệu của chính hệ; một giá trị giành được chỗ của nó nhờ bản dựng và nhờ tính đọc được, không bao giờ nhờ việc nó làm một finding (phát hiện lỗi) biến mất. Phần tử mà sàn chất lượng cấm (ví dụ nhãn kicker/eyebrow trang trí, bóng đổ lệch cứng ngoài hệ neobrutalist thật, icon bằng ký tự glyph, font hiển thị của hệ điều hành) nếu lỡ có trong bản dựng thì ghi nhận là **khiếm khuyết bản dựng đang mang**, không bao giờ ghi thành luật hệ thống cho các bề mặt sau kế thừa.
- **Chỉ ghi luật bền và được dùng lại:** trích những gì thật sự lặp lại trong bản dựng; giá trị dùng một lần (one-off) làm bẩn hệ nếu ghi vào. Chỉ ghi component thật sự tồn tại — project chỉ có nút và thẻ thì chỉ ghi nút và thẻ.
- **Ràng buộc sản phẩm bền mới được vào:** một cam kết thương hiệu bền (logo/asset danh tính cố định, nhu cầu accessibility, cam kết brand đã xác nhận) có thể ràng buộc `DESIGN.md`; chiến lược của từng trang/bề mặt thì ở lại tài liệu của bề mặt đó, không đưa vào đây. `DESIGN.md` thuần thị giác — không chép lại nội dung thuộc về tài liệu sản phẩm.

## 5. Kỷ luật viết

- **Frontmatter trước, văn xuôi sau.** Token vào YAML; văn xuôi đặt token vào ngữ cảnh. Không định nghĩa lại giá trị token ở hai nơi.
- **Mô tả dẫn trước, kỹ thuật trong ngoặc:** "Bo cong nhẹ nhàng (radius 8px)" thay vì chỉ "rounded-lg"; luôn kèm số chính xác trong ngoặc (hex, px/rem, weight) cạnh phần mô tả.
- **Chức năng hơn trang trí:** với mỗi token, nói nó dùng **ở đâu và vì sao**, không chỉ nó **là gì**.
- **Dùng Named Rules:** dạng `**The [Tên] Rule.** [mệnh đề ngắn]` — dễ nhớ, dễ trích dẫn, bám với agent đọc sau hơn danh sách gạch đầu dòng rời rạc; nhắm 1–3 luật đặt tên cho mỗi mục.
- **Dứt khoát ở nơi bằng chứng dứt khoát:** ngôn ngữ cứng cho bất biến thật, ngôn ngữ mềm cho hướng dẫn tạm.
- **Dịch mã nguồn sang ngôn ngữ mô tả:** không dán nguyên tên class CSS vào `DESIGN.md`.
