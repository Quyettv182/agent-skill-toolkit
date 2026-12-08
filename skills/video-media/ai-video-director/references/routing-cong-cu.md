> Nguồn lát cắt: LuoJiangYong/muse-video-skill (MIT) — thích nghi 2026-12-02 theo CHAT-LOC-lo-muse-video-2026-12-02.md

# Routing công cụ — Volcano/arkcli, routing ảnh, routing âm thanh, bảng chọn công cụ hạ nguồn

Routing (định tuyến công cụ) là lớp trả lời câu hỏi "khâu
này chạy bằng công cụ/model nào, với tham số gì" sau khi gói
sáng tạo đã khoá. Chương này gom bốn phần: kiến thức vận
hành Volcano Engine qua arkcli (§2), routing sinh ảnh (§3),
routing âm thanh (§4), và bảng chọn công cụ hạ nguồn cho
toàn pipeline (§5).

> ⚠️ **Dấu ngày của kiến thức vận hành:** toàn bộ flags,
> cạm bẫy và bảng giá của tuyến Volcano/arkcli trong chương
> này là **kiến thức thử thật (đã trả giá thử thật) ngày
> 2026-09-29** của upstream, trên arkcli v1.0.1. Giá và
> flags của nhà cung cấp **có thể đã trôi** kể từ ngày đó —
> kiểm lại docs (tài liệu) chính thức và lệnh tra giá của
> chính arkcli khi dùng thật, không lập ngân sách trên các
> con số trong chương này khi chưa kiểm lại. Các mục ghi
> "📄 docs — chưa thử thật" là upstream mới đối chiếu tài
> liệu, còn yếu hơn một bậc so với mục đã thử thật.

## 1. Điều kiện cài đặt — agent không tự cài, không tự chạy lệnh cài

Mọi lệnh cài đặt xuất hiện trong tài liệu gốc của tuyến này
— kiểu `npm i -g @volcengine/ark-cli@latest` (cài arkcli
qua npm) hay `pip install volcenginesdkarkruntime` (cài
SDK Python của Volcano) — **không được kế thừa thành bước
tự chạy của skill này**, đúng luật cứng cổng tiền và cổng
cài đặt trong SKILL.md. Quy định tại đây:

- Công cụ hạ nguồn do **người dùng tự cài** theo docs chính
  thức của nhà cung cấp, trên máy của người dùng.
- Agent chỉ **nêu tên công cụ + điều kiện tiên quyết** (cần
  tài khoản gì, cần khoá API gì, cần GPU mức nào) để người
  dùng quyết định; agent không tự chạy lệnh cài, không tự
  nâng cấp phiên bản, không tự đăng nhập hộ ngoài quy trình
  người dùng đã chủ động bắt đầu.
- Công cụ hoàn toàn mới với nhà (chưa từng qua cổng scan)
  phải qua cổng scan của nhà trước khi ai cài — chương này
  nhắc tới một công cụ không có nghĩa công cụ đó đã được
  nhà duyệt.

## 2. Tuyến Volcano Engine (Ark) qua arkcli

### 2.1. Vì sao đi đường trực tiếp

Creative Package của pipeline này là phân cảnh tinh (từng
shot có prompt, ảnh neo, chỉ đạo quay riêng). Đường trực
tiếp qua arkcli giữ đúng mức kiểm soát đó: mỗi shot một
lệnh, prompt không bị ai viết lại, lỗi ở shot nàothử lại shot
đó, giá minh bạch theo token. Các nền tảng tổng hợp có
agent hậu trường tự tách lại prompt thì rẻ công hơn cho nhu
cầu "một câu ra phim", nhưng phá vỡ hợp đồng phân cảnh —
không dùng cho pipeline này.

Thông tin nền tảng (bản chụp 2026-09-29):

| Mục | Giá trị |
|---|---|
| Nền tảng | Volcano Engine Ark |
| Docs | https://www.volcengine.com/docs/82379 |
| Console | https://console.volcengine.com/ark |
| CLI | `arkcli` (gói npm `@volcengine/ark-cli`) — tên binary là `arkcli`, không phải `ark` |
| SDK (phương án thay thế) | gói pip `volcenginesdkarkruntime` |
| Base URL API | `https://ark.cn-beijing.volces.com/api/v3/` |
| Xác thực | `arkcli auth login --no-browser` (SSO — đăng nhập một lần qua trình duyệt) hoặc AK/SK tạo ở IAM của console |

### 2.2. Các mẫu lệnh cốt lõi

Các mẫu dưới đây là **mẫu để trình và để người dùng chạy**
— không phải lệnh agent tự thực thi (luật cổng tiền của
SKILL.md áp dụng cho mọi lệnh sinh tốn phí trong số này):

```bash
# Sinh ảnh bằng Seedream — BẮT BUỘC có --modality image (cạm bẫy §2.4.4)
arkcli +gen --model doubao-seedream-4-5-251128 --modality image --size 2048x2048 \
  "cyberpunk city night scene, neon rain, low angle shot"

# Sinh video bằng Seedance 2.0, chờ đồng bộ tới khi xong
arkcli +gen --model doubao-seedance-2-0-260128 \
  --duration 10 --resolution 4k --ratio 16:9 --generate-audio --wait \
  "prompt..."

# Ảnh → video: dùng ảnh công khai truy cập được làm khung đầu
arkcli +gen --model doubao-seedance-1-5-pro-251215 \
  --input 'first:https://<URL ảnh công khai>' --duration 5 --wait \
  "giữ bố cục khung hình, máy đẩy vào chậm"

# Chế độ nháp (draft): nhanh và rẻ hơn, dùng khi lặp phân cảnh
arkcli +gen --model doubao-seedance-1-5-pro-251215 --draft --duration 3 --wait "..."

# Gửi bất đồng bộ rồi truy vấn sau
arkcli +gen --model doubao-seedance-2-0-260128 --duration 5 "..."   # → trả task_id
arkcli gen get <task_id>   # lấy video đã xong
arkcli gen list            # liệt kê các tác vụ bất đồng bộ
```

Lệnh biên dịch đầy đủ cho từng shot (đường `--extra-body` +
Files API) nằm ở `references/model-compiler.md` §9 — ở đó
mới là mẫu lệnh chuẩn của pipeline; các mẫu trên là mức
"làm quen công cụ".

### 2.3. Bảng flags quan trọng

| Flag | Dùng để |
|---|---|
| `--model <id>` | Model ID — **phải kèm phiên bản** (cạm bẫy §2.4.3) |
| `--modality image` | Chuyển sang đầu sinh ảnh — bắt buộc với Seedream (§2.4.4) |
| `--duration <giây>` | Thời lượng video |
| `--resolution` | Độ phân giải (`4k` / `1080p` / `720p` / `480p` với Seedance 2.0) |
| `--ratio` | Tỉ lệ khung hình, ví dụ `16:9` (§2.4.2 về các tỉ lệ không hỗ trợ) |
| `--wait` | Chặn tới khi sinh xong |
| `--draft` | Chế độ nháp: nhanh, rẻ — cho vòng lặp thử |
| `--input @file` | ⚠️ Nạp file local — **có lỗi trên Windows**, xem §2.4.1; pipeline chuẩn đi đường Files API |
| `--input first:URL` / `last:` / `ref:` | Nạp ảnh theo vai: khung đầu / khung cuối / tham chiếu |
| `--generate-audio` | Sinh âm thanh đồng bộ cùng video (tuyến native, §4) |
| `--camera-fixed` | Khoá máy quay đứng yên |
| `--seed <int>` | Cố định hạt giống ngẫu nhiên để tái lập kết quả |
| `--save-to <dir>` | Thư mục lưu sản phẩm (mặc định: thư mục hiện tại) |
| `--size` | Kích thước ảnh ra (Seedream — có sàn pixel, §2.4.5) |
| `--force` | Bỏ qua kiểm tra schema tham số — bắt buộc khi dùng `--extra-body` (xem model-compiler §9) |

Lệnh phụ trợ đáng biết: `arkcli models search <tên>` (tra
model + phiên bản chính), `arkcli pricing models` (tra giá
hiện hành của tài khoản — **đây là nguồn giá nên dùng khi
lập ngân sách**, không phải bảng giá chụp trong chương
này), `arkcli usage balance` (số dư hạn mức/tài nguyên),
`arkcli usage stats` (thống kê dùng), `arkcli resources
list`, `arkcli profile create` (đa dự án/vùng).

### 2.4. Sáu cạm bẫy đã thử thật (2026-09-29)

Đây là phần đáng tiền nhất của tuyến Volcano — mỗi mục là
một lỗi upstream đã vấp thật và đã có cách xử lý kiểm
chứng. Đọc trước khi chạy lệnh đầu tiên.

**1. `--input @file` hỏng trên Windows (arkcli
v0.1.17–v1.0.1).** Cú pháp `@` chuyển đường dẫn Windows
thành URL `file://D:\...` và phân giải thất bại (lỗi
`invalid port`). Cách xử lý đã kiểm chứng:

- Phía **video**: dùng URL công khai truy cập được làm giá
  trị `--input`, hoặc đi đường chuẩn của pipeline — Files
  API `file_id` qua `--extra-body` (model-compiler §9).
- Phía **ảnh (Seedream)**: cập nhật thử thật 2026-09-29 đã
  chốt được kênh file local: `ref:file://D:/<đường dẫn
  tuyệt đối viết bằng gạch chéo xuôi>` (đúng **hai** gạch
  chéo sau `file:`) chạy được; dạng ba gạch chéo
  `file:///D:/...` và mọi dạng `@` đều hỏng.
- Đừng tin `--dry-run`: dry-run báo `validated: true` cho
  cả dạng `@` — kiểm tra khô qua không có nghĩa chạy thật
  qua.

**2. `--ratio 2.39:1` không được Seedance 2.0 hỗ trợ.**
Tỉ lệ màn ảnh rộng điện ảnh này bị API trả lỗi `not valid
for model`. Cách xử lý: sinh ở `--ratio 16:9` rồi cắt
(crop) thành khung rộng ở khâu hậu kỳ.

**3. Model ID phải kèm phiên bản.** Tên trần như
`doubao-seedance-2-0` bị báo `does not exist`. Dạng đúng
luôn có hậu tố phiên bản ngày: `doubao-seedance-2-0-260128`,
`doubao-seedance-1-5-pro-251215`, `doubao-seedream-4-5-251128`.
Tra hậu tố hiện hành bằng `arkcli models search <tên>` (trường
`primary_version`) hoặc docs console — đừng chép cứng từ
chương này khi đã qua lâu.

**4. Seedream bắt buộc `--modality image`.** Thiếu cờ này,
arkcli mặc định đi đầu video và trả `model_not_found` (mặt
phẳng điều khiển thấy model nhưng mặt phẳng dữ liệu không
thấy). Đây **không** phải model chưa được mở cho tài
khoản — thêm `--modality image` là thông.

**5. Seedream có sàn kích thước ảnh.** `doubao-seedream-4-5`
đòi tối thiểu **3.686.400 pixel** (tương đương 2048×2048).
Ảnh 1280×720 (921.600 pixel) bị từ chối với lỗi `image size
must be at least 3686400 pixels`. Cách xử lý: `--size
2048x2048` hoặc `--size 2K`, cần khung khác thì cắt sau.

**6. Đăng nhập SSO ở môi trường không tương tác (agent/
sandbox) có bẫy quy trình.** Luồng đã chạy thông
2026-06-21, các bẫy nằm ở chi tiết:

```bash
# Bước 1: lấy URL uỷ quyền
arkcli auth login --no-browser
# → mở authorize_url trên trình duyệt, đăng nhập, chép mã uỷ quyền

# Bước 2: nộp mã uỷ quyền
arkcli auth login --no-browser --code "<mã uỷ quyền>"

# Bước 3: tạo profile thủ công (bỏ qua bước chọn dự án tương tác)
arkcli profile create \
  --type platform \
  --project default \
  --region cn-beijing \
  --no-interactive \
  --set-default

# Kiểm chứng
arkcli auth status    # → logged_in: true
arkcli profile show   # → base_url + thông tin profile
```

- Cờ `--no-browser` nằm ở tầng lệnh `login`, **không** nằm
  ở tầng lệnh con `volc-sso` — đặt sai tầng là không chạy.
- Sau SSO, bước chọn dự án tương tác **chắc chắn thất bại**
  trong môi trường agent → bắt buộc tạo profile thủ công
  bằng `profile create --no-interactive` như bước 3.
- Mã uỷ quyền chỉ sống **10 phút** — lấy mã xong phải nộp
  ngay, đừng để treo qua lượt trò chuyện khác.
- Việc đăng nhập này là thao tác trên tài khoản của người
  dùng: chỉ thực hiện khi người dùng chủ động bắt đầu quy
  trình và tự tay hoàn tất phần SSO trên trình duyệt của
  họ.

### 2.5. Bảng model ID (bản chụp 2026-09-29)

| Model | ID | Dùng cho | Ghi chú |
|---|---|---|---|
| Seedance 2.0 | `doubao-seedance-2-0-260128` | Sinh video (tới 4K) | Model duy nhất compiler đã thích nghi thật; ~785K tokens/4 giây ở 4K |
| Seedance 1.5 Pro | `doubao-seedance-1-5-pro-251215` | Sinh video (bản nháp) | Hỗ trợ `--draft` + `--camera-fixed`; **không** hỗ trợ `video_ref` |
| Seedream 5.0 | `doubao-seedream-5-0-260128` | Sinh ảnh | Bắt buộc `--modality image` |
| Seedream 4.5 | `doubao-seedream-4-5-251128` | Sinh ảnh (lực lượng chính đã thử thật) | Bắt buộc `--modality image`; sàn 2048×2048 (§2.4.5) |

### 2.6. Bảng tính phí (bản chụp — kiểm lại trước khi dùng)

Giá upstream ghi tại thời điểm thử thật: Seedance 2.0 tính
**45 nhân dân tệ / 1 triệu tokens** cho cả đầu vào và đầu
ra. Chi phí tham chiếu cho một video 5 giây:

| Độ phân giải | Chi phí tham chiếu (5 giây) |
|---|---|
| 480p | ~2,31 CNY |
| 720p | ~4,97 CNY |
| 1080p | ~12,26 CNY |

Tài khoản mới từng có hạn mức dùng thử miễn phí (tình
trạng hiện hành phải tự kiểm ở console). Ba kỷ luật khi
dùng bảng này: (1) đây là **giá chụp**, không phải giá hiện
hành — giá hiện hành lấy bằng `arkcli pricing models` tại
thời điểm lập kế hoạch; (2) ước tính chi phí trình người
dùng ở Phase 7.5 (theo bảng tokens của model-compiler §9)
phải ghi rõ đang tính trên bảng giá ngày nào; (3) đơn vị
là CNY — đổi sang tiền Việt phải nêu tỉ giá đã dùng, không
trình một con số VND không nguồn.

## 3. Routing sinh ảnh

Routing ảnh quyết định, **trước lần sinh ảnh đầu tiên** của
dự án (thường ở Phase 3.5; nếu phase đó bị bỏ qua thì dời
tới điểm sinh sớm nhất ở Phase 3/6): dùng model nào, nạp
ảnh tham chiếu nào, tham số gì. Chọn một lần, dùng xuyên
dự án, không hỏi lại trừ khi người dùng chủ động đổi.

### 3.1. Quy trình chọn model ảnh

1. **Thăm dò năng lực sẵn có** trong môi trường phiên làm
   việc: arkcli đã đăng nhập chưa (`arkcli auth status` →
   `logged_in: true`), có ComfyUI local không (người dùng
   khai hoặc thăm dò được), phiên có công cụ sinh ảnh nào
   khác, người dùng có chỉ định riêng không.
2. **Trình ứng viên**: tối đa 3 ứng viên + "khác (cho tôi
   tên model/công cụ)" + "giúp tôi chọn". Từ 2 ứng viên trở
   lên → hỏi tường minh; chỉ có 1 → thông báo và xác nhận,
   không hỏi vòng vo.
3. **Gợi ý khi người dùng nhờ chọn**: ưu tiên local miễn
   phí → ComfyUI; chất lượng đám mây → Seedream; nguyên mẫu
   nhanh → công cụ nhẹ sẵn có.
4. **Đi tuyến**: model có mục thích nghi ở §3.3/§3.4 → nạp
   tham số của mục đó. Không có → xử lý model chưa thích
   nghi ở §3.2.
5. **Chốt vào Project State**: ghi `image_gen.target_model`
   kèm phase đã chọn.

### 3.2. Model ảnh chưa thích nghi — xử lý theo docs

Cùng kỷ luật với nhánh DEGRADED của compiler: agent đọc
docs chính thức của model, rút **năm yếu tố** — model ID,
cách gọi (CLI/API), năng lực nạp ảnh tham chiếu (số lượng /
tham số cường độ / kiểu đầu vào), giới hạn kích thước và
tỉ lệ, tham số then chốt — rồi dựng bộ tham số tạm, đóng
dấu **"📄 suy luận từ docs · chưa thử thật"**. Ca đầu tiên
chỉ sinh **1 ảnh** với chi phí tối thiểu, người dùng xác
nhận đạt mới sinh hàng loạt. Tham số của model đó chỉ được
coi là "đã thích nghi" sau khi có ca thử thật đạt và được
ghi lại thành mục riêng.

### 3.3. Quy tắc nạp ảnh tham chiếu

Ảnh tham chiếu lấy từ `file_registry` đỉnh cấp của Project
State, theo mục đích (mục đích sinh) sau:

| Việc sinh | Ảnh tham chiếu nạp vào | Cường độ gợi ý |
|---|---|---|
| Ảnh khái niệm nhân vật | Ảnh gốc của chính nhân vật đó (role `reference_image`, neo nhân vật) — không có ảnh gốc thì sinh thuần bằng chữ | Theo năng lực model (ComfyUI IP-Adapter 0.6–0.8) |
| Moodboard bối cảnh | Ảnh thực cảnh của bối cảnh đó (của người dùng hoặc đã tra, role `reference_image`) | 0.5–0.7 (mức ngữ nghĩa) |
| Panel phân cảnh có nhân vật | Neo nhân vật + neo bối cảnh (đa tham chiếu) | Nhân vật cao / bối cảnh trung |
| Panel phân cảnh cảnh trống | Neo bối cảnh | 0.5–0.7 |
| Ảnh tài sản sản phẩm/đạo cụ đã qua cổng chọn | Tư liệu sản phẩm/đạo cụ người dùng cấp (role `reference_image`) — không có thì thuần chữ | 0.5–0.7 |

Ba kỷ luật đi kèm:

- **Không trộn thang trọng số giữa hai phía.** `weight`
  trong `file_registry` mang ngữ nghĩa phía **video**
  (Seedance `reference_image_weight`). Phía **ảnh**, cường
  độ đi theo tham số riêng của từng model: Seedream không
  có tham số cường độ tường minh — điều khiển bằng cách
  diễn đạt trong prompt; ComfyUI dùng weight của IP-Adapter.
  Cấm bê nguyên một con số trọng số từ phía này sang phía
  kia.
- **Model không hỗ trợ nạp ảnh tham chiếu** → hạ xuống
  sinh thuần bằng chữ **kèm cảnh báo tường minh** "model
  không hỗ trợ ảnh tham chiếu — nhất quán nhân vật/bối
  cảnh bị hạ cấp". Không lặng lẽ sinh như thể vẫn có neo.
- **Giấy phép là điều kiện chặn** (luật cứng của SKILL.md,
  áp nguyên vẹn tại đây): ảnh tra cứu bên ngoài chỉ vào
  được registry khi giấy phép cho phép dùng; ảnh không rõ
  giấy phép thì không nạp, rơi xuống bậc nhờ người dùng
  cung cấp. Sản phẩm sinh xong phải **đăng ký ngược** vào
  `file_registry` (nguồn `generated`, kèm ghi rõ đã dùng
  những ảnh tham chiếu nào trong mục `refs_used` của
  panel).

### 3.4. Thích nghi: Seedream qua arkcli ✅ thử thật 2026-09-29

| Năng lực | Thử thật / ghi chú |
|---|---|
| Số ảnh tham chiếu | Nhiều ảnh (`--input` lặp lại được; đã thử thật 2 ảnh; trần chính thức theo docs) |
| Tham số cường độ | Không có — cường độ tham chiếu điều khiển bằng diễn đạt prompt |
| Dạng đầu vào | `ref:file://D:/<đường dẫn tuyệt đối gạch chéo xuôi>` (kênh đã chốt, §2.4.1) / URL công khai |
| Kích thước ra | `--size` — bản 4.5 có sàn ≈3,69 triệu pixel (2048×2048) |
| Định dạng ra | `--output-format jpeg\|png` (chưa thử thật) |
| Watermark | Ảnh ra mang watermark nội dung-do-AI-tạo bắt buộc — thử thật cho thấy `--watermark=false` không gỡ được; khi giao sản phẩm phải nói rõ điểm này |

Tham số hay dùng: `--modality image` (bắt buộc), `--input
'ref:file://D:/...'` (lặp cho mỗi ảnh tham chiếu), `--size
2048x2048`, `--save-to <dir>`, `--debug` (xem chi tiết
request/response khi gỡ lỗi). Hai bẫy vận hành riêng của
Seedream ngoài §2.4: **tên file ra cố định** là
`ark-gen.jpeg` — sinh hàng loạt phải tách thư mục cho từng
ảnh hoặc đổi tên ngay sau mỗi lần sinh, nếu không ảnh sau
ghi đè ảnh trước; và `--dry-run` không kiểm chứng được
tính khả thi thật (§2.4.1).

### 3.5. Thích nghi: ComfyUI (Flux / SDXL + IP-Adapter / FaceID) 📄 theo tài liệu của repo

ComfyUI là tuyến local: người dùng tự vận hành trên máy có
GPU của họ; trạng thái thích nghi ở đây là "tổng hợp từ
tài liệu trong repo gốc", **chưa thử thật trên máy của nhà**
— dùng lần đầu phải coi như ca thử.

| Năng lực | Ghi chú |
|---|---|
| Số ảnh tham chiếu | Tuỳ workflow (luồng node) — IP-Adapter nhận nhiều đường |
| Tham số cường độ | IP-Adapter weight 0.6–0.8; FaceID weight 0.8–1.0 |
| Dạng đầu vào | Đường dẫn file local qua node LoadImage |
| Kích thước ra | Flux: 1024×576 (16:9) / 1024×1792 (9:16) |
| Định dạng ra | PNG (kèm metadata của workflow) |

Tham số gợi ý: Flux — steps (số bước khử nhiễu) 20–28,
CFG (cường độ bám prompt) 3.5–5.0; SDXL — steps 25–40,
CFG 5–8. Tổ hợp giữ nhất quán nhân vật: IP-Adapter cho
xuyên shot + FaceID cho cận mặt — ma trận chiến lược đầy
đủ ở `references/nhat-quan-nhan-vat.md`. Điều kiện tiên
quyết: GPU local đủ mạnh (xem bảng §5) — không có GPU thì
tuyến này không khả thi, đừng lên kế hoạch dựa vào nó.

## 4. Routing âm thanh

Routing âm thanh quyết định ở cuối Phase 5 (khi hướng âm
thanh đã chốt): âm thanh ra bằng đường nào, model nào,
giao theo dạng gì. Kết quả ghi vào `audio_gen.route` của
Project State. Biên giới giữ nguyên như compiler: **chỉ
biên dịch chỉ dẫn và định tuyến, không tự sinh âm thanh**.

### 4.1. Bốn tuyến âm thanh

| Tuyến | Tên trong Project State | Nội dung | Đánh đổi |
|---|---|---|---|
| R1 — Native của model video | `native` | Seedance sinh âm thanh đồng bộ cùng video qua `--generate-audio` | Không tốn thêm chi phí/đường riêng; nhạc không tuỳ biến được, không có lời hát |
| R2 — Sinh ngoài | `external` | Model nhạc + TTS/công cụ lồng tiếng + thư viện hiệu ứng → file âm thanh → hậu kỳ đối khớp và ghép | Tuỳ biến cao nhất; thêm khâu đối khớp (§4.2) |
| R3 — Không âm thanh | `none` | Thuần hình ảnh | Chỉ hợp khi sản phẩm đích vốn không cần tiếng |
| R4 — Hỗn hợp | `mixed` | Ví dụ: tiếng môi trường native + nhạc sinh ngoài | **Phải khai rõ phân công** từng lớp âm thanh thuộc tuyến nào, tránh hai đường chồng nhau |

Quy tắc chọn: từ 2 ứng viên khả thi trở lên → hỏi tường
minh. Người dùng chưa chắc → gợi ý mặc định: cần nhạc tuỳ
biến thì R2; chỉ cần âm thanh đồng bộ vừa đủ thì R1. Model
cụ thể cho R2/R4 chốt muộn hơn — sau khi biên dịch xong ở
Phase 7.5 mới dẫn người dùng chọn (§4.3, §4.4).

> ⚠️ **Cảnh báo giấy phép thương mại (gắn kèm mỗi lần chọn
> tuyến/model):** điều khoản cấp phép của các dịch vụ sinh
> nhạc và lồng tiếng **khác nhau từng nhà** — trước khi
> chốt model phải xác nhận ba điểm: có được dùng thương
> mại không, có phải ghi công không, quyền sở hữu sản phẩm
> thuộc về ai. Không xác nhận được thì ghi rõ "chưa rõ
> giấy phép" vào Project State thay vì mặc định là dùng
> được.

### 4.2. Đăng ký âm thanh và kỷ luật đối khớp

Sản phẩm âm thanh đăng ký vào `file_registry` đỉnh cấp:

| Loại | Khoá đăng ký | Ghi chú |
|---|---|---|
| Nhạc (theo đoạn) | `audio_music_<slug>` | Sản phẩm theo đoạn scene; nhạc liền cả phim phải cắt đoạn để đối khớp |
| Lồng tiếng (lời kể/thoại) | `audio_vo_<seq>` | Từng câu/từng đoạn; tham số lấy từ `sound.narration` |
| Hiệu ứng | `audio_sfx_<slug>` | Lấy từ thư viện hoặc sinh; từ khoá tra cứu lấy từ `sound.sfx_notes` |

Mọi mục đăng ký mang khoá tài sản `asset_type: "audio"`,
`asset_id: "audio_<slug>"`, và nguồn (`generated` /
`search` / `user`).

**Kỷ luật đối khớp (alignment) — điều bắt buộc phải nói
thẳng với người dùng:** thời lượng video do AI sinh ra
không chính xác theo kế hoạch, nên âm thanh được làm ở
mức **đoạn** (theo scene), và sau khi có video thật mới
cắt ngắn / lặp vòng (loop) theo thời lượng thật. **Không
hứa đồng bộ từng frame** — ai cần khẩu hình khớp tuyệt
đối phải biết giới hạn này trước khi chốt tuyến R2/R4,
không phải sau khi đã sinh xong. Phần thoại, phụ đề và
mix chi tiết nằm ở `references/thoai-va-am-thanh.md`;
riêng phát âm và cách đọc tiếng Việt trỏ về skill
`vietnamese-pronunciation` của nhà — chương này không xây tầng
phát âm riêng.

### 4.3. Thích nghi: MiniMax Music 3.0 (nhạc) 📄 docs — chưa thử thật

> ⚠️ **Cảnh báo khả dụng (kiểm chứng 2026-09-29):** API
> nhạc trả phí của MiniMax (`music-3.0`) từ **2026-08-20
> đã ngừng nhận người dùng mới**; các đầu miễn phí
> (`Music-3.0-free` / `Music-2.6-free` / `music-cover-free`)
> **đã ngừng phục vụ**. Người dùng cũ trả phí còn dùng
> được. Đường thay thế: sản phẩm MiniMax Audio, hoặc model
> mở `MiniMax-Music3` tự triển khai (trên Hugging Face /
> ModelScope). **Trước khi đưa model này vào kế hoạch,
> phải kiểm tra tình trạng tài khoản cụ thể** — đừng giả
> định là gọi được.

| Mục | Nội dung |
|---|---|
| Model | `music-3.0` (bản khuyến nghị; cùng họ: `music-2.6` đời trước, `music-cover` hát lại — cần audio tham chiếu) |
| Đầu vào | `prompt` mô tả phong cách/cảm xúc/bối cảnh (≤2000 ký tự) + `lyrics` lời hát (≤3500 ký tự, ngắt dòng `\n`, có thẻ cấu trúc kiểu `[Verse]` `[Chorus]` `[Bridge]` `[Outro]`); nhạc không lời thì đặt `is_instrumental: true` và bỏ lyrics; `lyrics_optimizer: true` + lyrics trống → hệ thống tự viết lời theo prompt |
| Tham số chính | `model` / `prompt` / `lyrics` / `is_instrumental` / `lyrics_optimizer` / `stream` (mặc định false) / `output_format` (`hex` mặc định, hoặc `url` — url sống 24 giờ) / `audio_setting` (sample_rate 44100, bitrate 256000, format mp3) / `aigc_watermark` (mặc định false) |
| Đầu ra | `data.audio` (hex hoặc url) + `extra_info` (thời lượng mili-giây, sample rate, 2 kênh, bitrate, dung lượng); ví dụ đầu ra mp3 44.1kHz stereo 256kbps |
| Xác thực | API key dạng Bearer đặt ở header `Authorization` — khoá do người dùng tự quản lý qua biến môi trường/cấu hình của họ; **chương này không ghi và không chứa bất kỳ giá trị khoá nào** |
| Giấy phép thương mại | ⚠️ **Bắt buộc tự kiểm** theo điều khoản dịch vụ MiniMax tại thời điểm dùng (phạm vi thương mại + ghi công); `aigc_watermark` mặc định tắt không có nghĩa là được phép tắt trong mọi mục đích thương mại |
| Trạng thái | 📄 Đã đối chiếu docs 2026-09-29, **chưa thử thật** — ca thử tối thiểu 1 đoạn đạt mới nâng trạng thái |

Kỷ luật đoạn: API này sinh cả bài trong một lần gọi → sau
khi sinh phải cắt theo đoạn scene và đối khớp theo §4.2,
không kỳ vọng sinh đúng độ dài từng đoạn.

### 4.4. Thích nghi: TTS Doubao `seed-audio-1.0` (lồng tiếng) 📄 docs — chưa thử thật

| Mục | Nội dung |
|---|---|
| Đầu API | `POST https://openspeech.bytedance.com/api/v3/tts/create` (không streaming) |
| Xác thực | Header `X-Api-Key` (bản console mới, một header) + `X-Api-Request-Id` (mã truy vết). Bản cũ dùng hai header `X-Api-App-Id` + `X-Api-Access-Key` và **sắp bị hạ** — đừng xây mới trên bản cũ. Khoá lấy từ console của Volcano, do người dùng tự giữ qua biến môi trường/cấu hình; **không ghi giá trị khoá vào bất kỳ file nào của dự án** |
| Model | `seed-audio-1.0` — hỗ trợ nhiều ngôn ngữ (Trung, Anh, Nhật, Hàn, Tây Ban Nha, Đức, Pháp, Bồ Đào Nha, Thái, **Việt**, Mã Lai, Philippines, Ý, Nga, Hà Lan, Ba Lan, Thổ Nhĩ Kỳ…); có **điều khiển trục thời gian bằng ngôn ngữ tự nhiên** (chỉ định tổng thời lượng và khoảng thời gian xuất hiện giọng) |
| Đầu vào | `text_prompt` ≤3000 ký tự, ba chế độ: chữ thuần / tham chiếu audio (`@audio<N>` — tối đa 3 đoạn, mỗi đoạn ≤30 giây / ≤10MB, wav·mp3·pcm·ogg_opus) / tham chiếu ảnh (tối đa 1 ảnh ≤10MB, jpeg·png·webp); ba nguồn giọng `speaker` (mã giọng (speaker id)) / `audio_data` / `audio_url` chọn một, loại trừ lẫn nhau; không trộn tham chiếu ảnh với tham chiếu audio trong cùng một lần gọi |
| Cấu hình ra | `audio_config`: `format` (mặc định wav) / `sample_rate` / `speech_rate` [-50, 100] / `loudness_rate` [-50, 100] / `pitch_rate` [-12, 12] / `enable_subtitle` — bật thì nhận **dấu thời gian ở mức câu và mức từ** |
| Đầu ra | `audio` (Base64) + `url` (sống 2 giờ) + `original_duration` — đây là **căn cứ tính phí, trần 120 giây cho một lần gọi**; phụ đề kèm dấu thời gian mili-giây khi bật `enable_subtitle` |
| Watermark | Có tuỳ chọn watermark tường minh (dấu nhịp ở cuối) và metadata ẩn; kèm các trường thông tin nhà sản xuất/truyền bá nội dung — bật theo nhu cầu tuân thủ của sản phẩm |
| Giấy phép thương mại | ⚠️ Tự kiểm theo điều khoản Volcano tại thời điểm dùng |
| Trạng thái | 📄 Đã đối chiếu docs 2026-09-29, **chưa thử thật** (upstream chủ động hoãn ca thử) — không hứa chất lượng giọng Việt từ chương này |

Ánh xạ từ hướng âm thanh của dự án sang tham số: tông
giọng kể (`sound.narration.tone`) → mô tả điều khiển trong
`text_prompt`; tốc độ (`pace`) → `speech_rate`; khoảng
cách/độ vang → mô tả trong `text_prompt`. Danh sách câu
thoại (`audio_gen.voice.lines[]`) gọi TTS **từng câu** rồi
ghép và đối khớp — không gọi cả đoạn dài một lần. Dấu thời
gian mức từ của `enable_subtitle` là nguồn dữ liệu tốt cho
việc căn chữ–tiếng ở khâu phụ đề hậu kỳ (xem spec phụ đề
ở model-compiler §10).

Phương án giọng của nhà để đối chiếu khi chọn tuyến:
pipeline nhà đã có TTS Kokoro qua `code-filmmaking`
(đọc tốt tiếng Anh; tiếng Việt đi qua lớp phát âm
`vietnamese-pronunciation`). Doubao ở trên là tuyến **ngoài**
cho trường hợp cần giọng của hệ Volcano — chọn tuyến nào
là quyết định của dự án, ghi vào `audio_gen.route` và lý
do kèm theo.

### 4.5. Model âm thanh chưa thích nghi

Cùng mẫu với §3.2: đọc docs chính thức, rút năm yếu tố —
model ID, cách gọi, định dạng đầu vào (prompt / lời hát /
audio tham chiếu), thời lượng và thông số đầu ra, **điều khoản
giấy phép thương mại** (với âm thanh, yếu tố này là bắt
buộc chứ không phải tuỳ chọn) — dựng tham số tạm đóng dấu
"📄 suy luận từ docs · chưa thử thật", thử 1 đoạn chi phí
tối thiểu, người dùng xác nhận mới đi tiếp.

## 5. Bảng chọn công cụ hạ nguồn

Bảng này là điểm đến của Phase 8 trong SKILL.md (chỉ
đường hạ nguồn): Creative Package đã khoá và (nếu cần) đã
biên dịch xong thì từng khâu chạy bằng công cụ nào. **Mọi
công cụ tốn phí theo lượt trong bảng đều chịu luật cổng
tiền của SKILL.md** — bảng này chỉ giúp chọn, không cấp
quyền chạy.

### 5.1. Tổng hợp / lắp ráp

| Công cụ | Loại | Dùng khi | Điều kiện tiên quyết |
|---|---|---|---|
| FFmpeg | CLI local | Ghép nối, ghép phụ đề, đối khớp âm thanh, xuất bản | Qua `ffmpeg-skill` của nhà — đây là đường chuẩn của nhà cho mọi việc cơ học |
| HyperFrames | Tổng hợp video bằng HTML | Tổng hợp cảnh + hoạt hình + phụ đề + nhạc thành MP4 ở các dự án đi theo hệ công cụ của upstream | Công cụ ngoài do người dùng tự cài (§1) |
| Thủ công | — | Dùng bản xuất HTML/bảng tính của gói làm tài liệu tham chiếu để tự sản xuất | Không |

### 5.2. Sinh video AI

| Công cụ | Loại | Dùng khi | Điều kiện tiên quyết |
|---|---|---|---|
| **Google Flow / Veo** | Web, phiên đăng nhập của người dùng | **Đầu sinh chính của nhà** cho video sinh — xem `references/dau-sinh-flow-veo.md` | Tài khoản/phiên Flow của chính người dùng; credit Flow của người dùng |
| arkcli / Seedance 2.0 | CLI đám mây | Phân cảnh tinh, kiểm soát từng shot, chuỗi `video_ref` | Người dùng tự cài arkcli + tài khoản Volcano (§2) |
| Kling | API đám mây | Video ngắn chất lượng cao | Khoá API của người dùng |
| Runway Gen-4 | API đám mây | Chất lượng điện ảnh | Khoá API của người dùng |
| Pika | API đám mây | Nguyên mẫu nhanh | Khoá API của người dùng |
| ComfyUI | Local / đám mây | Sinh ảnh + video (AnimateDiff, Wan, Hunyuan…) khi cần kiểm soát sâu tại chỗ | GPU ≥6GB hoặc Comfy Cloud |

### 5.3. Sinh ảnh

| Công cụ | Loại | Dùng khi | Điều kiện tiên quyết |
|---|---|---|---|
| Seedream (qua arkcli) | CLI đám mây | Ảnh nhân vật/bối cảnh chất lượng cao trong cùng hệ Volcano | arkcli + tài khoản Volcano (§3.4) |
| ComfyUI | Local / đám mây | Ảnh panel phân cảnh, moodboard, ảnh khái niệm nhân vật | GPU ≥6GB (§3.5) |
| FAL.ai | API đám mây | Ra ảnh nhanh (FLUX và các model được host sẵn) | Khoá API của người dùng |

### 5.4. Âm thanh

| Công cụ | Loại | Dùng khi | Điều kiện tiên quyết |
|---|---|---|---|
| Kokoro TTS (của nhà) | Local, qua `code-filmmaking` | Lời kể mặc định của pipeline nhà; tiếng Việt qua `vietnamese-pronunciation` | Đã có trong pipeline nhà |
| Seedance native | Trong lệnh sinh video | Tuyến R1 — âm thanh đồng bộ, không tuỳ biến (§4.1) | Đã gồm trong lệnh arkcli |
| Doubao TTS `seed-audio-1.0` | API đám mây | Lồng tiếng trong hệ Volcano, cần dấu thời gian mức từ | `X-Api-Key` của người dùng (§4.4) |
| MiniMax Music 3.0 | API đám mây / model mở tự triển khai | Nhạc sinh theo prompt + lời | Tài khoản còn hiệu lực — **phải kiểm khả dụng trước** (§4.3) |
| Suno | API đám mây | Sinh nhạc (kèm lời và giọng hát) | Tài khoản Suno của người dùng |
| Thư viện tư liệu miễn phí bản quyền | Web | Nhạc nền/hiệu ứng không tốn phí | Kiểm giấy phép từng bản nhạc theo luật chặn của SKILL.md |

### 5.5. Ánh xạ nhanh: phần nào của gói → công cụ nào

| Phần trong Creative Package | Công cụ nhận | Cách đưa vào |
|---|---|---|
| `storyboard.panels[].image_prompt` | ComfyUI | Đưa thẳng làm prompt dương (positive prompt) |
| `visual_dev.palette[]` | ComfyUI / công cụ tổng hợp | ComfyUI qua LUT màu; tổng hợp qua biến màu |
| `cinematography.shot_list[]` | Mọi công cụ video | Đưa mô tả shot vào prompt sinh video |
| `script.scenes[]` | Công cụ tổng hợp | Làm mô tả cảnh trên trục thời gian |
| `storyboard.panels[].camera` | Công cụ tổng hợp / Kling | Tổng hợp mô phỏng bằng biến đổi hình; Kling bằng mô tả điều khiển máy |
| `sound.music_style` | Suno / MiniMax | Làm prompt phong cách nhạc |
| `sound.sfx_notes[]` | Thư viện hiệu ứng | Làm từ khoá tra cứu |
| `sound.narration_tone` | Mọi công cụ TTS | Làm tham số giọng (tốc độ / tông / âm sắc) |

### 5.6. Bốn quy tắc chọn theo tình huống

1. **Có phân cảnh (storyboard) → arkcli.** Dự án đã qua
   pipeline phân cảnh tinh thì đường Seedance trực tiếp
   là đường giữ được kiểm soát từng shot; đừng đưa gói
   phân cảnh cho một nền tảng tổng hợp tách lại.
2. **Nguyên mẫu nhanh → ComfyUI hoặc bản nháp rẻ nhất sẵn
   có.** Cần "một câu ra hình" để thử ý tưởng thì đi đường
   nhanh/rẻ (ComfyUI local, `--draft` của Seedance 1.5
   Pro, hoặc Flow ở mức nháp) — chốt ý tưởng xong mới quay
   lại pipeline đầy đủ.
3. **Ưu tiên local → ComfyUI** (với điều kiện có GPU).
   Local nghĩa là không tốn phí theo lượt và không phụ
   thuộc tài khoản ngoài; đánh đổi là phải tự vận hành và
   chất lượng phụ thuộc workflow.
4. **Ngân sách 0 → Flow theo credit nhà đang có +
   `code-filmmaking`.** Phần video sinh đi bằng credit
   Flow người dùng đã có (đầu sinh chính của nhà,
   `references/dau-sinh-flow-veo.md`); phần nào render
   bằng code được thì giao `code-filmmaking` (miễn phí
   theo lượt); nhạc/hiệu ứng lấy từ thư viện miễn phí bản
   quyền đã kiểm giấy phép; TTS dùng Kokoro của nhà. Ngân
   sách 0 không có nghĩa là lách cổng tiền — nó nghĩa là
   chỉ dùng những đường vốn không phát sinh phí.

Tín hiệu nên đổi công cụ giữa chừng (từ ma trận gốc, giữ
các tín hiệu còn đúng với bảng đã cập nhật): ảnh ComfyUI
bất ổn về phong cách → rà lại prompt/tham số trước, cân
nhắc nâng từ SDXL lên Flux; video ở Kling bị méo hành
động/nhân vật → thử Runway (nhất quán nhân vật thường tốt
hơn); cảnh ở Runway quá phức tạp/dài → chuyển Kling
(trần độ phức tạp cao hơn); nhạc Suno không đủ chính xác
về phong cách/độ dài → sinh nhiều đoạn rồi ghép, hoặc
chuyển sang thư viện nhạc có giấy phép rõ ràng.

## Điểm hay đoán sai ở chương này

- **Đoán agent sẽ tự cài arkcli / tự đăng nhập Volcano hộ**
  — không: §1 cấm kế thừa lệnh cài thành bước tự chạy;
  đăng nhập SSO là thao tác trên tài khoản người dùng, do
  người dùng chủ động bắt đầu và tự hoàn tất trên trình
  duyệt của họ. Agent chỉ trình mẫu lệnh + điều kiện.
- **Đoán bảng giá trong chương là giá hiện hành** — không:
  đó là giá chụp tại đợt thử thật 2026-09-29, tính bằng CNY.
  Giá hiện hành phải lấy bằng `arkcli pricing models` lúc
  lập kế hoạch, và ước tính trình người dùng phải ghi rõ
  đang dùng bảng giá ngày nào.
- **Đoán `--input @file` là cú pháp chuẩn vì thấy trong
  docs/ví dụ cũ** — trên Windows nó hỏng (§2.4.1), và
  `--dry-run` báo qua cũng không cứu được. Đường chuẩn là
  Files API `file_id`; phía ảnh Seedream là dạng
  `ref:file://D:/...` hai gạch chéo.
- **Đoán trọng số ảnh tham chiếu bê nguyên từ phía video
  sang phía ảnh** — hai phía là hai thang khác nhau
  (§3.3): Seedream không có tham số cường độ, ComfyUI dùng
  thang IP-Adapter riêng. Bê nguyên số là sai lặng lẽ.
- **Đoán MiniMax Music 3.0 cứ có khoá API là gọi được** —
  từ 2026-08-20 API nhạc đã ngừng nhận người dùng mới và
  đầu miễn phí đã tắt (§4.3). Đưa nó vào kế hoạch mà không
  kiểm tình trạng tài khoản trước là lập kế hoạch trên một
  đường có thể đã đóng.
- **Đoán âm thanh sinh ngoài sẽ khớp frame với video** —
  không ai hứa được điều đó (§4.2): âm thanh làm theo
  đoạn, cắt/loop theo thời lượng thật sau khi video sinh
  xong. Hứa đồng bộ từng frame là hứa quá khả năng của
  tuyến.
