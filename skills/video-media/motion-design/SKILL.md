---
name: "motion-design"
description: "Áp nguyên tắc motion design để đạo diễn chuyển động cho UI, web/app và phim làm bằng code: ba trụ cột cảm xúc–câu chuyện–kỹ thuật, checklist 8 bước, bốn Motion Personality (Playful, Premium, Corporate, Energetic), bảng duration theo loại phần tử, luật easing theo hướng vào/ra, chọn thuộc tính chuyển động, choreography với luật 1/3 và ngân sách stagger, bản đồ cảm xúc sang chuyển động, 12 nguyên tắc Disney bản UI, luật chất lượng và bảng troubleshooting. Thích nghi từ skill motion-design của LottieFiles (MIT) với phần chuyển giao sang dịch vụ render bên ngoài đã bị cắt — xuất file đi đường render local. Dùng khi tạo hoặc rà soát animation, transition, micro-interaction, hiệu ứng trong app gen video, web scrapbook, hay chuyển động trong cảnh của phim bằng code và hybrid-video."
---
# Đạo diễn chuyển động (motion design)

> **Credits:** Thích nghi từ skill motion-design của LottieFiles (MIT)

_Thích nghi cho Muse từ skill `motion-design` của **LottieFiles** (MIT, v1.0.0; repo `LottieFiles/motion-design-skill`, ghim commit `2e1f3c05`, qua scan Cổng 1–3 ngày 2026-11-18 — hồ sơ ở `được lưu kèm trong thư viện cá nhân). Các file trong `references/` giữ nguyên văn bản gốc tiếng Anh; file LICENSE gốc nằm cùng thư mục skill này. **Phần đã cắt khi thích nghi:** mục "Rendered File Exports" trong SKILL.md gốc và toàn bộ `reference/export-and-render.md` gốc — cả hai đều là hướng dẫn chuyển yêu cầu xuất file sang dịch vụ render host của nhà cung cấp (Creator MCP, kèm link referral). Bản thay thế local nằm ở `references/reference/export-and-render.md`. README gốc không mang sang._

Skill này dạy **tư duy đạo diễn chuyển động trước khi viết code**: chọn cảm xúc, tính cách chuyển động, thuộc tính, thời lượng và easing theo bảng tra — dùng được với mọi hệ thống animation (CSS, GSAP, Motion/Framer Motion, React Spring, Lottie, Canvas/WebGL, spring tự viết). Nó là tầng *nguyên tắc*, không phải engine.

## Khi nào dùng

- Thiết kế animation cho UI: nút, thẻ, modal, chuyển trang, micro-interaction, trạng thái loading/thành công/lỗi, hiệu ứng cuộn.
- Đạo diễn chuyển động trong phim/video bằng code (skill `code-filmmaking`) và trong hybrid-video: cảnh vào/ra, nhịp dựng, chuyển động nhân vật/vật thể, cao trào.
- Xây bản sắc chuyển động (motion identity) cho một sản phẩm/thương hiệu: một easing chữ ký, một bảng duration, một mẫu entrance dùng nhất quán.
- Rà soát animation sẵn có bị chê "cứng, rẻ, rối, chậm" — tra bảng troubleshooting và quality checklist.

**Cây quyết định nhanh:**
1. Chuyển động phục vụ chức năng (phản hồi, dẫn dắt)? → luật timing cho độ phản hồi.
2. Thể hiện tính cách thương hiệu? → chọn Motion Personality.
3. Kể chuyện / dẫn mắt người xem? → nguyên tắc Disney + choreography.
4. Cảnh nhiều phần tử? → luật 1/3 + ngân sách stagger.

## Quan hệ với các skill khác

- `code-filmmaking` là **engine + phong cách phim**; skill này là **đạo diễn chuyển động** áp lên trên engine đó (và lên mọi engine khác).
- `video-ui-design` lo **kiến trúc màn hình** của app gen video; chuyển động *trong* các màn hình đó theo skill này.
- `ffmpeg-skill` lo xử lý file ở tầng dưới; xuất file render theo `references/reference/export-and-render.md` (bản local).
- `color-design` quyết màu; skill này quyết chuyển động. Hai bên không thay nhau.

## Checklist 8 bước (chạy trước mọi animation)

1. **Mục tiêu cảm xúc?** — vui, tĩnh, khẩn, sang.
2. **Motion Personality?** — Playful, Premium, Corporate, Energetic (chọn MỘT cho cả dự án).
3. **Thuộc tính chính?** — position, scale, rotation, opacity.
4. **Duration?** — tra bảng thời lượng bên dưới.
5. **Họ easing?** — vào = decelerate, ra = accelerate.
6. **Phần tử hero?** — áp nguyên tắc staging.
7. **Lớp phụ + lớp ambient?** — thêm chiều sâu.
8. **Luật 1/3?** — quãng đường di chuyển và số phần tử động cùng lúc.

## Ba trụ cột (bắt buộc, trước mọi quyết định kỹ thuật)

| Trụ | Câu hỏi | Quyết định kéo theo |
|-----|---------|---------------------|
| **Emotional Intent** | Người xem phải CẢM thấy gì? | Easing, timing, biên độ |
| **Visual Narrative** | Vi-câu chuyện là gì? | Setup → Action → Resolution |
| **Motion Craft** | Làm sao cho đáng tin? | Vật lý, chuyển động phụ, đường đi cong |

**Ba lớp chuyển động** (animation phẳng là do thiếu lớp): **Primary** — hành động chính người xem bám theo; **Secondary** — hỗ trợ (bóng đổ, icon dịch nhẹ); **Ambient** — sự sống nền (gradient, nhịp thở nhẹ).

> Đọc sâu: `references/director/core-philosophy.md`, `references/director/decision-framework.md`

## Motion Personality — chọn một, dùng nhất quán

| Nguyên mẫu | Duration | Easing | Overshoot | Từ khoá |
|-----------|----------|--------|-----------|---------|
| **Playful** | 150–300ms | ease-out-back | 10–20% | vui, nảy, dễ thương |
| **Premium** | 350–600ms | cubic-bezier(0.4,0,0.2,1) | 0% | sang, tối giản, tinh tế |
| **Corporate** | 200–400ms | cubic-bezier(0.2,0,0,1) | 0–3% | sạch, chuyên nghiệp, dashboard |
| **Energetic** | 100–250ms | ease-out-expo | 15–30% | mạnh, táo bạo, thể thao |

Mặc định: Corporate cho UI, Playful cho minh hoạ. **Bản sắc chuyển động của thương hiệu** = 3 hằng số: một easing chữ ký (dùng cho ~80% animation), bảng duration 3 mức (nhanh/chuẩn/chậm), một mẫu entrance nhất quán.

> Đọc sâu: `references/director/motion-personality.md`

## Chọn thuộc tính theo mục đích

| Mục đích | Thuộc tính chính | Thuộc tính phụ |
|----------|------------------|----------------|
| Vào/ra | position | opacity, scale |
| Nhấn mạnh/chú ý | scale | rotation nhẹ, opacity pulse |
| Đổi trạng thái | opacity, color | scale (phản hồi nhấn) |
| Hướng/dòng chảy | position | rotation theo đường đi |
| Chiều sâu 3D | scale + shadow | position (parallax) |
| Loading/tiến trình | rotation (spinner) | scale, opacity pulse |
| Thành công | scale (pop) | color, rotation (vẽ dấu tick) |
| Lỗi/cảnh báo | position (shake) | color, rotation (wobble) |

Ngưỡng đơn giản: 1 thuộc tính = trực tiếp; 2 = chỉn chu; 3+ = dễ quá tải.

> Đọc sâu: `references/reference/property-selection.md`

## Bảng duration (UI)

| Loại phần tử | Duration | Vì sao |
|-------------|----------|--------|
| Tooltip / micro-feedback | 80–120ms | Phải thấy như tức thì |
| Nhấn nút / toggle | 120–180ms | Phản hồi nhanh |
| Chuyển icon | 150–250ms | Đổi trạng thái rõ ràng |
| Thẻ vào/ra | 200–350ms | Nhận thức không gian |
| Modal / dialog | 300–400ms | Dịch chuyển tiêu điểm |
| Chuyển trang | 400–600ms | Đổi ngữ cảnh |
| Reveal kịch tính | 600–1200ms | Dựng cao trào |

- **Khoảng cách tỉ lệ với duration:** 100px = gốc; 200px = ×1,3; 400px = ×1,6.
- **Vào lâu hơn ra 30–50%** — người dùng quan tâm thứ xuất hiện hơn thứ biến mất.
- Phản hồi tương tác: hover <100ms; press <150ms; thả/ổn định 200–300ms; lắc báo lỗi 300–400ms (2–3 dao động).

**Ghi chú thích nghi cho phim/video:** các bảng trên là thang UI (mili-giây). Khi đạo diễn chuyển động ở cấp cảnh phim (thang giây), giữ nguyên *tỉ lệ và quan hệ* (vào lâu hơn ra, reveal chậm hơn feedback, personality quyết định overshoot) và phóng duration theo nhịp cảnh — đừng bê nguyên con số ms vào timeline phim.

> Đọc sâu: `references/reference/timing-easing-tables.md`

## Easing

**Luật theo hướng:**
- **Entrance** → decelerate (khởi động nhanh, hạ cánh mềm): họ ease-out.
- **Exit** → accelerate (khởi động mềm, rời đi nhanh): họ ease-in.
- **Đang ở trên màn hình** → mượt hai đầu: ease-in-out.
- **Ambient lặp** → liền mạch: ease-in-out dạng sine.

**Đường cong chuẩn ngành:** Material Design 3 `(0.2,0,0,1)`; MD3 Emphasized `(0.05,0.7,0.1,1)`; MD3 Accelerate `(0.3,0,1,1)`; Apple HIG `(0.25,0.1,0.25,1)`; Snappy UI `(0.2,0,0,1)`; Gentle float `(0.4,0,0.2,1)`; Bounce settle `(0.175,0.885,0.32,1.275)`.

**Easing theo chất liệu:** cứng (kim loại, đá) duration ×1,2, overshoot 0%; đàn hồi (cao su, gel) ×0,8, overshoot 15–25%; lỏng (nước, sơn) ×1,5, overshoot 5%; giấy ×1,0, overshoot 3–5%; khí (khói, sương) ×2,0, overshoot 0%; kính ×0,9, overshoot 0%.

## Choreography — phối nhiều phần tử

- Hero vào trước hoặc nổi bật nhất; mọi phần tử vào **cùng một hướng**; hero đi phải → ambient đi trái ở 20–30% tốc độ (counter-motion).
- **Luật 1/3 (quãng đường):** không chuyển động nào đi quá 1/3 màn hình mà không đổi keyframe.
- **Luật 1/3 (phần tử):** có từ 3 phần tử trở lên thì tối đa 1/3 đang động cùng lúc.
- **Ngân sách stagger:** micro cascade 20–40ms/phần tử (tổng <200ms); chuẩn 50–100ms (tổng <400ms); kịch tính 100–200ms (tổng <600ms); wave 30–60ms (tổng <500ms). Tổng stagger không vượt 500ms.

> Đọc sâu: `references/director/choreography.md`, `references/patterns/multi-element.md`

## Bản đồ cảm xúc → chuyển động

| Cảm xúc | Tính chất | Đường đi | Easing | Duration |
|---------|-----------|----------|--------|----------|
| Joy | Nảy, vòng cung | Cong, hướng lên | ease-out-back | 200–400ms |
| Calm | Mượt, chảy | Cong nhẹ | sine ease-in-out | 500–1000ms |
| Urgency | Sắc, nhanh | Thẳng | ease-out | 100–200ms |
| Sadness | Chậm, đi xuống | Cong trĩu | cubic ease-in-out | 600–1200ms |
| Surprise | Đột ngột, nở ra | Toả tròn | ease-out-expo | 150–300ms |
| Elegance | Chậm, kiểm soát | Cung dài | (0.4,0,0.2,1) | 400–700ms |
| Playfulness | Nảy, bất quy tắc | Cung, ngoằn ngoèo | ease-out-back | 200–350ms |

Đường đi là ngôn ngữ: góc cạnh = căng; cong = thân thiện; xoắn ốc = tinh nghịch; chéo = có mục đích; dọc = tăng trưởng/sức nặng; ngang = tiến trình.

> Đọc sâu: `references/director/emotion-mapping.md`, `references/director/disney-principles.md` (12 nguyên tắc Disney bản UI), `references/director/narrative-structure.md`, `references/director/context-adaptation.md` (nền tảng, accessibility/reduced-motion, hiệu năng)

## Phân loại sức nặng

| Nặng nhẹ | Ví dụ | Duration | Overshoot | Easing |
|----------|-------|----------|-----------|--------|
| Nặng | Modal, overlay | 300–500ms | 0% | Mềm, damping cao |
| Trung | Thẻ, panel | 200–350ms | 3–5% | Vừa |
| Nhẹ | Tooltip, badge, icon | 80–200ms | 5–15% | Nhạy |

## Mẫu thường dùng (tóm tắt)

- **Nhấn nút (Playful):** anticipation scale 0,97 (50ms) → squash [1,04; 0,96] (100ms) → nảy qua 1,02 rồi về 1,0 (spring 200ms); bóng co lại khi nhấn, icon lún 2px. Tổng ~150ms nhấn + 200ms ổn định.
- **Thẻ vào (Premium):** bắt đầu dưới đích 20px, opacity 0, đường đi cong nhẹ (lệch X 10px ở trung điểm), ease-out-cubic; bóng đến sau thẻ 50ms; nội dung fade-in sau 100ms; các thẻ khác mờ xuống 80%.
- **Thành công (Playful):** scale pop ease-out-back + dấu tick tự vẽ + burst hạt nhẹ + fill xanh; tổng 300–400ms.
- **Lỗi (Corporate):** lắc ngang 2–3 lần ±10–15px, ease-in-out, điểm đỏ, **không overshoot** — lỗi phải thấy chắc tay; tổng 300–400ms.

> Thêm mẫu: `references/patterns/entrance-exit.md`, `references/patterns/state-feedback.md`, `references/patterns/ambient-continuous.md`

## Luật chất lượng

**CRITICAL — không bao giờ phá:**
1. Không dùng linear cho chuyển động không gian — luôn có đường cong easing (linear chỉ cho spinner, thanh tiến trình).
2. Không chỉ đổi opacity cho thay đổi trạng thái quan trọng — kết hợp position hoặc scale.
3. Không đi quá 1/3 màn hình mà không có keyframe trung gian.
4. Luôn đủ ba lớp chuyển động — primary + secondary + ambient.

**HIGH — nên theo:** duration khớp loại phần tử (tra bảng); easing theo hướng (ra ease-in, vào ease-out); áp nguyên tắc Disney (nhất là anticipation và follow-through); giữ một personality nhất quán trong cả cảnh/dự án.

> Checklist đầy đủ: `references/reference/quality-checklist.md`

## Troubleshooting nhanh

| Triệu chứng | Nguyên nhân thường gặp | Cách sửa |
|-------------|------------------------|----------|
| Cứng như robot | Easing linear hoặc đường đi thẳng | Thêm đường cong easing + đường đi vòng cung |
| Thấy chậm | Duration dài so với loại phần tử | Tra bảng duration, dùng ease-out |
| Rẻ, phẳng | Thiếu lớp secondary + ambient | Thêm chuyển động bóng đổ + sự sống nền |
| Rối, gây xao nhãng | Quá nhiều phần tử cùng động | Áp luật 1/3, giảm biên độ |
| Vô tính cách | Easing chung chung khắp nơi | Chốt một personality và áp nhất quán |

> Đọc sâu: `references/reference/troubleshooting.md`

## Kiểm trước khi giao

- Đã chạy checklist 8 bước và ghi lại personality + easing chữ ký đã chọn cho dự án chưa?
- Mọi chuyển động không gian đều có easing; không animation quan trọng nào chỉ có opacity.
- Tổng stagger ≤500ms; không cảnh nào phá luật 1/3.
- Bản render cuối (nếu có) đã đối chiếu quality checklist; xuất file đi đường local theo `references/reference/export-and-render.md` — không qua dịch vụ ngoài.

## Điểm agent hay đoán sai

- Dùng một thời lượng (duration) và một easing cho mọi phần tử — thời lượng theo loại phần tử, easing theo hướng vào khác hướng ra.
- Cho mọi thứ chuyển động cùng lúc — luật dàn dựng 1/3 và ngân sách stagger giới hạn số phần tử chuyển động đồng thời.
- Thêm chuyển động trang trí không gắn với cảm xúc hay câu chuyện — chuyển động phải qua ba trụ cột: cảm xúc, câu chuyện, kỹ thuật.
