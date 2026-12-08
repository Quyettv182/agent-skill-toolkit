# Biến thể SAM 2.1 — bảng chọn và kỷ luật leo thang

> Mọi con số tốc độ trong file này là **số Meta đo trên GPU A100** (torch
> 2.5.1 / CUDA 12.4, theo README của bản ghim) với video quay thật. **Chưa
> kiểm chứng trên GPU thuê của nhà (T4/L4) và chưa kiểm chứng trên nội dung
> vẽ-bằng-code phẳng.** Sau lượt thử đầu tiên, file này phải được cập nhật
> bằng số đo thật trên footage của nhà (xem mục 6 của SKILL.md).

## Bảng bốn biến thể của dòng SAM 2.1

| Biến thể | Tham số | Tốc độ (A100, số Meta) | File trọng số | File cấu hình trong thư viện |
|---|---|---|---|---|
| hiera_tiny | 38,9M | 91,2 FPS | `sam2.1_hiera_tiny.pt` | `configs/sam2.1/sam2.1_hiera_t.yaml` |
| hiera_small | 46M | 84,8 FPS | `sam2.1_hiera_small.pt` | `configs/sam2.1/sam2.1_hiera_s.yaml` |
| hiera_base_plus | 80,8M | 64,1 FPS | `sam2.1_hiera_base_plus.pt` | `configs/sam2.1/sam2.1_hiera_b+.yaml` |
| hiera_large | 224,4M | 39,5 FPS | `sam2.1_hiera_large.pt` | `configs/sam2.1/sam2.1_hiera_l.yaml` |

Chỉ dùng dòng **SAM 2.1**. Dòng SAM 2 đời đầu (cùng bốn cỡ, chất lượng thấp
hơn một bậc) ở tầng B — không dự kiến dùng, không tải trọng số của nó.

## Chọn biến thể theo việc

- **tiny** — vòng thử, cổng chất lượng, đoạn đơn giản (một vật thể rõ, ít bị
  che khuất). Luôn là điểm bắt đầu: rẻ nhất, và cổng chất lượng cần biết biến
  thể nhỏ nhất bám tới đâu trước khi tốn GPU cho bản lớn.
- **small** — mặc định làm việc cho hậu kỳ theo lô khi tiny đạt ngưỡng.
- **base_plus** — khi số đo cho thấy tiny/small lệch quá ngưỡng ở các đoạn có
  vật thể bị che khuất, đổi hình mạnh, hoặc nhiều vật thể giống nhau.
- **large** — bậc cuối, chỉ khi base_plus vẫn không đạt và đoạn đó thật sự
  cần. Không mặc định large "cho chắc": nó chậm hơn tiny ~2,3 lần theo số
  Meta và ăn VRAM hơn hẳn.

## Kỷ luật leo thang

1. Chạy biến thể hiện tại trên đúng đoạn kiểm, lấy số đo (tỉ lệ khung lệch,
   khung rỗng/nhảy từ `scripts/kiem_mask.py`).
2. Đạt ngưỡng → giữ biến thể đó cho cả lô cùng loại nội dung, ghi vào
   manifest và sổ vận hành.
3. Không đạt → leo đúng **một bậc**, kiểm lại trên cùng đoạn. Không nhảy hai
   bậc, không đổi biến thể giữa chừng trong một đoạn.
4. Leo tới large vẫn không đạt → dừng, kết luận đoạn/loại nội dung đó chưa
   dùng được ở trạng thái hiện tại; mở câu hỏi fine-tune ở tầng B (duyệt
   riêng), không tự ý đi tiếp.

## Kỷ luật đoạn và bộ nhớ

- Trạng thái lan mask giữ cho mọi khung hình của đoạn: **đoạn càng dài, VRAM
  càng phình**. Đơn vị làm việc là đoạn clip ngắn (vài giây tới ~10 giây).
  Phim dài thì cắt theo cảnh trước, chạy từng đoạn, ghép sau bằng ffmpeg.
- Thư viện có tuỳ chọn dỡ trạng thái/video sang CPU khi VRAM chật — dùng khi
  đoạn buộc phải dài, chấp nhận chậm hơn; không dùng nó làm cớ nạp cả phim.
- Tốc độ thật trên T4/L4 sẽ thấp hơn số A100 ở bảng trên theo tỉ lệ; mask là
  việc hậu kỳ theo lô, không cần thời gian thực — chậm là chấp nhận được,
  sai là không.

## Ghi sau lượt thử (để trống cho tới khi có số thật)

| Ngày | Môi trường GPU | Biến thể | Đoạn kiểm | Tỉ lệ khung lỗi | Kết luận |
|---|---|---|---|---|---|
| — | — | — | — | — | Chưa có lượt thử nào chạy |
