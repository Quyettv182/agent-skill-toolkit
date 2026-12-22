---
name: "ai-video-director"
description: "Đạo diễn và sản xuất video bằng generator AI bên ngoài (mô hình sinh video như Veo qua Google Flow, Seedance, Kling, Runway, Pika): khung quy trình theo phase có cổng duyệt (phase-gate) từ ý tưởng, kịch bản tới storyboard và Creative Package, nghề viết prompt cho generator (prompt craft: ngữ pháp shot-brief 8 ô, prompt dạng JSON, negative prompt, image-to-video I2V, xử lý failure modes), ngôn ngữ camera và ánh sáng điện ảnh (cinematic direction: cỡ cảnh, góc máy, chuyển động máy, style lens), viết story và shot list, giữ nhất quán nhân vật qua nhiều cảnh (character consistency, asset registry, reference sheet), kỷ luật thoại và âm thanh, model adapters dịch prompt theo từng model, đầu sinh Flow/Veo, và QA kiểm chứng bằng frame sau khi sinh (frame verification, failure taxonomy). Dùng bất cứ khi nào cần lên kế hoạch, viết prompt, phân cảnh hay đạo diễn một video sẽ sinh bằng Veo, Flow, Seedance, Kling, Runway, Pika hay generator video AI tương tự; không dùng để render phim bằng code (việc của..."
---
# Đạo diễn video AI — lớp prompt/đạo diễn cho generator video bên ngoài

> **Credits:** LuoJiangYong/muse-video-skill (MIT) + svenkatreddy/universal-video-skills (MIT, ghi công "Smarty") + masonmosen/muse-video-prompt-skill (MIT) — gộp 3 upstream, tên nhà tự đặt theo quyết định C1

> Ghi công đầy đủ (gồm lớp craft của universal và dòng AGPLv3 chỉ lấy
> khái niệm) ở file `NOTICE.md` cạnh bên; văn bản MIT của 3 upstream ở
> 3 file `LICENSE-*.txt` cạnh bên.

## Định vị

Skill này là **lớp đạo diễn và viết prompt cho generator video AI bên
ngoài** — generator là mô hình sinh video từ chữ/ảnh như Veo (qua
Google Flow), Seedance, Kling, Runway, Pika. Đầu ra của skill là gói
sản xuất: ý tưởng đã chốt, kịch bản, storyboard (bảng phân cảnh vẽ/
mô tả từng cảnh), prompt cho từng cảnh, lệnh biên dịch cho model đích
kèm ước tính chi phí, và vòng kiểm chứng sau khi sinh. Skill **không
tự sinh video** và không tự chạy lệnh sinh — việc thực thi qua đầu
sinh nào xem chương `references/dau-sinh-flow-veo.md` và luật cổng
tiền ở dưới.

Ranh giới với skill nhà khác, không được lẫn:

- **Không render phim bằng code** — đó là việc của
  `code-filmmaking` (phim vẽ bằng Canvas/WebGL, TTS, render từng
  frame). Skill này chỉ làm việc khi đầu ra sẽ do một generator AI
  bên ngoài sinh.
- **Không hậu kỳ cắt/ghép** — cắt, ghép, phụ đề cứng, loudness, xuất
  bản đa nền tảng là việc của `ffmpeg-skill`. Skill này dừng ở prompt,
  gói sản xuất và kiểm chứng nội dung frame.
- **Không viết kịch bản truyện thuần** — cốt truyện, cấu trúc hồi,
  lời thoại như hành động là việc của `screenwriting`; skill này
  nhận kịch bản đó và đi tiếp từ phân cảnh sang prompt.
- **Quảng cáo sản phẩm dọc 9:16** theo pipeline riêng (hero lock,
  cổng nháp rẻ) là việc của `ad-video-automation`; video trông như
  tự quay bằng điện thoại là việc của `phone-shot-video`. Skill này
  là khung tổng quát cho mọi dự án video sinh còn lại.

## Quan hệ với schema 9 trường của `video-ui-design`

`video-ui-design` đã có **scene-spec 9 trường** (schema — khuôn
trường dữ liệu cố định cho mỗi cảnh: nhân vật, hành động, bối cảnh,
góc máy, chuyển động camera, ánh sáng, chất liệu hình ảnh, phong
cách cinematic, âm thanh) kèm **consistency lock** (khoá nhất quán:
một khối mô tả nhân vật/sản phẩm dùng chung cấp dự án, mọi cảnh tham
chiếu về đó; sửa khoá là thay đổi toàn cục và vô hiệu hoá các cảnh
đã sinh). Đó là **khung bắt buộc**: mọi cảnh trong dự án đi qua
skill này đều phải điền đủ 9 trường và tham chiếu khoá nhất quán.

Skill này là **lớp nghề điền vào khung đó**: schema bảo đảm không
cảnh nào thiếu chiều thông tin, nhưng không dạy viết gì trong trường
"chuyển động camera" để model hiểu đúng, không dạy giữ mặt nhân vật
qua 8 cảnh, không dạy kiểm chứng frame sinh ra. Những nghề đó nằm ở
các chương references dưới đây. Hai lỗi ngược nhau đều cấm: coi
schema 9 trường là đã đủ prompt craft (nó chỉ là cái form), và thay
schema bằng văn phong prompt tự do của upstream (mất hợp đồng dữ
liệu mà app và quy trình nhà đang dựa vào).

## Khi nào dùng

- Người dùng muốn **lên kế hoạch một video sẽ sinh bằng AI**: ý
  tưởng, kịch bản, phân cảnh, art direction (chỉ đạo mỹ thuật) cho
  một quảng cáo, phim ngắn, video sản phẩm, sci-fi, logo animation…
- Cần **viết hoặc sửa prompt** cho Veo/Flow, Seedance, Kling,
  Runway, Pika: prompt từng cảnh, prompt dạng JSON, negative prompt
  (phần prompt liệt kê những gì model không được làm), image-to-video
  (I2V — sinh video từ một ảnh neo có sẵn).
- Cần **giữ nhất quán nhân vật/sản phẩm** qua nhiều cảnh, hoặc video
  sinh ra đang trôi mặt, trôi trang phục, sai số lượng vật thể.
- Cần **kiểm chứng video đã sinh**: trích frame đối chiếu với prompt
  và danh tính nhân vật trước khi nhận là đạt.
- Người dùng đưa **video tham chiếu** và muốn mổ nó thành bảng phân
  cảnh để học kỹ thuật rồi làm video của mình.

Không dùng khi: video sẽ render bằng code; việc chỉ là cắt/ghép file
có sẵn; hoặc người dùng chỉ cần một ảnh tĩnh.

## Cây định tuyến việc

```
Việc video liên quan tới generator AI bên ngoài
        │
        ├─ Chỉ cắt/ghép/xuất file có sẵn → ffmpeg-skill, dừng ở đây
        ├─ Render bằng code (Canvas/WebGL/TTS) → code-filmmaking
        ├─ Quảng cáo sản phẩm dọc 9:16 → ad-video-automation
        ├─ Phong cách tự quay điện thoại → phone-shot-video
        │
        └─ Lên kế hoạch / viết prompt / sinh bằng generator ngoài → skill này
                │
                ├─ Có video tham chiếu? → Phase 1 mổ video thành
                │   bảng phân cảnh, người dùng hiệu chỉnh, rút
                │   tóm tắt kỹ thuật ghi vào Project State
                ├─ Loại cảnh (scene type) mặc định của khung gốc:
                │   studio-ad (quảng cáo studio/TVC), logo-animation,
                │   product-demo (giới thiệu sản phẩm), sci-fi,
                │   custom (không khớp → quy trình chung)
                ├─ Đơn giản (1–2 cảnh, không nhân vật, cần nhanh)
                │   → fast-track: gộp Phase 2+3+4 thành một bản
                │   nháp duy nhất, bỏ vòng duyệt nhiều lượt
                └─ Nhiều cảnh / có nhân vật / cần lên kế hoạch sâu
                    → pipeline đầy đủ 8 phase (mục dưới)
```

Mỗi dự án có một **Project State** — hồ sơ trạng thái duy nhất của
dự án (xem `references/khung-quy-trinh.md`): mọi phase đọc và ghi
vào đó, không giữ quyết định trong trí nhớ hội thoại. Project State
có **schema JSON làm hợp đồng dữ liệu** tại
`assets/schemas/project-state.json` (chép nguyên văn từ upstream
MIT, đợt 3): agent điền và tự kiểm Project State theo schema đó.
Nhưng **chưa có mã kiểm cổng (validator) nào được kích hoạt**
(quyết định C2 giữ nguyên): kỷ luật cổng vẫn bằng văn bản + agent
tự kiểm theo schema; đừng hứa với người dùng là có kiểm tự động
bằng mã.

## Pipeline theo phase và 2 cổng xác nhận

Pipeline đầy đủ (chi tiết điều kiện qua cổng từng phase ở
`references/khung-quy-trinh.md`):

1. **Phase 1 — Nhu cầu và định hướng** (vai Director): tỉ lệ khung,
   nền tảng đích, thời lượng ước tính, loại cảnh, ràng buộc; có
   video tham chiếu thì mổ ở phase này.
2. **Phase 2 — Nội dung** (Writer + Director): logline (câu tóm tắt
   một dòng), cấu trúc, dàn cảnh.
3. **Phase 3 — Phát triển hình ảnh** (Art Director + Director):
   palette (bảng màu), mood (không khí), nhân vật, bố cục cảnh;
   nhãn cảm xúc phải ánh xạ sang nguyên nhân hình ảnh cụ thể
   (visual_cause), không để cảm xúc trôi nổi thành tính từ.
   Phase 3.5 (có điều kiện): định kiểu bằng moodboard (bảng ảnh
   định hướng phong cách) và ảnh khái niệm nhân vật, người dùng
   xem và chốt hướng trước khi khoá.
4. **Phase 4 — Kịch bản quay** (Writer → DP → Director duyệt): lời
   thoại, ngôn ngữ ống kính, hành động, thời lượng từng cảnh.
5. **Phase 5 — Hướng âm thanh** (Sound Designer): phong cách nhạc,
   hiệu ứng, giọng kể.
6. **Phase 6 — Storyboard**: lưới phân cảnh; mọi ảnh tham chiếu
   đăng ký vào `file_registry` ở cấp Project State và được tham
   chiếu bằng tên logic, không mô tả lại bằng chữ (xem nguyên tắc
   ở `references/prompt-craft.md`).
7. **Phase 7 — Lắp gói và tinh chỉnh** (Director): lắp thành
   Creative Package (gói sáng tạo: kịch bản + storyboard + mỹ
   thuật + prompt) và trình người dùng qua bản xem trước
   storyboard. **Đây là cổng xác nhận thứ nhất và là cổng khoá
   gói duy nhất**: người dùng chọn một trong các phương án trình
   ra (kèm phương án mặc định), xác nhận xong mới coi gói là khoá.
8. **Phase 7.5 — Biên dịch model** (Model Compiler): chọn model
   đích, biên dịch Creative Package thành prompt theo model +
   lệnh gọi kèm **ước tính chi phí**, xuất bản xem trước biên
   dịch. **Đây là cổng xác nhận thứ hai**: người dùng xác nhận
   bản biên dịch thì lệnh mới được coi là sẵn sàng — và "sẵn
   sàng" vẫn chưa phải "được chạy", xem luật cổng tiền dưới đây.
9. **Phase 8 — Chỉ đường hạ nguồn** (để dành): bảng chọn công cụ
   và ước tính phí cho khâu sinh thật; phase này chỉ chỉ đường,
   không thực thi.

Kỷ luật vòng duyệt trong từng phase: vai thực thi làm → Director
soát → đạt thì qua phase; sửa tối đa 2 vòng trong một phase; bị
bác thì làm lại phase đó từ đầu thay vì vá tiếp. File vai trò nạp
theo nhu cầu, không nạp hết một lúc.

## LUẬT CỨNG — cổng tiền hai lớp

Đây là luật cứng của skill, không mềm hoá trong bất kỳ dự án nào:

- Agent **chỉ biên dịch và trình**: trình prompt/lệnh đã biên dịch
  kèm ước tính chi phí để người dùng nhìn thấy trước. Biên dịch
  không tốn tiền; thực thi mới tốn.
- **Thực thi bất kỳ lệnh hạ nguồn tốn phí nào** (gọi Seedance/
  Seedream qua arkcli của Volcano Engine, Kling, Runway, Pika,
  FAL.ai, hay bất kỳ API sinh video/ảnh trả phí theo lượt nào)
  **phải được người dùng xác nhận tại chính lượt đó**. Xác nhận ở
  Phase 7 (khoá gói) hay Phase 7.5 (chốt bản biên dịch) **không**
  suy ra thành quyền chạy lệnh: hai cổng đó chốt nội dung, còn
  quyền tiêu tiền là một quyết định riêng, tại lượt chạy.
- Khi chất lượng gói được đánh dấu **INSUFFICIENT** (không đủ điều
  kiện sinh: thiếu ảnh neo, prompt chưa đạt, dữ kiện mâu thuẫn),
  **dừng và chờ xác nhận**, không tự hạ chuẩn để chạy cho xong.
  Hai mức còn lại: GOOD (đạt, sẵn sàng trình) và DEGRADED (sinh
  được nhưng có phần phải dựng template tạm vì model chưa thích
  nghi — phải nói rõ phần nào tạm).
- Các lệnh cài đặt công cụ hạ nguồn xuất hiện trong tài liệu gốc
  (`npm i -g …@latest`, `pip install …`) **không bao giờ** được
  kế thừa thành bước tự chạy của skill này. Cài công cụ là việc
  riêng, qua cổng scan của nhà nếu là công cụ mới.

## LUẬT CỨNG — bản quyền ảnh là điều kiện chặn

Khi chọn ảnh nguồn/ảnh tham chiếu đưa vào model (ảnh neo cho I2V,
ảnh nhân vật, ảnh bối cảnh có sẵn), **giấy phép của ảnh là điều
kiện chặn, không phải dữ kiện ghi kèm**: chỉ lấy ảnh có giấy phép
cho phép dùng (public domain, CC phù hợp, giấy phép của chính kho
ảnh đó, hoặc ảnh của chính người dùng/dự án); ảnh không rõ giấy
phép thì không dùng và rơi xuống bậc "nhờ người dùng cung cấp".

Đây là điểm nhà **cố ý khác upstream**: muse-video-skill từng ra
phán quyết nội bộ (2026-09-28, trong `free-image-sources.md` của
nó) rằng bản quyền *không* dùng làm điều kiện lọc ảnh. Nhà đảo
ngược phán quyết đó. Cơ chế kỹ thuật của upstream vẫn giữ: thứ tự
nguồn Wikimedia Commons → Unsplash/Pexels/Pixabay → người dùng bổ
sung; tải ảnh về local; đăng ký vào `file_registry` kèm credit và
URL gốc; trường giấy phép trong bản đăng ký là trường **bắt buộc
và có quyền chặn**, không chỉ để ghi chép. Chi tiết cơ chế đăng ký
ở `references/prompt-craft.md`.

## Mục lục chương (references)

Đọc chương theo việc, không đọc hết một lúc:

| Việc | Chương |
|---|---|
| Khung pipeline, điều kiện qua từng phase, trường cốt lõi của Project State | `references/khung-quy-trinh.md` |
| Triết lý vận hành, luật kiểm chứng, cơ chế tích lũy case | `references/triet-ly-van-hanh.md` |
| Ngữ pháp prompt, prompt JSON, negative prompt, I2V, ảnh tham chiếu thắng chữ | `references/prompt-craft.md` |
| Ngôn ngữ camera, ánh sáng và màu, style lens | `references/ngon-ngu-camera.md` |
| Story, beat, shot list, storyboard, cổng chất lượng tiền kỳ | `references/story-va-shot-list.md` |
| Giữ nhất quán nhân vật: asset registry, reference sheet, ma trận chiến lược | `references/nhat-quan-nhan-vat.md` |
| Thoại, voiceover, phụ đề, mix cho video sinh | `references/thoai-va-am-thanh.md` |
| QA sau sinh: checklist, bằng chứng frame, phân loại lỗi, kiểm liên tục | `references/qa-kiem-chung-frame.md` |
| Dịch prompt theo từng model (Veo, Kling, Runway, Pika, Luma, Hailuo, Sora…) | `references/model-adapters.md` |
| Đầu sinh Flow/Veo bằng phiên đăng nhập của chính người dùng | `references/dau-sinh-flow-veo.md` |

Các chương bổ trợ nhau theo một nguyên tắc nạp: SKILL.md này chỉ
làm trung tâm định tuyến mỏng; chi tiết nghề nằm ở references;
việc cơ học (trích frame, ghép nối, kiểm định dạng) trỏ về
`ffmpeg-skill`, không chép lại vào đây.

## Chương và tài sản đợt 3 (đã bổ sung)

Đợt 3 bổ sung 3 chương references và toàn bộ hợp đồng dữ liệu:

| Việc | Chương / tài sản |
|---|---|
| Tiền kỳ sâu theo vai trò và thể loại (writer, director, art director, DP, sound designer, VFX; pipeline đầy đủ/fast-track; scene template studio-ad, logo-animation, product-demo, sci-fi) | `references/tien-ky-sau.md` |
| Biên dịch Creative Package thành prompt/lệnh cho model đích (model compiler — Seedance 2.0 là model upstream đã thích nghi thật; model khác ở nhánh DEGRADED) | `references/model-compiler.md` |
| Routing công cụ hạ nguồn: chọn đầu sinh/routing ảnh/routing âm thanh, kiến thức vận hành Volcano/arkcli | `references/routing-cong-cu.md` |
| Hợp đồng dữ liệu của Project State — schema JSON (chép nguyên văn từ upstream MIT) | `assets/schemas/project-state.json` |
| Template chữ để lắp gói: creative pack, script, storyboard | `assets/templates/creative-pack.md`, `assets/templates/script.md`, `assets/templates/storyboard.md` |
| Template xuất bản HTML (bản xem trước biên dịch, kịch bản văn học, storyboard) — đã khử font/ảnh ngoài, dùng font hệ thống | `assets/templates/export/` |
| Ví dụ Creative Package hoàn chỉnh của upstream (giữ nguyên tiếng Trung, chỉ làm mẫu cấu trúc) | `examples/sci-fi-short/` |

Cả 3 chương đợt 3 vẫn nằm dưới **luật cổng tiền hai lớp** ở trên:
compiler/routing chỉ biên dịch và trình lệnh kèm ước tính chi phí,
không tự thực thi. Và ranh giới C2 giữ nguyên sau đợt 3: schema
JSON đã có làm hợp đồng dữ liệu, nhưng **mã kiểm cổng
(validate_state) và prompt assembler vẫn chưa kích hoạt** — muốn
chạy mã phải có lượt thử cô lập được duyệt riêng (quyết định
C2/C4).

## Điểm agent hay đoán sai

- **Tự chạy lệnh tốn phí vì "gói đã được duyệt"** — duyệt Phase 7
  và 7.5 là duyệt nội dung, không phải quyền tiêu tiền. Mọi lệnh
  hạ nguồn tốn phí cần xác nhận tại chính lượt chạy; thiếu xác
  nhận thì chỉ trình lệnh + ước tính chi phí rồi dừng.
- **Coi schema 9 trường của `video-ui-design` là đã đủ prompt
  craft** — schema là cái form bảo đảm không thiếu trường; nghề
  điền từng trường nằm ở `references/prompt-craft.md` và
  `references/ngon-ngu-camera.md`. Ngược lại cũng sai: bỏ schema
  để viết prompt tự do theo upstream là phá hợp đồng dữ liệu nhà.
- **Cộng dồn cả 3 upstream thành một mớ "toàn tập"** — prompt
  craft, character và assembly từng có tới 2–3 bản trong lô; bản
  lọc đã phân xử từng việc (mục 2 của hồ sơ). Khi làm, theo bảng
  phân xử đó: assembly/ffmpeg thuộc `ffmpeg-skill`, không lấy bản
  của lô; character lấy bản universal làm chính.
- **Tin chữ "đa mô hình" của muse-video-skill theo nghĩa đã biên
  dịch sẵn cho Kling/Runway/Pika/FAL** — thật ra chỉ Seedance 2.0
  là thích nghi thật; các model còn lại là khung + nhánh DEGRADED
  (đọc docs chính thức, dựng template tạm, đánh dấu rõ). Nói đúng
  mức này với người dùng.
- **Mang phán quyết bản quyền ảnh của upstream vào theo quán tính
  "giữ nguyên gốc"** — điểm này nhà cố ý đảo ngược: giấy phép là
  điều kiện chặn khi chọn ảnh, xem luật cứng ở trên.
- **Mô tả lại ảnh tham chiếu bằng đoạn văn dài trong prompt** —
  ảnh là dữ liệu, prompt chỉ viết phần ảnh không có (bố cục, sắc
  độ, vận động máy, không khí) và tham chiếu ảnh bằng tên logic
  trong `file_registry`. Viết lại bằng chữ là tự hạ độ chính xác.
- **Hứa Project State có kiểm máy chạy được** — schema JSON đã có
  tại `assets/schemas/project-state.json` làm hợp đồng dữ liệu để
  agent tự kiểm khi điền, nhưng chưa có mã kiểm cổng nào được
  kích hoạt; kỷ luật cổng vẫn do agent tự tuân theo văn bản.
- **Nhận việc render bằng code hoặc hậu kỳ vào skill này** — hai
  việc đó có skill nhà riêng (`code-filmmaking`,
  `ffmpeg-skill`); nhận vào đây là tạo nguồn sự thật thứ hai.
- **Nói "không sao" về một video chưa trích frame xem** — luật
  kiểm chứng ở `references/triet-ly-van-hanh.md`: chưa xem frame
  thì không kết luận; phần agent không nghe/không thấy được (âm
  thanh, khẩu hình, chuyển động mượt) phải liệt kê thành mục chờ
  người dùng kiểm cuối, không bịa chi tiết chưa kiểm.
