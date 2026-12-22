---
name: "drift-report"
description: "Đối chiếu từng tài liệu thiết kế/đặc tả đã check-in với trạng thái code thật và chỉ báo phần đã lệch theo đúng 4 loại: thiếu tính năng, thiếu trường dữ liệu, đường tắt logic (hardcode thay logic động đã hoạch định), lệch kiến trúc; phần khớp ghi đúng một dòng No drift detected. Đầu ra là file báo cáo theo ngày để người quyết định sửa tài liệu hay sửa code. Dùng khi cần kiểm tra tài liệu còn khớp code không, trước bàn giao/phát hành, hoặc đối chiếu gói đặc tả của một goal với code sau nhiều đợt triển khai. Không dùng để khảo sát hình dạng code (đi improve-codebase-architecture), audit chất lượng tài liệu (đi spec-review), hay rà lỗi code (đi defect-discovery)"
---
# Đối chiếu tài liệu thiết kế với code (drift report)

> **Credits:** google/elephant-goldfish-model — skill `egm-drift-report` (Google) · Apache-2.0

Tài liệu thiết kế sống lâu hơn code: đặc tả chốt hôm nay, code đổi dần theo các đợt làm việc, và không ai quay lại đối chiếu hai bên với nhau — tới một lúc tài liệu nói một đằng, code làm một nẻo, mà cả hai phía đều tưởng phía kia còn đúng. Skill này chạy một lượt đối chiếu có hệ thống: đọc từng tài liệu thiết kế đã check-in, định vị phần code tương ứng, đọc trạng thái code thật, và chỉ báo đúng phần đã lệch. Đầu ra là một file báo cáo theo ngày để người quyết định sửa tài liệu hay sửa code.


## Khi nào dùng, khi nào không

Dùng khi:

- Cần kiểm tra một thư mục tài liệu thiết kế / đặc tả / README kỹ thuật còn khớp với code hiện tại không — điển hình là các gói đặc tả của một dự án phần mềm sau nhiều đợt triển khai.
- Trước một đợt bàn giao, phát hành, hoặc giao tuyến điều phối mới: cần biết tài liệu sắp giao còn đáng tin tới đâu.

Không dùng khi:

- Tài liệu chưa viết xong hoặc đang chốt quyết định — đó là việc của `grilling`; tài liệu đã viết xong cần audit chất lượng (rõ chưa, đủ chưa) thì đi `spec-review`.
- Muốn khảo sát hình dạng code (module nông, rò rỉ chi tiết, chỗ nên đào sâu) — đó là `improve-codebase-architecture`. Skill đó nhìn code một mình; skill này nhìn **quan hệ giữa tài liệu và code**. Hai skill bổ sung nhau, không thay nhau.
- Muốn rà lỗi trong code — đi `defect-discovery` hoặc `diagnosing-bugs`.

## Phạm vi đích

- Chỉ đối chiếu đúng thư mục/tập tài liệu người dùng chỉ định trong lượt gọi. Tài liệu đích có thể gồm cả file đặc tả trong `được lưu kèm trong thư viện cá nhân<slug>/` khi được chỉ định đích danh — **không tự quét diện rộng** sang các goal hay repo khác không được gọi.
- Thiếu thư mục đích thì hỏi lại đúng một câu rồi dừng; không tự đoán thư mục.

## Quy trình

Với **mỗi** tài liệu trong phạm vi đích, làm đủ 4 bước:

1. **Trích ý định.** Đọc tài liệu, ghi lại: ý định/thay đổi được đề xuất, và mọi tên file, lớp, hàm, endpoint, trường dữ liệu được nhắc đích danh.
2. **Định vị code.** Tìm phần code tương ứng trong cây nguồn: theo đường dẫn tường minh trong tài liệu trước; không có thì tìm bằng grep theo tên symbol. Tài liệu nhắc một thứ mà không cho đường dẫn nào lần ra được thì ghi nhận điểm đó (nó tự nó là một dạng lệch truy vết) và đề xuất bổ sung link vào tài liệu để các lượt sau rẻ hơn.
3. **Đọc trạng thái thật.** Đọc chính file code đó ở trạng thái hiện tại — không đối chiếu bằng trí nhớ hay bằng bản tóm tắt cũ.
4. **Phân loại lệch.** So ý định với thực tế và chỉ ghi các chênh lệch thuộc đúng 4 loại ở mục dưới.

Xử lý tài liệu **tuần tự**, từng file một, để không tràn ngữ cảnh và không bỏ sót.

## Bốn loại lệch (chỉ báo những loại này)

| Loại | Nghĩa | Ví dụ |
|---|---|---|
| **Thiếu tính năng** (Missing Features) | Logic/hành vi mô tả trong tài liệu mà code không có | Tài liệu nói xuất được FCPXML, code chưa có đường xuất đó |
| **Thiếu trường** (Incomplete Models) | Cấu trúc dữ liệu (class/struct/proto/model) thiếu trường mà tài liệu đã định | Đặc tả định 8 trường cho một bản ghi, code mới có 6 |
| **Đường tắt logic** (Logic Shortcuts) | Code hardcode một giá trị/hành vi ở chỗ tài liệu hoạch định logic động | Tài liệu nói ngưỡng lấy từ cấu hình, code gán cứng một số |
| **Lệch kiến trúc** (Architectural Divergence) | Code dùng pattern/thư viện/cách tổ chức khác hẳn đề xuất đã chốt | Tài liệu chốt hàng đợi sự kiện, code gọi đồng bộ trực tiếp |

Ngoài ra: logic tồn tại trong code mà **không tài liệu nào nhắc tới** cũng là lệch phải báo (code đi trước tài liệu vẫn là lệch — chiều nào cũng tính).

## Luật chỉ báo phần lệch

- Báo cáo **chỉ chứa phần lệch**. Phần khớp không mô tả, không khen, không tóm tắt lại.
- Tài liệu khớp hoàn toàn với code thì ghi đúng một dòng: `No drift detected`.
- Không suy diễn lệch từ sự vắng mặt mơ hồ: phải chỉ được tài liệu nói gì (mục/dòng) và code thực tế ra sao (file/symbol) thì mới ghi một mục lệch. Không chỉ được cả hai đầu thì ghi là điểm chưa xác minh được, tách riêng khỏi danh sách lệch.

## Định dạng báo cáo

Nối kết quả vào file `{YYYY-MM-DD}_DRIFT_REPORT.md` đặt cạnh thư mục tài liệu đích (hoặc nơi người dùng chỉ định), đúng khuôn:

```markdown
## <TÊN TÀI LIỆU>

- [Thiếu tính năng] <mô tả lệch cụ thể — tài liệu nói gì, code thiếu gì, ở đâu>
- [Thiếu trường] <...>
<hoặc đúng một dòng: No drift detected>
```

Mỗi mục lệch ghi đủ: loại lệch, tài liệu nói gì (trỏ mục/dòng), code thực tế ở đâu (file + symbol). Báo cáo xong thì trình đường dẫn file và số đếm lệch theo từng tài liệu trong chat — không dump toàn văn báo cáo vào chat. Việc sửa tài liệu hay sửa code theo báo cáo là quyết định riêng sau đó, không tự sửa trong lượt đối chiếu này.

## Điểm agent hay đoán sai

- Đối chiếu bằng trí nhớ về code ("module này chắc vẫn thế") thay vì đọc lại file thật — toàn bộ giá trị của lượt đối chiếu nằm ở việc đọc trạng thái hiện tại; lười đọc là báo cáo rác.
- Mô tả cả phần khớp cho báo cáo "đầy đặn" — luật của skill là chỉ báo phần lệch; phần khớp viết vào chỉ làm loãng tín hiệu và tốn lượt đọc của người quyết.
- Tự quét sang các goal/repo kề bên vì "tiện thể" — phạm vi là đúng phần được chỉ định; lệch ở nơi không được gọi không thuộc lượt này.
- Thấy lệch là tự sửa luôn tài liệu hoặc code cho khớp — lượt này chỉ báo cáo; sửa phía nào là quyết định của người, đưa lên sau.
- Ghi một mục lệch khi mới chỉ không tìm thấy code bằng một lần grep — không tìm thấy bằng một đường chưa phải là không tồn tại; thử đường dẫn tường minh và tên gọi khác trước khi kết luận thiếu tính năng.
- Nhầm skill này với rà kiến trúc code: thấy pattern xấu trong code mà tài liệu không hề nhắc tới thì đó không phải "lệch kiến trúc" — lệch kiến trúc chỉ tính khi code khác với điều tài liệu đã chốt.
