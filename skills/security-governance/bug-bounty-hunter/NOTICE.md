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

## Phần bổ sung 2026-12-14 — Claude-Red (MIT, viết lại bằng lời nhà)

Hai reference `references/hunt-waf-bypass.md` và `references/hunt-parameter-pollution.md`
được chắt lọc và **viết lại hoàn toàn bằng lời nhà** ngày 2026-12-14 từ repo
**Claude-Red** của **SnailSploit / Kai Aizen** (https://github.com/SnailSploit/Claude-Red,
commit ghim `6196ba7464662de34e8744d359f175d1a7bca530`, giấy phép **MIT** — văn bản đầy đủ
ở `LICENSE-claude-red.txt` trong thư mục này; bản ghim lưu tại
`được lưu kèm trong thư viện cá nhân SHA-256 tarball
`13316467697cbaf238a5c63d62db84b5664526a1694294c8093e572a87b21651`).

Không chép nguyên văn đoạn nào. Nội dung gốc có phần do AI mở rộng và từng chứa ví dụ kỹ
thuật sai (PR #62 của upstream), nên từng mục đã được kiểm chứng khi viết lại: bảng hành
vi parser trùng lặp tham số được sửa đúng (ASP.NET nối phẩy, Flask lấy đầu, Express gom
mảng…), hai CVE trích sai của bản gốc bị loại, vài payload/mẫu khẳng định sai bị sửa hoặc
bỏ — chi tiết trong hồ sơ `được lưu kèm trong thư viện cá nhân

Phần KHÔNG lấy từ Claude-Red: toàn bộ danh mục tradecraft vượt khung bounty (EDR
evasion, shellcode, keylogger, C2, anti-forensics, persistence, lateral movement,
exfiltration, phishing/social engineering, evil-twin, deauth), phần scraping/bot-evasion
trong skill WAF gốc (IP dân cư, headless tàng hình, giải CAPTCHA, giả vân tay), mọi
script/workflow/installer, và các mục bản đồ chưa được duyệt (wireless, AD on-prem,
fuzzing). Reference AI/LLM (`offensive-ai-security`) chưa chắt lọc trong lượt này —
xem ghi chú trong SKILL.md.

## Phần bổ sung 2026-12-20 — Claude-Red mục 3 (MIT, viết lại bằng lời nhà)

Bốn reference `references/hunt-crypto-attacks.md`, `references/hunt-tls-attacks.md`,
`references/hunt-container-escape.md` và `references/hunt-dependency-confusion.md`
được chắt lọc và **viết lại hoàn toàn bằng lời nhà** ngày 2026-12-20 từ cùng repo
Claude-Red, commit ghim và giấy phép MIT như phần 2026-12-14 ở trên, sau khi người dùng
duyệt mục 3. Không chép nguyên văn đoạn nào. Từng khẳng định kỹ thuật đã kiểm chứng
lại khi viết: sửa độ dài payload Heartbleed (65.535 byte, không phải 16.384), hạ
CAP_NET_ADMIN khỏi hàng vector escape, bổ sung điều kiện kép của CVE-2020-15257 và
phạm vi cgroup v1, sửa cơ chế phân giải NuGet (phiên bản cao nhất trên mọi feed,
không phải thứ tự feed), sửa biến Go không tồn tại `GONOSUMCHECK` thành
`GONOSUMDB`/`GOPRIVATE`, thu hẹp điều kiện chiếm groupId Maven Central (cần xác minh
namespace), và loại bước pivot lateral movement sau escape. Chi tiết trong hồ sơ
`được lưu kèm trong thư viện cá nhân 41 mục loại trừ
trong chỉ mục nghiên cứu cách ly không bị động vào.
