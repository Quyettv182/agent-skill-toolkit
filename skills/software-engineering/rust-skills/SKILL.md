---
name: "rust-skills"
description: "Chẩn đoán, sửa, refactor và triển khai ứng dụng Rust — ownership/lifetime, error handling, async/concurrency, unsafe/FFI, hiệu năng, anti-pattern, quy ước clippy/rustfmt, Cargo/workspace/release. Dùng khi sửa app Rust đang có, gặp lỗi borrow checker, thiết kế crate mới hoặc đóng gói bản release."
---

# Rust Skills — sửa và triển khai ứng dụng Rust

> **Credits:** actionbook/rust-skills (MIT tuyên bố trong README/plugin.json; repo thiếu file LICENSE)

Nội dung dưới đây viết lại bằng lời nhà, chắt lọc từ bộ skill gốc (38 skill con: m01–m15 theo lớp cơ chế, domain-*, unsafe-checker, coding-guidelines, rust-refactor-helper). Phần máy móc của upstream — hook ép định dạng, setup cấp quyền shell, MCP tải-và-chạy, script achievement — **không** được đưa vào; lý do ghi trong hồ sơ phân tích.


## Khi nào dùng (When to Use)

- Người dùng có một ứng dụng Rust đang chạy và muốn sửa bug, refactor, hoặc compiler đang báo lỗi ownership/lifetime/trait/async mà cách vá nhanh (clone, `'static`, `unwrap`) chưa chắc đúng.
- Người dùng sắp dựng crate/workspace Rust mới và cần quyết định cấu trúc, ranh giới crate, chiến lược lỗi, async runtime và dependency trước khi viết nhiều code.
- Người dùng chuẩn bị build release, đóng gói hoặc phát hành app Rust và cần kiểm tra profile, feature flags, kích thước binary, tính tái lập của build.
- Người dùng muốn rà soát chất lượng một codebase Rust (clippy, unsafe, anti-pattern, hiệu năng) và nhận danh sách điểm đáng sửa xếp ưu tiên trước khi động vào code.

## Nguyên tắc cốt lõi: lỗi compiler là câu hỏi thiết kế

Đừng vá lỗi Rust ở tầng triệu chứng. Mỗi lỗi borrow checker/lifetime/trait đều chỉ về một quyết định thiết kế chưa rõ: ai sở hữu dữ liệu này, sống bao lâu, chia sẻ hay độc quyền, lỗi này là kỳ vọng hay bug. Trả lời câu hỏi thiết kế trước, cách sửa cơ học sẽ tự đúng và không để lại nợ.

Quy trình chẩn đoán 3 bước cho mọi lỗi Rust khó:

1. **Đọc lỗi ở tầng cơ chế:** mã lỗi (E0382, E0597, E0277…), dòng nào, kiểu nào không khớp kỳ vọng nào.
2. **Truy lên tầng thiết kế:** quyết định sở hữu/chia sẻ/ranh giới nào sinh ra va chạm này? Dữ liệu là entity (danh tính duy nhất, nên owned) hay value object (thay thế được, clone/copy chấp nhận được) hay giá trị tạm?
3. **Truy xuống cách sửa:** chọn pattern khớp quyết định ở bước 2 (bảng tra trong `references/ownership-lifetime.md`), sửa tối thiểu, rồi kiểm chứng bằng `cargo check/test/clippy`.

Dấu hiệu phải dừng vá và thiết kế lại: cùng một lỗi ownership quay lại lần thứ ba ở cùng một cấu trúc dữ liệu; thêm `clone()`/`Arc`/`RefCell` chỉ để "compiler hết kêu" mà không nói được ai sở hữu gì; lifetime annotation lan ra khắp API công khai.

## Sửa ứng dụng Rust đang có

### Trước khi sửa

- Đọc `Cargo.toml` (workspace members, edition, rust-version, features, profile) và cấu trúc crate: ranh giới crate hiện tại nói lên ý đồ kiến trúc, sửa trong ý đồ đó trừ khi chính ranh giới là vấn đề.
- Chạy nền kiểm chứng trước khi sửa: `cargo check`, `cargo test` (ghi lại test nào đã đỏ sẵn), `cargo clippy` nếu môi trường sẵn. Không có nền thì không phân biệt được lỗi mình gây ra với lỗi có từ trước.
- Tìm mọi nơi dùng của symbol sắp sửa (grep/LSP references) trước khi đổi chữ ký hàm/kiểu công khai; đổi API công khai của crate thư viện là thay đổi phá vỡ, phải nêu rõ.

### Theo loại vấn đề

| Vấn đề | Đọc reference | Câu hỏi phải trả lời trước |
|---|---|---|
| E0382/E0597/E0506/E0507/E0515/E0716/E0106, clone khắp nơi | `references/ownership-lifetime.md` | Ai sở hữu dữ liệu, sống bao lâu, chia sẻ hay độc quyền? |
| unwrap/expect/panic, lỗi mất ngữ cảnh, thiserror vs anyhow | `references/error-handling.md` | Thất bại này là kỳ vọng, vắng mặt bình thường, hay bug? Ai xử lý? |
| async/await, Send/Sync, deadlock, giữ lock qua await, tokio | `references/concurrency-async.md` | Việc này là I/O hay CPU? State chia sẻ qua kênh nào? |
| unsafe, FFI, con trỏ thô, transmute | `references/unsafe-ffi.md` | Invariant nào compiler không kiểm được, và ai bảo đảm nó? |
| Chậm, tốn RAM, binary to | `references/performance.md` | Đã đo chưa, nút thắt nằm ở đâu theo số đo? |
| Code smell, pattern lỗi thời, refactor an toàn | `references/anti-patterns-refactor.md` | Smell này che giấu quyết định thiết kế nào? |
| Quy ước đặt tên, clippy, rustfmt, lint | `references/coding-guidelines.md` | Repo đã có quy ước riêng chưa, hay đang áp mặc định? |

### Kỷ luật sửa

- Sửa từng lớp một, khép kín bằng test bắt đúng lỗi cũ (đỏ trước, xanh sau) trước khi sang lớp tiếp theo. Refactor đổi cấu trúc và sửa hành vi không trộn trong một lượt.
- Không thêm dependency mới để né một lỗi thiết kế; dependency mới phải qua câu hỏi: crate này có được duy trì không, license gì, kéo theo bao nhiêu transitive dep, có đường thoát nếu bị bỏ rơi không.
- `unsafe` mới phải kèm comment `// SAFETY:` nêu invariant và vì sao nó đúng tại điểm gọi; không có comment đó thì chưa xong.
- Sau sửa: `cargo fmt --check`, `cargo clippy` (ít nhất `-D warnings` trên crate đã sửa nếu repo theo chuẩn đó), `cargo test` phạm vi liên quan; báo rõ ca nào chưa chạy được và vì sao.

## Triển khai ứng dụng Rust mới

Đọc `references/cargo-workspace-release.md` cho chi tiết. Khung quyết định tối thiểu trước khi viết code:

1. **Ranh giới crate:** lõi miền (domain core) không dính UI/mạng/FFI; adapter (UI, HTTP, DB, FFI) ở crate riêng phụ thuộc vào lõi, không ngược lại. Workspace nhiều crate chỉ khi ranh giới thật sự cần biên dịch/kiểm soát phụ thuộc riêng — một crate với module rõ ràng thắng workspace phình to.
2. **Chiến lược lỗi:** thư viện dùng `thiserror` (lỗi có kiểu cho người dùng crate), ứng dụng dùng `anyhow` + context ở tầng biên; không để `Box<dyn Error>` lan vào API công khai của thư viện.
3. **Async chỉ khi có I/O đồng thời thật:** CPU-bound thì thread/`rayon`/blocking pool; trộn blocking vào async runtime phải qua `spawn_blocking`.
4. **Dependency:** ghim version trong `Cargo.lock` cho ứng dụng (commit lockfile), khai `rust-version` (MSRV) và edition tường minh, bật feature tối thiểu (`default-features = false` khi chỉ cần một phần), cân nhắc `cargo deny`/`cargo audit` cho chuỗi cung ứng.
5. **Release:** profile release tường minh (`lto`, `strip`, `opt-level`, `panic` strategy có chủ đích), build tái lập được trên máy sạch, đóng gói kèm license của dependency, kiểm tra binary chạy trên máy đích không có toolchain.

## Rà soát nhanh một codebase Rust (đọc-only)

Khi được yêu cầu đánh giá mà chưa sửa: đối chiếu lần lượt — (1) Cargo.toml/workspace: edition, MSRV, lockfile, feature thừa, profile release; (2) lint: có `[lints]`/clippy config/rustfmt config không, mức cảnh báo đang bị tắt ở đâu; (3) mật độ `unwrap`/`expect`/`panic!` ngoài test và `unsafe` không có SAFETY comment; (4) lỗi: ranh giới thiserror/anyhow có rõ không; (5) async: giữ lock qua await, blocking trong async, task không có đường huỷ; (6) test: có test cho luồng chính và ca biên không. Đầu ra là danh sách điểm đáng sửa xếp ưu tiên kèm vị trí file, không tự sửa khi chưa được duyệt.

## Điểm agent hay đoán sai

- Vá E0382 bằng `.clone()` theo phản xạ: clone đúng khi thật sự cần bản sao của value object; clone để né câu hỏi sở hữu thì nợ quay lại ở lỗi tiếp theo. Luôn nêu ai sở hữu dữ liệu trước khi chọn clone/Arc/borrow.
- Thêm `'static` hoặc `Box::leak` để hết lỗi lifetime: đó là rò rỉ/ràng buộc vĩnh viễn đội lốt cách sửa; gần như luôn có cấu trúc sở hữu đúng thay thế.
- Giữ `MutexGuard` (std) qua `.await`: guard không `Send` hoặc giữ lock suốt thời gian chờ I/O gây deadlock/tắc nghẽn; thu hẹp phạm vi guard hoặc dùng lock async đúng chỗ, và nói rõ thứ tự khoá khi có nhiều lock.
- Dùng `anyhow` trong API công khai của thư viện, hoặc `thiserror` cho mọi lỗi nội bộ của ứng dụng: chọn theo người tiêu thụ lỗi, không theo thói quen.
- Tối ưu hiệu năng khi chưa đo: đổi cấu trúc dữ liệu/alloc trước khi có profile là đoán; đo bằng benchmark/profile trước, tối ưu điểm nóng có số, đo lại sau.
- Thêm `unsafe` để "nhanh hơn" hoặc né borrow checker mà không viết SAFETY invariant: unsafe không phải lối tắt qua compiler, nó chuyển nghĩa vụ chứng minh sang người viết.
- Chạy `cargo update`/nâng edition/MSRV tiện tay trong lượt sửa bug: đó là thay đổi phạm vi riêng, cần quyết định và kiểm chứng riêng.
- Tuyên bố đã sửa xong khi mới `cargo check` xanh: check không chạy test, clippy và luồng thật mới là bằng chứng; ca chưa chạy được phải nói rõ.
