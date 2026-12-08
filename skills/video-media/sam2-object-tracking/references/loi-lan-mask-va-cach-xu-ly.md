# Lỗi khi lan mask và cách xử lý

Bảng tra khi mask sinh ra không dùng được. Thứ tự xử lý luôn là: **sửa prompt
→ tách đoạn ngắn hơn → leo biến thể** (đúng một bậc, xem
`references/bien-the-va-toc-do.md`). Không nhảy thẳng lên biến thể lớn nhất,
không sửa tay từng khung để "cứu" một đoạn bám kém — sửa tay hàng loạt chính
là chi phí mà cổng chất lượng (mục 6 của SKILL.md) sinh ra để đo.

Nhắc lại giới hạn trung thực: SAM 2 huấn luyện trên video quay thật. Trên
**hình phẳng vẽ bằng code** (nét vector, cạnh sắc, mảng màu phẳng) các lỗi
dưới đây có thể xuất hiện với tần suất khác hẳn — tần suất thật chỉ biết sau
lượt thử đầu tiên trên footage của nhà.

## Bảng lỗi

| Hiện tượng | Nguyên nhân thường gặp | Cách xử lý |
|---|---|---|
| **Mất bám giữa đoạn** — mask rơi khỏi vật thể từ một khung nào đó rồi không quay lại | Vật thể bị che khuất một lúc, đổi hình dạng mạnh, hoặc rời khung rồi quay lại | Chấm thêm prompt (điểm thuộc vật thể) ở khung ngay sau chỗ mất bám; nếu đoạn có cảnh cắt/che khuất dài, tách đoạn tại điểm đó và chạy hai đoạn riêng |
| **Lẫn vật thể giống nhau** — mask nhảy sang vật thể khác có hình/màu gần giống | Hai vật thể tương tự ở gần nhau; prompt ở keyframe chưa đủ phân biệt | Thêm điểm nền (nhãn 0) đặt lên vật thể dễ lẫn ở keyframe; tách đoạn ngắn hơn để cửa sổ lẫn hẹp lại |
| **Mask rỗng ở nhiều khung** — vật thể có mặt nhưng mask trống | Prompt quá yếu (điểm chấm rơi vào vùng biên/mờ), hoặc vật thể quá nhỏ trong khung | Kéo khung bao (box) quanh vật thể thay cho điểm đơn; kiểm bằng `scripts/kiem_mask.py` để biết rỗng từ khung nào rồi chấm lại tại khung đó |
| **Mask "nhảy"** — diện tích/vị trí đổi đột ngột giữa hai khung kề dù vật thể chuyển động đều | Bám không ổn định ở đoạn chuyển động nhanh hoặc nền nhiều chi tiết giống vật thể | `kiem_mask.py` bắt các khung nhảy theo độ chồng lấp hai khung kề; xử lý: chấm bổ sung ở khung ngay trước điểm nhảy, tách đoạn tại điểm nhảy |
| **Tràn vùng / thiếu vùng ở cạnh** — mask lẹm vào nền hoặc hụt một phần vật thể | Cạnh vật thể low-contrast với nền; trên hình phẳng: hai mảng màu gần tông nhau | Thêm điểm thuộc vật thể ở phần bị hụt + điểm nền ở phần bị tràn ngay tại keyframe; nếu cả loại nội dung đều lẹm, đó là tín hiệu cho cổng chất lượng chứ không phải lỗi thao tác — ghi số đo, leo biến thể một bậc rồi đo lại |
| **Mask đúng ở keyframe, càng xa càng lệch** | Lan truyền tích luỹ sai số theo khoảng cách từ khung prompt | Rút ngắn đoạn; hoặc chấm prompt thứ hai ở khung giữa đoạn ngay từ đầu (vòng hai của quy trình — ghi riêng trong manifest là đã có prompt bổ sung) |
| **Hết VRAM / chậm bất thường** | Đoạn quá dài hoặc quá nhiều vật thể; biến thể quá lớn so với GPU | Cắt đoạn ngắn hơn; bật tuỳ chọn dỡ trạng thái sang CPU của thư viện; hạ một bậc biến thể cho đoạn đơn giản |

## Kỷ luật ghi chép khi gặp lỗi

- Mọi lần xử lý (chấm thêm prompt ở khung nào, tách đoạn ở đâu, leo biến thể
  nào) ghi vào manifest/sổ vận hành của lô đó. Mask đã qua chấm bổ sung
  **không** được tính vào số đo "bám tự động" của cổng chất lượng — hai vòng
  ghi riêng, không trộn.
- Lỗi lặp lại trên cùng một loại nội dung (ví dụ mọi đoạn vẽ phẳng đều tràn
  cạnh) là dữ kiện cho quyết định tích hợp, không phải việc để lẳng lặng sửa
  tay cho qua: báo số đo lên, để cổng chất lượng phán.
