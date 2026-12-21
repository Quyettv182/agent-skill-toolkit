---
name: hunt-container-escape
description: "Thoát container (container escape) khi đã có shell trong container thuộc scope: container privileged, socket Docker/containerd bị mount vào, capability nguy hiểm (CAP_SYS_ADMIN, CAP_SYS_PTRACE, CAP_DAC_READ_SEARCH), cgroup v1 notify_on_release, CVE runtime (runc CVE-2019-5736, Leaky Vessels CVE-2024-21626), kernel dùng chung. Dùng khi engagement cho phép kiểm tra cách ly container hoặc khi RCE trong container cần chứng minh hệ quả tới host. Bề mặt Kubernetes/API thuộc hunt-k8s."
sources: claude-red (MIT), public_research
---

> **Ghi công:** Chắt lọc và viết lại bằng lời nhà từ skill `offensive-container-escape`
> của Claude-Red (SnailSploit / Kai Aizen, https://github.com/SnailSploit/Claude-Red),
> commit ghim `6196ba74`, giấy phép MIT — xem `LICENSE-claude-red.txt` ở gốc skill.
> Không chép nguyên văn; khẳng định quá tay của bản gốc đã hạ xuống đúng điều kiện
> (ghi chú ở cuối).

## Cổng phạm vi

Chỉ dùng trong phiên có hồ sơ engagement đầy đủ (Bước 0 của SKILL.md), và chỉ khi
phạm vi cho phép kiểm tra cách ly container/host. Thoát container là hành động chạm
hạ tầng dùng chung: **chứng minh tối thiểu** — đọc hostname host, thấy PID namespace
của host, hoặc ghi một file đánh dấu được phép — rồi dừng và báo cáo. Không pivot
sang container của tenant khác, không đọc dữ liệu host ngoài mức chứng minh, không
để lại cơ chế truy cập. Nếu scope chỉ là ứng dụng trong container, escape là ngoài
phạm vi dù kỹ thuật làm được.

## Liệt kê trước khi thử

Xác nhận đang trong container và bản đồ cách ly: dấu hiệu `.dockerenv`/cgroup, PID 1
là gì, capability đang có (`capsh --print`, trường `CapEff` trong `/proc/self/status`),
mount đáng chú ý (socket runtime, thư mục host), namespace có dùng chung host không
(pid/net/ipc), seccomp/AppArmor/SELinux đang áp, phiên bản runtime và kernel. Công
cụ liệt kê như amicontained/deepce chỉ chạy khi scope cho phép đưa công cụ vào.

## Các vector (kèm điều kiện)

- **Privileged (`--privileged`):** gần như bỏ cách ly — đủ capability, thấy thiết bị
  host, không seccomp/AppArmor. Mount filesystem host hoặc nsenter vào namespace host
  là hệ quả trực tiếp; finding gốc là cấu hình privileged không cần thiết.
- **Socket runtime bị mount:** `/var/run/docker.sock` trong container tương đương
  quyền root trên host — tạo container mới mount filesystem host. Socket containerd
  tương tự qua API của nó. Điều kiện: socket ghi được và daemon không lọc; chỉ chứng
  minh bằng container đánh dấu của chính mình rồi xoá.
- **Capability nguy hiểm:** `CAP_SYS_ADMIN` là cửa rộng nhất (mount, cgroup release
  agent). `CAP_SYS_PTRACE` kèm pid namespace dùng chung host cho phép chèn vào tiến
  trình host. `CAP_DAC_READ_SEARCH` đọc file host qua `open_by_handle_at` khi biết
  handle. `CAP_NET_ADMIN` một mình **không** phải escape — nó thao túng mạng của
  namespace hiện tại; chỉ thành hệ quả khi net namespace là của host hoặc kết hợp
  vector khác. Đừng báo cáo CAP_NET_ADMIN như breakout.
- **cgroup v1 `notify_on_release`:** container có CAP_SYS_ADMIN và ghi được cgroup
  v1 có thể đặt release agent chạy trên host khi cgroup rỗng. Chỉ áp dụng cgroup v1;
  hệ cgroup v2 thuần không có cơ chế này — kiểm tra phiên bản trước khi kết luận.
- **CVE runtime:** runc CVE-2019-5736 (ghi đè binary runc trên host qua
  `/proc/self/exe`, cần container được exec vào) và Leaky Vessels CVE-2024-21626
  (rò file descriptor trỏ vào filesystem host). CVE-2020-15257 của containerd cần
  đồng thời host network namespace và truy cập được API socket — thiếu một điều kiện
  là không áp dụng. Mọi CVE phải đối chiếu phiên bản runtime thật, không suy từ tên
  sản phẩm.
- **Kernel dùng chung:** container chia kernel với host nên lỗ hổng kernel là đường
  leo thang (ví dụ DirtyPipe CVE-2022-0847, chỉ kernel 5.8 tới trước bản vá
  5.16.11/5.15.25/5.10.102). Chạy exploit kernel trên hạ tầng dùng chung có rủi ro
  sập host — mặc định chỉ ghi nhận phiên bản kernel thuộc khoảng bị ảnh hưởng và
  khuyến nghị vá, không chạy exploit trừ khi engagement cho phép rõ ràng trên môi
  trường cô lập.

## Kỷ luật kết luận và khuyến nghị sửa

Bằng chứng tối thiểu: cấu hình/vector xác định được (privileged, socket, capability,
phiên bản runtime/kernel) cộng một dấu hiệu host quan sát được ở mức chứng minh.
Khuyến nghị sửa chuẩn: bỏ privileged, không mount socket runtime, drop mọi capability
rồi cấp lại tối thiểu, seccomp + AppArmor/SELinux mặc định, user namespace remap,
root filesystem chỉ đọc, cập nhật runtime/kernel, Falco/audit theo dõi mount/nsenter/
ghi release_agent và truy cập socket từ container.

Ghi chú kiểm chứng so với bản gốc: CAP_NET_ADMIN bị bản gốc xếp ngang vector escape —
đã hạ xuống đúng điều kiện; CVE-2020-15257 cần hai điều kiện đồng thời; cgroup
escape chỉ tồn tại ở v1; bước "pivot lateral movement sau khi ra host" của bản gốc bị
loại khỏi kỷ luật nhà — chứng minh tối thiểu rồi dừng.
