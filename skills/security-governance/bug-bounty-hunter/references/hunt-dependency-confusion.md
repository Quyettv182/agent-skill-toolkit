---
name: hunt-dependency-confusion
description: "Dependency confusion — chiếm tên package nội bộ trên registry công khai để trình quản lý package của mục tiêu kéo bản của kẻ tấn công thay bản nội bộ: npm scope chưa ghim registry, pip --extra-index-url, NuGet nhiều feed không packageSourceMapping, Maven/Gradle thứ tự repository, Go GOPROXY/GOPRIVATE, RubyGems source, Docker image không tiền tố registry. Dùng khi chương trình cho phép kiểm tra chuỗi cung ứng phần mềm và có dấu hiệu package nội bộ. Mặt phòng thủ cho dự án nhà thuộc mcp-dependency-review/code-security-review."
sources: claude-red (MIT), public_research
---

> **Ghi công:** Chắt lọc và viết lại bằng lời nhà từ skill
> `offensive-dependency-confusion` của Claude-Red (SnailSploit / Kai Aizen,
> https://github.com/SnailSploit/Claude-Red), commit ghim `6196ba74`, giấy phép MIT —
> xem `LICENSE-claude-red.txt` ở gốc skill. Không chép nguyên văn; lỗi kỹ thuật của
> bản gốc đã sửa (ghi chú ở cuối). Nền nghiên cứu gốc: Alex Birsan, 2021.

## Cổng phạm vi — đọc kỹ trước mọi bước

Chỉ dùng trong phiên có hồ sơ engagement đầy đủ (Bước 0 của SKILL.md) **và** chương
trình cho phép rõ ràng việc xuất bản package PoC lên registry công khai. Đây là lớp
duy nhất trong bộ này tạo tài sản công khai chạm hệ thống của mục tiêu ngoài phiên
kiểm thử: package PoC có thể bị máy của bên thứ ba kéo về nếu trùng tên họ dùng.
Điều kiện cứng: tên package xác định thuộc mục tiêu, PoC chỉ callback canary (DNS/
HTTP) thu tối thiểu hostname/username/cờ CI/thời điểm — không đọc file, không env
ngoài cờ CI, không credential, không persistence — mô tả package ghi rõ nghiên cứu
bảo mật, và gỡ package ngay khi xác nhận hoặc hết cửa sổ engagement. Không có phép
xuất bản thì chỉ báo cáo cấu hình dễ tổn thương kèm bằng chứng tên chưa bị chiếm.

## Trinh sát tên package nội bộ

Nguồn độ tin cậy cao: lock file lộ trong repo/artifact (tên + phiên bản + registry
nguồn), manifest công khai, source map của bundle JS, thông điệp lỗi/stack trace,
tin tuyển dụng nhắc công cụ nội bộ. Mỗi tên ứng viên kiểm tra: đã tồn tại trên
registry công khai chưa, thuộc ai, phiên bản cao nhất là bao nhiêu. Tên đã bị chiếm
bởi bên thứ ba là tín hiệu rủi ro khác — báo cáo, không tranh chiếm.

## Cơ chế theo hệ sinh thái (kèm điều kiện)

- **npm:** package không scope nội bộ mà `.npmrc` không ghim registry → phân giải từ
  npmjs.org. Package có scope an toàn chỉ khi có ánh xạ `@scope:registry=` trỏ
  registry nội bộ; thiếu ánh xạ là cửa. npm chọn phiên bản cao nhất thoả semver nên
  PoC version cao thắng bản nội bộ khi cả hai cùng nguồn phân giải.
- **pip:** `--extra-index-url` hợp nhất hai index và chọn phiên bản cao nhất bất kể
  nguồn — cấu hình kinh điển của Birsan. `--index-url` độc quyền (một index nội bộ
  proxy cả PyPI) mới an toàn. Kiểm tra cả `pip.conf`/biến môi trường CI.
- **NuGet:** nhiều feed không có `<clear />` và `packageSourceMapping` → NuGet xét
  mọi feed và chọn phiên bản cao nhất, không phải "feed đầu thắng". PackageSourceMapping
  ghim tiền tố tên package vào đúng feed là bản sửa chuẩn.
- **Maven/Gradle:** repository được xét theo thứ tự khai báo; Central đứng trước repo
  nội bộ là cửa — nhưng chiếm `groupId` trên Maven Central cần xác minh namespace
  (domain/tài khoản GitHub) nên không phải ai cũng đăng được tên tuỳ ý như npm/PyPI.
  Điều kiện thực tế hẹp hơn bản gốc mô tả; kiểm tra cả mirror settings và
  `repositories {}` chỉ chứa repo nội bộ có proxy.
- **Go:** module nội bộ không khai trong `GOPRIVATE`/`GONOSUMDB` sẽ bị hỏi qua
  GOPROXY công khai và sumdb. Biến đúng là `GOPRIVATE` (tắt proxy + sumdb cho mẫu
  tên) và `GONOSUMDB`; không tồn tại biến `GONOSUMCHECK` như bản gốc viết.
- **RubyGems:** nhiều `source` không ghim gem vào nguồn → xét mọi nguồn, chọn phiên
  bản cao nhất. Ghim bằng block `source ... do gem ... end` cho gem nội bộ.
- **Docker:** image không tiền tố registry (`tencongty/backend`) phân giải về Docker
  Hub; namespace chưa bị chiếm trên Hub là cửa. Bản sửa: tiền tố FQDN registry nội bộ
  + ghim digest.

## PoC an toàn và bằng chứng

Callback canary qua DNS (interactsh/Burp Collaborator/tự host) hoặc HTTP beacon;
thu thập chỉ hostname, username, cờ CI, nền tảng, thời điểm. Bằng chứng đứng vững:
callback từ hạ tầng mục tiêu (CI/developer) kèm tên package, phiên bản PoC, thời
điểm xuất bản và thời điểm gỡ. Callback từ máy quét/registry mirror không phải bằng
chứng — lọc theo nguồn. CI thường callback trong vài phút sau commit; máy developer
có thể vài ngày, giữ canary suốt cửa sổ engagement đã thoả thuận.

## Kỷ luật kết luận và khuyến nghị sửa

Khuyến nghị sửa chuẩn theo hệ: ghim scope→registry (npm), index độc quyền có proxy
(pip), `<clear />` + packageSourceMapping (NuGet), repo nội bộ duy nhất/mirror
(Maven/Gradle), `GOPRIVATE` (Go), ghim source block (Ruby), FQDN + digest (Docker);
cộng lớp chung: chiếm giữ phòng thủ tên nội bộ trên registry công khai khi chính
sách cho phép, lock file + kiểm tra hash, cảnh báo khi lock file đổi nguồn registry
hoặc phiên bản nhảy bất thường (999.x).

Ghi chú kiểm chứng so với bản gốc: NuGet không phân giải theo thứ tự feed mà chọn
phiên bản cao nhất trên mọi feed; `GONOSUMCHECK` không tồn tại (đúng là `GONOSUMDB`/
`GOPRIVATE`); chiếm groupId Maven Central cần xác minh namespace nên điều kiện hẹp
hơn mô tả; khuyến nghị Gradle "chỉ repo nội bộ" phải kèm proxy dependency công khai,
không thì build gãy.
