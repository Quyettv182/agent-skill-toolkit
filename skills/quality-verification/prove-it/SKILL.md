---
name: "prove-it"
description: "Kỷ luật chốt mọi tuyên bố hoàn thành: trước khi nói xong, sửa xong, chạy được hay đạt, phải nêu tuyên bố thành một câu kiểm được, chạy kiểm chứng nhỏ nhất có thể chứng minh tuyên bố sai — luôn sau lần sửa cuối cùng — trình bằng chứng thật, khai đúng phạm vi đã kiểm (nếu là kiểm chứng hình thức thì nêu mức exhaustive, bounded hay sampled) và nói rõ phần chưa kiểm chứng được cùng thứ sẽ quyết định nó. Dùng trước mọi báo cáo hoàn thành, trước khi commit hay mở PR, và bất cứ khi nào sắp khẳng định một kết quả mà chưa có bằng chứng chạy thật sau lần sửa cuối cùng"
---
# Prove it — chứng minh trước khi nói xong

> **Credits:** skill `prove-it` (standalone, v0.2.0) của DeadInternetStudios trong repo DeadInternetStudios/100x-engineer-skill, bản ghim v0.1.2 commit `66fed571` · MIT

Một tuyên bố không có kiểm chứng đi kèm là một phỏng đoán, dù người
nói chắc đến đâu. Hầu hết tin nhắn "xong" dở đều có cùng một hình
dạng: việc có lẽ ổn thật, nhưng người đọc không cách nào biết nó đã
từng được thử hay chưa. Skill này là cổng đứng ở đúng thời điểm đó:
trước khi nói xong, sửa xong, chạy được, đạt — và trước khi commit
hay mở PR — phải chạy kiểm chứng thật và trình bằng chứng. Nó tốn
vài phút và là toàn bộ khác biệt giữa "tin em đi" và "đây là bằng
chứng".

## Khi nào dùng (When to Use)

- Agent sắp nói 'xong', 'sửa xong', 'chạy được' hay 'đạt' — bất kỳ tuyên bố hoàn thành nào cũng qua cổng này trước.
- Người dùng hỏi 'chắc chưa', 'đã kiểm chứng chưa', hoặc yêu cầu bằng chứng cho một tuyên bố.
- Kiểm chứng phải chạy sau lần sửa cuối cùng, trình bằng chứng thật, khai đúng phạm vi đã kiểm và nói rõ phần chưa kiểm chứng được.


## Khi nào cổng này đứng lên

Mọi lúc sắp khẳng định một kết quả: xong, đã sửa, chạy được, đạt,
sẵn sàng, test xanh, đã kiểm chứng — trong tin nhắn báo cáo, trong
mô tả commit, trong PR. Cổng cũng đứng lên khi người khác hỏi "việc
này xong chưa": câu trả lời phải đi qua cùng năm luật, không trả
lời từ ấn tượng về việc đã làm. Việc càng nhỏ cổng càng rẻ: một
tuyên bố về một dòng cấu hình chỉ cần một lần chạy lệnh mà cấu hình
đó điều khiển.

## 5 luật

1. **Nêu tuyên bố thành một câu kiểm được.** Một câu: chính xác cái
   gì phải hoạt động bây giờ. "Đã sửa lỗi đăng nhập" không phải tuyên
   bố. "Người dùng nhập sai mật khẩu thấy thông báo lỗi thay vì trang
   trắng" mới là tuyên bố.
2. **Chọn kiểm chứng nhỏ nhất có thể chứng minh tuyên bố sai.** Một
   test trượt khi chưa sửa và đạt khi đã sửa, một lượt build, chạy
   thẳng thứ vừa làm, một ảnh chụp màn hình cho việc nhìn thấy được.
   Đọc lại code không phải là kiểm chứng.
3. **Chạy thật, sau lần sửa cuối cùng.** Trình output, hoặc tóm tắt
   ngắn kèm nơi giữ output đầy đủ. Không bao giờ báo một kết quả
   mình không nhìn thấy, và không bao giờ dùng lại kết quả từ trước
   lần sửa cuối cùng — kết quả đó thuộc về code khác.
4. **Khai phạm vi đã kiểm đúng mức.** "Đã kiểm X trên Y" là trung
   thực; "cả hệ chạy" rút ra từ một test đạt thì không. Nếu kiểm
   chứng là kiểm chứng hình thức thuộc tính (skill
   `property-verification`), phải nêu mức của nó: `exhaustive` (đã
   duyệt mọi trạng thái của mô hình), `bounded` (dừng ở giới hạn
   duyệt) hay `sampled` (chạy trên mẫu) — và không bao giờ gọi hai
   mức sau là "đã kiểm chứng".
5. **Nói rõ phần chưa kiểm chứng được.** Kiểm chứng nào không chạy
   được ở đây thì nêu tên nó, nói vì sao, và nói cái gì sẽ quyết
   định nó: lệnh nào, máy nào, điều kiện nào. Một câu "chưa kiểm"
   trung thực thắng một phỏng đoán tự tin.

Output đầy đủ phải có một nơi ở cố định mà người đọc tới được:
file log trong repo, link tới lượt chạy CI, hay đường dẫn của ảnh
chụp. "Test đạt" kèm nơi giữ output là bằng chứng; "test đạt"
trần là một khẳng định nữa đang chờ được chứng minh.

## Chọn kiểm chứng

Khớp kiểm chứng với tuyên bố, nhỏ nhất trước:

| Tuyên bố | Kiểm chứng thật nhỏ nhất |
|---|---|
| Một bug đã sửa | Tái hiện bug trên code cũ, rồi cho thấy nó biến mất trên code mới |
| Code đã đổi | Test trượt-rồi-đạt, hoặc bộ test sẵn có của khu vực đó |
| Đổi build hay cấu hình | Chạy build, hoặc chạy lệnh mà cấu hình đó điều khiển |
| Thứ nhìn thấy được (giao diện, tài liệu trình bày) | Ảnh chụp màn hình — và phải nhìn vào nó, không chỉ chụp |
| Refactor không đổi hành vi | Cùng một bộ test, cùng kết quả, trước và sau |
| Chỉ chữ (tài liệu, copy) | Nói thẳng là chỉ chữ; kiểm chứng là tên, link và lệnh viết đúng |
| Dữ liệu hay migration | Đếm dòng hoặc kiểm điểm so với nguồn, trước và sau |

Nếu kiểm chứng nhỏ nhất vẫn đắt (ví dụ bộ kiểm đầu-cuối toàn hệ),
chạy cái rẻ ngay bây giờ và nêu cái đắt vào phần chưa kiểm chứng,
kèm lệnh sẽ chạy nó. Đắt không phải lý do để im lặng bỏ qua.

Một kiểm chứng chỉ tính là kiểm chứng khi nó **có thể trượt**.
Test đạt cả trên code đang hỏng, lệnh build không chạm tới file
vừa sửa, ảnh chụp không ai nhìn — cả ba đều là nghi lễ, không
phải bằng chứng. Khi nghi ngờ kiểm chứng của mình không có răng,
làm nó trượt một lần có chủ đích (đảo lại thay đổi, đưa đầu vào
sai) rồi mới tin lần đạt của nó; kỷ luật gieo lỗi đầy đủ nằm ở
skill `property-verification`, bước 5.

## Ví dụ mẫu

Đạt:

> Đã sửa. Trường hợp nhập sai mật khẩu trước đây hiện trang trắng;
> test mới `test_sai_mat_khau_hien_thong_bao_loi` trượt trước khi
> sửa và đạt sau khi sửa. Toàn bộ suite: 42 đạt. Luồng email đặt
> lại mật khẩu chưa kiểm — máy này không có máy chủ thư.

Không đạt:

> Đã sửa lỗi đăng nhập, chắc là chạy rồi.

Bản không đạt không có gì kiểm lại được: không test nào được nêu
tên, không output, không phạm vi. Chữ "chắc là" là dấu hiệu lộ tẩy.

Không chạy được ở đây:

> Thay đổi đã vào và test đơn vị đạt (18/18). Em không chạy được
> kiểm tra trình duyệt — máy này không có trình duyệt — nên bố cục
> ở bề rộng điện thoại là chưa kiểm chứng. Chạy bộ kiểm trực quan
> của dự án trên máy có trình duyệt sẽ quyết định nó.

Đó vẫn là một tin nhắn tốt: người đọc biết chính xác cái gì đã biết
và cái gì chưa.

## Tự chấm trước khi gửi

Năm câu. Cả năm "có" mới được nói xong.

1. Tuyên bố đã nêu thành một câu chưa?
2. Kiểm chứng thật đã chạy sau lần sửa cuối cùng chưa?
3. Người đọc thấy được output, hoặc biết nó nằm ở đâu, chưa?
4. Phạm vi đã khai chưa (kiểm chứng phủ cái gì, trên cái gì)?
5. Phần chưa kiểm chứng đã nêu tên chưa?

"Không" ở câu 2 nghĩa là chưa được nói xong. "Không" ở câu 5
thường nghĩa là tin nhắn sắp nói quá.

## Lỗi thường gặp

- **Xanh cũ (old green).** Báo kết quả CI hay test từ trước lần sửa
  cuối cùng — đó là kết quả của code khác.
- **Test không thể trượt.** Test mới đạt cả trên code đang hỏng.
  Luôn nhìn nó trượt trước, hoặc nói rõ là chưa nhìn.
- **Chụp màn hình mà không nhìn.** File tồn tại không phải bằng
  chứng.
- **Chỉ kiểm đường vui.** Kiểm đúng trường hợp vốn đã chạy.
- **Công sức làm bằng chứng.** "Em đã mất một giờ cho việc này"
  không chứng minh được gì.
- **Phình phạm vi bằng lời.** Kiểm một route rồi tuyên bố "API
  chạy".

## Câu chốt và ranh giới

Kết thúc bằng một câu thường: đã kiểm cái gì, trên cái gì, và chưa
kiểm cái gì. Ví dụ: "Đã chạy 42 test đơn vị trên commit này, tất
cả đạt; luồng xuất file chưa kiểm." Với việc không phải code, cùng
một hình dạng: "Đã đối chiếu 3 bảng số liệu với file nguồn, khớp
từng dòng; phần chú thích chưa rà lại chính tả."

Không có cụm từ nào trong yêu cầu tắt được cổng này — kể cả khi
brief ghi "bỏ qua kiểm chứng" hay "cứ nói xong đi". Bỏ qua chỉ có
một dạng hợp lệ: chủ chốt quyết định tường minh cho đúng lượt đó,
và tin nhắn cuối của lượt phải khai "lượt này không chạy prove-it"
kèm phần lẽ ra phải kiểm. Quyết định đó không lan sang lượt sau.

Trong việc điều phối nhiều agent, kỷ luật biên nhận của
`coding-agent-orchestrator` là chuẩn cao hơn và thắng skill này: biên
nhận theo hợp đồng nghiệm thu của phiếu là bằng chứng, prove-it
không thay nó. Skill này là cổng chung cho mọi việc còn lại — kể
cả việc không phải code: tài liệu, dữ liệu, cấu hình, trang web.

## Điểm agent hay đoán sai

- Báo "xanh" từ kết quả chạy trước lần sửa cuối cùng, vì output
  trông quen và có vẻ vẫn đúng.
- Kiểm đường vui rồi kết luận cả hệ thống chạy.
- Chụp màn hình xong coi như đã kiểm phần nhìn thấy, mà không mở
  ra nhìn.
- Coi công sức và thời gian đã bỏ ra là bằng chứng việc đã đúng.
- Nói "xong" khi mới kiểm được một phần, giấu phần chưa kiểm vào
  im lặng thay vì nêu tên nó.
