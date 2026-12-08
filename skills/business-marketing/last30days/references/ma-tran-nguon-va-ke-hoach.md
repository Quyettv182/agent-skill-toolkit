# Ma trận nguồn và kế hoạch truy vấn

Reference này phục vụ Bước 1–3 của khung lõi trong `SKILL.md`: né bẫy từ
khoá, phân giải thực thể, viết kế hoạch truy vấn và biết mỗi nguồn đọc
được gì bằng công cụ của nhà. Ma trận nguồn là **bản chụp tĩnh chốt ngày
2026-11-27** — khả năng đọc thật của từng nền tảng thay đổi theo thời
gian; lệch thì ghi vào hồ sơ lượt chạy, không tự sửa ma trận giữa lượt.

## 1. Ma trận 10 nguồn không cần đăng nhập

| Nguồn | Đường đọc của nhà | Tín hiệu đọc được | Không đọc được — phải tự khai |
|---|---|---|---|
| Reddit công khai | `social.search`, `browser.search` | Upvote/điểm hiển thị, bình luận đỉnh, cộng đồng liên quan | Điểm theo phiên đăng nhập; thread bị cổng bot chặn |
| X công khai | `social.search` | Bài đăng công khai, like/repost hiển thị | Dữ liệu qua API chính thức; bài của tài khoản khoá; xếp hạng tìm kiếm nội bộ của X |
| YouTube công khai | `browser.search`, `browser.open` | Lượt xem, tiêu đề, mô tả, một phần bình luận | Transcript đầy đủ của mọi video; bình luận xếp hạng theo đăng nhập |
| Hacker News | `browser.search`, `browser.open` | Điểm, bình luận | — (gần như trọn) |
| GitHub công khai | `browser.search`, `browser.open` | Sao trực tiếp (số sống, ưu tiên hơn mọi số bị trích lại), release, issue | Dữ liệu cần token (giới hạn ẩn danh thấp) |
| Polymarket công khai | `browser.open`, `browser.search` | Tỉ lệ % và biến động điểm % | (Cố ý không dùng khối lượng tiền theo kỷ luật ở reference tổng hợp) |
| Blog/báo/bài phân tích dài | `browser.search`, `browser.deep_research` | Nội dung đầy đủ phần công khai | Bài sau paywall (tường phí — chỉ thuê bao mới đọc được) |
| Trang tuyển dụng chính chủ / ATS công khai | `browser.open`, Hyperbrowser khi JS nặng | Tin đang tuyển, phòng ban, địa điểm, ngày đăng khi ATS công bố | Bảng bị chặn/đọc dở (phải ghi "đọc được một phần") |
| USPTO / Google Patents | `browser.search`, `browser.open` | Đơn công bố, tóm tắt, yêu cầu bảo hộ đầu tiên, ngày nộp/công bố | Hồ sơ ngoài Mỹ trong cùng lượt (trừ khi mở rộng truy vấn tường minh) |
| Trang khó/JS nặng nói chung | Hyperbrowser | Nội dung render sau JS | Trang cần đăng nhập — ngoài phạm vi, khai thiếu |

Hai nguyên tắc đọc ma trận:

- **Cột "không đọc được" là một phần của kết quả.** Mỗi nguồn dùng trong
  lượt chạy đều mang phần không đọc được của nó vào mục "Phần chưa phủ
  được" của báo cáo khi phần đó chạm tới kết luận. Không có nguồn nào là
  "đọc trọn" trừ khi ma trận nói vậy.
- **Nguồn không có trong ma trận mặc định là ngoài phạm vi.** Nền tảng xã
  hội khác (TikTok, Instagram, Threads, LinkedIn) chỉ đọc được rời rạc
  qua kết quả tìm kiếm web công khai; nếu một kết quả như vậy định hình
  kết luận thì ghi rõ đường đọc tình cờ đó vào hồ sơ lượt chạy và khai
  giới hạn phủ sóng tương ứng — không giả vờ đó là nguồn đã phủ hệ thống.

## 2. Sáu lớp bẫy từ khoá (tiền kiểm ở Bước 1)

**Lớp 1 — Truy vấn mua sắm theo nhân khẩu.** Dạng "quà cho {tuổi} tuổi
{nam/nữ}", "mua gì cho {quan hệ}". Cộng đồng thật nói bằng quan hệ + sở
thích + ngân sách, không nói bằng tuổi/giới — tìm nguyên văn kéo về bài
lạc đề hàng loạt. Xử lý: hỏi **một** câu làm rõ (sở thích, quan hệ, ngân
sách) trước khi chạy; người dùng đã cho sẵn các chi tiết đó trong câu hỏi
thì bỏ qua câu hỏi và đi thẳng tới viết lại. Khi viết lại: bỏ con số tuổi
khỏi câu tìm kiếm, diễn đạt theo thập niên + sở thích ("gifts for men who
cook"), và giới hạn vào các cộng đồng chuyên về gợi ý quà/mua sắm.

**Lớp 2 — Con số gây nhiễu.** Chủ đề chứa một con số đụng với nội dung
không liên quan (42 = số áo của một huyền thoại bóng chày + một trò đùa
văn hoá; 40 = bài kỷ niệm 40 năm; "the 100" = một bộ phim truyền hình).
Con số áp đảo khâu truy hồi và kéo rác về. Xử lý: loại con số khỏi câu
tìm kiếm trừ khi nó là một phần không tách rời của chủ đề ("GPT-4",
"Area 51" thì giữ); con số chỉ sống trong khung diễn đạt cho người đọc,
không sống trong truy vấn. Ghi quyết định loại số vào hồ sơ lượt chạy.

**Lớp 3 — Cụm khái niệm quá sát chữ.** Dạng hướng dẫn "how to use X",
"what is Y", "tutorial for Z". Bài thảo luận thật dùng từ vựng khác hẳn
("my Docker setup", "Docker Compose tips") — phrasing kiểu hướng dẫn chỉ
khớp blog/bài giảng, không khớp thảo luận. Xử lý: viết lại từ phrasing
hướng dẫn sang phrasing thảo luận ("how to use Docker" → "Docker tips
tricks workflows", "Docker production setups") và ghi lại phép viết lại.

**Lớp 4 — Danh từ chung một từ.** Chủ đề là một danh từ phổ thông không
móc neo ("bread", "sneakers", "coffee", "bánh mì"). Không neo thì kho kết
quả là vô hạn và tín hiệu là nhiễu. Xử lý: hỏi người dùng chọn một mặt cụ
thể (2–3 mặt gợi ý, mỗi mặt là một cộng đồng khác nhau) trước khi chạy;
không tự chọn mặt thay người dùng.

**Lớp 5 — Chủ đề ngoài tiếng Anh / ngoài chữ Latin.** Nguồn công khai đọc
được bằng công cụ nhà (Reddit, Hacker News, GitHub, Polymarket) thiên
tiếng Anh rõ rệt; chủ đề tiếng Việt, tiếng Trung, tiếng Nhật… sẽ bị thiếu
phủ sóng hệ thống. Xử lý: tìm bằng chính ngôn ngữ của chủ đề qua
`browser.search` (và Hyperbrowser cho trang địa phương nặng JS), ghi ngôn
ngữ đã dùng vào hồ sơ lượt chạy, và khai khoảng trống phủ sóng nguồn
tiếng Anh trong báo cáo thay vì để báo cáo trông như đã phủ trọn.

**Lớp 6 — Tên riêng trùng tên địa phương/danh từ chung tiếng Việt** (lớp
bổ sung của nhà). Tên sản phẩm/thương hiệu/người trùng với địa danh, món
ăn, hay một nhân vật khác được biết đến ở Việt Nam. Xử lý: áp neo chống
trùng tên ở mục 3 cho **mọi** truy vấn con — neo bằng công ty, lĩnh vực
hoặc địa bàn cụ thể của thực thể đã phân giải — và khi tổng hợp, loại
lặng lẽ mục lạc thực thể theo luật ở Bước 4 của `SKILL.md`.

Quy tắc cổng chung: một chủ đề dính bẫy chỉ được chạy khi (a) người dùng
đã trả lời câu hỏi làm rõ, hoặc (b) đã có câu truy vấn viết lại cụ thể
kèm ghi chép. "Chạy nguyên văn xem sao" không phải một lựa chọn.

## 3. Kỷ luật kế hoạch truy vấn

Kế hoạch gồm 1–4 truy vấn con. Mỗi truy vấn con là một bản ghi bốn thành
phần (câu tìm kiếm / câu hỏi xếp hạng / nguồn / trọng số) như ở Bước 2
của `SKILL.md`. Ba điểm dễ làm sai:

- **Câu hỏi xếp hạng phải là câu hỏi thật.** Nó là tiêu chuẩn trúng của
  kết quả: "người dùng X đã chuyển sang công cụ nào trong 30 ngày qua và
  vì sao" là một câu hỏi xếp hạng; "thông tin về X" thì không — nó không
  loại được gì.
- **Neo chống trùng tên áp cho mọi truy vấn con**, gồm cả truy vấn ngoại
  vi trọng số thấp — truy vấn ngoại vi không neo là đường rò nhiễu lớn
  nhất vào cụm. Neo phải là thực thể có tên cụ thể (công ty, sản phẩm,
  hãng) chứ không phải một từ lĩnh vực chung chung.
- **Trọng số phản ánh ý định, không phản ánh độ dễ tìm.** Truy vấn con
  trả lời đúng câu hỏi của người dùng mang 1.0 kể cả khi dự kiến ít kết
  quả; truy vấn bối cảnh mang 0.3–0.5 kể cả khi nó dễ ra nhiều kết quả.

## 4. Phân giải thực thể

Thực hiện cho chủ đề là thực thể có tên riêng, trước khi viết kế hoạch:

1. **Trang chính chủ trước.** Tìm trang chủ chính thức của thực thể;
   các bề mặt nó tự trỏ tới (tài khoản X, org GitHub, cộng đồng chính
   thức) là căn cứ phân giải mạnh nhất — liên kết chính chủ thắng đoạn
   trích trong kết quả tìm kiếm.
2. **Tài khoản/cộng đồng đúng.** Tài khoản X: lấy từ URL hồ sơ
   `x.com/{handle}` hoặc dòng "{Tên} (@handle)" trong bằng chứng, ưu
   tiên tài khoản được trang chính chủ liên kết; bỏ tài khoản fan/parody.
   Cộng đồng Reddit: lấy cộng đồng mà kết quả tươi thật sự dùng cho chủ
   đề này, không lấy theo bảng cố định. Repo GitHub: lấy đúng
   `owner/repo` từ URL `github.com/{owner}/{repo}` có mô tả khớp thực
   thể; người làm sản phẩm thì phân giải cả tài khoản cá nhân của người
   sáng lập khi người đó là một phần của câu chuyện.
3. **Định vị hiện tại (với công ty/sản phẩm).** Đọc cách thực thể tự giới
   thiệu hôm nay từ trang chính chủ trong chính lượt chạy này — không
   dùng trí nhớ. Khối định vị này là căn cứ cho phép đối chiếu pitch với
   xung nhịp ở chế độ so sánh; không đọc được trong lượt chạy thì không
   đối chiếu, không bù bằng trí nhớ.
4. **Ghi khối phân giải.** Tên chuẩn, bề mặt chính chủ đã xác nhận, neo
   ngữ cảnh, và các mục "không tìm thấy" tường minh (ví dụ "không có tài
   khoản X chính chủ tìm thấy"). Khối này đi vào hồ sơ lượt chạy và là
   căn cứ loại lạc thực thể ở Bước 4.

Phân giải không xong (hai thực thể cùng tên đều có bằng chứng mạnh) thì
hỏi người dùng một câu để chốt đối tượng — không chạy cả hai rồi trộn.

## 5. Tìm kiếm bổ sung và phụ lục bằng chứng

- Ngân sách bổ sung sau thu thập chính: **2–3 lượt, trần 3**, giao cùng
  một lượt subagent tách biệt với các tìm kiếm của hai chế độ tín hiệu
  (tìm kiểm tra "chưa đưa tin" ở reference tuyển dụng/bằng sáng chế đi
  cùng lượt giao này và không tính vào trần 3).
- Mọi kết quả bổ sung đã định hình kết luận phải được ghi vào hồ sơ lượt
  chạy: câu truy vấn, tiêu đề, **URL nguyên văn**, nhà xuất bản/ngày khi
  có, và một câu phát hiện. URL chép nguyên văn từ kết quả trả về — không
  bao giờ dựng lại URL từ trí nhớ hay rút gọn.
- Hồ sơ lượt chạy (kế hoạch truy vấn, khối phân giải, trạng thái phủ
  sóng, phụ lục nguồn) lưu trong thư mục làm việc của phiên hoặc của goal
  liên quan, kèm ngày chạy. Đây là vật liệu truy vết nội bộ; theo Hợp
  đồng đầu ra, nó không được in nguyên dạng vào báo cáo cho người đọc.
