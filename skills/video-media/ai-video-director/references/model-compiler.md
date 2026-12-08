> Nguồn lát cắt: LuoJiangYong/muse-video-skill (MIT) — thích nghi 2026-12-02 theo CHAT-LOC-lo-muse-video-2026-12-02.md

# Model compiler — biên dịch Creative Package thành lệnh gọi model

Model compiler (bộ biên dịch model) là lớp chuyển đổi định dạng:
đọc toàn bộ sản phẩm sáng tạo đã khoá trong Project State (kịch
bản, ngôn ngữ quay, mỹ thuật, âm thanh, storyboard) rồi biên dịch
thành **văn bản lệnh gọi model đích** — lệnh CLI hoặc JSON cho
API — kèm ước tính chi phí. Compiler **không thực thi** lệnh,
không gọi mạng, không sửa sản phẩm của bất kỳ vai trò nào ở
thượng nguồn. Nó là khâu Phase 7.5 trong pipeline của SKILL.md.

## 0. Trung thực phạm vi — đọc trước khi dùng chương này

Đây là sự thật về mức thích nghi, cấm trình bày khác đi:

- **Đã thích nghi và biên dịch thật: chỉ Seedance 2.0**
  (model ID `doubao-seedance-2-0-260128`, qua arkcli của
  Volcano Engine). Toàn bộ cơ chế chi tiết trong chương này —
  prompt 6 phần, bảng dịch thuật ngữ, phân bổ 5 slot, chuỗi
  `video_ref`, mẫu lệnh arkcli — là của Seedance 2.0, đã được
  upstream thử thật (đã trả giá thử thật) ngày 2026-06-23 với
  một video 10 giây cấu trúc 3 màn ở độ phân giải 4K.
- **Kling, Pika, Runway, FAL.ai chưa được biên dịch sẵn.**
  Với các model này, upstream chỉ có nhánh xử lý "chưa thích
  nghi": agent đọc docs (tài liệu) chính thức của model, rút
  ra định dạng prompt, cách nạp tham chiếu đa phương tiện,
  giới hạn độ phân giải/thời lượng, rồi dựng một **template
  tạm** (mẫu biên dịch tạm thời) và đánh dấu toàn bộ sản phẩm
  biên dịch là **DEGRADED** kèm cảnh báo "template dựa trên
  suy luận từ tài liệu, chưa qua thử thật". Không có mẫu lệnh
  sẵn cho các model này trong chương này, và không được nói
  với người dùng là có.
- **Lớp tra cứu thích nghi prompt theo từng model** (mỗi
  model hiểu prompt kiểu gì, giới hạn cứng ra sao) nằm ở
  `references/model-adapters.md` — chương đó là tra cứu để
  viết/dịch prompt; chương này là biên dịch gói đã khoá
  thành lệnh kèm chi phí. Hai lớp khác nhau, không thay
  nhau: adapter không sinh lệnh, compiler không dạy viết
  prompt (việc viết prompt thuộc `references/prompt-craft.md`).
- Kiến thức vận hành Volcano/arkcli (flags — cờ tham số dòng
  lệnh —, đăng nhập, cạm bẫy, tính phí) nằm ở
  `references/routing-cong-cu.md`. Chương này chỉ sinh mẫu
  lệnh; chạy hay không chạy, chạy bằng công cụ nào, là việc
  của chương routing và của cổng tiền dưới đây.

## LUẬT CỨNG — cổng tiền hai lớp (ghi lại từ SKILL.md)

Chương này là nơi luật cổng tiền dễ bị "quên" nhất, vì sản
phẩm của nó trông giống một lệnh sẵn sàng bấm chạy. Nhắc lại
nguyên ý luật cứng của SKILL.md, áp dụng đầy đủ tại đây:

- Agent **chỉ biên dịch và trình**: trình prompt/lệnh đã biên
  dịch kèm ước tính chi phí để người dùng nhìn thấy trước.
  Biên dịch không tốn tiền; thực thi mới tốn.
- **Thực thi bất kỳ lệnh hạ nguồn tốn phí nào** (gọi Seedance/
  Seedream qua arkcli, Kling, Runway, Pika, FAL.ai, hay bất kỳ
  API sinh video/ảnh trả phí theo lượt nào) **phải được người
  dùng xác nhận tại chính lượt đó**. Xác nhận ở Phase 7 (khoá
  gói) hay Phase 7.5 (chốt bản biên dịch) **không** suy ra
  thành quyền chạy lệnh: hai cổng đó chốt nội dung, còn quyền
  tiêu tiền là một quyết định riêng, tại lượt chạy.
- Khi một shot bị đánh dấu **INSUFFICIENT** (không đủ điều
  kiện sinh), **dừng và chờ người dùng xác nhận**, không tự
  hạ chuẩn, không tự bịa dữ kiện còn thiếu để chạy cho xong.
- Các lệnh cài đặt công cụ xuất hiện trong tài liệu gốc
  **không bao giờ** được kế thừa thành bước tự chạy. Cài
  công cụ là việc riêng của người dùng (xem điều kiện cài
  đặt ở `references/routing-cong-cu.md`).

Nói ngắn: đầu ra của chương này là **văn bản để trình**, kèm
bản xem trước biên dịch ở Phase 7.5. Người dùng xác nhận bản
biên dịch thì lệnh được coi là "sẵn sàng" — và "sẵn sàng"
vẫn chưa phải "được chạy".

## 1. Biên giới của compiler

Bốn điều compiler không làm, dù người dùng có yêu cầu gộp
bước cho nhanh:

1. **Chỉ đọc.** Compiler đọc các trường thượng nguồn trong
   Project State, không sửa sản phẩm của Writer, DP (director
   of photography — người phụ trách hình ảnh/quay phim), Art
   Director hay Sound Designer. Thấy dữ kiện mâu thuẫn thì
   gắn cờ chất lượng và báo, không tự "sửa hộ".
2. **Không thực thi.** Chuỗi lệnh `arkcli_command` trong đầu
   ra là văn bản. Việc chạy do người dùng tự chạy, hoặc do
   một bước thực thi riêng được xác nhận tại lượt đó theo
   luật cổng tiền.
3. **Không thay phán đoán sáng tạo.** Compiler chỉ làm hai
   việc cơ học: dịch thuật ngữ (chữ mô tả quay phim → prompt
   tiếng Anh model hiểu) và gộp trường rời thành mẫu prompt.
   Nó không nhận xét "cú máy này dở, đổi cú khác hay hơn" —
   đó là việc của Director ở các phase trước.
4. **Không bịa tham chiếu.** Mọi `file_id` (mã định danh file
   đã tải lên hệ thống của nhà cung cấp) nhắc trong lệnh đều
   phải tra được trong `file_registry` của Project State.
   Không có trong registry thì không sinh tham chiếu; gắn
   cảnh báo vào shot đó.

`prompt_trace` (vết truy nguồn của prompt) phải chép **nguyên
văn** trường gốc vào mục `original`; mục `compiled` mới là
bản đã dịch. Cấm viết lại trường gốc cho "hay hơn" ngay cả
trong trace.

## 2. Đầu vào — compiler đọc gì từ Project State

| Trường | Dùng để | Ánh xạ sang |
|---|---|---|
| `project.scene_type` | Chọn chiến lược phân bổ slot | `slot_allocation` |
| `project.aspect_ratio` | Tỉ lệ khung hình | `--ratio` của arkcli |
| `director_notes.vision` | Đối chiếu hướng sáng tạo | Kiểm nhất quán khi biên dịch |
| `director_notes.has_characters` | Có nhân vật hay không | Chọn `character_driven` hay chiến lược khác |
| `script.scenes[]` | Mô tả cảnh (địa điểm / hành động / thoại) | Đoạn Subject + Action + Scene |
| `script.scenes[].camera` | Chỉ đạo quay (cỡ cảnh / chuyển động / ống kính / ánh sáng) | Đoạn Camera + Lighting + bảng dịch thuật ngữ |
| `visual_dev.palette[]` | Phương án màu (kèm `visual_cause` — nguyên nhân hình ảnh của lựa chọn màu/ánh sáng) | Đoạn Lighting |
| `visual_dev.mood` | Không khí hình ảnh | Đoạn Style |
| `visual_dev.style_direction` | Hướng phong cách | Đoạn Style |
| `visual_dev.characters[]` | Thiết kế nhân vật (đặc điểm / ghi chú nhất quán) | Chi tiết đoạn Subject |
| `visual_dev.scene_composition[]` | Bố cục không gian cảnh | Chi tiết đoạn Scene |
| `cinematography.camera_style` | Phong cách quay toàn cục | Thiên hướng khi dịch thuật ngữ |
| `cinematography.movement_language` | Ngôn ngữ chuyển động máy ưa thích | Lớp khử mập mờ khi dịch thuật ngữ |
| `sound.music_style` | Phong cách nhạc | `audio_config` |
| `sound.narration_tone` | Tông giọng kể | `audio_prompt` |
| `sound.narration` | Tham số lời kể | Chỉ dẫn sinh lời kể |
| `audio_gen.route` | Tuyến âm thanh (native / external / mixed / none) | Nhánh biên dịch âm thanh (§11) |
| `storyboard[]` | Panel phân cảnh (prompt / ghi chú quay / ghi chú VFX / refs đã dùng) | Giải `first_frame_ref` + đối chiếu chéo |
| `file_registry` (đỉnh cấp Project State) | Registry ảnh tham chiếu (file_id / đường dẫn local / nguồn gốc) | Giải tham chiếu đa phương tiện + kiểm khô |

Registry đọc theo hai đường cho tương thích: ưu tiên
`file_registry` ở đỉnh Project State (nguồn có thẩm quyền từ
bản upstream v0.31.0); không có mới lùi về
`model_compilation.file_registry` (đường cũ).

## 3. Đầu ra — khối `model_compilation`

Kết quả biên dịch ghi vào trường `model_compilation` của
Project State (hợp đồng dữ liệu đầy đủ thuộc chương schema
của đợt 3; ở đây là cấu trúc cốt lõi phải tôn trọng):

```jsonc
{
  "model_compilation": {
    "_meta": {
      "compiler_version": "1.0.0",
      "target_model": "doubao-seedance-2-0-260128",
      "director_approved": false
    },
    "target_model": "doubao-seedance-2-0-260128",
    "shots": [ /* một mục cho mỗi shot */ ],
    "shot_chain": { /* chuỗi video_ref nối các shot */ },
    "subtitles": [ /* spec phụ đề — xem §10 */ ]
  }
}
```

Mỗi shot gồm:

- `compiled_prompt` — prompt 6 phần đã gộp (§5).
- `prompt_trace` — truy nguồn từng đoạn: trường gốc nào →
  đoạn nào, nguyên văn gốc + bản đã dịch.
- `multimodal_refs` — các tham chiếu file của shot (§8).
- `slot_allocation` — phân bổ 5 slot ảnh tham chiếu (§7).
- `arkcli_command` — lệnh arkcli dạng văn bản (§9).
- `estimated_tokens` — ước tính chi phí (§9).
- `_quality` — cờ chất lượng GOOD / DEGRADED / INSUFFICIENT
  kèm danh sách cảnh báo (§4).

## 4. Cờ chất lượng

Mỗi shot biên dịch xong đều mang một cờ:

```jsonc
"_quality": {
  "overall": "GOOD",
  "warnings": [
    "camera.movement trống — dùng mặc định máy đứng yên",
    "palette của cảnh 1 không có visual_cause — đoạn Lighting có thể bị chung chung"
  ]
}
```

| Mức | Điều kiện | Hành vi |
|---|---|---|
| GOOD | Mọi đoạn đều có đủ dữ liệu nguồn, tối đa 1 cảnh báo | Ra sản phẩm bình thường |
| DEGRADED | 2 cảnh báo, hoặc 1 đoạn phải dùng giá trị mặc định; **hoặc** model đích chưa thích nghi, template dựng tạm từ docs | Ra sản phẩm bình thường + liệt kê cảnh báo rõ ràng |
| INSUFFICIENT | Từ 3 đoạn trở lên phải dùng giá trị mặc định / bịa lấp | **Dừng**, chờ người dùng xác nhận mới đi tiếp |

Cờ chất lượng **không** đẩy việc ngược về phase trước:
compiler gắn cờ và trình, Director/người dùng quyết định
chấp nhận, sửa ở thượng nguồn, hay dừng dự án ở đó.

## 5. Prompt 6 phần (Seedance 2.0)

Cấu trúc prompt khuyến nghị của Seedance 2.0, theo đúng thứ
tự này:

```
<Subject>…mô tả chủ thể cốt lõi…</Subject>
<Action>…hành động của chủ thể và chi tiết…</Action>
<Scene>…cảnh và môi trường…</Scene>
<Camera>…chuyển động máy và cỡ cảnh…</Camera>
<Lighting>…điều kiện ánh sáng…</Lighting>
<Style>…phong cách nghệ thuật…</Style>
```

Ý nghĩa 6 phần: Subject (chủ thể — ai/cái gì là trung tâm),
Action (hành động), Scene (bối cảnh/môi trường), Camera
(máy quay), Lighting (ánh sáng), Style (phong cách).

### 5.1. Quy tắc ánh xạ từng đoạn

| Đoạn | Trường nguồn | Quy tắc biên dịch |
|---|---|---|
| Subject | Phần chủ thể trong `script.scenes[].action` + `visual_dev.characters[].traits` | Rút đặc điểm ngoại hình nhân vật. Nếu hành động chứa neo cảm xúc (xem §5.2) thì **phải giữ** neo đó ở cuối đoạn này |
| Action | Phần hành động trong `script.scenes[].action` | Rút động từ hành động và trạng từ chỉ thời gian/tốc độ; giữ sức căng kể chuyện, không làm phẳng thành mô tả trung tính |
| Scene | `script.scenes[].location` + `visual_dev.scene_composition[scene]` | Mô tả không gian + đạo cụ then chốt + thời điểm; composition có mô tả tiền/trung/hậu cảnh thì gộp thành chi tiết môi trường |
| Camera | `script.scenes[].camera` + `cinematography` | Dịch qua bảng thuật ngữ §6 |
| Lighting | `script.scenes[].camera.lighting` + `visual_dev.palette[].visual_cause` | Ưu tiên `visual_cause` (đã có sẵn hướng sáng / nhiệt độ màu / cường độ); trống thì suy từ tên + công dụng của palette |
| Style | `visual_dev.style_direction` + `visual_dev.mood` | Gộp thành 1–2 câu mô tả phong cách |

### 5.2. Quy tắc Narrative Anchor (neo kể chuyện)

Trường `action` của Writer thường chứa mô tả cảm xúc — sững
lại, do dự, giật mình quay đầu, chậm rãi ngẩng lên. Trong
khuôn 6 đoạn, những chi tiết này không có ô tự nhiên, nhưng
chúng là lõi sức căng của cảnh. **Quy tắc: nếu `action` chứa
một từ neo cảm xúc, phải giữ nó ở cuối đoạn Subject của
prompt đã biên dịch.** Danh sách từ neo gốc (tiếng Trung,
giữ nguyên để đối chiếu khi đọc kịch bản gốc) nằm trong
bảng tra cứu ở §6.3.

Ví dụ:

- Gốc: "Anh ta đẩy cửa, sững lại. Phòng trống không, nhưng
  tách cà phê trên bàn vẫn bốc hơi."
- Biên dịch đúng: `A man pushes open a door. He freezes,
  stunned. The room is empty except for a cup of coffee
  still steaming on the table.`
- Biên dịch sai: `A man enters a room. The room is empty.`
  (mất cả cảm xúc lẫn móc treo suspense — sự hồi hộp chờ
  đợi — của cảnh).

### 5.3. Xử lý đầu vào thưa (đoạn trống)

Khuôn 6 phần không bắt buộc cả 6 đoạn đều có dữ liệu:

| Đoạn | Khi trống | Xử lý |
|---|---|---|
| Subject | Không rút được chủ thể | Đánh dấu `[OMITTED]`, bắt đầu từ đoạn Scene |
| Action | Không có hành động | Đánh dấu `[OMITTED]` |
| Scene | Không có địa điểm/bố cục | Lấp chỗ bằng `Interior/Exterior scene` |
| Camera | Không có chỉ đạo quay | Lấp `Static shot`, gắn cảnh báo chất lượng |
| Lighting | Không có ánh sáng/`visual_cause` | Suy từ `visual_dev.mood`, gắn cảnh báo chất lượng |
| Style | Không có hướng phong cách | Lấp `Cinematic, photorealistic`, gắn cảnh báo |

Một shot có từ 3 đoạn trống/lấp mặc định trở lên →
`_quality.overall = INSUFFICIENT`, biên dịch dừng ở shot đó
chờ người dùng xác nhận (đúng luật cổng tiền, § đầu chương).

## 6. Bảng dịch thuật ngữ quay phim (Trung → Anh)

Bảng hai lớp: **lớp mặc định** dùng cho mọi dự án; **lớp
phủ theo loại cảnh** (scene override) thắng lớp mặc định khi
loại cảnh xung đột với cách hiểu thông thường của thuật
ngữ. Lớp thứ ba, `cinematography.movement_language`, khử
mập mờ theo phong cách chuyển động đã chốt cho dự án (§6.2).

Cột đầu giữ nguyên ký tự Hán của thuật ngữ gốc — đây là dữ
liệu tra cứu để đối chiếu với kịch bản/tài liệu tiếng Trung
của upstream và của dự án; ngoài bảng này, chương không
dùng ký tự Hán.

### 6.1. Lớp mặc định

| Thuật ngữ gốc | Cụm prompt tiếng Anh cho Seedance | Cờ |
|---|---|---|
| 推 (đẩy vào) | `Dolly in toward subject, smooth forward movement` | — |
| 拉 (kéo ra) | `Dolly back, camera retreating from subject` | — |
| 摇 (lia ngang) | `Panning left` / `Panning right` | — |
| 移 (trượt ngang) | `Lateral tracking shot, camera moving sideways` | — |
| 跟 (đi theo chủ thể) | `Following subject, steady tracking shot` | — |
| 升 (nâng lên) | `Crane up, camera rising vertically` | — |
| 降 (hạ xuống) | `Crane down, camera descending vertically` | — |
| 仰拍 (góc thấp nhìn lên) | `Low angle shot, camera looking upward` | — |
| 俯拍 (góc cao nhìn xuống) | `High angle shot, camera looking downward` | — |
| 特写 (đặc tả/cận cảnh) | `Extreme close-up shot` / `Close-up shot` | — |
| 中景 (trung cảnh) | `Medium shot, waist-up framing` | — |
| 全景 (toàn cảnh) | `Wide establishing shot` | — |
| 固定 (máy cố định) | `Static camera, locked off tripod` | `--camera-fixed` |
| 手持 (cầm tay) | `Handheld camera, subtle natural camera shake` | — |
| 环绕 (xoay quanh) | `Orbiting camera, circling around subject` | — |
| 急推 (đẩy gấp) | `Snap zoom, rapid push-in` | — |
| 慢推 (đẩy chậm) | `Slow creep zoom, barely perceptible forward motion` | — |
| 过肩 (qua vai) | `Over-the-shoulder shot` | — |
| POV (góc nhìn chủ quan) | `POV subjective camera, first person perspective` | — |
| 鸟瞰 (nhìn từ trên cao) | `Bird's eye view, top-down aerial shot` | — |

Thuật ngữ không có trong bảng → biên dịch kèm dấu
`[TRANSLATION_AMBIGUITY]` (mập mờ trong dịch thuật) để
người dùng rà lại, không tự đoán lặng lẽ.

### 6.2. Lớp phủ theo loại cảnh và khử mập mờ

Phủ theo loại cảnh (chỉ áp khi loại cảnh khớp):

| Loại cảnh | Thuật ngữ | Bản phủ |
|---|---|---|
| `product-demo` | 推 | `Smooth zoom in on product` (trình diễn sản phẩm dùng zoom, không dùng dolly — chuyển động tịnh tiến của máy) |
| `product-demo` | 环绕 | `Product turntable rotation, camera orbiting slowly` |
| `logo-animation` | 推 | `Elegant push-in toward logo center` |
| `logo-animation` | 固定 | `Camera locked off, centered composition` + `--camera-fixed` |

Khử mập mờ bằng `movement_language` (nếu trường này có giá
trị, thiên hướng dịch ngả về phong cách đó):

| `movement_language` | Dịch 跟 (đi theo) | Dịch 手持 (cầm tay) |
|---|---|---|
| `dolly precision` | `Precision dolly tracking` | Không dùng (xung đột phong cách — lùi về mặc định của dự án) |
| `handheld intimate` | `Intimate handheld follow, slight bounce` | `Natural handheld, documentary-style micro-jitter` |
| `steadicam smooth` | `Steadicam glide, floating tracking` | Không dùng (lùi về mặc định) |

### 6.3. Từ neo cảm xúc phải giữ (cho §5.2)

愣住 (sững lại) · 迟疑 (do dự) · 猛然 (đột ngột) · 缓缓
(chậm rãi) · 颤抖 (run rẩy) · 凝视 (nhìn chăm chú) · 屏息
(nín thở) · 倒退 (lùi lại) · 冲 (lao tới) · 扑 (vồ tới) ·
僵 (cứng đờ) · 怔 (ngẩn ra) · 呆 (thẫn thờ).

## 7. Phân bổ 5 slot ảnh tham chiếu

Seedance 2.0 nhận tối đa **5 ảnh `image_ref`** cho mỗi shot.
Compiler phân bổ 5 slot này theo một trong 3 chiến lược,
chọn tự động theo loại dự án:

| Chiến lược | Điều kiện kích hoạt |
|---|---|
| `character_driven` (theo nhân vật) | `director_notes.has_characters = true` — mặc định khi có nhân vật |
| `product_driven` (theo sản phẩm) | `project.scene_type = product-demo` |
| `graphic_driven` (theo đồ hoạ) | `project.scene_type = logo-animation` |

Trọng số (weight) dưới đây là `reference_image_weight` của
Seedance: số càng cao, model càng bám ảnh tham chiếu đó.

### 7.1. `character_driven`

| Slot | Dùng cho | Weight | Quy tắc phân bổ |
|---|---|---|---|
| P0 | Neo nhân vật | 0.8–1.0 | Tối đa 2 nhân vật, mỗi nhân vật 1 slot. Hơn 2 nhân vật → chọn 2 người có thời lượng xuất hiện (screen time) nhiều nhất; hơn 3 nhân vật → chọn nhân vật chính + nhân vật phụ then chốt |
| P1 | `first_frame_ref` | — | Khung hình đầu của panel phân cảnh (mục registry `first_frame_p<panel_id>`, §8); trường độc lập, chiếm 1 slot |
| P2 | Mood của cảnh | 0.5–0.7 | 1 ảnh; nhiều cảnh → lấy mood của cảnh chứa shot hiện tại |
| P3 | Tham chiếu phong cách | 0.4–0.5 | 1 ảnh, chọn từ moodboard (bảng ảnh định hướng phong cách) do Art Director tuyển |
| P4 | Đạo cụ / trang phục | 0.5 | Lấy ảnh đạo cụ chuẩn (canonical — bản được chốt làm chuẩn) trong giao thức tài sản: `asset_type: "prop"` + `is_canonical: true`; không có khoá asset thì lùi về quy ước đặt tên sẵn có. Không có đạo cụ then chốt → để slot này bổ sung cho khung đầu |

### 7.2. `product_driven`

| Slot | Dùng cho | Weight | Quy tắc |
|---|---|---|---|
| P0 | Tham chiếu sản phẩm | 0.9 | Ảnh chụp thật của sản phẩm / ảnh render 3D |
| P1 | `first_frame_ref` | — | Khung đầu của panel phân cảnh |
| P2 | Mood bối cảnh trình diễn | 0.6 | Môi trường trưng bày |
| P3 | Tham chiếu phong cách | 0.4 | Phong cách hình ảnh thương hiệu |
| P4 | Tham chiếu chất liệu | 0.5 | Cận cảnh chất liệu bề mặt sản phẩm |

### 7.3. `graphic_driven`

| Slot | Dùng cho | Weight | Quy tắc |
|---|---|---|---|
| P0 | `first_frame_ref` | — | Khung đầu — neo bố cục của hoạt hình logo |
| P1 | Tham chiếu phong cách | 0.4 | Phong cách hoạt hình |
| P2 | Tham chiếu chất liệu | 0.5 | Chất liệu kim loại / kính / phát sáng |
| P3 | — | — | Để trống (logo animation thường không cần tới 5 ảnh) |
| P4 | — | — | Để trống |

### 7.4. Tràn slot

Khi nhu cầu vượt 5 ảnh, `slot_allocation` liệt kê hai nhóm:

```jsonc
"slot_allocation": {
  "strategy": "character_driven",
  "allocated": [ /* P0→P4 theo thứ tự ưu tiên */ ],
  "overflow": [ /* ảnh không được phân bổ vì chạm trần */ ]
}
```

Người dùng có thể tự tay hoán đổi ảnh giữa `overflow` và
`allocated` trước khi chốt bản biên dịch ở Phase 7.5.
Compiler không tự quyết thay phần tràn này ngoài thứ tự ưu
tiên trong bảng chiến lược.

## 8. Ánh xạ tham chiếu đa phương tiện

Seedance 2.0 nhận các nhãn đầu vào đa phương tiện sau:

| Nhãn | Dùng để | Nguồn ánh xạ trong dự án |
|---|---|---|
| `first_frame_ref` | Chốt khung hình mở đầu của video | Ảnh panel đã sinh ở Phase 6 (mục registry `first_frame_p<panel_id>`) |
| `last_frame_ref` | Chốt khung hình kết thúc | Khung đầu của shot kế tiếp (cơ chế đối xứng, hiện chưa có điểm sinh — giữ chỗ) |
| `image_ref_1..N` | Tham chiếu phong cách / nhân vật / bố cục (tối đa 5) | `file_registry`: ảnh gốc của người dùng, ảnh thực cảnh, moodboard đã sinh |
| `video_ref` | Đầu ra của shot trước → kế thừa phong cách/nhân vật | Video sản phẩm của shot trước trong chuỗi (§9.3) |
| `audio_ref` | Âm thanh lái khẩu hình / nhịp | Âm thanh tham chiếu của Sound Designer ở Phase 5 |

### 8.1. Quy tắc giải `first_frame_ref`

1. Mỗi shot trong `shots[]` ghi `panel_id` — mã ổn định của
   panel phân cảnh, **không** dựa vào số thứ tự (Phase 7 cho
   phép sắp xếp lại panel, thứ tự có thể đổi, id thì không).
2. `multimodal_refs.first_frame_ref` tra trong
   `file_registry` theo khoá `first_frame_p<panel_id>`:
   trúng → ghi tên logic đó vào lệnh (lúc thực thi mới giải
   tiếp sang `file_id`; nếu `file_id` đang là `"PENDING"`
   nghĩa là chưa tải lên — bước kiểm khô §12 phải nhắc).
3. `last_frame_ref` theo cùng quy tắc với khoá
   `last_frame_p<panel_id>`.
4. Thiếu mục (panel chưa sinh ảnh hoặc chưa đăng ký) → gắn
   cảnh báo `_quality` "shot S<XX> không có khung đầu (Phase
   6 chưa sinh hoặc chưa đăng ký)", vẫn biên dịch tiếp —
   cảnh báo này không chặn.

### 8.2. Phân biệt `first_frame` với `reference_image`

Hai kênh này khác việc nhau, cấm trộn:

- `first_frame` (neo bố cục): **ảnh panel phân cảnh đã
  sinh** — chốt khung hình mở đầu và bố cục của shot.
- `reference_image` (neo nhân vật/phong cách): **ưu tiên
  ảnh gốc của người dùng**; ảnh khái niệm đã sinh chỉ bổ
  sung khi không có ảnh gốc hoặc ở slot không phải nhân
  vật chính.

### 8.3. Chiến lược nhất quán nhân vật — không qua Seedream trung chuyển

Đây là phát hiện đã thử thật của upstream (2026-06-23), giữ
nguyên vì nó ngược với trực giác thông thường:

- **Cách sai:** dùng Seedream (model sinh ảnh của Volcano)
  lấy ảnh người dùng làm tham chiếu, sinh ảnh thiết kế nhân
  vật, rồi mới đưa ảnh đó cho Seedance.
- **Cách đúng:** đưa **thẳng ảnh gốc của người dùng** cho
  Seedance làm `image_ref` (role `reference_image`, weight
  0.9). Tham số `reference_image_weight` của Seedance 2.0
  điều khiển trực tiếp mức giữ khuôn mặt, cho kết quả tốt
  hơn đường trung chuyển qua Seedream.

Khi biên dịch theo cách đúng:

1. Ảnh nhân vật vào `file_registry` → `image_ref_1`,
   weight = 0.9.
2. Trong `compiled_prompt`, mô tả thay đổi trang phục tường
   minh, ví dụ: `The character does NOT wear the clothes
   from the reference image — instead, he wears a…` (nhân
   vật KHÔNG mặc trang phục trong ảnh tham chiếu — thay
   vào đó mặc…).
3. Ảnh mood của cảnh đi đường Seedream sinh **cảnh trống
   không người**, weight = 0.6.

Lưu ý phạm vi: điều cấm là "dùng ảnh nhân vật đã sinh thay
ảnh gốc của người dùng ở kênh `image_ref`". Nó **không**
cấm sinh ảnh panel phân cảnh — ảnh panel đi kênh
`first_frame`, là việc khác. Chi tiết kỷ luật ảnh tham
chiếu thắng chữ ở `references/prompt-craft.md`; ma trận
chiến lược nhất quán đầy đủ ở
`references/nhat-quan-nhan-vat.md`.

## 9. Sinh lệnh arkcli và ước tính chi phí

### 9.1. Mẫu lệnh (đường an toàn trên Windows)

> ⚠️ Cấm dùng cú pháp `--input @<file local>` — nó có lỗi
> phân giải đường dẫn trên Windows (arkcli v0.1.17–v1.0.1).
> Đường đúng: tải ảnh tham chiếu lên Files API của Volcano
> từ các phase trước để lấy `file_id`, rồi compiler chỉ
> **trích dẫn** `file_id` đã có trong `file_registry` qua
> `--extra-body`. Compiler không tự tải file.

```bash
arkcli +gen \
  --model doubao-seedance-2-0-260128 \
  --duration {shot.duration} --resolution {shot.resolution} --ratio {project.aspect_ratio} \
  --generate-audio \
  --extra-body '{
    "input":[
      {"type":"input_image","image_url":"file-{character_file_id}","role":"reference_image","reference_image_weight":0.9},
      {"type":"input_image","image_url":"file-{scene_mood_file_id}","role":"reference_image","reference_image_weight":0.6}
    ]
  }' \
  --force --wait "{compiled_prompt}"
```

Giải thích các phần không hiển nhiên:

- `type`: luôn là `input_image` cho đầu vào ảnh.
- `image_url`: `file_id` (ưu tiên — không cần URL công khai)
  hoặc URL HTTP.
- `role`: `reference_image` / `first_frame` / `last_frame`.
- `reference_image_weight`: 0.0–1.0.
- `--force`: **bắt buộc** — các trường trong `--extra-body`
  có thể nằm ngoài schema kiểm tra tham số của arkcli,
  thiếu cờ này lệnh có thể bị từ chối ở khâu kiểm tra.
- `--wait`: chặn tới khi sinh xong (đây là mẫu lệnh để
  trình; chạy hay không theo cổng tiền).

Tuổi thọ của `file_id`: tài liệu chính thức không ghi rõ
thời hạn; thử thật của upstream cho thấy dùng được trong vài
giờ. Mỗi mục trong `file_registry` giữ `local_path` làm
phương án dự phòng — `file_id` hết hạn thì tải lại từ bản
local, không mất ảnh gốc.

### 9.2. Ước tính token / chi phí theo độ phân giải

| Độ phân giải | Giá trị tham số | Thời lượng tối thiểu | Tokens / 4 giây | Chi phí tương đối | Nên dùng cho |
|---|---|---|---|---|---|
| 4K | `4k` | 4s | ~785.700 | 4× | Bản ra cuối cùng |
| 1080p | `1080p` | 4s | ~196.425 | 1× | Vòng lặp phân cảnh |
| 720p | `720p` | 4s | ~98.000 | 0.5× | Nguyên mẫu nhanh |
| 480p | `480p` | 4s | ~49.000 | 0.25× | Bản nháp cực nhanh |

Kỷ luật ước tính: `estimated_tokens` của mỗi shot tính từ
bảng này theo thời lượng thật của shot, và tổng chi phí ước
tính của cả gói phải xuất hiện trong bản xem trước Phase
7.5 — người dùng không bao giờ chỉ nhìn thấy lệnh mà không
thấy con số tiền đi kèm. Giá tiền tuyệt đối (theo token)
nằm ở bảng tính phí của `references/routing-cong-cu.md` và
có thể đã trôi — ước tính trình người dùng phải kèm dấu
ngày của bảng giá đã dùng.

Đã kiểm chứng về giá trị độ phân giải: `4k` hợp lệ (ra
3840×2160 HEVC); `2160p`, `3840x2160`, `1440p` đều bị API
từ chối — 2.0 không nhận định dạng WxH và không hỗ trợ
1440p. Đừng tự "sửa" giá trị tham số sang các dạng này.

### 9.3. Chuỗi `video_ref` nối các shot

Seedance 2.0 hỗ trợ `video_ref`: lấy video đầu ra của shot
trước làm tham chiếu để shot sau kế thừa phong cách và
nhân vật, giảm trôi hình giữa các shot liên tiếp:

```
shot_S01: first_frame_ref = storyboard_S01.png
          ↓ sinh ra shot_S01.mp4
shot_S02: first_frame_ref = storyboard_S02.png
          video_ref = shot_S01.mp4   ← kế thừa phong cách/nhân vật của shot trước
          ↓ sinh ra shot_S02.mp4
shot_S03: first_frame_ref = storyboard_S03.png
          video_ref = shot_S02.mp4
          ...
```

Compiler mô tả quan hệ nối này trong `shot_chain` của đầu
ra. Kiểm khô (§12) phải rà: các shot kề nhau trong chuỗi
có thời lượng và độ phân giải tương thích. Lưu ý:
`video_ref` chỉ có ở Seedance 2.0 — bản 1.5 Pro không hỗ
trợ, đừng hứa cơ chế này khi model đích là 1.5 Pro.

## 10. Spec phụ đề (subtitle compilation)

Phụ đề **không đi vào video prompt** — model render chữ
không kiểm soát được. Thay vào đó, compiler biên dịch danh
sách phụ đề ở đỉnh Project State thành **spec tổng hợp phụ đề**
(subtitle spec — đặc tả để khâu hậu kỳ ghép phụ đề), giao
cho hạ nguồn (ffmpeg qua `ffmpeg-skill`, hoặc công cụ tổng
hợp) thực hiện:

1. Mỗi mục ra một bản ghi trong `model_compilation.subtitles[]`:
   `{subtitle_id, panel_id, start_s, end_s, text_zh, text_en,
   language_mode, font_family, position, style_note}`.
   Trục thời gian cộng dồn theo thời lượng danh nghĩa
   (nominal — thời lượng kế hoạch) của các shot, hạt ở mức
   panel; thời lượng thật khi sinh xong lấy ở hạ nguồn.
2. Phong cách truyền nguyên vẹn: `font_family` / `position`
   / `language_mode` giữ nguyên từ dữ liệu gốc. Gợi ý mặc
   định cho song ngữ ghi vào `style_note`: dòng chính lớn,
   dòng phụ cỡ ≈ 80% dòng chính.
3. Kiểm gắn kết: phụ đề có `panel_id` không khớp shot nào →
   cảnh báo `_quality` "phụ đề sub_XX mồ côi" (không chặn);
   mục không gắn panel (panel_id trống) → bỏ qua và nêu
   trong bản tóm tắt biên dịch.
4. Khi giao spec phải kèm nhắc "căn lại theo thời lượng
   thật" — spec tính trên thời lượng danh nghĩa, lệch là
   bình thường. Xuất SRT/ASS là việc hậu kỳ, không thuộc
   compiler.

## 11. Biên dịch âm thanh theo tuyến

Nhánh này chạy theo `audio_gen.route` đã chốt ở Phase 5
(chọn tuyến và chọn model ở `references/routing-cong-cu.md`
§3; kỷ luật thoại/mix ở `references/thoai-va-am-thanh.md`).
Biên giới giữ nguyên: **chỉ biên dịch chỉ dẫn, không tự
sinh âm thanh**.

- `route: native` (âm thanh native của model video) → lệnh
  arkcli đã chứa `--generate-audio` (Seedance sinh âm thanh
  đồng bộ cùng video); không cần sản phẩm âm thanh riêng.
- `route: external` / `mixed` (sinh ngoài / hỗn hợp) → ra
  "chỉ dẫn sinh âm thanh + chỉ dẫn đối khớp (alignment —
  căn âm thanh khớp vào video)": nhạc (từ `sound.music_style`
  → prompt cho model nhạc; danh sách cắt đoạn theo scene ở
  `audio_gen.music.segments`), lời kể (`sound.narration` +
  danh sách câu thoại → chỉ dẫn gọi TTS), hiệu ứng (từ
  `sound.sfx_notes` → từ khoá tra thư viện tư liệu). Kèm nhắc
  "đối khớp theo thời lượng video thật" — **không hứa đồng
  bộ từng frame**.
- `route: none` → bỏ qua toàn bộ nhánh âm thanh.
- Sản phẩm âm thanh sau khi sinh ở hạ nguồn phải đăng ký
  ngược vào `file_registry` đỉnh cấp: `asset_type: "audio"`,
  `asset_id: "audio_<slug>"`.

## 12. Kiểm khô trước khi trình (dry-run checklist)

Biên dịch xong, trước khi xuất bản xem trước Phase 7.5,
rà từng mục:

- [ ] Mọi thuật ngữ quay phim đều có bản dịch trong bảng
  §6 (hoặc đã gắn `[TRANSLATION_AMBIGUITY]`)
- [ ] Mọi `file_id` nhắc trong lệnh đều tra được trong
  `file_registry`
- [ ] Mọi ảnh panel đã sinh đều đã đăng ký (khoá
  `first_frame_p<panel_id>`)
- [ ] Mọi `first_frame_ref` giải được (hoặc đã khai rõ
  thiếu và gắn cảnh báo `_quality`)
- [ ] Mỗi shot có thời lượng ≥ 4 giây (hạ giới cứng của
  Seedance 2.0)
- [ ] Giá trị độ phân giải hợp lệ (`4k` / `1080p` / `720p`
  / `480p`)
- [ ] JSON trong `--extra-body` hợp lệ (không thừa/thiếu
  ngoặc hay dấu trích)
- [ ] `compiled_prompt` của mọi shot không trống
- [ ] Các shot kề nhau trong chuỗi `video_ref` tương thích
  thời lượng và độ phân giải

## 13. Những việc cấm khi biên dịch

- Cấm sửa trường sản phẩm của bất kỳ vai trò thượng nguồn
  nào.
- Cấm thực thi lệnh arkcli (chỉ ra văn bản lệnh).
- Cấm viết lại văn bản gốc trong `prompt_trace` — `original`
  chép nguyên văn, `compiled` mới là bản dịch.
- Cấm thay Director phán đoán sáng tạo (ví dụ "cú máy này
  không hay, tôi đổi cú tốt hơn").
- Cấm bỏ qua shot INSUFFICIENT khi chưa có xác nhận của
  người dùng.
- Cấm sinh tham chiếu cho `file_id` không tồn tại (phải tra
  `file_registry` trước).
- Cấm dùng cú pháp `--input @<file local>` (lỗi Windows) —
  luôn đi đường Files API `file_id`.

## 14. Thêm model mới vào compiler (khung mở rộng)

Khi một model ngoài Seedance được thích nghi thật trong
tương lai (có thử thật, không chỉ đọc docs), chương của nó
phải có đủ:

1. **Mẫu biên dịch prompt**: ánh xạ trường Project State →
   định dạng prompt của model.
2. **Ánh xạ tham chiếu đa phương tiện**: API ảnh tham
   chiếu của model nối vào `multimodal_refs` thế nào.
3. **Mẫu lệnh/API**: định dạng chỉ dẫn thực thi (chuỗi CLI
   hoặc JSON body của REST API).
4. **Công thức ước tính chi phí**: tokens hoặc credits.

Tuỳ chọn: bảng dịch thuật ngữ quay riêng (nếu model có
điều khiển máy riêng), chiến lược phân bổ slot riêng (nếu
cơ chế ảnh tham chiếu khác trần 5 slot), ràng buộc riêng
(thời lượng tối thiểu, giới hạn độ phân giải/tỉ lệ).

Điều kiện nghiệm thu: **ít nhất 1 ca thử thật thật** — lấy
một Creative Package thật, biên dịch và kiểm chứng đầu ra.
Chưa có ca thử thật thì model đó vẫn ở nhánh DEGRADED của
§0, không được nâng lên "đã thích nghi".

## Điểm hay đoán sai ở chương này

- **Đoán compiler đã biên dịch sẵn cho nhiều model** —
  không: chỉ Seedance 2.0 (`doubao-seedance-2-0-260128`)
  là thật. Kling/Pika/Runway/FAL là nhánh đọc-docs-dựng-
  template-tạm, sản phẩm luôn mang cờ DEGRADED. Ai hứa
  "chạy Kling luôn được" từ chương này là hứa quá sự thật.
- **Đoán "bản biên dịch đã được duyệt ở Phase 7.5" là được
  chạy lệnh** — không: duyệt ở 7.5 chốt nội dung; quyền
  chạy lệnh tốn phí cần xác nhận tại chính lượt chạy, theo
  luật cứng đầu chương. Đầu ra của compiler luôn là văn
  bản để trình kèm ước tính chi phí.
- **Đoán ảnh nhân vật nên qua Seedream "làm đẹp" trước khi
  đưa Seedance** — ngược với thử thật: đưa thẳng ảnh gốc của
  người dùng làm `image_ref` weight 0.9 cho kết quả giữ
  mặt tốt hơn (§8.3). Đường trung chuyển chỉ áp cho ảnh
  mood cảnh trống.
- **Đoán tràn 5 slot thì cứ cắt bớt ảnh cuối danh sách** —
  không: phần tràn đi vào `overflow` để người dùng tự hoán
  đổi trước khi chốt (§7.4); compiler không tự vứt ảnh
  tham chiếu của dự án.
- **Đoán phụ đề nên nhét vào prompt cho model "vẽ" luôn**
  — không: chữ do model render không kiểm soát được; phụ
  đề đi đường spec riêng (§10) để hậu kỳ ghép theo thời
  lượng thật.
