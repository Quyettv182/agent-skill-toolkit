> Nguồn lát cắt: svenkatreddy/universal-video-skills (MIT, ghi công "Smarty") — thích nghi 2026-12-02 theo CHAT-LOC-lo-muse-video-2026-12-02.md
> Phần kỹ thuật viết thoại ở mục 4 có nguồn bổ sung: masonmosen/muse-video-prompt-skill (MIT) — chỉ lấy kỹ thuật viết, ghi tại chỗ.

# Thoại và âm thanh — viết, thu, phụ đề, trộn

## 1. Nguyên tắc nền: âm thanh sinh sẵn là bản nháp

Model video AI ngày càng làm âm thanh tốt hơn, nhưng "tốt hơn" vẫn nghĩa là không đáng tin: thoại rơi sai
nhịp, khẩu hình (lip sync — sự khớp giữa chuyển động miệng và tiếng nói) không khớp, âm thanh môi trường là
đoán mò.

Mặc định chuyên nghiệp là: **coi âm thanh do model sinh là bản nháp (scratch track), và hoàn thiện âm thanh
ở hậu kỳ.** Lên kế hoạch như vậy ngay từ đầu thì không bao giờ thất vọng; dựa hẳn vào âm thanh gốc của model
thì sớm muộn cũng thất vọng.

Chương này gồm: viết thoại, kỹ thuật ghi thoại vào prompt, chọn giọng, sinh/thu theo từng câu, phụ đề, và
mix (trộn âm thanh — cân bằng thoại, nhạc, hiệu ứng thành bản cuối).

Hai ranh giới phải nhớ:

- **Phát âm và đọc tiếng Việt thuộc skill `vietnamese-pronunciation`
  của nhà.** Chương này không tự xây tầng phát âm, không tự chế
  cách viết lại phiên âm. Khi lời là tiếng Việt, phần chuẩn hoá
  cách đọc đi qua `vietnamese-pronunciation` trước khi tới bất kỳ
  engine đọc nào.
- **Routing âm thanh** — việc chọn model TTS (text-to-speech —
  chuyển chữ thành giọng đọc) và model nhạc bên ngoài nào cho
  dự án (tuyến Suno/Doubao/MiniMax của muse-video-skill) — thuộc
  **đợt 3**, chưa có trong chương này. Chương này chỉ lo quy
  trình làm việc với giọng đã chọn.

## 2. Quy trình 5 bước

1. **Viết thoại cho tai nghe.** Câu ngắn, từ nói được, canh giờ
   theo beat (xem mục 3). Câu thoại không nói nổi trong số giây
   đã cho thì viết lại câu, không nới thời gian.
2. **Chọn giọng (casting).** Một giọng cho mỗi người nói, khoá
   cho cả dự án — cùng kỷ luật như khuôn mặt. Ghi trước các bẫy
   phát âm (tên riêng, từ bịa) trước khi thu bất cứ thứ gì.
3. **Sinh hoặc thu theo từng câu.** TTS hoặc người thật, một file
   cho mỗi câu, đặt tên có hệ thống. File theo câu giúp quay lại
   và canh lại giờ trở nên dễ dàng.
4. **Phụ đề cho mọi thứ.** File SRT (định dạng phụ đề SubRip —
   file chữ kèm mốc thời gian), canh theo bản cắt cuối (xem
   mục 7). Phụ đề là khả năng tiếp cận, không phải trang trí.
   Phần lớn khán giả xem khi tắt tiếng.
5. **Mix.** Thoại, nhạc, hiệu ứng cân bằng nhau; độ lớn âm thanh
   (loudness) chuẩn hoá theo nền tảng phát hành (xem mục 8).

## 3. Viết thoại nói được

- **Ngắn.** Nhắm dưới 10 từ một câu ở đoạn cắt nhanh, dưới 20 từ
  ở đoạn chậm. Làm phép tính: nói chuyện tự nhiên chạy khoảng
  150 từ một phút, nên clip 8 giây chứa tối đa khoảng 20 từ —
  và đó là nói liền không có khoảng thở.
- **Nói được.** Không câu vẹo lưỡi, không mệnh đề lồng nhau,
  không từ nào phải đánh vần mới hiểu. Câu rút gọn là bạn.
- **Có canh giờ.** Mỗi câu nằm trong một beat:
  `6–8s, MARA (cười rất nhẹ): "Cho một bát. Thêm ớt."`
  Mốc thời gian là một phần của việc viết.
- **Đọc to lên.** Bài kiểm lâu đời nhất và vẫn tốt nhất. Đọc mà
  hụt hơi thì cắt từ.

## 4. Kỹ thuật viết thoại trong prompt

> Nguồn phần này: masonmosen/muse-video-prompt-skill (MIT) —
> chỉ lấy kỹ thuật viết thoại; mọi mặc định ngôn ngữ/giọng địa
> phương của nguồn đều đã cắt, không mang sang.

Khi dự án dùng thoại do chính model video sinh (thay vì thu riêng ở hậu kỳ), cách ghi thoại vào prompt quyết
định phần lớn kết quả. Bốn kỹ thuật của nguồn:

1. **Đặt câu thoại trong dấu ngoặc kép và ghi rõ ngữ khí ngay
   cạnh câu.** Ngữ khí (giọng điệu, cảm xúc khi nói) viết thành
   chỉ dẫn riêng, không để model tự đoán. Ví dụ cấu trúc:
   `Cô nói khẽ: "…sao giờ này mới về."` kèm ghi chú ngữ khí
   kiểu "đuôi câu hơi lên và mềm xuống, nói thong thả".
2. **Ghi yêu cầu khớp khẩu hình thành một câu chỉ dẫn riêng**
   trong prompt, dạng ý: "tiếng nói đồng bộ với hình, khẩu hình
   khớp với câu thoại, không chữ chồng lên hình". Viết tường
   minh thì model mới ưu tiên nó; không viết thì nó là tuỳ chọn
   bị bỏ qua đầu tiên.
3. **Ghi chú riêng cho từ ngữ khí và cách nói.** Kiểu nói mong
   muốn (tự nhiên như nói với bạn, không nhấn nhá cố ý, không
   "diễn") để thành một ghi chú độc lập, không chôn trong câu
   mô tả cảnh.
4. **Một ngôn ngữ thuần cho mỗi clip.** Ngôn ngữ và giọng của
   câu thoại lấy từ brief của dự án (ngôn ngữ do người dùng
   chốt), ghi tường minh trong prompt; không trộn ngôn ngữ
   trong cùng một câu trừ khi kịch bản yêu cầu.

### Tuyên bố trung thực về audio — bắt buộc

Agent viết prompt **không nghe được âm thanh** model sinh ra. Câu thoại có nói đúng chữ không, ngữ khí có
đúng không, âm thanh môi trường có hợp không — agent không tự kiểm chứng được.

Vì vậy khi giao việc có thoại sinh trong model:

- Liệt kê tường minh mục **"âm thanh chờ người dùng kiểm cuối"**
  trong phần giao việc, kèm từng câu thoại cần nghe lại.
- Không viết "thoại đã khớp", "nghe tự nhiên" hay bất kỳ khẳng
  định nào về chất lượng audio mà mình không nghe được.
- Khâu nghe cuối là của người dùng, và phải nói rõ đó là khâu
  của người dùng — không để họ tưởng agent đã kiểm.

## 5. Chọn giọng và sinh theo câu

### Chọn giọng

- **Một giọng cho mỗi người nói, cho cả dự án.** Ghi ID/tên
  giọng vào asset registry (sổ đăng ký tài sản, xem chương
  `nhat-quan-nhan-vat.md`) cạnh nhân vật. Giọng cũng là tài sản.
- **Giọng khớp mặt.** Người phụ nữ 34 tuổi không nhận giọng
  thiếu niên. Hiển nhiên, nhưng giọng mặc định của TTS hay
  nghiêng trẻ và rất dễ chấp nhận mặc định.
- **Lời dẫn và thoại là hai việc khác nhau.** Lời dẫn
  (narration — giọng kể ngoài hình) cần ấm và đều; thoại cần
  tính cách nhân vật. Đừng dùng cùng một giọng cho cả hai trừ
  khi câu chuyện nói vậy.
- **Bẫy phát âm.** Tên người, tên nơi, từ bịa. Kiểm chúng trước.
  Giữ một danh sách phát âm của dự án: từ như viết, và cách
  viết lại mà engine đọc đúng. Cách viết lại chỉ sửa trong
  *đầu vào TTS*, chữ đúng vẫn giữ trong kịch bản và phụ đề.
  Với lời tiếng Việt, danh sách này thuộc quy trình của
  `vietnamese-pronunciation` — dùng skill đó, không tự lập danh sách
  song song ở đây.

### Sinh theo câu

- **Một file cho mỗi câu.** Kiểu `s03-mara-01.wav`,
  `s03-mara-02.wav`. Quay lại là không tránh khỏi; file theo
  câu giúp việc quay lại chính xác từng chỗ.
- **Sinh theo nhịp của dự án.** Câu canh 6–8s thì audio nên rơi
  gần 2 giây, không phải 5 giây. Chỉnh tốc độ hoặc viết lại
  câu. Đừng kéo giãn ở hậu kỳ trừ khi buộc phải thế.
- **Giữ sổ quay lại (retake log).** ID câu, sai ở đâu, đã đổi
  gì. Buổi thu giọng trôi (drift) hệt như khuôn mặt trôi; sổ
  này là tính liên tục của phần tiếng.

## 6. Khẩu hình — nói thẳng về giới hạn

Khẩu hình khớp thật (miệng khớp theo âm vị) vẫn chưa đáng tin trong video AI. Các lựa chọn, theo thứ tự đáng
tin giảm dần:

1. **Không cho thấy miệng.** Lời dẫn phủ trên B-roll (hình phụ
   minh hoạ) không bao giờ lệch.
2. **Để người nói nhỏ trong khung hoặc đang chuyển động.**
   Khoảng cách và chuyển động che lỗi đồng bộ.
3. **Câu ngắn trên cận cảnh.** Hai giây thoại có thể qua được;
   mười giây thì không.
4. **Chấp nhận và thiết kế quanh nó.** Truyện cần thoại dài
   đồng bộ thì đó là shot cho footage thật hoặc hậu kỳ cẩn
   thận, không phải việc chỉnh prompt.

## 7. Phụ đề

Phụ đề cho mọi thứ mình phát hành. Phần lớn khán giả xem tắt tiếng, nhiều người xem bằng ngôn ngữ thứ hai,
và nền tảng ưu tiên video có phụ đề. Đây không phải phần bóng bẩy tuỳ chọn — đây là phân phối.

### Cơ bản về SRT

```
1
00:00:06,000 --> 00:00:08,000
Cho một bát. Thêm ớt.

2
00:00:12,500 --> 00:00:15,000
Đi xa thế này chỉ để ăn mì à?
```

- **Thời gian:** bắt đầu khi câu bắt đầu, kết thúc khi câu kết
  thúc, cộng một nhịp thở. Đừng để phụ đề treo quá khoảng 7
  giây hay loé dưới 1 giây.
- **Độ dài:** tối đa hai dòng, khoảng 42 ký tự một dòng. Tách
  câu dài ở điểm ngắt tự nhiên.
- **Nhãn người nói** chỉ khi cần: `[NGƯỜI BÁN]`, hoặc một dấu
  gạch ngang cho người nói thứ hai. Lời dẫn thường không cần.
- **Gợi ý âm thanh** trong ngoặc vuông cho âm thanh ngoài
  thoại quan trọng: `[mưa to dần]`, `[chuông reo]`. Dùng ít.

### Quy trình phụ đề

1. Khoá bản dựng trước. Phụ đề canh theo bản cắt còn đang
   thay đổi là việc phí công.
2. Chép từ kịch bản, không chép từ audio. Kịch bản là nguồn
   sự thật. Take lệch khỏi kịch bản thì sửa kịch bản.
3. Canh từng cue (mục phụ đề) theo timeline cuối. Phần lớn
   trình dựng và ffmpeg đều gắn được phụ đề vào hình hoặc
   xuất file `.srt` đi kèm.
4. Xem một lần với tiếng tắt, chỉ đọc phụ đề. Truyện còn đứng
   được thì phụ đề đang làm đúng việc của chúng.

### Gắn cứng hay file đi kèm

- **File `.srt` đi kèm (sidecar)** — YouTube, đa số trình
  phát: khán giả bật tắt được, được lập chỉ mục, sống qua các
  lần mã hoá lại. Lựa chọn mặc định.
- **Gắn cứng vào hình (burned-in):** cho nền tảng cắt mất file
  đi kèm, hoặc phụ đề cách điệu là một phần của thiết kế. Gắn
  từ cùng một file SRT để chỉ có một nguồn sự thật.

## 8. Mix — trộn âm thanh

Một bản mix là ba thứ ở đúng mức: thoại nghe rõ, nhạc nâng đỡ, hiệu ứng bán được thế giới trong cảnh. Mọi
thứ còn lại là gu.

### Thứ bậc mức âm lượng

1. **Thoại ở trên cùng.** Luôn nghe rõ, luôn luôn. Nhạc tranh
   với câu thoại thì nhạc thua: hạ nhạc (ducking — tự hạ nhạc
   nền khoảng 6 dB khi có thoại) hoặc cắt nhạc.
2. **Hiệu ứng cho sự thật.** Foley (tiếng động tạo hậu kỳ —
   bước chân, tiếng vải, tiếng đồ vật) và âm thanh môi trường
   là thứ làm footage AI thấy có vật chất: mưa, bước chân,
   tiếng phòng. Video AI thường giao hình câm hoặc môi trường
   nhão; lót hiệu ứng thật bên dưới là nâng cấp độ thật nhanh
   nhất đang có.
3. **Nhạc cho cảm xúc.** Nằm dưới mọi thứ, cảm thấy nhiều hơn
   nghe thấy — cho đến đoạn montage (dãy cảnh nhanh) hoặc
   phần tựa, khi nhạc dẫn.

### Bước thực hành

- **Bắt đầu từ im lặng.** Tắt tiếng mọi âm thanh model sinh
  trước, rồi dựng: thoại → nền môi trường → foley → nhạc. Âm
  thanh sinh sẵn là tài liệu tham khảo, không phải nền móng.
- **Room tone (tiếng phòng nền) là bắt buộc.** Một lớp môi
  trường trung tính dưới toàn bộ bản cắt che mọi điểm nối.
  Thiếu nó, các điểm cắt nghe "tách" rõ.
- **Chuẩn hoá loudness theo nền tảng.** YouTube muốn quanh
  −14 LUFS (đơn vị đo độ lớn âm thanh tích hợp), phát sóng
  −23/−24, mạng xã hội thì mỗi nơi một kiểu. Nhắm −14 và kiểm
  trên loa điện thoại. Nghe được trên loa điện thoại thì nghe
  được ở mọi nơi.
- **Kiểm hai đầu.** Fade in/out (tăng/giảm âm lượng dần) ở đầu
  và cuối bản master — dù chỉ 10 frame — diệt hai âm thanh
  nghiệp dư nhất: mở đầu cụt và đuôi bị cắt.

### Giữ các stem

Stem là bản xuất riêng của từng nhóm âm thanh. Xuất và lưu trữ thoại, nhạc, hiệu ứng thành các stem riêng
cạnh bản master. Khách hàng sẽ đòi bản không nhạc, bản chỉ thoại, hay một bản cắt lại — lúc đó sẽ mừng vì đã
giữ stem.

## 9. Luật không uốn cong

- **Canh giờ cho từng câu.** Mọi câu nói có giờ bắt đầu và kết
  thúc trong beat của shot-brief. Thoại không canh giờ là một
  lời ước.
- **Một giọng cho mỗi người nói, luôn luôn.** Đổi giọng TTS
  giữa dự án là phiên bản bằng tiếng của trôi khuôn mặt.
- **Viết để nói, không viết để đọc.** Đọc to mọi câu trước khi
  sinh. Mình vấp thì TTS cũng vấp.
- **Kiểm bản cắt khi tắt tiếng.** Xem trọn video không tiếng.
  Truyện không đứng nổi thì hình chưa gánh đủ trọng lượng của
  nó.
- **Giữ stem đến phút cuối.** Thoại, nhạc, hiệu ứng tách track
  cho đến bản xuất cuối. Bản mix đã nướng chung thì không sửa
  được nữa.

## Điểm hay đoán sai ở chương này

- Tin âm thanh gốc của model là dùng được vì "nghe có vẻ ổn"
  qua mô tả của người khác: nguyên tắc của chương là coi nó
  như bản nháp và hoàn thiện ở hậu kỳ; và agent không nghe
  được audio — mọi khẳng định về thoại/audio đều phải qua mục
  "âm thanh chờ người dùng kiểm cuối" ở mục 4.
- Tự chế cách viết lại phát âm tiếng Việt ngay trong chương
  này cho nhanh: tầng phát âm tiếng Việt đã có chủ là
  `vietnamese-pronunciation`; tự lập một danh sách song song sẽ tạo
  hai nguồn sự thật và lệch nhau theo thời gian.
- Làm phụ đề trước khi khoá bản dựng, hoặc chép phụ đề từ
  audio thay vì từ kịch bản: cả hai đều tạo việc làm lại —
  phụ đề canh theo bản cắt cuối và chép từ kịch bản, vốn là
  nguồn sự thật.
- Nướng thoại, nhạc, hiệu ứng thành một track duy nhất từ
  sớm cho gọn file: mất stem là mất khả năng sửa; bản không
  nhạc hay bản cắt lại sau này sẽ phải làm lại từ đầu.
