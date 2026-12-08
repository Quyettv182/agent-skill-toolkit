# Sổ giấy phép mô hình và luật chỉ-safetensors

ComfyUI tự nó không chứa mô hình. Mỗi trọng số (file tham số của một mô hình AI, nặng từ vài trăm MB tới vài chục GB) tải về chạy trong nền đều có **giấy phép riêng của chính mô hình đó**, tách khỏi GPL-3.0 của công cụ: có mô hình mở hoàn toàn, có mô hình cấm dùng thương mại, có mô hình chỉ cho nghiên cứu. Vì vậy nhà giữ một sổ giấy phép mô hình — không có sổ này thì kỷ luật "kiểm trước khi tải" không thực thi được.

## 1. Luật chỉ-safetensors

- **Chỉ nạp file `.safetensors`.** Định dạng này chỉ chứa số liệu trọng số; quá trình nạp không thể thực thi mã.
- **Cấm nạp định dạng pickle** — đuôi `.ckpt`, `.pkl`, `.pth` và các biến thể: quá trình nạp các file này bằng `torch.load` có thể chạy mã nhúng trong file. Lõi ComfyUI vẫn giữ đường nạp pickle cho checkpoint cũ, nên đây là kỷ luật vận hành của nhà, không phải thứ công cụ tự ép.
- **Không có ngoại lệ trong hồ sơ nhà.** Mô hình chỉ phát hành bản pickle thì: tìm bản safetensors chính thức từ chính tác giả mô hình → không có thì bỏ mô hình đó. Không nạp "thử một lần cho biết", không nhờ bên thứ ba đóng gói lại sang safetensors rồi dùng (bản đóng gói lại chưa qua cổng nào và không còn bảo chứng nguồn gốc trọng số).
- File tải về mà đuôi khác khai báo, hoặc dung lượng lệch hẳn công bố của nguồn, thì dừng — kiểm lại nguồn trước khi làm bất cứ việc gì với file đó.

## 2. Mẫu sổ giấy phép mô hình

Sổ sống cùng thư mục của cụm vận hành (không nằm trong thư mục skill — skill chỉ giữ mẫu và luật). Mỗi mô hình một dòng:

| Trường | Ghi gì |
|---|---|
| Tên mô hình | Tên + phiên bản (ví dụ: tên dòng mô hình, bản v2/v3) |
| File | Tên file `.safetensors` đúng từng ký tự như trong thư mục `models/` |
| Nguồn tải | Trang/ kho chính thức đã tải (HuggingFace của tác giả, trang hãng…) |
| SHA-256 | Mã băm của file đã tải, tính ngay khi tải xong |
| Dung lượng | Byte, để phát hiện tải thiếu/tải nhầm |
| Giấy phép | Tên giấy phép hoặc điều khoản nguồn công bố |
| Dùng thương mại | Được / Không / Chưa rõ — "chưa rõ" tính như "không" cho tới khi kiểm xong |
| Phạm vi dùng dự kiến | Kênh/sản phẩm nào sẽ dùng đầu ra của mô hình này |
| Ngày kiểm | Ngày đối chiếu giấy phép gần nhất |
| Ghi chú | Điều kiện kèm theo (ghi công, cấm một số ca dùng, giới hạn độ phân giải…) |

## 3. Quy trình kiểm một mô hình mới — trước khi tải

1. **Xác định nguồn chính thức**: trang của chính tác giả/tổ chức phát hành mô hình. Không tải từ bản re-upload của tài khoản lạ trên các kho chia sẻ, kể cả khi tên file giống hệt.
2. **Đọc giấy phép tại nguồn**: ghi tên giấy phép và các điều kiện kèm theo vào sổ. Mô hình không công bố giấy phép rõ ràng = "chưa rõ" = không dùng thương mại, và mặc định không tải trừ khi có quyết định riêng.
3. **Kiểm định dạng**: nguồn có bản `.safetensors` chính thức không. Không có → dừng theo luật ở mục 1.
4. **Đối chiếu với ca dùng dự kiến**: giấy phép có cấm đúng ca mình định làm không (dùng thương mại, tạo nội dung cho kênh có doanh thu, đóng gói lại…). Đầu ra của ComfyUI không dính GPL của công cụ, nhưng **điều kiện của mô hình thì đi theo đầu ra**.
5. **Tải + ghi sổ ngay**: tải xong tính SHA-256 và dung lượng, điền đủ một dòng trong sổ rồi mới đặt file vào thư mục `models/` và dùng trong workflow. Đảo thứ tự (dùng trước ghi sau) là cách sổ chết dần.
6. **Trên máy thuê**: mô hình tải lại mỗi phiên — nguồn tải lại vẫn là nguồn trong sổ, và SHA-256 sau khi tải lại phải khớp dòng sổ. Lệch là dừng phiên đó với mô hình đó.

## 4. Dòng sổ mẫu (minh hoạ cách ghi — không phải mô hình thật của nhà)

| Trường | Dòng mẫu |
|---|---|
| Tên mô hình | Mô hình Ảnh Nền X, bản 2.1 |
| File | `anh-nen-x-v21.safetensors` |
| Nguồn tải | Trang phát hành chính thức của tổ chức tác giả trên kho mô hình |
| SHA-256 | `0123abcd…(64 ký tự hex, tính ngay khi tải xong)` |
| Dung lượng | 6.931.245.056 byte |
| Giấy phép | Giấy phép riêng của hãng phát hành, bản 1.0 |
| Dùng thương mại | Được, kèm điều kiện ghi công theo điều khoản 4 |
| Phạm vi dùng dự kiến | Sinh ảnh nền cho kênh clip; chưa dùng cho sản phẩm bán |
| Ngày kiểm | 2026-11-25 |
| Ghi chú | Cấm dùng để huấn luyện mô hình khác; bản 2.2 phải kiểm lại từ đầu |

Đọc dòng mẫu để thấy mức chi tiết tối thiểu: thiếu SHA-256, thiếu ngày kiểm, hoặc cột thương mại ghi "chắc là được" đều là dòng sổ chưa đạt.

## 5. Mô hình trên máy thuê và ổ gắn ngoài

- Phiên GPU thuê là máy trống: mô hình tải lại từ nguồn trong sổ, tính lại SHA-256 đối chiếu trước khi nạp. Thời gian tải (vài GB mỗi mô hình) tính vào ngân sách CU của lượt thử — chọn mô hình trước ở mức tài liệu, không "tải vài cái lên rồi tính".
- Ổ gắn ngoài bền (ví dụ Drive gắn vào phiên) giúp khỏi tải lại giữa các phiên, nhưng chỉ dùng khi ổ đó là của chính tài khoản nhà và việc gắn ổ đã nằm trong đề xuất lượt thử được duyệt. Mô hình trên ổ gắn ngoài vẫn phải khớp SHA-256 trong sổ mỗi lần dùng — ổ bền không thay được bước đối chiếu.
- Không để lại mô hình hay ảnh đầu vào trên máy thuê sau khi đóng lượt nếu môi trường thuê không bảo đảm xoá sạch — mặc định coi máy thuê là nơi công cộng có dọn dẹp, không phải kho riêng.

## 6. Khi nào phải kiểm lại một mô hình đã có trong sổ

- Mô hình ra phiên bản mới (mỗi phiên bản là một dòng riêng, kiểm từ đầu).
- Nguồn phát hành thay đổi điều khoản/giấy phép trên trang (kiểm lại khi có tin, và định kỳ trước một đợt sản xuất lớn dùng mô hình đó).
- Phạm vi dùng mở rộng sang một sản phẩm/kênh mới có tính thương mại khác trước (dòng sổ cũ chỉ bảo chứng cho phạm vi đã ghi).
- File trên đĩa/ổ gắn ngoài cho SHA-256 khác dòng sổ (dừng dùng, tải lại từ nguồn và kiểm lại toàn bộ).

## 7. Các bẫy thường gặp

- **Nhầm giấy phép của công cụ với giấy phép của mô hình**: "ComfyUI là GPL nên mô hình chạy trong nó chắc cũng mở" — sai hoàn toàn, hai giấy phép độc lập.
- **Tin nhãn giấy phép trên trang re-upload**: trang chia sẻ lại thường ghi nhãn tuỳ tiện. Chỉ tin giấy phép tại nguồn chính thức.
- **Mô hình "mở" nhưng kèm điều khoản cộng đồng riêng**: một số dòng mô hình phổ biến dùng giấy phép riêng của hãng phát hành (không phải MIT/Apache) với điều khoản về doanh thu và ca dùng cấm — đọc điều khoản, đừng đọc mỗi tên.
- **Quên kiểm lại khi mô hình ra bản mới**: bản mới có thể đổi giấy phép. Mỗi phiên bản là một dòng sổ riêng với ngày kiểm riêng.
- **Để sổ thành nghĩa vụ hình thức**: sổ chỉ có giá trị khi workflow thật sự bị chặn bởi nó — mô hình không có dòng trong sổ thì không được điền vào workflow, kể cả khi file đã nằm sẵn trong thư mục `models/` từ một lượt trước. Thấy file lạ trong thư mục mô hình mà sổ không có dòng tương ứng thì dừng và truy nguồn gốc file đó trước khi dùng.
- **Ghi cột thương mại theo cảm tính**: cột "Dùng thương mại" chỉ ghi "Được" khi đã đọc điều khoản tại nguồn chính thức và ghi được tên giấy phép/điều khoản vào cột bên cạnh. Không đọc được điều khoản thì ghi "Chưa rõ" — và "chưa rõ" vận hành như "Không" cho mọi ca có doanh thu.
