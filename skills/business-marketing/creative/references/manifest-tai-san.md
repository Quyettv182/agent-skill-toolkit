# Manifest tài sản, quy ước đặt tên, shot list và brief creator

Nạp file này khi sản xuất từ 3 tài sản trở lên, khi một đợt chạy dở dang cần chạy tiếp, hoặc khi có người khác (nhân viên/khách/creator) quay thay.

## Manifest — viết TRƯỚC khi sản xuất

Từ 3 tài sản trở lên, viết manifest vào thư mục chiến dịch **trước** khi sinh/quay món đầu tiên, và cập nhật theo từng tài sản. Đây là thứ làm một đợt sản xuất hỏng dở dang **chạy tiếp được thay vì làm lại**, và là nơi duy nhất ghi prompt, điểm QA và tầng chi phí — các thứ đó không nằm trong phần trình bày cho người dùng.

```markdown
# Manifest — <tên chiến dịch>
Ngày tạo: <ngày> · Hồ sơ thương hiệu: <đường dẫn file bối cảnh sản phẩm>
Style lock: <đường dẫn, nếu đã khoá>

| ID / ô test | File | Định dạng + hook | Đường | Vai trò / công cụ | Tỉ lệ | Tầng | QA | Trạng thái |
|---|---|---|---|---|---|---|---|---|
| MA-H2-B | MA-H2-B-9x16-v1.mp4 | Demo bằng tay + phụ đề giữa câu | Thật | quay điện thoại | 9:16 | 0 | 8 | xong |
| MA-H3-A | MA-H3-A-1x1-v1.png | Ảnh trích đánh giá + câu kết quả | Code (chữ lớp phủ) | sửa ảnh thật | 1:1 | 0 | – | cho |
| hero-still | hero-hop-qua-4x5-v1.png | Ảnh sản phẩm chủ đạo | AI sinh | sinh ảnh từ ảnh tham chiếu | 4:5 | 1 | 7 | xong |

Prompt / shot list của từng tài sản: ghi nguyên văn ngay dưới bảng, theo đúng ID.
Tổng theo tầng: Tầng 0: <n> · Tầng 1: <n> · Tầng 2: <n>
```

Trường bắt buộc mỗi tài sản: id hoặc mã ô, đường dẫn file, định dạng + mẫu mở đầu, đường sản xuất (Thật / AI sinh / Code), vai trò và công cụ đã thật sự dùng, prompt nguyên văn (với đường AI sinh) hoặc shot list (với đường Thật), tỉ lệ, **tầng chi phí** (0 / 1 / 2 — không ghi số tiền), điểm QA, trạng thái (`cho` / `dang-lam` / `xong` / `hong`). Tài sản tầng 2 ghi thêm điều kiện trả công và quyền dùng lại hình ảnh đã thoả thuận.

**Luật chạy tiếp:** khi vào lại một đợt dở dang, đọc manifest trước — bỏ qua `xong`, thử lại `hong` đúng một lần, làm tiếp `cho`. Prompt và ảnh nguồn ghi trong manifest là thứ làm tài sản sinh lại khớp với anh em của nó.

## Quy ước đặt tên file

```
Tài sản quảng cáo:  {mã ô}-{tỉ lệ}-v{N}.{đuôi}        MA-H2-B-9x16-v1.mp4
Thẻ carousel:       {mã ô}-the{k}-{tỉ lệ}-v{N}.{đuôi} MA-H1-C-the1-1x1-v1.png
Biến thể:           {mã ô}-{tỉ lệ}-var-{hook|format}-{n}-v{N}.{đuôi}
Tài sản ngoài ma trận: {loại}-{mô tả ngắn}-{tỉ lệ}-v{N}.{đuôi}   hero-hop-qua-16x9-v2.png
```

- Tên file tài sản quảng cáo = tên quảng cáo trên nền tảng = nội dung UTM. Nhờ vậy `performance-review` đối chiếu kết quả về đúng ô không cần bảng dịch.
- Mỗi lần lặp tăng `v{N}`; **không bao giờ ghi đè** bản trước (bản cũ là bằng chứng của vòng lặp).
- Cây thư mục theo chiến dịch: `ads/` chứa tài sản theo tên ô, `briefs/` chứa shot list và brief, `research/` chứa bản quét quảng cáo đối thủ, manifest nằm ở gốc thư mục chiến dịch.

## Mẫu shot list (đưa cho người quay)

```
Quảng cáo: MA-H2-B (UGC khách, góc tiện lợi) · 9:16, 4K 30fps, điện thoại,
           sáng cửa sổ, mic bật
1. Mở đầu A, nói vào camera: "<câu mẫu mở đầu 1>"            3–4 giây
2. Mở đầu B, nói vào camera: "<câu mẫu mở đầu 2>"            3–4 giây
3. Mở đầu C, sản phẩm trên tay đưa vào ống kính: "<câu 3>"   3–4 giây
4. Sản phẩm đang dùng, cận cảnh, chỉ tay                      3 lượt
5. Kết quả (chén cà phê / cái cống đã thông / màn hình xong)  2 lượt
6. Sản phẩm cạnh kết quả, tĩnh                                5 giây
7. Chào kết bằng lời của chính họ                             5 giây
Không: đọc kịch bản từng chữ, hiện hãng khác, hứa kết quả
```

Ba mở đầu quay riêng là bắt buộc: đó là nguyên liệu cho biến thể hook ở vòng lặp sau mà không tốn thêm buổi quay.

## Mẫu brief creator (một trang)

Brief gửi creator/KOC gồm đúng các mục sau, không thừa không thiếu:

1. **Sản phẩm và khách mục tiêu** — sản phẩm là gì, bán cho ai, một câu.
2. **Góc** — lý do mua dẫn đầu, một dòng, bằng lời của khách.
3. **Ba câu mở đầu phải quay** — trích từ `mau-mo-dau.md`, đã qua claim gate.
4. **Khoảnh khắc bắt buộc có** — sản phẩm vào khung trước giây thứ 2; lúc đang dùng; kết quả.
5. **Được nói / cấm nói** — danh sách khẳng định được phép (đã kiểm chứng) và khẳng định cấm (chưa có bằng chứng, về đối thủ, về kết quả sức khoẻ/tiền bạc).
6. **Khai báo** — nhãn hợp tác trả phí của nền tảng; nếu nhận sản phẩm/thẻ quà miễn phí thì nói rõ trong nội dung.
7. **Sản phẩm bàn giao** — file thô 9:16, đủ cả ba mở đầu, không gắn nhạc của nền tảng vào file thô.
8. **Quyền dùng lại** — doanh nghiệp được dùng lại footage ở đâu, trong bao lâu, có được cắt ghép và chạy quảng cáo trả phí không. Chưa thoả thuận mục này thì chưa quay.
