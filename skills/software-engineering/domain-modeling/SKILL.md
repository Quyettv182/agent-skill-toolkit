---
name: "domain-modeling"
description: "Xây và giữ ngôn ngữ chung của một dự án: duy trì GLOSSARY — sổ thuật ngữ cập nhật tại chỗ ngay khi một thuật ngữ được chốt trong hội thoại — và mở ADR, bản ghi quyết định kiến trúc, chỉ khi quyết định đủ ba tiêu chí khó đảo ngược, gây ngạc nhiên nếu thiếu ngữ cảnh, và là kết quả của một đánh đổi thật. Dùng khi thảo luận thuật ngữ của dự án, khi một quyết định kiến trúc vừa được chốt, khi viết hoặc sửa sổ thuật ngữ, hoặc khi chạy skill grilling ở chế độ lưu vết"
---
# Mô hình miền: sổ thuật ngữ và bản ghi quyết định (domain-modeling)

> **Credits:** mattpocock/skills — `domain-modeling` · MIT

Dự án càng dài, càng nhiều phiên làm việc, thứ mòn đi nhanh nhất không phải code mà là *ngôn ngữ và lý do*: cùng một từ bị dùng cho hai khái niệm khác nhau, và các quyết định kiến trúc quan trọng bị lãng quên lý do chỉ sau vài tuần, để rồi phiên sau "sửa" nhầm một lựa chọn vốn có chủ đích. Skill này là kỷ luật chủ động chống lại hai sự mòn đó: xây và mài sắc mô hình miền của dự án *ngay trong lúc thiết kế*, bằng hai công cụ — GLOSSARY (sổ thuật ngữ) và ADR (bản ghi quyết định kiến trúc).

Phân biệt quan trọng: *đọc* GLOSSARY để lấy từ vựng khi làm việc khác là một thói quen thường trực, skill nào cũng nên làm. Skill này chỉ dành cho lúc *thay đổi* mô hình: chốt thuật ngữ mới, sửa định nghĩa, ghi quyết định.

## Vị trí file theo quy ước nhà

Bản gốc đặt file ở gốc repo code (kèm các đường dẫn kiểu `.agents/`). Bản nhà đặt mọi hồ sơ miền trong **thư mục tài liệu của goal/dự án** — ví dụ `được lưu kèm trong thư viện cá nhân<slug>/files/` cho việc thuộc một goal, hoặc thư mục tài liệu của dự án độc lập:

```text
<thư mục tài liệu của dự án>/
├── GLOSSARY.md          ← sổ thuật ngữ của dự án này
└── adr/
    ├── 0001-<slug>.md
    └── 0002-<slug>.md
```

- **Mỗi dự án một GLOSSARY riêng.** Không dùng chung sổ cho hai dự án, không gộp sổ của một dự án này với sổ của một dự án khác — thuật ngữ chỉ có nghĩa trong ngữ cảnh của dự án sinh ra nó.
- **Tạo file lười biếng:** chỉ tạo khi có thứ để ghi. Chưa có GLOSSARY thì tạo khi thuật ngữ đầu tiên được chốt; chưa có thư mục `adr/` thì tạo khi ADR đầu tiên đạt chuẩn.
- Dự án lớn có nhiều ngữ cảnh con thật sự tách bạch mới cần file bản đồ `GLOSSARY-MAP.md` — xem [references/glossary-format.md](references/glossary-format.md). Mặc định là một ngữ cảnh, một sổ.

## Khi nào dùng, khi nào không

Dùng khi: đang thảo luận và thuật ngữ của dự án bắt đầu mờ hoặc bị dùng chồng nghĩa; một quyết định kiến trúc vừa được chốt trong hội thoại; người dùng yêu cầu viết/sửa sổ thuật ngữ hay ghi lại một quyết định; hoặc đang chạy `grilling` ở chế độ lưu vết — skill đó uỷ thác toàn bộ phần ghi vết cho skill này.

Không dùng khi: chỉ cần *tra* một thuật ngữ đã có (mở GLOSSARY đọc là xong, không cần nghi thức); quyết định vừa chốt không đủ ba tiêu chí ADR (xem dưới) — ghi vào nhật ký tiến độ của dự án là đủ; hoặc việc cần ghi là luật vận hành của agent — đó là đối tượng của `rules-distill` (luật nhà cho agent), không phải ngôn ngữ và quyết định của dự án.

## Khung & phương pháp

### GLOSSARY — sổ thuật ngữ sống

Sổ thuật ngữ là danh sách các thuật ngữ *riêng của dự án này*, mỗi thuật ngữ một định nghĩa chặt 1–2 câu kèm dòng các từ cần tránh. Format đầy đủ và luật viết nằm ở [references/glossary-format.md](references/glossary-format.md). Ba nguyên tắc cốt lõi:

- **Cập nhật tại chỗ, ngay khi chốt.** Thuật ngữ được mài sắc ở phút nào thì sửa sổ ở phút đó, ngay trong phiên. Không ghi chú "để sau này cập nhật" — batch dồn cuối phiên là cách sổ chết.
- **Sổ chỉ chứa ngôn ngữ, không chứa cài đặt.** Không chi tiết triển khai, không yêu cầu, không quyết định. Sổ là sổ thuật ngữ và chỉ là sổ thuật ngữ.
- **Có quan điểm.** Khi nhiều từ cùng chỉ một khái niệm, chọn một từ chuẩn, các từ còn lại vào danh sách tránh. Sổ trung lập không giúp được ai.

### ADR — chỉ khi đủ ba tiêu chí

ADR (Architecture Decision Record — bản ghi quyết định kiến trúc) là một file ngắn ghi một quyết định và lý do của nó. Chỉ *đề xuất* mở ADR khi đủ **cả ba** tiêu chí:

1. **Khó đảo ngược** — đổi ý sau này tốn kém đáng kể.
2. **Gây ngạc nhiên nếu thiếu ngữ cảnh** — người đọc tương lai sẽ hỏi "sao lại làm thế này?".
3. **Là kết quả của một đánh đổi thật** — từng có phương án khác thật và đã chọn vì lý do cụ thể.

Thiếu một tiêu chí cũng bỏ qua: quyết định dễ đảo thì cứ đảo; quyết định hiển nhiên thì không ai thắc mắc; không có đánh đổi thì không có gì đáng ghi. Format và danh sách những gì thường đạt chuẩn nằm ở [references/adr-format.md](references/adr-format.md). ADR viết ngắn — một đoạn văn là đủ; giá trị nằm ở việc quyết định và lý do được ghi lại, không nằm ở độ dài.

## Quy trình trong phiên

Đây là kỷ luật *chủ động*, chạy nền trong lúc thiết kế và thảo luận, gồm năm hành vi:

1. **Đối chiếu sổ khi có xung đột.** Người dùng dùng một thuật ngữ trái với định nghĩa đã có trong GLOSSARY — gọi tên ngay: "Sổ định nghĩa 'huỷ đơn' là X, nhưng câu này nghe như anh đang nói Y. Là cái nào?" Đừng để hai nghĩa cùng trôi qua.
2. **Mài sắc ngôn ngữ mờ.** Người dùng dùng từ mơ hồ hoặc đa nghĩa ("tài khoản" — là khách hàng hay người dùng đăng nhập?) — đề xuất một thuật ngữ chuẩn chính xác và hỏi xác nhận.
3. **Thử bằng kịch bản cụ thể.** Khi quan hệ giữa các khái niệm đang được bàn, bịa các kịch bản biên để ép sự chính xác: trường hợp một đơn thuộc hai ngữ cảnh thì sao, một generator vừa là công cụ vừa là sản phẩm bán thì ranh giới nằm ở đâu. Kịch bản cụ thể lôi ra những chỗ định nghĩa hiện tại không trả lời được.
4. **Đối chiếu với code và tài liệu thật.** Người dùng nói hệ thống hoạt động thế này, nhưng code/tài liệu nói khác — nêu mâu thuẫn ra và hỏi đâu là đúng, thay vì chọn thầm một phía.
5. **Ghi lại ngay khi kết tinh.** Thuật ngữ vừa chốt → cập nhật GLOSSARY tại chỗ. Quyết định vừa chốt và đủ ba tiêu chí → đề xuất mở ADR, được đồng ý thì viết ngay theo format, đánh số tiếp theo trong thư mục `adr/`.

## Kiểm chứng & giới hạn

- Sổ tốt được nhận ra bằng: một phiên làm việc mới mở sổ lên là dùng đúng từ vựng ngay, không phải hỏi lại nghĩa; và không còn hai từ dùng lẫn cho cùng một khái niệm trong tài liệu dự án.
- ADR tốt được nhận ra bằng: khi có người (hoặc agent ở phiên sau) định đổi một quyết định cũ, ADR trả lời được "vì sao hồi đó chọn vậy" trong một đoạn văn.
- GLOSSARY không phải spec và không thay spec: định nghĩa thuật ngữ không kéo theo yêu cầu hành vi. Nếu một mục trong sổ bắt đầu phình ra thành mô tả cách hệ thống phải chạy, đó là dấu hiệu nó thuộc về tài liệu đặc tả, không thuộc sổ.
- Kỷ luật này có chi phí: ghi tại chỗ làm chậm nhịp hội thoại một chút. Đó là lý do ADR bị cổng ba tiêu chí chặn lại, và GLOSSARY chỉ nhận thuật ngữ riêng của dự án — ghi mọi thứ là cách nhanh nhất để không ai đọc sổ nữa.

## Điểm agent hay đoán sai

- Mở ADR cho mọi quyết định vừa chốt, kể cả quyết định dễ đảo ngược hoặc hiển nhiên — ADR lạm phát làm loãng đúng những quyết định đáng đọc; ba tiêu chí là cổng cứng, thiếu một cũng không ghi.
- Dồn việc cập nhật GLOSSARY xuống cuối phiên hoặc cuối dự án — thuật ngữ phải vào sổ tại chỗ, ngay khi được chốt; để sau là mất.
- Biến GLOSSARY thành đặc tả trá hình: nhét chi tiết cài đặt, yêu cầu hành vi, quyết định triển khai vào mục thuật ngữ — sổ chỉ giữ định nghĩa ngôn ngữ.
- Ghi cả từ đồng nghĩa như các lựa chọn ngang hàng thay vì chọn một từ chuẩn và liệt kê phần còn lại vào dòng "Tránh" — sổ trung lập là sổ vô dụng.
- Tạo sẵn GLOSSARY rỗng và thư mục `adr/` rỗng khi mở dự án mới "cho có cấu trúc" — tạo lười biếng, chỉ khi có nội dung đầu tiên để ghi.
- Dùng một sổ chung cho nhiều dự án hoặc bê nguyên đường dẫn kiểu repo code (`.agents/`, `docs/adr/` ở gốc repo) thay cho thư mục tài liệu của goal/dự án theo quy ước nhà.
