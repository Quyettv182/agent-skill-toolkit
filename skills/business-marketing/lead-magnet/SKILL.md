---
name: "lead-magnet"
description: "Thiết kế và dựng lead magnet: món quà miễn phí có giá trị thật (quiz, máy tính, bản kiểm tra tự động, checklist, sổ tay, bộ prompt/công cụ thời AI) dùng để đổi lấy thông tin liên hệ của khách tiềm năng. Gồm nghiên cứu magnet của đối thủ, 5 bài kiểm ý tưởng trước khi làm (kể cả bài kiểm 'AI tóm tắt được không'), 7 dạng câu móc cho tiêu đề, đặc tả dựng magnet tương tác kèm quy trình QA bắt buộc, và các mẫu cầu nối từ quà miễn phí sang offer trả phí. Dùng khi cần thêm khách tiềm năng/người đăng ký, lên ý tưởng đầu phễu, quyết định tặng gì miễn phí, hoặc dựng quiz/máy tính/công cụ nhỏ/checklist để thu liên hệ cho một shop, một hub công cụ hay một kênh nội dung"
---
# Lead magnet — quà miễn phí đổi liên hệ khách

> **Credits:** boringmarketer/boring-marketing-skills — skill `lead-magnet` · MIT

Lead magnet là **món quà miễn phí có giá trị thật dùng để đổi lấy thông tin liên hệ của khách tiềm năng** — khách để lại email, số điện thoại, Zalo hay tài khoản Telegram, và nhận lại một thứ giải quyết ngay một vấn đề cụ thể của họ. Magnet tốt nhất là thứ khách đang cần *ngay lúc này*, mà việc dùng nó tự nhiên sinh ra nhu cầu với offer trả phí phía sau. Skill này tìm thứ đó bằng nghiên cứu đối thủ thật, soi nó qua 5 bài kiểm trước khi làm, rồi **dựng ra sản phẩm thật** — khi định dạng là tương tác (quiz, máy tính, bản kiểm tra tự động) thì "dựng" nghĩa là một ứng dụng chạy được, vì ngày nay dựng một quiz chạy được không tốn hơn viết một file PDF.

Thuật ngữ dùng trong skill, giải thích lần đầu:

- **Cầu nối (bridge):** cơ chế khiến việc dùng magnet sinh ra nhu cầu với offer trả phí — magnet là bước 1 của thứ bạn bán, bản trả phí là "nhiều hơn, sâu hơn, hoặc làm thay cho bạn". Phải giải thích mới thấy cầu nối thì tức là không có cầu nối.
- **Bài kiểm khả thủ (defensibility test):** câu hỏi "một trợ lý AI có tóm tắt hoặc làm thay thứ này được không?" — magnet chỉ chứa thông tin ai cũng biết sẽ bị AI tóm tắt trong vài giây; magnet bền là magnet cá nhân hoá/tương tác, khan hiếm thật, hoặc là công cụ dùng được.
- **Cổng thu lead (capture gate):** điểm trong trải nghiệm mà khách để lại liên hệ — đặt đúng chỗ (sau khi đã đầu tư công sức, ngay trước kết quả) quyết định phần lớn tỉ lệ chuyển đổi.
- **VoC (Voice of Customer):** ngân hàng ngôn ngữ nguyên văn của khách — câu khách tự nói về nỗi đau của họ, lấy từ `customer-research`. Tiêu đề magnet hay nhất thường là một câu VoC nguyên văn.


## Khi nào dùng, khi nào không

Dùng khi: cần thêm khách tiềm năng hoặc người đăng ký cho một offer có thật; chưa biết nên tặng gì miễn phí ở đầu phễu; đã có ý tưởng magnet và cần kiểm nó trước khi tốn công làm; cần dựng quiz/máy tính/công cụ nhỏ/checklist để thu liên hệ (máy tính giá cho một dịch vụ, generator miễn phí cho một hub công cụ, quà thu lead cho một shop quà tặng).

Không dùng khi: chưa có offer trả phí phía sau để cầu nối trỏ tới (làm magnet trước khi có offer là xây danh sách không đích — quay lại `offers`); việc cần là viết câu chữ bán hàng cho trang đích (đó là `direct-response-copy`); việc cần là dựng trang thu lead (đó là `landing-page` — skill này giao cho nó hook và cầu nối đã chốt); việc cần là phán magnet đã chạy có hiệu quả không (đó là `performance-review`).

## Ranh giới với các skill kề

| Việc | Skill phụ trách |
|---|---|
| Định vị, bối cảnh sản phẩm, giọng thương hiệu mà magnet phải khớp | `product-marketing`, `brand-voice` |
| Offer trả phí phía sau + cổng kiểm chứng lời hứa (claim gate) cho mọi câu chữ của magnet | `offers` |
| Đào ngôn ngữ nguyên văn của khách để chọn chủ đề và hook | `customer-research` |
| Hồ sơ magnet đối thủ đang chạy (bổ trợ pha nghiên cứu dưới đây) | `competitor-profiling` |
| Viết copy cho magnet và trang thu lead | `direct-response-copy` |
| Kiến trúc trang thu lead + khâu dựng trang | `landing-page` (build bằng skill FE của nhà) |
| Chuỗi nuôi dưỡng sau khi có lead | `content-atomizer`, `churn-prevention` |
| Đo hiệu quả magnet sau khi chạy | `performance-review` |

## Ba chế độ chạy

- **Chạy đầy đủ** (mặc định): Pha 1–4. Nghiên cứu → sinh ý tưởng → người dùng chọn → dựng.
- **Dựng thẳng:** người dùng đã biết muốn gì ("dựng cho tôi máy tính giá này", "làm quiz từ ý tưởng 2"). Bỏ qua nghiên cứu và nghi thức ý tưởng; xác nhận 3–4 đầu vào mà việc dựng thật sự cần rồi vào thẳng Pha 4.
- **Chỉ ý tưởng:** người dùng muốn ý tưởng để phản ứng. Dừng sau Pha 3.

## Pha 1 — Hiểu offer

Ba sự kiện chặn mọi thứ phía sau. Lấy từ file bối cảnh sản phẩm trong thư mục goal (theo quy ước của `product-marketing`); chỉ hỏi phần còn thiếu.

1. **Loại hình kinh doanh.** Nó quyết định bể định dạng mặc định và mẫu cầu nối nào áp được — xem `references/mau-cau-noi.md`: sản phẩm thông tin/người sáng tạo, phần mềm (SaaS), dịch vụ/tư vấn/agency, hay dịch vụ địa phương mà khách tìm trên bản đồ. Một hub công cụ là trường hợp lai: phần mềm dạng công cụ, và chính các công cụ miễn phí của nó là magnet tương tác.
2. **Sự chuyển đổi, không phải sản phẩm.** Sau khi mua, đời khách thay đổi điều gì? Magnet trao một phiên bản nhỏ của *chính sự chuyển đổi đó*; magnet nói về một chuyển đổi khác sẽ hút sai danh sách.
Bể định dạng mặc định theo loại hình (điểm bắt đầu, không phải kết luận — Pha 3 mới quyết):

| Loại hình | Bể định dạng ưu tiên | Mẫu cầu nối gốc |
|---|---|---|
| Sản phẩm thông tin / người sáng tạo | Quiz phân khúc, thử thách, hướng dẫn có dữ kiện gốc, buổi làm việc có giới hạn | M1, M2, M3, M5 |
| Phần mềm / công cụ | Công cụ miễn phí, máy tính theo số của khách, tầng miễn phí, bản kiểm tra tự động | S1, S2, S3 |
| Dịch vụ / tư vấn / agency | Bản kiểm tra (thủ công hoặc bằng AI), báo cáo tự động, máy tính ngưỡng | D1, D2, D3 |
| Dịch vụ địa phương | Báo giá tức thì, kiểm sửa-hay-thay, checklist mùa, ước tính trả góp | L1, L2, L3, L4 |
| Khán giả thạo AI (mọi loại hình) | Bộ prompt, gói skill, gói quy trình, agent đóng sẵn, benchmark gốc | `references/magnet-thoi-ai.md` |

3. **Khán giả và độ thạo AI của họ.** Nếu khán giả này làm việc bằng AI, tự động hoá bằng các công cụ nối quy trình, hoặc mua prompt/agent — nạp `references/magnet-thoi-ai.md`. Với khán giả đó, bộ prompt, gói skill, gói quy trình tự động, agent đóng sẵn và bản kiểm tra chấm bằng AI là thứ họ thật sự trao đổi với nhau, và bể ý tưởng thay đổi hẳn. Với khán giả xa AI (dịch vụ địa phương, B2B truyền thống), catalog cổ điển trong `references/mau-cau-noi.md` vẫn thắng.

Nếu ngân hàng VoC của sản phẩm đã có (từ `customer-research`), nó gọi tên chủ đề magnet tốt hơn mọi buổi động não: nỗi đau có tần suất cao nhất và cường độ cao nhất ở nhóm "đã nhận thức được vấn đề" thường chính là ý tưởng, và cách khách diễn đạt nguyên văn chính là câu móc. Trích nguyên văn, không diễn đạt lại.

Nếu sản phẩm đã có magnet đang chạy, nói một câu và hỏi: sửa nó, làm magnet mới cho một phân khúc khác, hay sinh ý tưởng mới hoàn toàn?

## Pha 2 — Nghiên cứu đối thủ

Đối thủ đang tặng gì cho thấy định dạng nào đã bão hoà; đối thủ đang *trả tiền quảng cáo* cho magnet nào cho thấy magnet nào chuyển đổi thật. Cần cả hai, và phải từ đọc thật — không từ trí nhớ của model.

- Xác định 3–5 đối thủ trực tiếp (từ hồ sơ `competitor-profiling`, bối cảnh định vị, hoặc tìm nhanh theo ngách; với dịch vụ địa phương là các đơn vị hiện lên khi tìm "[dịch vụ] [khu vực]").
- Với mỗi đối thủ: đọc trang chủ, thanh bên/popup của blog, các trang `/free`, `/resources`, `/tools`, chân trang; với dịch vụ địa phương thêm trang "giá", "báo giá", "trả góp" nếu có. Ghi lại từng lời mời đổi liên hệ tìm thấy: câu móc nguyên văn, định dạng, phần nào bị cổng phần nào miễn phí, và URL.
- Thư viện quảng cáo: tra Meta Ad Library và Google Ads Transparency (đều tra được quảng cáo VN) cho từng đối thủ cộng 1–2 từ khoá ngành. Magnet đang chạy quảng cáo trả phí là tín hiệu chuyển đổi mạnh nhất có thể lấy được — không ai tiếp tục đốt tiền quảng bá một món quà không ra lead. Ghi câu móc quảng cáo nguyên văn, định dạng, quảng cáo đã chạy khoảng bao lâu, URL.
- Tổng hợp thành một bức tranh ngắn: mỗi đối thủ có magnet gì/câu móc nào/định dạng nào; cái nào đang được **trả tiền quảng bá** (nhóm đã chứng minh chuyển đổi); cái gì đã **bão hoà** (3 trong 4 nhà đều có PDF hướng dẫn thì đừng làm cái thứ tư); và **khoảng trống** (chưa ai có công cụ tương tác, chưa ai nhắm phân khúc X, mọi câu móc đều chung chung).

Mẫu ghi bức tranh đối thủ vào file làm việc của dự án (một dòng một magnet):

```
| Đối thủ | Magnet | Câu móc (nguyên văn) | Định dạng | Cổng ở đâu | Đang chạy quảng cáo? | Nguồn/URL | Ngày đọc |
|---|---|---|---|---|---|---|---|
Khoảng trống rút ra: …
Định dạng bão hoà: …
```

Kỷ luật bằng chứng: không bao giờ trình bày kiến thức của model như nghiên cứu trực tiếp. Ghi chú phải nói rõ nó dựa trên gì ("đã đọc trực tiếp 6 trang đối thủ và 4 quảng cáo ngày …", hoặc "phần đọc đối thủ là từ kiến thức model — kiểm chứng trước khi chi tiền"), và nêu tên bất kỳ nguồn nào quay về tay trắng.

## Pha 3 — Sinh ý tưởng

Sinh **3–5 ý tưởng thật sự khác nhau**, một ý tưởng được gắn sao. "Khác nhau" nghĩa là khác họ định dạng hoặc khác cơ chế cầu nối — không phải năm cái tựa cho cùng một file PDF.

### Năm bài kiểm

Mọi ý tưởng phải qua cả năm bài kiểm trước khi được trình bày. Chạy âm thầm: ý tưởng nào trượt thì sửa hoặc cắt, không đệm bằng lý lẽ, và người dùng không nhìn thấy lưới chấm.

1. **Cụ thể (Specificity).** Kết quả cụ thể, khán giả cụ thể, khung thời gian cụ thể, phương pháp có tên riêng. Đối thủ có dùng nguyên tựa đề này được không? Được thì mài sắc thêm.
2. **Cầu nối (Bridge).** Dùng magnet phải sinh ra nhu cầu logic với offer trả phí: magnet là bước 1 của thứ bạn bán; bản trả phí là nhiều hơn, sâu hơn, hoặc làm thay. Phải giải thích mới thấy mối nối thì là không có mối nối.
3. **Thắng nhanh (Quick win).** Nó giải quyết trọn một vấn đề, có kết quả ngay trong lần dùng đầu tiên. Magnet cần vài tuần học mới thấy tác dụng là bài tập về nhà, không phải quà.
4. **Phương trình giá trị** (theo Hormozi, cùng khung với `offers`): Giá trị = (Kết quả mơ ước × Khả năng tin là đạt được) / (Thời gian chờ × Công sức). Hầu hết ý tưởng chết ở mẫu số: quá chậm mới thấy kết quả, quá tốn công để dùng.
5. **Khả thủ (Defensibility).** Một trợ lý AI có sao chép hoặc tóm tắt mất thứ này không? PDF chứa lời khuyên ai cũng biết bị tóm tắt trong vài giây. Magnet bền là **cá nhân hoá hoặc tương tác** (dữ liệu của họ, kết quả của họ: quiz, máy tính, bản kiểm tra, báo giá tức thì), **khan hiếm thật** (dữ liệu gốc, benchmark, quyền vào cộng đồng), hoặc **công cụ dùng được** (ứng dụng, skill, quy trình tự động). Thông tin thuần chỉ sống sót khi nó là thông tin gốc. Mặc định: ít nhất 2 ý tưởng khả thủ nhờ tương tác hoặc khan hiếm, và ý tưởng gắn sao gần như luôn là một trong số đó.

Bài kiểm 5 chính là bài kiểm tra nhân bản 72 giờ của nhà thu nhỏ xuống cấp magnet: nếu câu trả lời cho "AI tóm tắt được không" là "được, dễ dàng" thì magnet đó không giữ được gì — sửa nó thành tương tác/cá nhân hoá, gắn nó vào dữ liệu gốc, hoặc cắt.

### Chọn định dạng

Định dạng tương tác (quiz, máy tính, bản kiểm tra) được nhiều nguồn báo cáo là chuyển đổi gấp vài lần tỉ lệ đăng ký của PDF tĩnh. Các con số lưu hành là số minh hoạ do tác giả nguồn và ngành tự công bố, **chưa kiểm chứng độc lập** — tin vào thứ hạng (tương tác > tĩnh), đừng tin vào con số. Và vì chế độ dựng của skill này làm một quiz chạy được không tốn hơn một bản hướng dẫn, mặc định chọn tương tác trừ khi khán giả hoặc cầu nối nói ngược lại.

| Định dạng | Với tới khi | Độ khả thủ |
|---|---|---|
| Quiz / bài đánh giá | Việc phân khúc hoặc tự khám phá dẫn dắt offer | Cao (câu trả lời của họ, hồ sơ của họ) |
| Máy tính / báo giá tức thì | Giá trị là một con số (giá, ROI, khoản tiết kiệm, tiền trả hằng tháng) | Cao (số họ nhập, kết quả của họ) |
| Bản kiểm tra chấm bằng AI / báo cáo tự động | Chẩn đoán đứng trước việc bán (agency, SaaS, tư vấn) | Cao nhất (URL/dữ liệu của họ + rubric của bạn) |
| Checklist / mẫu biểu | Dùng ngay được, một phương pháp được trưng ra | Thấp–trung bình; cần phương pháp gốc |
| Hướng dẫn / khung lý thuyết | Đòn bẩy uy tín cho chủ đề phức tạp | Thấp; phải mang dữ liệu gốc hoặc một góc nhìn riêng |
| Swipe file (bộ sưu tập mẫu có chú thích) | Giá trị nằm ở khâu tuyển chọn và chú thích | Trung bình; phần chú thích là hào |
| Thử thách (nhiều ngày) | Offer là chuyển đổi + cộng đồng | Trung bình; đoàn người cùng làm là sự khan hiếm |
| Định dạng thời AI | Khán giả làm hoặc mua bằng AI | Xem `references/magnet-thoi-ai.md` |

Tâm lý học đứng sau magnet — 7 yếu tố kích hoạt (hồi đáp, bias cụ thể, sợ mất, bằng chứng xã hội, uy tín, khan hiếm, khoảng tò mò), thang cam kết, hiệu ứng thắng nhanh, phương trình niềm tin và checklist chấm trước khi phát hành — nằm ở `references/tam-ly-hoc-magnet.md`. Dùng nó làm thước cho câu chữ của ý tưởng, áp âm thầm.

### Bảy dạng câu móc

Gần như mọi tiêu đề magnet đều rơi vào một trong bảy dạng câu móc (hook — câu mở đầu có nhiệm vụ kéo khách dừng lại và muốn nhận quà):

1. **Đường tắt (Shortcut):** "X mà không phải chịu nỗi đau thường lệ."
2. **Bí mật (Secret):** "Thứ ẩn sau kết quả mà ít người nói."
3. **Hệ thống (System):** "Phương pháp CÓ TÊN RIÊNG cho kết quả."
4. **Con số (Number):** "7 thứ mà X…"
5. **Đánh giá (Assessment):** "Tìm ra loại của bạn / điểm của bạn."
6. **Chuyển đổi (Transformation):** "Từ trạng thái đau sang trạng thái muốn."
7. **Case study:** "Cách [một ví dụ trung tính] đạt [kết quả]."

Khi ngân hàng VoC có một cụm từ nguyên văn lặp lại nhiều lần, câu móc thường chính là cụm từ đó — đừng sáng tác lại.

### Trình bày ý tưởng

Mở đầu bằng khối Chọn nhanh (ý tưởng gắn sao, một dòng). Sau đó mỗi ý tưởng: **tên · câu móc · định dạng · cầu nối** (một câu: magnet trao X, điều đó sinh nhu cầu với offer trả phí thế nào) **· sẽ dựng gì · hợp nhất cho** (kênh hoặc tình huống nào). Lý do gắn sao phải nêu tên khoảng trống nó khai thác, định dạng đang được đối thủ trả tiền quảng bá mà nó cải tiến, và vì sao AI không thay được nó. Không in kết quả từng bài kiểm. Kết bằng: chọn một để dựng, chỉnh một, hoặc xin thêm.

Ví dụ hiệu chuẩn cho bối cảnh VN — offer là **sổ tay deal của một kênh nội dung chuyên về deal công nghệ** (tài sản dự tính của kênh referral: tổng hợp các deal VPS/credit AI/agent đã kiểm chứng); nghiên cứu cho thấy các kênh deal khác chủ yếu đăng bài liệt kê deal dạng chữ, không kênh nào có công cụ tra cứu cá nhân hoá:

> **Chọn nhanh: ★ Ý tưởng 1 — Máy kiểm deal "deal này có hợp với bạn không"**
> Các kênh khác đăng danh sách deal chung cho mọi người. Một công cụ hỏi 4 câu (bạn cần gì, ngân sách, đã có tài khoản ở đâu, dùng bao lâu) rồi trả về đúng deal hợp nhất kèm lý do — kết quả là của riêng người dùng, bài đăng liệt kê không thay được, và AI tóm tắt một danh sách deal cũng không sinh ra được phần đối chiếu theo hồ sơ cá nhân đó.
>
> **1. Máy kiểm deal** ★ — "Trả lời 4 câu, biết ngay deal nào đáng lấy trước khi hết hạn" · Định dạng: quiz/máy tính tương tác. Cầu nối: kết quả chỉ ra deal hợp nhất *và* phần việc còn lại (điều kiện ẩn, hạn gia hạn, cách xếp chồng deal) — chính là phần sổ tay trả phí/đầy đủ xử lý. Dựng: ứng dụng một file + cổng thu Telegram/Zalo. Hợp nhất cho: bài ghim Page và mô tả video.
>
> **2. Sổ tay mini "12 điều kiện ẩn của deal free"** — Checklist PDF rút từ các deal đã kiểm chứng thật của kênh. Cầu nối: bản mini chỉ phủ các bẫy phổ biến nhất; sổ tay đầy đủ phủ từng nền tảng kèm lịch gia hạn. Chỉ đứng được vì số liệu và bẫy đều là của kênh tự kiểm chứng, không phải kiến thức chung. Hợp nhất cho: phát trong nhóm/cộng đồng.
>
> **3. Lịch nhắc hạn deal** — Đăng ký nhận nhắc trước khi deal/credit hết hạn 7 ngày. Cầu nối: người dùng quay lại kênh mỗi chu kỳ hạn — kênh trở thành hạ tầng theo dõi deal của họ, sổ tay là tầng sâu. Hợp nhất cho: giữ chân dài hạn.

Đó là thước: mỗi ý tưởng nêu trung thực khoảng trống và cầu nối của nó, và ý tưởng 2, 3 không phải là diễn đạt lại của ý tưởng 1.

## Dịch vụ địa phương — trường hợp riêng

Với doanh nghiệp mà khách tìm trên bản đồ/tìm kiếm địa phương (thợ sửa chữa, nha khoa, spa, dọn nhà, sửa xe…), mục tiêu **không phải danh sách mà là một việc được đặt**: magnet là lý do để khách để lại số điện thoại ngay lúc đang cân nhắc. Nạp các mẫu cầu nối nhóm "địa phương" trong `references/mau-cau-noi.md`. Điểm khác cốt lõi:

- Magnet trả lời đúng câu hỏi khách hỏi ngay trước khi mua: *việc này tốn bao nhiêu, sửa hay thay, có gấp không, trả góp được không*. Bốn dạng chạy được: **báo giá tức thì/máy tính giá**, **công cụ kiểm "sửa hay thay"**, **checklist theo mùa** kèm đăng ký nhắc mùa sau, **ước tính trả góp**.
- Mọi con số đều từ chủ doanh nghiệp: khoảng giá từ hoá đơn thật của họ, ngưỡng quyết định từ quy tắc kinh nghiệm của họ, tiền trả hằng tháng từ điều khoản thật của bên cho vay. Không bao giờ bịa số.
- Mặc định **hiện khoảng giá không cổng** và xin số điện thoại để đặt lịch hoặc chốt báo giá bằng văn bản. Giấu khoảng giá sau form là tự mâu thuẫn với lời hứa minh bạch giá.
- Tốc độ phản hồi thắng mọi chuỗi nuôi dưỡng: người vừa tra giá một việc là người đang mua trong tuần này. Chuyển lead sang nhịp phản hồi nhanh của `churn-prevention`; kênh liên hệ ở VN là Zalo/Messenger/điện thoại, không phải email.

Với một shop bán lẻ có điểm bán thật mà khách tới được: magnet địa phương áp ở mức hồ sơ + trải nghiệm tại điểm bán — ví dụ checklist chọn mua tặng kèm mã ưu đãi dùng tại shop/trang bán — còn kênh thu lead chính của shop vẫn là trang bán, kênh nội dung và sàn, theo các mẫu nhóm sản phẩm thông tin/TMĐT trong `references/mau-cau-noi.md`.

## Pha 4 — Chế độ dựng

Người dùng đã chọn. Dựng chính thứ đó — không phải bản đặc tả hay ghi chú để người khác dựng. Xác nhận lựa chọn trong một dòng, thu thập chỉ những đầu vào việc dựng thật sự cần (chi tiết offer, giá, con số thật cho công thức, tiêu chí chấm; không bao giờ tự bịa các thứ này), rồi sản xuất.

### Định dạng tương tác: quiz, máy tính, báo giá tức thì, bản kiểm tra bằng AI

Nạp `references/dac-ta-magnet-tuong-tac.md` và làm theo. Sản phẩm bàn giao là **một ứng dụng chạy được**: mặc định một file HTML duy nhất (khâu dựng giao diện theo skill FE của nhà — `scrapbook-web-design`, `video-ui-design`, `color-design` — skill này chỉ giữ đặc tả hành vi, logic chấm/công thức và cổng thu lead), có logic chấm điểm hoặc tính giá thật, 3–5 hồ sơ kết quả tới được, cổng thu lead đặt sau phần nhập liệu và trước kết quả, và đoạn nối tới kênh nhận lead (webhook của Zalo OA/Telegram/form thu lead) với vị trí đặt khoá ghi rõ — khoá chỉ nằm ở phía máy chủ hoặc hàm serverless, **không bao giờ nằm trong mã phía trình duyệt**, và việc kiểm tra "đã có khoá chưa" đi theo kỷ luật Secure Vault của nhà, không đọc file `.env`.

Quy trình QA trước phát hành trong file đặc tả là **bắt buộc**: mở ra, bấm mọi đường đi, đối chiếu phép tính với một ca tính tay. Một magnet tương tác lỗi ngay cú bấm đầu tiên chuyển đổi tệ hơn không có magnet.

### Magnet báo cáo tự động

Khi magnet có dạng "đưa site/dữ liệu của bạn vào, nhận báo cáo qua kênh liên hệ": mẫu cầu nối "báo cáo tự động" trong `references/mau-cau-noi.md` mô tả cơ chế (form/sheet → đọc dữ liệu của khách → AI viết báo cáo ngắn theo rubric → gửi lại). Dựng prompt và các bước thiết lập, chạy thử một lần trên đầu vào thật trước khi bàn giao. Rubric chấm là tài sản trí tuệ — báo cáo không có rubric chỉ là chữ AI tự do, đọc như rác.

### Định dạng thời AI: bộ prompt, gói skill, gói quy trình, agent, bộ dữ liệu

Nạp `references/magnet-thoi-ai.md` lấy logic cầu nối, rồi dựng hiện vật thật: các prompt đã kiểm thử kèm ghi chú dùng, file SKILL.md + references của gói skill, JSON quy trình kèm README cài đặt, hoặc system prompt đầy đủ của agent kèm trang cổng. Mọi thứ chạy được đều chịu cùng một thước như định dạng tương tác: kiểm thử trước khi phát hành.

### Định dạng viết: checklist, mẫu biểu, hướng dẫn, swipe file, thử thách

- **Checklist:** 10–25 mục gom theo pha; mỗi mục là một hành động, vì sao quan trọng, và một bẫy thường gặp; 3 mục bắt đầu nhanh ở đầu; mục cầu nối và lời kêu gọi ở cuối. Checklist theo mùa cho dịch vụ địa phương thì tách thành "bạn tự làm được" và "gọi thợ cho phần này".
- **Mẫu biểu (template):** hướng dẫn, chỗ điền trong [NGOẶC VUÔNG], chỉ dẫn từng phần, một ví dụ đã điền hoàn chỉnh, cầu nối.
- **Hướng dẫn (guide):** tóm tắt TL;DR ở đầu; 3–7 phần, mỗi phần gồm nguyên tắc, vì sao, làm thế nào, ví dụ; một phần "ghép tất cả lại"; cầu nối. 1.500–3.000 từ.
- **Swipe file:** 20–50 mục theo nhóm, mỗi mục có nguồn và vì sao nó hiệu quả. Phần chú thích chính là độ khả thủ — chú thích mỏng là hỏng.
- **Thử thách:** từng ngày một, mỗi ngày có một hành động 15–30 phút, một điểm dạy, một thước thành công, một câu gợi tương tác và một tiêu đề tin nhắn; ngày cuối bắc cầu sang offer. Chuỗi tin nhắn của thử thách thuộc về `content-atomizer`/`churn-prevention`.

Mọi magnet dạng viết đều phải qua lại bài kiểm khả thủ ở dạng đã dựng: nếu bản nháp đọc như thứ một trợ lý AI sản xuất được từ mỗi cái tựa đề, nó chưa xong. Thêm dữ liệu, ví dụ, quan điểm và con số của chính người dùng vào cho tới khi nó không thể đến từ bất kỳ ai khác.

Thước riêng cho từng định dạng viết, kiểm trước cổng chất lượng chung:

- **Checklist:** mỗi mục phải là một hành động kiểm chứng được (làm xong thì biết là xong), không phải một lời khuyên ("kiểm tra điều khoản gia hạn trong trang điều kiện của deal" đạt; "cẩn thận với điều kiện ẩn" không đạt). Mục nào người dùng không tự kiểm được thì phải nói rõ ai kiểm và bằng cách nào.
- **Mẫu biểu:** ví dụ đã điền phải dùng một trường hợp thật (đã ẩn danh nếu cần), không dùng dữ kiện "công ty ABC" chung chung — mẫu biểu không có ví dụ thật thì người nhận không dám bắt đầu.
- **Hướng dẫn:** mỗi phần phải có ít nhất một chi tiết chỉ người làm thật mới biết (một con số vận hành, một lỗi đã gặp, một thứ tự thao tác không hiển nhiên). Phần nào đọc như kiến thức phổ thông thì hoặc cắt, hoặc thay bằng chi tiết đó.
- **Swipe file:** tỉ lệ chú thích trên nội dung gốc ít nhất phải xấp xỉ 1:2 — chú thích mỏng hơn thế thì nó là một danh sách link, không phải swipe file, và độ khả thủ bằng không.
- **Thử thách:** mỗi ngày phải kết thúc bằng một thứ khách *cho người khác xem được* (một kết quả, một ảnh, một con số) — thử thách không có điểm khoe thì không có động lực đi tiếp và không có phân phối tự nhiên.

### Cổng chất lượng

Trước khi trình bày, đối chiếu magnet với chính lời hứa của nó, làm âm thầm: thắng nhanh đạt được trong thời gian đã hứa; cầu nối đọc như bước tiếp theo tự nhiên chứ không phải màn chào hàng; giọng khớp hồ sơ giọng thương hiệu (`brand-voice`); mọi câu chữ hứa hẹn đã qua claim gate của `offers`; ứng dụng tương tác đã qua vòng QA; không có số liệu bịa ở bất cứ đâu — mọi con số là số thật của người dùng hoặc ghi rõ là minh hoạ. Sửa phần trượt rồi mới trình bày magnet đạt. Nếu sổ learnings của `performance-review` có một bài học (một câu móc hay định dạng từng hiệu quả) làm thay đổi bản dựng, nêu một dòng trong ghi chú; không có thì không nói gì.

## Cấu trúc kết quả

File trước, chat sau. Sản phẩm của một lượt chạy lưu trong thư mục của goal/dự án tương ứng (theo quy ước hồ sơ của nhà — không tạo cây thư mục campaigns riêng kiểu bản gốc):

- `lead-magnet.md` — nội dung đầy đủ với magnet dạng viết; với định dạng ứng dụng thì là tài liệu mô tả logic (câu hỏi, công thức, nguồn của các con số giá, các hồ sơ kết quả, logic cầu nối) để các skill khác đọc magnet mà không phải phân tích mã.
- Thư mục ứng dụng (chỉ với định dạng tương tác): file HTML/thành phần + `README.md` (cách triển khai, khoá/kênh nhận lead đặt ở đâu, cách sửa câu hỏi/công thức/rubric mà không phá logic chấm).
- `prompt.md` (chỉ với magnet báo cáo tự động): prompt đầy đủ và các bước thiết lập.
- Một đoạn brief ngắn trong cùng thư mục: mục tiêu, định dạng, câu móc, khán giả, cầu nối, offer trả phí, điểm khác so với magnet đối thủ đã nghiên cứu, kế hoạch phân phối.

Đầu `lead-magnet.md` ghi các trường: tiêu đề, định dạng, câu móc, cầu nối tới offer nào, khán giả đích, thời gian tiêu thụ, trạng thái, ngày.

Phần trình bày trong chat theo quy ước của nhà: tên magnet + một dòng ngày và mục đích, tóm tắt nội dung (có gì trong đó, cầu nối trong một dòng, với ứng dụng thì cách triển khai và khoá đặt ở đâu), một ghi chú ngắn **Nguồn và giả định** (tối đa 10 dòng, gồm các con số thật chủ shop còn phải cung cấp), và danh sách file đã lưu. Nhật ký QA ở lại trong file làm việc, không đưa vào phần trình bày.

Khi người dùng sửa sản phẩm: áp sửa, và ghi lại theo kỷ luật vòng "gu" của `product-marketing` (gold case + câu kiểm tra có/không) để lần dựng sau không lặp lại lỗi đó.

## Phân phối và bước sau khi có lead

Magnet không có bề mặt phân phối là magnet chết. Trong cùng lượt trình bày, chốt luôn magnet sẽ sống ở đâu và lead chảy về đâu:

- **Bề mặt đặt magnet:** bài ghim và phần giới thiệu của Page/kênh; link trong bio và mô tả video (TikTok/YouTube); một trang đích riêng qua `landing-page` khi chạy quảng cáo hoặc SEO; với một hub công cụ, chính trang của từng công cụ miễn phí là bề mặt — magnet và trang là một.
- **Kéo người tới:** dùng chính câu móc của magnet làm hook cho nội dung và quảng cáo dẫn về — việc sản xuất các biến thể đó thuộc `content-atomizer` (nội dung tự nhiên) và `creative` (quảng cáo). Không viết một câu móc cho magnet và một câu khác cho bài dẫn về nó: khớp lời hứa (promise match) giữa bài dẫn, trang thu và magnet là điều kiện để tỉ lệ chuyển đổi không rò.
- **Sau khi có lead:** lead mới phải có nơi đi ngay trong ngày phát hành — chuỗi chào mừng/nuôi dưỡng theo phân khúc (với quiz và bản kiểm tra: viết riêng theo từng hồ sơ kết quả/điểm số), nhịp phản hồi nhanh cho lead ý định cao, và mốc đo đầu tiên giao cho `performance-review` (tỉ lệ chuyển đổi của trang thu, tỉ lệ tiêu thụ magnet, tỉ lệ lead thành khách — theo mẫu số thật, không theo số nền tảng tự báo).
- **Vòng làm mới:** magnet gắn với dữ kiện thay đổi (deal hết hạn, giá thay đổi, benchmark mới) phải có nhịp cập nhật do người phụ trách — cập nhật là một lượt làm việc riêng có kiểm chứng, không phải cơ chế tự làm mới.

## Kiểm chứng & giới hạn

- Số liệu chuyển đổi của định dạng ("tương tác gấp vài lần PDF") là số ngành/tác giả tự công bố, chưa kiểm chứng độc lập — dùng để xếp thứ hạng định dạng, không dùng làm lời hứa kết quả với bất kỳ ai.
- Các "sự kiện nền tảng" nhắc trong references (trạng thái các nền tảng agent/skill, công cụ tự động hoá) là **bản chụp tại thời điểm thích nghi 2026-11-24** — kiểm chứng lại từ nguồn chính thức trước khi dùng cho quyết định thật; skill này không tự làm mới theo web.
- Magnet hứa một kết quả cụ thể (tiết kiệm X, đạt Y trong Z ngày) là một lời hứa phải qua claim gate như mọi câu chữ bán hàng khác; magnet không phải vùng miễn kiểm chứng.
- Thu thập liên hệ phải có sự đồng ý của khách và tuân thủ quy định về tin nhắn rác/dữ liệu cá nhân VN — khi cần khẳng định về nghĩa vụ pháp lý, đối chiếu qua `vn-law-check`, không tự kết luận.
- Nghiên cứu đối thủ ở Pha 2 chỉ đọc bề mặt công khai (trang, thư viện quảng cáo); không đăng nhập, không giả danh khách để lấy phần bị cổng của đối thủ.

## Điểm agent hay đoán sai

- **Làm PDF hướng dẫn vì nó dễ nhất.** Mặc định của agent khi được nhờ "nghĩ lead magnet" là một ebook/checklist tĩnh — đúng định dạng bị AI tóm tắt mất và bão hoà nhất. Bài kiểm 5 tồn tại để chặn mặc định này: tương tác hoặc khan hiếm trước, thông tin thuần sau cùng.
- **Bịa con số cho máy tính và rubric.** Công thức cần hệ số thì hỏi người dùng hoặc ghi rõ giả định ngay trên giao diện; hệ số bịa làm magnet thành máy nói dối có thương hiệu, và một ca khách phát hiện sai số là đủ phá niềm tin của cả kênh.
- **Đặt cổng thu lead ở ngay đầu.** Cổng trước khi khách đầu tư công sức chuyển đổi như một bức tường đăng nhập. Chỗ đúng là sau phần nhập liệu/câu hỏi, ngay trước kết quả — lúc tò mò đạt đỉnh.
- **Chặn kết quả khi kênh nhận lead lỗi.** Lỗi webhook/ESP không bao giờ được phép nuốt mất kết quả của khách; kết quả hiển thị bất kể việc ghi lead thành công hay không, lỗi ghi lại để xử lý sau.
- **Trình bày kiến thức model như nghiên cứu đối thủ.** Pha 2 đòi đọc thật trang và thư viện quảng cáo; nếu không đọc được thì nói thẳng là dựa trên kiến thức model, không viết ghi chú nghe như vừa nghiên cứu trực tiếp.
- **Mang danh sách case study nước ngoài vào làm "bằng chứng".** Các catalog Mỹ của bản gốc chỉ được rút thành mẫu cầu nối (cấu trúc hứa + cơ chế đổi liên hệ) ở `references/mau-cau-noi.md` — tên tuổi và con số của họ không phải bằng chứng cho thị trường VN và không vào sản phẩm bàn giao.
- **Quên phần sau khi có lead.** Magnet không có chuỗi nuôi dưỡng và nhịp phản hồi đi kèm là cái phễu thủng: chốt luôn bước tiếp theo (`content-atomizer`/`churn-prevention` cho chuỗi tin, `landing-page` cho trang thu) trong cùng lượt trình bày.
