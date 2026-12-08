# Khung quy trình — pipeline theo phase, phase-gate và Project State

> Nguồn: SKILL.md + `metadata/phase_gates.yaml` + `metadata/fields.yaml`
> (rút gọn) của LuoJiangYong/muse-video-skill (MIT), viết lại tiếng Việt.
> Đây là chương khung của skill `ai-video-director`; tổng quan định
> tuyến và 2 luật cứng nằm ở `SKILL.md`.

## 1. Ý tưởng cốt lõi

Một dự án video sinh gồm nhiều quyết định nối nhau: định hướng →
nội dung → hình ảnh → kịch bản quay → âm thanh → storyboard → gói
sáng tạo → biên dịch model. Nếu các quyết định này sống trong trí
nhớ hội thoại, chúng trôi, mâu thuẫn và không soát lại được. Khung
gốc giải quyết bằng ba cơ chế:

1. **Project State** — một hồ sơ trạng thái duy nhất của dự án.
   Mọi vai trò đọc và ghi vào đó; mọi quyết định đã chốt nằm ở đó,
   không nằm trong đầu agent.
2. **Phase-gate** (cổng theo phase — điều kiện phải đạt mới được
   sang bước tiếp): mỗi phase có điều kiện vào rõ ràng gồm các
   section phải đã được Director duyệt và các trường bắt buộc
   không được rỗng. Chưa qua cổng thì không đi tiếp.
3. **Duyệt theo vai**: vai thực thi sản xuất một section, Director
   soát và đánh dấu duyệt (`director_approved`) trong chính section
   đó. Sửa tối đa 2 vòng trong một phase; bị bác thì làm lại phase
   từ đầu thay vì vá tiếp.

Trạng thái triển khai ở nhà (quyết định C2 đã duyệt, cập nhật
đợt 3): Project State là **đặc tả bằng văn bản + kỷ luật cổng do
agent tự tuân**, và từ đợt 3 đã có **schema JSON làm hợp đồng dữ
liệu** tại `assets/schemas/project-state.json` (chép nguyên văn
từ upstream MIT) để agent điền và tự kiểm theo. Vẫn **chưa có mã
kiểm cổng được kích hoạt** (`validate_state.py` của upstream vẫn
cấm chạy trong quarantine) và prompt assembler chưa kích hoạt;
kích hoạt mã cần lượt thử cô lập được duyệt riêng. Khi áp khung
này, agent tự kiểm cổng bằng danh sách ở mục 3 đối chiếu schema,
và ghi rõ mục nào chưa đạt thay vì im lặng đi tiếp.

## 2. Hai tuyến pipeline

### 2.1 Default pipeline — đầy đủ (8 phase + 1 để dành)

| Phase | Tên | Vai chính | Đầu ra chính |
|---|---|---|---|
| 1 | Nhu cầu và định hướng | Director | `director_notes`: vision (tầm nhìn), tone (tông), ràng buộc; các trường `project.*` |
| 2 | Nội dung | Writer + Director | `script` ở mức khung: logline, structure (cấu trúc), dàn cảnh `script.scenes` |
| 3 | Phát triển hình ảnh | Art Director + Director | `visual_dev`: palette, mood, characters, scene_composition |
| 3.5 | Định kiểu (có điều kiện) | Art Director | Moodboard + ảnh khái niệm nhân vật; người dùng xem và chốt hướng hình ảnh |
| 4 | Kịch bản quay | Writer → DP → Director duyệt | `script` hoàn chỉnh + `cinematography`: camera_style, lighting, movement language |
| 5 | Hướng âm thanh | Sound Designer | `sound`: music_style, narration_tone, sfx_notes |
| 6 | Storyboard | Storyboard Assembly | `storyboard`: các panel, mỗi panel có prompt riêng và danh sách ảnh tham chiếu đã dùng |
| 7 | Lắp gói và tinh chỉnh | Director | Creative Package hoàn chỉnh — **cổng xác nhận thứ nhất (khoá gói)** |
| 7.5 | Biên dịch model | Model Compiler | Prompt theo model đích + lệnh + ước tính chi phí + bản xem trước biên dịch — **cổng xác nhận thứ hai** |
| 8 | Chỉ đường hạ nguồn | — | Bảng chọn công cụ + ước tính phí; chỉ chỉ đường, không thực thi |

Chi tiết nghề của từng phase nằm ở các chương khác: tiền kỳ sâu
theo vai trò thuộc đợt 3; viết prompt ở `prompt-craft.md`; ngôn
ngữ camera ở `ngon-ngu-camera.md`; story/shot list ở
`story-va-shot-list.md`; nhất quán nhân vật ở
`nhat-quan-nhan-vat.md`; thoại/âm thanh ở `thoai-va-am-thanh.md`;
adapters ở `model-adapters.md`; QA sau sinh ở
`qa-kiem-chung-frame.md`.

### 2.2 Fast-track pipeline — rút gọn

Áp khi dự án đơn giản: 1–2 cảnh, không nhân vật cần giữ nhất quán,
người dùng cần nhanh. Gộp Phase 2+3+4 thành **một bản nháp duy
nhất** (nội dung + hình ảnh + kịch bản quay viết liền một lượt),
bỏ vòng Director duyệt nhiều lượt, đi thẳng tới viết prompt theo
`prompt-craft.md`. Fast-track **không** bỏ hai luật cứng: lệnh tốn
phí vẫn cần xác nhận tại lượt chạy, và ảnh tham chiếu vẫn qua điều
kiện giấy phép. Đơn giản hoá quy trình, không đơn giản hoá cổng
tiền và cổng bản quyền.

## 3. Điều kiện qua cổng từng phase (phase-gate)

Bảng dưới là bản rút gọn từ `phase_gates.yaml` của upstream. Ba
loại điều kiện:

- **Section phải đã duyệt**: các section liệt kê phải có dấu duyệt
  của Director mới được vào phase.
- **Trường bắt buộc (hard gate)**: rỗng là BLOCKED — dừng, bổ sung
  rồi mới đi tiếp.
- **Trường cảnh báo mềm (warn)**: rỗng chỉ ghi WARNING vào ghi chú
  điều chỉnh (`tuning_notes`), không chặn.

### Vào Phase 2 (nội dung)

- Section đã duyệt: `director_notes`.
- Bắt buộc: `project.title`, `project.scene_type`,
  `director_notes.vision`.
- Cảnh báo mềm: `project.aspect_ratio`, `project.duration_est`,
  `project.platform`.

### Vào Phase 3 (phát triển hình ảnh)

- Section đã duyệt: `director_notes`, `script` (ở mức logline +
  structure + dàn cảnh).
- Bắt buộc: `script.logline`, `script.structure`, `script.scenes`.
- Cảnh báo mềm: `project.genre`, `director_notes.tone`.

### Vào Phase 4 (kịch bản quay)

- Section đã duyệt: `director_notes`, `script`, `visual_dev`.
- Bắt buộc: `visual_dev.palette`, `visual_dev.mood`.
- Cảnh báo mềm: `visual_dev.style_refs`, `visual_dev.characters`,
  `visual_dev.scene_composition`.

### Vào Phase 5 (hướng âm thanh)

- Section đã duyệt: `director_notes`, `script`, `visual_dev`,
  `cinematography`.
- Bắt buộc: `script.scenes` (bản hoàn chỉnh sau Phase 4).
- Cảnh báo mềm: `cinematography.camera_style`.

### Vào Phase 6 (storyboard)

- Section đã duyệt: `director_notes`, `script`, `visual_dev`,
  `cinematography`, `sound`.
- Bắt buộc: `sound.music_style`, `sound.narration_tone`.
- Cảnh báo mềm: `sound.sfx_notes`.

### Vào Phase 7 (lắp gói)

- Section đã duyệt: `director_notes`, `script`, `visual_dev`,
  `cinematography`, `sound`, `vfx`.
- Bắt buộc: `storyboard` tồn tại.
- Điều kiện đặc biệt của upstream, giữ nguyên: **mọi panel trong
  storyboard đều phải đã được Director duyệt** — một panel chưa
  duyệt là cả gói chưa qua cổng.
- Cảnh báo mềm: `vfx.techniques`.

### Phase 7 và 7.5 — hai cổng xác nhận của người dùng

Phase-gate ở trên là cổng *nội bộ* (Director duyệt). Ngoài chúng,
khung có đúng hai điểm người dùng xác nhận, và chỉ hai điểm này
khoá được nội dung:

1. **Cổng Phase 7 — khoá gói.** Creative Package được trình qua
   bản xem trước storyboard (upstream trình dạng HTML với bốn lựa
   chọn kèm phương án mặc định). Người dùng chọn/chốt thì gói mới
   coi là khoá; mọi thay đổi sau đó là mở lại gói, phải ghi vào
   `tuning_notes`.
2. **Cổng Phase 7.5 — chốt bản biên dịch.** Trước khi biên dịch
   phải chọn model đích. Bản biên dịch (prompt theo model + lệnh
   + ước tính chi phí) được xuất thành bản xem trước cho người
   dùng xác nhận lần hai. Lệnh chỉ đạt trạng thái "sẵn sàng" sau
   xác nhận này.

Nhắc lại luật cứng ở `SKILL.md` vì đây là chỗ hay nhầm nhất:
**"sẵn sàng" không phải "được chạy"**. Quyền thực thi lệnh tốn
phí là quyết định riêng tại chính lượt chạy. Và khi bản biên dịch
bị đánh dấu INSUFFICIENT thì dừng chờ xác nhận, không tự hạ chuẩn.

## 4. Project State — các trường cốt lõi (rút gọn từ fields.yaml)

Upstream định nghĩa khoảng 80 trường có metadata đầy đủ (kiểu dữ
liệu, vai trò bị ảnh hưởng, phase bị ảnh hưởng). Bản nhà vòng này
giữ các nhóm trường cốt lõi dưới đây làm đặc tả văn bản. Quy ước
đặt tên giữ nguyên dạng gốc (`project.title`, `script.scenes`…)
— và đợt 3 đã mang schema JSON về tại
`assets/schemas/project-state.json` với đúng các tên này.

### Nhóm `project` — định danh dự án

- `project.title` — tên dự án.
- `project.scene_type` — loại cảnh (studio-ad / logo-animation /
  product-demo / sci-fi / custom); quyết định nạp template nào.
- `project.aspect_ratio` — tỉ lệ khung (mặc định gốc 16:9; dự án
  dọc ghi 9:16).
- `project.duration_est` — thời lượng ước tính.
- `project.genre` — thể loại.
- `project.platform` — nền tảng đích (YouTube, TikTok, TVC…).
- `project.language` — ngôn ngữ thoại/chữ trong video.

### Nhóm `director_notes` — định hướng của Director

- `director_notes.vision` — tầm nhìn của dự án (bắt buộc từ
  Phase 2).
- `director_notes.tone` — tông cảm xúc chủ đạo.
- `director_notes.constraints` — ràng buộc cứng (thương hiệu, pháp
  lý, kỹ thuật).
- `director_notes.decisions` — sổ quyết định đã chốt.
- `director_notes.has_characters` — dự án có nhân vật cần giữ nhất
  quán hay không.

### Nhóm `script` — kịch bản

- `script.logline`, `script.synopsis` — tóm tắt một dòng và bản
  đầy đủ.
- `script.structure` — cấu trúc hồi/đoạn.
- `script.scenes` — danh sách cảnh; mỗi cảnh có `scene_id`,
  `scene_title`, `duration`, `location`, `summary`,
  `emotional_curve` (đường cong cảm xúc), `narrative_function`
  (chức năng kể chuyện), `dialogue` (lời thoại), `action` (hành
  động nhìn thấy được), `vfx_notes`, `sound_notes`.
- `script.scenes[].camera` — riêng từng cảnh: `shot_type` (cỡ
  cảnh), `movement` (chuyển động máy), `lens` (ống kính),
  `lighting` (ánh sáng). Bốn trường này là nơi schema 9 trường của
  `video-ui-design` khớp vào khung này.
- `script.character_bible` — hồ sơ nhân vật gốc (nguồn cho
  consistency lock của nhà và asset registry ở chương nhất quán).

### Nhóm `visual_dev` — phát triển hình ảnh

- `visual_dev.palette` — bảng màu; từng mục màu kèm
  `visual_cause` (nguyên nhân hình ảnh của cảm xúc: nhãn cảm xúc
  phải dịch thành thứ máy quay thấy được, không để tính từ trôi).
- `visual_dev.mood` — không khí chủ đạo.
- `visual_dev.style_direction`, `visual_dev.style_refs` — hướng
  phong cách và ảnh/tài liệu tham chiếu phong cách.
- `visual_dev.characters` — thiết kế nhân vật.
- `visual_dev.image_refs` — ảnh tham chiếu của khâu hình ảnh.
- `visual_dev.scene_composition` — bố cục cảnh.
- `visual_dev.world_building` — dựng thế giới (bối cảnh, quy luật
  thị giác của thế giới trong video).

### Nhóm `cinematography` — ngôn ngữ quay

- `cinematography.camera_style` — phong cách máy tổng thể.
- `cinematography.lighting_philosophy` — triết lý ánh sáng.
- `cinematography.movement_language` — ngôn ngữ chuyển động máy.

### Nhóm `sound` — âm thanh

- `sound.music_style`, `sound.music_refs` — phong cách nhạc và
  tham chiếu.
- `sound.narration_tone`, `sound.narration_language`,
  `sound.narration` — tông giọng kể, ngôn ngữ kể, bản kể.
- `sound.sfx_notes` — ghi chú hiệu ứng âm thanh.
- `sound.silence_usage` — chỗ dùng khoảng lặng có chủ đích.

### Nhóm `vfx` — hiệu ứng

- `vfx.techniques` — kỹ thuật hiệu ứng.
- `vfx.transitions` — chuyển cảnh.
- `vfx.materials` — chất liệu bề mặt cần giữ đúng khi sinh.

### Nhóm `storyboard` — phân cảnh

- `storyboard[]` — mỗi panel có `panel_id`, `prompt` (prompt của
  panel), `refs_used` (danh sách ảnh tham chiếu đã dùng, trỏ về
  `file_registry`).

### Nhóm đăng ký và biên dịch

- `file_registry` — sổ đăng ký mọi file/ảnh dùng trong dự án: tên
  logic → đường dẫn local, vai trò, nguồn gốc, **giấy phép** (ở
  bản nhà là trường chặn — xem luật cứng ở `SKILL.md`), và khoá
  phân loại tài sản (`asset`: loại tài sản, mã tài sản, có phải
  bản canonical — bản chuẩn duy nhất được tham chiếu — hay không).
  Mọi phase tham chiếu ảnh qua sổ này, không mô tả lại ảnh bằng
  chữ (nguyên tắc ở `prompt-craft.md`).
- `subtitles` — phụ đề theo dự án.
- `image_gen` — khâu sinh ảnh: `target_model` và thông số liên
  quan (routing chi tiết thuộc đợt 3).
- `audio_gen` — khâu sinh âm thanh: `route` (tuyến đã chọn),
  model nhạc, công cụ giọng.
- `model_compilation` — kết quả Phase 7.5: `target_model`,
  `file_registry` (bản dùng cho biên dịch), `shots` (mỗi shot gắn
  `panel_id`), `shot_chain` (chuỗi nối các shot), `subtitles`.
- `creative_pack` — cấu hình cho công cụ hạ nguồn khi cần (upstream
  có các ô cho workflow ComfyUI, cấu hình khung render và prompt
  Kling; chỉ điền khi dự án thật sự dùng đường đó).
- `tuning_notes` — ghi chú điều chỉnh: mọi WARNING mềm, mọi lần mở
  lại gói sau Phase 7, mọi quyết định DEGRADED đều ghi vào đây.
- `_meta` theo section — mỗi section mang dấu duyệt của Director
  (`director_approved`) của riêng nó; đây là dữ kiện mà phase-gate
  ở mục 3 kiểm.

## 5. Kỷ luật vận hành khung

- **Nạp theo nhu cầu**: mỗi phase chỉ nạp file vai trò và chương
  references của phase đó. Nạp hết mọi thứ một lúc làm loãng cả
  quy trình lẫn ngữ cảnh.
- **Quyết định chốt rồi thì ghi vào Project State ngay**, kèm lý
  do ngắn nếu là quyết định có đánh đổi. Quyết định chỉ nói trong
  hội thoại mà không ghi là quyết định chưa tồn tại.
- **Mở lại gói sau khoá phải khai báo**: thay đổi sau Phase 7 làm
  mất hiệu lực dấu khoá; phải qua lại cổng Phase 7, không sửa
  thầm rồi dùng bản biên dịch cũ.
- **DEGRADED phải nói thành tiếng**: phần nào của bản biên dịch
  là template tạm vì model chưa thích nghi thì liệt kê ở bản xem
  trước Phase 7.5, không giấu trong chi tiết kỹ thuật.
- **Không có kiểm máy thì tự kiểm bằng bảng ở mục 3** và báo rõ
  với người dùng mục nào đang BLOCKED hay WARNING, thay vì trình
  một gói trông như đã qua đủ cổng.
