---
name: "video-ui-design"
description: "Thiết kế giao diện cho ứng dụng tạo video bằng AI (gen video): màn hình nhập prompt và chọn phong cách, hàng đợi job tạo video, tiến độ render theo thời gian thực, xem trước và so sánh kết quả, timeline/storyboard, thư viện video đã tạo, đồng hồ credit và chi phí. Dựa trên các mẫu giao diện sản phẩm AI của AffectUI (46 item free MIT, phần Pro chỉ làm tài liệu tham chiếu), component hoạt hình của Rare UI và beUI cho bề mặt landing, và ExpoKit nếu app làm bằng Expo/React Native. Dùng khi người dùng muốn dựng hoặc thiết kế UI cho app tạo video AI, dashboard theo dõi job/agent, hoặc trang giới thiệu cho sản phẩm video AI. Không dùng cho website scrapbook (thuộc skill scrapbook-web-design), việc sản xuất phim bằng code (thuộc skill code-filmmaking) hay cắt ghép file video (thuộc skill ffmpeg-skill)."
---
# Làm giao diện app gen video AI

> **Credits:** Chắt lọc từ phân tích 7 thư viện UI (AffectUI — chỉ phần free MIT; Rare UI, beUI, ExpoKit làm tham chiếu thiết kế) · Tạo 2026-11-09, bổ sung đặc tả scene 2026-11-16

_Chắt lọc và thích nghi cho Muse từ ba nguồn đã kiểm chứng ngày 2026-11-09 (bản phân tích: `được lưu kèm trong thư viện cá nhân): **AffectUI** (flohoeller/affectui — thư viện React chuyên cho sản phẩm AI; 46/171 item free MIT trong repo, phần còn lại thuộc gói Pro trả phí một lần từ $249), **Rare UI** (28+ component hoạt hình, cài qua shadcn CLI/MCP) và **beUI** (156 component React free MIT + tầng Pro), cộng **ExpoKit** (React Native cho Expo, lõi MIT) cho trường hợp làm app mobile. Skill này chắt lọc **mẫu giao diện và kỷ luật thiết kế**, không chép source trả phí._

## Khi nào dùng

- Dựng giao diện cho **app tạo video bằng AI**: nơi người dùng nhập ý tưởng/prompt, chọn phong cách, chờ máy tạo, xem và tải kết quả.
- Dashboard theo dõi job tạo video hoặc agent chạy nền: hàng đợi, tiến độ, chi phí, điểm cần người duyệt.
- Landing page giới thiệu cho sản phẩm video AI đó.
- Biến thể mobile bằng Expo/React Native của cùng sản phẩm.

## Kiến trúc màn hình của một app gen video

Đây là khung chuẩn rút từ các mẫu của AffectUI, đổi ngữ cảnh từ "agent" sang "job tạo video" — vì với người dùng, một job gen video chính là một agent đang làm việc:

1. **Studio (màn hình chính):** ô nhập prompt/ý tưởng, bộ chọn phong cách (nếu engine là làm phim bằng code thì danh sách phong cách lấy từ skill `code-filmmaking`), chọn tỉ lệ khung hình, thời lượng, số lượng biến thể. Một nút tạo duy nhất được nhấn mạnh — các tuỳ chọn còn lại lặng hơn.
2. **Hàng đợi và tiến độ:** mỗi job một hàng/thẻ có trạng thái (đang chờ, đang dựng cảnh, đang render, đang ghép tiếng, xong, lỗi), thanh tiến độ sống, thời gian đã chạy, nút **Huỷ** và **Thử lại**. Mẫu tham chiếu: Agent Queue, Progress Tracker của AffectUI. Người dùng phải luôn trả lời được ba câu: máy đang làm gì, đến đâu rồi, bao giờ xong (ước lượng thì ghi rõ là ước lượng).
3. **Điểm duyệt của người (human-in-the-loop):** các bước tốn kém hoặc khó đảo ngược (chốt kịch bản, chốt phong cách, chi credit lớn) dừng lại chờ duyệt theo mẫu Agent Inbox/Plan: hiện rõ việc cần duyệt, nút Approve / Reject / Retry, và xem trước nội dung trước khi bấm. Không để app tự chạy một mạch qua các điểm này.
4. **Xem trước và so sánh:** trình phát video nhúng, xem cạnh nhau các biến thể của cùng một prompt, chọn bản thắng. Lỗi, bản nháp và bản chốt phải phân biệt được bằng nhãn trạng thái.
5. **Timeline / storyboard:** các cảnh theo hàng ngang, mỗi cảnh có thumbnail, thời lượng, trạng thái riêng; cảnh lỗi sửa và render lại được độc lập thay vì làm lại cả phim. Khi cần nhìn sâu một job: mẫu Trace Waterfall — mỗi bước (gọi model, render, TTS, ghép) một thanh thời gian kèm chi phí, bước chậm nhất được đánh dấu. Khi project có file narration, timeline tự gợi ý **cut marker** tại các khoảng lặng trong file tiếng và người dùng kéo chỉnh được từng marker trước khi chốt ranh giới scene; marker là gợi ý, không tự cắt và không tự generate lại scene (đặc tả đầy đủ: PT-3 trong phụ lục prompt-template, xem mục phụ lục bên dưới).
6. **Thư viện kết quả:** lưới thumbnail các video đã tạo, lọc theo dự án/trạng thái, mở lại được mọi job cũ kèm prompt và thông số đã dùng (tái tạo được một kết quả cũ là tính năng, không phải may mắn).
7. **Đồng hồ credit/chi phí:** tổng chi phí phiên/dự án luôn nhìn thấy được; mỗi job có chi phí của nó; cảnh báo trước khi một thao tác vượt ngưỡng người dùng đặt. Minh bạch chi phí là một mẫu hình AffectUI làm rất kỹ (hiển thị theo job, theo bước, theo agent) và là thứ app gen video thường thiếu nhất.
8. **Trạng thái rỗng và lỗi:** chưa có video nào, hàng đợi trống, job lỗi vì hết credit, lỗi mạng, nội dung bị từ chối — mỗi trạng thái có câu chữ riêng và một hành động tiếp theo rõ ràng.

## Đặc tả scene: schema prompt và bộ hành động (phụ lục, thêm 2026-11-16)

_Chắt từ bài hướng dẫn tự build app tạo video trong Google Flow (bản phân tích và đối chiếu nguồn chính thức: `được lưu kèm trong thư viện cá nhân); người dùng duyệt ghi vào skill ngày 2026-11-16. Phần này đặc tả cấp scene — đơn vị nhỏ nhất mà người dùng nhìn, sửa và tạo lại — bổ sung cho kiến trúc màn hình ở trên. Pipeline cấp dự án mà đặc tả này phục vụ: Ý tưởng → Kịch bản → Danh sách scene → Prompt từng scene → Generate → Preview → Hoàn thiện._

**Một scene gồm hai lớp dữ liệu:**

- *Metadata:* số thứ tự, **thời lượng** (phải khớp giới hạn clip của engine — Veo 3.1 chỉ có 4/6/8 giây, Omni tối đa 10 giây; engine phim bằng code thì theo khả năng của style), nội dung tóm tắt, hành động chính, mô tả hình ảnh.
- *Prompt generate* — đúng 9 trường, không thiếu trường nào khi gửi cho engine: **nhân vật, hành động, bối cảnh, góc máy, chuyển động camera, ánh sáng, chất liệu hình ảnh, phong cách cinematic, âm thanh.**

**Khoá nhất quán (consistency lock):** nhân vật và sản phẩm được mô tả một lần trong một khối dùng chung của dự án, và prompt của mọi scene *tham chiếu* khối đó thay vì chép lại mô tả. Hai luật bất biến:

- Sửa prompt của một scene không bao giờ tự động đụng vào khoá hay các scene khác — sửa Scene 3 thì chỉ Scene 3 thay đổi.
- Sửa khoá là thay đổi toàn cục: phải cảnh báo rõ và đánh dấu mọi scene đã generate là cần tạo lại, vì tính nhất quán cũ không còn được bảo đảm.

**Bộ hành động trên mỗi scene** (hiển thị ngay trên thẻ scene ở màn hình timeline/storyboard): **Prompt** (xem/sửa) | **Generate** | **Preview** | **Regenerate**. Hành động cấp dự án đi kèm: **Generate All Scenes** và **Reset Project**. Regenerate chỉ chạy lại đúng scene đó và sinh thêm một biến thể mới — không ghi đè bản hiện tại cho tới khi người dùng chốt chọn.

**Trường nhập ở Studio** (bổ sung cho mục 1 ở trên, từ cùng nguồn): thể loại video, phong cách hình ảnh, thời lượng, tỉ lệ khung hình, số scene, ngôn ngữ. Đây là các trường tuỳ chọn có sẵn giá trị mặc định, không bắt người dùng điền hết mới tạo được.

## Phụ lục prompt-template (thêm 2026-11-18)

_Từ bản đối chiếu prompt mẫu của bài người que Phần 2 (không-code) với spec hybrid-video (`được lưu kèm trong thư viện cá nhân); người dùng duyệt ghi vào spec ngày 2026-11-18. Bản đầy đủ, dùng được ngay: `được lưu kèm trong thư viện cá nhân Phụ lục là tầng template đặt trên spec — không sửa `contracts.py`, không thay schema 9 trường và khoá nhất quán ở trên._

- **PT-1 — Script template:** luật kể chuyện cho kịch bản What If (hook ở 3 giây đầu, câu ngắn, leo thang bất ngờ, twist cuối, nhân vật không thoại/không lip-sync) gắn vào khung `Brief → ContentSection`: đầu vào có audience/objective/key_points đã kiểm chứng, đầu ra JSON từng scene (narration_text, visual_intent, estimated_duration_sec, action, fact_source), ngân sách cứng ≤18 từ/scene (Anh) / ≤25 từ (Việt) để vừa 1 clip 8 giây, khẳng định thực tế ngoài key_points phải gắn nhãn [NEEDS FACT CHECK] và bị chặn ở Gate 0; original_contribution do người chốt, model chỉ đề cử.
- **PT-2 — Character seed:** một bản ghi consistency lock điền sẵn hoàn chỉnh (người que 3D trắng, hoodie đỏ, giày đen — kèm must_keep và reference_prompt tạo ảnh anchor) làm mẫu cho `CharacterSpec`/`CharacterLock` của profile AI; scene tham chiếu lock, không chép lại mô tả; `dialog: null` cố định. Profile code dịch cùng seed sang `props` của SceneSpec.
- **PT-3 — Silence-cut:** gợi ý cut marker từ khoảng lặng của file narration trên timeline (dòng đặc tả đã ghi vào mục 5 ở trên; ngưỡng, ánh xạ ranh giới câu và tiêu chí nghiệm thu nằm ở bản phụ lục đầy đủ). Bổ trợ cho ASR QA ở Gate 2, không thay thế nó.

## Nguồn component theo bề mặt

- **Trong app (React):** các item free MIT của AffectUI qua shadcn CLI (`npx shadcn@4.23.0 add https://www.affectui.com/r/<item>.json`; CLI đã ghim bản 4.23.0 kiểm chứng trên npm ngày 2026-11-23 theo vòng quét security-scan — không dùng `@latest`) — mỗi item một file `.tsx` tự chứa style, không cần Tailwind hay thư viện animation, có sẵn dark mode, tôn trọng `prefers-reduced-motion`. AffectUI cũng có MCP server cho agent; nếu kết nối MCP của nó vào môi trường làm việc thì phải được người dùng đồng ý như mọi kết nối khác.
- **Landing / marketing:** Rare UI và beUI (free MIT) cho component hoạt hình điểm nhấn — hero, showcase kết quả, bảng giá. Đừng mang chuyển động của landing vào trong app: trong app, chuyển động phải "calm" (mượt, ít, có mục đích) theo đúng kỷ luật của AffectUI.
- **Mobile (chỉ khi chọn Expo/React Native):** ExpoKit — 73 component, 12 màn hình có sẵn (sign in, checkout, settings), 44 chart, CLI chép source, lõi MIT. Chỉ áp dụng khi sản phẩm thật sự làm bằng Expo; các app hiện có của người dùng (Compose, egui) không dùng được thư viện này.

## Ranh giới giấy phép — bắt buộc

- Chỉ dùng các item **free MIT** của AffectUI/beUI/ExpoKit từ repo/registry công khai của chúng.
- Các item **Pro** (AffectUI từ $249; beUI Pro; ExpoKit Pro) là **tài liệu tham chiếu thiết kế**: được phép học mẫu hình (bố cục, luồng, cách hiển thị) và tự hiện thực lại bằng code của mình; **không chép source Pro, không mua** khi chưa có đồng ý riêng của người dùng cho khoản mua đó.
- Rare UI: site công bố free/open-source nhưng chưa đối chiếu được file LICENSE trong repo chính thức — trước khi dùng cho sản phẩm thương mại, kiểm tra lại license tại nguồn.

## Quan hệ với các skill khác

- `code-filmmaking` là **engine và phong cách** (máy tạo video); skill này là **vỏ giao diện** bọc quanh engine đó. Đừng trộn hai việc trong một deliverable.
- `ffmpeg-skill` lo xử lý file ở tầng dưới (ghép, kiểm, chuyển mã) — không phải giao diện.
- `color-design` quyết palette và token màu cho app; app gen video mặc định nên có dark mode (người dùng xem video trong môi trường tối tốt hơn), và cặp sáng/tối vẫn phải đủ cả hai.
- Nếu app là một Space/mockup của Muse: không cài thư viện, chỉ áp dụng kiến trúc màn hình và các mẫu hình ở trên bằng component của artifact.

## Kiểm trước khi giao

- Ba câu hỏi của người dùng luôn trả lời được ở mọi màn hình: máy đang làm gì, job của tôi đến đâu, tốn bao nhiêu rồi.
- Mọi thao tác tốn credit đều có xác nhận hoặc ngưỡng cảnh báo; không có đường nào chi tiền mà người dùng không nhìn thấy trước.
- Job lỗi thử lại được từ đúng bước lỗi; huỷ job đang chạy có hiệu lực thật ở tầng engine, không chỉ đổi nhãn giao diện.
- Giao diện chạy được khi hàng đợi có 0, 1 và rất nhiều job; tên file/prompt dài không phá bố cục.
- Ghi lại trong project: item free nào đã lấy từ nguồn nào, ngày lấy, phiên bản — và danh sách mẫu Pro chỉ tham chiếu, để không ai vô tình chép nhầm source trả phí vào sản phẩm.

## Điểm agent hay đoán sai

- Sao chép mã nguồn của các phần Pro (AffectUI Pro, beUI Pro) — chúng chỉ là tham chiếu thiết kế; chỉ phần free MIT mới được dùng thật.
- Thiết kế màn hình tạo video mà quên các trạng thái lỗi/rỗng và điểm duyệt của con người (duyệt/từ chối/làm lại) — đó là phần lõi của app gen video, không phải phần phụ.
- Viết prompt cho scene thiếu một trong 9 trường, hoặc mô tả lại nhân vật trong từng scene thay vì tham chiếu khối khoá nhất quán (consistency lock) ở cấp dự án.
