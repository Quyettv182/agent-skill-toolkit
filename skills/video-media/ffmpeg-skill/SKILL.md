---
name: "ffmpeg-skill"
description: "Cắt, ghép, đổi khung hình (9:16, 16:9), gắn phụ đề, cân loudness và xuất bản video/audio bằng bộ script FFmpeg cục bộ đi kèm skill, theo quy trình kỷ luật: probe trước khi dựng, ưu tiên không nén lại, dựng thử bằng dry-run, kiểm đầu ra bằng số đo thật và nhìn frame trước khi báo xong. Dùng khi người dùng muốn sửa/ghép/xuất một file video hoặc audio, hoặc lắp ráp pipeline video (ví dụ ghép clip Flow với tiếng TTS thành video hoàn chỉnh)."
---
# Dựng video và audio bằng FFmpeg

> **Credits:** Thích nghi từ `ffmpeg-skill` của kajisho5 (MIT) trong kho VAS, mang theo nguyên bộ 42 script

_Thích nghi cho Muse từ skill `ffmpeg-skill` của kajisho5 (MIT) trong kho VAS `được lưu kèm trong thư viện cá nhân Toàn bộ script, references, templates và examples của bản gốc được giữ trong chính thư mục skill này (`scripts/`, `references/`, `templates/`, `examples/`, file `LICENSE`). Trên máy này ffmpeg/ffprobe 8.1.2 đã có sẵn ở `/usr/bin`. Mọi lệnh script dưới đây chạy từ thư mục skill: `được lưu kèm trong thư viện cá nhân

## Khi nào dùng (When to Use)

- Người dùng muốn cắt, ghép, đổi khung hình (9:16, 16:9), gắn phụ đề, cân loudness hoặc xuất bản một file video/audio bằng FFmpeg.
- Người dùng lắp ráp một pipeline video (ví dụ ghép các clip thành bản hoàn chỉnh) và cần kỷ luật: probe trước khi dựng, ưu tiên không nén lại, dry-run trước, kiểm đầu ra bằng số đo thật và nhìn frame.


## Bối cảnh dùng chính

- Lắp ráp video theo hướng audio-first trong gói `được lưu kèm trong thư viện cá nhân tiếng TTS làm xương sống thời lượng, clip hình (Google Flow/Veo) ghép theo, ffmpeg đảm nhiệm cắt/ghép/phụ đề/loudness và QA độc lập ở local. Skill này là tầng dựng, không quyết định nội dung.
- Cũng dùng cho mọi việc sửa video/audio lẻ: cắt đoạn, ghép clip, đổi sang 9:16 cho TikTok/Reels/Shorts, gắn phụ đề, chuẩn hoá âm lượng.

## Quy trình (đúng thứ tự)

0. **Môi trường — chỉ khi có lỗi.** Không bắt đầu việc bằng `doctor`. Máy hỏng sẽ tự lộ qua lỗi `kind: missing_tool` hoặc lỗi ffmpeg nêu tên filter/encoder. Chỉ khi gặp lỗi như vậy, hoặc khi được hỏi máy làm được gì, mới chạy `python3 scripts/_contract.py doctor` và đọc `ok`/`usable` để báo thiếu năng lực nào.
1. **Probe trước khi lên kế hoạch.** Chạy `scripts/probe.py` trên mỗi input sẽ dựng theo — thời lượng, fps, độ phân giải, codec, kênh tiếng, cờ `variable_frame_rate_suspected` — và bất cứ khi nào người dùng hỏi về một file. Không cần probe riêng trước mỗi lần sửa: output `--json` của mỗi script ghi đã kèm probe của đầu ra. Lên kế hoạch từ số thật, không giả định.
2. **Ưu tiên không nén lại (lossless).** Yêu cầu nào đạt được mà không cần re-encode (cắt thẳng tại keyframe, remux, chỉ sửa audio) thì không re-encode. `cut.py` và `loudness.py` mặc định stream-copy video; chỉ dùng `--accurate` của `cut.py` khi cần cắt chính xác từng frame.
3. **Dựng thử bằng `--dry-run --json` rồi mới chạy thật.** Tin số trong `--json`, không tin dòng tóm tắt của dry-run (một kích thước ở đó có thể là placeholder). Dùng trước các lần encode dài và để báo số liệu. Không bao giờ trỏ `-o` vào file mình không tạo trong job này, trừ khi người dùng yêu cầu thay thế nó — chỉ khi đó mới thêm `--overwrite`.
4. **Nối chuỗi theo thứ tự hợp lý.** Yêu cầu "xuất bản" thuần tuý không kèm sửa gì khác thì chạy một template: `render.py --template NAME INPUT`, không tự lắp chuỗi tay. Ngoài ra thứ tự là: màu (HDR→SDR / LUT) → cắt → ghép → im lặng → vừa khung → phụ đề/overlay → đồng bộ → audio → loudness → xuất bản. Đổi khung trước phụ đề, để chữ được cỡ theo khung cuối. Re-encode càng ít lần càng tốt: file trung gian ở CRF 18, `export.py` chạy cuối. **Từ 3 bước trở lên: dùng `render.py` với một project.json.**
5. **Kiểm sản phẩm theo nền đích.** Trước khi báo cáo, chạy `scripts/check.py OUTPUT --platform X` cho đích đã nêu (chạy template đã tự kiểm). Hàng định dạng (codec, pixel format, kích thước, true peak, thẻ màu, VFR) thì an toàn để tự sửa. Hàng phán đoán làm thay đổi nội dung: thời lượng (cắt là mất chất liệu), tỉ lệ khung (crop là mất mép), fps (rớt chuyển động), loudness (không được khuếch đại tiếng nền) — chỉ sửa khi yêu cầu đã hàm ý đáp án, còn không thì nêu lựa chọn và cái giá của nó. Nhắc tới các WARN; không đuổi theo chúng.
6. **Xác minh đầu ra bằng số.** Khẳng định thời lượng, độ phân giải, fps và audio khớp yêu cầu, lấy từ `--json`/`--json-brief` của script ghi hoặc từ `probe.py`, và báo đúng những con số đó ("final.mp4: 59.98 s, 1080x1920, 30 fps, AAC stereo"). Một bước chỉ xong khi script thoát 0 và đầu ra probe đúng như kỳ vọng: thoát khác 0, file thiếu/rỗng, hoặc probe mâu thuẫn yêu cầu đều là thất bại phải báo kèm thông điệp lỗi của script.
7. **Giữ nguyên bản gốc của người dùng.** Không bao giờ ghi đè file nguồn; ghi file mới cạnh input hoặc nơi được chỉ định. Đường ra đã tồn tại sẽ bị từ chối (`kind: input`); `--overwrite` là cách duy nhất để nói "đúng, thay thế đi".
8. **Nhìn hình thật.** Bất cứ khi nào hình thay đổi (phụ đề, overlay, đồ hoạ, crop/pad, resize, màu, chuyển cảnh, `join.py` co clip về khung của clip đầu, `color.py --to-sdr`) phải chạy `scripts/look.py OUTPUT --tiles 3x2` (hoặc `--at T` cho một frame) và xem PNG đó bằng mắt (4x3 cho bố cục toàn clip). Chưa xong cho tới khi dòng `Look:` nêu đúng PNG đó — probe không thấy được phụ đề đè lên mặt người. Audio thuần: `Look: not needed`. Cách phân loại khi nhìn:
   - **Máy móc (việc của skill này, tự kiểm và báo)**: chữ/logo được chỉ định có nằm đúng vị trí chỉ định không, phụ đề có hiện đúng timestamp không, kích thước có chẵn không. Letterbox từ `fit.py --fit pad` là kết quả *đúng* của chế độ đó, không bao giờ báo là lỗi.
   - **Phán đoán (báo lại, không tự cho đạt/trượt)**: chủ thể hay mặt có bị cắt không, chữ có đè lên mặt không, màu có bệt không, chuyển cảnh có đáp đúng không. Những điều này cần quyết "chủ thể là gì" — nêu điều mình thấy trong một dòng, quyền quyết thuộc về người gọi.

## Trước khi chạy: hỏi gì, giả định gì

Chỉ hỏi ngắn khi đáp án làm thay đổi đầu ra một cách thực chất và yêu cầu chưa hàm ý nó. Khi nhiều thứ cùng mở (một câu mơ hồ kiểu "làm cho mạng xã hội" để mở cả đích, tỉ lệ, độ dài, phụ đề), đừng hỏi từng câu mỗi lượt: đề xuất một gói kèm mặc định của mình để người dùng sửa bất kỳ phần nào ("Reels: 9:16 có đệm, 60 s, -14 LUFS, không phụ đề — OK?"). Một câu hỏi, một câu trả lời, rồi chạy. Không bao giờ hỏi điều `probe.py` trả lời được.

- **Đích đến** quyết định tỉ lệ khung, giới hạn độ dài, loudness và codec; "cho Reels" trả lời cả bốn và gọi tên một template. Không có đích và chỉ cắt/gắn phụ đề thuần: giữ định dạng nguồn và nói rõ vậy. Người dùng nói "xuất", "đăng" hay "bàn giao" thì hỏi đích ở đâu.
- **Thời lượng** ("làm thành 60 s") mà không nêu cách: tăng tốc nếu thay đổi ≤1.5×, cắt bớt nếu hơn, và nói rõ đã chọn cách nào. Hỏi khi nội dung là lời nói (cắt là mất chữ) và thay đổi lớn.
- **Phụ đề** mà không có nguồn chữ: dùng `--transcribe` nếu máy có engine cục bộ, không thì xin file chữ hoặc file đã bấm giờ; **không bao giờ bịa lời thoại**.
- **Font và thương hiệu**: người dùng nhắc thương hiệu, màu, "font của mình" thì hỏi xin hoặc tạo `brand.json` một lần, dùng lại các lần sau.
- **Chữ CJK / phi Latin**: để công cụ tự chọn font theo hệ chữ (`--font` sẽ tắt việc đó); thêm `--lang ja|ko` cho văn bản chỉ có chữ Hán. `doctor --json` phần `.fonts.scripts` cho biết máy render được gì. Chữ "đậu phụ" (tofu) là một job thất bại.
- **Vị trí crop** cho `--fit crop`: mặc định giữa, nhưng khi yêu cầu hoặc nguồn nêu chủ thể lệch tâm ("giữ sản phẩm bên phải", người rõ ràng lệch trong contact sheet) thì dùng `--crop-x`/`--crop-y` (0 = trái/trên, 1 = phải/dưới) thay vì đoán giữa, hoặc hỏi giữ mép nào.
- Mọi thứ còn lại (kiểu chuyển cảnh, phong cách phụ đề): chọn mặc định thông dụng, nói rõ đã chọn gì, gợi ý phương án thay thế trong một dòng.

## Skill này quyết và không quyết

Skill này cắt, ghép, đo, đồng bộ, xuất bản và kiểm file — nó **thực thi** một bản dựng, không **quyết định** bản dựng. Thuộc về người dùng/agent gọi:

- Cắt ở đâu là đúng, sản phẩm có duyệt được không — skill đo và báo (PASS/WARN/FAIL của `check.py`, lỗi thời lượng của `cut.py`); người dùng quyết có ship hay không.
- Điều gì làm một highlight thú vị — `scenes.py --highlights` xếp hạng bằng đại lượng đo được (năng lượng audio, thời lượng): đó là ứng viên, không phải phán quyết.
- Bố cục thumbnail/cover — quyết định thiết kế, không phải đo lường.
- Hiểu video *nói về* cái gì — ngoài contact sheet của `look.py` cho mắt agent gọi, skill không có thị giác diễn giải.
- Chữ trong phụ đề — cue được ghi nguyên văn như đã viết. Dài quá khung thì cỡ nhỏ hơn, `--max-lines`, hoặc người dùng tự sửa chữ; **không bao giờ viết lại, rút gọn hay diễn lại phụ đề**, kể cả khi được yêu cầu "làm cho vừa" — nói rõ điều đó và đề xuất `--max-lines 1` ở cỡ nhỏ hơn.

Đường ranh: cùng input + cùng tham số tường minh luôn cho cùng đầu ra kiểm chứng được thì thuộc về skill này; mọi thứ phụ thuộc gu, hiểu nội dung, hay đẹp/xấu thì thuộc về người ra phán đoán đó.

Nếu một yêu cầu cần tính năng FFmpeg mà không script nào trong 42 script phơi ra, nói rõ điều đó và nêu lựa chọn có sẵn gần nhất — không đoán lệnh `ffmpeg`/`ffprobe` thô ngoài `scripts/*.py`. Làm vậy vòng qua mọi bảo đảm của skill này nên không bao giờ là đường lui.

## File audio thuần

Audio là input hạng nhất: `probe`, `cut`, `silence`, `loudness`, `audio`, `sync`, `check --platform podcast`, `render --template podcast` nhận WAV, FLAC, MP3, M4A/AAC, OGG, Opus; đuôi file đầu ra chọn định dạng. Script cần hình (`fit`, `caption`, `overlay`, `graphics`, `color`, `export`, `scenes`, `look`) sẽ từ chối audio với "input has no video stream" — đừng ép bọc video vào. Công thức: xem `references/gotchas.md#audio-only-files`.

## Định dạng báo cáo

Trả lời bằng ngôn ngữ của yêu cầu; nhãn (`Done:`, `Steps:`, `Check:`, `Look:`, `Notes:`) giữ tiếng Anh, phần còn lại bằng ngôn ngữ của người dùng. Không chệch định dạng vì việc ngắn hay thất bại — kể cả một dòng "file không tồn tại" cũng theo khuôn này.

Mọi job kết thúc bằng khuôn sau (số liệu lấy từ `--json` hoặc `probe.py`/`check.py`, không lấy từ trí nhớ):

```
Done: final.mp4 — 59.98 s, 1080x1920, 30 fps, H.264, AAC stereo, -14.1 LUFS
Steps: cut 0:12-1:12 (lossless) -> fit 9:16 crop -> captions (pop, karaoke) -> loudness -14 -> export reels
Check: reels — all 12 checks pass (verified: true)
Look: final_sheet.png (captions inside the safe area, logo top-right)
Notes: source was VFR, conformed to 30 fps; audio was mono, made stereo
```

Giữ đúng năm dòng đó cộng thêm điều người dùng buộc phải quyết. Không báo thành công khi chưa probe đầu ra; không mô tả một lần sửa mình không hề chạy.

Khi một bước thất bại, thay `Done:` bằng `Failed:` và giữ phần còn lại trung thực:

```
Failed: color.py --lut grade.cube exited 1 — ffmpeg: "Unable to parse LUT file" (the .cube is not a valid LUT)
Steps: probe -> color (failed); nothing written
Check: nothing to verify
Look: not needed
Notes: send a valid .cube, or say if you want the clip left as is
```

Kết quả một phần vẫn là `Done:` với phần thiếu ghi ở `Notes:`; một lần từ chối mà vẫn giao được gì đó là `Failed:` — không có nhãn thứ ba kiểu "Done (partially):". `--json` của một thất bại có `status: failed` kèm `error.kind` và `error.message`; trích đúng message, không diễn lại.

## Những điều trông đúng mà sai

Mỗi mục một dòng; mở đúng mục trong `references/gotchas.md` khi job chạm khu vực đó.

- Video HDR (iPhone, HDR10) re-encode qua đường SDR sẽ bệt; script giữ HDR. `hdr: true` là tín hiệu PQ/HLG/DV thật, `bt2020_or_hdr: true` còn gồm BT.2020 SDR.
- Footage log (S-Log/V-Log/C-Log) bị gắn nhãn SDR và trông xám: `probe.py --analyze`, rồi `color.py --lut` trước.
- Cắt bằng `-c copy` có thể bắt đầu ở frame sai/đóng băng; `cut.py` re-encode vượt qua điểm snap 0.5 s — tôn trọng nó; `--edit-list` giấu phần pre-roll của .mp4.
- Clip VFR (điện thoại/màn hình): re-encode về CFR; `cut.py` re-encode khi `--vfr-guard sampled` đo thấy VFR; tỉ lệ lạ thì `fit.py --fps`.
- `confidence` của sync/multicam dưới 0.3 (hoặc offset khổng lồ) là đáng ngờ — kiểm mọi camera; các script này căn theo audio, không bao giờ là lip sync.
- Audio đã "normalised" vẫn có thể clip (kiểm true peak); tiếng nền ở -40 LUFS trở xuống không bao giờ được nâng lên mục tiêu tiếng nói.
- Phụ đề ghi trước khi crop/resize sẽ đáp ra ngoài khung; ghi nhỏ rồi upscale ở `export.py` sẽ mờ.
- Emoji cần `--emoji-assets DIR` (mỗi glyph một PNG) mới render màu; thiếu thì ra đơn sắc và được báo.
- Chữ phi Latin tự chọn font theo hệ chữ (`graphics.py` định hình Devanagari, Bengali, Tamil, Thái qua libass; drawtext không làm được); không có font = job thất bại.
- `--fit crop` từ 16:9 sang 9:16 vứt 70% chiều rộng; "60 giây" bằng tăng tốc hay bằng cắt là hai đáp án khác nhau — nói rõ đã chọn cách nào và vì sao.
- TikTok/Reels che một phần năm dưới và cột phải bằng UI của chúng — template giữ chữ ngoài các vùng đó; `look.py --safe tiktok` hiện các vùng đó.
- `scenes.py --highlights` xếp theo độ lớn tiếng (hoặc thời lượng), không theo ý nghĩa: kiểm contact sheet trước khi tin lựa chọn của nó.
- Re-encode bằng CPU: x264 `medium`; chuỗi từ 3 bước trở lên gộp trong một project của `render.py`.

## Điểm agent hay đoán sai

- Nén lại (re-encode) khi cắt/ghép đơn giản có thể sao chép luồng (stream copy) — luôn probe trước, ưu tiên không nén lại.
- Đoán thông số file (fps, độ phân giải, kênh tiếng) thay vì probe bằng ffprobe trước khi dựng lệnh.
- Bỏ qua dry-run và bước kiểm đầu ra bằng số đo thật + nhìn frame trước khi báo xong.
- Tự viết lệnh ffmpeg dài từ trí nhớ khi bộ script kèm theo skill đã có script cho đúng việc đó.
