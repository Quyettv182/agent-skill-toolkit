> Nguồn lát cắt: LuoJiangYong/muse-video-skill (MIT) — template `creative-pack.md`, thích nghi 2026-12-02 theo CHAT-LOC-lo-muse-video-2026-12-02.md. Tên trường Project State giữ nguyên tiếng Anh; nhãn hiển thị dịch tiếng Việt. Khối cấu hình HyperFrames của bản gốc không mang sang (công cụ ngoài chưa qua cổng scan của nhà); khâu lắp gói do agent thực hiện theo kỷ luật văn bản + schema, không có prompt assembler tự động.

# {{project.title}} — Creative Pack

> **Gói sáng tạo (Creative Package)**
> File này là đầu ra tiền kỳ hoàn chỉnh của dự án: kịch bản, storyboard, chỉ đạo mỹ thuật, thiết kế âm thanh và prompt cho công cụ hạ nguồn.
> Có thể đưa sang ComfyUI / Kling / Runway và các công cụ hạ nguồn khác để thực thi sản xuất.

---

<!--
  Ghi chú template:
  - Agent điền template này từ Project State JSON (hợp đồng dữ liệu: assets/schemas/project-state.json).
  - Mọi section ánh xạ tới một trường cấp cao nhất của Project State JSON.
  - Việc thực thi bất kỳ lệnh hạ nguồn tốn phí nào phải qua xác nhận của người dùng tại chính lượt chạy (luật cổng tiền của skill).
-->

## 1. Tổng quan dự án

| Mục | Nội dung |
|------|------|
| **Tiêu đề** | {{project.title}} |
| **Loại cảnh (scene type)** | {{project.scene_type}} |
| **Tỉ lệ khung** | {{project.aspect_ratio}} |
| **Thời lượng ước tính** | {{project.duration_est}} |
| **Phong cách** | {{project.genre}} |
| **Nền tảng** | {{project.platform}} |
| **Ngôn ngữ** | {{project.language}} |

---

## 2. Trình bày của đạo diễn (director_notes)

> **Vision**: {{director_notes.vision}}

| Chiều | Nội dung |
|------|------|
| **Tông cảm xúc (tone)** | {{director_notes.tone}} |

### Ràng buộc sáng tạo
{{#each director_notes.constraints}}
- {{this}}
{{/each}}

### Quyết định then chốt
{{#each director_notes.decisions}}
- **Phase {{phase}}**: {{decision}} (lý do: {{rationale}})
{{/each}}

---

## 3. Kịch bản (script)

> **Logline**: {{script.logline}}
> **Cấu trúc tường thuật**: {{script.structure}}

### Phân cảnh

{{#each script.scenes}}

#### Cảnh {{scene_id}} — {{scene_title}} ({{duration}})

**Địa điểm**: {{location}} · **Thời điểm**: {{time_of_day}}

**Hành động**: {{action}}

**Đối thoại**: {{dialogue}}

| Shot | Chuyển động máy | Tiêu cự | Ánh sáng | VFX | Âm thanh |
|------|------|------|------|------|------|
| {{camera.shot_type}} | {{camera.movement}} | {{camera.lens}} | {{camera.lighting}} | {{vfx_notes}} | {{sound_notes}} |

{{/each}}

---

## 4. Phát triển hình ảnh (visual_dev)

> **Tông hình ảnh (mood)**: {{visual_dev.mood}}

### Bảng màu (palette)
{{#each visual_dev.palette}}
| `{{hex}}` | **{{name}}** | {{usage}} |
{{/each}}

### Tham chiếu phong cách
{{#each visual_dev.style_refs}}
- **{{ref_type}}** — *{{name}}*: {{description}}
{{/each}}

### Thiết kế nhân vật
{{#each visual_dev.characters}}

#### {{name}} ({{role}})
| Mục | Nội dung |
|------|------|
| **Đặc điểm hình ảnh** | {{traits}} |
| **Hướng cảm xúc** | {{mood}} |
| **Điểm nhất quán** | {{consistency_notes}} |
| **Prompt sinh ảnh tham chiếu** | `{{ref_image_prompt}}` |

{{/each}}

### Ảnh tham chiếu
{{#each visual_dev.image_refs}}
- `{{prompt}}` → {{generated_url}} ({{#if approved}}✅ Đã duyệt{{else}}⏳ Chờ duyệt{{/if}})
{{/each}}

### Bố cục cảnh (scene_composition)
{{#each visual_dev.scene_composition}}

#### Scene {{scene_id}}
| Lớp | Nội dung |
|----|------|
| **Tiền cảnh** | {{spatial_layout.foreground}} |
| **Trung cảnh** | {{spatial_layout.midground}} |
| **Hậu cảnh** | {{spatial_layout.background}} |
| **Đạo cụ chính** | {{#each key_props}}{{name}} ({{material}}, {{placement}}){{/each}} |
| **Trọng tâm thị giác** | Điểm nhìn thứ nhất: {{visual_focus.primary}} → thứ hai: {{visual_focus.secondary}} → thứ ba: {{visual_focus.tertiary}} |
| **Đường dẫn mắt** | {{visual_focus.eye_path}} |
| **Chiến lược chiều sâu** | {{depth_strategy}} |

> {{rationale}}

{{/each}}

---

## 5. Chỉ đạo quay (cinematography)

| Chiều | Định hướng |
|------|------|
| **Phong cách quay** | {{cinematography.camera_style}} |
| **Triết lý ánh sáng** | {{cinematography.lighting_philosophy}} |
| **Ưu tiên tiêu cự** | {{cinematography.lens_preference}} |
| **Chỉnh màu (color grading)** | {{cinematography.color_grading}} |
| **Ngôn ngữ chuyển động máy** | {{cinematography.movement_language}} |

---

## 6. Thiết kế âm thanh (sound)

| Chiều | Định hướng |
|------|------|
| **Phong cách nhạc** | {{sound.music_style}} |
| **Nhạc tham chiếu** | {{#each sound.music_refs}}{{this}}, {{/each}} |
| **Ghi chú hiệu ứng** | {{#each sound.sfx_notes}}- {{this}}\\n{{/each}} |
| **Tông lời kể** | {{sound.narration_tone}} |
| **Ngôn ngữ lời kể** | {{sound.narration_language}} |
| **Dùng khoảng lặng** | {{sound.silence_usage}} |

---

## 7. Hiệu ứng hình ảnh (vfx)

| Kỹ pháp | Mục đích | Cảnh liên quan |
|------|------|----------|
| {{#each vfx.techniques}}{{name}} | {{usage}} | {{scene_ids}} |
{{/each}}

### Thiết kế chuyển cảnh
{{#each vfx.transitions}}
- Cảnh {{from_scene}} → cảnh {{to_scene}}: **{{type}}** — {{description}}
{{/each}}

### Danh sách vật liệu
{{#each vfx.materials}}
- **{{name}}**: {{properties}} (cảnh {{scene_ids}})
{{/each}}

---

## 8. Storyboard

> **Tổng số panel**: {{_panels_count}} | **Bố cục lưới**: {{_grid_layout}}

{{#each storyboard}}

### Panel {{panel_id}} — Cảnh {{scene_id}} ({{layout}})

| Mục | Nội dung |
|------|------|
| **Mô tả** | {{description}} |
| **Prompt** | `{{prompt}}` |
| **Ảnh đã sinh** | {{generated_url}} |
| **Trạng thái** | {{#if approved}}✅{{else}}⏳{{/if}} |

{{/each}}

---

## 9. Ghi chú tinh chỉnh cuối

{{#each tuning_notes}}
- **[{{priority}}] {{category}}**: {{note}}
{{/each}}

---

## 10. Đối nối công cụ hạ nguồn (downstream)

### Workflow ComfyUI
```json
{{creative_pack.comfyui_workflow}}
```

### Prompt Kling
{{#each creative_pack.kling_prompts}}
- {{this}}
{{/each}}

### Prompt Runway
{{#each creative_pack.runway_prompts}}
- {{this}}
{{/each}}

---

## Thông tin meta

| Trường | Giá trị |
|------|-----|
| **Thời điểm tạo** | {{_generated_at}} |
| **Công cụ tạo** | ai-video-director — điền theo template v{{_version}} (không có assembler tự động) |
| **Director duyệt kịch bản** | {{script._meta.director_approved}} |
| **Director duyệt mỹ thuật** | {{visual_dev._meta.director_approved}} |
| **Director duyệt quay** | {{cinematography._meta.director_approved}} |
| **Director duyệt âm thanh** | {{sound._meta.director_approved}} |
| **Director duyệt VFX** | {{vfx._meta.director_approved}} |
| **Director duyệt storyboard** | {{_storyboard_approved}} |
