---
name: hunt-crypto-attacks
description: "Tấn công cài đặt mật mã (cryptographic implementation attacks): padding oracle trên CBC/PKCS7, ECB cắt-dán khối và byte-at-a-time, hash length extension trên MAC dạng H(secret||message), RSA tham số yếu (e nhỏ, common modulus, PKCS#1 v1.5 oracle), PRNG dự đoán được (seed thời gian, MT19937), nonce reuse AES-GCM, KDF yếu. Dùng khi bề mặt có blob mã hoá, token ký tay, MAC tự chế, khoá RSA công khai hoặc token sinh từ PRNG thường. JWT thuộc hunt-jwt-crypto, TLS thuộc hunt-tls-attacks."
sources: claude-red (MIT), public_research
---

> **Ghi công:** Chắt lọc và viết lại bằng lời nhà từ skill `offensive-crypto-attacks`
> của Claude-Red (SnailSploit / Kai Aizen, https://github.com/SnailSploit/Claude-Red),
> commit ghim `6196ba74`, giấy phép MIT — xem `LICENSE-claude-red.txt` ở gốc skill.
> Không chép nguyên văn; các khẳng định đã kiểm chứng lại khi viết (ghi chú sửa ở cuối).

## Cổng phạm vi

Chỉ dùng trong phiên có hồ sơ engagement đầy đủ (Bước 0 của SKILL.md), trên tài sản
được phép. Nguyên tắc kết luận: thuật toán yếu trên giấy chưa phải finding — finding
là *giải mã được dữ liệu của tài khoản test kia, giả mạo được token/MAC được server
chấp nhận, hoặc dự đoán được token phiên*. Padding oracle cần hàng nghìn request:
kiểm tra giới hạn tốc độ và điều khoản chương trình trước khi chạy tự động hoá.

## Nhận diện bề mặt

- Blob base64/hex trong cookie, tham số URL, trường API mà độ dài là bội số của 8
  hoặc 16 byte → nghi CBC/ECB; dài hơn plaintext đúng 16 byte → nghi AEAD có tag.
  Đây chỉ là heuristic đặt giả thuyết, không phải kết luận thuật toán.
- Token dạng `data.mac` hoặc `data&sig=...` tự chế → nghi MAC `H(secret||message)`.
- Khoá RSA công khai lộ qua JWKS, chứng chỉ, endpoint → kiểm tham số.
- Token reset mật khẩu, mã OTP, session id có cấu trúc số tăng dần hoặc độ dài ngắn
  → nghi PRNG yếu.

## Các lớp tấn công (kèm điều kiện đứng vững)

- **Padding oracle (CBC + PKCS7):** server phân biệt được padding hợp lệ/không hợp lệ
  qua mã trạng thái, thông điệp lỗi, thời gian hoặc hành vi logic. Một bit oracle đủ
  giải mã từng khối và giả mạo plaintext tuỳ ý không cần khoá (Vaudenay 2002). Đo
  trước: sửa byte cuối của ciphertext, so thân response với baseline. Chỉ khi oracle
  ổn định mới tự động hoá (padbuster hoặc script riêng), và chỉ giải mã dữ liệu của
  chính tài khoản test để chứng minh. AEAD (AES-GCM, ChaCha20-Poly1305) hoặc
  encrypt-then-MAC đúng chuẩn thì không có oracle này.
- **ECB:** khối plaintext giống nhau cho ciphertext giống nhau. Hai dạng: cắt-dán khối
  (rearrange block của dữ liệu có cấu trúc như JSON/key=value khi kẻ tấn công kiểm
  soát một phần input) và byte-at-a-time khi có oracle mã hoá nối secret vào input.
  Điều kiện: chứng minh được khối lặp từ input lặp, và hệ quả chạm dữ liệu/quyền thật.
- **Hash length extension:** MAC dạng `H(secret || message)` với MD5/SHA1/SHA256
  (Merkle–Damgård) cho phép nối thêm dữ liệu và tính MAC hợp lệ chỉ từ MAC gốc,
  message gốc và độ dài secret (dò trong khoảng). HMAC đúng chuẩn **không** dính lỗi
  này — xác nhận cấu trúc MAC trước khi thử. SHA-512/224, SHA-512/256, SHA3 và BLAKE2
  cũng không dính theo cách này.
- **RSA tham số yếu:** e=3 với plaintext ngắn tới mức `m^e < n` (căn bậc e trực tiếp),
  Håstad broadcast (cùng message, e người nhận), common modulus, hai khoá dùng chung
  thừa số nguyên tố (GCD), Wiener (d nhỏ), Fermat (p, q gần nhau). PKCS#1 v1.5
  decryption oracle (Bleichenbacher 1998, ROBOT 2017) cần oracle phân biệt padding và
  số truy vấn rất lớn — trong bounty thường chỉ chứng minh oracle tồn tại, không giải
  mã thật. Coppersmith cần biết một phần plaintext/thừa số và tính toán lattice —
  ngoài phạm vi phiên thường, ghi nhận điều kiện thay vì cố chạy.
- **PRNG dự đoán được:** seed bằng thời gian/PID → dò cửa sổ seed quanh thời điểm cấp
  token. MT19937 khôi phục trạng thái từ 624 output 32-bit liên tiếp — chỉ khả thi
  khi API lộ đủ output thô liên tiếp, hiếm trong thực tế; token qua hash/băm một
  chiều thì không khôi phục kiểu này. Ưu tiên kiểm tra entropy thật của token
  (độ dài, không gian, tính duy nhất) trước khi nghĩ tới khôi phục trạng thái.
- **AES-GCM nonce reuse:** cùng khoá + cùng nonce cho hai message → XOR hai ciphertext
  cho XOR hai plaintext, và khôi phục được khoá GHASH H để giả mạo tag. Điều kiện:
  chứng minh nonce trùng trên dữ liệu của chính mình; một nonce ngẫu nhiên 96-bit
  trùng do va chạm là xác suất thấp, trùng do counter reset mới là finding hệ thống.
- **KDF yếu:** một vòng SHA-256 không salt, hoặc PBKDF2 dưới ngưỡng OWASP (SHA256
  600.000 vòng, SHA512 210.000, SHA1 1.300.000 — số OWASP tại thời điểm viết, kiểm
  lại bản hiện hành khi báo cáo). Chỉ là finding khi kèm bề mặt lộ hash/khoá dẫn xuất;
  tự nó là khuyến nghị hardening.

## Điều không làm

- Không chạy timing attack đo từng byte qua mạng Internet như một phương pháp mặc
  định: nhiễu mạng thường nuốt tín hiệu so sánh chuỗi; chỉ đáng thử khi đo được
  chênh lệch ổn định, lặp lại được, trên cùng hạ tầng — và báo cáo phải kèm thống kê,
  không kèm một lần đo. Constant-time comparison vẫn là khuyến nghị sửa chuẩn.
- Không brute-force khoá/mật khẩu ngoài phạm vi và giới hạn chương trình cho phép.
- Không giải mã dữ liệu của người dùng thật để "chứng minh" — tài khoản test là đủ.

## Kỷ luật kết luận và khuyến nghị sửa

Bằng chứng tối thiểu: cấu trúc yếu được xác nhận (oracle phân biệt được, MAC nối dài
được server chấp nhận, token dự đoán khớp token cấp thật của tài khoản test) cộng hệ
quả bảo mật quan sát được. Khuyến nghị sửa chuẩn: AEAD thay CBC trần, HMAC thay
`H(secret||message)`, RSA ≥2048-bit với OAEP (hoặc chuyển ECDSA/EdDSA), CSPRNG
(`secrets`, `/dev/urandom`) cho mọi token, so sánh constant-time, Argon2id hoặc
PBKDF2 đạt ngưỡng OWASP, nonce không bao giờ tái dùng (ưu tiên XChaCha20-Poly1305
hoặc AES-GCM-SIV khi khó bảo đảm counter).

Ghi chú kiểm chứng so với bản gốc: heuristic độ dài ciphertext chỉ là gợi ý, không
phải nhận diện thuật toán; số truy vấn Bleichenbacher phụ thuộc oracle cụ thể, không
cố định một con số; khôi phục MT19937 cần 624 output thô liên tiếp — điều kiện hiếm,
bản gốc trình bày dễ hơn thực tế.
