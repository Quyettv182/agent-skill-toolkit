---
name: "ad-video-automation"
description: "Sản xuất video quảng cáo sản phẩm 15–20 giây khung dọc 9:16 bán hàng bằng pipeline 9 bước có 2 cổng duyệt người: nghiên cứu concept, soát concept bằng vai phản biện độc lập, viết ad copy và prompt từng block bằng vai copywriter của nhà, khoá danh tính sản phẩm bằng một ảnh hero duy nhất (hero image product lock — typography trên bao bì nướng sẵn trong ảnh, mọi block video tham chiếu ảnh hero theo image-to-video), sinh nháp rẻ bằng Veo 3.1 qua Google Flow để người dùng chọn block đạt rồi mới sinh final 1080p cho block đã duyệt, phủ overlay chữ/đồ hoạ bằng code và ghép hoàn chỉnh qua ffmpeg-skill ở −14 LUFS. Dùng khi cần làm quảng cáo sản phẩm bằng video AI sinh, video bán hàng dọc cho TikTok/Reels/Shorts, mẫu concept quảng cáo ảo cho thương hiệu (bắt buộc disclaimer mẫu concept AI), hoặc thử concept sản phẩm mới trước khi sản xuất thật; kèm luật cứng: khoá API trả phí không bao giờ được cấp hay tính tiền khi chưa có duyệt tường minh, và đầu sinh mặc định duy nhất là Veo 3.1 qua Flow bằng credit của chính..."
---
# Tự động hoá video quảng cáo sản phẩm (15–20 giây, dọc 9:16)

> **Credits:** nanbada/muse-creative-skills (skill ad-video-automation) · MIT

Skill này sản xuất một video quảng cáo sản phẩm ngắn — 15–20 giây, khung
dọc 9:16 — từ một bản brief (bản mô tả yêu cầu đầu vào: sản phẩm, đối
tượng xem, thông điệp chính) với ít lần chạm tay của người nhất mà vẫn
giữ hai cổng duyệt người ở đúng chỗ tốn tiền và chỗ ra khỏi nhà.

Chuỗi việc: nghiên cứu concept → viết copy → dựng ảnh hero khoá danh
tính sản phẩm → sinh nháp video theo từng block → **cổng duyệt người
lần 1** → sinh bản final cho block đã duyệt → phủ overlay bằng code →
ghép và kiểm chất lượng → **cổng duyệt người lần 2** trước khi giao ra
ngoài.

Mẫu gốc của quy trình này là video quảng cáo ảo (virtual ad — quảng cáo
cho sản phẩm không có thật, dựng để làm mẫu concept) Pepero của
@Promptwatch, 2026-10-09: 17 giây, làm trong khoảng 2 giờ, khoảng 5 bản
nháp và 3 bản final. Ghi công ý tưởng giữ kèm ở đây và trong dấu nguồn:
source pattern @Promptwatch Pepero virtual-ad, 2026-10-09.

Đầu sinh mặc định **duy nhất** của skill này là **Veo 3.1 qua Google
Flow**, dùng credit và phiên đăng nhập của chính người dùng. Mọi đường
sinh khác đều là ngoại lệ phải được duyệt riêng (xem luật cứng ở dưới).

Ba cơ chế làm nên giá trị của skill, không được làm loãng khi áp dụng:

- **Hero image product lock** (khoá danh tính sản phẩm bằng ảnh hero):
  một ảnh duy nhất khoá hình dạng và chữ trên bao bì cho cả video.
- **Cổng duyệt block nháp rẻ**: nháp rẻ trước, người chỉ chọn block
  đạt, final đắt chỉ chạy cho block đã qua cổng.
- **Hợp đồng bán tự động trung thực**: skill này là bán tự động
  (semi-auto), không phải tự động hoàn toàn.

## Khi nào dùng, khi nào không

- Dùng khi cần một video quảng cáo sản phẩm ngắn để bán hàng, chào mẫu
  cho khách, hoặc thử concept sản phẩm mới: sản phẩm thật của nhà, hoặc
  sản phẩm ảo làm mẫu concept (bắt buộc gắn disclaimer — nhãn khai báo
  đây là mẫu AI — theo luật cứng ở dưới).
- Dùng khi sản phẩm có bao bì/chữ trên bao bì cần giữ nhất quán qua
  nhiều cảnh — đó là đúng bài toán hero lock giải quyết.
- Không dùng cho video dài, video kể chuyện, hay video không có sản
  phẩm trung tâm: các việc đó thuộc các skill video khác của nhà.
- Không dùng khi chưa có brief tối thiểu: sản phẩm là gì, bán cho ai,
  thông điệp một câu là gì, video sẽ đăng ở đâu. Thiếu brief thì hỏi
  người dùng trước, không tự bịa thông tin sản phẩm.

## Pipeline 9 bước, 2 cổng duyệt người

Thứ tự là cố định. Không bước nào được nhảy qua cổng duyệt đứng trước
nó, và không bước tốn credit/key trả phí nào chạy khi chưa qua điều
kiện duyệt của nó.

### Bước 1 — Nghiên cứu concept

Tìm các sản phẩm/hương vị/biến thể đã có thật trên thị trường, loại
chúng ra khỏi ý tưởng, rồi đề xuất **2 concept** để người dùng chọn.
Không bao giờ dựng một sản phẩm không có thật rồi trình bày như sản
phẩm thật của một thương hiệu thật — quảng cáo ảo chỉ được tồn tại
dưới nhãn mẫu concept AI (xem luật cứng 2).

Đầu ra của bước: 2 concept, mỗi concept một đoạn mô tả ngắn (sản phẩm,
bối cảnh, thông điệp) để đưa sang bước soát concept và bước viết copy.

### Bước 2 — Soát concept (vai phản biện, trước khi viết copy)

Concept được soát bởi một vai **khác** người sẽ viết copy và **khác**
người thực thi pipeline, theo một trong hai cơ chế của nhà:

- **HỘI ĐỒNG AI HỖ TRỢ RA QUYẾT ĐỊNH** của nhà: dùng vai phản biện
  (devil's advocate) của hội đồng để soi concept về an toàn thương
  hiệu (brand safety — nguy cơ dính yếu tố làm hại hình ảnh thương
  hiệu), độ sắc của thông điệp, và tính khả thi khi sinh bằng video AI.
- Hoặc kỷ luật **santa-method**: hai người chấm độc lập dùng chung một
  thang chấm, cả hai cùng đạt mới cho concept qua; không đạt thì sửa
  concept rồi chấm lại bằng người chấm mới.

Điểm cốt lõi phải giữ là nguyên tắc tách vai: người soát không được là
người viết, cũng không được là người thực thi. Concept chưa qua bước
soát thì chưa viết copy, chưa sinh ảnh.

### Bước 3 — Viết copy và prompt từng block (vai copywriter của nhà)

Vai viết copy do **agent chính của nhà** đảm nhiệm, viết dưới kỷ luật
của hai skill nhà:

- `brand-voice` — giữ giọng thương hiệu nhất quán trong ad copy, tên
  sản phẩm (nếu là sản phẩm ảo cần đặt tên) và câu chốt.
- `content-atomizer` — kỷ luật pipeline nội dung có cổng chất lượng:
  copy viết xong phải tự soi lại theo pha soi văn của nó trước khi
  bàn giao cho bước sinh.

Khi cần tách vai thật (người viết không mang thiên kiến của vòng
nghiên cứu trước), dùng **một subagent Muse fresh-context** (context
mới hoàn toàn, không mang theo nội dung các vòng trước) đóng vai
copywriter, theo hợp đồng đầu vào/đầu ra sau:

- Đầu vào cho copywriter: brief sản phẩm + concept đã qua soát ở bước
  2 + các ràng buộc định dạng (15–20 giây, dọc 9:16, số block dự kiến).
- Đầu ra copywriter phải giao: gói copy gồm ad copy hoàn chỉnh, tên
  sản phẩm (nếu cần đặt), và **prompt sinh video cho từng block viết
  bằng tiếng Anh** (mở đầu / concept A / concept B / kết thúc, mỗi
  block khoảng 3–5 giây). Prompt tiếng Anh vì đầu sinh hiểu prompt
  tiếng Anh tốt nhất; mọi ghi chú cho người dùng thì viết tiếng Việt.

Copywriter không phải là người thực thi mặc định: viết xong là giao
lại cho agent điều phối, không tự sinh ảnh/video.

### Bước 4 — Ảnh hero: khoá danh tính sản phẩm (hero lock)

Dựng **một ảnh hero duy nhất cho mỗi concept**. Đây là neo danh tính
của sản phẩm trong toàn bộ video:

- Typography (chữ và cách trình bày chữ) trên bao bì phải được **nướng
  sẵn trong ảnh hero** — tên sản phẩm, nhãn, dòng chữ chính phải đúng
  và đọc được ngay trong ảnh, không trông chờ khâu video sửa chữ.
- Mọi block video ở các bước sau đều tham chiếu ảnh hero này theo
  đường image-to-video (sinh video từ ảnh đầu vào): sản phẩm trong
  video là sản phẩm trong ảnh hero, không phải một sản phẩm model tự
  tưởng tượng lại ở mỗi block.
- **Một concept → một hero lock riêng.** Không bao giờ tái dùng ảnh
  hero của sản phẩm này cho sản phẩm khác, kể cả khi hai sản phẩm
  trông gần giống nhau — khoá danh tính là theo từng sản phẩm.

Thứ tự sinh ảnh hero: ưu tiên đường sinh ảnh sẵn có của nhà trước.
Nếu ảnh ra không qua được kiểm tra typography (chữ sai, méo, thiếu nét)
thì mới nâng cấp lên đường GPT Image 2.5 qua API — đường này cần key
trả phí nên **phải có duyệt tường minh của người dùng trước** (luật
cứng 1). Số liệu chi phí của đường này nằm ở
`references/cost-notes.md`, đóng dấu bản chụp 2026-10.

### Bước 5 — Sinh nháp video theo block, ở tầng rẻ nhất

Sinh nháp cho từng block (mở đầu / concept A / concept B / kết thúc,
mỗi block khoảng 3–5 giây) bằng **Veo 3.1 qua Google Flow**, ở tầng
rẻ nhất mà vẫn thấy được bố cục và chuyển động (tầng Lite/Fast theo
bảng credit ở `references/cost-notes.md`).

Nguyên tắc của bước này: nháp là để **nhìn và chọn**, không phải để
đẹp. Đừng sinh nháp ở tầng đắt — tiền và credit để dành cho block đã
được duyệt ở bước final.

Ở bước này hợp đồng bán tự động áp dụng trực tiếp (xem mục riêng ở
dưới): người dùng là người bấm nút generate trong Flow; agent chuẩn
bị prompt, thứ tự block và hướng dẫn đầy đủ cho thao tác đó.

### Bước 6 — CỔNG DUYỆT NGƯỜI LẦN 1: chọn block

Trình toàn bộ block nháp cho người dùng. Người dùng chọn block đạt.

- Chỉ sinh lại **block hỏng**, đúng phần hỏng — không sinh lại cả
  video.
- Block không đạt thì **không bao giờ** được nâng chất lượng lên bản
  final. Đây là đòn bẩy chi phí cụ thể nhất của pipeline: chi phí
  final chỉ chảy vào block đã chứng minh được bố cục và chuyển động
  ở bản nháp.

Không có chuyện agent tự chọn thay người dùng ở cổng này, kể cả khi
block "rõ ràng là đạt" — quyền chọn block là của người dùng.

### Bước 7 — Sinh bản final cho block đã duyệt

Chỉ các block đã qua cổng 1 mới được sinh bản final: tầng Quality của
Flow, độ phân giải 1080p. Block nào chưa qua cổng thì không có bản
final, không ngoại lệ.

Ghi số credit đã tiêu cho từng block vào sổ dự án (mục Ghi chép dự
án), đối chiếu ngân sách ở `references/cost-notes.md`.

### Bước 8 — Overlay bằng code + ghép final (con trỏ sang skill nhà)

Lớp chữ và đồ hoạ phủ lên video (phụ đề, callout giá/thông số, nhãn
disclaimer nếu có, nhạc nền BGM) làm bằng code, qua hai năng lực có
sẵn của nhà:

- `code-filmmaking` — render chữ/đồ hoạ bằng code để phủ overlay
  lên các block final.
- `ffmpeg-skill` — khâu ghép cuối: nối các block + overlay thành video
  hoàn chỉnh, chuẩn hoá âm lượng về **−14 LUFS**, kiểm đồng bộ
  hình/tiếng trong khoảng **±100 ms**, và **soát lỗi chữ** trên toàn
  bộ chữ đã nướng trong video (tên sản phẩm, giá, câu chốt, disclaimer)
  trước khi trình duyệt.

Skill này **không chứa nội dung ffmpeg của riêng nó**: mọi thao tác
ghép, loudness (độ lớn âm lượng chuẩn hoá), đồng bộ và kiểm đầu ra đều
đi theo kỷ luật của `ffmpeg-skill` (probe trước, dry-run, kiểm bằng số
đo). Đừng tự viết lệnh ghép riêng trong dự án quảng cáo.

### Bước 9 — CỔNG DUYỆT NGƯỜI LẦN 2: duyệt final trước khi ra ngoài

Trình video hoàn chỉnh cho người dùng duyệt lần cuối. Chỉ sau khi qua
cổng này video mới được giao cho khách hoặc đăng ra ngoài. Không tự
động giao, không tự động đăng — kể cả khi người dùng đã duyệt các
block ở cổng 1, vì bản ghép cuối là một sản phẩm khác với tổng các
block rời.

## Hợp đồng vai (ai làm gì)

- **Agent chính (Muse) — đạo diễn/thực thi**: sở hữu pipeline, làm
  nghiên cứu concept, dựng ảnh hero, chuẩn bị prompt và thứ tự block
  cho Flow, điều phối overlay và ghép, ghi sổ chi phí. Đây là vai mặc
  định cầm việc.
- **Copywriter của nhà** — viết ad copy, đặt tên sản phẩm, viết prompt
  từng block (hợp đồng ở bước 3). Copywriter không thực thi sinh.
- **Vai phản biện — soát concept**: HỘI ĐỒNG AI HỖ TRỢ RA QUYẾT ĐỊNH
  (vai phản biện) hoặc kỷ luật `santa-method` (chi tiết ở bước 2).
  Người soát khác người viết và khác người thực thi — nguyên tắc này
  không được gộp vai để "cho nhanh".
- **Người dùng — duyệt và bấm sinh**: giữ hai cổng duyệt (chọn block
  ở cổng 1, duyệt final ở cổng 2), là người bấm generate trong Flow,
  và là người duy nhất có quyền duyệt dùng key trả phí. Không có cổng
  nào được tự động hoá thay người dùng.

## Hợp đồng bán tự động trung thực

Flow không có API sinh video công khai. Hệ quả phải nói thẳng với
người dùng ngay từ đầu dự án, không để đến giữa chừng mới lộ:

- Agent làm: nghiên cứu, soát concept, copy, prompt từng block, dựng
  ảnh hero, chuẩn bị thứ tự và thông số sinh, overlay, ghép, QC.
- Người dùng làm: bấm nút generate trong Flow ở bước nháp và bước
  final, bằng phiên đăng nhập và credit của chính mình.
- **Cấm nhận là "tự động hoàn toàn"** trong mọi mô tả, báo cáo hay
  lời chào khách. Cách nói đúng: "bán tự động — agent chuẩn bị toàn
  bộ, người dùng bấm sinh trong Flow". Nhận quá tay ở điểm này là nói
  sai về năng lực thật của pipeline, và sẽ vỡ ngay khi khách hỏi sâu.

## Tầng chi phí (tóm tắt — số đầy đủ ở references)

Ba tầng chi phí của pipeline, chi tiết đóng dấu ngày ở
`references/cost-notes.md` (**bản chụp 2026-10 — kiểm lại giá trước
khi báo**):

- **Đường Flow (mặc định, tiền mặt 0)**: khoảng 400 credits cho một
  quảng cáo 17 giây, trong ngân sách 1.000 credits/tháng + 50/ngày.
- **Đường GPT Image 2.5 (chỉ khi ảnh hero trượt kiểm tra
  typography)**: dưới $0,50 cho 2 ảnh hero — key trả phí, phải duyệt trước.
- Ghi chú rủi ro duy nhất về đường khác: có đường Seedance qua API
  chính thức của ByteDance, nhưng rủi ro bản quyền của nó chưa ngã
  ngũ tính đến 2026-07 (áp lực từ MPA — hiệp hội điện ảnh Mỹ — lên
  ByteDance) nên chỉ dùng khi người dùng duyệt riêng từng đợt; mặc định
  của skill này vẫn là Veo 3.1 qua Flow.

## Luật cứng (không thương lượng)

1. **Cổng duyệt key trả phí.** Khoá API trả phí **không bao giờ**
   được cấp, tính tiền hay đăng ký khi chưa có **duyệt tường minh
   của người dùng**. Không suy ra sự đồng ý từ việc người dùng đã
   duyệt credit Flow, đã duyệt concept, hay đã từng duyệt key ở một
   dự án khác — mỗi lần chạm key trả phí là một lần duyệt riêng.
2. **Disclaimer cho quảng cáo ảo.** Quảng cáo ảo cho thương hiệu
   thật bắt buộc gắn disclaimer sau, nguyên văn:
   **"mẫu concept AI — không phải sản phẩm thật"**
   (trên video hoặc trong phần mô tả đi kèm), và **không bao giờ**
   trình bày quảng cáo ảo như sản phẩm thật — không trong video,
   không trong báo cáo, không trong lời chào khách.
3. **Hero lock là theo từng sản phẩm.** Một concept → một ảnh hero
   riêng; không tái dùng ảnh hero qua sản phẩm khác (lặp lại từ bước
   4 vì đây là lỗi dễ mắc nhất khi làm nhiều quảng cáo liên tiếp).

## Kiểm tra ảnh hero trước khi cho qua bước 5

Ảnh hero là neo của cả video — sai ở đây thì mọi block đều sai theo.
Kiểm đủ bốn điểm, trượt một điểm là sinh lại hoặc nâng cấp đường sinh:

- Chữ trên bao bì đúng chính tả, đủ nét, đọc được ở kích thước hiển
  thị thật của video dọc — không chỉ đọc được khi phóng to ảnh gốc.
- Tên sản phẩm và nhãn chính đúng vị trí, không bị méo theo phối
  cảnh lạ.
- Màu và hình dạng sản phẩm khớp ảnh sản phẩm tham chiếu (nếu có).
- Ảnh không dính tay người, vật lạ hay logo của sản phẩm khác.

## Ghi chép dự án

Mỗi dự án giữ một sổ ngắn đi kèm thư mục dự án: brief, concept đã
chọn và kết quả soát, gói copy + prompt từng block, đường dẫn ảnh
hero, danh sách block đạt/hỏng ở cổng 1 kèm lý do, credit đã tiêu
theo từng block, trạng thái disclaimer. Sổ này là căn cứ làm lại một
block sau nhiều ngày và là bằng chứng chi phí khi báo lại.

## Điểm agent hay đoán sai

- Nhận pipeline này là "tự động hoàn toàn" — Flow không có API công
  khai, người dùng phải bấm generate; nói quá tay là nói sai năng lực.
- Tự mở đường sinh phụ hoặc gọi key trả phí vì "chắc người dùng sẽ
  đồng ý" — cổng duyệt key trả phí là luật cứng, mỗi lần một duyệt riêng.
- Sinh final cho block chưa qua cổng duyệt 1 để "tiết kiệm một vòng
  trình" — phá đòn bẩy chi phí của cả skill.
- Để model tự nghĩ lại hình sản phẩm ở từng block thay vì khoá bằng
  một ảnh hero duy nhất tham chiếu qua image-to-video — sản phẩm sẽ
  trôi hình và trôi chữ giữa các cảnh.
- Tái dùng ảnh hero của sản phẩm trước cho sản phẩm mới vì "trông
  cũng giống" — hero lock là theo từng sản phẩm, không ngoại lệ.
- Quên disclaimer, hoặc gắn disclaimer mà vẫn viết báo cáo như thể
  đó là sản phẩm thật — quảng cáo ảo cho thương hiệu thật luôn là
  mẫu concept AI.
- Trích số chi phí trong `references/cost-notes.md` như giá hiện
  hành — đó là bản chụp 2026-10, phải kiểm lại trước khi báo.
- Viết lại lệnh ghép ffmpeg riêng trong dự án thay vì đi qua
  `ffmpeg-skill` — skill này chỉ giữ con trỏ, kỷ luật ghép và kiểm
  đầu ra (−14 LUFS, ±100 ms, soát lỗi chữ) nằm ở `ffmpeg-skill`.
- Gộp vai soát concept vào vai viết copy hoặc vai thực thi cho nhanh
  — nguyên tắc tách vai là phần giá trị của bước soát, gộp là mất.
- Gọi các helper hoặc mẫu ngoài không tồn tại trong thư viện nhà để
  lấp bước viết copy, soát concept hay overlay — cả ba việc đã có
  đường thực thi của nhà trong skill này; thiếu đường thì báo thiếu.
...[truncated 6593 chars]