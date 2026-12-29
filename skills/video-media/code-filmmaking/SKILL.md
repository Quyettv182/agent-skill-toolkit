---
name: code-filmmaking
description: "Đạo diễn và sản xuất một phim ngắn làm hoàn toàn bằng code (Canvas/WebGL render từng frame, TTS, nhạc sample) theo một trong 66 phong cách của thư viện Lemo-Opuscar đã có sẵn trên máy, hoặc biến đổi/tạo phong cách riêng và lưu lại dùng lâu dài. Dùng khi người dùng muốn làm video, phim ngắn, animation, explainer hoặc promo theo một phong cách cụ thể (bảng phấn, blueprint, watercolor, ukiyo-e...), muốn chọn phong cách cho một chủ đề, hoặc muốn có phong cách riêng cho kênh của mình. Không dùng để cắt/ghép/sửa file video có sẵn của người dùng — việc đó thuộc skill ffmpeg-skill."
---

# Làm phim bằng code (thư viện style Lemo-Opuscar)

> **Credits:** Skill bọc (wrapper) tự viết quanh thư viện lemomo-ai/lemo-opuscar (code MIT; phim demo CC BY 4.0) · Tạo 2026-11-08


_Bản thích nghi mỏng cho Muse từ skill `lemo-opuscar` của LemoLab/Lemomo (MIT; file `LICENSE` gốc giữ kèm thư mục này). Skill này không chứa phương pháp làm phim — nó trỏ vào thư viện Lemo-Opuscar đã tải trên máy này và nạp đúng quy trình của thư viện, chỉ thay lớp vỏ dành riêng cho Claude Code bằng năng lực tương đương của Muse._

## Thư viện và trạng thái trên máy này

- Thư viện nằm cố định ở `được lưu kèm trong thư viện cá nhân — từ đây gọi là `$LIB`. Mọi lệnh `node core/...`, `sh tools/...` chạy từ thư mục gốc `$LIB`.
- Trạng thái đã kiểm chứng ngày 2026-11-08: tier công cụ lõi đã cài xong và chạy được (Node packages, Chrome Headless Shell của Playwright, venv Python lõi — setup báo `core ✓`); `core/render/still.mjs` đã render đúng một frame kiểm chứng. Tier **voice** (Kokoro TTS + Whisper kiểm giọng, ~0,55 GB) và **music** (numba cho pluck.py, ~140 MB) chưa cài — chỉ cài khi phim cần, xem mục Quy trình.
- WebGL trên máy này chạy bằng SwiftShader (phần mềm, không GPU): style 2D/Canvas không ảnh hưởng; style 3D/shader nặng (nhóm Materials & 3D) sẽ chậm — cân nhắc khi gợi ý style.
- Nếu thư viện bị di chuyển hoặc cần làm mới, chạy `sh $LIB/plugin/skills/lemo-opuscar/scripts/setup.sh` (nó tự nhận diện bản clone đang đứng, hoặc biến `LEMO_OPUSCAR_HOME`). Không cài lại khi setup đã báo core ✓.

## Font và tiếng Việt (đã rà soát + sửa 2026-11-18)

- **Whiteboard Explainer**: font nét-đơn EMS Tech gốc thiếu 102 glyph tiếng Việt (font nét-đơn không có fallback — thiếu là thành "?"). Đã có bản sửa dùng chung tại `được lưu kèm trong thư viện cá nhân (289 glyph, đủ hoa/thường + 5 dấu thanh + xếp chồng): mọi dự án whiteboard mới chép bản này vào `fonts/` của dự án và nạp nó, không vá glyph lẻ theo dự án nữa. Sinh lại bằng `assets/scripts/make_ems_vi_font.py`, kiểm độ phủ bằng `assets/scripts/check_font_coverage.py`; chi tiết + ảnh kiểm chứng trong `assets/README.md` và `assets/test/`.
- **Style khác**: trước khi viết chữ tiếng Việt vào bất kỳ style nào, kiểm tra font của style đó có tiếng Việt không (bảng rà soát trong `assets/README.md`): nhiều font outline thông dụng (Inter, Barlow, Archivo, Caveat, Patrick Hand...) có; nhóm font trình diễn/tay (Architects Daughter, VT323, Limelight, Sacramento, League Gothic...) thì không — phải thay font hoặc báo trước cho người dùng. Font phụ đề cháy của thư viện (Architects Daughter) không có tiếng Việt.

## Khi nào dùng, khi nào không

- Dùng khi người dùng muốn **tạo mới** một phim/video ngắn bằng code theo một phong cách: kể chuyện, explainer, promo, phim từ dữ liệu thật (vệ tinh, LiDAR, CAD, tư liệu scan), hoặc phim cắt từ tư liệu lưu trữ theo nhóm Edit & Documentary.
- Dùng khi người dùng muốn **chọn phong cách** cho một chủ đề, **biến đổi một style thư viện thành style riêng**, hoặc **tạo style riêng từ trang trắng** và lưu lại (luồng MY-STYLES).
- Dùng khi cảnh cần **minh hoạ 3D phong cách hoá bằng code** với kiểm soát hình học/vật lý chính xác, 0 credit — đọc `references/canh-3d-procedural-cpp.md` (tuyến C++ CPU procedural, shot 6–12 giây; không thay nhân vật dẫn chuyện lip-sync, không hợp sản xuất hàng loạt).
- Dùng khi phim có **nhạc nền và điểm cắt/hiệu ứng cần neo phách**, hoặc cần **từ vựng shot đơn lẻ có tham số** để phối cảnh: đọc `references/beat-sync-va-the-shot.md`, đo lưới phách bằng `scripts/beat_sync.py` (nghiệm thu bằng số trước khi storyboard, đo lại sau render), tra thẻ trong `references/chi-muc-the-shot-video-shotcraft.md`.
- Dùng khi cần **mổ một video tham chiếu** (video thắng, quảng cáo đối thủ, bản tin mẫu) thành gói phân tích có cấu trúc trước khi sản xuất: đọc `references/mo-video-tham-chieu-reverse-probe.md` — kỷ luật hai lớp probe đo xác định/agent phán, spec gói VIDEO.md 4 lớp + hàng đợi review, taxonomy phân loại cảnh; chỉ học cấu trúc, không tái dựng nguyên trạng video người khác.
- Không dùng để cắt, ghép, đổi khung, gắn phụ đề lên **file video có sẵn** của người dùng — đó là việc của skill `ffmpeg-skill`.

## Quy trình: theo AGENTS.md của thư viện, với 4 điểm thay thế cho Muse

Đọc `$LIB/AGENTS.md` và làm đúng theo nó (mục Start → Finding the style → Workflow → Where things go), cộng `DIRECTOR.md` cho đạo diễn và bàn giao, `TECHNIQUE.md` cho kỹ thuật, `MY-STYLES.md` khi làm style riêng. Chỉ khác bản gốc ở 4 điểm sau:

1. **Câu hỏi chọn có giới hạn** (câu hỏi ngôn ngữ, câu hỏi chọn đường vào, các câu hỏi khi tạo style riêng): bản gốc gọi công cụ `AskUserQuestion` của Claude Code — ở Muse dùng `muse.create_options` cho các lựa chọn đóng, mỗi câu một widget. Riêng **danh sách 66 style thì trình bày nguyên văn bằng văn bản thường** trong tin nhắn (đúng như AGENTS.md dặn: options đóng sẽ che mất phần lớn danh sách), kèm link gallery https://lemomo-ai.github.io/lemo-opuscar/.
2. **Thư mục dự án**: mặc định tạo ở `được lưu kèm trong thư viện cá nhân<ten>/` (tên gồm chữ thường, số, dấu gạch ngang; tránh `#` và `?` trong đường dẫn), trừ khi người dùng chỉ định nơi khác. Mọi chỗ guides ghi `films/<name>/` đều hiểu là thư mục này. `build.sh` của dự án phải có dòng `LIB=được lưu kèm trong thư viện cá nhân ở đầu; trang phim tham chiếu file thư viện bằng URL tuyệt đối (`/core/lib.js`, `/node_modules/three/...`), script dùng `$LIB/...`, không bao giờ dùng `../..`.
3. **Ngôn ngữ hội thoại**: nói với người dùng bằng tiếng Việt. Ngôn ngữ của phim (giọng đọc + phụ đề) chốt trong vòng hỏi duy nhất ở bước Brief, mặc định là ngôn ngữ người dùng đang viết.
4. **Style riêng của người dùng đứng trước thư viện**: nếu `~/lemo-my-styles/README.md` tồn tại thì đọc trước, style riêng được liệt kê đầu khi gợi ý — đúng luật Start của AGENTS.md, không cần thay đổi gì.

## Các bước chính (tóm tắt của Workflow trong AGENTS.md)

1. **Brief — hỏi đúng một vòng, một tin nhắn.** Sau khi style và chủ đề rõ, hỏi gộp: điều về chủ đề mà mình không tự quyết được (sự kiện, tên, logo, sản phẩm phải xuất hiện); người dùng có tư liệu riêng không (giọng ghi âm/giọng ưa thích, nhạc, ảnh, logo, font; với style từ tư liệu thật: dữ liệu/scan của họ); ngôn ngữ phim nếu chưa rõ; có muốn duyệt storyboard trước không (mặc định không); và tình trạng máy nếu setup báo thiếu. Câu nào yêu cầu ban đầu đã trả lời thì bỏ qua. Chờ trả lời, lấp các khoảng còn lại bằng mặc định hợp lý, tóm tắt brief vài dòng rồi bắt tay làm — không quay lại hỏi thêm.
   - Cần giọng đọc hoặc nhạc phối thì đây là lúc chạy `sh $LIB/plugin/skills/lemo-opuscar/scripts/setup.sh deps voice` / `deps music` để cài tier tương ứng trước khi sản xuất.
2. **Treatment.** Viết `TREATMENT.md` trong thư mục dự án (DIRECTOR.md §4 — ba cấu trúc ứng viên và lựa chọn của mình) **trước khi** mở demo của style. Ngoại lệ duy nhất: style Edit & Documentary thu thập tư liệu trước bằng các công cụ `demo/tools/` mà STYLE.md của nó nêu. Demo chỉ để học kỹ thuật (engine cọ, rig, shader, cách mix), không bao giờ lấy truyện, bố cục cảnh, đạo cụ hay timeline của demo.
3. **Look.** Render frame mẫu/model sheet bằng đúng code vẽ thật (`node core/render/still.mjs <du-an> <t> <n>`) và đối chiếu với `STYLE.md` (DIRECTOR.md §5).
4. **Storyboard — chỉ khi người dùng yêu cầu ở Brief.** Dừng và chờ duyệt. Không yêu cầu thì không dừng.
5. **Produce.** Giọng → kiểm ASR (TECHNIQUE.md §4) → nhạc (có thể song song) → animation → mix → render (`node core/render/video.mjs`, mux bằng `core/render/mux.sh`, loudnorm khoảng −14 LUFS). `STYLE.md` là bất biến: giữ toàn bộ invariants của style (hình, màu, chữ, chuyển động, ngữ pháp máy quay, bảng âm thanh, bẫy); mọi thứ thuộc về chủ đề của người dùng là phần mình đạo diễn.
   - Lời tiếng Việt có lẫn từ tiếng Anh, tên riêng, chữ viết tắt hoặc số: cho qua skill `vietnamese-pronunciation` trước khi vào Kokoro — phụ đề vẫn dùng chữ gốc, lớp đó lo cả việc gộp mốc về lời gốc.
   - Phim cần đồng bộ nét vẽ theo lời đọc ("nói tới đâu vẽ tới đó") hoặc phụ đề karaoke từng chữ: đọc `references/dong-bo-cue-word-karaoke.md` và áp cơ chế ở đó; lớp mốc từ sinh bằng công cụ sản xuất word-timing của nhà (faster-whisper base, MIT, offline — audio + kịch bản → JSON mốc từng chữ theo kỷ luật chữ-theo-kịch-bản), xem mục nguồn mốc từ trong reference.
6. **Self-check và bàn giao** theo DIRECTOR.md §11, gồm vòng review (contact sheet, strip 0,2 giây ở hành động chính, xem trọn tốc độ thật một lần có tiếng), đúng một vòng sửa, và đối chiếu phim của mình không thành bản sao của demo (ít nhất 4 trong 6 yếu tố phải khác: cấu trúc, mở đầu, cảnh chữ ký, đường máy quay, hình dạng bản nhạc, kết thúc). Bàn giao kèm bản hậu trường `<ten>-hau-truong.mp4` khi dự án có vật liệu quá trình (xem mục Đầu ra kép).

## Đầu ra kép: bản hậu trường quá trình (tiếp nhận 2026-12-04)

Mẹo tiếp nhận từ quy trình của @leaf_sanren (đánh giá đầy đủ ở `được lưu kèm trong thư viện cá nhân): một lần sản xuất cho ra **hai** nội dung — phim chính và một bản hậu trường quá trình đăng được ngay.

- Trong lúc sản xuất, giữ lại vật liệu quá trình vào thư mục con `hau-truong/` của dự án: frame look/model sheet, stills các mốc, contact sheet, bản render xám/khung dây nếu có khâu 3D, các bản nháp đã loại. Chúng vốn là phụ phẩm có sẵn — mẹo nằm ở chỗ không xoá chúng và có bước ghép lại.
- Khi bàn giao (bước 6), ghép bản hậu trường bằng ffmpeg: thứ tự **bản mẫu/ý tưởng → mô hình xám/khung dây → stills → phim thật**, tăng tốc bằng `setpts`, nhạc nền, loudnorm khoảng −14 LUFS, cùng tỉ lệ khung với phim chính (hoặc cắt dọc riêng cho mạng xã hội). Tên file `<ten>-hau-truong.mp4`, bàn giao kèm phim chính.
- Với dự án Flow/AI không qua skill này, vật liệu tương đương là ảnh tham chiếu, keyframe 3D, ảnh tĩnh đã chấm và các phiên bản clip — một quy trình lai Flow × 3D × Code cũng có bước tương đương này.
- **An toàn khi đăng:** bản hậu trường có thể lộ prompt, đường dẫn file, tên tài khoản hoặc logic sản phẩm tuyệt mật — phải xem lại trước khi đăng công khai, và không bao giờ tự đăng.

## Ranh giới và bản quyền

- Không sửa `core/` hay `styles/` trong thư viện cho phim của người dùng; cần kỹ thuật gì thì chép vào thư mục dự án. Không giết process mình không khởi động; không để process nền chạy dở khi kết thúc việc.
- Sản phẩm bàn giao trong thư mục dự án theo DIRECTOR.md §11: `<ten>.mp4` (24 fps trừ khi STYLE.md quy định khác, khoảng −14 LUFS) + `poster.jpg`; `<ten>.srt` khi phim có lời/thoại/phụ đề; `TREATMENT.md`; `CREDITS` liệt kê mọi asset bên thứ ba (sample library, nhạc, font, hình, engine giọng) kèm nguồn và license; và toàn bộ source kèm `build.sh` chạy một lệnh.
- Phim làm cho người dùng là **của người dùng**: không chèn credit hay watermark LemoLab (kiểm bằng grep như DIRECTOR.md §11 hướng dẫn). Ngược lại, **không tái dùng 6 track giọng trong các demo** bị loại khỏi CC BY (giọng Edge TTS trong Chalkboard, Circuit Board, Desktop Flythrough, Isometric Picture Book, Printed Long Take và Doubao TTS trong Broadcast News Package) — giọng cho phim của người dùng dùng Kokoro (mặc định) hoặc giọng người dùng có quyền dùng.
- Báo tiến độ và kết quả bằng tiếng Việt; khi một bước lỗi, đọc lỗi, sửa nguyên nhân rồi thử lại — chỉ quay về hỏi người dùng khi cần một quyết định hoặc thứ chỉ họ cung cấp được.

## Renderer nhanh tuỳ chọn: seek2mp4 (bổ sung 2026-12-21)

seek2mp4 (TongDucThanhNam/seek2mp4, Apache-2.0, **ghim bản 0.2.9** — không tự nâng bản) là renderer HTML animation → MP4 thay thế tuỳ chọn cho vòng chụp frame của thư viện. Nó gọi `window.seek(t)` từng frame trên đồng hồ ảo (virtual clock — frame N luôn đúng thời điểm N/fps, kết quả xác định), đưa frame thẳng tới encoder thay vì mã hoá/giải mã ảnh từng frame, cắt đoạn render song song bằng nhiều worker, và có motion blur thật bằng `--subframes N` (render N thời điểm trong một frame rồi trung bình, như màn trập máy quay). Trên máy không GPU nó dùng đường CPU portable (WASM SIMD + ffmpeg libx264). Vị trí cài đặt cụ thể trên máy của người dùng nằm trong personal overlay (biến `$SEEK2MP4` dưới đây trỏ tới thư mục cài đó).

**Khi nào dùng:** render frame-page dài hoặc nặng mà vòng chụp frame của thư viện là nút thắt; hoặc khi cảnh chuyển động nhanh cần motion blur (`--subframes 4`–`8`). Đo đối chứng trên trang Canvas 2D nhẹ 1280×720/24fps/13 giây: nhanh hơn renderer thư viện 1,57–1,64 lần, chất lượng frame tương đương (PSNR 47,7 dB, SSIM 0,994). **Giới hạn bằng chứng:** mới đo trên trang Canvas 2D nhẹ — trang DOM nặng/WebGL chưa đo, nên lần đầu dùng cho loại trang mới phải trích frame kiểm tra trước khi tin.

**Cách dùng:** trang phim giữ nguyên hợp đồng `window.DUR`/`window.READY`/`window.render(t)`; chỉ thêm shim một dòng vào bản trang đem render:

```html
<script>window.seek = function (t) { window.render(t); };</script>
```

Rồi render bằng CLI đã cài tại chỗ (không `npx -y`, không `skill --install`, không `setup --apply`):

```sh
node $SEEK2MP4/dist/cli.js render <trang.html> -o <out.mp4> \
  --width 1280 --height 720 --fps 24 --duration 13 \
  --workers 3 --crf 14
# cần motion blur: thêm --subframes 8
```

**Lưu ý dung lượng/CRF:** ở cùng CRF, file seek2mp4 to hơn đáng kể (đo được gấp 2,25 lần) do cắt segment tạo GOP ngắn. Dung lượng quan trọng thì nâng CRF (mặc định của nó là 16) hoặc re-encode một lượt bằng ffmpeg sau render; chất lượng thị giác ở cùng CRF là tương đương.

**Quy tắc đường lui (bắt buộc):** renderer của thư viện (`node core/render/video.mjs`) là đường mặc định và đường lui nguyên vẹn. seek2mp4 lỗi bất kỳ — không khởi động, render hỏng, frame sai — thì quay về renderer thư viện ngay, báo rõ lỗi; **không sửa mã nguồn seek2mp4**, không tự nâng bản, không chạy các lệnh cài đặt tự động của nó. Nâng bản mới phải qua rà soát lại như một lần tiếp nhận mới.

## Điểm agent hay đoán sai

- Bỏ qua TREATMENT.md mà render luôn — quy trình gốc bắt buộc treatment được duyệt trước khi làm demo.
- Dùng lại 6 track giọng demo của thư viện — chúng bị loại khỏi giấy phép CC BY, không được tái sử dụng.
- Không kiểm tra độ phủ ký tự tiếng Việt của font trong style — đã có font chỉ 187 glyph Latin khiến chữ Việt hiện thành "?".
- Mang việc cắt/ghép file có sẵn sang skill này — việc đó thuộc `ffmpeg-skill`; skill này chỉ tạo phim mới từ code.
- Tự chế cách đồng bộ hình theo lời đọc hoặc karaoke từng chữ — cơ chế của nhà nằm ở `references/dong-bo-cue-word-karaoke.md`; và quên lớp phát âm `vietnamese-pronunciation` khiến Kokoro đọc lẫn Anh–Việt dù lời toàn từ mượn.
- Vứt vật liệu quá trình rồi mới nhớ tới bản hậu trường — frame mẫu, render xám, contact sheet phải được giữ vào `hau-truong/` ngay trong lúc sản xuất; phim xong là không dựng lại được quá trình.
- Đăng bản hậu trường chưa rà soát — nguy cơ lộ prompt, đường dẫn, tài khoản hoặc logic sản phẩm tuyệt mật (xem mục Đầu ra kép).
- Coi seek2mp4 là renderer mặc định, tự nâng bản, hoặc sửa mã của nó khi lỗi — nó là renderer nhanh tuỳ chọn ghim bản; lỗi bất kỳ thì quay về renderer thư viện (xem mục Renderer nhanh tuỳ chọn).
- Tin phân loại cảnh/prompt suy ngược của probe mổ video như sự thật — probe chỉ đo xác định, phân loại và prompt là phán đoán phải qua hàng đợi review xem hình; và tái dựng nguyên trạng video đối thủ thay vì chỉ học cấu trúc (xem `references/mo-video-tham-chieu-reverse-probe.md`).
