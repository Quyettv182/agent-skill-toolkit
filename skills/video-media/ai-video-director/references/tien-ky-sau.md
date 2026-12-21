# Tiền kỳ sâu — vai trò nghề, pipeline chi tiết và scene template

> Nguồn: LuoJiangYong/muse-video-skill (MIT), thích nghi 2026-12-02.
> Chương này giữ kỷ luật cốt lõi; bảng/thư viện đầy đủ ở file chi
> tiết cuối chương — mở đúng vai/thể loại đang làm.

## 1. Vị trí trong skill

**Tiền kỳ sâu cấp dự án** (pre-production): ý tưởng → kịch bản,
phân cảnh, mỹ thuật, âm thanh, hiệu ứng → **Creative Package**
(kịch bản + storyboard + mỹ thuật + prompt, sẵn sàng biên dịch).
Không lẫn: `khung-quy-trinh.md` giữ phase/điều kiện cổng/trường
Project State, chương này giữ ai làm gì trong từng phase;
`story-va-shot-list.md` là tầng dưới (Phase 6); truyện thuần
thuộc `screenwriting`, Writer ở đây chỉ *đóng gói* sản xuất.

**Project State** là mặt đất chung: mỗi vai chỉ đọc phần được
giao, ghi đúng section. Tên trường giữ dạng gốc (`script.scenes`,
`visual_cause`…). Kiểm cổng do agent tự đối chiếu — chưa có mã
kiểm tự động, đừng nói là có.

## 2. Sáu vai và kỷ luật chung

Sáu vai là sáu *chuyên môn*; một agent đóng lần lượt theo phase.

| Vai | Chuyên môn | Phase | Ghi vào |
|---|---|---|---|
| Director | Định hướng, soát, chốt | 1, mọi điểm soát, 7 | `director_notes`, dấu duyệt `_meta` |
| Writer | Cấu trúc, dàn cảnh, thoại, hồ sơ nhân vật | 2, 4 | `script` |
| Art Director | Màu, phong cách, không gian, ngoại hình, thế giới | 3, 3.5 | `visual_dev` |
| DP (Director of Photography — đạo diễn hình ảnh) | Cỡ cảnh, vận động máy, ống kính, sáng | 4 | `cinematography` |
| Sound Designer | Nhạc, hiệu ứng, giọng kể, khoảng lặng | 5 | `sound` |
| VFX (visual effects — hiệu ứng hình ảnh) | Chất liệu, hạt, chuyển cảnh, xếp lớp (compositing) | 6 | `vfx`, `vfx_notes` từng panel |

- **Không nói chuyện ngang**: xung đột qua Director phân xử; không
  vai nào tự sửa đầu ra vai khác.
- **Chỉ đọc đầu vào đã khai báo** (chống "nhiễm"): Writer không đọc
  DP để viết thoại; DP không đọc VFX/Sound; Art Director không đọc
  DP/Sound; VFX không đọc Sound.
- **Director soát duy nhất**; section chưa có `director_approved`
  thì phase sau không tiêu thụ.
- **Tối đa 2 vòng sửa/phase**; **scene template nạp cùng vai**.
- **Nhu cầu mới không chen giữa phase**: "thêm nhân vật" ở Phase 4
  là việc Phase 1 — mở lại vision.

## 3. Director — giữ hướng, giữ cổng

Không làm chi tiết: đặt **vision** (chốt Phase 1), phân brief,
soát, chốt cuối; thoại yếu thì chỉ chỗ yếu trả Writer.

**Vision chốt đủ từng mục trước Phase 2:** tham số cơ bản (tỉ lệ
khung, thời lượng, thể loại, nền tảng, khán giả); tông cảm xúc
(chủ đạo, dạng đường cong, một câu tóm tắt); nếu quảng cáo/thương
hiệu: thương hiệu, sản phẩm, tối đa 3 điểm bán, CTA (call to
action — lời kêu gọi hành động) có/không, giọng thương hiệu;
cảnh/địa điểm (số cảnh, địa điểm + từ khoá không khí, cảnh bắt
buộc/cấm); tham chiếu phong cách (≤5 từ khoá, ≤3 phong cách tránh);
ràng buộc (ngân sách, màu/logo bắt buộc, phần tử cấm,
`director_notes.has_characters`, ảnh tham chiếu đăng ký ngay
`file_registry`). **Nói lại cho người dùng xác nhận** mới chạy
Phase 2; từ đó vision là căn cứ soát — "đẹp nhưng không liên quan
vision" là sai.

**Bốn phán quyết:** APPROVE (đúng vision, tự nhất quán, đủ trường,
không lỗi cứng, phase sau dùng ngay — kiểm đủ năm); APPROVE with
conditions (điểm nhỏ sửa phase sau, ghi điều kiện vào
section/`tuning_notes`); REVISE (hướng đúng, thực thi có vấn đề,
tính 1 vòng); REJECT (lệch vision nền tảng, phạm ràng buộc cứng,
khung sai gốc, hoặc 2 vòng vẫn không đạt — làm lại phase). REVISE
khi lệch thực thi, thiếu trường, mâu thuẫn nội bộ, đúng kỹ thuật
nhưng phẳng ý tưởng.

**Mức nhận xét:** `[CRITICAL]` chặn — sau 2 vòng chưa xong thì
REJECT; `[SUGGESTION]` nâng chất lượng — chưa xong thì APPROVE
with conditions; `[NITPICK]` trau chuốt — không tính vòng, chỉ có
NITPICK thì duyệt kèm ghi chú. Tối đa 3 `[CRITICAL]`/lượt, cần cái
thứ tư thì REJECT. Khuôn: **mức + vấn đề cụ thể → trạng thái mong
muốn → trường phải sửa**; "cảm giác chưa tới" bị cấm.

**2 vòng:** sau lần nộp thứ hai chỉ APPROVE (kèm điều kiện) hoặc
REJECT, không REVISE lần 3. Chỉ lệnh vòng 2 trùng vòng 1 = vai
không hiểu: duyệt kèm điều kiện, ghi sang phase sau. REJECT: làm
lại định hướng rõ hơn, đếm vòng về 0. Director không làm thay vai,
không rà vi mô từng panel, không thêm nhu cầu khi soát, duyệt cũng
nói ngắn vì sao đạt.

**Có nhân vật** (`has_characters = true`): Phase 2 hồ sơ đủ cụ thể
để Art Director dịch hình + Sound suy âm (nhãn suông chưa đạt);
Phase 3 dịch hình trung thành hồ sơ; Phase 4 thoại khớp giọng
(đổi người nói không ai nhận ra là hỏng); Phase 5 dấu ấn âm suy từ
giọng, không đoán ngược ngoại hình.

## 4. Writer

Phase 2 dựng khung, Phase 4 điền thoại/hành động sau khi mỹ thuật
chốt (fast-track gộp một). Đọc vision + `project.*`, Phase 4 thêm
hồ sơ nhân vật của mình + `visual_dev.characters`; ghi
`script.logline/synopsis/structure/scenes[]` và Phase 2
`script.character_bible[]` nếu có nhân vật. Không màu/ống kính/âm
thanh; chưa có truyện đứng được thì giải quyết ở `screenwriting`.

**Cấu trúc theo `project.tone` + `project.duration_est`** (lai
được, ghi cấu trúc chính; mỗi cấu trúc có công thức logline):
ba hồi (≥60s, 25/50/25); hành trình người hùng (≥3 phút; 30s chỉ
5 bước đầu, 60s tới thử lửa); montage (sản phẩm 15–30s, không
nhân quả); vấn đề–giải pháp (demo 15–60s, 20/20/30/20/10, chữ V);
đảo ngược (30–60s, 40/20/30/10); leo thang cảm xúc (30/40/20/10).

**Logline** một câu, bốn yếu tố chủ thể + hành động (động từ dẫn
đầu) + xung đột + cái giá; khuôn "Khi [chủ thể] đối mặt [xung
đột], [chủ thể] buộc phải [hành động], nếu không [cái giá]". Kiểm
năm: một hơi đọc, đủ bốn yếu tố, cấm "đây là câu chuyện về…", có
móc, khớp `project.tone`.

**Dàn cảnh theo nhịp cảm xúc:** mỗi cảnh trả lời "đẩy truyện thêm
cái gì" (`narrative_function`), không được thì gộp/cắt Phase 2.
Đường cong khung: hook 0–15%, dựng 15–50%, rẽ 50–60%, đỉnh
60–85%, hạ 85–100% (dư âm/CTA, không nhồi thông tin mới); mỗi cảnh
ghi cường độ 1–10; template có đường cong riêng thì template thắng.

**Thoại chặn bởi mật độ:** quảng cáo 15s 0–2 câu/1 câu kể, 30s
2–4/2, 60s 4–8/3–4; kể chuyện ≤6 câu/cảnh, câu ngắn. Kỹ thuật:
hành động thay tuyên bố (≥1/3 câu), `[SILENCE: N giây]` thiết kế
lặng, hàm ý thay nói thẳng (cấm "tốt nhất/số một/dẫn đầu"),
`[PACE: fast/medium/slow]`. Thoại phải **phân giọng được** khi che
tên, suy tuổi/tính cách/xuất thân; câu đầu mỗi nhân vật lộ chiều
nổi bật nhất; lệch giọng khi biến đổi lớn rồi quay về. Thực thi
thoại/phụ đề/mix: `references/thoai-va-am-thanh.md`.

**`character_bible` là nguồn sự thật duy nhất** (Phase 2):
`identity` = archetype + nét riêng, tính cách, xuất thân, động
lực, khiếm khuyết, role arc; `voice` = kiểu nói, tốc độ, câu cửa
miệng (không có cũng là dữ kiện), chất giọng. Art/Writer/Sound suy
từ đó, không suy ngược; không trường rỗng. Lỗi: logline tính từ,
thoại đọc lại hình, cảnh không chức năng, cảm xúc một màu.

## 5. Art Director, DP, Sound, VFX

**Art Director (3, 3.5)** quyết định hướng nhìn thấy; DP thực thi
(Art nói "ấm", DP nói "5600K + gel ấm"). Đọc vision, `project.*`,
logline, scenes, character_bible; ghi `visual_dev.palette[]/
style_direction/style_refs/scene_composition[]/characters[]/
world_building`. Đầu Phase 3 kiểm `file_registry`: đã có ảnh tham
chiếu thì trích dẫn tên logic, không mô tả lại ngoại hình bằng chữ
(`references/prompt-craft.md`).

**`visual_cause` luật cứng:** nhãn cảm xúc phải dịch thành nguyên
nhân thị giác (sáng từ đâu/hướng/nhiệt màu/cường độ/khí quyển/
phần khung nuốt tối) — "ngột ngạt" → "cam bụi từ thấp qua hạt lơ
lửng, xanh đen nuốt nửa trên, vệt chân trời cam sẫm ở đáy". Bảng
màu **riêng từng cảnh** (chính+phụ+nhấn kèm `visual_cause`), màu
chính các cảnh lệch ≤30° vòng màu, chốt **hex** (không hex chưa có
bảng màu; bảng ánh xạ cảm xúc→màu ở file chi tiết).
`scene_composition` đủ bốn: bố cục ba lớp, đạo cụ cốt lõi (vai
trò neo/biểu tượng/manh mối + chất liệu + vị trí), trọng tâm
1/2/3 + đường mắt, chiến lược chiều sâu. Art chốt *vật nào* trọng
tâm, DP chốt *cách nào*. Phong cách chọn một chính trong sáu
(Minimalist, Cyberpunk, Warm-Cinematic, Cold-Dystopian,
Dreamy-Surreal, Gritty-Realism), kiểm khớp tông. Nhân vật dịch
`identity` → `visual_profile` + `wardrobe`, `distinguishing_marks`
từ khiếm khuyết/xuất thân, `character_id` khớp hồ sơ; nhất quán
tầng sinh ở `references/nhat-quan-nhan-vat.md` — **nói thẳng: giữ
mặt AI kể cả IP-Adapter (điều hợp ảnh tham chiếu) ~70–80%, không
hứa 100%**. Sci-fi phủ `world_building` (nguyên tắc thị giác, công
nghệ qua hình, kiến trúc, tự nhiên–nhân tạo, mô-típ lặp, danh sách
cấm). Lỗi: không hex; một bảng cả video; phong cách xung đột tông;
nhân vật suông; màu không không gian; đạo cụ mỗi vai một kiểu;
tính từ không `visual_cause` (bắt đầu tiên soát Phase 3).

**DP (Phase 4, sau Writer)** đọc vision, scenes, `visual_dev.*`,
ghi `cinematography.*`; từ vựng ở `references/ngon-ngu-camera.md`.
**Sáng:** một nguồn chính trước, nguồn khác bổ sung và có động cơ
nhìn thấy trong cảnh (lighting motivation). Key bên-trước 30–45°
100%, fill đối diện 25–50%, rim sau 50–75% tách nền; tương phản
1:8+ kịch tính, 1:2 mềm; ghi loại/vị trí/cường độ/nhiệt màu K/động
cơ/tỉ lệ/practical lights. Chất liệu đổi sáng: mờ → mềm nguồn lớn;
bóng/kim loại → kiểm phản chiếu; trong/mờ → sáng sau/bên-ngược;
tối thấm sáng → bắt buộc rim; trang phục gần màu cảnh tách bằng
rim/nhiệt màu. **Bố cục** thực hiện trọng tâm đã chốt: một phần
ba, đối xứng, đường dẫn, khung trong khung, khoảng trống âm, góc
thấp/cao, nghiêng 5–15°, one-take; thể hình đổi góc (cao gầy thấp
dưới thắt lưng, thấp đậm ngang mắt/hơi cúi); `distinguishing_marks`
insert shot lần đầu + điểm rẽ. **Vận động có lý do + tốc độ:**
static; theo người Steadicam/handheld; dolly in >2 m/s lo âu,
~1,5 bình thường, <0,5 kính sợ, dolly out xa cách; drone quy mô;
truck/pan bề rộng; pan/tilt chậm 5–15°/giây, nhanh >30°/giây.
Lỗi: cắt nhanh thói quảng cáo; nhiều nguồn không động cơ; vận
động không lý do; một cỡ cảnh; sáng ấm cho tông lạnh (trả Director).

**Sound (Phase 5)** thiết kế nghe, không sản xuất âm cuối. Đọc
scenes, tone, character_bible, `visual_dev.*`; ghi `sound.*`. Nền
âm suy từ địa điểm vision. **Lớp âm: nền ≈60% > nhạc ≈25% > thoại
≈10% > hiệu ứng điểm ≈5%** — nền trước nhạc. Nhạc chọn/lai kèm
tempo BPM + nhạc cụ (thư viện + từ khoá tra ở file chi tiết);
không nhạc cũng hợp lệ (nền thuần, môi trường nhạc hoá, nhịp cơ
thể). Hiệu ứng theo lớp Foley/Hard/Ambience/Design/UI/nhạc hoá,
bản đồ từng cảnh; Design SFX chỉ nút then chốt. Dấu ấn âm nhân vật
suy từ `voice`, không ngược ngoại hình; đầu trình đầy đủ, sau mảnh
dấu ấn. Giọng kể `sound.narration` đủ tham số; thường có quảng
cáo/demo/thương hiệu, không logo, tuỳ sci-fi; ≤1 câu/10s hình, kể
cái hình chưa nói, ~3 câu chừa thở 2–3s. Lặng vào
`sound.silence_usage`: vi mô 0,5–1s ≥1/cảnh, nhịp 2–4s ≥1/video,
giữ 5–10s tối đa 1, nổ–lặng 2–3s. Không chỉ định bài nhạc cụ thể
(bản quyền/ngân sách của người dùng). Lỗi: nhạc phủ kín; kể đọc
lại hình; hiệu ứng rải đều; quên nền; nhân vật chung phương án.

**VFX (Phase 6)** ghi `vfx_notes` panel + `vfx.techniques/
transitions/materials`; không động sáng, âm hiệu ứng của Sound.
Chất liệu bằng hành vi bề mặt + roughness/metalness/transparency
+ từ khoá prompt (thư viện ở file chi tiết). Chuyển cảnh theo quan
hệ hai cảnh, mọi khớp có tên: liên tục hard cut; nhảy thời gian
ngắn dissolve, dài fade; nhảy không gian cùng chủ đề match cut;
logo rò sáng/hạt hội tụ; sci-fi glitch/hologram; lên đời morph;
chấn động chớp trắng. Phán đoán phần tử: tư liệu thật có quyền →
nền thật; không tồn tại → sinh model; trừu tượng → sinh+ghép;
logo/chữ/UI → lớp ghép hậu kỳ riêng, không nướng hình sinh. Xếp
lớp: nền → hạt môi trường → chủ thể → hiệu ứng chủ thể → UI/chữ →
tiền cảnh → màu toàn cục (LUT) → hoàn thiện; `vfx_notes` ghi lớp
chạm. Lỗi: chất liệu không tham số; hạt đều hoàn hảo; hologram
quá hoàn hảo; sinh–ghép không kế hoạch; nhận âm hiệu ứng.

## 6. Hai pipeline

**Default:** Phase 1 phỏng vấn vision (video tham chiếu mổ trước
mục 9; case nạp thẻ; `has_characters` có `true`/không `false`/chưa
rõ để trống; ảnh `file_registry`; nói lại chờ xác nhận; không giới
hạn vòng). Phase 2 Writer → soát (REJECT thường = vision viết lại).
Phase 3 Art → soát trung thành danh tính. Phase 3.5 định kiểu có
điều kiện: không đường sinh ảnh thì ghi rõ bỏ qua + lý do; chốt
model trước lần sinh đầu; 2–3 cảnh đại diện (bắt buộc mở + rẽ/đỉnh)
moodboard/cảnh, nhân vật mặt+toàn thân cùng màu cảnh; ảnh đăng ký
`file_registry`, khái niệm không thay neo gốc người dùng; trình
đúng hướng → 4 / chỉnh đúng chiều Phase 3 (≤2 vòng) / bỏ qua chỉ
khi nằng nặc kèm cảnh báo làm lại 4–5 nếu lệch ở 6; **báo số ảnh +
chi phí, chỉ sinh khi đồng ý** (cổng tiền `SKILL.md`). Phase 4
Writer thoại/phụ đề khớp nguyên văn (hoặc ghi viết lại; phụ đề
thiết kế viết tay) → DP; soát nhịp/ống kính/giọng/phụ đề. Phase 5
Sound + chốt tuyến âm (native model/sinh ngoài/không/lai ghi rõ)
vào Project State. Phase 6 cảnh 1–3 panel, dữ kiện đúng section,
phụ đề gắn panel, VFX ghi chú; **hỏi riêng có sinh ảnh panel
không**, không tự quyết; ảnh đăng ký first frame + `refs_used`; ảnh
thực địa dưới **giấy phép chặn**, thiếu thì xin bổ sung hoặc sinh
moodboard nói rõ lệch. Phase 7 kiểm dấu duyệt + checklist QA
(`references/qa-kiem-chung-frame.md`) + lắp gói/`tuning_notes` →
cổng dưới. Phase 7.5 biên dịch xác định, không vòng sáng tạo (sửa
phase gốc rồi biên dịch lại), xem trước xác nhận lần hai,
INSUFFICIENT **dừng toàn bộ** (`references/model-compiler.md`).
Phase 8 chỉ thực đơn hạ nguồn + ước tính, không thực thi.

**Cổng Phase 7, bốn lựa chọn, không mặc định thời gian** (mặc
định 30s gốc đã bỏ). Nói rõ: xác nhận *nội dung phân cảnh*, xem
trước không phải chất lượng cuối; ảnh xác nhận đi thẳng biên
dịch. **A** xác nhận, khoá storyboard → 7.5. **B** sửa chữ/thứ tự/thời lượng/`tuning_notes` tại chỗ
(không vận động/màu/cấu trúc) → xem trước lại. **C** sinh lại hình
panel chỉ định (cảnh báo panel kề lệch phong cách) → xem trước lại.
**D** đổi vận động/màu/cấu trúc → quay lui đích Phase 3/4/5/6 **giữ
phần không ảnh hưởng**, chạy xuôi lại Phase 7.

**Fast-track** giữ Director/Project State/cổng tiền/giấy phép. Xét
khi ≥2/4: cảnh ≤2, không nhất quán nhân vật, muốn nhanh, brief đủ.
Chặng A gộp 2+3+4 song song chỉ đọc vision, soát một lần, sửa ≤1
vòng; chặng B gộp 5+6+7, panel 1–2/cảnh; Phase 1, 7.5 giữ; 3.5
không kích hoạt. Nói rõ đánh đổi (mất soát riêng, moodboard,
storyboard thưa, xuất chỉ gói dữ liệu). Hạ cấp default khi soát A
>3 điểm sửa, đòi sửa >1 vòng, hoặc thêm nhu cầu giữa chừng.

## 7. Scene template — giải phẫu

Thông số mặc định một loại dự án, nạp kèm vai khi `scene_type`
chốt Phase 1. Bảy khối: đặc trưng; 4–5 tham số khác biệt đối
chiếu; 2–4 lĩnh vực chuyên biệt; thông số vai (sáng/đường cong/
mật độ âm/hình ảnh); mẫu prompt + ví dụ; ≥3 cạm bẫy thật; thứ tự
ưu tiên vai. Viết đo được, khoảng số cụ thể. Custom: đủ bảy khối
trước khi dùng, lưu tái dùng.

## 8. Bốn template — thông số chốt

**studio-ad** 15–90s, hình 70/thoại 20/chữ 10, DP>Art>Director:
kiểm soát sáng 100%, máy 360°, diễn xuất cốt lõi. Sáng mềm lớn,
1:2–1:4, 5600K (3200K ấm), fill 25–50%, rim 50–75%, nền thương
hiệu khớp mã. Máy: hero 25–30%, 45° 15–20%, đặc tả 20–25%, sử dụng
15–20%, hạ cánh 5–10%. Diễn 1–3 người, nhìn sản phẩm>máy>xa, thẳng
máy ≤20%, động tác chậm 20%; sản phẩm 40–60% khung, lệch sắc ≤20°,
nền bão hoà dưới sản phẩm.

**product-demo** 15–120s, tính năng 3–8s, hình 60/UI 20/kể 20,
Writer>DP>VFX>Director: sản phẩm 40–60%, **ánh xạ tính năng→cú
máy một-một** (1–2 cú/tính năng), A/B-roll 15s 85/15, 30s 70/30,
60s 60/40, ≥90s 50/50, CTA điểm rơi (15s: 12–15; 30s: 25–30; 60s:
mềm 25–30 + cứng 55–60, cứng bắt buộc), khuôn vấn đề–giải pháp/
tham quan tính năng/một ngày cùng sản phẩm. Sáng nhiều nguồn nhỏ
1:2–1:3 5600K, tiền cảnh cấm che, lệch sắc ≤15°, hero ≥50%, đặc tả
≥70%, hạ cánh 30–40%.

**Dọc 9:16 trọn pipeline thuộc `ad-video-automation`**.

**logo-animation** 3–10s (3 chuẩn/5 kể/8 cốt), hình 100% không
thoại, VFX>Art>Sound: logo 50–70%, **chất liệu là thông tin** (kính
trong suốt, kim loại vững, lỏng biến đổi, hạt dữ liệu, neon trẻ,
mực truyền thống), màu thương hiệu khớp chính xác. Kích hoạt
0–30%, thành hình 30–70%, khẳng định 70–100% **giữ tĩnh 1–2s**; tối
thiểu 3s, chặng ≥0,5s; nhiều màu nền thuần đen/trắng, trắng nền
tối có kết cấu, neon nền gần đen; hit âm khớp thành hình; **dễ đọc
logo cao nhất**.

**sci-fi** thường ≥60s, môi trường 50/nhân vật 25/công nghệ
15/thoại 10, Art>VFX>DP>Writer: cốt lõi **có quy luật**. Tuyên bố
công nghệ (kỷ nguyên, 1–3 công nghệ định nghĩa, lộ/ẩn, năng lượng,
di chuyển, liên lạc, chữa trị) + checklist nhất quán sáu mục trước
Phase 4 (năng lượng, kênh thông tin, không công nghệ ma thuật,
kiến trúc khớp, quan hệ người–công nghệ, không đồ cổ lạc). Lạ hoá
(alienation) bảy đòn: trời khác, tỉ lệ sai người <5%, chân trời
khác, trọng lực lạ, sáng không từ trên, hạt bay bắt buộc, thực vật
lạ; mức 1/2 mặc định/3 giữ cả dự án. Sáng đáy/bên 1:8–1:16 nhiệt
hỗn hợp, nền âm cực cao, lệch sắc tới 45°, mòn/gỉ/bụi/scanline;
cyberpunk = "công nghệ cao, đời sống thấp"; không trầm trồ công
nghệ thường ngày.

## 9. Mổ video và lập case

**Chỉ phân tích video người dùng cung cấp/có quyền cung cấp.** Hai
lần thử hợp lệ không được thì dừng, xin file/nguồn thay thế, không
đường vòng.

Mổ Phase 1: chuẩn bị codec/dung lượng → hai lượt phân tích →
frame/bảng mổ (nháp) → hiệu chuẩn người dùng → tóm tắt sáu nhóm
vai, xác nhận lấy/bỏ → ghi `reference_analysis`.
Chỉ suy prompt *tương đương*, **không khôi phục/trình bày như
prompt gốc**.

Lập case (`references/triet-ly-van-hanh.md`): chuẩn bị → hai lượt
đối chiếu frame → frame bằng chứng → thẻ/hồ sơ → đăng ký thư viện.
Ứng viên ≥3 phút lý tưởng, 1:30–2:59 được, 1:00–1:29 cần bối cảnh,
<1 phút bỏ trừ ghép đôi so sánh. Hồ sơ đầy đủ: năm chiều vai, ≥12
kỹ thuật phân biệt, hex, "áp dụng thế nào", thương mại thêm chiến
lược sáng tạo; không đạt giữ thẻ.

**Codec/dung lượng đã đo:** AV1 lỗi 413 (15,7 MB lỗi, H.264 30,2 MB
qua) và 400 kể cả 6–8 MB — không phải giới hạn mô hình. **AV1
chuyển H.264 trước mọi thử** (720p CRF 26). H.264/HEVC <30 MB trực
tiếp, 30–50 MB 720p/CRF 26, >50 MB 480p/CRF 30, 413 lùi tầng
(truyền phình ~+33%); >60s giảm phân giải+tăng CRF. Chuyển mã/trích
frame việc `ffmpeg-skill`. Chỉ frame thì mù lời kể/nhạc/thời điểm
chữ/âm hiệu ứng (case thật sai "không lời kể", sót ~40% cảnh): bổ
sung dữ kiện kèm video + cờ "chưa rà soát đầy đủ". Hallucination
(bịa chi tiết) phòng hai lượt + frame; không xác nhận được không
vào case.

## 10. Điểm hay đoán sai

- Thay chương này cho shot-list/ngược lại.
- Nhãn cảm xúc không `visual_cause` (bắt đầu tiên soát Phase 3).
- Coi mổ video là khôi phục prompt gốc; tin một lượt chưa đối
  chiếu frame.
- Chạy studio-ad/product-demo thay pipeline dọc `ad-video-automation`.
- REVISE lần ba; tự quyết cổng Phase 7; khoá gói ≠ quyền chạy lệnh
  tốn phí (`SKILL.md`).
- Lấy video bằng đường vòng.

## Detail Files

Mở bằng `muse.read` đúng việc đang làm.

- `references/tien-ky-sau-vai-tro-director-writer.md` — mục 2–4 đầy đủ; đóng Director/Writer.
- `references/tien-ky-sau-my-thuat.md` — mục 5 đầy đủ (màu+hex, không gian, phong cách, dịch nhân vật); đóng Art Director.
- `references/tien-ky-sau-dp.md` — mục 6 đầy đủ (sáng, bố cục, vận động); đóng DP.
- `references/tien-ky-sau-am-thanh-vfx.md` — mục 7–8 đầy đủ; đóng Sound/VFX.
- `references/tien-ky-sau-pipeline.md` — mục 9–10 đầy đủ; chạy pipeline.
- `references/tien-ky-sau-template-studio-ad.md` — mục 11.1; `scene_type = studio-ad`.
- `references/tien-ky-sau-template-product-demo.md` — mục 11.2; `scene_type = product-demo`.
- `references/tien-ky-sau-template-logo-animation.md` — mục 11.3; `scene_type = logo-animation`.
- `references/tien-ky-sau-template-sci-fi.md` — mục 11.4; `scene_type = sci-fi`.
- `references/tien-ky-sau-template-moi.md` — mục 11.5; tạo scene type custom.
- `references/tien-ky-sau-case-video.md` — mục 12 đầy đủ; lập case từ video.
