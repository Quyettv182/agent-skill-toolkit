---
name: "sam2-object-tracking"
description: "Sinh mask (mặt nạ — lớp đánh dấu vùng vật thể trong khung hình) bám theo vật thể qua video bằng SAM 2 bản ghim của Meta: chấm điểm/kéo khung ở một keyframe rồi để mô hình lan mask ra toàn đoạn clip, xuất dãy PNG mask theo từng vật thể kèm manifest truy vết. Dùng cho rotoscoping tự động (tách chủ thể khỏi nền theo từng khung hình) trong editor video như editor của nhà và pipeline phim vẽ bằng code. Chỉ là kỷ luật vận hành + script keo của nhà quanh thư viện ghim — chạy thật chỉ trong lượt thử cô lập được duyệt riêng."
---
# SAM 2 — sinh mask bám vật thể cho video

> **Credits:** facebookresearch/sam2 (Apache-2.0)

Skill này vận hành **SAM 2** (Segment Anything Model 2, mô hình phân đoạn của Meta)
để sinh **mask** bám theo vật thể trong video. Mask (mặt nạ) là lớp đánh dấu vùng
vật thể trong khung hình — một ảnh đen/trắng song hành, phần trắng là vật thể,
phần đen là phần còn lại — để khâu xử lý phía sau (thay nền, xoá vật thể, gắn
hiệu ứng riêng lên chủ thể, làm mờ nền) chỉ tác động đúng vùng đã khoanh. Việc
tách chủ thể khỏi nền theo từng khung hình trong hậu kỳ phim có tên nghề là
**rotoscoping**; SAM 2 tự động hoá đúng việc đó: người dùng chỉ chấm điểm hoặc
kéo khung quanh vật thể ở **một** khung hình (keyframe), mô hình tự bám theo
vật thể và sinh mask cho mọi khung hình còn lại của đoạn clip.

Skill **không chứa mã của Meta**: thư viện `sam2/` (~6.700 dòng) được dùng nguyên
dạng ở bản ghim (mục 3) và được gọi từ script keo tự viết của nhà trong
`scripts/`. Skill gồm kỷ luật vận hành, hợp đồng dữ liệu, cổng chất lượng và mã
keo — không phải một bản fork phải tự bảo trì.

## 1. Khi nào dùng, khi nào không

Dùng khi:

- Cần mask **bám vật thể qua video**: chủ thể di chuyển mà vùng khoanh phải đi
  theo — ca chính là ô "masks" còn thiếu của **editor nhà** (đợt 8 mới có mask
  hình học do người dùng đặt hình dạng, chưa có mask tự bám vật thể).
- Cần tách vật thể/bám vùng qua nhiều khung hình cho pipeline phim vẽ bằng
  code: thay nền, gắn hiệu ứng theo vùng, làm mờ riêng một vùng.
- Cần mask của **một vật thể được chỉ định** trên ảnh tĩnh (predictor ảnh tĩnh)
  để duyệt ở keyframe trước khi lan ra video.
- Cần lớp hiệu ứng theo vùng trên một khung hình mà không có prompt tay:
  bộ sinh mask tự động (automatic mask generator) của thư viện khoanh mọi vật
  thể trong khung để chọn. Đây là mảng phụ — đường chính vẫn là prompt ở
  keyframe rồi lan theo video.

Không dùng khi:

- Tách nền **ảnh tĩnh** kiểu "bỏ nền của tấm ảnh này" (một lớp tiền cảnh duy
  nhất, không chọn vật thể, không có thời gian): đó là việc của **rembg**. rembg và SAM 2 kề nhau, không thay nhau.
- Ghép/xuất phim từ dãy mask: SAM 2 dừng ở dãy PNG mask; việc dùng mask để
  thay nền, ghép hiệu ứng, xuất bản thuộc `ffmpeg-skill` ở khâu sau.
- Chạy SAM 2 qua node trong ComfyUI: đó là lớp 2 ở tầng B (mục 7), chưa được
  phép cho tới khi gói node qua cổng riêng.
- Huấn luyện/fine-tune mô hình: ngoài phạm vi, chỉ mở khi cổng chất lượng
  (mục 6) thất bại và người dùng duyệt riêng.

## 2. Quy trình chuẩn

1. **Cắt đoạn ngắn.** Xử lý theo từng đoạn clip ngắn (vài giây tới ~10 giây một
   đoạn): trạng thái lan mask phình bộ nhớ GPU theo độ dài video. Đoạn là đơn
   vị chạy, đơn vị kiểm và đơn vị làm lại.
2. **Chấm prompt ở keyframe.** Với mỗi vật thể: ghi vật thể (obj_id), khung bắt
   đầu, và gợi ý chấm — điểm thuộc vật thể (nhãn 1), điểm nền (nhãn 0) hoặc
   khung bao (box) — vào file prompt JSON theo mẫu ở `scripts/sam2_mask_theo_lo.py`.
3. **Duyệt mask keyframe trước.** Chạy predictor ảnh tĩnh trên khung bắt đầu,
   nhìn mask sinh ra: sai thì sửa prompt ngay ở khung này, đừng lan cả đoạn
   rồi mới phát hiện.
4. **Lan ra đoạn.** Chạy script keo: nạp đoạn, nạp prompt, lan mask ra mọi
   khung hình, xuất PNG mask theo từng vật thể.
5. **Kiểm mask.** Chạy `scripts/kiem_mask.py`: đếm khung mask rỗng, bắt mask
   "nhảy" bất thường giữa hai khung kề. Đoạn rớt kiểm thì xử lý theo
   `references/loi-lan-mask-va-cach-xu-ly.md` (chấm thêm prompt ở khung giữa,
   tách đoạn ngắn hơn, hoặc leo biến thể) — không bàn giao mask chưa kiểm.
6. **Bàn giao.** Đầu ra là thư mục PNG mask đặt tên theo số khung + một
   `manifest.json` (mục 5). Editor phía nhà nạp dãy PNG như một lớp tài sản
   của clip; khâu ghép hiệu ứng/xuất phim là của ffmpeg.

## 3. Năm điều kiện đứng — kỷ luật cứng, không thương lượng

Đây là điều kiện từ cổng 1–3 của nhà, chép thành luật của skill. Vi phạm bất kỳ
điều nào thì dừng và báo, không tự nới.

1. **Ghim bản.** Thư viện chỉ chạy ở đúng commit
   `2b90b9f5ceec907a1c18123530e92e794ad901a4` của `facebookresearch/sam2`.
   Tarball đối chiếu nằm ở `được lưu kèm trong thư viện cá nhân
   SHA-256 `1f2fbfad3ffa38110368abac76c6ef9df9c282a66d5c2807bc94abf4d2fb30f8`.
   Upstream im lặng từ 2024-12-16 — không tự cập nhật, không cài từ nhánh
   `main` trôi (ô cài Colab trong notebook của upstream trỏ `main`: cấm dùng
   nguyên văn). Nâng bản là lượt riêng có duyệt.
2. **Trọng số.** Chỉ dòng **SAM 2.1**; chỉ tải từ CDN chính thức của Meta
   (`dl.fbaipublicfiles.com`, danh sách ở `references/tai-va-doi-chieu-trong-so.md`)
   hoặc repo Hugging Face chính thức của facebook. Tải xong ghi SHA-256 ngay
   và **đối chiếu chéo hai kênh** — upstream không công bố checksum, hai kênh
   lệch nhau là dừng. Coi mọi file `.pt` là **pickle không tin cậy** (định dạng
   có thể nhúng mã chạy khi nạp): chỉ nạp trong lượt thử cô lập được duyệt
   riêng hoặc môi trường sản xuất đã được duyệt của dự án; không nạp file
   `.pt` từ nguồn thứ ba, kể cả bản "đóng gói lại cho tiện". (Đường nạp chính
   của thư viện dùng `weights_only=True` là chế độ an toàn; một điểm nạp trong
   `hieradet.py` không kèm cờ này — kỷ luật nguồn ở điều này khoá nó.)
3. **Không cài trên máy Muse.** Không `pip install`, không biên dịch CUDA
   trên máy chạy phân tích này. Cài đặt chỉ xảy ra ở môi trường thử/máy đích
   theo công thức ở mục 4.
4. **Giấy phép.** Mọi bản sao mã chép vào sản phẩm phải giữ nguyên `LICENSE`
   Apache 2.0 (file kèm skill này) + thông báo bản quyền Meta. Apache cho
   phép dùng thương mại nên **không cần quyết định giấy phép riêng kiểu GPL**
   như ComfyUI — điểm này đã kiểm chứng ở cổng 1–3, lúc build không phải dừng
   lại hỏi. Điều kiện phụ: mặc định nhà dùng `SAM2_BUILD_CUDA=0` nên không
   chép file `.cu`; chỉ khi môi trường chạy thật biên dịch extension CUDA và
   chép `sam2/csrc/connected_components.cu` thì `LICENSE_cctorch`
   (BSD 3-Clause, để sẵn tại `references/LICENSE_cctorch`) phải đi kèm.
5. **Vận hành.** Xử lý theo từng đoạn clip ngắn; leo biến thể theo nhu cầu
   thật: tiny → small → base_plus → large (mục 5 của references biến thể).
   Bắt đầu bằng biến thể nhỏ nhất đủ việc; không mặc định bản large. Mask là
   việc hậu kỳ theo lô trên GPU thuê — không thiết kế theo thời gian thực.

## 4. Cài thư viện đúng bản ghim và mẫu triển khai

Công thức cài (chỉ chạy ở môi trường thử/máy đích, **không chạy trên máy này**):

```bash
# 1) Lấy đúng bản ghim từ tarball đã đối chiếu SHA-256 ở quarantine
tar -xzf được lưu kèm trong thư viện cá nhân
cd sam2-2b90b9f5ceec907a1c18123530e92e794ad901a4
# 2) Cài dạng thư viện, bỏ biên dịch extension CUDA (lối thoát upstream có sẵn)
SAM2_BUILD_CUDA=0 pip install -e .
# Yêu cầu nền: python>=3.10, torch>=2.5.1, torchvision>=0.20.1
```

**Mẫu triển khai chuẩn cho editor nhà:** repo của editor nhà **vendor** (giữ một
bản sao đúng phiên bản) thư viện ghim này vào thư mục bên-thứ-ba của nó, kèm
`LICENSE` Apache 2.0 và thông báo bản quyền Meta; backend gọi predictor qua
script keo hoặc hàm tương đương theo hợp đồng ở mục 5. Apache 2.0 cho phép
cách triển khai này kể cả trong sản phẩm bán — không cần xin phép thêm.
Trọng số không vendor vào repo: tải theo `references/tai-va-doi-chieu-trong-so.md`
và ghi SHA-256 vào sổ của dự án.

## 5. Hợp đồng dữ liệu và chọn biến thể

**Đầu vào của script keo:** một thư mục khung hình của đúng một đoạn clip
(JPEG/PNG, đặt tên tăng dần theo thứ tự khung) + file prompt JSON:

```json
{"objects": [{"obj_id": 1, "frame_idx": 0,
              "points": [[210, 350], [400, 120]], "labels": [1, 0],
              "box": [120, 80, 520, 430]}]}
```

(`points`/`labels` và `box` đều không bắt buộc phải có cả hai; `frame_idx` là
khung bắt đầu của vật thể — vật thể xuất hiện giữa đoạn thì ghi khung đó.)

**Đầu ra:** `masks/<obj_id dạng 3 chữ số>/<số khung dạng 5 chữ số>.png` — PNG
nhị phân 0/255 cho từng vật thể từng khung, theo đúng hợp đồng mà
`tools/vos_inference.py` của upstream xuất ra — cộng `manifest.json` gồm:
phiên bản thư viện (commit ghim), biến thể mô hình, đường dẫn + **SHA-256 của
trọng số đã dùng**, số khung, và với mỗi vật thể: obj_id, khung bắt đầu,
prompt đã chấm, số khung có mask, số khung mask rỗng. Manifest là căn cứ truy
vết khi mask sai: mask nào, do trọng số nào, prompt nào sinh ra.

**Chọn biến thể** (chi tiết + bảng tốc độ ở `references/bien-the-va-toc-do.md`):
tiny cho vòng thử và đoạn đơn giản; small là mặc định làm việc; chỉ leo lên
base_plus/large khi cổng chất lượng cho thấy biến thể nhỏ bám không đạt.
Mọi con số tốc độ/chất lượng hiện có là **số Meta đo trên A100 với video quay
thật — chưa kiểm chứng trên GPU thuê và nội dung của nhà**.

## 6. Cổng chất lượng lượt thử đầu tiên — bắt buộc trước mọi kết luận

Sự thật phải giữ nguyên: SAM 2 được huấn luyện trên video quay thật; nội dung
của nhà là **hình phẳng vẽ bằng code** — nét vector, cạnh sắc, mảng màu phẳng,
ít chi tiết bề mặt. **Chất lượng bám mask trên loại nội dung này chưa được
kiểm chứng, kể cả bởi nhà.** Skill này không khẳng định trước điều đó ở bất
kỳ đâu; lượt thử cô lập đầu tiên đóng vai cổng chất lượng với bài kiểm viết
trước:

- **Tư liệu:** 2–3 đoạn clip thật của nhà, mỗi đoạn 3–8 giây: ít nhất một đoạn
  phim vẽ-bằng-code phẳng và một đoạn footage kiểu editor nhà. Với đoạn vẽ bằng
  code, sinh kèm **mask đáp án từ chính thông số vẽ** (nhà biết vật thể nằm ở
  đâu trong mỗi khung) để chấm khách quan thay vì chỉ nhìn bằng mắt.
- **Cách chạy vòng đầu:** biến thể tiny; chấm prompt một lần ở khung đầu; lan
  hết đoạn; **không** chấm bổ sung giữa chừng (để đo đúng năng lực bám tự
  động). Chấm bổ sung là vòng hai, ghi kết quả riêng.
- **Số đo:** tỉ lệ khung mask lệch rõ khỏi đáp án tới mức hậu kỳ không dùng
  được + tỉ lệ khung rỗng/nhảy do `scripts/kiem_mask.py` bắt được.
- **Ngưỡng đề xuất: không quá ~20% số khung phải sửa tay** thì đạt để tích
  hợp. Đây là **ngưỡng đề xuất — chốt khi duyệt lượt thử**, không phải chuẩn
  đã định. Vượt ngưỡng thì leo một bậc biến thể và kiểm lại một lần; vẫn vượt
  thì dừng tích hợp và mới mở câu hỏi fine-tune ở tầng B — không tự đi tiếp.
- **Sau lượt thử:** cập nhật references bằng số đo thật trên footage của nhà
  (biến thể nào, đoạn nào, tỉ lệ khung lỗi). Trước thời điểm đó, mọi bảng số
  trong skill giữ nhãn "số của Meta, chưa kiểm chứng trên nội dung nhà".

## 7. Lớp 2 (tầng B) và ghi cứng về lượt thử

**Lớp 2 — workflow SAM 2 qua node ComfyUI: chỉ ở tầng B.** Các gói node SAM 2
cho ComfyUI là mã của bên thứ ba, *chưa qua bất kỳ cổng nào của nhà*, mà
custom node là mã tuỳ ý chạy lúc khởi động — đúng loại bề mặt quy trình 3
cổng sinh ra để chặn. Điều kiện nâng: gói node được chỉ định phải qua cổng
1–3 riêng và đạt. Trước lúc đó, pipeline phim dùng lớp 1 của skill này (khung
hình vào, mask ra, ghép bằng ffmpeg) — đủ cho rotoscoping theo lô; lớp 2 chỉ
là tiện ích trực quan, không phải phụ thuộc sống còn, và lớp 1 không chờ nền
ComfyUI.

**Ghi cứng:** viết xong skill này **không** đồng nghĩa được chạy SAM 2. Mọi
lần chạy thật — tải trọng số, cài thư viện, nạp checkpoint, chạy trên GPU
thuê — đều thuộc **lượt thử cô lập được người dùng duyệt riêng**, theo phạm vi và
bài kiểm ở mục 6.

## Điểm agent hay đoán sai

- **Đoán SAM 2 sẽ bám tốt trên phim vẽ phẳng vì nó giỏi trên video quay thật.**
  Sai hướng: hai loại nội dung khác hẳn nhau, và đây là điểm chưa kiểm chứng
  trung tâm của skill. Chỉ được kết luận sau cổng chất lượng ở mục 6.
- **Cài bản mới nhất cho tiện** (`pip install` từ nhánh `main`, hoặc dùng
  nguyên ô cài Colab trong notebook upstream vốn trỏ `main` trôi). Kỷ luật là
  bản ghim `2b90b9f5` + tarball đối chiếu SHA-256; nâng bản là lượt riêng.
- **Nạp file `.pt` tải từ nguồn thứ ba** (bản đóng gói lại, link rút gọn, gói
  "full cho tiện"). `.pt` là pickle — chỉ hai kênh chính thức Meta/HF, đối
  chiếu chéo SHA-256, chỉ nạp trong lượt thử cô lập.
- **Mặc định biến thể large** "cho chắc". Ngược kỷ luật: bắt đầu tiny/small,
  leo bậc chỉ khi số đo cổng chất lượng đòi.
- **Nạp cả phim dài một lượt.** Trạng thái lan mask phình VRAM theo độ dài;
  đơn vị làm việc là đoạn clip ngắn.
- **Nhầm việc của rembg với SAM 2:** tách nền một ảnh tĩnh là rembg; SAM 2 là
  khoanh đúng vật thể được chỉ định và bám theo nó qua video.
- **Chép cây `sam2/` vào thư mục skill hoặc vào sản phẩm mà đánh rơi LICENSE,**
  hoặc chép file `.cu` mà quên `LICENSE_cctorch` phải đi kèm. Dùng nguyên
  dạng thư viện ghim; khi vendor vào repo dự án thì LICENSE đi cùng.
- **Coi việc dựng xong skill là đã được chạy thử.** Không: chạy thật là lượt
  thử cô lập, duyệt riêng, có bài kiểm viết trước.
