# GHI CHÚ CỦA NHÀ (đọc trước khi dùng) — assets/pronounce.py

Nguồn: file `app/backend/tts/pronounce.py` trong app stickman-video-studio
của duykhanhit, repo `duykhanhit/stickman-video-studio`, bản ghim commit
`ed3e172fdd549c483c7b0f5249f9770ae9dcd92a`. Giấy phép MIT (Copyright (c)
2026 Duy Khánh) — văn bản đi kèm ở `../LICENSE`.

Bản chép giữ **nguyên văn byte-for-byte** (kể cả docstring và chú thích của
tác giả): SHA-256 của bản chép tại thời điểm chép (2026-12-02) là
`b0f77d78c6f033042f6a5b3f75da2231d5033514d32ddfcb919c6f62d93351cf`, khớp
với file nguồn trong bản quarantine đã qua cổng 2+3. Ghi chú này nằm ở file
cạnh bên thay vì chèn vào đầu file `.py` chính là để bản chép giữ nguyên
hash đó — kiểm lại bằng `sha256sum assets/pronounce.py` trước khi đồng bộ
với upstream lần sau.

Việc của nó: lớp phiên âm xác định trước TTS — `spoken()` đổi lời tiếng
Việt lẫn từ tiếng Anh/tên riêng/chữ viết tắt/số sang cách người Việt thật
sự đọc (theo từ điển ba lớp), `restore()` gộp mốc thời gian của bản đã
phiên âm về đúng từng từ của lời gốc. Cách gọi đúng và toàn bộ kỷ luật nằm
ở `../SKILL.md`; lớp sinh từ điển bằng AI nằm ở
`../references/tu-dien-ai.md`.

Điều kiện và giới hạn phải biết trước khi dùng:

- **Không sửa trực tiếp vào thân file này.** Mọi tuỳ biến đi qua tham số
  `user` của `spoken()` (đúng thiết kế của upstream). Nếu bắt buộc phải vá
  lỗi trong thân file: ghi mục vá (ngày, dòng, lý do) vào `../SKILL.md`
  trước, để lần đồng bộ upstream sau diff được.
- `restore()` có móc `from . import common` *bên trong thân hàm* — giữ
  nguyên như vậy có chủ đích. Phía nhận phải cung cấp một module `common`
  tương thích (đặt cạnh file này trong package của pipeline) có năm nhóm
  hàm theo "hợp đồng phía nhận" ở `../SKILL.md`, hoặc tự xử lý mốc thay
  cho `restore()`. Chạy `spoken()` một mình thì không cần `common`.
- File này không chứa credential nào và không đọc file cấu hình nào; từ
  điển người dùng là dữ liệu của pipeline nhà truyền vào qua tham số, không
  bao giờ đọc `config.json` của app gốc.
