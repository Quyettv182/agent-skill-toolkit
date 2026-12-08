> Nguồn lát cắt: svenkatreddy/universal-video-skills (MIT, ghi công "Smarty") — thích nghi 2026-12-02 theo CHAT-LOC-lo-muse-video-2026-12-02.md
> Phần bổ sung ở mục 7 có nguồn riêng: LuoJiangYong/muse-video-skill (MIT) — ma trận 6 chiến lược, dịch ý từ tiếng Trung, ghi tại chỗ.

# Nhất quán nhân vật — kỹ thuật thực thi trên model ngoài

## 1. Chương này gắn ở đâu: dưới hợp đồng khoá của nhà

Lỗi dễ thấy nhất trong video AI: cùng một người trông như ba người khác nhau qua bốn
shot. Model không nhớ nhân vật của mình từ shot này sang shot kia — mỗi lần sinh bắt đầu
từ zero. Tính liên tục vì thế phải được *kỹ thuật hoá* bằng chữ, hình và ID không thay
đổi.

Skill `video-ui-design` của nhà đã có **consistency lock** (khoá nhất quán — một khối
mô tả nhân vật/sản phẩm dùng chung cấp dự án, mọi scene tham chiếu về đó thay vì chép
lại), kèm hai luật bất biến mang tính hợp đồng: sửa một scene không bao giờ đụng khoá
hay scene khác; sửa khoá là thay đổi toàn cục — phải cảnh báo và đánh dấu mọi scene đã
sinh là cần tạo lại.

Chương này **không thay hợp đồng đó**. Chương này là lớp kỹ thuật thực thi nằm *bên
dưới* nó, dành cho model sinh bên ngoài:

- Nhà có: khung khoá + luật sửa đổi (sửa khoá → vô hiệu hoá cảnh đã sinh).
- Chương này có: cách viết mô tả để model giữ được mặt, cách dùng ảnh tham chiếu, cách
  phân biệt ảnh danh tính với ảnh mở cảnh, và ma trận chiến lược khi một kỹ thuật là
  chưa đủ.
- Kiểm chứng sau sinh (mặt có trôi danh tính không) thuộc chương QA; chương này lo phần
  *trước và trong* khi sinh.

## 2. Quy trình 5 bước

1. **Đăng ký mọi thứ lặp lại.** Mọi nhân vật, sản phẩm, đạo cụ then chốt đều có asset ID
   (mã định danh tài sản) trước lần sinh đầu tiên — xem mục 3 về asset registry.
2. **Viết reference sheet.** Một mô tả chuẩn duy nhất cho mỗi tài sản: cụ thể về hình
   thể, và đóng băng — xem mục 4. Văn bản này được dán **nguyên văn** vào mọi prompt.
   Nguyên văn. Không "nói lại bằng lời của mình".
3. **Gắn ảnh tham chiếu ở nơi model cho phép.** Đầu vào bằng hình khoá danh tính tốt hơn
   chữ rất nhiều. Mức hỗ trợ của từng model xem ở chương model adapters.
4. **Trích dẫn, đừng mô tả lại.** Trong mọi shot-brief, ghi asset ID và dán mô tả đã
   đóng băng. Không bao giờ diễn giải lại, tóm tắt lại, hay "cải thiện" nó giữa dự án.
5. **Kiểm ở mọi khớp nối.** Đối chiếu danh tính tại từng điểm cắt giữa các shot (chi
   tiết ở chương QA). Trôi danh tính bắt được ở khớp nối là một lần quay lại; bắt được
   lúc giao hàng là thảm hoạ.

## 3. Asset registry — sổ đăng ký tài sản nhân vật

Asset registry là một file nhỏ (JSON hoặc bảng) liệt kê mọi tài sản lặp lại trong dự án,
trỏ tới mô tả chuẩn và ảnh tham chiếu của nó. Mọi prompt đều trích dẫn registry; không
có gì được mô tả lại từ trí nhớ.

```json
{
  "project": "night-market",
  "assets": [
    {
      "id": "mara-01",
      "type": "character",
      "description_ref": "reference-sheets.md#mara-01",
      "reference_images": ["assets/mara-front.png", "assets/mara-profile.png"],
      "notes": "copper bob must read at night; bomber jacket olive, not brown"
    },
    {
      "id": "umbrella-red-01",
      "type": "prop",
      "description_ref": "reference-sheets.md#umbrella-red-01",
      "reference_images": ["assets/umbrella.png"],
      "notes": "story-critical color pop; exact red matters"
    }
  ]
}
```

Để registry trong thư mục dự án, cạnh shot list. Bắt đầu nó tốn năm phút và tiết kiệm
hàng giờ "khoan, shot 2 dùng cái áo khoác nào ấy nhỉ".

### Cái gì được đăng ký

- **Nhân vật** xuất hiện trong hơn một shot.
- **Sản phẩm:** thứ được bán có ID ngay cả trong quảng cáo một shot, vì khách hàng sẽ
  đòi bản cắt thứ hai.
- **Đạo cụ then chốt của truyện:** chiếc ô đỏ, lá thư, chiếc chìa khoá. Cốt truyện để ý
  tới nó thì đăng ký nó.
- **Địa điểm** (với việc nhiều cảnh): chợ, con ngõ. Cùng một cách bày sạp, cùng biển
  neon.

### Kỷ luật registry

- **Trích dẫn bằng ID trong mọi brief.** `Subject: mara-01: [dán mô tả đã đóng băng]`.
  ID cho con người biết đó là tài sản nào; văn bản dán vào cho model biết nó trông thế
  nào.
- **Đổi là tăng phiên bản.** Áo khoác của Mara đổi giữa truyện thì đó là `mara-02`,
  không phải một lần sửa lén. Shot cũ tiếp tục trích dẫn `mara-01`.
- **Hình thắng chữ.** Một ảnh tham chiếu mặt thẳng và một ảnh nghiêng làm cho danh tính
  nhiều hơn một đoạn văn. Sinh hoặc chụp ảnh tham chiếu trước khi dự án bắt đầu, và tái
  dùng đúng những file đó ở mọi nơi model nhận đầu vào hình ảnh.
- **Rà registry ở Gate 3** (cổng khoá tài sản, xem chương `story-va-shot-list.md`).
  Không lần sinh nào bắt đầu cho đến khi mọi tài sản lặp lại có ID, mô tả đóng băng, và
  (khi có thể) ảnh tham chiếu.

## 4. Reference sheets — tờ mô tả chuẩn

Một tờ cho mỗi tài sản. Cụ thể về hình thể, và đóng băng. Đây là văn bản được dán nguyên
văn vào prompt, nên viết nó như một bản đặc tả (spec), không phải một câu chuyện.

### Mẫu tờ nhân vật

```
## mara-01

Face: 34, sharp jawline, straight nose, dark brown eyes, no glasses.
Hair: copper-red bob, straight, jaw-length, side part on the left.
Build: 5'7", lean, long stride.
Wardrobe (default): olive bomber jacket, black t-shirt, dark jeans, worn
  white sneakers. Small silver hoop earrings.
Distinguishing: faint scar through the left eyebrow.
Never: long hair, different jacket color, heavy makeup.
```

Chú ý: không tính cách, không tiểu sử, không tâm trạng. Tờ này trả lời câu hỏi "cô ấy
trông thế nào, đứng yên, dưới ánh sáng trung tính". Mọi thứ còn lại (tóc ướt, rách tay
áo, vẻ mặt hoảng sợ) thuộc về shot-brief, vì chúng thay đổi theo từng shot.

### Mẫu tờ sản phẩm

```
## bottle-apex-01

Matte black 500ml bottle, cylindrical, 24cm tall. Label: cream band,
  "APEX" in charcoal sans-serif, centered, no other text. Cap: brushed steel.
Never: glossy finish, visible logo variations, condensation (unless briefed).
```

Hình học, chất liệu, chữ trên nhãn và vị trí của nó, manh mối tỉ lệ. "Thứ được bán" xứng
đáng cùng mức nghiêm ngặt như một khuôn mặt — khán giả phát hiện sản phẩm trôi (drift —
sự thay đổi dần ngoài ý muốn qua các lần sinh) ngay lập tức.

### Luật viết tờ mô tả

- **Chỉ sự thật quan sát được.** Camera không nhìn thấy được thì không lên tờ.
- **Kể tên danh sách "không bao giờ" (never-list).** Ba bốn thứ model sẽ bịa sai (tóc
  dài, bề mặt bóng) bị cấm tường minh. Đây là bảo hiểm rẻ.
- **Một trang phục mặc định.** Nhân vật có thể thay đồ giữa truyện, nhưng tờ giữ bộ mặc
  định và thay đổi được tăng phiên bản (`mara-02`), không sửa tại chỗ.
- **Đủ ngắn để dán.** Tờ dài một trang thì không ai dán, và kỷ luật chết. Nhắm dưới 120
  từ cho mỗi tài sản.
- **Đóng băng ở Gate 3.** Sau khi khoá tài sản, tờ chỉ thay đổi bằng tăng phiên bản, kèm
  ghi chú lý do.

## 5. Hai loại ảnh tham chiếu — đừng lẫn

Đây là phân biệt mà các repo trong lô làm rõ và nhà chưa từng có:

- **Ảnh danh tính (identity reference):** ảnh dùng để khoá *khuôn mặt/hình dạng* của
  nhân vật — mặt thẳng, nghiêng, ánh sáng trung tính. Nó trả lời "đây là ai". Ảnh này đi
  cùng asset ID trong registry và được tái dùng xuyên dự án.
- **Ảnh khung mở cảnh (start-image / first-frame image):** ảnh dùng làm khung hình đầu
  tiên cho một shot image-to-video cụ thể. Nó trả lời "shot này bắt đầu từ đâu" — bố
  cục, tư thế, bối cảnh của riêng shot đó.

Lẫn hai vai này là lỗi thường gặp: lấy ảnh mở cảnh của một shot (đang cười, đang
nghiêng, ánh sáng màu) làm ảnh danh tính sẽ kéo cả tư thế và ánh sáng đó vào mọi shot
sau. Thứ tự gắn đúng khi viết prompt: **ảnh tham chiếu danh tính → khối mô tả danh tính
đã đóng băng → nội dung riêng của shot**.

## 6. Luật không uốn cong

- **Một mô tả, đóng băng.** Khoảnh khắc hai shot mô tả cùng một khuôn mặt khác nhau,
  mình có hai khuôn mặt. Sao chép–dán nguyên văn là một tính năng, không phải lười.
- **ID là hợp đồng.** `mara-01` nghĩa là mục trong registry, không phải "một phụ nữ hao
  hao Mara". Mô tả cần đổi thì đổi ở registry và tăng phiên bản — đừng sửa lén trong
  prompt.
- **Mô tả cái ổn định, không mô tả cái nhất thời.** Tờ tham chiếu giữ mặt, dáng, tóc,
  trang phục chủ đạo. Không biểu cảm, không tư thế, không ánh sáng — những thứ nhất thời
  sống trong shot-brief.
- **Sản phẩm cũng là nhân vật.** Một cái chai, một chiếc xe, một logo: cùng kỷ luật.
  Hình học, màu, vị trí nhãn: đóng băng và trích dẫn.
- **Càng ít tài sản lặp lại, liên tục càng tốt.** Mỗi nhân vật lặp lại thêm vào nhân bề
  mặt trôi lên nhiều lần. Thiết kế dàn nhân vật mà mình thật sự giữ nổi.

## 7. Ma trận 6 chiến lược — khi mô tả + ảnh tham chiếu chưa đủ

> Nguồn phần này: LuoJiangYong/muse-video-skill (MIT), file `references/media/character-consistency.md` — dịch ý từ tiếng Trung, không dịch nguyên văn. Điểm số và nhận định trung thực là của tác giả gốc; giữ nguyên tinh thần: **không chiến lược nào đạt 100%, và phải nói điều đó với người dùng trước, không hứa hẹn quá mức**. Theo tác giả, mức thực tế của cả bài toán là khoảng 70–80%.

Vì sao khó, nói gọn: model khuếch tán (diffusion model — họ model sinh hình bằng cách
khử nhiễu dần từ nhiễu ngẫu nhiên) về bản chất là lấy mẫu ngẫu nhiên. Cùng prompt + cùng
seed (hạt giống ngẫu nhiên — số khởi tạo quá trình sinh) + cùng thông số cho ra cùng một
hình; nhưng đổi tư thế, ống kính hay ánh sáng là seed mất tác dụng giữ nhân vật. Model
cũng không có khái niệm "ID nhân vật" — nó chỉ hiểu "phụ nữ tóc ngắn mắt xanh". Đổi độ
phân giải hay tỉ lệ khung còn làm mọi thứ lệch thêm.

Các chiều đánh giá một chiến lược: mặt, dáng người, tóc, trang phục, phụ kiện/dấu hiệu
riêng.

| # | Chiến lược | Nguyên lý | Mạnh nhất ở | Yếu / không có tác dụng | Chi phí | Đánh giá trung thực của tác giả |
|---|-----------|-----------|-------------|--------------------------|---------|-------------------------------|
| 1 | Seed cố định (seed fixing) | Cùng seed + prompt + thông số = cùng hình | Chạy lại *cùng một* hình khi chỉnh thông số sinh | Mặt, dáng, tóc, trang phục đều kém khi đổi prompt/tư thế | Zero | Đây không phải chiến lược giữ nhân vật — nó là chiến lược chạy lại cùng một tấm hình |
| 2 | IP-Adapter | Dùng một ảnh định trang của nhân vật làm "prompt bằng hình", ảnh hưởng kết quả sinh | Mặt và tóc: trung bình–cao; là phương án dùng chung được khuyên dùng nhất | Dáng: trung bình; trang phục: thấp (nó ảnh hưởng phong cách, không sao chép chính xác đồ vật) | Thấp — cần 1 ảnh tham chiếu chất lượng cao; trọng số gợi ý 0.6–0.8 (cao hơn thì quá khớp ảnh gốc, thấp hơn thì không thấy hiệu quả) | Tỷ lệ chất lượng/giá tốt nhất hiện nay cho bài toán này |
| 3 | FaceID / InstantID | Trích xuất face embedding (vector đặc trưng khuôn mặt) từ ảnh tham chiếu và tiêm vào quá trình sinh | Mặt: cao, chính xác ngũ quan hơn IP-Adapter rõ rệt | Dáng: thấp (chỉ lo mặt); trang phục: không có; tóc: trung bình–thấp | Thấp–trung bình — cần model trích xuất embedding + ảnh tham chiếu; trọng số gợi ý 0.8–1.0 | Chuyên cho mặt. Dùng kèm IP-Adapter cho kết quả tốt nhất |
| 4 | LoRA huấn luyện riêng | Huấn luyện một LoRA (bộ trọng số phụ nhẹ, huấn luyện thêm trên model nền cho một khái niệm cụ thể) bằng 10–30 ảnh của nhân vật | Mặt, tóc, trang phục: cao; dáng: trung bình–cao | Cần có sẵn nhiều ảnh nhiều góc của nhân vật trước khi huấn luyện — bài toán con gà quả trứng; đổi trang phục phải huấn luyện lại | Trung bình — 10–30 ảnh huấn luyện + khoảng 30 phút đến 2 giờ huấn luyện | Chất lượng tốt nhất trong sáu chiến lược. Đáng làm khi nhân vật xuất hiện từ 5 lần trở lên trong dự án nghiêm túc |
| 5 | Reference reroll (sinh lại rồi chọn bằng ảnh tham chiếu) | Không dùng kỹ thuật nào; sinh nhiều rồi tự chọn tấm trông giống nhân vật nhất | Tóc và trang phục: trung bình khi prompt định nghĩa chính xác | Mặt và dáng: trung bình–thấp, phụ thuộc vận may và số lượng sinh | Thấp về tiền, cao về lượt sinh + thời gian người chọn | Dùng được nhưng không được khuyên; hợp cảnh "gần giống là được", nguyên mẫu nhanh, ngân sách thấp, chỉ cần 2–3 hình |
| 6 | ControlNet + dẫn hướng nét/độ sâu | Dùng cùng một bản nét (line art) hoặc bản đồ độ sâu của nhân vật làm đầu vào điều khiển, ràng buộc đường viền và tư thế | Dáng người: cao (ràng buộc đường viền rất hiệu quả); trang phục: trung bình–cao nếu đường viền trang phục cố định | Mặt: trung bình–thấp (nó ràng buộc đường viền, không ràng buộc chi tiết mặt); tóc: trung bình | Thấp — cần bản nét/bản đồ độ sâu | Chuyên cho tư thế/đường viền. Phối hợp tốt với IP-Adapter |

### Cách phối hợp được tác giả khuyên

- **Dự án nghiêm túc:** LoRA (nếu có nguồn lực) + IP-Adapter cho xuyên shot + FaceID cho
  cận mặt.
- **Dự án thường:** IP-Adapter + prompt chính xác + reroll chọn tấm.
- **Nguyên mẫu nhanh:** prompt chính xác + reroll chọn tấm.

Ví dụ một vòng làm việc đầy đủ theo tác giả: (1) sinh một ảnh định trang (character key
visual — ảnh chuẩn của nhân vật dùng làm gốc tham chiếu) ở chất lượng tốt nhất; (2) dùng
chính ảnh đó làm ảnh tham chiếu cho IP-Adapter; (3) ở khâu phân cảnh, mọi panel có nhân
vật đều dùng IP-Adapter + cùng một ảnh tham chiếu; (4) shot cận mặt thì thêm FaceID; (5)
sau khi sinh, **người chọn** tấm nhất quán nhất — đừng giả định tấm đầu tiên là tấm tốt
nhất.

### Kỷ luật ghi trung thực giới hạn — bắt buộc

Khi chốt thiết kế nhân vật cho một dự án, phải báo người dùng bằng văn bản, theo mẫu ý
sau (điền số thật của dự án):

- Nhân vật sẽ xuất hiện [N] lần; mức nhất quán thực tế đạt được khoảng 70–80% với [chiến
  lược đã chọn + thông số].
- Mức nhất quán dự kiến theo chiều: mặt ≈ [cao/trung bình/thấp], trang phục ≈ [cao/trung
  bình/thấp] — lấy từ bảng ma trận ở trên, không tự nâng.
- Nếu cần cao hơn: phương án là huấn luyện LoRA riêng (cần 10–30 ảnh định trang + thời
  gian huấn luyện), hoặc ở khâu dựng cuối chọn những shot nhân vật nhất quán nhất để
  dùng.

Báo cáo cuối dự án cũng theo cùng kỷ luật: shot nào trôi danh tính thì nói rõ shot đó
trôi, không mô tả cả dự án là "nhất quán" khi chỉ một phần đạt.

## Điểm hay đoán sai ở chương này

- Tự viết lại mô tả nhân vật "cho hay hơn" ở từng shot thay vì dán nguyên văn bản đóng
  băng: đổi chữ là đổi mặt — đây là nguyên nhân trôi danh tính phổ biến nhất và hoàn
  toàn do người làm tự gây ra.
- Lấy ảnh mở cảnh của một shot làm ảnh danh tính cho cả dự án: hai loại ảnh có hai vai
  khác nhau (mục 5); lẫn vai sẽ kéo tư thế và ánh sáng của một shot vào mọi shot sau.
- Hứa với người dùng rằng nhân vật sẽ "giống hệt 100%" nhờ một chiến lược nào đó: chính
  nguồn của ma trận ở mục 7 chốt mức thực tế 70–80%, và kỷ luật của chương là báo giới
  hạn *trước* khi sinh, không chữa cháy sau.
- Cố giữ quá nhiều nhân vật lặp lại trong một dự án ngắn: mỗi nhân vật thêm vào nhân bề
  mặt trôi; dàn nhân vật phải ở mức giữ nổi bằng registry + ảnh tham chiếu thật sự có.
