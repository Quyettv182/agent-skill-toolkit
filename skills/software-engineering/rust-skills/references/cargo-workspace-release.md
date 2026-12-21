# Cargo, workspace và release

Phần này là khung nhà bổ sung cho mục đích triển khai (upstream mạnh về cơ chế ngôn ngữ, mỏng về đóng gói), đối chiếu m11-ecosystem của upstream.

## Cấu trúc project

- Một crate với module rõ ràng là mặc định; tách workspace nhiều crate khi cần ranh giới biên dịch/phụ thuộc thật (lõi miền không dính UI/FFI, adapter riêng, binary riêng). Mỗi crate thêm vào là chi phí điều phối version/feature.
- `[workspace.dependencies]` ghim version dùng chung một chỗ; crate con khai `workspace = true` thay vì lặp version lệch nhau.
- Khai tường minh `edition` và `rust-version` (MSRV) trong `[workspace.package]`/từng crate; nâng edition/MSRV là quyết định riêng có kiểm chứng, không tiện tay.
- Feature flags: mặc định tối thiểu, feature tuỳ chọn phải biên dịch được độc lập và kết hợp (`cargo check --all-features` và không feature đều xanh); tránh feature cộng dồn phá vỡ tính cộng tính (feature unification).

## Dependency và chuỗi cung ứng

- Ứng dụng: commit `Cargo.lock` để build tái lập. Thư viện: lockfile không thay cam kết tương thích version trong `Cargo.toml`.
- Bật feature tối thiểu (`default-features = false` + feature cần thiết), đặc biệt crate mạng/serialization kéo cây phụ thuộc lớn.
- Trước khi thêm crate: còn được duy trì không, license tương thích không, bao nhiêu transitive dep, có thay thế std/đã có trong cây không, đường thoát nếu bị bỏ rơi.
- `cargo audit` (lỗ hổng đã biết) và/hoặc `cargo deny` (license, nguồn, trùng version) trong CI khi phát hành thật; `cargo tree -d` để thấy dependency trùng version phình binary.

## Build và release

- `[profile.release]` tường minh: `opt-level`, `lto` (`"thin"` cân bằng tốc độ build/hiệu năng, `true` tối đa), `strip`, `codegen-units`, `panic` (`unwind` mặc định; `abort` nhỏ/nhanh hơn nhưng mất catch_unwind và đổi hành vi sập — quyết định có ghi lý do).
- Build trên máy sạch/không cache để chứng minh tái lập; ghi lại toolchain version dùng để đóng gói (`rust-toolchain.toml` nếu cần ghim).
- Đóng gói: binary + tài nguyên + license của dependency; kiểm tra chạy trên máy đích không có toolchain và không có thư viện hệ thống ngoài dự kiến (đặc biệt app GUI/FFI).
- Kích thước binary: đo trước khi tối ưu (`strip`, LTO, giảm feature, `panic=abort`); mỗi biện pháp ghi đánh đổi.
- CI tối thiểu cho app Rust phát hành: `cargo fmt --check`, `cargo clippy -- -D warnings`, `cargo test`, build release trên nền tảng đích.
