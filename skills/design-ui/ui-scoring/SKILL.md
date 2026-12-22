---
name: "ui-scoring"
description: "Chấm điểm một trang web hoặc giao diện đã dựng xong trên thang 100 theo 5 cột (chữ, màu, bố cục, nội dung, hoàn thiện): đo các dấu hiệu \"AI slop\" trên bản render thật ở bề rộng desktop và mobile, cộng lượt nhìn ảnh chụp để bắt lỗi mắt thường và phán quyết \"giữ\" cho dấu hiệu thuộc về thương hiệu, ra điểm + dải xếp hạng + cổng PASS/HOLD kèm danh sách sửa xếp theo chi phí. Khi project có mã nguồn đi kèm, rà mã theo đặc tả 36 quy tắc bộ dò để lấy manh mối (hit chỉ thành tell sau khi xác minh trên bản render; bộ dò gốc là tài sản đóng băng, cấm chạy). Vòng sửa khi người dùng gọi có phân ca và cổng duyệt hướng cho ca nặng. App mobile/native có tell riêng ở chế độ không-điểm (chỉ ra finding, không ra số). Dùng khi cần chấm điểm, audit hoặc review một trang/giao diện/app có sẵn (\"trang này nhìn AI đến mức nào\", \"chấm thử trang này\", \"audit landing page\", \"app này nhìn AI không\"), và chấm lại sau khi sửa để thấy điểm di chuyển. Thiết kế mới và trí tuệ thiết kế thuộc skill ui-ux-pro-max; màu chi tiết thuộc..."
---
# Chấm điểm UI — thang 100 cho độ "nhìn AI" của trang

> **Credits:** Hợp nhất arhamhi/oxfords (MIT) và agency-ui-finish-gate-reviewer của The Agency (MIT)

Skill này biến câu hỏi "trang này nhìn AI đến mức nào" thành một con số có phương pháp: chấm trên bản render thật, trừ điểm theo từng dấu hiệu (tell) tìm thấy, và kết luận bằng một cổng PASS/HOLD. Nó chỉ báo cáo — sửa là vòng riêng, sửa xong chấm lại để thấy điểm di chuyển.

Nguồn gốc: hợp nhất hai nguồn qua quy trình scan + quarantine ngày 2026-11-19 — thang điểm và danh sách dấu hiệu của **Oxfords** (arhamhi/oxfords, MIT; bản gốc tại `được lưu kèm trong thư viện cá nhân tài liệu rubric ở `references/audit.md` và `references/slop-floor.md`), cộng kỷ luật "ống kính sản phẩm + cổng finish gate" của **agency-ui-finish-gate-reviewer** (The Agency/msitarzewski, MIT; bản gốc tại `được lưu kèm trong thư viện cá nhân văn bản nguồn ở `references/finish-gate-source.md`). Khác bản gốc: **không chạy script nào của upstream** — việc đo và nhìn do Muse thực hiện bằng trình duyệt và ảnh chụp của chính mình; các LICENSE của từng nguồn kèm theo trong thư mục skill. (Luật này giữ nguyên cho hai nguồn hợp nhất 2026-11-19; riêng bộ dò của unslop-anything có ngoại lệ đã qua lượt thử riêng — xem đoạn dưới.)

Bổ sung 2026-12-02 từ unslop-anything: đặc tả 36 quy tắc của bộ dò ở `references/detect-rules.md` dùng để **rà mã bằng mắt/grep**; mã gốc của bộ dò nằm ở `assets/detect.js` — ban đầu đóng băng theo luật chung, đã qua lượt thử cô lập ngày 2026-12-02 (chức năng đạt toàn bộ, hiệu năng đạt một phần) và được người dùng duyệt cho **chạy chỉ-đọc trên project nhà** theo đúng điều kiện vận hành ở `assets/GHI-CHU-detect.md` (kiểm hash trước khi chạy, timeout 60 giây mỗi lượt, loại file có dòng đơn dài hơn 50.000 ký tự khỏi lượt quét). Ngoài phạm vi đó vẫn cấm chạy. LICENSE của nguồn này là `LICENSE-unslop-anything.txt`.

## Khi nào dùng

Chấm/audit/review một trang hoặc giao diện **đã dựng xong** (URL đang chạy hoặc file HTML/bản xem trước): "chấm thử trang này", "nhìn AI đến mức nào", "audit landing page", chấm lại sau một vòng sửa. Không dùng để thiết kế mới (đó là `ui-ux-pro-max`), không chấm khi chưa có bản render — xem luật trung thực ở cuối.

Audit app mobile/native thì dùng `references/mobile-tells.md` — chế độ **không-điểm**: ra danh sách finding, không ra số /100 và không có cổng PASS/HOLD cho mobile.

## Bước 0 — Ống kính sản phẩm (trước khi đo)

**Việc đầu tiên, bắt buộc: đọc `DESIGN.md` của project nếu có** (thường nằm cạnh file trang hoặc ở gốc project). Mọi quyết định trong đó kèm lý do đều là ứng viên "giữ" và thắng rubric này khi va chạm — chấm mà bỏ qua DESIGN.md là chấm sai, phải điều chỉnh lại điểm công khai nếu phát hiện sau.

Chấm mà không có ngữ cảnh sẽ phạt oan những lựa chọn có chủ đích. Trước khi đo, viết 3 dòng:

- **Sản phẩm + việc của người dùng:** trang này của sản phẩm nào, người vào trang cần làm xong việc gì, vật/đối tượng phải thấy đầu tiên (first-read object) và hành động chính là gì.
- **Mặc định bị cấm của riêng sản phẩm này:** mẫu sinh sẵn nào sẽ làm trang này thành "của ai cũng được" (lấy từ DESIGN.md của project nếu có, hoặc suy từ sản phẩm và ghi là suy luận).
- **Thứ thương hiệu sở hữu:** màu, font, thói quen trình bày nào là của thương hiệu — ứng viên cho phán quyết "giữ" ở Bước 2.

Thứ tự ưu tiên khi các luật va nhau: (1) DESIGN.md/token/brand của chính project, (2) design system sản phẩm đang sống trong đó, (3) rubric của skill này.

## Bước 1 — Đo trên bản render

Mở trang bằng trình duyệt ở **1440px và 390px** (cả sáng và tối nếu trang xuất cả hai), chụp ảnh toàn trang ở mỗi cỡ. Trên bản render và DOM/CSS đã render, kiểm:

- **Đo cứng:** tương phản chữ (4.5:1, chữ lớn 3:1 — nếu project đã có token được `color-design` kiểm chứng thì dùng kết quả đó, không đo lại bằng probe không đọc được OKLCH), chữ bị cắt/tràn/đè nhau, cuộn ngang, focus có nhìn thấy không, vùng chạm ≥ 44px (24px là sàn tuyệt đối trên desktop), điều khiển có tên truy cập được, tỉ lệ màu trung tính trên trang (landing ≥ ~60%, UI sản phẩm ≥ ~75%).
- **Đo cứng accessibility** (đo trên DOM đã render, không cần chạy bộ dò nào): ảnh nội dung có alt — trang trí thuần thì `alt=""`; ô nhập có nhãn thật, không dùng placeholder làm nhãn; trang không khoá phóng to (không `maximum-scale=1`, không `user-scalable=no`); phần tử bấm được là phần tử tương tác thật (`<button>`, `<a href>`) chứ không phải div/span gắn sự kiện bấm; animation có phương án `prefers-reduced-motion`. Bốn mục đầu là các quy tắc `img-no-alt`, `placeholder-label`, `zoom-disabled`, `clickable-div` ở `references/detect-rules.md`, đều cột Hoàn thiện, mức Must fix.
- **Đo cứng bổ sung cho bản web:** zoom 200% không chồng đè/biến mất; Tab xuyên trang — mọi điểm dừng nhìn thấy, đúng thứ tự đọc; URL có nghĩa và nút quay lại hoạt động. Chi tiết ở `references/tells-bo-sung-web.md` mục 6.
- **Rà mã theo đặc tả** (chỉ khi project có mã nguồn đi kèm): đọc/grep mã theo mẫu trong `references/detect-rules.md` để lấy manh mối, hoặc chạy `assets/detect.js` ở chế độ chỉ-đọc trên mã của chính project đó theo đúng điều kiện vận hành ở `assets/GHI-CHU-detect.md` (kiểm hash trước, timeout 60 giây mỗi lượt, loại file một-dòng-cực-dài và ghi chúng vào "chưa kiểm được"). Hit — dù từ grep hay từ bộ dò — chỉ thành tell sau khi xác minh được trên bản render hoặc DOM; hit không xác minh được ghi vào mục "chưa kiểm được", **không trừ điểm**. Rà mã không bao giờ tự nó sinh điểm.
- **Dấu hiệu máy sinh (tell):** rà theo 5 họ trong `references/slop-floor.md` — cấu trúc (thẻ bọc mọi thứ, thẻ lồng thẻ, eyebrow label hoa nhỏ trên mọi tiêu đề, vạch chia khắp nơi, pill/tag tràn lan, mock UI quá chi tiết, chrome cửa sổ giả), chữ (font mặc định không ai chọn, monospace làm trang phục, ALL CAPS ở dòng phải đọc, italic trong mọi tiêu đề), màu (gradient — tím/indigo là nặng nhất, chữ gradient, quầng sáng mờ, nền kem/xương + nhấn cam/đỏ, trang trung tính chỉ có một nút xanh), chuyển động (nảy, fade-up đồng loạt, chấm nhấp nháy, nội dung ẩn chờ script hiện), nội dung (từ cấm kiểu seamless/effortless/unlock, nút "Get started"/"Submit", số tròn bịa, dấu chấm cuối tiêu đề, cú pháp code làm trang trí, phụ đề lặp lại tiêu đề).
- Mỗi tell ghi: thuộc cột nào trong 5 cột, mức **Must fix** hay **Worth fixing**, và số chỗ xuất hiện.

Chỉ chấm **một trang ở trạng thái đầu tiên** của nó; trang khác, menu, modal, phần sau đăng nhập không được thấy — cần thì chấm riêng từng trang và nói rõ.

## Bước 2 — Nhìn bằng mắt (trên ảnh chụp)

Script và DOM không thấy hết. Nhìn hai ảnh chụp để bắt: UI quá chi tiết (dashboard/card/biểu đồ trang trí không ai đọc nổi), copy dài dòng (đoạn văn nói lại tiêu đề, ba câu cho việc một câu), thẻ bọc mọi khối mà lượt đếm chưa lộ, và bất kỳ tell nào khác ngoài danh sách — ghi kèm cột, tiêu đề, cách sửa, lý do.

Rà riêng mục **"mặc định mới"** trong `references/tells-bo-sung-web.md` — mặc định thay gradient tím mà model nay hay rơi vào: thẻ trắng viền xám, một nhấn xanh, icon trong ô tô màu, chữ xám lặp lại tiêu đề. Chạy hai phép thử trên ảnh chụp và ghi kết quả vào báo cáo: **che logo/tên sản phẩm** (màn hình này có thuộc về một sản phẩm không liên quan được không) và **phép thử hàng xóm** (đối thủ cùng ngành có nhận đúng màn hình này từ cùng một yêu cầu không).

Đồng thời **phán quyết từng tell đã đo**: tell nào là thứ thương hiệu sở hữu thật (màu của công ty mười năm nay, font đã chọn có lý do ghi trong DESIGN.md...) thì đánh dấu **giữ (kept)** kèm lý do — tell được giữ không trừ điểm và được liệt kê riêng trong báo cáo. Ngược lại, lựa chọn không có lý do ghi lại được thì vẫn là mặc định, vẫn trừ.

## Bước 3 — Tính điểm

Năm cột — **Chữ (Type), Màu (Colour), Bố cục (Layout), Nội dung (Copy), Hoàn thiện (Finish)** — mỗi cột bắt đầu ở 20. Tell mức Must fix trừ 7, Worth fixing trừ 4, mỗi chỗ xuất hiện thêm trừ 1 (tối đa 3 chỗ tính thêm). Một cột không xuống dưới 0. Tổng là điểm của trang.

| Điểm | Dải |
|---|---|
| 90–100 | Đọc như được thiết kế (Reads as designed) |
| 75–89 | Vài dấu hiệu (A few tells) |
| 55–74 | Sinh máy ở vài chỗ (Generated in places) |
| 35–54 | Đọc là sinh máy (Reads as generated) |
| 0–34 | Mẫu sẵn (Template) |

Cột Hoàn thiện gánh thêm phần trạng thái theo kỷ luật finish gate: trạng thái loading/rỗng/lỗi/focus và hành vi ở cỡ hẹp có được làm có chủ đích không — trạng thái bị bỏ mặc tính là tell của cột này.

## Bước 4 — Kết luận: điểm + cổng PASS/HOLD

- **PASS** khi điểm ≥ 75 **và** không còn tell Must fix nào mở.
- **HOLD** khi dưới một trong hai điều kiện trên — không được làm mềm HOLD thành danh sách "có thì tốt".
- **HOLD bất kể điểm** khi còn một mục **high-on-sight** đang mở — các lỗi thấy ngay bằng mắt này không chờ điểm cứu: control không có tên truy cập được hoặc không có focus nhìn thấy; chuột tới được mà bàn phím không (hoặc thao tác bàn phím không có kết quả nhìn thấy); nội dung bị cắt ở 320px, ở zoom 200% hoặc ở cỡ chữ lớn nhất; nghĩa chỉ truyền bằng màu; hành động phá huỷ không undo cũng không xác nhận; lỗi không có đường hồi phục; request lỗi hiện thành trạng thái rỗng hoặc thành công giả.

Báo cáo đầy đủ ghi thành một file cạnh project (hoặc artifact một file HTML khi cần gửi đi): điểm và dải, 5 cột điểm, từng tell kèm ảnh chụp có khoanh số, danh sách "giữ" kèm lý do, mục **Keep** (những lựa chọn đúng đã có — để vòng sửa không viết lại mù quáng), và phần **chưa kiểm được**. Trong chat chỉ nói tối đa ba dòng: điểm + dải + kết luận cổng, ba tell tốn điểm nhất, và những gì chưa kiểm được. Điểm cao nghĩa là trang tránh được các tell đã biết và các lỗi đo được — **không đồng nghĩa trang tốt**; nói cả hai mặt.

## Critique định tính (không-điểm)

Khi người dùng xin một **nhận xét thiết kế tổng thể** — phán đoán về hierarchy, cấu trúc thông tin, hành trình cảm xúc, độ khớp với sản phẩm — thay vì một con số, chạy `references/critique-dinh-tinh.md`. Hai luật vận hành của chế độ này là kỷ luật cứng, không phải gợi ý:

- **Hai đánh giá độc lập:** Assessment A (phán đoán theo Nielsen 10 heuristics + tải nhận thức + hành trình cảm xúc + persona red flags) và Assessment B (bằng chứng từ rà soát/bản render) chạy bằng hai subagent cô lập không thấy output của nhau; A phải xong và được ghi lại trước khi finding của B vào tổng hợp.
- **Banner DEGRADED bắt buộc:** không spawn được subagent thì chạy suy biến tuần tự theo đúng thứ tự A → B → tổng hợp, và báo cáo **mở đầu** bằng banner `⚠️ DEGRADED: single-context (<lý do cụ thể>)`. Suy biến lặng lẽ là critique thất bại.

Critique **không ra điểm**: không công bố thang Nielsen 0–4, không tổng heuristic, không quy đổi sang /100, không cổng PASS/HOLD. **Phân biệt rõ với quy trình chấm:** khi người dùng xin "điểm" (hoặc chấm/audit có số) thì chạy quy trình /100 chuẩn từ Bước 0 ở trên, không chạy critique; khi người dùng xin critique/nhận xét định tính thì chạy file này, không lén gắn số vào kết quả.

## Vòng sửa và chấm lại

Khi người dùng muốn sửa, đi theo `references/vong-sua.md`: **phân ca** nặng/nhẹ/khoẻ theo ngưỡng ở đó trước khi sửa; ca nặng phải trình **hướng 5 dòng** và chờ người dùng duyệt trước lần sửa đầu tiên; sửa theo thứ tự (token → component dùng chung → từng màn hình) và **thang chi phí sửa** trong reference; sau khi sửa có người chấm mới nhìn ảnh "sau". Chỉ sửa đúng thứ finding nêu tên, tell tốn điểm nhất trước, giữ nguyên copy và bản sắc của họ; sửa xong chấm lại từ Bước 1 và báo điểm mới cạnh điểm cũ. Không sửa lan sang thứ không có finding.

## Phân công với các skill khác

- `ui-ux-pro-max` dựng và quyết định thiết kế (có checklist đạt/không đạt); skill này **đo thành phẩm bằng số**. Hai thang khác nhau, không thay nhau: trang có thể đạt checklist mà vẫn bị trừ điểm vì tell, và ngược lại.
- Accessibility là điểm chạm rõ nhất của hai skill: `ui-ux-pro-max` giữ checklist lúc *dựng*, skill này *đo thành phẩm* các mục đó (alt, nhãn ô nhập, khoá zoom, focus, phần tử bấm thật) trên bản render. Dựng và đo là hai việc khác nhau, không phải hai thang điểm.
- App mobile/native: `references/mobile-tells.md` của skill này là audit tell trên thành phẩm ở chế độ không-điểm; checklist rà soát lúc dựng/giao cho app nằm ở `references/pro-rules.md` của `ui-ux-pro-max`.
- `color-design` là nguồn sự thật cho tương phản khi token đã được kiểm chứng ở đó.
- Tell về chuyển động ở mức sâu (choreography, easing theo hệ) khi cần sửa thì uỷ cho skill đạo diễn chuyển động; skill này chỉ ghi nhận tell.

## Phương án chốt: một thang duy nhất (đã chốt 2026-11-19)

Hệ skill FE từng có hai con số cho cùng một trang vì bảng ưu tiên của `ui-ux-pro-max` bị ứng tác thành thang điểm. Từ nay:

- **Skill này là thước đo số duy nhất** cho giao diện đã dựng xong. Mọi con số /100 đều từ đây, luôn kèm ngày + phiên bản trang (commit live hay bản xem trước). Con số 84/100 chấm tay theo checklist cho một trang dự án trước đã nghỉ — không trích lại.
- `ui-ux-pro-max` làm trí tuệ thiết kế và checklist đạt/không đạt; bảng 10 hạng mục của nó là **thứ tự ưu tiên chú ý, không phải thang điểm** và không bao giờ được đổi thành số.
- **Thứ tự thắng khi các luật va nhau:** (1) `DESIGN.md` của project, khi quyết định có lý do viết ra; (2) slop floor của skill này quyết định cái gì là tell; (3) dữ liệu của `ui-ux-pro-max` quyết định phương án thay thế khi sửa; (4) `color-design` quyết định màu và tương phản.
- **Phán quyết mẫu đã chốt** (áp cho mọi project, khỏi cãi lại từng lần): font có tên bị liệt kê cấm nhưng được chọn có lý do ghi trong DESIGN.md → giữ; hệ font hệ thống (system stack) → không bao giờ là tell; nhãn đánh số khi thứ tự có thật (quy trình, bước) → không phải tell; gradient/dấu hiệu thuộc một hệ bản sắc được ghi trong DESIGN.md (ví dụ một hệ gradient bản sắc gắn với ngành của sản phẩm, gồm cả chữ headline) → giữ, kèm ghi chú đây là phán quyết dễ tranh cãi nhất và người dùng có quyền yêu cầu đọc nghiêm để trừ điểm; một module chỉ mang **một** thiết bị nhận diện chính (icon hoặc số hoặc nhãn) — xếp chồng nhiều thiết bị trang trí lên cùng một khối vẫn là tell.

## Luật trung thực

- **Không render được thì không có điểm.** Nếu không mở được trang bằng trình duyệt (không có browser, trang chặn), nói thẳng là chưa đo được và dừng — điểm suy từ đọc code không phải một lượt chấm.
- Không bịa tell: mỗi finding phải chỉ được vị trí trên ảnh chụp hoặc trên DOM đã render.
- Không kết luận hiệu năng khi chưa đo thật trên thiết bị/build thật. Mẫu mã đáng ngờ về hiệu năng gặp khi rà mã (ví dụ danh sách dài không ảo hoá — quy tắc `unvirtualized-list`) chỉ được ghi vào mục "chưa kiểm được", không thành finding, không trừ điểm.
- Mọi con số hiệu chuẩn của upstream (ví dụ gov.uk đạt 89 trên thang này) là lời của tác giả Oxfords, ghi nhận là mốc tham khảo, không phải số Muse tự đo.

## Điểm agent hay đoán sai

- Chấm điểm từ mã nguồn mà không render thật — không render thì không có điểm.
- Quên đọc `DESIGN.md` của dự án ở Bước 0 — lỗi này đã xảy ra thật (một bản live đầu tiên bị chấm 55, áp DESIGN.md vào thành 63).
- Trừ điểm các dấu hiệu mà DESIGN.md của dự án đã sở hữu kèm lý do ghi rõ (font đã chọn có chủ đích, gradient thuộc hệ nhận diện) — theo luật ưu tiên, đó là phần được giữ (kept), không phải dấu hiệu trừ điểm.
- Trích lại con số 84/100 cũ — thang tự chế đó đã bị huỷ bỏ; mọi con số /100 phải đến từ skill này, kèm ngày và phiên bản trang.
- Chạy `assets/detect.js` ngoài điều kiện vận hành ở `assets/GHI-CHU-detect.md` — không kiểm hash trước, không bọc timeout, quét cả file một-dòng-cực-dài, dùng `--sarif` ghi file, hoặc chạy trên mã không phải project nhà — hoặc biến hit của bộ dò thành điểm khi chưa xác minh trên bản render: hit luôn chỉ là manh mối chờ xác minh.
- Lôi thang /24 của unslop-anything vào dưới bất kỳ dạng thước số nào, hoặc gán điểm /100 và cổng PASS/HOLD cho app mobile từ `references/mobile-tells.md` — mobile là chế độ không-điểm.
