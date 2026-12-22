---
name: "image-editing"
description: "Retouch ảnh bằng code Python xác định (OpenCV/numpy) thay vì đẩy cho LLM tạo sinh: phân tích prompt retouch thành từng bước, phân loại bước nào thuần Python được, bước nào cần model phân đoạn local, bước nào thực chất là bịa nội dung. Preset có sẵn: cinematic emerald (grading xanh ngọc, sương mù thủ tục, tia nắng hình học, xoá phông bokeh theo độ sâu, bảo vệ tông da). Dùng khi người dùng đưa prompt chỉnh ảnh kiểu 'retouch / cinematic / fog / bokeh' hoặc muốn sửa ảnh mà phải giữ nguyên chủ thể, danh tính, bố cục."
---
# Chỉnh sửa ảnh bằng Python — không đẩy cho LLM tạo sinh

> **Dấu nguồn:** Tự xây 2026-11-13 — pipeline Python cục bộ xác định (deterministic), không dùng mô hình tạo sinh

_Nguyên tắc gốc: một prompt retouch thường trộn 3 loại việc khác nhau. Chỉ loại thứ ba mới cần tạo sinh — và nó thường xung đột với chính yêu cầu "giữ nguyên chủ thể" trong prompt._

## Khi nào dùng

- Người dùng đưa một prompt chỉnh/retouch ảnh (kiểu: grading, sương, tia nắng, xoá phông, cinematic...) và muốn kết quả giữ nguyên chủ thể, mặt, bố cục.
- Người dùng hỏi "việc này cần AI không" đối với một thao tác ảnh.
- Cần sửa hàng loạt ảnh cùng một kiểu — việc mà prompt LLM cho kết quả mỗi lần một khác.

## Bước 1 — Phân loại trước khi làm (bắt buộc)

Đọc prompt, tách thành từng mệnh đề, xếp vào 3 nhóm và nói rõ với người dùng trước khi chạy:

1. **Thuần Python 100%** — biến đổi quang học xác định: khử nhiễu, phơi sáng/WB/CLAHE, tăng nét, grading màu (dịch hue, split-tone, S-curve), sương mù thủ tục (nhiễu fractal), tia nắng hình học, vignette, hạt film, mờ nền theo mask.
2. **Python + model local phân đoạn** — chỉ việc *tách chủ thể* (cho xoá phông / bảo vệ da / sương theo độ sâu). Model ở đây là phân đoạn (rembg/U2Net) chạy local, **không sinh nội dung mới**. Không có model thì GrabCut cổ điển chạy được nhưng mask lỗi ở biên (đã đo: nuốt cụm lá sát chủ thể, và bản RECT thuần từng rớt mất đầu chủ thể).
3. **Tạo sinh theo nghĩa đen** — xoá vật lớn, "khôi phục" chi tiết đã mất, super-resolution. Nói thẳng: phần này LLM làm bằng cách *bịa pixel*, tức phá vỡ yêu cầu giữ nguyên. Mặc định KHÔNG làm; chỉ làm khi người dùng chấp nhận đánh đổi đó một cách rõ ràng. Bản Python chỉ hỗ trợ inpaint cổ điển cho vật nhỏ với mask do người dùng vẽ.

## Bước 2 — Chạy preset cinematic emerald

Script: `scripts/retouch.py` (phân tích đầy đủ ở `references/PHAN-TICH-PROMPT.md`).

```bash
# Chuẩn bị một lần (chạy từ bất cứ đâu): tạo venv riêng ở ngoài thư mục skill, cài đúng bộ phụ thuộc
python3 -m venv ~/venvs/image-editing
~/venvs/image-editing/bin/pip install -r <thư-mục-skill>/requirements.txt
~/venvs/image-editing/bin/python <thư-mục-skill>/scripts/retouch.py <input> -o <output> --debug-dir debug
# tham số: --fog 0.40 --rays 0.55 --sun 0.8,0.04 --dof 1.0 --emerald 1.0
#         --denoise 7 --grain 0.5 --upscale 1|2
#         --mask subject.png       mask chủ thể thủ công — đáng tin nhất
#         --inpaint-mask loi.png   xoá vật nhỏ
```

Thứ tự pipeline cố định (không đổi tuỳ tiện — có phụ thuộc):
denoise → WB/phơi sáng/CLAHE → mask chủ thể + mask da + bản đồ sâu →
DOF/bokeh nền → sharpen chủ thể → grading emerald (trừ vùng da) →
split-tone/S-curve → sương (theo độ sâu, chỉ nền) → tia nắng (giảm trên da) →
vignette + grain.

Môi trường: venv riêng của người dùng, cài từ `requirements.txt` trong skill (opencv-headless, numpy, Pillow).
Python hệ thống trên VM không có cv2 — đừng chạy bằng `python3` trần.
Muốn tách chủ thể tốt cho ảnh người thật: `~/venvs/image-editing/bin/pip install rembg onnxruntime`
(model tải ~170MB lần đầu); script tự ưu tiên rembg khi có.

## Bước 3 — Kiểm chứng, đừng giao bằng mắt không

- Luôn chạy với `--debug-dir` ở lần đầu với một ảnh/loại ảnh mới: xem `mask_subject.png` trước khi tin output. Mask phủ <4% hoặc >85% ảnh là đáng nghi (script có cảnh báo).
- Với thay đổi vào pipeline: chạy lại bộ test trong `tests/` từ một thư mục tạm
  (không tạo file test trong skill): sinh ảnh mẫu bằng `tests/make_test_image.py`,
  chạy `scripts/retouch.py` lên ảnh đó, rồi đo bằng `tests/verify.py`: 4 phép đo — nét chủ thể giữ/nền mờ (Laplacian), |Δmàu| da < nền, hue xanh tiến về emerald, sương ở nền xa. Phải 4/4 PASS.
- Khi giao kết quả, nói rõ 2 việc: bước nào trong prompt gốc đã được làm đúng nghĩa, bước nào chỉ làm một phần và vì sao (nhất là xoá vật và "khôi phục chi tiết").

## Luật cứng

- Không bao giờ khẳng định code "giữ nguyên 100%" nếu mask chủ thể chưa được mắt người kiểm qua debug dir.
- Không âm thầm thay bước tạo sinh vào pipeline này. Nếu người dùng đổi ý muốn tạo sinh, đó là việc khác, nói rõ đánh đổi danh tính/chi tiết bịa.
- Tham số hiệu ứng luôn để lộ ra ngoài (flag), không giấu hằng số trong code — người dùng chỉnh được từng nấc thay vì viết lại prompt.

## Điểm agent hay đoán sai

- Đẩy việc sửa ảnh cho mô hình tạo sinh — skill này tồn tại để làm ngược lại: xử lý xác định (deterministic) bằng Python cục bộ, kết quả lặp lại được.
- Báo cáo là xong khi mới chạy đạt trên ảnh kiểm thử — pipeline chưa từng chạy trên ảnh thật của người dùng; lần dùng thật đầu tiên phải kiểm kết quả trên ảnh thật trước khi kết luận.
