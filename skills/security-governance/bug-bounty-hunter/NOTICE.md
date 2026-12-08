# NOTICE — Ghi công và giấy phép của skill `bug-bounty-hunter`

Skill này được thích nghi ngày 2026-12-02 từ repo **Claude-BugHunter** của **Sachin Sharma**:

- Repo: https://github.com/elementalsouls/Claude-BugHunter
- Bản ghim: commit `49cfc2aa8d87adf8fa3d540d2eea7aca02e9e3b4` (commit người-viết 2026-11-27; HEAD sống đã trôi +22 commit toàn bot biểu đồ sao tại thời điểm lấy)
- SHA-256 tarball bản ghim: `b165fe82af3df38701165fdd6cf865d7ace42555e5b21691296bbfbb737fcf95`
- Bản ghim lưu tại: `được lưu kèm trong thư viện cá nhân

## Phần chép nguyên văn — CC BY 4.0

Toàn bộ file trong `references/` mang khối "Ghi công" ở đầu file (trừ hai file viết lại
`mau-bao-cao.md` và các file do nhà tự viết) là nội dung gốc của Sachin Sharma / Claude-BugHunter,
chép nguyên văn theo giấy phép **CC BY 4.0** (Creative Commons Attribution 4.0 International) —
văn bản giấy phép đầy đủ nằm ở file `LICENSE-CONTENT` trong thư mục này. Nhóm này gồm: các
`hunt-*` (tầng 1, tầng 2 và nhóm doanh nghiệp/hạ tầng), `chain.md`, nhóm OSINT
(`offensive-osint.md`, `osint-*.md`, `osint-methodology*.md`) và bảng
`mau-nhan-dien-secret.md` (rút từ `skills/offensive-osint/references/secret-patterns.md`).

Nội dung bên trong các `hunt-*` được tác giả chưng cất từ các báo cáo bug bounty **đã công khai**
(disclosed reports của HackerOne/Bugcrowd — đã được nền tảng và hãng bị ảnh hưởng đồng ý công bố).

Một số `hunt-*` chứa đóng góp cộng đồng qua pull request. Theo `docs/credits.md` và mục
Licensing trong `CONTRIBUTING.md` của repo gốc, đóng góp được cấp phép theo cùng điều khoản
của repo; việc truy vết ở đây ở mức repo, không truy vết từng dòng theo từng tác giả.

## Phần nền vendor — MIT (đã viết lại, không chép văn bản)

Ba mảng phương pháp của skill này — cổng xác thực 7 câu hỏi, quy trình phiên săn 5 pha và
khuôn mẫu báo cáo — có nền gốc là nội dung **vendor (chép nguyên) từ repo
`shuvonsec/claude-bug-bounty`** (https://github.com/shuvonsec/claude-bug-bounty, giấy phép **MIT**)
vào trong Claude-BugHunter, theo `docs/credits.md` của repo gốc (mục "Vendored foundation":
8 skill + 12 slash command, trong đó có `triage-validation`, `bb-methodology`, `report-writing`).

Trong skill `bug-bounty-hunter`, cả ba mảng này đã được **viết lại hoàn toàn bằng lời nhà** theo
hiến chương bảo mật song nhiệm của nhà — không chép nguyên văn bản MIT nào. Ghi công này được
giữ để truy vết nguồn gốc phương pháp. Văn bản giấy phép MIT của repo đóng gói Claude-BugHunter
nằm ở file `LICENSE` trong thư mục này. Nếu sau này có ý định chép nguyên bất kỳ đoạn vendor
nào, phải kèm văn bản MIT của `shuvonsec/claude-bug-bounty` cho phần đó.

Ghi nhận một điểm không nhất quán trong repo gốc: `NOTICE` của repo viết repo "không phân phối
lại skill cộng đồng trực tiếp", trong khi `docs/credits.md` liệt kê tường minh phần vendor và
các file đó thực tế nằm trên đĩa. Bản thích nghi này lấy `docs/credits.md` làm căn cứ truy vết.

## Phần KHÔNG lấy từ repo gốc

Các phần sau bị cắt hoàn toàn, không có mặt trong skill này dưới bất kỳ dạng nào: `engine/` và
`cbh/` (mã chạy thật), `commands/autopilot.md` và mọi cơ chế tự động hoá vòng săn, `mcp/`
(MCP HackerOne), toàn bộ script (`.py`/`.sh`/`.ps1`), installer, `.claude-plugin/`,
banner/sponsor/branding của upstream, hai file OSINT bị cờ phạm vi
(`breach-and-credentials.md`, `secret-validators.md` — dùng credential/secret của bên thứ ba),
và ba lớp săn tài khoản hàng loạt (`hunt-brute-force`, `hunt-captcha-bypass`, `hunt-mfa-bypass`).

Chi tiết căn cứ: `được lưu kèm trong thư viện cá nhân
`được lưu kèm trong thư viện cá nhân
`được lưu kèm trong thư viện cá nhân
`được lưu kèm trong thư viện cá nhân
