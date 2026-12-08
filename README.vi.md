# Thư viện Skill cho Agent

**Ngôn ngữ:** [English](README.md) · Tiếng Việt

Một thư viện tuyển chọn gồm **73 skill** cho các công cụ lập trình và agent AI — Claude Code, Google Antigravity và Codex — đóng gói dưới dạng Agent Skill tự chứa (định dạng mở `SKILL.md`): mỗi skill là một thư mục mà agent nạp khi cần, gồm quy trình ra quyết định, tài liệu tham chiếu theo lĩnh vực, biểu mẫu và — ở những chỗ phù hợp — các bài kiểm tra hành vi (evals).

Skill được chia thành sáu nhóm:

| Nhóm | Số skill | Nội dung |
|---|---:|---|
| software-engineering | 13 | Chuẩn kiến trúc và kỷ luật ra quyết định cho coding agent, review mã, thiết kế codebase, TDD, dọn nợ kỹ thuật, đảo ngược mã nguồn |
| quality-verification | 8 | Săn lỗi, chẩn đoán bug, kiểm chứng tuyên bố, kiểm chứng theo thuộc tính, chấm hai người độc lập |
| security-governance | 10 | Quét bảo mật và review bảo mật mã, gia cố agent, rà soát phụ thuộc, quản trị skill |
| video-media | 12 | Đạo diễn video AI, làm phim bằng code, tự động hoá quảng cáo sản phẩm, giọng nói và phát âm tiếng Việt, pipeline media |
| design-ui | 5 | Trí tuệ thiết kế UI/UX, chấm điểm chất lượng UI, thiết kế màu |
| business-marketing | 25 | Nghiên cứu ngách đến đóng gói offer, nghiên cứu khách hàng, định vị, định giá, nội dung và tăng trưởng |

> Repo công khai này là **bản xuất đã kiểm lọc** của một thư viện làm việc lớn hơn. Chỉ các skill được duyệt công khai mới xuất hiện tại đây; việc xuất là một chiều và mọi skill xuất ra đều qua một lượt quét tự động loại nội dung nội bộ trước khi vào repo.

## Cài đặt

Script cài đặt là script sao chép thuần (không dùng mạng, không tải-và-chạy). Clone repo này, rồi chọn agent đích và phạm vi:

```bash
./install.sh                              # mọi skill, cho Claude Code + Antigravity + Codex (toàn cục)
./install.sh claude                       # Claude Code     -> ~/.claude/skills
./install.sh antigravity                  # Antigravity     -> ~/.gemini/config/skills (+ thư mục IDE cũ)
./install.sh codex                        # Codex           -> ~/.codex/skills
./install.sh codex --category design-ui   # chỉ một nhóm
./install.sh claude --skill <name>        # chỉ một skill
./install.sh --project /path/to/repo claude   # cài theo dự án
./install.sh codex --category design-ui --dry-run   # chỉ in kế hoạch, không ghi gì
```

Khởi động lại agent (hoặc mở cuộc trò chuyện mới) sau khi cài. Skill tự kích hoạt khi có việc khớp, hoặc gọi trực tiếp theo tên.

## Bằng chứng chất lượng

Các skill trong thư viện này được thích nghi qua quy trình tiếp nhận ba cổng (quét từ xa bằng siêu dữ liệu → tải về vùng cách ly có ghim băm → phân tích tĩnh thuần) và, ở những skill có kèm evals hành vi, các eval đó được chạy thật. Ví dụ: test case `small-change-no-overengineering` đi kèm skill software-engineering-standards đã được chạy trọn qua Antigravity với skill được nạp, đạt **6/6 tiêu chí chấm** — kể cả các tiêu chí về sự kiềm chế (không thêm tầng mới, không tạo ADR cho thay đổi vụn vặt) — và lượt chạy thử cùng bản diff đã được agent của người duy trì kiểm chứng độc lập lại.

## Giấy phép

MIT — xem [LICENSE](LICENSE). Các skill thích nghi từ dự án mã nguồn mở thượng nguồn giữ ghi công thượng nguồn trong một dòng credits ngắn và các file giấy phép đi kèm.
