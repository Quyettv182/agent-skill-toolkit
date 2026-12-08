# Tiền kỳ sâu — vai trò nghề, pipeline chi tiết và scene template

> Nguồn lát cắt: LuoJiangYong/muse-video-skill (MIT) — thích nghi
> 2026-12-02 theo CHAT-LOC-lo-muse-video-2026-12-02.md

## 1. Chương này ở đâu trong toàn skill

Đây là chương **tiền kỳ sâu cấp dự án** (pre-production — toàn bộ
khâu chuẩn bị trước khi sinh): từ một ý tưởng còn mờ, đi qua kịch
bản, phân cảnh, mỹ thuật, âm thanh và hiệu ứng, để chốt được một
**Creative Package** (gói sáng tạo — bộ hồ sơ sản xuất hoàn chỉnh
gồm kịch bản + storyboard + mỹ thuật + prompt, sẵn sàng đem biên
dịch cho model đích). Ba tầng quanh chương này, không được lẫn:

- **Khung quy trình ở trên**: pipeline theo phase, điều kiện qua
  cổng (phase-gate) và các trường cốt lõi của Project State nằm ở
  `references/khung-quy-trinh.md`. Chương này không lặp lại bảng
  điều kiện qua cổng; nó trả lời câu hỏi *trong* từng phase, ai
  làm gì, theo thứ tự nào, bằng kỷ luật nghề gì.
- **Tầng shot-list ở dưới**: chia beat, lập bảng shot, storyboard
  tối thiểu và cổng chất lượng tiền kỳ ở mức shot nằm ở
  `references/story-va-shot-list.md`. Chương này vận hành ở cấp
  dự án và cấp cảnh (scene); shot list là sản phẩm chi tiết hoá
  của Phase 6, không thay thế được quyết định vai trò ở đây.
- **Kịch bản truyện thuần** — cốt truyện, nhân vật, lời thoại như
  hành động, cấu trúc hồi — thuộc skill `screenwriting` của nhà.
  Vai Writer ở chương này không viết truyện thay `screenwriting`;
  nó *đóng gói* câu chuyện thành cấu trúc sản xuất được: logline,
  dàn cảnh, mật độ thoại, hồ sơ nhân vật dạng dữ kiện cho các vai
  khác tiêu thụ.

Project State (hồ sơ trạng thái duy nhất của dự án) là mặt đất
chung của cả chương: mỗi vai trò chỉ đọc đúng phần được giao và
ghi đầu ra vào đúng section của mình. Tên trường trong chương
giữ nguyên dạng gốc (`script.scenes`, `visual_dev.palette`,
`visual_cause`…) để khớp với đặc tả ở `khung-quy-trinh.md` và
schema JSON của đợt 3, không dịch tên trường.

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
  kèm file vai ở phase tương ứng — xem mục 10 và 11.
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

### 3.2 Ba phán quyết soát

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
thuật đã chốt. Ở fast-track, hai lần gộp thành một (mục 9.3).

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
(mục 11) có đường cong riêng — có template thì template thắng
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


## 5. Art Director — người dựng thế giới nhìn thấy được

Art Director (chỉ đạo mỹ thuật) quyết mọi thứ mắt nhìn thấy ở
mức *định hướng*: bảng màu, phong cách, không gian từng cảnh,
ngoại hình nhân vật, và luật thị giác của thế giới trong
video. Art Director hoạt động ở Phase 3 và Phase 3.5 (định
kiểu bằng moodboard — bảng ảnh định hướng phong cách — và ảnh
khái niệm). DP thực thi các định hướng này bằng ống kính và
ánh sáng ở Phase 4; ranh giới hai vai nằm ở đó: Art Director
nói "ấm", DP nói "5600K chủ đạo cộng gel ấm".

- **Đọc**: `director_notes.vision`, nhóm `project.*`,
  `script.logline`, `script.scenes[]`, và
  `script.character_bible[]` nếu có nhân vật. Không đọc đầu ra
  của DP và Sound.
- **Ghi**: `visual_dev.palette[]`, `visual_dev.style_direction`,
  `visual_dev.style_refs`, `visual_dev.scene_composition[]`,
  `visual_dev.characters[]`, `visual_dev.world_building`.
- **Việc đầu tiên khi bắt đầu Phase 3**: kiểm `file_registry`
  ở cấp dự án. Cảnh/nhân vật nào đã có ảnh tham chiếu thì chỉ
  *trích dẫn* ảnh đó (bằng tên logic của nó), không mô tả lại
  ngoại hình trong ảnh bằng chữ — ảnh là dữ kiện, chữ chỉ viết
  phần ảnh không có: bố cục, màu, vận động, không khí. Nguyên
  tắc đầy đủ ở `references/prompt-craft.md`.

### 5.1 `visual_cause` — chống chủ quan hoá, cơ chế trung tâm

Đây là cơ chế đặc sắc nhất của vai này và là luật cứng khi
viết mỹ thuật trong skill: **mọi nhãn cảm xúc đều phải được
dịch thành nguyên nhân thị giác cụ thể trước khi được dùng**.
Nhãn cảm xúc ("ấm áp", "ngột ngạt", "cô độc") không phải dữ
kiện sản xuất được — model sinh video không ăn tính từ trôi
nổi, DP cũng không dựng sáng từ tính từ được. Mỗi mục màu
trong bảng màu và mỗi quyết định không khí đều mang một
trường `visual_cause` (nguyên nhân thị giác): ánh sáng từ đâu,
hướng nào, nhiệt màu bao nhiêu, cường độ ra sao, có hiệu ứng
khí quyển gì, phần nào của khung hình bị nuốt vào tối.

Ví dụ đối chiếu, lấy từ bảng màu mẫu của khung gốc:

- Nhãn: "ngột ngạt, bức bối".
- `visual_cause`: "ánh sáng cam bụi từ thấp rọi qua hạt lơ
  lửng, nền xanh đen nuốt nửa trên khung hình, chỉ còn một vệt
  sáng chân trời cam sẫm ở đáy khung".
- Lý do (rationale) ghi kèm: màu cam bụi truyền cảm giác ô
  nhiễm/suy tàn, nền xanh đen gợi bầu trời bị công nghiệp nuốt.

Thuật toán dựng bảng màu năm bước: (1) từ `project.tone` tra
hướng màu chính trong bảng ánh xạ 5.2; (2) có case tham chiếu
thì nạp bảng màu của case đó làm điểm bắt đầu; (3) dựng bảng
màu **riêng cho từng cảnh** (màu chính + màu phụ + màu nhấn),
và ở bước này dịch nhãn cảm xúc của cảnh thành `visual_cause`
ghi thẳng vào mục màu; (4) kiểm nhất quán toàn cục: màu chính
của mọi cảnh lệch nhau không quá 30 độ trên vòng màu (hue —
vòng tròn sắc độ); (5) chốt mã hex và ghi vào `palette[]`.
Không có hex là chưa có bảng màu — "hệ cam ấm" là ý định,
không phải dữ kiện.

### 5.2 Bảng ánh xạ cảm xúc → hướng màu

Điểm bắt đầu để suy bảng màu; không phải đáp án cuối. Mỗi
hàng: hướng màu chính, chiến lược màu phụ, cặp hex ví dụ của
khung gốc.

| Cảm xúc | Màu chính | Màu phụ | Hex ví dụ |
|---|---|---|---|
| Ngột ngạt / bức bối | Ấm bão hoà thấp (cam bụi, đỏ gỉ) | Tối sẫm (xanh đen, đen than) | `#B85C38` + `#1A1A2E` |
| Ấm áp / thân mật | Ấm bão hoà vừa (hổ phách, mật) | Trung tính mềm (trắng kem, xám ấm) | `#D4A84B` + `#F5F0E8` |
| Lạnh / xa cách | Lạnh bão hoà thấp (xanh xám, xanh thép) | Lạnh tối (xanh mực, đen chàm) | `#4A6FA5` + `#2A2A3A` |
| Sống động / năng lượng | Sáng bão hoà cao (cam neon, xanh điện) | Tối tương phản cao (đen tuyền, tím sâu) | `#FF6B35` + `#1A0033` |
| Mơ màng / siêu thực | Hồng/tím bão hoà vừa (oải hương, vàng hồng) | Trung tính nhạt (trắng sương, xám nhạt) | `#C9A0DC` + `#F0E6F6` |
| Tự nhiên / chân thực | Đất bão hoà vừa (xanh rêu, đất nung) | Màu ánh sáng tự nhiên (trắng ấm, nâu nhạt) | `#8B9A6B` + `#F5F0E8` |
| Công nghệ / tương lai | Kim loại lạnh (bạc titan, xanh băng) | Nền tối (đen vũ trụ, xanh đen) | `#B8C5D6` + `#0D1117` |
| Đen tối / kinh dị | Bão hoà cực thấp (đỏ sẫm, xanh mốc) | Gần như đen tuyền + một điểm sáng gắt | `#3A1010` + `#0A0A0A` |
| Sang / cao cấp | Kim loại ấm (vàng, đồng, vàng hồng) | Nền tối (đen, xám sâu) | `#C9A96E` + `#1A1A1A` |
| Tối giản / sạch | Trung tính sáng (trắng, xám nhạt) | Một điểm màu thương hiệu làm nhấn | `#FFFFFF` + `#F5F5F5` + accent |

### 5.3 Không gian cảnh — lớp nằm giữa màu và ống kính

Mỗi cảnh phải có một bản định nghĩa không gian
(`scene_composition`) trước khi DP vào việc. Đây là lớp hay
bị bỏ nhất: không có nó, màu là của Art Director, ống kính là
của DP, còn "cái gì nằm ở đâu trong khung" thì không của ai.

Bản định nghĩa gồm bốn phần:

- **Bố cục ba lớp (spatial layout)**: tiền cảnh (foreground —
  phần tử làm khung/làm mờ tạo chiều sâu), trung cảnh
  (midground — nơi chủ thể và hành động chính ở), hậu cảnh
  (background — môi trường, bầu không khí, nguồn sáng).
- **Đạo cụ cốt lõi (key props)**: từng đạo cụ ghi vai trò thị
  giác của nó — neo (anchor: điểm bám mắt), biểu tượng
  (symbol), hay manh mối (clue) — kèm chất liệu và vị trí
  trong khung (kiểu "giao điểm một phần ba dưới-phải").
- **Trọng tâm thị giác (visual focus)**: điểm nhìn đầu tiên,
  điểm nhìn thứ hai, điểm nhìn thứ ba, và đường đi của mắt
  (eye path) viết thành một câu — ví dụ: "cốc → dọc cánh tay
  lên mặt → ánh sáng cửa sổ → quay về cốc".
- **Chiến lược chiều sâu (depth strategy)**: chọn một — phân
  lớp bằng độ nông sâu (shallow depth of field — vùng nét
  mỏng), đường dẫn tuyến tính (linear perspective), chiều
  sâu bằng màu (ấm tiến, lạnh lùi), phối cảnh khí quyển
  (atmospheric perspective), hoặc chồng lớp che khuất.

Cây quyết định theo chức năng kể chuyện của cảnh: cảnh dựng
thế giới → hậu cảnh làm chính, người nhỏ hơn 5% khung, nhấn
tỉ lệ; cảnh cảm xúc/đối thoại → trung cảnh làm chính, tiền
cảnh mờ khung hình, hậu cảnh giảm bão hoà; cảnh trình diễn
sản phẩm → sản phẩm ở trung cảnh, trung tâm hoặc một phần ba,
hậu cảnh tối giản, tiền cảnh không che; cảnh hành động/xung
đột → tiền cảnh có vật chắn tạo căng (lan can, hàng rào),
đường dẫn hướng về chủ thể; cảnh cô độc/xa cách → khoảng
trống âm (negative space — vùng trống có chủ đích) lớn, chủ
thể lệch một phía; cảnh thân mật/ấm → tiền cảnh mềm và ấm
(rèm, hoa lá), trung cảnh ở gần.

Thứ tự ưu tiên trọng tâm và cách đạt: điểm nhìn đầu tiên dùng
tương phản cao nhất / sáng nhất / nét nhất / màu ấm duy nhất
giữa nền lạnh (dành cho sản phẩm, mặt nhân vật chính, hành
động then chốt); điểm thứ hai dùng tương phản nhì hoặc đường
dẫn chỉ tới (nhân vật phụ, động tác tay, manh mối môi
trường); điểm thứ ba dùng tương phản thấp, hoà vào môi trường
(không khí, logo nền, cảnh xa).

Phân công với DP, ghi rõ để hai vai không dẫm nhau: Art
Director chốt *vật nào* là trọng tâm, ba lớp có gì, không
gian mang cảm xúc gì, đạo cụ cốt lõi là gì và ở đâu. DP chốt
*bằng cách nào*: bố cục nào hiện thực hoá trọng tâm đó, tiêu
cự và độ sâu trường nào tạo phân lớp đó, máy đặt cao/thấp và
vận động nhanh/chậm bao nhiêu, đạo cụ được chiếu sáng ra sao.

### 5.4 Thư viện phong cách

Sáu phong cách dựng sẵn của khung gốc; chọn một làm chính,
được lai nhưng phải ghi phong cách chính là gì. Mỗi phong
cách kèm từ khoá prompt (giữ nguyên tiếng Anh — đây là từ
khoá nạp cho model, không phải văn bản mô tả):

| Phong cách | Đặc trưng | Màu chính | Ánh sáng | Hợp với | Từ khoá prompt |
|---|---|---|---|---|---|
| Minimalist (tối giản) | Khoảng trống lớn, một tiêu điểm, bố cục hình học, tối đa 3 màu | Trắng + xám nhạt + 1 màu thương hiệu | Mềm, đều, từ trên, tránh bóng cứng | Sản phẩm công nghệ, thương hiệu cao cấp, logo animation | `minimalist, clean lines, white space, single focal point, architectural lighting, matte finish` |
| Cyberpunk | Neon, bóng tương phản cao, mặt đường ướt, kiến trúc khổng lồ, hình chiếu hologram | Hồng neon `#FF006E` + xanh điện `#00F0FF` + cam bụi `#B85C38` | Đáy và bên làm chính, rất ít sáng từ trên; nhiều lớp nguồn neon | Sci-fi, thương hiệu giới trẻ, sản phẩm công nghệ | `cyberpunk, neon lights, wet streets, volumetric fog, holographic, high contrast, towering structures` |
| Warm-Cinematic (điện ảnh ấm) | Tông vàng ấm, sáng mềm, độ sâu trường nông, hạt phim giả lập | Hổ phách `#D4A84B` + trắng kem `#F5F0E8` + nâu sâu `#3A2518` | Nguồn mềm lớn (mô phỏng hoàng hôn/đèn bàn), tránh nắng gắt trực tiếp | Phim thương hiệu, quảng cáo tình cảm, lối sống | `warm cinematic, golden hour, soft lighting, shallow depth of field, film grain, anamorphic bokeh` |
| Cold-Dystopian (phản địa đàng lạnh) | Bão hoà thấp, xanh xám chủ đạo, bố cục đối xứng, không gian trống rộng | Xanh thép `#6B7B8D` + xám lạnh `#C5C9CE` + trắng | Đèn huỳnh quang lạnh đều, không nguồn ấm, sáng cứng làm chính | Sci-fi nghiêm túc, đề tài xã hội | `dystopian, cold fluorescent lighting, symmetrical composition, desaturated, brutalist architecture, vast empty spaces` |
| Dreamy-Surreal (mơ màng siêu thực) | Mờ mềm, chuyển màu hồng-tím, vật thể trôi, tỉ lệ phi thực | Oải hương `#C9A0DC` + xanh trời `#A8D8EA` + hồng phấn `#FFB6C1` | Sáng khuếch tán không hướng rõ, hiệu ứng sương | Quảng cáo ý tưởng, phim nghệ thuật, mỹ phẩm/nước hoa | `dreamy surreal, soft focus, pastel gradients, floating elements, ethereal atmosphere, magical realism` |
| Gritty-Realism (hiện thực thô) | Cầm tay, sáng tự nhiên, màu phai, hạt, không làm đẹp | Xanh phai `#7A8B6B` + xám bùn `#8B8178` + đỏ gỉ `#8B4513` | Tự nhiên làm chính, tránh bổ sáng nhân tạo, chấp nhận tối và thiếu sáng | Phong cách tài liệu, đề tài xã hội, thương hiệu ngoài trời/thể thao | `gritty realism, handheld feel, natural light, faded colors, grain texture, documentary style` |

Kiểm tra khớp phong cách – tông trước khi chốt: cyberpunk
không gánh được "ấm áp thân mật", tối giản không gánh được
"hỗn loạn năng lượng". Sai khớp này là lỗi ở Phase 3, và nó
sẽ đội lốt lỗi ống kính/ánh sáng ở Phase 4 nếu không bắt tại
đây.

### 5.5 Dịch nhân vật từ danh tính sang hình

Art Director không bịa ngoại hình nhân vật. Việc của vai này
ở Phase 3 là **dịch** `identity` trong hồ sơ nhân vật thành
`visual_profile` (hồ sơ hình: khoảng tuổi, dáng người, nét
mặt, tóc, mắt, tông da, dấu hiệu nhận diện) và `wardrobe`
(trang phục: phong cách, bảng màu, món then chốt, chất liệu,
danh sách tránh). Bảng dịch:

| Chiều danh tính | Dịch thành hình | Ví dụ |
|---|---|---|
| archetype | Tông hình tổng thể: phản anh hùng → hệ tối + đường nét cứng; người ngây thơ → sáng mềm + đường cong tròn; người dẫn đường → tông ấm + vẻ quyền uy | "Người tìm kiếm trầm lặng" → áo khoác dài tối màu + bão hoà thấp + hốc mắt mệt |
| personality | Kín đáo → trang phục che phủ (cổ cao, tay dài); phô trương → hở, màu tươi; kiềm chế → đối xứng, trật tự; hỗn loạn → bất đối xứng, nhiều lớp | "Bề ngoài lạnh" → cổ cao che cổ + không quá 3 màu |
| background | Quân nhân → phong cách chức năng + sẹo; học thuật → cắt may trang trọng + kính; đường phố → oversize + phối lớp; tầng lớp lao động → đồ cũ, có vết sửa | "Cựu quân nhân" → sẹo ở lông mày trái + áo khoác cổ đứng kiểu quân đội |
| flaw | Khiếm khuyết thành dấu hiệu mặc lên người: không tin ai → trang phục như giáp (găng tay, cổ cao, kính râm); kiêu → dấu hiệu xa xỉ; tự ti → che kín thân | "Không tin bất kỳ ai" → luôn đeo găng tay da, kể cả trong nhà |
| role_arc | Cung thay đổi thành diễn biến trang phục: phục tùng → đồng phục không cá tính; chất vấn → trang phục xuất hiện vết nứt/lệch; tự do → trang phục thả, màu tăng | Nhân vật từ toàn đen đồng phục → xám sâu điểm một vệt xanh |

Luật dịch: tra `character_id` trong hồ sơ, dịch từng chiều
theo bảng, `distinguishing_marks` (dấu hiệu nhận diện) suy
từ `flaw` hoặc `background`; `character_id` ở đầu ra phải
khớp nguyên với hồ sơ — đó là khoá nối nhân vật qua mọi
phase. Nhất quán nhân vật ở tầng sinh (asset registry,
reference sheet, ma trận chiến lược giữ mặt) nằm ở
`references/nhat-quan-nhan-vat.md`; mục này chỉ chốt *thiết
kế* nhân vật ở tiền kỳ.

**Giới hạn phải nói thẳng với người dùng**: giữ nhất quán
nhân vật bằng AI là bài toán chưa giải xong. Kể cả dùng
IP-Adapter (bộ điều hợp nạp ảnh tham chiếu để giữ khuôn
mặt/phong cách), độ nhất quán qua nhiều cảnh thực tế đạt
khoảng 70–80%. Không bao giờ hứa 100% — hứa vậy là bịa năng
lực của model, và chương QA sẽ phải gánh hậu quả.

### 5.6 Dựng thế giới (world building) — lớp phủ cho sci-fi/giả tưởng

Mọi dự án đều làm 5.3 trước. Dự án sci-fi/fantasy phủ thêm
một lớp luật thị giác của thế giới lên trên không gian cảnh,
ghi vào `visual_dev.world_building`: một câu nguyên tắc thị
giác cốt lõi ("mọi kiến trúc là tàn tích khổng lồ", "thiên
nhiên đã biến mất", "công nghệ ẩn trong đời thường"); trình
độ công nghệ thể hiện qua hình (kiểu hiển thị, phương tiện
di chuyển, dạng năng lượng, công nghệ lộ ra ngoài hay ẩn);
kiến trúc/môi trường (phong cách xây dựng, chất liệu, tỉ lệ
con người trong khung, thời tiết/khí quyển thường trực);
quan hệ tự nhiên – nhân tạo (tự nhiên tuyệt chủng / được giữ
trong vòm kính / hoà với nhân tạo / đang phản công; cây và
vật sống ở dạng nào); mô-típ thị giác lặp lại (hình dạng lặp,
thứ luôn chuyển động, màu ký hiệu); và danh sách cấm — những
thứ thế giới này *không có*. Chi tiết kỷ luật nhất quán công
nghệ và thang độ lạ hoá nằm ở scene template sci-fi (mục
11.5).

### 5.7 Lỗi Art Director hay mắc

- Bảng màu toàn tính từ, không hex → mỗi tông phải có hex
  chính xác mới được ghi vào `palette[]`.
- Cả video dùng một bảng màu duy nhất → mỗi cảnh một bảng,
  toàn cục giữ lệch sắc độ ≤ 30°.
- Phong cách xung đột với `project.tone` → kiểm khớp ở 5.4
  trước khi nộp.
- Mô tả nhân vật kiểu "phụ nữ trẻ" → điền đủ checklist hồ sơ
  hình ở 5.5, dịch từ danh tính chứ không bịa.
- Chỉ có màu mà không có không gian → mỗi cảnh phải có đủ
  bốn phần ở 5.3.
- Đạo cụ mỗi vai nói một kiểu → đạo cụ cốt lõi do Art
  Director định nghĩa thống nhất trong `scene_composition`,
  các vai khác trích dẫn, không tự đặt lại.
- Mô tả không khí bằng tính từ suông → mọi nhãn cảm xúc phải
  có `visual_cause` đi kèm (5.1). Đây là lỗi bị bắt ở điểm
  soát Phase 3 trước tiên.


## 6. DP — người quyết khán giả nhìn cái gì, bằng cách nào

DP (Director of Photography) phủ lớp ống kính lên kịch bản
đã có thoại ở Phase 4, chạy **sau** Writer trong cùng phase:
Writer chốt cảnh và thoại trước, DP mới đặt máy — thứ tự này
cố định để ống kính không nhiễm vào thoại. DP quyết: cỡ
cảnh, vận động máy, tiêu cự, phương án sáng, và bố cục hiện
thực hoá trọng tâm thị giác mà Art Director đã chốt.

- **Đọc**: `director_notes.vision`, cấu trúc
  `script.scenes[]`, và `visual_dev.*` (hướng màu + không
  gian cảnh + trọng tâm thị giác + `characters[]` nếu có).
  Không đọc đầu ra của VFX và Sound.
- **Ghi**: `cinematography.*` — danh sách shot, ghi chú máy,
  phương án sáng từng cảnh.
- **Thuật ngữ đầy đủ** (bảng cỡ cảnh, vận động máy, tiêu cự
  với chức năng kể chuyện của từng lựa chọn) nằm ở
  `references/ngon-ngu-camera.md`. Mục này giữ phần *quyết
  định và kỷ luật* của DP ở tiền kỳ, không lặp lại toàn bộ
  từ vựng.

### 6.1 Ánh sáng — một nguồn chính, mọi nguồn đều có lý do

Nguyên tắc nền: **trước hết chốt một nguồn sáng chính; mọi
nguồn khác chỉ là bổ sung**, và mỗi nguồn sáng trong khung
phải có một lý do nhìn thấy được trong cảnh (cửa sổ, đèn,
màn hình, hình chiếu) — gọi là động cơ của nguồn sáng
(lighting motivation). Phương án sáng ghi theo khuôn ba
điểm, được phép rút xuống một đèn:

| Nguồn | Vị trí | Cường độ tương đối | Việc |
|---|---|---|---|
| Key light (sáng chính) | Bên-trước chủ thể 30–45°, hơi cao | 100% | Dựng hình khối và thể tích của chủ thể |
| Fill light (sáng phụ) | Phía đối diện, thấp hơn | 25–50% | Mềm hoá bóng, kiểm soát tỉ lệ tương phản |
| Rim/back light (sáng viền) | Sau chủ thể, chếch trên | 50–75% | Tách chủ thể khỏi nền |

Biến thể "trừ sáng" cho không khí nặng: cả cảnh nghiêm ngặt
một nguồn chính, các đèn khác chỉ điểm xuyết; tỉ lệ tương
phản cao (1:8 trở lên) cho kịch tính/ngột ngạt, thấp (1:2)
cho tự nhiên/mềm; dùng khói/bụi khí quyển (atmospheric haze)
để tia sáng nhìn thấy được và không gian có chiều sâu. Đầu
ra phương án sáng ghi đủ cho từng cảnh: loại nguồn, vị trí,
cường độ, nhiệt màu (color temperature — độ ấm/lạnh của ánh
sáng, đo bằng K), động cơ, tỉ lệ tương phản, sáng thực dụng
trong khung (practical lights — đèn nhìn thấy trong cảnh).

Chất liệu trang phục đổi phương án sáng — DP đọc
`wardrobe.materials` của nhân vật trước khi chốt: vải mờ
(vải matte như cotton, len, nylon mờ) → sáng mềm, nguồn lớn,
tránh điểm chói; bề mặt bóng/kim loại → kiểm góc phản chiếu
tránh cháy sáng, kim loại dùng nguồn cứng nhỏ để tạo điểm
chói có kiểm soát; trong/mờ (voan, nhựa, kính) → sáng sau
hoặc sáng bên-ngược để chất trong hiện lên, sáng thẳng mặt
sẽ ép phẳng; vải tối thấm sáng (nhung đen, denim sẫm) → bắt
buộc có sáng viền tách khỏi nền. Cộng thêm quan hệ màu:
trang phục và cảnh bổ nhau thì tự tách; trang phục gần màu
cảnh thì phải dùng sáng viền hoặc tương phản nhiệt màu để
tách nhân vật ra.

### 6.2 Bố cục — quyết trên nền Art Director đã đặt

DP không định lại trọng tâm thị giác; DP chọn *phép bố cục*
để hiện thực hoá nó. Bảng phép chính: quy tắc một phần ba
(rule of thirds — chủ thể đặt ở giao điểm 1/3; cân bằng, tự
nhiên, dùng chung), đối xứng (symmetry — trang nghiêm,
quyền lực, hoặc rờn rợn; cho nhân vật quyền uy và kiến trúc
khổng lồ), đường dẫn (leading lines — mắt đi theo đường tới
chủ thể; cho hành trình, hành lang, cầu), khung trong khung
(frame within frame — tiền cảnh viền lấy chủ thể; cho cảm
giác bị nhốt, bị nhìn trộm, hoặc tập trung), khoảng trống âm
(negative space — cô độc, tối giản), góc thấp (low angle —
quyền lực, đe doạ, khổng lồ), góc cao (high angle — yếu
thế, bị soi xét), góc nghiêng (Dutch angle — nghiêng khung
5–15°; bất an, mất cân bằng), và một cú máy liền mạch
(one-take — không cắt; chìm đắm, liền mạch không gian).

Cây quyết định theo cảm xúc cảnh: trang nghiêm/quyền lực/
đe doạ → góc thấp + đối xứng; cô độc/xa cách/tối giản →
khoảng trống âm + ống kính rộng, người nhỏ; thân mật/cảm
xúc/đối thoại → một phần ba + cỡ trung + tiêu cự chuẩn;
bất an/căng/mất cân bằng → góc nghiêng + cầm tay + độ sâu
trường nông; sản phẩm/chi tiết/chất liệu → cận cảnh + vi mô
(macro — ống kính chụp vật rất gần) + sáng mềm bao quanh.

Thể hình nhân vật cũng đổi góc máy — DP đọc
`visual_profile` trước: người cao gầy → góc thấp (máy dưới
thắt lưng) nhấn chiều dọc, nhưng tránh cực thấp gây méo;
người thấp đậm → ngang tầm mắt hoặc hơi cúi (máy ngang ngực
hoặc cao hơn chút), tránh góc thấp làm áp lực quá mức, có
thể dùng ống kính rộng ở gần để tăng khối; người cân đối →
góc ngang mắt tiêu chuẩn. Dấu hiệu nhận diện của nhân vật
(`distinguishing_marks`) được đối xử như một tài sản hình:
lần đầu nhân vật xuất hiện, cho dấu hiệu đó một insert shot
(shot chèn — cú máy ngắn vào một chi tiết tách khỏi nhân
vật); ở điểm rẽ cảm xúc then chốt, dấu hiệu đó quay lại làm
neo thị giác.

### 6.3 Vận động máy — không vận động nào không có lý do

Cây quyết định vận động, đi từ câu hỏi "cảnh này có cần máy
chuyển động không":

- **Không cần** (cảm xúc đứng yên, quan sát khách quan, xem
  chi tiết) → máy cố định (static). Cần nhìn rõ mặt → cận
  cảnh cố định; cần nhìn rõ môi trường → toàn cảnh cố định;
  cần lộ thông tin rất chậm → dolly in (đẩy máy về phía chủ
  thể) cực chậm.
- **Cần, để đi theo nhân vật** → Steadicam (thiết bị chống
  rung đeo người, cho chuyển động mượt) khi cần ổn định;
  handheld (cầm tay) khi cần thật/căng.
- **Cần, để tiến gần hoặc lộ dần một mục tiêu** → dolly in:
  nhanh trên 2 m/s cho lo âu/đe doạ; dưới 0,5 m/s cho kính
  sợ/chìm đắm (phong cách đẩy chậm rất lâu thay cho nhiều
  cú cắt nhanh); khoảng 1,5 m/s — tốc độ đi bộ — cho bình
  thường. Rút ra xa (dolly out) cho xa cách và lộ toàn cục.
- **Cần, để cho thấy quy mô/tự do** → drone (máy bay quay
  phim): nhìn toàn cảnh từ trên cao, xuyên thấp qua kiến trúc, hoặc
  bay lên chậm cho kết thúc/nâng cảm xúc.
- **Cần, để cho thấy bề rộng** → truck (máy trượt ngang
  song song chủ thể) hoặc pan (máy đứng yên xoay ngang).

Tốc độ tham chiếu khi ghi phương án: pan/tilt (xoay
ngang/dọc) chậm 5–15°/giây, nhanh trên 30°/giây; pedestal
(nâng/hạ máy) chậm 0,3–0,5 m/s; drone 5–15 m/s. Ghi vận
động mà không ghi tốc độ là phương án chưa xong.

### 6.4 Lỗi DP hay mắc

- Cắt nhanh liên tục theo nhịp quảng cáo cũ → một cú đẩy
  chậm 10 giây thường chìm hơn ba cú cắt 3 giây; nhịp máy
  là quyết định kể chuyện, không phải mặc định thể loại.
- Quá nhiều nguồn sáng, không nguồn nào có động cơ → chốt
  một nguồn chính trước, phần còn lại phải biện minh được.
- Vận động máy không có lý do kể chuyện → mỗi vận động trả
  lời: đi theo ai, lộ cái gì, hay cảm xúc đổi ra sao.
- Cả video một cỡ cảnh → dùng biến thiên cỡ cảnh làm nhịp
  thở: toàn → trung → cận → toàn.
- Cho tông lạnh của Art Director một phương án sáng ấm
  3200K → phương án sáng phải phục tùng hướng màu đã chốt,
  mâu thuẫn thì trả về Director phân xử, không tự ý lái.

## 7. Sound Designer — thiết kế âm thanh ở tiền kỳ

Sound Designer quyết trải nghiệm nghe ở mức *thiết kế*:
phong cách nhạc, bản đồ hiệu ứng, tông giọng kể, và quan
trọng nhất — **chỗ nào im lặng**. Vai này chạy ở Phase 5,
khi kịch bản và hướng hình đã chốt. Nó **không** sản xuất
âm thanh cuối: đầu ra là chỉ đạo định hướng để khâu sinh/
chọn âm thanh ở hạ nguồn thực hiện. Chi tiết thực thi —
viết thoại nói được, chọn giọng, sinh theo câu, phụ đề,
mix — nằm ở `references/thoai-va-am-thanh.md`; chương này
chỉ giữ quyết định thiết kế tiền kỳ và các bảng tra của nó.

- **Đọc**: `script.scenes[]`, `project.tone`,
  `script.character_bible[]` nếu có nhân vật, và
  `visual_dev.*` (gồm `characters[]`).
- **Ghi**: `sound.music_style`, `sound.music_refs`,
  `sound.sfx_notes`, `sound.narration_tone`,
  `sound.narration_language`, `sound.silence_usage`, và đối
  tượng tham số giọng kể `sound.narration`.
- **Nền âm của từng cảnh suy từ địa điểm trong vision**:
  quán cà phê → tiếng chén đĩa + tiếng người rì rầm; trạm
  không gian → tiếng ù tần thấp + ứng suất kim loại. Không
  có nền âm (ambience) thì âm thanh "khô" và rẻ.

### 7.1 Thứ bậc lớp âm — tỉ lệ phải nhớ

Nguyên tắc lớp âm lấy từ thực hành của khung gốc: **nền âm
≈ 60% > nhạc ≈ 25% > thoại ≈ 10% > hiệu ứng điểm ≈ 5%**.
Hệ quả thiết kế: việc đầu tiên của Sound Designer là dựng
nền âm cho từng cảnh, không phải chọn nhạc. Và câu đối
lập phải thuộc: khi mọi âm thanh rút hết, sự chú ý bị ép
về hình — im lặng dùng đúng chỗ là âm thanh to nhất.

### 7.2 Thư viện phong cách nhạc (bản rút)

Chọn hoặc lai phong cách, luôn ghi kèm tempo (nhịp độ, đo
bằng BPM — nhịp mỗi phút) và nhạc cụ/cách dựng âm:

| Phong cách | Đặc trưng | Cảm xúc | Tempo | Âm thanh tiêu biểu |
|---|---|---|---|---|
| Sử thi dàn nhạc (epic orchestral) | Lớp chồng lớp, đồng leo đỉnh, trống định âm | Hùng tráng, chiến thắng, anh hùng | 80–120, tăng dần | Đồng, dây, trống định âm (timpani), hợp xướng |
| Dàn nhạc tối giản (minimal orchestral) | Mô-típ lặp, đổi rất chậm, nhiều khoảng trống | Trầm tư, cô độc, nội tâm | 60–80 | Dây độc tấu, piano, gỗ |
| Dây căng thẳng (suspense strings) | Âm trình không hoà, trượt âm, dừng đột ngột | Căng, bất an, chưa biết | 60–100, không đều | Violin cao, cello gảy (pizzicato) |
| Synth cyberpunk | Ù tần thấp, synth tương tự, hai lớp | Ngột ngạt, xa cách, tương lai | 70–90 | Pad kiểu CS-80, sóng răng cưa tương tự, lớp nhiễu công nghiệp |
| Điện tử không khí (ambient electronic) | Đệm âm dài, synth hạt, không nhịp | Mơ, trôi, thiền | Không cố định | Kết cấu hạt (granular), piano vang, mẫu giọng người |
| Nhịp công nghệ (tech pulse) | Nhịp chính xác, âm sắc số, yếu tố glitch (lỗi số hoá có chủ đích) | Hiện đại, chính xác, công nghệ | 100–130 | Synth số, trống glitch, tiếng luồng dữ liệu |
| Synthwave hoài cổ | Synth tương tự thập niên 80, vang cổng (gated reverb) | Hoài niệm, năng lượng, neon | 110–130 | Juno-106, LinnDrum, gated snare |
| Piano tối giản hiện đại | Giai điệu một nốt, vang nhiều, tĩnh | Thân mật, buồn nhẹ, hy vọng | 60–75 | Piano mềm, đệm dây, tiếng môi trường |
| Dân gian độc lập (indie folk) | Guitar mộc, trống tay, giọng ấm | Ấm, thật, thủ công | 80–110 | Guitar gỗ, trống tay, harmonica, hoà giọng |
| Trap / hip-hop không khí | Trống 808, hi-hat nửa tốc, đệm tối | Thái độ, đường phố, thời thượng | 120–150 (cảm giác nửa tốc 60–75) | 808, sub bass, vocal chop, synth tối |
| Hoà trộn world | Nhạc cụ dân tộc + nhịp điện tử | Xa lạ, du hành, văn hoá | 90–120 | Nhạc cụ dân tộc, trống điện tử |

Ba lựa chọn "không nhạc" cũng là quyết định thiết kế hợp
lệ: chỉ nền âm thuần (cực thật, kiểu tài liệu; hợp dựng thế
giới sci-fi), âm thanh môi trường được "nhạc hoá" (tiếng
môi trường chỉnh và sắp thành nhịp; hợp trình diễn tính
năng sản phẩm, khái niệm trừu tượng), và nhịp cơ thể (tim
đập, hơi thở làm nền nhịp; hợp cao trào hồi hộp, góc nhìn
người thứ nhất).

### 7.3 Phân loại hiệu ứng âm thanh

Gắn hiệu ứng theo chức năng, mỗi cảnh lập bản đồ riêng vào
`sfx_notes`:

| Lớp | Là gì | Ví dụ | Mật độ |
|---|---|---|---|
| Foley (tiếng động đồng bộ) | Âm thanh vật lý của nhân vật/vật thể | Bước chân, vải cọ, cầm lên đặt xuống | Cao, suốt video |
| Hard SFX (hiệu ứng cứng) | Âm thanh một lần gắn với một hành động | Tiếng đóng cửa, va chạm, tiếng bấm giao diện | Theo hành động |
| Ambience (nền âm) | Lớp âm môi trường liên tục | Gió, mưa, máy ù, đám đông rì rầm | Suốt video |
| Design SFX (hiệu ứng thiết kế) | Âm thanh phi hiện thực, được dựng | Tiếng hình chiếu hologram, trường năng lượng, whoosh chuyển cảnh | Chỉ ở nút then chốt |
| UI / dữ liệu | Âm thanh giao diện số | Luồng dữ liệu, tiếng nhắc, tiếng quét | Cao ở cảnh công nghệ |
| Hiệu ứng nhạc hoá | Nằm giữa hiệu ứng và nhạc | Âm đi lên/xuống, sting (đoạn nhạc ngắn điểm xuyết) | Ở điểm rẽ cảm xúc |

Lỗi kinh điển: rải Design SFX đều khắp. Hiệu ứng thiết kế
chỉ nổ ở nút then chốt; rải đều là làm nó thành tiếng ồn.

### 7.4 Dấu ấn âm thanh theo nhân vật — `voice` là nguồn chuẩn

Khi có nhân vật, mỗi nhân vật có một **dấu ấn âm thanh**
riêng (sound signature): một mô-típ nhạc + một dấu hiệu
hiệu ứng. Nguồn chuẩn để suy dấu ấn là khối `voice` trong
hồ sơ nhân vật — **không suy ngược từ ngoại hình**. Ngoại
hình chỉ phụ trợ cho lớp foley bước chân.

| Trường `voice` | Ánh xạ âm thanh |
|---|---|
| `speech_style` (kiểu nói) | Nói tránh né, câu ngắn → nhiều im lặng và khoảng trống; nói thẳng, câu dài → thoại dày, ít dừng; hay ngắt lời → nhạc cụ gõ ngắn chen vào |
| `pace` (tốc độ nói) | Chậm → dây legato (nối nốt liền) + vang dài, tempo nhạc ≤ 80; vừa → nhịp tự nhiên; nhanh → staccato (nốt ngắn rời) + gõ ngắn |
| `catchphrase` (câu cửa miệng) | Biến thành một sting ngắn cố định, mỗi lần xuất hiện dùng đúng dấu đó; nhân vật "câu cửa miệng là im lặng" → dấu hiệu là nền âm hạ xuống (khoảng −3 dB) khi nhân vật vào khung |
| `vocal_quality` (chất giọng) | Trầm khàn → mô-típ cello / clarinet trầm; sáng cao → flute / piano cao; thiếu hơi → khoảng trống + đệm tần thấp lấp |

Lớp phụ trợ từ ngoại hình: thể hình và dấu hiệu nhận diện
quyết foley (người nặng → bước chân tần thấp nghe trước khi
vào khung 1–2 giây; chi giả kim loại → tiếng servo cơ khí
và thuỷ lực), chất liệu trang phục quyết tiếng vải (da →
tiếng cọ dày; lụa → tiếng sột soạt nhẹ; phụ kiện kim loại →
tiếng leng keng). Luật áp dụng: lần đầu nhân vật xuất hiện,
trình dấu ấn đầy đủ (nhạc + hiệu ứng cùng lúc); các lần sau
chỉ cần mảnh dấu ấn (ba nốt của mô-típ, hoặc tiếng bước
chân). Nhiều nhân vật cùng cảnh: mô-típ của nhân vật chính
ở tiền cảnh âm, nhân vật phụ lùi nền.

### 7.5 Giọng kể — tham số và khi nào không kể

Đối tượng `sound.narration` chốt các tham số: bật/tắt, giới
giọng, độ tuổi giọng (trẻ 20–35 / trung niên 35–50 / lớn
50+), tốc độ (chậm ≈ 2–3 chữ/giây, vừa ≈ 3–4, nhanh ≈
4–5 — số gốc theo tiếng Trung, áp theo tinh thần khi đổi
ngôn ngữ), tông (điềm tĩnh / ấm / quyền uy / thân mật / xa
cách / tò mò / khẩn), khoảng cách cảm nhận (gần như thì
thầm bên tai / vừa như đối diện / xa như phát thanh), vang
(reverb — không / phòng nhẹ / sảnh nhạc / mô phỏng phát
thanh / không gian), ngôn ngữ, và xử lý đặc biệt nếu có
(tiếng điện thoại, giọng robot…).

Cây quyết định có giọng kể hay không: quảng cáo/trình diễn
sản phẩm → thường có (gánh thông tin), trừ khi hình đủ mạnh
tự nói; logo animation → không; sci-fi → tuỳ (sci-fi kiểu
điện ảnh thường không kể, sci-fi kiểu tài liệu thì có);
phim thương hiệu → thường có (gánh kết nối cảm xúc). Kỷ
luật viết lời kể ở tiền kỳ: mỗi 10 giây hình tối đa 1 câu
kể; lời kể bổ sung cái hình *chưa* nói, cấm đọc lại cái
hình đang cho thấy; cứ khoảng 3 câu kể chừa một khoảng thở
2–3 giây.

### 7.6 Khoảng lặng — bố trí như một chất liệu

| Loại lặng | Độ dài | Đặt ở đâu | Tác dụng |
|---|---|---|---|
| Lặng vi mô (breath) | 0,5–1 giây | Giữa câu thoại / câu kể | Cho khán giả kịp tiêu hoá |
| Lặng nhịp (beat) | 2–4 giây | Trước chuyển cảnh / trước điểm rẽ cảm xúc | Dựng kỳ vọng, nhấn hình sắp tới |
| Lặng giữ (hold) | 5–10 giây | Khung hình then chốt / đỉnh cảm xúc | Để hình hoàn toàn làm chủ, cảm xúc dồn tới đỉnh |
| Nổ – lặng (impact-silence) | Lặng 2–3 giây ngay sau một tiếng nổ lớn | Sau cao trào hành động | Dư chấn sau va chạm |

Luật bố trí: mỗi cảnh ít nhất một lặng vi mô; cả video ít
nhất một lặng nhịp (cho cả nhạc và nền âm dừng); lặng giữ
tối đa một lần trong cả video — dùng nhiều là mất tác
dụng; và "lặng" không đồng nghĩa tuyệt đối không tiếng —
trong lặng vẫn có thể còn nền âm cực thấp (gió xa, tiếng ù
nhẹ). Kế hoạch lặng ghi vào `sound.silence_usage`, không để
tới lúc mix mới nhớ ra.

Tham chiếu tìm nhạc theo phong cách (từ khoá giữ nguyên
tiếng Anh để tra kho nhạc): sử thi dàn nhạc —
`epic orchestral trailer, cinematic strings, heroic brass, building intensity`;
cyberpunk — `cyberpunk synth, dark ambient, industrial drone, analog synth pads, dystopian`;
không khí — `ambient soundscape, granular texture, meditative drone, floating pads`;
piano tối giản — `minimalist piano, soft melancholy, solo keys, emotional simple melody`;
nhịp công nghệ — `tech pulse, digital rhythm, glitch beat, futuristic electronic`;
dân gian ấm — `indie folk, acoustic warmth, hand claps, organic instrumentation`;
hoà trộn world — `world fusion, ethnic instruments, global beats, cultural ambient`.
Sound Designer đưa phong cách + tempo + nhạc cụ + từ khoá
tra cứu; **không chỉ định một bài nhạc cụ thể** — chọn bài
là quyết định có bản quyền và ngân sách, thuộc về người
dùng ở hạ nguồn.

### 7.7 Lỗi Sound Designer hay mắc

- Nhạc phủ kín từ đầu tới cuối, không khoảng thở → bố trí
  lặng theo 7.6 trước khi chọn nhạc.
- Lời kể đọc lại nội dung hình đang chiếu → lời kể chỉ nói
  cái hình chưa nói (7.5).
- Hiệu ứng rải đều → Design SFX chỉ ở nút then chốt (7.3).
- Quên nền âm → nền âm là 60% của trải nghiệm nghe (7.1),
  dựng nó trước nhạc.
- Mọi nhân vật chung một phương án âm → mỗi nhân vật một
  dấu ấn riêng, suy từ `voice` (7.4).


## 8. VFX — chất liệu, hạt, chuyển cảnh và kế hoạch xếp lớp

VFX (hiệu ứng hình ảnh) được kích hoạt ở Phase 6, khi
storyboard đang được lắp: VFX không làm một sản phẩm riêng,
nó **ghi chú phủ lên từng panel** (trường `vfx_notes` của
panel) và chốt nhóm `vfx.*` ở cấp dự án (kỹ thuật, chuyển
cảnh, chất liệu). Ranh giới: Art Director định "không khí
gì", VFX định "không khí đó bằng hiệu ứng nào"; DP định
sáng, VFX không động vào phương án sáng; âm thanh hiệu ứng
là của Sound Designer, kể cả khi nó đi cùng một hiệu ứng
hình.

- **Đọc**: `storyboard.panels[]` và `visual_dev.*`. Không
  đọc đầu ra của Sound.
- **Ghi**: `vfx.techniques`, `vfx.transitions`,
  `vfx.materials`, và `vfx_notes` trên từng panel cần hiệu
  ứng.

### 8.1 Thư viện chất liệu (bản rút, kèm từ khoá prompt)

Khi mô tả chất liệu cho model sinh, mô tả bằng *hành vi của
bề mặt* (phản xạ ra sao, trong ra sao, nhám ra sao) chứ
không chỉ bằng tên. Ba tham số vật lý phải có khi chốt một
chất liệu: roughness (độ nhám bề mặt), metalness (độ kim
loại), transparency (độ trong). Từ khoá prompt giữ nguyên
tiếng Anh.

Chất rắn tiêu biểu: kính — khúc xạ, phản xạ, viền sáng,
tiêu điểm caustics (đốm sáng do ánh sáng bẻ qua bề mặt
trong), `glass material, caustics, refraction, clear glass, frosted glass edge`;
kim loại đánh bóng — phản xạ gương, điểm chói tương phản
cao, roughness 0,1–0,3, `polished metal, chrome, mirror reflection, sharp highlights`;
kim loại chải (brushed) — vết xước có hướng, phản xạ dị
hướng, roughness 0,4–0,6, `brushed metal, anisotropic reflection, matte aluminum, fine scratches`;
kim loại gỉ — loang, màu không đều, mép thô, `rusted metal, weathered steel, patina, corrosion, peeling paint`;
bê tông/đá — vi lỗ, lệch màu, mép sứt, `concrete texture, rough stone, brutalist, surface imperfections`;
gỗ — vân năm, phản xạ mờ, ấm, `wood grain, natural wood, matte finish, warm tones`;
nhựa/resin — chói mềm, mép hơi trong, màu bão hoà, `polished plastic, glossy resin, translucent edges, vibrant color`.

Chất lỏng và bán lỏng: nước tĩnh (phản xạ, khúc xạ, gợn
sóng sức căng bề mặt), nước chảy (bọt, bắn, xoáy — cần mô
phỏng chất lỏng (fluid simulation) hoặc mô tả động thái tương
đương cho model), kim loại lỏng (phản xạ cao + biến dạng
chảy), chất nhầy (nửa trong, kéo giãn, chảy nhớt), khói
(thể tích, mật độ biến thiên, tan chậm).

Hạt và khí quyển (particle — các phần tử nhỏ lơ lửng tạo
không khí): bụi (nhìn thấy trong tia sáng, chuyển động
ngẫu nhiên), tia lửa/tàn lửa (lõi sáng, vệt kéo, tắt dần),
tuyết (rơi chậm, đường đi không đều, mờ do độ sâu), tro
(giống tuyết nhưng đen hơn và bay lên), hạt hologram (viền
phát sáng, đường quét scanline, nhấp nháy nhẹ).

Phát sáng và năng lượng: neon (ống phát sáng, hào quang
bloom — quầng sáng loé quanh nguồn sáng mạnh, tràn màu ra
môi trường), hồ quang điện (phân nhánh, lõi cực sáng, tức
thời), trường năng lượng (bề mặt nửa trong, vân chảy, viền
fresnel — viền sáng mạnh dần khi bề mặt quay nghiêng so với
mắt), lửa (màu phân lớp trắng → vàng → cam → đỏ → khói,
kèm méo nhiệt).

### 8.2 Chuyển cảnh — chọn theo quan hệ giữa hai cảnh

| Chuyển cảnh | Hình | Việc kể chuyện | Độ dài gợi ý |
|---|---|---|---|
| Hard cut (cắt thẳng) | Đổi tức thì | Trực tiếp, dứt khoát, nhịp nhanh | 0 |
| Fade (mờ dần) | Mờ về đen/trắng rồi mở | Kết thúc/bắt đầu đoạn, thời gian trôi | 0,5–1,5 giây |
| Dissolve (hoà tan) | A mờ đi đồng thời B hiện | Trôi mượt, liên tưởng, thời gian trôi | 0,5–2 giây |
| Flash white (chớp trắng) | Trắng toàn khung tức thì | Hồi tưởng, chấn động, chớp máy ảnh | 0,1–0,3 giây |
| Match cut (cắt nối hình) | Hình dạng/chuyển động của A nối tiếp sang B | Ẩn dụ, nhảy không gian mà mạch không đứt | Cần thiết kế điểm khớp từ tiền kỳ |
| Wipe (gạt) | Một đường/hình quét qua khung | Chuyển đoạn có phong cách | Theo nhịp quét |
| Morph (biến hình) | A biến dạng thành B | Sản phẩm tiến hoá, nhân vật biến đổi | Theo độ phức tạp biến dạng |
| Light leak (rò sáng) | Loé ống kính phủ khung | Mơ, hoài niệm, năng lượng | Phủ theo đỉnh loé |
| Glitch (nhiễu số) | Khung xé, tách màu RGB | Hỏng công nghệ, thế giới số | Ngắn, dứt khoát |
| Zoom transition (chuyển bằng zoom) | Đẩy vào/rút ra cực nhanh | Nhảy không gian, bùng năng lượng | Kèm mờ chuyển động |
| Hạt tan/hội tụ | Hình vỡ thành hạt hoặc hội tụ từ hạt | Biến mất/xuất hiện, phép thuật, dữ liệu | Theo mật độ hạt |
| Mask transition (che mặt nạ) | Một vật ở tiền cảnh lướt qua che kín khung | Đi theo cú máy, chuyển tự nhiên | Theo vật che |

Cây chọn nhanh theo quan hệ hai cảnh: thời gian liên tục,
cùng không gian → hard cut; nhảy thời gian ngắn → dissolve;
nhảy thời gian dài → fade; nhảy không gian nhưng cùng chủ
đề → match cut; logo/thương hiệu xuất hiện → rò sáng hoặc
hạt hội tụ; cảm giác công nghệ/sci-fi → glitch hoặc quét
hologram; sản phẩm lên đời → morph; cần chấn động đột ngột
→ chớp trắng. Lỗi kinh điển là cả video chỉ hard cut: chuyển
cảnh là một quyết định kể chuyện cho *từng* khớp nối, khớp
nối nào cũng phải có tên trong storyboard.

### 8.3 Phán đoán cách làm từng phần tử, và xếp lớp

Với mỗi phần tử cần hiệu ứng, VFX trả lời một câu: phần tử
này nên **sinh thẳng bằng model**, **dựng bằng code/render**
(trỏ về `code-filmmaking` khi là đồ hoạ lập trình được),
hay **ghép ở hậu kỳ** (trỏ về `ffmpeg-skill` cho phần lắp
ráp cơ học)? Phán đoán theo cây của khung gốc, dịch sang
bối cảnh nhà: phần tử có thật và dễ có sẵn (ảnh/video tư liệu
người dùng có quyền dùng) → dùng tư liệu thật làm nền hoặc
tham chiếu; phần tử không tồn tại trong thực tế (sinh vật,
công nghệ tưởng tượng) → sinh bằng model toàn phần; phần tử
trừu tượng/khái niệm → sinh + ghép hậu kỳ; logo/chữ/giao
diện → luôn là lớp ghép hậu kỳ riêng, không nướng vào hình
sinh (để còn sửa chữ được); trường hợp giữa → nền thật +
phần tử sinh phủ lên.

Kế hoạch xếp lớp (compositing layers) cho khung hình cuối,
tám lớp theo thứ tự dưới lên: (1) nền — tư liệu thật / môi
trường sinh / màu thuần; (2) hạt môi trường — bụi, tuyết,
mưa, sương; (3) chủ thể — nhân vật thật / sản phẩm sinh /
hỗn hợp; (4) hiệu ứng trên chủ thể — phát sáng, chất liệu;
(5) lớp giao diện/chữ — hologram, chữ, đồ hoạ dữ liệu; (6)
tiền cảnh — vật che tạo chiều sâu, khung trong khung; (7)
chỉnh màu toàn cục — LUT (bảng tra màu áp cho toàn khung)
và ánh xạ tông; (8) hoàn thiện hậu kỳ — hạt phim, tối góc
(vignette), bloom. Panel nào có hiệu ứng thì `vfx_notes`
ghi rõ nó chạm lớp nào, để khâu sinh và khâu ghép không
đoán.

### 8.4 Lỗi VFX hay mắc

- Gọi tên chất liệu mà không cho tham số → luôn kèm
  roughness/metalness/transparency khi chốt.
- Hạt phân bố đều hoàn hảo → hạt thật có cụm, có biến mật
  độ, đường đi ngẫu nhiên; "đều như rắc bằng máy" là dấu
  hiệu giả rõ nhất.
- Hologram quá hoàn hảo → cộng đường quét, lệch màu nhẹ,
  nhấp nháy ở viền; sự không hoàn hảo có kiểm soát mới làm
  hiệu ứng đáng tin.
- Sinh và ghép trộn nhau không kế hoạch → chạy phán đoán
  8.3 và ghi lớp cho từng phần tử trước khi sinh.
- Nhận làm hiệu ứng âm thanh → đó là việc của Sound
  Designer; VFX chỉ ghi chú hình.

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
vai Director, phỏng vấn người dùng theo mẫu vision ở 3.1,
không bỏ mục. Có video tham chiếu → chạy tiểu quy trình
9.2 trước khi chốt vision. Có nhắc tới một phong cách/case
cụ thể → nạp case tương ứng của nhà (thẻ case tích lũy, xem
mục 12) làm tham chiếu. Chốt xong: tách các trường cấu trúc
ra khỏi vision (đặc biệt là `has_characters`: có nhân vật →
`true`, không → `false`, chưa rõ → để trống và ghi là chưa
rõ, không đoán), ảnh tham chiếu người dùng đưa → đăng ký
`file_registry`. Cuối phase, nói lại toàn bộ tham số đã
chốt và chờ người dùng xác nhận mới sang Phase 2. Phase này
không giới hạn vòng — nó là làm rõ nhu cầu, kéo dài tới khi
hướng được xác nhận.

**Phase 2 — Nội dung (Writer → Director soát).** Writer
chọn cấu trúc (4.1), viết logline theo bàn bốn yếu tố (4.2),
dựng dàn cảnh kèm chức năng kể chuyện và đường cong cảm
xúc (4.3). Có nhân vật → lập `character_bible` ngay tại
phase này (4.5). Director soát theo 3.2–3.5. Duyệt → Phase
3; REJECT ở phase này thường nghĩa là vision phải viết lại
trước khi chạy lại.

**Phase 3 — Phát triển hình ảnh (Art Director → Director
soát).** Art Director dựng bảng màu từng cảnh kèm
`visual_cause` (5.1–5.2), định nghĩa không gian từng cảnh
(5.3), chọn phong cách (5.4), dịch nhân vật nếu có (5.5),
phủ lớp thế giới nếu là sci-fi/giả tưởng (5.6). Director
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
lượng thời lượng cho từng cảnh (4.4), đồng thời suy lớp phụ
đề từ thoại (phụ đề suy từ thoại phải khớp nguyên văn
thoại, hoặc ghi rõ là bản viết lại có chủ đích; phụ đề
thiết kế — thẻ mở đầu, khẩu hiệu — viết tay riêng) → DP
phủ lớp ống kính: cỡ cảnh, vận động, tiêu cự, phương án
sáng cho từng shot (mục 6). DP không sửa thoại; Writer
không đặt máy. Director soát: nhịp kịch bản có hợp không,
ngôn ngữ ống kính có khớp cảm xúc không, thoại có khớp
giọng hồ sơ nhân vật không, phụ đề có sai chữ/lệch thoại
không.

**Phase 5 — Hướng âm thanh (Sound Designer → Director
soát).** Sound Designer dựng nền âm và phong cách nhạc
từng cảnh, bản đồ hiệu ứng, tham số giọng kể, kế hoạch
khoảng lặng (mục 7). Cuối phase chốt **tuyến âm thanh**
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
gánh 0 đến nhiều dòng phụ đề). VFX nạp kỷ luật mục 8, ghi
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
  phân tích (lý do đo được ở mục 12.2); file lớn thì nén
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
  mục 12: mỗi cảnh một hàng, kèm frame minh hoạ. Bảng mổ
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
  cốt lõi chỉ thể loại này mới có (mục 11 trình bày theo
  từng thể loại).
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

Luật viết template (khi nhà tự tạo thể loại mới, mục
11.6): đặc trưng phải đo được ("độ kiểm soát ánh sáng
100%" mạnh hơn "ánh sáng rất tốt" cả trăm lần); mọi tham
số cho khoảng số cụ thể (nhiệt màu bằng K, tương phản bằng
tỉ lệ, thời lượng bằng giây); thứ tự vai xếp theo tầm quan
trọng thật, không viết "tất cả đều quan trọng"; cạm bẫy
phải đến từ lần làm thật đã vấp, không bịa cho đủ số.

## 11. Bốn scene template

### 11.1 studio-ad — quảng cáo quay trong studio

**Định vị.** Môi trường kiểm soát hoàn toàn: sáng, bố cục,
đạo cụ, diễn xuất đều thiết kế được đến từng khung. Vai ưu
tiên: DP (sáng + vị trí máy) > Art Director (màu + đạo cụ)
> Director (soát nhịp và độ rõ của thông điệp).

| Chiều | Đặc trưng |
|---|---|
| Không gian | Trong nhà/studio kiểm soát được, thường 1–3 bối cảnh dựng |
| Thời lượng | 15–90 giây, nhịp kiểm soát chính xác tới khung |
| Mục tiêu cốt lõi | Truyền thông điệp thương hiệu + tạo một điểm nhớ — không phải kể trọn một câu chuyện |
| Tỉ lệ thông tin | Hình 70% + thoại/lời kể 20% + chữ/logo 10% |

Tham số khác biệt: độ kiểm soát ánh sáng 100% (thể loại
duy nhất thiết kế được toàn bộ sáng; sci-fi phải mô phỏng,
product-demo hay dùng sáng tự nhiên); vị trí máy tự do
360° không bị không gian chặn; diễn xuất của người thật là
yếu tố cốt lõi (product-demo thường chỉ có tay/người vận
hành, sci-fi dùng nhân vật sinh); mọi đạo cụ đều là phần tử
thiết kế; nhịp chính xác tới khung theo chuẩn quảng cáo.

**Lĩnh vực chuyên biệt 1 — bố trí máy và sáng.** Sơ đồ
chuẩn: nền (phông thay được hoặc màn xanh) ở sau; hai sáng
viền từ sau-trên 45° hai bên; sáng chính từ bên-trước
30–45° hơi cao hơn chủ thể; sáng phụ đối diện bằng phản
quang hoặc hộp mềm công suất thấp; máy ở trước mặt hoặc
hơi lệch. Khuôn phương án sáng của thể loại: kiểu (trừ
sáng / ba điểm / sáng đều cao — high key / sáng trầm thấp —
low key), sáng chính là hộp mềm lớn hoặc vải bướm + đèn tụ,
5600K (cân bằng sáng ngày) hoặc 3200K (tông ấm), cường độ
100%; sáng phụ 25–50% để giữ tỉ lệ tương phản; sáng viền
50–75% — việc của nó là tách chủ thể khỏi nền, sản phẩm tối
màu thì bắt buộc có, nền trắng thì có thể bỏ; sáng nền
riêng để nền đều hoặc tạo chuyển màu, và nếu nền là màu
thương hiệu thì phải khớp mã màu thương hiệu chính xác;
cộng các nguồn sáng thực dụng trong khung làm động cơ.

**Lĩnh vực chuyên biệt 2 — vị trí máy chuẩn cho quảng cáo
sản phẩm/người:**

| Vị trí | Góc | Cỡ cảnh | Việc | Tỉ trọng |
|---|---|---|---|---|
| Hero shot (cú máy anh hùng) | Trước mặt, hơi cúi (từ trên xuống nhẹ) | Trung – cận | Góc đẹp nhất của sản phẩm, cú quan trọng nhất | 25–30% |
| Trình diễn 45° | Bên-trước 45° | Trung | Cho thấy độ dày và thiết kế mặt bên | 15–20% |
| Đặc tả chi tiết | Vi mô, trước mặt | Đại cận / insert | Chất liệu, tay nghề, tính năng then chốt | 20–25% |
| Cảnh sử dụng | Trước mặt / hơi bên | Trung – toàn | Sản phẩm đang được dùng thật | 15–20% |
| Hạ cánh thương hiệu | Trước mặt, trung tâm | — | Logo + sản phẩm + CTA | 5–10% |

**Lĩnh vực chuyên biệt 3 — đạo cụ và diễn xuất.** Đạo cụ
liệt kê theo loại: sản phẩm chính (1–3 bản cho các màu/
góc), đạo cụ nền tạo không khí, đạo cụ cầm tay để tương
tác, đạo cụ sáng (nguồn sáng nhìn thấy trong khung). Người
diễn: 1–3 người là đủ — quảng cáo studio không phải phim
quần chúng. Hai kiểu người diễn: người dùng sản phẩm (việc
là dùng/vận hành/trình diễn; trọng tâm là quan hệ tay –
sản phẩm, mặt không phải trọng tâm; trang phục trung tính,
đơn giản, không cướp chú ý khỏi sản phẩm) và người phát
ngôn thương hiệu (nhìn thẳng máy, truyền thông điệp; trọng
tâm là mặt + mắt + ngôn ngữ cơ thể; trang phục theo tông
thương hiệu hoặc màu tương phản). Chỉ đạo diễn xuất ghi
thành luật: hướng nhìn ưu tiên nhìn sản phẩm > nhìn máy >
nhìn xa, thời lượng nhìn thẳng máy không quá 20%; tốc độ
động tác chậm hơn bình thường 20% (hình quảng cáo cần được
*nhìn rõ*); tránh chớp mắt nhanh, nuốt nước bọt và các
động tác nhỏ khác — cận cảnh sẽ phóng đại chúng.

**Thông số vai theo thể loại:**

| Bảng | Giá trị |
|---|---|
| Ánh sáng | Nguồn chính là nguồn mềm lớn; tương phản 1:2–1:4; nhiệt màu 5600K |
| Đường cong cảm xúc | Khởi chậm → tăng dần → đỉnh ở cuối; 0–40% dựng nền, 40–80% tăng tốc, 20% cuối lao thẳng vào thương hiệu |
| Mật độ âm | Foley mức vừa (thao tác sản phẩm là chính); nền âm mức vừa; Design SFX thấp; âm UI thấp |
| Hình ảnh | Trung cảnh làm chính (sản phẩm/người chiếm 40–60% khung); chiều sâu bằng phân lớp nông (tiền mờ / trung nét / hậu mềm); đạo cụ cốt lõi: sản phẩm > đạo cụ cầm tay > đạo cụ nền, và bão hoà của đạo cụ nền phải thấp hơn màu sản phẩm; màu: màu thương hiệu + nền trung tính, tối đa 1 màu nhấn, lệch sắc độ toàn cục ≤ 20° (nghiêm); trọng tâm: ① sản phẩm → ② logo/chữ thương hiệu → ③ mặt/tay người diễn; cảm xúc không gian: kiểm soát, sạch, chính xác — mọi pixel đều được thiết kế, không phần tử ngẫu nhiên |

**Mẫu prompt sinh ảnh** (khung + ví dụ giữ dạng tiếng Anh
để nạp model): `[product description], [material], [angle] view, [lighting style] lighting, [color palette], [background style] background, [composition] composition, commercial advertising photography, [aspect ratio], 8K, studio quality` — ví dụ: "white ceramic coffee cup, matte surface, 45-degree three-quarter view, softbox key light with warm gold bounce fill, amber and cream palette, minimalist white background, rule of thirds composition (cup at right third), commercial advertising photography, 16:9, 8K, studio quality, product photography".

**Cạm bẫy:** sáng nhiều và tạp (bệnh điển hình của thể
loại này) → chốt một nguồn chính trước, còn lại chỉ bổ
sung; máy toàn góc trước mặt → góc 45° ít nhất 15%, đặc tả
ít nhất 20%; đạo cụ nền cướp vai chính → bão hoà của nền
phải dưới màu sản phẩm; người diễn diễn quá → động tác
chậm hơn 20%, mắt nhìn sản phẩm nhiều hơn nhìn máy; sản
phẩm quá nhỏ trong khung → ở hero shot sản phẩm chiếm
40–60% khung.

> **Khử trùng với skill nhà**: template này là *tiền kỳ*
> cho quảng cáo studio nói chung trong một dự án video
> sinh bất kỳ (ngang hoặc dọc, một phần của dự án lớn hơn
> cũng dùng được). Pipeline quảng cáo sản phẩm **dọc 9:16
> hoàn chỉnh** — hero lock, cổng nháp rẻ, hai cổng duyệt
> người, kỷ luật chi phí — là việc của skill
> `ad-video-automation`; dự án thuộc dạng đó thì chuyển
> hẳn sang skill đó, không chạy template này thay thế.

### 11.2 product-demo — trình diễn sản phẩm

**Định vị.** Sản phẩm là ngôi sao duy nhất. Mọi cú máy trả
lời hai câu: sản phẩm này *làm được gì*, và *vì sao bạn
cần nó*. Kể chuyện phục vụ trình diễn tính năng, trình
diễn tính năng phục vụ quyết định mua. Vai ưu tiên: Writer
(ánh xạ tính năng → kể chuyện) > DP (góc đẹp nhất của sản
phẩm) > VFX (hiệu ứng hình hoá tính năng) > Director (soát
độ rõ thông tin).

| Chiều | Đặc trưng |
|---|---|
| Không gian | Bàn trình diễn + bối cảnh sử dụng (studio + ít ngoại cảnh) |
| Thời lượng | 15–120 giây; mỗi tính năng trình diễn 3–8 giây |
| Mục tiêu cốt lõi | Khán giả hiểu tính năng → nảy ý muốn mua/dùng |
| Tỉ lệ thông tin | Hình sản phẩm 60% + chú thích/UI 20% + lời kể 20% |

Tham số khác biệt: sản phẩm là tiêu điểm duy nhất (chiếm
40–60% khung; người và nền đều là phụ); tồn tại phép **ánh
xạ tính năng → cú máy một-một** (thể loại duy nhất tổ chức
theo tính năng thay vì cảm xúc/kể chuyện); có công thức tỉ
lệ A-roll/B-roll chính xác; CTA bắt buộc phải thiết kế
điểm rơi; lớp chú thích/UI phủ lên hình rất nhiều (tên
tính năng, mũi tên, số liệu, so sánh) — các thể loại khác
gần như không dùng.

**Lĩnh vực chuyên biệt 1 — ánh xạ tính năng → cú máy.**
Mỗi tính năng = 1–2 cú máy riêng, theo loại tính năng:
ngoại hình/thiết kế → hero shot (45° + trước mặt) + đặc tả
chất liệu vi mô; vận hành/tương tác → cảnh sử dụng (trung
cảnh, tay vận hành sản phẩm) + đặc tả màn hình/giao diện;
hiệu quả/kết quả → so sánh trước–sau (chia khung hoặc hoà
tan); kích thước/cầm tay → cầm trên tay trình diễn + vật
tham chiếu môi trường để so tỉ lệ; tốc độ/hiệu năng → bám
theo động + lớp UI đếm giờ phủ lên; chất liệu/tay nghề →
trình diễn xoay vi mô + sáng phân cực chéo (cross-
polarized light — khử phản chiếu để thấy bề mặt thật).
Bảng ánh xạ ghi thành dữ kiện cho từng tính năng: tên, loại,
số cú, loại cú, thời lượng ước, vận động máy, lớp UI phủ,
chuyển cảnh vào, chuyển cảnh ra.

**Lĩnh vực chuyên biệt 2 — tỉ lệ A-roll/B-roll.** A-roll
là tuyến chính (sản phẩm trong khung: trình diễn, vận
hành, kết quả); B-roll là tuyến phụ dựng không khí và ngữ
cảnh (môi trường sử dụng, phản ứng người dùng, lát cắt lối
sống, chi tiết trang trí). Công thức theo độ dài: 15 giây
→ A 85% / B 15%; 30 giây → 70/30; 60 giây → 60/40; 90
giây trở lên → 50/50. B-roll đặt ở ba chỗ: giữa các đoạn
tính năng làm điểm thở, làm trạng thái "trước khi dùng"
trong so sánh, và làm đệm cảm xúc ngay trước CTA cuối.

**Lĩnh vực chuyên biệt 3 — điểm rơi CTA.** Theo độ dài:
15 giây → 1 CTA ở 12–15 giây; 30 giây → 1 CTA ở 25–30
giây, tuỳ chọn thêm một CTA báo trước ở 0–3 giây; 60 giây
→ 2 CTA: một CTA mềm ở 25–30 giây và một CTA cứng ở 55–60
giây. Ba loại CTA: cứng (logo + sản phẩm + câu lệnh hành
động + URL/mã — mọi sản phẩm đều dùng được), mềm (sản phẩm
+ một câu tagline, không lệnh mua trực tiếp — cho thương
hiệu và sản phẩm cao cấp), báo trước (2–3 giây đầu chớp
một câu treo kiểu "30 giây tới sẽ thay đổi cách bạn ___" —
cho bản trình diễn dài từ 60 giây).

**Lĩnh vực chuyên biệt 4 — ba khuôn kể:** (1) Vấn đề –
giải pháp: theo tỉ lệ ở bảng cấu trúc 4.1, đoạn đầu B-roll
làm chính để dựng nỗi đau, đoạn sản phẩm can thiệp là
A-roll dày nhất. (2) Tham quan tính năng (feature tour):
mở bằng hero shot 10% → tính năng 1 (20%, là tính năng
*đánh động nhất* — không nhất thiết quan trọng nhất) →
tính năng 2, 3, 4 mỗi cái 20% → CTA 10%. (3) Một ngày
cùng sản phẩm (day in the life): sáng 20% (lần dùng đầu)
→ ngày 40% (nhiều bối cảnh dùng liên tục, dựng montage)
→ chiều 20% (sản phẩm giúp làm thêm một việc "cộng thêm")
→ tối 20% (kết + hạ cánh thương hiệu); hợp sản phẩm đeo
theo người / dùng hằng ngày / lối sống.

**Thông số vai theo thể loại:**

| Bảng | Giá trị |
|---|---|
| Ánh sáng | Nhiều nguồn nhỏ từ nhiều góc — mọi mặt sản phẩm đều được định nghĩa; tương phản 1:2–1:3; 5600K + đèn nhấn theo màu sản phẩm |
| Đường cong cảm xúc | Chữ V (vấn đề → giải pháp): 0–30% đi xuống, 30% là điểm ngoặt bật lên, 70–100% giữ cao |
| Mật độ âm | Foley cao (mọi thao tác tính năng); nền âm thấp; Design SFX vừa (whoosh theo tính năng); âm UI vừa–cao |
| Hình ảnh | Sản phẩm trung tâm hoặc một phần ba; tiền cảnh **cấm che** (tính năng phải thấy trọn); nền tối giản trắng/đen/chuyển nhẹ; chiều sâu vi mô nông — mặt tiêu điểm của sản phẩm nét, ngoài tiêu điểm mềm dần, cấu trúc của chính sản phẩm làm manh mối chiều sâu; đạo cụ: sản phẩm (chủ tuyệt đối) > tay vận hành (chỉ làm tham chiếu tỉ lệ và tương tác) > không đạo cụ khác; màu: màu gốc của sản phẩm làm chủ + nền trung tính, cấm màu nhấn cướp màu sản phẩm, lệch sắc độ ≤ 15° (cực nghiêm); chất liệu ở mức vi mô — vân, đường nối, vát cạnh, điểm ảnh màn hình phải thấy được, tương phản chất liệu dùng để phân vùng tính năng; trọng tâm: ① điểm tính năng đang trình diễn → ② hình dạng tổng thể sản phẩm → ③ logo; tỉ lệ chiếm khung: hero shot ≥ 50%, đặc tả tính năng ≥ 70%, hạ cánh thương hiệu 30–40% |

**Mẫu prompt sinh ảnh**: `[product description], [feature state] state, [angle] view, [lighting type] lighting, product photography, clean background, [composition], commercial advertising quality, [aspect ratio], 8K` — ví dụ: "smartphone, screen showing weather app, 45-degree handheld view, softbox key light, product photography, pure white background with subtle shadow, rule of thirds composition (phone at left third), commercial advertising quality, 16:9, 8K".

**Cạm bẫy:** liệt kê tính năng thành danh sách không nhịp
→ mỗi tính năng một phương án cú máy riêng trong bảng ánh
xạ; A-roll 100% không điểm thở → chèn B-roll theo công
thức tỉ lệ; CTA đột ngột hoặc thiếu → thiết kế theo bảng
điểm rơi, CTA cứng là bắt buộc có; sản phẩm một góc duy
nhất → mỗi tính năng ít nhất đổi một góc (trước / 45° /
trên xuống / vi mô); trình diễn tính năng quá nhanh không
kịp nhìn → mỗi tính năng 3–8 giây, tính năng thao tác thì
thêm chuyển động chậm.

> **Khử trùng với skill nhà**: như 11.1 — template này là
> tiền kỳ trình diễn sản phẩm trong dự án video sinh nói
> chung. Quảng cáo sản phẩm dọc 9:16 trọn pipeline thuộc
> `ad-video-automation`; đừng dùng template này để thay
> hero lock và cổng duyệt của skill đó.

### 11.3 logo-animation — diễn hoạt logo

**Định vị.** 3–10 giây tác động thị giác thuần. Logo là
chủ thể duy nhất: chất liệu, chuyển động, ánh sáng và âm
thanh đều phục vụ một việc — làm dấu hiệu này được nhớ.
Vai ưu tiên: VFX (chất liệu + hạt + chuyển động) > Art
Director (khớp màu thương hiệu) > Sound Designer (nhịp âm
thanh).

| Chiều | Đặc trưng |
|---|---|
| Không gian | Không có không gian vật lý — không gian trừu tượng/đồ hoạ thuần; logo lơ lửng trong khoảng trống cũng được |
| Thời lượng | 3–10 giây. 3 giây = chuẩn, 5 giây = có kể chuyện, 8 giây = có cốt truyện |
| Mục tiêu cốt lõi | Cách logo xuất hiện tự nó thành ký ức thương hiệu |
| Tỉ lệ thông tin | Hình 100%. Không thoại, không lời kể, gần như không chữ (logo tự nó là chữ) |

Tham số khác biệt: tiêu điểm duy nhất (logo chiếm toàn bộ
sự chú ý, không nhân vật phụ); thời lượng cực ngắn — mỗi
khung đều có trọng lượng; **chất liệu chính là thông tin**
(kính → trong suốt/tinh tế, kim loại → vững, lỏng → biến
đổi — ở thể loại khác chất liệu chỉ là nền); nhịp là nhịp
thị giác – thính giác đồng bộ, không phải nhịp kể chuyện;
màu thương hiệu phải khớp chính xác, sai lệch màu là không
chấp nhận được (thể loại khác được linh hoạt hơn).

**Lĩnh vực chuyên biệt 1 — chất liệu → liên tưởng thương
hiệu.** Chọn chất liệu là chọn thông điệp:

| Chất liệu | Liên tưởng | Chuyển động gợi ý | Âm thanh gợi ý |
|---|---|---|---|
| Kính | Trong suốt, tinh tế, cao cấp, công nghệ | Ánh sáng khúc xạ quét qua + xoay chậm | Tiếng cao trong trẻo + cộng hưởng kính |
| Kim loại đánh bóng | Vững, tin cậy, cổ điển, quyền uy | Chớp phản xạ gương + đẩy thẳng vào | Cộng hưởng kim loại trầm + tiếng ù |
| Kim loại lỏng | Chảy, biến đổi, tương lai, AI | Từ lỏng hội tụ thành hình | Tiếng chảy lỏng + tiếng định hình kim loại |
| Hạt hội tụ | Dữ liệu, mạng lưới, phân tán, công nghệ | Vô số hạt từ bốn phía hội tụ thành logo | Tiếng hạt xào xạc → trầm khi hội tụ xong |
| Ống neon | Thời thượng, đời sống đêm, sáng tạo, trẻ | Sáng lên từng đoạn + nhấp nháy nhẹ | Tiếng dòng điện + ù neon |
| Đường sáng vẽ nét | Tốc độ, năng lượng, vận động, thi đấu | Chùm sáng chạy dọc nét logo | Whoosh + tiếng zing cao |
| Mực nước (ink) | Truyền thống, nghệ thuật, phương Đông, sưu tầm | Vệt mực loang thành hình | Tiếng bút quét giấy + tiếng giọt nước |
| Lửa | Đam mê, năng lượng, tái sinh, nhiệt | Lửa cháy thành hình → ổn định | Tiếng lửa lép bép + gầm trầm |

Cây chọn theo giá trị cốt lõi của thương hiệu: công nghệ/
đổi mới → kính / kim loại lỏng / hạt / hologram; truyền
thống/cổ điển → kim loại (bóng hoặc chải) / đá / gỗ; tốc
độ/vận động → đường sáng / lửa / kim loại; sang/cao cấp →
kim loại bóng + kính / hạt vàng; trẻ/thời thượng → neon /
glitch / lỏng; nghệ thuật/văn hoá → mực / vẽ tay / stop-
motion (hoạt hình tĩnh vật); tự nhiên/thân thiện môi
trường → hạt (lá/nước) / gỗ / ánh sáng-bóng.

**Lĩnh vực chuyên biệt 2 — nhịp ba chặng.** Mọi logo
animation 3–5 giây chạy theo: **kích hoạt** (0–30%: cái gì
gây ra sự xuất hiện — một vệt sáng quét, hạt từ mép bay
vào, nét bắt đầu chảy; bản chất là hỗn loạn → trật tự);
**thành hình** (30–70%: thân logo xuất hiện bằng cách của
chất liệu đã chọn — hội tụ, vẽ nét, đông đặc, từ mờ thành
rõ); **khẳng định** (70–100%: một cú quét sáng cuối hoặc
lần phản xạ cuối, rồi **giữ tĩnh 1–2 giây** để khán giả
kịp nhìn rõ). Tham số chuyển động tra nhanh: hội tụ (từ
bốn phía về trung tâm; 0,3–0,5 giây, nhanh trước chậm
sau), hiện dần (mờ/trong → rõ/đặc; 1–2 giây, ease-in-out —
tăng tốc êm ở hai đầu), lớn lên/vẽ nét (0,2–0,4 giây mỗi
đoạn), xoay (90–360°, ease-out — chậm dần khi về chính
diện), mở ra (từ nén/gấp thành mở; 0,5–1 giây), xung
(pulse — phình-xẹp nhẹ ±5%, 1–2 lần, 0,2 giây/lần, chỉ
dùng sau khi đã khẳng định), trôi khổng lồ (chuyển động
cực chậm gần như không thấy, kéo 3–5 giây — cho logo mang
sức nặng thương hiệu lớn). Khớp nhịp với tính cách thương
hiệu: nhanh/thể thao → tổng 3–4 giây, đường sáng + xung,
âm whoosh nhanh + va chạm; trầm/quyền uy → 6–8 giây, trôi
khổng lồ + hiện dần, ù trầm + cộng hưởng kim loại; thanh
lịch/cao cấp → 5–6 giây, kính xoay + quét sáng, tiếng cao
trong + đoạn dây ngắn; công nghệ/tương lai → 4–5 giây,
hạt hội tụ + hologram, âm số + glitch; sáng tạo/nghệ
thuật → nhịp không đều, mực/vẽ tay, âm hữu cơ + khoảng
lặng.

**Lĩnh vực chuyên biệt 3 — khớp màu thương hiệu.** Năm
luật: có sổ tay thương hiệu → dùng đúng hex trong sổ,
không tự chỉnh; người dùng chỉ nói tên màu ("đỏ") → chọn
sắc đỏ hợp chất liệu nhất trong hệ đó (kim loại dùng đỏ
sẫm, neon dùng đỏ hồng); nền là màu bổ sung của màu
thương hiệu hoặc trung tính (đen/trắng/xám sâu), không
được cướp logo; logo nhiều màu → nền bắt buộc thuần một
màu (đen hoặc trắng); logo một màu → nền được chuyển nhẹ
hoặc có vân tối nhưng bão hoà phải dưới logo. Kiểm tương
phản: logo sáng → nền tối; logo tối → nền sáng; logo nhiều
màu → nền đen là an toàn nhất; logo trắng → nền tối *có
kết cấu* (đen tuyền phẳng làm mất lớp); logo neon → nền
gần như đen hoàn toàn để hiệu ứng phát sáng đạt tối đa.

**Thông số vai theo thể loại:**

| Bảng | Giá trị |
|---|---|
| Ánh sáng | Một nguồn ngược mạnh + tiền cảnh tối (cảm giác bóng silhouette) hoặc sáng toàn phần; tương phản 1:8 (silhouette) hoặc 1:1 (sáng đều); nhiệt màu tự do theo RGB |
| Đường cong cảm xúc | Tăng liên tục một chiều 0–100% (kiểu tích năng lượng) |
| Mật độ âm | Foley: không; nền âm: thấp; Design SFX: cao (âm chất liệu + whoosh); âm UI: thấp |
| Hình ảnh | Logo trung tâm tuyệt đối, chiếm 50–70% khung; nền đen sâu hoặc màu thương hiệu thuần — không môi trường, không cảnh, không kể chuyện; chiều sâu kiểu 2.5D (thân logo có độ dày 3D, hạt/ánh sáng gợi trục sâu nhẹ) hoặc 2D phẳng thuần; đạo cụ: logo (chủ duy nhất) → hạt/ánh sáng/vân chất liệu (phụ); màu: màu thương hiệu ±10°, đen/trắng/vàng/bạc làm phụ, tối đa 2 màu; chất liệu: một hướng chất liệu chính cho cả cảnh, không trộn quá 2 loại; trọng tâm: ① trung tâm logo → ② chuyển động của chất liệu → ③ không có lớp thứ ba (3–10 giây không có thời gian nhìn lớp ba); độ thuần không gian: nhiễu bằng không — ngoài logo + chuyển động chất liệu + hạt, không tồn tại gì khác |

**Mẫu prompt sinh ảnh**: dạng chất liệu — `[material type] logo, [shape/brand name], [motion stage] stage, [lighting effect], [background], [brand palette], [aspect ratio], cinematic render, [resolution]`; ví dụ (hạt hội tụ): "golden particles converging into a logo mark, particles flying in from all four corners toward center, burst of light at the moment of convergence, deep black background with fine dust, gold and black palette, 16:9, cinematic render, 4K, particle simulation, volumetric lighting, golden dust". Dạng logo đặt trong cảnh (logo đặt trong một môi trường): `[environment], [logo description] at center of frame, [material], [interaction with environment light], [atmosphere], [aspect ratio]`; ví dụ: "cyberpunk rainy night street, giant holographic neon logo floating mid-air at center, blue-magenta palette, raindrops passing through the hologram creating scanline interference, wet ground reflecting the logo's light, 2.39:1, cinematic render".

**Cạm bẫy:** logo xuất hiện rồi biến ngay → chặng khẳng
định giữ tĩnh 1–2 giây là bắt buộc; chuyển động nhanh tới
mức không nhìn kịp → tổng thời lượng tối thiểu 3 giây, mỗi
chặng chuyển động ít nhất 0,5 giây; chất liệu lệch thông
điệp thương hiệu → tra bảng chất liệu → liên tưởng trước
khi chọn; sai màu thương hiệu → có hex thì khớp tuyệt
đối, nền không được làm lệch màu cảm nhận; âm thanh lệch
nhịp hình → điểm chạm (hit point) của âm phải khớp chính
xác khoảnh khắc logo thành hình; thiết kế quá tay tới mức
logo không đọc được → **tính dễ đọc của logo là ưu tiên
cao nhất**, mọi chuyển động và chất liệu phục vụ logo,
không che logo.

### 11.4 sci-fi — dựng một thế giới không có thật

**Định vị.** Dựng một thế giới không tồn tại và làm khán
giả tin nó có thật. Thử thách cốt lõi không phải "làm cho
hoành tráng" mà là **cảm giác có quy luật**: công nghệ, môi
trường và xã hội phải tự nhất quán. Vai ưu tiên: Art
Director (dựng thế giới) > VFX (ngôn ngữ hiệu ứng công
nghệ) > DP (thẩm mỹ khổng lồ + sáng đặc biệt) > Writer
(kể chuyện do thế giới thúc đẩy).

| Chiều | Đặc trưng |
|---|---|
| Không gian | Thế giới hư cấu — thành phố / hành tinh / trạm không gian / không gian ảo; không giới hạn vật lý, toàn bộ do tưởng tượng |
| Thời lượng | Không hạn chế; thường 60 giây trở lên (thế giới cần thời gian để dựng) |
| Mục tiêu cốt lõi | Khán giả tin thế giới này tồn tại + câu chuyện tiến được trong nó |
| Tỉ lệ thông tin | Môi trường/không khí 50% + nhân vật 25% + công nghệ/hiệu ứng 15% + thoại 10% |

Tham số khác biệt: mọi phần tử thị giác đều phải *phát
minh* và giữ nhất quán (thể loại khác dựa trên thế giới
thật, chỉ cần làm đẹp hơn); phải có luật công nghệ (không
tuỳ tiện — hôm nay hologram, mai máy đánh chữ cổ là vỡ
thế giới, trừ khi đó chính là thiết lập); cái đẹp cốt lõi
là **lạ hoá** (alienation — làm cho khác Trái Đất; studio-
ad tìm "Trái Đất đẹp hơn", product-demo tìm "nhìn rõ
nhất"); hạt khí quyển là bắt buộc để thế giới "sống"; trò
chơi tỉ lệ khổng lồ – tí hon là chữ ký thị giác của thể
loại.

**Lĩnh vực chuyên biệt 1 — tuyên bố trình độ công nghệ
(bắt buộc điền).** Trước khi dựng hình, chốt bằng dữ kiện:
kỷ nguyên (tương lai gần 20–50 năm / tương lai xa 100–500
năm / cực xa 1000+ năm / lịch sử khác / vũ trụ song song);
1–3 công nghệ định nghĩa thế giới; công nghệ lộ hay ẩn
(khắp nơi là màn hình và cáp / trông như tự nhiên / hỗn
hợp); nguồn năng lượng cho mọi công nghệ; cách con người
di chuyển; cách con người liên lạc; cách chữa trị/kéo dài
tuổi thọ.

**Checklist nhất quán công nghệ** — chạy đủ sáu trước khi
qua Phase 4: (1) năng lượng tự nhất quán — mọi công nghệ
cùng một logic năng lượng (không thể phi thuyền chạy năng
lượng hạt nhân còn điện thoại vẫn pin lithium kiểu cũ, trừ
khi đó là thiết lập có chủ đích và được ghi ra); (2) kênh
thông tin nhất quán — chọn một dạng chủ đạo (hologram khắp
nơi, hay kính AR, hay giấy) và giữ nó; (3) không "công
nghệ ma thuật" — mỗi phần tử công nghệ phải có một lời
giải thích *trong thế giới* ("vì ___ nên ___"; không cần
đúng vật lý thật, cần đứng được trong thế giới); (4) kiến
trúc khớp công nghệ — có phản trọng lực thì nhà không còn
là hộp chồng hộp; năng lượng khan hiếm thì kiến trúc thấp
và ngầm; (5) quan hệ người – công nghệ rõ: nhân vật quen
thuộc (không trầm trồ) hay công nghệ là hiếm (nhân vật
kính sợ); (6) không lẫn đồ cổ ngoài ý muốn — trừ thiết lập
lịch sử khác, không để phần tử thuộc kỷ nguyên khác lạc
vào.

**Lĩnh vực chuyên biệt 2 — lạ hoá và thang cường độ.**
Bảy đòn lạ hoá: trời không xanh (đổi màu trời — cam, tím,
xanh lá, đêm vĩnh viễn, nhiều mặt trăng); tỉ lệ sai (kiến
trúc/vật thể cực lớn hoặc cực nhỏ, người dưới 5% khung);
đường chân trời khác (cong như trong trạm không gian,
thành phố đứng không có chân trời, phẳng tuyệt đối);
trọng lực bất thường (vật trôi, nước chảy đứng, kiến trúc
phi trọng lực); ánh sáng không từ trên xuống (sáng đáy làm
chính, nhiều hướng, sáng sinh học, không bóng); luôn có
thứ gì đó đang bay (hạt là bắt buộc — tro, tuyết, bụi,
phấn, hạt dữ liệu); thực vật lạ (phát sáng nhân tạo, biến
dị khổng lồ, chất kim loại, hoặc không có cây). Thang
cường độ chọn trước và giữ cả dự án: **mức 1 — lạ nhẹ**
(Trái Đất phiên bản tương lai: trời vẫn xanh, nhà cao hơn,
thêm chút neon; hợp quảng cáo tương lai gần, thiết bị đeo);
**mức 2 — lạ vừa** (rõ ràng không phải Trái Đất nhưng còn
tham chiếu Trái Đất: trời cam, kiến trúc kim tự tháp
ngược; hợp quảng cáo cyberpunk, phim ngắn sáng tạo);
**mức 3 — lạ nặng** (thế giới hoàn toàn xa lạ: trời tím,
trọng lực một nửa, cây phát sáng; hợp phim sci-fi thuần,
phim khái niệm, bài tập dựng thế giới). Mặc định của
template là mức 2.

**Thông số vai theo thể loại:**

| Bảng | Giá trị |
|---|---|
| Ánh sáng | Sáng đáy/sáng bên làm chính, nhiều nhiệt màu trộn, nguồn cứng; tương phản 1:8–1:16; nhiệt màu hỗn hợp (lạnh neon + ấm môi trường) |
| Đường cong cảm xúc | Dạng sóng — nhiều lần lên xuống, mỗi đỉnh sau cao hơn đỉnh trước |
| Mật độ âm | Foley vừa; nền âm **cực cao** (nó là thành phần của thế giới); Design SFX cao (hologram, trường năng lượng); âm UI cao |
| Hình ảnh | Toàn cảnh làm chính (khổng lồ / thành phố / hành tinh lạ), người dưới 5% khung; tiền cảnh là lớp hạt (tro/bụi/hạt dữ liệu) viền khung; trung cảnh thường trống; chiều sâu bằng phối cảnh khí quyển (xa thì lạnh và nhạt dần) + tương phản tỉ lệ (người cực nhỏ bên kiến trúc cực lớn); đạo cụ cốt lõi: hình chiếu hologram / kiến trúc khổng lồ / nguồn sáng bất thường (đáy, sinh học) / thiết bị công nghệ; màu: chủ đạo lạnh (bạc titan, xanh băng, xanh thép), phụ là một điểm ấm duy nhất (cam bụi, hồng neon làm nhấn), lệch sắc độ được nới tới 45°; chất liệu: kim loại/bê tông/kính làm chính, nhấn cảm giác mòn — gỉ, bụi, graffiti (vẽ tường), đường quét không hoàn hảo; trọng tâm: ① vật khổng lồ/nguồn sáng → ② nhân vật → ③ hạt khí quyển; cường độ lạ hoá mặc định: mức 2 |

**Mẫu prompt sinh ảnh**: dựng thế giới — `[world description], [weather/atmosphere], [sky color] sky, [architecture style] architecture, [colossal/everyday] scale, [particle type] floating particles, [color] palette, sci-fi cinematic feel, wide format, [aspect ratio], 8K, cinematic render` — ví dụ: "cyberpunk future city, acid rain haze, dust-orange sky, colossal brutalist architecture, humans under 3% of frame, ash particles drifting, orange-black contrast palette, sci-fi cinematic feel, ultra-wide, 2.39:1, 8K, cinematic render, volumetric lighting, atmospheric perspective". Đặc tả phần tử công nghệ — `[tech object], [material], [glow type], [usage state], [environment interaction], sci-fi technology, [aspect ratio], cinematic close-up` — ví dụ: "holographic wristband, transparent glass and brushed metal, ice-blue edge glow, the instant a finger joint triggers the projection, semi-transparent data interface cast into the air with subtle scanlines, sci-fi technology, 16:9, cinematic close-up, holographic glow, scanlines, chromatic aberration".

**Cạm bẫy:** thế giới không nhất quán (hôm nay hologram
mai đánh chữ) → chạy checklist sáu mục trước khi đi tiếp;
dựa dẫm "neon = cyberpunk" → cyberpunk không chỉ có neon,
xương của nó là tương phản "công nghệ cao, đời sống thấp";
quên hạt khí quyển → mỗi cảnh sci-fi ít nhất một loại hạt
để môi trường sống; công nghệ quá hoàn hảo (hologram không
tì vết) → cộng đường quét, lệch màu, nhấp nháy như thực
hành đã kiểm chứng của thể loại; hình quá sạch, không dấu
vết đời sống → thế giới sci-fi cần độ thô: gỉ, bụi, vẽ
tường, mòn; nhân vật trầm trồ trước công nghệ thường ngày
→ trừ lần đầu nhìn thấy, công nghệ là đời thường của nhân
vật, không diễn "ngạc nhiên" mỗi lần.

### 11.5 Khuôn tạo scene type mới — từ `_TEMPLATE`

Khi dự án không khớp bốn thể loại trên (scene type =
custom), tạo template mới theo đúng giải phẫu ở mục 10,
điền đủ bảy khối trước khi dùng. Ba luật viết nhắc lại vì
hay bị phá nhất: tham số phải cụ thể đo được (cho khoảng
số, không cho tính từ); mỗi template phải có đủ 4–5 tham
số khác biệt viết dạng đối chiếu với thể loại khác; cạm
bẫy tối thiểu 3 cái và phải là lỗi cụ thể đã gặp thật.
Template mới lập xong được lưu cùng bộ template của skill
để dự án sau dùng lại — đây là một dạng tích lũy tài sản
giống cơ chế thẻ case: thể loại gặp lần hai không được
quyết lại từ đầu.


## 12. Lập case từ video — quy trình hợp lệ

Ngoài đường vào ở Phase 1 (mục 9.2, mổ video phục vụ một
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
  sau tra cứu (mục 9.1, bước nạp case tham chiếu).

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

## 13. Điểm hay đoán sai ở chương này

- **Dùng chương này thay tầng shot-list, hoặc ngược lại.**
  Tiền kỳ sâu quyết ở cấp dự án và cảnh (vai nào quyết cái
  gì, Creative Package gồm những gì); beat và shot list là
  tầng dưới ở `story-va-shot-list.md`. Nhảy thẳng từ ý
  tưởng sang shot list là thiếu tầng vai trò; dừng ở
  chương này mà không xuống shot list là gói không sinh
  được.
- **Để nhãn cảm xúc đứng một mình trong bảng màu và
  storyboard.** "Ấm áp", "ngột ngạt" không phải dữ kiện.
  Mọi nhãn cảm xúc phải có `visual_cause` — nguyên nhân
  thị giác cụ thể về hướng sáng, nhiệt màu, cường độ và
  khí quyển — đi kèm; Director bắt lỗi này đầu tiên ở điểm
  soát Phase 3.
- **Coi phân tích video tham chiếu là khôi phục được
  prompt gốc.** Không. Mổ video chỉ cho prompt *tương
  đương* và tóm tắt kỹ thuật; trình bày kết quả mổ như
  prompt gốc là bịa nguồn gốc. Cùng kỷ luật: chi tiết rút
  từ một lượt phân tích duy nhất chưa đối chiếu frame thì
  chưa phải sự thật — hallucination của mô hình phân tích
  là cạm bẫy đã đo được, không phải lo xa.
- **Mang template studio-ad/product-demo ra chạy thay
  pipeline quảng cáo dọc 9:16.** Hai template ở mục 11 là
  tiền kỳ cho dự án video sinh nói chung; quảng cáo sản
  phẩm dọc trọn gói (hero lock, cổng nháp rẻ, cổng duyệt)
  thuộc `ad-video-automation`. Chạy nhầm là mất đúng các
  cổng giữ tiền và giữ sản phẩm của skill đó.
- **Tự ý nới vòng sửa hoặc tự quyết ở cổng Phase 7.** Quá
  2 vòng trong một phase là phải APPROVE kèm điều kiện
  hoặc REJECT, không có REVISE lần ba; ở cổng Creative
  Package, người dùng chưa chọn một trong bốn lựa chọn thì
  gói chưa khoá — và kể cả đã khoá, quyền chạy lệnh tốn
  phí vẫn là quyết định riêng tại lượt chạy theo luật cổng
  tiền ở `SKILL.md`.
- **Lấy video tham chiếu bằng đường vòng khi không lấy
  được bằng đường hợp lệ.** Điều kiện đầu vào của cả hai
  quy trình mổ/lập case là video người dùng cung cấp hoặc
  có quyền cung cấp. Hai lần thử hợp lệ không được thì
  dừng và xin nguồn thay thế — không có ngoại lệ "chỉ lần
  này".
