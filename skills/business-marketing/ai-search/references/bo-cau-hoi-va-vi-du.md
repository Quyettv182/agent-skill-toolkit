# Bộ câu hỏi, khung báo cáo và ví dụ hiệu chuẩn

Đọc file này khi dựng bộ câu hỏi (AUDIT Pha 1), khi viết báo cáo, và khi viết bản cập nhật MONITOR. Hai doanh nghiệp mẫu dưới đây — **Điện lạnh An Phát** (dịch vụ điện lạnh ở Long Biên, Hà Nội) và **XepCa** (phần mềm xếp ca cho chuỗi nhiều chi nhánh) — là mẫu hư cấu; mọi con số, vị trí đối thủ và phát hiện trong ví dụ đều là minh hoạ. Hình dạng ví dụ rút từ các bản kiểm tra mà chủ doanh nghiệp đã hành động theo; bản yếu rút từ các bản họ không hành động.

## Mẫu bộ câu hỏi — doanh nghiệp không địa phương

Bốn loại, 10–15 câu, đóng băng nguyên văn. Cách diễn đạt phải là cách khách Việt gõ vào trợ lý AI (tiếng Việt, dạng trò chuyện), không phải từ khoá SEO dịch sang.

| Loại | Mẫu câu | Ví dụ (XepCa) |
|---|---|---|
| Ngành hàng (3–5) | "… nào tốt nhất cho <người mua>" | "phần mềm xếp ca nào tốt nhất cho chuỗi cà phê nhiều chi nhánh" |
| So sánh (2–4) | "<thương hiệu> vs <đối thủ>", "thay thế <đối thủ>" | "XepCa vs <đối thủ>", "có phần mềm nào thay thế <đối thủ dẫn đầu> cho chuỗi nhỏ không" |
| Vấn đề (3–4) | nỗi đau bằng lời khách, trước khi biết ngành hàng | "làm sao để hết cảnh nhân viên hai chi nhánh trùng ca mà quản lý không biết" |
| Thương hiệu (2–3) | "<thương hiệu> là gì / có đáng không / thay thế" | "XepCa là gì, hợp với chuỗi bao nhiêu chi nhánh", "dùng XepCa có đáng tiền không" |

Chạy phép thử thực thể trước bộ câu hỏi: "<thương hiệu> là gì?" và "<tên miền> là gì?" trên mỗi engine; ghi câu mô tả nguyên văn AI gán cho từng cái tên và các trục so sánh câu trả lời dùng.

## Mẫu bộ câu hỏi — doanh nghiệp địa phương

Luật: **mọi câu hỏi ghi rõ nơi chốn** (thành phố, hoặc quận/khu vực trong đô thị lớn); một thành phố cho một bộ; 10–15 câu đóng băng nguyên văn; lời khách trước — lấy cách diễn đạt từ ghi chép cuộc gọi, tin nhắn, review trước khi tự bịa.

| Loại | Mẫu câu | Ví dụ (Điện lạnh An Phát, Long Biên) |
|---|---|---|
| Ngành hàng | "… nào tốt ở <nơi>" | "đơn vị sửa điều hoà nào uy tín ở Long Biên", "thợ lắp điều hoà nào tốt ở Hà Nội" |
| Khẩn cấp | "<dịch vụ> <nơi> còn làm bây giờ không" | "điều hoà hỏng giữa đêm ở Long Biên gọi ai", "ai sửa điều hoà ngay hôm nay ở Long Biên" |
| Vấn đề | "<triệu chứng>, ai sửa được ở <nơi>" | "điều hoà chảy nước trong nhà, ai sửa được ở Long Biên" |
| Chi phí | "<việc> ở <nơi> giá bao nhiêu" | "thay gas điều hoà ở Long Biên hết bao nhiêu tiền", "lắp một bộ điều hoà 9000 ở Hà Nội trọn gói bao nhiêu" |
| So sánh | "<doanh nghiệp> vs <đối thủ>", "đơn vị như <đối thủ> ở <nơi>" | "Điện lạnh An Phát vs <đối thủ>", "đơn vị sửa điều hoà như <đối thủ> ở Long Biên" |
| Thương hiệu | "<doanh nghiệp> có tốt không / review" | "Điện lạnh An Phát Long Biên có uy tín không", "review Điện lạnh An Phát" |

Tỉ lệ mặc định: 3 ngành hàng, 2 khẩn cấp, 3 vấn đề, 2 chi phí, 1–2 so sánh, 2 thương hiệu.

**Thu bằng tay:** các engine không chia sẻ câu trả lời qua API miễn phí, nên cách thu thật nhất là một người (hoặc agent có trình duyệt) hỏi từng câu và dán lại câu trả lời. ChatGPT: đoạn trò chuyện mới, ghi rõ trạng thái đăng nhập. Perplexity: chủ đề mới. Gemini: trò chuyện mới. Google AI Overview/AI Mode: tìm từ đúng thành phố hoặc đặt vị trí ở đó. Thu mỗi câu hỏi quan trọng hai lần, vào ngày khác nhau hoặc phiên mới, trước khi gọi một kết quả là ổn định. Ảnh chụp màn hình thắng gõ lại.

## Bảng ghi chép (một dòng cho mỗi câu trả lời, lưu trong file notes)

`ngày | engine | địa điểm | câu hỏi (nguyên văn) | các doanh nghiệp được nêu, theo thứ tự | trạng thái của doanh nghiệp (CITED / MENTIONED / ABSENT / NOT OBSERVED) | nguồn được trích | sự kiện sai`

Dòng bằng chứng đầy đủ cho file ghi chép của AUDIT:

```
Q: "<câu hỏi nguyên văn>" [loại] [engine hoặc lớp] [địa điểm nếu địa phương] [ngày]
AIO: đã thu/đại diện, trích <các url>, nêu tên <các thương hiệu>
Truy hồi: bị chi phối bởi <các tên miền>; thương hiệu được nêu/vắng trong các trang đầu; đối thủ <...>
Kiến thức mô hình: sẽ nêu <các thương hiệu, theo thứ tự>; mô tả thương hiệu là "<...>" hoặc ABSENT
Sự kiện sai (địa phương): <trường: câu trả lời nói gì so với sự thật> hoặc không có
```

## Kiểm tra sự kiện sai (nhánh địa phương)

Với mọi câu trả lời có nêu tên doanh nghiệp, đối chiếu từng trường với sự thật và với hồ sơ Google:

| Trường | Câu trả lời sai điển hình | Nó thường đến từ đâu |
|---|---|---|
| Điện thoại/Zalo | Số cũ, hoặc số của doanh nghiệp này nằm dưới tên doanh nghiệp khác | Danh bạ cũ, site sao chép/cào dữ kiện, số cũ còn trong phần mô tả của hồ sơ |
| Địa điểm/khu vực phục vụ | Sai thành phố, một mặt bằng không tồn tại | Danh bạ cũ, địa chỉ trước đây |
| Giờ mở cửa | "24/7" mà doanh nghiệp không làm, hoặc báo đóng cửa khi đang mở | Hồ sơ, danh bạ cũ, các trang cũ của chính doanh nghiệp |
| Dịch vụ | Dịch vụ họ không làm, hoặc thiếu dịch vụ chính | Trang dịch vụ mỏng, hạng mục danh bạ |
| Giá | Bịa ra, hoặc lấy trung bình toàn quốc trình bày như giá của họ | Engine lấp khoảng trống, trang cũ |
| Tên | Bị gộp với một doanh nghiệp trùng tên ở nơi khác | Trùng tên giữa các thành phố |

Mỗi sự kiện sai thành một mục sửa địa phương L1 kèm nguồn có khả năng nhất.

## Bài khoan phạm vi (cho doanh nghiệp nhiều khu vực)

Khi thành phố chính cho thấy doanh nghiệp có mặt nhưng các khu vực khác quan trọng, chạy một bộ nhỏ hơn (3–4 câu ngành hàng và khẩn cấp) cho mỗi 2–4 khu vực nữa doanh nghiệp *thật sự* phục vụ. Kết quả vẽ bản đồ hiện diện dừng ở đâu và ai sở hữu từng khu vực. Dừng ở các khu vực doanh nghiệp phục vụ; khoan vào nơi nó không phục vụ là đo thứ nó không dùng được.

## Khung báo cáo AUDIT

```markdown
## KIỂM TRA TÌM KIẾM AI: <thương hiệu>
<ngày> · <bản này để làm gì, vd "trợ lý AI trả lời câu hỏi mua hàng trong <thành phố hoặc ngành hàng> thế nào">

### Đoạn đọc
**Đã thấy gì:** <một phát hiện trên mẫu số đã quan sát, nêu tên ai đang được giới thiệu thay>
**Vì sao quan trọng:** <hệ quả với khách, bằng lời của người mua>
**Vì sao là bây giờ:** <sự khẩn cấp đã quan sát, hoặc "Việc này chưa có vẻ khẩn cấp.">
**Đề xuất:** <một nước đi, và sẽ biết nó hiệu quả bằng cách nào>

### Share of model (trên các câu trả lời đã quan sát)
| Thực thể | Tổng | Ngành hàng | So sánh | Vấn đề | Thương hiệu | (Địa phương: Khẩn cấp, Chi phí) |

### Bảng điểm theo câu hỏi
| Câu hỏi | Engine | <thương hiệu> | <đối thủ A> | <đối thủ B> | Ai thắng và vì sao (một dòng) |

### Sự kiện sai đã tìm thấy (địa phương)
| Engine | Câu hỏi | Trường | Câu trả lời nói | Sự thật | Sự kiện sai có khả năng đến từ đâu |

### Phát hiện (đã gán loại, tốn tiền nhất trước)
1. [<loại>] "<câu hỏi>": kẻ thắng <trang hoặc hồ sơ>, họ có <động lực>, thương hiệu thiếu <...>, sửa <vá trang / nội dung mới / hồ sơ / chen vào list>.

### Các câu trả lời đến từ đâu
Một dòng cho mỗi loại câu hỏi làm thay đổi nước đi sửa: câu trả lời dựa vào gì (list tổng hợp, chủ đề cộng đồng, nguồn tham chiếu, trang sản phẩm, danh bạ) và điều đó nghĩa là làn sửa nào.

### Kế hoạch sửa
1–5 mục, theo thứ tự đòn bẩy: hành động, các câu hỏi khoảng trống nó xử lý, việc làm ra nó, và kiểm tra nghiệm thu (trạng thái câu trả lời chứng minh nó hiệu quả)

### Nguồn và giả định
Tối đa 10 dòng: đã thu cái gì, khi nào, trên engine nào và địa điểm nào, bao nhiêu trong số câu trả lời đã thử thật sự quan sát được; hàng nào là truy hồi qua tìm kiếm web thay vì câu trả lời trực tiếp; cái cần xác nhận. Biên nhận biết-khoảng-trống tối đa 3 dòng trong số đó: đã kiểm tra cái gì, không kiểm tra được cái gì (chẩn đoán có tên, vd "Gemini chưa từng thu được", không bao giờ là một câu dè dặt mơ hồ), và một đề nghị lấp nó. Dòng cuối: trích dẫn dao động theo tháng, nên đây là ảnh chụp; một lần được thêm/mất giữa các lượt phần lớn là nhiễu, xu hướng qua từ 3 lượt tháng trở lên mới là tín hiệu.
```

Hàng từ lớp đại diện truy hồi là mặc định và không cần gắn nhãn; chỉ đánh dấu ngoại lệ, vd "do chủ doanh nghiệp dán vào". Bộ câu hỏi trong bảng điểm là mốc nền của MONITOR: MONITOR lặp lại chúng nguyên văn, và file ghi chép giữ các engine, địa điểm, trạng thái theo câu hỏi theo thực thể và ngày thu cho mốc nền đó.

## Cái gì làm một đoạn đọc được hành động theo

1. **Nó mở đầu bằng ai thắng thay mình,** bằng lời của người mua, trên một mẫu số đã quan sát. Không bao giờ là một điểm số.
2. **Tối đa ba phát hiện trong đoạn đọc, tốn tiền nhất trước,** mỗi phát hiện nêu sự kiện, vì sao nó tốn tiền trong một câu chủ doanh nghiệp gật đầu được, và đối thủ nào thắng nó.
3. **Một nước đi được đề xuất,** kèm nó gồm những gì, phần việc của chủ doanh nghiệp mất bao lâu, và sẽ biết nó hiệu quả bằng cách nào trong một hoặc hai tháng. Khi câu trả lời trung thực là "phần này là đường leo dài hơn", nói thẳng như vậy.
4. **Mọi khẳng định trỏ vào một lần thu thập** trong file ghi chép: câu hỏi, engine, ngày, địa điểm.
5. **Cái không đo được được nói thành tiếng,** bằng lời thường, một lần, trong ghi chú Nguồn và giả định.
6. **Không ngôn ngữ nội bộ.** Không tên trường, mã trạng thái, nhãn lớp hay tên công cụ trong báo cáo. Biên nhận nằm trong file ghi chép.

## Ví dụ địa phương: Điện lạnh An Phát (mẫu)

**Đoạn đọc mạnh.**

> **Đã thấy gì:** Khi người ở Long Biên hỏi ChatGPT hay Perplexity về đơn vị sửa điều hoà, chúng nêu <đối thủ A> và <đối thủ B>, không nêu An Phát. Điều đó đúng trong 0 trên 6 câu trả lời đã quan sát. Gemini nêu An Phát một lần, nhưng đưa số Zalo cũ của nó.
> **Vì sao quan trọng:** đây là những người điều hoà đang hỏng hôm nay. Một trợ lý gửi họ tới hai đơn vị khác, hoặc tới một số đã chết, là một ca việc mất mỗi lần.
> **Vì sao là bây giờ:** hai câu hỏi tiền cho thấy cùng một khoảng trống, và số sai tốn cuộc liên hệ mỗi ngày nó còn nằm đó.
> **Đề xuất:** sửa số Zalo cũ tại nguồn của nó (một danh bạ cũ và phần mô tả hồ sơ), rồi đề nghị hai list "sửa điều hoà tốt nhất ở Hà Nội" mà các engine trích vào xem xét An Phát. Phần việc của chủ doanh nghiệp khoảng 30 phút. Sẽ biết nó hiệu quả khi lần kiểm tra tháng sau cho thấy số đúng và An Phát được nêu trong ít nhất một câu trả lời do list dẫn. Chen vào các câu trả lời do list dẫn có thể mất vài tháng; số sai có thể biến mất trong vài tuần.

**Đoạn đọc yếu của cùng bằng chứng đó.**

> Điểm hiện diện AI của bạn là 31/100. Bạn có 17 vấn đề ở schema, nội dung và thẩm quyền. Chúng tôi đề xuất tối ưu hồ sơ Google, thêm schema FAQ, xây backlink và tạo thêm nội dung.

Vì sao nó hỏng: một điểm số thay vì những người đang thắng, không mẫu số, mười bảy phát hiện không tên đối thủ nào, lời khuyên vừa với mọi đơn vị điện lạnh ở Việt Nam, và phát hiện tốn cuộc liên hệ ngay hôm nay (số sai) bị chôn hoặc mất hẳn.

**Phát hiện, đã gán loại (bản mạnh).**

| Loại | Câu hỏi | Đã thấy gì | Sửa |
|---|---|---|---|
| Sự kiện sai hoặc bị gộp | "điều hoà chảy nước trong nhà, ai sửa được ở Long Biên" | Gemini nêu An Phát kèm một số đã ngừng dùng từ năm ngoái | L1: sửa danh bạ cũ và phần mô tả hồ sơ |
| Khoảng trống nguồn ngoài | "đơn vị sửa điều hoà nào uy tín ở Long Biên" | 5 trên 6 câu trả lời đã quan sát trích cùng hai list tổng hợp; An Phát không có trong list nào | L3: kế hoạch chen vào hai list đó |
| Mở phạm vi | "sửa điều hoà nào tốt ở Thanh Xuân" | Được nêu trong câu trả lời Long Biên, vắng ở Thanh Xuân, nơi một đối thủ khu vực được nêu | Bài khoan phạm vi, rồi việc trang khu vực nếu bằng chứng có thật |
| Chưa đo được | Câu hỏi khẩn cấp buổi tối | Không thu được | Chủ doanh nghiệp thu 2 câu hỏi vào khung giờ tối |

## Ví dụ phần mềm: XepCa (mẫu)

**Đoạn đọc mạnh.**

> **Đã thấy gì:** Khi quản lý vận hành hỏi trợ lý cách xếp ca cho nhân viên nhiều chi nhánh, các câu trả lời giới thiệu hai phần mềm xếp ca cho một điểm duy nhất và trích các bài tổng hợp chưa từng kiểm tra tính năng nhiều chi nhánh. XepCa được nêu trong 1 trên 12 câu trả lời đã quan sát và site của chính nó không bao giờ là nguồn.
> **Vì sao quan trọng:** các câu hỏi so sánh là nơi người mua lập danh sách rút gọn, và XepCa không nằm trong đó.
> **Vì sao là bây giờ:** việc này chưa có vẻ khẩn cấp. Câu hỏi ý định cao duy nhất nêu một đối thủ mới là một quan sát đơn lẻ; lần kiểm tra sau sẽ cho biết nó có đứng không.
> **Đề xuất:** công bố một con số chỉ XepCa có (ca làm của chuỗi nhiều chi nhánh thay đổi bao nhiêu lần trong một tuần, từ dữ kiện ẩn danh của chính nó) trên một trang so sánh kèm phán quyết cho từng loại đội. Sẽ biết nó hiệu quả khi một bài tổng hợp hoặc một câu trả lời trích con số đó.

**Ô trống.** Nếu một câu trả lời cho "cách tốt nhất để xếp ca cho nhân viên nhiều chi nhánh là gì?" không nêu sản phẩm nào cả, ghi điều đó thành một phát hiện riêng: không ai để đánh bật, và thường là thắng lợi rẻ nhất trong bộ.

## Bản cập nhật MONITOR (mẫu)

> **Quyết định trước:** sửa số Zalo cũ (đã đưa lên 5 tuần trước) và chào hai list (một list đã trả lời, một chưa).
> **Cần anh quyết định:** thêm "đơn vị sửa điều hoà như <đối thủ C> ở Long Biên" vào bộ câu hỏi? <Đối thủ C> mới được nêu trong hai lượt liên tiếp. Một cái gật đầu bắt đầu một mốc nền mới từ lượt này.
> **Đã thay đổi gì:** Gemini nay đưa số đúng (2 trên 2 đã quan sát). Được nêu trong 1 trên 6 câu trả lời "sửa điều hoà uy tín ở Long Biên", tăng từ 0, sau khi bản cập nhật list được đưa lên; một lượt lặp cùng ngày không-đụng-gì cho kết quả khớp, nên đây không phải nhiễu trong ngày. Không có gì khác chuyển động; 9 trên 12 câu hỏi giữ nguyên, nằm trong dao động thường.
> **Ghi chú:** cùng 12 câu hỏi, cùng các engine, Long Biên, 34 trên 36 đã quan sát; Perplexity lỗi hai lần và 2 câu đó là không xác định, không phải mất mát.

Bản yếu: một bảng mọi câu hỏi với mọi trạng thái, không quyết định trước, không một yêu cầu duy nhất, và hai lần thu thập thất bại bị báo thành "mất hiện diện".

## Ghi chú Nguồn và giả định (mẫu)

> **Nguồn và giả định:**
> - 12 câu hỏi trên ChatGPT, Perplexity và Gemini, không đăng nhập, vị trí đặt ở Long Biên, trong hai ngày; 30 trên 36 câu trả lời đã quan sát. Các trang được trích đã fetch toàn văn cho 5 kẻ thắng.
> - Google AI Overviews chỉ nhìn được qua kết quả organic, nên bức tranh Google là đại diện. Muốn em đặt một trình duyệt ở Hà Nội và thu 5 câu hỏi tiền không? Khoảng 15 phút, không công cụ trả phí.
> - Trích dẫn AI dao động theo tháng; đây là ảnh chụp.

Tối đa 3 dòng biên nhận: đã kiểm tra cái gì, một khoảng trống có tên, một đề nghị. Một danh sách năm món tuỳ chọn cộng thêm bắt người dùng tự chẩn đoán. Tương đương cho bản kiểm tra phần mềm: 12 câu hỏi trên ChatGPT, Perplexity và Google, không đăng nhập, VN, một ngày, 12 trên 12 đã quan sát, và tên thương hiệu được phân giải đúng trên cả ba engine.
