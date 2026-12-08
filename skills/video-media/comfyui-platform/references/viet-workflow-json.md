# Viết workflow JSON — chỉ API format, viết từ trang trắng

Workflow là "chương trình" agent nộp cho nền ComfyUI. Tài liệu này chốt định dạng, quy tắc viết và cách kiểm trước khi nộp. Nguyên tắc bao trùm: **workflow của nhà là file tự viết từ trang trắng** — nhìn mẫu của hãng chỉ để học ý tưởng nối khối nào với khối nào, không chép file của họ (lý do giấy phép ở mục GPL trong SKILL.md).

## 1. Hai định dạng — phân biệt cho đúng

### API format (dạng nhà dùng)

Dạng phẳng mà `POST /prompt` nhận. Mỗi khối là một mục ở tầng cao nhất, khoá là mã khối dạng chuỗi số, giá trị gồm `class_type` (tên loại khối) và `inputs` (đầu vào). Đầu vào lấy từ đầu ra của khối khác được viết thành mảng hai phần tử `[mã khối nguồn, số cổng ra]`. Ví dụ tối thiểu tự viết — một khối nạp mô hình và một khối ghi ảnh, nối nhau ở cổng MODEL:

```json
{
  "4": {
    "class_type": "CheckpointLoaderSimple",
    "inputs": { "ckpt_name": "mo-hinh.safetensors" }
  },
  "9": {
    "class_type": "SaveImage",
    "inputs": { "filename_prefix": "xuat", "images": ["4", 0] }
  }
}
```

(Ví dụ rút gọn để dạy cấu trúc — một workflow sinh ảnh chạy được cần thêm khối mô tả, khối ảnh tiềm ẩn và khối lấy mẫu; bản đầy đủ là file `assets/workflows/txt2img-co-ban.api.json` của skill này.)

### UI format (dạng KHÔNG nộp được)

Dạng mà giao diện web lưu ra khi người dùng kéo–thả rồi xuất file: có mảng `nodes` (mỗi phần tử mang toạ độ `pos`, kích thước, thứ tự vẽ) và mảng `links`, cộng các trường phục vụ hiển thị. Sơ đồ tối giản minh hoạ cấu trúc của cùng hai khối trên:

```json
{
  "last_node_id": 9,
  "nodes": [
    { "id": 4, "type": "CheckpointLoaderSimple", "pos": [40, 40] },
    { "id": 9, "type": "SaveImage", "pos": [420, 40] }
  ],
  "links": [[1, 4, 0, 9, 0, "MODEL"]],
  "version": 0.4
}
```

Nhận biết nhanh khi cầm một file lạ: có `nodes`/`links` ở tầng cao nhất → UI format → **không nộp vào `/prompt`** (máy chủ sẽ từ chối ở bước xác thực). Muốn dùng ý tưởng trong một file UI format (kể cả blueprint của hãng) thì đọc để biết khối nào nối khối nào, rồi tự viết lại ở API format.

## 2. Quy tắc viết

1. **Chỉ API format.** Mọi workflow của nhà viết và nộp ở dạng này. Tên file kết thúc bằng `.api.json` để không lẫn với file UI format.
2. **Chỉ khối được phép theo hồ sơ chạy.** Hồ sơ KÍN: chỉ `class_type` thuộc bộ khối tích hợp sẵn của bản ghim. Hồ sơ NODE-ĐÃ-QA-CỔNG: cộng thêm đúng các node trong danh sách trắng của mảng. Không dùng một khối "thấy trong ví dụ trên mạng" khi chưa rõ nó thuộc bộ tích hợp sẵn hay custom node.
3. **Tên khối lấy từ phiên sống.** Trước khi viết và trước khi nộp, đối chiếu `class_type` và trường đầu vào qua `GET /object_info` của chính phiên sẽ chạy. Không chép danh mục khối vào ghi chú tĩnh — danh mục đổi theo bản ghim và theo node đã nạp.
4. **Mô hình trỏ vào sổ giấy phép.** Mọi tham số trỏ file trọng số (`ckpt_name` và tương tự) phải là file `.safetensors` đã có dòng trong sổ giấy phép mô hình. Tên file trong workflow khớp từng ký tự với tên file trong thư mục `models/` của bản cài.
5. **Tham số hoá ngay trong file.** Các tham số quyết định kết quả — `seed` (hạt giống ngẫu nhiên: cùng seed + cùng tham số = cùng kết quả, là điều kiện để tái lập), kích thước khung (`width`/`height`), số khung (`batch_size` hoặc trường độ dài của mảng video), số bước lấy mẫu (`steps`), hệ số bám mô tả (`cfg`) — ghi tường minh trong file, không để mặc định ẩn và không sửa tay lúc chạy. Đổi kết quả thì sửa file (hoặc bản sao của file) rồi nộp bản đã sửa, để nhật ký job truy lại được đúng cấu hình đã chạy.
6. **Mã khối liên tục, một việc một khối.** Đánh mã khối theo chuỗi số không trùng; không để khối chết (khối không nối tới đầu ra nào) trong file nộp thật — máy chủ vẫn phải nạp và kiểm chúng, và khối chết là nguồn lỗi khó hiểu.
7. **Đầu ra dừng ở file ảnh/dãy khung PNG.** Workflow của nhà xuất ảnh hoặc dãy khung PNG qua khối ghi ảnh tích hợp sẵn. Ghép khung thành video, gắn tiếng, phụ đề là việc của `ffmpeg-skill` sau đó — không dùng khối ghép video của bên thứ ba chưa qua cổng ngay trong workflow.
8. **Một file một ca dùng.** Mỗi workflow phục vụ một ca rõ ràng (kiểm tra nền, sinh ảnh cho một loại cảnh, khung video cho một mảng). Không gộp nhiều ca vào một file "tổng hợp" — file càng lớn càng khó truy lỗi theo khối khi `execution_error` báo về.

## 3. Hai mẫu của nhà

Trong `assets/workflows/` của skill này:

- **`txt2img-co-ban.api.json`** — workflow sinh ảnh tối thiểu chỉ bằng khối lõi tích hợp sẵn (nạp checkpoint → hai khối mô tả dương/âm → ảnh tiềm ẩn rỗng → lấy mẫu → giải mã VAE → ghi ảnh). Dùng để kiểm tra nền sau cài và làm khung tham chiếu khi viết workflow ảnh mới. Trước khi nộp phải thay hai chỗ giữ chỗ: tên mô hình (bằng một mô hình safetensors trong sổ) và hai đoạn mô tả.
- **`khung-video.api.json`** — khung workflow video: phần đầu (nạp mô hình nền, mô tả, ảnh tiềm ẩn với `batch_size` = số khung) và phần cuối (giải mã → ghi dãy PNG) là khối lõi viết sẵn; khối lấy mẫu ở giữa là **chỗ giữ chỗ** ghi rõ `DIEN-SAU:` để skill mảng (AnimateDiff trước tiên) điền `class_type` thật đã qua cổng, tham số riêng của mảng và đường nối. Khung này không nộp được nguyên trạng — nộp nó là lỗi có chủ đích để nhắc rằng phần mảng chưa điền.

Khi một skill mảng viết workflow riêng, nó đặt file trong thư mục của chính nó, khai báo hồ sơ chạy tối thiểu và bản ghim nền yêu cầu, và tuân nguyên vẹn các quy tắc ở mục 2.

## 4. Kiểm workflow trước khi nộp — danh sách 6 điểm

1. File phân tích được như JSON hợp lệ (lỗi cú pháp là lỗi phổ biến nhất khi sửa tay).
2. Không có mảng `nodes`/`links` ở tầng cao nhất (đúng API format).
3. Mọi `class_type` có mặt trong `/object_info` của phiên sẽ chạy.
4. Mọi tham chiếu `[mã khối, cổng ra]` trỏ tới mã khối tồn tại trong cùng file, và cổng ra nằm trong số cổng ra của khối nguồn (tra ở `/object_info`).
5. Mọi tham số trỏ mô hình là safetensors có dòng trong sổ giấy phép.
6. `seed`, kích thước, số khung đã ghi tường minh; tên file đúng mẫu `<mảng>-<ca-dùng>.api.json`.

Qua đủ 6 điểm mới nộp. Phản hồi `node_errors` khác rỗng sau khi nộp nghĩa là danh sách này đã bị bỏ qua ở đâu đó — quay lại kiểm thay vì nộp lại nguyên trạng.

## 5. Các họ khối lõi thường gặp

Khi đọc `/object_info`, gom các khối thành họ theo việc chúng làm — viết workflow là lắp các họ này theo đúng dòng chảy dữ liệu:

| Họ khối | Việc | Đầu ra điển hình nối đi đâu |
|---|---|---|
| Nạp mô hình (checkpoint loader) | Nạp một file trọng số safetensors, tách thành ba phần: mô hình chính, bộ mã hoá chữ (CLIP), bộ giải mã hình (VAE) | Mô hình → khối lấy mẫu; CLIP → khối mô tả; VAE → khối giải mã |
| Mô tả (text encode) | Biến đoạn chữ mô tả thành tín hiệu điều kiện cho mô hình; luôn có cặp dương (muốn thấy gì) và âm (muốn tránh gì) | Tín hiệu điều kiện → khối lấy mẫu |
| Ảnh tiềm ẩn (latent) | Tạo khung tín hiệu rỗng theo kích thước và số lượng — với video, số lượng chính là số khung | → khối lấy mẫu |
| Lấy mẫu (sampler) | Khối chạy chính: biến nhiễu thành hình qua nhiều bước, bám theo mô hình + mô tả + seed | Ảnh tiềm ẩn đã sinh → khối giải mã |
| Giải mã (VAE decode) | Dịch ảnh tiềm ẩn thành ảnh nhìn thấy được | → khối ghi ảnh |
| Ghi ảnh (save image) | Ghi từng ảnh/khung ra file PNG theo tiền tố tên đã đặt | Điểm cuối của workflow nhà |
| Nạp ảnh (load image) | Đưa một ảnh ngoài (đã tải lên bằng `/upload/image`) vào làm đầu vào | → khối của mảng hoặc khối xử lý ảnh tiếp theo |

Dòng chảy chuẩn của một workflow ảnh: nạp mô hình → (mô tả dương + mô tả âm) → ảnh tiềm ẩn → lấy mẫu → giải mã → ghi ảnh. Workflow video của nhà giữ nguyên xương này, thay khối lấy mẫu bằng khối của mảng và đặt số khung ở ảnh tiềm ẩn/khối mảng. Tên `class_type` chính xác của từng khối và số cổng ra của chúng **luôn tra ở `/object_info` của phiên đang chạy** — bảng này chỉ cho họ việc, không cho tên để chép.

Tham số hoá số khung cho video: số khung quyết định cả thời lượng clip lẫn VRAM tiêu thụ. Ghi số khung tường minh trong file, và khi một workflow video được viết cho một mảng, khoảng số khung an toàn theo loại GPU thuộc về bảng lỗi/giới hạn của chính mảng đó — nền không đặt một con số chung cho mọi mảng.

## 6. Sửa một workflow có sẵn của nhà

- Sửa trên **bản sao** khi mục đích là thử biến thể (đổi seed, đổi mô tả, đổi kích thước): file gốc giữ làm mốc đối chiếu, tên bản sao ghi rõ biến đã đổi.
- Sau mỗi lần sửa, chạy lại danh sách kiểm 6 điểm ở mục 4 — sửa tay là lúc lỗi cú pháp và tham chiếu gãy sinh ra nhiều nhất.
- Không sửa workflow đang được một job trong hàng đợi tham chiếu: job đã nộp giữ bản đã gửi đi, nhưng sửa file giữa chừng làm nhật ký lượt thử không còn truy được job đã chạy bằng cấu hình nào. Cần đổi cấu hình thì nộp job mới bằng file mới.
- Workflow của skill mảng chỉ sửa trong phạm vi thư mục của mảng đó; nếu lỗi nằm ở phần khung dùng chung (cách nối khối lõi, quy tắc đặt tên), sửa ở nền này trước rồi mảng đối chiếu lại — không vá riêng trong từng mảng.

## 7. Cách đọc một tham chiếu nối khối

Tham chiếu `[mã khối, số cổng ra]` là chỗ người mới viết workflow sai nhiều nhất. Ba điểm phải nắm:

- **Số cổng ra tính từ 0** và theo thứ tự đầu ra mà `/object_info` khai cho khối nguồn — ví dụ khối nạp checkpoint có ba đầu ra theo thứ tự mô hình (0), CLIP (1), VAE (2); trỏ sai số là nối nhầm loại dữ liệu, lỗi thường chỉ lộ khi nộp hoặc khi chạy tới khối đích.
- **Kiểu dữ liệu hai đầu phải khớp**: đầu ra loại MODEL chỉ nối vào đầu vào chờ MODEL; LATENT vào LATENT; IMAGE vào IMAGE; CONDITIONING vào CONDITIONING. `/object_info` ghi kiểu cho cả hai phía — đối chiếu trước khi nộp, đừng chờ máy chủ báo.
- **Một đầu ra nối đi nhiều nơi là bình thường** (mô hình nạp một lần, dùng cho cả khối lấy mẫu và các khối phụ), nhưng một đầu vào chỉ nhận đúng một nguồn. Thấy một đầu vào cần hai nguồn là dấu hiệu cấu trúc workflow đang sai ý đồ.

Ví dụ chuỗi ba khối tự viết — nạp mô hình, lấy phần VAE (cổng 2) đưa cho khối giải mã (khối giải mã còn cần thêm đầu vào ảnh tiềm ẩn từ khối lấy mẫu, lược bớt ở đây để dạy cách đọc tham chiếu):

```json
{
  "4": {
    "class_type": "CheckpointLoaderSimple",
    "inputs": { "ckpt_name": "mo-hinh.safetensors" }
  },
  "8": {
    "class_type": "VAEDecode",
    "inputs": { "samples": ["3", 0], "vae": ["4", 2] }
  }
}
```

Đọc dòng `"vae": ["4", 2]`: đầu vào `vae` của khối 8 lấy từ **cổng ra số 2 của khối 4**. Mọi tham chiếu trong workflow của nhà đều đọc theo đúng mẫu câu này khi rà soát.

## 8. Quản lý file workflow của nhà

- File workflow sống trong thư mục của skill sở hữu ca dùng (nền giữ hai mẫu khung; skill mảng giữ workflow của mảng), không gom vào một thư mục chung vô chủ.
- Đặt tên theo mẫu `<mảng>-<ca-dùng>.api.json`; khi có biến thể, thêm hậu tố biến đã đổi (ví dụ `-seed2`, `-9x16`) thay vì ghi đè file gốc.
- Mỗi file workflow có một dòng ghi chú đi kèm trong tài liệu của skill sở hữu: nó dùng hồ sơ chạy nào, mô hình nào trong sổ, và đã chạy thành công lần gần nhất ở lượt thử nào. File không có dòng ghi chú này coi như chưa kiểm chứng — nộp nó phải đi qua đủ 6 điểm kiểm như file mới.
- File workflow lỗi thời (khối đã đổi tên ở bản ghim mới, mô hình đã rút khỏi sổ) thì sửa hoặc xoá khỏi thư mục skill ngay khi phát hiện — để lại là bẫy cho lượt chạy sau.

## 9. Những điều không làm

- Không chuyển đổi UI format → API format bằng công cụ chuyển đổi lạ tải từ mạng (đó là mã bên thứ ba chưa qua cổng, và kết quả chuyển đổi vẫn cần kiểm đủ 6 điểm như file tự viết).
- Không chép workflow từ blueprint của hãng rồi sửa tham số để dùng (vấn đề giấy phép — xem SKILL.md).
- Không để workflow chứa khoá API hay địa chỉ tunnel trong bất kỳ tham số nào; workflow là file có thể chia sẻ nội bộ và lưu cùng nhật ký job.
