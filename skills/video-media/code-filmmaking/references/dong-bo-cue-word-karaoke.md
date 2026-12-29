# Đồng bộ cue-word và phụ đề karaoke theo mốc từ

> **Nguồn cơ chế:** cơ chế cue-word/karaoke trong repo duykhanhit/stickman-video-studio, bản ghim commit `ed3e172f` · hợp đồng voice.json và dây nối phía app: MIT (Copyright (c) 2026 Duy Khánh) · thuật toán timeline/karaoke và công thức hiện nét (`skill/scripts/timeline.py`, `overlay.py`, `sketch.py`) thừa hưởng từ handdrawn-tech-video-skill: MIT (Copyright (c) 2026 liwen16_hub) · toàn bộ là đặc tả viết lại bằng lời nhà, không chép mã; ba tập từ chia cụm phụ đề trích nguyên văn có ghi công tại chỗ · Hồ sơ: được lưu kèm trong thư viện cá nhân

Đây là reference đầu tiên của skill `code-filmmaking`, chứa một **cơ chế
đồng bộ theo lời đọc**: hình vẽ xuất hiện đúng lúc lời đọc nói tới nó ("nói
tới đâu vẽ tới đó"), và phụ đề hiện từng từ theo giọng (karaoke từng chữ)
thay vì hiện cả câu. Nó là một *chế độ* áp thêm vào bước Produce khi style
hoặc dự án cần — đúng ngách explainer/whiteboard — không phải quy trình
mặc định của thư viện: style nào không cần đồng bộ theo lời thì bỏ qua
toàn bộ tài liệu này.

Ba khái niệm: **cue word** (từ khoá neo) là một từ/cụm trong lời đọc mà
một phần tử hình được gán vào — phần tử bắt đầu được vẽ đúng lúc từ đó sắp
được đọc; **mốc từ** (word boundary) là thời điểm bắt đầu + độ dài của
từng từ trong bản ghi giọng; **một cây bút** (single-pen) là kỷ luật vẽ
nối tiếp: các phần tử vẽ lần lượt không chồng nhau, như một tay vẽ thật.

## Điều kiện tiên quyết: phải có lớp mốc từ

Toàn bộ cơ chế chạy trên một hợp đồng dữ liệu duy nhất, gọi là **voice.json**:

```
{audio, duration, text, voice,
 words: [{t, d, w}],        // t: giây bắt đầu của từ, d: độ dài, w: từ đã làm sạch dấu câu
 subs: [[a, b, text]]}      // cụm phụ đề thô nếu có
```

Không có `words` thì không có cue, không có karaoke — chỉ còn phụ đề tĩnh
theo câu. Ba đường sinh mốc, theo độ tin cậy giảm dần:

1. **Mốc native từ engine TTS**: một số engine (Edge TTS qua sự kiện
   WordBoundary, ElevenLabs, Google) trả mốc từng từ kèm âm thanh. Đây là
   đường chuẩn: lấy mốc trực tiếp, `t`/`d` đổi về giây.
2. **Restore sau phiên âm**: nếu lời đã qua lớp phiên âm của skill
   `vietnamese-pronunciation` (bản TTS đọc khác chữ gốc), mốc của bản phiên âm
   phải được gộp về lời gốc bằng `restore()` của skill đó trước — mốc
   trong voice.json luôn tính theo **chữ gốc**.
3. **Ước lượng từ khoảng lặng**: engine không trả mốc (trường hợp của nhà,
   xem mục cuối) thì đo khoảng lặng thật trong audio rồi chia thời gian
   cho từng từ theo trọng số độ dài từ, neo vào các khoảng lặng đó. Sai
   lệch trung bình khoảng 0,06 giây theo tự khai của upstream — đủ cho
   cue ở mức cảnh và karaoke, không đủ cho đồng bộ môi âm (lip-sync).

Renderer nào của nhà muốn dùng cơ chế này đều phải tự dựng được lớp mốc
từ theo hợp đồng trên. Đặc tả các mục sau đứng độc lập với đường sinh mốc.

## Khai cue và tìm cue

**Khai.** Mỗi phần tử trong đặc tả cảnh (shot spec) mang một trường
`"cue"`: một từ hoặc cụm nguyên văn trong lời, ví dụ `"cue": "xe máy"`.
Phần tử không khai cue thì xếp nối tiếp sau phần tử trước. Ở cấp cảnh,
storyboard khai thêm `keywords` (các từ/cụm cần nhấn trong karaoke) và
`captions` (cụm phụ đề chia sẵn theo nghĩa — karaoke ưu tiên dùng khi
khớp, xem mục Karaoke).

**Tìm.** Thuật toán không tìm cue trên từng từ rời mà trên một **dòng chữ
sạch** (net text), từng bước:

1. Chuẩn hoá mọi từ của `words`: chuẩn hoá Unicode NFC, bỏ dấu câu, hạ
   chữ thường. Nối tất cả thành một chuỗi liền mạch không khoảng trắng.
2. Dựng mảng `pos2word`: mỗi ký tự của dòng chữ sạch thuộc về từ thứ mấy.
3. Tìm cue (cũng chuẩn hoá y hệt) trong dòng chữ sạch **từ vị trí con trỏ
   hiện tại** — con trỏ là điểm sau cue trước, nên các cue được tiêu thụ
   *tuần tự theo thứ tự đọc*; cùng một từ xuất hiện hai lần thì hai phần
   tử lấy hai lần xuất hiện khác nhau.
4. Không thấy từ con trỏ: quay lại tìm từ đầu dòng (cho phép cue lệch thứ
   tự). Vẫn không thấy: phần tử đó **mất cue**, rơi về xếp nối tiếp.
5. Thời điểm cue = `words[từ chứa ký tự đầu của cue].t`, trừ đi `lead`
   (hằng số ở mục sau): hình bắt đầu xuất hiện *trước* tiếng một chút.

Hai hệ quả của cách tìm trên dòng chữ sạch phải biết trước khi khai cue.
Một: vì các từ được nối liền không khoảng trắng, **cue nhiều từ vẫn khớp
được** — cue `"xe máy"` sau chuẩn hoá là một chuỗi con của dòng chữ sạch
gồm hai từ "xe"+"máy" nối nhau. Hai: phép tìm là tìm *chuỗi con*, nên cue
quá ngắn hoặc quá phổ biến có thể khớp vào **giữa một từ dài hơn** (cue
"an" khớp vào trong "bạn") hoặc vào chỗ nối hai từ không liên quan. Khai
cue bằng từ nội dung đủ đặc trưng (thường là danh từ/từ khoá của phần tử),
và khi một từ xuất hiện nhiều lần trong lời, nhớ rằng con trỏ tuần tự ở
bước 3 lấy lần xuất hiện *tiếp theo* — thứ tự phần tử trong đặc tả cảnh
phải đi cùng thứ tự lời nhắc tới chúng.

**Thời điểm sơ bộ.** Trước khi lập lịch, mỗi phần tử có một điểm bắt đầu
sơ bộ: có cue thì là thời điểm cue ở bước 5 trên đây; không cue thì phần
tử đầu tiên bắt đầu ở 0, các phần tử sau nối đuôi theo điểm bắt đầu của
phần tử trước cộng một khoảng đệm nhỏ (0,35 giây trong bản upstream).
Sau đó áp sàn `min_gap`: điểm bắt đầu của phần tử sau không được gần
điểm bắt đầu của phần tử trước hơn `min_gap` — hai phần tử không được
"khởi hành" gần như cùng lúc dù cue của chúng sát nhau. Điểm sơ bộ này
chỉ là neo cho bước lập lịch; thời gian vẽ thật do bước sau quyết.

## Lập lịch một cây bút

Sau khi mọi phần tử có thời điểm bắt đầu sơ bộ (theo cue, hoặc nối tiếp),
bước lập lịch biến chúng thành một lịch vẽ **nối tiếp tuyệt đối**: phần
tử sau chỉ bắt đầu khi phần tử trước đã vẽ xong (cộng `seq_gap`). Vấn đề
cần giải: phần tử có cue không được đến trễ so với lời. Cách giải của
upstream — các phần tử đứng *trước* một cue cùng nhau chia khoảng thời
gian còn lại cho tới cue đó:

- Với phần tử `i`: điểm bắt đầu `s` = thời điểm sơ bộ của nó, nhưng không
  sớm hơn điểm kết thúc của phần tử trước cộng `seq_gap`.
- Nhìn về phía trước tới phần tử có-cue gần nhất `j` (nếu không còn:
  đích là `speech_end − DONE_BEFORE`, tức mọi nét phải xong trước khi lời
  hết chừng đó). Các phần tử từ `i` tới trước `j` là một **đoạn chia**.
- Thời gian khả dụng của đoạn = đích − `s` − `seq_gap` × số phần tử trong
  đoạn. Mỗi phần tử nhận phần theo **tỉ lệ thời lượng vẽ tự nhiên** của
  nó trong đoạn; thời lượng được giao bị chặn trên bởi thời lượng tự
  nhiên (không vẽ chậm hơn tự nhiên) và chặn dưới bởi hai sàn: tự nhiên /
  `max_speed` (không tăng tốc quá `max_speed` lần — nhanh hơn nữa hình
  "loé" ra, mất cảm giác vẽ tay) và `min_draw` (không phần tử nào vẽ
  nhanh hơn mức tối thiểu, dù nhỏ).
- Tốc độ thực tế của cảnh = tỉ lệ tự nhiên/được giao lớn nhất trong các
  phần tử — con số để báo cáo và để quyết định tách cảnh.
- Tổng thời lượng cảnh được kéo dài nếu cần: cảnh kết thúc không sớm hơn
  nét cuối cộng `HOLD` (khán giả phải kịp nhìn trọn bức vẽ; audio đệm im
  lặng vào phần kéo dài).

**Bảng hằng số — giữ nguyên giá trị khi thực thi lại.** Đây là tri thức
tinh chỉnh thực nghiệm của upstream; đổi giá trị là đổi hành vi, đừng tự
"làm tròn" hay hiệu chỉnh theo cảm tính:

| Hằng số | Giá trị | Nghĩa |
|---|---|---|
| `lead` | 0,14 s | Hình bắt đầu trước khi từ cue được đọc |
| `min_gap` | 0,22 s | Hai điểm bắt đầu liên tiếp cách nhau tối thiểu (ở bước sơ bộ) |
| `seq_gap` | 0,08 s | Nghỉ giữa phần tử trước vẽ xong và phần tử sau bắt đầu |
| `min_draw` | 0,55 s | Thời lượng vẽ tối thiểu của một phần tử |
| `max_speed` | 2,4× | Tăng tốc vẽ tối đa so với tự nhiên |
| `DONE_BEFORE` | 0,6 s | Nét cuối xong trước khi lời đọc hết |
| `HOLD` | 0,6 s | Giữ bức vẽ hoàn chỉnh tối thiểu trước khi chuyển cảnh |

Ví dụ số chạy qua thuật toán, để người thực thi lại kiểm được bản của
mình. Lời dài 6,0 giây (`speech_end = 6,0`); ba phần tử: A có cue ở từ
đọc tại 1,0s, thời lượng tự nhiên 2,0s; B không cue, tự nhiên 1,0s; C có
cue ở 4,5s, tự nhiên 1,5s. Điểm sơ bộ: A = 1,0 − 0,14 = 0,86; B = 0,86 +
0,35 = 1,21; C = 4,5 − 0,14 = 4,36 (đều qua sàn `min_gap`). Lập lịch:

- A: bắt đầu 0,86. Cue tiếp theo là C ở 4,36; đoạn chia là {A, B}, thời
  gian khả dụng = 4,36 − 0,86 − 0,08×2 = 3,34. Phần của A =
  3,34 × 2,0/3,0 = 2,23 → chặn trên bởi tự nhiên: **dur A = 2,0**, xong
  ở 2,86.
- B: bắt đầu = max(1,21; 2,86 + 0,08) = 2,94. Đoạn chia chỉ còn {B},
  khả dụng = 4,36 − 2,94 − 0,08 = 1,34 → **dur B = 1,0** (chặn trên bởi
  tự nhiên), xong ở 3,94.
- C: bắt đầu = max(4,36; 3,94 + 0,08) = 4,36 — kịp cue của nó. Không còn
  cue phía sau: đích = 6,0 − 0,6 = 5,4; khả dụng = 5,4 − 4,36 − 0,08 =
  0,96 → **dur C = 0,96** (trên sàn tốc độ 1,5/2,4 = 0,625), tốc độ thực
  tế của C là 1,5/0,96 ≈ 1,56×, xong ở 5,32.

Tổng cảnh = max(6,0; 5,32 + 0,6) = 6,0 giây; `draw_need` = 4,5 ≤ 6,3
nên không cảnh báo mật độ. Để ý B bị lịch *đẩy lùi* so với điểm sơ bộ
của nó (1,21 → 2,94): đó là kỷ luật một cây bút thắng điểm sơ bộ, và là
hành vi đúng — không phải lỗi lệch cue.

**Đầu ra** là một `timeline.json` cho cảnh:
`{total, items: [{i, start, dur, natural, cue, type}], speed, draw_need}`
— `natural` là thời lượng vẽ tự nhiên của phần tử, `draw_need` là tổng
thời lượng tự nhiên của cả cảnh.

**Kiểm tra mật độ** (bắt buộc chạy sau khi lập lịch): nếu `draw_need` vượt
105% độ dài lời đọc, cảnh quá tải — kinh nghiệm thực tế là **một giây lời
đọc chỉ chở được khoảng 0,5–0,6 phần tử**. Xử lý đúng là tách cảnh hoặc
giảm phần tử; xử lý sai là tăng tốc quá `max_speed` (xem mục cuối).

## Từ tiến độ tới nét vẽ trên Canvas

Renderer chạy theo khung hình: tại thời gian `t` của cảnh, tiến độ của
mỗi phần tử tính **tuyến tính** theo lịch:
`progress = clamp((t − start) / dur, 0, 1)` (chưa tới `start` thì 0).
Ba lớp biến đổi biến tiến độ phần tử thành hình đang vẽ dở:

1. **Trải theo nét**: phần tử gồm nhiều nét (và đoạn chữ); mỗi nét có
   `delay` và thời lượng riêng tỉ lệ với độ dài của nó trong tổng thời
   lượng phần tử. Tiến độ phần tử nhân với thời lượng phần tử cho "giờ
   nội bộ", nét nào có `delay` sau giờ đó thì chưa bắt đầu; nét đang chạy
   có tiến độ cục bộ = (giờ nội bộ − delay) / thời lượng nét. Khi tiến độ
   phần tử đạt 1, ép mọi nét về đúng 1 (đừng để sai số phẩy động làm ký
   tự cuối kẹt ở trạng thái mờ "đang viết").
2. **Easing tay vẽ**: tiến độ cục bộ của nét đi qua hàm
   `ease(x) = 0,4x + 0,6 · (0,5 − 0,5 · cos(πx))` — chậm lúc đặt bút và
   lúc nhấc bút, nhanh giữa nét; trộn 40% tuyến tính để nét ngắn không bị
   ì ở đầu. Giữ nguyên công thức và tỉ lệ trộn này.
3. **Cắt nét theo độ dài cung**: nét là một dãy điểm; tích luỹ độ dài
   từng đoạn thành mảng độ dài cung `cum`. Ở tiến độ `p`, độ dài đích =
   `cum[-1] · p`; đi dọc dãy điểm tới đoạn chứa độ dài đích và nội suy
   tuyến tính điểm cắt trong đoạn đó. Cắt theo **độ dài cung, không theo
   số điểm** — đây là chi tiết làm nét hiện dần đều như đang được vẽ,
   bất kể mật độ điểm mẫu. Trên Canvas, độ dài cung lấy bằng cách tự tích
   luỹ khoảng cách giữa các điểm mẫu của path (hoặc `getTotalLength()`
   nếu nét là SVG path). Bút chì vẽ tại đầu nét đang dở; nét quá ngắn thì
   bút đứng yên, nét tự hiện — chống giật hình.

Chữ trong phần tử cũng hiện theo tiến độ riêng từng đoạn chữ, cùng
nguyên tắc: tiến độ là hàm của thời gian khung, renderer chỉ việc đánh
giá lại ở mỗi khung.

Tính chất đáng giá cho renderer của nhà: toàn bộ chuỗi biến đổi này là
**hàm thuần của `t`** — không trạng thái tích luỹ giữa các khung. Khung
thứ `n` ở thời gian `n / fps` tự tính được mọi tiến độ từ `timeline.json`
và đặc tả cảnh, khớp đúng cách thư viện render từng frame độc lập (và
cho phép render song song/tua nhanh để kiểm tra một thời điểm bất kỳ).
Đừng thực thi lại cơ chế này bằng bộ đếm trạng thái theo khung (stateful
theo kiểu "khung trước vẽ tới đâu") — lệch một khung là lệch vĩnh viễn,
và mất khả năng render lại một đoạn giữa phim.

## Karaoke

Karaoke tách độc lập với timeline vẽ: nó chỉ cần `words` của voice.json.

**Dựng cụm phụ đề.** Đầu ra là danh sách cụm
`[{start, words: [{t, text, key}]}]`: mỗi cụm là một nhóm từ hiện cùng
nhau, từng từ có mốc riêng và cờ `key` nếu thuộc từ khoá cần nhấn.

- *Từ khoá → khoảng nhấn*: chuẩn hoá token và từng từ khoá (NFC + bỏ dấu
  câu + chữ thường, cùng chuẩn hoá như tìm cue), tìm từ khoá như một dãy
  token liên tiếp trong lời; mọi token trong khoảng khớp được đánh `key`
  và khoảng đó được ghi lại để thuật toán chia cụm không ngắt giữa nó.
- *Chữ hiển thị*: nếu số token của lời gốc bằng số mốc trong `words` thì
  hiển thị token gốc (giữ được dấu câu); không bằng thì hiển thị từ đã
  làm sạch trong `words`.
- *Cụm chia sẵn được ưu tiên có điều kiện*: storyboard khai `captions`
  thì dùng đúng các cụm đó **chỉ khi** ghép chúng lại khớp từng token với
  lời (so trên dạng đã bỏ dấu câu). Lệch một token là bỏ toàn bộ, rơi về
  tự chia — nửa tin nửa ngờ là nguồn lỗi lệch phụ đề kinh điển.
- *Tự chia bằng chấm điểm điểm ngắt*: cụm dài 2–7 từ, lý tưởng 5. Trước
  hết, nếu trong cửa sổ cụm có token kết thúc bằng dấu câu thì ngắt ngay
  sau dấu câu (miễn cụm đạt độ dài tối thiểu hoặc đã hết lời). Còn lại,
  mọi vị trí ngắt ứng viên được chấm: điểm nền −0,6 × |độ dài cụm − 5|;
  **+3** nếu từ sau điểm ngắt thuộc tập BREAK_BEFORE (từ nối/giới từ —
  ngắt trước chúng là tự nhiên); **+2** nếu từ sau thuộc NOUN_LEAD;
  **−6** nếu từ *trước* điểm ngắt thuộc NOUN_LEAD (từ chỉ loại/lượng luôn
  đi với danh từ sau nó — ngắt sau nó là cắt giữa cụm danh từ); **−8**
  nếu hai từ hai bên đều thuộc NUM_WORDS (không cắt giữa một số đọc thành
  chữ); **−8** nếu điểm ngắt nằm giữa một khoảng từ khoá; **−4** nếu phần
  còn lại của lời ngắn hơn độ dài cụm tối thiểu. Chọn điểm cao nhất.

Ba tập từ dưới đây là dữ liệu tiếng Việt đã chọn lọc của upstream, trích
nguyên văn (MIT © 2026 liwen16_hub, xem ghi công ở đầu tài liệu):

```
BREAK_BEFORE = và nhưng mà thì là để vì nên rồi khi của cho với ở trong từ
đến tới sau trước còn hay hoặc nếu chứ bởi do lúc thế xong giờ ai mình bạn

NOUN_LEAD = ly cái con chiếc cốc tách bát đôi bộ cuốn quyển tờ gói hộp chai
những các mỗi từng mấy vài nhiều ít người đơn món

NUM_WORDS = không một hai ba bốn năm sáu bảy tám chín mười mươi mốt lăm tư
linh lẻ trăm nghìn ngàn triệu tỷ tỉ rưỡi phần
```

**Vẽ cụm tại thời gian `t`** (tham số chuyển động — thực thi lại trên
Canvas, không theo toạ độ của upstream): cụm đang hoạt động là cụm cuối
cùng có `start ≤ t + 0,04`. Trong cụm, từng từ chỉ hiện khi
`từ.t ≤ t + 0,04`; từ mới hiện **dần trong 0,12 giây** (độ mờ từ nền →
màu chữ theo easing bậc hai, đồng thời trồi lên 10px). Từ khoá tô màu
nhấn và có **gạch chân chạy ra trong 0,25 giây** kể từ lúc chữ xuất hiện.
Cụm rộng hơn bề ngang cho phép thì thu nhỏ cỡ chữ theo tỉ lệ, không cắt
từ. Bố cục của cụm được tính trên **toàn bộ các từ của cụm ngay từ đầu**:
từ chưa tới lúc hiện vẫn giữ chỗ của nó, nên cụm không nhảy vị trí hay
giãn ra khi từ mới xuất hiện — chỉ độ mờ và độ trồi của từng từ thay đổi.
Lý do upstream vẽ phụ đề thẳng vào khung thay vì dùng phụ đề ASS:
kiểm soát được font dấu tiếng Việt và cho gạch chân chạy cùng nhịp chữ —
bản nhà vẽ trên Canvas thì lý do thứ hai vẫn nguyên giá trị. Font phụ đề
phải đủ glyph tiếng Việt (điều kiện của nhà đã có ở mục "Font và tiếng
Việt" trong SKILL.md — không dùng font của upstream).

## Áp vào bước Produce — trình tự kiểm

Khi một dự án bật chế độ đồng bộ này, thứ tự ở bước Produce thành:

1. Đọc giọng như thường lệ, nhưng đầu ra của khâu giọng phải kèm lớp mốc
   từ: xuất `voice.json` theo hợp đồng ở mục điều kiện tiên quyết (nếu
   lời qua phiên âm thì restore về chữ gốc trước — skill
   `vietnamese-pronunciation`).
2. Đặc tả cảnh khai `cue` cho phần tử cần neo theo lời, `keywords` và
   (nếu muốn kiểm soát chặt) `captions` ở cấp cảnh.
3. Lập lịch một cây bút cho từng cảnh → `timeline.json`; chạy kiểm tra
   mật độ, xử lý cảnh báo bằng tách cảnh/giảm phần tử trước khi render.
4. Render: mỗi frame đánh giá tiến độ từ timeline theo `t` của frame;
   karaoke dựng cụm một lần cho cả cảnh, vẽ theo thời gian như mọi phần
   tử khác.
5. Kiểm ở self-check: mở vài thời điểm có cue và đối chiếu hình bắt đầu
   xuất hiện đúng từ đang đọc; xem một đoạn có karaoke ở tốc độ thật.

## Nguồn mốc từ của nhà: công cụ sản xuất word-timing

Renderer của thư viện (Canvas qua Chrome headless, render từng frame)
áp được toàn bộ cơ chế trên về nguyên tắc — tiến độ là hàm của thời gian
khung, karaoke vẽ lên canvas như mọi phần tử khác. Engine giọng của nhà
(Kokoro, VieNeu) không trả mốc từng từ, nên lớp mốc sinh bằng **căn từ
ASR** (đường b): công cụ sản xuất `được lưu kèm trong thư viện cá nhân —
faster-whisper base (SYSTRAN, MIT), CPU int8, offline, model ghim hash.
Nhận audio + file kịch bản, xuất JSON đúng hợp đồng `voice.json` ở mục
điều kiện tiên quyết (`words: [{t, d, w, matched}]`).

Kỷ luật chữ-theo-kịch-bản: chữ hiển thị lấy nguyên văn kịch bản, máy chỉ
cho số giây; từ không khớp nhận dạng được nội suy giữa hai mốc neo kề
(`matched: false`), phủ 100%. Số đo trên audio VieNeu 30,74 giây/140 từ
(25/12/2026): RTF 0,24 trên VM yếu, khớp trực tiếp ~74%, mốc từng chữ
lệch so model small trung bình 29 ms, lệch đầu câu ~0,09 s so khoảng
lặng — đủ cho cue mức cảnh và karaoke, không đủ cho lip-sync. Vận hành:
`được lưu kèm trong thư viện cá nhân

Đường dự phòng khi không chạy được ASR: ước lượng mốc từ khoảng lặng
(đường 3 ở mục điều kiện tiên quyết), sai lệch cỡ 0,06 giây.

## Điểm agent hay đoán sai (của riêng reference này)

- Tưởng engine TTS nào cũng trả mốc từ — Kokoro của nhà không trả; không
  có lớp mốc từ thì đừng hứa cue/karaoke, chỉ có phụ đề tĩnh.
- Tìm cue trên chữ thô chưa chuẩn hoá (còn dấu câu, khác hoa/thường,
  khác dạng Unicode) — không khớp là mất cue lặng lẽ, hình lệch lời mà
  không báo lỗi.
- Cho các phần tử vẽ song song cho "nhanh" — phá kỷ luật một cây bút,
  kết quả trông như hiệu ứng PowerPoint chứ không như tay vẽ.
- Tăng tốc nét quá 2,4 lần để kịp lời thay vì tách cảnh khi kiểm tra mật
  độ báo quá tải.
- Ngắt cụm phụ đề giữa khoảng từ khoá hoặc giữa một số đọc thành chữ;
  hoặc tin cụm chia sẵn mà không kiểm khớp token với lời thật.
- Dùng phụ đề ASS khi cần hiện từng chữ và gạch chân chạy theo chữ —
  ASS không điều khiển được ở mức đó; vẽ thẳng vào khung/canvas.
- Đổi giá trị các hằng số ở bảng lập lịch cho "mượt hơn" theo cảm tính —
  chúng là số tinh chỉnh của upstream; muốn đổi phải đo trên phim thật
  và ghi lại lý do.
