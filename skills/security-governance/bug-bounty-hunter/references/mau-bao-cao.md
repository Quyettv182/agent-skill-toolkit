# Mẫu báo cáo nộp nền tảng — HackerOne / Bugcrowd / Intigriti / bàn giao

> Reference của skill `bug-bounty-hunter`, viết lại bằng lời nhà từ khuôn mẫu báo cáo của
> Claude-BugHunter (nền phương pháp vendor từ shuvonsec/claude-bug-bounty, MIT — xem
> `NOTICE.md`). Chỉ dùng ở Cổng nộp của SKILL.md, sau khi finding đã qua cổng xác thực
> 7 câu hỏi và lớp kiểm chứng độc lập. Agent chỉ soạn nháp theo mẫu này — việc nộp do
> người dùng duyệt từng lần.

## Luật viết chung (áp cho mọi nền tảng)

- **Tác động lên đầu.** Câu đầu tiên của báo cáo nói kẻ tấn công *làm được gì*, không nói
  mình tìm ra nó thế nào. Người duyệt đọc theo thứ tự: tiêu đề (~3 giây) → đoạn tác động
  đầu tiên → khối request mẫu → mới tới phần còn lại. Tối ưu phần đầu không thương tiếc.
- **Cấm ngôn ngữ lý thuyết.** Không bao giờ viết "could potentially", "may allow", "có
  thể bị lợi dụng để…" — hoặc nó làm được việc đó (đã chứng minh) hoặc không có trong báo
  cáo. Nếu mới chứng minh được một phần, hạ mức độ xuống đúng phần đã chứng minh thay vì
  lấp bằng từ ngữ mơ hồ.
- **Công thức tiêu đề:** `[Lớp lỗi] ở [endpoint/tính năng chính xác] cho phép [vai trò kẻ
  tấn công] [tác động] [phạm vi nạn nhân]`. Ví dụ đạt: "IDOR ở /api/v2/invoices/{id} cho
  phép người dùng đã đăng nhập đọc dữ liệu hoá đơn của mọi khách hàng". Ví dụ hỏng: "Tìm
  thấy lỗ hổng IDOR", "Vấn đề bảo mật trong API".
- **Bước tái hiện phải chép-dán chạy được:** request HTTP chính xác (method, host, header,
  body), ghi rõ hai tài khoản test (tấn công / nạn nhân) và trạng thái ban đầu. Người
  duyệt phải tái hiện được từ trạng thái sạch mà không cần đoán.
- **Ngắn:** thân báo cáo dưới ~600 từ ngoài các khối request/response. Dài dòng bị đọc
  lướt và bị hỏi lại, làm chậm xử lý.
- Viết bằng ngôi thứ nhất ("tôi"), đoạn ngắn, không giảng giải lại kiến thức cơ bản của
  lớp lỗi cho người duyệt — họ biết rồi.
- Mọi bằng chứng đính kèm phải đã qua kỷ luật che ở SKILL.md (cookie của mình luôn che,
  PII người khác che mặc định) trước khi gắn vào báo cáo.

## Khuôn HackerOne

Giọng văn tự sự, cấu trúc: Tóm tắt → Chi tiết → Bước tái hiện → Tác động → Đề xuất sửa.

```markdown
## Summary
[Một đoạn: lỗi là gì, ở đâu (endpoint, method, tham số), kẻ tấn công làm được gì,
dữ liệu nào lộ, cần quyền gì. Nêu con số quy mô nếu có.]

## Vulnerability Details
**Vulnerability Type:** [lớp lỗi]
**CVSS 3.1 Score:** [điểm] ([mức]) — [vector]
**Affected Endpoint:** [METHOD /đường/dẫn]

## Steps to Reproduce
**Environment:**
- Attacker account: [email test], id = [...]
- Victim account: [email test], id = [...]
- Target: [URL]

1. [Bước 1]
2. Send the following request:
   [khối HTTP request đầy đủ]
3. Observe response:
   [khối response đã che — cho thấy dữ liệu của nạn nhân]

## Impact
[Tác động cụ thể, định lượng: bao nhiêu người dùng/bản ghi, loại dữ liệu gì,
kẻ tấn công tự động hoá được ở tốc độ nào, cần điều kiện gì.]

## Recommended Fix
[1–2 câu sửa cụ thể ở phía máy chủ, kèm đoạn mã minh hoạ nếu ngắn.]

## Supporting Materials
[Ảnh chụp/video theo tên file, HAR đã tẩy nếu có.]
```

## Khuôn Bugcrowd (kèm VRT và đoạn xin mức độ)

Bugcrowd khác HackerOne ở cơ chế mức độ: biểu mẫu bắt chọn một mục **VRT** (cây phân loại
lỗ hổng của Bugcrowd) và mức độ mặc định bị trói vào mục đã chọn — chọn sai mục là biểu
mẫu tự gợi ý mức thấp hơn thực tế. Kỷ luật:

1. **Chọn VRT theo thứ bậc tìm kiếm:** (i) lớp lỗi chính; (ii) loại dữ liệu lộ; (iii) cơ
   chế kiểm soát bị vượt; (iv) loại endpoint; (v) nút cha tổng quát ("… → Other"). Chọn
   mục **mô tả đúng nhất** trong số các mục có mức mặc định cao — không bao giờ chọn mục
   mô tả sai chỉ để lấy mức cao; người duyệt sẽ gán lại và ghi nhận việc mô tả sai.
2. **Ghi đè mức độ thủ công khi mặc định của VRT thấp hơn tác động thật** (chain dẫn tới
   chiếm tài khoản; chương trình tự liệt kê kết quả này ở mức cao hơn trong Focus Areas
   của họ; loại dữ liệu lộ nhạy hơn ví dụ của VRT). Khi ghi đè, đặt **đoạn xin mức độ làm
   phần đầu tiên của thân báo cáo** theo khuôn dưới đây. Đừng thổi mức: P1 chỉ dành cho
   chiếm tài khoản không cần tương tác, thực thi mã từ xa, lộ dữ liệu cá nhân hàng loạt,
   mất tiền không giới hạn.
3. Không có VRT khớp: chọn "Server Security Misconfiguration → Other" hoặc "Broken Access
   Control → Other" và mở đầu thân bằng một ghi chú ánh xạ VRT giải thích vì sao đó là mục
   gần nhất.

Đoạn xin mức độ (đặt đầu thân báo cáo khi ghi đè):

```markdown
## Severity request — please review carefully before applying VRT default

The closest VRT category for this finding is "[VRT đã chọn]," which Bugcrowd defaults
to **P[N] ($X–$Y in [program]'s rubric)**. **I am requesting evaluation at P[M]
[standalone | in chain with submission XXXX]** for the following reasons:

1. **[Trục tác động 1]** — [lý do cụ thể finding này vượt ví dụ mặc định của VRT]
2. **[Trục tác động 2]** — [thường dẫn đúng tên mục trong Focus Areas của chương trình]
3. **[Trục tác động 3]** — [so sánh với loại dữ liệu/mức đã xử lý trước đây của chương trình]

[Một đoạn đối chiếu: ví dụ mặc định của VRT giả định điều kiện gì, và vì sao điều kiện
đó không đúng ở finding này.]
```

Khuôn thân Bugcrowd:

```markdown
# [Lớp lỗi] [Mô tả ngắn] via [endpoint]

**VRT Category:** [Nhánh > Lá > Mức]

## Description
[Đoạn tác động như Summary của HackerOne. Nếu ghi đè mức độ: đoạn xin mức độ ở trên
đặt TRƯỚC phần này.]

## Steps to Reproduce
[Như khuôn HackerOne.]

## Proof of Concept
[Ảnh/video cho thấy tác động thật.]

## Expected vs Actual Behavior
**Expected:** [hành vi đúng]
**Actual:** [hành vi thực tế]

## Severity Justification
[Mức xin + căn cứ: loại dữ liệu, số người dùng ảnh hưởng, có cần tương tác không,
tự động hoá được không.]

## Remediation
[1–2 câu sửa cụ thể.]
```

Vệ sinh phía người săn trên Bugcrowd: dùng bí danh email `@bugcrowdninja.com` khi chương
trình yêu cầu (đánh dấu lưu lượng thân thiện với đội chống gian lận của mục tiêu) và ghi
bí danh vào phần ghi chú cho người duyệt; khôi phục trạng thái tài khoản ngay sau PoC và
ghi việc khôi phục vào báo cáo; tài khoản test bị khoá thì liên hệ kênh của chương trình,
**không** tạo tài khoản thứ hai để vòng qua khoá.

## Khuôn Intigriti

Ở giữa hai khuôn trên: văn tự sự như HackerOne, mức độ do người nộp đề xuất.

- Tiêu đề dạng `[Lớp lỗi]: [tác động một dòng] ở [endpoint/tính năng]`.
- Thân: Description (tác động lên đầu) → Steps to Reproduce (ghi môi trường + ngày test)
  → Impact kèm điểm CVSS → Remediation → Attachments.
- Người duyệt Intigriti đánh giá cao **video PoC** hơn ảnh chụp đối với lỗi phức tạp —
  quay video khi chain có nhiều bước.

## Mẫu phản biện khi bị đóng "ngoài phạm vi" hoặc bị hạ mức

Đặt một mục "In-scope justification" vào thân báo cáo ngay từ đầu nếu finding nằm gần
ranh giới, thay vì chờ bị đóng rồi mới tranh luận. Bốn tình huống thường gặp:

- **Bị gán điều khoản "rate-limit trên endpoint không-phải-xác-thực":** dẫn nguyên văn
  điều khoản, rồi chỉ ra endpoint đang xét *chính là* endpoint xác thực (nhận mật
  khẩu/token/OTP và trả lời khớp hay không) — định danh "không-phải-xác-thực" trong điều
  khoản không áp được cho nó.
- **Bị gán "lộ thông tin debug":** chỉ ra thứ bị lộ không phải thông tin mà là một **cơ
  chế kiểm soát bị vô hiệu** (ví dụ cổng introspection/allowlist đang đóng vai trò kiểm
  soát truy cập, và việc vượt qua nó mở ra bề mặt thao tác mà client chính thức không gọi
  được). Tác động là mở khoá bề mặt, không phải lộ thông tin.
- **Bị gán "liệt kê người dùng với thông tin rủi ro thấp":** liệt kê đúng dữ liệu đã lộ
  (tên thật, ảnh, 4 số cuối giấy tờ, số điện thoại…) và chỉ ra dữ liệu đó thuộc chính lớp
  mà các luồng khôi phục tài khoản/chống gian lận của chương trình dùng để xác minh —
  đó là lộ dữ liệu cá nhân, không phải liệt kê định danh công khai.
- **Bị gán "lý thuyết / không khai thác được":** tóm tắt trong một câu đường khai thác đã
  chứng minh đầu-cuối và liệt kê bằng chứng kèm theo. Nếu chưa chứng minh được đầu-cuối
  thật thì điều khoản gán đúng — đừng nộp; đi lấy bằng chứng còn thiếu rồi đánh giá lại.

Khi bị hạ mức oan, phản biện bằng dữ kiện chứ không bằng cảm xúc: dẫn vector CVSS đầy đủ,
dẫn đúng tên mục tác động trong danh sách chương trình chấp nhận, và định lượng (bao
nhiêu bản ghi, loại dữ liệu gì, bao nhiêu phút để tự động hoá). Bảng đối đáp nhanh:

| Chương trình nói | Đối đáp bằng |
|---|---|
| "Cần đăng nhập" | "Kẻ tấn công chỉ cần một tài khoản miễn phí — không vai trò hay quyền đặc biệt nào" |
| "Tác động hạn chế" | "[N] người dùng / [loại dữ liệu] / [$] bị đe doạ" — con số cụ thể |
| "Đã biết rồi" | "Cho xin số báo cáo — tôi đã tra cứu lịch sử công khai và không thấy" |
| "Là thiết kế" | "Cho xin tài liệu ghi hành vi này là chủ ý thiết kế" |
| "CVSS thấp" | "CVSS không đo tác động nghiệp vụ — kẻ tấn công trích được [X] trong [Y] phút" |
| "Không khai thác được" | "Đây là response chính xác cho thấy dữ liệu nạn nhân trả về cho phiên tấn công" |

## Khuôn bàn giao (khi engagement là pentest/red-team có RoE, không qua nền tảng)

Mỗi finding một mục, đúng 6 phần theo thứ tự:

```markdown
## Finding F##: [tiêu đề mô tả được vấn đề bằng ngôn ngữ thường]

**Severity:** Critical / High / Medium / Low / Informational
**Status:** Confirmed / Confirmed; patched mid-engagement / Confirmed; partially reproducible
**CVSS 3.1:** [điểm] ([vector])
**Affected Asset:** [URL / IP / tên ứng dụng]

### 1. Subject
[Một câu, ngôn ngữ thường, không thuật ngữ: vấn đề là gì.]

### 2. Observations
- [Sự kiện quan sát được — chỉ sự kiện, chưa diễn giải.]

### 3. Description
[2–4 đoạn kỹ thuật: vì sao các quan sát chỉ ra một lỗ hổng, lỗi gốc nằm ở đâu.]

### 4. Impact
[Hậu quả cụ thể với khách hàng: tiền, dữ liệu, danh tiếng, nghĩa vụ pháp lý —
không viết chung chung kiểu "mất tính bảo mật/toàn vẹn/sẵn sàng".]

### 5. Recommendation
[Lệnh sửa cụ thể, làm được ngay: bản vá, thay đổi cấu hình, sửa ở dòng code nào —
không viết "áp dụng thực hành bảo mật tốt".]

### 6. Proof of Concept
[Các bước đánh số, request HTTP chính xác, đoạn response, ảnh chụp dẫn theo tên file
dạng screenshots/F<NN>_<mô tả>.png.]
```

Kỷ luật riêng của khuôn bàn giao: finding từng tái hiện được rồi ngừng thì ghi trạng thái
"Confirmed; patched mid-engagement" kèm mốc thời gian — đó gần như luôn là khách hàng đã
vá giữa chừng, không phải finding sai, và không rút. Toàn văn bản bàn giao gồm thêm: tóm
tắt điều hành (1 trang, không kỹ thuật), chi tiết engagement (scope, phương pháp, mốc
thời gian), bảng tổng hợp rủi ro, phụ lục bề mặt tấn công, mục chỉ dấu xâm nhập (IoC —
IP/ tài khoản test/dấu vết mình đã để lại để đội phòng thủ của khách đối chiếu) và tuyên
bố dọn dẹp (đã tạo gì, đã xoá gì, còn gì cần khách xử lý). Ghi chép trinh sát (subdomain,
cổng mở, công nghệ) thuộc phụ lục bề mặt, **không** nằm trong danh sách finding — một
finding phải có kết quả kẻ tấn công đạt được.

## Thang mức độ và CVSS rút gọn

| Mức | Chuẩn tác động |
|---|---|
| Critical (P1) | Chiếm tài khoản của bất kỳ người dùng nào không cần tương tác; thực thi mã từ xa; SQLi đổ/sửa được toàn bộ cơ sở dữ liệu; vượt xác thực tới trang quản trị; SSRF tới metadata đám mây trích được credential |
| High (P2) | Lộ dữ liệu cá nhân hàng loạt; leo quyền từ người dùng lên quản trị; SSRF chạm dịch vụ nội bộ có dữ liệu trả về; XSS lưu trữ chạy cho mọi người dùng ở tính năng nhạy cảm; vòng qua thanh toán / mất tiền không giới hạn |
| Medium (P3) | IDOR trên dữ liệu không trọng yếu của một người dùng cụ thể; XSS ở trang ít nhạy cảm cần nạn nhân tương tác; CSRF trên hành động quan trọng nhưng không trọng yếu; vượt rate-limit OTP có chứng minh công sức |
| Low (P4) | Lộ thông tin không nhạy cảm, không có dữ liệu cá nhân; clickjacking trên hành động nhạy cảm *có* PoC chạy được; CORS trên dữ liệu hạn chế |

CVSS 3.1 — điểm tham chiếu nhanh cho các lớp thường gặp (luôn tính lại theo điều kiện
thật của finding, và ghi kèm vector đầy đủ):

| Finding | Điểm | Mức |
|---|---|---|
| IDOR đọc dữ liệu cá nhân, mọi người dùng, cần đăng nhập | 6.5 | Medium |
| IDOR ghi/xoá, mọi người dùng | 7.5 | High |
| Vượt xác thực → trang quản trị | 9.8 | Critical |
| SQLi → đổ toàn bộ cơ sở dữ liệu | 9.1 | Critical |
| SSRF → metadata đám mây | 9.1 | Critical |
| Race condition → chi tiêu hai lần | 7.5 | High |
| JWT chấp nhận thuật toán none | 9.1 | Critical |

Tự chấm trước khi gán mức: mỗi "có" sau đây nâng một bậc — lộ dữ liệu cá nhân/sức
khoẻ/tài chính của người khác; cho chiếm tài khoản hoặc leo quyền; không cần nạn nhân
tương tác; ảnh hưởng mọi người dùng; khai thác được từ xa không cần mạng nội bộ. Ba hệ
thống (CVSS, VRT của Bugcrowd, mức mặc định của HackerOne) lệch nhau ở khoảng một phần
ba trường hợp — khi mức của nền tảng thấp hơn CVSS, neo yêu cầu của mình vào vector CVSS
+ tác động nghiệp vụ + đúng mục phân loại của nền tảng, không tranh luận cảm tính.

## Kỷ luật thứ tự nộp khi có nhiều finding

1. **Các mắt xích của chain nộp trước, báo cáo chain nộp sau** — báo cáo chain cần dẫn số
   định danh (UUID) của các báo cáo mắt xích, mà số đó chỉ tồn tại sau khi nộp. Nộp mắt
   xích có bằng chứng chắc nhất trước để giữ mốc thời gian; sau khi nộp báo cáo chain,
   quay lại sửa từng báo cáo mắt xích để bổ sung số của báo cáo chain (nền tảng cho sửa
   thân sau khi nộp). Trong thân mỗi báo cáo, dùng khối "Chain partners / Chain context"
   để dẫn chéo hai chiều, và nói rõ các mắt xích có bề mặt sửa độc lập nên tách báo cáo
   theo quy tắc "một chỗ sửa = một khoản thưởng" của chương trình — chain là yếu tố nâng
   mức độ chung, không phải yêu cầu gộp thưởng.
2. Finding P3 độc lập nộp tiếp theo, chắc nhất trước.
3. Finding sát ranh giới ngoài phạm vi nộp cuối cùng — lúc đó uy tín trên engagement đã
   được thiết lập bởi các báo cáo sạch đi trước.
4. Không nộp dồn mọi finding trong vài phút (trông như spam thiếu công sức), và giữ một
   file theo dõi đơn giản: UUID, mức độ, một dòng mô tả của từng báo cáo đã nộp.
