# Magnet thời AI

> Rút gần nguyên khối từ `references/ai-era-magnets.md` của skill nguồn `lead-magnet` (boringmarketer/boring-marketing-skills, MIT, thích nghi 2026-11-24). Bỏ cơ chế tự làm mới theo web của bản gốc: các nhắc tới nền tảng/công cụ trong file này là bản chụp tại thời điểm thích nghi — kiểm chứng lại trạng thái và tên gọi từ nguồn chính thức trước khi dựng thật.

Nạp file này khi khán giả làm việc bằng hoặc mua AI: marketer, người vận hành, agency, SaaS độc lập, người sáng tạo trong các ngách kề công nghệ — đúng khán giả của một kênh nội dung chuyên về AI. Đây là các định dạng nhóm khán giả này thật sự trao đổi, chia sẻ và để tâm. Với khán giả xa AI (dịch vụ địa phương, B2B truyền thống), catalog cổ điển trong `mau-cau-noi.md` vẫn thắng.

Quy tắc khả thủ chi phối toàn bộ catalog này: **thông tin thì bị tóm tắt mất; công cụ, quyền truy cập và cá nhân hoá thì không.** Mọi định dạng dưới đây đều sống sót qua bài kiểm "dán nó vào ChatGPT" theo cách một PDF bị cổng không làm được.

---

## Bộ prompt (prompt pack)

Các prompt đã tuyển và kiểm thử cho một việc cụ thể ("20 prompt biến một buổi webinar thành một tháng nội dung"), mỗi prompt kèm tình huống dùng, nội dung prompt, và ghi chú vì sao nó hiệu quả.

- **Vì sao chuyển đổi:** không có đường cong học tập, dùng ngay được, và khách chạy *phương pháp của bạn* mỗi lần họ dán một prompt.
- **Logic cầu nối:** mỗi prompt mã hoá khung làm việc của bạn. Bộ prompt là phương pháp ở dạng chạy được; offer trả phí là hệ thống đầy đủ, dịch vụ chạy thay họ, hoặc cộng đồng nơi prompt mới liên tục ra.
- **Độ khả thủ:** trung bình. Prompt chung chung sao chép trong phút chốc; chỉ khả thủ khi prompt mã hoá một quy trình thật sự không hiển nhiên hoặc một cấu trúc độc quyền. Kiểm thử từng prompt trước khi phát hành — một prompt hỏng đầu độc cả bộ.
- **Công dựng:** thấp. Việc chính là tuyển chọn và kiểm thử, không phải viết.

## Gói skill cho agent (skill pack)

Một skill chạy được (SKILL.md + references) mà khách thả vào công cụ agent tương thích chuẩn Agent Skills (chuẩn mở, nhiều công cụ hỗ trợ — kiểm chứng danh sách hiện hành tại thời điểm dựng). Ví dụ: "skill tiếp cận lạnh", "skill viết brief SEO".

- **Vì sao chuyển đổi:** nó là công cụ làm việc, không phải nội dung. Khách cài chuyên môn của bạn vào và dùng hằng ngày — đây là định dạng magnet giữ chân mạnh nhất tồn tại.
- **Logic cầu nối:** skill miễn phí làm một việc; sản phẩm trả phí là bộ skill đầy đủ, các mẫu biểu nó phụ thuộc, hoặc dịch vụ làm thay. Đặt đường nâng cấp ngay trong đầu ra của skill ("Bước tiếp theo"): khâu phân phối và chào hàng đi cùng file.
- **Độ khả thủ:** cao. Một skill đã qua nhiều vòng hiệu chuẩn thật không tóm tắt được — nó phải được *dùng*.
- **Công dựng:** trung bình. Bạn đang phát hành phần mềm; nó phải chạy đúng trong một phiên sạch trước khi ra ngoài.

## Gói quy trình tự động (n8n / Make workflow bundle)

File JSON tự động hoá nhập được ngay ("quy trình làm giàu lead", "đường ống tái chế nội dung") kèm README cài đặt và các chỗ điền khoá được đánh dấu rõ.

- **Vì sao chuyển đổi:** nó trao một kết quả, không phải lời khuyên. Nhập một quy trình chạy được tạo ra hồi đáp mạnh nhất trong catalog này — bạn vừa tiết kiệm cho khách một cuối tuần.
- **Logic cầu nối:** quy trình tự phơi bày giới hạn của nó: nó cần dữ liệu của bạn, prompt của bạn, người bảo trì là bạn. Offer trả phí = thư viện quy trình đầy đủ, dịch vụ tuỳ biến, hoặc hợp đồng triển khai. Với agency, đây chính là portfolio.
- **Độ khả thủ:** cao chừng nào nó còn chạy. Kiểm thử việc nhập trên một tài khoản sạch; quy trình lỗi ngay khi nhập thì chuyển đổi âm.
- **Công dựng:** trung bình. Chủ yếu là QA và tài liệu nếu quy trình đã tồn tại nội bộ.

## Agent đóng sẵn (hosted agent)

Một trợ lý chuyên việc mà khách trò chuyện cùng: "huấn luyện viên xử lý từ chối về giá", "máy sinh góc quảng cáo". Đặt nó dưới dạng project được chia sẻ trên nền tảng AI, hoặc một trang chat đơn giản trên site của chính bạn với system prompt và một lượt gọi model sau một hàm serverless. Không dựng trên nền tảng đang bị nhà cung cấp khai tử hoặc đóng tính năng tạo mới — kiểm tra trạng thái nền tảng tại thời điểm dựng, vì vòng đời các sản phẩm agent thay đổi nhanh.

- **Vì sao chuyển đổi:** tương tác và cá nhân hoá; mỗi cuộc trò chuyện là về tình huống *của họ*. Phiên kéo dài hàng phút, không phải vài giây như PDF.
- **Logic cầu nối:** agent cho chẩn đoán; offer trả phí là phần điều trị. Hướng dẫn agent gợi ý offer trả phí khi cuộc trò chuyện chạm giới hạn của lời khuyên miễn phí — cầu nối bắn ra đúng lúc liên quan nhất.
- **Độ khả thủ:** trung bình–cao. System prompt là hào; một lớp bọc mỏng quanh một nhân vật chung chung bị sao chép trong vài phút, một bản hiệu chuẩn sâu thì không.
- **Công dựng:** thấp–trung bình. Lưu ý: agent sống trong ứng dụng chat thì thu liên hệ rất kém. Trang chat trên site của chính bạn, có cổng thu liên hệ đặt trước nó, sửa được điểm này; project chia sẻ trên nền tảng hợp làm tầng nhận biết đầu phễu hơn là xây danh sách.

## Bản kiểm tra chấm bằng AI (AI-graded audit)

Khách dán URL (hoặc tải dữ liệu lên) và nhận một bản mổ xẻ có chấm điểm, cá nhân hoá — ví dụ "trang đích của bạn đạt 61/100; đây là 3 thứ đang làm bạn mất chuyển đổi".

- **Vì sao chuyển đổi:** kết hợp ý định mua cao của một bản kiểm tra với chi phí biên bằng không của phần mềm. Dữ liệu của họ → điểm của họ → khoảng trống của họ. Bản kiểm tra agency cổ điển, thoát khỏi giới hạn giờ công.
- **Logic cầu nối:** mạnh nhất trong catalog này. Bản kiểm tra gọi tên vấn đề; offer trả phí sửa đúng những vấn đề đó, và chuỗi tin theo sau có thể nhắc lại điểm số và phát hiện thật của chính khách.
- **Độ khả thủ:** cao nhất. Đầu ra theo nghĩa đen không thể bị sao chép bằng cách hỏi ChatGPT: nó cần dữ liệu của họ cộng rubric chấm của bạn. Rubric là tài sản trí tuệ; ứng dụng chỉ là khâu giao hàng.
- **Công dựng:** trung bình. Đặc tả dựng nằm ở `dac-ta-magnet-tuong-tac.md` (khung bản kiểm tra). Rubric phải mã hoá phán đoán chuyên môn thật; để model tự do "nhận xét" không có rubric sẽ cho ra thứ chung chung đọc như rác.

## Bộ dữ liệu / benchmark gốc

Dữ liệu gốc không ai khác có: "chúng tôi phân tích 1.000 email lạnh: đây là điều nhóm 5% giỏi nhất làm", số benchmark ngành, bộ dữ liệu đã cào và làm sạch, khảo sát giá.

- **Vì sao chuyển đổi:** khan hiếm thật. AI tóm tắt được báo cáo nhưng không sinh ra được dữ liệu nền. Nó còn kéo trích dẫn và backlink, và là định dạng magnet duy nhất tích luỹ giá trị như một tài sản được AI trích dẫn (các hệ trả lời AI trích dẫn dữ liệu gốc của bên thứ nhất rất mạnh).
- **Logic cầu nối:** dữ liệu chứng minh bạn đã thấy thị trường nhiều hơn bất kỳ ai; offer trả phí áp khả năng nhận diện mẫu đó vào trường hợp của khách. Benchmark tạo tự-so-sánh tức thì ("mình đang dưới trung vị") — đó là nỗi đau offer giải quyết.
- **Độ khả thủ:** cao nhất, và tăng giá theo thời gian: mỗi lần làm mới đặt lại đồng hồ khan hiếm và cho danh sách một sự kiện để quay lại.
- **Công dựng:** trung bình–cao, dồn ở khâu thu thập. Nếu thương hiệu đã có dữ liệu sử dụng, ticket hỗ trợ, hoặc đầu ra cào dữ liệu, bộ dữ liệu có thể đã tồn tại sẵn.

---

## Chọn từ catalog này

| Định dạng | Thu liên hệ | Sức cầu nối | Độ khả thủ | Công dựng |
|---|---|---|---|---|
| Bộ prompt | Cổng ở lượt tải | Trung bình | Trung bình | Thấp |
| Gói skill | Cổng ở lượt tải | Mạnh | Cao | Trung bình |
| Gói quy trình | Cổng ở file JSON | Mạnh (agency) | Cao | Trung bình |
| Agent đóng sẵn | Yếu nếu là project chia sẻ; mạnh trên trang của chính bạn | Mạnh khi chạm giới hạn | Trung bình–cao | Thấp–trung bình (trang tự host cần một hàm serverless nhỏ) |
| Bản kiểm tra chấm bằng AI | Cổng ở kết quả | Mạnh nhất | Cao nhất | Trung bình |
| Bộ dữ liệu/benchmark | Cổng ở báo cáo đầy đủ | Trung bình–mạnh | Cao nhất | Trung bình–cao |

Áp vào một kênh nội dung chuyên về AI: một kênh như vậy phục vụ đúng nhóm khán giả này — người học và làm AI, săn credit/deal để tự xây hệ thống. Thứ tự ưu tiên thực tế cho kênh đó: bản kiểm tra chấm bằng AI và bộ dữ liệu deal đã kiểm chứng (khả thủ cao nhất, khớp tài sản tích luỹ của kênh) → gói skill/bộ prompt đã kiểm thử (phân phối qua cộng đồng) → agent đóng sẵn trên trang của kênh khi đã có hạ tầng host. Sổ tay deal dạng chữ chỉ đứng được ở vai trò M1/S5 (chuyển đổi vi mô + dữ kiện gốc) trong `mau-cau-noi.md`, không đứng một mình như một PDF thông tin.

Hai phán đoán hay lặp lại:

- **Công cụ hay nội dung khi cả hai đều vừa:** chọn công cụ. Một bộ prompt và một bản hướng dẫn dạy cùng một phương pháp; chỉ công cụ được mở lại tuần sau, và việc được mở lại là thứ giữ tên người gửi ấm khi chuỗi nuôi dưỡng tới.
- **Đừng gửi định dạng thời AI cho khán giả không dùng AI.** Một gói quy trình gửi cho khán giả chưa từng mở công cụ tự động hoá nào sẽ chuyển đổi tệ hơn một checklist. Catalog này được cổng bởi năng lực của khán giả, không phải bởi độ mới lạ.
