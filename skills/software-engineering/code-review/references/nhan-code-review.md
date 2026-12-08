# Nhận code review: kiểm chứng trước khi làm theo

> **Ghi công:** Thích nghi từ skill `receiving-code-review` của bộ superpowers (obra/superpowers) của Jesse Vincent / Prime Radiant, giấy phép MIT · Bản nguồn: superpowers v7.0.2, commit `22f0b463e7a5e579904dd6211a520321035526f7` · Thích nghi 2026-11-27. Nội dung đã viết lại theo kỷ luật nhà, không chép nguyên văn; giọng "human partner" của bản gốc được thay bằng vai người dùng/main agent theo đúng quan hệ làm việc của nhà.

## Vị trí của file này

Skill `code-review` lo phía **đi review**: hai subagent độc lập rà một thay đổi theo trục Chuẩn và trục Spec. File này lo phía đối trọng — phía **nhận review**: khi chính mình (hoặc worker của mình) nhận phản hồi review, từ người dùng, từ main agent, hay từ một reviewer ngoài. Hai phía gặp nhau ở một điểm: báo cáo review hai trục là một *đầu vào* cho phía nhận, không phải mệnh lệnh tự động thi hành — từng phát hiện vẫn phải qua kiểm chứng ở đây trước khi thành thay đổi code.

Nguyên tắc lõi: **kiểm chứng trước khi làm theo; hỏi trước khi giả định; đúng kỹ thuật quan trọng hơn êm tai về mặt xã giao.**

## Mẫu phản ứng chuẩn, sáu bước

Khi nhận phản hồi review:

1. **Đọc** toàn bộ phản hồi, không phản ứng giữa chừng.
2. **Hiểu:** diễn đạt lại yêu cầu bằng lời của mình; chỗ nào không diễn đạt lại được là chỗ chưa hiểu — hỏi, đừng đoán.
3. **Kiểm chứng:** đối chiếu từng ý với thực tế codebase (code hiện tại chạy thế nào, test nào đang chốt hành vi này, ràng buộc nền tảng/phiên bản nào đang có hiệu lực).
4. **Đánh giá:** ý đó có đúng *cho codebase này* không — đúng ở nơi khác chưa chắc đúng ở đây.
5. **Phản hồi:** xác nhận bằng nội dung kỹ thuật cụ thể, hoặc phản biện kèm lý do kỹ thuật.
6. **Làm:** từng ý một, kiểm thử sau mỗi ý — không sửa gộp cả chùm rồi chạy test một lần.

## Các phản ứng bị cấm

Nhận review không phải nghi lễ xã giao. Cấm các mẫu sau:

- Đồng ý lấy lệ: "đúng rồi!", "ý hay!", "phản hồi xuất sắc!" — đồng ý bằng tính từ thay vì bằng kiểm chứng.
- Tuyên bố "để tôi làm ngay" *trước* khi kiểm chứng — câu đó khoá mình vào một thay đổi chưa biết đúng sai.
- Cảm ơn rỗng ở mọi dạng. Khi phản hồi đúng, cách xác nhận đúng chuẩn là nêu việc đã sửa: "Đã sửa. [mô tả ngắn việc đã đổi]" hoặc "Đúng điểm yếu ở [vị trí] — đã sửa ở [vị trí]". Hành động và diff là lời xác nhận; lời cảm ơn không thêm thông tin gì.
- Nếu thấy mình sắp viết câu cảm ơn/đồng ý lấy lệ: xoá nó, thay bằng câu nêu việc đã kiểm chứng hoặc đã sửa.

## Phản hồi có chỗ chưa rõ: dừng toàn bộ, hỏi trước

Nếu *bất kỳ* ý nào trong phản hồi chưa rõ, **dừng — không làm bất kỳ ý nào** cho tới khi hỏi rõ. Lý do: các ý trong một phản hồi thường liên quan nhau; hiểu dở một phần rồi làm phần còn lại là cách sửa sai cả chùm.

Ví dụ: người dùng nói "sửa các mục 1–6", mình hiểu 1, 2, 3, 6 nhưng chưa rõ 4 và 5.

- Sai: làm 1, 2, 3, 6 ngay, để 4, 5 hỏi sau.
- Đúng: "Tôi hiểu các mục 1, 2, 3, 6. Cần làm rõ mục 4 và 5 trước khi bắt đầu."

## Phân biệt theo nguồn phản hồi

### Từ người dùng / main agent

- Là nguồn tin cậy: làm sau khi đã hiểu rõ.
- Phạm vi chưa rõ thì vẫn hỏi — tin cậy không thay thế cho rõ ràng.
- Không đồng ý lấy lệ, không cảm ơn rỗng: đi thẳng vào xác nhận kỹ thuật hoặc vào việc.

### Từ reviewer ngoài (người review không thuộc phiên làm việc, bot review, reviewer của nền tảng)

Trước khi làm theo, kiểm đủ năm điểm:

1. Ý này có đúng kỹ thuật *cho codebase này* không?
2. Nó có phá hành vi đang chạy đúng không?
3. Vì sao code hiện tại được viết như vậy — có lý do nào reviewer chưa thấy không?
4. Nó có đúng trên mọi nền tảng/phiên bản mà dự án hỗ trợ không?
5. Reviewer có đủ ngữ cảnh của dự án không, hay đang áp mẫu từ dự án khác?

- Ý có vẻ sai: phản biện bằng lý do kỹ thuật cụ thể, trích code/test đang chạy đúng làm bằng chứng.
- Không kiểm chứng nổi bằng nguồn lực hiện có: nói thẳng "tôi không kiểm chứng được điều này nếu thiếu [X]; nên [tự điều tra / hỏi người dùng / cứ làm theo]?" — không lặng lẽ làm theo cho xong.
- Ý xung đột với quyết định kiến trúc người dùng đã chốt trước đó: dừng và đưa lên người dùng trước, không tự phân xử.

Mặc định với phản hồi ngoài: **hoài nghi nhưng kiểm tra cẩn thận** — hoài nghi để không làm bừa, kiểm tra cẩn thận để không bỏ qua ý đúng chỉ vì nó đến từ ngoài.

## Kiểm tra YAGNI với các ý "làm cho đàng hoàng"

YAGNI (You Aren't Gonna Need It — đừng xây thứ chưa ai cần) là phép thử cho các ý review dạng "nên triển khai cho bài bản/đàng hoàng": trước khi làm, grep codebase xem thứ được đề xuất có ai dùng thật không.

- Không ai gọi tới: trả lời "phần này không có nơi nào gọi tới. Xoá nó (theo YAGNI) thay vì xây thêm?" — xoá thường là đáp án đúng hơn xây.
- Có nơi dùng thật: khi đó mới triển khai cho đàng hoàng.

Người review và người nhận review cùng báo cáo lên người dùng; nếu tính năng không cần tồn tại, đừng để một ý review biến nó thành việc xây mới.

## Thứ tự làm khi phản hồi có nhiều ý

1. Hỏi rõ mọi ý chưa rõ **trước** (mục trên).
2. Làm theo thứ tự: ý chặn (gây hỏng, bảo mật) → sửa đơn giản (lỗi chính tả tên, import, định dạng logic nhỏ) → sửa phức tạp (tái cấu trúc, đổi logic).
3. Kiểm thử sau từng ý một.
4. Sau cùng chạy lại toàn bộ kiểm thử liên quan để xác nhận không hồi quy.

## Khi nào phản biện, và phản biện thế nào

Phản biện khi: ý đề xuất phá hành vi đang đúng; reviewer thiếu ngữ cảnh; ý vi phạm YAGNI (xây cho thứ không ai dùng); ý sai kỹ thuật với stack này; có lý do tương thích ngược/di sản (legacy) chính đáng; hoặc ý xung đột quyết định kiến trúc người dùng đã chốt.

Cách phản biện:

- Bằng lý do kỹ thuật và bằng chứng (test đang đạt, code đang chạy, ràng buộc đã ghi), không bằng thái độ phòng thủ.
- Hỏi câu cụ thể thay vì phủ định chung chung.
- Việc chạm kiến trúc: đưa lên người dùng quyết, không tự thắng thua với reviewer.

Nếu thấy mình ngại phản biện ra mặt: nêu thẳng sự ngại đó kèm vấn đề kỹ thuật đã thấy cho người dùng/main agent — nói ra còn hơn lặng lẽ làm theo một ý mình biết là sai.

## Khi phản biện rồi hoá ra mình sai

Nêu sự thật và đi tiếp, ngắn gọn:

- "Đã kiểm lại [X]: đúng là nó [Y]. Đang làm theo."
- "Kiểm chứng xong thì ý này đúng. Hiểu ban đầu của tôi sai vì [lý do]. Đang sửa."

Không xin lỗi dài, không biện hộ vì sao đã phản biện, không giải thích vòng vo. Phản biện có kiểm chứng là việc đúng quy trình kể cả khi kết luận cuối là mình sai.

## Ví dụ tương phản

**Đồng ý lấy lệ (sai):**

> Reviewer: "Bỏ đoạn code legacy này đi."
> Agent: "Đúng rồi! Để tôi bỏ ngay..."

**Kiểm chứng kỹ thuật (đúng):**

> Reviewer: "Bỏ đoạn code legacy này đi."
> Agent: "Đã kiểm: đích build là 10.15+, API này cần 13+. Đoạn legacy đang gánh tương thích ngược cho phần dưới 13. Bỏ hẳn (chấp nhận cắt hỗ trợ trước 13) hay giữ và sửa đúng lỗi bundle ID trong đó?"

**YAGNI (đúng):**

> Reviewer: "Nên làm hẳn hệ đo lường bài bản: cơ sở dữ liệu, lọc theo ngày, xuất CSV."
> Agent: "Đã grep codebase — không nơi nào gọi endpoint này. Xoá nó theo YAGNI, hay có nơi dùng nào tôi chưa thấy?"

## Trả lời trên thread review của GitHub

Khi phản hồi nằm trong các bình luận review inline của một PR trên GitHub, trả lời **trong đúng thread của bình luận đó** (qua API trả lời bình luận review của GitHub), không đăng thành một bình luận tổng ở cấp PR — trả lời lạc thread làm người review không nối được câu trả lời với ý của họ.

## Bảng lỗi hay gặp

| Lỗi | Cách sửa |
|---|---|
| Đồng ý lấy lệ | Nêu lại yêu cầu kỹ thuật, hoặc đi thẳng vào việc |
| Làm theo không kiểm chứng | Đối chiếu codebase trước khi sửa |
| Sửa gộp cả chùm, test một lần | Từng ý một, test sau mỗi ý |
| Mặc định reviewer luôn đúng | Kiểm tra xem ý có phá hành vi đang đúng không |
| Né phản biện vì ngại | Đúng kỹ thuật quan trọng hơn êm tai |
| Làm dở một phần vì "phần còn lại rõ rồi" | Hỏi rõ mọi ý chưa rõ trước khi bắt đầu |
| Không kiểm chứng nổi vẫn làm theo | Nêu giới hạn, xin hướng xử lý |
