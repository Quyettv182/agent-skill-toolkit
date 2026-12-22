---
name: "vn-law-check"
description: "Rà soát sơ bộ tuân thủ pháp luật Việt Nam cho website, SaaS và sản phẩm số theo bộ checklist có căn cứ văn bản luật (bảo vệ dữ liệu cá nhân, thương mại điện tử, an ninh mạng, bảo vệ người tiêu dùng, quảng cáo, giao dịch điện tử, minh bạch AI), kèm soạn bản nháp chính sách bảo mật và sửa cách xin đồng ý; đầu ra chỉ là rà soát sơ bộ để biết việc cần sửa, không phải tư vấn pháp lý và không kết luận đã tuân thủ hay vi phạm"
---
# Rà soát tuân thủ pháp luật Việt Nam cho sản phẩm số

> **Credits:** mhfed/vn-law-check (biến thể canonical) · MIT

Skill này rà soát (audit) một website, SaaS hoặc sản phẩm số theo quy định pháp luật
Việt Nam hiện hành về: bảo vệ dữ liệu cá nhân, thương mại điện tử, an ninh mạng/lưu trữ
dữ liệu, bảo vệ quyền lợi người tiêu dùng, quảng cáo trực tuyến, giao dịch điện tử, và
minh bạch AI (nếu áp dụng).

Bộ công cụ là các **checklist** — danh sách mục kiểm tra viết dạng văn bản, mỗi mục có căn cứ
văn bản luật — để model đọc code/nội dung thật của sản phẩm và lý luận theo, không phải một
bộ máy pháp lý cho kết luận chắc chắn. Đầu ra là một **báo cáo rà soát sơ bộ**: việc nào sửa
được ngay trong code, việc nào là nghĩa vụ giấy tờ nên hỏi người làm luật. Skill cũng soạn
được **bản nháp** chính sách bảo mật và sửa cách xin đồng ý từ kết quả rà soát.

## Khi nào dùng, khi nào không

Dùng khi:

- Cần rà một website/SaaS/sản phẩm số đang sống hoặc sắp phát hành xem có đang vướng nghĩa vụ
  pháp lý Việt Nam nào không: trang chính sách, cách xin đồng ý, cookie/tracking, công bố
  thông tin bán hàng, quảng cáo/KOC, nhãn nội dung AI.
- Người dùng hỏi về tuân thủ một văn bản cụ thể trong phạm vi bộ: Luật Bảo vệ dữ liệu cá nhân
  91/2025, Luật Thương mại điện tử 122/2025, Luật An ninh mạng 116/2025, Luật AI 134/2025,
  NĐ 356/2025...
- Cần soạn hoặc sửa chính sách bảo vệ dữ liệu cá nhân, form đồng ý, banner cookie khớp với
  code thật của dự án.

Không dùng khi:

- Cần ý kiến pháp lý chính thức cho một quyết định thật (ký kết, tranh chấp, làm việc với cơ
  quan nhà nước) — đó là việc của luật sư; skill này chỉ rà soát sơ bộ (xem mục Kỷ luật).
- Việc là rà **lỗ hổng bảo mật trong code** — đó là `code-security-review` (xem bảng ranh giới).
- Đối tượng là một mobile app cần rà đầy đủ: checklist riêng cho app (số 09) chưa nằm trong
  skill này; rà được phần website/phần chung, và phải ghi rõ giới hạn đó trong báo cáo.

### Ranh giới với các skill nhà

Hai skill nhìn cùng một codebase nhưng hỏi hai câu khác nhau. `code-security-review` hỏi
*"code này có khai thác được không"*; skill này hỏi *"sản phẩm này có đang làm đúng nghĩa vụ
luật Việt Nam không"* (đồng ý, chính sách, công bố thông tin, thời hạn, thủ tục...).

| Điểm kề | Phía `code-security-review` giữ | Phía skill này giữ |
|---|---|---|
| Dữ liệu cá nhân lộ qua code | Finding bảo mật: API trả thừa trường nhạy, log chứa dữ liệu cá nhân — có đường khai thác hay không | Nghĩa vụ luật quanh cùng dữ liệu: chính sách có liệt kê bên thứ ba/SDK nhận dữ liệu không, đồng ý có đúng không, thời hạn trả lời yêu cầu có đúng Điều 5 NĐ 356/2025 không |
| An ninh mạng | Lỗ hổng ở tầng code/ứng dụng | Nghĩa vụ *tổ chức và quy trình* theo Luật 116/2025 (checklist 03): lưu trữ tại VN cho đúng nhóm chủ thể, log tối thiểu 12 tháng cho đúng nhóm nhật ký, gỡ nội dung trong 24 giờ khi cơ quan yêu cầu |
| Chatbot/AI của sản phẩm | Bề mặt tấn công: tiêm lệnh vào agent, tool lộ quá quyền | Nghĩa vụ minh bạch theo Luật AI 134/2025 (checklist 07): người dùng biết đang nói chuyện với AI, nhãn nội dung AI tạo/deepfake, phân loại rủi ro |

Phân định nhanh theo câu hỏi: "bot không gắn nhãn AI" → skill này; "bot bị tiêm lệnh / lộ tool"
→ `code-security-review`. Gặp nguy cơ lộ/khai thác dữ liệu trong code khi đang rà luật: ghi
một dòng ngoài phạm vi trỏ sang `code-security-review`, không tự kết luận (đây là nguyên tắc
của chính bộ gốc: lỗi bảo mật code là ngoài phạm vi checklist luật).

Các skill kề còn lại:

- `security-scan` — quét cấu hình của chính hệ agent (file chỉ dẫn, skill, connector); khác
  đối tượng hoàn toàn.
- `ai-code-debt` — gỡ nợ kỹ thuật tổng quát, có sửa code; lớp bảo mật của nó là checklist
  nông, không có nội dung pháp lý.
- `agency-cross-border-e-commerce-specialist` — vận hành bán hàng; "luật" bên đó là quy định của sàn
  Shopee/TikTok, không phải luật nhà nước. Nghĩa vụ pháp lý VN của shop/landing lấy từ skill này.
- `influencer-marketing` — thiết kế chương trình KOC ở cấp chiến lược. Mặt pháp lý của cùng hoạt
  động (KOC phải thông báo quảng cáo, mức phạt) nằm ở checklist 05 mục C và file 08 của skill này.
- `clip-channel-operations` — vận hành kênh clip, có cửa quyền sử dụng nội dung; checklist 05/07 của
  skill này chạm quảng cáo và nhãn nội dung AI ở tầng nghĩa vụ luật.

## ⚠️ Kỷ luật pháp lý — đọc trước khi rà

Mười điểm này là điều kiện đứng của skill, áp cho mọi lượt rà và mọi đầu ra:

1. **Đầu ra luôn là rà soát sơ bộ theo checklist, không phải tư vấn pháp lý và không phải kết
   luận tuân thủ.** Mọi báo cáo mở đầu bằng dòng "🤖 Báo cáo do AI tạo..." theo
   `references/mau-bao-cao.md` và đóng bằng mục "Giới hạn & Khuyến nghị". Cấm khẳng định dứt
   khoát "vi phạm / không vi phạm / đã tuân thủ" ở bất kỳ đâu trong đầu ra.
2. **Luôn trích dẫn số hiệu văn bản cụ thể** (số văn bản, ngày ban hành/hiệu lực, điều khoản
   nếu biết) cho mỗi mục kiểm tra. Không bịa số hiệu; không chắc thì nói rõ "cần tra cứu lại".
3. **Nhãn CHƯA XÁC MINH là bất biến.** Mục nào trong checklist đang ghi CHƯA XÁC MINH thì báo
   cáo giữ nguyên nhãn đó, chỉ dẫn tên văn bản; cấm tự điền số điều, số khoản hay mức phạt từ
   trí nhớ của model cho các mục này.
4. **Mức phạt chỉ lấy từ `references/08-muc-phat.md`**, đúng cột chủ thể (tổ chức / cá nhân /
   hộ kinh doanh), ghi dạng "mức tối đa theo quy định tham khảo được"; không cộng dồn, không
   suy từ mức trần, không khẳng định site cụ thể sẽ bị phạt bao nhiêu. Hành vi nào file 08
   không có mức cụ thể thì ghi "mức phạt: CHƯA XÁC MINH". Không viết "sẽ bị đình chỉ/tạm dừng
   hoạt động" nếu checklist không dẫn căn cứ cụ thể.
5. **Cảnh báo độ cũ của dữ liệu luật:** đọc ngày "Cập nhật" ở đầu `references/nguon-luat.md`;
   nếu cách ngày rà hơn 3 tháng, ghi một dòng cảnh báo ở đầu báo cáo rằng dữ liệu luật của bộ
   checklist có thể đã cũ. Luật VN đang trong giai đoạn chuyển tiếp mạnh (nhiều luật 2025 hiệu
   lực trong 2026); trước khi dùng kết quả cho một quyết định thật phải đối chiếu lại Công báo
   hoặc vbpl.vn.
6. **Không tự cập nhật từ upstream.** Bản thích nghi này là bản chụp tĩnh (xem mục Giới hạn
   trung thực). Cập nhật nội dung luật là một lượt làm riêng có người duyệt, đi qua đối chiếu
   nguồn chính thức — skill không có cơ chế tự kéo bản mới.
7. **Trần mức cho site nhỏ:** với site mức 1–2, hoặc chủ site là hộ kinh doanh/doanh nghiệp
   siêu nhỏ, nghĩa vụ giấy tờ/thủ tục (hồ sơ đánh giá tác động xử lý dữ liệu, hồ sơ chuyển dữ
   liệu, chỉ định nhân sự, thông báo/đăng ký) tối đa 🟡, gom ở cuối báo cáo; không hướng dẫn
   cách nộp/mẫu biểu trừ khi người dùng hỏi; không dùng giọng doạ. 🔴 dành cho lỗi sửa được
   trong code (xem "Mức ưu tiên" trong `references/00-phan-loai.md`).
8. **"Không tìm thấy" không phải "không có":** kết luận dựa trên sự vắng mặt tối đa 🟡, viết
   dạng "Chưa tìm thấy ... trong các file/trang đã xem" — đặc biệt khi rà qua URL (nội dung có
   thể nằm trong ảnh hoặc phần tải bằng JavaScript).
9. **Chỉ dùng thang 🔴🟡🟢⚪ của bộ**, không tự đặt nhãn mức khác (P0, Critical...). Chỉ báo cáo
   những gì nằm trong phạm vi các checklist; vấn đề ngoài phạm vi (bản quyền, thuế, bảo mật
   code...) nếu thấy thì ghi một dòng "ngoài phạm vi, nên kiểm tra riêng", không xếp 🔴 và
   không gán điều luật hay mức phạt.
10. **Khuyến nghị tham vấn luật sư/chuyên gia pháp lý cho quyết định cuối cùng**, đặc biệt với
    mọi mục 🔴 — ghi trong mọi báo cáo, không tuỳ chọn. Khi soạn chính sách: luôn ghi "BẢN
    NHÁP" và khuyến nghị người làm luật xem lại trước khi đăng; không viết cam kết tuân thủ
    thay chủ site; thông tin pháp nhân không tìm thấy trong code thì để `[ĐIỀN: ...]`.

## Quy trình rà soát

**Bước 1 — Phân loại (triage) trước, luôn luôn.** Đọc `references/00-phan-loai.md` và tự quét
tín hiệu của site/app bằng đọc/grep trực tiếp theo phương pháp trong file đó (nhóm tín hiệu:
form, tracking, bán hàng, tài khoản, AI, host nước ngoài; app thì thêm quyền/SDK). Skill này
**không kèm script và không chạy script nào của upstream** — phần việc của script (grep tìm
tín hiệu, ghi bằng chứng file:dòng) agent tự làm. Chỉ có URL thì lấy các trang liên quan bằng
đường lấy trang nhà đã có rồi áp cùng phương pháp. Không đoán bừa loại hình, nhưng cũng không
dừng lại hỏi người dùng nếu quét được; chỉ hỏi khi quét xong vẫn không xác định được.

**Bước 2 — Mở đúng checklist theo mức.** Theo bảng phân loại ở bước 1, chỉ mở checklist thực
sự áp dụng trong `references/` (bản đồ ở mục dưới). Site tĩnh không form, không tracking,
không bán hàng thì KHÔNG rà đủ bộ — báo một dòng theo mẫu trong file 00. Checklist 07 luôn
thêm nếu có chatbot/nội dung AI, bất kể mức.

**Bước 3 — Đọc bằng chứng thật.** Với mỗi mục checklist: đọc code/nội dung thực tế (footer,
trang chính sách, form thu thập dữ liệu, cookie banner, trang sản phẩm...) để xác định trạng
thái. Chưa kiểm tra thì không suy đoán. Tín hiệu grep chỉ là gợi ý — xem lại bằng chứng trước
khi kết luận, vì grep bắt cả chữ trong bài viết không liên quan.

**Bước 4 — Báo cáo theo mẫu.** Tổng hợp theo `references/mau-bao-cao.md` (site mức 0–1 dùng
bản rút gọn, không liệt kê các checklist không áp dụng thành bảng dài). Mỗi mục 🔴 kèm một
"Prompt sửa" ngắn trong khối code để người dùng copy đi sửa: lấy từ
`references/prompt-sua.md` nếu cùng loại lỗi và điền file:dòng thật; lỗi khác thì viết theo
cùng kiểu (nêu file, dòng, việc cần làm, kết bằng "Không sửa chỗ khác."). **Mục độ phủ là bắt
buộc**: đã xem những file/trang nào, phần nào chưa soát — vì không có script tất định, người
đọc phải biết độ phủ để cân kết quả. Sắp xếp: việc sửa được trong một buổi lên trước, nghĩa
vụ giấy tờ gom cuối.

**Bước 5 — Gợi ý soạn chính sách khi thiếu.** Nếu site thu thập dữ liệu cá nhân mà thiếu
chính sách hoặc xin đồng ý sai cách, cuối báo cáo gợi ý một câu: có thể bảo agent "soạn chính
sách bảo mật cho dự án này".

**Bước 6 — Soạn chính sách (chỉ khi được yêu cầu).** Làm theo `references/10-soan-chinh-sach.md`
với khung `references/mau-chinh-sach-bao-mat.md`: chỉ viết theo bằng chứng code, không bịa
thông tin pháp nhân, đầu ra luôn là BẢN NHÁP theo kỷ luật điểm 10.

## Bản đồ references

Nạp theo nhu cầu theo bảng phân loại ở bước 1, không nạp tất cả mặc định:

| File | Nội dung | Khi nạp |
|---|---|---|
| `references/00-phan-loai.md` | Phân loại mức 0–3, phương pháp quét tín hiệu, mức ưu tiên, tránh báo nhầm | Mọi lượt rà, đầu tiên |
| `references/phuong-phap-tin-hieu.md` | Phương pháp quét tín hiệu chi tiết: phạm vi quét, mẫu tìm của 10 nhóm tín hiệu, logic TRACKING_CONSENT, chế độ quét qua URL | Khi bước quét tín hiệu cần mẫu tìm cụ thể hoặc quét qua URL |
| `references/01-du-lieu-ca-nhan.md` | Luật BVDLCN 91/2025 + NĐ 356/2025 + NĐ 330/2026 | Mức 1 trở lên |
| `references/02-thuong-mai-dien-tu.md` | Luật TMĐT 122/2025 + NĐ 248/2026 | Mức 2 trở lên |
| `references/03-an-ninh-mang.md` | Luật An ninh mạng 116/2025 + NĐ 333/2026 | Mức 3, hoặc khi có câu hỏi lưu trữ/log |
| `references/04-nguoi-tieu-dung.md` | Luật BVQLNTD 19/2023 + NĐ 55/2024 | Mức 2 trở lên |
| `references/05-quang-cao.md` | Luật Quảng cáo sửa đổi 75/2025 + NĐ 342/2025 + NĐ 87/2026 | Khi có quảng cáo/KOL/bài tài trợ |
| `references/06-giao-dich-dien-tu.md` | Luật GDĐT 20/2023 + NĐ 23/2025 | Khi có hợp đồng/đặt hàng điện tử |
| `references/07-minh-bach-ai.md` | Luật AI 134/2025 + NĐ 142/2026 + QĐ 33/2026 | Khi có chatbot/nội dung AI, mọi mức |
| `references/08-muc-phat.md` | Khung mức phạt — nguồn mức phạt duy nhất của bộ | Khi báo cáo có 🔴 cần nêu mức phạt |
| `references/10-soan-chinh-sach.md` | Soạn chính sách bảo mật + sửa cách xin đồng ý từ kết quả rà | Khi được yêu cầu soạn/sửa chính sách |
| `references/nguon-luat.md` | Bảng dẫn chiếu văn bản + lịch sử đính chính + khi nào chuyển câu hỏi cho người làm luật | Khi cần tra căn cứ/độ cũ của dữ liệu luật |
| `references/mau-bao-cao.md` | Mẫu báo cáo rút gọn (mức 0–1) và đầy đủ (mức 2–3) | Bước báo cáo |
| `references/mau-chinh-sach-bao-mat.md` | Khung chính sách + form đồng ý + banner cookie | Bước soạn chính sách |
| `references/prompt-sua.md` | Thư viện prompt sửa cho từng lỗi 🔴 | Khi báo cáo có 🔴 |

Số thứ tự 09 để trống có chủ đích: đó là vị trí của checklist mobile app, hiện ở tầng tham
khảo (chưa có app người dùng thật đang sống để rà). Khi có app bước vào giai đoạn phát hành,
file 09 sẽ được đưa vào đúng vị trí này mà không phải đánh số lại.

## Giới hạn trung thực

- **Bản chụp tĩnh:** nội dung luật trong skill là bản chụp tại commit `98ff2c3b` của repo
  mhfed/vn-law-check; đợt đối chiếu Công báo gần nhất của tác giả là 21/11/2026. Sau mốc đó có
  văn bản mới hoặc sửa đổi thì skill không tự biết — kỷ luật điểm 5 (cảnh báo quá 3 tháng) và
  điểm 6 (không tự cập nhật) áp ở đây.
- **Đây là checklist cho model lý luận, không phải engine pháp lý tất định** (tất định = cùng
  một đầu vào luôn cho cùng một kết quả). Cùng một site rà hai lần có thể lệch nhau ở các mục
  cần phán đoán; chất lượng phụ thuộc lượng code/trang thực sự được đọc, và mục độ phủ trong
  báo cáo là nơi khai báo điều đó.
- **Không có script quét tất định đi kèm:** tín hiệu do model tự grep/đọc nên có thể bắt nhầm
  hoặc sót; mọi kết luận phải dựa trên bằng chứng đã xem lại, không dựa trên một lần khớp chuỗi.
- **Độ đúng của nội dung luật dừng ở mức tác giả đã đối chiếu.** Tác giả là lập trình viên,
  không phải luật sư. File 08 có hai lớp — phần đã đối chiếu Công báo và phần còn tham chiếu
  nguồn thứ cấp — hai lớp đó phải đi cùng nhau; dùng một dòng mức phạt mà tách khỏi trạng thái
  kiểm chứng của nó là dùng sai bộ này.
- **Báo cáo của skill không dùng làm bằng chứng tuân thủ** cho đối tác, sàn hay cơ quan nhà
  nước. Nó là danh sách việc cần sửa và cần hỏi, không hơn.

## Điểm agent hay đoán sai

- **Khẳng định dứt khoát "site này vi phạm luật"** — đầu ra chỉ là rà soát sơ bộ; câu chữ đúng
  là "có dấu hiệu chưa đáp ứng mục X theo checklist, căn cứ Y", kèm nhãn kiểm chứng.
- **Tự điền mức phạt/số điều cho mục CHƯA XÁC MINH** — hai con số bẫy điển hình: phạt AI "2 tỷ
  đồng" là số trong *dự thảo* luật, không phải luật đã ban hành; "5% doanh thu" chỉ áp cho
  chuyển dữ liệu xuyên biên giới, không phải mức trần chung cho mọi lỗi dữ liệu cá nhân.
- **Dẫn NĐ 13/2023/NĐ-CP vì quen thuộc hơn** — nghị định đó đã hết hiệu lực từ 01/01/2026;
  khung hiện hành là Luật 91/2025 + NĐ 356/2025. Chính sách nào còn dẫn NĐ 13 là một 🔴 cần sửa.
- **Áp đủ mọi checklist cho một landing tĩnh, hoặc xếp 🔴 cho nghĩa vụ giấy tờ của hộ kinh
  doanh** — triage tồn tại để chặn cả hai lỗi này: mức 0 báo một dòng; giấy tờ của site nhỏ
  trần 🟡 gom cuối báo cáo.
- **Kết luận "thiếu" ở mức 🔴 từ việc không tìm thấy** — vắng mặt chỉ chứng minh được "chưa
  tìm thấy trong các file/trang đã xem", tối đa 🟡.
- **Biến checklist 03 thành yêu cầu chung cho mọi website** — lưu trữ dữ liệu tại VN và log
  12 tháng chỉ áp cho đúng nhóm chủ thể/nhật ký mà luật nêu; đọc quá tay là báo nhầm diện rộng.
- **Đề xuất chạy scan.sh của upstream cho nhanh** — skill không có script, và script của
  upstream chỉ được chạy trong một lượt thử cô lập riêng có duyệt; phương pháp tín hiệu trong
  file 00 là đường thay thế đã chốt.
- **Quên kiểm ngày cập nhật ở `references/nguon-luat.md`** — dùng dữ liệu luật đã cũ mà không
  ghi cảnh báo vào báo cáo là lỗi kỷ luật, không phải lỗi kiến thức.
