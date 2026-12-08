# Ấn phẩm định kỳ cho kênh Telegram — nguyên mẫu, kỷ luật sourcing, kỷ luật giữ độc giả

Nạp file này khi soạn một **số ấn phẩm định kỳ** cho kênh Telegram (chế độ Ấn phẩm Telegram trong SKILL.md). Nó rút hai mảng của skill `newsletter` trong gói nguồn — sáu nguyên mẫu ấn phẩm và kỷ luật chọn nguồn — và dịch sang thực tế một kênh Telegram deal chuyên đề (Facebook Page là mặt tiền kéo người, kênh Telegram là tài sản giữ người). Phần chiến lược nền tảng/kiếm tiền kiểu Mỹ của bản gốc (bảng giá các nền tảng email, mô hình tài trợ) không mang sang: kênh Telegram kiểu này không sống bằng những cơ chế đó.

Nguyên lý nền: một số ấn phẩm tốt là số mà **cấu trúc của nó đến từ một nguyên mẫu được chọn có chủ đích, nguồn của nó là các trang đã fetch thật, và giọng của nó là giọng kênh** — không bao giờ đến từ một khuôn mẫu câu chữ. Phán đoán nằm ở ba chỗ: nguyên mẫu nào hợp việc của số này, nguồn nào xứng đáng một cú bấm của độc giả, và dữ kiện của chính kênh (số nào được forward, được trả lời, được hỏi lại) nói gì cho số sau.

## Bước 0 — Định dạng kênh (làm một lần, dùng mãi)

Trước số đầu tiên, chốt một file định dạng cho kênh, lưu cùng thư mục kênh:

- **Lời hứa với độc giả, một câu** (số này tồn tại để làm gì cho người đọc).
- **Nguyên mẫu mặc định** và các mục cố định của số, mỗi mục một nhiệm vụ.
- **Nhịp xuất bản** (mấy số/tuần, ngày nào, khung giờ nào) — nhịp là cam kết công khai với độc giả.
- **Độ dài đích** theo nguyên mẫu.
- **Một loại kêu gọi hành động duy nhất** cho mỗi số (trả lời tin, forward cho một người, bấm link deal, tham gia poll…).

Các số sau bắt đầu từ file này. Đổi nguyên mẫu cho một số cụ thể là quyết định nói ra được ("số này đào sâu thay vì tổng hợp vì…"), không phải tuỳ hứng lặng lẽ. Tính nhất quán của *cấu trúc mục* là thứ huấn luyện độc giả biết tìm gì ở đâu; sự lặp lại của *câu chữ* (cùng câu mở, cùng câu chuyển, cùng câu kết) là mốc khuôn mẫu phải tránh — đối chiếu với 2 số gần nhất trước khi giao: hai số liên tiếp mở bằng cùng một chiêu là phải đổi số này.

## Sáu nguyên mẫu — dịch sang Telegram

Chọn nguyên mẫu theo **việc số này làm cho độc giả**, không theo thói quen. Telegram khác email ở ba điểm phải nhớ khi dùng các nguyên mẫu: độc giả đọc trong ứng dụng nhắn tin nên đơn vị là *tin* (một số có thể là một chuỗi 3–8 tin đăng liên tiếp trong vài phút, hoặc một tin dài duy nhất khi nguyên mẫu cần liền mạch); không có "tỉ lệ mở" đáng tin — tín hiệu thật là lượt xem (views), forward, trả lời và câu hỏi gửi về; và độc giả đến/rời kênh không ma sát (tham gia và rời đều một chạm), nên mỗi số phải tự nó xứng đáng.

### 1. Tổng hợp tuần (Roundup)
- **Việc của độc giả:** "Cập nhật cho tôi những gì quan trọng trong lĩnh vực này từ số trước, bằng phán đoán tôi tin."
- **Cấu trúc:** một tin mở định hướng (1–2 câu về sợi chỉ xuyên suốt tuần, nếu có) → mục chính (diễn biến quan trọng nhất, được 3–5 lần dung lượng của mọi mục khác: chuyện gì xảy ra, vì sao quan trọng với độc giả này, nhận định của kênh) → 3–6 mục thân (mỗi mục: chuyện gì xảy ra trong 2–3 câu + **một câu nhận định** — câu nhận định là sản phẩm, phần tóm tắt chỉ là hàng hoá) → tin ngắn một dòng cho việc đáng biết mà không đáng bàn → một kêu gọi hành động duy nhất ở cuối.
- **Tỉ lệ:** ~50/50 sự kiện tuyển chọn và nhận định gốc. Mục nào cũng phải có "take" (quan điểm riêng của kênh).
- **Nhịp/độ dài:** hợp nhất với nhịp tuần; tổng tương đương 800–1.500 từ chia theo tin.
- **Kiểu chết:** danh sách phẳng mọi tin nặng như nhau và không quan điểm — không phân biệt được với một feed tự động. Không xếp hạng được các mục nghĩa là chưa có quan điểm; quay lại chọn nguồn.

### 2. Đào sâu (Deep-dive)
- **Việc của độc giả:** "Dạy tôi một thứ kỹ đến mức tôi làm được trong tuần này."
- **Cấu trúc:** câu hỏi chính xác số này trả lời (nêu sớm, cụ thể — số đào sâu mạnh nhất có hình dạng câu hỏi: một câu hỏi thật của độc giả hoặc một tình huống khán giả đang ở trong đó) → cái giá/vì sao câu trả lời quan trọng và dành cho ai (cho phép người đọc sai đối tượng tự rời đi — đó là quà cho họ và là móc cho đúng người) → khung trả lời 3–5 thành phần có tên, mỗi thành phần: giải thích + một ví dụ cụ thể → phần áp dụng (các bước, một ví dụ làm thật, hoặc một quy tắc quyết định — thiếu phần này, số đào sâu thành bài luận: độc giả gật gù rồi không làm gì) → vật phẩm mang về (mẫu, checklist, đoạn prompt chép được — phần được forward nhiều nhất của nguyên mẫu này) → nén lại trong 2–3 câu cho người đọc lướt.
- **Tỉ lệ:** 90%+ nội dung gốc; nguồn ngoài xuất hiện làm bằng chứng, không làm nội dung.
- **Nhịp/độ dài:** 1.500–3.000 từ tương đương; tuần một số hoặc hai tuần một số — nguyên mẫu này không sống sót ở nhịp hằng ngày.
- **Kiểu chết:** bản khảo sát — phủ một chủ đề thay vì trả lời một câu hỏi. Tiêu đề mà thêm được ": tổng quan" vào cuối là phải bắt đầu lại từ một câu hỏi sắc hơn.
- **Ứng dụng trực tiếp cho kênh deal chuyên đề:** số đào sâu là nơi biến một deal/công cụ thành hướng dẫn dùng thật (đăng ký thế nào, tận dụng ra sao, bẫy ở đâu) — đây là thứ khiến kênh khác một kênh chỉ đăng link.

### 3. Tâm sự cá nhân (Personal essay)
- **Việc của độc giả:** "Cho tôi một góc nhìn không lấy được ở nơi khác, từ một người tôi đang dần quen."
- **Cấu trúc:** khoảnh khắc (một cảnh, một quan sát, một lần thừa nhận cụ thể — có ngày, có nơi, có con số) → bước ngoặt (chỗ cái riêng thành cái chung, luận điểm nói thẳng) → lập luận (vì sao người viết tin thế, xử lý trung thực cả phản ví dụ — lý luận ngôi thứ nhất là thể loại này; trung lập hoá giết nó) → trao lại (một câu hỏi để ngẫm, một cách nhìn lại, hoặc một thử nghiệm nhỏ — 1–3 câu hỏi sắc, không phải 5+) → nén trong 1–2 dòng.
- **Tỉ lệ:** 100% gốc. Không mục link: link làm loãng sự thân mật, tài sản của nguyên mẫu này.
- **Nhịp/độ dài:** 800–2.000 từ; trên Telegram nên là một tin dài liền mạch hoặc tối đa 2–3 tin, không xé vụn.
- **Kiểu chết:** nhật ký — khoảnh khắc không có bước ngoặt. Người lạ không nói được câu chuyện quan trọng ở chỗ nào là số chưa xong. Kiểu chết thứ hai: sâu sắc mượn (trích dẫn và châm ngôn làm thay việc của luận điểm).

### 4. Tuyển link (Curated links)
- **Việc của độc giả:** "Bạn đọc hết rồi nên tôi khỏi đọc. Chỉ cho tôi thứ đáng thời gian, và nói vì sao."
- **Cấu trúc:** tin mở 1–2 câu về đợt này (có tuần nên bỏ qua) → mục chủ lực (một mục đáng giá cả số, bình luận dài nhất: nó là gì, nhận định của kênh, ai nên hành động) → các mục gom theo *việc người đọc sẽ làm* (để đọc / để thử / để xem), mỗi mục: link + 1–2 câu bình luận **cộng thêm điều nguồn không nói** → kết bằng một kêu gọi duy nhất (thường là "trả lời tin này bằng thứ mình bỏ sót" — câu trả lời là vàng cho kênh).
- **Tỉ lệ:** ~30% gốc theo số chữ, 100% gốc theo giá trị. **Việc chọn chính là sản phẩm.**
- **Nhịp/độ dài:** 500–1.200 từ; tuần hoặc ngày đều được.
- **Kiểu chết:** bãi link — mục không có bình luận, hoặc bình luận nhắc lại tiêu đề. Link thì độc giả lấy ở đâu cũng được; họ ở lại kênh vì cái "vì sao là mục này".

### 5. Bản tin nhanh (News briefing)
- **Việc của độc giả:** "Cho tôi cập nhật trong năm phút, và nói nó có nghĩa gì — ngày nào cũng vậy hoặc gần vậy."
- **Cấu trúc:** dòng đầu (một câu về chuyện lớn nhất — toàn bộ số đối với người đọc lướt) → chuyện chính (sự kiện nói thẳng 2–4 câu + một dòng "vì sao quan trọng" đóng khung cho quyết định của *khán giả này*, không phải công chúng chung) → tầng hai (2–4 chuyện ở nửa độ sâu của chuyện chính, cùng hình dạng: sự kiện rồi hệ quả) → tin vắn một dòng (khối lượng sống ở đây để phần trên được sạch) → một mục cố định khép số (con số của ngày, một poll, một công cụ đáng thử — một khe nhỏ độc giả học cách chờ đợi; thói quen là toàn bộ mô hình kinh doanh của nguyên mẫu này).
- **Tỉ lệ:** 70% sự kiện / 30% hệ quả. Dòng hệ quả là bắt buộc cho mỗi chuyện: sự kiện không hệ quả là hãng thông tấn, không phải kênh của mình.
- **Nhịp/độ dài:** 500–1.000 từ; hằng ngày đến 3 lần/tuần. Bản tin "tuần" trượt thành tổng hợp — chọn đúng nguyên mẫu.
- **Kỷ luật chữ:** chỉ in đậm **một** mệnh đề gây ngạc nhiên nhất trong mỗi chuyện (đậm hết = không đậm gì); mỗi chuyện kết bằng một dòng kết luận tự đứng được cho người đọc lướt.
- **Kiểu chết:** tin trơn — khung của chuyện nào cũng vừa mọi kênh khác. Không đóng khung lại được cho khán giả này thì cắt chuyện đó.

### 6. Lai (Hybrid)
- **Việc của độc giả:** "Một ý đáng nghĩ, cộng các link đáng biết của tuần. Nếu chỉ giữ một kênh, tôi giữ kênh này."
- **Cấu trúc:** phần gốc (một đào sâu hoặc tâm sự rút gọn 500–900 từ theo cấu trúc tương ứng) → **đường nối nhìn thấy được** (một tin ngăn cách rõ — độc giả phải biết họ đang đổi chế độ; trộn hai nửa vào nhau làm cả hai cùng đục) → phần link (3–6 mục theo cấu trúc tuyển link, có bình luận) → một kêu gọi duy nhất, gắn vào nửa quan trọng hơn của tuần này.
- **Tỉ lệ:** ~60/40 gốc/tuyển, co giãn theo tuần — cấu trúc này hấp thụ được một tuần mỏng ở một phía, đó là lý do người vận hành một mình cuối cùng thường về đây.
- **Nhịp/độ dài:** 1.000–1.800 từ; nhịp tuần.
- **Kiểu chết:** hai nửa tầm thường. Nguyên mẫu lai tha thứ mất cân bằng nhưng không tha thứ sự phẳng lặng: mỗi tuần, một nửa phải đủ mạnh để gánh cả số một mình. Không nửa nào đạt thì cắt một nửa, đừng độn cả hai.

**Quy tắc chéo mọi nguyên mẫu:** nhất quán là ở cấu trúc, không ở câu chữ (mục cố định giữ ổn định nhiều tháng; câu mở/câu chuyển/câu kết lặp lại là mốc khuôn mẫu); luôn đặt phần tốt nhất lên đầu — "dẫn dắt dần tới" chỉ dành cho vòng cung bên trong bài tâm sự, không bao giờ cho thứ tự của số; chọn nguyên mẫu theo việc của độc giả, rồi để dữ kiện của chính kênh (mục nào được forward/trả lời/hỏi lại) điều chỉnh *tỉ lệ* trước, đổi nguyên mẫu sau.

## Kỷ luật sourcing — chỉ trích trang đã fetch thật

Áp cho các nguyên mẫu có tuyển chọn (tổng hợp, tuyển link, bản tin nhanh, nửa link của nguyên mẫu lai). Đào sâu và tâm sự bỏ qua phần này trừ khi cần kiểm chứng một khẳng định cụ thể.

- **Nguồn gốc thắng nguồn tổng hợp.** Link tới bài gốc: thông báo chính thức, changelog, bài nghiên cứu, bài báo gốc — không link bài blog tóm tắt lại chúng. Gặp nguồn tổng hợp thì lần theo nguồn gốc nó trích.
- **Không bao giờ trích một trang chưa fetch.** Không mục nào vào số từ trí nhớ, không mục nào chỉ từ đoạn trích kết quả tìm kiếm. Fetch không được thì mục đó không vào số. Mỗi mục khi thu thập ghi lại: tiêu đề như đã đăng · đường link của trang thật đã fetch · ngày đăng trên trang ("không ghi ngày" nếu không có) · loại nguồn (gốc / đưa tin / tổng hợp) · tóm tắt 2 câu bằng lời của mình · một câu "vì sao quan trọng" đóng khung cho khán giả này · cờ "ai cũng sẽ đăng" (mọi kênh cùng lĩnh vực đều đưa tin này).
- **Kiểm ngày mọi mục.** Một mục "tuần này" mà thực ra bốn tháng tuổi đốt niềm tin nhanh hơn một lỗi chính tả. Trang không ghi ngày cần một nguồn thứ hai đỡ trước khi vào số.
- **Bỏ qua thứ ai cũng có, hoặc thắng nó bằng góc.** Mục bị gắn cờ "ai cũng sẽ đăng" chỉ xứng một khe khi kênh có góc mà kênh khác không có; còn lại, một phát hiện ít người biết mà đúng việc độc giả đáng giá hơn.
- **Bài kiểm forward:** "Mình có gửi đúng một link này cho một người bạn giỏi trong lĩnh vực không?" Mục "cũng được" bị cắt, kể cả khi điều đó để lại 4 link thay vì 6.
- **Ghi công đúng cách:** link về nguồn gốc, nêu tên tác giả/phóng viên khi biết, tóm tắt bằng lời của mình, đánh dấu tường phí "(sau tường phí, đáng đọc)". Bình luận phải cộng thêm điều nguồn không nói — link cộng tiêu đề nhắc lại là RSS, không phải tuyển chọn.
- Trong ghi chú của số, nói một câu số này dựa trên cái gì ("Dựa trên 9 trang đọc trực tiếp ngày …"). Nếu không truy cập được web, nói rõ các mục đến từ kiến thức có sẵn và hỏi trước khi xuất bản một định dạng dựa trên nguồn ở tình trạng đó.

## Kỷ luật giữ độc giả trên Telegram

- **Nhịp là lời hứa.** Đăng đúng ngày/giờ đã chốt ở file định dạng; thà giảm nhịp xuống mức giữ được còn hơn đăng dồn rồi im lặng hai tuần. Độc giả rời kênh lặng lẽ nhất sau những khoảng im lặng không giải thích — nếu phải nghỉ, một tin ngắn nói rõ và hẹn ngày trở lại.
- **Đọc số của chính kênh sau mỗi số:** lượt xem theo thời gian (số đạt bao nhiêu % độc giả trong 24 giờ đầu), forward (tín hiệu giá trị mạnh nhất trên Telegram), trả lời và câu hỏi gửi về, tăng/giảm thành viên ròng sau số. Ghi các số này vào ghi chú của số và chuyển phát hiện ổn định qua 3+ số thành learnings cho `performance-review` ghi sổ (skill này đọc learnings, không tự ghi vào sổ của nó). Đừng kết luận từ một số đơn độc.
- **Chủ đề của số không lặp cấu trúc lẫn đề tài:** một số mới không được dùng lại *cả* cấu trúc câu mở *và* chủ đề của một số gần đây. Cùng công thức trên chủ đề mới thì được; cùng công thức trên chủ đề kề nhau hai số liền thì không.
- **Mỗi số một kêu gọi hành động.** Hai kêu gọi là không có kêu gọi nào. Kêu gọi phải là việc độc giả làm được ngay trong Telegram (trả lời, forward, bấm link, bỏ phiếu) — không dẫn ra một quy trình nhiều bước ở nơi khác.
- **Deal và nội dung định kỳ không dẫm nhau:** trên kênh deal, số ấn phẩm là khung giữ người; deal lẻ đăng ngoài số theo kỷ luật kênh ở `references/nen-tang-viet-nam.md`. Số ấn phẩm không biến thành một bao gói lại các deal đã đăng — độc giả nhận ra ngay và định giá số sau thấp đi.
- **Không mua thành viên, không kéo thành viên bằng giveaway lệch lĩnh vực:** độc giả không đúng việc làm hỏng mọi tín hiệu đọc số ở trên và khiến các số sau viết cho sai người.

## Đầu ra của một số

Một file `so-<yyyy-mm-dd>.md` trong thư mục kênh, gồm: phần đầu ngắn (nguyên mẫu, ngày, nhịp, trạng thái nháp), toàn văn số theo đúng thứ tự tin sẽ đăng (đánh dấu ranh giới tin rõ ràng để người đăng chép từng tin), tin ghim cần cập nhật nếu có, và ghi chú cuối file (nguồn đã fetch kèm ngày, mục bị cắt và lý do, số liệu của số trước nếu đã đọc). Số chỉ được đăng sau khi người dùng duyệt văn bản cuối cùng — theo luật đăng bài của SKILL.md, không ngoại lệ.
