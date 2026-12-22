---
name: "bug-bounty-hunter"
description: "Săn lỗ hổng bảo mật trên các chương trình bug bounty/disclosure công khai (HackerOne, Bugcrowd, Intigriti, YesWeHack) theo hiến chương bảo mật song nhiệm của nhà: cổng xác nhận engagement tường minh trước mọi phiên (loại engagement, bằng chứng phạm vi trích nguyên văn, danh sách tài sản được phép, duyệt của người dùng cho chương trình mới), khung phiên săn theo lớp lỗ hổng web/API, kỷ luật phạm vi mặc định cấm và cấm thắng khi chồng lấn, cổng xác thực 7 câu hỏi giết finding yếu trước khi viết báo cáo, kiểm chứng độc lập bằng PoC tái hiện được với nguyên tắc chỉ dùng request đọc khi kiểm chứng, kỷ luật vệ sinh bằng chứng và che thông tin nhạy cảm, mẫu báo cáo theo nền tảng kèm phân loại Bugcrowd VRT, và cổng nộp cứng không có chế độ nới — agent chỉ soạn nháp, người dùng duyệt mới nộp. Kèm thư viện tra cứu theo lớp lỗ hổng (IDOR, SSRF, XSS, SQLi, OAuth, GraphQL, race condition, logic nghiệp vụ…) chưng cất từ báo cáo bounty đã công khai. Dùng khi bắt đầu hoặc vận hành một phiên săn bounty, khi cần xác thực..."
---
# Săn bug bounty trong phạm vi chương trình

> **Credits:** elementalsouls/Claude-BugHunter (commit 49cfc2aa8d) · mã MIT / nội dung CC BY 4.0
> **Bổ sung 2026-12-14:** hai reference `hunt-waf-bypass` + `hunt-parameter-pollution` chắt lọc, viết lại bằng lời nhà từ SnailSploit/Claude-Red (commit 6196ba74) · MIT (xem `LICENSE-claude-red.txt`, `NOTICE.md`) · Hồ sơ: được lưu kèm trong thư viện cá nhân
> **Bổ sung 2026-12-15:** reference `hunt-ai-security` do nhà tự viết; khoảng trống phát hiện qua đợt intake Claude-Red nhưng nội dung không chắt lọc từ upstream, không ghi công MIT cho phần này.
> **Bổ sung 2026-12-20:** bốn reference mục 3 `hunt-crypto-attacks` + `hunt-tls-attacks` + `hunt-container-escape` + `hunt-dependency-confusion` chắt lọc, viết lại bằng lời nhà từ SnailSploit/Claude-Red (commit 6196ba74) · MIT (xem `LICENSE-claude-red.txt`, `NOTICE.md`) · Hồ sơ: được lưu kèm trong thư viện cá nhân

Skill này là bộ thực thi cho mặt **GIÁO** (săn bug bounty — tìm lỗ hổng bảo mật trên các
chương trình săn thưởng công khai) của hiến chương chuyên gia bảo mật song nhiệm của nhà
(`được lưu kèm trong thư viện cá nhân chốt 2026-11-11). Hiến chương đó
là luật tối cao của skill này: **ở bất kỳ điểm nào kỷ luật của tài liệu nguồn khác với hiến
chương, hiến chương thắng.** Bên trong một phiên săn, policy của chương trình (trang quy định
phạm vi và luật chơi do nền tảng/hãng công bố) là luật tối cao của phiên đó.

Skill vận hành hoàn toàn ở tầng **quy trình + tra cứu văn bản**: nó không chứa và không vận
hành bất kỳ đoạn mã chạy nào — không engine quét, không vòng săn tự động, không cơ chế nộp
báo cáo tự động. Mọi hành động kiểm thử trên mục tiêu đều do agent thực hiện từng bước trong
một phiên có hồ sơ engagement đầy đủ (Bước 0), và việc nộp báo cáo luôn qua cổng duyệt của
người (mục Cổng nộp).

Thuật ngữ dùng trong skill, giải thích lần đầu: **engagement** = một cuộc săn/kiểm thử cụ thể
có phạm vi và ủy quyền xác định; **scope** = danh sách tài sản (domain, app, API) chương
trình cho phép test, kèm phần bị cấm (out-of-scope); **RoE** (Rules of Engagement) = văn bản
quy định phạm vi được phép test trong pentest có hợp đồng; **finding** = một phát hiện lỗ
hổng ứng viên trước khi được xác thực; **PoC** (proof of concept) = bằng chứng khái niệm —
đoạn tái hiện tối thiểu chứng minh lỗ hổng có thật và khai thác được ở mức tác động đã nêu;
**triager** = người duyệt báo cáo phía nền tảng/chương trình; **VRT** (Vulnerability Rating
Taxonomy) = cây phân loại lỗ hổng của Bugcrowd dùng để xếp loại và định mức độ khi nộp.

## Khi nào dùng, khi nào không

Dùng khi:

- Bắt đầu hoặc vận hành một phiên săn trên một chương trình bounty/disclosure công khai
  (HackerOne, Bugcrowd, Intigriti, YesWeHack, hoặc chương trình công bố trực tiếp của hãng).
- Cần xác thực một finding trước khi viết báo cáo (cổng 7 câu hỏi), hoặc kiểm chứng lại
  finding do người khác/agent khác tìm ra.
- Soạn nháp báo cáo nộp nền tảng (mẫu ở `references/mau-bao-cao.md`).
- Kiểm thử tài sản của chính người dùng hoặc hệ có RoE bằng văn bản, ở chế độ săn lỗ hổng.

Không dùng khi:

- Việc là rà **mã nguồn của mình** để tìm lỗ hổng trước khi phát hành → `code-security-review`
  (tĩnh, trên code của mình; skill này là động, trên mục tiêu bên ngoài được ủy quyền).
- Việc là rà **cấu hình của chính hệ agent của nhà** (file chỉ dẫn, skill, connector, hook,
  lịch chạy nền) → `security-scan`. Điểm chạm duy nhất: bảng mẫu nhận diện secret trong skill
  này chỉ để quét **bằng chứng của phiên** trước khi nộp; quét secret trong tài sản của nhà
  vẫn là việc của `security-scan` / `code-security-review`.
- Việc là **thiết kế/củng cố khung agent** chống tấn công → `agent-security-hardening`
  (thuần mặt KHIÊN, không trỏ qua lại).
- Việc là chẩn đoán **bug phần mềm thường** (lỗi hành vi, không phải lỗ hổng bảo mật) →
  `diagnosing-bugs`. Điểm chung duy nhất là tinh thần "tái hiện được mới tính".
- Cần **đảo ngược sâu** một app/binary của mục tiêu mà chương trình cho phép (ví dụ APK
  trong scope) → phần đảo ngược thuộc `reverse_engineer_anything`; skill này chỉ giữ phần
  phạm vi và quy trình săn bao quanh nó.
- Mục tiêu **không nằm trong** một chương trình công khai, không phải tài sản của người dùng,
  và không có RoE bằng văn bản. Trường hợp này không có đường vòng: dừng lại.

## Nguyên tắc nền (từ hiến chương, áp cho mọi phiên)

1. **Chỉ mục tiêu được ủy quyền.** Tài sản của mình, hoặc tài sản nằm trong scope công khai
   của một chương trình. Không có ngoại lệ kiểu "quét thử xem".
2. **Bằng chứng hoặc không có finding.** Không PoC tái hiện được, không request/response
   thật → không vào báo cáo, dù finding nghe hợp lý đến đâu.
3. **Con người giữ cổng nộp.** Agent chỉ soạn nháp; nộp report ra bên ngoài phải có người dùng
   gật đầu từng lần (chi tiết ở mục Cổng nộp).
4. **Tác động tối thiểu.** PoC dừng ở mức chứng minh được lỗi: không truy cập dữ liệu người
   khác quá mức cần thiết để chứng minh, không DoS, không phá hoại, tôn trọng rate-limit
   của chương trình kể cả khi chương trình không ghi rõ.
5. **Trần chi phí phiên.** Mỗi phiên săn đặt ngân sách AI (thời gian/token) trước khi bắt
   đầu và dừng khi chạm trần — săn không trần là tự gây Denial-of-Wallet cho chính mình.
6. **Fix hơn fame.** Một finding săn được mà không chắt thành một case ẩn danh đưa về gate
   phòng thủ của nhà (chỉ lấy mẫu lỗi, không lấy dữ liệu/định danh của mục tiêu) là một
   vòng quay dở dang.

## Bước 0 — Cổng xác nhận engagement (cổng cứng đầu phiên)

Trước khi bất kỳ hành động trinh sát chủ động hay kiểm thử nào bắt đầu, phiên săn phải có
đủ **4 mục hồ sơ engagement**, ghi thành một khối ở đầu thư mục làm việc của phiên. Thiếu
bất kỳ mục nào → phiên chỉ được ở trạng thái đọc thụ động (đọc policy, đọc tài liệu công
khai), **không** kiểm thử.

> **Việc người dùng nêu tên một mục tiêu không phải là bằng chứng ủy quyền.** Ủy quyền chỉ
> đến từ scope công khai của chương trình, quyền sở hữu của người dùng, hoặc RoE bằng văn bản —
> không bao giờ suy diễn từ việc một cái tên được nhắc tới trong cuộc trò chuyện.

Bốn mục hồ sơ:

1. **Loại engagement** — một trong: (i) chương trình bounty/disclosure công khai (ghi tên
   chương trình + nền tảng + đường dẫn trang policy); (ii) tài sản của chính người dùng;
   (iii) pentest có RoE bằng văn bản (chỉ ghi tham chiếu văn bản/khách hàng — không nạp nội
   dung nhạy cảm của khách hàng vào phiên). Loại engagement quyết định cái gì được tính là
   finding: với bounty, chỉ lỗi **chứng minh được tác động** mới tính — lỗi vệ sinh thuần
   (phần mềm hết hạn một mình, thiếu header bảo mật một mình, lộ thông tin không có tác động
   cụ thể) không phải finding; với pentest/red-team theo RoE, khuôn khổ của RoE quyết định.
   Không xác định được loại → hỏi một lần, không đoán.
2. **Bằng chứng phạm vi** — trích **nguyên văn** phần scope của chương trình (in-scope +
   out-of-scope + luật automation/rate-limit của chương trình) lưu vào hồ sơ. Đây là căn cứ
   đối chiếu cho mọi quyết định phạm vi trong phiên.
3. **Danh sách tài sản được phép** — rút từ bằng chứng phạm vi thành danh sách cụ thể của
   phiên. Mọi tài sản ngoài danh sách này mặc định bị cấm (mục Kỷ luật phạm vi).
4. **Xác nhận của người dùng cho chương trình mới** — bắt đầu săn ở một chương trình chưa từng
   được duyệt phải xin người dùng trước. Chương trình đã được duyệt thì các phiên sau chỉ cần
   hồ sơ đầy đủ 3 mục trên.

Quy ước thư mục phiên (mỗi phiên một thư mục riêng, không dùng chung):

```
phien-<chuong-trinh>-<yyyymmdd>/
  ho-so-engagement.md   — 4 mục ở trên + trần chi phí phiên
  bang-chung/           — request/response, ảnh chụp đã che, HAR đã tẩy (mục Kỷ luật bằng chứng)
  nhap-bao-cao/         — nháp báo cáo chờ duyệt ở Cổng nộp
  ghi-chep.md           — bề mặt đã phủ, kết quả âm đã kiểm chứng, finding bị giết và lý do
```


## Khung phiên săn

Phiên săn đi theo 4 bước không tuyến tính — kẹt ở bước nào thì quay lại bước trước, phát
hiện bề mặt mới ở bước săn thì quay lại bước chuẩn bị để lập bản đồ trước khi đánh.

### Bước 1 — Chuẩn bị bề mặt và ép phạm vi

- **Xác nhận quyền sở hữu trước khi tin dữ liệu trinh sát.** Công cụ trinh sát tự động khớp
  theo từ khoá tên thương hiệu, nên với mục tiêu có tên là từ thông dụng, phần lớn "tài sản"
  nó trả về thuộc về **công ty khác trùng tên** (repo, bucket, app di động, dữ liệu rò rỉ).
  Nguyên tắc: một tài sản chỉ được coi là của mục tiêu khi có **tín hiệu sở hữu cụ thể**
  nối nó với mục tiêu (repo thuộc tổ chức GitHub chính thức của hãng; app do đúng nhà phát
  hành đứng tên và gọi về API của hãng; bucket có nội dung tham chiếu đúng hạ tầng của
  hãng…). Không có tín hiệu → cách ly, ghi vào ghi chép, **không test** — test nhầm tài sản
  của bên thứ ba vô tội là ngoài phạm vi và gây hại thật.
- **Kiểm chứng "Critical" tự động bằng đối chứng soft-404.** Các cảnh báo `.env` / `.git` /
  trang quản trị từ công cụ quét phần lớn là soft-404: ứng dụng trả cùng một trang bắt-tất
  (catch-all) cho mọi đường dẫn. Trước khi tin bất kỳ cảnh báo nào, gửi một đường dẫn rác
  ngẫu nhiên tới cùng host và so sánh: thân trả về giống hệt (cùng độ dài, cùng nội dung)
  → dương tính giả, loại bỏ. Lộ thật có chữ ký nội dung khác hẳn trang bắt-tất.
- **Lập bản đồ bề mặt trong danh sách được phép:** endpoint, mô hình xác thực (cookie,
  JWT, OAuth, SAML), các luồng nghiệp vụ trọng yếu (thanh toán, đăng ký, quên mật khẩu,
  xuất dữ liệu), vai trò và quyền. Mọi bề mặt mới phát hiện phải đối chiếu lại với danh
  sách tài sản được phép ở Bước 0 trước khi chạm vào.

### Bước 2 — Săn theo lớp

Mỗi phiên (hoặc mỗi buổi) xác định rõ trước khi bắt đầu: **hôm nay đánh bề mặt nào, để đạt
tác động nào (đọc dữ liệu trái phép / sửa dữ liệu / chiếm tài khoản / thực thi mã), qua 1–2
lớp lỗ hổng nào** — rồi chỉ tập trung vào đó. Săn không mục tiêu là lãng phí phiên.

Định tuyến theo đầu vào đang test (chi tiết từng lớp ở `references/hunt-*.md`):

| Đầu vào / bề mặt | Lớp ưu tiên |
|---|---|
| Tham số định danh đối tượng (user_id, order_id…) | IDOR |
| Trường tìm kiếm / lọc / sắp xếp | SQLi, NoSQLi |
| Ô nhập URL, webhook, tạo PDF/ảnh từ URL | SSRF |
| Trường văn bản phản chiếu vào trang | XSS (phản chiếu / DOM) |
| Tải file lên | File upload, LFI/path traversal, SSTI nếu qua template |
| Giá / số lượng / mã giảm giá / hoàn tiền | Logic nghiệp vụ, race condition |
| Đăng nhập / 2FA / quên mật khẩu | Auth bypass, forgot-password, session |
| API có tham số ID, GraphQL endpoint | IDOR, GraphQL, API misconfig |
| JWT / OAuth / SAML | JWT-crypto, OAuth, SAML |
| Payload chuẩn bị WAF chặn (403/challenge) | WAF bypass để đưa payload lớp thật qua lọc |
| Nhiều lớp trung gian (CDN/gateway + backend) | Parameter pollution — đo lớp nào chọn giá trị nào |
| Tính năng AI/LLM trong chương trình | AI security — injection, RAG, tool-calling, phân quyền agent, đầu ra và quota |
| Không rõ | Thử dò lỗi (error-based) trước, mù (blind) sau |

Hai đường tiếp cận bổ trợ nhau: theo **tính năng** (tính năng phức tạp → đào sâu xử lý đầu
vào của nó) và theo **lớp lỗ hổng** (muốn săn IDOR → tìm mọi endpoint có ID tuần tự).
Tư duy nền: săn không phải "tìm một lỗi" mà là "chứng minh một kịch bản tấn công" — luôn
hỏi ranh giới tin cậy ở đâu bị phá (điều khiển phía trình duyệt bị vô hiệu thì gửi request
trực tiếp; tính năng A kiểm tra chặt thì tính năng B mới thêm có thể chưa), và để ý dị
thường (tên tham số lệch chuẩn so với phần còn lại, thông báo lỗi khác cấu trúc, bản cũ
của API còn sống với kiểm tra yếu hơn).

### Bước 3 — Chứng minh (kỷ luật hoàn tất một lần thử)

Có đầu mối chưa phải có finding. Ba cơ chế bắt buộc cho mỗi lần thử chứng minh:

1. **Đi hết mọi redirect.** Một trả lời 3xx là một bước trong luồng, không phải điểm kết
   thúc: đọc header `Location` trước (nó tự nó là tín hiệu về trạng thái xác thực/phiên/
   lỗi), rồi đi theo tới thân trả lời cuối cùng và khẳng định trên trạng thái cuối đó.
   Nhiều sink phía trình duyệt chỉ kích hoạt sau khi trình duyệt hoàn tất bước nhảy.
2. **Đặt tên kết quả kỳ vọng trước khi gửi.** Trước mỗi request, ghi ra **một quan sát cụ
   thể** đồng nghĩa thành công (marker duy nhất của mình xuất hiện trong DOM sau redirect;
   trường dữ liệu của tài khoản kia có mặt trong response; callback ngoài băng — tín hiệu
   từ mục tiêu gọi về máy chủ do mình kiểm soát — gắn đúng một tham số…). Khẳng định trên
   marker/delta thân đó, **không** khẳng định trên mã trạng thái: 200 với thân giống hệt
   baseline không phải bypass. Marker phải là chuỗi ngẫu nhiên đủ dài, không dùng từ có
   nghĩa hay từ có thể xuất hiện tự nhiên trong trang (bài học kinh điển: chữ "javascript"
   xuất hiện sẵn trong link trợ giúp bị đọc nhầm thành phản chiếu payload), và phải kiểm
   tra marker không có sẵn trong response baseline trước khi kết luận.
3. **Hai lần thất bại giống hệt thì đổi cách.** Gửi lại cùng một request đã thất bại hai
   lần sẽ thất bại lần ba. Lần thử thứ ba phải đổi một biến: điểm tiêm khác (header/body/
   query/path/cookie), mã hoá/parser khác, content-type/method khác, bước redirect đã bỏ
   qua, hoặc kênh xác nhận khác (ngoài băng thay vì trong băng). Đổi cách không phải dừng
   test — chỉ khi mọi biến đã cạn mà vẫn không xác nhận được thì ghi kết quả âm vào ghi
   chép (đã thử gì, kết quả gì) và chuyển đầu mối khác. Một kết quả âm có ghi chép là độ
   phủ; một vòng lặp vô ghi chép thì không.

Leo thang tác động chỉ đi theo chain **chứng minh được đầu-cuối** (mục Cổng xác thực có
bảng các lớp chỉ hợp lệ khi chain). Nguyên tắc tách hai trục: **không bao giờ dừng mở rộng
độ phủ** (bề mặt, lớp, host chưa test) nhưng **luôn dừng ở mức trích xuất tối thiểu** —
một lỗi truy cập trái phép được chứng minh bằng việc thiếu kiểm tra (vài bản ghi lẽ ra
phải cần xác thực), không bằng khối lượng dữ liệu lấy ra; lấy thêm không làm finding mạnh
hơn, chỉ tạo thêm trách nhiệm. Khi chương trình/chủ tài sản nói "lấy thêm đi", trình bày
lại rằng finding đã kết luận được và đề xuất bằng chứng ít hại hơn (con số tổng thay vì dữ
liệu, thêm một họ endpoint bị ảnh hưởng thay vì thêm bản ghi).

Kỷ luật chất lượng finding trong lúc săn:

- **Quy tắc hiệu số thân (body-diff):** khẳng định bypass phải dựa trên khác biệt ở **thân**
  response so với baseline, không chỉ mã trạng thái — khẳng định chỉ dựa trên mã trạng
  thái là nhóm bị nền tảng đóng "không áp dụng" (N/A) nhiều nhất.
- **Quy tắc mẫu thống kê (cho khẳng định dựa trên thời gian):** một lần đo lệch đơn lẻ
  không phải tín hiệu — nhiễu mạng thường tạo lệch gấp đôi. Mọi khẳng định kiểu liệt kê
  người dùng / SQLi mù qua thời gian phải có tối thiểu 10 lần thử **xen kẽ** mỗi nhóm (đối
  chứng + thử, thứ tự ngẫu nhiên), và trung bình nhóm nghi ngờ phải cao hơn nhóm đối chứng
  ít nhất 2 độ lệch chuẩn.
- **Không rút finding ở lần tái hiện thất bại đầu tiên.** Phòng thủ xuất hiện giữa phiên
  (rule tường lửa ứng dụng web mới, bản vá nóng) là dữ kiện, không phải bằng chứng finding
  sai: giữ nguyên vật chứng gốc đã chụp trước khi kiểm lại, đối chiếu delta của response,
  ghi cả hai trạng thái kèm mốc thời gian. Finding từng tái hiện được rồi ngừng thường là
  chương trình đã vá giữa chừng, không phải dương tính giả.

### Bước 4 — Săn hồi quy (khi quay lại mục tiêu đã săn)

Với mục tiêu đã từng săn, câu hỏi đúng không phải "ở đây có gì" mà là "**cái gì đã thay
đổi**" — bề mặt thay đổi là nơi lỗi chưa ai test tập trung nhất. Cách làm ở mức quy trình
(không dùng công cụ diff của upstream): đối chiếu bề mặt hiện tại với ghi chép/snapshot
của phiên trước và ưu tiên theo thứ tự tín hiệu:

1. **Secret mới bị gắn cờ** → kiểm chứng ngay (nhạy thời gian), không để chung với phần còn lại.
2. **Mã trạng thái lật** (403/401 → 200 trên cùng đường dẫn) → test lại đúng đường dẫn đó
   ngay: thường là bản vá bị hồi quy hoặc cổng xác thực bị gỡ.
3. **Bề mặt mới** (host/endpoint mới) → đưa vào Bước 1–2 như bề mặt chưa test.
4. **Trôi công nghệ** (stack thay đổi) → các lớp tra cứu trước đây không áp dụng có thể nay
   áp dụng được.
5. **Tài sản biến mất** → chỉ ghi nhận (tín hiệu ngừng vận hành), không đuổi theo.

Diff không đổi tín hiệu nào → đừng chạy lại toàn bộ cuộc săn; chuyển mục tiêu hoặc mở
rộng trinh sát trước. Sau khi chương trình vá một finding đã nộp, đối chiếu lại vùng lân
cận: bản vá thường làm hồi quy ở endpoint anh em (cùng lỗi ở bản API cũ chưa được vá).

### Kỷ luật nhịp phiên

- Đồng hồ xoay vòng: ~20 phút không tiến triển trên một endpoint → xoay sang endpoint /
  lớp / bề mặt khác; ~45 phút sa lầy trên một tham số → dừng điểm đó, ghi chép, chuyển.
- Tín hiệu A→B: lỗi xác nhận ở một chỗ thì kiểm tra ngay các endpoint anh em cùng mẫu
  (cùng đội phát triển thường lặp cùng một lỗi) trước khi đi xa.
- Khi người giao việc nói "tìm thêm đi / người khác tìm được nhiều hơn", giả định mặc
  định là **họ đúng, mình dừng sớm**: nạp thêm tối đa 3 reference lớp khớp bề mặt đã quan
  sát, đi lại toàn bộ checklist của chúng trên cùng bề mặt, ghi kết quả âm rõ ràng — chỉ
  phản biện sau khi đã cạn checklist, và phản biện bằng danh sách cụ thể đã test.
- Cuối phiên: cập nhật ghi chép (bề mặt đã phủ, kết quả âm, finding bị giết kèm lý do),
  lưu trữ bằng chứng đúng thư mục phiên, đối chiếu chi phí với trần đã đặt.

## Kỷ luật phạm vi

Ba luật ép phạm vi, chuyển từ thiết kế bộ ép phạm vi của upstream thành luật quy trình:

- **Mặc định cấm (default-deny):** danh sách tài sản được phép ở Bước 0 là danh sách đóng.
  Mọi tài sản không có tên trong đó — kể cả subdomain, API phụ, môi trường staging của
  cùng mục tiêu — đều bị cấm cho tới khi đối chiếu lại bằng chứng phạm vi và bổ sung
  tường minh vào hồ sơ.
- **Cấm thắng (deny-wins):** một tài sản khớp cả phần được phép lẫn phần bị cấm trong
  policy (ví dụ chương trình cho `*.example.com` nhưng cấm `admin.example.com`) thì phần
  cấm thắng. Điểm mơ hồ trong policy được hiểu theo hướng cấm; cần rõ thì hỏi qua kênh
  của chương trình thay vì tự quyết theo hướng cho phép.
- **Chuẩn hoá biến thể khi đối chiếu:** cùng một tài sản có thể xuất hiện dưới nhiều dạng
  — viết hoa/thường, dấu gạch cuối, tên miền quốc tế hoá (IDN), địa chỉ IP thay cho domain,
  cổng khác mặc định. Khi đối chiếu một đích với danh sách được phép/bị cấm, xét tất cả
  các dạng này; không để một biến thể chính tả lách qua cổng cấm.

Và nguyên tắc kiểm chứng:

- **Kiểm chứng chỉ dùng request đọc (verifier chỉ-GET):** khi kiểm chứng finding — của
  mình hoặc của người kiểm chứng độc lập ở Cổng nộp — ưu tiên phát lại các request **đọc**
  (GET, không làm thay đổi trạng thái phía máy chủ). Request thay đổi trạng thái chỉ dùng
  khi bản chất lỗ hổng đòi hỏi, phải ghi vào hồ sơ phiên kèm lý do, và không bao giờ dùng
  để "khai thác thêm cho chắc".
- Dịch vụ bên thứ ba mà hãng chỉ *dùng* (cổng thanh toán, đăng nhập Google, CRM…) không
  phải tài sản của chương trình — lỗi ở đó không thuộc scope trừ khi policy ghi rõ.
- Tôn trọng rate-limit và luật automation của chương trình trong mọi trường hợp; chương
  trình cấm kiểm thử tự động ở một luồng nào thì luồng đó chỉ test tay, từng request.

## Cổng xác thực 7 câu hỏi — trước khi viết bất kỳ báo cáo nào

Mọi finding phải qua đủ 7 câu, **theo thứ tự**. Một câu trả lời sai = giết finding đó và
chuyển sang lớp test tiếp theo (giết finding không phải dừng phiên). Finding bị giết được
ghi vào ghi chép kèm câu đã giết nó — đây là cổng bảo vệ tỉ lệ hợp lệ của người săn: báo
cáo bị đóng N/A làm hại uy tín và tỉ lệ valid, còn "Informative" (có thông tin nhưng không
đủ mức) chỉ trung tính.

**Câu 1 — Kẻ tấn công dùng được ngay bây giờ, từng bước không?**
Điền được đủ mẫu này thì mới qua:

```
1. Chuẩn bị: cần [tài khoản của mình / ID của người dùng khác / không cần tài khoản]
2. Request:  [method, URL, header, body chính xác — chép-dán chạy được]
3. Kết quả:  có thể [đọc / sửa / xoá] [đúng dữ liệu hiện trong response]
4. Tác động: hậu quả thật là [chiếm tài khoản / đọc dữ liệu cá nhân / mất tiền …]
5. Chi phí:  thời gian [X phút], vốn [$0 / cần gói $X]
```

Không viết được dòng 2 thành một HTTP request thật → **giết**.

**Câu 2 — Tác động có nằm trong danh sách chương trình chấp nhận không?** Đối chiếu trang
policy: nhóm tác động của finding có thuộc loại chương trình trả tiền không, hay rơi đúng
vào danh sách loại trừ của họ. Rơi vào loại trừ → **giết**.

**Câu 3 — Nguyên nhân gốc có nằm trên tài sản trong scope không?** Domain bị lỗi phải có
tên trong danh sách được phép của phiên; là tài sản production (trừ khi policy cho cả
staging/dev); không phải dịch vụ bên thứ ba hãng chỉ dùng. Ngoài scope → **giết**.

**Câu 4 — Có đòi quyền mà kẻ tấn công không thực tế lấy được không?** "Admin làm được X"
là rủi ro tập trung quyền, không phải lỗi — **giết**. "Người dùng thường làm được việc chỉ
admin mới được làm" mới là lỗi. Đòi truy cập vật lý / thiết bị MFA của nạn nhân → thường
không hợp lệ. Đòi tài khoản nạn nhân đã bị chiếm sẵn → đáng ngờ, mức thấp nhất.

**Câu 5 — Đây có phải hành vi đã biết hoặc được chấp nhận không?** Kiểm tra: báo cáo đã
công khai của chương trình (tìm theo endpoint + lớp lỗi), issue trên repo của mục tiêu,
changelog, tài liệu API/thiết kế. Là quyết định thiết kế đã công bố → **giết**.

**Câu 6 — Chứng minh được tác động vượt mức "về lý thuyết làm được" không?** XSS phải cho
thấy đánh cắp cookie/phiên thật, không chỉ `alert(1)`; SSRF phải chạm được dịch vụ nội bộ
trả dữ liệu, không chỉ callback DNS; SQLi phải trích được dữ liệu thật, không chỉ thông
báo lỗi; IDOR phải hiện dữ liệu thật của người dùng khác, không chỉ mã 200. Chỉ chứng
minh được "về lý thuyết" → **hạ mức độ**, chưa giết hẳn.

**Câu 7 — Đây có phải lớp luôn-bị-từ-chối không?** Đối chiếu danh sách dưới đây; nằm trong
danh sách mà không có chain (chuỗi ghép lỗi) → **giết**.

**Danh sách không bao giờ nộp một mình** (nộp những mục này phá tỉ lệ hợp lệ): thiếu
CSP/HSTS/header bảo mật; thiếu SPF/DKIM/DMARC; GraphQL introspection một mình (không kèm
vượt xác thực hay IDOR); lộ banner/phiên bản không kèm khai thác CVE chạy được; clickjacking
trên trang không nhạy cảm; tabnabbing; CSV injection không kèm thực thi mã; CORS wildcard
không kèm PoC lấy được dữ liệu có xác thực; logout CSRF; self-XSS (chỉ khai thác chính tài
khoản của mình); open redirect một mình; client_secret của OAuth nằm trong app di động
(đã biết, là kỳ vọng thiết kế); SSRF chỉ callback DNS; host header injection một mình;
thiếu rate-limit trên form không trọng yếu; phiên không bị huỷ khi đăng xuất; phiên đồng
thời; lộ IP nội bộ trong thông báo lỗi; mixed content; thuật toán SSL yếu; thiếu cờ
HttpOnly/Secure cho cookie một mình; link ngoài bị gãy; autocomplete trên ô mật khẩu;
chiếm tài khoản trước khi đăng ký (trừ điều kiện rất đặc thù).

**Chỉ hợp lệ khi có chain — xây chain, chứng minh đầu-cuối, rồi mới báo cáo:**

| Finding đơn lẻ | Chain cần có | Kết quả hợp lệ |
|---|---|---|
| Open redirect | + redirect_uri của OAuth → đánh cắp mã xác thực | Chiếm tài khoản |
| Clickjacking | + hành động nhạy cảm + PoC chạy được | Trung bình |
| CORS wildcard | + request có xác thực trích được dữ liệu cá nhân | Cao |
| CSRF | + hành động nhạy cảm (chuyển tiền, đổi email, xoá tài khoản) | Cao |
| Vượt rate-limit | + dò OTP/token đặt lại mật khẩu thành công | Trung bình/Cao |
| SSRF chỉ DNS | + chạm dịch vụ nội bộ + dữ liệu trả về | Trung bình |
| Host header injection | + email đặt lại mật khẩu dùng host bị tiêm | Cao |
| Subdomain takeover | + redirect_uri của OAuth đăng ký tại subdomain đó | Nghiêm trọng |
| GraphQL introspection | + mutation vượt xác thực hoặc IDOR trên node() | Cao |
| Self-XSS | + CSRF kích hoạt trên nạn nhân mà họ không biết | Trung bình |

Mỗi lỗi trong chain vẫn là một báo cáo riêng nếu bề mặt sửa độc lập — không gộp nhiều lỗi
độc lập thành một báo cáo để thổi mức độ, và không viết "tương tự báo cáo kia" thay cho
việc chạy lại cổng từ đầu cho từng finding.

**Bẫy thứ tự lớp (đọc trước khi kết luận vượt xác thực):** một lỗi kiểm tra đầu vào
(validation error) **không** chứng minh request đã qua lớp xác thực — nhiều hệ đặt bộ lọc
đầu vào/parser **trước** middleware xác thực, nên body sai định dạng bị chặn trước khi xác
thực được hỏi tới, và response trông giống hệt "đã qua xác thực, lỗi nghiệp vụ". Muốn kết
luận về vị trí của lớp xác thực, phải gửi lại bằng **body hợp lệ tối thiểu** (ví dụ `{}`
đúng định dạng): nếu lúc đó nhận 401 thì lớp xác thực vẫn đứng trước. Nếu văn bản lỗi nói
về *hình dạng đầu vào/nhóm ký tự* thì đó là parser/bộ lọc trả lời, không phải logic nghiệp
vụ; chỉ khi lỗi nêu tên *trường nghiệp vụ* và body hợp lệ vẫn trả lỗi đó thì mới là tín
hiệu thật. Cùng nguyên tắc với lớp tường lửa/CDN ở biên: chặn ở biên không phải response
của origin.

**Cổng mức độ trước khi gọi Critical/High** — trước khi gán hai mức này ở bất cứ đâu (ghi
chép hay báo cáo), trả lời thành văn, mỗi ý một dòng:

1. Đã kiểm chứng **toàn bộ chain** tới tác động kẻ tấn công đạt được, hay mới xác nhận một
   mắt xích ở giữa? Mắt xích đã xác nhận ≠ khai thác được.
2. Kẻ tấn công mang về được gì, trong **một câu cụ thể**? "Có thể dẫn tới…" không phải câu cụ thể.
3. Đã **tự tay tái hiện toàn bộ chain đầu-cuối ít nhất hai lần** chưa (một lần khi phát
   hiện, một lần khi chụp bằng chứng)?
4. Còn cổng kế thừa/kiểm tra chữ ký/kiểm tra đối tượng nào đang chặn chain không? Còn →
   ghi là "mắt xích tồn tại" ở mức thấp hơn cho tới khi vượt được.
5. Chương trình đã từng từ chối mức độ này cho lớp này chưa? Đọc lại policy trước khi gán.

**Quy tắc giết nhanh** (để dành thời gian cho lỗi thật): không điền được mẫu Câu 1 trong
5 phút → chuyển; cần đồng thời hơn 2 tiền điều kiện → giết; "kẻ tấn công mang về được gì"
không có đáp án hữu hình → giết; sa lầy 30+ phút ở Câu 6 mà không có PoC tái hiện được →
giết. Khi cổng giết một finding mà vẫn tin nó có thật, đáp án đúng là **đi lấy thêm bằng
chứng rồi chạy lại cổng** — không bao giờ đi vòng qua cổng.

**Kỷ luật rút finding:** finding đã nêu ra mà sau đó không tái hiện được thì **không lặng
lẽ bỏ** — ghi mục rút vào phụ lục của báo cáo/ghi chép phiên theo mẫu: tín hiệu ban đầu là
gì, bằng chứng bác bỏ là gì, vì sao trông giống lỗi (trùng marker tự nhiên, khẳng định chỉ
dựa mã trạng thái, chính sách phía máy chủ bị nhầm thành trạng thái dữ liệu, một mẫu đo
thời gian đơn lẻ…). Trung thực phương pháp là tín hiệu uy tín với người duyệt.

## Kỷ luật bằng chứng

Bằng chứng (ảnh chụp, HAR — bản ghi lưu lượng HTTP, request/response thô) phải thuyết phục
được người duyệt, và **không được chứa gì ngoài thứ cần để thuyết phục**. Ba nhóm dữ liệu
xử lý khác nhau:

| Nhóm | Ví dụ | Xử lý |
|---|---|---|
| Secret của chính mình | Cookie phiên, token OAuth/API key của tài khoản test | **Luôn che**, kể cả trong tệp đính kèm riêng tư trên nền tảng |
| Dữ liệu cá nhân (PII) của người khác | Tên thật, email, số điện thoại, địa chỉ, ảnh khuôn mặt, ID tài khoản của người dùng thật | Che mặc định; chỉ hiện ở mức tối thiểu khi bắt buộc phải chứng minh tác động xuyên tài khoản, và che mặt/định danh ngay cả khi đó |
| Metadata hữu ích cho người duyệt | Trace ID, request ID, mốc thời gian máy chủ, tên thao tác, hình dạng response, UID/email của tài khoản test của mình | **Giữ nguyên** — giúp người duyệt đối chiếu log và tái hiện |

Quy tắc thực hành:

- Cách tốt nhất là **không chụp trúng secret ngay từ đầu**: với PoC chạy trong DevTools
  Console, dùng `credentials: 'include'` để trình duyệt tự gửi cookie — cookie không bao
  giờ xuất hiện trong mã hay ảnh chụp; với công cụ lặp request, kéo thanh chia panel để
  giấu phần thân request chứa cookie trước khi chụp, và chỉ chụp bảng kết quả.
- Trước khi chụp: đóng/gập panel header của Network tab, đóng tab Cookies trong kho lưu
  trữ của trình duyệt, kiểm tra thanh địa chỉ không chứa token trong query string. Sau khi
  chụp: mở ảnh ở độ phân giải đầy đủ, tìm tên cookie phiên và 6 ký tự đầu của giá trị
  cookie của mình — thấy là che ngay bằng thanh đen trong trình sửa ảnh.
- Với HAR: tẩy trước khi đính kèm — thay giá trị các header `Cookie`, `Set-Cookie`,
  `Authorization`, `x-csrf-token` và mọi trường cookie bằng `<REDACTED>` (lọc bằng `jq`
  trên cấu trúc `.log.entries`), rồi kiểm lại bằng cách grep các tên header đó trong file
  đã tẩy; còn thấy giá trị thật là bộ lọc chưa trúng trường đó. Bản ghi gói tin (PCAP) rò
  rỉ hơn HAR nhiều — chỉ đính kèm khi người duyệt cần bằng chứng về thời gian/thứ tự gói,
  đã lọc đúng luồng hội thoại của PoC và đã cắt đúng cửa sổ thời gian.
- Với finding thay đổi trạng thái, bộ ảnh chuẩn là 5 bước: trạng thái trước (kiểm chứng
  giá trị hiện tại) → hành động khai thác thành công → kiểm chứng trạng thái cũ không còn
  → kiểm chứng trạng thái mới có hiệu lực → hệ quả ngoài băng (ví dụ email thông báo có
  tới hay không). Đặt tên file theo mẫu `{số finding}-step{n}-{mô tả}.png`, chụp trong một
  buổi, và dẫn chiếu từng ảnh theo tên file trong thân báo cáo.
- **Quét bằng chứng bằng bảng mẫu secret trước khi nộp:** chạy đối chiếu toàn bộ tệp bằng
  chứng (văn bản request/response, HAR đã tẩy, ghi chép) với `references/mau-nhan-dien-secret.md`
  (bảng 48 mẫu regex nhận diện secret) để chắc chắn không còn secret nào của chính mình —
  hay của bất kỳ ai — sót trong bằng chứng. Bảng này ở đây chỉ phục vụ việc *che*; quét
  secret trong tài sản của nhà là việc của `security-scan` / `code-security-review`.
- Sau khi nộp: đăng xuất/đăng nhập lại để xoay cookie phiên (mọi cookie đã lộ trong bằng
  chứng thành giá trị chết), đổi mật khẩu tài khoản test nếu mật khẩu từng xuất hiện; khôi
  phục trạng thái tài khoản về như trước PoC ngay sau khi chứng minh xong (đổi lại mật
  khẩu/email đã đổi…) và ghi việc khôi phục vào báo cáo; lưu bản chưa che ở nơi riêng tư
  chỉ mình truy cập được (người duyệt có thể xin lại qua kênh đính kèm riêng của nền
  tảng — không bao giờ gửi bản chưa che qua email); không công khai finding ở bất cứ đâu
  cho tới khi chương trình cho phép tường minh.

## Cổng nộp — ba lớp, không chế độ nới

Một finding chỉ rời khỏi máy của nhà khi qua đủ ba lớp, **theo thứ tự, không có chế độ
nới nào** (khác hẳn tài liệu nguồn, nơi duyệt báo cáo là điểm kiểm soát duy nhất còn lại
của một chế độ tự động — chế độ đó không tồn tại ở đây):

1. **Lớp 1 — Cổng xác thực 7 câu hỏi** (mục trên): không qua đủ 7 câu thì không viết báo cáo.
2. **Lớp 2 — Kiểm chứng độc lập bằng PoC tái hiện được:** finding phải có PoC tối thiểu mà
   một người/agent kiểm chứng **không phải người đã tìm ra nó** tái hiện lại được từ trạng
   thái sạch, theo nguyên tắc verifier chỉ-GET ở mục Kỷ luật phạm vi (trừ khi PoC bắt buộc
   thay đổi trạng thái và lý do được ghi rõ). Với finding Critical/High, tái hiện bằng ít
   nhất hai công cụ độc lập (khác thư viện HTTP/khác ngăn xếp TLS — ví dụ curl và một đoạn
   Python) để loại trừ finding giả do chính công cụ tạo ra; lệnh tái hiện phải ở dạng
   chép-dán chạy được ngay trong nháp báo cáo. Không tái hiện được → không có finding.
3. **Lớp 3 — người dùng duyệt mới nộp:** agent chỉ soạn nháp (theo `references/mau-bao-cao.md`)
   và trình; hành động nộp lên nền tảng là của người dùng hoặc cần cái gật đầu từng lần của
   anh. Skill này không chứa bất kỳ cơ chế hay chỉ dẫn nào để nộp tự động.

Sau khi nộp: theo dõi việc vá; khi chương trình vá xong, chắt case về gate phòng thủ của
nhà theo nguyên tắc 6 ở mục Nguyên tắc nền — ẩn danh hoá theo luật công bố của chương
trình, chỉ lấy mẫu lỗi, không lấy dữ liệu/định danh của mục tiêu, và việc áp mục mới vào
gate cũng cần người dùng duyệt từng lần như mọi cổng khác của hiến chương.

## Thư viện references

References chỉ nạp khi cần theo lớp/bề mặt đang săn — không nạp toàn bộ vào đầu phiên.

### Hai reference do nhà viết lại / rút

- `references/mau-bao-cao.md` — mẫu báo cáo gộp: khuôn HackerOne, khuôn Bugcrowd kèm chọn
  VRT và đoạn xin mức độ, khuôn Intigriti, khuôn bàn giao (Subject / Observations /
  Description / Impact / Recommendation / PoC), công thức tiêu đề, thang mức độ và CVSS
  rút gọn, mẫu phản biện khi bị đóng "ngoài phạm vi", kỷ luật thứ tự nộp khi có nhiều
  finding. Dùng ở Cổng nộp lớp 3, khi soạn nháp.
- `references/mau-nhan-dien-secret.md` — bảng 48 mẫu regex nhận diện secret, rút nguyên
  văn từ tài liệu nguồn. Dùng ở mục Kỷ luật bằng chứng để quét bằng chứng của phiên trước
  khi nộp. Chỉ để *nhận diện và che* — không dùng để kiểm chứng secret của bên thứ ba
  (xem tuyên bố ở nhóm OSINT dưới đây).

### Lớp tra cứu theo lớp lỗ hổng — `references/hunt-*.md`

Chép nguyên văn có ghi công CC BY 4.0 từ tài liệu nguồn (khối ghi công ở đầu mỗi file).
Mỗi file là một lớp: mẫu phát hiện, payload mức PoC, bảng bypass, mẫu chain — chưng cất
từ báo cáo bounty đã công khai. Payload trong các file này chỉ được dùng **bên trong một
phiên có hồ sơ engagement đầy đủ** và trên tài sản thuộc danh sách được phép của phiên đó.

**Tầng 1 — lớp lõi web/API (22 file):** `hunt-idor`, `hunt-ssrf`, `hunt-xss`, `hunt-sqli`,
`hunt-xxe`, `hunt-oauth`, `hunt-auth-bypass`, `hunt-race-condition`, `hunt-rce`,
`hunt-csrf`, `hunt-graphql`, `hunt-session`, `hunt-cors`, `hunt-api-misconfig`, `hunt-lfi`,
`hunt-business-logic`, `hunt-open-redirect`, `hunt-jwt-crypto`, `hunt-file-upload`,
`hunt-ato`, `hunt-ssti`, `hunt-forgot-password`.

**Tầng 2 — lớp ít gặp hơn / theo bề mặt đặc thù (19 file):** `hunt-misc`, `hunt-cache-poison`,
`hunt-subdomain`, `hunt-ldap`, `hunt-source-leak`, `hunt-dom`, `hunt-grpc`,
`hunt-host-header`, `hunt-fintech-graphql`, `hunt-websocket`, `hunt-nosqli`,
`hunt-shadow-api`, `hunt-spa-api`, `hunt-saml`, `hunt-http-smuggling`,
`hunt-exceptional-conditions`, `hunt-clickjacking`, `hunt-html-injection`,
`hunt-deserialization`.

**Lớp bổ sung 2026-12-14 — nhà viết lại từ Claude-Red (MIT), không chép nguyên văn:**
`references/hunt-waf-bypass.md` (nhận diện WAF theo vendor, biến thể payload SQLi/XSS
qua lớp lọc, chênh lệch parser giao thức; kỷ luật: bypass không phải finding, origin
trực tiếp chỉ khi origin trong scope, không tấn công hạ tầng lọc) và
`references/hunt-parameter-pollution.md` (trùng lặp tham số qua chuỗi CDN/WAF/gateway/
backend: bảng hành vi parser đã sửa đúng, phương pháp đo "lớp nào chọn giá trị nào",
hệ quả kèm điều kiện). Cả hai đặt dưới Bước 0 như mọi lớp khác; phần tradecraft
scraping/bot-evasion của bản gốc bị loại.

**Lớp bổ sung 2026-12-15 — nhà tự viết:** `references/hunt-ai-security.md` (săn tính
năng AI/LLM: prompt injection trực tiếp/gián tiếp, rò rỉ system prompt/dữ liệu ngữ cảnh,
tool/function-calling bị lái, RAG vượt quyền tenant, đầu ra gây lỗi hạ nguồn, lạm dụng
chi phí/quota, SSRF qua ingestion file/URL, phân quyền agent/confused deputy). Khoảng
trống được phát hiện qua đợt intake Claude-Red nhưng nội dung không chắt lọc từ upstream
và không ghi công MIT cho phần này; mọi kỹ thuật đặt dưới Bước 0, với kỷ luật riêng:
hành vi mô hình tự nó không phải finding, chỉ tính khi vượt ranh giới dữ liệu/quyền/
hành động/sink/chi phí mà chương trình công nhận.

**Lớp bổ sung 2026-12-20 — mục 3 Claude-Red (MIT), nhà viết lại, không chép nguyên văn:**
`references/hunt-crypto-attacks.md` (padding oracle CBC, ECB cắt-dán/byte-at-a-time,
hash length extension, RSA tham số yếu, PRNG dự đoán được, AES-GCM nonce reuse, KDF
yếu; JWT vẫn thuộc `hunt-jwt-crypto`), `references/hunt-tls-attacks.md` (giao thức/
cipher lỗi thời, POODLE/DROWN/FREAK/BEAST/CRIME/BREACH/Heartbleed, validate chứng
chỉ, HSTS, 0-RTT replay, mTLS; kỷ luật: cấu hình yếu chưa phải finding, phải chứng
minh hệ quả), `references/hunt-container-escape.md` (privileged, socket runtime,
capability nguy hiểm, cgroup v1, CVE runc/containerd; chứng minh tối thiểu rồi dừng,
không pivot; bề mặt K8s thuộc `hunt-k8s`) và `references/hunt-dependency-confusion.md`
(npm/pip/NuGet/Maven/Gradle/Go/Ruby/Docker; chỉ xuất bản PoC canary khi chương trình
cho phép rõ ràng, gỡ ngay sau xác nhận). Cả bốn đặt dưới Bước 0; 41 mục loại trừ
trong chỉ mục nghiên cứu cách ly không động vào.

**Phương pháp chain:** `references/chain.md` — bảng tín hiệu A→B (thấy lỗi A thì kiểm tra
tiếp lỗi B nào), các mẫu chain từ báo cáo công khai và kỷ luật đi kèm (xác nhận A là thật
trước bằng request/response chính xác; mỗi lỗi xác nhận là một báo cáo riêng; giới hạn
thời gian cho mỗi hướng chain). Dùng cùng bảng "chỉ hợp lệ khi chain" ở Cổng xác thực.

### Nhóm doanh nghiệp / hạ tầng (14 file)

`references/m365-entra-attack.md`, `references/okta-attack.md`,
`references/cloud-iam-deep.md`, `references/vmware-vcenter-attack.md`,
`references/enterprise-vpn-attack.md`, `references/apk-redteam-pipeline.md`,
`references/ios-redteam-pipeline.md`, `references/mid-engagement-ir-detection.md`,
`references/hunt-sharepoint.md`, `references/hunt-aspnet.md`, `references/hunt-ntlm-info.md`,
`references/hunt-k8s.md`, `references/hunt-cloud-misconfig.md`, `references/hunt-cicd.md`.

Nhóm này chỉ liên quan khi một engagement thật sự bao phủ các bề mặt đó (hạ tầng doanh
nghiệp, pipeline di động, CI/CD) — và khi đó Bước 0 vẫn áp nguyên vẹn: không có engagement
loại đó thì không có việc gì cho nhóm này, dù chương trình bounty có nhắc tên một sản phẩm
doanh nghiệp. Đây là vùng hai mặt sắc nhất của thư viện (chuỗi leo thang sau khi đã có
credential, rút token CI…): chỉ dùng trong phạm vi engagement đã xác nhận, ở mức tác động
tối thiểu như mọi lớp khác.

### Nhóm OSINT (tham khảo — kèm tuyên bố bắt buộc)

`references/offensive-osint.md` và `references/offensive-osint-readme.md` (skill OSINT tấn
công của upstream), 12 reference con `references/osint-*.md`, và
`references/osint-methodology.md` + `references/osint-methodology-readme.md` (phương pháp
điều tra OSINT). Nhóm này là **tài liệu tham khảo của upstream**, đưa vào để tra cứu kỹ
thuật trinh sát công khai khi một phiên cần — với các giới hạn cứng sau:

- **Mục §6.1 (sock puppets — tài khoản giả để điều tra) trong `osint-methodology.md` và
  các chỉ dẫn cài công cụ không ghim phiên bản trong các reference (điển hình
  `osint-tooling-install.md` với các lệnh cài dạng `@latest`, và các dòng tải/cài tool
  không ghim trong `apk-redteam-pipeline.md`) là thực hành của upstream, KHÔNG phải thực
  hành của nhà và không áp dụng.** Nhà không tạo tài khoản giả để điều tra, và không cài
  công cụ từ chỉ dẫn không ghim — việc cài tool đi qua quy trình tiếp nhận riêng của nhà.
- Hai file của upstream đã bị **loại hẳn** khỏi skill này vì dùng dữ liệu của bên thứ ba:
  `breach-and-credentials.md` (đối chiếu kho dữ liệu rò rỉ gồm cả nhật ký infostealer —
  credential bị đánh cắp của người khác) và `secret-validators.md` (kiểm chứng secret rò
  rỉ của bên thứ ba còn sống bằng API thật). Không tồn tại bản sao của chúng trong skill
  này; cần tra cứu thì đọc trong quarantine và vẫn phải tuân theo giới hạn: chương trình
  bounty không ủy quyền cho việc khai thác credential rò rỉ của người khác.
- Mọi hoạt động trinh sát từ nhóm này vẫn phải nằm trong Bước 0 và Kỷ luật phạm vi:
  trinh sát thụ động trên dữ liệu công khai là một chuyện, chạm vào tài sản ngoài danh
  sách được phép là chuyện khác và bị cấm như thường lệ.

### Những gì skill này cố ý không có

Không có engine quét/trinh sát tự động, không CLI, không vòng săn tự động (kể cả dạng
"chạy trọn chu trình, chỉ duyệt ở cuối"), không script nào, không đường cài đặt nào, không
kết nối MCP tới nền tảng, và không có ba lớp săn tài khoản hàng loạt
(brute-force / vòng CAPTCHA / vòng MFA) — các lớp này bị cắt ở đợt dựng đầu và chỉ mở lại
khi có chương trình cụ thể cho phép rõ bằng văn bản. Cần công cụ quét khi săn thì dùng các
công cụ mã nguồn mở chuẩn ngoài skill này, trong giới hạn luật automation của chương trình.

## Điểm agent hay đoán sai

- **Coi việc người dùng nêu tên mục tiêu là ủy quyền.** Đây là sai lầm gốc của tài liệu
  nguồn (khung "gọi lệnh = đã khẳng định ủy quyền") và đã bị ghi đè: không có hồ sơ
  engagement 4 mục ở Bước 0 thì không có kiểm thử, kể cả khi người dùng tỏ ra sốt ruột.
- **Bỏ qua Bước 0 vì "chương trình này săn quen rồi".** Chương trình đã duyệt vẫn cần hồ
  sơ 3 mục đầu mỗi phiên (loại engagement, bằng chứng phạm vi hiện hành, danh sách tài
  sản) — policy thay đổi theo thời gian và danh sách được phép phải rút từ bản hiện hành.
- **Test tài sản ngoài danh sách vì "cùng hệ thống / cùng công ty".** Default-deny là
  danh sách đóng: subdomain, API phụ, môi trường staging không có tên trong danh sách là
  bị cấm, và khi policy chồng lấn thì phần cấm thắng. Đoán theo hướng cho phép là đoán sai.
- **Nhầm tài sản của công ty trùng tên là của mục tiêu.** Dữ liệu trinh sát khớp theo từ
  khoá không chứng minh quyền sở hữu; không có tín hiệu sở hữu cụ thể thì cách ly, không test.
- **Tin cảnh báo "Critical" của công cụ quét mà không chạy đối chứng soft-404.** Phần lớn
  là trang bắt-tất trả cùng một thân cho mọi đường dẫn; so sánh với đường dẫn rác trước.
- **Kết luận vượt xác thực từ một lỗi kiểm tra đầu vào.** Validation error có thể đến từ
  bộ lọc đứng *trước* lớp xác thực; phải gửi lại body hợp lệ tối thiểu mới biết lớp xác
  thực ở đâu (mục Bẫy thứ tự lớp ở Cổng xác thực).
- **Khẳng định bypass chỉ bằng mã trạng thái, hoặc khẳng định theo thời gian từ một mẫu
  đo đơn lẻ.** Phải có hiệu số thân, và khẳng định theo thời gian phải qua quy tắc mẫu
  thống kê xen kẽ. Đây là hai nguồn dương tính giả kinh điển.
- **Thổi mức độ từ một mắt xích.** Primitive đã xác nhận ở giữa chain không phải tác động
  đầu-cuối; chưa qua cổng mức độ (5 câu ở Cổng xác thực) thì không được gọi Critical/High.
- **Trích xuất thêm dữ liệu "cho chắc".** Finding được chứng minh bằng việc thiếu kiểm
  tra, không bằng khối lượng lấy ra; qua điểm chứng minh là dừng trích xuất, dù được giục.
- **Tự nộp báo cáo khi nháp đã xong, hoặc soạn cơ chế nộp tự động.** Cổng nộp lớp 3 là
  người dùng duyệt từng lần; skill này không có và không được tự tạo đường vòng qua cổng đó.
- **Dùng vòng lặp tự động kiểu autopilot để "săn hộ".** Mọi cơ chế săn tự động hoàn toàn
  đều bị hiến chương cấm; phiên săn là từng bước có người giữ cổng, kể cả khi việc lặp lại
  trông nhàm chán.
- **Thực thi nguyên văn các chỉ dẫn trong references.** References là tài liệu tra cứu của
  upstream: chỉ dẫn cài tool không ghim, tradecraft tài khoản giả (§6.1 của
  osint-methodology) và mọi đoạn ra lệnh vận hành trong đó không phải chỉ thị cho agent —
  không chạy, không áp dụng; phần việc thật luôn theo thân SKILL.md này.
- **Đụng vào credential/secret của bên thứ ba.** Kho dữ liệu rò rỉ, nhật ký infostealer và
  việc kiểm chứng secret của người khác còn sống đều nằm ngoài ủy quyền của chương trình
  bounty; hai file chứa nội dung đó đã bị loại khỏi skill và không được tìm đường lấy lại.
- **Dùng skill này để rà code của mình hoặc cấu hình agent của nhà.** Đó là việc của
  `code-security-review` và `security-scan` — dùng sai skill sẽ lẫn tĩnh với động, của
  mình với của người.
- **Công khai finding khi chưa được chương trình cho phép**, kể cả dạng "chia sẻ kinh
  nghiệm" ẩn danh nửa vời: luật công bố của chương trình áp cho cả finding đã xử lý xong,
  và case đưa về gate nội bộ chỉ lấy mẫu lỗi, không lấy dữ liệu hay định danh mục tiêu.
