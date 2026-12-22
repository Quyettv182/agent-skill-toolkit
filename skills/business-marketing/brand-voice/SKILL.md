---
name: "brand-voice"
description: "Dựng và duy trì hồ sơ giọng thương hiệu có bằng chứng kiểm chứng được: sáu chiều giọng, mỗi khẳng định về giọng đều trích được một exhibit (mẫu trích nguyên văn từ nội dung thật của thương hiệu) và phải qua bài kiểm dán-sang-đối-thủ. Gồm vòng kiểm giọng 3 vòng (viết thử, đối chiếu, sửa), chế độ dựng giọng nhanh từ 4 câu hỏi khi chưa có tư liệu, và kiểm tra trôi giọng cho nội dung đã đăng. Kèm danh sách dấu hiệu văn AI tiếng Việt xây mới dùng chung cho các skill nội dung. Dùng khi bắt đầu một dự án nội dung, khi bản thảo nghe chung chung hoặc 'như AI viết', khi nội dung phải đúng giọng một người/thương hiệu cụ thể, hoặc khi cần rà nội dung gần đây có còn đúng giọng không"
---
# Giọng thương hiệu

> **Credits:** boringmarketer/boring-marketing-skills — skill `brand-voice` · MIT

Skill này dựng một **hồ sơ giọng** đủ cụ thể để một người lạ chỉ cầm hồ sơ cũng viết được nội dung mà khán giả của thương hiệu nhận ra là của thương hiệu — và đủ chặt để mỗi dòng trong hồ sơ *loại trừ* được một điều gì đó. Phán đoán cốt lõi: khẳng định về giọng phải có bằng chứng và có thể bị bác bỏ, không phải lá số tử vi; và hồ sơ giọng chính xác lên nhờ vòng viết thử, không phải nhờ hỏi thêm.

Thuật ngữ dùng trong skill, giải thích lần đầu:

- **Exhibit (mẫu trích):** một đoạn trích *nguyên văn* 5–60 từ từ nội dung thật của thương hiệu, đánh mã E1, E2… Mọi khẳng định về giọng đều phải trỏ về ít nhất một exhibit. Trích dẫn lại bằng lời của agent là vô giá trị — diễn giải lại sẽ giặt giọng thật thành giọng model.
- **Luật có-thể-bác-bỏ (falsifiability):** một khẳng định về giọng chỉ được ở lại hồ sơ nếu nó (1) trích được exhibit đỡ lưng và (2) qua được bài kiểm dán-sang-đối-thủ. Khẳng định nào cũng đúng với mọi thương hiệu ("chân thành, gần gũi, tự tin mà khiêm tốn") thì không ràng buộc được ai — người cầm hồ sơ đó viết ra vẫn là văn chung chung như khi không có hồ sơ.
- **Bài kiểm dán-sang-đối-thủ (competitor-paste test):** tưởng tượng dán dòng khẳng định đó vào hồ sơ giọng của đối thủ trực tiếp nhất. Không ai thấy nó lạc chỗ → dòng đó là horoscope, xoá hoặc mài sắc. Qua được là: hành vi có tên gọi, thói quen đếm được, cụm từ riêng, neo tiểu sử, "kẻ thù" được nêu tên.
- **Trôi giọng (voice drift):** nội dung viết sau lệch dần khỏi hồ sơ — lệch từ vựng, lệch nhịp, hoặc nhiễm dấu hiệu văn AI — mà không ai nhận ra vì lệch từng chút một.
- **Dấu hiệu văn AI (AI tell):** mẫu từ/cụm/cấu trúc/nhịp mà văn do model sinh ra hay mang. Một dấu hiệu lẻ không kết luận được gì; **mật độ và sự đồng đều** mới là vấn đề.

## Khi nào dùng (When to Use)

- Người dùng bắt đầu một dự án nội dung và cần dựng hồ sơ giọng thương hiệu có bằng chứng kiểm chứng được, để người lạ cầm hồ sơ cũng viết đúng giọng.
- Bản thảo nghe chung chung hoặc 'như AI viết', hoặc nội dung phải đúng giọng một người/thương hiệu cụ thể.
- Người dùng cần rà nội dung gần đây có còn đúng giọng không (kiểm tra trôi giọng), hoặc dựng giọng nhanh từ 4 câu hỏi khi chưa có tư liệu.


## Vị trí trong hệ skill nhà

- Hồ sơ giọng sống cùng sản phẩm: đặt trong thư mục tài liệu của dự án/goal, cạnh file bối cảnh sản phẩm của `product-marketing` (ví dụ `files/ho-so-giong.md` trong thư mục goal của sản phẩm) — một file cho một sản phẩm/thương hiệu, không gộp chung. Định vị (`product-marketing`) quyết *đứng ở đâu và nói điều gì*; skill này quyết *nói bằng giọng nào*. Định vị là tiền lệ: giọng nổi loạn và giọng cố vấn đáng tin hạ cánh khác nhau trên mọi phổ.
- Các skill sản xuất nội dung đọc hồ sơ này trước khi viết: `direct-response-copy`, `landing-page`, `content-atomizer`, `creative`, và phần viết bài của `seo-content`.
- Danh sách dấu hiệu văn AI tiếng Việt là tài sản dùng chung, đặt tại `references/dau-hieu-van-ai-tieng-viet.md` của skill này. Đường trỏ chuẩn cho mọi skill khác: **"danh sách dấu hiệu văn AI tiếng Việt của `brand-voice`"** — `content-atomizer` (lint nội dung) và `seo-content` (khâu làm-người cho bài SEO) trỏ sang file này, không chép bản riêng.
- Khi người dùng sửa đầu ra viết theo hồ sơ giọng: áp dụng sửa, rồi biến nó thành bền theo vòng "gu" của `product-marketing` — lưu một gold case (bản mẫu đã duyệt) và 1–3 câu kiểm tra có/không vào cạnh file bối cảnh/hồ sơ giọng, lần viết sau tự đối chiếu trước khi bàn giao.

## Bốn chế độ

| Chế độ | Khi nào | Tín hiệu |
|---|---|---|
| **Trích xuất** | Đã có nội dung thương hiệu tự hào | Nội dung dán vào, đường dẫn file, "phân tích mấy bài này" |
| **Dựng nhanh** | Chưa có bề mặt nội dung nào, hoặc giọng cũ bị bỏ hẳn | "Tôi chưa có nội dung gì" và không có site/mạng xã hội để đào |
| **Thu thập** | Có bề mặt công khai đọc được (site, Page, kênh video) | URL trong tin nhắn, hoặc tên miền/handle tìm được trong file bối cảnh |
| **Kiểm tra trôi** | Đã có hồ sơ giọng lưu; muốn rà nội dung gần đây | "rà trôi giọng", "còn đúng giọng không", bài gần đây + hồ sơ sẵn có |

**Nguyên tắc chọn chế độ: trích xuất trước, phỏng vấn sau.** Nếu có bề mặt đọc được thì Thu thập là lượt đầu, kể cả khi người dùng nói "giúp tôi định nghĩa giọng" — đọc, trích xuất, trình bản hồ sơ nháp để sửa. Bốn câu hỏi của chế độ Dựng nhanh chỉ lấp đúng phần tư liệu không trả lời được (thường là hình mẫu-phủ-định và các lằn ranh cứng). Người có website đang sống không bao giờ phải ngồi trả lời một buổi phỏng vấn mà việc đọc trang đã thay được.

Nếu hồ sơ giọng đã tồn tại và yêu cầu không phải Kiểm tra trôi, đây là một lượt **cập nhật**: đọc hồ sơ cũ, áp thay đổi hoặc trích xuất lại trên bằng chứng mới, chạy Vòng kiểm giọng trên phần đã đổi, rồi lưu kèm tóm tắt 3 dòng về thay đổi (theo kỷ luật ghi file ở mục Hồ sơ giọng chuẩn).

Nếu không tìm được bề mặt nào và chế độ vẫn mơ hồ, hỏi đúng MỘT câu: "Anh có nội dung đã đăng nào nghe đúng giọng mình không, hay mình dựng từ đầu? (Có URL thì đưa em, em tự đọc.)"

**Trước khi viết hay cập nhật bất kỳ hồ sơ nào, nạp `references/luat-trich-xuat-giong.md`.** Luật có-thể-bác-bỏ, yêu cầu trích exhibit và bài kiểm dán-sang-đối-thủ trong đó là thước chất lượng cho từng dòng của hồ sơ.

## Sáu chiều của giọng

Mọi chế độ đều phân tích (hoặc kiến tạo) cùng sáu chiều. Đây là khung xương của hồ sơ.

1. **Sắc thái (tone):** vị trí trên năm phổ — Trang trọng ↔ Thân mật, Nghiêm túc ↔ Vui đùa, Kín đáo ↔ Táo bạo, Giản dị ↔ Tinh luyện, Ấm áp ↔ Thẳng thừng. Vị trí chỉ có ích khi kèm *cơ chế* ("thân mật ở cú pháp, không bao giờ ở dấu câu" thắng "khá thân mật").
2. **Từ vựng:** từ/cụm chữ ký và từ tự chế, từ cấm, mức thuật ngữ và thuật ngữ *hàm ý* điều gì (ngang hàng trong nghề hay người bán hàng), chính sách từ ngữ mạnh/tục.
3. **Nhịp:** phân bố độ dài câu (là *hỗn hợp*, không phải trung bình), hình dạng đoạn văn, cách dùng câu cụt, chỗ văn tăng tốc và chỗ chậm lại.
4. **Cấu trúc:** bài mở đầu thế nào (câu chuyện / khẳng định / câu hỏi), chuyển ý ra sao, kết thế nào (kêu gọi hành động / bỏ lửng / dừng lạnh), thói quen định dạng.
5. **Tính cách:** 3–4 nét hiện ra thành hành vi quan sát được trong văn: tự trào về *cái gì* cụ thể? tự tin *bằng cách nào*? thầy hay bạn ngang hàng? "Nước đi" lặp lại là gì?
6. **Góc nhìn & xưng hô:** tôi hay chúng tôi/shop, gọi người đọc thế nào, thế quan hệ (bạn ngang hàng đi trước một bước / người dẫn đường / người trong cuộc / kẻ nổi loạn).

## Chế độ: Trích xuất

Đầu vào: 3–5 mẫu nội dung người dùng coi là "đúng mình nhất": bài đăng, tin nhắn/email gửi khách, bản chép lời video, trang bán. Tổng dưới ~1.500 từ thì nói thẳng tư liệu quá mỏng để thấy mẫu đáng tin, và đề xuất Thu thập phần thiếu hoặc đi tiếp kèm cảnh báo.

Quy trình:

1. Đọc tất cả một lượt lấy cảm tổng thể, rồi đọc lại từng chiều một.
2. Vừa đọc vừa rút exhibit nguyên văn (mỗi exhibit 5–60 từ). Mọi mẫu hình tưởng thấy đều phải ghim vào một câu trích. Mục tiêu 10–20 exhibit.
3. Viết hồ sơ (mẫu ở mục Hồ sơ giọng chuẩn), trích mã exhibit theo luật có-thể-bác-bỏ.
4. Chạy Vòng kiểm giọng.

Điều phân biệt trích xuất tốt với trích xuất tầm thường: bản tầm thường mô tả nội dung *nói về cái gì*; bản tốt mô tả người viết *làm gì*. Nước đi lặp lại, điều họ không bao giờ làm, thói quen mà chính họ chắc không biết mình có. Không nêu được ba thói quen mà thương hiệu sẽ ngạc nhiên khi nghe đọc thành lời thì đọc lại tư liệu.

## Chế độ: Dựng nhanh từ 4 câu hỏi

Chưa có tư liệu thì đừng giả vờ có bằng 15 câu hỏi. Đa số câu trả lời bảng hỏi giọng thương hiệu là nhiễu khát vọng. Chỉ hỏi bốn câu thật sự ràng buộc được hồ sơ, suy luận phần còn lại, và để Vòng kiểm giọng bắt lỗi suy luận (người dùng phản ứng với ba đoạn mẫu rẻ hơn nhiều so với trả lời thêm mười một câu):

1. **Niềm tin nhận diện:** "Anh tin điều gì về lĩnh vực của mình mà đa số đối thủ không dám nói thành lời?" (Câu này thành xương sống. Giọng không có gì để khẳng định sẽ mặc định nhão.)
2. **Hình mẫu-phủ-định:** "Kể một thương hiệu/người sáng tạo mà anh KHÔNG muốn nghe giống. Cụ thể điều gì làm anh khó chịu?" (Không gian âm chẩn đoán tốt hơn khát vọng dương.)
3. **Giọng ngưỡng mộ:** "2–3 giọng anh ngưỡng mộ (bất kỳ lĩnh vực nào) và mỗi người có một thứ cụ thể anh muốn 'ăn cắp'."
4. **Khán giả:** "Anh đang nói với ai, và *họ* nói chuyện thế nào?" (Bỏ qua nếu file bối cảnh của `product-marketing` đã trả lời.)

Tuỳ chọn câu thứ năm khi bốn câu trên vẫn để trống thật sự: "Có lằn ranh cứng nào không: từ ngữ mạnh, hài hước, quan điểm nóng, emoji?"

Sau đó kiến tạo: suy phổ sắc thái từ niềm tin + hình mẫu-phủ-định, từ vựng từ cơ chế của giọng ngưỡng mộ + ngôn ngữ khán giả, nhịp và cấu trúc là suy luận tốt nhất từ chính văn phong người dùng trả lời bốn câu. Đánh dấu hồ sơ `Bằng chứng: HỎI-ĐÁP (exhibit chờ nội dung đăng đầu tiên)` và trích nguyên văn câu trả lời làm exhibit tạm. Chạy Vòng kiểm giọng — ở chế độ này vòng kiểm là bộ phận chịu lực, vì các đoạn mẫu là bằng chứng đầu tiên từng tồn tại.

## Chế độ: Thu thập từ bề mặt công khai

Một URL vào, một hồ sơ ra. Việc nghiên cứu là *làm thật*, không mô tả: đọc trực tiếp các bề mặt bằng công cụ đọc/fetch và tìm kiếm sẵn có của agent. Nguồn miễn phí mặc định là đường duy nhất — không có tầng công cụ thu thập trả phí nào trong bản thích nghi này.

| Nguồn | Bề mặt | Cách đọc |
|---|---|---|
| Website | Trang chủ, trang giới thiệu, 2–3 bài viết | Fetch từng trang |
| Bài đăng mạng xã hội | Facebook Page công khai, TikTok, Threads | Tìm handle trước; bề mặt khoá đăng nhập thì *ghi nhãn không đọc được* thay vì cố vượt |
| Giọng nói | Video YouTube/TikTok, podcast (bản chép lời) | Tìm "{thương hiệu/người sáng lập} podcast OR youtube", đọc bản chép lời |
| Ấn phẩm định kỳ | Kho lưu trữ công khai (Telegram channel công khai, bản tin trên site) | Đọc 2–3 số gần nhất |

Mỗi nguồn trả về một **gói bằng chứng có cấu trúc**, không phải văn xuôi:

```
LOẠI NGUỒN: {website|mạng xã hội|giọng nói|ấn phẩm}
NGUỒN: {URL đã đọc, số từ mỗi nguồn}
EXHIBIT: 8–15 câu trích nguyên văn (5–60 từ), đánh số, mỗi câu gắn URL nguồn
QUAN SÁT: ghi chú theo sáu chiều, mỗi quan sát trỏ số exhibit
KHOẢNG TRỐNG: cái không tìm được
```

**Bước gộp:** gán mã exhibit toàn cục (E1…En), rồi viết hồ sơ trích các mã đó. Phán đoán trọng số: bản chép lời giọng nói và bài đăng mạng xã hội là giọng thật; chữ trên website thường do người khác viết thuê. Khi nguồn mâu thuẫn, tin giọng nói/mạng xã hội và ghi mâu thuẫn vào hồ sơ — ghi chú đó tự nó đã hữu ích cho các skill viết sau. Tổng tư liệu dưới ~1.500 từ thì nói một dòng đã tìm được gì theo từng nguồn và lùi về Trích xuất (xin nội dung dán vào) hoặc Dựng nhanh.

Sau khi gộp, chỉ hỏi 2–3 câu lấp khoảng trống cho phần việc đọc không trả lời được (thường là: "có phần nào trong giọng hiện tại anh muốn *tiến hoá* chứ không giữ nguyên?" và "có từ nào anh yêu/ghét mà không hiện trên mặt công khai không?"). Rồi Vòng kiểm giọng. Dòng Bằng chứng của hồ sơ ghi `TRỰC TIẾP (n nguồn)`; trong báo cáo nói một lần bằng lời thường ("dựa trên 6 nguồn, khoảng 9.000 từ, đọc trực tiếp ngày …").

## Vòng kiểm giọng (Voice Test Loop) — 3 vòng viết thử

Chạy mặc định sau khi dựng hoặc cập nhật hồ sơ ở mọi chế độ, trước khi lưu: đây là cơ chế làm hồ sơ chính xác, và rẻ hơn hỏi thêm. Lượt chạy không có người phản ứng ngay (việc nền) thì vẫn sinh mẫu và đánh dấu vòng kiểm là "chờ phản ứng".

**Bước 1 — Sinh ba mẫu** chỉ dùng hồ sơ vừa viết:

1. **Mở đầu tin nhắn/email:** 3–4 câu, như gửi cho danh sách khách. Cách chào, nhịp, từ vựng, tính cách đều phải sống trong đó.
2. **Bài đăng mạng xã hội:** cho nền tảng thương hiệu hoạt động mạnh nhất, theo hàng nền tảng tương ứng trong bảng thích nghi của hồ sơ.
3. **Hero trang bán:** tiêu đề + dòng phụ + 1–2 câu đỡ. Giọng dưới áp lực bán hàng trực tiếp.

Ba mẫu phải thật sự viết bằng giọng của hồ sơ. Nếu mẫu nào cũng viết được mà không cần hồ sơ, hồ sơ đã hỏng trước khi người dùng kịp phản ứng — tự kiểm tra thầm điều này và sửa hồ sơ trước; chỉ trình những mẫu đã qua.

**Bước 2 — Trình và hỏi:** "Nghe có giống anh không? (1) Chuẩn: lưu. (2) Gần: cho em biết chỗ nào lệch. (3) Chưa đúng: chỉ em chỗ sai."

**Bước 3 — Xử lý phản ứng:**

- **Chuẩn** → lưu hồ sơ (mục Hồ sơ giọng chuẩn).
- **Gần** → hỏi cụ thể chỗ nào thấy lệch: sắc thái, từ vựng, nhịp, hay thứ khác. Chỉ sửa đúng các mục hồ sơ bị liên quan, sinh lại cả ba mẫu, trình lại.
- **Chưa đúng** → xin một ví dụ họ đã viết mà nghe ĐÚNG giọng, hoặc mô tả cụ thể chỗ hụt (quá trang trọng? quá an toàn? cố quá?). Có ví dụ thì chạy trích xuất tập trung trên ví dụ đó và dựng lại các mục gây lệch. Sinh lại cả ba mẫu, trình lại.

**Bước 4 — Trần vòng lặp:** sau 3 vòng chưa được xác nhận, dừng xoáy: đề xuất (a) lưu bản tốt nhất hiện tại (hồ sơ sẽ khá lên qua dùng thật, và skill nào dùng nó cũng sẽ làm lộ chỗ hụt), (b) một vòng tập trung nữa, hoặc (c) đổi chế độ (thường là Dựng nhanh → Trích xuất trên một ví dụ thật họ tin). Trình bày trung thực lựa chọn; vòng đoán thứ tư trở đi hiếm khi hội tụ.

## Hồ sơ giọng chuẩn

Lưu tại thư mục tài liệu của dự án/goal, cạnh file bối cảnh sản phẩm — ví dụ `files/ho-so-giong.md`. Markdown là nguồn sự thật duy nhất, không khối JSON. Mọi khẳng định trích exhibit theo `references/luat-trich-xuat-giong.md`. Dòng Bằng chứng, mã exhibit và phụ lục nằm trong file, không nằm trong chat. **Nạp `references/dau-hieu-van-ai-tieng-viet.md` trước khi viết mục TRÁNH — mục này bắt buộc trong mọi hồ sơ.**

```markdown
# Hồ sơ giọng — {Thương hiệu}
Cập nhật: {YYYY-MM-DD} · Chế độ: {Trích xuất|Dựng nhanh|Thu thập|Cập nhật} · Bằng chứng: {TRỰC TIẾP (n nguồn) | HỎI-ĐÁP}

## Tóm tắt giọng
{2–3 câu. Gặp giọng này thì cảm giác thế nào, và nước đi duy nhất làm nó dễ nhận ra.}

## Nét tính cách cốt lõi
- **{Nét, diễn đạt thành hành vi quan sát được}:** {nó làm gì trong văn} ({mã exhibit})
{3–4 nét. Mỗi nét phải qua bài kiểm dán-sang-đối-thủ.}

## Phổ sắc thái
| Chiều | Vị trí | Cơ chế + bằng chứng |
|---|---|---|
| Trang trọng ↔ Thân mật | {vị trí} | {nó hiện ra thế nào} ({E-…}) |
| Nghiêm túc ↔ Vui đùa | {vị trí} | … |
| Kín đáo ↔ Táo bạo | {vị trí} | … |
| Giản dị ↔ Tinh luyện | {vị trí} | … |
| Ấm áp ↔ Thẳng thừng | {vị trí} | … |

## Từ vựng
**Dùng:** {từ/cụm chữ ký, mỗi mục kèm khi nào dùng} ({E-…})
**Thuật ngữ:** {mức độ + thuật ngữ hàm ý gì với thương hiệu này} · **Từ ngữ mạnh:** {chính sách}

## TRÁNH  ← bắt buộc
**Cấm riêng của thương hiệu:** {từ/cụm thương hiệu này không bao giờ dùng, kèm vì sao} ({E-… hoặc hỏi-đáp})
**Dấu hiệu văn AI:** {10–20 mục từ references/dau-hieu-van-ai-tieng-viet.md dễ nhiễm nhất vào nội dung của thương hiệu này, liệt kê tường minh, cộng các dấu hiệu cấu trúc áp được: "không nhịp đoạn đều nhau, không liệt kê ba món chạy dài, không chuỗi từ nối mở đoạn" hoặc dấu hiệu nào áp dụng}

## Nhịp & cấu trúc
**Câu:** {hỗn hợp độ dài, không phải trung bình} ({E-…})
**Đoạn / Mở đầu / Kết / Định dạng:** {thói quen quan sát được} ({E-…})

## Góc nhìn & xưng hô
Ngôi thứ nhất: {tôi/chúng tôi/shop/xen kẽ} · Người đọc: {gọi thế nào} · Thế: {ngang hàng/dẫn đường/trong cuộc/nổi loạn} ({E-…})

## Thích nghi theo nền tảng
| Nền tảng | Lệch sắc thái | Ghi chú cấu trúc & độ dài |
|---|---|---|
| Facebook Page | | |
| TikTok (lời nói) | | |
| Telegram | | |
| Zalo OA | | |
| Shopee/TikTok Shop (mô tả sản phẩm) | | |
| Tin nhắn chăm sóc 1-1 | | |
| Email | | |

## Câu mẫu
**Đúng giọng:** {2–3 câu, rút từ hoặc mô phỏng exhibit}
**Lạc giọng:** {2–3 câu, mỗi câu kèm vì sao sai}

## Phụ lục bằng chứng
| Mã | Trích nguyên văn | Nguồn |
| E1 | "…" | {URL hoặc "hỏi-đáp"} |
{…mọi exhibit đã trích ở trên}
```

### Điền bảng thích nghi nền tảng: phán đoán, không phải mặc định mẫu

Cả bảy hàng đều bắt buộc (các skill nội dung, nhất là `content-atomizer`, đọc bảng này theo nền tảng). Nghĩ từng hàng riêng: một thương hiệu thân mật có thể *trang trọng hơn* trong tin nhắn chăm sóc 1-1, một thương hiệu trang trọng có thể thả lỏng trên TikTok. Phán đoán theo kênh:

- **Facebook Page:** phiên bản đầy đủ nhất của giọng ở dạng bài đăng — có không gian cho câu chuyện và nước đi đặc trưng.
- **TikTok (lời nói):** giọng NÓI — viết cho tai nghe, câu cụt và từ đệm tự nhiên, register của 3 giây hook đầu quan trọng hơn ở mọi nơi khác. Có exhibit giọng nói thì hàng này dựa vào chúng.
- **Telegram:** giọng của kênh sở hữu — trực tiếp, mật độ thông tin cao, ít trang trí; người đọc đã tự chọn theo dõi.
- **Zalo OA:** trang trọng hơn Page một nấc — đây là kênh chăm sóc và thông báo chính thức trong mắt khách VN.
- **Shopee/TikTok Shop:** giọng nén tối đa trong mô tả sản phẩm — thông số và cam kết giữ được lên trước, tính cách chỉ còn ở lựa chọn từ; tuân thủ chính sách sàn đứng trên giọng.
- **Tin nhắn chăm sóc 1-1:** ấm nhất, cá nhân nhất — khách đã cho số/đã nhắn trước; viết như nói với một người.
- **Email:** gần với tin nhắn 1-1 nhưng có cấu trúc thư; chỉ dùng khi sản phẩm thật sự có danh sách email.

### Kỷ luật ghi file

Theo kỷ luật của `product-marketing`: trước khi ghi đè hồ sơ đã có, lưu bản cũ vào `.history/` cạnh file (tên `<tên-file>.<YYYY-MM-DD>.md`), ghi một dòng changelog lên đầu file mới (đổi gì + vì sao), không bao giờ xoá lặng lẽ bản trong `.history/`. Cập nhật hồ sơ là lượt riêng có người duyệt — hồ sơ không tự làm mới từ web dưới mọi hình thức.

### Ví dụ mẫu (trích, trung tính)

Chế độ Trích xuất trên một shop quà tặng handmade do chủ shop tự viết bài: 12 bài Page, 3 video chép lời, trang mô tả Shopee. Trích để cho thấy chuẩn bằng chứng — hồ sơ thật điền đủ mọi mục:

```markdown
## Tóm tắt giọng
Nghe như người thợ làm sổ ngồi kể chuyện bên bàn làm việc: chi tiết vật liệu làm công việc
thuyết phục, khách xuất hiện bằng tên và dịp tặng thật, dị ứng với ngôn ngữ "quà tặng
cao cấp" của các shop lớn. Nước đi dễ nhận ra: mở bài bằng chi tiết của một đơn hàng thật
rồi mới nói về sản phẩm.

## Nét tính cách cốt lõi
- **Bằng chứng nằm ở chi tiết tay nghề:** nêu số mũi khâu, loại giấy, thời gian khô keo
  thay vì tính từ chất lượng, như "72 trang giấy kraft 180gsm, khâu tay từng cuốn" (E3);
  mở 2/3 video bằng cảnh tay đang làm, không bằng logo (E9).
- **Nói thẳng giới hạn:** tự nêu điều shop không làm được trước khi khách hỏi ("shop
  không nhận đơn gấp dưới 24 giờ, thà mất đơn còn hơn giao sổ chưa khô keo") (E5, E12).
  Không lần nào trong 12 bài dùng chữ "hoàn hảo".

## Phổ sắc thái (trích)
| Thân mật ở xưng hô, trang trọng ở cam kết | Xưng "shop – bạn" thân mật (E2, E7), nhưng
  mọi con số về thời gian giao và đổi trả đều viết đầy đủ, không viết tắt, không đùa (E5) |

## TRÁNH (trích)
**Cấm riêng:** "quà tặng cao cấp", "đẳng cấp", mọi cụm "hàng đầu" (hình mẫu-phủ-định
nêu trong hỏi-đáp). **Dấu hiệu văn AI:** "không chỉ là món quà, mà còn là…", mở đầu
"Trong thời đại…", liệt kê ba tính từ song hành, đoạn văn đều 2–3 câu.
```

Chú ý cái KHÔNG có ở đây: "đam mê mang lại món quà ý nghĩa", "thân thiện và chuyên nghiệp". Những dòng đó dán sang hồ sơ của bất kỳ đối thủ nào cũng không ai nhận ra — nên chúng không tồn tại trong hồ sơ này.

## Chế độ: Kiểm tra trôi giọng

Chế độ dùng lặp lại. Cần hồ sơ đã lưu; chưa có thì nói rõ và định tuyến sang Trích xuất/Thu thập.

Đầu vào: nội dung đã đăng gần đây (dán vào, đường dẫn file, hoặc URL để đọc). 3–10 mẫu là khoảng có ích; 1 mẫu là kiểm tra điểm, nói rõ như vậy.

Quy trình:

1. Nạp hồ sơ giọng và **nạp `references/dau-hieu-van-ai-tieng-viet.md`**.
2. Chấm mỗi mẫu theo cả sáu chiều, thang 1–10: 9–10 không phân biệt được với exhibit; 7–8 trôi từ vựng nhẹ; 5–6 lệch thấy rõ; ≤4 khán giả sẽ không gán cho thương hiệu này.
3. Với mỗi chiều dưới 8, trích đoạn đang trôi đặt CẠNH exhibit của hồ sơ mà nó vi phạm. Khẳng định trôi tuân theo cùng luật có-thể-bác-bỏ như khẳng định hồ sơ — cấm "cảm giác hơi lệch" mà không có hai câu trích kề nhau.
4. Gắn cờ riêng phần nhiễm văn AI: bất kỳ cụm 3+ dấu hiệu từ danh sách tiếng Việt trong cùng một mẫu, trích dẫn cụ thể.
5. Phán quyết cho từng mẫu và tổng thể: **khớp / đang trôi / lạc giọng**.
6. Câu phán đoán quan trọng: trôi này là *suy thoái* hay *tiến hoá*? Trôi nhất quán ở mọi mẫu theo cùng một hướng thường nghĩa là giọng đã tiến hoá — đề xuất cập nhật hồ sơ theo thực tế (đó là luồng cập nhật, cần người dùng xác nhận hướng mới là có chủ đích). Trôi loạn hướng nghĩa là thiếu nhất quán — hồ sơ đứng yên, nội dung cần sửa.

Ghi báo cáo trôi vào thư mục tài liệu của sản phẩm (ví dụ `files/kiem-tra-giong/{YYYY-MM-DD}-bao-cao.md`): điểm theo chiều từng mẫu, ví dụ trôi đặt kề nhau, cờ văn AI, phán quyết, hành động khuyến nghị. Trong chat chỉ mang phán quyết, hai-ba ví dụ kề nhau tệ nhất và hành động — không mang bảng điểm.

## Đầu ra của một lượt

1. Tiêu đề `## HỒ SƠ GIỌNG: {Thương hiệu}`, một dòng ngày và hồ sơ này dùng cho việc gì.
2. Dạng ngắn: tóm tắt giọng, các nét tính cách, vị trí phổ sắc thái và danh sách TRÁNH, kèm một câu trích nguyên văn ở chỗ khẳng định cần được làm cụ thể. Mã exhibit, phụ lục và bảng nền tảng ở lại trong file. Với Kiểm tra trôi: phán quyết, ví dụ tệ nhất, hành động. Độ dài tham chiếu của file hồ sơ: ~1.200–2.500 từ kể cả exhibit.
3. **Nguồn và giả định** (tối đa 10 dòng, lời thường): hồ sơ dựa trên gì ("6 nguồn, khoảng 9.000 từ, đọc trực tiếp ngày …" hoặc "dựng từ câu trả lời của anh, chưa có nội dung đăng nào"), cái gì không đọc được, cái gì cần xác nhận. Một prior trong learnings của `performance-review` đã đổi cách làm thì ghi một dòng.
4. **File đã lưu:** hồ sơ giọng (mới hoặc cập nhật; bản cũ đã vào `.history/`); Kiểm tra trôi: file báo cáo trôi.
5. **Bước tiếp gợi ý** trỏ skill nhà: `product-marketing` nếu định vị chưa có xương sống cho giọng bám vào; `customer-research` nếu mức thuật ngữ đang phải suy đoán vì chưa có hồ sơ khán giả; `direct-response-copy` hoặc `content-atomizer` cho lần dùng thật đầu tiên — cả hai đều đọc hồ sơ này.

Sau lần dùng thật đầu tiên, một câu hỏi tuỳ chọn: "Khi anh đăng nội dung viết theo hồ sơ này, cho em biết chỗ nào nghe chưa đúng. Một dòng là đủ."

## Kiểm chứng & giới hạn

- **Danh sách dấu hiệu văn AI tiếng Việt là bản v1 chưa đầy đủ** — xây từ các mẫu văn AI tiếng Việt hay gặp tại thời điểm thích nghi, không phải danh mục đã kiểm chứng thực nghiệm. Nó là bản chụp tĩnh: cập nhật là lượt riêng có duyệt, không tự làm mới theo web. Chi tiết và nguyên tắc mật độ nằm trong chính file references.
- Hồ sơ dựng ở chế độ HỎI-ĐÁP chưa có exhibit từ nội dung thật — mọi khẳng định trong đó là tạm, và lượt Trích xuất/Thu thập đầu tiên trên nội dung đã đăng phải thay exhibit tạm bằng exhibit thật.
- Bề mặt khoá đăng nhập (nhóm kín, trang cá nhân không công khai) không đọc được bằng đường miễn phí — ghi nhãn khoảng trống trong gói bằng chứng, không kết luận giọng từ phần không đọc được.
- Giọng "nhạt" là một giọng thật nếu nói được cụ thể ("không hài hước trong 28 bài, không ngôi thứ nhất số ít, không câu hỏi tu từ; nước đi phân biệt là mật độ thông tin trên mỗi câu"). Nhạt khác mơ hồ: nhạt qua được bài kiểm dán-sang-đối-thủ, mơ hồ thì không.

## Điểm agent hay đoán sai

- Viết hồ sơ bằng tính từ đức tính ("chân thành, gần gũi, chuyên nghiệp nhưng thân thiện") — đó là horoscope, dán sang đối thủ nào cũng vừa; mọi dòng phải đổi thành hành vi quan sát được, đếm được hoặc trích được.
- Diễn giải lại exhibit bằng lời của mình cho "gọn" — diễn giải giặt giọng thật thành giọng model, và exhibit mất giá trị bằng chứng. Trích nguyên văn hoặc không trích.
- Phỏng vấn 15 câu hỏi ở chế độ Dựng nhanh thay vì 4 câu ràng buộc + vòng kiểm — câu trả lời bảng hỏi là nhiễu khát vọng; phản ứng với đoạn mẫu mới là bằng chứng.
- Bỏ qua Vòng kiểm giọng vì "hồ sơ trông đã ổn" — vòng kiểm là cơ chế chính xác duy nhất của skill này; hồ sơ chưa qua mẫu thử là hồ sơ chưa kiểm chứng.
- Tin chữ trên website hơn giọng nói/bài đăng khi hai nguồn mâu thuẫn — website thường do người khác viết thuê; ghi mâu thuẫn vào hồ sơ thay vì lặng lẽ chọn một.
- Gắn cờ "văn AI" từ một dấu hiệu lẻ — một từ "đồng hành" không kết luận được gì; chỉ cụm 3+ dấu hiệu trong một mẫu, hoặc mật độ đồng đều khắp bài, mới là cờ.
- Kết luận trôi giọng bằng cảm giác mà không đặt đoạn trôi cạnh exhibit bị vi phạm — khẳng định trôi cũng phải có-thể-bác-bỏ như khẳng định hồ sơ.
- Thấy trôi nhất quán cùng một hướng mà vẫn ép nội dung về hồ sơ cũ — đó có thể là giọng đang tiến hoá; việc đúng là đề xuất cập nhật hồ sơ có xác nhận, không phải sửa nội dung mãi.
- Chép danh sách dấu hiệu văn AI tiếng Anh của bản gốc sang cho nhanh — danh sách đó vô dụng với văn bản tiếng Việt; chỉ phương pháp phân loại được giữ, danh sách cụ thể nằm ở file tiếng Việt xây mới.
