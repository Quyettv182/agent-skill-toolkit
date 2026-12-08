# NOTICE — Ghi công và giấy phép của skill `ai-video-director`

Skill này là bản thích nghi gộp từ ba repo upstream, đều dưới giấy phép
MIT. Văn bản MIT đầy đủ của từng repo nằm ở các file LICENSE cạnh bên;
bản quyền thuộc về các tác giả gốc, bản thích nghi không đổi giấy phép
và không nhận nội dung dưới đây là sáng tạo của nhà.

## Ba nguồn chính (MIT)

| Nguồn | Tác giả | File giấy phép |
|---|---|---|
| LuoJiangYong/muse-video-skill | Jiang Yong Luo | `LICENSE-muse-video-skill.txt` |
| svenkatreddy/universal-video-skills | svenkatreddy, ghi công dưới bút danh "Smarty" | `LICENSE-universal-video-skills.txt` |
| masonmosen/muse-video-prompt-skill | Mason Mosen | `LICENSE-muse-video-prompt-skill.txt` |

Phần lấy từ mỗi nguồn (chi tiết theo chương ở `SKILL.md` và hồ sơ
`được lưu kèm trong thư viện cá nhân):

- **muse-video-skill**: khung quy trình theo phase + phase-gate,
  Project State (đặc tả), nguyên tắc ảnh tham chiếu thắng chữ mô tả,
  và (ở đợt 3) tiền kỳ sâu, model compiler, routing Seedance/Volcano.
- **universal-video-skills**: ngữ pháp prompt craft, cinematic
  direction, story-and-shots, character-consistency, dialogue-and-audio,
  model adapters, video-qa, đầu sinh Flow/Veo.
- **muse-video-prompt-skill**: triết lý vận hành (CONSTITUTION — file
  này tự ghi công muse-video-skill là nguồn cảm hứng kiến trúc: trung
  tâm mỏng + nạp theo nhu cầu + script xác định; ghi công đó được giữ
  nguyên ở `references/triet-ly-van-hanh.md`), mẫu prompt 6 phần ở lớp
  áp dụng, luật kiểm chứng bằng frame và cơ chế thẻ case tích lũy.
  Mẫu prompt 6 phần của masonmosen ghi rõ tư tưởng gốc thuộc về
  muse-video-skill của LuoJiangYong — ghi công ở cả hai lớp.

## Lớp craft mà universal-video-skills tự khai

README Acknowledgments của universal-video-skills liệt kê các nguồn
nghề mà tác giả của nó học và viết lại; khi thích nghi sâu các chương
tương ứng, ghi công được giữ ở mức tương ứng:

- Mason Mosen (muse-video-prompt-skill, MIT) và Jiang Yong Luo
  (muse-video-skill, MIT) — hai nguồn chính của lô, đã ghi ở trên.
- ImagineVid và Pluviobyte — nguồn tham khảo nghề được universal
  tự khai trong Acknowledgments.
- 0xzgbot/hermes-media-skill-pack (MIT) — nguyên tắc I2V subtraction
  (chỉ mô tả chuyển động, trừ phần ảnh đã có) được ghi ngay trong file
  i2v-prompting của universal; ghi công này giữ nguyên ở
  `references/prompt-craft.md`.
- ndpvt-web/capy-video-gen-skill (MIT) — mẫu QA danh tính bằng
  embedding được ghi trong phần automated identity QA của universal.

## Lớp AGPLv3 — chỉ lấy khái niệm

Phần failure taxonomy (phân loại lỗi) và layered gates (cổng kiểm
theo lớp) trong chương QA (`references/qa-kiem-chung-frame.md`) có
nguồn khái niệm từ **xiaowli/openmontage (AGPLv3)**, qua lời tự khai
của universal-video-skills ("concepts only, no code taken" — chỉ lấy
khái niệm, không lấy mã). Khẳng định mức viết lại đó là của tác giả
universal; cổng 3 của nhà chưa đối chiếu từng câu với openmontage.

Theo quyết định C5 đã duyệt: phần này **chỉ lấy khái niệm và viết lại
hoàn toàn bằng lời nhà** — không sao chép mã nguồn hay văn bản của
openmontage, và không sao chép nguyên văn cả phần văn bản tương ứng
của universal ở những đoạn chạm tới lớp này. Ghi công: khái niệm tham
khảo xiaowli/openmontage (AGPLv3); việc triển khai bằng chữ trong
skill này là bản viết lại độc lập.

## Điều kiện đi kèm không thuộc giấy phép

- Nguồn duy nhất được phép thích nghi là các tarball đã ghim trong
  quarantine của nhà (muse-video-skill `e01a6cf04d`,
  muse-video-prompt-skill `e184502501`, universal-video-skills
  `0c384d3952`); mọi đường cài chính thức của upstream đều bị cấm.
- Điểm nhà cố ý khác upstream: giấy phép của ảnh nguồn/ảnh tham chiếu
  là **điều kiện chặn** khi chọn ảnh (upstream muse-video-skill từng
  ra phán quyết ngược lại trong `free-image-sources.md`). Xem luật
  cứng trong `SKILL.md`.
