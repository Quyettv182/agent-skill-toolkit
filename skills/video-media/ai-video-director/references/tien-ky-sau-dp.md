# DP — chi tiết

> Nguồn: LuoJiangYong/muse-video-skill (MIT), thích nghi 2026-12-02. Quyết định/kỷ luật ống kính đầy đủ; kỷ luật cốt lõi ở `references/tien-ky-sau.md`, từ vựng camera ở `references/ngon-ngu-camera.md`.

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
