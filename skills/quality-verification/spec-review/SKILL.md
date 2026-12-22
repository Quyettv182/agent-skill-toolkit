---
name: "spec-review"
description: "Audit một tài liệu thiết kế/đặc tả/README kỹ thuật đã viết xong bằng các reviewer subagent ngữ cảnh tươi (chỉ nhận tài liệu và danh sách đọc nền đã duyệt, không nhận lịch sử soạn thảo): stage Comprehension bắt buộc (reviewer đọc tài liệu trần và paraphrase lại để lộ chỗ hiểu lệch lặng lẽ), stage Critic theo vòng lặp finding có kỷ luật dừng, stage Implementation Readiness khi tài liệu có phần kế hoạch triển khai, và pha resolve phân loại từng finding thành CONTEST (bắt buộc trích bằng chứng reviewer đọc được) / ESCALATE / PROPOSE FIX / DECLINE trước khi người dùng duyệt sửa. Dùng khi một đặc tả cần audit trước khi triển khai hoặc trước khi giao tuyến điều phối. Không dùng cho đặc tả đang viết dở (đi grilling), đầu ra không phải tài liệu thiết kế (đi santa-method), code/diff (đi defect-discovery), hay đối chiếu tài liệu với code (đi drift-report)"
---
# Review đặc tả thiết kế bằng reviewer ngữ cảnh tươi (spec-review)

> **Credits:** google/elephant-goldfish-model — các skill `egm-review`, `egm-review-loop`, `egm-resolve` (Google) · Apache-2.0

Một tài liệu thiết kế/đặc tả đã viết xong thường được chính tác giả của nó (người hoặc agent đã soạn) tự đọc lại — và người soạn mang đúng những giả định ngầm đã sinh ra các khoảng trống trong tài liệu, nên tự rà không thấy chúng. Skill này audit một tài liệu đã có bản viết bằng **reviewer ngữ cảnh tươi**: các subagent chỉ nhận tài liệu (và danh sách đọc nền đã được duyệt), không nhận lịch sử hội thoại soạn thảo, nên chúng đọc như một người mới vào dự án. Mọi finding được xử lý qua một pha phân loại có kỷ luật trước khi sửa, và mọi báo cáo ghi ra file — không dump vào chat.

## Điều kiện cứng (đọc trước khi chạy)

1. **"Ngữ cảnh tươi" là kỷ luật tầng prompt, không phải sandbox kỹ thuật.** Cách ly của reviewer đến từ việc spawn subagent mới và chỉ cấp đúng tài liệu + danh sách đọc đã duyệt — không có gì bảo đảm ở tầng hệ thống rằng reviewer không thể đọc thêm. Không bao giờ tuyên bố mức cách ly này là bảo đảm cứng, trong bất kỳ báo cáo hay tài liệu nào.
2. **Fail-closed:** nếu môi trường không spawn được subagent ngữ cảnh tươi, **dừng và nói thẳng** — review trong cùng ngữ cảnh với phía soạn thảo không phải review độc lập, và không được giả vờ đã chạy. (Đây là luật upstream tự đặt và nhà giữ nguyên.)
3. **Direct dispatch, không lớp tổng hợp trung gian.** Agent chính spawn thẳng từng reviewer và nhận báo cáo thô của chúng. Không dựng lớp subagent-spawn-subagent (đụng trần độ sâu của nhà), và riêng stage Comprehension tuyệt đối không qua bất kỳ lớp tổng hợp nào — lớp tổng hợp làm rơi phần paraphrase, là phần giá trị nhất của stage đó.
4. **Artifact-first:** mọi báo cáo ghi ra file trong thư mục làm việc của dự án; chat chỉ nhận đường dẫn file + số đếm tóm tắt.
5. **Cổng duyệt theo luật nhà:** sau mỗi stage và ở pha resolve, dừng lại chờ người dùng quyết bằng **trả lời chữ trong chat**, mỗi lần đúng **một quyết định**; lựa chọn mặc định luôn là đi tiếp. Không chép cơ chế cổng modal/từ-khoá của upstream.

## Khi nào dùng, khi nào không

Dùng khi: một tài liệu **thiết kế/đặc tả/README kỹ thuật đã có bản viết hoàn chỉnh** cần audit trước khi triển khai, hoặc trước khi giao cho tuyến điều phối coding agent làm căn cứ.

Không dùng khi:

- Đặc tả chưa viết xong, đang chốt quyết định thiết kế → `grilling` (skill đó lo trước và trong khi viết; skill này lo sau khi đã có bản viết).
- Đầu ra cần kiểm chứng không phải tài liệu thiết kế (bài viết, phân tích, bản phát hành, quyết định) → `santa-method` theo thang chấm chung.
- Đối tượng là code/diff → `defect-discovery` / `code-security-review` / chẩn đoán bug đi `diagnosing-bugs`.
- Cần so tài liệu với code hiện tại xem lệch tới đâu → `drift-report` (skill này audit chất lượng nội tại của tài liệu, không đối chiếu code).

## Đầu vào và Intake

- **TargetFile** (bắt buộc): đường dẫn tài liệu đích. Thiếu thì hỏi đúng một câu rồi dừng.
- **Danh sách đọc nền** (tuỳ chọn): các file/nguồn reviewer được phép đọc để có mặt bằng hệ thống. Rút từ các link trong TargetFile: link nội bộ nằm trong workspace thì tự thêm; **link ra ngoài workspace và URL phải được người dùng duyệt trước** mới đưa vào. URL nào reviewer không mở được thì lưu nội dung thô thành file cục bộ và đưa đường dẫn file; lưu không được thì bỏ URL đó ra và báo rõ đã bỏ. Danh sách rỗng là một lựa chọn hợp lệ — khi đó reviewer chỉ có tài liệu.
- Trình cấu hình (tài liệu đích, danh sách đọc nền, các stage sẽ chạy) trong chat và chờ xác nhận trước khi spawn reviewer nào.

## Chia ngữ nghĩa (Semantic Split) — rút gọn

Quét các tiêu đề của TargetFile tìm phần kế hoạch triển khai (các dạng tiêu đề như "Kế hoạch triển khai", "Implementation Plan", "Work Breakdown", "Các bước triển khai"):

- Tìm thấy đúng một điểm chia ở dòng `L`: **FeatureRange** = phần đặc tả tính năng (đầu file → trước `L`), **DetailedRange** = phần kế hoạch triển khai (`L` → cuối file). Hai nửa được review bằng hai chuẩn khác nhau (xem các stage dưới).
- Nhiều ứng viên chia hoặc không chắc: hỏi người dùng đúng một câu với điểm chia đề xuất rõ ràng.
- Không có phần kế hoạch triển khai: DetailedRange = không có; stage Implementation Readiness không chạy.

## Các stage

### Stage 0 (tuỳ chọn) — Zoom Out

Một reviewer tươi nhìn toàn tài liệu ở tầm kiến trúc tổng thể: tài liệu có đang giải quyết đúng vấn đề không, có thỏa hiệp giả (false compromise — chọn phương án giữa để né quyết định khó) không. Chạy khi tài liệu lớn hoặc tranh cãi kiến trúc còn mở; bỏ qua khi tài liệu nhỏ, phạm vi hẹp. Báo cáo: `zoom_out_report.md`.

### Stage 1 (bắt buộc) — Comprehension: đọc trần và paraphrase

Reviewer theo persona `references/persona-comprehension.md`, spawn **trực tiếp**, nhận **chỉ TargetFile trần** — không danh sách đọc nền, không chuẩn tài liệu, không ngữ cảnh dự án. Reviewer phải mở đầu bằng paraphrase hai phần ("tài liệu này đề xuất gì" / "hệ hiện tại vận hành thế nào theo đúng tài liệu mô tả"), mỗi phần 2–5 câu, rồi mới tới findings.

- Không paraphrase được một đoạn = finding **Blocker** tại đoạn đó.
- **Paraphrase sai cũng là một finding** — nó chỉ đúng chỗ người đọc tưởng đã hiểu nhưng hiểu lệch, là loại lỗi một bài kiểm tra thuật ngữ không định nghĩa không bao giờ bắt được.
- Báo cáo giữ nguyên văn phần paraphrase kể cả khi không có finding nào: `comprehension_report.md`.

### Stage 2 — Critic: vòng review theo finding

Hai persona lõi chạy trên FeatureRange + danh sách đọc nền:

- `references/persona-design-critic.md` chấm theo `references/chuan-dac-ta-tinh-nang.md` (thiết kế, giả định, rủi ro kiến trúc).
- `references/persona-structural.md` chấm theo cùng chuẩn đặc tả (cấu trúc tài liệu, hệ tiêu đề, tính truy vết).
- Persona style (văn phong, độ rõ câu chữ) là tuỳ chọn, chỉ bật khi người dùng yêu cầu.

Vòng lặp tuân **nguyên bộ** mục "Điều kiện dừng cho vòng lặp review theo finding" trong skill `loop-design-check` — finding có ID ổn định + severity, phân biệt settled/fixed, hội tụ = 2 vòng sạch liên tiếp, trần 5 vòng, luật reviewer hỏng ≠ 0 finding, neo lại phạm vi trước mỗi vòng. Skill này không tự định nghĩa lại các luật đó. Báo cáo mỗi vòng nối vào `critic_report.md`. Sau stage này có cổng duyệt: đi tiếp / resolve ngay / người dùng tự sửa rồi chạy lại (mỗi stage tối đa **1 lần re-audit**).

### Stage 3 (có điều kiện) — Implementation Readiness

Chỉ chạy khi tài liệu có DetailedRange. Reviewer chấm DetailedRange theo `references/chuan-san-sang-trien-khai.md` — trọng tâm là luật zero-decision: kế hoạch còn để người triển khai phải tự quyết định thiết kế nào là chưa sẵn sàng. Chạy theo cùng kỷ luật vòng lặp finding như Stage 2. Báo cáo: `implementation_readiness_report.md`. Sau stage có cổng duyệt như Stage 2.

## Pha Resolve — phân loại finding trước khi sửa

Chạy sau Stage 2 và/hoặc Stage 3 khi người dùng chọn resolve. Agent chính — phía giữ ngữ cảnh soạn thảo — phân loại **mỗi** finding vào đúng một nhóm:

| Nhóm | Nghĩa | Điều kiện |
|---|---|---|
| **CONTEST** | Phê bình sai | Bắt buộc trích **bằng chứng reviewer đọc được**: file + symbol, hoặc một quyết định đã ghi ngay trong tài liệu. "Cố ý làm vậy" không phải bằng chứng; không trích được thì không được contest. |
| **ESCALATE** | Phê bình sai nhưng bằng chứng nằm **ngoài mọi file reviewer có thể đọc** (quy ước miệng, quyết định ngoài tài liệu) | Không tự sửa, không tự bác — đưa lên người dùng kèm nói rõ bằng chứng nằm ở đâu. |
| **PROPOSE FIX** | Phê bình đúng | Đề xuất đoạn thay thế chính xác (vị trí + nội dung thay). |
| **DECLINE** | Finding mức Nit | Ghi lại, không sửa. Nit nào sửa rẻ và đáng thì dùng PROPOSE FIX. |

Kỷ luật chống tự bào chữa (giữ cứng):

- Phía phân loại chính là phía đã viết tài liệu — **mong muốn contest không phải bằng chứng** reviewer sai.
- **Không được contest một comprehension gap:** người đọc tươi không theo được nghĩa là tài liệu thật sự thiếu ngữ cảnh; đó là PROPOSE FIX (bổ sung ngữ cảnh cho người đọc người thật cần), không phải lỗi của reviewer.
- **Không tự đổi severity:** thấy một Blocker thực ra chỉ là Nit thì contest kèm lý do, không tự hạ nhãn.
- **Không thêm ngữ cảnh chỉ để làm vừa lòng reviewer:** chỉ thêm khi người đọc người thật của tài liệu cần nó; nếu chỉ một subagent không-ngữ-cảnh mới cần thì đó là dấu hiệu của ESCALATE, không phải PROPOSE FIX.

Báo cáo resolve ghi ra `spec_review_resolve_report.md` theo mẫu: mỗi finding gồm phạm vi (dòng/mục, có link), mô tả, rationale của reviewer, phân loại + justification, và proposed edit (nếu có). Sau đó là cổng duyệt của người dùng — các đường đi: nhận xét thẳng lên file báo cáo / duyệt toàn bộ PROPOSE FIX một lượt / đi tiếp không sửa / duyệt từng item một. Khi duyệt từng item: **trong lúc duyệt không gọi công cụ sửa file** — ghi quyết định đủ các item rồi mới áp một lượt. Áp sửa xong: đọc lại tài liệu kiểm tính mạch lạc, đánh dấu `Status: resolved` trên báo cáo, và bàn giao số đếm theo từng nhóm (đã sửa / contested / escalated / declined / còn mở).

## Đầu ra của một lượt chạy

- Các file báo cáo theo stage + báo cáo resolve (nếu chạy), đường dẫn trình trong chat kèm số đếm finding theo severity và trạng thái hội tụ của từng vòng lặp.
- Kết luận cuối một dòng: tài liệu sẵn sàng triển khai / sẵn sàng sau khi sửa các Blocker đã liệt kê / chưa sẵn sàng kèm lý do chính.

## Điểm agent hay đoán sai

- Tự review tài liệu trong cùng ngữ cảnh soạn thảo rồi gọi đó là review độc lập — vi phạm điều kiện fail-closed; không spawn được reviewer tươi thì dừng và nói thẳng.
- Cho stage Comprehension nhận thêm "ngữ cảnh nền cho chắc" — phá đúng cơ chế của stage: nó phải đọc trần, paraphrase sai là dữ liệu, không phải lỗi cần ngăn trước.
- Qua mặt paraphrase bằng cách tóm tắt lại heading — paraphrase phải tái hiện nội dung bằng lời reviewer; tác giả đối chiếu paraphrase với ý định mới là bước kiểm thật.
- Contest một finding bằng lý do "thiết kế cố ý thế" mà không trích được bằng chứng reviewer đọc được — đó là tự bào chữa; không trích được thì ESCALATE hoặc PROPOSE FIX.
- Tự hạ severity của finding khó chịu xuống Nit cho vòng lặp "sạch" nhanh — cấm đổi nhãn; muốn bác thì contest có bằng chứng.
- Định nghĩa lại luật dừng vòng lặp ngay trong lượt chạy (nới trần vòng, tính một vòng sạch là hội tụ) — luật nằm ở `loop-design-check`, áp nguyên, không chế tại chỗ.
- Dump toàn văn báo cáo vào chat cho "đầy đủ" — artifact-first: chat chỉ có đường dẫn + số đếm.
- Chạy stage Implementation Readiness trên tài liệu không có phần kế hoạch triển khai — không có DetailedRange thì stage đó không tồn tại trong lượt này.
