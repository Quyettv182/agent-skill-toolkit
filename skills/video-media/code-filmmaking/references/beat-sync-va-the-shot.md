# Beat-sync + thẻ shot (tích hợp trực tiếp, không skill riêng)

> Phương pháp chắt lọc từ Vincentwei1021/video-shotcraft @ `94b13782` (Apache-2.0, `LICENSE-video-shotcraft` ở gốc skill), Cổng 1–3 đạt có điều kiện 2026-12-18, tuyến (a) được duyệt 2026-12-20: công cụ trực tiếp cho phần đo được + tài liệu mỏng/chỉ mục thẻ. Hồ sơ: hồ sơ intake video-shotcraft 2026-12-18. Không lấy: engine/template Remotion (quyết định riêng còn treo), publish/Upload-Post, phễu OpenLux, SFX mẫu cũ chưa truy vết, trình cào Freesound nguyên trạng.

## Công cụ: `scripts/beat_sync.py`

Nhà viết trên numpy/scipy + ffmpeg giải mã, không mạng, không code upstream.

```bash
python3 scripts/beat_sync.py analyze <nhac> --out <thu-muc>   # -> beat_data.json + grid_drift.json
python3 scripts/beat_sync.py beatf <beat_data.json> <so-phach> --fps 30
python3 scripts/beat_sync.py verify <file-da-render> <cuts.json>
```

Kiểm chứng 2026-12-20 trên track tổng hợp 122 BPM, t0 = 0,35 s, 64 phách: đo ra 122,002 BPM, t0 lệch 5,4 ms, khớp 64/64 phách, sai số trung bình 2,9 ms, trôi 0,04 ms — đạt cả 4 ngưỡng nghiệm thu. Verify 4 điểm cắt theo lưới: sai số 0,34–0,6 frame, đạt mức lý tưởng ≤1,5 frame.

## Kỷ luật phương pháp (phần phán đoán, giữ ở tài liệu mỏng này)

- **Nhạc đi trước**: chưa nghiệm thu lưới phách thì chưa thiết kế storyboard. Mốc thời gian giữ giây thập phân; đổi sang frame chỉ ở bước cuối bằng `beatf`.
- **Nghiệm thu lưới bằng số**: khớp ≥98%, sai số trung bình <10 ms, trôi toàn bài <5 ms, dư số ≤±15 ms. Công cụ in verdict ĐẠT/CHƯA ĐẠT; chưa đạt thì không neo điểm cắt theo lưới đó — kiểm tra mơ hồ nửa/gấp đôi nhịp bằng dữ liệu trống, nhạc phức tạp thì tách stem trống trước.
- **Bảng hit là bể ứng viên, không phải cò súng**: kick gần như mọi phách mà đập hình theo từng kick là "hình rung theo nhạc". Tối đa 2–3 cú đập toàn khung hình mỗi phim, cách nhau ≥16 phách; mặc định chỉ động lớp phần tử (thẻ/tiêu đề/số), máy quay không nhảy theo phách. Phân loại theo dải tần trong `beat_data.json`: kick 40–160 Hz → cú đập/slam; snare → thay cảnh/flash cut; hihat 6–14 kHz → mật độ vi chuyển động.
- **Timeline viết bằng số phách**: đổi bài nhạc chỉ sửa BPM + t0. Trọng âm thưa ghim vào transient thật trong bảng hit, không ghim điểm nội suy.
- **Đo lại sau render (bắt buộc)**: `verify` trích tiếng từ file đã render, đo lại lưới, bảng sai số từng điểm cắt — đạt ≤3 frame, lý tưởng ≤1,5 frame. Lệch hệ thống cùng hướng thì tra độ trễ track tiếng đầu ra (AAC priming ≈1,28 frame ở 48 kHz), sửa bằng hằng số bù riêng, không sửa ngược số đo gốc. 30 fps thì đừng tuyên bố chính xác dưới 5 ms.
- **Âm thanh làm sau khi hình khoá**; timeline đổi là ghim lại toàn bảng SFX. Chọn nhạc/SFX theo thể loại phim, cấm âm sắc gói game; foley ưu tiên hơn âm trang trí; câu kết cảnh chuẩn riser → impact → sparkle; căn âm–hình theo đỉnh sóng, bù cả độ trễ track lẫn độ trễ đỉnh từng file. Nguồn SFX ngoài phải có manifest + credits theo giấy phép từng file.

## Thẻ shot: `references/chi-muc-the-shot-video-shotcraft.md`

124 thẻ, 10 nhóm, chỉ mục mỏng (tên/nhóm/thời lượng/năng lượng/một câu gốc) kèm định tuyến vào flow nhà theo nhóm. Thẻ gốc tiếng Trung + demo để trong quarantine; dịch sâu từng thẻ khi dùng tới. Triển khai bằng pipeline nhà (Lemo frame page là hàm xác định theo t nên `beatF(n)` áp nguyên vẹn; ffmpeg neo điểm cắt theo giây thập phân; phim sản phẩm dùng thẻ opening/effects/outro cho mở–nhấn–kết, bản tin clip dùng data/ui-entrance cho thẻ thông tin). Luật kèm theo: thông tin chốt xong phải "thở", logo giữ đủ 1 giây; cảm giác tốc độ từ gia tốc; một kỹ thuật chỉ làm nhân vật chính một lần mỗi phim, cảnh trùng thì xoá.
