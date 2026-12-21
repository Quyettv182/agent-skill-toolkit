# Lập case từ video — chi tiết

> Nguồn: LuoJiangYong/muse-video-skill (MIT), thích nghi 2026-12-02. Quy trình đầy đủ lập case từ video; kỷ luật cốt lõi ở `references/tien-ky-sau.md`.

## 12. Lập case từ video — quy trình hợp lệ

Ngoài đường vào ở Phase 1 (mục 9.2 ở `references/tien-ky-sau-pipeline.md`, mổ video phục vụ một
dự án cụ thể), video tham chiếu còn được lập thành **case**
(hồ sơ nghiên cứu một tác phẩm) để nuôi thư viện học của
nhà. Cơ chế tích lũy — mỗi lần thử, đạt hay hỏng, đều
thành một thẻ case; thư viện case là tài sản tích lũy theo
thời gian — đã chốt ở `references/triet-ly-van-hanh.md`.
Mục này giữ quy trình *lập* case đầy đủ từ một video, và
các cạm bẫy kỹ thuật đã đo được của nó.

**Điều kiện đầu vào, nói một lần và áp tuyệt đối: chỉ
phân tích video người dùng cung cấp hoặc có quyền cung
cấp.** Video nằm sau tường đăng nhập/trả phí, hoặc không
lấy được bằng đường hợp lệ, thì đường vào duy nhất là
người dùng tự cung cấp file. Sau 2 lần thử lấy video bằng
đường hợp lệ mà không được (nền tảng lưu trữ doanh nghiệp
khoá xác thực là trường hợp đã gặp thật), dừng, báo rõ
chỗ tắc và xin người dùng nguồn thay thế (file local hoặc
nguồn khác họ có quyền) — không đốt thêm lượt thử vào các
đường vòng.

### 12.1 Quy trình năm bước

1. **Chuẩn bị file.** Kiểm codec và dung lượng trước mọi
  phân tích (kỷ luật ở 12.2). File chưa đạt điều kiện kỹ
  thuật thì tiền xử lý trước, không nộp mù cho bước phân
  tích.
2. **Phân tích hai lượt.** Lượt tổng quan (loại, thời
  lượng, cấu trúc, từng cảnh, màu, âm, hiệu ứng) rồi lượt
  nhắm mục tiêu vào đúng chi tiết định viết vào case.
  Đối chiếu hai lượt với nhau trước khi viết: lượt hai
  sửa lượt một là chuyện thường, và mọi chi tiết vào case
  phải đối chiếu được với frame thật.
3. **Trích frame.** Trích frame theo cảnh làm bằng chứng
  kèm case — case nói "màu cam bụi chiếm nửa trên khung"
  thì phải có frame cho thấy đúng điều đó.
4. **Viết thẻ case / hồ sơ case.** Theo mẫu thẻ ở
  `triet-ly-van-hanh.md` cho thẻ gọn; khi lập hồ sơ case
  đầy đủ cho thư viện thì theo chuẩn ở 12.3.
5. **Đăng ký vào thư viện.** Case mới ghi vào sổ case của
  nhà kèm các kỹ thuật rút được, để Phase 1 của các dự án
  sau tra cứu (mục 9.1 ở `references/tien-ky-sau-pipeline.md`, bước nạp case tham chiếu).

### 12.2 Cạm bẫy codec và dung lượng — số đã đo được

Đây là phần kinh nghiệm trả giá thật của quy trình gốc,
giữ nguyên các ngưỡng vì chúng là số đo, không phải ý
kiến:

- **Codec AV1 là bẫy lớn nhất.** File mã hoá AV1 (codec
  nén video thế hệ mới) gây hai lỗi khác nhau ở bước phân
  tích bằng mô hình: lỗi 413 (payload — gói dữ liệu gửi đi
  — quá lớn) vì dữ liệu AV1 phình to bất thường khi mã hoá
  truyền đi (một file AV1 15,7 MB đã lỗi 413 trong khi file
  H.264 30,2 MB vẫn qua), và lỗi 400 (lỗi giải mã ở tầng
  tiếp nhận) kể cả với file AV1 nhỏ 6–8 MB. Cả hai đều
  **không phải giới hạn của mô hình** — cùng mô hình xử lý
  H.264 bình thường. Kết luận vận hành: **kiểm codec trước
  tiên; hễ là AV1 thì chuyển sang H.264 trước bất kỳ lần
  thử phân tích nào** (chuyển mã ở 720p, CRF 26 — CRF là
  thang chất lượng nén, số càng cao file càng nhỏ).
- **Cây quyết định chuẩn bị file**: codec AV1 → chuyển
  H.264 rồi mới xét dung lượng. Codec H.264/HEVC → dưới 30
  MB thử trực tiếp; 30–50 MB nén xuống 720p/CRF 26; trên
  50 MB nén xuống 480p/CRF 30. Chiến lược hai tầng: bắt
  đầu ở 720p/CRF 26, gặp 413 thì lùi về 480p/CRF 30 —
  đừng ngạc nhiên khi file "dưới ngưỡng" trên giấy vẫn lỗi
  413, vì phần phình khi truyền đi (khoảng +33% với H.264,
  hơn nữa với AV1) cộng chi phí giao thức có thể đẩy qua
  ngưỡng thật. Video dài trên 60 giây: giảm độ phân giải
  đồng thời tăng CRF (ví dụ 90 giây 1440p phải đi đường
  480p/CRF 30; 30 giây 1080p thường qua ở 720p/CRF 26).
  Việc chuyển mã và trích frame là việc cơ học của
  `ffmpeg-skill`; mục này chỉ giữ ngưỡng quyết định.
- **Phân tích chỉ bằng frame thì mù ba thứ**: lời kể/giọng
  đọc (hoàn toàn vô hình trong frame — một video có trọn
  bản đọc mà frame không hề cho biết), phong cách nhạc
  (chỉ đoán được từ mô tả đi kèm), và chữ phủ trên hình
  (thấy một phần trong frame nhưng mất thời điểm, chuyển
  động và thứ tự xuất hiện); hiệu ứng âm thanh thì vô hình
  hoàn toàn. Đã có case thật viết sai vì lỗi này: kết luận
  "không lời kể, kể chuyện thuần hình" cho một video thực
  ra có bản đọc đầy đủ, và bỏ sót khoảng 40% số cảnh. Hệ
  quả vận hành: buộc phải phân tích chỉ bằng frame thì
  phải bổ sung bằng dữ kiện đi kèm video (phần mô tả
  thường ghi người đọc và nhạc), và **gắn cờ "chưa rà soát
  bằng phân tích đầy đủ" vào case** để lượt sau rà lại —
  không để kết luận rút từ frame đứng như kết luận cuối.
- **Hallucination khi phân tích video**: mô hình phân tích
  có thể bịa chi tiết nghe/thấy không có thật (tiếng động
  không tồn tại, lệch màu nhẹ bị bỏ qua). Phòng bằng kỷ
  luật hai lượt ở 12.1 cộng đối chiếu frame: chi tiết nào
  không chỉ được frame hoặc lượt nhắm mục tiêu xác nhận
  thì không vào case.

### 12.3 Chọn ứng viên case và chuẩn một hồ sơ case

Không phải video nào cũng đáng lập hồ sơ đầy đủ. Phân
loại theo thời lượng trước: từ 3 phút trở lên là lý tưởng
(đủ chất liệu cho hồ sơ sâu, nhiều kỹ thuật, đủ năm chiều
vai); 1:30–2:59 làm được với phân tích kỹ hai lượt; 1:00–
1:29 là thử thách (phải cộng nghiên cứu bối cảnh sản xuất
mới đủ sâu); dưới 1 phút đơn lẻ thì bỏ qua — **trừ khi**
ghép hai video ngắn cùng thương hiệu/cùng công thức thành
một case so sánh đôi. Theo thể loại nội dung: phim giới
thiệu sản phẩm, phim chi tiết sản phẩm (cận chất liệu,
render 3D), quảng cáo giá trị thương hiệu và bản dựng
điểm nhấn sự kiện đều lập được (hai loại sau phải dịch
khung trọng số sang kể chuyện/cảm xúc hoặc mật độ thông
tin); quảng cáo một tính năng đơn lẻ chỉ lập khi hình đủ
giàu; phim thương hiệu dạng kể chuyện dài là một họ khác,
xếp riêng hàng chờ thay vì ép vào cùng khung.

Chuẩn của một hồ sơ case đầy đủ trong thư viện gốc, giữ
làm chuẩn đích khi nhà lập hồ sơ (không áp cho thẻ case
gọn của từng lần thử): đủ năm chiều vai (Writer / DP / Art
Director / VFX / Sound Designer đều có mục riêng); ít
nhất 12 kỹ thuật phân biệt được (không tính trùng lặp khi
gộp vào sổ); bảng màu/mỹ thuật có mã hex; có mục "áp dụng
thế nào" ghi rõ hợp nhất với loại dự án nào, không hợp với
loại nào, và thứ tự ưu tiên trích dẫn; case quảng cáo/
thương mại phải có thêm mục chiến lược sáng tạo. Hồ sơ
không đạt chuẩn thì giữ ở dạng thẻ case, không nâng cấp
danh hiệu.
