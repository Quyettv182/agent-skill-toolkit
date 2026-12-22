---
name: "budget-planning"
description: "Tính ngược từ mục tiêu doanh thu ra ngân sách quảng cáo rồi chia tiền đi đâu cho có kỷ luật: bộ công thức kinh tế đơn vị (CPL tối đa, ROAS hòa vốn, tỉ lệ LTV:CAC), bảng tính 3 kịch bản, phân bổ ngân sách theo bucket, kênh và giai đoạn với 10–15% dự phòng, và quy tắc tăng/cắt ngân sách bằng văn bản kèm ngưỡng DỪNG cho từng bước phễu. Dùng khi cần biết phải chi bao nhiêu để đạt mục tiêu doanh thu, CPL tối đa chịu được là bao nhiêu, ngân sách kỳ này chia kênh nào bao nhiêu, hay khi nào phải cắt một kênh đang đốt tiền"
---
# Kinh tế quảng cáo & ngân sách

> **Credits:** minhnv0807/ai-business-skills — skill `10-tinh-kpi-nguoc` + `61-budget-planning` · MIT
> **Bổ sung 2026-11-24:** mục 10 (lớp vận hành test — mã ô test, phán quyết 2× CPA, luật 72 giờ về tuổi dữ liệu, kiểm chính sách 4 nền tảng) rút từ skill `paid-ads` của boringmarketer/boring-marketing-skills · MIT · Hồ sơ: được lưu kèm trong thư viện cá nhân

Quảng cáo không bắt đầu bằng câu hỏi "chi bao nhiêu" mà bằng hai bài toán: **cần bao nhiêu tiền để đạt mục tiêu doanh thu** (tính ngược) và **chi đến đâu thì lỗ** (kinh tế đơn vị). Skill này gộp cả hai, cộng thêm kỷ luật chia tiền và quy tắc tăng/cắt viết thành văn bản — để quyết định cắt một kênh đang đốt tiền được đưa ra bằng con số đã chốt từ trước, không phải bằng cảm xúc giữa kỳ.


## Khi nào dùng, khi nào không

Dùng khi: đặt ngân sách cho một kỳ (tháng/quý/đợt cao điểm); kiểm tra một kế hoạch ads có khả thi không trước khi chạy đồng đầu tiên; quyết định tăng, giữ hay cắt ngân sách một kênh; tính điểm hòa vốn của một chiến dịch.

Không dùng cho:

- **Quảng cáo trong sàn** (Shopee/TikTok Shop Ads): đó là đất của `agency-cross-border-e-commerce-specialist`, nơi chi phí quảng cáo được quản bằng ACOS (tỉ lệ chi phí quảng cáo trên doanh thu ngay trên sàn, có sàn cứng theo biên gộp). Ranh giới cụ thể ở mục "Đối chiếu với ACOS sàn" bên dưới — hai skill bổ sung nhau, không thay nhau.
- Lập kế hoạch marketing tổng thể theo kỳ → `marketing-plan` (skill này là lớp con số tiền nằm dưới kế hoạch đó).
- Triển khai ngân sách thành media plan chi tiết từng campaign/adset → việc thực thi kênh.

## Từ viết tắt dùng trong skill (giải thích lần đầu)

- **AOV** (Average Order Value): giá trị trung bình của một đơn hàng.
- **Lead**: một khách tiềm năng đã để lại tín hiệu liên lạc được (tin nhắn, form, số điện thoại). **CPL** (Cost Per Lead): chi phí quảng cáo để có một lead. **CPMess**: chi phí cho một tin nhắn bắt đầu hội thoại.
- **ROAS** (Return On Ad Spend): doanh thu thu về trên mỗi đồng quảng cáo; ROAS 3x nghĩa là chi 1 đồng ads được 3 đồng doanh thu.
- **CAC** (Customer Acquisition Cost): tổng chi phí marketing để có được một khách hàng mới.
- **CPA** (Cost Per Acquisition): chi phí quảng cáo cho một chuyển đổi đích — một đơn với phễu bán hàng, một lead với phễu lead. "CPA mục tiêu" trong skill này là mức CPA tối đa còn có lãi, suy từ kinh tế đơn vị ở mục 3: với phễu lead nó chính là CPL mục tiêu; với phễu bán hàng, CPA hòa vốn = AOV × Biên đóng góp %, CPA mục tiêu = CPA hòa vốn / 1,5 (cùng hệ số an toàn như CPL).
- **LTV** (Lifetime Value): tổng lãi gộp một khách hàng mang lại trong suốt thời gian họ còn mua của shop.
- **Biên đóng góp trước ads**: phần tiền còn lại của mỗi đồng doanh thu sau khi trừ giá vốn và mọi chi phí biến đổi theo đơn (đóng gói, vận chuyển, cổng thanh toán, hoàn trả, và phí sàn nếu bán qua sàn). Đây là cái "nắp" thật sự cho chi phí quảng cáo — xem mục dưới.

## Thu thập đầu vào (hỏi tối đa 4 câu)

1. Mục tiêu là gì — doanh thu X/tháng, hay đã có sẵn ngân sách X và muốn biết ra được bao nhiêu đơn?
2. Sản phẩm và AOV hiện tại? Bán ở kênh nào (sàn, Facebook, trang riêng)?
3. **Biên đóng góp trước ads là bao nhiêu %?** Không có con số này thì dừng lại và tính nó trước — mọi công thức bên dưới đều vô nghĩa khi thiếu nó.
4. Kỳ chiến dịch dài bao lâu, có rơi vào mùa vụ đặc biệt không (Tết, 11.11, Valentine…)?

## Khung & phương pháp

### 1. Biên đóng góp — con số phải có trước mọi phép tính

```
Biên đóng góp trước ads = (Giá bán − giá vốn − chi phí biến đổi mỗi đơn) / Giá bán
```

Chi phí biến đổi gồm: đóng gói, vận chuyển phần shop chịu, phí cổng thanh toán, tỉ lệ hoàn trả quy đổi, và **phí sàn nếu đơn đi qua sàn**. Lỗi kinh điển là dùng biên lãi gộp thuần (chỉ trừ giá vốn): nó làm Max CPL và ROAS hòa vốn lạc quan giả, và shop sẽ "có lãi trên báo cáo" trong khi âm tiền thật.

### 2. Hai hướng tính

**Tính ngược** — từ doanh thu về ngân sách (dùng khi có mục tiêu):

```
Doanh thu mục tiêu / AOV            = Số đơn cần
Số đơn cần / Tỉ lệ chốt (lead→đơn)  = Số lead cần
Số lead cần / Tỉ lệ tin nhắn→lead   = Số tin nhắn cần
Số tin nhắn cần × CPMess dự kiến    = Ngân sách ads cần
```

**Tính xuôi** — từ ngân sách ra doanh thu (dùng khi ngân sách đã chốt): chạy ngược lại đúng chuỗi trên để ra số đơn và doanh thu dự kiến, rồi đối chiếu với điểm hòa vốn.

Phễu phải khớp với kênh thật: bán qua tin nhắn thì phễu là tin nhắn → lead → đơn; bán trên sàn thì bước "lead" thay bằng lượt click/truy cập gian hàng → đơn, và tỉ lệ chuyển đổi lấy từ số liệu gian hàng.

### 3. Bộ công thức kinh tế đơn vị

```
Max CPL (hòa vốn)    = (Doanh thu mục tiêu × Biên đóng góp %) / Số lead cần
CPL mục tiêu (có lãi) = Max CPL / 1,5
ROAS hòa vốn          = 1 / Biên đóng góp %
ROAS mục tiêu         = ROAS hòa vốn × 1,5   (biên an toàn)
Ngân sách ads cần     = Số lead cần × CPL mục tiêu
CAC                   = Tổng chi phí marketing / Số khách hàng mới
LTV                   = AOV × Số lần mua/năm × Số năm còn mua × Biên đóng góp %
Thời gian hoàn vốn    = CAC / Lãi gộp mỗi khách mỗi tháng
```

**Cách đọc nhanh:** CPL chạm Max CPL là hòa vốn, chạm CPL mục tiêu là có lãi. Nếu thị trường đang bán lead đắt hơn Max CPL của mình, kết luận đúng không phải "đổi creative" mà là **mô hình chưa chạy được bằng ads** — phải sửa giá, sửa AOV (bán kèm, combo) hoặc sửa biên đóng góp trước.

**Tỉ lệ LTV:CAC — quyết định có được scale (tăng ngân sách mạnh) hay không:**

| Tỉ lệ LTV:CAC | Ý nghĩa | Hành động |
|---|---|---|
| < 1:1 | Lỗ trên từng khách hàng | DỪNG scale. Sửa sản phẩm/giá trước |
| 1:1 – 3:1 | Hòa vốn đến khả thi | Tối ưu chuyển đổi, tăng AOV — chưa scale |
| > 3:1 | Khỏe | Bắt đầu scale có kiểm soát |
| > 5:1 | Rất tốt | Tăng ngân sách mạnh |

Thời gian hoàn vốn CAC nên dưới 6 tháng với doanh nghiệp nhỏ VN; dài hơn thì dù ROAS đẹp, dòng tiền vẫn bị kẹt.

**Ví dụ minh hoạ (giả định — phải thay bằng số thật của shop):** một shop quà tặng bán sổ kỷ niệm, AOV giả định $189, biên đóng góp trước ads giả định 55%, tỉ lệ chốt từ tin nhắn 15%, mục tiêu 500 đơn từ kênh ads ngoài sàn. Số tin nhắn cần = 500 / 15% ≈ 3.333. Max CPMess hòa vốn = (500 × 189 × 55%) / 3.333 ≈ $15,6; CPMess mục tiêu ≈ $10,4; ngân sách cần ≈ 3.333 × 10,4 ≈ $34,7 nghìn. ROAS hòa vốn = 1 / 0,55 ≈ 1,82x; ROAS mục tiêu ≈ 2,73x. Nếu CPMess thị trường lúc đó là $25 thì bài toán không chạy được ở AOV này — đó là tín hiệu quay về sửa offer, không phải tín hiệu tăng ngân sách.

### 4. Ba kịch bản và phân tích độ nhạy

Mọi bảng tính đều có 3 kịch bản: **Xấu** (CPMess cao hơn trung bình ~30%, các tỉ lệ chuyển đổi thấp hơn ~10–15%), **Cơ sở** (số trung bình), **Tốt** (CPMess thấp hơn ~20%, chuyển đổi cao hơn ~10–15%). Lập kế hoạch bằng số Cơ sở, dự phòng tâm thế bằng số Xấu, đặt mục tiêu phấn đấu bằng số Tốt.

Phân tích độ nhạy: tăng/giảm từng biến 10% và xem ngân sách đổi bao nhiêu. Kinh nghiệm từ khung gốc: CPMess tác động 1:1, còn mỗi tỉ lệ chuyển đổi trong phễu đều tác động gần tương đương nhau — nghĩa là cải thiện khâu tư vấn chốt đơn thường rẻ hơn nhiều so với việc cố mua traffic rẻ hơn.

### 5. Điểm hòa vốn của cả kỳ

```
Số đơn hòa vốn = Tổng chi phí cố định của kỳ / Biên đóng góp mỗi đơn (trước ads)
```

Tổng chi phí cố định gồm cả ngân sách ads, sản xuất nội dung, nhân sự marketing, công cụ, KOC. Dưới 50% số đơn dự kiến là an toàn; 50–80% là chật; trên 80% là rủi ro cao — giảm chi phí hoặc tăng AOV trước khi scale.

### 6. Phân bổ ngân sách

**Theo bucket (nhóm khoản chi)** — ngân sách marketing không chỉ là tiền ads:

| Bucket | % gợi ý | Ghi chú |
|---|---|---|
| Quảng cáo trả phí | 50–65% | Meta, TikTok, Google, Zalo |
| Sản xuất nội dung | 10–15% | Video, hình ảnh, copy |
| KOC / seeding | 5–10% | Chứng thực xã hội, nội dung người dùng |
| Công cụ / phần mềm | 2–5% | CRM, thiết kế, quản lý ads |
| **Dự phòng** | **10–15%** | Cơ hội bất ngờ hoặc sự cố — **không phân bổ trước** |

**Theo kênh:** kênh đã chứng minh hiệu quả giữ 60–70% ngân sách ads; kênh mới chỉ nhận 10–15% để kiểm chứng; retargeting (nhắm lại người đã tương tác) 10–15% — thường là phần ROAS cao nhất. Không bao giờ chia đều.

**Trong từng kênh — tỉ lệ test và scale:** Kiểm chứng (creative/tệp mới) 30% · Mở rộng (chiến dịch đã thắng) 50% · Nhắm lại 15% · Tệp tương tự (lookalike) 5%. Luôn giữ dòng kiểm chứng vì creative mệt rất nhanh.

**Theo giai đoạn chiến dịch** (khi chạy một đợt có mở đầu–cao trào): Gieo tò mò 15% (tuần 1) → Bùng nhẹ, kiểm chứng creative 20% (tuần 2) → Bùng mạnh, scale cái đã thắng 40% (tuần 3–4) → Duy trì, nhắm lại và nuôi khách cũ 25% (tuần 5 trở đi).

### 7. Quy tắc tăng / cắt — viết thành văn bản trước khi chạy

**Tăng ngân sách khi đủ cả hai điều kiện:** (1) ROAS trên 1,5 lần ROAS mục tiêu trong ít nhất 7 ngày liên tiếp, hoặc CPL dưới 0,7 lần CPL mục tiêu mà lượng vẫn đủ; (2) tệp chưa bão hòa (tần suất hiển thị với khách lạnh dưới ~2,5 trong 7 ngày). Mức tăng: **+20–30% mỗi lần, cách nhau ít nhất 72 giờ**. Tăng nhanh hơn làm thuật toán phân phối lại từ đầu và giá traffic đội lên.

**Cắt hoặc tạm dừng khi:**

| Điều kiện | Hành động |
|---|---|
| ROAS dưới ROAS hòa vốn liên tục 14 ngày, sau khi đã đủ dữ liệu | Đề xuất cắt kênh/chiến dịch, chuyển tiền sang kênh đang hiệu quả |
| CPL vượt 3 lần CPL mục tiêu, sau khi chi đã ≥ 3 lần chi phí mục tiêu cho một đơn | Đề xuất tạm dừng để người duyệt; thay creative/tệp trước khi bật lại |
| CPL vượt 1,5 lần mục tiêu kéo dài 7 ngày | Chỉ đổi creative/tệp — chưa dừng |
| Chi vượt 110% kế hoạch tháng | Khóa ngân sách ngày, rà lại toàn bộ phân bổ |
| Tần suất hiển thị quá cao kèm CTR giảm | Tệp đã bão hòa: thay creative hoặc mở rộng tệp, không tăng tiền |

Hai kỷ luật đi kèm: **không bao giờ tăng ngân sách khi CPL đang xấu** (sửa creative và đo lường trước), và **không phán xét chiến dịch khi chi chưa đủ ~3 lần chi phí mục tiêu cho một đơn** — trước mốc đó là tiền học, chưa phải kết luận.

### 8. Ngưỡng sức khỏe từng bước phễu

Khi ads đang chạy, kiểm theo nhịp ngày: bước nào chạm ngưỡng DỪNG thì xử lý bước đó trước, không đổ thêm tiền. Nguyên tắc đọc: nhiều bước cùng đỏ thì **sửa bước gần tiền nhất trước** (khâu chốt đơn), rồi lùi dần về đầu phễu — sửa CPL trước khi sửa tỉ lệ chốt là cách đốt tiền nhanh nhất.

| Chỉ số | Khỏe | Cảnh báo | DỪNG | Đọc chẩn đoán |
|---|---|---|---|---|
| CPL / CPMess | ≤ 1,0× mục tiêu | 1,0–1,5× mục tiêu | > 3,0× mục tiêu sau khi đủ dữ liệu | Xem quy tắc cắt ở mục 7 |
| ROAS | ≥ ROAS mục tiêu | < 0,8× ROAS hòa vốn | < ROAS hòa vốn | Rà offer và giá trước khi đổi creative |
| CTR (Meta) | ≥ 1,5% | < 0,8% | < 0,5% | Vấn đề ở hook/creative, không phải tệp |
| Tin nhắn → Lead | ≥ mức tham chiếu | Thấp hơn ~15% | Thấp hơn ~30% | Vấn đề ở tư vấn bán hàng, không phải ads |
| Lead → Đơn | Theo ngành | Thấp hơn rõ | Rất thấp | Vấn đề ở quy trình follow-up và tốc độ trả lời |

### 9. Đối chiếu với ACOS sàn (ranh giới với `agency-cross-border-e-commerce-specialist`)

- **ACOS** là chỉ số riêng của quảng cáo trong sàn: chi phí ads sàn / doanh thu trên sàn. Skill `agency-cross-border-e-commerce-specialist` quản ACOS theo biên gộp của từng SKU (mục tiêu tham chiếu ~25%, có sàn cứng: vượt biên thì tối ưu hoặc cắt).
- Skill này quản **kinh tế tổng**: ads ngoài sàn (Meta/TikTok/Google dẫn về sàn hoặc kênh riêng), ngân sách marketing toàn kỳ, và quyết định chia tiền giữa các kênh.
- Điểm giao nhau duy nhất: khi tính biên đóng góp cho một đơn đi qua sàn, **phí sàn phải được trừ vào chi phí biến đổi trước** rồi mới đưa vào công thức Max CPL / ROAS hòa vốn ở đây. Không dùng ROAS ngoài sàn để phán một chiến dịch trong sàn, và không dùng ACOS để phán ads ngoài sàn.

### 10. Lớp vận hành test — ô test, truy vết và phán quyết theo ô

Mục 1–9 trả lời "chi bao nhiêu, đến đâu thì lỗ". Lớp này trả lời phần còn lại: **test cái gì, theo đơn vị nào, và phán quyết ra sao khi số về**. Điều kiện tiên quyết: phải có CPA mục tiêu (hoặc CPL mục tiêu) suy từ mục 3 — không có con số đó thì mọi phán quyết theo ô đều là cảm tính.

**Mã ô test — quy ước đặt tên văn bản.** Mọi quảng cáo test đều thuộc một ô trong ma trận góc × định dạng, và mang mã ô ở cả ba nơi: tên file/tài sản, tên quảng cáo trong nền tảng, và tham số truy vết `utm_content = <mã ô>-v<phiên bản>` (ví dụ `MA-H2-B-v1`). Mã ô:

```
MA-H{1-4}-{A-C}
H1 = trực tiếp (nói thẳng claim/offer)      A = ảnh tĩnh
H2 = câu hỏi (nêu nỗi đau bằng lời khách)   B = video
H3 = bằng chứng (số liệu, review, kết quả)  C = carousel (nhiều thẻ)
H4 = ngược dòng (chống cách hiểu mặc định)
```

Không đổi tên, không tự chế mã ô giữa chừng — mã là sợi chỉ nối ý tưởng → quảng cáo → kết quả; đứt ở đâu thì vòng test đó mất khả năng học. Dòng chi tiêu nào trong bản xuất kết quả không khớp mã ô nào thì nêu ra như một lỗi kỷ luật đặt tên ("X đồng đã chi cho quảng cáo không thuộc ô test nào"), không lặng lẽ bỏ qua. Thứ tự test: **góc trước, định dạng sau, hook cuối cùng** — chốt điều quảng cáo *nói* trước khi chốt cách *đóng gói*; viết lại hook chỉ để tinh chỉnh một quảng cáo đã thắng. Góc chưa được chứng minh mà ngân sách nhỏ: vòng 1 để mỗi hàng hook mang một góc và giữ nguyên một định dạng cho kết quả đọc sạch; các định dạng còn lại đi vòng 2 sau góc thắng.

**Ngân sách test tối thiểu — tính bằng tỉ lệ, không bằng mốc tiền.** Đơn vị phán quyết là **2× CPA mục tiêu cho mỗi ô**: trước khi một ô chi đủ 2 lần CPA mục tiêu, kết quả của nó là nhiễu — ở mức chi đó, một ô "đúng chuẩn" lẽ ra đã sinh khoảng 2 chuyển đổi, nên 0 chuyển đổi mới *bắt đầu* có ý nghĩa. Hệ quả:

```
Ngân sách test tối thiểu cho một vòng phán quyết = Số ô × 2 × CPA mục tiêu
```

Ít ô ở mức chi thành thật luôn thắng nhiều ô ở mức chi loãng: ngân sách chỉ đủ rải mỏng cho 12 ô thì chọn 4–6 ô mà test, phần còn lại để vòng sau. (Quy tắc ~3× chi phí một đơn ở mục 7 áp cho phán quyết cấp chiến dịch/kênh; đơn vị 2× CPA ở đây áp cho phán quyết cấp ô — hai tầng không thay nhau.)

**Cấu trúc theo ngân sách — gộp để thuật toán học được.** Thuật toán đấu thầu học từ chuyển đổi của chính campaign (trên Meta, của chính nhóm quảng cáo). Chia một tài khoản nhỏ thành nhiều campaign là chia nhỏ tín hiệu học: mỗi mảnh nằm dưới ngưỡng học vĩnh viễn. Kỷ luật:

- Một campaign nhận **dưới ~30 chuyển đổi/tháng** thì mặc định **gộp một campaign có thể học được**; chỉ tách khi hai phần thật sự cần ngân sách riêng *và* mỗi phần vẫn đạt ~30 chuyển đổi/tháng. Chủ đề/dòng sản phẩm thuộc về nhóm quảng cáo — campaign là để tách ngân sách, không phải để "cho có tổ chức".
- Ngưỡng học tham chiếu của Meta: một nhóm quảng cáo cần khoảng **50 sự kiện tối ưu trong 7 ngày** sau lần sửa đáng kể gần nhất mới thoát pha học (con số do Meta công bố — giữ kèm nguồn này). Suy ra muốn học xong trong một tuần thì ngân sách phải cỡ 7× CPA mục tiêu mỗi ngày cho mỗi nhóm — gần như không tài khoản test nào có; đó chính là lý do phải gộp.
- Cấu trúc khởi điểm theo ngân sách ngày so với CPA mục tiêu: dưới ~1× CPA/ngày → 1 campaign, 1–2 nhóm quảng cáo, 4–6 ô; khoảng 1–3× CPA/ngày → 1 campaign, 2–3 nhóm, 6–9 ô; trên ~3× CPA/ngày → tối đa 2 campaign (khách lạnh + nhắm lại), chống tách thêm.
- Nếu campaign gộp đang mất hiển thị vì ngân sách (không phải vì hạng quảng cáo), nút thắt là tiền — không phải cấu trúc hay tệp.

**Phán quyết theo ô** (chỉ áp khi ô đã qua ngưỡng chi và dữ liệu đã đủ tuổi — xem luật 72 giờ bên dưới):

| Phán quyết | Điều kiện | Hành động |
|---|---|---|
| CHƯA ĐỦ DỮ LIỆU | Chi < 2× CPA mục tiêu | Chạy tiếp, không kết luận gì |
| CẮT | Chi ≥ 2× CPA mục tiêu mà 0 chuyển đổi; hoặc CPA > ~1,5× CPA hòa vốn và không có xu hướng cải thiện | Dừng ô; ghi lại phép tính trong phán quyết, không chỉ ghi nhãn "cắt" |
| SCALE | CPA ≤ CPA mục tiêu, xu hướng ổn định | Tăng ngân sách **+20–30%/ngày**, không nhân đôi — nhảy ngân sách lớn đặt lại pha học và kéo CPA của chính ô thắng lên (nhịp scale cấp ô này khác với nhịp tăng ngân sách cấp chiến dịch ở mục 7) |
| LẶP BIẾN THỂ | Đọc chéo ma trận: một hook thắng xuyên các định dạng, hoặc một định dạng thắng xuyên các hook | Hook thắng → làm định dạng mới cho hook đó; định dạng thắng → chạy các hook chưa test trong định dạng đó. Từ một ô thắng có hai nước đi: giữ góc đổi định dạng, hoặc giữ định dạng đổi hook (dòng đầu / 3 giây đầu) |
| LÀM MỚI | Ô từng thắng nhưng CPA leo dần: tần suất tăng + CTR giảm kéo dài 3+ ngày ở mức chi ổn định | Thay bằng creative khác biệt thật trên cùng góc thắng (góc mới hoặc định dạng mới) — tô lại màu hay cắt lại khung không tính là làm mới |

**Luật 72 giờ và cách đọc số nền tảng.** Từ khi các nền tảng mất tín hiệu theo dõi trực tiếp (iOS), một phần lớn chuyển đổi là **số mô hình hoá** — nền tảng ước lượng thống kê những chuyển đổi nó không còn đo trực tiếp được — và số còn được bổ sung ngược tới ~72 giờ. (Luật 72 giờ ở đây là về *tuổi dữ liệu*, khác với khoảng cách 72 giờ giữa các lần tăng ngân sách cấp chiến dịch ở mục 7.) Hệ quả vận hành:

- **Không phán quyết trên dữ liệu mới dưới 3 ngày** — số hôm qua luôn trông tệ hơn sự thật; trước khi chốt phán quyết phải lấy lại số mới nhất.
- Tin vào **xu hướng**, không tin con số tuyệt đối: CPA của hai ô so với nhau trong cùng một nền tảng thì đọc được, vì sai số mô hình hoá chia đều cho cả hai.
- Số nền tảng và số phân tích trang đích không bao giờ khớp nhau, và không bên nào "nói dối": nền tảng dùng cho so sánh tương đối giữa các ô; dữ liệu truy vết của mình (UTM theo ô, đơn thật) dùng để kiểm tra khối lượng tuyệt đối.
- Trước khi scale một campaign, kiểm tra chuyển đổi của nó có thật không: nếu phần lớn là hành động nền tảng tự ghi (gọi điện từ hồ sơ doanh nghiệp, tìm kiếm thương hiệu, chuyển đổi xem-qua) thì CPA đó là ý kiến của nền tảng, chưa phải sự thật — đối chiếu với mẫu số độc lập (đơn khách mới thật, nhật ký tin nhắn/cuộc gọi thật) trước khi tăng tiền.

**Kiểm chính sách quảng cáo 4 nền tảng — làm trước khi chạy, không chờ bị từ chối.** Đây là kiểm chính sách nền tảng, không phải rà soát pháp lý; ngành nhạy cảm (sức khỏe, tài chính, cam kết thu nhập…) đối chiếu thêm `vn-law-check`.

| Nền tảng | Điểm hay bắt người chạy nhất |
|---|---|
| Meta | Không khẳng định hay ngụ ý thuộc tính cá nhân của người xem (sức khỏe, tài chính, tuổi, tôn giáo…): câu "Bạn đang nợ nần?" bị gắn cờ vì nó ngụ ý nền tảng biết tài chính của người xem — viết lại ngôi thứ ba hoặc nói về tình trạng ("Nợ thẻ tín dụng, giải thích dễ hiểu"). Không ảnh trước/sau và kết quả phi thực tế (giảm X kg trong Y ngày, ảnh chụp màn hình thu nhập). Danh mục quảng cáo đặc biệt (tín dụng, việc làm, nhà ở, vấn đề xã hội/chính trị) phải khai báo ở cấp tài khoản — chạy không khai là rủi ro cấp tài khoản, không chỉ bị từ chối một quảng cáo |
| Google | Tính từ tuyệt đối ("tốt nhất", "số 1", "rẻ nhất") phải có kiểm chứng bên thứ ba thấy được trên trang đích — không có thì viết claim cụ thể của mình ("được 2.000 khách chấm 4,8/5" thắng "được đánh giá tốt nhất"). Không dùng tên thương hiệu đối thủ trong văn bản quảng cáo (đấu thầu từ khóa đối thủ thì được, dùng nhãn hiệu trong copy thì không). Ưu đãi trong quảng cáo phải tồn tại nguyên trạng trên trang đích; URL hiển thị phải khớp tên miền đích; tránh viết hoa quá mức và ký hiệu câu giật gân |
| LinkedIn | Chuẩn ngữ cảnh chuyên nghiệp: không cấu trúc clickbait; claim về ROI (tỉ suất hoàn vốn) phải có phương pháp hoặc chú thích; testimonial phải từ người xác định được. Chỉ cân nhắc khi là B2B có LTV thật — chi phí mỗi click của LinkedIn cao, ngân sách nhỏ test trên đó là test loãng |
| TikTok | Không phần tử giao diện giả hay tương tác giả; không watermark của nền tảng khác; người tổng hợp/AI phải khai báo; ngành bị quản lý có cổng độ tuổi. Quảng cáo TikTok phải giống nội dung gốc (quay bằng điện thoại, hook nói trong 2 giây đầu) — quảng cáo Meta cắt lại sang là định dạng đắt nhất trên TikTok |

**Hiệu chuẩn cho VN (thay cho các mốc tiền USD của bản gốc):**

- Mọi tầng ngân sách trong lớp này đều diễn đạt bằng **tỉ lệ theo CPA mục tiêu của chính shop** (bội số CPA/ngày, công thức số ô × 2 × CPA) — không có mốc tiền tuyệt đối nào được bê từ mặt bằng Mỹ sang. Mặt bằng CPA/CPMess tại VN lấy từ số thật của shop, hoặc từ số thị trường tại thời điểm chạy và ghi rõ nguồn.
- Ngân sách Meta tính bằng **đồng nguyên, không có đơn vị nhỏ kiểu xu/cent**: kỷ luật kiểm tra đơn vị trước khi gửi ngân sách phải viết theo bản VN — thừa một số 0 trong ngân sách VND là phóng đại gấp 10 lần theo từng số 0, và không có "lớp cent" nào hấp thụ bớt lỗi như với USD. Kiểm tra số chữ số của ngân sách ngày trước khi bấm chạy.
- **Shopee Ads và TikTok Shop (quảng cáo trong sàn):** kỷ luật *truy vết và phán quyết theo ô* ở mục này áp được cho việc test creative/thông điệp trong sàn ở mức nguyên tắc — đặt tên chiến dịch/nhóm theo mã ô để kết quả truy về đúng góc/hook, không phán quyết ô khi chi chưa đủ ngưỡng tương đương, không kết luận trên dữ liệu quá mới. Nhưng **phán quyết tiền trong sàn vẫn thuộc ACOS của `agency-cross-border-e-commerce-specialist`** (mục 9): không mang CPA ngoài sàn vào phán quảng cáo trong sàn, và ngược lại. Với một shop chạy ads trong sàn hằng ngày, đây là chỗ lớp vận hành test được dùng nhiều nhất — dùng phần truy vết/phán quyết, giữ nguyên hệ chỉ số của sàn.

## Quy trình chạy skill

1. Thu thập đầu vào (tối đa 4 câu ở trên); thiếu biên đóng góp thì tính nó trước, chưa chạy tiếp.
2. Chốt hướng tính: ngược (có mục tiêu doanh thu) hay xuôi (có sẵn ngân sách).
3. Tính kinh tế đơn vị: Max CPL, CPL mục tiêu, ROAS hòa vốn, ROAS mục tiêu, CAC, LTV:CAC, thời gian hoàn vốn. Đối chiếu Max CPL với giá lead/tin nhắn thị trường hiện tại — không khả thi thì dừng và nói rõ phải sửa biến nào.
4. Lập bảng 3 kịch bản + phân tích độ nhạy để biết biến nào đáng cải thiện nhất.
5. Tính điểm hòa vốn của kỳ và xếp mức rủi ro.
6. Phân bổ ngân sách: bucket → kênh → test/scale → giai đoạn (nếu là chiến dịch có đợt).
7. Viết quy tắc tăng/cắt kèm ngưỡng DỪNG cho từng bước phễu — có tên người duyệt cho quyết định cắt. Nếu kỳ có chạy test creative/góc mới: gán mã ô test cho mọi quảng cáo trước khi chạy và chốt ngân sách test theo công thức số ô × 2 × CPA mục tiêu (mục 10); kiểm chính sách nền tảng làm ở bước này, trước khi chạy.
8. Lập bảng theo dõi kế hoạch vs thực chi theo tháng; chốt nhịp rà soát: hằng ngày xem CPL/ROAS theo ngưỡng, hằng tuần áp quy tắc tăng/cắt, hằng tháng thay số tham chiếu bằng số thật của shop, hằng quý tính lại toàn bộ kinh tế đơn vị.
9. Khi kết quả test về: đối chiếu từng dòng chi tiêu về đúng mã ô và áp phán quyết theo ô ở mục 10 (chưa đủ dữ liệu / cắt / scale / lặp biến thể / làm mới) — không phán quyết trên dữ liệu mới dưới 72 giờ, và không lặng lẽ bỏ dòng chi tiêu không khớp mã ô nào.

## Kiểm chứng & giới hạn

- ⚠️ **Mọi con số benchmark trong khung gốc (tỉ lệ chuyển đổi theo ngành, khoảng CPMess/CPL theo kênh, % phân bổ theo ngành) là số tác giả repo tự công bố, CHƯA ĐƯỢC KIỂM CHỨNG độc lập.** Chỉ dùng chúng làm điểm khởi đầu khi shop chưa có số của mình, và luôn ghi nhãn "chưa kiểm chứng" khi trích vào bất kỳ bảng tính nào. Có số thật của shop thì bỏ benchmark ngay.
- Lớp vận hành test ở mục 10 là **bản chụp tại thời điểm thích nghi (2026-11-24)**: các ngưỡng cấu trúc (~50 sự kiện tối ưu/7 ngày của Meta, ~30 chuyển đổi/tháng) là con số nền tảng công bố hoặc quy ước vận hành tại thời điểm đó, và chi tiết chính sách/spec của 4 nền tảng thay đổi theo thời gian. Trước khi chạy quảng cáo thuộc ngành bị quản lý, hoặc khi nền tảng gắn cờ/từ chối, đối chiếu lại trang chính sách chính thức của nền tảng tại thời điểm chạy — không coi bảng chính sách trong skill là văn bản hiện hành vĩnh viễn.
- Mùa vụ làm giá traffic biến động mạnh (tham chiếu chưa kiểm chứng: Tết +30–50%, các đợt sale lớn +20–30%) — bảng tính cho kỳ rơi vào mùa vụ phải ghi chú và nới kịch bản Xấu.
- Hai tuần đầu của một kênh mới là chi phí học: chưa kết luận ROAS tháng đầu, và ROAS thường giảm khi scale vì tệp mở rộng chuyển đổi kém hơn tệp hẹp — đó là bình thường, không phải sự cố.
- Khung này không thay số liệu thật: mọi ngưỡng DỪNG đều có điều kiện "sau khi đủ dữ liệu" — áp ngưỡng lên dữ liệu quá mỏng sẽ giết nhầm chiến dịch đang học.

## Điểm agent hay đoán sai

- Dùng biên lãi gộp thuần (chỉ trừ giá vốn) thay cho biên đóng góp sau mọi chi phí biến đổi — Max CPL và ROAS hòa vốn sẽ lạc quan giả, shop đốt tiền mà tưởng có lãi. Bán qua sàn mà quên trừ phí sàn là biến thể phổ biến nhất của lỗi này.
- Trích benchmark VN của tác giả repo như số thật đã kiểm chứng, hoặc tiếp tục dùng benchmark sau khi shop đã có dữ liệu của chính mình.
- Tăng ngân sách khi CPL đang xấu với hy vọng "chạy nhiều sẽ rẻ" — quy tắc là sửa creative/đo lường trước; và tăng quá 30% một lần hoặc tăng dồn dập dưới 72 giờ.
- Trộn hai hệ chỉ số: lấy ROAS ngoài sàn phán chiến dịch trong sàn (đất của ACOS) hoặc ngược lại; hoặc cắt kênh theo một mốc cố định kiểu "ROAS dưới 2x là cắt" thay vì ROAS hòa vốn tính từ biên đóng góp của chính shop.
- Hứa ROAS cao ngay từ tuần 1, hoặc kết luận cắt kênh khi tổng chi chưa đạt ~3 lần chi phí mục tiêu cho một đơn — dữ liệu chưa đủ thì mọi kết luận đều là đoán.
- Cắt một ô test khi nó chưa chi đủ 2× CPA mục tiêu, hoặc phán quyết trên dữ liệu mới dưới 72 giờ (số nền tảng còn đang được bổ sung ngược và mô hình hoá) — cả hai đều là giết nhầm ô đang học. Nhầm hai "72 giờ" với nhau cũng là lỗi hay gặp: một cái là tuổi dữ liệu tối thiểu trước khi phán (mục 10), một cái là khoảng cách giữa các lần tăng ngân sách cấp chiến dịch (mục 7).
- Để quảng cáo chạy không có mã ô, hoặc tự ý đổi tên mã ô giữa vòng test — kết quả về không truy được về góc/hook/định dạng nào, và vòng test coi như không dạy được gì.
- Chia ngân sách nhỏ thành nhiều campaign cho "có tổ chức": mỗi mảnh đều dưới ~30 chuyển đổi/tháng nên không mảnh nào thoát được pha học. Gộp một campaign học được thắng cấu trúc đẹp.
- Bê mốc tiền USD của tài liệu nước ngoài (kiểu "dưới $50/ngày thì 4–6 ô") vào kế hoạch VN — mốc đúng phải suy từ CPA mục tiêu của chính shop theo tỉ lệ ở mục 10; và khi nhập ngân sách VND thì quên kiểm số chữ số — thừa một số 0 là ngân sách phóng đại gấp 10 lần.
