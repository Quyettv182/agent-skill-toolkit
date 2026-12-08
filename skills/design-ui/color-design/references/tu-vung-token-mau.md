# Từ vựng token màu ngữ nghĩa (chắt lọc từ Meta Astryx, MIT)

Nguồn: `packages/cli/assets/docs/tree/tokens-color.doc.mjs` của repo meta/astryx (bản lưu ở `được lưu kèm trong thư viện cá nhân). Astryx có khoảng 100 token `--color-*`; bảng dưới là khung vai trò để dùng khi đặt token cho bất kỳ giao diện/trang web nào, không phụ thuộc framework. Mọi token đều tồn tại theo cặp sáng/tối.

## Nguyên tắc đặt tên

Token mô tả **mục đích** (vai trò), không mô tả **hình thức** (màu cụ thể). `--color-text-primary` đúng; `--color-text-dark-gray` sai — vì giá trị của token thay đổi theo theme và theo chế độ sáng/tối, còn vai trò thì không.

## Các họ token

### Bề mặt (background) — theo thứ bậc lớp

| Token | Vai trò |
|---|---|
| `--color-background-body` | Nền trang ngoài cùng |
| `--color-background-surface` | Bề mặt chứa nội dung chính |
| `--color-background-card` | Thẻ nổi trên surface |
| `--color-background-popover` | Lớp nổi cao nhất (menu, tooltip, dialog) |
| `--color-background-muted` | Bề mặt lặng (vùng phụ, vùng tắt) |
| `--color-background-inverted` | Bề mặt đảo tông (khối tối trên trang sáng và ngược lại) |
| `--color-background-<hue>` | Nền nhuốm hue (blue, cyan, teal, green, yellow, orange, red, pink, purple, gray) — dùng cho vùng mang ngữ nghĩa hue đó, không dùng trang trí tự do |

Thứ bậc bắt buộc: **body → surface → card → popover**; mỗi lớp phải phân biệt được với lớp dưới nó.

### Chữ (text)

| Token | Vai trò |
|---|---|
| `--color-text-primary` | Chữ chính |
| `--color-text-secondary` | Chữ phụ |
| `--color-text-disabled` | Chữ bị vô hiệu — phải vẫn phân biệt được với chữ phụ |
| `--color-text-accent` | Chữ mang màu nhấn (link, hành động) |
| `--color-text-<status>` | error / success / warning / info |
| `--color-text-<hue>` | Chữ nhuốm hue khi hue mang nghĩa |

### Nội dung trên nền màu (on-*)

`--color-on-accent`, `--color-on-dark`, `--color-on-light`, `--color-on-<status>` và bản `-muted` của chúng: màu của chữ/icon **khi nó ngồi trên** nền accent/nền tối/nền sáng/nền trạng thái tương ứng. Chỉ dùng trên đúng nền cặp của nó — dùng `--color-on-accent` trên nền thường là lỗi kinh điển.

### Trạng thái (status)

Bốn trạng thái chuẩn: **info, success, warning, error**. Mỗi trạng thái có đủ bộ: token chính (`--color-error`...), bản lặng (`--color-error-muted`...), và theo từng họ (background/border/text/icon/on-*). Chọn token trạng thái **theo bề mặt nó ngồi lên**, không theo thói quen.

### Icon và đường viền (border)

- Icon: `--color-icon-primary / -secondary / -disabled / -accent / -<status> / -<hue>` — cùng hệ vai trò với text.
- Border: `--color-border` (mặc định), `--color-border-emphasized` (khi viền cần nổi hơn), `--color-border-<status>`, `--color-border-<hue>`.

### Lớp phủ tương tác (overlay) và thành phần phụ

| Token | Vai trò |
|---|---|
| `--color-overlay` | Lớp phủ mờ trên nội dung (scrim) |
| `--color-overlay-hover` / `--color-tint-hover` | Nhuốm khi hover — trong suốt, **kết hợp** với bề mặt dưới, không thay thế nó |
| `--color-overlay-pressed` | Nhuốm khi nhấn |
| `--color-track` | Rãnh của slider/progress |
| `--color-skeleton` | Khối chờ tải |
| `--color-shadow` | Màu bóng đổ |
| `--color-accent` / `--color-accent-muted` | Màu nhấn chính của thương hiệu và bản lặng của nó |
| `--color-neutral` | Màu trung tính gốc của hệ |

## Quy tắc cặp đôi

- Mọi quyết định màu là quyết định **cặp tiền cảnh + nền** cùng lúc; không chốt một màu đơn lẻ.
- Trạng thái (rest/hover/press/focus/selected/disabled) phải phân biệt được bằng tri giác ở **cả hai chế độ** sáng và tối.
- Màu trạng thái chỉ dùng cho đúng nghĩa trạng thái; màu nhấn (accent) không đóng vai trạng thái và ngược lại.
