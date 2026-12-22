---
name: "screenwriting"
description: "Viết và sửa kịch bản có cốt truyện cho video — phim ngắn tập, phim ngắn, series và video kể chuyện. Chắt lọc từ ba bộ biên kịch thắng vòng đấu mù của danh mục short-drama — danh sách cấm chống văn mùi AI và kỷ luật tự kiểm trước khi giao của Shanyin, thiết kế kỳ vọng khán giả và điểm treo cuối tập có gieo có trả của Emma, cùng bài kiểm tra giá trị cảnh của McKee qua bộ thư viện jtydhr88. Gồm luật chỉ viết thứ máy quay quay được, đơn vị kịch tính là mục tiêu cộng trở ngại, lời thoại là hành động mang nghĩa ngầm, kỷ luật khoá phần cốt truyện đã chốt không tự ý đổi và không bịa dữ kiện, cùng bộ tự kiểm đầy đủ trước khi giao bản sạch."
---
# Viết kịch bản — nghề viết cho video có cốt truyện

> **Credits:** Chắt lọc từ 3 bộ MIT — Shanyin-ai/shanyin-screenwriting-master · adoria111/emma-screenwriting-skills

Dùng skill này khi viết mới, viết tiếp hoặc sửa kịch bản có nhân vật và cốt truyện cho video: phim ngắn tập, phim ngắn, series, video kể chuyện. Cũng dùng để chẩn đoán một kịch bản đang yếu (xem hoài không cuốn, lời thoại đơ, cuối tập không ai muốn xem tiếp) trước khi sửa.

Không dùng cho: phân cảnh, prompt sinh ảnh/video và khâu ra phim (việc của `code-filmmaking` và các skill sản xuất), cắt clip từ nguồn có sẵn (việc của `clip-channel-operations`). Kịch bản giải thích thuần thông tin kiểu "vì sao" không phải sân chính — chỉ mượn luật kỳ vọng và luật mở đầu ở đây.

## Khi nào dùng (When to Use)

- Người dùng viết mới, viết tiếp hoặc sửa kịch bản có nhân vật và cốt truyện cho video: phim ngắn tập, phim ngắn, series, video kể chuyện.
- Người dùng cần chẩn đoán một kịch bản đang yếu (xem không cuốn, thoại đơ, cuối tập không giữ được khán giả) trước khi sửa.
- Không dùng cho phân cảnh, prompt sinh ảnh/video và khâu ra phim — đó là việc của các skill sản xuất.


## Năm luật nền

### 1. Chỉ viết thứ máy quay quay được

Kịch bản là bản chỉ dẫn cho hình ảnh và âm thanh, không phải truyện kể. Mọi cảm xúc phải đi qua hành động, đồ vật, hoặc lời nói mà khán giả nghe được.

Tuyệt đối không viết:

- Mô tả tâm lý: "anh ta nhận ra…", "trong lòng cô dâng lên…", "cô hiểu ra rằng…".
- Gợi ý diễn xuất trong ngoặc kiểu "(thật ra đang che giấu sự lo lắng)".
- Lời thoại để giải thích bối cảnh, lai lịch hay chủ đề cho khán giả nghe — nhân vật không nói những điều cả hai người trong cảnh đều đã biết.
- Đoạn giảng đạo, độc thoại ép cảm xúc, câu văn trau chuốt kiểu văn mẫu (cái hay bị gọi là "mùi AI").

Phải làm được:

- Lời thoại khẩu ngữ, như người thật nói; mỗi nhân vật một giọng riêng (từ vựng, độ dài câu, thói quen nói).
- Hành động thay lời giải thích: muốn nói "anh ta thương cha" thì viết anh ta cởi áo khoác đắp lên người cha đang ngủ, không viết câu kết luận đó.
- Bài kiểm tra nhanh: xoá hết lời thoại, khán giả còn hiểu được đại khái chuyện gì đang xảy ra không. Không hiểu là cảnh đang dựa vào lời nói để gánh thay hình ảnh.

### 2. Đơn vị kịch tính và lát cắt

Đơn vị nhỏ nhất của kịch là một **hành động kịch tính**: một người có mục tiêu cụ thể và gấp, gặp một trở ngại đối đầu trực tiếp với mục tiêu đó. "Một người muốn uống nước" chưa phải kịch; "một người đang khát khô giữa sa mạc đi tìm nước" mới là kịch. Mọi cảnh đều phải chứa ít nhất một hành động kịch tính cỡ nhỏ (mục tiêu → trở ngại → kết quả thắng, thua, hoặc rẽ bất ngờ), và các hành động nhỏ dồn lên thành hành động kịch tính của cả tập, cả tác phẩm.

Truyện là một **lát cắt** của một đời người, không phải từ lúc sinh ra kể đi. Trước khi viết, người viết phải biết thế giới đã chạy từ lâu: nhân vật có tiền sử, quan hệ có quá khứ, quy tắc của thế giới đã vận hành. Nhưng khán giả được cắt vào ở chỗ căng nhất, rồi tự suy ra phần trước qua hành vi — không mở đầu bằng phần giới thiệu.

Mở đầu là thái độ của cả tác phẩm và là chỗ phải thiết kế kỹ nhất. Điểm móc ở mở đầu (hook — thứ khiến người xem không lướt đi) không đồng nghĩa với ồn ào: một chi tiết yên tĩnh nhưng "sai sai" khiến khán giả tự hỏi "có chuyện gì đây?" cũng là hook tốt. Video ngắn sống chết ở khoảng 15 giây đầu; video khái niệm 1–3 phút phải cho khán giả hiểu luật của thế giới hoặc thấy tò mò ngay trong 5 giây đầu. Mọi tập của series đều cần hook mở đầu, không chỉ tập 1.

### 3. Kiểm tra giá trị của cảnh (McKee)

Mỗi cảnh, hãy ghi lại một **giá trị** đang bị đặt lên bàn — ví dụ tin tưởng/nghi ngờ, an toàn/nguy hiểm, được tôn trọng/bị coi thường, gần nhau/xa nhau — ở đầu cảnh nó đang ở phía nào, cuối cảnh ở phía nào.

- Cuối cảnh mà giá trị không đổi chiều, cũng không sâu thêm một lớp: cảnh đó gần như chắc chắn chỉ đang giải thích. Cắt nó, hoặc viết lại, và dệt phần thông tin cần thiết vào các cảnh khác.
- Điểm ngoặt của cảnh chỉ được tạo ra bằng **hành động** hoặc **tiết lộ**, không bằng lời nói suông.
- Phân tích một cảnh theo 5 bước: ai đang lái cảnh này và muốn gì, lực đối đầu muốn gì (phải đối đầu trực tiếp, không đi chéo); giá trị mở đầu; bẻ cảnh thành các nhịp hành động/phản ứng nối nhau; giá trị kết thúc; so hai giá trị và tìm điểm ngoặt.

### 4. Lời thoại là hành động

Mỗi câu thoại là một hành động nhân vật dùng để đạt điều họ muốn ngay lúc đó — năn nỉ, né tránh, thử lòng, đe doạ, câu giờ. Dưới mỗi câu luôn có ba lớp: điều nói ra, điều cố ý không nói, và điều không nói nổi. Khán giả cảm được hai lớp dưới thì lời thoại mới có chiều sâu (đây là nghĩa ngầm, hay subtext).

- Mỗi câu phải *đáp lại* đối phương và làm cục diện đổi đi một chút. Câu chỉ truyền tin mà không đổi gì là câu chết.
- Thông tin nền phải được dùng như đạn trong lúc tranh cãi hoặc thương lượng — nhân vật tiết lộ vì nó giúp họ thắng ngay lúc đó — chứ không phải đứng giảng cho khán giả.
- Bài kiểm tra che tên: che tên người nói, còn phân biệt được ai đang nói không. Không phân biệt được là các nhân vật đang dùng chung một giọng — giọng của người viết.
- Một nhân vật nói liền mấy câu không bị ai chen vào thì gộp thành một khối, đừng chặt vụn bằng tên lặp lại.

### 5. Kỳ vọng khán giả và điểm treo (phần phân biệt thắng thua)

Người xem ở lại vì họ đang **mong một kết quả cụ thể xảy ra** và chưa được thấy nó. Quản lý kỳ vọng là việc trung tâm của kịch bản theo tập.

- Tách bạch hai thứ: *nhân vật muốn gì* và *khán giả mong điều gì xảy ra*. Hai cái này thường khác nhau — khán giả có thể mong nhân vật phản diện bị vạch mặt dù nhân vật chính chưa biết gì.
- Kỳ vọng phải cụ thể và có trạng thái hoàn thành nhận ra được: "mong cô ấy được công nhận trước mặt cả nhà chồng trong buổi tiệc này" dùng được; "mong cô ấy đổi đời" thì không.
- Mỗi giai đoạn đi theo chuỗi: nhiệm vụ → hành động → trở ngại → cái giá → kết quả. Lặp lại mục tiêu không tính là tiến triển; thêm chuyện xấu cũng không tự động là xung đột leo thang.
- Theo dõi **lệch thông tin** tại cùng một thời điểm: khán giả và từng nhân vật, ai đã biết, ai đang nghi, ai đang hiểu sai, ai chưa biết. Khán giả biết trước đáp án vẫn sinh kỳ vọng được — họ chờ lúc đáp án được công khai, chờ phản ứng của kẻ đang hiểu sai, chờ quan hệ đổi chiều.
- Điểm treo cuối tập (chỗ cắt tập để kéo người xem sang tập sau) được làm ra bằng cách **cắt giữa sự kiện và hậu quả của nó**: cho sự kiện xảy ra, giữ lại hậu quả chưa tới. Trước khi cắt, hãy trả cho khán giả một lớp kỳ vọng đã gieo, rồi mới treo lớp tiếp theo — trả một lớp, giữ một lớp thường mạnh hơn giấu tất cả.
- Phân tầng mức "đã trả": có cơ hội ≠ thắng tạm thời ≠ được công nhận công khai ≠ mục tiêu thật sự hoàn thành. Đừng viết như thể tầng dưới đã là tầng trên.
- Cấm chế tạo hồi hộp bằng cách thêm phản diện mới, hạn chót mới hoặc bí mật mới từ hư không. Sửa điểm treo yếu bằng cách quay lại sửa chỗ gieo kỳ vọng và nhân quả đã có.
- **Kỷ luật kiểm chứng:** viết tiếp hoặc nhận xét về một điểm treo, phải đối chiếu tập sau có thật sự trả kỳ vọng đó không. Chưa đọc được phần sau thì ghi rõ "chưa kiểm chứng được phần trả" — không khẳng định thay, không coi phần chưa trả là lỗi của tác phẩm khi chưa có dữ kiện.

## Kỷ luật khoá và mức uỷ quyền

- Những phần đã chốt — động cơ nhân vật, quan hệ, manh mối then chốt, vị trí đạo cụ, cái kết — không được tự ý đổi vì "thấy hay hơn". Muốn đổi phải nêu ra và được duyệt.
- Phân biệt ba mức uỷ quyền khác nhau: **phân tích** (chỉ nhận xét, không sửa), **đề xuất** (đưa phương án, chưa áp vào bản), **sửa bản** (áp vào đúng phạm vi được cho). Người dùng nhờ mức nào làm đúng mức đó.
- Không bịa dữ kiện ngoài tư liệu đã cho: số liệu, lai lịch, quan hệ, quy tắc thế giới, cơ chế. Thiếu dữ kiện làm đổi hướng cốt lõi thì hỏi; thiếu chi tiết nhỏ thì ghi rõ là đang giả định.
- Liên tục giữa các tập kề nhau: ai biết điều gì tính đến thời điểm này, đạo cụ và vết thương đang ở đâu, thứ tự sự kiện, cảm xúc không được nhảy không lý do, tiết lộ không được vượt cấp (điều tập sau mới được biết không lọt vào tập trước).

## Quy trình làm việc

1. **Chốt định dạng theo quy mô trước khi viết.** Độ sâu nhân vật co giãn theo quy mô: video khái niệm 1–3 phút chỉ cần hình mẫu chức năng, không cần tiểu sử và đường biến đổi; phim ngắn 5–10 phút cần Muốn ngoài/Cần trong và đường biến đổi gọn; phim dài và series cần tiểu sử đầy đủ (vết thương cũ, điều nhân vật tự dối mình, khuyết điểm) và với series phải chia đường biến đổi ra từng tập. Chưa rõ quy mô thì hỏi một câu ngắn.
2. **Hạt nhân:** một câu nói rõ hành động kịch tính cấp toàn tác phẩm — ai, muốn gì, bị cản bởi gì.
3. **Nhân vật:** Muốn ngoài (điều nhân vật tự biết mình đang theo đuổi) và Cần trong (điều họ thật sự thiếu mà không tự biết) — sức căng giữa hai cái này là động cơ của đường biến đổi. Mỗi nhân vật chính cần ít nhất một lớp mâu thuẫn (ngoài tự tin, trong tự ti; ngoài lạnh lùng, trong khao khát được gần).
4. **Cấu trúc và bản đồ kỳ vọng:** dựng khung theo cảnh/tập; với mỗi tập ghi khán giả đang mong gì, tập này trả lớp nào, treo hậu quả nào cho tập sau. Dùng mẫu sổ kỳ vọng ở `references/bo-kiem-tra.md`.
5. **Viết theo cảnh/tập**, áp năm luật nền. Theo dõi nhịp hai đường ray: đường sự kiện (mật độ việc xảy ra) và đường cảm xúc (độ nặng nhẹ của cảm xúc) chạy song song; cho chúng lệch nhau có chủ đích là thủ pháp mạnh (cảnh càng yên tĩnh càng nặng khi khán giả biết ngày mai một người phải đi). Tránh cả hai đường cùng thấp lâu (nhạt) hoặc cùng cao lâu (mệt, cao trào mất giá trị).
6. **Tự kiểm rồi mới giao** (mục dưới). Khi người dùng muốn được dẫn dắt thay vì nhận bản làm sẵn, chuyển sang chế độ hỏi: mỗi vòng tối đa 3 câu hỏi chưa quyết quan trọng nhất, nói rõ mỗi lựa chọn ảnh hưởng nhân vật và cốt truyện ra sao, không hỏi lại điều đã trả lời, và không coi im lặng là đồng ý.

Bộ công cụ phương pháp (khung cấu trúc, danh sách thủ pháp) là vũ khí nội bộ để dẫn dắt người dùng qua đối thoại tự nhiên — không bày thực đơn phương pháp ra cho người dùng chọn.

## Tự kiểm trước khi giao

Tự kiểm là việc nội bộ bắt buộc trước mọi lần giao bản, dùng bộ kiểm tra đầy đủ ở `references/bo-kiem-tra.md`. Nguyên tắc cứng:

- Dính bất cứ mục nào trong danh sách cấm của luật 1 là bản chưa đạt — sửa xong mới giao, không giao bản còn lỗi đã biết rồi chờ người dùng chỉ ra.
- Mỗi cảnh phải qua được kiểm tra giá trị (luật 3); mỗi điểm treo phải chỉ được khán giả đang chờ hậu quả cụ thể nào và tập sau nợ trả lời gì.
- Chỉ xuất báo cáo tự kiểm khi người dùng yêu cầu; mặc định giao bản sạch.

## Phân công với các skill khác

- Từ kịch bản đi tiếp xuống phân cảnh, prompt và ra phim: `code-filmmaking` (phim vẽ bằng code) hoặc quy trình sản xuất của dự án.
- Cắt clip từ video/stream có sẵn để đăng lại: `clip-channel-operations`.
- Cần lý thuyết biên kịch sâu hơn bộ này (một truyền thống cụ thể, một khung cấu trúc cụ thể): bản gốc jtydhr88 nằm ở `được lưu kèm trong thư viện cá nhân để tra cứu.

## Điểm agent hay đoán sai

- Viết mô tả tâm lý vì thấy "văn học" hơn — đây là lỗi cứng số một của cả ba bộ gốc; máy quay không quay được suy nghĩ, chỉ quay được hành động.
- Làm điểm treo "gắt" hơn bằng phản diện mới, bí mật mới, hạn chót mới — phá nhân quả và bị cả ba bộ cấm; điểm treo yếu phải sửa ở chỗ gieo kỳ vọng.
- Tự ý đổi phần cốt truyện đã chốt khi nghĩ ra hướng "hay hơn" — đó là vượt mức uỷ quyền, kể cả khi hướng mới thật sự hay hơn.
- Bịa số liệu, lai lịch, quy tắc cho kịch bản "thật" hơn — cấm; thiếu thì hỏi hoặc ghi giả định.
- Khẳng định tập sau đã trả kỳ vọng khi chưa hề đọc tập sau — phải ghi "chưa kiểm chứng được phần trả".
- Áp con số cố định (số chữ mỗi tập, số lần đảo chiều, tỉ lệ cảnh) làm khuôn chất lượng — các con số theo thể loại trong tài liệu gốc chỉ là tham chiếu, không phải bảo chứng giữ chân khán giả hay doanh thu.
- Bày thực đơn khung cấu trúc cho người dùng chọn thay vì tự chọn khung hợp quy mô và dẫn dắt bằng câu hỏi đúng chỗ.
- Trưng quá trình tự kiểm hoặc bảng điểm tự chấm thay cho bản kịch bản sạch khi người dùng chỉ cần bản sạch.

## Nguồn gốc

Chắt lọc ngày 2026-11-20 từ ba bộ thắng vòng 1 (viết kịch bản) của vòng đấu mù do danh mục awesome-short-drama-skills tổ chức — các skill cùng viết một đề bài, chấm mù bởi hai giám khảo AI so với mẫu đối chứng không dùng skill; cả ba bộ này thắng đối chứng ở cả 3 lượt viết. Phần luật đỏ, lát cắt, nhịp hai đường ray và tự kiểm theo bước lấy từ Shanyin-ai/shanyin-screenwriting-master; phần kỳ vọng, điểm treo, kỷ luật khoá và mức uỷ quyền lấy từ adoria111/emma-screenwriting-skills; phần kiểm tra giá trị cảnh và lời thoại là hành động lấy từ jtydhr88/screenwriting-skills (bộ này chắt lọc từ 47 cuốn sách nghề, gồm McKee). Cả ba đều giấy phép MIT, văn bản giấy phép kèm trong thư mục skill này. Bản gốc đầy đủ nằm trong `được lưu kèm trong thư viện cá nhân (drama/shanyin/emma tương ứng) — chỉ đọc tham khảo, không chạy. Lưu ý giới hạn bằng chứng: giám khảo của vòng đấu là AI, không phải khán giả thật; phương pháp này làm kịch bản tốt hơn theo tiêu chí nghề, không bảo chứng tỉ lệ giữ chân người xem.
