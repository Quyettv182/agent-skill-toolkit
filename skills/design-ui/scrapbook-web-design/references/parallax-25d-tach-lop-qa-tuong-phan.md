# Trang kể chuyện parallax 2.5D: tách lớp RGBA + QA tương phản pixel

> **Ghi công:** Phương pháp chắt lọc viết lại bằng lời nhà từ skill `nano-banana-parallax` của google-gemini/demolab (Apache-2.0, commit `19edd061`, qua 3 cổng 2026-12-27). Giấy phép tại `LICENSE-demolab` ở gốc skill. Không chép script upstream vào skill nhà; script gốc nằm trong quarantine, muốn dùng phải duyệt thử cô lập riêng.

## Khi nào dùng

Trang landing/kể chuyện cuộn trang cần chiều sâu 2.5D thật (lớp tiền cảnh trượt qua tiêu đề, chuyển cảnh xuyên qua khung cửa/vòm) thay vì hiệu ứng phẳng. Không dùng cho trang bán hàng thường — ở đó tốc độ tải và luồng mua thắng hiệu ứng.

## Kỷ luật cốt lõi

1. **Lên kế hoạch cả khung hình trước khi sinh ảnh.** Mỗi cảnh là một khung 16:9 thống nhất gồm ba mặt phẳng sâu: `z-scene` (nền + điểm nhìn chính), `z-mid` (vật thể trung cảnh neo đáy/cạnh), `z-near` (khung tiền cảnh sát ống kính, trượt nhanh gấp 2–3 lần nền). Chừa sẵn "túi chữ" — vùng calm ít chi tiết đủ cao cho tiêu đề **và dòng chữ cuối cùng** trên màn 16:9 thấp (1366×768), không chỉ dòng đầu.
2. **Tiêu đề bìa kẹp giữa các lớp (Z-sandwich).** Chữ lớn nằm giữa `z-scene` và lớp tiền cảnh, để tiền cảnh che một phần chân chữ — chiều sâu đọc được ngay khung đầu. Chrome điều hướng ẩn ở đầu trang, chỉ hiện neo góc tối thiểu khi bắt đầu cuộn.
3. **Sinh lớp nền trước, kiểm hai cổng rồi mới sinh tiền cảnh:** đường nhìn chính có thoáng không, vùng dành cho `z-mid`/`z-near` có bị vật thể nền chiếm không; dải dọc nơi dòng chữ cuối sẽ nằm có bị đường chân trời tối/rậm chen vào không. Sai thì sinh lại nền, đừng cố cứu bằng tiền cảnh.
4. **Tiền cảnh phải khớp nền về góc máy, tỉ lệ vật lý và tiếp xúc bề mặt** — tránh vật cắt dán nhìn từ trên xuống đặt trên phòng ngang tầm mắt, bàn không chân lơ lửng. Dùng ảnh nền làm tham chiếu khi sinh lớp tiền cảnh.
5. **Làm sạch lớp RGBA trước khi dùng:** khử đốm alpha, chống ám màu viền (bleed) bằng cách ép màu vùng trong suốt về màu nền đích, xuất WebP. Đo biên alpha sau làm sạch: lớp tiền cảnh phải neo vào ít nhất một cạnh khung; lớp "đảo nổi" không neo cạnh nào là dấu hiệu cắt sai. Lật ngang chỉ khi hướng sáng vẫn khớp; cửa/vòm đối xứng thì tách hai nửa riêng.
6. **QA tương phản theo pixel, không theo cảm tính:** đo tỉ lệ tương phản WCAG của chính vùng nền nằm sau hộp chữ (trung vị, phân vị 15, ô con tệ nhất, dải dòng cuối) — ngưỡng 4.5:1 chữ thường, 3:1 chữ lớn. Nền bận/rậm (độ lệch sáng cao) thì đổi vị trí chữ hoặc làm mờ nền, không hạ ngưỡng.
7. **Sân khấu cố định + overscan chung:** một container 16:9 phủ kín, phóng dư 6–10% để parallax không lộ mép; mọi biến đổi là hàm thuần của tiến độ cuộn `p` (cuộn ngược phải chạy ngược đúng); tắt parallax theo con trỏ khi `prefers-reduced-motion` hoặc cảm ứng; chỉ giữ tối đa khoảng 6 texture lớn đang hoạt động, ẩn lớp đã bị che 100%.

## Ràng buộc tuyến ảnh của nhà

- Phương pháp gốc dựa vào transparency gốc của Nano Banana 3 qua Gemini API. Tuyến API đó hiện không dùng trong nhà; sinh ảnh qua Flow thì **không có transparency gốc** — lớp tiền cảnh phải tách nền bằng công cụ khác và đo lại chất lượng viền alpha trước khi tin. Đừng hứa chất lượng như bản gốc khi chưa đo trên ảnh Flow thật.
- Ảnh sản phẩm thật vẫn theo luật ảnh thật: parallax minh hoạ ý tưởng được, thay ảnh sản phẩm bán hàng thì không.
- Script gốc (`layer_pipeline.mjs`, `qa_capture.mjs`) đã rà tĩnh sạch có điều kiện và thử cô lập phần không cần key đạt (clean-rgba/inspect-alpha/check-contrast trên ảnh tự tạo, 2026-12-27), nhưng chưa đưa vào sản xuất nhà; cần dùng thì xin duyệt riêng, ghim hash, chạy trong thư mục cách ly.

## Điểm hay đoán sai

- Sinh tiền cảnh trước nền, hoặc sinh cả ba lớp cùng lúc — mất cổng kiểm đường nhìn và túi chữ.
- Chỉ kiểm tương phản ở dòng tiêu đề, quên dòng chữ cuối rơi vào vùng nền tối.
- Tin nhãn "4K" của ảnh sinh ra mà không đo biên alpha và độ ám viền sau tách lớp.
