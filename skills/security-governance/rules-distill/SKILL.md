---
name: "rules-distill"
description: "Quét toàn bộ bộ skill để rút các nguyên tắc xuyên suốt xuất hiện ở từ hai skill trở lên và chắt thành luật nhà, dưới dạng thêm vào, sửa lại, mở mục mới trong AGENTS.md hoặc các văn bản luật đứng; mọi ứng viên đều qua người dùng duyệt từng mục trước khi áp"
---
# Chắt nguyên tắc lặp lại từ skill thành luật nhà

> **Credits:** affaan-m/everything-claude-code — skill `rules-distill` · MIT

Khi cùng một nguyên tắc xuất hiện rải rác trong nhiều skill, nó không còn là mẹo của một skill — nó là luật nhà đang chờ được viết ra. Skill này quét bộ skill tự chế, rút các nguyên tắc xuyên suốt đó, và đề xuất đưa chúng về đúng chỗ đứng: AGENTS.md cho quy trình vận hành, mục "Điểm agent hay đoán sai" cho các bẫy lặp lại, hoặc một văn bản luật đứng cho một hệ cụ thể (kiểu GOVERNANCE.md của autoloop). Nguyên tắc làm việc là thu thập xác định, phán đoán bằng ngữ cảnh: kiểm kê bằng lệnh cho đủ và không sót, rồi đọc chéo toàn văn để phán.

Trong nhà này, AGENTS.md chỉ thay đổi theo phê duyệt của người dùng — skill này không bao giờ tự sửa luật. Nó chỉ sản xuất ứng viên kèm bản thảo, chờ duyệt từng mục.

## Khi nào dùng (When to Use)

- Người dùng muốn quét toàn bộ bộ skill để rút các nguyên tắc xuyên suốt xuất hiện ở từ hai skill trở lên và chắt thành luật nhà (AGENTS.md hoặc văn bản luật đứng).
- Mọi ứng viên luật đều qua người dùng duyệt từng mục trước khi áp — skill này chỉ đề xuất, không tự ghi luật.


## Khi nào chạy

- Định kỳ (hằng tháng) hoặc sau khi thích nghi thêm vài skill mới.
- Sau một vòng `skill-stocktake` phát hiện cùng một mẫu lặp ở nhiều skill.
- Khi cảm thấy luật nhà đang thiếu so với cách làm thực tế trong các skill.

## Pha 1 — Kiểm kê

Liệt kê toàn bộ skill trong `được lưu kèm trong thư viện cá nhân (đọc cả SKILL.md) và toàn văn các đích luật hiện có: AGENTS.md, cùng các văn bản luật đứng đang sống. Công bố số lượng đã quét ở đầu phiên. Bản gốc dùng script để quét; ở đây kiểm kê bằng lệnh liệt kê và đọc trực tiếp là đủ ở quy mô vài chục skill.

## Pha 2 — Đọc chéo và phán quyết

Gom skill thành các cụm theo chủ đề; mỗi cụm giao một agent phụ đọc chéo cùng toàn văn các đích luật. Một nguyên tắc chỉ thành ứng viên khi đạt **cả bốn** điều kiện:

1. **Xuất hiện ở từ 2 skill trở lên** — nguyên tắc chỉ có trong một skill thì ở yên trong skill đó.
2. **Viết được thành thay đổi hành vi** — dạng "làm X" hoặc "đừng làm Y"; "X quan trọng" không phải luật.
3. **Nêu được rủi ro khi vi phạm** trong một câu — không nói được hỏng gì thì chưa phải nguyên tắc chín.
4. **Chưa có trong luật hiện hành** — đối chiếu toàn văn đích luật, kể cả khi luật đang diễn đạt bằng từ khác.

Sau các cụm, gộp ứng viên xuyên cụm: khử trùng, và kiểm lại điều kiện "từ 2 skill" trên bằng chứng của **mọi** cụm cộng lại — một nguyên tắc xuất hiện một lần ở mỗi cụm nhưng tổng từ hai skill trở lên vẫn đạt.

Mỗi ứng viên nhận một phán quyết:

| Phán quyết | Nghĩa | Trình bày cho người dùng |
|---|---|---|
| Thêm vào | Thêm vào một mục đang có của AGENTS.md hoặc văn bản luật đích | Đích + bản thảo |
| Sửa lại | Nội dung luật hiện tại không chính xác hoặc chưa đủ | Đích + lý do + trước/sau |
| Mở mục mới | Thêm một mục mới vào một văn bản luật đang có | Đích + bản thảo |
| File mới | Lập một văn bản luật đứng mới | Tên file + toàn văn thảo |
| Đã có rồi | Luật hiện hành đã bao phủ, dù diễn đạt khác | Lý do một dòng |
| Quá riêng | Nên ở yên cấp skill | Trỏ tới skill liên quan |

Lý do và bằng chứng phải tự chứa: nêu đúng skill nào, mục nào chứa nguyên tắc đó. "Thêm nguyên tắc bảo mật vào AGENTS.md" là phán quyết hỏng; đạt là khi đọc xong biết ngay nguyên tắc gì, bằng chứng ở đâu, đích ở đâu, và thảo viết thế nào.

## Pha 3 — Duyệt và áp

Trình bày bảng tổng kết (số thứ tự, nguyên tắc, phán quyết, đích, độ tin cậy) kèm chi tiết từng ứng viên: bằng chứng, rủi ro khi vi phạm, bản thảo. Người dùng trả lời theo số: duyệt (áp nguyên thảo), sửa (sửa thảo rồi áp), bỏ qua. Áp xong mục nào ghi lại mục đó; kết quả của đợt lưu tại `được lưu kèm trong thư viện cá nhân kèm ngày tháng, để đợt sau không đề xuất lại những gì đã bỏ qua.

Nguyên tắc thiết kế giữ nguyên từ bản gốc: luật chỉ giữ **cái gì** (what), cách làm chi tiết (how) ở yên trong skill; bản thảo luật luôn kèm dòng trỏ về skill chứa chi tiết; và bộ lọc ba lớp (bằng chứng từ 2 skill, kiểm hành vi được không, rủi ro vi phạm) là hàng rào chống các nguyên tắc trừu tượng vô dụng lọt vào luật nhà.

## Điểm agent hay đoán sai

- Tự áp bản thảo vào AGENTS.md vì "ứng viên rõ ràng quá" — luật nhà chỉ đổi khi người dùng duyệt từng mục; rõ ràng đến đâu cũng chỉ được trình bày.
- Đề xuất nguyên tắc chỉ xuất hiện trong một skill — đó là nội dung của skill đó, thăng nó lên luật nhà làm loãng cả hai nơi.
- Viết nguyên tắc dạng khẳng định giá trị ("bảo mật là quan trọng") thay vì thay đổi hành vi — luật phải ra lệnh được và vi phạm được; không vi phạm được thì không kiểm được.
- Kiểm tra "đã có trong luật chưa" bằng grep từ khoá — luật có thể diễn đạt khác hẳn; phải đọc toàn văn đích luật trước khi kết luận chưa có.
- Quên ghi lại các ứng viên bị bỏ qua — đợt sau sẽ đề xuất lại y hệt; file kết quả của skill này là trí nhớ chống lặp.
