---
name: "creative"
description: "Sản xuất tài sản quảng cáo bằng nghề làm quảng cáo đã kiểm chứng từ quảng cáo thật đang chạy: thư viện 21 định dạng quảng cáo và 12 mẫu mở đầu video, ngữ pháp quay 8 lớp cho video sinh bằng AI, vòng kiểm tra chất lượng chống 'văn AI' (ảnh/video trông giả, rẻ tiền) sau mỗi lần sinh, khoá phong cách xuyên suốt chiến dịch, kỷ luật phân tầng chi phí sản xuất (tự quay điện thoại / AI sinh / thuê ngoài) và danh mục tài sản (manifest) truy vết được về đúng ô test. Dùng khi cần làm, sửa, lên kế hoạch hoặc sản xuất hàng loạt ảnh/video quảng cáo cho một sản phẩm hay chiến dịch, chọn định dạng và câu mở đầu cho quảng cáo, hoặc biến một quảng cáo thắng thành các biến thể mới"
---
# Sản xuất quảng cáo (creative)

> **Credits:** boringmarketer/boring-marketing-skills — skill `creative` (chỉ phần craft: thư viện định dạng, mẫu mở đầu, ngữ pháp quay, QA) · MIT

Skill này là **xưởng sản xuất** của hệ marketing: biến góc đã chốt (từ `product-marketing`), offer đã qua cổng kiểm chứng (từ `offers`) và ngôn ngữ khách thật (từ `customer-research`) thành ảnh và video quảng cáo cụ thể, có kiểm tra chất lượng trước khi bàn giao. Phán đoán cốt lõi có ba: (1) khớp định dạng và chuyển động với định vị — chuyển động sai làm sản phẩm rẻ đi nhanh hơn ánh sáng sai; (2) chi rẻ để tìm hướng trước, chi đắt chỉ theo hướng đã chọn; (3) không bao giờ bàn giao một tài sản mà chính mình chưa nhìn kỹ. Xong việc nghĩa là: file đã tải về máy, đã qua kiểm tra, nhất quán với thương hiệu, và đặt tên để các skill khác truy được kết quả về đúng ô test.

Thuật ngữ dùng trong skill, giải thích lần đầu:

- **Creative:** toàn bộ phần hình ảnh/âm thanh của một quảng cáo — ảnh tĩnh, video, chữ trên ảnh, thẻ cuối — phân biệt với phần nhắm đối tượng và ngân sách.
- **Ô test (cell):** một ô trong ma trận quảng cáo = một hook (câu mở đầu, 4 loại: trực tiếp / câu hỏi / bằng chứng / ngược dòng) × một định dạng (A = ảnh tĩnh, B = video, C = carousel). Mã ô dạng `MA-H{1-4}-{A-C}`, ví dụ `MA-H2-B`. Quy ước này dùng chung với `budget-planning` (nơi ô test được phán quyết) và `performance-review` (nơi kết quả được đối chiếu) — tên file tài sản chính là mã ô, nên kết quả chạy thật truy về đúng ô không cần dịch lại.
- **Hook / mẫu mở đầu:** thứ người xem thấy và đọc trong giây đầu tiên khi tắt tiếng. Với ảnh tĩnh, hook là nơi mắt rơi vào đầu tiên; với video, là khung hình đầu + dòng phụ đề đầu.
- **Slop:** sản phẩm AI trông giả và rẻ tiền — màu quá bão hoà, da nhựa, sáng phẳng không nguồn, chữ méo — khiến người xem lướt qua ngay vì nhận ra "hàng AI làm ẩu".
- **Style lock (khoá phong cách):** một file ghi cố định bảng màu, câu mô tả ánh sáng nguyên văn, luật bố cục, tham chiếu kỹ thuật và danh sách chống chỉ định của một chiến dịch; mọi prompt sau đó đều trích đúng các cụm đã khoá thay vì diễn đạt lại.
- **Manifest:** danh mục tài sản của một chiến dịch — mỗi tài sản một dòng ghi ô test, vai trò, công cụ đã dùng, prompt nguyên văn, tầng chi phí, điểm kiểm tra chất lượng và trạng thái. Là thứ làm một đợt sản xuất dở dang có thể chạy tiếp thay vì làm lại từ đầu.

## Khi nào dùng (When to Use)

- Người dùng cần sản xuất tài sản quảng cáo (ảnh, video) từ góc đã chốt, offer đã qua cổng kiểm chứng và ngôn ngữ khách thật.
- Người dùng muốn chọn định dạng quảng cáo và mẫu mở đầu video từ thư viện đã kiểm chứng bằng quảng cáo thật đang chạy, thay vì sinh ngẫu hứng.
- Người dùng cần kiểm tra chất lượng chống 'văn AI' sau mỗi lần sinh, khoá phong cách xuyên suốt chiến dịch, hoặc phân tầng chi phí sản xuất (tự quay điện thoại / AI sinh / thuê ngoài).


## Ranh giới với các skill kề

| Việc | Skill chịu trách nhiệm |
|---|---|
| Chọn góc, định vị, đặt tên cơ chế | `product-marketing` |
| Kiểm chứng lời hứa trước khi đưa vào chữ quảng cáo (claim gate) | `offers` — cổng ra bắt buộc, skill này chỉ thi hành tại điểm viết |
| Viết copy bán hàng đầy đủ (trang bán, chuỗi tin) | `direct-response-copy` — skill này chỉ viết phần chữ nằm trên/trong creative |
| Sửa ảnh sản phẩm thật (xoá nền, làm sạch, chuẩn sàn) | `smb_product_shots` — skill này trỏ sang cho khâu đó, không chép lại |
| Cắt ghép, chèn phụ đề, xuất MP4 từ footage | `ffmpeg-skill`; video dựng hoàn toàn bằng code: `code-filmmaking`; đạo diễn chuyển động: `motion-design` |
| Tính ngân sách test, phán quyết ô thắng/thua, scale | `budget-planning` (trước chi) và `performance-review` (sau chi) — skill này chỉ sản xuất và ghi manifest |

## Vai trò công cụ — ánh xạ sang công cụ media của chính Muse

Skill này **không có danh mục công cụ ngoài**: không registry model, không giá theo model, không khoá API của nhà cung cấp thứ ba. Mọi việc sản xuất đi qua các vai trò dưới đây, và mỗi vai trò ánh xạ cố định sang công cụ media mà Muse đang có (công cụ sinh ảnh, sinh video, đọc text thành giọng nói) hoặc skill nhà tương ứng. Khi công cụ của hệ thay đổi, chỉ bảng ánh xạ này thay đổi — quy trình và kỷ luật không đổi.

| Vai trò | Ánh xạ tại thời điểm thích nghi | Ghi chú |
|---|---|---|
| Ảnh tĩnh mặc định (nháp + bản cuối) | Công cụ sinh ảnh của Muse | Lặp bằng cách đổi **một biến mỗi vòng**; giữ ảnh tham chiếu sản phẩm cố định để biết thay đổi nào gây ra khác biệt |
| Sửa ảnh sản phẩm thật | `smb_product_shots` (sửa ảnh thật, giữ nhãn/tỉ lệ/chất liệu, tuân thủ sàn) | Sản phẩm thật **không bao giờ sinh từ hư không** — luôn bắt đầu từ ảnh chụp thật của sản phẩm |
| Video nháp (tìm hướng) | Công cụ sinh video của Muse ở mức nhẹ nhất có thể | 3–5 biến thể chuyển động thật khác nhau, không phải 5 tốc độ của cùng một chuyển động |
| Video sản xuất (bản chốt) | Công cụ sinh video của Muse ở mức chất lượng đầy đủ | Dùng lại khung prompt + ảnh nguồn của bản nháp thắng |
| Video từ ảnh (I2V) | Công cụ sinh video của Muse với ảnh đầu vào | Đường mặc định cho video sản phẩm: khung hình đầu là ảnh tĩnh đã duyệt |
| Lồng tiếng / thuyết minh | Công cụ đọc text thành giọng nói của Muse | Đo thời lượng thật của bản đọc rồi mới dựng dòng thời gian cảnh theo nó |
| Người dẫn AI (talking head) | Công cụ sinh video của Muse | **Luôn khai báo là AI** theo quy định nền tảng; chỉ dẫn dắt/trình diễn, không bao giờ đóng giả khách hàng (xem Luật sự thật) |
| Cắt ghép + phụ đề + thẻ cuối | `ffmpeg-skill` (hậu kỳ local) | Chữ trong video luôn gắn ở khâu cắt, không trông chờ chữ sinh trong video |
| Chữ trên ảnh tĩnh | Dựng chữ bằng lớp phủ (HTML/CSS hoặc công cụ đồ hoạ) trên ảnh | Chữ sinh trực tiếp trong ảnh rất dễ sai chính tả — không để model viết chữ quảng cáo |

**Chế độ chỉ-có-prompt:** khi công cụ sinh không khả dụng hoặc người dùng muốn tự làm ở nơi khác, sản phẩm bàn giao là prompt hoàn chỉnh + vai trò + thông số (tỉ lệ, thời lượng, ảnh nguồn) cho từng tài sản. Không bao giờ để một lượt sản xuất chết chỉ vì thiếu công cụ.

## Ba đường sản xuất — lấy đường đầu tiên làm được

1. **Thật (ưu tiên cao nhất).** Chủ shop, nhân viên, khách hàng hoặc creator quay/chụp bằng điện thoại: dọc 9:16, lau ống kính, ánh sáng cửa sổ từ bên hông, mic cài áo khi có lời nói. Đây là đường **duy nhất** cho mọi thứ khẳng định trải nghiệm của khách hàng (đánh giá, trước/sau, câu chuyện thật).
2. **AI sinh.** Bắt đầu từ **ảnh tham chiếu sản phẩm** dựng từ ảnh chụp thật, đưa ảnh đó vào mọi cảnh và mọi khung hình đầu của video. Chữ quảng cáo gắn bằng lớp phủ, không sinh trong ảnh. Mọi sản phẩm AI sinh đều qua kiểm tra lời hứa (claim gate của `offers`) vì công cụ sinh rất hay tự bịa thêm tên người, số liệu và khẳng định về đối thủ.
3. **Code.** Cắt footage thật hoặc AI sinh với phụ đề, thẻ đánh giá, thẻ cuối bằng `ffmpeg-skill` / `code-filmmaking`; đặt chữ tĩnh bằng lớp phủ HTML/CSS xuất PNG. Không một chữ sai chính tả nào được phép xuất xưởng theo đường này.

## Phân tầng chi phí sản xuất — chỉ ghi dạng tầng

Chi phí trong skill này **chỉ ghi theo tầng**, không ghi số tiền cứng (mặt bằng giá thay đổi theo thời gian và theo nhà cung cấp; con số cứng trong skill sẽ thành dữ kiện sai lặng lẽ):

| Tầng | Là gì | Khi dùng |
|---|---|---|
| **Tầng 0 — tự quay điện thoại** | Người của shop/khách tự quay chụp; chi phí là thời gian, không phải tiền mua ngoài | Mặc định cho UGC, demo bằng tay, mở hộp, người dẫn thật, mọi bằng chứng trải nghiệm |
| **Tầng 1 — AI sinh** | Sinh ảnh/video/giọng bằng công cụ media của Muse theo vai trò ở bảng trên | Nháp tìm hướng luôn ở tầng này mức nhẹ; bản sản xuất ở tầng này mức đầy đủ |
| **Tầng 2 — thuê ngoài** | Thuê creator/KOC quay, thuê người quay/dựng, mua footage | Chỉ khi brief yêu cầu con người/thiết bị mà shop không có; điều kiện trả công và quyền dùng lại hình ảnh ghi vào manifest |

Kỷ luật tầng (đây là phần không được phá):

- **Nháp trước, sản xuất sau.** Với video: ảnh nguồn duyệt trước → 3–5 bản nháp tầng nhẹ để chọn hướng chuyển động → chỉ hướng thắng mới lên bản sản xuất. Ảnh tĩnh bỏ qua phân tầng: sinh ở vai trò mặc định, lặp từng biến một.
- **Mức "hero"** (bản đắt nhất, chạy nhiều biến thể song song để chọn) **chỉ khi được yêu cầu tường minh** — không bao giờ tự leo tầng.
- Mọi tài sản trong manifest đều ghi tầng của nó; báo cáo bàn giao chỉ nói tổng theo tầng ("3 tài sản tầng 0, 5 tầng 1, 0 tầng 2"), không nói số tiền.

## Quy trình sản xuất một đợt

### Bước 1 — Nhìn trước khi lên kế hoạch

Không lên kế hoạch quảng cáo cho một ngành hàng mình chưa nhìn. Trước đợt sản xuất đầu tiên cho một sản phẩm/ngành: xem 15–30 quảng cáo đang chạy thật của 3–5 đối thủ cùng ngành cộng 2–3 nhà quảng cáo giỏi bán cho cùng kiểu khách (bất kỳ ngành nào), qua **Meta Ad Library** và **Google Ads Transparency Center** (đều tra được quảng cáo đang chạy tại VN) và các bề mặt sàn/nhóm mà `competitor-profiling` đã dùng. Xem thật từng ảnh; video thì trích khung hình đầu/giữa/cuối mà đọc. Ghi cho mỗi quảng cáo: định dạng (tên theo `references/dinh-dang-quang-cao.md`), mẫu mở đầu (theo `references/mau-mo-dau.md`), số ngày đã chạy, sản phẩm có hiện trong 2 giây đầu không, ai ở trên hình (mặt người / tay / không ai), quay điện thoại hay studio, offer, trang đích thuộc loại nào. Viết bản quét vào thư mục chiến dịch: định dạng và hook được dùng nhiều nhất, 5 quảng cáo chạy lâu nhất và điểm chung của chúng, offer đang có trên thị trường, và **điều chưa ai trong ngành làm** — khoảng trống đó thường là ô test đầu tiên đáng làm nhất. Học mẫu, không bao giờ lấy footage, câu chữ, đánh giá hay nhãn hiệu của hãng khác.

### Bước 2 — Góc (3–5) và cổng kiểm chứng

Góc là lý do mua mà quảng cáo dẫn đầu. Dựng 3–5 góc từ định vị đã chốt trong `product-marketing`, khoảng trống của bản quét, và lời khách thật từ `customer-research`. Mỗi góc một dòng bằng lời của khách kèm bằng chứng đỡ nó. **Mọi góc và mọi dòng chữ sẽ xuất hiện đều qua claim gate của `offers` trước khi sản xuất:** chữ đưa vào quảng cáo chỉ dùng sự kiện có nguồn; bảo đảm chỉ là bảo đảm shop đang thật sự áp dụng; thứ chưa tồn tại thì không vào câu chữ chốt.

### Bước 3 — Kế hoạch đợt và luật đa dạng

Đợt sản xuất bám ma trận ô test (quy ước `MA-H{1-4}-{A-C}` ở trên; nếu chưa có ma trận, dựng bản tối thiểu từ góc đã chốt và ghi rõ là bản tối thiểu). Mỗi đợt đạt đủ:

- Ít nhất **4 định dạng** trải cả ảnh tĩnh và video.
- Ít nhất **3 góc**; ngân sách cho phép thì chạy góc mạnh nhất ở **hai định dạng**, để khi thắng còn biết góc thắng hay định dạng thắng.
- Ít nhất **một món có cảm giác tự nhiên/nền tảng** (bài đăng kiểu native, UGC khách, trả lời bình luận, POV).
- Ít nhất **một món bằng chứng**: ảnh tĩnh trích đánh giá, trước/sau, hoặc so sánh.
- Ít nhất **một video UGC/creator có 3 biến thể mở đầu** (ba câu mở đầu quay riêng, một thân chung).
- **Trộn hai tuổi thọ:** định dạng tĩnh bền chạy được nhiều tháng (ảnh sản phẩm chủ đạo, thẻ offer, ảnh trích đánh giá, trước/sau, ảnh lifestyle) và video creator/UGC xoay nhanh vài tuần phải thay mới.

Ghi kế hoạch vào thư mục chiến dịch: ô, góc, định dạng, mẫu mở đầu, đường sản xuất, ai quay/làm, tầng chi phí. Số món chạy đồng thời do `budget-planning` quyết theo ngân sách — shop nhỏ trải đợt ra 2–3 tuần là bình thường.

Tên file tài sản là hợp đồng truy vết: `{mã ô}-{tỉ lệ}-v{N}.{đuôi}`, ví dụ `MA-H2-B-9x16-v1.mp4`, thẻ carousel `MA-H1-C-the1-1x1-v1.png`; biến thể thứ hai trong cùng ô ghi rõ biến thể gì: `MA-H2-B-9x16-var-hook-2-v1.mp4`. Tên này cũng là tên quảng cáo trên nền tảng và nội dung UTM, để `performance-review` đối chiếu kết quả về đúng ô không cần dịch.

### Bước 4 — Làm từng món theo đường đã chọn

- **Ảnh tĩnh:** ảnh sản phẩm thật (hoặc cảnh sinh từ ảnh tham chiếu sản phẩm) trước, chữ gắn bằng lớp phủ sau. Làm **9:16 trước** (phần lớn quảng cáo đang chạy là dọc, kể cả ảnh tĩnh), rồi 4:5 cho feed; món thắng mới làm thêm các tỉ lệ còn lại.
- **Video:** footage (quay thật hoặc sinh từ ảnh nguồn) trước, cắt + phụ đề + thẻ cuối bằng đường code sau. Video quay cho quảng cáo tuân **ngữ pháp quay 8 lớp** ở `references/ngu-phap-quay-8-lop.md` khi viết prompt sinh video.
- **Carousel:** 2–10 thẻ theo thứ tự hook → vấn đề → cách giải quyết → bằng chứng → offer; mỗi thẻ tự đứng được một mình và dẫn sang thẻ sau; một khoá hình ảnh chung cho cả bộ.
- **Danh sách cảnh quay (shot list)** cho người quay và **brief một trang** cho creator là sản phẩm bắt buộc khi có người khác quay: sản phẩm và khách mục tiêu, góc một dòng, ba câu mở đầu phải quay, các khoảnh khắc bắt buộc có (sản phẩm vào khung trước giây thứ 2, lúc dùng, kết quả), điều được nói và điều cấm nói, nhãn hợp tác trả phí, file thô 9:16 kèm đủ ba mở đầu, quyền dùng lại và thời hạn.

### Bước 5 — Kiểm tra từng món trước bàn giao (vòng QA)

Chạy vòng QA đầy đủ ở `references/qa-chong-slop-va-style-lock.md` cho **mọi** tài sản: xem bản thu nhỏ cỡ điện thoại (rộng ~390 px) với ảnh tĩnh, xem bộ khung đầu/giữa/cuối với video; chấm 1–10 theo rubric (độ khớp hồ sơ thương hiệu + danh sách chống slop + spec của chính yêu cầu). Dưới 7 điểm: nêu đúng lỗi, sửa đúng chỗ đó trong prompt/cảnh quay, làm lại — trần thực tế khoảng 2 lần; quá trần thì trình bản tốt nhất kèm lỗi còn lại nêu tên, không đốt thêm. Món nào không đạt mà vẫn giao thì lỗi của nó phải được nói thành lời, không bao giờ giả vờ sạch. Điểm QA ghi vào manifest, không hiện trong phần trình bày cho người dùng.

### Bước 6 — Lặp từ món thắng

Khi `performance-review` đã chỉ ra ô thắng, lặp theo một trong ba cách, mỗi lần **chỉ đổi một biến**:

1. **Giữ góc, đổi định dạng:** ảnh trích đánh giá thắng → làm thành video UGC khách; demo tay thắng → làm thành ảnh chủ đạo kèm hàng số liệu.
2. **Giữ định dạng, đổi hook:** thay câu/khung mở đầu, giữ nguyên thân đã chuyển đổi. Quay sẵn ba mở đầu mỗi lần quay là để việc này không tốn thêm buổi quay.
3. **Chạy lại nguyên món thắng trước khi làm lại nó:** một file thắng có thể đưa nguyên vào nhóm quảng cáo mới. Không phán món nào dưới ~1.000 lượt hiển thị mỗi biến thể.

Đợt lặp theo nhịp: đừng dùng lại một định dạng của ~3 ngày gần nhất hay một góc của ~5 ngày gần nhất trừ khi là lặp có chủ đích từ món thắng; không mở hai hook bằng cùng ba từ đầu; mỗi ý tưởng mới phải có một dòng lý do nó mới. Tỉ lệ trộn mặc định: ~40% họ đã thắng (định dạng + góc thắng, hook mới), ~40% test kề (đổi định dạng hoặc góc), ~20% cược mới (khoảng trống từ bản quét).

## Pipeline video theo tầng (mặc định cho mọi video sinh)

1. **Khung nguồn:** video tốt nhất bắt đầu từ một ảnh tĩnh đã duyệt (I2V — sinh video từ ảnh — thắng T2V — sinh từ chữ — vì khung hình đầu nằm trong tay mình, sản phẩm không bị "quay xổ số" lại). Chưa có ảnh duyệt thì làm ảnh trước: một ảnh tĩnh rẻ hơn một video rất nhiều, duyệt hình ở đó là điểm kiểm soát chất lượng rẻ nhất của cả pipeline. Prompt I2V chỉ mô tả **chuyển động**, không mô tả lại cảnh — model đã nhìn thấy khung đầu.
2. **Nháp:** 3–5 biến thể chuyển động ở tầng nhẹ, thật khác nhau về cách quay/năng lượng. Trích khung, QA, trình đã xếp hạng kèm lý do từng món.
3. **Chọn:** người dùng chọn hướng (hoặc xin thêm một vòng nháp).
4. **Sản xuất:** dựng lại món thắng ở mức chất lượng đầy đủ, giữ nguyên khung prompt và kỷ luật ảnh nguồn.
5. **Hero:** chỉ khi có yêu cầu tường minh — chạy song song vài biến thể ở mức cao nhất trên prompt thắng, QA tất cả, trình đã xếp hạng. Không bao giờ tự leo lên mức này.

Nội dung dài hơn một clip: model đạt tốt nhất ở clip 5–8 giây; video dài là **chuỗi clip ngắn cắt lại với nhau** — lên kế hoạch theo từng clip (mục đích: mở cảnh / lộ diện / chi tiết / bối cảnh / kết; cách quay; thời lượng), dùng cùng một ảnh nguồn và cùng cụm mô tả ánh sáng nguyên văn cho mọi clip (lớp liên tục trong ngữ pháp 8 lớp), và kết thúc mỗi clip ở trạng thái cắt sang clip sau được. Bốn cấu trúc đã kiểm chứng: **lộ diện cổ điển** (4 clip: mở tối → quay quanh tính năng → chi tiết cận → hạ cánh hero), **câu chuyện lifestyle** (bối cảnh → sản phẩm xuất hiện → đang dùng → hero khát vọng), **đi qua tính năng** (hero → 3 chi tiết → kết bằng kéo xa), **cắt nhanh cho mạng xã hội** (3 clip: hook → chi tiết → khung cuối sạch chừa chỗ cho chữ).

Âm thanh chọn theo đích đến, không theo mặc định: (a) âm thanh tự nhiên do model sinh — tốt cho tiếng động sản phẩm thật (tiếng rót, tiếng giấy, tiếng máy); (b) **câm + hậu kỳ** — mặc định chuyên nghiệp cho chuỗi clip và mọi thứ có nhạc/lời: thiết kế cho xem-câm trước, âm thanh là lớp cộng thêm; khi trộn, lời đọc ở mức chính, nhạc nén xuống thấp và nhỏ dần ở đầu/cuối, hiệu ứng đặt đúng điểm cắt; thử 3 bản nhạc đối lập và chọn **trước** khi trộn; (c) lồng tiếng TTS — dựng lời trước, đo thời lượng thật, dựng dòng thời gian cảnh theo lời (cảnh co giãn được, lời thì không); thời gian phụ đề lấy từ bản chép lời có mốc thời gian thật, không ước lượng theo số chữ. Nơi luôn xuất câm: trang sản phẩm sàn và bài feed dùng nhạc của nền tảng.

## Style lock — khoá phong cách xuyên suốt chiến dịch

Khi một hướng hình ảnh được chọn (sau vòng khám phá hướng cho dự án mới, hoặc rút từ hồ sơ thương hiệu sẵn có), viết **style lock** vào thư mục chiến dịch trước khi sản xuất hàng loạt, gồm: bảng màu (mã màu + tên gọi), **cụm mô tả ánh sáng nguyên văn**, luật bố cục, tham chiếu kỹ thuật (máy/ống kính/chất liệu phim), danh sách chống chỉ định (những thứ không bao giờ xuất hiện). Mọi prompt sau đó trích **nguyên văn** các cụm đã khoá. Công thức nhất quán ở quy mô lớn = tiền tố thương hiệu + cụm đã khoá + ảnh tham chiếu cố định (+ hạt giống cố định nếu công cụ hỗ trợ). Bỏ qua bước khám phá hướng khi: đã có style lock hoặc mẫu đã duyệt, yêu cầu đã cụ thể, đây là tài sản nối tiếp, hoặc người dùng bảo bỏ qua.

Hồ sơ hình ảnh thương hiệu (bảng màu, hướng chữ, gu chụp ảnh/minh hoạ, tâm trạng chung, danh sách tránh, đường dẫn logo, các style lock và người dẫn đã duyệt) đọc từ file bối cảnh sản phẩm của goal (theo `product-marketing`) trước khi sinh bất cứ thứ gì; màu và từ tâm trạng trong hồ sơ được tiêm vào mọi prompt, danh sách tránh là rào chắn đứng.

## Manifest — danh mục tài sản của chiến dịch

Từ 3 tài sản trở lên, viết manifest **trước** khi sản xuất và cập nhật theo từng tài sản, lưu trong thư mục chiến dịch. Mẫu đầy đủ ở `references/manifest-tai-san.md`. Mỗi tài sản ghi: mã ô/id, đường dẫn file, định dạng + mẫu mở đầu, đường sản xuất, vai trò + công cụ đã dùng, prompt nguyên văn (hoặc shot list), tỉ lệ, **tầng chi phí**, điểm QA, trạng thái (`cho` / `dang-lam` / `xong` / `hong`). Luật chạy tiếp: đọc manifest, bỏ qua `xong`, thử lại `hong` một lần, làm `cho`. Prompt giữ nguyên văn trong manifest là thứ làm các tài sản anh em giống nhau được.

## Luật sự thật — áp cho mọi đường sản xuất

- **Đánh giá phải thật, trích nguyên văn.** Không ghép hai đánh giá thành một, chỉ hiện sao khi đánh giá gốc có sao, xin phép khi dùng tên/mặt vượt ra ngoài bài đăng công khai. Công cụ sinh từng tự gắn tên bịa vào một đánh giá thật — mọi chữ do máy sinh đều qua kiểm tra.
- **Người AI chỉ trình diễn hoặc dẫn dắt, không bao giờ đóng giả khách hàng hay cho lời chứng thực.** Không có câu "tôi đã dùng sản phẩm này một tháng" từ một khuôn mặt hay giọng nói do máy tạo. Người dẫn AI phải **khai báo là AI** theo quy định hiện hành của nền tảng đăng. Kiểm tra quy định khai báo nội dung AI của nền tảng tại thời điểm đăng — quy định này thay đổi theo thời gian.
- **Khai báo quan hệ vật chất:** creator được trả tiền dùng nhãn hợp tác trả phí; khách nhận quà/thẻ quà để quay video thì nói rõ trong video.
- **Trước/sau chỉ hiện kết quả điển hình,** cùng góc cùng ánh sáng, ghi khoảng thời gian giữa hai trạng thái. Nền tảng hạn chế ảnh trước/sau về cơ thể và sức khoẻ; khẳng định sức khoẻ cần bằng chứng đỡ (và đối chiếu `vn-law-check` khi khẳng định có yếu tố pháp lý VN).
- **Không đồ giả trong khung:** không đoạn chat khách bịa, không số tương tác bịa, không màn hình app giả, không tiêu đề "tin nóng" không phải tin, không đồng hồ đếm ngược khi không có hạn thật. Ảnh chụp màn hình kiểu bài đăng phải là ảnh thật có phép, hoặc giọng của chính thương hiệu.
- **Luật thuộc tính cá nhân của nền tảng quảng cáo:** gọi tên tình huống ("thức dậy ướt đẫm mồ hôi?"), không gọi tên thuộc tính của người xem ("bạn có béo không?"). Creative phải khớp lời hứa của trang đích nó trỏ tới.
- Claim gate chạy cả trên **thẻ cuối và phụ đề**, không chỉ thân quảng cáo — một câu hứa quá tay ở thẻ cuối từng là lỗi bị bắt nhiều nhất.

## Đầu ra của một lượt sản xuất

File trước, chữ sau: mọi tài sản tải về và lưu vào thư mục chiến dịch (hoặc thư mục goal của sản phẩm) trước khi tóm tắt. Trình bày gồm: các tài sản đã xong (đường dẫn, là gì, dùng ở đâu, một dòng lỗi còn lại nếu có); shot list/brief cho những món còn phải quay; một dòng cho mỗi món cần người dùng xem lại kèm vấn đề cụ thể; một kế hoạch test ngắn (góc và định dạng nào chạy trước, một biến mỗi lần, tên file là tên quảng cáo). Điểm QA, prompt và sổ sách ô test ở lại trong manifest, không đưa vào phần trình bày. Bước tiếp gợi ý theo skill nhà: chạy chiến dịch và phán ô → `budget-planning` / `performance-review`; copy trang đích → `direct-response-copy` / `landing-page`; cắt tài sản đã duyệt thành bài đăng từng nền tảng → `content-atomizer`.

## Bản đồ references

| File | Nội dung | Khi nạp |
|---|---|---|
| `references/dinh-dang-quang-cao.md` | 21 định dạng quảng cáo (9 ảnh tĩnh + 12 video): trông thế nào, mắt rơi vào đâu, bố cục, vật liệu theo ba đường, lưu ý, dịch sang các loại hình kinh doanh; kèm 8 phát hiện nền từ đợt rà soát quảng cáo thật và bảng "footage thật trông thế nào" theo loại hình | Khi chọn, làm hoặc lặp một định dạng |
| `references/mau-mo-dau.md` | 12 mẫu mở đầu video/ảnh: khi nào hợp, câu điền mẫu theo loại hình, luật riêng từng mẫu; cách làm biến thể hook | Khi viết giây đầu tiên của quảng cáo |
| `references/ngu-phap-quay-8-lop.md` | Ngữ pháp quay 8 lớp cho prompt video, từ vựng điện ảnh, 5 phong cách chuyển động khớp định vị, bảng chuyển động camera, cấu trúc chuỗi clip, prompt mở đầu có sẵn | Khi viết prompt sinh video hoặc brief quay |
| `references/qa-chong-slop-va-style-lock.md` | Vòng QA sau mỗi lần sinh (cơ chế trích khung, rubric), 7 dấu hiệu lộ hàng AI + cách sửa, lớp chống slop gắn vào prompt, bài kiểm hình ảnh ở cỡ điện thoại, cách viết và dùng style lock | Sau mỗi lần sinh và trước bàn giao |
| `references/manifest-tai-san.md` | Mẫu manifest chiến dịch, quy ước đặt tên file, luật chạy tiếp sau khi hỏng, mẫu shot list và brief creator | Khi sản xuất từ 3 tài sản trở lên hoặc có người khác quay |

## Kiểm chứng & giới hạn

- **Số đếm định dạng/hook trong references rút từ một đợt rà soát 336 quảng cáo Meta tại Mỹ của tác giả bộ nguồn (tháng 11/2026)** — đó là dữ kiện tham chiếu về thị trường Mỹ, **chưa kiểm chứng độc lập và không phải chuẩn VN**. Dùng chúng để xếp ưu tiên thử (định dạng nào bền, hook nào phổ biến), không dùng làm khẳng định về thị trường VN; khi bản quét ngành của chính shop có số riêng, số của shop thắng.
- Tuổi thọ quảng cáo (số ngày đang chạy) là **tín hiệu, không phải bằng chứng** quảng cáo có lãi: nhà quảng cáo cũng để quên quảng cáo lỗ, và có hãng mạnh không món nào chạy quá hai tuần. Đọc nó như gợi ý đáng thử, phán quyết cuối vẫn ở `performance-review`.
- Quy định nền tảng (vùng an toàn giao diện, khai báo nội dung AI, hạn chế trước/sau) thay đổi theo thời gian: skill này giữ kỷ luật kiểm tra, tại thời điểm chạy thật phải đối chiếu tài liệu chính thức hiện hành của nền tảng.
- Khẳng định pháp lý VN trong quảng cáo (điều cấm nói, ngành có điều kiện) đối chiếu qua `vn-law-check` trước khi khẳng định — skill này chỉ giữ kỷ luật nghề, không kết luận pháp lý.

## Điểm agent hay đoán sai

- Sinh sản phẩm từ hư không thay vì bắt đầu từ ảnh chụp thật/ảnh tham chiếu — sản phẩm sinh ra sẽ lệch nhãn, lệch tỉ lệ, và mọi cảnh sau đó kế thừa cái lệch đó.
- Để model viết chữ quảng cáo ngay trong ảnh/video — chữ là thứ model làm sai nhiều nhất; chữ luôn gắn bằng lớp phủ/cắt ghép, số liệu luôn dựng bằng tay để từng chữ số đúng.
- Gắn một khuôn mặt AI cạnh một đánh giá thật, hoặc cho người AI nói câu của khách — người xem đọc đó là khách hàng, và đó là lừa dối dù vô ý.
- Bỏ qua vòng QA vì "trông cũng được" — chưa xem bản cỡ điện thoại và bộ khung đầu/giữa/cuối thì chưa được bàn giao; điểm dưới 7 mà vẫn giao lặng lẽ là lỗi nặng nhất của skill này.
- Tự leo lên mức hero/bản đắt khi chưa được yêu cầu, hoặc sản xuất bản cuối trước khi hướng được chọn bằng bản nháp rẻ.
- Đổi cả hook lẫn định dạng trong một biến thể test — thắng/thua xong không biết nhờ cái gì; một biến mỗi lần.
- Chép định dạng của đối thủ kèm cả câu chữ/footage của họ — học mẫu cấu trúc thì được, lấy sản phẩm sáng tạo của người khác thì không.
- Ghi chi phí sản xuất bằng số tiền cụ thể vào skill/manifest như một "chuẩn" — chỉ ghi tầng; số tiền thật của một đợt thuộc về sổ của đợt đó trong `budget-planning`, không thành dữ kiện đứng trong skill.
- Quên ghi prompt nguyên văn vào manifest — đợt sau không tái tạo được tài sản anh em, và một đợt hỏng phải làm lại từ đầu thay vì chạy tiếp.
