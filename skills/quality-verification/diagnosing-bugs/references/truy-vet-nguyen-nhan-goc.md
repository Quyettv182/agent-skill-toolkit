# Truy vết nguyên nhân gốc (root-cause tracing)

> **Ghi công:** Thích nghi từ `systematic-debugging` (file `root-cause-tracing.md`) của bộ superpowers (obra/superpowers) của Jesse Vincent / Prime Radiant, giấy phép MIT · Bản nguồn: superpowers v7.0.2, commit `22f0b463e7a5e579904dd6211a520321035526f7` · Thích nghi 2026-11-27. Nội dung đã viết lại theo kỷ luật nhà, không chép nguyên văn; ví dụ được giữ ở dạng rút gọn vì nó là ví dụ dạy học xuyên suốt cả ba kỹ thuật.

## Kỹ thuật này là gì, dùng ở pha nào

Lỗi thường *nổ* ở sâu trong chuỗi lời gọi (call stack — dãy hàm gọi lồng nhau dẫn tới chỗ chương trình đang chạy): file bị tạo ở thư mục sai, lệnh chạy ở thư mục làm việc sai, dữ liệu hỏng chỉ lộ mặt ở tầng cuối. Bản năng là sửa ngay tại điểm nổ — nhưng điểm nổ chỉ là triệu chứng. **Truy vết nguyên nhân gốc** là đi ngược chuỗi lời gọi, từng tầng một, cho tới khi tìm được *điểm kích hoạt đầu tiên* (original trigger — nơi giá trị sai sinh ra hoặc quyết định sai được đưa ra), rồi sửa ở đó.

Trong khung 6 pha của skill `diagnosing-bugs`, kỹ thuật này phục vụ:

- **Pha 3 (giả thuyết):** chuỗi truy vết cho ra giả thuyết có căn cứ thay vì giả thuyết đoán từ triệu chứng — mỗi tầng đi ngược là một ứng viên nguyên nhân, và giả thuyết cuối phải nêu được dự đoán bác bỏ được như luật của Pha 3.
- **Pha 4 (đo đạc):** khi không truy ngược bằng đọc code được, gắn đo đạc bắt stack trace (toàn bộ chuỗi lời gọi tại một thời điểm) ngay *trước* thao tác nguy hiểm để lần sau lỗi xảy ra là biết ai gọi tới.

## Quy trình truy vết

1. **Quan sát triệu chứng.** Ghi đúng thông báo lỗi và bối cảnh, ví dụ: `git init` thất bại — hoặc tệ hơn, chạy thành công nhưng ở thư mục `~/project/packages/core` thay vì thư mục tạm.
2. **Tìm nguyên nhân trực tiếp.** Đoạn code nào trực tiếp gây ra nó? Ví dụ dòng chạy `git init` với tham số thư mục `cwd: projectDir`.
3. **Hỏi: ai gọi tới đây, với giá trị nào?** Đi lên một tầng: hàm nào truyền `projectDir` vào, hàm đó nhận nó từ đâu. Ghi lại giá trị thực tế ở mỗi tầng — trong ví dụ: `projectDir = ''` (chuỗi rỗng), và chuỗi rỗng làm `cwd` thì hệ điều hành hiểu là thư mục làm việc hiện tại, tức thư mục chứa mã nguồn.
4. **Lặp lại cho tới điểm kích hoạt đầu tiên.** Chuỗi rỗng sinh ra ở đâu? Một hàm setup test trả về `{ tempDir: '' }` làm giá trị khởi tạo, và test đọc giá trị đó *trước* hook `beforeEach` kịp điền thư mục thật. Đó là điểm gốc — mọi tầng dưới chỉ là nạn nhân.
5. **Dừng đúng chỗ.** Điểm gốc là nơi sửa. Tiêu chí nhận biết đã tới gốc: đi lên thêm một tầng nữa không còn làm thay đổi bản chất vấn đề — tầng trên chỉ truyền lại quyết định/giá trị sai của tầng này.

## Khi không truy ngược bằng mắt được: gắn stack trace

Chèn đo đạc ngay *trước* thao tác nguy hiểm (không phải sau khi nó đã hỏng), ghi kèm ngữ cảnh:

```typescript
async function gitInit(directory: string) {
  console.error('DEBUG git init:', {
    directory,
    cwd: process.cwd(),
    nodeEnv: process.env.NODE_ENV,
    stack: new Error().stack,
  });
  await execFileAsync('git', ['init'], { cwd: directory });
}
```

Luật khi gắn đo đạc kiểu này:

- Trong test, dùng `console.error` chứ không dùng logger của dự án — logger có thể bị tắt hoặc bị nuốt trong output test, còn `console.error` thì luôn hiện.
- Ghi *trước* thao tác, kèm các giá trị quyết định (thư mục, thư mục làm việc hiện tại, biến môi trường liên quan, mốc thời gian) — log sau khi lỗi đã xảy ra thường thiếu đúng ngữ cảnh cần nhất.
- Chạy lại vòng phản hồi của Pha 1 và lọc output theo tiền tố đã gắn (khớp kỷ luật gắn tiền tố `[DEBUG-...]` của Pha 4 trong SKILL.md — hai kỷ luật này là một: mọi đo đạc tạm phải tìm lại được bằng một lần grep để dọn ở Pha 6).
- Đọc stack trace theo ba thứ: tên file test/hàm gọi ở gần đầu chuỗi, số dòng kích hoạt lời gọi, và mẫu lặp (cùng một test gọi nhiều lần? cùng một tham số sai ở mọi lần?).

## Ví dụ xuyên suốt (bản rút gọn)

Triệu chứng: thư mục `.git` bị tạo trong `packages/core/` (mã nguồn) sau một lượt chạy test.

Chuỗi truy vết 5 tầng:

1. `git init` chạy trong `process.cwd()` ← vì tham số thư mục rỗng.
2. Tầng quản lý worktree nhận `projectDir` rỗng.
3. Tầng tạo session truyền chuỗi rỗng xuống.
4. Test đọc `context.tempDir` trước `beforeEach`.
5. Hàm setup trả `{ tempDir: '' }` ở khởi tạo.

Nguyên nhân gốc: biến cấp cao nhất bị đọc khi còn mang giá trị rỗng khởi tạo. Thuốc sửa tại gốc: biến đó thành một getter (hàm đọc có kiểm tra) — đọc trước `beforeEach` thì ném lỗi ngay tại chỗ đọc, thay vì để giá trị rỗng trôi xuống 4 tầng rồi nổ ở nơi vô tội. Sau khi sửa tại gốc, áp thêm kiểm chứng nhiều lớp (xem `kiem-chung-nhieu-lop.md`): 1.847 test đạt, ô nhiễm biến mất.

## Trường hợp đặc biệt: không biết test nào gây ô nhiễm

Khi một vật phẩm lạ (file, thư mục, trạng thái dùng chung) xuất hiện sau khi chạy cả bộ test mà không biết test nào tạo ra, đừng đoán — chia đôi theo từng file test bằng script `find-polluter.sh` nằm cùng thư mục references này:

```bash
bash references/find-polluter.sh '.git' 'src/**/*.test.ts'
```

Script chạy từng file test một, sau mỗi file kiểm tra vật phẩm đã xuất hiện chưa, dừng ở file đầu tiên tạo ra nó. Ghi chú riêng về script này nằm ở đầu file của nó — đọc trước khi dùng; nó phục vụ bước thu hẹp của Pha 2 (biết test nào gây ô nhiễm là thu hẹp được không gian giả thuyết ở Pha 3).

## Luật chốt

- **Không bao giờ chỉ sửa ở điểm nổ.** Điểm nổ là nơi lỗi *lộ*, hiếm khi là nơi lỗi *sinh*. Sửa ở điểm nổ mà không truy về gốc thì bug quay lại qua đường gọi khác.
- Truy vết là việc của Pha 3–4, không thay vòng phản hồi: chưa có vòng đỏ được ở Pha 1 thì chưa truy gì cả — truy vết trên một bug chưa tái hiện được là đọc code mò.
- Mỗi tầng đi ngược phải ghi lại giá trị thực tế đã truyền, không ghi "chắc là X" — chuỗi truy vết là bằng chứng, và giả thuyết ở Pha 3 đứng trên nó.
