# Baseline và audit tăng dần

> Bổ sung 2026-12-11, thích nghi khái niệm từ cloudflare/security-audit-skill
> (Cloudflare, Inc., MIT, commit `b76cf16b`) — viết lại bằng lời nhà, script
> `scripts/baseline.py` là bản nhẹ tự nhà, không chép code upstream.
> Hồ sơ: được lưu kèm trong thư viện cá nhân

## Khái niệm

Một lần rà toàn repo đắt. Baseline biến nó thành tài sản dùng lại: sau lần rà
đầu, ghi lại **hash nội dung từng file trong phạm vi** kèm **danh sách finding
đã biết** (id bền, file, dòng). Lần rà sau:

- Chỉ đọc kỹ phần đã đổi (file đổi/thêm/xoá so với baseline) cộng ngữ cảnh
  cần để trace luồng dữ liệu chạm vào phần đã đổi.
- Finding đã biết trong file không đổi **không báo lại** — nhắc id của nó
  trong mục độ phủ là đủ.
- Finding đã biết trong file đã đổi: kiểm nó còn tồn tại không, và thay đổi
  có làm nó **nặng thêm** không — nặng thêm thì báo cáo lại như finding mới
  kèm id cũ.
- Rà một diff/branch thì cùng nguyên tắc: lỗi baseline đã biết mà diff không
  chạm tới không chặn cổng rà; lỗi diff giới thiệu, hoặc lỗi cũ diff làm
  nặng thêm, vẫn báo như thường.

**Giới hạn phải nói thẳng: baseline là sổ sách, không thay phán quyết của
reviewer.** File không đổi không có nghĩa là an toàn — nó chỉ có nghĩa là
lần rà trước đã nhìn nó ở trạng thái này. Finding bị sót ở lần rà đầu sẽ bị
baseline "đóng dấu" là vùng đã soát; vì vậy audit tăng dần chỉ dùng khi lần
rà đầu đủ kỹ, và định kỳ vẫn cần một lần rà toàn repo mới (khi kiến trúc đổi
lớn, khi có lớp tấn công mới, hoặc khi baseline quá cũ). Script chỉ chỉ chỗ
đã đổi; kết luận an toàn/nguy hiểm là của người rà.

## Dùng script của nhà

`scripts/baseline.py` — Python stdlib thuần, không mạng, không chạy code của
repo đích, không đi theo symlink (ghi đích của symlink thay vì đọc xuyên).

```bash
# Sau lần rà đầu: tạo baseline (findings là JSON list, mỗi mục có id/file/line)
python3 scripts/baseline.py create <thư-mục-phạm-vi> \
    --out <nơi-lưu>/baseline.json --findings <findings.json>

# Lần rà sau: liệt kê phần đã đổi + finding đã biết trong file đã chạm
python3 scripts/baseline.py check <thư-mục-phạm-vi> \
    --baseline <nơi-lưu>/baseline.json          # thêm --json nếu cần máy đọc
```

- Để baseline **ngoài** cây được rà (thư mục báo cáo của dự án) — để trong
  cây thì chính nó và file findings cũng bị băm và luôn "đã đổi".
- Script bỏ qua `.git`, `node_modules`, `target`, `.venv`, `__pycache__`.
  Phạm vi rà hẹp hơn cây thư mục thì trỏ `root` vào đúng phạm vi đó, và ghi
  phạm vi vào báo cáo như thường lệ.
- Sau mỗi lần rà tăng dần, tạo baseline mới thay baseline cũ (finding đã sửa
  thì bỏ khỏi danh sách, finding mới thì thêm vào) — baseline luôn là ảnh
  chụp của lần rà gần nhất, không phải sổ tích luỹ vô hạn.
- Id finding phải bền qua các lần rà: giữ nguyên id cũ cho lỗi còn tồn tại,
  không đánh số lại — đó là cách người đọc đối chiếu hai báo cáo.
