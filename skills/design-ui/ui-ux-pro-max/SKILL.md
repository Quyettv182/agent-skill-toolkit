---
name: "ui-ux-pro-max"
description: "Trí tuệ thiết kế UI/UX để dựng trang web, landing page và giao diện sản phẩm trông chuyên nghiệp, có cá tính, tránh vẻ \"AI làm\": tra cứu cơ sở dữ liệu 80 phong cách UI, 74 cặp font, 194 hồ sơ sản phẩm kèm luật suy luận, 130 luật UX và mẫu cấu trúc landing theo loại sản phẩm/ngành; quy trình chọn hướng thiết kế tổng thể, tra bổ sung theo domain, và checklist chống-nhìn-AI trước khi giao. Dùng khi thiết kế mới, sửa hoặc rà soát giao diện web/app và cần quyết định về phong cách, chữ, bố cục, tương tác. Màu sắc chi tiết uỷ cho skill color-design."
---
# Thiết kế UI/UX chuyên nghiệp — trí tuệ thiết kế chống "nhìn AI"

> **Credits:** Chắt lọc từ nextlevelbuilder/ui-ux-pro-max-skill (MIT)
> Bổ sung 2026-12-08 từ pbakaus/impeccable (Apache-2.0): harden, onboard, chuẩn DESIGN.md theo spec Google Labs, modes — hồ sơ được lưu kèm trong thư viện cá nhân

Skill này cho Muse một bộ óc thiết kế có dữ liệu đỡ đầu khi dựng hoặc rà soát giao diện: thay vì rơi vào mặc định của mô hình (gradient tím-xanh, một font an toàn, lưới thẻ y hệt nhau), mọi quyết định phong cách/chữ/bố cục đều tra từ cơ sở dữ liệu đã tuyển và đi qua một checklist kỷ luật trước khi giao.

Nguồn gốc: chắt lọc từ UI UX Pro Max (nextlevelbuilder/ui-ux-pro-max-skill, MIT — xem file LICENSE kèm theo), tiếp nhận qua quy trình scan + quarantine ngày 2026-11-19 (bản gốc tại `được lưu kèm trong thư viện cá nhân). Khác bản gốc ở ba điểm: (1) tra dữ liệu bằng grep/đọc CSV trong `references/` — **không chạy bất kỳ script nào của upstream**; (2) mảng màu uỷ cho `color-design`; (3) bỏ các mảng ngoài phạm vi (slides, banner, logo, brand) — chỉ giữ lõi UI/UX cho web/app.

## Khi nào dùng

Thiết kế trang/giao diện mới, chọn hướng thị giác cho một sản phẩm, sửa hoặc rà soát UI sẵn có, quyết định về phong cách/chữ/bố cục/tương tác/chuyển động, kiểm tra UX và accessibility. Không dùng cho việc thuần backend, dữ liệu, hạ tầng — trừ khi việc đó thay đổi cách giao diện trông, cảm, chuyển động hoặc được tương tác.

## Dữ liệu tra cứu (trong `references/`)

| File | Trả lời câu hỏi | Quy mô |
|---|---|---|
| `ui-reasoning.csv` | Loại sản phẩm này nên dùng pattern/phong cách/màu tâm lý/chữ nào, luật quyết định và anti-pattern kèm lý do | 194 hồ sơ theo loại sản phẩm/ngành |
| `products.csv` | Sản phẩm thuộc ngành X thường dùng pattern và phong cách gì | 194 dòng |
| `styles.csv` | Phong cách UI nào hợp từ khoá/ngành này; dùng khi nào, tránh khi nào; hỗ trợ sáng/tối; độ phức tạp | 80 phong cách (51 đang hoạt động) |
| `typography.csv` | Cặp font tiêu đề + thân theo tâm trạng/loại sản phẩm, kèm link Google Fonts và cấu hình sẵn | 74 cặp |
| `landing.csv` | Cấu trúc trang landing theo mục tiêu (hero, social proof, CTA...) | Theo pattern |
| `ux-guidelines.csv` | Luật UX cụ thể theo tình huống (form, lỗi, focus, điều hướng...) kèm lý do và mức độ | 130 luật |
| `colors.csv` | Bảng màu gợi ý theo loại sản phẩm — chỉ làm điểm khởi hành, xem mục Phân công màu | 194 bảng |
| `motion.csv` | Preset chuyển động/GSAP theo ngữ cảnh | 17 preset |
| `icons.csv` | Icon tuyển chọn và kỷ luật dùng icon | 105 icon |
| `quick-reference.md` | Toàn văn luật theo 10 hạng mục ưu tiên — đọc khi cần chi tiết một hạng mục | Tài liệu |
| `pro-rules.md` | Checklist rà soát trước khi giao cho UI app/native | Tài liệu |
| `harden.md` | Làm cứng UI cho production: input cực đoan, kịch bản lỗi mạng/API, i18n (dịch dài, RTL, định dạng số/ngày/tiền), overflow, trạng thái biên | Tài liệu |
| `onboard.md` | Luồng lần đầu dùng (first-run flow) và thiết kế trạng thái rỗng (empty states) theo 5 loại | Tài liệu |
| `design-md-spec.md` | Đặc tả DESIGN.md chuẩn Google Labs: frontmatter token máy-đọc-được, 8 mục theo thứ tự cố định, quy trình documenter sinh từ artifact đã ship | Tài liệu |

## Bảng ưu tiên 10 hạng mục (khi các luật xung đột, hạng cao thắng)

1. **Accessibility** (critical): tương phản ≥ 4.5:1, alt text, điều hướng bàn phím, aria-label; cấm bỏ focus ring, cấm nút chỉ-icon không nhãn.
2. **Chạm & tương tác** (critical): vùng chạm ≥ 44×44px, khoảng cách ≥ 8px, có phản hồi khi tải; không phụ thuộc hover.
3. **Hiệu năng cảm nhận** (high): ảnh WebP/AVIF, lazy load, giữ chỗ tránh nhảy layout (CLS < 0.1).
4. **Chọn phong cách** (high): khớp loại sản phẩm, nhất quán toàn trang, icon SVG thật — không dùng emoji làm icon.
5. **Bố cục & responsive** (high): mobile-first, không cuộn ngang, không khoá zoom.
6. **Chữ & màu** (medium): thân chữ ≥ 16px, line-height 1.5, token màu ngữ nghĩa — không rải hex thô trong component.
7. **Chuyển động** (medium): thời lượng theo ngữ cảnh, chuyển động phải có nghĩa, tôn trọng reduced-motion; không dùng một duration cho mọi thứ, không animate width/height.
8. **Form & phản hồi** (medium): nhãn luôn hiện, lỗi đặt cạnh trường, tiết lộ dần; không dùng placeholder thay nhãn, không dồn lỗi lên đầu trang.
9. **Điều hướng** (high): nút back dự đoán được, nav dưới ≤ 5 mục, deep link hoạt động.
10. **Biểu đồ & dữ liệu** (low): có chú thích/tooltip, không truyền nghĩa bằng màu đơn độc.

## Quy trình

### Bước 1 — Phân tích yêu cầu
Tách từ yêu cầu của người dùng: loại sản phẩm (SaaS, thương mại, portfolio, dashboard, công cụ...), khán giả và bối cảnh dùng, từ khoá phong cách, và **stack thật của project** (đọc từ file của project — package.json, pubspec... — không bao giờ đoán mặc định; không rõ mà stack ảnh hưởng khuyến nghị thì hỏi).

**Chọn mode theo bề mặt trước khi tra dữ liệu** (khung của Impeccable — chọn theo *bề mặt đang dựng*, không theo sản phẩm; ghi mode vào bản tóm tắt bề mặt để các bước sau bám theo):

- **Persuade** (thuyết phục — landing page, trang marketing, trang giá): khách đến để quyết định và hành động → mở đầu phải làm offer (đề xuất giá trị) dễ hiểu và đáng muốn, lộ rõ một hành động chính thật (đúng hành động khách của ngành đó đến để làm, ở dạng dùng được — không phải liên kết trang trí trỏ đi nơi khác), và chứng minh điều chỉ sản phẩm này chứng minh được; mode này được dốc toàn lực cho cá tính và quan điểm thị giác.
- **Operate** (vận hành — app, dashboard, công cụ): khách đến để hoàn thành một việc → khả năng quét nhanh (scanability), tính nhất quán và đúng bối cảnh dùng thật dẫn dắt; tham vọng thể hiện ở độ chính xác và tiết chế, các pattern khách đã quen có chỗ đứng của nó.
- **Read** (đọc — tài liệu, bài viết, trang mục lục tài liệu): khách đến để hiểu một điều gì đó → cấu trúc phục vụ hiểu trước mọi thứ khác (thứ bậc đọc, độ dài dòng, nhịp mục).
- **Experience** (trải nghiệm — portfolio, gallery, trang trưng bày): khách đang ở *trong* tác phẩm → chính tác phẩm dẫn dắt từ khung hình đầu tiên, khung giao diện (chrome) lùi lại phía sau.

Hai phân biệt đi kèm, quyết định phạm vi việc trước khi động tay:

- **Tinh chỉnh giữ cấu trúc (refinement-preserves):** việc tinh chỉnh giữ nguyên danh tính, hành vi, nội dung chữ và mọi thứ ngoài phạm vi đã chốt của bề mặt hiện hành; muốn thay nội dung chữ có tính dữ kiện (factual copy) hoặc thêm tuyên bố mới thì hỏi trước.
- **Dựng lại thay cấu trúc (redesign-replaces):** việc dựng lại giữ sự thật sản phẩm, nội dung, chức năng, khả năng dùng gốc (native affordances) và các ràng buộc — nhưng coi diện mạo cũ là bằng chứng và anti-reference (hình mẫu phải tránh), chọn một thế giới thị giác thay thế và thay cả `DESIGN.md`. Không dung hoà thành "đánh bóng trên diện mạo đã bỏ". Chỉ thiếu `DESIGN.md` không biến một project thành project mới tinh.

**Ranh giới:** dựng lại một trang landing/marketing độc lập theo theme là việc của skill `hallmark`; skill này lo trí tuệ thiết kế tổng quát (tra dữ liệu, quyết định phong cách/chữ/tương tác cho web/app nói chung) — xem thêm mục Phân công với các skill khác.

### Bước 2 — Dựng hướng thiết kế tổng thể (bắt buộc với trang/project mới)
Tra theo thứ tự: `ui-reasoning.csv` theo loại sản phẩm → `styles.csv` theo từ khoá phong cách/ngành → `typography.csv` theo tâm trạng → `landing.csv` nếu là landing. Tổng hợp thành một hướng duy nhất: pattern trang, phong cách, cặp font, hiệu ứng chính, và **anti-pattern phải tránh** (cột này có sẵn trong dữ liệu — luôn đọc). Khi hướng đã chốt cho một project, ghi lại thành file `DESIGN.md` tại thư mục gốc của project để mọi lần sửa sau bám theo — đây là "master" của project đó; sửa trang con thì ghi đè cục bộ trong cùng file, không sửa master tuỳ tiện. **`DESIGN.md` của nhà viết theo một chuẩn duy nhất: đặc tả DESIGN.md chính thức của Google Labs** (đầy đủ trong `references/design-md-spec.md`):

- **Frontmatter YAML mang token máy-đọc-được** (màu, typography, rounded, spacing, components): **token là normative** (giá trị chuẩn bắt buộc tuân theo — khi frontmatter và văn xuôi lệch nhau, frontmatter thắng), văn xuôi chỉ là ngữ cảnh giải thích cách áp token; không định nghĩa lại cùng một token bằng hai giá trị khác nhau.
- **Thân bài tối đa 8 mục theo đúng thứ tự cố định:** Overview → Colors → Typography → Layout → Elevation & Depth → Shapes → Components → Do's and Don'ts. Mục không liên quan thì bỏ hẳn, không bịa cho đủ; mục có mặt giữ đúng thứ tự và đúng tiêu đề.
- **Quy trình documenter — sinh từ artifact đã ship, không sinh từ ý định:** `DESIGN.md` đầy đủ được trích từ code/bản dựng đã hoàn thành (mọi token/luật phải có bằng chứng trong bản đã ship; bản dựng thắng khi lệch với ý định ban đầu). Project chưa có gì để trích thì chỉ viết bản seed tối thiểu (frontmatter chỉ `name` + `description`, đánh dấu trung thực phần chưa quyết) và chạy lại quy trình trích xuất khi đã có code. `DESIGN.md` đã tồn tại thì không ghi đè lặng lẽ: cho người dùng thấy file hiện có và để họ chọn refresh / overwrite / merge trước khi viết.
- Chuẩn này áp cho mọi `DESIGN.md` của nhà, **kể cả khi trang do flow của skill `hallmark` dựng và flow đó có bước khoá hệ thống riêng — bản khoá cuối cùng vẫn xuất theo spec này**, không duy trì hai định dạng `DESIGN.md` trong nhà.

### Bước 3 — Tra bổ sung theo vấn đề cụ thể
Một vấn đề một lần tra: form/lỗi/focus → `ux-guidelines.csv` (tra theo kết quả quan sát được, ví dụ "error summary validation", không tra bằng từ khoá framework); chuyển động → `motion.csv`; icon → `icons.csv`. Mỗi truy vấn chỉ mang một ý chính với 2–5 từ có nghĩa; kết quả lệch đề thì thu hẹp và tra lại đúng một lần.

### Bước 4 — Checklist chống "nhìn AI quá" (trước khi giao bất kỳ trang nào)
- Không gradient tím/xanh mặc định; quầng sáng/gradient chỉ khi thuộc hệ màu của sản phẩm và có chủ đích.
- Cặp font có lựa chọn rõ ràng theo dữ liệu, không phải một font an toàn cho mọi thứ; **font có dấu tiếng Việt đầy đủ** nếu trang có tiếng Việt (kiểm glyph trước khi chốt — bài học bắt buộc từ các skill FE khác).
- Không lưới thẻ giống hệt nhau kéo dài; nhịp thị giác có điểm nhấn và khoảng nghỉ.
- Spacing theo một thang nhất quán, radius/bóng có hệ — không giá trị tuỳ tiện từng chỗ.
- Icon SVG thật, một bộ duy nhất; không emoji làm icon, không icon kho lẫn lộn phong cách.
- Có hình thật của sản phẩm/bối cảnh (render, ảnh chụp) — trang toàn chữ và icon kho là dấu hiệu AI rõ nhất.
- Một hành động chính mỗi nhóm (luật nhấn của `color-design`); chữ copy cụ thể về sản phẩm, không câu chữ chung chung kiểu mẫu.
- Đối chiếu lại anti-pattern của đúng phong cách/loại sản phẩm đã chọn ở Bước 2.
- Kiểm bề mặt trình duyệt (browser surfaces): vùng chọn chữ (text selection), con trỏ soạn thảo (caret), thanh cuộn (scrollbar), vòng focus (focus ring), độ lệch gạch chân (underline offset) và chữ số dạng bảng (tabular numerals) đều theo palette của trang — không giao trang còn nguyên mặc định của trình duyệt ở những bề mặt này.
- Kiểm độ phủ của brief (brief coverage): mọi yêu cầu trong brief phải hiện diện trên trang đã dựng và tìm thấy được trong vài giây — yêu cầu nào không tìm thấy thì coi như chưa làm, không giao.

## Phân công với các skill khác

- **Chấm điểm số: `ui-scoring` thắng.** Bảng ưu tiên 10 hạng mục và checklist trong skill này là thứ tự chú ý và kỷ luật đạt/không đạt khi dựng — **không phải thang điểm và không được đổi thành điểm số**. Mọi con số /100 cho trang đã dựng xong đều lấy từ `ui-scoring` (chốt 2026-11-19 sau vụ hai thang điểm cho cùng một trang).
- **Màu sắc: `color-design` thắng.** Skill này không sinh thang màu. Bảng màu trong `colors.csv`/`products.csv` chỉ là gợi ý điểm khởi hành khi project chưa có hệ màu; hễ project đã có token OKLCH theo `color-design` thì dùng token đó và bỏ qua gợi ý màu của dữ liệu ở đây.
- **Dựng trang landing/marketing theo theme: `hallmark` lo.** Dựng mới hoặc dựng lại một trang landing/marketing độc lập theo theme/macrostructure là việc của `hallmark`; skill này lo trí tuệ thiết kế tổng quát cho web/app. Cả hai đều tôn trọng `DESIGN.md` của project khi đã có, và đều xuất `DESIGN.md` theo cùng một spec ở `references/design-md-spec.md`.
- Website scrapbook: `scrapbook-web-design` lo khung thương mại và thẩm mỹ giấy vẽ tay; skill này hỗ trợ lớp luật UX/bố cục chung khi cần.
- App gen video: `video-ui-design` lo kiến trúc màn hình; skill này hỗ trợ khi cần chọn phong cách/chữ/luật tương tác chi tiết.
- Chuyển động nâng cao: uỷ cho skill đạo diễn chuyển động; `motion.csv` ở đây chỉ cho preset cơ bản theo ngữ cảnh.

## Kỷ luật dữ liệu

- Dữ liệu là khuyến nghị, không phải lệnh; luật của người dùng và của project luôn thắng.
- Tra không ra kết quả: thử lại một lần với truy vấn hẹp hơn; vẫn trống thì nói rõ với người dùng là đang dùng mặc định chung (kèm bảng ưu tiên ở trên), **không trình bày kết quả bịa như dữ liệu tra được**.
- Không đưa dữ liệu riêng của project vào bất kỳ đầu ra lưu trữ nào ngoài `DESIGN.md` của chính project đó.

## Điểm agent hay đoán sai

- Biến bảng 10 hạng mục thành điểm số /100 — bảng đó là thứ tự ưu tiên chú ý, không phải thang điểm; chấm số là việc của `ui-scoring` (đã chốt 2026-11-19).
- Lấy bảng màu trong dữ liệu của skill này làm màu cuối cùng — màu chốt thuộc `color-design`, dữ liệu ở đây chỉ là điểm khởi đầu.
- Mặc định sẵn một stack/framework khi chưa phân tích yêu cầu của dự án.
- Trình bày kết quả tra dữ liệu như thể tìm thấy khi tra ra 0 kết quả — tra không ra thì nói không ra, thử lại tối đa một lần với từ khoá khác.
