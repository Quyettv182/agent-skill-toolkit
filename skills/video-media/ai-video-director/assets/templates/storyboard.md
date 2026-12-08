> Nguồn lát cắt: LuoJiangYong/muse-video-skill (MIT) — template `storyboard.md`, thích nghi 2026-12-02 theo CHAT-LOC-lo-muse-video-2026-12-02.md. Tên trường Project State giữ nguyên tiếng Anh; nhãn hiển thị dịch tiếng Việt.

# {{project.title}} — Storyboard (bảng phân cảnh)

> **Loại cảnh**: `{{project.scene_type}}` | **Thời lượng**: `{{project.duration_est}}` | **Tỉ lệ khung**: `{{project.aspect_ratio}}`
> **Bố cục lưới**: {{_grid_layout}} ({{_panels_count}} ô)

---

<!--
Ghi chú template:
- Agent điền template này từ Project State JSON (hợp đồng dữ liệu: assets/schemas/project-state.json); không có script điền tự động.
- Hỗ trợ hai bố cục lưới: 2×3 (6 ô) hoặc 3×3 (9 ô).
- Mỗi panel ánh xạ tới một phần tử của mảng storyboard[] trong Project State JSON.
- _grid_layout và _panels_count do agent điền khi lắp gói.
-->

## Lưới hình ảnh

{{#each storyboard}}

### — Cảnh {{scene_id}}

| Mục | Nội dung |
|------|------|
| **Cỡ cảnh (layout)** | {{layout}} |
| **Mô tả hình ảnh** | {{description}} |

#### Prompt sinh bằng AI
```
{{prompt}}
```

#### Ghi chú kỹ thuật
| Mục | Nội dung |
|------|------|
| **Ghi chú camera** | {{camera_notes}} |
| **Ghi chú VFX** | {{vfx_notes}} |
| **Nhân vật liên quan** | {{character_ids}} |
| **Ảnh tham chiếu** | {{generated_url}} |
| **Trạng thái** | {{#if approved}}✅ Đã duyệt{{else}}⏳ Chờ duyệt{{/if}} |

| **Bản sửa** | {{_meta.revision}} |
| **Director duyệt** | {{_meta.director_approved}} |

---

{{/each}}

## Thông tin meta

| Trường | Giá trị |
|------|-----|
| **Tổng số panel** | {{_panels_count}} |
| **Bố cục lưới** | {{_grid_layout}} |
| **Thời điểm tạo** | {{_generated_at}} |
| **Công cụ tạo** | ai-video-director — điền theo template v{{_version}} |
