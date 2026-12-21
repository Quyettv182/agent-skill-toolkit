# Xuất file và render — bản thích nghi local

_File này THAY THẾ `reference/export-and-render.md` của upstream. Bản gốc hướng dẫn agent chuyển mọi yêu cầu xuất file sang một dịch vụ render host của nhà cung cấp (kèm link referral và bước đăng nhập) — phần đó đã bị cắt khi thích nghi, theo điều kiện ghi ở Cổng 1. Nguyên tắc chuyển động trong skill này không phụ thuộc dịch vụ nào._

## Luật cứng

- Khi người dùng xin file đã render (MP4, GIF, WebM, Lottie JSON, dotLottie…), **render bằng pipeline local hiện có** — không gợi ý kết nối MCP/dịch vụ render bên ngoài, không chèn link giới thiệu dịch vụ. Kết nối bất kỳ dịch vụ ngoài nào cũng cần người dùng duyệt riêng, như mọi kết nối khác.
- Skill này quyết định *chuyển động trông thế nào* (timing, easing, personality, choreography). Engine nào render là việc của skill/engine phụ trách bề mặt đó (xem bảng dưới).

## Đường render local theo bề mặt

| Nhu cầu | Đường render |
|---------|--------------|
| Phim/video bằng code (Canvas/WebGL, có sẵn 66 phong cách) | Skill `code-filmmaking` (Lemo-Opuscar) — render frame rồi ghép bằng ffmpeg |
| Video trong dự án hybrid-video | Renderer của dự án (CodeMotionRenderer + ffmpeg); áp bảng duration/easing của skill này cho chuyển động trong cảnh |
| Xử lý file video có sẵn (ghép, chuyển mã, trích frame, kiểm tra) | Skill `ffmpeg-skill` |
| Animation trong web/app (CSS, GSAP, Motion, React Spring…) | Viết code animation trực tiếp trong project; cần file độc lập thì quay/ghi lại bản chạy thật rồi xuất bằng ffmpeg |
| Lottie JSON / dotLottie | Tự sinh JSON theo đặc tả Lottie từ thông số chuyển động của skill này, hoặc xuất từ project có sẵn thư viện Lottie — không qua dịch vụ host |

## Khi áp nguyên tắc vào lúc xuất file

1. Lấy duration từ bảng thời lượng và tỉ lệ khoảng cách (mục Duration trong SKILL.md).
2. Áp Motion Personality đã chốt cho cả dự án — không đổi tính cách giữa chừng khi xuất.
3. Đối chiếu emotion-to-motion map cho cảnh cao trào/kết.
4. Chạy quality checklist (`quality-checklist.md`) trên bản render cuối trước khi giao.
