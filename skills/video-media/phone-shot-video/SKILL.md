---
name: "phone-shot-video"
description: "Làm cho video AI sinh trông như chính nhân vật tự quay bằng smartphone: khoá góc nhìn người thứ nhất tự cầm điện thoại ở khoảng cách cánh tay trong toàn clip (cấm camera bên thứ ba, chân máy, cú máy điện ảnh), cộng lỗi cố ý có kiểm soát (controlled imperfection gồm rung tay nhẹ, lệch khung nhỏ, autofocus săn nét, phơi sáng trôi, méo ống kính camera trước; cấm beauty filter và color grading điện ảnh), chỉ dùng âm thanh diegetic thuộc thế giới trong cảnh và cấm nhạc nền, nhịp GRWM (get-ready-with-me) 30 giây với các biến câu mở đầu, câu kết và locale cùng luật thoại một ngôn ngữ thuần, khối danh tính bằng ảnh tham chiếu (identity reference block) phân biệt rõ ảnh danh tính với ảnh khung mở cảnh, và checklist QC nghịch thường là chỉ quay lại khi take trông quá hoàn hảo. Dùng bất cứ khi nào cần video AI sinh kiểu tự quay bằng điện thoại, shot on a phone, selfie POV, vlog selfie, GRWM, nội dung UGC-style trông như người dùng tự quay, hoặc cần shot list cho một buổi quay điện thoại thật theo cùng nhịp; luôn kèm..."
---
# Phone-Shot Video — video AI sinh trông như tự quay bằng điện thoại

> **Credits:** nanbada/muse-creative-skills (skill phone-shot-video) · MIT

> **Ghi công ý tưởng:** method "intentional imperfection" (lỗi cố ý — xem
> mục Khối kỹ thuật) của @_creatorzz_ trên X, 2026-10-07; skill gốc của
> nanbada đóng gói method đó thành các khối prompt dùng lại được. Văn bản
> MIT đầy đủ ở file `LICENSE` cạnh bên (Copyright (c) 2026 nanbada).

Triết lý của skill này là "phá xuống cho thật, đừng trang điểm cho đẹp":
một video AI sinh trông giả thường không phải vì thiếu chi tiết đẹp, mà vì
nó *quá hoàn hảo* — máy quay đứng yên tuyệt đối, ánh sáng không bao giờ
trôi, nét không bao giờ hụt. Người xem nhận ra đồ giả bằng chính sự hoàn
hảo đó. Skill này làm ngược lại: cộng thêm vào prompt một bộ **lỗi cố ý có
kiểm soát** (controlled imperfection — lỗi được thêm vào có chủ đích, có
liều lượng, để trông như quay thật) cùng một bộ khoá về góc quay và âm
thanh, để video sinh ra mang đúng dấu vết của một chiếc điện thoại được
chính nhân vật cầm trên tay.

Đây là một khối kỹ thuật khép kín, không phải pipeline sản xuất: nó chỉ lo
phần "trông như quay bằng điện thoại". Lên ý tưởng, kịch bản, prompt nền
cho generator (mô hình sinh video như Veo, Seedance, Kling) và khâu lắp
ráp thuộc các skill sản xuất khác của nhà; skill này gắn các khối của nó
vào *sau* phần mô tả cảnh/nhân vật mà các skill đó tạo ra.

## Khi nào dùng, khi nào không

- Dùng khi người dùng muốn video AI sinh **trông như tự quay bằng điện
  thoại**: vlog selfie, GRWM (get-ready-with-me — thể loại video "chuẩn
  bị cùng tôi": thức dậy, sửa soạn, chọn đồ, ra khỏi nhà), nội dung kiểu
  UGC (user-generated content — nội dung do người dùng tự quay, đối lập
  với quảng cáo sản xuất chuyên nghiệp), POV đời thường. Từ khoá kích
  hoạt tự nhiên: "quay bằng điện thoại", "như tự quay", "shot on a
  phone", "selfie vlog", "GRWM", "video trông thật như quay tay".
  (Trigger của bản gốc là một cụm từ tiếng Hàn; bản nhà thay bằng các
  trigger tiếng Việt/Anh ở trên.)
- Dùng được cả cho quay thật: cùng bộ nhịp cảnh (beats) này dùng làm
  shot list (danh sách cảnh quay) cho một buổi quay điện thoại thật.
- Không dùng cho video cần vẻ điện ảnh, quảng cáo sản phẩm trau chuốt,
  hay bất kỳ brief nào mà "hoàn hảo" là yêu cầu — kỹ thuật này cố ý đi
  ngược các yêu cầu đó.
- Không dùng để né hàng rào ở mục ngay dưới đây. Hàng rào đó là điều
  kiện tồn tại của skill, không phải tuỳ chọn.

## Hàng rào chống mạo danh — điều kiện tồn tại của skill

Kỹ thuật imperfection đi ngược hướng phát hiện nội dung AI, nên nó chỉ
được phép tồn tại trong thư viện nhà kèm hàng rào này, giữ nguyên ý
nguyên văn của bản gốc:

- **Cấm dùng kỹ thuật này để đóng giả người thật cho mục đích lừa dối**
  — ví dụ review giả, testimonial giả, hay một danh tính không được
  khai báo là AI. Brief nào có ý đồ đó thì dừng, không thực hiện.
- **Nhân vật AI giữ nhãn AI** (AI-generated label — nhãn khai báo nội
  dung do AI tạo) theo chính sách của từng nền tảng đăng tải. Không
  gỡ nhãn, không né nhãn, không chọn nền tảng chỉ vì nền tảng đó lỏng
  tay về nhãn.
- **Không bao giờ hứa kỹ thuật này cho ra kết quả "không phân biệt
  được với thật".** Báo đúng cái model thật sự sinh ra: chỗ nào còn lộ
  là AI thì nói rõ là còn lộ, không khẳng định quá mức, không lấy
  checklist QC ở dưới làm bằng chứng "đã qua mặt được người xem".

## Khối kỹ thuật cốt lõi

Toàn văn các khối prompt tiếng Anh (chép nguyên để gắn vào prompt) nằm ở
`references/grwm-video-blocks.md`. Thân skill này giữ bản tóm tắt để
quyết định nhanh; khi sinh thật thì luôn lấy khối nguyên văn ở reference,
không tự viết lại từ bản tóm tắt.

1. **Khoá góc nhìn người thứ nhất (selfie lock).** Nhân vật *tự cầm*
   điện thoại bằng tay mình, ở khoảng cách cánh tay (arm's length),
   trong toàn bộ clip — không một khung hình nào là máy ngoài quay cô
   ấy. **Cấm** camera bên thứ ba, chân máy (tripod), cú máy điện ảnh và
   mọi chuyển động máy kiểu chuyên nghiệp. Đây là khoá cứng nhất của
   skill: một cảnh lọt góc máy ngoài là hỏng cả ảo giác.
2. **Lỗi cố ý có kiểm soát (controlled imperfection).** Năm lỗi được kê
   đơn rõ ràng: rung tay nhẹ và chuyển động cánh tay tự nhiên; lệch
   khung nhỏ (framing imperfection); autofocus (lấy nét tự động) thỉnh
   thoảng "săn" nét — hụt nét rồi bắt lại; phơi sáng (exposure) trôi
   dao động tự nhiên; méo ống kính camera trước (front-camera lens
   distortion) ở mức thật. Và hai cấm đi kèm: **cấm beauty filter**
   (bộ lọc làm mịn da/đẹp da) và **cấm color grading điện ảnh** (chỉnh
   màu kiểu phim) — màu phải là màu điện thoại tự nhiên.
3. **Chỉ âm thanh diegetic.** Diegetic sound là âm thanh thuộc về thế
   giới bên trong cảnh — thứ nhân vật trong cảnh cũng nghe được: tiếng
   phòng yên, tiếng vải cọ, bước chân, ngăn kéo mở, tiếng phố xa vọng
   vào, room tone (tiếng nền đặc trưng của căn phòng). **Cấm nhạc nền**
   dưới mọi hình thức: nhạc là âm thanh ngoài cảnh, chèn vào là vỡ ảo
   giác ngay.
4. **Nhịp GRWM 30 giây.** Khung nhịp viết sẵn dạng khối có biến: mở đầu
   vừa thức dậy trong phòng ngủ, nói `{{opening_line}}`; cười, lia máy
   về phía tủ đồ rồi quay lại mặt; sửa tóc, trang điểm nhẹ trong lúc
   thỉnh thoảng nhìn vào camera; chọn đồ, đi lại trong phòng, chen các
   khoảnh khắc nhỏ tự nhiên (quên đồ, soi gương, cười, liếc đi chỗ
   khác); cầm túi, ra cửa, nói `{{closing_line}}`, cười và hạ điện
   thoại xuống kết thúc. `{{locale}}` là biến địa phương hoá (bối cảnh
   căn phòng, trang phục, lời thoại mẫu theo ngôn ngữ). **Luật thoại
   một ngôn ngữ thuần**: toàn bộ lời thoại trong một clip chỉ dùng một
   ngôn ngữ, bản địa hoá trọn vẹn, không bao giờ trộn hai ngôn ngữ.
   Thoại tiếng Việt cần đọc máy thì đi qua skill `vietnamese-pronunciation`
   của nhà trước khi tổng hợp.
5. **Identity reference block (khối danh tính bằng ảnh tham chiếu).**
   Khi có ảnh tham chiếu, thứ tự gắn là cố định: **gắn ảnh tham chiếu
   → khối danh tính → prompt chính**. Khối danh tính ra lệnh giữ nguyên
   đặc điểm khuôn mặt, dáng mặt, màu tóc, kiểu tóc của người trong ảnh
   xuyên suốt clip; nếu ảnh chứa nhiều góc nhìn thì đó là nhiều góc của
   *một* người, và trong video chỉ xuất hiện đúng một người đó. Phân
   biệt rạch ròi hai vai của ảnh: **ảnh danh tính** (identity
   reference — chỉ dùng để lấy danh tính nhân vật, không lấy bố cục,
   nền hay tư thế của nó) khác **ảnh khung mở cảnh** (start-image —
   khung hình đầu tiên của cảnh). Lẫn hai vai này là lỗi thường gặp
   nhất khi dùng ảnh tham chiếu.

## Quy trình làm việc

1. **Khoá danh tính trước tiên.** Dùng consistency lock (khoá nhất
   quán) của nhân vật trong dự án, hoặc ảnh tham chiếu + identity
   reference block ở reference. Không bao giờ thay đổi danh tính để
   lấy sự "đáng tin" — danh tính đứng yên, lỗi cố ý cộng vào xung
   quanh nó.
2. **Chọn cấu trúc nhịp.** Mặc định là nhịp GRWM 30 giây ở reference;
   brief khác (vlog đi chợ, unboxing selfie…) thì giữ nguyên các khoá
   ở mục trên và chỉ thay nội dung nhịp, giữ độ dài từng nhịp tương
   đương. Quá nhiều hành động trong một block (trang điểm + chọn đồ +
   lấy túi cùng lúc) là nguyên nhân hỏng thường gặp: rút gọn nhịp
   theo mẫu "sửa tóc → cầm túi → ra cửa" thay vì cố nhồi.
3. **Gắn các khối kỹ thuật bằng tiếng Anh** (camera/visual spec + audio
   spec, và identity block nếu có ảnh) vào *sau* phần mô tả
   cảnh/nhân vật trong prompt gửi generator. Khối prompt giữ tiếng
   Anh nguyên văn; giải thích cho người dùng thì bằng tiếng Việt.
4. **Thoại viết theo ngôn ngữ đích của nhân vật**, bản địa hoá trọn
   vẹn, không trộn ngôn ngữ (luật ở khối 4).
5. **QC bằng checklist imperfection** ở cuối reference. Tiêu chí ngược
   đời thường: **chỉ quay lại (reshoot) khi take trông "quá hoàn
   hảo"** — tức khi các lỗi được kê đơn *vắng mặt*. Take còn lỗi đúng
   đơn là take đạt, kể cả khi nó "xấu" theo chuẩn điện ảnh.

## Hợp đồng đầu ra và luật vận hành

- Đầu ra của skill là prompt đã gắn đủ khối kỹ thuật, sẵn sàng gửi
  generator; skill tự nó không sinh video và không gọi model nào.
- Trước khi sinh, xác nhận hai thứ trên màn hình/cấu hình của
  generator: độ dài đích (30 giây cho nhịp GRWM) và khả năng
  audio/thoại của model đích — thiếu một trong hai thì báo người dùng
  trước, không sinh rồi mới phát hiện.
- Skill này chỉ phủ kỹ thuật quay-bằng-điện-thọai; kế hoạch, series
  nhiều tập và lắp ráp hậu kỳ phối hợp với các skill sản xuất của nhà.
- Thân `SKILL.md` giữ gọn; toàn văn khối dùng thật nằm ở
  `references/grwm-video-blocks.md` — sửa khối thì sửa ở reference,
  không fork thêm một bản trong thân skill.

## Điểm agent hay đoán sai

- Prompt chữ "realistic" (thật) chung chung rồi kỳ vọng model tự hiểu —
  nguyên tắc gốc của skill là không bao giờ làm vậy: phải phân rã rõ
  *ai quay, quay bằng gì, quay thế nào* thành các lỗi và khoá cụ thể.
- Lén bỏ hàng rào chống mạo danh vì "brief này vô hại" — hàng rào là
  điều kiện tồn tại của skill; brief đóng giả người thật để lừa dối
  thì dừng, không thương lượng từng trường hợp.
- Hứa với người dùng rằng kết quả sẽ "không phân biệt được với thật"
  để trấn an — cấm tuyệt đối; báo đúng mức model sinh ra được.
- Để lọt một cảnh camera bên thứ ba hoặc một đoạn nhạc nền "cho vui" —
  cả hai đều phá vỡ khoá cốt lõi; phát hiện trong QC là phải sinh
  lại cảnh đó, không châm chước.
- Trộn hai ngôn ngữ trong thoại vì "nhân vật nói chen từ ngoại" —
  luật là một ngôn ngữ thuần, bản địa hoá trọn vẹn theo `{{locale}}`.
- Nhầm ảnh danh tính với ảnh khung mở cảnh: dùng ảnh tham chiếu làm
  khung mở sẽ kéo theo cả nền và tư thế của nó vào cảnh.
- QC theo phản xạ nghề cũ — chê take "rung, hụt nét" rồi đòi quay lại
  cho mượt: ở skill này rung và hụt nét là *đúng đơn*; chỉ quay lại
  khi take quá hoàn hảo.
- Tự viết lại các khối prompt tiếng Anh từ bản tóm tắt trong thân
  skill thay vì chép nguyên văn ở reference — khối nguyên văn là
  phần đã được hiệu chỉnh, viết lại là làm loãng nó.
