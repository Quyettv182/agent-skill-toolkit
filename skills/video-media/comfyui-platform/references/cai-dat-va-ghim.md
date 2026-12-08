# Cài tay từ bản ghim và kiểm tra sau cài

Tài liệu này chỉ được dùng trong một **lượt thử cô lập đã được duyệt riêng**. Có file này trong tay không phải là giấy phép chạy — xem điều kiện đứng trong SKILL.md. Mọi bước dưới đây đi đường cài tay từ mã nguồn tại commit ghim; ba kênh Comfy Desktop / Windows Portable / comfy-cli bị cấm tuyệt đối.

## 0. Chuẩn bị thư mục lượt thử

- Tạo một thư mục riêng cho lượt thử, ngoài mọi thư mục dự án và ngoài thư mục skill này. Lượt thử không dùng credential nào, không đăng nhập tài khoản nào, không mở dịch vụ thường trú.
- Ghi sẵn một file bản kê (mẫu ở cuối tài liệu) trong thư mục lượt thử; mọi giá trị thực tế của lượt (phiên bản torch đã chọn, ngày cài, máy thuê nào) ghi vào đó, không ghi vào skill.

## 1. Lấy đúng bản ghim

Bản ghim hiện hành (bảng đầy đủ trong SKILL.md):

- Commit: `0d0e105153c02261519a6a552c52ec1cd5d9855e`
- SHA-256 tarball: `524cf0bb239b7fd8cf75bfa324d671711cdfcc0d597809e3728d0032590e543f`
- Kích thước tarball: 13.017.238 byte

Các bước:

1. (Tuỳ chọn, để biết bản ghim còn là HEAD hay đã trôi) Kiểm HEAD từ xa:

   ```bash
   git ls-remote https://github.com/Comfy-Org/ComfyUI.git HEAD refs/heads/master
   ```

   HEAD đã trôi là chuyện bình thường (repo commit mỗi ngày) — **vẫn chỉ tải đúng commit ghim**, không bám theo HEAD.
2. Tải tarball của đúng commit ghim:

   ```bash
   curl -L -o comfyui-ghim.tar.gz \
     https://github.com/Comfy-Org/ComfyUI/archive/0d0e105153c02261519a6a552c52ec1cd5d9855e.tar.gz
   ```
3. Kiểm SHA-256 trước khi giải nén — lệch một ký tự cũng dừng, không giải nén:

   ```bash
   sha256sum comfyui-ghim.tar.gz
   # phải ra: 524cf0bb239b7fd8cf75bfa324d671711cdfcc0d597809e3728d0032590e543f
   ```
4. Giải nén vào thư mục lượt thử, bỏ tiền tố thư mục gốc của tarball:

   ```bash
   mkdir -p comfyui && tar -xzf comfyui-ghim.tar.gz -C comfyui --strip-components=1
   ```
5. Đối chiếu nhanh: cây giải nén phải có 1.366 file và khớp cấu trúc bản tham chiếu cố định trong quarantine (`được lưu kèm trong thư viện cá nhân). Lệch số file thì dừng và báo lại — có thể tarball đã bị thay hoặc tải thiếu.

## 2. Cài phụ thuộc — tự ghim torch

- Tạo môi trường Python riêng (venv) trong thư mục lượt thử; không cài vào Python hệ thống.
- **Torch phải tự ghim.** File `requirements.txt` của repo không ghim phiên bản `torch`/`torchvision` — cài thẳng sẽ lấy bản mới nhất tại thời điểm cài và không tái lập được. Cách làm: chọn một phiên bản torch khớp bản CUDA của máy thuê, cài nó trước với số phiên bản viết tường minh, rồi mới cài phần còn lại:

  ```bash
  python -m venv .venv && . .venv/bin/activate
  pip install "torch==<PHIEN-BAN-DA-CHON>" "torchvision==<PHIEN-BAN-DI-KEM>"
  pip install -r comfyui/requirements.txt
  ```

  Ghi cả hai số phiên bản đã chọn vào bản kê. Lần cài sau (kể cả trên máy thuê khác) dùng lại đúng số đó.
- Các gói của chính Comfy-Org trong `requirements.txt` đã được hãng ghim chặt (frontend `1.59.10`, workflow-templates `0.11.118`, embedded-docs `0.5.17`, aimdo `0.6.0`, kitchen `0.2.42`) — cứ để nguyên, không nới phiên bản.
- **Không cài** `manager_requirements.txt` (đó là gói Manager — cấm) và **không cài** `agent_requirements.txt` (gói `comfy-agent` — chưa qua cổng). Hai file này nằm cạnh `requirements.txt` và rất dễ cài nhầm theo quán tính "cài hết các file requirements" — kiểm tra lại lệnh đã chạy trước khi bấm tiếp.

## 3. Kiểm tra thư mục custom_nodes/

Ngay sau khi giải nén và trước lần khởi động đầu tiên:

```bash
ls -la comfyui/custom_nodes/
```

Thư mục này phải trống (trừ file giữ chỗ `__init__.py` hoặc tương tự nếu bản ghim có sẵn). Bất kỳ thư mục lạ nào xuất hiện ở đây đều là mã sẽ chạy với toàn quyền tiến trình ngay khi ComfyUI khởi động — xoá và tìm hiểu nguồn gốc trước khi chạy tiếp. Ở Hồ sơ NODE-ĐÃ-QA-CỔNG, thư mục này chỉ được chứa đúng các node trong danh sách trắng của hồ sơ.

## 4. Khởi động khô với Hồ sơ KÍN

Lần khởi động đầu tiên của mọi lượt thử luôn là Hồ sơ KÍN:

```bash
cd comfyui && python main.py --offline --disable-all-custom-nodes --listen 127.0.0.1 --port 8188
```

Dấu hiệu đạt:

- Tiến trình khởi động xong mà không báo lỗi nạp node (không có node nào để nạp — đó là chủ đích).
- Nếu log có cảnh báo về Manager chưa cài kèm gợi ý lệnh cài: đó là hành vi đã biết của lõi (in cảnh báo rồi tự tắt cờ). **Không làm theo gợi ý đó.**
- Gọi kiểm tra sống từ một terminal khác:

  ```bash
  curl -s http://127.0.0.1:8188/system_stats
  ```

  Phản hồi JSON có thông tin hệ thống và thiết bị GPU là máy chủ đã lên. Không có GPU (chạy CPU) vẫn lên được nhưng chỉ để kiểm tra nền — sinh hình thật trên CPU chậm tới mức không dùng được.
- Nộp workflow kiểm tra nền `assets/workflows/txt2img-co-ban.api.json` (sau khi thay tên mô hình bằng một mô hình safetensors đã có trong sổ giấy phép và đã đặt vào thư mục `models/checkpoints/`): job chạy xong, lấy được file PNG qua `/history` + `/view` là nền đạt. Cách nộp job xem `dieu-khien-api.md`.

## 5. Mẫu bản kê của lượt thử

Mỗi lượt thử giữ một bản kê như sau trong thư mục của nó:

| Hạng mục | Giá trị của lượt |
|---|---|
| Ngày cài | |
| Máy chạy (Colab/Kaggle/máy riêng, loại GPU) | |
| Commit ghim | `0d0e105153c02261519a6a552c52ec1cd5d9855e` |
| SHA-256 tarball đã kiểm | khớp / không khớp (không khớp thì không có lượt thử) |
| Phiên bản torch / torchvision đã tự ghim | |
| Phiên bản Python | |
| Hồ sơ chạy đã dùng | KÍN / NODE-ĐÃ-QA-CỔNG (liệt kê node trong danh sách trắng nếu có) |
| Mô hình đã tải (tên file + dòng trong sổ giấy phép) | |
| CU đã tiêu (nếu thuê GPU) | |
| Kết quả kiểm tra sau cài (system_stats, job txt2img) | đạt / không đạt + ghi chú |

## 6. Nâng bản ghim

Nâng bản ghim là một lượt cổng rút gọn riêng, không gộp vào một lượt thử thường: kiểm HEAD mới, tải tarball mới vào quarantine kèm SHA-256, grep lại các mẫu cổng 3 trên bản mới (endpoint mạng lạ, telemetry, đường nạp custom node, tải-rồi-chạy, truy cập credential), đối chiếu bảng cờ trong `comfy/cli_args.py`, chạy lại mục 4–5 của tài liệu này, rồi mới cập nhật bảng bản ghim trong SKILL.md kèm ngày nâng. Không bao giờ nâng bằng `git pull` trên một bản đang dùng cho lượt thử đang chạy dở.
