# Lớp AI sinh từ điển cách đọc theo dự án

> **Nguồn:** `app/backend/core/pronounce_ai.py` trong repo duykhanhit/stickman-video-studio, bản ghim commit `ed3e172f` · MIT (Copyright (c) 2026 Duy Khánh) · prompt `SYSTEM` và `SCHEMA` ở mục 2 giữ gần nguyên văn có ghi công; thuật toán viết lại dạng đặc tả, ba danh sách dữ liệu âm tiết ở mục 4 trích nguyên văn · Hồ sơ: được lưu kèm trong thư viện cá nhân

Tài liệu này là nửa thứ hai của skill `vietnamese-pronunciation` (đọc SKILL.md
trước). Từ điển dựng sẵn trong `assets/pronounce.py` phủ khoảng 200 từ hay
gặp; lời thật luôn có từ ngoài danh sách đó — tên riêng, thương hiệu mới,
thuật ngữ của đúng dự án đó. Lớp này nhờ một model **đọc cả lời** rồi viết
cách đọc cho các từ đó, lưu thành **từ điển AI của dự án**. Nó chạy đúng
một thời điểm: khi lời đã chốt, trước lượt đọc giọng. Sinh sớm hơn là lời
còn đổi, từ điển lệch lời; sinh sau là đã đọc giọng rồi.

Kết quả lưu vào dữ liệu của dự án (khoá `pronounce` trong file dự án của
pipeline nhà, dạng dict `{từ hoặc cụm: cách đọc}`) — là dữ liệu sinh ra khi
dùng, không phải tài sản của skill này.

## 1. Luồng tổng thể

1. Gom toàn bộ lời của dự án (mỗi cảnh một dòng, giữ nguyên thứ tự).
2. Trích **ứng viên**: các từ cần hỏi (mục 3) — loại ngay từ đầu số thuần,
   từ đã có trong bất kỳ lớp từ điển nào, và từ vốn là tiếng Việt (mục 4).
3. Gửi một lượt gọi có cấu trúc (structured output) với prompt ở mục 2:
   toàn bộ lời làm ngữ cảnh + danh sách ứng viên. Model được phép *bổ sung*
   từ/cụm nhiều từ trong lời mà danh sách ứng viên bỏ sót.
4. **Kiểm câu trả lời** (mục 5) rồi gộp vào từ điển dự án. Từ ứng viên nào
   model bỏ sót: lưu chính nó làm cách đọc ("đọc như viết") — đánh dấu đã
   hỏi, không hỏi lại.
5. Khi đọc giọng, gộp từ điển theo thứ tự ưu tiên ở mục 6 và truyền vào
   `spoken()` của lớp xác định.

Giọng tự đọc đúng tiếng Anh (cờ native English, kiểu ElevenLabs) thì **bỏ
qua toàn bộ lớp này**: không cần phiên âm từ tiếng Anh, chỉ còn từ điển
người dùng và đọc số ở lớp xác định.

## 2. Prompt và schema (giữ gần nguyên văn, ghi công Duy Khánh)

Prompt dưới đây là tài sản đã tinh chỉnh của upstream — kèm 9 ví dụ mẫu
trong thân prompt, chính các ví dụ đó ghim phong cách phiên âm (kiểu người
dẫn chuyện Việt trẻ). Giữ nguyên văn khi dùng; muốn đổi phong cách đọc thì
đổi ở lớp từ điển người dùng của dự án, không sửa prompt này tại chỗ.

> You prepare narration for a Vietnamese text-to-speech voice. The voice reads Vietnamese well, but when a line contains English words, brand or character names, abbreviations or mixed tokens, it switches between English and Vietnamese pronunciation unpredictably. Your job: say how a natural young Vietnamese narrator (TikTok style) would pronounce each such word, written ONLY with Vietnamese syllables, so the voice reads it the Vietnamese way.
>
> Rules:
> - `say` is written in Vietnamese spelling with tone marks, syllables separated by spaces, every syllable a real Vietnamese syllable: "Marketing" -> "ma két tinh", "TikTok" -> "tích tóc", "logo" -> "lô gô", "view" -> "viu", "deadline" -> "đét lai", "AI" -> "ây ai", "KPI" -> "ca pê i", "pate" -> "pa tê", "Netflix" -> "nét phờ líc".
> - Follow how Vietnamese people actually say the word in daily speech (loanwords keep their Vietnamese form: "pate" -> "pa tê", "video" -> "vi đê ô"); abbreviations are read the way Vietnamese say them ("CEO" -> "xi i ô", "ATM" -> "a tê mờ", "VTV" -> "vê tê vê").
> - Use the context of the whole narration: the same letters can be Vietnamese in one place and English in another. If a listed word is actually Vietnamese, or the voice will already read it correctly, return it unchanged as `say`.
> - `text` must be copied exactly as it appears in the narration (same capitalisation, without surrounding punctuation). Answer every word in the list. You may also add other words or multi-word names from the narration that a Vietnamese voice would misread (e.g. "Black Friday" -> "bờ lách phrai đây").
> - Do not touch plain numbers, prices, times and percentages: the app reads them itself.

Tin nhắn gửi đi (user message) dựng theo mẫu: mở đầu
`Narration (one line per scene):` rồi toàn bộ lời mỗi cảnh một dòng, tiếp
`Words to check:` rồi mỗi ứng viên một dòng gạch đầu dòng.

Schema đầu ra bắt buộc (JSON schema, `additionalProperties: false` ở cả
hai tầng):

```json
{
  "type": "object",
  "properties": {
    "items": {
      "type": "array",
      "items": {
        "type": "object",
        "properties": {
          "text": {"type": "string"},
          "say": {"type": "string"}
        },
        "required": ["text", "say"],
        "additionalProperties": false
      }
    }
  },
  "required": ["items"],
  "additionalProperties": false
}
```

## 3. Trích ứng viên — đặc tả thuật toán

Đầu vào: toàn bộ lời (danh sách đoạn) + tập `known` (mọi khoá đã có trong
từ điển người dùng, từ điển dự án, từ điển dựng sẵn).

Với mỗi token của lời (tách theo khoảng trắng):

1. Tách dấu câu bao quanh bằng cùng bộ ký tự biên mà lớp xác định dùng
   (khoảng trắng, dấu câu tiếng Việt/Anh, ngoặc, gạch ngang…), lấy phần lõi.
2. Bỏ qua nếu: lõi rỗng; lõi không chứa chữ cái nào; lõi đã nằm trong
   `known` hoặc đã thu thập rồi; lõi là số thuần kèm đơn vị dính liền —
   khớp mẫu số thập phân/số nghìn có thể kèm `%`, `k`, `K`, `tr`, `đ`,
   hậu tố giờ, hoặc tiền tố `$` (số là việc của bộ đọc số, hỏi model về số
   là sai việc).
3. Tách lõi theo `-` và `/` thành các phần; nếu **mọi** phần đều là tiếng
   Việt (kiểm ở mục 4) thì bỏ qua — từ đó engine đọc đúng sẵn.
4. Còn lại: là ứng viên, giữ nguyên kiểu hoa/thường như trong lời (kiểu chữ
   là một phần của khoá — `AI` khác `ai`).

Ví dụ chạy qua mục 3: lời "Video marketing của Black Friday đạt 1.000 view"
cho ứng viên là `Video`, `marketing`, `Black`, `Friday`, `view` — `của` và
`đạt` là tiếng Việt (loại ở bước 3), `1.000` là số (loại ở bước 2). Model
nhận cả câu làm ngữ cảnh nên có thể gộp `Black Friday` thành một cụm trong
đáp án dù ứng viên tách rời; đáp án gộp đó vẫn qua kiểm ở mục 5 như thường.
Bộ ký tự tách dấu câu ở bước 1 phải là **cùng một bộ** với lớp xác định
dùng (hằng `_SPLIT` trong `assets/pronounce.py`) — hai lớp tách token khác
nhau là từ điển sinh ra không khớp từ mà `spoken()` sẽ tra.

## 4. Kiểm cấu trúc âm tiết tiếng Việt — đặc tả + dữ liệu trích nguyên văn

`is_vietnamese(word)` trả lời một từ có phải âm tiết tiếng Việt hợp lệ
không, để không hỏi thừa. Hai đường:

- **Đường dấu**: từ chứa bất kỳ ký tự đặc trưng nào trong `ă â đ ê ô ơ ư`,
  hoặc khi tách dấu (chuẩn hoá NFD) xuất hiện dấu tổ hợp (category Mn) —
  kết luận ngay là tiếng Việt.
- **Đường cấu trúc**: bỏ dấu toàn bộ (hạ chữ thường, `đ` → `d`, tách NFD
  rồi bỏ ký tự Mn) thành dạng trần; dạng trần phải toàn chữ cái và khớp
  trọn mẫu âm tiết **phụ âm đầu? + nguyên âm + âm cuối?** theo ba danh sách
  dưới đây. Ngoại lệ: từ toàn chữ hoa dài hơn 1 ký tự thì không tính là
  tiếng Việt (đó là chữ viết tắt, phải hỏi).

Ba danh sách dữ liệu trích nguyên văn từ upstream (đây là phần giá trị của
thuật toán — danh sách nguyên âm ghép đã chọn lọc; trích như trích bảng dữ
liệu, có ghi công ở đầu tài liệu này):

Phụ âm đầu (mẫu regex, nhóm không bắt):

```
(?:ngh|ng|gh|gi|kh|nh|ph|th|tr|ch|qu|[bcdghklmnprstvx])?
```

Nguyên âm và cụm nguyên âm (dạng trần, không dấu):

```
a e i o u y ai ao au ay eo eu ia ie iu oa oe oi oo ua ue ui uo uu uy ya ye
ieu oai oao oay oeo uay uoi uou uya uye uyu yeu uyê
```

Âm cuối (mẫu regex, nhóm không bắt):

```
(?:ch|ng|nh|[cmnpt])?
```

Khi dựng mẫu khớp, sắp xếp các nguyên âm **dài trước** trong phép hợp
(alternation) để cụm dài thắng cụm ngắn. Từ ghép nhiều âm tiết: kiểm từng
phần sau khi tách `-`/`/` như mục 3 bước 3 — một từ chỉ "là tiếng Việt"
khi mọi phần đều qua.

## 5. Kiểm câu trả lời

Đáp án của model không được tin ngay. Một mục `{text, say}` chỉ được nhận
khi đủ cả ba:

- `text` và `say` đều khác rỗng sau khi chuẩn hoá khoảng trắng;
- `text` **thật sự xuất hiện** trong lời đã gửi (nguyên văn, gồm kiểu chữ)
  — chống model bịa từ không có trong lời;
- `say` dài tối đa **12 âm tiết** (`MAX_SAY_WORDS = 12`) — cách đọc dài hơn
  thế là model đang giải thích thay vì phiên âm.

Mục không đạt thì bỏ, không sửa tay. Ứng viên không có trong đáp án đã
kiểm: lưu `say = chính từ đó` (đọc như viết) để đánh dấu đã hỏi.

## 6. Kỷ luật bộ nhớ đệm và thứ tự gộp từ điển

- **Đã hỏi không hỏi lại.** Từ điển dự án là bộ nhớ đệm vĩnh viễn của dự
  án: lượt sinh sau chỉ hỏi từ *mới* so với nó. Kể cả đáp án "giữ nguyên"
  cũng là một đáp án đã lưu.
- **Lỗi thì bỏ qua.** Lượt gọi AI lỗi (mạng, key, schema) thì trả từ điển
  dự án hiện có và đi tiếp — lớp xác định vẫn chạy. Không thử lại vòng lặp,
  không chặn sản xuất vì lớp phủ này.
- **Thứ tự ưu tiên khi gộp để đọc** (luật, không phải gợi ý):
  **từ điển người dùng → từ điển AI của dự án → từ điển dựng sẵn → đọc
  số/ngày giờ**. Hệ quả tinh vi phải giữ: khoá người dùng viết toàn chữ
  thường sẽ che khoá AI ở mọi kiểu hoa/thường — người dùng luôn thắng AI,
  kể cả khi AI khớp đúng chữ hoa hơn.
- Từ điển dự án chỉ sinh khi **lời đã chốt** và chỉ sinh cho đúng lời đó;
  lời sửa thêm cảnh mới thì chỉ hỏi phần từ mới của cảnh mới.

## 7. Lưu trữ và vòng đời của từ điển dự án

- Nơi lưu: trong dữ liệu của chính dự án (upstream để ở khoá `pronounce`
  trong file JSON của dự án) — đi theo dự án khi dự án di chuyển, xoá cùng
  dự án, và không rò sang dự án khác. Đừng gom từ điển của mọi dự án vào
  một kho chung: cách đọc đúng của một tên riêng phụ thuộc ngữ cảnh kênh.
- Dạng lưu là dict thuần `{khoá: cách đọc}`; khoá giữ nguyên kiểu hoa/
  thường như trong lời (kiểu chữ là một phần của khoá tra cứu). Muốn cho
  người dùng xem/sửa tay thì xuất qua định dạng "từ = cách đọc" mỗi dòng
  bằng `format_lexicon` / nạp lại bằng `parse_lexicon` của lớp xác định.
- Lời sửa sau khi đã sinh: chỉ chạy trích ứng viên trên phần lời mới/đổi —
  `known` đã chứa toàn bộ từ điển hiện có nên phần cũ tự bị loại. Cách đọc
  của từ đã biến mất khỏi lời thì cứ để yên trong từ điển; nó vô hại và
  từ đó có thể quay lại ở cảnh sau.

## Điểm agent hay đoán sai (của riêng lớp AI)

- Gửi hỏi cả số, giá, giờ — bộ đọc số của lớp xác định xử lý chúng tốt
  hơn và miễn phí; prompt cũng cấm model đụng vào số.
- Hỏi từng từ rời rạc không kèm cả lời — cùng một chữ có thể là tiếng Việt
  ở cảnh này, tiếng Anh ở cảnh khác; ngữ cảnh là lý do lớp này tồn tại.
- Nhận đáp án không qua kiểm mục 5, để model bịa từ hoặc viết cách đọc dài
  như câu văn vào từ điển — lỗi đó sẽ lặp lại ở mọi lượt đọc sau của dự án.
- Sinh từ điển trước khi lời chốt, hoặc hỏi lại từ đã có trong từ điển dự
  án vì "lượt này chạy lại từ đầu" — bộ nhớ đệm là theo dự án, không theo
  lượt chạy.
