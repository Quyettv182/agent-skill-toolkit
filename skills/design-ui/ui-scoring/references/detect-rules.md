# Đặc tả quy tắc bộ dò — rà mã bằng mắt, không chạy mã (36 quy tắc gốc + các họ bổ sung từ Impeccable và cổng render của Hallmark)

> **Credits:** Đặc tả viết lại từ bộ dò `detect.js` của erkamyaman/unslop-anything (MIT, © Erkam Yaman; ý tưởng bộ dò xác định từ Impeccable của Paul Bakaus, Apache-2.0)

File này là dạng **đặc tả** (mô tả bằng lời) của 36 quy tắc gốc trong `assets/detect.js`, cộng các họ bổ sung 2026-12-08 ghi rõ ở từng mục dưới đây. Mã gốc nằm ở `assets/detect.js` ở trạng thái **đóng băng, cấm chạy** (xem `assets/GHI-CHU-detect.md`). Đặc tả này tồn tại để agent rà mã nguồn project **bằng mắt và grep** khi project có mã đi kèm, mà không cần chạy bất cứ script nào của upstream — kỷ luật này áp như nhau cho mọi họ bổ sung: chỉ đặc tả chữ, không engine của Impeccable, không script của Hallmark.

## Kỷ luật dùng đặc tả (không thương lượng)

- **Hit chỉ là manh mối.** Một chỗ mã khớp mẫu dưới đây mới là *hit* (một lần khớp mẫu). Hit chỉ thành tell bị trừ điểm sau khi **xác minh được trên bản render hoặc DOM đã render** của trang. Hit không xác minh được → ghi vào mục "chưa kiểm được" của báo cáo, **không trừ điểm**.
- **Không render được thì không có điểm** — rà mã không bao giờ tự nó sinh điểm, kể cả khi hit dày đặc. Luật này thắng mọi dòng trong file này.
- **Ánh xạ mức:** mức gốc của upstream "noticeable" → **Must fix** (−7), "minor" → **Worth fixing** (−4), trừ khi cột "Cột + mức" ghi khác. Cột và mức dưới đây là phán quyết của nhà, đã chốt sẵn để người chấm không ứng tác.
- **Ngoại lệ "giữ":** hit rơi vào ngoại lệ ở cột cuối thì không phải tell — ghi vào danh sách "giữ" kèm lý do như mọi tell được giữ khác (Bước 2 của SKILL.md), và phán quyết của `DESIGN.md` của project vẫn thắng mọi ngoại lệ viết ở đây.
- Quy tắc ghi "chỉ mobile" **không vào điểm web** — đặc tả đầy đủ của chúng ở `references/mobile-tells.md`, chế độ không-điểm.

## Họ looks-generated — vẻ ngoài sinh máy (13)

| id | Mẫu nhận diện khi rà mã | Cột + mức | Ngoại lệ "giữ" |
|---|---|---|---|
| `slop-gradient` | Gradient tím/indigo/hồng trên hero, nút, nền (`linear-gradient` họ tím, `from-purple-*`, `via-pink-*`…) | Màu, Must fix | Gradient thuộc hệ bản sắc ghi trong DESIGN.md → giữ |
| `gradient-text` | Chữ đổ gradient (`background-clip: text` + gradient, `bg-gradient-to-*` trên chữ) | Màu, Must fix | Chữ gradient thuộc hệ bản sắc ghi trong DESIGN.md → giữ (phán quyết mẫu đã chốt) |
| `template-theme` | Màu seed mẫu của project còn nguyên làm theme: Flutter `Colors.deepPurple`, Android `Purple40`/`Purple80` trong `Color.kt` | Chỉ mobile — xem mobile-tells.md | Màu đó đã thành thương hiệu thật, có lý do ghi lại → giữ |
| `default-font` | Inter là font duy nhất được nạp cho một website sinh máy | Chữ, Worth fixing | Font được chọn có lý do ghi trong DESIGN.md → giữ; hệ font hệ thống (system stack) không bao giờ là tell |
| `glow-shadow` | Bóng đổ có màu (colored glow shadow) thay vì bóng trung tính mang độ sâu | Màu, Worth fixing | — |
| `status-dot` | Chấm màu nhỏ cạnh nhãn/hàng, trang trí | Bố cục, Worth fixing | Chấm mang trạng thái thật người dùng hành động theo (chưa đọc, online…) **kèm dự phòng chữ hoặc hình** và nhất quán toàn app → giữ |
| `nested-cards` | Thẻ trong thẻ (card lồng card, container viền + bóng lồng nhau) | Bố cục, Must fix | — |
| `glass-everywhere` | Hiệu ứng kính/mờ (blur, glassmorphism) phủ nhiều bề mặt nội dung trong cùng một file/trang | Màu, Worth fixing | Vật liệu mờ chỉ nằm sau thanh công cụ/sheet của hệ thống → giữ phần đó |
| `sparkle-icon` | Icon tia lửa (sparkle) đánh dấu "tính năng AI" hoặc đứng thay ý nghĩa | Bố cục, Worth fixing | — |
| `default-lucide` | Icon Lucide mẫu (Zap, Rocket, Shield, Star…) ở cỡ/nét mặc định đóng vai "tính năng" | Bố cục, Worth fixing | Bộ icon đã có phong cách nhà riêng (cỡ/nét đặt toàn cục có chủ đích) → giữ |
| `emoji-icon` | Emoji trong văn bản giao diện, đứng thay icon | Bố cục, Worth fixing | — |
| `tracked-caps-label` | Nhãn nhỏ viết hoa giãn chữ (eyebrow) trên mọi tiêu đề mục | Chữ, Worth fixing | Nhãn đánh số khi thứ tự có thật (quy trình, bước) → không phải tell (phán quyết mẫu đã chốt) |
| `icon-tile` | Icon nằm trong ô vuông bo góc tô màu ở đầu mọi hàng/thẻ tính năng | Bố cục, Worth fixing | Ô mang nghĩa hình dạng thật (ví dụ app icon) → giữ |

## Họ accessibility — khả năng tiếp cận (6)

Sáu quy tắc này đo được ngay trên DOM đã render, không cần rà mã: chúng thuộc **đo cứng ở Bước 1** của SKILL.md. Rà mã chỉ là đường phụ để tìm manh mối trước khi mở trang.

| id | Mẫu nhận diện | Cột + mức | Ngoại lệ "giữ" |
|---|---|---|---|
| `focus-removed` | Xoá viền focus mà không có gì thay thế (`outline: none` trần, `focus:outline-none` không kèm ring/focus-visible style) | Hoàn thiện, Must fix — đồng thời là mục high-on-sight | Có style `:focus-visible` thay thế nhìn thấy được → không phải tell |
| `clickable-div` | Phần tử không tương tác (div, span, article…) gắn trình xử lý bấm — bàn phím và trình đọc màn hình không tới được | Hoàn thiện, Must fix — đồng thời là mục high-on-sight | — |
| `img-no-alt` | Ảnh nội dung không có alt (kể cả component ảnh của framework: `<Image>`, `<NuxtImg>`, `<v-img>`, `<ion-img>`…) | Hoàn thiện, Must fix | Ảnh trang trí thuần với `alt=""` → không phải tell |
| `placeholder-label` | Ô nhập chỉ có placeholder làm nhãn; không `<label>`, không `aria-label` | Hoàn thiện, Must fix | — |
| `zoom-disabled` | Khoá phóng to trang trong viewport (`maximum-scale=1`, `user-scalable=no`) | Hoàn thiện, Must fix | — |
| `fixed-text-size` | Cỡ chữ cháy cứng trong mã, không theo cỡ chữ hệ thống của người dùng | Mobile là chính (xem mobile-tells.md); bản web: xác minh qua đo cứng zoom 200% ở Bước 1 → Hoàn thiện, Must fix | — |

## Họ motion — chuyển động (5)

| id | Mẫu nhận diện | Cột + mức | Ngoại lệ "giữ" |
|---|---|---|---|
| `transition-all` | `transition: all` / `transition-all` — chuyển động trên mọi thuộc tính | Hoàn thiện, Worth fixing | — |
| `hover-scale` | Thẻ phóng to khi hover (`hover:scale-*`) | Hoàn thiện, Worth fixing | Scale nhỏ kiểu ấn xuống (press-down) trên nút → giữ |
| `decorative-pulse` | Phần tử nhấp nháy/pulse trang trí (chấm, huy hiệu, nút) không phải skeleton đang tải | Hoàn thiện, Worth fixing | Pulse cho trạng thái "đang sống/đang tải" thật → giữ |
| `reduced-motion` | Có animation mà không có phương án dự phòng `prefers-reduced-motion` | Hoàn thiện, Worth fixing | — |
| `entrance-everywhere` | Mọi mục đều fade/trượt vào khi trang hiện (fade-up đồng loạt, nội dung ẩn chờ script hiện) | Hoàn thiện, Worth fixing | Entrance chỉ dành cho thứ thật sự xuất hiện: dialog, toast, menu, hoặc một hero duy nhất → giữ |

## Họ copy — nội dung chữ (4)

| id | Mẫu nhận diện | Cột + mức | Ngoại lệ "giữ" |
|---|---|---|---|
| `oops-error` | Thông báo lỗi kiểu "Oops" / "Something went wrong": không nói nguyên nhân, không nói bước tiếp theo | Nội dung, Must fix | — |
| `buzzword-copy` | Từ rỗng trong giao diện: seamless, effortless, supercharge, unlock your potential, all in one place… (danh sách từ cấm đầy đủ ở slop-floor.md) | Nội dung, Worth fixing | Từ nằm trong tên riêng/tài liệu kỹ thuật trích nguyên văn → không phải tell |
| `welcome-back` | Lời chào ("Welcome back!") chiếm vị trí đẹp nhất của màn hình | Nội dung, Worth fixing | — |
| `vague-button` | Nhãn nút không nói bấm vào thì xảy ra chuyện gì ("Submit", "Click here") | Nội dung, Worth fixing | — |

## Họ truthfulness — đúng sự thật (2)

| id | Mẫu nhận diện | Cột + mức | Ngoại lệ "giữ" |
|---|---|---|---|
| `unverified-claim` | Tuyên bố xã hội/tốc độ không có gì chống lưng: số khách hàng bịa, logo wall của công ty không phải khách, testimonial mẫu, "10x faster" | Nội dung, Must fix khi là bịa | Tuyên bố có nguồn thật, ghi được nguồn → giữ |
| `invented-stat` | Số thống kê cháy cứng trong giao diện (stat tile với số tròn bịa) | Nội dung, Worth fixing; nếu số bịa được trình bày như số thật đối ngoại thì gộp vào `unverified-claim`, Must fix | Số tính từ dữ liệu thật, hoặc nội dung ghi rõ là placeholder → không phải tell |

## Họ native-fit + interaction — chỉ mobile (5)

`back-gesture` (noticeable), `drawer-nav` (noticeable), `hover-only` (minor), `safe-area-off` (minor), `keyboard-cover` (minor, họ interaction). Cả năm **không vào điểm web**; đặc tả và cách dùng ở `references/mobile-tells.md`.

## Họ performance — ngoài thang (1)

`unvirtualized-list` (noticeable): danh sách dài render mọi hàng ngay từ đầu thay vì ảo hoá. `ui-scoring` **không chấm hiệu năng** và luật trung thực cấm suy hiệu năng từ mã: khi rà mã gặp mẫu này, chỉ ghi một dòng vào mục "chưa kiểm được" của báo cáo (kèm ghi chú "cần đo thật trên thiết bị/build thật mới kết luận được"), **không trừ điểm, không thành finding**.

## Họ đo typography — bổ sung 2026-12-08 từ Impeccable (14)

Đo trên bản render/DOM đã render (cỡ chữ, khoảng dòng, độ dài dòng tính được), rà mã chỉ là manh mối. Ánh xạ mức theo kỷ luật file: lỗi đo được làm hại khả năng đọc hoặc cấu trúc heading (tiếp cận được) → Must fix; lệch nhịp/thẩm mỹ chữ đo được → Worth fixing.

| id | Mẫu nhận diện | Cột + mức | Ngoại lệ "giữ" |
|---|---|---|---|
| `line-length` | Dòng văn xuôi chạy dài ngoài khoảng 45–75 ký tự (render ~88+ ký tự/dòng kéo dài nhiều dòng); lede/caption ≤2 câu được nới tới ~28ch ở đầu dưới | Chữ, Must fix | Cột hẹp có chủ đích trong DESIGN.md (chú thích, sidebar tài liệu) → giữ phần đó |
| `tight-leading` | Văn xuôi nhiều dòng có line-height dưới ~1.3 (chữ chen nhau, khó quay lại đầu dòng) | Chữ, Worth fixing | Tiêu đề hiển thị một dòng/đầu đề lớn dùng leading chặt theo hệ chữ ghi trong DESIGN.md → giữ |
| `skipped-heading` | Thứ bậc heading nhảy cấp (h1 → h3, thiếu cấp giữa) trên DOM đã render | Chữ, Must fix | — |
| `heading-rhythm` | Khoảng cách trên/dưới heading không theo nhịp: heading gần khối trước hơn khối nó mở đầu, hoặc nhịp heading mỗi section một khác | Chữ, Worth fixing | — |
| `straggler` | Dòng cuối của đoạn/tiêu đề chỉ còn một từ mồ côi (orphan) | Chữ, Worth fixing | — |
| `unbalanced-heading` | Tiêu đề nhiều dòng vỡ dở: một dòng dài + một dòng cụt, không cân (không `text-wrap: balance` hoặc tương đương) | Chữ, Worth fixing | Tiêu đề một từ/một dòng → không áp |
| `tiny-text` | Chữ chạy (running text) dưới 12px trên bản render | Chữ, Must fix | Chú thích pháp lý/chú nguồn thật nhỏ nhưng vẫn ≥ sàn đọc được theo hệ của project → ghi lý do khi giữ |
| `undersized-ui-text` | Chữ chức năng (nhãn, nút, meta thao tác) dưới 11px | Chữ, Must fix | — |
| `all-caps-body` | Văn xuôi thân bài viết hoa toàn bộ (không phải nhãn ngắn/wordmark) | Chữ, Worth fixing | — |
| `wide-tracking` | Letter-spacing giãn rộng trên chữ thân bài/cỡ thường (không phải nhãn caps ngắn) làm chữ rời rạc | Chữ, Worth fixing | Nhãn caps ngắn theo hệ đã chốt → xét theo `tracked-caps-label`, không tính trùng |
| `flat-type-hierarchy` | Các vai chữ (tiêu đề/thân/meta) không phân biệt được bằng cỡ/đậm/khoảng — mọi thứ cùng một giọng; nếu weight đã tách vai rõ thì chỉ là advisory, ghi nhận không trừ nặng | Chữ, Worth fixing | — |
| `oversized-h1` | H1 phình quá khổ so với nội dung và viewport (đẩy first-read object/hành động chính xuống dưới fold không có lý do) | Chữ, Worth fixing | Hero kiểu poster/statement mà chính cỡ chữ là thiết bị nhận diện ghi trong DESIGN.md → giữ |
| `extreme-negative-tracking` | Letter-spacing âm cực đoan trên tiêu đề lớn làm chữ dính/chạm nhau | Chữ, Worth fixing | — |
| `italic-serif-display` | Chữ hiển thị serif nghiêng (italic serif display) làm giọng mặc định của hero/tiêu đề — mẫu sinh máy quen thuộc | Chữ, Worth fixing | Hệ bản sắc serif ghi trong DESIGN.md → giữ |

## Họ đo layout — bổ sung 2026-12-08 từ Impeccable (8)

Đo trên bản render ở 1440px và 390px. Lỗi che/cắt/tràn nội dung → Must fix; nhịp khoảng cách đơn điệu, đệm chật → Worth fixing.

| id | Mẫu nhận diện | Cột + mức | Ngoại lệ "giữ" |
|---|---|---|---|
| `monotonous-spacing` | Mọi section/khối cách nhau đúng một khoảng, mọi card cùng một padding — nhịp không gian đơn điệu không phân cấp | Bố cục, Worth fixing | — |
| `cramped-padding` | Nội dung trong hộp/khung chật: chữ gần cạnh hộp hơn ~max(8px, 0.5em) ngang hoặc ~max(4px, 0.3em) dọc (đo trên render) | Bố cục, Worth fixing | Chip/tag nhỏ theo hệ component → không áp |
| `body-text-viewport-edge` | Chữ thân bài sát mép viewport (không có gutter, ~dưới 16px ở mobile) | Bố cục, Must fix | Bề mặt tràn viền có chủ đích (ảnh, visual full-bleed) — chỉ áp cho chữ → giữ phần visual |
| `first-viewport-column-overflow` | Cột/nội dung tràn khỏi viewport đầu tiên theo chiều ngang hoặc bị cắt ngay màn đầu | Bố cục, Must fix | — |
| `edge-flush-cards` | Hàng card/thẻ dính sát mép viewport, không gutter, trông như bị cắt | Bố cục, Worth fixing | Carousel có chủ đích lộ một phần thẻ để gợi cuộn, kèm dấu hiệu cuộn rõ → giữ |
| `text-occlusion` | Chữ bị phần tử khác (hộp mờ, ảnh, chữ khác) phủ lên trên bản render — sticky/fixed chrome của hệ không tính | Bố cục, Must fix — đồng thời là mục high-on-sight khi che mất nội dung cần đọc | Chữ đặt trên ảnh có lớp phủ tương phản đạt chuẩn và là chủ đích ghi lại được → xác minh tương phản, đạt thì giữ |
| `clipped-overflow-container` | Container `overflow: hidden/clip` cắt mất nội dung con (chữ, nút, focus ring bị cụt) | Bố cục, Must fix | Cắt trang trí thuần (hình nền, visual) không mất nội dung/thao tác → giữ phần đó |
| `repeated-container-text` | Cùng một đoạn chữ/nhãn lặp nguyên văn trong nhiều container liên tiếp (thẻ nào cũng một câu) — dấu hiệu nội dung độn | Nội dung, Worth fixing | Hàng dữ liệu thật lặp theo cấu trúc (bảng, danh sách cùng trường) → không phải tell |

## Họ conformance design-system — bổ sung 2026-12-08 từ Impeccable (4)

Điều kiện tiên quyết: project **có** design system/token ghi lại được (DESIGN.md, token block, hệ đã kiểm chứng ở `color-design`). Không có hệ để đối chiếu thì không có hit — ghi "chưa kiểm được", không suy ra tell. Lệch token của chính project là lỗi tự mâu thuẫn, mức Worth fixing; lệch hàng loạt, có hệ thống thì gộp thành một finding và cân nhắc Must fix ở báo cáo.

| id | Mẫu nhận diện | Cột + mức | Ngoại lệ "giữ" |
|---|---|---|---|
| `design-system-font` | Font-family dùng ngoài danh sách font của hệ (literal lạ chen vào trang) | Chữ, Worth fixing | Font được DESIGN.md ghi là ngoại lệ có lý do → giữ |
| `design-system-color` | Giá trị màu literal ngoài token của hệ (hex/oklch tự phát ngoài token block) | Màu, Worth fixing | Màu nội dung thật (ảnh, biểu đồ dữ liệu) → không áp |
| `design-system-radius` | Bán kính bo góc ngoài thang radius của hệ | Bố cục, Worth fixing | Hình tròn/hình dạng hình học thật → không áp |
| `design-system-font-size` | Cỡ chữ ngoài thang cỡ của hệ (giá trị tự phát giữa hai nấc) | Chữ, Worth fixing | — |

## Tell mới bổ sung vào các họ hiện có — từ Impeccable (17 dòng, 19 id)

| id | Mẫu nhận diện | Cột + mức | Ngoại lệ "giữ" |
|---|---|---|---|
| `side-tab` | Vạch màu dày một bên hộp bo góc (border-left/right dày + border-radius) thay cho viền/tint/icon | Bố cục, Worth fixing | Hộp là hình tròn thật, hoặc vạch là phần của hệ ghi trong DESIGN.md → giữ |
| `border-accent-on-rounded` | Viền nhấn chỉ một cạnh trên hộp bo góc (bản mỏng hơn của `side-tab`) | Bố cục, Worth fixing | Như `side-tab` |
| `cream-palette` | Nền kem/xương ấm (L cao, hue ấm) + serif tương phản cao + nhấn terracotta/clay — "named look" sinh máy | Màu, Worth fixing | Hệ bản sắc ấm ghi trong DESIGN.md → giữ |
| `ai-color-palette` | Bảng màu mặc định của framework/model (indigo/violet/slate mẫu, swatch stock) dùng nguyên làm theme | Màu, Worth fixing | Màu đã là thương hiệu thật có lý do ghi lại → giữ |
| `hero-eyebrow-chip` | Chip/pill nhỏ phía trên tiêu đề hero chứa nhãn giới thiệu | Chữ, Worth fixing | Chip là trạng thái sống thật (`role="status"`, đi tới đích thật) → giữ |
| `kicker-above-heading` | Dòng kicker nhỏ vô tri ngay trên heading, chỉ thông báo điều heading sắp nói | Chữ, Worth fixing | Dòng mang dữ kiện/định danh người đọc cần mà heading không có → giữ |
| `numbered-section-labels` | Nhãn đánh số trang trí ("01 — Giới thiệu") trên section mà thứ tự không có thật | Chữ, Worth fixing | Thứ tự có thật (quy trình, bước) → không phải tell (phán quyết mẫu đã chốt) |
| `em-dash-overuse` | Dấu em-dash bão hoà trong văn xuôi thân bài (mật độ bất thường, câu nào cũng ngắt bằng —) | Nội dung, Worth fixing | Trích nguyên văn → không áp |
| `aphoristic-cadence` | Nhịp câu cách ngôn dồn dập: câu ngắn tuyên ngôn liên tiếp ("Không phải X. Là Y.") làm giọng toàn trang | Nội dung, Worth fixing | Một câu tuyên ngôn duy nhất là khẩu hiệu thật của thương hiệu → giữ câu đó |
| `theater-slop-phrase` | Cụm từ "sân khấu slop": lời lẽ trình diễn rỗng về chất lượng/quy trình mà không có bằng chứng đi kèm | Nội dung, Worth fixing | Cụm từ là tên riêng/tài liệu trích nguyên văn → không áp |
| `gpt-thin-border-wide-shadow` | Viền hairline mỏng + bóng mềm rất rộng (blur lớn sau spread âm) trên cùng một bề mặt — chữ ký của mẫu sinh sẵn | Hoàn thiện, Worth fixing | Bóng thuộc hệ elevation ghi trong DESIGN.md → giữ |
| `shape-assembled-illustration` | Hình minh hoạ lắp từ hình khối/SVG/CSS (vật, cây, người, cảnh) thay cho ảnh/tư liệu thật, ngoài cỡ icon | Bố cục, Worth fixing | Hình là biểu đồ/sơ đồ dữ liệu thật có nhãn → không áp |
| `organic-clip-path` | `clip-path` nhiều đỉnh giả làm mép ảnh/vật liệu hữu cơ, đứng thay cho asset thật | Bố cục, Worth fixing | Hình dạng là hình học thật của hệ (không giả làm ảnh) → giữ |
| `buried-raster` | Asset raster thật bị chôn: đặt ở opacity gần 0, dưới lớp wash/phủ, có mặt trên danh nghĩa mà mắt không thấy | Bố cục, Worth fixing | Lớp ảnh nền mờ có chủ đích và nội dung chính không phụ thuộc vào nó → ghi lý do khi giữ |
| `hard-offset-shadow` | Bóng cứng lệch hẳn (offset rõ, blur ~0, alpha đậm) ngoài hệ neo-brutalist | Màu, Worth fixing | Hệ neo-brutalist ghi trong DESIGN.md → giữ |
| `dark-glow` / `radial-halo` | Quầng sáng radial/glow màu trên nền tối quanh hero/logo/nút (gộp hai id của upstream thành một dòng vì cùng một tell khi rà bằng mắt) | Màu, Worth fixing | Hai bloom cố định trong hệ atmospheric ghi trong DESIGN.md → giữ phần đó |
| `repeating-stripes-gradient` / `codex-grid-background` | Nền sọc lặp hoặc lưới grid trang trí bằng gradient, không có canvas/bản đồ/công cụ đo nào dưới nó | Màu, Worth fixing | Lưới là công cụ thật (bản đồ, lưới đo, canvas vẽ) → không áp |

## Họ cổng hình học tầng render — từ Hallmark gates.md (H-2(b), 12 cổng)

Đây là **cổng đo trên bản render**, không phải tell đếm trong mã: mỗi cổng có điều kiện số cụ thể, đo ở viewport ghi trong điều kiện. Hit của cổng cũng theo kỷ luật chung của file — xác minh trên bản render thật mới thành finding. Số cổng giữ nguyên số của Hallmark để đối chiếu ngược về `gates.md` khi cần. Ánh xạ mức: cổng mà Hallmark xếp Floor (44b, 44d) → Must fix; cổng Reflex ở tầng render → Worth fixing, trừ khi hậu quả là nội dung bị che/cắt (khi đó theo rule tương ứng ở họ layout).

| Cổng | Điều kiện số (đo trên bản render) | Cột + mức | Ngoại lệ "giữ" |
|---|---|---|---|
| 44a fold geometry — cân giữa hero | Đo khoảng trống từ nav tới nội dung đầu và từ nội dung cuối tới section kế: với posture Settled/Banner/Corridor/Stage, khoảng thứ hai ~1.0–1.5× khoảng thứ nhất; Ledge thì đảo ngược | Bố cục, Worth fixing | Posture Poster có neo (anchor) rõ, hoặc hero tuỳ biến không khai posture → không áp |
| 44b fold geometry — đủ trong một màn | Ở 1280×800, không cuộn: headline, lede, hành động chính và điểm tập trung của visual đều nhìn thấy đủ | Bố cục, Must fix | — |
| 44c fold geometry — hero đúng một màn | Ở 1440×900: section kế bắt đầu trong khoảng y 760–900; tâm visual lệch tâm khối chữ ≤60px; visual cách khối chữ ≤120px và không dính mép viewport | Bố cục, Worth fixing | Posture Poster/Ledge/Banner; visual của Stage tràn mép ngoài (chỉ miễn điều kiện mép) |
| 44d fold geometry — màn rất rộng | Ở 1920×1080: container có max-width (mốc 1360–1520px, căn giữa), gutter ≥120px, lưới không tự thêm cột, hero vẫn vừa một màn | Bố cục, Must fix | — |
| 58 ngân sách chữ mỗi màn | Không quá ~80 từ trong bất kỳ cửa sổ 900px nào ở bề rộng 1440 (tính cả nhãn và ô bảng); hero không quá 2 khối chữ trước các hành động | Nội dung, Worth fixing | Cửa sổ là bảng/liệt kê dày đặc theo bản chất (bảng 5 hàng bị tính hai lần qua pane sticky — ghi rõ khi giữ); copy người dùng chốt nguyên văn → ghi vào báo cáo, không tự sửa |
| 71 crowded head | Heading h2–h4 gần khối trước hơn khối nó mở đầu: khoảng trên < 0.75× khoảng dưới và thiếu ≥12px. Mốc đúng: khoảng trên ≥ 2× khoảng dưới | Bố cục, Worth fixing | Heading trong hộp cao dưới 200px → không áp |
| 72 cramped box | Chữ trong hộp có nền/viền bên cách cạnh hộp < max(8px, 0.5em) ngang hoặc < max(4px, 0.3em) dọc (phần em chặn ở 24px/12px); chữ chạy cách mép điện thoại < 8px | Bố cục, Worth fixing | — |
| 77 khối lượng section — section mỏng | Dưới hero: thân section rộng < 3/4 container ở 1440 mà không phải statement; hoặc section không có khối lượng (không visual ≥300px cao, không bộ ba ngang, không danh sách/bảng ≥3 hàng, không statement cỡ section) | Bố cục, Worth fixing | Một dải một dòng + một hành động, tối đa một lần mỗi trang → giữ dải đó |
| 78 khối lượng section — đầu section nhỏ | Trung vị h2 dưới hero render dưới 40px ở 1440 | Chữ, Worth fixing | Hình hài Long Document / Letter / Photographic mà heading là inline/chú thích → không áp |
| 79 khối lượng section — dải chết | Ở 1440×900: hơn 160px khoảng trống không có gì giữa nội dung thấp nhất của hero và fold (hoặc chân hero, tuỳ mốc đến trước) | Bố cục, Worth fixing | Posture Ledge hoặc Poster → không áp |
| 83 photo wall | Dưới hero: ảnh chụp phủ hơn ~1/3 trang ở 1440 (45% với hình hài Photographic/Portfolio Grid) — trang đọc như gallery stock | Bố cục, Worth fixing | Gallery/portfolio là tác phẩm của chính người dùng → giữ |
| 85 stock close | Section cuối trước footer, hoặc footer, là form đăng ký email 1–2 trường trên trang mà "việc" của nó không phải việc native của mailing list (subscribe/join/attend/listen/visit) và không có job ghi lại | Nội dung, Worth fixing | Người dùng yêu cầu form đăng ký; hoặc nút của form là đặt chỗ/hỏi mua/đặt hàng/bắt đầu dùng sản phẩm → không áp |

## Phần của bộ dò KHÔNG được dùng

Mã gốc còn có: xuất báo cáo SARIF (định dạng JSON chuẩn để báo kết quả quét mã cho GitHub), cơ chế cấu hình `ignoreRules`/`ignorePaths` đọc từ thư mục `.unslop-anything/` trong project, và đoán nền tảng từ `package.json`. Skill đích **không dùng** cả ba: báo cáo của nhà là format ở Bước 4 của SKILL.md; phán quyết "giữ" ở Bước 2 thay vai trò của ignoreRules; và nhà không tạo thư mục trạng thái nào trong project của người dùng. Các cơ chế này chỉ được mô tả ở đây để người đọc file tài sản hiểu nó làm gì khi đọc mã — không phải để bắt chước.

Tương tự với phần bổ sung 2026-12-08: **không** lấy cơ chế `--fix` (engine tự viết lại mã) của Impeccable và **không** lấy cơ chế bỏ qua inline `data-impeccable-ignore` / `impeccable-disable` của nó — nhà đã có cơ chế "giữ/kept" ở Bước 2 của SKILL.md, và đó là đường duy nhất để một hit không thành tell. Các cổng của Hallmark cũng chỉ lấy ở dạng đặc tả chữ trong file này; script `sloplint.mjs` của Hallmark không được chạy (chờ lượt thử cô lập riêng nếu có).
