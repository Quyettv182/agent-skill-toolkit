# Sổ cái kiểm chứng — định dạng và vòng đời

Reference của skill `property-verification`: định dạng của
`verify/ledger.tsv` trong dự án được kiểm (đối chiếu instance
thật của repo nguồn: 18 dòng thuộc tính, đủ sáu loại), ý nghĩa
từng cột, vòng đời năm trạng thái, và các thủ tục bảo trì stale,
broken, amend, retire, sync.

## 1. Sổ nằm ở đâu

Sổ cái là file `verify/ledger.tsv` trong chính dự án được kiểm,
theo dõi bằng git và đi theo nhánh cùng code nó phủ. Bên cạnh nó,
`verify/history.tsv` là nhật ký chỉ ghi thêm (append-only): mọi
lần sync, amend, retire đều để lại một dòng ở đó, không ai sửa
dòng cũ. Mỗi dòng sổ là một thuộc tính; mỗi thuộc tính mang hash
của code nó phủ, nên sự trôi lệch bị máy phát hiện chứ không nhờ
trí nhớ của ai.

## 2. Mười hai cột

| Cột | Ý nghĩa |
|---|---|
| `id` | Định danh của dòng, ổn định theo thời gian (ví dụ `msg-invariants`); file red và lịch sử đều trỏ bằng id này |
| `kind` | Loại thuộc tính: `state`, `transition`, `precondition`, `postcondition`, `invariant`, `liveness` |
| `property` | Câu thuộc tính, viết có thể sai được, bằng từ vựng của repo |
| `covers` | Các file code mà thuộc tính phủ, cách nhau dấu phẩy |
| `covers_hash` | Hash rút gọn của các file `covers` tại lần sync cuối — mốc "code đã được đọc và kiểm ở hình dạng này" |
| `command` | Lệnh chạy lại kiểm chứng; là lệnh của chính dự án (chạy checker cục bộ, chạy test, chạy công cụ hình thức) |
| `level` | Mức chắc của lần kiểm: `exhaustive`, `bounded` hay `sampled` |
| `red` | Đường dẫn file bằng chứng đã fail được, `verify/red/<id>.txt`, chứa dòng FAIL nêu tên lỗi đã gieo |
| `status` | Trạng thái hiện tại: `holds`, `stale`, `broken`, `unproven`, `unchecked` |
| `checked_at` | Thời điểm lần chạy cuối, ISO 8601 UTC |
| `commit` | Commit của repo tại lần chạy cuối |
| `ran_hash` | Hash rút gọn của các file `covers` tại lần chạy cuối; `ran_hash` khác `covers_hash` là dấu hiệu code đã đổi từ sau lần sync |

Năm trạng thái: `holds` — lần chạy cuối đạt và hash khớp mốc sync;
`stale` — code phủ đã đổi sau lần sync, chưa đọc lại và kiểm lại;
`broken` — lần chạy cuối trượt; `unproven` — đã chạy nhưng chưa
chứng minh được ở mức đã khai (ví dụ tính sống ở mức `bounded`);
`unchecked` — chưa chạy lần nào, hoặc vừa amend nên phải chạy lại
từ đầu.

Nhật ký `verify/history.tsv` có bảy cột: `ts` (thời điểm),
`id` (dòng sổ liên quan), `event` (add, run, sync, amend, retire,
waive), `commit`, `hash` (hash của code phủ tại sự kiện), `note`
(ghi chú — với amend là câu thuộc tính mới kèm bằng chứng, với
sync là đã đọc những gì), `result` (trạng thái của dòng sau sự
kiện). Sổ cái cho biết hiện tại; lịch sử cho biết nó đã tới hiện
tại bằng đường nào, và là nơi câu thuộc tính cũ sống sau amend.

Vì sổ đi theo nhánh, hai nhánh sửa cùng code được phủ sẽ cho hai
bản sổ khác nhau; khi gộp nhánh, xung đột trong sổ là một tín
hiệu thật — thuộc tính phải được chạy lại trên bản gộp và sync
lại trên đó, không chọn bừa một phía của xung đột. Dòng sổ của
nhánh khác không nói gì về code của nhánh này.

## 3. Đọc một dòng sổ thật

Hai dòng đối chiếu từ instance của repo nguồn, đọc như sau:

- Một dòng `invariant`, mức `exhaustive`, trạng thái `holds`:
  thuộc tính về định dạng đầu ra của một bộ dựng tin nhắn, phủ
  hai file, lệnh chạy lại là chạy thẳng checker của dự án,
  `covers_hash` bằng `ran_hash` — code hôm nay đúng là code đã
  duyệt hết mọi trạng thái. Đây là hình dạng mạnh nhất một dòng
  sổ có thể có.
- Một dòng `precondition`, mức `sampled`, trạng thái `holds`:
  thuộc tính "bộ kết thúc từ chối một lượt chạy thiếu dữ kiện",
  lệnh chạy lại là một test có mẫu tên cụ thể trong suite của dự
  án. `holds` ở đây chỉ mạnh bằng `sampled`: đã thử các trường
  hợp từ chối được liệt kê, không phải mọi tổ hợp đầu vào.

Bài học khi đọc sổ của bất kỳ dự án nào: đọc `level` trước
`status`. Chữ `holds` không kèm mức là một khẳng định chưa đủ
thông tin để tin.

## 4. Khi `stale` — quy trình bảo trì

Đọc **mọi** thay đổi trong các file được phủ kể từ mốc sync. Với
từng thay đổi, chọn đúng một trong bốn quyết định:

1. Thay đổi không ảnh hưởng điều mô hình mô tả.
2. Mô hình không còn mô tả đúng code — cập nhật mô hình và
   checker **từ code**, không bao giờ từ kết quả kiểm.
3. Lời hứa đổi có chủ đích — đi đường amend (mục 6).
4. Lời hứa có thể đã gãy — coi như finding đang mở.

Sau khi quyết: chạy lại kiểm, gieo **một lỗi mới** và xem kiểm
bắt được nó, rồi mới sync (mục 7).

## 5. Khi `broken` — replay phản ví dụ

Chạy lại (replay) phản ví dụ từng bước trên code thật:

- Một bước mà code không thể đi được nghĩa là **mô hình sai**:
  sửa mô hình và nói rõ nó đã sai ở đâu.
- Mọi bước đều đi được nghĩa là **bug thật**: báo cáo kèm dãy
  bước, cái hại trong một câu, và commit đã đưa bug vào.

## 6. Amend, retire, waive

- **Amend** (lời hứa đổi có chủ đích): ghi câu thuộc tính mới
  kèm bằng chứng (commit, test hay tài liệu) vào dòng sổ; câu cũ
  và bằng chứng đi vào `verify/history.tsv`; dòng sổ về
  `unchecked` cho tới khi chạy lại. **Không bao giờ sửa thuộc
  tính tại chỗ để lấy xanh.**
- **Retire** (không còn áp dụng): ghi lý do vào lịch sử và đóng
  dòng; thuộc tính đã retire không còn được tính là phủ.
- **Waive** (khối không có gì để tuyên bố): ghi lý do miễn vào
  sổ ngay từ đầu, để lượt sau không hỏi lại.

## 7. Luật sync

Một lần chạy xanh **không** tự làm hash tiến. Hash `covers_hash`
chỉ tiến ở bước sync, và sync đòi hai điều kiện: một lần chạy
xanh vừa xong, và một ghi chú viết rõ đã đọc những thay đổi gì.
Sync được ghi vào lịch sử. Đây là cơ chế khiến "đã kiểm" luôn
gắn với một hành động đọc code có chủ, không gắn với việc máy
chạy qua.

## 8. Đọc trạng thái tổng của sổ

Khi báo cáo hay khi mở đầu một lượt việc trên dự án đã có sổ,
tóm tắt sức khoẻ của sổ bằng số đếm theo trạng thái, không bằng
tính từ: bao nhiêu dòng `holds` (kèm phân bố mức: mấy exhaustive,
mấy bounded, mấy sampled), bao nhiêu `stale`, có dòng nào
`broken` hay `unchecked` không. Một sổ có dòng `broken` là một
sổ đang có finding mở — nêu nó trước mọi việc khác chạm vào khối
đó. Một sổ toàn `holds` nhưng toàn `sampled` là một sổ yếu hơn vẻ
ngoài của nó; nói đúng như vậy.

## 9. Luật an toàn khi đọc sổ của dự án lạ

Cột `command` chứa lệnh của dự án đó — lệnh chạy checker, chạy
test, hoặc bất cứ thứ gì dự án ghi. **Đọc toàn bộ sổ trước khi
chạy bất kỳ lệnh nào ghi trong đó**, đúng như đọc một file cấu
hình lạ trước khi thực thi. Các thao tác chỉ đọc sổ (xem trạng
thái, xem phủ sóng) không chạy gì cả và luôn an toàn.
