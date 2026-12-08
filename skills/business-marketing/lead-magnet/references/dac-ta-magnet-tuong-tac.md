# Đặc tả dựng magnet tương tác + quy trình QA

> Thích nghi từ `references/interactive-build.md` của skill nguồn `lead-magnet` (boringmarketer/boring-marketing-skills, MIT, 2026-11-24). Khác biệt so với bản gốc: khâu dựng giao diện đi theo skill FE của nhà (`scrapbook-web-design`, `video-ui-design`, `color-design`) — file này chỉ giữ đặc tả hành vi, logic và QA; đoạn nối kênh nhận lead viết tổng quát cho kênh VN (Zalo OA/Telegram/form) thay cho danh mục ESP Mỹ; kỷ luật khoá theo Secure Vault của nhà, không đọc file `.env`.

Nạp file này ở chế độ dựng cho định dạng quiz, máy tính, báo giá tức thì hoặc bản kiểm tra bằng AI. Sản phẩm bàn giao là **một ứng dụng chạy được mà người dùng mở trong trình duyệt là dùng được**, không phải bản đặc tả cho một công cụ quiz nào. "Xong" nghĩa là bạn đã mở file và đi hết mọi đường: mọi hồ sơ kết quả đều tới được, công thức đúng với một ca tính tay, cổng thu lead bắn được đoạn nối.

## Quyết định dạng đích

- **Mặc định: một file HTML duy nhất** — `index.html`, JavaScript thuần, CSS nội tuyến. Không bước build, không phụ thuộc ngoài, triển khai bằng cách kéo thả lên nền tảng host tĩnh hoặc dán vào bất kỳ site nào.
- **Thành phần trong project có sẵn:** chỉ khi người dùng đã có project (ví dụ một hub công cụ có sẵn) và nói muốn tích hợp vào đó — viết theo cấu trúc của project, khoá/kênh nhận lead ở phía máy chủ.
- **Bản kiểm tra bằng AI luôn cần một mảnh phía máy chủ** cho lượt gọi model: file HTML + mẫu hàm serverless, hoặc route trong project. Không bao giờ đặt khoá API (model hay kênh nhận lead) trong mã phía trình duyệt.

Thiết kế: ưu tiên điện thoại trước, một màu nhấn (theo hệ màu của `color-design`), nhiều khoảng trắng, vùng bấm lớn. Một màn hình một việc, không bao giờ là bức tường 12 câu hỏi. Quiz có thanh tiến độ. Không ảnh stock làm đầu trang, không rắc emoji: ứng dụng này là trải nghiệm sản phẩm đầu tiên của khách với thương hiệu, và nó phải cho cảm giác như thứ trả phí.

## Khung quiz

Máy trạng thái: `mở đầu → câu hỏi[0..n] → cổng thu lead → kết quả`. Một câu hỏi một màn hình, bấm trả lời là tự chuyển tiếp, nút quay lại giữ nguyên các câu đã trả lời.

Cấu trúc dữ kiện:

- 7–12 câu hỏi; dưới 7 thì thấy mỏng, trên 12 thì rò rỉ người bỏ dở.
- Mỗi câu 3–5 đáp án; **mọi đáp án đều chấm điểm cho tất cả hồ sơ** (có trọng số), không phải mỗi đáp án chỉ thuộc một hồ sơ.
- 3–5 hồ sơ kết quả; mỗi hồ sơ gồm: tên (một danh tính khách muốn nhận), câu tóm tắt, mô tả, điểm mạnh, 2–3 khoảng trống đang kìm họ, và lời kêu gọi hành động (CTA) riêng — cầu nối được may đo *theo từng hồ sơ*.
- Kết quả = hồ sơ có tổng điểm cao nhất; khi hoà điểm thì theo thứ tự ưu tiên đã khai báo trước.

Khung dữ kiện mẫu (rút gọn — điền nội dung thật vào các chỗ trống):

```
quiz = {
  cau_hoi: [
    { text: "…",
      dap_an: [
        { label: "…", diem: { hoSoA: 2, hoSoB: 0, hoSoC: 1 } },
        # 3–5 đáp án; MỌI đáp án chấm cho TẤT CẢ hồ sơ (có trọng số)
      ] },
    # 7–12 câu
  ],
  ho_so: {
    hoSoA: { ten: "…", tom_tat: "…", mo_ta: "…",
             diem_manh: [...], khoang_trong: [...],
             cta: { text: "…", url: "…" } },   # cầu nối may đo RIÊNG theo hồ sơ
    # 3–5 hồ sơ
  },
  thu_tu_uu_tien_khi_hoa: [hoSoA, hoSoB, hoSoC]
}
# kết quả = hồ sơ có tổng điểm cao nhất; hoà điểm thì theo thứ tự ưu tiên đã khai báo
```

Phán đoán chấm điểm:

- **Chấm có trọng số thắng đếm xô.** Người thật là hỗn hợp; để mọi đáp án đóng góp vào nhiều hồ sơ tạo kết quả có cảm giác "được chẩn đoán" thay vì "được xếp loại".
- **Kiểm chứng mọi hồ sơ đều tới được:** cộng điểm tối đa có thể của từng hồ sơ; hồ sơ nào không bao giờ thắng được thì cân lại trọng số. Sau đó bấm xuyên một đường trả lời cho từng hồ sơ để chứng minh.
- **Viết hồ sơ kết quả như một chẩn đoán vừa tâng bốc vừa trung thực:** tên gọi là danh tính họ muốn nhận, họ giỏi gì, 2–3 khoảng trống đang giữ chân họ, và một CTA nối đúng những khoảng trống đó tới offer trả phí. Phần chữ của hồ sơ kết quả là nơi chuyển đổi xảy ra — dồn chữ vào đó, không dồn vào phần mở đầu.
- Câu chữ câu hỏi lấy từ VoC/ngôn ngữ nỗi đau của khán giả khi có: đáp án trích cách khách tự mô tả tình huống của mình tạo hiệu ứng "sao biết hay vậy?".

## Khung máy tính / báo giá tức thì

Cấu trúc: số liệu vào → tính trực tiếp → kết quả tiêu đề → phần phân tích đầy đủ bị cổng.

- **Số liệu vào:** tối đa 3–6 trường, mỗi trường có nhãn, giá trị gợi ý hiển thị sẵn là một giá trị thực tế, giá trị mặc định hợp lý, và kiểm tra khoảng min/max. Thanh trượt cho thứ người ta ước lượng (giờ/tuần), ô số cho thứ họ biết chính xác (giá).
- **Công thức:** phép toán thật, nằm trong một hàm thuần duy nhất, mỗi bước có chú thích bằng tiếng Việt thường. Không hằng số bịa. Mọi hệ số hoặc đến từ logic kinh doanh người dùng đã nêu, hoặc phải hỏi trong lúc dựng. Giả định không tránh được thì hiện ngay trên giao diện ("giả sử 22 ngày làm việc/tháng").
- **Đầu ra:** một con số tiêu đề lớn, rồi các dải diễn giải (ví dụ dưới X / X–Y / trên Y), mỗi dải một đoạn "điều này có nghĩa gì với bạn". Phần chữ của dải chính là cầu nối.
- **Vị trí cổng:** hiện con số tiêu đề *không cổng* (bằng chứng giá trị), cổng phần phân tích đầy đủ / báo cáo cá nhân hoá / bản gửi qua kênh liên hệ. Cổng chính con số đọc như bẫy câu nhấp và giết lượt chia sẻ.
- Đối chiếu công thức với một ca tính tay và một đầu vào vô lý (toàn 0, toàn giá trị tối đa) trước khi phát hành.

Ví dụ một ca kiểm tay hoàn chỉnh (cách ghi, áp cho mọi máy tính): máy tính "chi phí chậm thanh toán" cho một công cụ hoá đơn — công thức: tiền bị chiếm = (tổng hoá đơn chưa thu × số ngày chậm trung bình) / 365 × lãi suất năm. Ca kiểm: tổng chưa thu 120.000.000đ, chậm trung bình 24 ngày, lãi suất 9%/năm → tiền bị chiếm = 120.000.000 × 24 / 365 × 0,09 = 710.137đ/năm (làm tròn 710.000đ). Chạy ứng dụng với đúng ba số này: kết quả hiển thị phải là 710.137đ (sai lệch làm tròn hiển thị tối đa 1.000đ). Ca vô lý đi kèm: tổng chưa thu = 0 → kết quả 0 và câu chữ dải thấp nhất vẫn đọc hợp lý, không chia cho 0, không hiện NaN.

## Khung bản kiểm tra bằng AI

"Dán URL của bạn vào, nhận bản mổ xẻ có điểm." Hai mảnh:

1. **Trang** (file HTML duy nhất hoặc thành phần trong project): ô nhập URL → trạng thái đang tải với câu chữ trung thực ("đang phân tích trang của bạn, khoảng 20 giây") → cổng thu lead → kết quả có điểm: tổng điểm, điểm từng chiều, 3 phát hiện ưu tiên cao nhất, CTA.
2. **Mẫu route phía máy chủ** (hàm serverless hoặc route trong project), hợp đồng: `POST { url, liên hệ } → { tổng điểm, các chiều: [{tên, điểm, phát hiện}], 3 sửa ưu tiên }`:
   - Đọc trang của khách ở phía máy chủ; xử lý lỗi không tải được/timeout bằng thông báo rõ ràng.
   - Chấm theo RUBRIC: trích bằng chứng cụ thể (tiêu đề trang, câu H1, chữ trên nút CTA, số từ…).
   - Một lượt gọi model chấm bằng chứng theo rubric và viết phát hiện. Khoá API đặt trong biến môi trường của host — không bao giờ trong mã phía trình duyệt; việc kiểm tra/truy xuất khoá theo kỷ luật Secure Vault của nhà.
   - Giới hạn tần suất cơ bản (theo IP, ví dụ 5 lần/giờ): endpoint này tốn tiền của bạn theo từng lượt gọi.

Rubric gồm 4–6 chiều, mỗi chiều có: kiểm cái gì, thế nào thì đạt 9+, thế nào thì dưới 4. **RUBRIC LÀ SẢN PHẨM.** Nó phải mã hoá tiêu chí chuyên môn thật của người dùng: người dùng có checklist của mình thì hỏi lấy; không bao giờ để model tự do ứng tác tiêu chí. Rubric phải đủ cụ thể để hai lần chấm cùng một trang lệch nhau không quá vài điểm. Phát hiện phải trích bằng chứng từ trang *của họ* ("tiêu đề 'Chào mừng đến với website của chúng tôi' không nêu kết quả nào"): độ cụ thể đó là toàn bộ cơ chế chuyển đổi, và là thứ không chatbot chung chung nào giả được.

## Mẫu cổng thu lead

Vị trí: **sau phần câu hỏi/nhập liệu, trước kết quả.** Đó là đỉnh tò mò: khách đã đầu tư công sức và đáp án chỉ còn cách một trường điền. Cổng ngay từ đầu chuyển đổi như một bức tường đăng nhập.

Hành vi bắt buộc của cổng:

- Một trường liên hệ duy nhất theo mặc định (ở VN: số điện thoại/Zalo hoặc tài khoản Telegram hoặc email — chọn theo kênh nuôi dưỡng thật của sản phẩm). Mỗi trường thêm vào đều trừ lượt đăng ký; chỉ thêm trường thứ hai (tên) khi chuỗi theo sau thật sự dùng nó.
- Câu chữ của cổng nêu rõ khách nhận gì: "Kết quả của bạn đã sẵn sàng. Gửi bản phân tích đầy đủ về đâu?"
- **Kết quả hiển thị bất kể việc ghi lead thành công hay thất bại.** Lỗi ở đoạn nối không bao giờ được nuốt mất kết quả của khách — bắt lỗi, ghi lại để xử lý sau, và cho khách thấy kết quả.
- Gửi kèm phân khúc cùng liên hệ: hồ sơ kết quả / dải điểm trở thành nhãn phân khúc ở hệ thống nhận lead, để chuỗi theo sau viết riêng theo từng phân khúc. Dữ kiện phân khúc đó là một nửa lý do để dựng magnet tương tác ngay từ đầu.

## Đoạn nối kênh nhận lead

Bàn giao một hàm nối chạy được, phần nối dây nhìn thấy rõ và vị trí đặt khoá hiển nhiên:

- Hàm `subscribe(liên hệ, kết quả)` gửi `POST` dạng JSON tới một endpoint: `{ liên hệ, phân khúc: tên hồ sơ hoặc dải điểm, nguồn: "{tên-magnet}" }`.
- Đích đến tuỳ hạ tầng của sản phẩm: webhook của nền tảng tự động hoá đang dùng, hàm serverless tự host giữ khoá, hoặc API của nhà cung cấp danh sách liên hệ. Với kênh VN, đích thực tế thường là bot/nhóm Telegram của chủ shop, Zalo OA, hoặc một form thu lead có webhook.
- Với file HTML duy nhất: **không đặt khoá trong trình duyệt.** Trỏ endpoint về một hàm serverless ngắn (hoặc URL webhook của nền tảng tự động hoá) nơi khoá được giữ. Kiểm chứng đường dẫn API chính xác theo tài liệu hiện hành của nhà cung cấp trước khi phát hành — chi tiết API là sự kiện tại thời điểm dựng, không chép từ trí nhớ.

## QA trước phát hành (làm, không hỏi)

Chạy âm thầm danh sách này và ghi kết quả vào file làm việc của dự án. Thứ bàn giao là ứng dụng chạy được và README, không phải nhật ký QA.

1. Mở file trong trình duyệt (hoặc chạy máy chủ dev). Bấm xuyên mọi đường câu hỏi; tới được mọi hồ sơ kết quả / mọi dải diễn giải.
2. Kiểm tay một ca chấm điểm và một ca công thức đối chiếu logic đã khai báo.
3. Gửi cổng bằng một liên hệ thử: xác nhận đoạn nối bắn được (tab mạng / log console) và kết quả vẫn hiển thị khi request thất bại.
4. Thu khung về bề rộng 375px. Không cuộn ngang, vùng bấm dùng được.
5. Đọc thành tiếng mọi dòng chữ kết quả đối chiếu hồ sơ giọng thương hiệu.

Bàn giao ứng dụng kèm `README.md` trong thư mục dự án: cách triển khai (kéo thả lên host tĩnh), khoá/kênh nhận lead đặt ở đâu, cách sửa câu hỏi/công thức/rubric mà không phá logic chấm.

Mẫu ghi kết quả QA vào file làm việc (mỗi mục một dòng: đạt / chưa đạt + ghi chú):

```
QA magnet "{tên}" — ngày …
[ ] 1. Mọi đường câu hỏi đã bấm xuyên; hồ sơ/dải tới được: …/… (liệt kê)
[ ] 2. Ca chấm điểm kiểm tay: đường trả lời … → kỳ vọng hồ sơ … → kết quả …
       Ca công thức kiểm tay: đầu vào … → kỳ vọng … → kết quả …
       Ca vô lý (toàn 0 / toàn tối đa): hành vi …
[ ] 3. Gửi cổng bằng liên hệ thử: đoạn nối bắn (có/không); mô phỏng lỗi → kết quả vẫn hiện (có/không)
[ ] 4. Khung 375px: cuộn ngang (có/không); vùng bấm nhỏ nhất …px
[ ] 5. Đọc thành tiếng toàn bộ chữ kết quả đối chiếu giọng thương hiệu: chỗ đã sửa …
```

Một mục "chưa đạt" nghĩa là magnet chưa được phát hành — sửa và chạy lại đúng mục đó, không ghi "đạt có điều kiện".
