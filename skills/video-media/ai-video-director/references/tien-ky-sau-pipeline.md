# Hai pipeline và giải phẫu scene template — chi tiết

> Nguồn: LuoJiangYong/muse-video-skill (MIT), thích nghi 2026-12-02. Thao tác đầy đủ từng phase, cổng Phase 7, fast-track và giải phẫu scene template; kỷ luật cốt lõi ở `references/tien-ky-sau.md`.

## 9. Hai pipeline — thứ tự vận hành chi tiết

`khung-quy-trinh.md` đã giữ bảng phase và điều kiện qua
cổng. Mục này giữ phần khung gốc có mà chương khung chưa
có: **thứ tự thao tác trong từng phase, tiểu quy trình mổ
video tham chiếu, và cơ chế cổng Creative Package bốn lựa
chọn ở Phase 7**. Kiểm cổng ở đầu mỗi phase làm bằng bảng
điều kiện trong `khung-quy-trinh.md` do agent tự đối chiếu
và báo mục nào đang BLOCKED/WARNING — ở vòng này không có
mã kiểm tự động, đừng nói với người dùng là có (quyết định
C2).

### 9.1 Default pipeline — chạy từng phase

**Phase 1 — Nhu cầu và định hướng (Director).** Nạp kỷ luật
vai Director, phỏng vấn người dùng theo mẫu vision ở mục 3.1 của `references/tien-ky-sau-vai-tro-director-writer.md`,
không bỏ mục. Có video tham chiếu → chạy tiểu quy trình
9.2 trước khi chốt vision. Có nhắc tới một phong cách/case
cụ thể → nạp case tương ứng của nhà (thẻ case tích lũy, xem
`references/tien-ky-sau-case-video.md`) làm tham chiếu. Chốt xong: tách các trường cấu trúc
ra khỏi vision (đặc biệt là `has_characters`: có nhân vật →
`true`, không → `false`, chưa rõ → để trống và ghi là chưa
rõ, không đoán), ảnh tham chiếu người dùng đưa → đăng ký
`file_registry`. Cuối phase, nói lại toàn bộ tham số đã
chốt và chờ người dùng xác nhận mới sang Phase 2. Phase này
không giới hạn vòng — nó là làm rõ nhu cầu, kéo dài tới khi
hướng được xác nhận.

**Phase 2 — Nội dung (Writer → Director soát).** Writer
chọn cấu trúc, viết logline theo bàn bốn yếu tố,
dựng dàn cảnh kèm chức năng kể chuyện và đường cong cảm
xúc. Có nhân vật → lập `character_bible` ngay tại
phase này. Director soát theo mục 3.2–3.5 của `references/tien-ky-sau-vai-tro-director-writer.md`. Duyệt → Phase
3; REJECT ở phase này thường nghĩa là vision phải viết lại
trước khi chạy lại.

**Phase 3 — Phát triển hình ảnh (Art Director → Director
soát).** Art Director dựng bảng màu từng cảnh kèm
`visual_cause`, định nghĩa không gian từng cảnh,
chọn phong cách, dịch nhân vật nếu có,
phủ lớp thế giới nếu là sci-fi/giả tưởng (mục 5 ở `references/tien-ky-sau-my-thuat.md`). Director
soát thêm một câu riêng: bản dịch hình của nhân vật có
trung thành với danh tính trong hồ sơ không.

**Phase 3.5 — Định kiểu (có điều kiện, Art Director).**
Chỉ chạy khi có đường sinh ảnh khả dụng; không có thì bỏ
qua và ghi rõ vào Project State là đã bỏ qua kèm lý do —
không im lặng nhảy qua. Trước lần sinh ảnh đầu tiên của dự
án phải chốt model sinh ảnh đích (chương routing của đợt 3
giữ chi tiết chọn model; ở đây chỉ giữ kỷ luật quy trình).
Trình tự: chọn 2–3 cảnh đại diện (bắt buộc có cảnh mở đầu —
nó định tông; bắt buộc có cảnh rẽ/đỉnh cảm xúc — nó kiểm
bản đồ nhãn cảm xúc → `visual_cause` có đứng được không;
cảnh kết là tuỳ chọn để kiểm nhất quán toàn cục) → sinh
moodboard mỗi cảnh một tấm, nạp ảnh tham chiếu của cảnh đó
nếu có trong `file_registry` → có nhân vật thì sinh ảnh
khái niệm mỗi nhân vật hai tấm (chân dung mặt + toàn thân
trang phục), dùng cùng bảng màu và hướng phong cách với
cảnh để kiểm nhân vật có thuộc về thế giới của cảnh không.
Mọi ảnh sinh ra đều **đăng ký ngay vào `file_registry`**
kèm vai trò và nguồn gốc; ảnh khái niệm nhân vật không bao
giờ thay thế ảnh gốc của người dùng làm ảnh neo chuẩn
(canonical) — ảnh người dùng đưa luôn có ưu tiên cao hơn.
Trình người dùng theo khuôn cố định: moodboard từng cảnh
kèm bảng màu và `visual_cause`; ảnh nhân vật kèm nguồn
thiết kế (dịch từ trường nào của hồ sơ); và ba lựa chọn —
đúng hướng → Phase 4; cần chỉnh → chỉ rõ cảnh/nhân vật nào,
chiều nào, quay về Phase 3 sửa đúng chiều đó rồi định kiểu
lại (tối đa 2 vòng); bỏ qua định kiểu → chỉ chấp nhận khi
người dùng nằng nặc, kèm cảnh báo nói thành tiếng: phát
hiện lệch phong cách ở Phase 6 nghĩa là Phase 4–5 phải làm
lại. Sinh ảnh định kiểu là việc tốn phí: **báo trước số
lượng ảnh và chi phí ước tính, chỉ sinh khi người dùng
đồng ý** — luật cổng tiền ở `SKILL.md` áp cho cả phase này.

**Phase 4 — Kịch bản quay (Writer → DP → Director soát).**
Chuỗi nghiêm ngặt: Writer điền thoại, hành động và ước
lượng thời lượng cho từng cảnh, đồng thời suy lớp phụ
đề từ thoại (phụ đề suy từ thoại phải khớp nguyên văn
thoại, hoặc ghi rõ là bản viết lại có chủ đích; phụ đề
thiết kế — thẻ mở đầu, khẩu hiệu — viết tay riêng) → DP
phủ lớp ống kính: cỡ cảnh, vận động, tiêu cự, phương án
sáng cho từng shot (mục 6 ở `references/tien-ky-sau-dp.md`). DP không sửa thoại; Writer
không đặt máy. Director soát: nhịp kịch bản có hợp không,
ngôn ngữ ống kính có khớp cảm xúc không, thoại có khớp
giọng hồ sơ nhân vật không, phụ đề có sai chữ/lệch thoại
không.

**Phase 5 — Hướng âm thanh (Sound Designer → Director
soát).** Sound Designer dựng nền âm và phong cách nhạc
từng cảnh, bản đồ hiệu ứng, tham số giọng kể, kế hoạch
khoảng lặng (mục 7 ở `references/tien-ky-sau-am-thanh-vfx.md`). Cuối phase chốt **tuyến âm thanh**
cho dự án — bốn tuyến của khung gốc: âm thanh native của
chính model video (nếu model đích sinh kèm âm thanh);
âm thanh sinh ngoài (nhạc + giọng bằng công cụ riêng);
không âm thanh; hoặc lai (phải ghi rõ phần nào của ai).
Tuyến đã chọn ghi vào Project State; chi tiết chọn model
âm thanh thuộc chương routing đợt 3. Director soát thêm:
dấu ấn âm thanh của nhân vật có suy từ `voice` trong hồ sơ
không, mỗi nhân vật có dấu ấn riêng không.

**Phase 6 — Storyboard (lắp ráp → VFX ghi chú → Director
soát).** Mỗi cảnh kịch bản thành 1–3 panel then chốt. Mỗi
panel hút dữ kiện từ đúng section: mô tả từ `script`, máy
và sáng từ `cinematography`, màu/phong cách/không gian từ
`visual_dev`, hiệu ứng từ ghi chú VFX phủ lên sau đó. Phụ
đề của dự án gắn vào panel tương ứng ở bước này (mỗi panel
gánh 0 đến nhiều dòng phụ đề). VFX nạp kỷ luật mục 8 ở `references/tien-ky-sau-am-thanh-vfx.md`, ghi
`vfx_notes` cho panel cần hiệu ứng. Tới đây có một cổng
hỏi riêng, không được tự quyết: **có sinh ảnh cho các
panel then chốt không** — trình người dùng bản tóm tắt
storyboard (số panel, mô tả khung then chốt, tham số máy)
và hỏi; chọn sinh thì sinh cho các panel mở cảnh/định
hướng (layout rộng) trước, nạp ảnh neo nhân vật và ảnh
tham chiếu cảnh đúng `file_registry`; chọn bỏ qua thì
storyboard ở dạng chữ. Mọi ảnh panel sinh ra đều đăng ký
vào `file_registry` với vai trò ảnh khung đầu (first
frame) và ghi vào panel danh sách ảnh tham chiếu đã dùng
(`refs_used`). Cần ảnh thực địa (địa danh, kiến trúc, cảnh
thật) mà người dùng không cung cấp → cơ chế tìm ảnh nguồn
của nhà áp **điều kiện giấy phép chặn** ở `SKILL.md`: chỉ
lấy ảnh giấy phép cho phép dùng, tải về local, đăng ký kèm
credit và URL gốc; không có ảnh đạt điều kiện thì báo
người dùng bổ sung hoặc sinh moodboard thay thế và nói rõ
ảnh sinh có thể lệch thực địa. Director soát: storyboard
có kể trọn câu chuyện không, bố cục giữa các panel có nhất
quán không. Tầng chi tiết lập shot list và board nằm ở
`story-va-shot-list.md`.

**Phase 7 — Lắp gói và tinh chỉnh (Director thực thi).**
Kiểm toàn bộ dấu duyệt của các section phải là đã duyệt;
chạy checklist tự kiểm cuối gói (checklist xác minh ở
chương QA — `references/qa-kiem-chung-frame.md`); lắp
Creative Package và ghi `tuning_notes` (ghi chú tinh
chỉnh: đề xuất chỉnh màu, nhịp, hiệu ứng). Rồi tới cổng
quan trọng nhất của pipeline — mục 9.1.1 ngay dưới.

**Phase 7.5 — Biên dịch model (Model Compiler).** Điều
kiện vào: Creative Package đã qua cổng Phase 7 và model
đích đã chọn (một model đã thích nghi thật → thông báo và
xác nhận, không hỏi vòng vo; nhiều model → trình tối đa 3
ứng viên kèm một lựa chọn "để hệ gợi ý"; model chưa thích
nghi → đọc tài liệu chính thức của model đó, rút tham số
tạm và đánh dấu chưa kiểm chứng bằng chạy
thật)). Biên dịch là phép biến đổi xác định, không có phán
đoán sáng tạo: không áp vòng sửa 2 lượt kiểu các phase
trước; người dùng không hài lòng với bản biên dịch thì sửa
ở phase gốc (3/4/5/6) rồi biên dịch lại. Chi tiết biên
dịch — prompt sáu phần, bảng dịch thuật ngữ máy, phân bổ
slot, lệnh, ước tính chi phí, cờ chất lượng GOOD / DEGRADED
/ INSUFFICIENT — nằm ở chương compiler của đợt 3; chương
này chỉ giữ hai kỷ luật cổng: bản biên dịch phải được xuất
thành bản xem trước cho người dùng xác nhận lần hai, và
bất kỳ shot nào bị cờ INSUFFICIENT thì **dừng toàn bộ**,
chờ người dùng quyết, không chạy tiếp phần còn lại.

**Phase 8 — Chỉ đường hạ nguồn (để dành).** Pipeline kết
thúc ở 7.5. Phase 8 trong khung gốc là biển chỉ đường:
trình thực đơn công cụ hạ nguồn kèm ước tính phí/thời
gian cho khâu sinh thật, **không thực thi bất kỳ công cụ
nào**. Thực thi thuộc về các tuyến đã có kỷ luật riêng của
nhà (đầu sinh Flow/Veo ở `references/dau-sinh-flow-veo.md`,
và luật cổng tiền ở `SKILL.md`).

#### 9.1.1 Cổng Phase 7 — bốn lựa chọn của người dùng

Creative Package được trình qua bản xem trước storyboard
kèm tóm tắt tham số (tổng số shot, tổng thời lượng, độ
phân giải gợi ý). Khi trình phải nói rõ hai điều: người
dùng đang xác nhận **nội dung phân cảnh** (thứ tự shot, mô
tả bố cục, cỡ cảnh, vận động, thời lượng, nhịp, ghi chú phụ
đề) — bản xem trước là bản dựng tự động phục vụ duyệt
nhanh, không đại diện chất lượng hình cuối; và **mọi ảnh
tham chiếu đã xác nhận ở đây sẽ đi thẳng vào biên dịch
Phase 7.5 và được nạp cho model video** — xác nhận ở cổng
này là xác nhận cả đầu vào hình của model. Bốn lựa chọn:

- **A — Xác nhận, vào biên dịch.** Khoá storyboard (sau
  khoá là chỉ đọc; muốn sửa phải đi đường D), duyệt dấu
  khoá, sang chọn model và Phase 7.5.
- **B — Sửa chữ/thứ tự tại chỗ (lớp 1).** Người dùng chỉ
  định panel và nội dung sửa. Được sửa: chữ prompt của
  panel, thời lượng, thứ tự panel, `tuning_notes`. **Không
  được sửa ở lớp này**: vận động máy, bảng màu, cấu trúc kể
  chuyện của cảnh — ba thứ đó thuộc lớp 3. Sửa xong xuất
  lại bản xem trước, quay về cổng.
- **C — Sinh lại một hình (lớp 2).** Người dùng chỉ định
  một hoặc nhiều panel; quay về bước sinh ảnh panel của
  Phase 6 chỉ cho các panel đó (nạp lại ảnh tham chiếu và
  đăng ký lại như cũ; ảnh mới ghi đè vai trò ảnh khung đầu
  của panel, ảnh cũ hết hiệu lực). Cảnh báo phải nói: panel
  kề bên có thể lệch phong cách so với panel mới. Sinh lại
  xong xuất lại bản xem trước, quay về cổng.
- **D — Đổi vận động/màu/cấu trúc (lớp 3, quay lui đầy
  đủ).** Người dùng mô tả chiều không hài lòng; Director
  phán đích quay lui (Phase 3 cho màu, Phase 4 cho máy/
  kịch bản, Phase 5, Phase 6) và thực hiện **quay lui giữ
  phần không ảnh hưởng**: chỉ sửa cảnh/panel bị ảnh hưởng,
  không lật đổ toàn bộ; sửa xong chạy xuôi lại qua các
  phase trung gian tới Phase 7 và về cổng.

Không có lựa chọn mặc định theo thời gian trong bản nhà:
người dùng chưa trả lời thì cổng còn mở, không tự coi là
đã chọn A. (Khung gốc có mặc định 30 giây tự qua; nhà bỏ
mặc định này vì cổng Phase 7 gắn với tiền và đầu vào của
model — xem luật cổng tiền ở `SKILL.md`.)

### 9.2 Tiểu quy trình Phase 1 — mổ video tham chiếu từng cảnh

Kích hoạt khi người dùng đưa video tham chiếu (file local
người dùng cung cấp, hoặc video người dùng có quyền dùng)
và muốn học kỹ thuật của nó cho dự án của mình. **Điều
kiện đầu vào duy nhất: chỉ phân tích video người dùng cung
cấp hoặc có quyền cung cấp.** Không có đường vòng nào khác
để lấy video vào quy trình này.

1. **Chuẩn bị.** Kiểm tra codec và dung lượng trước
  (ffprobe — việc cơ học thuộc `ffmpeg-skill`, ở đây chỉ
  giữ kỷ luật): codec AV1 phải chuyển sang H.264 trước khi
  phân tích (lý do đo được ở mục 12.2 của `references/tien-ky-sau-case-video.md`); file lớn thì nén
  xuống 720p, vẫn quá lớn thì 480p. Kiểm tra xong mới phân
  tích, không nộp file mù.
2. **Phân tích hai lượt.** Lượt một — tổng quan: loại
  video, thời lượng, cấu trúc kể chuyện, từng cảnh, màu,
  âm thanh, hiệu ứng. Lượt hai — nhắm mục tiêu: mốc thời
  gian chính xác của chuyển cảnh, màu cụ thể, loại shot
  từng cảnh, chi tiết sẽ thật sự viết vào bảng mổ. Hai
  lượt bắt buộc vì lượt hai thường *sửa* lượt một: mô hình
  phân tích video có thể bịa chi tiết không có trong video
  (hallucination — sinh ra chi tiết tưởng tượng nhưng nói
  như thật); mọi chi tiết định dùng đều phải được đối
  chiếu với frame thật đã trích.
3. **Trích frame và lập bảng mổ.** Trích frame theo từng
  cảnh, lập **bảng mổ** (bảng phân tích từng cảnh — shot
  breakdown sheet) theo đúng các cột của mẫu thẻ case ở
  `references/tien-ky-sau-case-video.md`: mỗi cảnh một hàng, kèm frame minh hoạ. Bảng mổ
  là bản nháp làm việc của agent, **không** ghi vào Project
  State.
4. **Hiệu chuẩn với người dùng.** Trình bảng mổ cho người
  dùng kiểm: hiểu đúng chưa. Người dùng chỉ chỗ sai → sửa
  rồi mới tổng hợp. Bỏ qua bước này là biến lỗi hiểu của
  mô hình thành nền của cả dự án.
5. **Tổng hợp thành tóm tắt kỹ thuật.** Từ bảng mổ rút các
  quy luật xuyên cảnh, quy về sáu nhóm kỹ thuật tương ứng
  sáu vai (kể chuyện / ống kính / màu + không gian cảnh /
  nhân vật nếu có / âm thanh / hiệu ứng) — chỉ giữ tên kỹ
  thuật + tham số then chốt, bỏ chi tiết tầng mổ. Trình
  người dùng xác nhận hướng mượn: kỹ thuật nào lấy, kỹ
  thuật nào bỏ.
6. **Ghi vào dự án.** Tóm tắt đã xác nhận ghi vào Project
  State ở nhóm tham chiếu phân tích (`reference_analysis`),
  kèm dấu vết là nó đến từ mổ video ở Phase 1. Bảng mổ và
  frame giữ lại làm tài liệu làm việc của dự án để các
  phase sau trích frame tham chiếu trực tiếp, không phải
  mổ lại.

**Trung thực bắt buộc khi giao kết quả mổ**: quy trình này
chỉ *suy ra* được prompt tương đương — một prompt có khả
năng sinh ra kết quả giống video tham chiếu — chứ **không
khôi phục được prompt gốc** đã dùng để sinh video đó, và
không ai được trình bày kết quả mổ như thể đó là prompt
gốc. Cùng một video, nhiều prompt khác nhau có thể cho kết
quả gần giống nhau; bảng mổ là bản đồ kỹ thuật, không phải
bản sao của quá trình sản xuất gốc.

### 9.3 Fast-track pipeline — khi nào được nhanh, và cái giá

Fast-track là biến thể tăng tốc của pipeline đầy đủ, không
phải pipeline khác: vẫn qua Director, vẫn ghi Project
State, vẫn giữ hai luật cứng (cổng tiền, giấy phép ảnh).

**Điều kiện kích hoạt** — đủ ít nhất 2 trong 4 điều kiện
sau thì tự động xét fast-track: (1) số cảnh ≤ 2; (2) không
có yêu cầu giữ nhất quán nhân vật; (3) người dùng nói rõ
muốn nhanh/đơn giản; (4) người dùng đã đưa brief đầy đủ
ngay trong yêu cầu.

**Cách gộp.** Ba chặng thay cho tám phase:

- **Chặng A — một bản duy nhất cho nội dung + hình + kịch
  bản quay** (gộp Phase 2+3+4): Writer, Art Director và DP
  sản xuất **song song**, mỗi vai chỉ đọc vision, không chờ
  nhau. Director soát **một lần** trên cả ba đầu ra gộp.
  Xung đột giữa các vai (Writer nói cận cảnh thân mật, DP
  nói toàn cảnh rộng) do Director phân xử tại điểm soát, chọn
  một, không gửi trả vòng vòng. Vòng sửa tối đa **1** — sau
  1 vòng Director phải duyệt.
- **Chặng B — âm thanh + storyboard + lắp gói** (gộp Phase
  5+6+7): Sound Designer chốt hướng âm, VFX ghi chú, lắp
  storyboard với số panel mỗi cảnh giảm còn 1–2, Director
  soát cuối một lần, duyệt là lắp Creative Package.
- Phase 1 giữ nguyên ở đầu (vision vẫn phải chốt), Phase
  7.5 giữ nguyên ở cuối (biên dịch và cổng xác nhận thứ
  hai không gộp được). Phase 3.5 định kiểu **không kích
  hoạt** trong fast-track — mặc định chấp nhận đầu ra mỹ
  thuật đầu tiên, đó là một phần của cái giá tốc độ.

**Đánh đổi phải nói rõ khi đề xuất fast-track**: mất vòng
soát riêng từng phase (lỗi liên vai chỉ lộ ở điểm soát
gộp, sửa đắt hơn); mất định kiểu bằng moodboard (rủi ro
lệch phong cách chỉ thấy khi đã sinh); số panel ít hơn
nghĩa là storyboard thưa hơn; và xuất bản mặc định chỉ ở
dạng gói dữ liệu, các bản xuất trình bày chỉ làm khi người
dùng yêu cầu.

**Hạ cấp về pipeline đầy đủ** — đang chạy fast-track mà
gặp một trong các dấu hiệu sau thì tự động quay về default
ở phase tương ứng, giữ nguyên phần đã làm trong Project
State và ghi dấu đã chuyển tuyến: điểm soát chặng A có hơn
3 điểm phải sửa (độ phức tạp sáng tạo vượt sức fast-track);
người dùng yêu cầu sửa quá 1 vòng sau soát chặng A; hoặc
người dùng bổ sung nhu cầu giữa chừng (thêm nhân vật, thêm
cảnh). Hạ cấp không phải thất bại — cố chạy nhanh một dự án
đã hoá phức tạp mới là thất bại.
## 10. Scene template — giải phẫu chung

Scene template (mẫu theo thể loại cảnh) là bộ thông số
mặc định của một *loại* dự án: nó trả lời trước những câu
hỏi mà mọi dự án cùng loại đều gặp, để các vai không phải
quyết lại từ đầu. Khi `project.scene_type` được chốt ở
Phase 1, template tương ứng được nạp kèm các vai theo bảng
ở cuối mục này.

Một scene template đầy đủ gồm bảy khối:

1. **Đặc trưng thể loại**: không gian, thời lượng điển
  hình, mục tiêu cốt lõi (thể loại này cuối cùng phải đạt
  cái gì — không phải "kể xong chuyện"), và tỉ lệ tải thông
  tin (hình / thoại / chữ-giao diện gánh bao nhiêu phần
  trăm).
2. **Tham số khác biệt**: 4–5 tham số mà thể loại này xử
  lý *khác hẳn* các thể loại còn lại, viết dạng "ở đây thì
  thế này, ở thể loại kia thì thế khác".
3. **Các lĩnh vực chuyên biệt**: 2–4 quyết định kỹ thuật
  cốt lõi chỉ thể loại này mới có (trình bày ở các file
  `tien-ky-sau-template-*.md`).
4. **Thông số vai theo thể loại**: bốn bảng con — chiến
  lược ánh sáng (cho DP, Phase 4), đường cong cảm xúc (cho
  Writer, Phase 2), mật độ âm thanh (cho Sound Designer,
  Phase 5), chiến lược hình ảnh (cho Art Director, Phase
  3: bố cục không gian, chiến lược chiều sâu, loại đạo cụ
  cốt lõi, chiến lược màu, hướng chất liệu, thứ tự trọng
  tâm thị giác, cảm xúc của chính không gian).
5. **Mẫu prompt sinh ảnh** của thể loại, kèm một ví dụ đầy
  đủ dùng được ngay.
6. **Cạm bẫy thực chiến** của thể loại: tối thiểu 3, mỗi
  cái là một lỗi cụ thể kèm cách tránh cụ thể — cấm viết
  kiểu "chú ý chất lượng".
7. **Thứ tự ưu tiên kích hoạt vai**: vai nào quan trọng
  nhất trong thể loại này, ghi kèm việc cụ thể của vai đó.

Luật viết template (khi nhà tự tạo thể loại mới, xem
`references/tien-ky-sau-template-moi.md`): đặc trưng phải đo được ("độ kiểm soát ánh sáng
100%" mạnh hơn "ánh sáng rất tốt" cả trăm lần); mọi tham
số cho khoảng số cụ thể (nhiệt màu bằng K, tương phản bằng
tỉ lệ, thời lượng bằng giây); thứ tự vai xếp theo tầm quan
trọng thật, không viết "tất cả đều quan trọng"; cạm bẫy
phải đến từ lần làm thật đã vấp, không bịa cho đủ số.
