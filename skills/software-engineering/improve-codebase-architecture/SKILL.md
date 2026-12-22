---
name: "improve-codebase-architecture"
description: "Khảo sát kiến trúc định kỳ cho một codebase đang sống: tìm vùng nóng từ lịch sử commit (nơi sửa nhiều và sửa gần đây), đi thực địa ghi điểm ma sát, áp phép thử xoá, rồi trình các ứng viên tái cấu trúc thành một báo cáo có xếp hạng kèm lý do và rủi ro. Chỉ chạy khi người dùng gọi đích danh. Skill chỉ khảo sát và đề xuất, không tự tái cấu trúc; ứng viên được chọn phải qua vòng grilling để chốt trước khi làm. Dùng khi người dùng muốn rà soát kiến trúc một repo, hỏi 'codebase này nên tái cấu trúc chỗ nào', hoặc muốn một vòng khảo sát định kỳ cho các codebase đang sống của mình."
---
# improve-codebase-architecture — Khảo sát kiến trúc định kỳ

> **Credits:** mattpocock/skills — improve-codebase-architecture · MIT

Skill này chạy một vòng *khảo sát* kiến trúc cho một codebase đang sống: tìm những chỗ hình dạng code đang gây ma sát — module nông, chi tiết rò qua điểm nối, logic bị rải khắp nơi gọi — và trình chúng thành danh sách ứng viên tái cấu trúc có xếp hạng, để người dùng chọn. Đầu ra là đề xuất, không phải thay đổi.

**Tính chất gọi:** đây là skill chỉ-người-gọi. Chỉ chạy khi người dùng gọi đích danh (nêu tên skill hoặc yêu cầu rõ một vòng khảo sát kiến trúc); không tự kích hoạt trong lúc làm việc khác, vì một vòng khảo sát tử tế tốn một phiên thực địa riêng.

**Ranh giới cứng:** skill này *chỉ khảo sát và đề xuất*. Nó không tự sửa code, không tự mở phiếu tái cấu trúc, không tự commit gì. Mọi quyết định làm hay không, làm ứng viên nào, thuộc về người dùng. Ứng viên được chọn đi tiếp vào vòng `grilling` để chốt hình dạng trước khi bất kỳ dòng code nào bị đụng vào.

## Phụ thuộc

- **Từ vựng:** toàn bộ khảo sát nói bằng bộ từ của `codebase-design` — module, giao diện (interface), độ sâu, seam (điểm nối), adapter, đòn bẩy (leverage), tính khu trú (locality) — dùng đúng từ, không thay bằng "component", "service", "API", "boundary". Chưa nạp skill đó thì nạp trước; không có bộ từ chung, báo cáo sẽ trượt thành những lời khuyên chung chung kiểu "nên dọn code chỗ này".
- **Ngôn ngữ miền:** nếu dự án có GLOSSARY (sổ thuật ngữ, theo `domain-modeling`) và các ADR (bản ghi quyết định kiến trúc), đọc chúng *trước* khi thực địa. Thuật ngữ trong báo cáo dùng từ của GLOSSARY; quyết định đã ghi ADR thì không lôi ra tranh lại, trừ khi ma sát thật đủ nặng để đáng mở lại (và phải ghi rõ trong thẻ ứng viên).
- **Chốt ứng viên:** `grilling` (phỏng vấn truy vấn theo cây quyết định) và `domain-modeling` (cập nhật GLOSSARY/ADR khi quyết định kết tinh).

## Khi nào dùng, khi nào không

Dùng khi:

- Một codebase đã sống đủ lâu để có vùng hay sửa, vùng hay sinh bug, vùng không ai dám đụng.
- Người dùng hỏi thẳng "nên tái cấu trúc chỗ nào trước" hoặc muốn một vòng rà soát kiến trúc theo chu kỳ.
- Cần sinh việc có chất lượng cho tuyến điều phối: báo cáo của skill này là nguồn phiếu tái cấu trúc có căn cứ, thay vì việc tự nghĩ.

Không dùng khi:

- Codebase còn xanh hoặc sắp viết lại toàn bộ — khảo sát hình dạng của thứ sắp bỏ là phí phiên.
- Việc cần làm đã rõ (một bug cụ thể, một tính năng cụ thể): đi thẳng vào việc đó, đừng vòng qua khảo sát.
- Quét nợ kỹ thuật theo mẫu lỗi AI điển hình trong code mới sinh — đó là `ai-code-debt`. Skill này khảo sát *hình dạng kiến trúc* của code đã sống, khác đối tượng.

## Pha 1 — Khảo sát: khoanh vùng từ lịch sử commit, rồi đi thực địa

**Khoanh vùng trước khi nhìn (nguyên tắc YAGNI — đừng xây cho nhu cầu chưa có).** Làm sâu một module chỉ trả lãi bằng cách làm các thay đổi *sau này* vào nó dễ hơn; vì vậy trọng số lớn nhất thuộc về những phần code đang được thay đổi thật. Quyết định xem ở đâu trước khi xem:

- Nếu người dùng đã nêu hướng (một module, một hệ con, một điểm đau cụ thể), lấy hướng đó, bỏ qua suy luận bên dưới.
- Nếu không, đi ngược lịch sử commit một đoạn đủ dài để tìm **vùng nóng**: các file và thư mục cứ xuất hiện lặp lại trong các commit gần đây. Cách làm thực tế: đếm tần suất file trong lịch sử (`git log --name-only` trong một cửa sổ thời gian, cộng dồn theo file/thư mục), kết hợp độ gần đây (sửa nhiều *và* mới sửa gần đây mới là nóng; sửa nhiều nhưng lần cuối cách đây hai năm là vùng đã nguội). Nếu thay đổi rải đều không có vùng nóng rõ, mở rộng lưới ra toàn repo nhưng ghi rõ độ tin của khảo sát giảm.
- Nếu repo không có lịch sử git tử tế (mới chép về, lịch sử bị nén), nói thẳng giới hạn đó và dựa vào thực địa thuần tuý.

**Đi thực địa bằng agent phụ ngữ cảnh mới.** Mở một agent phụ với ngữ cảnh sạch đi dọc codebase trong vùng đã khoanh, ghi lại nơi nó *trải nghiệm* ma sát — không chạy theo một bảng gợi ý cứng nhắc, nhưng các câu hỏi sau là la bàn:

- Hiểu một khái niệm phải nhảy qua bao nhiêu module nhỏ?
- Module nào nông — giao diện gần phức tạp ngang phần ruột?
- Hàm thuần được tách ra chỉ để test được, nhưng bug thật lại nấp ở cách chúng được gọi (mất tính khu trú)?
- Module nào liên kết chặt đang rò chi tiết qua seam của chúng?
- Phần nào chưa có test, hoặc khó test qua giao diện hiện tại của nó?
- Một thay đổi nghiệp vụ điển hình ở vùng này chạm bao nhiêu file? Con số đó có tương xứng với bản chất của thay đổi không, hay đang bị hình dạng code khuếch đại lên?
- Có khái niệm nào của miền mà code gọi bằng ba bốn tên khác nhau ở ba bốn nơi không (dấu hiệu ngôn ngữ miền chưa có chỗ neo — đối chiếu GLOSSARY)?

Agent phụ thực địa trả về ghi chép thô có dẫn chứng (file, dòng, quan sát cụ thể), không trả kết luận kiến trúc — kết luận là việc của pha 2, sau khi đã đối chiếu ghi chép với lịch sử commit và ADR.

Áp **phép thử xoá** cho mọi ứng viên nghi nông: xoá nó đi thì sự phức tạp *dồn lại* (tín hiệu tốt — nó đang gánh việc) hay chỉ *dời đi nơi khác* (nó chỉ là lớp chuyển tiếp)?

## Pha 2 — Báo cáo ứng viên có xếp hạng

Trình kết quả thành một báo cáo — HTML tự chứa (một file, mở được ngay, có sơ đồ trước/sau) hoặc Markdown nếu người dùng muốn nhẹ — đặt ngoài repo (thư mục tạm hoặc thư mục tài liệu của goal), không commit vào codebase được khảo sát. Mỗi ứng viên là một thẻ gồm:

- **File/module liên quan:** liệt kê cụ thể.
- **Vấn đề:** ma sát là gì, một câu, nói bằng từ vựng của `codebase-design` và thuật ngữ miền của GLOSSARY.
- **Đề xuất:** thay đổi gì, một câu, ngôn ngữ thường.
- **Lợi ích:** diễn đạt bằng đòn bẩy và tính khu trú, và test sẽ khá lên thế nào.
- **Sơ đồ trước/sau:** đặt cạnh nhau, cho thấy độ nông hiện tại và hình dạng sau khi làm sâu. Sơ đồ gánh phần lớn việc thuyết phục; nếu sơ đồ cần một đoạn văn dài mới hiểu được, vẽ lại sơ đồ.
- **Mức khuyến nghị:** một trong ba — **Mạnh** (ma sát rõ, đòn bẩy cao, rủi ro chứa được), **Đáng xét** (có giá trị nhưng còn đánh đổi chưa rõ), **Phỏng đoán** (thấy mùi nhưng bằng chứng mỏng). Mức này là xếp hạng để ưu tiên, không phải điểm số giả chính xác.
- **Rủi ro:** bán kính ảnh hưởng (bao nhiêu nơi gọi phải đổi), test hiện có che được tới đâu, có đụng vùng đang nóng không.
- **Cảnh báo ADR** (nếu có): ứng viên mâu thuẫn một ADR đã ghi — chỉ nêu khi ma sát thật đủ đáng để mở lại quyết định đó, và ghi rõ "mâu thuẫn ADR-XXXX, đáng mở lại vì…". Đừng liệt kê mọi tái cấu trúc lý thuyết mà ADR đã cấm.

Cuối báo cáo là mục **Khuyến nghị số một**: ứng viên nên làm trước, và vì sao.

Ở pha này **chưa đề xuất giao diện chi tiết** cho bất kỳ ứng viên nào. Vẽ giao diện là việc của pha sau, chỉ cho ứng viên được chọn. Báo cáo xong thì hỏi người dùng: chọn ứng viên nào để đào sâu?

### Thước xếp hạng ứng viên

Mức khuyến nghị của mỗi thẻ được quyết bằng bốn trục sau — ghi điểm từng trục trong thẻ để người đọc thấy xếp hạng đến từ đâu, không phải từ cảm tính:

| Trục | Mạnh khi | Yếu đi khi |
|---|---|---|
| **Mức nóng** | Vùng nằm trong nhóm file sửa nhiều và sửa gần đây nhất của repo | Vùng đã nguội, ít ai đụng |
| **Độ nông / ma sát** | Phép thử xoá cho thấy phức tạp dồn lại rõ; rò rỉ qua seam có dẫn chứng cụ thể | Ma sát chỉ là cảm giác, không trỏ được file/dòng |
| **Độ che của test** | Đã có test ở các seam lân cận để tái cấu trúc mà có lưới đỡ | Vùng không test, phải dựng lưới đỡ trước mới dám đụng |
| **Bán kính ảnh hưởng** | Ít nơi gọi, thay đổi chứa được trong một cụm | Chạm giao diện mà nhiều nơi phụ thuộc, phải đi theo trình tự mở rộng–thu hẹp |

Ba trục đầu thuận và trục cuối chứa được → **Mạnh**. Trộn lẫn, còn đánh đổi chưa rõ → **Đáng xét**. Bằng chứng mỏng ở bất kỳ trục nào trong hai trục đầu → **Phỏng đoán**, dù các trục còn lại có đẹp.

### Khung báo cáo

Báo cáo mở đầu bằng bốn dòng định vị, rồi tới các thẻ ứng viên, rồi khuyến nghị số một — không có đoạn giới thiệu dài:

```markdown
# Khảo sát kiến trúc — <tên repo>
Ngày: <ngày> · Lịch sử commit đã dùng: <khoảng> · Phạm vi: <vùng khoanh / toàn repo>
Vòng trước: <ngày + số ứng viên đã xử lý, nếu có>

## Ứng viên 1 — <tên việc làm sâu, gọi bằng thuật ngữ miền>
Mức: Mạnh / Đáng xét / Phỏng đoán · File: <...>
Vấn đề: <...> · Đề xuất: <...> · Lợi ích: <...> · Rủi ro: <...>
[Sơ đồ trước/sau]

## Khuyến nghị số một
<ứng viên + một câu vì sao>
```

## Pha 3 — Chốt ứng viên được chọn bằng grilling

Khi người dùng chọn một ứng viên, chuyển sang skill `grilling` để đi cây quyết định với anh ấy: ràng buộc, phụ thuộc, hình dạng của module sau khi làm sâu, cái gì nằm sau seam, test nào sống sót. Trong lúc quyết định kết tinh, cập nhật qua `domain-modeling` ngay tại chỗ:

- Module sau làm sâu được đặt tên theo một khái niệm chưa có trong GLOSSARY? Thêm thuật ngữ vào GLOSSARY (tạo file lười biếng nếu chưa có).
- Một thuật ngữ mờ được mài sắc trong lúc bàn? Cập nhật GLOSSARY ngay lúc đó.
- người dùng bác ứng viên với một lý do có sức nặng (lý do mà một người khảo sát tương lai cần biết để khỏi đề xuất lại đúng thứ đó)? Đề xuất ghi một ADR: "Em ghi quyết định này thành ADR để các vòng khảo sát sau không đề xuất lại nhé?" Chỉ đề xuất khi lý do thật sự cần cho người sau; bỏ qua lý do nhất thời ("giờ chưa đáng làm") và lý do hiển nhiên.
- Muốn thử nhiều phương án giao diện cho module sau làm sâu? Dùng mẫu "thiết kế hai lần" của `codebase-design`: nhiều agent phụ thiết kế giao diện theo các hướng cực đoan khác nhau rồi so sánh.

Sau khi chốt xong ở pha 3, việc tái cấu trúc tự nó đi theo đường bình thường của nhà: thành phiếu/spec rồi giao qua `coding-agent-orchestrator` hoặc làm trực tiếp tuỳ quy mô — skill này không quản khâu đó.

## Nhịp định kỳ và đối chiếu vòng trước

Skill này sinh ra để chạy lặp lại, không phải chạy một lần:

- **Nhịp gợi ý:** một vòng sau mỗi đợt phát triển lớn chạm vào vùng nóng (một tính năng lớn xong, một đợt sửa bug dồn dập), hoặc khi người dùng thấy "codebase bắt đầu khó đi" — không chạy theo lịch cứng khi repo đang yên.
- **Mở đầu vòng mới bằng báo cáo vòng trước:** ứng viên nào đã làm (đánh dấu xong, ghi kết quả), ứng viên nào bị bác kèm ADR (loại khỏi khảo sát lần này), ứng viên nào còn nguyên (đánh giá lại bằng chứng — mức nóng của nó có thể đã đổi).
- **Không đề xuất lại nguyên xi:** ứng viên vòng trước còn nguyên chỉ quay lại nếu bằng chứng thay đổi (vùng nóng hơn, ma sát nặng hơn, test đã che tốt hơn). Lặp lại y nguyên một đề xuất không có gì mới là cách nhanh nhất làm người dùng ngừng đọc báo cáo.

## Kiểm chứng & giới hạn

- Mọi ứng viên phải trỏ được vào bằng chứng cụ thể: file, lịch sử commit, hoặc quan sát thực địa ghi lại được. Ứng viên nào chỉ dựa vào cảm giác "code này xấu" thì hạ xuống mức Phỏng đoán hoặc bỏ.
- Vùng nóng là tín hiệu ưu tiên, không phải chân lý: một file sửa nhiều lần vì nó là file cấu hình trung tâm khác hẳn một file sửa nhiều lần vì hình dạng của nó gây lỗi. Thực địa phải phân biệt hai trường hợp này trước khi kết luận.
- Báo cáo là ảnh chụp tại một thời điểm, trên một lịch sử commit cụ thể — ghi ngày khảo sát và khoảng lịch sử đã dùng vào đầu báo cáo.
- Khảo sát không thay thế đo đạc hiệu năng hay phân tích bảo mật; ma sát kiến trúc là một trục, không phải mọi trục.

## Điểm agent hay đoán sai

- Tự ý bắt tay tái cấu trúc ứng viên "rõ ràng nhất" sau khi khảo sát — vi phạm ranh giới cứng của skill; đầu ra là báo cáo và một câu hỏi chọn, quyết định thuộc về người dùng.
- Khảo sát đều toàn repo thay vì khoanh vùng nóng trước: làm sâu một module không ai sửa nữa là đầu tư không bao giờ thu hồi; trọng số phải đi theo lịch sử thay đổi thật.
- Đề xuất giao diện chi tiết cho mọi ứng viên ngay trong báo cáo — pha báo cáo chỉ xếp hạng ứng viên; thiết kế giao diện thuộc pha grilling cho ứng viên được chọn, làm sớm là phí công và neo lựa chọn.
- Lôi các quyết định đã ghi ADR ra tranh lại hàng loạt — ADR chỉ được mở lại khi ma sát thật đủ nặng và phải gắn cảnh báo rõ; còn lại, tôn trọng quyết định đã chốt.
- Trượt từ vựng trong báo cáo ("component này nên thành service boundary…") — báo cáo phải nói đúng bộ từ của `codebase-design`, vì chính sự nhất quán đó làm các vòng khảo sát sau so sánh được với vòng này.
