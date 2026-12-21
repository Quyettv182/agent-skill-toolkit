# Lớp tấn công chọn lọc ngoài bộ rule chính

> Bổ sung 2026-12-11, thích nghi chọn lọc từ các file lớp tấn công của
> cloudflare/security-audit-skill (Cloudflare, Inc., MIT, commit `b76cf16b`)
> — viết lại bằng lời nhà, chỉ lấy họ lỗi khớp sản phẩm nhà; phần gắn hệ
> sinh thái Cloudflare và quy mô enterprise không lấy.
> Hồ sơ: được lưu kèm trong thư viện cá nhân

Bộ rule chính (kinh điển + SaaS/AI) phủ vùng web/SaaS/AI. File này là
checklist bổ sung cho năm lớp nằm ngoài vùng đó mà sản phẩm nhà thật sự chạm:
app native (Rust/Tauri), đường phát hành, hạ tầng tự host, vòng đời dữ liệu,
và cạn tài nguyên. **Chỉ nạp lớp nào khớp repo đang rà** — ghi lớp đã nạp và
lớp bỏ qua vào mục độ phủ. Kỷ luật tạo finding không đổi: vẫn phải nêu được
đường khai thác cụ thể, trace về nguồn dữ liệu, phân loại primitive/finding
có điều kiện như phuong-phap §3.5–3.7; checklist dưới đây chỉ gợi ý chỗ nhìn.

## 1. An toàn bộ nhớ và binary (app native: Rust, Tauri, FFI)

Rust an toàn mặc định — bề mặt thật nằm ở chỗ nó thôi an toàn:

- **`unsafe` block và FFI:** mỗi `unsafe` phải trả lời được bất biến nào nó
  dựa vào và ai bảo đảm bất biến đó. Con trỏ thô từ phía C/C++/hệ điều hành
  đi vào Rust mà không kiểm null/độ dài/vòng đời là ứng viên finding.
  Callback từ thư viện native giữ tham chiếu tới dữ liệu Rust đã giải phóng
  (use-after-free qua FFI) là họ lỗi kinh điển ở biên này.
- **Số nguyên và biểu diễn:** phép tính trên độ dài/kích thước lấy từ đầu vào
  (file media, header định dạng) tràn số hoặc âm hoá trước khi cấp phát/đọc;
  ép kiểu `as` cắt ngắn âm thầm giữa `usize`/`u32`/`i64` ở biên file/mạng.
- **Panic là từ chối dịch vụ:** `unwrap`/`expect`/index trực tiếp trên đường
  xử lý đầu vào không tin cậy (file người dùng mở, dữ liệu tải về) — một file
  hỏng làm sập app là lỗi khả dụng; trong Tauri, panic ở command handler còn
  có thể giết cả tiến trình chứa webview.
- **Biên IPC của Tauri/desktop:** command phía Rust phơi cho webview là điểm
  vào như route HTTP — kiểm: command nào webview gọi được mà không cần ý định
  người dùng, tham số đường dẫn/lệnh có được kiểm chứa đựng không, capability/
  allowlist của Tauri có mở rộng hơn việc app cần không, nội dung web từ xa
  (nếu có) có chạm được IPC không.
- **Nạp binary/plugin:** app nạp DLL/.so/plugin từ thư mục người dùng ghi được,
  hoặc cập nhật tự động không kiểm chữ ký/hash — đường chiếm quyền qua file
  đặt sẵn. Kiểm cả thứ tự tìm thư viện (search order) trên Windows.

## 2. Chuỗi cung ứng và phát hành (supply-chain / release)

- **Đầu vào build:** dependency có ghim phiên bản + lockfile không; script
  cài đặt (`postinstall`, `build.rs`, setup script) của dependency chạy code
  tuỳ ý lúc build — dependency mới thêm có script cài đặt là điểm phải nhìn
  tay. Gói tên gần giống gói nổi tiếng (typosquat) và gói do AI bịa đã có
  rule 05; lớp này nhìn thêm: nguồn tải có phải registry chính thức không,
  có bước nào tải-và-chạy từ URL không ghim hash không.
- **CI/automation:** workflow có quyền ghi rộng hơn việc nó làm không; action
  bên thứ ba có ghim SHA không hay trôi theo tag; dữ liệu không tin cậy
  (tiêu đề PR, tên branch, nội dung issue) có nội suy thẳng vào lệnh shell
  trong workflow không; secret CI có lộ qua log/artifact không.
- **Phát hành và cập nhật:** bản phát hành có checksum/chữ ký để người dùng
  đối chiếu không; kênh cập nhật tự động có kiểm chữ ký trước khi chạy bản
  mới không, có chống hạ cấp (downgrade) về bản cũ có lỗ hổng không; khoá ký
  nằm ở đâu, ai chạm được.
- **Artifact:** bản build đóng gói kèm file thừa (`.env`, bản đồ nguồn chứa
  đường dẫn nội bộ, fixture có credential thật) là lộ thông tin qua đường
  phát hành, không qua code chạy.

## 3. Cloud và triển khai (ở mức nhà dùng: VPS, container, dịch vụ tự host)

- **Danh tính workload:** dịch vụ chạy bằng credential nào, phạm vi có rộng
  hơn việc nó làm không; credential dài hạn ghi cứng trong cấu hình triển
  khai thay vì kho bí mật/biến môi trường có phạm vi.
- **Cửa vào mạng:** cổng nào mở ra internet mà chỉ đáng lẽ nội bộ (cơ sở dữ
  liệu, bảng điều khiển, endpoint debug/metrics); reverse proxy có tin header
  `X-Forwarded-*` từ bất kỳ ai không (giả IP, vượt giới hạn theo IP); TLS
  tắt ở một chặng nào trong chuỗi không.
- **Container:** chạy root không cần thiết, mount thư mục host rộng (đặc biệt
  socket Docker — mount được là chiếm host), image nền trôi tag `latest`,
  secret nướng vào image layer.
- **Kho lưu trữ quản lý:** bucket/thư mục chia sẻ công khai ngoài ý định;
  URL ký sẵn (signed URL) hết hạn quá dài hoặc không hết hạn; bản sao lưu
  chứa dữ liệu nhạy mà quyền đọc rộng hơn dữ liệu gốc.
- **Tên và route:** subdomain/route trỏ tới dịch vụ đã xoá (dangling DNS —
  người khác đăng ký lại dịch vụ đích là chiếm tên); trang lỗi mặc định lộ
  phiên bản/phần mềm.

## 4. Cách ly và vòng đời dữ liệu

Rule 25 đã phủ cách ly tenant lúc đọc/ghi thường. Lớp này nhìn phần vòng đời
quanh nó:

- **Dữ liệu phái sinh:** bản sao dữ liệu nhạy sinh ra ngoài đường chính —
  cache, chỉ mục tìm kiếm, embedding, thumbnail, bản xuất báo cáo — có mang
  theo cùng luật cách ly và quyền xoá như dữ liệu gốc không. Xoá bản gốc mà
  bản phái sinh còn là chưa xoá.
- **Xuất / sao lưu / khôi phục / di trú:** chức năng export có kiểm quyền
  theo từng đối tượng như đường đọc thường không (export hay là đường vòng
  qua phân quyền); file sao lưu/khôi phục có chứa dữ liệu của tenant khác
  khi khôi phục một tenant không; di trú dữ liệu có để lại bản cũ đọc được
  không.
- **Xoá và thu hồi:** xoá tài khoản/dữ liệu là xoá thật hay chỉ ẩn cờ — bản
  ghi còn truy vấn được qua đường phụ (API cũ, tìm kiếm, liên kết chia sẻ
  cũ) không; thu hồi quyền/token có hiệu lực ngay hay phiên cũ sống tiếp
  tới hết hạn tự nhiên (chồng rule 30, nhìn ở phía dữ liệu).
- **Trạng thái đã kết thúc:** đối tượng đã hết hạn/đã huỷ/đã chốt mà vẫn
  được chấp nhận ở một đường nào đó (liên kết cũ, token cũ, bản ghi đã
  đóng) — họ lỗi "lifecycle" chỉ lộ khi hỏi theo vòng đời, không lộ khi đọc
  từng handler.

## 5. Cạn tài nguyên và khả dụng

Chồng rule 31; lớp này bổ sung góc nhìn hệ thống:

- **Khuếch đại tính toán:** đầu vào nhỏ gây việc lớn không tương xứng — giải
  nén nở to (zip bomb), biểu thức chính quy quay lui thảm hoạ, truy vấn
  lồng nhau theo dữ liệu người dùng, xử lý media không trần kích thước/độ
  phân giải/thời lượng.
- **Tích luỹ không trần:** hàng đợi, log, file tạm, bản ghi phiên, kết nối
  mở — thứ gì lớn lên theo đầu vào người dùng mà không có trần và không có
  dọn dẹp thì là ứng viên.
- **Hạn ngạch và lịch:** việc nền do người dùng kích được có giới hạn tần
  suất/đồng thời không; một tenant ăn hết tài nguyên chung (CPU, kết nối cơ
  sở dữ liệu, hạn ngạch API ngoài) làm tenant khác chết theo.
- **Hỏng và khôi phục:** lỗi ở một phụ thuộc (API ngoài chậm/chết) có làm
  cạn pool kết nối/luồng của chính mình không — thiếu timeout ở lời gọi ra
  ngoài là dạng cạn tài nguyên tự gây phổ biến nhất.
