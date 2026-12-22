---
name: "comfyui-platform"
description: "Kỷ luật vận hành ComfyUI (máy chủ suy luận AI local của Comfy-Org, GPL-3.0) cho cụm hoạt hình của nhà: bản ghim cố định, cài tay từ tarball đã kiểm SHA-256, hai hồ sơ chạy cứng hoá (KÍN và NODE-ĐÃ-QA-CỔNG), điều khiển qua API HTTP/WebSocket thay vì giao diện, quy tắc viết workflow JSON ở API format, sổ giấy phép mô hình với luật chỉ dùng safetensors, kỷ luật phiên GPU thuê và bảng tra lỗi vận hành. Dùng khi cần cài, chạy, điều khiển hoặc gỡ lỗi ComfyUI, hoặc khi một skill mảng (AnimateDiff, SAM 2, LivePortrait qua node) khai báo phụ thuộc nền này. Skill chỉ chứa tài liệu kỷ luật do nhà tự viết — không chứa mã hay file nào của ComfyUI, và việc có skill không đồng nghĩa được phép chạy: mọi lượt chạy thử là lượt cô lập được duyệt riêng."
---
# Nền ComfyUI — kỷ luật vận hành và điều khiển qua API

> **Credits:** Comfy-Org/ComfyUI (GPL-3.0 — công cụ ngoài, không chép mã)

## Khi nào dùng (When to Use)

- Người dùng vận hành ComfyUI cho cụm hoạt hình của nhà: cài đặt, ghim bản, hoặc điều khiển qua API HTTP/WebSocket thay vì giao diện.
- Người dùng viết workflow JSON ở API format, tra sổ giấy phép mô hình (chỉ dùng safetensors), hoặc lên kỷ luật cho phiên GPU thuê.
- Người dùng gặp lỗi vận hành ComfyUI và cần bảng tra lỗi.


## Skill này là gì — và không là gì

ComfyUI là một máy chủ suy luận AI chạy local của tổ chức Comfy-Org. Người dùng nối các khối xử lý — gọi là **node** (mỗi khối là một bước: nạp mô hình, viết mô tả, sinh hình, xuất file…) — thành một sơ đồ gọi là **workflow**, lưu thành file JSON; máy chủ chạy sơ đồ đó để sinh ảnh/video bằng mô hình khuếch tán (diffusion — họ mô hình AI sinh ảnh/video từ nhiễu). Skill này là **tài liệu kỷ luật vận hành và cách điều khiển ComfyUI qua API** của nhà: bản nào được cài, cấu hình chạy nào được phép, cách nộp workflow, cách quản giấy phép từng mô hình, cách tra lỗi. Đây là nền chạy chung của cụm hoạt hình — các skill mảng (AnimateDiff, và đường qua node của SAM 2, LivePortrait) khai báo phụ thuộc vào nền này và chỉ cộng thêm workflow, trọng số và bảng lỗi của riêng mảng.

Skill này **không chứa mã, file JSON hay tài sản nào của ComfyUI** — mọi nội dung là văn bản kỷ luật do nhà tự viết, hai workflow mẫu trong `assets/workflows/` cũng viết từ trang trắng. ComfyUI là phần mềm GPL-3.0, bản quyền thuộc Comfy-Org; skill này chỉ là tài liệu vận hành của nhà về một công cụ ngoài.

**Ghi cứng: viết xong skill này KHÔNG đồng nghĩa được chạy ComfyUI.** Mọi lượt chạy — kể cả lượt thử đầu tiên — là một **lượt thử cô lập được người dùng duyệt riêng**: thư mục riêng, không credential (thông tin đăng nhập/khoá bí mật), không dịch vụ thường trú (không để máy chủ chạy nền lâu dài trên máy nhà). Skill này tồn tại để khi lượt thử được duyệt thì việc cài và chạy đi đúng kỷ luật ngay từ đầu, không phải để agent tự ý khởi động ComfyUI khi thấy có việc hợp.

## Điều kiện đứng — luật cứng, không thương lượng

Năm điều kiện từ cổng phân tích 1–3 của nhà, áp nguyên vẹn cho mọi lượt cài/chạy và mọi skill mảng đi qua nền này:

1. **Chỉ cài tay từ bản ghim.** Đường cài duy nhất là lấy tarball (file nén chứa cây mã nguồn) tại đúng commit đã ghim, kiểm SHA-256 (mã băm để đối chiếu file tải về có nguyên vẹn và đúng bản đã kiểm hay không), giải nén vào thư mục của lượt thử, cài phụ thuộc bằng pip. Không bám nhánh `master` — repo commit mới mỗi ngày, không ghim là không tái lập được bản dựng.
2. **Không cài Manager.** Manager là trình quản lý cài thêm khối tuỳ biến (custom node — khối do cộng đồng viết thêm ngoài bộ tích hợp sẵn; về mặt kỹ thuật là mã Python được nạp và chạy trong tiến trình ComfyUI ngay khi khởi động) ngay trong giao diện. Nó là kênh cài node tuỳ ý, phá vỡ nguyên tắc "mọi node đều qua cổng phân tích của nhà". Thiếu Manager thì ComfyUI chỉ in cảnh báo rồi tự tắt cờ — lõi không hề hấn gì.
3. **Chỉ chạy theo một trong hai hồ sơ chạy đặt tên** ở mục dưới. Ngoài hai hồ sơ đó không chạy cấu hình nào khác, dù chỉ "thử một lát".
4. **Trọng số mô hình chỉ ở định dạng safetensors** — định dạng file trọng số chỉ chứa số liệu, nạp vào không thể thực thi mã. Định dạng pickle (đuôi `.ckpt`, `.pkl`, `.pth`) thì quá trình nạp có thể chạy mã nhúng trong file, nên bị cấm nạp trong mọi hồ sơ của nhà, không có ngoại lệ. Từng mô hình phải kiểm giấy phép cho mục đích thương mại dự kiến **trước khi tải** và ghi vào sổ giấy phép (mục riêng dưới đây).
5. **Không nhúng, không đóng gói.** ComfyUI luôn là công cụ ngoài được gọi qua API trên máy thuê hoặc máy riêng của lượt thử. Không đóng gói nó (hay bản sửa của nó) vào sản phẩm đem phân phối — ví dụ gói kèm một sản phẩm của nhà — vì đó là hành vi phân phối phần mềm GPL, kích hoạt nghĩa vụ copyleft (phải mở mã nguồn phần phái sinh theo cùng điều kiện); muốn đi đường đó phải có quyết định giấy phép riêng của người dùng với tư vấn pháp lý thật. Phân tích đầy đủ ở mục GPL gần cuối văn bản này.

## Các kênh bị cấm tuyệt đối

- **Comfy Desktop, Windows Portable, comfy-cli**: ba kênh tải-rồi-chạy do bên thứ ba đóng gói — cấm theo điều kiện cổng. Muốn xét lại bất kỳ kênh nào phải qua cổng phân tích riêng.
- **Gói `comfy-agent`** (tính năng agent host của hãng, nằm ở file phụ thuộc riêng `agent_requirements.txt`): chưa qua cổng nào, không cài trong bất kỳ lượt thử nào. Nhà đã có cơ chế điều phối agent riêng.
- **Cờ `enable_telemetry`**: ghi vào đây dưới dạng **cấm bật**. Cổng 2+3 xác nhận đây là cờ khai báo khả năng cho frontend, mặc định tắt; nhà không dùng, không bật vì bất kỳ lý do gì.
- **Partner nodes** (các node gọi API của Comfy/đối tác, chi tiêu tín dụng trả phí của nền tảng đó bằng khoá API của người dùng): tắt trong mọi hồ sơ chạy của nhà bằng `--offline` hoặc `--disable-partner-nodes`. Muốn dùng một node đối tác cụ thể thì xét nó như một tiếp nhận mới, có quyết định chi tiền riêng.

## Bản ghim hiện hành

| Hạng mục | Giá trị |
|---|---|
| Repo | `Comfy-Org/ComfyUI` (đường cũ `comfyanonymous/ComfyUI` chuyển hướng sang đây) |
| Phiên bản | 0.46.0 |
| Commit ghim | `0d0e105153c02261519a6a552c52ec1cd5d9855e` |
| SHA-256 tarball | `524cf0bb239b7fd8cf75bfa324d671711cdfcc0d597809e3728d0032590e543f` |
| Kích thước tarball | 13.017.238 byte |
| Bản tham chiếu cố định | `được lưu kèm trong thư viện cá nhân (1.366 file, chỉ đọc) |
| Giấy phép | GPL-3.0 (chạy như công cụ thì không vướng; phân phối thì bị chặn — xem mục GPL) |
| Torch | Repo **không ghim** phiên bản torch/torchvision — khi cài phải tự chọn và ghim một phiên bản, ghi vào bản kê của lượt thử |

**Quy trình nâng bản ghim** (nâng = một lượt cổng rút gọn, không tự ý): kiểm HEAD từ xa đã trôi tới đâu; tải tarball của commit mới vào quarantine kèm SHA-256; grep lại trên bản mới các mẫu của cổng 3 (endpoint mạng lạ, telemetry, đường nạp custom node, mẫu tải-rồi-chạy, truy cập credential); đối chiếu lại bảng cờ cứng hoá trong `comfy/cli_args.py` (cờ có thể đổi tên/biến mất); rồi mới cập nhật bảng trên và ghi ngày nâng. Chi tiết quy trình cài ở `references/cai-dat-va-ghim.md`.

## Hai hồ sơ chạy

Hồ sơ chạy = một bộ cờ dòng lệnh cố định, đặt tên để mọi lượt chạy và mọi skill mảng viện dẫn đúng một cấu hình đã duyệt.

| | **Hồ sơ KÍN** (mặc định) | **Hồ sơ NODE-ĐÃ-QA-CỔNG** |
|---|---|---|
| Mục đích | Kiểm tra nền sau cài; workflow ảnh cơ bản chỉ bằng khối tích hợp sẵn | Chạy workflow của skill mảng có dùng custom node đã qua cổng |
| Custom node | `--disable-all-custom-nodes` — tắt toàn bộ | `--whitelist-custom-nodes` liệt kê **đúng** các node đã qua cổng của mảng đang chạy, không thêm node nào khác |
| Mạng | `--offline` (đồng thời tắt partner nodes) | Vẫn `--offline`, trừ khi một quyết định riêng mở partner nodes cho ca đó |
| Lắng nghe | `--listen 127.0.0.1` — chỉ máy local gọi được | `--listen 127.0.0.1` |
| Thư mục `custom_nodes/` | Trống tuyệt đối | Chỉ chứa đúng các node trong danh sách trắng |

Lệnh khởi động mẫu của Hồ sơ KÍN (chạy trong thư mục của lượt thử, sau khi đã cài theo `references/cai-dat-va-ghim.md`):

```bash
python main.py --offline --disable-all-custom-nodes --listen 127.0.0.1 --port 8188
```

Lệnh mẫu của Hồ sơ NODE-ĐÃ-QA-CỔNG (tên node là chỗ giữ chỗ — thay bằng đúng node đã qua cổng của mảng đang chạy, xem `references/ho-so-chay-cung-hoa.md`):

```bash
python main.py --offline --whitelist-custom-nodes <ten-node-cua-mang> --listen 127.0.0.1 --port 8188
```

**Vì sao hàng rào chỉ có thế này:** luồng nạp node của ComfyUI có sẵn một lớp chính sách ký số (governance — lớp kiểm tra chữ ký trên các gói node trước khi nạp), nhưng cổng 2+3 xác nhận trong bản mã nguồn mở lớp này **không hoạt động** (hằng số tắt, khoá công khai để trống — có vẻ dành cho bản phân phối chính thức của hãng). Nên đừng dựa vào nó: **bộ cờ CLI ở trên cộng thư mục `custom_nodes/` trống/chỉ chứa node trong danh sách trắng là hàng rào duy nhất đang đứng được**, và là lý do hai hồ sơ chạy phải giữ nguyên văn, không "nới một chút cho tiện".

Sau khi khởi động, xác nhận hồ sơ đã áp dụng thật bằng hai chứng cứ, không chỉ bằng lệnh đã gõ: (1) gọi `GET /object_info` và kiểm danh mục khối — ở Hồ sơ KÍN không được có `class_type` nào ngoài bộ tích hợp sẵn, ở Hồ sơ NODE-ĐÃ-QA-CỔNG chỉ được có thêm đúng các node trong danh sách trắng; (2) đọc log khởi động, đoạn nạp node phải khớp hồ sơ (không nạp node nào, hoặc nạp đúng danh sách trắng). Lệch một trong hai chứng cứ thì dừng phiên và tìm nguyên nhân — thường là thư mục `custom_nodes/` có nội dung ngoài dự kiến hoặc lệnh chạy đã bị sửa khác mẫu. Cách đọc log chi tiết ở `references/ho-so-chay-cung-hoa.md`.

Bảng cờ đầy đủ và kỷ luật thư mục `custom_nodes/` ở `references/ho-so-chay-cung-hoa.md`.

## Vòng đời một job qua API

Agent điều khiển ComfyUI bằng API HTTP/WebSocket, không bấm giao diện web. Một job (một lượt chạy workflow) đi qua các bước:

1. **Kiểm workflow trước khi nộp**: đối chiếu mọi `class_type` trong file với `GET /object_info` của chính phiên đang chạy — tên khối hợp lệ lấy từ phiên sống, không chép danh sách tĩnh (danh sách sẽ cũ ngay khi nâng bản ghim).
2. **Nộp việc**: `POST /prompt` với thân là workflow ở API format (xem mục workflow dưới đây) → nhận `prompt_id`. Nếu phản hồi có `node_errors` khác rỗng thì workflow sai — sửa file, đừng nộp lại nguyên trạng.
3. **Theo dõi**: kết nối WebSocket `/ws` bằng cùng `client_id` đã nộp, chờ thông điệp `executing` với `node: null` (job xong) hoặc `execution_error` (job lỗi, kèm node và thông điệp lỗi).
4. **Lấy kết quả**: `GET /history/{prompt_id}` cho danh sách file đầu ra, rồi `GET /view` theo tên file để tải từng file về.
5. **Giải phóng và dừng**: `POST /free` để trả VRAM (bộ nhớ của card đồ hoạ) sau job nặng; xong việc của phiên thì **dừng máy chủ và dừng phiên GPU ngay** (mục kỷ luật phiên dưới đây). Cần ngắt một job đang chạy dở thì `POST /interrupt`.

Bảng endpoint đầy đủ, ví dụ thân yêu cầu/phản hồi và lỗi API thường gặp ở `references/dieu-khien-api.md`. Bảng rút gọn để tra nhanh:

| Endpoint | Việc |
|---|---|
| `POST /prompt` | Nộp workflow, nhận `prompt_id` |
| WebSocket `/ws` | Theo dõi job theo `client_id` |
| `GET /history/{prompt_id}` | Trạng thái + danh sách file đầu ra của job |
| `GET /view` | Tải một file đầu ra |
| `POST /upload/image` | Tải ảnh đầu vào cho workflow |
| `POST /free` | Giải phóng VRAM sau job |
| `POST /interrupt` | Ngắt job đang chạy |
| `GET /object_info` | Danh mục khối của phiên — nguồn sự thật khi viết/kiểm workflow |
| `GET /system_stats` | Kiểm máy chủ sống + thông tin GPU |

## Kỷ luật phiên GPU thuê

ComfyUI thường chạy trên GPU thuê theo giờ (Colab, Kaggle…) vì máy nhà không có GPU mạnh. Ba kỷ luật bắt buộc:

- **CU cháy cả khi treo máy.** CU (compute unit — đơn vị tính tiền/giờ thuê GPU của Colab) vẫn trừ trong lúc phiên mở mà không chạy gì. Số đo thật của nhà: GPU T4 trên Colab hiển thị ~1,24 CU/giờ; cả một lượt thử Blender gọn (tải phần mềm + render 1 khung + lấy file) chỉ tốn 0,03 CU vì dừng phiên ngay. Kỷ luật: **xong việc là ngắt phiên ngay**, không để phiên treo qua bữa ăn hay qua đêm; trước khi rời phiên phải xác nhận không còn phiên hoạt động nào.
- **Không chia sẻ link tunnel công khai.** Tunnel là link tạm phơi một dịch vụ local ra internet — ai có link là vào được. Máy chủ ComfyUI **không có lớp đăng nhập mặc định**, nên link tunnel lộ ra là người lạ dùng được phiên GPU của mình, thậm chí chạm tới hệ file của môi trường thuê qua một số endpoint. Mặc định chạy `--listen 127.0.0.1` và điều khiển qua API ngay trong môi trường thuê; nếu bắt buộc mở tunnel thì coi link đó như mật khẩu: không đăng công khai, không gửi qua kênh không kiểm soát, đóng tunnel ngay khi xong.
- **Mô hình tải lại mỗi phiên.** Mỗi phiên thuê mới là máy trống: trọng số vài GB phải tải lại từ đầu, trừ khi có ổ gắn ngoài đã duyệt. Tính thời gian tải mô hình vào ngân sách CU của lượt thử, và chỉ tải mô hình đã có trong sổ giấy phép.

## Quy tắc viết workflow — tóm tắt

Workflow có hai dạng JSON khác nhau, và nộp nhầm dạng là lỗi kinh điển:

- **API format**: dạng phẳng mà `POST /prompt` nhận — mỗi khối là một mục ghi theo số thứ tự, có `class_type` và đầu vào; đầu vào nối nhau bằng tham chiếu `[mã khối, số cổng ra]`. **Nhà chỉ viết và nộp dạng này.**
- **UI format**: dạng có toạ độ kéo–thả (mảng `nodes`/`links`) mà giao diện web lưu ra. Nộp dạng này vào `/prompt` sẽ bị từ chối. File mẫu workflow của hãng (blueprint) cũng ở dạng này và là một phần của repo GPL — chỉ đọc để học *ý tưởng nối khối nào với khối nào*, rồi **tự viết lại từ trang trắng** ở API format; không chép file, không mở file của họ ra sửa tham số rồi dùng.

Luật viết: chỉ dùng `class_type` thuộc bộ khối tích hợp sẵn (ở Hồ sơ KÍN) hoặc node đã qua cổng (ở Hồ sơ NODE-ĐÃ-QA-CỔNG); tham số trỏ mô hình phải là file safetensors đã có trong sổ giấy phép; tham số hoá seed (hạt giống ngẫu nhiên — cùng seed và cùng tham số thì ra cùng kết quả, để tái lập được), kích thước khung và số khung ngay trong file, không sửa tay lúc chạy; đặt tên file theo mẫu `<mảng>-<ca-dùng>.api.json` để phân biệt với file UI format. Hai mẫu tự viết của nhà ở `assets/workflows/`: `txt2img-co-ban.api.json` (sinh ảnh tối thiểu chỉ bằng khối lõi — dùng kiểm tra nền sau cài) và `khung-video.api.json` (khung workflow video dừng ở dãy khung PNG, phần khối của mảng để skill mảng điền tiếp). Chi tiết và ví dụ phân biệt hai định dạng ở `references/viet-workflow-json.md`.

## Sổ giấy phép mô hình — tóm tắt

Giấy phép của repo không bao phủ mô hình: mỗi trọng số tải về có giấy phép riêng, có mô hình cấm dùng thương mại. Vì vậy nhà giữ một **sổ giấy phép mô hình**: mỗi mô hình một dòng gồm tên, nguồn tải, định dạng, SHA-256, giấy phép, có được dùng thương mại hay không, ngày kiểm. Luật cứng: mô hình chưa có dòng trong sổ thì chưa được tải; tải về mà không phải safetensors thì không được nạp (điều kiện đứng số 4). Mẫu sổ và quy trình kiểm một mô hình mới ở `references/so-giay-phep-mo-hinh.md`.

## Ranh giới với skill nhà sẵn có

- **`ffmpeg-skill` — hậu kỳ, không thay nhau.** ComfyUI sinh nguyên liệu (ảnh, các đoạn clip ngắn câm); mọi khâu biến nguyên liệu thành sản phẩm — cắt, ghép nối theo tiếng, gắn phụ đề, chuẩn hoá âm lượng, đổi khung hình, kiểm đầu ra — thuộc `ffmpeg-skill`. **Luật cứng: clip ra khỏi ComfyUI luôn đi qua `ffmpeg-skill` để ghép/xuất bản, không xuất bản thẳng từ ComfyUI** — kể cả khi ComfyUI có sẵn khối ghép khung thành video, vì ghép trong ComfyUI không có kỷ luật kiểm chứng đầu ra của nhà, và gói ghép video bạn đồng hành của hệ sinh thái chưa qua cổng nào. Ngược lại, ffmpeg không sinh được nội dung bằng mô hình — cần hình/chuyển động sinh mới thì đó là việc của nền này (hoặc Google Flow).
- **`code-filmmaking` — khác bản chất.** Skill đó vẽ phim bằng mã, kiểm soát chính xác từng khung, chữ và đồ hoạ sắc nét; nền này sinh hình bằng mô hình AI — ra được cảnh kiểu quay thật và chuyển động tự nhiên nhưng chữ trong hình sinh ra thường không tin được và không kiểm soát chính xác từng khung. Việc cần chữ/số liệu chính xác trong khung → `code-filmmaking`; việc cần cảnh sinh thực → nền này (hoặc Flow). Hai đường chỉ gặp nhau ở hậu kỳ chung `ffmpeg-skill`. Nguyên liệu sinh từ ComfyUI nếu đưa vào một phim code thì ghi nguồn + giấy phép mô hình vào CREDITS của sản phẩm, như mọi tư liệu ngoài.

## GPL-3.0 — đọc hiểu vận hành và đường an toàn

> Đoạn này là đọc hiểu vận hành của nhà để tự đặt kỷ luật, **không phải tư vấn pháp lý**. Khi có quyết định phân phối thật, phải đối chiếu qua skill `vn-law-check` và/hoặc luật sư thật trước khi hành động.

Câu hỏi thực tế: workflow JSON do nhà tự viết có phải là tác phẩm phái sinh (sản phẩm suy ra từ tác phẩm gốc, bị giấy phép của gốc chi phối) của ComfyUI không? Đọc hiểu thận trọng của nhà: **không, khi viết đúng cách** — vì workflow ở API format là dữ liệu cấu hình mà chương trình đọc vào: nó nêu tên các khối cần chạy (`class_type` — tên giao diện công khai mà máy chủ tự công bố qua `/object_info`) và giá trị tham số; nó không chứa dòng mã nào của ComfyUI. Giống như file văn bản mở bằng một trình soạn thảo GPL: dùng chương trình không làm dữ liệu của người dùng thành tác phẩm phái sinh, và đầu ra của chương trình (ảnh/video sinh ra) cũng không bị GPL chi phối. Nhưng file JSON **của chính hãng** thì là một phần của tác phẩm GPL — chép nguyên hay sửa trên file của họ đều kéo nghĩa vụ copyleft cho phần đó; đó là lý do nhà viết workflow từ trang trắng, chỉ học ý tưởng nối khối từ blueprint ở mức tham khảo. Nhúng/đóng gói ComfyUI vào sản phẩm phân phối là chuyện khác hẳn và vẫn bị chặn (điều kiện đứng số 5).

Đường an toàn chốt thành luật: không chép mã, không chép file JSON của repo vào bất kỳ đâu ngoài quarantine; workflow của nhà là file tự viết ở API format; ComfyUI luôn là công cụ ngoài gọi qua API, không liên kết vào mã sản phẩm; sản phẩm sinh ra không mang điều kiện GPL nhưng giấy phép của từng mô hình vẫn áp độc lập qua sổ giấy phép.

## Lối thoát khi bánh xe bị thu hồi

Tôn chỉ kỹ thuật của nhà: không sáng tạo lại bánh xe, nhưng hệ thống phải sống được khi nhà cung cấp thu hồi bánh xe. Với nền này, đường sống sót đã ghi sẵn: (1) bản ghim + tarball + SHA-256 nằm trong quarantine của nhà — hãng có đổi giấy phép ở bản mới thì bản đã ghim vẫn dùng được theo điều kiện GPL-3.0 của chính nó; (2) workflow của nhà là JSON tự viết theo đặc tả API công khai — đổi sang nền chạy khác hỗ trợ cùng mô hình vẫn mang cấu trúc workflow đi được; (3) trọng số mô hình là tài sản tách khỏi ComfyUI — file safetensors chạy được ở nhiều nền suy luận khác; (4) đường dự phòng sẵn có trong nhà: Google Flow (chấp nhận watermark theo vùng) và `code-filmmaking` cho nội dung vẽ được bằng code. Không khâu nào của cụm hoạt hình phụ thuộc độc quyền vào ComfyUI tới mức nó biến mất là chết cả cụm.

## Khi nào KHÔNG dùng nền này

- Ca cần chữ, số liệu, đồ hoạ chính xác trong khung → `code-filmmaking`, không phải nền này.
- Ca mà Google Flow đã làm tốt và watermark theo vùng chấp nhận được cho sản phẩm đó → dùng Flow, đừng dựng cả một lượt thuê GPU cho việc đã có đường rẻ hơn.
- Ca chưa có mô hình nào trong sổ giấy phép đáp được → dừng ở bước kiểm mô hình, không chạy thử bằng mô hình chưa kiểm "cho biết kết quả".
- Ca cần một custom node chưa qua cổng → đó là tiếp nhận mới, không phải việc của nền trong lượt này.
- Bất kỳ ca nào khi chưa có đề xuất lượt thử được duyệt → nền này chưa được chạy, dù việc trông nhỏ đến đâu.

## Trình tự làm việc khi có một ca dùng mới

Khi một việc mới cần tới nền này (một loại cảnh Flow làm không được, một mảng mới của editor nhà, một ca của kênh clip), đi theo đúng thứ tự này — không nhảy bước:

1. **Xác định ca dùng thuộc đường nào**: cần chữ/số liệu chính xác trong khung → `code-filmmaking`; cần cảnh sinh bằng mô hình → nền này hoặc Flow. Chỉ khi đã rõ là việc của nền mới đi tiếp.
2. **Chọn hồ sơ chạy**: chỉ khối lõi → Hồ sơ KÍN; cần node của một mảng → Hồ sơ NODE-ĐÃ-QA-CỔNG và kiểm tra node đó đã qua cổng chưa. Chưa qua cổng thì dừng ở đây — đó là một tiếp nhận mới.
3. **Chọn mô hình từ sổ giấy phép**: mô hình phải có dòng trong sổ, đúng ca dùng thương mại dự kiến, và là safetensors. Chưa có mô hình đạt → làm quy trình kiểm mô hình mới trước (tải sau khi kiểm xong), không mượn tạm một mô hình "gần giống" chưa kiểm.
4. **Viết workflow** ở API format theo quy tắc của nền, kiểm đủ 6 điểm trong `references/viet-workflow-json.md`.
5. **Lập đề xuất lượt thử** (mục ngay dưới đây) và chờ duyệt. Chưa duyệt thì mọi thứ dừng ở mức tài liệu — không cài, không thuê GPU, không khởi động máy chủ.
6. **Chạy lượt thử** theo đề xuất đã duyệt: cài từ bản ghim, khởi động đúng hồ sơ, nộp job, lấy file, dừng phiên ngay khi xong.
7. **Hậu kỳ**: mọi clip/ảnh ra khỏi lượt chạy đi qua `ffmpeg-skill` để ghép, kiểm đầu ra và xuất bản. Không xuất bản thẳng từ ComfyUI.

## Đề xuất một lượt chạy thử phải gồm những gì

Vì mọi lượt chạy đều cần duyệt riêng, một đề xuất đạt chuẩn phải trả lời đủ bảy câu này trong một văn bản ngắn:

- **Việc gì**: ca dùng cụ thể và sản phẩm đích (kênh nào, dự án nào), để người duyệt thấy đầu ra sẽ đi đâu.
- **Máy nào**: GPU thuê ở đâu (Colab/Kaggle/máy riêng), loại GPU dự kiến.
- **Hồ sơ nào**: KÍN hay NODE-ĐÃ-QA-CỔNG; nếu NODE-ĐÃ-QA-CỔNG thì liệt kê node + commit ghim + hồ sơ cổng của từng node.
- **Mô hình nào**: tên file safetensors và dòng tương ứng trong sổ giấy phép, kèm dung lượng phải tải.
- **Workflow nào**: tên file workflow sẽ nộp (đã kiểm đủ 6 điểm).
- **Ngân sách**: ước lượng thời gian phiên và CU dự kiến, tính cả thời gian tải mô hình; mốc cứng để tự dừng (ví dụ "quá X phút chưa xong job đầu thì dừng phiên và báo lại").
- **Điều kiện dừng**: job nào là job cuối, ai ra lệnh dừng phiên, file đầu ra lấy về đâu.

Thiếu một trong bảy câu thì đề xuất chưa sẵn sàng để duyệt — bổ sung trước, không xin duyệt kiểu "chạy rồi tính tiếp".

## Skill mảng khai báo phụ thuộc vào nền thế nào

Mỗi skill mảng đi đường node trên ComfyUI (AnimateDiff, và đường qua node của SAM 2, LivePortrait) mở đầu SKILL.md của nó bằng một khối khai báo phụ thuộc cố định, gồm:

- Tên skill nền (`comfyui-platform`) và bản ghim nền tối thiểu nó yêu cầu.
- Hồ sơ chạy tối thiểu nó cần (các mảng dùng node đều là Hồ sơ NODE-ĐÃ-QA-CỔNG), kèm danh sách node của mảng với commit ghim và hồ sơ cổng của từng node.
- Câu kỷ luật nguyên văn: "Mọi luật trong `comfyui-platform` áp nguyên vẹn; skill này chỉ cộng thêm workflow, trọng số và bảng lỗi của mảng."

Skill mảng **không chép lại** nội dung của nền (bản ghim, hồ sơ chạy, giao thức API, quy tắc workflow, mẫu sổ giấy phép) vào thư mục của nó — nó trỏ về nền. Khi nền đổi (nâng bản ghim, đổi cờ), chỉ sửa một chỗ ở nền; skill mảng chỉ phải đối chiếu lại khai báo phụ thuộc của mình. Mảng chạy độc lập không qua ComfyUI (ví dụ RIFE chạy dòng lệnh riêng) thì không khai báo phụ thuộc này.

## Nạp references theo nhu cầu

| File | Khi nào nạp |
|---|---|
| `references/cai-dat-va-ghim.md` | Khi cài một lượt thử, kiểm tra sau cài, hoặc nâng bản ghim |
| `references/ho-so-chay-cung-hoa.md` | Khi khởi động một phiên chạy, hoặc khi skill mảng khai báo cần Hồ sơ NODE-ĐÃ-QA-CỔNG |
| `references/dieu-khien-api.md` | Khi viết mã điều khiển, nộp job, theo dõi job, hoặc gỡ lỗi API |
| `references/viet-workflow-json.md` | Khi viết/sửa một workflow, hoặc khi gặp lỗi nộp workflow |
| `references/so-giay-phep-mo-hinh.md` | Khi xét tải một mô hình mới, hoặc kiểm tra một mô hình đã được dùng thương mại chưa |
| `references/bang-tra-loi.md` | Khi một lượt chạy lỗi — tra theo triệu chứng trước khi đoán nguyên nhân |

## Điểm agent hay đoán sai

- **Nộp UI format vào `/prompt`.** File workflow lấy từ giao diện web hoặc từ blueprint của hãng là UI format — `/prompt` chỉ nhận API format. Kiểm tra cấu trúc file trước khi nộp: có mảng `nodes`/`links` là sai dạng.
- **Bật Manager "cho tiện".** Manager bị cấm tuyệt đối trong mọi hồ sơ nhà, kể cả khi cài node tay thấy chậm. Node vào hệ thống chỉ qua đường cổng phân tích + danh sách trắng.
- **Tải blueprint của hãng về sửa rồi dùng luôn.** File JSON của hãng là một phần của tác phẩm GPL — chỉ học ý tưởng nối khối, rồi tự viết lại từ trang trắng ở API format.
- **Nạp `.ckpt` vì "mô hình này chỉ có bản ckpt".** Không có ngoại lệ cho luật safetensors. Mô hình chỉ có bản pickle thì hoặc tìm bản safetensors chính thức, hoặc bỏ mô hình đó — không nạp "thử một lần".
- **Để tunnel/phiên GPU chạy qua đêm.** CU cháy cả khi treo máy và link tunnel không có lớp đăng nhập bảo vệ. Xong việc là dừng phiên ngay; coi link tunnel như mật khẩu.
- **Coi lớp governance ký số là đang bảo vệ mình.** Ở bản mã nguồn mở lớp đó không hoạt động. Hàng rào thật chỉ là bộ cờ của hồ sơ chạy + kỷ luật thư mục `custom_nodes/`.
- **Tự ý chạy ComfyUI vì skill đã có.** Skill này là tài liệu kỷ luật, không phải giấy phép chạy. Mọi lượt chạy là lượt thử cô lập được duyệt riêng.
- **Ghép/xuất bản video ngay trong ComfyUI.** Clip ra khỏi nền này luôn qua `ffmpeg-skill` để ghép và kiểm đầu ra; không xuất bản thẳng.
- **Chép danh sách `class_type` vào ghi chú cho tiện.** Danh sách khối hợp lệ lấy sống từ `GET /object_info` của phiên đang chạy; bản chép tĩnh sẽ sai ngay khi nâng bản ghim.
- **Cho rằng đầu ra sạch giấy phép vì ComfyUI là GPL.** GPL của công cụ không bao phủ mô hình: giấy phép từng mô hình áp độc lập, tra ở sổ giấy phép trước khi dùng thương mại.
