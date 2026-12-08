# Hồ sơ chạy cứng hoá — bảng cờ và kỷ luật thư mục custom_nodes/

Hồ sơ chạy là bộ cờ dòng lệnh cố định khi khởi động ComfyUI. Nhà có đúng **hai hồ sơ**; ngoài chúng ra không chạy cấu hình nào khác. Tài liệu này giải thích từng cờ vì sao có mặt, để khi gặp lỗi agent không "nới cờ cho chạy được" — nới cờ là phá hàng rào an toàn duy nhất đang đứng được (lý do ở mục 3).

## 1. Bảng cờ

Các cờ dưới đây đã đối chiếu trên bản đĩa của bản ghim (`comfy/cli_args.py`):

| Cờ | Tác dụng | Hồ sơ KÍN | Hồ sơ NODE-ĐÃ-QA-CỔNG |
|---|---|---|---|
| `--offline` | Chạy không mạng: tắt partner nodes (node gọi API đối tác) và đặt chính sách hạn chế cho frontend | Bắt buộc | Bắt buộc, trừ khi có quyết định riêng mở partner nodes cho ca đó |
| `--disable-all-custom-nodes` | Không nạp bất kỳ custom node nào trong `custom_nodes/` | Bắt buộc | Không dùng (thay bằng danh sách trắng) |
| `--whitelist-custom-nodes <tên…>` | Chỉ nạp các custom node được liệt kê đích danh; node khác trong thư mục cũng bị bỏ qua | Không dùng | Bắt buộc — liệt kê đúng node đã qua cổng của mảng đang chạy |
| `--disable-partner-nodes` | Tắt riêng partner nodes khi không dùng `--offline` | Dự phòng khi cần mạng cho việc khác | Dự phòng tương tự |
| `--disable-api-nodes` | Tên cũ (đã deprecated) của hành vi `--offline` — mã xử lý ép nó thành offline | Không dùng — luôn gõ `--offline` cho rõ | Không dùng |
| `--listen 127.0.0.1` | Máy chủ chỉ nhận kết nối từ chính máy đó | Bắt buộc | Bắt buộc |
| `--port 8188` | Cổng lắng nghe (8188 là mặc định của ComfyUI; ghi tường minh để tránh lệch) | Bắt buộc | Bắt buộc |
| `--fp32-vae` | Chạy bộ giải mã hình (VAE) ở độ chính xác fp32 thay vì fp16 | Chỉ bật khi tra lỗi khung hình đen (xem `bang-tra-loi.md`) | Tương tự |
| `--cache-none` | Tắt bộ nhớ đệm kết quả giữa các job | Chỉ bật khi nghi đệm cũ làm sai kết quả lúc gỡ lỗi | Tương tự |

Cờ **không bao giờ xuất hiện** trong lệnh chạy của nhà:

| Cờ / gói | Vì sao cấm |
|---|---|
| `--enable-manager` + gói `comfyui_manager` | Manager là kênh cài custom node tuỳ ý ngay trong giao diện — phá nguyên tắc mọi node qua cổng. Thiếu gói thì ComfyUI tự tắt cờ kèm cảnh báo; đó là trạng thái đúng của nhà |
| `enable_telemetry` (cờ khai báo khả năng trong `comfy_api/feature_flags.py`) | Mặc định tắt; nhà không bật. Nó chỉ "báo cho frontend biết telemetry được bật" — phần thu thập nếu có nằm ở gói frontend, nhà không dùng |
| `--listen 0.0.0.0` không kèm quyết định riêng | Phơi máy chủ (vốn không có lớp đăng nhập) ra toàn bộ mạng nội bộ/máy thuê — chỉ xét khi có quyết định riêng kèm biện pháp bảo vệ, mặc định không |

## 2. Hai hồ sơ — lệnh đầy đủ

**Hồ sơ KÍN** (mặc định cho mọi lượt thử, kiểm tra nền, workflow ảnh chỉ bằng khối lõi):

```bash
python main.py --offline --disable-all-custom-nodes --listen 127.0.0.1 --port 8188
```

**Hồ sơ NODE-ĐÃ-QA-CỔNG** (chỉ khi chạy workflow của skill mảng có node đã qua cổng; ví dụ dưới đây dùng tên node minh hoạ `<ten-node-cua-mang>` — thay bằng tên thật trong danh sách trắng của mảng):

```bash
python main.py --offline --whitelist-custom-nodes <ten-node-cua-mang> --listen 127.0.0.1 --port 8188
```

Khai báo của skill mảng phải ghi rõ: tên node, commit ghim của node, hồ sơ cổng của node. Thiếu một trong ba thì mảng đó chưa được chạy ở hồ sơ này — quay về Hồ sơ KÍN hoặc dừng.

## 3. Lớp governance ký số — có sẵn nhưng KHÔNG hoạt động

Luồng nạp node của ComfyUI đi qua một lớp chính sách ký số trong `app/governance.py`: kiểm chữ ký Ed25519 trên "phong bì chính sách", băm nội dung từng gói node, đối chiếu danh sách gói bị cấm. Nghe như một hàng rào sẵn có — nhưng cổng 2+3 đọc trực tiếp bản ghim và xác nhận: trong bản mã nguồn mở, hằng số `GOVERNANCE_REQUIRED` là `False` và khoá công khai để trống, tức lớp này **không kiểm gì cả** ở bản cài tay từ mã nguồn (có vẻ dành cho các bản phân phối chính thức của hãng).

Hệ quả ghi cứng:

- Không viện dẫn governance như một lớp bảo vệ trong bất kỳ báo cáo hay quyết định nào.
- Hàng rào thật chỉ gồm: bộ cờ của hồ sơ chạy (mục 1–2), kỷ luật thư mục `custom_nodes/` (mục 4), và luật chỉ-safetensors cho trọng số.
- Nếu một bản ghim tương lai bật governance mặc định, đó là điểm phải kiểm lại ở lượt nâng bản ghim — không tự suy ra là an toàn hơn.

## 4. Kỷ luật thư mục custom_nodes/

Cơ chế nạp đã xác nhận trên đĩa: `nodes.py` nạp mọi module Python trong `custom_nodes/` bằng `importlib` ngay khi khởi động — **mã đặt vào thư mục đó là chạy với toàn quyền của tiến trình**, trước cả khi có bất kỳ workflow nào được nộp. Tiền lệ thật trong hệ sinh thái: năm 2024 đã có node độc hại giả danh công cụ thị giác đánh cắp khoá API và dữ liệu trình duyệt của người cài. Vì vậy:

- Hồ sơ KÍN: thư mục trống tuyệt đối (kiểm trước mỗi lần khởi động, không chỉ lần đầu — xem bước kiểm trong `cai-dat-va-ghim.md`).
- Hồ sơ NODE-ĐÃ-QA-CỔNG: thư mục chỉ chứa đúng các node trong danh sách trắng; node đã qua cổng vẫn phải đặt vào từ bản ghim của chính nó (tarball + SHA-256 trong quarantine), không clone thẳng từ GitHub vào thư mục này, không cài qua Manager, không cài qua pip từ nguồn chưa qua cổng.
- Không bao giờ chép một thư mục node "thấy trên mạng" vào để thử nhanh. Muốn thử một node mới = một tiếp nhận mới qua cổng, không có đường tắt.
- Sau mỗi lượt chạy ở hồ sơ NODE-ĐÃ-QA-CỔNG, đối chiếu lại nội dung thư mục với danh sách trắng trước khi đóng lượt; lệch là dừng và báo.

## 5. Đọc log khởi động để xác nhận hồ sơ đã áp dụng

Lệnh gõ đúng chưa đủ — phải có bằng chứng phiên đang chạy thật sự ở hồ sơ đã chọn. Ba chỗ nhìn trong log và phiên sống:

- **Đoạn nạp node**: ở Hồ sơ KÍN, log không được xuất hiện dòng nạp thành công một custom node nào. Ở Hồ sơ NODE-ĐÃ-QA-CỔNG, chỉ các node trong danh sách trắng được nạp; một node có mặt trong thư mục nhưng không được nạp (vì không nằm trong danh sách trắng) là hành vi đúng, không phải lỗi.
- **Cảnh báo Manager**: dòng cảnh báo kiểu "Manager chưa cài, cờ bị tắt" là trạng thái đúng của nhà. Ngược lại, nếu log cho thấy Manager đang hoạt động (có dòng khởi tạo trình quản lý node) thì bản cài đã lệch quy trình — dừng phiên, kiểm lại bước cài (có thể đã cài nhầm `manager_requirements.txt`).
- **Danh mục khối sống**: `GET /object_info` là bằng chứng cuối — tập `class_type` trả về phải bằng đúng bộ tích hợp sẵn (KÍN) hoặc bộ tích hợp sẵn + node danh sách trắng (NODE-ĐÃ-QA-CỔNG). Thừa một khối lạ là dừng và rà thư mục `custom_nodes/` ngay.

Ghi kết quả xác nhận này (hồ sơ, số khối lạ thấy được = 0) vào nhật ký lượt thử. Không có dòng ghi này thì lượt chạy coi như chưa được kiểm chứng hồ sơ.

## 6. Không có hồ sơ thứ ba

Khi một ca dùng không vừa cả hai hồ sơ (ví dụ cần một node chưa qua cổng, hoặc cần mở partner nodes), cách xử lý **không phải** là tự chế một bộ cờ thứ ba cho ca đó. Trình tự đúng:

1. Dừng ở mức tài liệu, ghi rõ ca dùng cần gì mà hai hồ sơ không đáp được.
2. Phần thiếu thuộc loại nào thì đi đường đó: node mới → tiếp nhận qua cổng như một đối tượng riêng; partner node → quyết định chi tiền/đường ngoài riêng; thay đổi cờ của hồ sơ → sửa skill nền này (bản cập nhật có ghi ngày và lý do), không sửa miệng cho một lượt.
3. Chỉ khi phần thiếu đã có quyết định riêng, hồ sơ hiện hữu mới được cập nhật văn bản rồi áp dụng — theo thứ tự: quyết định → sửa skill → chạy.

Lý do giữ cứng: hai hồ sơ là nơi duy nhất kỷ luật an toàn của nền được viết thành văn bản đã duyệt. Mỗi bộ cờ chế riêng ngoài văn bản là một chỗ kỷ luật trôi lệch mà không ai rà lại được.

## 7. Khi gặp lỗi bộ nhớ — thứ tự nới cấu hình được phép

Hết VRAM (xem `bang-tra-loi.md` mục 1) là lúc agent dễ phá kỷ luật nhất, kiểu "tắt offline/bớt cờ cho nhẹ". Luật ở đây: **không cờ an toàn nào được gỡ để xử lý lỗi bộ nhớ** — `--offline`, cờ custom node và `--listen` không liên quan tới VRAM và không bao giờ là biến điều chỉnh. Thứ tự được phép, từ nhẹ tới nặng:

1. `POST /free` trả VRAM của phiên trước khi chạy lại.
2. Giảm số khung, rồi kích thước khung, rồi số bước trong workflow (sửa file, ghi vào nhật ký).
3. Bật `--fp32-vae` nếu triệu chứng đi kèm khung hình đen (đổi độ chính xác VAE, không phải cờ an toàn).
4. Đổi sang GPU lớn hơn ở lượt thuê sau — ghi vào đề xuất lượt, không tự nâng cấp giữa lượt.
5. Vẫn không đủ: dừng mảng ở lượt này và báo lại. Một mô hình không chạy được trên hạ tầng hiện có là thông tin quy hoạch, không phải lỗi cần vượt qua bằng mọi giá.

## 8. Đối chiếu nhanh trước khi khởi động

Trước mỗi lần khởi động một phiên, đi qua năm điểm này theo thứ tự:

1. Lệnh chạy khớp nguyên văn một trong hai hồ sơ ở mục 2 (chỉ thay phần danh sách trắng đúng mẫu).
2. Thư mục `custom_nodes/` khớp hồ sơ (trống, hoặc chỉ chứa node trong danh sách trắng).
3. Không tiến trình ComfyUI cũ nào còn chạy trên cùng cổng (phiên cũ chưa dừng là phiên vẫn đang tính CU nếu ở máy thuê).
4. Mọi mô hình workflow sắp nộp trỏ tới đều là safetensors và có dòng trong sổ giấy phép.
5. Kế hoạch dừng phiên đã rõ: job nào là job cuối, ai/tác vụ nào ra lệnh dừng — không khởi động một phiên "để sẵn đó".
