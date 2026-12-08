# Bảng tra lỗi vận hành ComfyUI

Tra theo triệu chứng trước khi đoán nguyên nhân. Mỗi mục gồm: bằng chứng nhận biết (thấy ở đâu — log khởi động, phản hồi API, thông điệp WebSocket, file đầu ra), nguyên nhân theo cơ chế thật của bản ghim, và bước xử theo thứ tự. Lỗi không có trong bảng thì ghi nguyên văn thông điệp lỗi + `prompt_id` + tên workflow vào nhật ký lượt thử trước khi thử bất kỳ cách sửa nào.

## 1. Hết VRAM giữa job

- **Nhận biết**: thông điệp `execution_error` qua WebSocket với loại lỗi bộ nhớ CUDA (`CUDA out of memory`), thường ở khối lấy mẫu hoặc khối giải mã VAE; job chết giữa chừng sau khi đã chạy được vài bước.
- **Nguyên nhân**: VRAM (bộ nhớ của card đồ hoạ) không đủ cho tổ hợp mô hình + độ phân giải + số khung đã chọn. Video (nhiều khung) ngốn hơn ảnh đơn theo cấp số nhân của số khung.
- **Xử lý theo thứ tự**: (1) gọi `POST /free` với `{"unload_models": true, "free_memory": true}` để trả sạch VRAM của phiên; (2) giảm số khung trước, rồi tới kích thước khung, rồi tới số bước — mỗi lần một biến để biết biến nào là thủ phạm; (3) kiểm tra không có tiến trình ComfyUI cũ nào còn giữ VRAM trên cùng máy. Không xử lý bằng cách khởi động lại cả phiên thuê trước khi đã thử bước 1 — khởi động lại đốt thêm thời gian tải mô hình mà không cho biết nguyên nhân.

## 2. Thiếu class_type — "khối chưa cài"

- **Nhận biết**: nộp workflow bị từ chối ở bước xác thực, hoặc `node_errors`/lỗi xác thực nêu tên một `class_type` không tồn tại.
- **Nguyên nhân**: workflow dùng một khối không có trong phiên đang chạy — phổ biến nhất là khối thuộc custom node trong khi phiên đang ở Hồ sơ KÍN (tắt toàn bộ custom node), hoặc node chưa được đặt vào `custom_nodes/`, hoặc tên khối đã đổi ở bản ghim khác.
- **Xử lý**: đối chiếu tên khối với `GET /object_info` của chính phiên. Thiếu vì hồ sơ chạy → hoặc sửa workflow về khối lõi, hoặc chuyển sang Hồ sơ NODE-ĐÃ-QA-CỔNG **nếu node đó đã qua cổng**; thiếu vì node chưa qua cổng nào → dừng, đó là một tiếp nhận mới, không cài vội để job chạy tiếp.

## 3. Khung hình đen hoặc gần như đen

- **Nhận biết**: job chạy "thành công", file đầu ra tồn tại nhưng ảnh/khung đen trơn hoặc gần đen, trong khi cùng workflow trên cấu hình khác ra hình bình thường.
- **Nguyên nhân**: bộ giải mã VAE chạy ở độ chính xác fp16 trên một số dòng GPU cho ra giá trị tràn (NaN/đen) với một số mô hình — đây là lỗi số học đã biết của hệ sinh thái, không phải lỗi workflow.
- **Xử lý**: khởi động lại phiên với cờ `--fp32-vae` (chạy VAE ở fp32, chậm hơn một chút) và chạy lại đúng workflow + đúng seed để đối chiếu. Hết đen là xác nhận nguyên nhân; ghi cờ này vào bản kê của lượt như một ghi chú theo mô hình/GPU đó. Vẫn đen thì kiểm tiếp: mô tả âm có vô tình cấm toàn bộ nội dung không, và khối giải mã có nhận đúng đầu ra của khối lấy mẫu không (tra tham chiếu trong file).

## 4. Lỗi khi nạp file trọng số pickle

- **Nhận biết**: job lỗi ở khối nạp mô hình với thông điệp về `torch.load`/định dạng file không được hỗ trợ, khi workflow trỏ tới file `.ckpt`/`.pth`.
- **Nguyên nhân**: đúng luật nhà đang chặn — hoặc workflow cũ trỏ nhầm file, hoặc mô hình đó chỉ có bản pickle.
- **Xử lý**: đây **không phải lỗi cần sửa cho nạp được**. Thay bằng bản safetensors chính thức của mô hình (nếu có trong sổ giấy phép); không có thì đổi mô hình. Tuyệt đối không xử lý bằng cách nới luật safetensors hay đổi cờ nạp.

## 5. Nộp nhầm UI format vào /prompt

- **Nhận biết**: `POST /prompt` trả lỗi xác thực ngay lập tức, không sinh `prompt_id`; file đã nộp có mảng `nodes`/`links` ở tầng cao nhất.
- **Nguyên nhân**: file lấy từ giao diện web hoặc từ blueprint của hãng là UI format; `/prompt` chỉ nhận API format.
- **Xử lý**: đọc file đó để học cấu trúc nối khối, rồi tự viết lại ở API format theo `viet-workflow-json.md` và kiểm đủ 6 điểm trước khi nộp. Không dùng công cụ chuyển đổi tải từ mạng.

## 6. Tunnel lộ hoặc người lạ dùng phiên

- **Nhận biết**: log máy chủ có kết nối từ địa chỉ lạ; `/queue` có job không phải của mình; CU hao nhanh bất thường.
- **Nguyên nhân**: máy chủ ComfyUI không có lớp đăng nhập mặc định — link tunnel (link tạm phơi dịch vụ local ra internet) lọt ra ngoài là ai có link cũng dùng được phiên, kể cả chạm tới hệ file của môi trường thuê qua một số endpoint.
- **Xử lý**: đóng tunnel ngay, dừng phiên thuê đó (coi như đã lộ), mở phiên mới nếu còn việc — không "đổi link rồi dùng tiếp" trên cùng phiên. Sau sự cố, rà lại nơi link đã đi qua (đăng ở đâu, gửi cho ai) và ghi vào nhật ký lượt. Phòng ngừa thuộc kỷ luật phiên trong SKILL.md: mặc định `--listen 127.0.0.1`, coi link tunnel như mật khẩu.

## 7. Job treo không chạy, không lỗi

- **Nhận biết**: đã có `prompt_id`, `/queue` cho thấy job đang chạy mãi ở một khối nạp mô hình; không có `execution_error`.
- **Nguyên nhân thường gặp**: ở chế độ `--offline`, khối nạp chờ một mô hình chưa có trong thư mục `models/` (offline thì không tự tải về được), hoặc phiên đang bận bởi một job trước chưa xong.
- **Xử lý**: kiểm `/queue` xác nhận job trước; kiểm tên file mô hình trong workflow khớp file thật trong thư mục. Thiếu mô hình thì ngắt job (`POST /interrupt`), đặt đúng file safetensors vào, nộp lại. Ghi vào nhật ký: ở Hồ sơ KÍN/NODE-ĐÃ-QA-CỔNG, **mô hình phải có sẵn trước khi nộp** — đó là hệ quả cố ý của `--offline`.

## 8. Đầu ra sai khác dù cùng một workflow

- **Nhận biết**: cùng file workflow, hai lần chạy ra kết quả khác hẳn nhau về bố cục/nội dung.
- **Nguyên nhân**: `seed` không được ghi tường minh trong file (mỗi lần chạy một hạt giống khác nhau), hoặc đệm kết quả của phiên trả lại đầu ra cũ, hoặc mô hình trong thư mục đã bị thay bằng bản khác cùng tên.
- **Xử lý**: kiểm `seed` trong file (phải là số cố định — xem quy tắc tham số hoá ở `viet-workflow-json.md`); đối chiếu SHA-256 của file mô hình với sổ giấy phép; nếu nghi đệm, khởi động phiên với `--cache-none` để gỡ lỗi. Xác định được biến nào thì sửa ở file/cấu hình, không chạy lại nhiều lần "cầu may".

## 9. Khởi động xong nhưng /system_stats không trả lời

- **Nhận biết**: tiến trình có vẻ đã chạy nhưng `curl http://127.0.0.1:8188/system_stats` bị từ chối kết nối hoặc treo.
- **Nguyên nhân**: tiến trình còn đang nạp (lần đầu nạp lâu hơn), cổng 8188 bị tiến trình khác chiếm, hoặc tiến trình đã chết sau khi in vài dòng log.
- **Xử lý**: đọc log khởi động tới dòng cuối — lỗi thật nằm ở đó (thiếu phụ thuộc, sai phiên bản torch so với CUDA của máy là hai lỗi hay gặp nhất sau cài). Cổng bị chiếm thì tìm và dừng tiến trình cũ (thường là phiên ComfyUI trước chưa tắt — và nếu ở máy thuê, phiên cũ đó vẫn đang tính CU).

## 10. Giao diện web trắng hoặc lỗi, nhưng API vẫn sống

- **Nhận biết**: mở trang web của ComfyUI thấy trắng/lỗi, trong khi `GET /system_stats` trả lời bình thường.
- **Nguyên nhân**: giao diện web đến từ gói frontend pip riêng, có thể lệch phiên bản hoặc lỗi độc lập với lõi máy chủ. Nhà điều khiển bằng API nên đây thường không phải lỗi của việc đang làm.
- **Xử lý**: bỏ qua giao diện, tiếp tục bằng API. Chỉ khi một ca dùng thật sự cần nhìn workflow bằng mắt trên giao diện mới ghi nhận lỗi này vào nhật ký và xử lý riêng ở mức bản kê cài đặt — không cài lại cả nền vì một lỗi frontend.

## 11. Tham số bị "không ăn" — đổi steps/seed mà kết quả không đổi tương ứng

- **Nhận biết**: sửa một tham số trong workflow (số bước, seed, hệ số bám mô tả) rồi nộp lại, đầu ra giống hệt hoặc không thay đổi như kỳ vọng.
- **Nguyên nhân thường gặp**: tham số được sửa ở một khối không nằm trên đường dữ liệu tới đầu ra (khối chết còn sót trong file), hoặc có hai khối cùng loại và agent sửa nhầm khối, hoặc đệm của phiên trả kết quả cũ.
- **Xử lý**: rà file tìm khối chết và khối trùng vai; đối chiếu đường nối từ khối đã sửa tới khối ghi ảnh; nghi đệm thì khởi động lại phiên với `--cache-none` để xác nhận. Sửa xong ghi lại vào nhật ký tham số nào thật sự điều khiển kết quả.

## 12. Đầu ra nằm ở thư mục lạ, tưởng như mất file

- **Nhận biết**: job xong, `/history` có đầu ra, nhưng tìm trong thư mục `output/` mặc định không thấy.
- **Nguyên nhân**: khối ghi ảnh có tham số thư mục con (subfolder) hoặc tiền tố tên chứa đường dẫn con; file nằm đúng chỗ nó được ghi, chỉ khác chỗ người tìm quen nhìn.
- **Xử lý**: lấy `filename`, `subfolder`, `type` nguyên văn từ `/history` rồi gọi `/view` theo đúng ba giá trị đó (xem `dieu-khien-api.md`). Không kết luận "job không ra file" trước khi đã tra `/history`.

## 13. Job đầu tiên của phiên chậm bất thường

- **Nhận biết**: job đầu sau khi khởi động lâu hơn hẳn các job sau cùng cấu hình, dù không có lỗi.
- **Nguyên nhân**: lần đầu phải nạp mô hình từ đĩa vào VRAM và khởi tạo các thành phần — chi phí một lần cho mỗi mô hình trong phiên, không phải dấu hiệu hỏng.
- **Xử lý**: tính chi phí nạp này vào ước lượng ngân sách phiên (đặc biệt trên GPU thuê). Chỉ điều tra khi job đầu chậm kèm lỗi, hoặc job thứ hai cùng mô hình vẫn chậm như job đầu — khi đó quay về các mục VRAM và tham số ở trên.

## 14. Sai lệch phiên bản torch/CUDA sau khi cài

- **Nhận biết**: khởi động báo lỗi kiểu không tìm thấy thư viện CUDA, hoặc torch báo không có thiết bị GPU dù máy thuê có GPU.
- **Nguyên nhân**: phiên bản torch tự ghim không khớp bản CUDA/driver của máy thuê — rủi ro đã biết vì repo không ghim torch.
- **Xử lý**: đối chiếu bản CUDA của máy (thông tin trong `/system_stats` sau khi lên được, hoặc công cụ của nền tảng thuê) với yêu cầu của bản torch đã chọn; đổi sang bản torch khớp và **cập nhật bản kê của lượt** bằng số phiên bản mới. Không xử lý bằng cách bỏ ghim và cài "bản mới nhất" — làm vậy là mất khả năng tái lập bản dựng.

## 15. File đầu ra của job sau ghi đè/trùng tên với job trước

- **Nhận biết**: hai job liên tiếp cho file đầu ra cùng tên hoặc tên chỉ khác số đếm phía sau; khi lấy file về đối chiếu thì nội dung không khớp job vừa chạy.
- **Nguyên nhân**: `filename_prefix` trong workflow đặt quá chung (ví dụ chỉ là "xuat") khiến các job ghi vào cùng một họ tên; người lấy file sau đó cầm nhầm bản của job trước.
- **Xử lý**: đặt tiền tố tên theo ca và theo lượt (gồm tên mảng/ca dùng như trong mẫu của nhà, ví dụ `nen-comfyui/kiem-tra-nen`), và luôn lấy tên file nguyên văn từ `/history` của đúng `prompt_id` vừa chạy — không lấy "file mới nhất trong thư mục output" làm bằng chứng của job.

## 16. Tiến độ đứng yên rất lâu ở khối lấy mẫu

- **Nhận biết**: thông điệp `progress` qua WebSocket tăng cực chậm hoặc đứng yên ở một khối lấy mẫu; job không lỗi nhưng thời gian vượt xa ước lượng của đề xuất lượt thử.
- **Nguyên nhân thường gặp**: tổ hợp số bước × kích thước khung × số khung nặng hơn GPU đang thuê chịu được một cách hợp lý, hoặc mô hình lớn đang chạy ở cấu hình không phù hợp.
- **Xử lý**: đối chiếu thời gian đã chạy với mốc cứng trong đề xuất lượt thử — tới mốc thì ngắt job (`POST /interrupt`), dừng phiên nếu cần, và báo lại kèm cấu hình đã chạy. Không để job "chạy nốt" qua mốc ngân sách: trên GPU thuê, chờ đợi cũng là chi tiền, và một job quá nặng không tự nó nhẹ đi.

## 17. Lỗi nạp custom node khi khởi động ở Hồ sơ NODE-ĐÃ-QA-CỔNG

- **Nhận biết**: log khởi động báo một node trong danh sách trắng nạp thất bại (thiếu thư viện phụ thuộc, lỗi cú pháp, thiếu mô hình phụ trợ của node), và `class_type` của node đó vắng mặt trong `/object_info`.
- **Nguyên nhân**: node qua cổng ở mức đọc tĩnh không bảo chứng phụ thuộc chạy của nó đã có đủ trong môi trường lượt thử.
- **Xử lý**: ghi nguyên văn lỗi nạp vào nhật ký; kiểm phụ thuộc của node theo hồ sơ cổng của chính node đó — chỉ cài phụ thuộc đã được hồ sơ đó nêu, không cài lan man. Node nạp không được thì mảng đó dừng ở lượt này; không gỡ `--whitelist-custom-nodes` để "cho qua" các node khác ngoài danh sách.
