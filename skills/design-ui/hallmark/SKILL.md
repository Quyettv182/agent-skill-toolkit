---
name: "hallmark"
description: "Dựng mới hoặc dựng lại một trang landing/marketing độc lập theo hệ Hallmark: 16 luật sàn cứng chống giao diện AI mặc định, flow 8 bước (pre-flight, hỏi một lần, định hình theo việc của khách trong anatomy, chọn theme bằng tay từ thư viện 50 theme có token OKLCH, 21 macrostructure, 4 genre), cổng gates đạt/không đạt rà bằng mắt/grep khi sinh, và cơ chế chống hội tụ bằng log các lần dựng. Dùng khi người dùng cần dựng trang giới thiệu, trang sự kiện, trang chờ hay trang bán hàng có vật liệu riêng thay vì mẫu SaaS mặc định. Không dùng cho UI sản phẩm/app hay quyết định cần tra dữ liệu ngành (thuộc ui-ux-pro-max), không dùng để chấm điểm trang (thuộc ui-scoring), và màu hệ thống thuộc color-design."
---
# Hallmark: dựng trang landing/marketing theo theme và macrostructure

> **Credits:** Thích nghi từ Nutlope/hallmark (MIT)

_Thích nghi cho Muse từ **Hallmark** của Nutlope (repo Nutlope/hallmark, MIT; file `LICENSE` giữ kèm thư mục này). Phần mang sang là hệ dựng trang của nó: 16 luật sàn cứng (Floor), flow 8 bước, hệ cổng `gates.md`, thư viện 50 theme đóng gói tới mức token, 21 macrostructure (hình hài trang) và 4 genre. Phần **không** mang sang: tính năng sinh ảnh comp qua nhà tài trợ, thư viện ảnh stock tải qua script, ảnh xem trước của theme, và mọi script upstream ngoài ba script đã kích hoạt có điều kiện (mục "Script đã kích hoạt có điều kiện" ở dưới — nhóm render/chụp, install/hook và imagegen giữ nguyên cấm chạy, không chép vào skill). Mọi chỗ upstream gọi các script bị cấm đều đã thay bằng quy trình tay tương đương trong các file `references/`._

## Khi nào dùng (When to Use)

- Người dùng cần **dựng mới một trang landing/marketing độc lập** (trang giới thiệu sản phẩm, trang sự kiện, trang chờ, trang bán một mặt hàng) và muốn trang trông như được thiết kế, không như mẫu AI sinh hàng loạt.
- Người dùng cần **dựng lại (redesign) một trang sẵn có** theo một theme/macrostructure khác, giữ nguyên nội dung và wiring của trang cũ.
- Người dùng muốn một trang có **vật liệu riêng** (giấy, mực, mặt chữ, tông) thay vì giao diện SaaS mặc định — chọn từ 50 theme có sẵn tới mức token, hoặc đi hướng custom.
- Người dùng làm nhiều trang liên tiếp và cần chúng **không hội tụ về cùng một tổ hợp** theme × hình hài × hero (cơ chế chống hội tụ bằng log ở dưới).

## Ranh giới với skill kề bên

- **hallmark ↔ ui-ux-pro-max:** dựng một trang landing/marketing độc lập → hallmark. Thiết kế **UI sản phẩm/app, màn hình trong một hệ thống sẵn có, hay quyết định cần tra dữ liệu thiết kế theo ngành** → `ui-ux-pro-max`. Cả hai đều tôn trọng `DESIGN.md` của project khi đã có.
- **hallmark ↔ scrapbook-web-design / video-ui-design:** trang thuộc đúng miền của hai skill đó (thương mại scrapbook, UI app video) thì skill miền thắng; hallmark là hệ trang tổng quát.
- **Màu:** `color-design` là nguồn sự thật cho token OKLCH và tương phản. Theme của hallmark mang sẵn khối token — khi dùng theme, token của theme là **điểm khởi hành của trang đó**; hễ project đã có hệ token theo color-design thì hệ đó thắng. Va chạm ghi vào `DESIGN.md` của project.
- **Đo điểm:** gates của hallmark là cổng **đạt/không đạt khi sinh** trang. Cấm đổi gates thành điểm số dưới mọi hình thức; mọi con số /100 chỉ đến từ `ui-scoring`, và trang dựng xong cần đo thì chuyển sang `ui-scoring`.

## Sàn cứng — 16 luật Floor

Áp cho mọi đầu ra, không luật nào được waiver (miễn trừ), kể cả khi không đọc thêm file nào. Số trong ngoặc là số cổng tương ứng trong `references/gates.md`.

1. Mọi màu và mọi font đi qua một token khai báo ở `:root` (hoặc khối theme đã khai báo). Không màu literal, không `font-family` literal ngoài khối token. (48)
2. Không bao giờ `transition: all`. Không bao giờ animate `width`, `height`, `top`, `left`. (10a)
3. Không bao giờ một từ italic nằm trong một heading roman. (38i)
4. `overflow-x: clip` trên cả `html` và `body`. Không dùng `hidden`, không dùng `100vw`. (34)
5. Track lưới có ảnh dùng `minmax(0, 1fr)`; heading display mang `overflow-wrap: break-word; min-width: 0`. (50)
6. Mọi phần tử tương tác có `:focus-visible`, hiện ngay lập tức. (26a, 15)
7. Mọi animation có fallback `prefers-reduced-motion: reduce`, và nội dung vẫn thấy được khi tắt scripting. (27, 62)
8. Không bao giờ bịa số liệu, testimonial, logo wall hay số case-study. (46a)
9. Không bao giờ eyebrow (nhãn nhỏ trang trí phía trên heading), và không nhãn chữ hoa tracking rộng hay small caps: label, caption, đầu bảng, tag và link nav dùng mặt chữ thân bài (hoặc label face của theme), nhỏ hơn một bậc, sentence case hoặc chữ thường, không tracking. (54, 67)
10. Không chuỗi meta nối bằng dấu chấm giữa (middle dot), không mũi tên dính vào chữ link, không chấm trạng thái trang trí. (63)
11. Không gradient tím-xanh, không card trong card, không emoji làm icon, không vẽ cửa sổ trình duyệt/hệ điều hành bằng tay. (2a, 4, 30a, 47a)
12. Headline của hero, một câu và hành động chính đều thấy được ở 1280×800 không cần cuộn. (44b)
13. Khoảng 80 từ trên bất kỳ một màn hình nào; chữ của hero là headline, một câu và các hành động của nó. (58)
14. Container có trần và căn giữa: ở bề ngang 1920, gutter lớn lên, measure và lưới không lớn theo. (44d)
15. Dòng không-trống đầu tiên của file CSS nguồn là stamp Hallmark, rồi dòng critique, rồi mọi waiver. (20)
16. **Trước khi giao, rà `references/gates.md` §1–§4 bằng mắt/grep trên chính mã đã viết** (và §5 ở bước Sweep): sửa mọi finding tầng Floor, sửa hoặc waiver-có-ghi-hồ-sơ mọi finding tầng Reflex, trả lời mọi mục Finish. Bổ trợ cơ học: `scripts/sloplint.mjs` **đã kích hoạt có điều kiện** (mục "Script đã kích hoạt có điều kiện" ngay dưới đây) — chạy nó ở chế độ đọc trên mã đã viết và đối chiếu finding của nó với lượt rà tay; kết quả của nó là bằng chứng cơ học, không thay lượt rà tay và không quy thành điểm. Không có Node hay không chạy được script không phải lý do bỏ qua lượt rà — rà bằng tay là đường mặc định của bản nhà.

Trên sàn Floor: cổng **Reflex** là mặc định mà model hay rơi vào, được waiver khi có lý do thật và ghi lên hồ sơ; cổng **Finish** là chi tiết nghề, phải trả lời chứ không chặn giao (`references/gates.md` §1–§2).

## Script đã kích hoạt có điều kiện (kích hoạt 2026-12-08)

Ba script của upstream đã chép nguyên byte vào `scripts/` của skill này và được người dùng duyệt kích hoạt ngày 2026-12-08, sau lượt thử cô lập đạt cả ba (hồ sơ: `được lưu kèm trong thư viện cá nhân). Kích hoạt là **có điều kiện** — chạy ngoài các điều kiện dưới đây vẫn là vi phạm như chạy script chưa duyệt:

- **Kiểm băm trước mỗi lần chạy.** SHA-256 của file sẽ chạy phải khớp bản ghim: `sloplint.mjs` = `23fb94903ae0e3b709019380443163bdc50390a246911e3423b83695e4bc8037` · `theme.mjs` = `7c5cd6ea080e47b663967f2cce5c806e38acbc33eb77b6dce7585a9f2ea1a1a6` · `refcheck.mjs` = `1cc43275139c4d2856ed43b04269b3f94252c298b5deb103aa862ed0d98e6017`. Lệch băm là **không chạy** và báo lại — không tự chép lại bản khác, không tự cập nhật script từ upstream.
- **Chỉ chạy trên mã/dự án của nhà**, trong thư mục của chính dự án đó. Không chạy lên mã tải về, mã của người khác, hay thư mục hệ thống.
- **Timeout cứng 60 giây** cho mỗi lần chạy; treo quá hạn thì giết và coi như không có kết quả.
- **`sloplint.mjs` — chỉ chế độ đọc thuần** (quét file/thư mục đích, kể cả `--json`). **Cấm** `--before`/`--kept` (hai chế độ này ghi vào `.hallmark/`), **cấm** `--render`/`--url` và toàn bộ nhóm render/chụp (`sloplint-render.mjs`, `capture.mjs`, `picture.mjs` — chưa qua thử cô lập, không có trong skill). Kết quả sloplint là **bằng chứng cơ học** cho lượt rà gates và cho `ui-scoring` — **không tự nó thành điểm số**; thang /100 của `ui-scoring` là thang duy nhất. Diễn giải riêng hai cổng: **gate 19** (dấu gạch ngang dài "—" trong copy) là luật văn phong của Hallmark — giữ nguyên khi chấm trang do Hallmark dựng, ghi waiver nếu trang thuộc hệ khác; **gate 20** (stamp Hallmark ở đầu CSS) là cổng quy trình của riêng Hallmark — trang không do Hallmark dựng thì luôn trượt cổng này, **không tính là lỗi** của trang đó.
- **`theme.mjs` — chỉ các lệnh con cục bộ:** `list`, `validate`, `deal`, `draw`, `scaffold`, `index`, `check`, `log`; ghi chỉ vào thư mục dự án đích. **`photos` CẤM TUYỆT ĐỐI ở mọi dạng** — đó là đường ra mạng duy nhất của lõi (tải từ upload.wikimedia.org); muốn mở phải có duyệt riêng. Lưu ý: `deal`/`draw`/`scaffold` **không tự ghi** `log.json` — entry chống hội tụ vẫn phải được ghi (qua lệnh con `log` hoặc bằng tay) theo mục chống hội tụ ở dưới; đừng tưởng đã ghi log chỉ vì đã chạy các lệnh đó.
- **`refcheck.mjs` — chạy mỗi khi sửa skill hallmark** (references/themes/gates của chính skill này), trên bản skill của nhà; nó chỉ đọc cây skill và dùng thư mục tạm tự xoá.
- **Giữ nguyên cấm chạy, không chép vào skill:** `install.mjs`, `install-hook.mjs`, `lint-hook.mjs` (điều kiện cứng Cổng 3) và `imagegen.mjs` (đường sinh ảnh qua nhà tài trợ đã cắt khỏi bản nhà).

## Flow — 8 bước

0. **Pre-flight:** đọc project trước khi hỏi bất cứ điều gì.
1. **Ask once:** hỏi một lần duy nhất — vật liệu, khán giả, việc của trang, tông.
2. **Shape:** thiết kế trang từ vật liệu và việc của khách, rồi mới đặt tên cho nó.
3. **Direction:** chọn theme bằng tay, hoặc thiết kế tự do (custom) khi người dùng yêu cầu.
4. **Load:** nạp đúng các file cần cho lần dựng này.
5. **Picks:** công bố khối quyết định một lần duy nhất.
6. **Build:** dựng hero trước, rồi mới dựng cả trang; stamp, `tokens.css`, log.
7. **Sweep:** rà gates, hai lượt review mắt-tươi, và câu hỏi vật liệu chốt.

### 0. Pre-flight

Đọc theo thứ tự: `DESIGN.md`/`design.md` ở gốc project (hệ đã khoá — nó thắng mọi thứ bên dưới, các trang dùng chung nó); `.hallmark/brand-spec.md` hoặc prompt nhắc một thương hiệu thật (đọc `references/brand-truth.md`; không bao giờ theme một thương hiệu thật từ trí nhớ); font, palette, spacing, thư viện motion và framework của project (`package.json`, cấu hình Tailwind, `:root`, token, link font); **chính sản phẩm** (URL, dev server đang chạy, project chạy bằng một lệnh, app trên máy — chụp màn hình thật bằng công cụ sẵn có của môi trường, xem `references/imagery.md` §4). Đầu ra là một khối ngắn: trích dẫn file:dòng, cái gì được giữ, cái gì được đưa vào mới.

### 1. Ask once

Một tin nhắn duy nhất, kể cả khi prompt chỉ có năm từ: hỏi (1) **Vật liệu** — thứ quan trọng nhất trang có thể cho xem: ảnh chụp màn hình/ghi hình sản phẩm, ảnh thật, số liệu thật (khách hàng, uptime, giá), một câu trích dẫn kèm tên người nói, logo được phép dùng; không có ảnh thì để slot chờ ảnh của người dùng, và **không bao giờ bịa một con số, một câu trích dẫn hay một logo**; (2) **Khán giả** — ai dùng và họ quan tâm gì; (3) **Việc** — một hành động duy nhất trang phải thúc đẩy; (4) **Tông** — chọn một cực (editorial, brutalist, mềm, utilitarian, sang, vui, kỹ thuật, khắc khổ); "sạch và hiện đại" không phải một tông; kèm vibe 4–8 từ và một màu neo nếu có. Hoặc người dùng nói **cứ làm đi** thì suy luận và nói rõ đã suy luận gì. Trường bị bỏ trống là từ chối trả lời: suy luận, ghi một dòng các suy luận lên đầu câu trả lời và đóng vào stamp; không hỏi tiếp. Sự kiện không bao giờ được suy luận: số, trích dẫn, logo không được cho thì vắng mặt; ảnh không được cho thì là slot.

**Genre,** chọn lặng lẽ: công cụ AI/generative/âm nhạc/video/giọng nói/tối/atmospheric → **atmospheric**; SaaS/enterprise/API/platform/công cụ developer/hạ tầng/B2B → **modern-minimal**; vui/thân thiện/mềm/trẻ em/game/cộng đồng → **playful**; còn lại → **editorial**. Khi theme đã chọn, genre của theme thắng.

**Phạm vi:** prompt nêu một phần tử (nút, ô nhập, card, modal, nav, footer…) hoặc nói "chỉ cái X" là phạm vi component (`references/flow.md` § Component scope). Màn hình để làm việc (dashboard, admin, settings, công cụ) — vẫn áp sàn Floor nhưng bỏ luật hình hài trang; tuy vậy nếu đó là UI sản phẩm trong một hệ thống sẵn có thì cân nhắc ranh giới với `ui-ux-pro-max` ở trên trước.

### 2. Shape

**Vật liệu trước.** Bản kê một dòng: *thật* (mọi thứ cụ thể prompt và project cấp: tên, tuyên bố, số, nơi, ngày, ảnh), *ảnh* (trang cho xem gì và mỗi ảnh từ đâu: của người dùng, chụp từ sản phẩm thật, sản phẩm dựng mẫu, ảnh thật khác của project), *vắng* (mọi bằng chứng trang sẽ không có: logo, trích dẫn, số liệu không ai cho). Hình hài đi theo bản kê: trang có ảnh thì ảnh dẫn; trang về chữ thì chữ và sự kiện gánh (Long Document, Letter, Index-First, Manifesto).

**Việc của khách.** Đặt tên việc người thăm đến làm (subscribe, book, visit, attend, buy, try, sign up, hire, join, listen) và đọc việc đó trong `references/anatomy.md`: các trang thật trong ngành đặt hành động ở đâu, dựng quanh section nào của ngành, và kết thúc thế nào. Trang dựng từ anatomy đó, không dựng từ dãy mặc định số liệu–các bước–dải email. **Không có số liệu được cho thì để slot trống, không bịa** — đây là luật cứng của anatomy.

Rồi thiết kế trang: hình hài, cách mở, nội dung và bố cục từng section, nav, footer, cái gì gánh hero. Điểm khởi hành: 21 hình hài trong `references/macrostructures.md` (chỉ nạp file của hình hài đã chọn); bố cục, nav và footer trong `references/layout.md`.

**Signature.** Một thứ duy nhất khách sẽ nhớ: thứ thật mạnh nhất của prompt được cho xem ở trạng thái tốt nhất (bức ảnh chính là nơi chốn, sản phẩm đang làm đúng một việc của nó, một mức giá đặt thật lớn vì nó là offer, một control để thử). Làm nó bằng vật liệu của theme, cho lên màn hình đầu tiên, nêu tên trong khối Picks và stamp.

### 3. Direction

Khớp đầu tiên thắng:

1. **Người dùng nêu tên theme** → dựng theme đó (stamp `theme: <tên> (by request)`).
2. **Người dùng xin custom** ("custom", "tự chế", "không theme", "một thế giới riêng") → đọc `references/direction.md`: thiết kế là của người dựng. Hướng này thay việc chọn theme, catalog hình hài, `layout.md` và file genre; sàn Floor, gates và Sweep vẫn giữ. Im lặng không bao giờ tự đi đường này.
3. **Còn lại: chọn theme bằng tay.** Mở `references/themes/index.json`, lọc theo genre đã chốt và keywords khớp prompt, **đọc log chống hội tụ trước** (mục riêng ở dưới), rút 3 theme ứng viên rồi chọn theme mà vật liệu của nó gánh được prompt (chuyển động, ảnh, code), nói rõ chọn cái nào và vì sao, và chỉ nạp `references/themes/<slug>.md` của theme đã chọn. Stamp `deal: manual`. Bản nhà **không kèm ảnh xem trước của theme** — phán đoán từ header, dòng material, khối token và Range của file theme.

Theme là vật liệu, không phải kế hoạch: nó không quyết trang chứa gì hay theo thứ tự nào. Chỗ theme và hình hài/genre/craft bất đồng về vật liệu, control hay motion thì theme thắng; sàn Floor và lời của người dùng thắng cả hai.

### 4. Load

Đúng các file này cho một lần dựng trang: `references/layout.md` · phần việc của khách trong `references/anatomy.md` · `references/imagery.md` · `references/craft.md` · `references/genres/<genre>.md` · `references/themes/<slug>.md` · `references/gates.md` §1–§4. Từ theme chỉ lấy: cân bằng palette, giọng chữ, bề mặt và Range của nó (các section nó làm được không cần ảnh) — không bao giờ lấy bố cục của theme. Lượt custom nạp `references/direction.md` thay cho layout, genre và theme.

Chỉ nạp khi cần, trong `references/`: một file macrostructure · `microinteractions.md` cho UI có trạng thái · `interaction-and-states.md` cho form · `responsive.md` cho bố cục lạ · `texture.md` khi theme nêu texture · `scroll-choreography.md` cho câu chuyện cuộn · `dark-mode.md` cho cả hai chế độ · `data-viz.md` cho biểu đồ · `fonts.md` cho lượt custom · `design-md.md` khi khoá hệ thống. `gates.md` §5 chờ bước Sweep, §6 chờ hai lượt review; nạp thừa là chi phí tránh được lớn nhất của flow này.

### 5. Picks

Khối công bố quyết định duy nhất của lần dựng, và là cửa để người dùng đổi hướng:

```markdown
**Hallmark · bản nhà**

- **Shape** · Letter · genre editorial · việc: đăng ký nhận bản tin, hành động ở hero và cuối thư
- **Theme** · Newsprint, chọn tay 1/3 (giấy báo, mực đen, một đỏ tín hiệu) · tránh lặp với log: lần trước là Coral × Bento
- **Chrome** · nav: căn mép, wordmark và một hành động · footer: một cột mast, wordmark trên các link
- **Hero** · Settled: headline cột 1–7, slot ảnh cột 8–12
- **Signature** · số báo đầu tiên đặt nguyên trang, đọc được từng dòng
- **Sections** · Hero (số báo) · Index (mục lục các số đã ra) · Letter (thư của toà soạn) · Form (đăng ký) · Footer
- **Material** · thật: 12 số đã phát hành, giá $5/tháng · ảnh: bìa các số trong thư mục project · vắng: testimonial, logo đối tác
- **Sweep** · chạy sau khi dựng
```

Sau khối Picks, một dòng lặng (bỏ qua ở phạm vi component hoặc khi đã có `DESIGN.md`): *Muốn khoá hệ thống cho các trang sau? Nói "khoá hệ thống".* Nếu người dùng xin comp trước khi dựng: làm tối đa hai vòng comp bằng đầu sinh ảnh của nhà (`references/flow.md` § Comp before build), lấy bố cục của comp, không lấy mức tuân thủ của nó.

### 6. Build

- **Bắt đầu từ scaffold viết tay.** Viết `tokens.css` (token của theme + thang chung) và `base.css` (những gì sàn Floor đã quyết) cạnh stylesheet của project, theo khuôn trong `references/themes/README.md` và `references/export-formats.md`. Chỉ viết trang, không viết lại hệ.
- **Đọc `references/patterns.md` một lần:** control ở đủ tám trạng thái, một slot, một sự kiện còn thiếu, một form chưa post đi đâu, một reveal, các con số để so sánh. Lấy hình hài của chúng, không lấy câu chữ.
- **Hero trước.** Viết nav và hero, chưa viết gì bên dưới, rà hero bằng gates, rồi chạy hero review ở ngữ cảnh tươi (`gates.md` §6, prompt ở `references/review-hero.md` — reviewer đọc file đó, người dựng không tự mở). Hero qua mới dựng các section.
- **Một ý tưởng mỗi màn hình, đặt lớn.** Hero: headline tối đa 7 từ, một câu tối đa 12 từ, một hoặc hai hành động. Sáu đến chín section tính cả hero và footer (năm khi prompt mỏng), tối đa 450 từ hiển thị, mỗi section là một phần nội dung của chính ngành đó trong một bố cục có khối lượng (`layout.md` §4–§5). Đầy đặn đến từ tỉ lệ và ảnh, không bao giờ từ thêm chữ (cổng 77–79).
- **Cho xem, đừng mô tả** (`references/imagery.md`). Trang cho xem thứ thật: ảnh của người dùng, ảnh chụp sản phẩm thật khi với tới được, sản phẩm dựng mẫu ở độ trung thực đầy đủ chỉ khi chưa chụp được, hoặc ảnh thật khác của project — lớn, theo treatment của theme, trong các slot mà file của người dùng thay vào sau. Ảnh chiếm tối đa một phần ba trang dưới hero, không hai section ảnh-dẫn liên tiếp nhau. Không bao giờ: URL của trang stock, hình minh hoạ vẽ tay, nền wash trống, hàng dấu đếm số lượng, hay con số bịa.
- **Bất biến của trang:** một kiểu nút chính, một bề ngang container, một khoảng cột dưới hero, một radius mỗi cấp lồng, số nhóm heading căn giữa không nhiều hơn số nhóm căn trái.
- **Chữ và chuyển động** (`craft.md` §1 và §5): mặt chữ của theme, tối đa hai họ (ba khi một họ giữ vai outlier); thân bài từ 16px; heading một weight một màu; label không bao giờ mono trừ khi mono là vật liệu của theme. Tám trạng thái trên mọi control; chỉ `transform` và `opacity`; tối đa một reveal, mặc định nhìn thấy được.
- **Stamp.** Dòng 1 của CSS là stamp với mọi trường đã điền, rồi dòng critique (`gates.md` §3), rồi mọi dòng `waive` và `answered`, tất cả trong 40 dòng đầu.
- **Stylesheet sẵn có là append-only:** các import đặt ngay sau `@import` cuối cùng, không bao giờ dưới một rule hay một directive `@tailwind`; tái dùng tên token của project (`references/export-formats.md`).
- **Log.** Sau khi dựng, ghi một entry lên đầu `.hallmark/log.json` của project theo định dạng ở mục chống hội tụ dưới đây — bằng tay hoặc qua lệnh con `log` của `theme.mjs` (đã kích hoạt có điều kiện). `deal`/`draw`/`scaffold` không tự ghi log; đã chạy chúng không có nghĩa là log đã có entry.

### 7. Sweep

1. Rà `gates.md` §1–§4 bằng mắt/grep trên mã đã viết, rồi nạp §5 và đi hết các cổng phán đoán (J và R/J). Sửa mọi finding Floor còn mở; sửa hoặc waiver mọi finding Reflex; trả lời mọi mục Finish. Ngân sách kiểm chứng: một lượt rà gộp, một đợt sửa, tối đa một vòng xác nhận; mỗi lượt review cộng một đợt sửa và ảnh chụp lại của nó.
2. Mở trang đã dựng ở các bề ngang `references/responsive.md` nêu và nhìn thật; không tuyên bố đã kiểm bản render khi chưa nhìn.
3. **Finish review ở ngữ cảnh tươi** (`gates.md` §6; reviewer đọc `references/review-finish.md`, người dựng không tự mở): hành động theo từ đầu tiên của verdict (`recapture`, `rebuild`, `fix`, `ship`) và tự chấm các sửa chữa của mình.
4. Chốt bằng câu hỏi vật liệu: liệt kê mọi slot (kích thước, thứ thuộc về nó), rồi nêu một vật liệu duy nhất sẽ cải thiện trang nhất.
5. Cập nhật khối Picks: mọi dòng lần dựng đã thay đổi, và dòng cuối ghi kết quả (ví dụ `Floor 0 FAIL · Reflex 2 (1 waived: 47b) · finish-review: 3 resolved`). Một lượt "đạt" bịa ra tự nó đã là slop.

**Các nhánh** nằm ở `references/flow.md`, đọc từng mục khi cần: phạm vi component, màn hình app, comp trước khi dựng, chế độ nhanh (prompt nói nhanh/thô/prototype), và các trường hợp biên của pre-flight. Dựng lại trang sẵn có: đọc `references/redesign.md` trước. Trong project sẵn có, nêu tên các file sẽ chạm vào trước; không bao giờ xoá một route hay một cây component khi chưa có kế hoạch theo file được người dùng duyệt.

## Chống hội tụ — log các lần dựng (quy trình tay)

Bản upstream chia theme/hình hài bằng script; bản nhà làm bằng quy trình tay, và đây là phần kỷ luật không được bỏ:

- **Trước bước Picks**, đọc `.hallmark/log.json` ở gốc project (chưa có thì lần dựng này là entry đầu tiên). Mỗi entry tối thiểu ghi: `date` (ngày dựng), `prompt` (ý chính của prompt, ngắn), `genre`, `job` (việc của khách), `theme` (slug), `shape` (macrostructure), `hero` (posture của hero), `signature`, `waived` (các cổng đã waiver, nếu có). Entry mới nhất nằm trên cùng.
- **Tránh lặp tổ hợp:** tổ hợp theme × macrostructure × hero posture của lần này phải khác các lần dựng gần nhất trong log cho cùng project; nếu prompt mới gần giống một prompt cũ trong log, đổi ít nhất một trong ba trục và nói rõ đã đổi trục nào trong khối Picks.
- **Mirror test (phép thử hàng xóm):** tự hỏi — một prompt hàng xóm cùng ngành (đối thủ, sản phẩm kề bên) có cho ra đúng tổ hợp theme × shape × hero này không? Nếu có, đổi một quyết định và nói rõ quyết định nào. Tổ hợp mà bất kỳ trang cùng ngành nào cũng nhận được là tổ hợp mặc định, tức là hội tụ.
- **Sau bước Build**, ghi entry của lần dựng này lên đầu log, đủ các trường tối thiểu trên. Log là bộ nhớ bền của skill qua các phiên; stamp trong CSS và log là hai thứ phải đọc lại thay vì suy ra lại.

## Cảnh báo font cho trang tiếng Việt

Theme của upstream dùng mặt chữ Anh (ví dụ General Sans, Geist và các face trong catalog) — nhiều face **không có glyph tiếng Việt** hoặc thiếu dấu thanh, chữ sẽ rơi về font dự phòng và vỡ giọng chữ của theme. Khi áp theme cho trang tiếng Việt: **kiểm glyph tiếng Việt của cả display face và body face trước khi chốt font** (gõ thử đủ các dấu: ă â đ ê ô ơ ư + năm thanh trên nguyên âm có mũ/móc), face nào thiếu thì thay bằng face có hỗ trợ tiếng Việt cùng class (serif/grotesk/…) và ghi việc thay vào stamp + `DESIGN.md`. Không giao trang tiếng Việt với font chưa qua kiểm này.

## Waiver và critique trước khi phát hành

- **Waiver** chỉ dành cho cổng Reflex, ghi ngay trong stamp ở đầu CSS, đủ ba trường: cổng (theo khoản, ví dụ `47b`, không ghi `47`), **bằng chứng guard** (guard evidence — điều kiện khiến việc phá cổng là an toàn ở trang này), và lý do gắn với chính trang này. Waiver nêu một cổng Floor bị bác ngay. Cùng một cổng được waiver ở ba lần dựng liên tiếp là phong cách nhà, không còn là ngoại lệ — đưa vào `DESIGN.md`.
- **Pre-emit critique:** trước khi phát hành mã, tự chấm nháp theo 6 trục PHESRV trong `gates.md` §3 và ghi dòng critique vào stamp. Chấm để sửa, không quy đổi thành bất kỳ thang điểm nào.

## Điểm agent hay đoán sai

- **Đổi gates thành điểm:** cộng finding thành một con số /100 hay xếp hạng trang bằng gates. Gates là cổng đạt/không đạt khi sinh; đo /100 là việc của `ui-scoring`, duy nhất.
- **Chạy script ngoài điều kiện kích hoạt:** gọi sloplint/theme/refcheck mà không kiểm băm trước, chạy sloplint kèm `--before`/`--kept`/`--render`/`--url`, chạy `theme.mjs photos`, hay lôi các script bị cấm (render/chụp, install/hook, imagegen) ra chạy vì "thấy có trong repo upstream". Ba script đã kích hoạt chỉ được chạy đúng các điều kiện ở mục kích hoạt; ngoài ra, rà gates bằng mắt/grep và chọn theme bằng tay từ `index.json` vẫn là đường mặc định.
- **Chép thương hiệu nhà tài trợ:** nhắc tên nền tảng sinh ảnh của upstream, dùng API key của nó, hay trỏ âm thầm sang một dịch vụ tương đương. Cần comp/ảnh sinh thì dùng đầu sinh ảnh của nhà và chỉ khi người dùng yêu cầu.
- **Bỏ qua log chống hội tụ:** chọn theme theo cảm tính mà không đọc `.hallmark/log.json`, để hai lần dựng liên tiếp rơi vào cùng tổ hợp theme × shape × hero. Đọc log trước Picks, ghi log sau Build.
- **Tưởng theme.mjs tự ghi log chống hội tụ:** `deal`/`draw`/`scaffold` không tự ghi `log.json` — đã chạy chúng xong không có nghĩa là log đã có entry. Sau Build vẫn phải ghi entry (lệnh con `log` hoặc bằng tay); bỏ qua là mất bộ nhớ chống hội tụ của các lần dựng sau.
- **Để token của theme đè hệ token của project:** project đã có hệ token theo `color-design` thì hệ đó thắng; token theme chỉ là điểm khởi hành khi project chưa có hệ. Va chạm ghi vào `DESIGN.md`, không tự quyết lặng lẽ.
- **Quên kiểm glyph tiếng Việt:** chốt font của theme (mặt chữ Anh) cho trang tiếng Việt mà không thử dấu — chữ vỡ về font dự phòng và mất giọng theme.
- **Bịa số liệu lấp slot:** `anatomy.md` nói rõ ngành nào cần số nào; không có số được cho thì để slot trống và nêu trong câu hỏi vật liệu ở Sweep, không tự chế số, trích dẫn hay logo cho trang "trông đầy đủ".
- **Lấy ảnh từ trí nhớ hoặc trang stock:** viết URL ảnh đoán ra, hotlink ảnh stock, hay tải ảnh qua script. Chỉ dùng ảnh của người dùng/project, ảnh chụp sản phẩm thật, hoặc slot chờ thay.
