---
name: "clip-channel-operations"
description: "Vận hành kênh clip ngắn bằng agent, người chỉ duyệt — một skill hai chế độ. Chế độ A — cắt clip podcast, talk, stream của người khác để ăn campaign (chiến dịch trả tiền theo lượt xem) hoặc qua giấy phép, có cổng quyền bản quyền, dòng công bố tài trợ, yêu cầu clip phải có bình luận thật của mình. Chế độ B — làm video bán hàng cho shop của mình trên TikTok Shop và Shopee mà không bị phạt nội dung không nguyên bản, với kỷ luật tự quay, thư ủy quyền (LOA) khi dùng footage nhà cung cấp, theo dõi điểm sức khoẻ nội dung TikTok Shop và điểm quản lý nội dung Shopee. Dùng chung cho cả hai — tìm nguồn, chấm khoảnh khắc hay, cắt clip dọc, kiểm luật trước khi đăng, bảng điểm (scoreboard) đọc số view 12/24/72 giờ, vòng học mỗi ngày một test, báo cáo ngày 3 dòng."
---
# Vận hành kênh clip ngắn bằng agent

> **Credits:** Thích nghi từ Bodila51/gtavi-claudecode (MIT)

Skill này là một hệ điều hành cho kênh clip ngắn mà agent vận hành gần như toàn bộ, người chủ chỉ duyệt. Nó chạy được cho **hai chế độ** — chọn một chế độ cho mỗi dự án ngay từ lúc khởi tạo và ghi vào file playbook của dự án; luật quyền của hai chế độ không bao giờ được trộn lẫn:

- **Chế độ A — clip nội dung của người khác, ăn tiền phân phối.** Nguồn là video/nói chuyện dài của người khác (podcast, buổi nói chuyện, buổi phát trực tiếp). Tiền đến từ *campaign* — việc do streamer, người làm podcast hoặc nhãn hàng đăng lên các sàn như Content Rewards (trước đây gắn với Whop) hay clip.tech: "cắt clip về tôi, đăng lên, tôi trả theo mỗi 1.000 lượt xem" — hoặc từ affiliate (gắn link sản phẩm/công cụ, ăn hoa hồng khi có người mua qua link).
- **Chế độ B — video bán hàng cho shop của chính mình.** Nguồn là footage (đoạn quay) sản phẩm của shop mình trên TikTok Shop và Shopee. Tiền đến trực tiếp từ bán hàng và affiliate của sàn.

Nền của cả hai chế độ là cùng một bộ quy trình học được từ playbook của plugin gtavi-claudecode (MIT, đã qua đủ 3 cổng scan + sandbox ngày 2026-11-20) và đã được đối chiếu với luật bản quyền + luật nền tảng hiện hành (báo cáo nghiên cứu 2026-11-20, tóm tắt ở `references/luat-gac-cong.md` — đọc file đó trước khi chạy dự án đầu tiên của mỗi chế độ).

## Khi nào dùng (When to Use)

- Người dùng muốn vận hành một kênh clip ngắn mà agent làm gần hết, người chỉ duyệt.
- Chế độ A: cắt clip từ podcast, buổi nói chuyện, stream của người khác để ăn campaign hoặc qua giấy phép — cần qua cổng quyền bản quyền và dòng công bố tài trợ.
- Chế độ B: làm video bán hàng cho shop của mình trên TikTok Shop và Shopee mà không bị phạt nội dung.
- Chọn một chế độ cho mỗi dự án ngay từ lúc khởi tạo; luật quyền của hai chế độ không trộn lẫn.


## Nguyên tắc bất biến (cả hai chế độ)

1. **Người chủ là nút thắt duy nhất.** Mọi thứ đóng gói để duyệt theo lô: một tin nhắn chứa đúng nội dung sẽ đăng + media, chủ trả lời "yes" là chạy. Báo cáo ngày đúng 3 dòng: hôm nay đã đăng gì, bài tốt nhất (kèm số), bài học + test của ngày mai. Chỉ leo thang ngay khi có sự cố (bị yêu cầu gỡ, bài có nguy cơ sai, đăng thất bại).
2. **Không bịa số.** Số liệu campaign (rate, ngân sách còn lại), số view, số tiền — chỉ ghi khi đọc được trực tiếp từ nguồn; không thấy thì ghi `unknown` hoặc để trống. Đây là luật đã có sẵn trong skill gốc và là điều kiện để vòng học tin được.
3. **Vòng học là tài sản thật.** Mọi bài đăng vào `scoreboard.csv`, đọc số ở 12/24/72 giờ, mỗi ngày đúng **một** test đổi **một** biến (hook, độ dài, giờ đăng, độ dài caption...), không kết luận trước 24 giờ, bài học viết thành luật vào `learning.md` (mục Wins / Losses / Current Rules). Nội dung chỉ là vật thí nghiệm; cuốn luật mới là thứ tích lũy.
4. **Một làn, trụ cố định, mẫu viết sẵn.** Mỗi dự án chọn một góc nội dung duy nhất, chia thành các trụ (loại bài cố định, như chuyên mục báo) với tỉ lệ ngày cố định và mẫu caption cho từng trụ. Thà bỏ một slot còn hơn đăng bài yếu hoặc chưa kiểm chứng.
5. **Credit không thay được phép.** Ghi tên người làm nội dung gốc là phép lịch sự bắt buộc, không phải giấy phép. Quyền phải xử lý riêng theo từng chế độ (mục cổng quyền bên dưới).
6. **Ai yêu cầu gỡ thì gỡ trong ngày**, không tranh cãi, ghi vào `takedowns.md`, và không dùng lại nguồn của người đó khi chưa có phép mới.
7. **Không có gì tự đăng khi chưa duyệt.** Agent chuẩn bị, kiểm tra, xếp lịch; con người bấm duyệt. Riêng Shopee: sàn cấm dùng script/công cụ tự động tải video lên — ở Shopee con người tự đăng tay, agent chỉ chuẩn bị file + caption.

## Cổng quyền — kiểm tra trước mọi bài đăng

Đọc `references/luat-gac-cong.md` để có căn cứ đầy đủ. Tóm tắt các cổng cứng:

**Chế độ A:**
- Chỉ cắt nguồn thuộc một trong hai trường hợp: (a) có campaign đang mở cho đúng nội dung đó trên một sàn (campaign chính là lời mời cắt clip của chủ nội dung), hoặc (b) có giấy phép viết tay (tin nhắn/email đồng ý cũng tính, lưu lại nguyên văn vào thư mục dự án).
- Campaign của streamer/chủ nội dung chỉ cho quyền ở lớp của họ. Các lớp quyền khác (hãng game, nhạc nền, khách mời trong podcast) không tự sạch theo — gặp nguồn có các lớp này thì hoặc tránh, hoặc xử lý riêng từng lớp. Trường hợp đã có kết luận nghiên cứu: **hình ảnh game của Rockstar/Take-Two chỉ được dung túng ở mức không kiếm tiền**; muốn kiếm tiền từ footage game của họ phải có giấy phép riêng — mặc định của skill là KHÔNG làm clip game thương mại nếu chưa có giấy phép đó.
- Clip ăn campaign phải có **dòng công bố tài trợ ngay đầu video/caption** (quy định FTC của Mỹ; sàn bắt người cắt tự chịu trách nhiệm việc này).
- Clip phải có **đóng góp thật của mình** (bình luận, phân tích, bối cảnh mới) — chính sách nội dung tái sử dụng của YouTube áp dụng ngay cả khi đã có phép: chỉ cắt lại + caption + viền thì mất kiếm tiền cả kênh. TikTok loại nội dung không nguyên bản khỏi trang For You; Meta tính các dạng đó là không nguyên bản và giảm đề xuất.
- Không cắt các đoạn tiết lộ nội dung (spoiler) nhạy cảm, không dùng nguồn rò rỉ/lậu, không bịa thông tin về chủ nội dung.

**Chế độ B:**
- Mặc định an toàn nhất: **tự quay**. Footage của nhà cung cấp/thương hiệu chỉ dùng khi có **thư ủy quyền (LOA)** — giấy cho phép dùng nội dung, ghi rõ username của shop + (khi kháng nghị) mã video + chữ ký/con dấu — và file LOA được lưu trong thư mục dự án trước khi đăng. Mẫu kiểm tra ở `templates/loa-checklist.md`.
- **Cấm tuyệt đối** đăng lại video của người bán khác, cấm các kỹ thuật giấu nguồn (chèn khung lạ, lật gương, tăng tốc để qua mặt hệ thống) — TikTok Shop phạt nhóm này nặng hơn cả nội dung không nguyên bản thường.
- Nhớ thang điểm: TikTok Shop trừ tối đa 40 điểm sức khoẻ nội dung cho mỗi nội dung không nguyên bản, tụt mốc sẽ mất quyền gắn link/livestream theo ngày, về 0 là mất vĩnh viễn quyền thương mại điện tử; Shopee trừ 3 điểm quản lý nội dung + xoá video cho mỗi vi phạm sở hữu trí tuệ, 15 điểm/quý là khoá đăng vĩnh viễn. Video do AI tạo phải bật nhãn AI trên Shopee (từ 23/09/2026, không bật là xoá).
- Agent theo dõi điểm phạt như một chỉ số vận hành: mọi cảnh báo từ sàn được ghi vào `log.md` cùng ngày.

## Khởi tạo một dự án

Hỏi người chủ tối đa 6 câu trong MỘT tin nhắn (chế độ nào; tên trang/shop và nền tảng; góc nội dung/làn; múi giờ và khung giờ chủ có thể duyệt; số bài/ngày mong muốn; với chế độ A: các show/kênh nguồn đã biết hoặc muốn tránh; với chế độ B: sản phẩm và nguồn footage hiện có). Sau một "yes", tạo thư mục dự án:

```
<ten-du-an>/
  playbook.md      # chế độ, làn, trụ + tỉ lệ, khung giờ đăng, luật riêng — bản rút gọn của skill này, đã điền
  rights.md        # chế độ A: campaign/giấy phép của từng nguồn · chế độ B: danh sách LOA đã có
  facts.md         # dữ kiện đã kiểm chứng kèm link nguồn (chế độ A)
  idea-bank.md     # ý tưởng theo trụ; câu hỏi lặp lại của khán giả cũng vào đây
  watchlist.md     # nguồn cần theo dõi (chế độ A) / đối thủ cùng ngách (chế độ B)
  log.md           # mọi bài đã đăng: giờ, nội dung, credit/phép, link, cảnh báo sàn nếu có
  scoreboard.csv   # mẫu ở templates/scoreboard.csv
  learning.md      # Wins / Losses / Current Rules
  takedowns.md     # yêu cầu gỡ và cách đã xử lý
  campaigns.md     # chỉ chế độ A — mẫu ở templates/campaigns.md
  payouts.csv      # chỉ chế độ A — date,campaign,platform,post_url,views,rate_per_1k,est_payout,status
  media/raw/  media/edits/
```

## Quy trình ngày (lõi chung)

1. **Quét đầu ngày.** Chế độ A: quét campaign đang mở (đọc trực tiếp trang sàn, ghi vào `campaigns.md`: tên, nền tảng nhận, rate mỗi 1K view, ngân sách còn lại, luật chính, link, ngày kiểm tra) + quét nguồn trong watchlist (video dài mới, buổi nói chuyện mới, stream đang chạy). Chế độ B: kiểm tra tồn kho/chương trình của sàn + câu hỏi và bình luận lặp lại của khách (mỗi câu hỏi lặp lại là một ý tưởng video trả lời).
2. **Chấm khoảnh khắc (chế độ A).** Chạy `scripts/moments.py` trên nguồn đã có quyền: nó chấm điểm đoạn 15–40 giây bằng bản chép lời (transcript), đỉnh âm lượng, heatmap "most replayed" của YouTube và đỉnh chat; tín hiệu nào thiếu thì bỏ qua, không giả lập. Trình người chủ 3 ứng viên tốt nhất kèm lý do và gợi ý hook. Chế độ B bỏ qua bước này — footage ngắn sẵn, đi thẳng vào dựng theo mẫu của trụ.
3. **Dựng clip.** `scripts/cut.py`: xuất 1080×1920, caption từng từ, hộp hook hiện trong 2 giây đầu, chuẩn âm −14 LUFS, 3 kiểu bố cục (fill / blur / facecam — facecam dùng `scripts/facecam.py` tự tìm webcam của streamer bằng model nhận diện mặt YuNet). Độ dài chuẩn 7–30 giây, cắt khoảng chết ở đầu, kết ở điểm đắt nhất. Mỗi clip có 3 phương án hook để chọn. Hậu kỳ nặng hoặc ghép nối nâng cao ngoài khả năng của các script này thì uỷ cho skill `ffmpeg-skill`.
4. **Kiểm luật trước khi đăng.** `scripts/check.py` đối chiếu thông số kỹ thuật + luật campaign (chế độ A). Sau đó tự rà cổng quyền ở mục trên theo chế độ của dự án. Không qua cổng thì không trình duyệt.
5. **Duyệt và đăng.** Gửi người chủ một tin nhắn duyệt gồm đúng caption + file. Được "yes" mới đăng hoặc xếp lịch (Buffer hoặc công cụ tương tự; Shopee thì người tự đăng tay). **Chế độ A ăn campaign: nộp link bài đăng lên sàn trong vòng 30 phút sau khi đăng** (luật của Content Rewards) — bước này phải có automation hoặc người trực; trễ là mất tiền của bài đó.
6. **Ghi sổ và đọc số.** Ghi vào `log.md` ngay sau đăng; điền scoreboard ở các mốc 12/24/72 giờ; cuối ngày chạy test đã định, viết bài học, gửi báo cáo 3 dòng.

## Bộ script kèm theo (trong `scripts/`, đã rà soát tĩnh 2026-11-20)

| Script | Việc | Chế độ |
|---|---|---|
| `moments.py` | Chấm khoảnh khắc hay trong video dài/stream | A |
| `cut.py` | Cắt clip dọc 1080×1920, caption từng từ, hook, −14 LUFS | A, B |
| `facecam.py` | Tự tìm webcam, dựng bố cục mặt-trên/nội dung-dưới | A |
| `live.py` | Ghi stream trực tiếp + chat, cắt khi chat bùng nổ | A |
| `streams.py`, `trends.py`, `twitch.py` | Tìm stream/video đang nóng (YouTube, Twitch, Kick) | A |
| `check.py` | Kiểm thông số clip + đối chiếu luật campaign | A, B |
| `payouts.py` | Sổ tiền campaign theo bài đăng | A |
| `translate.py` | Dịch caption/hook sang ngôn ngữ khác | A |
| `questions.py` | Gom câu hỏi lặp lại (Reddit, bình luận) thành ý tưởng bài | A, B |
| `secrets_map.py` | Mẫu cơ sở dữ liệu kiến thức evergreen trích từ clip (có timestamp + credit) | A |
| `common.py` | Thư viện chung cho các script trên | — |

**Tiền đề khi chạy thật lần đầu** (chưa cài sẵn, và skill này không tự cài): ffmpeg đã có trên máy. Các gói Python trong `requirements.txt` (faster-whisper, yt-dlp, opencv-headless, edge-tts, deep-translator...) cần được cài bằng pip một lần — việc cài đặt làm công khai tại thời điểm có việc thật, không dùng skill `setup` của upstream (skill đó chứa lệnh cài hệ thống, đã bị loại khi thích nghi). Hai hành vi cần biết trước: `facecam.py` lần đầu chạy sẽ tải model nhận diện mặt YuNet từ repo chính thức của OpenCV về thư mục cache của máy; `twitch.py` đọc dữ liệu công khai của Twitch bằng Client-Id web công khai (cùng hằng số yt-dlp dùng), không cần tài khoản.

## Mô-đun sự kiện (dùng cho cả hai chế độ)

Khi có một đỉnh chú ý đã biết trước ngày (mở bán sản phẩm/game, đợt khuyến mãi lớn của sàn như 9.9/11.11, ra mắt bộ sưu tập): chuẩn bị *trước* ngày — watchlist riêng cho sự kiện, mẫu hook/caption làm sẵn, các bài hướng dẫn viết trước từ dữ kiện chính thức, chừa trống hàng đợi quanh giờ mở màn. Trong cửa sổ sự kiện: ưu tiên tốc độ, đăng theo nhịp dày hơn thường lệ, biến mọi câu hỏi lặp lại của khán giả thành bài trả lời trong ngày. Sau sự kiện: quay về nhịp thường và tổng kết vòng học riêng cho sự kiện. Lưu ý rút ra từ vụ GTA 6 (2026-11-20): chuẩn bị chỉ có giá trị khi làm trước ngày — kiểm tra ngày sự kiện bằng phép trừ ngày tháng thật trước khi lên kế hoạch, không suy từ ấn tượng.

## Điều cấm tuyệt đối

- Đăng nội dung chưa qua cổng quyền của chế độ tương ứng; dùng credit thay cho phép.
- Bịa số liệu campaign, số view, số tiền; hứa thu nhập với bất kỳ ai.
- Nội dung rò rỉ (leak), lậu, tin giả, giả danh chủ nội dung gốc hoặc hãng.
- Đăng lại video của người bán khác (chế độ B); kỹ thuật giấu nguồn để qua mặt sàn.
- Tự ý chi tiền, nâng gói, kết nối tài khoản, hoặc thay tên/mô tả trang khi chưa được duyệt.
- Để lộ thông tin đăng nhập trong file dự án hoặc chat.

## Điểm agent hay đoán sai

- Coi ghi credit là đã có phép — credit không thay giấy phép: chế độ A phải có campaign hoặc phép viết tay, chế độ B phải có thư ủy quyền (LOA) khi dùng footage của nhà cung cấp.
- Trộn luật hai chế độ — ví dụ áp logic campaign cho video của shop, hoặc lấy footage của người khác cho shop vì "chế độ A được cắt của người khác".
- Tự đăng video lên Shopee bằng công cụ tự động — sàn cấm và phạt; ở Shopee con người phải đăng tay.
- Bịa số rate/ngân sách của campaign khi không đọc được từ sàn — không thấy thì ghi unknown.
- Chạy skill setup của upstream hoặc tự cài gói hệ thống — phần đó đã bị loại khi thích nghi; cài đặt chỉ làm công khai khi có việc thật.

## Nguồn gốc

Thích nghi từ plugin gtavi-claudecode của Bodila51 (MIT, `LICENSE-upstream.txt` kèm theo) sau quy trình scan + sandbox 3 cổng ngày 2026-11-20; phần luật gác cổng lấy từ báo cáo nghiên cứu có nguồn cùng ngày. Đã bỏ: skill setup (lệnh cài hệ thống), manifest plugin Claude Code, và nội dung đặc thù GTA 6 (cheat codes, dữ liệu secrets của game) — khung cơ sở dữ liệu evergreen của secrets-map được giữ dạng mẫu trong `secrets_map.py`. Phân tích đầy đủ: `được lưu kèm trong thư viện cá nhân và `được lưu kèm trong thư viện cá nhân
