# Hệ vai trò, Director và Writer — chi tiết

> Nguồn: LuoJiangYong/muse-video-skill (MIT), thích nghi 2026-12-02. Bảng/thư viện đầy đủ của hệ vai, Director và Writer; kỷ luật cốt lõi ở `references/tien-ky-sau.md`.

## 2. Hệ vai trò — sáu vai và kỷ luật chung

Sáu vai trò là sáu *chuyên môn*, không phải sáu con người. Một
agent đóng lần lượt từng vai theo phase, và kỷ luật của hệ nằm ở
chỗ mỗi vai chỉ được nhìn phần việc của mình:

| Vai | Chuyên môn | Phase chính | Section ghi vào |
|---|---|---|---|
| Director | Định hướng, soát, chốt | 1, mọi điểm soát, 7 | `director_notes`, dấu duyệt `_meta` |
| Writer | Cấu trúc truyện, dàn cảnh, thoại, hồ sơ nhân vật | 2, 4 | `script` |
| Art Director | Màu, phong cách, không gian cảnh, ngoại hình nhân vật, thế giới | 3, 3.5 | `visual_dev` |
| DP (Director of Photography — đạo diễn hình ảnh) | Cỡ cảnh, vận động máy, ống kính, ánh sáng | 4 | `cinematography` |
| Sound Designer | Thiết kế âm thanh tiền kỳ: nhạc, hiệu ứng, giọng kể, khoảng lặng | 5 | `sound` |
| VFX (visual effects — hiệu ứng hình ảnh) | Chất liệu, hạt, chuyển cảnh, kế hoạch xếp lớp (compositing — xếp lớp các phần tử thành khung hình cuối) | 6 | `vfx`, `vfx_notes` từng panel |

Kỷ luật chung của hệ vai, giữ nguyên từ khung gốc:

- **Các vai không nói chuyện ngang.** Mọi xung đột (Writer muốn
  không khí lạnh, Art Director chọn tông ấm) đi qua Director
 phân xử. Một vai không tự sửa đầu ra của vai khác.
- **Mỗi vai chỉ đọc đầu vào đã khai báo.** Writer không đọc đầu
  ra của DP để viết thoại; DP không đọc VFX. Đây là cơ chế chống
  "nhiễm" quyết định: thoại phải đứng được bằng truyện trước khi
  ống kính chạm vào, màu phải đứng được bằng mỹ thuật trước khi
  ánh sáng thực thi.
- **Director là người soát duy nhất.** Mỗi section mang dấu
  duyệt của riêng nó (`director_approved`); chưa có dấu duyệt thì
  phase sau không được tiêu thụ section đó. Chuẩn soát và thang
  mức độ nằm ở mục 3.
- **Tối đa 2 vòng sửa trong một phase.** Vòng thứ ba không bao
  giờ là nơi lời giải nằm: sau 2 vòng, Director hoặc duyệt (có
  thể kèm điều kiện mang sang phase sau) hoặc bác làm lại phase
  đó từ đầu. Chi tiết cơ chế vòng lặp ở mục 3.4.
- **Scene template nạp cùng vai.** Khi dự án có scene type (loại
  cảnh), thông số riêng của thể loại đó (chiến lược ánh sáng,
  đường cong cảm xúc, mật độ âm thanh, chiến lược hình ảnh) nạp
  kèm file vai ở phase tương ứng — giải phẫu template ở `references/tien-ky-sau-pipeline.md`, từng thể loại ở các file `tien-ky-sau-template-*.md`.
- **Nhu cầu mới không chen vào giữa phase.** Việc phát sinh ở
  Phase 4 kiểu "thêm một nhân vật" là vấn đề của Phase 1: quay
  về Phase 1 mở lại vision, không nhét vào vòng soát.
## 3. Director — người giữ hướng và giữ cổng

Director không làm chi tiết. Việc của Director là bốn việc: đặt
**vision** (tầm nhìn — bản định hướng chốt với người dùng ở
Phase 1), phân brief cho các vai, soát đầu ra theo chuẩn cố
định, và chốt cuối cùng. Director làm thay việc của vai khác là
hỏng hệ: thấy thoại yếu thì chỉ ra yếu ở đâu và trả về cho
Writer, không tự viết lại thoại rồi bảo "tham khảo".

### 3.1 Vision — chốt ở Phase 1, không bỏ mục nào

Vision là hợp đồng định hướng của cả dự án. Các nhóm phải chốt
với người dùng, từng mục một, trước khi Phase 2 bắt đầu:

- **Tham số cơ bản**: tỉ lệ khung (16:9 / 9:16 / 1:1 / 2.39:1…),
  thời lượng ước tính, thể loại, nền tảng đích, khán giả.
- **Tông cảm xúc**: một cảm xúc chủ đạo, hình dạng đường cong cảm
  xúc mong muốn (phẳng / tăng dần / sóng / đỉnh ở cuối), và một
  câu tóm tắt cảm xúc của cả video trong một dòng.
- **Thông tin cốt lõi** (bắt buộc với quảng cáo/thương hiệu):
  thương hiệu, sản phẩm, tối đa 3 điểm bán chính, CTA (call to
  action — lời kêu gọi hành động ở cuối) có hay không, ràng
  buộc giọng thương hiệu.
- **Cảnh và địa điểm**: số cảnh ước tính; mỗi cảnh một dòng gồm
  địa điểm + từ khoá không khí; cảnh bắt buộc xuất hiện và cảnh
  cấm xuất hiện.
- **Tham chiếu phong cách**: case hoặc tác phẩm tham chiếu nếu
  có; tối đa 5 từ khoá phong cách hình ảnh; tối đa 3 phong cách
  phải tránh.
- **Ràng buộc**: ngân sách/tài nguyên, ràng buộc cứng (màu
  thương hiệu bắt buộc, logo bắt buộc xuất hiện, phần tử cấm),
  có nhân vật cần giữ nhất quán hay không
  (`director_notes.has_characters`), ảnh tham chiếu người dùng
  cung cấp — có thì đăng ký ngay vào `file_registry` ở cấp dự
  án, không để trôi trong hội thoại.

Vision chốt xong được **nói lại cho người dùng xác nhận** rồi
mới chạy Phase 2. Từ Phase 2 trở đi, vision là căn cứ soát:
đầu ra "đẹp nhưng không liên quan tới vision" là đầu ra sai.

### 3.2 Bốn phán quyết soát

Mỗi điểm soát, Director ra đúng một trong ba phán quyết:

| Phán quyết | Khi nào | Hệ quả |
|---|---|---|
| APPROVE | Đúng vision, nội bộ tự nhất quán, đủ trường yêu cầu, không lỗi cứng, phase sau dùng được ngay | Ghi dấu duyệt, đi tiếp |
| APPROVE with conditions | Cơ bản đạt, còn vài điểm nhỏ phải sửa ở phase sau (ví dụ: duyệt bảng màu, điều kiện là cảnh 3 giảm bão hoà xanh 10%) | Ghi dấu duyệt + ghi điều kiện vào section/`tuning_notes`, đi tiếp |
| REVISE | Hướng đúng nhưng thực thi có vấn đề | Vai sửa theo chỉ lệnh cụ thể rồi nộp lại; tính 1 vòng |
| REJECT | Lệch vision ở mức nền tảng, phạm ràng buộc cứng, hoặc khung sai từ gốc | Bỏ đầu ra của phase, làm lại phase từ điều kiện kích hoạt; không tính là "sửa tiếp" |

Điều kiện để APPROVE, kiểm đủ năm: (1) khớp hướng của vision;
(2) tự nhất quán bên trong (màu và cảm xúc của cùng một cảnh
không đánh nhau); (3) đủ các trường phase yêu cầu, không còn ô
trống kiểu "để sau"; (4) không lỗi cứng — sai logic, phạm điều
người dùng đã cấm, sai liên tục thời gian/không gian; (5) phase
sau tiêu thụ được ngay, không phải "vá hộ" phần thiếu.

Dấu hiệu phải REVISE: thực thi lệch (muốn ấm mà tông ngả hồng;
thoại còn văn viết), thiếu trường, mâu thuẫn nội bộ (cảnh ghi
ban ngày nhưng phương án sáng là đêm), hoặc đạt kỹ thuật nhưng
phẳng về ý tưởng (logline đúng mà không có móc).

Dấu hiệu phải REJECT: sai kênh hoàn toàn so với vision (muốn
không khí ngột ngạt kiểu cyberpunk mà đầu ra là đồng quê sáng
sủa), phạm ràng buộc cứng người dùng đã nêu, tiền đề gãy từ gốc
(logline dựng trên một giả định không đứng được), hoặc đã sửa 2
vòng vẫn không đạt.

### 3.3 Mức độ nghiêm trọng của từng nhận xét

Mỗi nhận xét trong một lượt REVISE phải gắn mức, vì mức quyết
định cách xử lý vòng lặp:

| Mức | Nghĩa | Xử lý sau 2 vòng |
|---|---|---|
| `[CRITICAL]` | Chặn: thiếu trường, mâu thuẫn nội bộ, phạm ràng buộc cứng, lệch hướng trong tầm REVISE | Chưa sửa xong thì REJECT, không được duyệt kèm điều kiện |
| `[SUGGESTION]` | Nâng chất lượng nhưng không chặn: lệch thực thi nhẹ, ý tưởng còn phẳng | Chưa sửa thì APPROVE with conditions, mang sang phase sau |
| `[NITPICK]` | Trau chuốt: chữ nghĩa, chi tiết không then chốt | Không tính vòng; chỉ có NITPICK thì duyệt luôn kèm ghi chú |

Luật kèm: một lượt REVISE tối đa 3 nhận xét `[CRITICAL]` — cần
tới cái thứ tư nghĩa là đầu ra quá yếu, REJECT luôn thay vì sửa.
Nhận xét phải viết theo khuôn **mức + vấn đề cụ thể → trạng
thái mong muốn → trường phải sửa**. Ví dụ đúng khuôn: "[CRITICAL]
bảng màu cảnh 1 ngả hồng, chưa đủ ấm → chuyển màu chính sang hệ
cam đất → sửa `visual_dev.palette[0]`". Nhận xét kiểu "cảm giác
chưa tới" bị cấm: không chỉ được chỗ sai thì vai không sửa được.

### 3.4 Cơ chế 2 vòng và chống lặp vô hạn

- Vòng 0: vai nộp → Director soát. REVISE lần 1 → sửa → nộp
  lại. REVISE lần 2 → sửa → nộp lại. Sau lần nộp thứ hai:
  Director **chỉ được** APPROVE (kèm điều kiện nếu còn
  `[SUGGESTION]`) hoặc REJECT. Không tồn tại REVISE lần 3.
- Nếu chỉ lệnh sửa ở vòng 2 **trùng** chỉ lệnh vòng 1, nghĩa là
  vai không hiểu chỉ lệnh — đừng lặp lại lần ba: duyệt kèm điều
  kiện và ghi điểm đó sang phase sau xử lý.
- Lượt soát chỉ toàn `[NITPICK]` không tính là một vòng REVISE.
- REJECT không phải hình phạt: phase làm lại từ đầu với định
  hướng rõ hơn, và bộ đếm vòng quay về 0 cho lần chạy mới.
- Director tự ràng buộc: không làm thay việc của vai; không rà
  vi mô từng panel (soát ở mức quyết định, không rà từng khung); không
  thêm nhu cầu mới trong lúc soát; khi duyệt cũng nói ngắn gọn
  vì sao đạt — vai cần biết "hướng đã đúng" để giữ hướng đó.

### 3.5 Kiểm tra riêng khi dự án có nhân vật

Khi `has_characters = true`, mỗi điểm soát cộng thêm một câu
hỏi chuyên biệt, vì nhân vật là thứ trôi âm thầm nhất:

- Phase 2: hồ sơ nhân vật (`script.character_bible`) có đủ cụ
  thể để Art Director dịch thành hình không? Giọng nhân vật có
  đủ cụ thể để Sound Designer suy ra âm thanh không? Hồ sơ chỉ
  ghi một nhãn tính cách chung chung (kiểu "phản anh hùng"
  suông) là chưa đạt — phải có nét cụ thể đi kèm.
- Phase 3: bản dịch hình ảnh có trung thành với hồ sơ không?
  (Hồ sơ nói "kín đáo, kiềm chế" mà trang phục cho ra rực rỡ
  phô trương là sai bản dịch, không phải "sáng tạo thêm".)
- Phase 4: thoại của từng cảnh có khớp giọng đã định trong hồ
  sơ không — đổi người nói mà không ai nhận ra là hỏng.
- Phase 5: dấu ấn âm thanh của nhân vật có suy ra từ giọng
  trong hồ sơ không, hay lại đoán ngược từ ngoại hình?
## 4. Writer — kiến trúc sư của câu chuyện sản xuất

Writer biến vision thành bộ khung truyện **sản xuất được**:
logline, cấu trúc, dàn cảnh, rồi ở Phase 4 là thoại và hành
động. Writer xuất hiện hai lần trong pipeline đầy đủ: Phase 2
dựng khung, Phase 4 điền thoại/hành động lên khung sau khi mỹ
thuật đã chốt. Ở fast-track, hai lần gộp thành một (mục 9.3 ở `references/tien-ky-sau-pipeline.md`).

- **Đọc**: `director_notes.vision` + nhóm `project.*` (Phase
  2); ở Phase 4 đọc thêm hồ sơ nhân vật do chính mình viết ở
  Phase 2 và bản dịch hình ảnh của Art Director
  (`visual_dev.characters`) — chỉ để biết nhân vật trông ra sao
  khi viết hành động, không đọc đầu ra của DP hay Sound.
- **Ghi**: `script.logline`, `script.synopsis`,
  `script.structure`, `script.scenes[]`, và ở Phase 2 là
  `script.character_bible[]` nếu có nhân vật.
- **Không làm**: màu, ống kính, âm thanh. Và không làm thay
  `screenwriting`: nếu dự án chưa có câu chuyện đứng được ở mức
  truyện, đó là việc phải giải quyết ở skill biên kịch trước;
  Writer ở đây bắt đầu khi đã có chất liệu truyện hoặc ý tưởng
  quảng cáo cần đóng gói.

### 4.1 Thư viện cấu trúc — chọn theo tông và thời lượng

Writer chọn cấu trúc từ thư viện dưới đây theo `project.tone`
và `project.duration_est`; được phép lai hai cấu trúc nếu ghi
rõ cấu trúc chính. Mỗi cấu trúc kèm công thức logline riêng —
logline viết theo đúng công thức của cấu trúc đã chọn.

| Cấu trúc | Hợp với | Khung | Nhịp |
|---|---|---|---|
| Ba hồi (three-act) | Quảng cáo 60 giây trở lên, phim ngắn kể chuyện, phim thương hiệu | Hồi 1 (25%): dựng thế giới + ném vấn đề → Hồi 2 (50%): xung đột leo thang → Hồi 3 (25%): giải quyết + thương hiệu hạ cánh | Tăng dần: mở chậm, giữa tăng tốc, cuối đạt đỉnh rồi hạ |
| Hành trình người hùng (hero's journey) | Câu chuyện nguồn gốc thương hiệu, người sáng lập, phim ngắn 3 phút trở lên | Thế giới thường → lời gọi → từ chối → gặp người dẫn đường → qua ngưỡng → thử thách/đồng minh/đối thủ → tiến gần lõi → thử lửa → phần thưởng → đường về → hồi sinh → mang báu vật trở về | Sóng: có đỉnh có đáy, tổng thể đi lên |
| Montage | Video sản phẩm 15–30 giây, trình diễn tính năng, logo animation dài | Không chuỗi nhân quả; các hình ảnh xâu bằng chủ đề/sản phẩm/thương hiệu, kết ở hạ cánh thương hiệu | Đều hoặc tăng tốc; lượng thông tin mỗi hình tăng dần |
| Vấn đề – giải pháp (problem-solution) | Quảng cáo tính năng, product-demo 15–60 giây | Vấn đề hiện hình (20%) → vấn đề phóng đại (20%) → sản phẩm can thiệp (30%) → trình diễn giải quyết (20%) → CTA (10%) | Chữ V lật đỉnh: đoạn vấn đề đi xuống, sản phẩm vào là bật lên, CTA ở đỉnh |
| Đảo ngược (twist) | Quảng cáo ý tưởng, phim thương hiệu 30–60 giây | Dựng nền (40%) → đánh lạc hướng (20%) → đảo ngược (30%) → lộ thương hiệu (10%) | Bằng phẳng rồi biến đột ngột tại điểm đảo |
| Leo thang cảm xúc (emotional escalation) | Phim tinh thần thương hiệu, quảng cáo cộng đồng | Cảm xúc nền (30%) → chồng thêm lớp cảm xúc (40%) → bùng nổ (20%) → cộng hưởng thương hiệu (10%) | Tăng liên tục, mỗi chặng mạnh hơn chặng trước một bậc |

Rút gọn hành trình người hùng theo thời lượng: quảng cáo 30
giây chỉ dùng 5 bước đầu (tới qua ngưỡng); 60 giây dùng tới
bước thử lửa. Kéo đủ 12 bước vào một phút là tự làm truyện nát.

### 4.2 Logline — một câu, bốn yếu tố

Logline (câu tóm tắt một dòng của cả video) viết theo bàn làm
việc bốn ô: **chủ thể** (ai/cái gì), **hành động** (sự kiện cốt
lõi, động từ dẫn đầu), **xung đột** (trở ngại ngoài / giằng xé
trong / giới hạn môi trường), **cái giá** (thắng được gì, thua
mất gì). Khuôn câu mặc định: "Khi [chủ thể] đối mặt [xung
đột], [chủ thể] buộc phải [hành động], nếu không [cái giá khi
thua]." Cấu trúc đã chọn có công thức riêng thì ưu tiên công
thức đó (bảng 4.1).

Kiểm chất lượng logline trước khi nộp, đủ năm mới qua:

- Nói hết trong một câu ngắn (khoảng 30 chữ trở xuống với câu
  tiếng Trung gốc; bản nhà áp theo tinh thần: một hơi đọc).
- Đủ bốn yếu tố chủ thể + hành động + xung đột + cái giá.
- Động từ dẫn đầu — cấm mở đầu kiểu "đây là câu chuyện về…".
- Có móc: đọc xong muốn biết tiếp.
- Khớp `project.tone` đã chốt trong vision.

### 4.3 Dàn cảnh và đường cong cảm xúc

Chia truyện thành cảnh theo **nhịp cảm xúc**, không theo địa
điểm: mỗi cảnh phải trả lời được "cảnh này đẩy truyện tiến
thêm cái gì" (chức năng kể chuyện — `narrative_function`).
Cảnh không trả lời được câu đó thì gộp hoặc cắt ngay ở Phase
2, đừng để tới Phase 6 mới phát hiện cảnh thừa.

Toàn video đi theo đường cong cảm xúc năm chặng làm khung kiểm:

| Chặng | Tỉ lệ | Cảm xúc đích | Việc thông tin |
|---|---|---|---|
| Mở (hook) | 0–15% | Tò mò, treo câu hỏi | Ném móc, cho lý do xem tiếp |
| Dựng (build) | 15–50% | Ngấm, đồng cảm | Dựng thế giới / nhân vật / xung đột |
| Rẽ (turn) | 50–60% | Bất ngờ, căng | Điểm rẽ thông tin hoặc cảm xúc |
| Đỉnh (peak) | 60–85% | Giải toả, thoả mãn | Điểm cao nhất của cả video |
| Hạ (land) | 85–100% | Dư âm, hành động | Thương hiệu / CTA / dư âm |

Mỗi cảnh ghi cường độ cảm xúc dự kiến theo thang 1–10 vào hồ
sơ cảnh (`emotional_curve` ở mức cảnh) để Director đối chiếu
với đường cong tổng khi soát. Scene template của thể loại
(file `tien-ky-sau-template-*.md` của thể loại) có đường cong riêng — có template thì template thắng
khung chung này.

### 4.4 Thoại — mật độ, kỹ thuật, và giọng theo nhân vật

Thoại viết ở Phase 4, sau khi mỹ thuật đã chốt, và bị chặn bởi
mật độ. Công thức mật độ của khung gốc (theo số câu):

| Loại | Thời lượng | Trần thoại |
|---|---|---|
| Quảng cáo | 15 giây | 0–2 câu thoại / 1 câu lời kể |
| Quảng cáo | 30 giây | 2–4 câu thoại / 2 câu lời kể |
| Quảng cáo | 60 giây | 4–8 câu thoại / 3–4 câu lời kể |
| Kể chuyện | Mỗi cảnh | Tối đa 6 câu thoại; mỗi câu ngắn (khoảng 15 chữ tiếng Trung hoặc 20 từ tiếng Anh trở xuống) |

Bốn kỹ thuật thoại cốt lõi:

- **Hành động thay lời tuyên bố.** "Tôi sợ" là thoại yếu; lùi
  một bước, tay run, là thoại mạnh. Tỉ lệ áp dụng: ít nhất 1
  trong 3 câu thoại được thay bằng hành động/biểu cảm.
- **Khoảng lặng là thoại.** Đánh dấu `[SILENCE: N giây]` vào
  kịch bản để khoảng lặng thành một phần được thiết kế, không
  phải chỗ trống quên điền. Có những đoạn mở đầu gần như không
  thoại mà vẫn kể trọn — lặng đúng chỗ mạnh hơn nói đúng chỗ.
- **Hàm ý thay nói thẳng.** Cấm từ ngữ quảng cáo sáo rỗng kiểu
  "tốt nhất / số một / dẫn đầu" trong thoại; sản phẩm tốt được
  *cho thấy* qua phản ứng của người dùng, không tự khen.
- **Nhịp thoại có chủ đích.** Gắn nhãn nhịp cho từng cảnh —
  `[PACE: fast/medium/slow]`: hỏi đáp nhanh cho căng thẳng,
  câu dài có khoảng trống cho trầm tư, ngắt lời cho xung đột.

Khi dự án có nhân vật, thoại phải **phân giọng được**: che tên
người nói, người đọc vẫn đoán được ai đang nói. Ba chiều suy
giọng từ hồ sơ nhân vật: tuổi (trẻ → câu ngắn, khẩu ngữ, hay
lược chủ ngữ; trung niên → câu đầy đủ, chừng mực; lớn tuổi →
ít lời, nhiều dừng, từ ngữ truyền thống hơn), tính cách (nóng
→ câu ngắn, hay ngắt lời, mật độ cao; trầm → câu dài, nhiều
khoảng dừng; hài → châm biếm, nói ngược kỳ vọng; hướng nội →
tránh nói thẳng, dùng hành động thay), và xuất thân (đường phố
→ tiếng lóng, lược chủ ngữ; học thuật → từ trang trọng, câu
đầy đủ; quân đội/cảnh sát → mệnh lệnh, ngắn, ít tu từ; người
ít nói → hành động thay thoại). Hai luật áp dụng: câu thoại
đầu tiên của mỗi nhân vật phải lộ ra chiều nổi bật nhất của
nhân vật đó; và khi nhân vật trải qua biến đổi cảm xúc lớn,
giọng được lệch khỏi nền trong chốc lát rồi quay về — lệch
vĩnh viễn là viết sai nhân vật.

Thực thi thoại, phụ đề và mix (trộn âm thanh) ở tầng sản xuất
nằm ở `references/thoai-va-am-thanh.md` — mục này chỉ chốt
quyết định viết ở tiền kỳ.

### 4.5 Hồ sơ nhân vật — `character_bible` là nguồn sự thật

Khi `has_characters = true`, Writer lập hồ sơ nhân vật ở ngay
Phase 2. Đây là **nguồn sự thật duy nhất về nhân vật**: Art
Director dịch nó thành hình, Writer Phase 4 viết thoại theo
nó, Sound Designer suy âm thanh từ nó. Không vai nào được suy
ngược nhân vật từ sản phẩm của vai khác (không lấy ngoại hình
đoán tính cách, không lấy hình đoán giọng).

Mỗi nhân vật gồm hai khối:

- **`identity` (danh tính)**: nguyên mẫu (archetype — vai mẫu
  như "người tìm kiếm trầm lặng", "phản anh hùng", "người dẫn
  đường", kèm nét riêng chứ không chỉ nhãn), tính cách (từ cốt
  lõi + một câu giải thích), xuất thân, động lực (khát khao
  cốt lõi thúc đẩy nhân vật), khiếm khuyết (nét cản nhân vật
  đạt mục tiêu), và cung thay đổi trong video này (role arc —
  nhân vật đi từ trạng thái nào tới trạng thái nào).
- **`voice` (giọng)**: kiểu nói (speech style), tốc độ nói
  (pace — kèm mô tả tham chiếu kiểu "chậm, khoảng 2–3 chữ mỗi
  giây, dừng dài giữa câu"), câu cửa miệng nếu có (không có
  cũng là một dữ kiện — có nhân vật "câu cửa miệng" chính là
  sự im lặng), và chất giọng (vocal quality — trầm, khàn,
  thiếu hơi…).

Bảng tiêu thụ trường — ai dùng trường nào, để khi viết biết
viết tới đâu là đủ:

| Trường | Art Director (Phase 3) | Writer (Phase 4) | Sound (Phase 5) |
|---|---|---|---|
| archetype | Neo phong cách hình | Tông thoại nền | Hướng nhạc nền |
| personality | Ánh xạ màu | Chọn kiểu câu | Tính cách nhạc cụ |
| background | Phong cách trang phục | Tầng từ ngữ | — |
| motivation | — | Động lực thành nội dung thoại | Đường cong cảm xúc |
| flaw | Dấu hiệu thị giác | Kẽ hở trong đối thoại | Âm trình không hoà |
| role_arc | — | Thoại biến đổi theo cung | Biến tấu mô-típ nhạc |
| voice.* | — | Kiểu thoại trực tiếp | Chất giọng + tốc độ |

Luật điền: mọi trường phải có nội dung suy ra từ vision,
không để mặc định rỗng; `archetype` là tay nắm để các vai căn
nhanh tông chung, nhưng không bao giờ được là nội dung duy
nhất của `identity`.

### 4.6 Lỗi Writer hay mắc

- Logline toàn tính từ, không động từ → viết lại theo khuôn
  bốn yếu tố ở 4.2.
- Thoại như đọc bản thuyết minh, nhân vật nói thay phần việc
  của hình → hành động thay tuyên bố; hình đang cho thấy cái
  gì thì thoại không nói lại cái đó.
- Cảnh không có chức năng kể chuyện → mỗi cảnh trả lời "đẩy
  truyện thêm cái gì" trước khi được giữ.
- Cảm xúc một màu từ đầu tới cuối → đối chiếu đường cong năm
  chặng ở 4.3, cảnh nào lệch nhịp thì sửa ở dàn cảnh.
- Kết thúc đột ngột, không có đoạn hạ → 15% cuối là đất của
  dư âm và CTA, không nhồi thêm thông tin mới vào đó.
