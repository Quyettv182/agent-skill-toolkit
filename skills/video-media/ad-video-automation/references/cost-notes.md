# Số liệu chi phí — ad-video-automation

> **Bản chụp 2026-10 — kiểm lại giá trước khi báo.** Toàn bộ số trong
> file này là số tại thời điểm 2026-10 (nguồn gốc ghi ngày
> 2026-10-09). Credit, giá và gói dịch vụ thay đổi theo thời gian:
> không dùng các số này làm số hiện hành, và kiểm lại giá thật trước
> khi báo chi phí cho bất kỳ ai.

## Google Flow — đường mặc định (Veo 3.1)

Số liệu tại bản chụp 2026-10, với tài khoản Google AI Pro:

- Ngân sách credit: **1.000 credits/tháng + 50 credits/ngày**, không
  cộng dồn sang kỳ sau.
- Giá theo tầng sinh: **Lite 10 credits** (dùng cho nháp) / **Fast 20
  credits** (mức chính) / **Quality 100 credits** (ảnh hero và bản
  final).
- Ngân sách mẫu cho một quảng cáo 17 giây: 5 block nháp × Fast 20 +
  3 block final × Quality 100 ≈ **400 credits/quảng cáo** — nằm trong
  ngân sách tháng ở trên, chi phí tiền mặt bằng 0.
- Nâng lên 1080p miễn phí cho thuê bao (tại thời điểm bản chụp).
- Flow không có API sinh video công khai → hợp đồng bán tự động:
  agent lên kế hoạch và chuẩn bị prompt, người dùng bấm generate
  trong Flow.

## GPT Image 2.5 — đường nâng cấp ảnh hero (key trả phí, phải duyệt)

Chỉ dùng khi ảnh hero sinh bằng đường mặc định không qua được kiểm
tra typography trên bao bì. Số liệu tại bản chụp 2026-10:

- Phát hành 2026-09-08. Hai model API: `gpt-image-2.5-flare` (tốc độ)
  và `gpt-image-2.5-sunburst` (sửa ảnh chính xác).
- Giá token: $5/1M token chữ đầu vào, $8/1M token ảnh đầu vào,
  $30/1M token ảnh đầu ra — tương đương khoảng $0,006–0,211 cho một
  ảnh 1024×1024.
- Thực tế cho pipeline này: **2 ảnh hero tốn dưới $0,50**.
- Ảnh đầu ra mang dấu truy vết C2PA + SynthID.
- Đường này cần OpenAI API key và thanh toán → **chỉ chạy khi người
  dùng đã duyệt tường minh** (luật cứng 1 trong SKILL.md). Không tự
  cấp key, không tự đăng ký, không tự tính tiền.
