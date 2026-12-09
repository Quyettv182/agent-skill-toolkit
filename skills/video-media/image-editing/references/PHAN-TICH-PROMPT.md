# Phân tích prompt retouch "cinematic emerald" — và bản chuyển sang Python

Prompt gốc (nhận 2026-11-13): retouch giữ nguyên chủ thể/danh tính/bố cục, khử nhiễu,
sửa phơi sáng, tăng nét, grading emerald-green điện ảnh, thêm sương mù + tia nắng,
xoá phông bokeh kiểu DSLR, giữ tông da tự nhiên, xuất ảnh cinematic độ phân giải cao.

## Kết luận trước

**11/14 yêu cầu làm được bằng Python thuần** (OpenCV + numpy, không LLM, không tạo sinh).
**3 yêu cầu chỉ làm được một phần**, và phần không làm được của chúng chính là phần
*mâu thuẫn với yêu cầu "giữ nguyên" của prompt*: LLM "làm được" bằng cách bịa pixel mới.

Thêm một điểm quan trọng: chính prompt tự mâu thuẫn —
"Do not alter or replace original elements" đặt cạnh "Add fog, sun rays",
"Remove distractions", "blurred background". Bản Python giải quyết mâu thuẫn này
một cách rõ ràng: chỉ biến đổi quang học (ánh sáng/màu/mờ) và chỉ trên nền;
vùng chủ thể không một pixel nào bị thay bằng nội dung mới.

## Bóc tách từng bước

| # | Yêu cầu trong prompt | Kỹ thuật Python | Loại |
|---|---|---|---|
| 1 | Preserve subject, identity, face, proportions, clothing, pose, composition | Không phải bước xử lý — là *ràng buộc*. Python đảm bảo theo nghĩa đen vì không có bước tạo sinh nào; LLM tạo sinh chỉ "hứa" | Ràng buộc |
| 2 | Remove distractions | `cv2.inpaint` (Telea) cho vật NHỎ khi người dùng tự vẽ `--inpaint-mask`. Xoá vật lớn/ngữ nghĩa: **không làm được** cổ điển | Một phần |
| 3 | Reduce noise | `fastNlMeansDenoisingColored` | Python 100% |
| 4 | Correct exposure | Gray-world WB (kẹp gain chặt) + gamma tự động + CLAHE trên kênh L | Python 100% |
| 5 | Enhance sharpness, recover fine details | Unsharp mask chỉ trên chủ thể + CLAHE làm *lộ* chi tiết đã có. Chi tiết đã mất: **không khôi phục được** — LLM "khôi phục" = bịa | Python / một phần ở chữ "recover" |
| 6 | Cinematic moody emerald-green, rich forest, natural shadows | Dịch hue HSV: vàng-xanh/xanh/cyan → emerald (H≈75/179), tăng bão hoà riêng cho xanh, giảm nhẹ phần còn lại; split-tone bóng→teal-emerald | Python 100% |
| 7 | Realistic fog, soft mist | Nhiễu fractal (value noise đa octave, seed cố định) × bản đồ sâu × vùng nền × gradient đứng | Python 100% (thủ tục) |
| 8 | Gentle sun rays, atmospheric lighting | Chùm tia hình học (nêm tam giác mờ) từ điểm nguồn `--sun x,y` + screen blend + quầng bloom. Prompt không nói nắng từ đâu — LLM tự bịa vị trí; code bắt khai báo rõ | Python 100% (thủ tục) |
| 9 | DSLR shallow DOF, creamy bokeh, blurred background, subject sharp | Tách chủ thể → nền mờ 2 cấp theo độ sâu + highlight trên ngưỡng nở bằng kernel đĩa tròn (bokeh balls). Chủ thể giữ nguyên pixel | Python + điểm yếu ở tách chủ thể (xem dưới) |
| 10 | Preserve natural skin tones, realistic textures | Mặt nạ da YCrCb (Cr 133–173, Cb 77–127): loại da khỏi dịch hue emerald, giảm tia nắng trên da | Python 100% |
| 11 | Balanced contrast, detailed shadows | S-curve (smoothstep blend) + nâng nhẹ vùng tối nhất | Python 100% |
| 12 | Premium film-like grading | Split-tone + hạt film đơn sắc thủ tục + vignette moody | Python 100% |
| 13 | Ultra-realistic, high-resolution | Giữ nguyên độ phân giải; `--upscale 2` chỉ là nội suy Lanczos, **không tạo chi tiết**. Super-resolution thật cần model local (Real-ESRGAN) — chưa tích hợp | Một phần |
| 14 | (ẩn) Thứ tự & phụ thuộc | Mask chủ thể phải có TRƯỚC DOF/sương/bảo vệ da; grading sau DOF; sương sau grading; tia nắng gần cuối; grain cuối cùng. Prompt liệt kê phẳng, LLM tự đoán thứ tự mỗi lần một khác — code cố định thứ tự này | — |

## Điểm yếu thật, đã đo được (không giấu)

Test trên ảnh mẫu tự sinh 1200×800 (người giữa rừng, `make_test_image.py`),
đo bằng `verify.py` — kết quả vòng cuối **4/4 PASS**:

1. DOF: độ nét Laplacian chủ thể 1096 → 1189 (giữ + tăng nét), nền 1060 → 27 (mờ đúng nghĩa xoá phông)
2. Da: |Δmàu| da = 70 < nền lá = 130 (da được bảo vệ tương đối; WB/CLAHE toàn cục vẫn chạm da — đây là thay đổi sáng/màu, không phải đổi hue)
3. Hue xanh lá 64.6 → 65.9, tiến về emerald 75 (fog làm dịu lại một phần sau grade — đúng bản chất ảnh sương)
4. Sương: góc nền xa sáng 51 → 97 về phía màu sương

Và 3 lỗi đã lộ ra trong quá trình test, đã sửa 2, còn 1 là giới hạn thật:

- **Lỗi 1 (đã sửa):** GrabCut khởi tạo bằng RECT chỉ giữ lại phần áo đỏ, *rớt mất đầu*
  → mặt bị làm mờ + phủ sương như nền (đo được: nét chủ thể 1096 → 13).
  Đã sửa bằng khởi tạo MASK: viền = nền chắc chắn, ellipse trung tâm + pixel da = tiền cảnh.
- **Lỗi 2 (đã sửa):** Gray-world WB vỡ khi cảnh bị xanh lá áp đảo → da bị đẩy hồng.
  Đã kẹp gain 0.88–1.15 và giảm tia nắng trên vùng da.
- **Giới hạn còn lại (không sửa được bằng cổ điển):** GrabCut vẫn nuốt vài cụm lá sát đầu
  vào mask chủ thể (chúng giữ nét trong ảnh output). Với ảnh người thật, đường ra đúng là:
  (a) cấp `--mask` thủ công, hoặc (b) cài `rembg` (model U2Net human-seg chạy local, không phải LLM) —
  code đã tự ưu tiên rembg nếu môi trường có. Đây là *điểm duy nhất* trong pipeline nên dùng model học máy,
  và nó là model phân đoạn chạy local, không sinh nội dung mới.
  Cập nhật 2026-11-13: đã cài `rembg 2.0.87` + `onnxruntime` vào `.venv`, model `u2net_human_seg`
  (176 MB) đã tải về local. Nhưng test trên ảnh mẫu tổng hợp lộ ra model trả mask gần rỗng
  (0,0% diện tích >127) — người vẽ không giống người thật với model — và code cũ tin luôn mask đó
  nên chủ thể bị mờ như nền (nét 1096 → 21, FAIL). Đã thêm guard: mask rembg dưới 2% diện tích
  thì rơi về GrabCut; kiểm chứng lại 4/4 PASS (nét chủ thể 1096 → 1189, mask GrabCut 23,2%).
  Với ảnh người thật, rembg vẫn là đường ưu tiên; guard chỉ cứu trường hợp model không nhận ra người.

## So với đẩy cho LLM tạo sinh

| | Python (bản này) | LLM tạo sinh |
|---|---|---|
| Giữ danh tính/mặt | Đảm bảo theo cấu trúc | Không đảm bảo — vẽ lại mặt, hay lệch nhẹ |
| Lặp lại được | Cùng input + tham số → cùng output, seed cố định | Mỗi lần một kết quả khác |
| Chỉnh từng nấc | `--fog 0.2`, `--rays 0`, `--dof 0.5`... tắt/bật từng hiệu ứng | Viết lại prompt, cầu may |
| Tốc độ/chi phí | ~13–33 giây/ảnh 1200×800 trên VM này, 0₫ | Tuỳ dịch vụ, tính theo lượt |
| Xoá vật lớn, bịa chi tiết, super-res | Không làm | Làm — bằng nội dung bịa, xung đột yêu cầu "giữ nguyên" |
| Chất lượng tách chủ thể | GrabCut trung bình; rembg local tốt | Thường rất tốt |

## Cách dùng

```bash
# Chuẩn bị một lần (chạy từ bất cứ đâu): tạo venv riêng ở ngoài thư mục skill, cài đúng bộ phụ thuộc
python3 -m venv ~/venvs/image-editing
~/venvs/image-editing/bin/pip install -r <thư-mục-skill>/requirements.txt
~/venvs/image-editing/bin/python <thư-mục-skill>/scripts/retouch.py anh.jpg -o anh_retouch.jpg --debug-dir debug
# nấc thường dùng:
#   --fog 0.40  --rays 0.55  --sun 0.8,0.04  --dof 1.0  --emerald 1.0
#   --mask subject.png        mask chủ thể thủ công (đáng tin nhất)
#   --inpaint-mask loi.png    xoá vật nhỏ gây nhiễu
# Chạy bộ test mẫu từ một thư mục tạm (xem Bước 3 trong SKILL.md):
.venv/bin/python <thư-mục-skill>/tests/verify.py   # sau khi chạy test mẫu
```

Môi trường: venv riêng của người dùng (xem `requirements.txt` trong skill:
opencv-python-headless 5.0, numpy 2.5, Pillow 13) — Python hệ thống trên VM không có cv2, đừng chạy bằng `python3` trần.
Muốn tách chủ thể tốt hơn cho ảnh thật: `<venv>/bin/pip install rembg onnxruntime`
(lần chạy đầu tải model U2Net ~170MB), code tự nhận.
