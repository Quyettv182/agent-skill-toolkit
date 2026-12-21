# Cảnh minh hoạ 3D procedural bằng code C++ (tuyến cpp-3d-styles)

> **Nguồn kỷ luật:** chắt lọc 2026-12-15 từ petergpt/cpp-3d-styles (MIT, © 2026 petergpt and contributors — xem `LICENSE-cpp-3d-styles` ở gốc skill), sau Cổng 2+3 sạch có điều kiện và render thử cô lập đo số thật. Hồ sơ: `được lưu kèm trong thư viện cá nhân Nội dung dưới đây viết lại bằng lời nhà; không chép source/recipe upstream vào thư viện.

## Tuyến này là gì

Một xưởng cảnh minh hoạ 3D phong cách hoá mà **mọi thứ đều là code**: renderer phần mềm C++20 chạy trên CPU, không GPU, không OpenGL/raylib, không file model, không mesh, không texture asset. Hình học, ánh sáng, bề mặt, chuyển động — kể cả chi tiết như vết xước hay giọt nước bám theo vật — đều sinh bằng thuật toán (procedural) trong một chương trình C++ duy nhất, xuất frame thô (PPM hoặc raw RGB24) ra stdout rồi ghép MP4 bằng FFmpeg. Đổi một nhịp chuyển động thì sửa đúng đoạn code đó; phần còn lại của shot giữ nguyên từng frame.

Upstream có thư viện 630 "style" (mỗi style: phim 6 giây + recipe mô tả look + mã C++ sinh ra nó). Nhà **không** mang thư viện đó về: khi cần tra một look cụ thể, đọc recipe/source tại bản cách ly `được lưu kèm trong thư viện cá nhân (library + recipes; stills/media đã loại khi tải). Style trong library đều thuần C++20, build được trên Linux; một số shot phim dài của upstream dùng macOS frameworks (CoreText/CoreGraphics dựng chữ) — các shot đó không build trên Linux, để ngoài phạm vi.

## Khi nào chọn tuyến này, khi nào không

**Chọn khi** cảnh cần một hoặc nhiều điều sau, và ngân sách thời gian máy cho phép:

- Kiểm soát hình học/vật lý chính xác: cơ cấu máy, quỹ đạo, va chạm, ánh sáng qua vật liệu — chỗ Flow/Veo hay méo vật, méo chữ, sai tỉ lệ.
- Lặp lại được từng frame: cùng code cho cùng phim; sửa một chi tiết không làm cảnh còn lại trôi đi như sinh lại bằng AI.
- 0 credit, không API key: chi phí duy nhất là thời gian máy.
- Cảnh minh hoạ điểm nhấn 6–12 giây cho kênh khám phá/clip desk: hiện tượng, vật thể, chất liệu, phố mưa, máy móc — đoạn "wow" ngắn, không phải xương sống cả tập.

**Không chọn khi:**

- Sản xuất hàng loạt hoặc tập hằng ngày: chi phí mỗi shot là viết/sửa code kiểu dựng phim cộng thời gian render, không phải dây chuyền template.
- Nhân vật dẫn chuyện lip-sync theo thoại: tuyến này không có lip-sync từ audio, không có timeline biểu cảm để lái theo kịch bản, không xuất nền trong suốt sẵn — vai đó thuộc nhân vật 2.5D (langcore-live2d-studio) hoặc tuyến nhân vật riêng.
- Quay sản phẩm thật: phim sản phẩm thuộc quy trình lai Flow × 3D × Code của nhà; tuyến này chỉ hợp đoạn chuyển cảnh, chữ động, chất liệu trừu tượng.
- Cần chữ tiếng Việt dựng trong cảnh 3D: kiểm tra font/dựng chữ trước — đường dựng chữ của upstream thiên macOS; trên Linux phải tự lo glyph, và font thiếu dấu là lỗi im lặng.

## Kỷ luật recipe: mô tả look trước khi viết code

Bài học đắt nhất của upstream không nằm ở renderer mà ở thứ tự làm việc. Áp cho mọi shot procedural của nhà:

1. **Viết recipe trước code.** Một đoạn ngắn chốt look: chất liệu chính, bảng màu, nguồn sáng và hướng sáng, ngữ pháp máy quay (góc, chuyển động, tiêu cự cảm giác), nhịp chuyển động theo giây, âm thanh đi kèm. Recipe là hợp đồng; code chỉ thực thi nó. Đổi look thì sửa recipe trước, rồi mới sửa code.
2. **Chọn look từ thư viện trước khi tự chế.** Tra recipe trong quarantine theo chất liệu/cảm xúc cần; thích nghi code của style gần nhất vào câu chuyện mới thay vì viết renderer từ trang trắng. Chỉ tự chế khi không style nào gần.
3. **Test khoảnh khắc khó nhất trước.** Xác định frame/nhịp khó nhất trong chuyển động (va chạm, đổi sáng, vật che nhau, chữ xuất hiện) và render thử đúng khoảnh khắc đó ở độ phân giải thật trước khi render trọn shot. Shot hỏng thường hỏng ở một nhịp; tìm nó bằng một frame rẻ hơn tìm bằng 144 frame.
4. **Review độc lập trước khi giao.** Upstream đòi reviewer ngoài (GPT + Video Tool) — nhà thay bằng kỷ luật review sẵn có: contact sheet, xem trọn tốc độ thật, đối chiếu recipe từng dòng. Người viết code render không tự chấm look của mình là đạt.
5. **Giao kèm source sửa được.** Đầu ra là MP4 + mã C++ + recipe; shot sau sửa từ source đó, không render lại từ trí nhớ.

## Cấu trúc shot và mốc chi phí đo thật

- Đơn vị sản xuất là **shot 6–12 giây** (upstream chuẩn hoá 6 giây, 24 fps). Cảnh dài hơn thì ghép nhiều shot, mỗi shot một recipe và một lần test khoảnh khắc khó.
- Mốc đo trên VM nhà (1,5 CPU, g++ 13.3, FFmpeg 8.1, 1280×720, 144 frame/6 giây, render thử 2026-12-15): style tàu art-deco trọn clip **~6,8 phút máy** (2,99 s/frame), style men ướt **~13,6 phút** (4,32 s/frame); biên dịch 2,6–10,4 s; RAM đỉnh dưới 260 MiB. Ước lượng nhanh: **7–14 phút máy cho mỗi 6 giây ở 720p** trên cấu hình này; máy nhiều lõi nhanh hơn gần tuyến tính vì renderer đa luồng. Độ phân giải gấp đôi thì thời gian gấp khoảng bốn — chốt độ phân giải trong recipe, đừng render thừa rồi thu nhỏ.
- So sánh chi phí: Flow/Veo tốn ~10 credit cho clip 8 giây và sinh nhanh nhưng kiểm soát hình học yếu; tuyến này tốn 0 credit và đổi thời gian máy lấy kiểm soát tuyệt đối. Hoạt hình 2D bằng code trong skill này rẻ và nhanh hơn nhiều — chỉ leo lên tầng 3D procedural khi cảnh thật sự cần chiều sâu/chất liệu/ánh sáng mà 2D không gánh được.

## Đường render chuẩn trên Linux

1. Biên dịch một file C++20 duy nhất: `g++ -std=c++20 -O3 -pthread main.cpp -o render` (upstream dùng clang++, g++ thay thế đã kiểm chứng sạch).
2. Chạy renderer xuất frame thô ra stdout, ống thẳng vào FFmpeg ghép MP4 (libx264). Lưu ý hai định dạng frame của upstream: style library xuất **raw RGB24 không header** — phải cấp `-f rawvideo -pix_fmt rgb24 -s <W>x<H> -r 24` cho FFmpeg; ví dụ wet-enamel xuất **PPM có header** — FFmpeg tự nhận. Nhầm định dạng là hỏng màu/hỏng hình mà không báo lỗi rõ.
3. Kiểm chứng đầu ra bằng số, không tin log: đúng số frame, đúng độ dài giây, trích 1–2 khung hình xem trực quan trước khi giao.
4. Render dài chạy nền có ghi tiến độ; không để process nền chạy dở khi kết thúc việc. Một lượt render 14 phút bị cắt giữa chừng là mất trắng — chia shot ngắn cũng là để giới hạn thiệt hại này.

## Điểm agent hay đoán sai ở tuyến này

- Coi 630 style là thư viện sản xuất có sẵn — đó là thư viện look để học và thích nghi; mỗi shot vẫn là viết/sửa code và trả thời gian render.
- Render trọn shot rồi mới phát hiện nhịp khó hỏng — test khoảnh khắc khó nhất bằng một frame trước.
- Ước lượng thời gian theo cảm giác "code chạy nhanh" — mốc thật là 7–14 phút máy/6 giây 720p trên VM 1,5 CPU; báo thời gian cho người dùng theo mốc này.
- Mang shot phim dùng macOS frameworks sang Linux rồi gỡ lỗi build — kiểm tra style thuộc library (thuần C++20) hay thuộc films (có thể dính CoreText) trước khi hứa chạy được.
- Dùng tuyến này thay nhân vật dẫn chuyện — không lip-sync, không timeline biểu cảm, không alpha sẵn; đó là bài toán khác.
