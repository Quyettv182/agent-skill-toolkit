# PLAYBOOK GỠ NỢ KỸ THUẬT AI — dùng cho mọi sản phẩm/tool do AI sinh code

> Rút ra từ một pilot gỡ nợ thật trên một repo RPC live (chi tiết nguồn gốc và bảng mapping đầy đủ ở personal overlay của skill).
> Đối tượng áp dụng: bất kỳ codebase nào được tạo chủ yếu bằng AI (vibe coding, artifact, agent) trước khi đưa vào dùng thật hoặc phát triển tiếp.
> Nguyên tắc xuyên suốt: **AI sinh code rất giỏi ở bề mặt và rất yếu ở biên** — bảo mật, dữ liệu bền, cấu hình, phục hồi lỗi, và tính nhất quán giữa spec/README/code. Playbook này kiểm đúng các biên đó.

## Bước 0 — Đóng băng và kiểm kê (trước khi sửa bất cứ thứ gì)

1. Lưu nguyên trạng nguồn vào thư mục `sources/` kèm định danh chính xác (URL, commit hash, ngày lấy) và SHA-256 cho các file chính. Không bao giờ sửa trực tiếp trên bản gốc duy nhất.
2. Chạy thử bản gốc ở mức tối thiểu (cài deps, boot, gọi 1 luồng chính) và ghi lại hành vi nền. Mọi bản sửa sau này so với nền này.
3. Liệt kê: số file/dòng, dependencies (kèm giấy phép), entry points, endpoint/trang công khai, nơi ghi dữ liệu, tiến trình con, tích hợp ngoài.

## Bước 1 — Phân loại nợ theo 10 lớp (dùng CHECKLIST.md)

Quét lần lượt từng lớp, mỗi phát hiện ghi 1 dòng: `vị trí (file:dòng) — mô tả — mức độ (chặn dùng thật / nên sửa / ghi nhận) — template áp dụng`. Không sửa trong lúc quét, trừ lỗi làm lộ bí mật đang hoạt động.

Thứ tự ưu tiên cố định: **Bảo mật → Dữ liệu bền → Cấu hình/Hardcode → Đúng đắn logic → Phục hồi lỗi → Hiệu năng → Nhất quán tài liệu → Kiểm thử được → Vệ sinh (assets, dead code) → Giấy phép.**

## Bước 2 — Sửa theo lớp, mỗi lớp một vòng lặp khép kín

Với mỗi lớp: áp template tương ứng → viết/bổ sung test bắt đúng lỗi cũ → chạy lại toàn bộ test cũ → boot thử và gọi luồng thật. Không gộp nhiều lớp vào một lần sửa lớn; mỗi vòng lặp phải tự đứng vững nếu dừng giữa chừng.

Các cặp lớp → template trong bộ này:
- Bảo mật (auth phân tầng, CORS, SSRF, escape) → `templates/rpc-guard.js`, `templates/config-env.js`, `templates/sanitize-vi.js`
- Dữ liệu bền → `templates/atomic-json-store.js`
- Cấu hình/hardcode → `templates/config-env.js`, `templates/env.example`
- Đúng đắn logic (khớp từ khoá, biên số, thứ tự ưu tiên) → `templates/sanitize-vi.js` (token), `templates/settings-schema.js`
- Phục hồi lỗi (worker chết, mất kết nối) → `templates/worker-supervisor.js`
- Hiệu năng sự kiện → `templates/event-aggregator.js`

## Bước 3 — Làm cho code kiểm thử được

1. Tách điểm khởi động khỏi định nghĩa module (mẫu `if (require.main === module)`), export có chủ đích các hàm thuần (sanitize, validate, parse) cho test.
2. Có cờ tắt tích hợp nặng qua env (ví dụ `TTS_DISABLED=1`) để test không cần tài khoản/model thật.
3. Bộ test tối thiểu bắt buộc: 1 test cho mỗi lỗi đã sửa (test phải *đỏ* trên code cũ và *xanh* trên code mới — kiểm chứng bằng cách chạy test trên bản gốc 1 lần), cộng test khói boot + gọi endpoint chính có và không có token.

## Bước 4 — Đồng bộ lại sự thật

Sau khi code đúng, sửa README/spec/comment cho khớp code (số lượng, ngưỡng, tên file, tính năng tồn tại thật). Mọi con số trong tài liệu phải truy được về 1 hằng số hoặc 1 lệnh đếm trong code. Xóa hoặc ghi rõ các tính năng tài liệu hứa mà code không có.

## Bước 5 — Bàn giao có mapping

Đơn vị bàn giao không phải là "code đã sửa" mà là bảng: **nợ → vị trí gốc → bản sửa → template → bằng chứng kiểm chứng (test/boot/log)**. Kèm danh sách nợ còn lại chưa sửa và lý do chấp nhận. Đây là đầu vào cho lần áp dụng tiếp theo và cho checklist của sản phẩm sau.

## Những dấu hiệu nhận biết nợ AI điển hình (để quét nhanh ở dự án mới)

- Endpoint/method không hề có kiểm tra quyền, nhưng trong số đó có thao tác phá huỷ hoặc kết nối ra ngoài.
- Server tự fetch URL do người dùng nhập; CORS `*`; token/secret/kênh/tên riêng của tác giả nằm cứng trong code và tự chạy khi khởi động.
- Dịch vụ trả phí (ảnh/API/model) gọi được trực tiếp bằng URL công khai mà không qua app — người lạ tạo tài nguyên, chủ tài khoản trả tiền (Denial-of-Wallet — case Cloudinary fetch mở, 2026-11-11).
- Dữ liệu lưu bằng 1 file ghi đè trực tiếp, danh sách người dùng/vật phẩm không có giới hạn tăng trưởng, state đầy đủ được tính lại và gửi đi sau mọi sự kiện nhỏ.
- Cài đặt nhận bằng spread tự do, không schema; key tài liệu nói có mà mặc định không có; con số trong README, spec và code là 3 số khác nhau.
- Tiến trình con/model chỉ spawn 1 lần, không restart, không timeout, cache không giới hạn dung lượng.
- File tham chiếu trong code không tồn tại trong repo (bị gitignore hoặc quên commit) và tài liệu cài đặt không nhắc.
- Không test, không CI, 1 commit duy nhất, spec nằm trong thư mục của framework AI (ví dụ `docs/superpowers/specs`) và đã lệch khỏi code.
