> Nguồn lát cắt: LuoJiangYong/muse-video-skill (MIT) — template `script.md`, thích nghi 2026-12-02 theo CHAT-LOC-lo-muse-video-2026-12-02.md. Tên trường Project State giữ nguyên tiếng Anh; nhãn hiển thị dịch tiếng Việt.

# {{project.title}} — Kịch bản

> **Loại cảnh**: `{{project.scene_type}}` | **Thời lượng**: `{{project.duration_est}}` | **Tỉ lệ khung**: `{{project.aspect_ratio}}`
> **Logline**: {{script.logline}}
> **Cấu trúc tường thuật**: {{script.structure}}
> **Ngôn ngữ**: {{project.language}}

---

<!--
  Ghi chú template:
  - Agent điền template này từ Project State JSON (hợp đồng dữ liệu: assets/schemas/project-state.json); không có script điền tự động.
  - Cú pháp placeholder: {{section.field}}, ánh xạ tới Project State JSON.
  - scenes là mảng — điền lặp lại khối cảnh cho từng cảnh.
  - Thông tin _meta dùng để truy vết, không xoá tay.
-->

## Phân cảnh

{{#each script.scenes}}

### Cảnh {{scene_id}} — {{scene_title}}

| Mục | Nội dung |
|------|------|
| **Thời lượng** | {{duration}} |
| **Địa điểm** | {{location}} |
| **Thời điểm** | {{time_of_day}} |

#### Mô tả hành động
{{action}}

#### Đối thoại
{{dialogue}}

#### Ghi chú kỹ thuật
| Mục | Nội dung |
|------|------|
| **Shot** | {{camera.shot_type}} |
| **Chuyển động máy** | {{camera.movement}} |
| **Tiêu cự** | {{camera.lens}} |
| **Ánh sáng** | {{camera.lighting}} |
| **Bố cục** | {{camera.composition_notes}} |
| **VFX** | {{vfx_notes}} |
| **Âm thanh** | {{sound_notes}} |

---

{{/each}}

## Thông tin meta

| Trường | Giá trị |
|------|-----|
| **Bản Writer** | {{script._meta.writer_revision}} |
| **Bản DP** | {{script._meta.dp_revision}} |
| **Director duyệt** | {{script._meta.director_approved}} |
| **Thời điểm tạo** | {{_generated_at}} |
| **Công cụ tạo** | ai-video-director — điền theo template v{{_version}} |
