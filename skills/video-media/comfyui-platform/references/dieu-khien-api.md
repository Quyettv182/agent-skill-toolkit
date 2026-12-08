# Điều khiển ComfyUI qua API — endpoint, vòng đời job, lỗi thường gặp

ComfyUI được điều khiển bằng API HTTP + WebSocket, không bấm giao diện web. Bảng dưới đây rút từ `server.py` của bản ghim; đặc tả đầy đủ nằm ở file `openapi.yaml` trong quarantine (tầng tham khảo, không rút vào skill). Địa chỉ gốc mặc định: `http://127.0.0.1:8188`.

## 1. Bảng endpoint

| Endpoint | Phương thức | Việc |
|---|---|---|
| `/prompt` | POST | Nộp một workflow (API format) để chạy; trả `prompt_id` |
| `/ws` | WebSocket | Theo dõi tiến trình theo `client_id`: thông điệp `executing`, `executed`, `progress`, `execution_error` |
| `/history/{prompt_id}` | GET | Lấy trạng thái và danh sách file đầu ra của một job đã nộp |
| `/history` | GET | Lấy lịch sử các job gần đây (gỡ lỗi khi mất `prompt_id`) |
| `/view` | GET | Tải một file đầu ra theo `filename`, `subfolder`, `type` (thường là `output`) |
| `/upload/image` | POST (form) | Tải ảnh đầu vào lên để workflow dùng làm ảnh tham chiếu/ảnh đầu vào |
| `/free` | POST | Giải phóng VRAM: bỏ nạp mô hình và/hoặc trả bộ nhớ đệm |
| `/interrupt` | POST | Ngắt job đang chạy |
| `/queue` | GET | Xem hàng đợi: job đang chạy và đang chờ |
| `/object_info` | GET | Danh mục mọi khối của phiên đang chạy: tên `class_type`, đầu vào bắt buộc/tuỳ chọn, kiểu dữ liệu — nguồn sự thật khi viết và kiểm workflow |
| `/object_info/{ten_khoi}` | GET | Thông tin của một khối cụ thể |
| `/system_stats` | GET | Thông tin hệ thống và GPU — dùng kiểm tra sống sau khi khởi động |

## 2. Vòng đời một job

1. **Kiểm workflow**: lấy `/object_info`, đối chiếu mọi `class_type` trong file sắp nộp. Khối không có trong danh mục của phiên = workflow chắc chắn lỗi (thường vì khối thuộc custom node chưa được nạp ở hồ sơ chạy hiện tại).
2. **Nộp**: `POST /prompt` với thân gồm workflow và một `client_id` tự đặt (chuỗi tuỳ ý, dùng lại ở bước theo dõi):

   ```bash
   curl -s -X POST http://127.0.0.1:8188/prompt \
     -H 'Content-Type: application/json' \
     -d '{"prompt": { ...workflow API format... }, "client_id": "nen-comfyui-01"}'
   ```

   Phản hồi đạt có dạng rút gọn:

   ```json
   {"prompt_id": "9f2c…", "number": 3, "node_errors": {}}
   ```

   `node_errors` khác rỗng nghĩa là máy chủ đã soi workflow và thấy lỗi ở các khối được liệt kê — sửa workflow rồi nộp lại, đừng nộp lại nguyên trạng và đừng bỏ qua trường này.
3. **Theo dõi**: mở WebSocket tới `ws://127.0.0.1:8188/ws?clientId=nen-comfyui-01`. Các thông điệp cần xử lý:

   - `{"type": "executing", "data": {"node": "8", "prompt_id": "9f2c…"}}` — đang chạy khối số 8.
   - `{"type": "executing", "data": {"node": null, "prompt_id": "9f2c…"}}` — job đã chạy xong toàn bộ.
   - `{"type": "progress", "data": {"value": 12, "max": 20, "node": "3"}}` — tiến độ trong một khối lấy mẫu.
   - `{"type": "execution_error", "data": {"node_id": "3", "exception_message": "…", "exception_type": "…"}}` — job chết ở khối đó; ghi nguyên văn thông điệp lỗi để tra `bang-tra-loi.md`.
   - `{"type": "execution_interrupted", ...}` — job bị ngắt bởi `/interrupt`.

   Nếu không tiện giữ WebSocket, thay bằng gọi lặp `/history/{prompt_id}` tới khi job xuất hiện kèm đầu ra — chấp nhận được cho job ngắn, nhưng WebSocket là đường chuẩn vì nó báo lỗi ngay kèm khối lỗi.
4. **Lấy file**: đọc `/history/{prompt_id}`, phần `outputs` cho từng khối xuất file: mỗi đầu ra có `filename`, `subfolder`, `type`. Tải về:

   ```bash
   curl -s "http://127.0.0.1:8188/view?filename=anh_00001_.png&subfolder=&type=output" -o anh-ra.png
   ```
5. **Dọn phiên**: sau job nặng hoặc trước khi đổi sang mô hình khác, gọi `POST /free` với thân `{"unload_models": true, "free_memory": true}` để trả VRAM. Xong toàn bộ việc của phiên thì dừng tiến trình máy chủ và dừng phiên GPU thuê (kỷ luật CU trong SKILL.md) — `/free` không thay được bước dừng phiên.

## 3. Tải ảnh đầu vào

Workflow cần ảnh ngoài (ảnh tham chiếu, khung đầu cho video) thì tải lên trước khi nộp:

```bash
curl -s -X POST http://127.0.0.1:8188/upload/image \
  -F "image=@anh-dau-vao.png" -F "overwrite=true"
```

Phản hồi cho `name` (và `subfolder` nếu có) — dùng đúng tên đó trong tham số của khối nạp ảnh trong workflow. Ảnh tải lên nằm ở thư mục `input/` của bản cài; ở các lượt thử trên máy thuê, coi thư mục này là tạm — không để ảnh riêng tư ở lại sau khi đóng lượt.

## 4. Ngắt và hàng đợi

- `POST /interrupt` (thân rỗng) ngắt job đang chạy. Job đang chờ trong hàng đợi không bị xoá bởi lệnh này — kiểm `/queue` để biết còn gì đang chờ trước khi kết luận "đã dừng hết".
- Trước khi nộp job mới vào một phiên không rõ trạng thái (phiên do tác vụ khác mở), luôn gọi `/queue` trước: nộp chồng lên một hàng đợi lạ là cách nhanh nhất để đốt CU vào việc không phải của mình.

## 5. Lỗi API thường gặp

| Triệu chứng | Nguyên nhân thường gặp | Xử lý |
|---|---|---|
| `POST /prompt` trả lỗi xác thực workflow, không có `prompt_id` | Nộp nhầm UI format (file có mảng `nodes`/`links`), hoặc thiếu trường bắt buộc của một khối | Kiểm dạng file theo `viet-workflow-json.md`; đối chiếu trường bắt buộc qua `/object_info/{ten_khoi}` |
| `node_errors` liệt kê một khối | Tham số của khối đó sai kiểu/thiếu, hoặc trỏ mô hình không tồn tại trong thư mục `models/` | Đọc thông điệp theo khối; kiểm tên file mô hình khớp từng ký tự và đúng thư mục con |
| Job vào hàng đợi nhưng không bao giờ chạy | Một job trước đang treo (thường là job chờ mô hình tải ở chế độ `--offline` mà mô hình chưa có sẵn) | Xem `/queue`; ngắt job treo; ở chế độ offline phải đặt mô hình vào thư mục trước khi nộp |
| WebSocket không nhận thông điệp của job mình | `client_id` lúc nộp khác `clientId` lúc nối WebSocket | Dùng đúng một chuỗi cho cả hai nơi; ghi `client_id` vào nhật ký lượt thử |
| `/history/{prompt_id}` rỗng dù đã nộp thành công | Job còn đang chạy hoặc đang chờ — history chỉ có khi job xong | Chờ tín hiệu `executing` với `node: null`, hoặc kiểm `/queue` |
| `/view` trả 404 | Sai `filename`/`subfolder`/`type`, hoặc file đã bị phiên mới dọn | Lấy lại ba giá trị nguyên văn từ `/history`, không tự đoán tên file |
| Kết nối bị từ chối ngay từ đầu | Máy chủ chưa khởi động xong, sai cổng, hoặc đã bị dừng | Gọi `/system_stats` kiểm sống; xem log khởi động của tiến trình |
| Job chết giữa chừng với lỗi bộ nhớ GPU | VRAM không đủ cho mô hình + độ phân giải đã chọn | Xem mục hết VRAM trong `bang-tra-loi.md`; gọi `/free` trước khi thử lại ở cấu hình nhẹ hơn |

## 6. Một phiên điều khiển mẫu, đầu tới cuối

Chuỗi lệnh rút gọn của một lượt kiểm tra nền bằng workflow `txt2img-co-ban` (địa chỉ và `client_id` là ví dụ của lượt):

```bash
# 1. Kiểm máy chủ sống
curl -s http://127.0.0.1:8188/system_stats | head -c 300

# 2. Kiểm khối cần dùng có trong phiên không
curl -s http://127.0.0.1:8188/object_info/KSampler | head -c 300

# 3. Nộp workflow (file JSON đọc thẳng vào trường "prompt")
curl -s -X POST http://127.0.0.1:8188/prompt \
  -H 'Content-Type: application/json' \
  -d "{\"prompt\": $(cat workflow.api.json), \"client_id\": \"nen-comfyui-01\"}"
# → {"prompt_id": "9f2c…", "number": 0, "node_errors": {}}

# 4. Theo dõi qua WebSocket tới khi nhận executing với node: null
#    (hoặc gọi lặp bước 5 tới khi job xuất hiện)

# 5. Lấy danh sách đầu ra
curl -s http://127.0.0.1:8188/history/9f2c…
# → outputs."9".images = [{"filename": "kiem-tra-nen_00001_.png",
#                          "subfolder": "", "type": "output"}]

# 6. Tải file đầu ra về
curl -s "http://127.0.0.1:8188/view?filename=kiem-tra-nen_00001_.png&subfolder=&type=output" \
  -o kiem-tra-nen.png

# 7. Trả VRAM, rồi dừng tiến trình máy chủ và dừng phiên GPU thuê
curl -s -X POST http://127.0.0.1:8188/free \
  -H 'Content-Type: application/json' \
  -d '{"unload_models": true, "free_memory": true}'
```

Điểm cần để ý trong chuỗi mẫu: bước 2 không thừa — nó bắt lỗi "khối không có trong phiên" *trước* khi đốt thời gian nộp và chờ; bước 5 lấy tên file từ phản hồi thật, không đoán theo quy ước đặt tên; bước 7 có hai nửa (trả VRAM bằng API, rồi dừng phiên bằng thao tác với môi trường thuê) và thiếu nửa nào cũng chưa gọi là dọn xong.

## 7. Nhiều job, một phiên — kỷ luật client_id và hàng đợi

- Mỗi tác vụ điều khiển (mỗi agent, mỗi lượt thử) dùng **một `client_id` riêng và cố định** trong suốt phiên. WebSocket chỉ nhận thông điệp của job mang cùng `client_id` đã nộp — lẫn id là mất dấu job mà không có lỗi nào báo.
- Hàng đợi của ComfyUI chạy **tuần tự**: nộp job thứ hai khi job đầu chưa xong là xếp hàng, không phải chạy song song. Ước lượng thời gian phiên phải tính tổng thời gian các job, không tính theo job dài nhất.
- Không nộp job "giữ chỗ" hay job thăm dò rẻ để kiểm hàng đợi — kiểm hàng đợi bằng `GET /queue`, miễn phí và không chạy mô hình.
- Nếu hai tác vụ cùng dùng một phiên thuê (trường hợp nên tránh), phải phân định trước job của ai qua `client_id` và ghi vào nhật ký chung của phiên; tranh VRAM giữa hai job là lỗi tổ chức, không phải lỗi kỹ thuật.

## 8. Đọc phản hồi /queue và /history cho đúng

- `/queue` trả hai danh sách: `queue_running` (job đang chạy, kèm `prompt_id` và số thứ tự) và `queue_pending` (job đang chờ). Muốn biết "phiên có đang bận không" thì đọc hai danh sách này, không suy từ việc WebSocket có thông điệp hay không.
- `/history/{prompt_id}` chỉ có mục cho job **đã kết thúc** (xong hoặc lỗi). Job đang chạy/chờ thì phản hồi không chứa mục đó — đây là hành vi đúng, không phải mất dữ liệu.
- Trong mục history của một job xong: `status` cho biết kết thúc thành công hay lỗi (kèm thông điệp nếu lỗi), `outputs` ánh xạ mã khối → danh sách file của khối đó. Mọi khẳng định "job ra file X" phải dẫn từ `outputs` này.
- Khi gỡ lỗi một job lỗi, ba thứ cần trích nguyên văn vào nhật ký: `prompt_id`, trường `exception_message`/`exception_type` trong thông điệp `execution_error` (hoặc trong `status` của history), và mã khối xảy ra lỗi. Tóm tắt lại bằng lời của mình trước khi ghi ba thứ này là cách làm mất dấu lỗi nhanh nhất.

## 9. Kỷ luật khi viết mã điều khiển

- Mọi mã điều khiển (script nộp job, theo dõi, lấy file) là mã của nhà, viết ngoài thư mục bản cài ComfyUI — không sửa file trong cây mã nguồn của bản ghim để "thêm tính năng điều khiển".
- Ghi nhật ký mỗi job: `prompt_id`, tên file workflow, seed, thời gian bắt đầu/kết thúc, file đầu ra. Nhật ký này là căn cứ đối chiếu CU và là thứ duy nhất còn lại để tái lập kết quả sau khi phiên thuê đã đóng.
- Không nhúng địa chỉ tunnel công khai vào mã hay nhật ký chia sẻ ra ngoài — địa chỉ máy chủ trong mã luôn là `127.0.0.1` của môi trường chạy, hoặc biến cấu hình của lượt thử.
