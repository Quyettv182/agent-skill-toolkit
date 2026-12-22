---
name: "vietnamese-pronunciation"
description: "Chuẩn hoá cách đọc trước khi gửi lời tiếng Việt sang bất kỳ engine TTS nào: đổi từ tiếng Anh, tên riêng và chữ viết tắt sang cách người Việt thật sự đọc theo từ điển ba lớp (dựng sẵn khoảng 200 mục, AI sinh theo dự án, người dùng ghi đè), đọc số/ngày/giờ thành chữ theo quy tắc tiếng Việt, rồi gộp mốc thời gian của bản đã phiên âm về đúng từng từ của lời gốc để phụ đề và timeline vẫn dùng chữ gốc. Dùng bất cứ khi nào một pipeline của nhà sắp đọc lời tiếng Việt có lẫn từ tiếng Anh, tên riêng, chữ viết tắt hoặc số — giọng Kokoro của code-filmmaking, Piper của editor nhà, hay giọng đám mây — trừ giọng tự đọc đúng tiếng Anh (khi đó chỉ áp từ điển người dùng và phần đọc số)"
---
# Phát âm tiếng Việt cho TTS (lớp phiên âm trước khi đọc)

> **Credits:** lớp phát âm tiếng Việt trong app stickman-video-studio của duykhanhit (`app/backend/tts/pronounce.py` + `app/backend/core/pronounce_ai.py`), repo duykhanhit/stickman-video-studio, bản ghim commit `ed3e172f` · MIT (Copyright (c) 2026 Duy Khánh)

Giọng TTS (text-to-speech — công nghệ đọc văn bản thành giọng nói) tiếng Việt,
kể cả giọng song ngữ, gặp từ tiếng Anh, tên riêng, chữ viết tắt hay chữ số thì
đọc lúc kiểu Anh lúc kiểu Việt trong cùng một câu, nghe lẫn lộn và rẻ tiền.
Bệnh này không chữa được bằng cách đổi engine — engine nào cũng đoán. Chữa ở
**tầng tiền xử lý**: trước khi gửi lời đi, đổi mọi thứ "không phải tiếng Việt
thuần" sang **cách người Việt thật sự đọc** viết bằng âm tiết tiếng Việt
("Marketing" → "ma két tinh", "1.000" → "một nghìn", "AI" → "ây ai"), để
engine chỉ còn việc đọc tiếng Việt — việc nó làm tốt.

Skill này là lớp tiền xử lý đó, dạng một nguyên thuỷ (primitive) dùng chung:
bất kỳ pipeline nào của nhà sắp đọc lời tiếng Việt đều đi qua nó trước khâu
giọng. Nó gồm hai lớp:

- **Lớp xác định** (deterministic — cùng đầu vào luôn cho cùng đầu ra, không
  gọi mạng): file `assets/pronounce.py` chép nguyên văn của upstream, chứa từ
  điển dựng sẵn khoảng 200 mục, bộ đọc số/ngày/giờ thành chữ theo quy tắc
  tiếng Việt, và bước gộp mốc (xem dưới). Đọc ghi chú nhà ở
  `assets/GHI-CHU-pronounce.md` trước khi chạm vào file này.
- **Lớp AI sinh từ điển**: từ nào lời chứa mà từ điển dựng sẵn chưa có và
  không phải tiếng Việt, nhờ một model đọc cả lời rồi viết cách đọc, lưu theo
  dự án. Đặc tả đầy đủ ở `references/tu-dien-ai.md`.

**Từ điển cách đọc** (lexicon) có ba lớp, tra theo thứ tự ưu tiên:
từ điển **người dùng** → từ điển **AI của dự án** → từ điển **dựng sẵn** →
bộ **đọc số/ngày giờ**. Lớp AI và cách gộp nằm ở reference; thân skill này
nói cách gọi lớp xác định cho đúng.

Một khái niệm nữa dùng xuyên suốt: **mốc từ** (word boundary) là thời điểm
bắt đầu và độ dài của từng từ trong bản ghi giọng, do một số engine TTS trả
về kèm âm thanh — nhiên liệu cho phụ đề karaoke và đồng bộ hình theo lời.

## Khi nào dùng, khi nào không

- Dùng khi lời đọc là tiếng Việt mà **có lẫn** một trong bốn thứ: từ tiếng
  Anh/thương hiệu, tên riêng nước ngoài, chữ viết tắt, số/ngày/giờ viết
  bằng chữ số. Chỉ cần một thứ là đủ bệnh.
- Lời thuần Việt không số thì `spoken()` chạy qua vẫn an toàn (nó trả lời
  gần như nguyên vẹn), nhưng đừng kỳ vọng khác biệt — và đừng sinh từ điển
  AI cho lời như vậy, ứng viên sẽ rỗng.
- Không dùng để sửa giọng đọc *sai dấu thanh của từ tiếng Việt thuần* —
  đó là bệnh của engine/giọng, lớp này không chạm vào từ tiếng Việt.
- Không thay thế kiểm ASR sau khi đọc (khâu kiểm giọng của pipeline): lớp
  này sửa đầu vào, ASR kiểm đầu ra; hai khâu bắt hai loại lỗi khác nhau.

## Cách dùng trong một pipeline

Trình tự bốn bước, không đảo:

1. **Gộp từ điển.** Lấy từ điển người dùng của dự án (nếu có) gộp với từ
   điển AI của dự án (sinh theo `references/tu-dien-ai.md`, chỉ sinh khi lời
   đã chốt) thành một dict `user` duy nhất để truyền vào bước 2. Từ điển
   dựng sẵn không cần gộp — nó nằm sẵn trong `pronounce.py`.
2. **`spoken(text, user, english=True)` — gọi TRƯỚC khi tổng hợp.** Trả về
   `(lời gửi TTS, groups)`: lời đã phiên âm để gửi engine đọc, và `groups`
   là danh sách `(số từ gốc, số âm tiết phát ra)` theo thứ tự — sổ ghi nợ
   bắt buộc phải giữ lại cho bước 4. Bên trong, thứ tự xử lý là: khớp cụm
   nhiều từ dài nhất trước (chỉ khi trong cụm không có dấu câu), rồi từng
   từ: tra từ điển → đọc số/ngày/giờ → đọc từng chữ cái nếu là chữ viết tắt
   lạ toàn chữ hoa (tối đa 5 chữ). Dấu câu bao quanh từ được giữ nguyên để
   TTS ngắt nghỉ đúng; đầu câu được viết hoa lại như lời gốc.
3. **Tổng hợp** bằng engine của pipeline như bình thường, với lời đã phiên
   âm. Giữ lại mốc từ engine trả về (nếu có).
4. **`restore(info, text, groups)` — gọi SAU khi có mốc từ**, và chỉ khi lời
   đã phiên âm khác lời gốc. Nó gộp mốc của bản phiên âm theo `groups` về
   đúng từng từ của **lời gốc** (một cụm gốc chia khoảng thời gian theo
   trọng số độ dài chữ) và xuất `voice.json` theo lời gốc, ghi thêm khoá
   `spoken` lưu bản đã phiên âm để truy vết. Từ bước này trở đi, **phụ đề và
   timeline luôn dùng chữ gốc** — người xem thấy "Marketing", tai nghe
   "ma két tinh".

Ví dụ chạy qua một câu, để thấy `groups` làm việc. Lời gốc:
"Video marketing đạt 1.000 view lúc 14h30" (7 từ). `spoken()` trả lời gửi
TTS: "Vi đê ô ma két tinh đạt một nghìn viu lúc mười bốn giờ ba mươi"
(16 âm tiết) và
`groups = [(1,3), (1,3), (1,1), (1,2), (1,1), (1,1), (1,5)]` — tổng vế
trái là 7 (đủ số từ gốc), tổng vế phải là 16 (đủ số âm tiết engine sẽ đọc).
Khi engine trả mốc của 16 âm tiết đó, `restore()` đi theo `groups`: âm
tiết 1–3 thuộc "Video", 4–6 thuộc "marketing", …, 12–16 thuộc "14h30" —
phụ đề hiện đúng 7 từ gốc, mỗi từ sáng lên đúng lúc phần phiên âm của nó
đang được đọc.

Đặt file vào pipeline: chép `assets/pronounce.py` vào package TTS của
pipeline như một module thường (nó là mã MIT của nhà từ lúc chép, ghi công
đã nằm ở LICENSE và ghi chú cạnh bên). Hai lưu ý: nó phải nằm *trong một
package* (có `__init__.py`) vì móc `from . import common` của `restore()`
là import tương đối; và chỉ chép đúng file đó — không chép kèm module nào
khác của app gốc. Pipeline chỉ cần đọc đúng mà không cần mốc từ thì đặt
file đứng một mình cũng được, `spoken()` không chạm vào `common`.

Chế độ giọng tự đọc đúng tiếng Anh: nhà cung cấp kiểu ElevenLabs có cờ
"native English" — giọng tự đọc từ tiếng Anh và chữ viết tắt đúng. Với
giọng đó gọi `spoken(..., english=False)`: chỉ áp từ điển người dùng và
phần đọc số/ngày giờ, giữ nguyên mọi từ tiếng Anh. Áp lớp phiên âm đầy đủ
cho giọng này là đọc sai hai lần.

Định dạng từ điển dạng chữ cho người dùng sửa tay: mỗi dòng
`từ = cách đọc` (dòng trống và dòng bắt đầu bằng `#` bị bỏ qua) — chuyển
đổi bằng `parse_lexicon` / `format_lexicon` có sẵn trong `pronounce.py`.
Từ điển người dùng là **dữ liệu của pipeline nhà** (file trong thư mục dự
án), không liên quan gì tới file cấu hình của app gốc.

## Hợp đồng phía nhận cho `restore()`

`spoken()` tự chứa hoàn toàn (chỉ cần `os`, `re`). `restore()` thì không:
trong thân hàm nó có móc `from . import common` — giữ nguyên có chủ đích
(xem kỷ luật tài sản chép ở mục dưới). Muốn dùng `restore()`, phía nhận
phải đặt cạnh `pronounce.py` một module `common` của chính pipeline mình,
cung cấp đúng năm nhóm hàm sau theo hợp đồng:

| Hàm | Hợp đồng |
|---|---|
| `tokens(text)` | Tách lời gốc thành danh sách token (từ kèm dấu câu như trong lời), khớp cách `spoken()` đã đếm khi tạo `groups` |
| `clean_word(tok)` | Làm sạch một token thành từ trần (bỏ dấu câu bao quanh) để ghi vào `words[].w` của voice.json |
| `probe_audio(path)` | Trả `(duration, silences)`: độ dài audio (giây) và danh sách khoảng lặng thật đo được trong file |
| `estimate_words(text, duration, silences)` | Ước lượng mốc từng từ khi không có mốc thật: chia thời gian theo trọng số độ dài từ, neo vào các khoảng lặng thật |
| `finalize(dir, text, …, words, voice, audio_path=…)` + `write_info(info)` | Dựng dict voice.json hoàn chỉnh (`{audio, duration, text, voice, words: [{t, d, w}], subs}`) từ danh sách mốc đã gộp, rồi ghi nó ra đĩa và trả lại |

Đường rơi (fallback) đã có sẵn trong `restore()`: nếu số âm tiết engine trả
về không khớp tổng trong `groups` (engine tách từ khác dự kiến), nó tự bỏ
đường gộp và ước lượng lại toàn bộ mốc từ khoảng lặng bằng
`probe_audio` + `estimate_words`. Phía nhận không phải tự bắt trường hợp
này, nhưng phải biết mốc sau một lượt rơi là mốc *ước lượng* (sai lệch cỡ
0,06 giây), không phải mốc thật.

Pipeline nào không cần mốc từ (chỉ cần giọng đọc đúng) thì chỉ dùng
`spoken()` và bỏ qua mục này hoàn toàn.

## Kỷ luật từ điển

- **Không sửa trực tiếp vào `assets/pronounce.py`.** File đó là tài sản
  chép nguyên văn có chủ (kỷ luật đầy đủ ở `assets/GHI-CHU-pronounce.md`):
  mọi tuỳ biến đi qua tham số `user`. Muốn thêm cách đọc: thêm vào từ điển
  người dùng của dự án, không thêm vào `WORDS` trong file chép.
- **Người dùng luôn thắng AI.** Khi gộp, khoá người dùng viết toàn chữ
  thường sẽ che khoá AI ở mọi kiểu hoa/thường — kể cả khi AI khớp đúng chữ
  hoa hơn. Đừng "sửa" thứ tự này.
- **AI đã hỏi là không hỏi lại.** Từ đã có trong từ điển dự án (kể cả khi
  đáp án là "giữ nguyên từ đó") thì không gửi hỏi lại — xem kỷ luật bộ nhớ
  đệm ở `references/tu-dien-ai.md`. Hỏi lại là đốt token vô ích và có thể
  nhận đáp án khác lần trước, làm giọng không nhất quán giữa các cảnh.
- **Lỗi AI thì bỏ qua, không chặn sản xuất.** Lớp xác định + từ điển dựng
  sẵn vẫn đọc được phần lớn lời; lớp AI chỉ là phần phủ thêm.
- Từ điển dựng sẵn có hai loại khoá phải phân biệt khi tra cứu thủ công:
  khoá viết thường khớp mọi kiểu hoa/thường; khoá có chữ hoa (kiểu `AI`,
  `KPI`) chỉ khớp đúng chữ hoa đó — để chữ "ai" thường trong câu không bị
  đọc thành "ây ai".

## Điểm agent hay đoán sai

- Gửi thẳng lời gốc sang TTS rồi trách engine đọc sai — bệnh nằm ở đầu vào,
  lớp này tồn tại chính để không ai làm vậy nữa.
- Áp lớp phiên âm đầy đủ cho giọng tự đọc đúng tiếng Anh (ElevenLabs):
  phải dùng `english=False`, chỉ áp từ điển người dùng + đọc số.
- Quên giữ `groups` hoặc quên gọi `restore()`, khiến phụ đề hiện chữ phiên
  âm ("ma két tinh") thay vì chữ gốc ("Marketing").
- Để từ điển AI đè từ điển người dùng khi gộp — thứ tự ưu tiên là luật,
  không phải gợi ý.
- Hỏi lại model những từ đã có trong từ điển dự án, hoặc sinh từ điển AI
  khi lời chưa chốt (lời đổi là từ điển sinh ra lệch lời thật).
- Sửa `WORDS` ngay trong `assets/pronounce.py` thay vì thêm cách đọc vào
  lớp ghi đè của dự án — phá tính nguyên văn của tài sản chép và mất dấu
  khi đồng bộ upstream.
- Tự viết lại bộ đọc số tiếng Việt bằng vài dòng regex — quy tắc biên
  (tháng 4 đọc "tư", "thứ 1" đọc "thứ nhất", số dài đọc từng chữ số, số
  thập phân hai kiểu) dày đặc trong file chép; dùng nó, đừng sinh lại.
