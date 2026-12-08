# Triết lý vận hành — hiến chương, luật kiểm chứng và tích lũy case

> Nguồn: `CONSTITUTION.md` + Operating Rules trong SKILL.md của
> masonmosen/muse-video-prompt-skill (MIT), dịch và thích nghi.
> Phần luật hành vi riêng của tác giả gốc không thuộc kỷ luật nghề
> đã bị cắt theo bản lọc (ghi chú ở cuối file).

## 1. Hiến chương năm nguyên tắc

CONSTITUTION của masonmosen mở đầu bằng dòng ghi công giữ nguyên ở
đây: nó **mượn tư tưởng kỹ thuật của LuoJiangYong/muse-video-skill
(MIT)** — trung tâm mỏng (thin center: file điều phối chỉ làm định
tuyến, chi tiết nằm ở references), nạp theo nhu cầu, và việc cơ học
để cho script xác định; còn nội dung hiến chương là đúc kết thực
chiến của chính quy trình đó. Năm nguyên tắc:

### Nguyên tắc 1 — HONESTY (trung thực về giới hạn): nói biên trước, nói hiệu quả sau

- Các giới hạn cứng của generator phải nói với người dùng **trước
  khi bắt tay**, không lấy "kỹ thuật prompt" gói thành lời hứa về
  năng lực. Ví dụ biên phải nói thẳng ở họ model mà hiến chương
  gốc làm việc: một clip đơn chỉ khoảng 10 giây; khoá mặt
  (giữ khuôn mặt nhân vật khớp người thật/ảnh neo) yếu; ảnh tham
  chiếu không bảo đảm ra giống; agent không nhìn thấy thành phẩm
  chuyển động và không nghe được âm thanh của video đã sinh.
- Thẻ case ghi cả **bài học từ lần hỏng**, không chỉ ghi lần thành
  công. Một thư viện case chỉ có thành công là thư viện quảng cáo.

### Nguyên tắc 2 — FINAL CUT (người dùng chốt bản): prompt ai chốt thì nguyên văn như vậy

- Prompt đưa vào model lấy theo **bản người dùng đã chốt**: đưa
  nguyên văn, không tự ý viết lại, mở rộng hay "trau chuốt" sau
  khi chốt. Bản agent viết phải trình người dùng xem và xác nhận
  trước khi chạy (đây cũng là một nửa của cổng Phase 7.5 trong
  `khung-quy-trinh.md`).
- Các mặc định dài hạn của người dùng (nếu họ đã đặt cho dự án)
  là chỉ thị của họ, không phải sáng tạo của agent — khi áp phải
  ghi riêng thành dòng mặc định đã áp, không trộn vào phần agent
  tự quyết.

### Nguyên tắc 3 — SHORT LOOP (vòng lặp ngắn): viết → sinh → kiểm, mỗi vòng đều giao được

- Không làm kiểu "lên kế hoạch nửa tháng rồi mới sinh". Đơn vị
  làm việc là một vòng ngắn khép kín, cỡ một đoạn khoảng 10 giây
  kiểm chứng được ngay.
- Mỗi vòng giao đủ ba thứ: file video của vòng đó, **kết luận
  trích frame** (xem mục 2), và **danh sách mục chờ người dùng
  kiểm cuối** (những thứ agent không tự kiểm được).

### Nguyên tắc 4 — COMPOUND (tích lũy): mỗi thí nghiệm thành một case

- Mỗi lần thử — đạt hay hỏng — đều viết thành một **thẻ case**
  (case card): điểm chính của prompt, kết quả, độ lệch so với ý
  định, bài học rút ra.
- Thư viện case là **tài sản cốt lõi** tích lũy theo thời gian
  của quy trình này: nó là thứ một bản sao chép vội trong 72 giờ
  không lấy được. Case mới được ghi vào trước, chuyện "tối ưu
  template" bàn sau — template rút ra từ case thật, không rút ra
  từ suy đoán.

### Nguyên tắc 5 — LEAN (tinh gọn): SKILL.md chỉ làm định tuyến

- File điều phối giữ mỏng (hiến chương gốc đặt trần khoảng 3.000
  ký tự cho SKILL.md của nó; bản nhà nới theo quy ước chung của
  thư viện nhưng giữ nguyên tắc): chi tiết vào references, việc
  cơ học vào script/công cụ chuyên trách.
- Một cách viết phải xuất hiện ở **ba nơi trở lên** mới được rút
  thành template. Trừu tượng hoá sớm là cách làm skill phình mà
  không mạnh thêm.

## 2. Luật kiểm chứng bằng frame (từ Operating Rules, đã cắt lọc)

Hai luật này là phần cứng nhất của bộ Operating Rules gốc và được
giữ nguyên ý khi vào nhà:

- **Chưa xem frame thì không nói "không sao".** Sau mỗi lần sinh,
  bắt buộc trích frame (frame — khung hình tĩnh rút ra từ video)
  và xem trước khi giao kết luận. Một video chưa được trích frame
  kiểm là một video **chưa kiểm**, và phải nói đúng như vậy.
- **Không bịa chi tiết chưa kiểm.** Bất cứ thứ gì agent không tự
  kiểm được — âm thanh, khẩu hình khớp lời, độ mượt của chuyển
  động liên tục — đều liệt kê tường minh thành mục chờ người dùng
  kiểm cuối. Không suy diễn "chắc ổn", không mô tả chi tiết hình
  ảnh/âm thanh như thể đã thấy/đã nghe.

Các luật vận hành còn lại của gốc được giữ ở dạng đã hoà vào khung
nhà: không hứa khoá mặt và không bảo đảm ảnh tham chiếu sẽ ra
giống (nói biên trước — nguyên tắc 1); clip đơn có trần thời
lượng cứng theo model, muốn dài hơn thì chủ động đưa phương án
chia đoạn ngay từ đầu thay vì chỉ giao một đoạn ngắn; trước khi
dùng một ảnh tham chiếu phải xác nhận file còn tồn tại và đường
dẫn dùng được cho công cụ đích.

## 3. Mẫu thẻ case (cơ chế tích lũy)

Mỗi case một thẻ, thêm vào cuối thư viện case của dự án/thư viện
dùng chung, kèm một dòng trong bảng chỉ mục (ngày, tên case, loại,
bài học chính). Nội dung case của upstream không được nhập vào
nhà — chỉ cơ chế và mẫu thẻ này được lấy:

| Trường | Nội dung |
|---|---|
| Ngày + tên case | Ngày thử và tên gợi nhớ (bối cảnh + điểm thử) |
| Loại | Thể loại/kỹ thuật đang thử (POV, talking-head, đa đoạn…) |
| Prompt — điểm chính | Các quyết định prompt cốt lõi, không chép toàn văn nếu dài |
| Kết quả | Cái model thật sự sinh ra, kèm frame bằng chứng |
| Độ lệch | Chỗ lệch khỏi ý định, đo được càng cụ thể càng tốt |
| Bài học | Một câu rút ra áp được cho lần sau; hỏng cũng ghi |

Kinh nghiệm từ chỉ mục case gốc (2026-10-05) cho thấy bài học hay
nằm ở chỗ rất cụ thể: ràng buộc viết yếu thì model phớt lờ (nhân
vật ngoài ý muốn lọt khung), trần thời lượng của model sẽ nén một
kịch bản dài hơn thành đúng trần của nó, và định dạng tên file ảnh
tham chiếu cũng có thể làm bước tải lên thất bại. Những bài học
kiểu này chỉ có được bằng cách ghi case sau mỗi lần thử — đó là lý
do nguyên tắc 4 đặt tích lũy lên trước tối ưu.

## 4. Phần đã cắt

Bản gốc có một luật hành vi riêng của tác giả (quy định ngôn ngữ
trả lời mặc định cho người dùng của chính tác giả) — đã cắt vì
xung đột luật nhà về ngôn ngữ đầu ra; không mang vào đây. Mặc định
thoại riêng của tác giả gốc cũng đã cắt theo cùng lý do ở bản lọc;
thoại trong video sinh của nhà theo chương `thoai-va-am-thanh.md`
và, khi đọc máy tiếng Việt, theo skill `vietnamese-pronunciation`.
