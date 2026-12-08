# Tải và đối chiếu trọng số SAM 2.1 — quy trình bắt buộc

Trọng số (checkpoint) là bộ số đã huấn luyện sẵn, phần "não" của mô hình, tải
riêng ngoài repo. File trọng số của SAM 2 có đuôi `.pt` — định dạng **pickle**
của Python: nạp pickle về nguyên tắc có thể chạy mã nhúng trong file. Vì vậy
mọi file `.pt` bị coi là **không tin cậy cho tới khi nạp trong môi trường cô
lập**, và nguồn tải + dấu vân tay (SHA-256) là hai hàng rào chính. Upstream
**không công bố checksum** — nhà tự ghi SHA-256 khi tải và đối chiếu chéo hai
kênh chính thức; hai kênh cho hai dấu vân tay khác nhau là dừng ngay.

## Hai kênh chính thức duy nhất

**Kênh 1 — CDN của Meta** (đúng danh sách trong `checkpoints/download_ckpts.sh`
của bản ghim `2b90b9f5`), gốc `https://dl.fbaipublicfiles.com/segment_anything_2/092824/`:

- `sam2.1_hiera_tiny.pt`
- `sam2.1_hiera_small.pt`
- `sam2.1_hiera_base_plus.pt`
- `sam2.1_hiera_large.pt`

**Kênh 2 — Hugging Face chính thức của facebook**, bốn repo dòng 2.1:
`facebook/sam2.1-hiera-tiny`, `facebook/sam2.1-hiera-small`,
`facebook/sam2.1-hiera-base-plus`, `facebook/sam2.1-hiera-large`
(mỗi repo chứa đúng file `.pt` tương ứng ở kênh 1).

Ngoài hai kênh này: **không tải ở đâu khác** — không bản đóng gói lại, không
link rút gọn, không gói "full cho tiện" từ bên thứ ba.

## Quy trình tải (chỉ trong lượt thử cô lập / môi trường được duyệt)

1. Tải file của biến thể cần dùng từ kênh 1 về thư mục trọng số của môi
   trường thử. Chỉ tải biến thể sắp chạy — không tải cả bốn "để dành".
2. Ghi SHA-256 ngay: `sha256sum sam2.1_hiera_tiny.pt` → ghi vào sổ trọng số
   của dự án kèm ngày tải, kênh tải, biến thể, commit thư viện đi kèm
   (`2b90b9f5ceec907a1c18123530e92e794ad901a4`).
3. Tải cùng file từ kênh 2, tính SHA-256, **đối chiếu chéo**: hai dấu vân tay
   phải trùng nhau. Lệch → xoá cả hai bản, báo lại, không nạp bản nào.
4. Chỉ nạp file đã qua bước 3, và chỉ trong môi trường của lượt thử/môi
   trường sản xuất đã duyệt. Không nạp trên máy phân tích, không nạp để
   "xem thử nó là gì".
5. Mỗi lần chạy sinh mask, script keo tự ghi SHA-256 của trọng số đã dùng
   vào `manifest.json` — truy vết được mask nào do bộ trọng số nào sinh ra.

## Sổ trọng số (mẫu — điền khi tải thật)

| Biến thể | File | Kênh 1 SHA-256 | Kênh 2 SHA-256 | Khớp? | Ngày tải |
|---|---|---|---|---|---|
| tiny | `sam2.1_hiera_tiny.pt` | — | — | — | Chưa tải |
| small | `sam2.1_hiera_small.pt` | — | — | — | Chưa tải |
| base_plus | `sam2.1_hiera_base_plus.pt` | — | — | — | Chưa tải |
| large | `sam2.1_hiera_large.pt` | — | — | — | Chưa tải |

## Giấy phép đi kèm khi chép mã

- Mã nguồn và trọng số SAM 2 đều **Apache 2.0** (đã xác nhận toàn văn trên
  bản đĩa ở cổng 2+3; không giấy phép mô hình riêng, không cấm thương mại).
  Mọi bản sao mã/vendor vào sản phẩm giữ nguyên file `LICENSE` (bản chép
  nguyên nằm ở gốc thư mục skill này) + thông báo bản quyền Meta.
- **Điều kiện LICENSE_cctorch (BSD 3-Clause):** chỉ phát sinh khi chép file
  `sam2/csrc/connected_components.cu` — tức khi môi trường chạy thật **biên
  dịch extension CUDA**. Mặc định nhà dùng `SAM2_BUILD_CUDA=0` (không biên
  dịch, không chép file `.cu`) nên điều kiện này không kích hoạt. Khi nó
  kích hoạt, file `references/LICENSE_cctorch` trong skill này phải đi kèm
  bản sao mã đó.
- Dataset SA-V (CC BY 4.0) không thuộc quy trình này: suy luận không cần
  dataset; không tải dataset vào bất kỳ khâu nào trừ nhu cầu đánh giá riêng
  ở tầng B được duyệt.
