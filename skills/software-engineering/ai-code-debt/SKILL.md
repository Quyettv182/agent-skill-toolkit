---
name: "ai-code-debt"
description: "Quét, phân loại và sửa các lỗi và nợ kỹ thuật điển hình trong code do AI sinh ra trước khi dùng thật, dùng bộ khung và template đã kiểm chứng đóng gói trong skill."
---
# Gỡ nợ kỹ thuật cho code do AI sinh

> **Credits:** Tự xây 2026-11-02 · Bộ khung gỡ nợ (PLAYBOOK, CHECKLIST, 7 template, test) đóng gói trong `framework/` của skill


## Khi nào dùng

- Dùng kỹ năng này khi người dùng đưa một sản phẩm, tool hoặc repo được tạo chủ yếu bằng AI và muốn đưa vào dùng thật, phát triển tiếp hoặc đánh giá độ tin cậy.

- Đọc `framework/PLAYBOOK.md` và `framework/CHECKLIST.md` trước khi bắt đầu và làm theo thứ tự trong đó.

## Quy trình

- Đóng băng bản gốc vào một thư mục sources riêng kèm URL hoặc commit và SHA-256 của các file chính trước khi sửa bất cứ thứ gì.

- Chạy thử bản gốc ở mức tối thiểu và ghi lại hành vi nền để đối chiếu sau khi sửa.

- Quét nợ theo 10 lớp trong checklist theo đúng thứ tự ưu tiên, bắt đầu từ bảo mật và dữ liệu bền.

- Ghi mỗi phát hiện thành một dòng có vị trí file và dòng, mức độ và template sẽ áp dụng.

- Sửa từng lớp một và khép kín mỗi lớp bằng test bắt đúng lỗi cũ trước khi sang lớp tiếp theo.

- Áp các template trong `framework/templates/` thay vì viết lại từ đầu, gồm `config-env.js`, `atomic-json-store.js`, `sanitize-vi.js`, `settings-schema.js`, `rpc-guard.js`, `worker-supervisor.js` và `event-aggregator.js`.

- Chạy bộ test của bộ khung bằng `node --test framework/tests/templates.test.js` khi cần kiểm chứng lại một template trước khi áp.

## Kiểm chứng

- Viết test sao cho test đỏ trên bản gốc và xanh trên bản sửa, và nói rõ ca nào chưa chạy được cùng lý do.

- Boot bản sửa và gọi luồng chính thật, gồm một lần gọi method điều khiển khi thiếu token để xác nhận bị từ chối.

- Kiểm tra lại bằng `muse.exec` với `grep` rằng các giá trị hardcode của tác giả gốc và các chuỗi lỗi cũ không còn trong code chạy.

- Đồng bộ README và spec theo code sau khi sửa, để mọi con số trong tài liệu truy được về code.

## Bàn giao

- Bàn giao bằng bảng mapping gồm nợ, vị trí gốc, bản sửa, template tương ứng và bằng chứng kiểm chứng.

- Liệt kê riêng các khoản nợ còn chấp nhận chưa sửa cùng lý do, thay vì để chúng biến mất khỏi báo cáo.

- Giữ nguyên hành vi sản phẩm trong phạm vi gỡ nợ và ghi rõ mọi thay đổi hành vi bất đắc dĩ cho người dùng quyết định.

## Điểm agent hay đoán sai

- Tuyên bố code đã sạch nợ sau một lượt sửa mà không chạy lại checklist 10 lớp và test của bộ khung.
- Sửa lan sang ngoài phạm vi nợ đã phân loại — gỡ nợ theo danh mục của bộ khung, không tiện tay viết lại.
