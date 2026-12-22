# Thư viện Skill cho Agent

**Ngôn ngữ:** [English](README.md) · Tiếng Việt

Một thư viện tuyển chọn gồm **76 skill** cho các công cụ lập trình và agent AI — Claude Code, Google Antigravity và Codex — đóng gói dưới dạng Agent Skill tự chứa (định dạng mở `SKILL.md`): mỗi skill là một thư mục mà agent nạp khi cần, gồm quy trình ra quyết định, tài liệu tham chiếu theo lĩnh vực, biểu mẫu và — ở những chỗ phù hợp — các bài kiểm tra hành vi (evals).

Skill được chia thành sáu nhóm:

| Nhóm | Số skill | Nội dung |
|---|---:|---|
| software-engineering | 15 | Chuẩn kiến trúc và kỷ luật ra quyết định cho coding agent, review mã, thiết kế codebase, TDD, dọn nợ kỹ thuật, đảo ngược mã nguồn |
| quality-verification | 8 | Săn lỗi, chẩn đoán bug, kiểm chứng tuyên bố, kiểm chứng theo thuộc tính, chấm hai người độc lập |
| security-governance | 10 | Quét bảo mật và review bảo mật mã, gia cố agent, rà soát phụ thuộc, quản trị skill |
| video-media | 13 | Đạo diễn video AI, làm phim bằng code, tự động hoá quảng cáo sản phẩm, giọng nói và phát âm tiếng Việt, pipeline media |
| design-ui | 5 | Trí tuệ thiết kế UI/UX, chấm điểm chất lượng UI, thiết kế màu |
| business-marketing | 25 | Nghiên cứu ngách đến đóng gói offer, nghiên cứu khách hàng, định vị, định giá, nội dung và tăng trưởng |

> Repo công khai này là **bản xuất đã kiểm lọc** của một thư viện làm việc lớn hơn. Chỉ các skill được duyệt công khai mới xuất hiện tại đây; việc xuất là một chiều và mọi skill xuất ra đều qua một lượt quét tự động loại nội dung nội bộ trước khi vào repo.

## Cài đặt

Bộ cài chạy offline với Python 3.10 trở lên và thư viện chuẩn. Trên macOS,
Linux hoặc Git Bash, chạy `./install.sh`. Trên Windows PowerShell, chạy
`py -3 .\install.py` với cùng tham số.

```bash
./install.sh --list
./install.sh codex --category design-ui --dry-run
./install.sh claude --skill tdd --diff
./install.sh all --project "./Dự án mẫu" --dest "codex=.custom/skills" --dry-run
```

Chọn `claude`, `antigravity` (hoặc `agy`), `codex` hoặc `all` (mặc định).
Có thể kết hợp `--category` và `--skill`.

| Agent | Cài cho người dùng | Cài với `--project PATH` |
|---|---|---|
| Claude Code | `~/.claude/skills` | `PATH/.claude/skills` |
| Antigravity | `~/.gemini/config/skills` và `~/.gemini/antigravity/skills` cho IDE cũ | `PATH/.agents/skills` |
| Codex | `~/.agents/skills` | `PATH/.agents/skills` |

`--legacy-codex-path` chọn đích Codex cũ `.codex/skills` hoặc
`$CODEX_HOME/skills` nếu đã đặt biến này khi cài cho người dùng. Dùng
`--dest AGENT=PATH` để chọn đích riêng cho từng agent. Đường dẫn tương đối
tính từ `--project`, hoặc từ thư mục đang chạy lệnh khi cài cho người dùng.
Đường dẫn nguồn luôn tính tương đối theo checkout.

Skill cài đặt có tiền tố mặc định `q-toolkit-`. Dùng `--no-prefix` để giữ
tên trong thư viện hoặc `--prefix demo-` để chọn tiền tố khác. Trường
`name` trong skill đã cài khớp tên thư mục. Skill đã đổi tên thành
`go-to-market` vẫn nhận tham số cũ `--skill go_to_market`.

`--dry-run` liệt kê thay đổi theo tệp. `--diff` bật chế độ xem trước và
hiển thị khác biệt của tệp UTF-8 tối đa 256 KiB. Bộ cài bỏ qua bản trùng
khớp và dừng khi gặp xung đột. Dùng `--force` sau khi duyệt kế hoạch để sao
lưu và thay thế các thư mục xung đột.

Mỗi lượt cài có thay đổi in đường dẫn `receipt.json`. Giữ biên nhận cùng
các thư mục giao dịch nằm cạnh những vị trí đã cài.

```bash
./install.sh --rollback "/duong-dan/receipt.json" --dry-run
./install.sh --rollback "/duong-dan/receipt.json"
```

Rollback khôi phục bản cài trước đó và kiểm tra các chỉnh sửa cục bộ trước
khi ghi vào thư mục skill. Khởi động lại agent hoặc mở phiên mới để nạp
thay đổi.

## Bằng chứng chất lượng

Các skill trong thư viện này được thích nghi qua quy trình tiếp nhận ba cổng (quét từ xa bằng siêu dữ liệu → tải về vùng cách ly có ghim băm → phân tích tĩnh thuần) và, ở những skill có kèm evals hành vi, các eval đó được chạy thật. Ví dụ: test case `small-change-no-overengineering` đi kèm skill software-engineering-standards đã được chạy trọn qua Antigravity với skill được nạp, đạt **6/6 tiêu chí chấm** — kể cả các tiêu chí về sự kiềm chế (không thêm tầng mới, không tạo ADR cho thay đổi vụn vặt) — và lượt chạy thử cùng bản diff đã được agent của người duy trì kiểm chứng độc lập lại.

## Giấy phép

MIT — xem [LICENSE](LICENSE). Các skill thích nghi từ dự án mã nguồn mở thượng nguồn giữ ghi công thượng nguồn trong một dòng credits ngắn và các file giấy phép đi kèm.
