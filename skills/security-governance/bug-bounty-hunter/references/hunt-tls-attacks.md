---
name: hunt-tls-attacks
description: "Kiểm toán và săn lỗi TLS: giao thức/cipher lỗi thời (SSLv2/v3, TLS 1.0/1.1, export/NULL/RC4/DES), POODLE/DROWN/FREAK/BEAST/CRIME/BREACH/Heartbleed, validate chứng chỉ sai, HSTS thiếu hoặc sai phạm vi, TLS 1.3 0-RTT replay trên endpoint không idempotent, mTLS chấp nhận chứng chỉ lạ, CT log cho recon. Dùng khi tài sản trong scope có dịch vụ TLS riêng, app mobile/API tự validate chứng chỉ, hoặc chương trình tính hạng mục cấu hình TLS. Phần lớn là lỗi cấu hình — giá trị nằm ở chứng minh hệ quả, không ở danh sách cipher."
sources: claude-red (MIT), public_research
---

> **Ghi công:** Chắt lọc và viết lại bằng lời nhà từ skill `offensive-tls-attacks` của
> Claude-Red (SnailSploit / Kai Aizen, https://github.com/SnailSploit/Claude-Red),
> commit ghim `6196ba74`, giấy phép MIT — xem `LICENSE-claude-red.txt` ở gốc skill.
> Không chép nguyên văn; lỗi kỹ thuật của bản gốc đã sửa (ghi chú ở cuối).

## Cổng phạm vi

Chỉ dùng trong phiên có hồ sơ engagement đầy đủ (Bước 0 của SKILL.md). Kỷ luật kết
luận quan trọng nhất của lớp này: **đa số chương trình bounty xếp cấu hình TLS yếu
vào Informative/không trả thưởng** trừ khi chứng minh được hệ quả (giải mã phiên,
chặn bắt được traffic của nạn nhân, replay gây thay đổi trạng thái, app chấp nhận
chứng chỉ giả). Quét bằng testssl.sh/sslyze/sslscan là bước liệt kê, không phải
finding. Kiểm tra chính sách chương trình về hạng mục TLS trước khi đầu tư thời gian.

## Liệt kê cấu hình

Đo: phiên bản giao thức được chấp nhận, cipher suite, chuỗi chứng chỉ (hạn, tên miền,
chuỗi tin cậy), HSTS, OCSP stapling, nén TLS, heartbeat, 0-RTT. Công cụ chuẩn:
testssl.sh (toàn diện), sslyze (tích hợp CI), sslscan (nhanh). Ghi lại đầu ra thô làm
bằng chứng nền; kết luận phải tách "cấu hình lỗi thời" khỏi "khai thác được".

## Các lớp lỗi (kèm điều kiện hệ quả)

- **Giao thức lỗi thời:** SSLv2 (DROWN, CVE-2016-0800 — cross-protocol: máy chủ khác
  dùng chung khoá RSA mà còn SSLv2 cũng làm lộ phiên TLS), SSLv3 (POODLE,
  CVE-2014-3566 — padding CBC không xác định, trung bình 256 request/byte với kẻ
  tấn công chủ động giữa đường), TLS 1.0 CBC (BEAST, CVE-2011-3389 — IV dự đoán được,
  cần chosen-plaintext trong cùng kết nối; trình duyệt hiện đại đã có record
  splitting nên hệ quả thực tế thấp), TLS 1.1 (không có tấn công giao thức đã biết,
  chỉ là deprecated theo RFC 8996). Export cipher RSA 512-bit (FREAK, CVE-2015-0204)
  factor được trong vài giờ. Hệ quả đứng vững khi giao thức yếu còn được *thương
  lượng thật* với client thật, không chỉ còn bật trên server.
- **Nén:** CRIME (CVE-2012-4929) ở tầng TLS — nén TLS gần như đã bị tắt khắp nơi.
  BREACH ở tầng HTTP (gzip) phổ biến hơn: cần đồng thời nén bật, secret nằm trong
  thân response, và input phản chiếu của kẻ tấn công trong cùng response; thiếu một
  trong ba thì không có oracle độ dài.
- **Heartbleed (CVE-2014-0160):** OpenSSL 1.0.1–1.0.1f, heartbeat request khai độ dài
  payload lớn hơn thực tế (trường độ dài 16-bit, tối đa 65.535 byte) làm server trả
  tới 64 KB bộ nhớ tiến trình mỗi request. Chỉ kiểm tra bằng công cụ phát hiện
  chuẩn; không thu thập bộ nhớ thật của hệ thống production ngoài mức tối thiểu
  chương trình cho phép.
- **Validate chứng chỉ sai:** app/API tắt verify, không kiểm hostname, chấp nhận
  self-signed, chuỗi không đầy đủ. Đây là finding thật khi chứng minh được app của
  nạn nhân kết nối tới máy chủ giả mạo (chứng chỉ tự ký cho tên miền đích) mà không
  cảnh báo. Tìm mẫu `verify=False`, trust manager rỗng, hostname verifier luôn true
  trong mã nguồn/cấu hình khi được phép đọc.
- **Certificate pinning:** chỉ bypass trên thiết bị và bản build của chính mình để
  kiểm tra traffic của app trong scope (Frida/Objection) — đó là kỹ thuật kiểm thử,
  không phải finding; finding là pinning vắng mặt/sai khi chương trình yêu cầu, hoặc
  pin không có backup gây tự khoá app.
- **HSTS:** thiếu header, thiếu `includeSubDomains`, max-age ngắn, chưa preload.
  Điểm yếu thật: lần truy cập đầu (trust-on-first-use) khi chưa preload, subdomain
  ngoài phạm vi. Tấn công qua thao túng đồng hồ client (NTP) là có thật về nguyên lý
  nhưng cần vị trí mạng nội bộ — ghi là điều kiện, không trình bày như bypass mặc định.
- **TLS 1.3 0-RTT:** early data không chống replay theo thiết kế (RFC 8446 mục 8).
  Finding khi server chấp nhận 0-RTT cho thao tác không idempotent (chuyển tiền, đặt
  hàng, đổi trạng thái) và replay nguyên văn gây hiệu ứng lần hai. Endpoint chỉ đọc
  thì không phải finding.
- **mTLS:** server chấp nhận chứng chỉ client bất kỳ CA nào, CA tin cậy quá rộng
  (cùng CA cấp cho bên không liên quan), hoặc không map chứng chỉ tới danh tính.
  Chứng minh bằng chứng chỉ tự tạo được chấp nhận trên tài khoản test.
- **CT log:** recon hợp lệ — chứng chỉ công khai tiết lộ subdomain và thay đổi hạ
  tầng; dùng để mở rộng bề mặt trong scope, không tự nó là finding.

## Kỷ luật kết luận và khuyến nghị sửa

Báo cáo tách ba tầng: cấu hình đo được, điều kiện khai thác còn thiếu/đã đủ, hệ quả
chứng minh được. Khuyến nghị sửa chuẩn: tắt SSLv2/v3 và TLS 1.0/1.1, bỏ export/NULL/
RC4/DES/3DES, ưu tiên TLS 1.3 và AEAD ở TLS 1.2, HSTS `includeSubDomains` + preload,
tắt nén TLS, từ chối 0-RTT cho thao tác thay đổi trạng thái hoặc chống replay phía
server, OCSP stapling, pinning kèm backup pin khi dùng.

Ghi chú kiểm chứng so với bản gốc: Heartbleed khai độ dài tối đa 65.535 byte (trường
16-bit), không phải 16.384 như bản gốc viết; "thương lượng được TLS 1.0 CBC" chưa đủ
kết luận BEAST khai thác được với client hiện đại; HSTS không tự mất trong private
browsing theo cách bản gốc mô tả — điểm yếu thật là lần đầu truy cập và phạm vi
subdomain.
