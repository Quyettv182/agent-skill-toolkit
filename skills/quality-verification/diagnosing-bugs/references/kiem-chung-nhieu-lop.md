# Kiểm chứng nhiều lớp (defense-in-depth)

> **Ghi công:** Thích nghi từ `systematic-debugging` (file `defense-in-depth.md`) của bộ superpowers (obra/superpowers) của Jesse Vincent / Prime Radiant, giấy phép MIT · Bản nguồn: superpowers v7.0.2, commit `22f0b463e7a5e579904dd6211a520321035526f7` · Thích nghi 2026-11-27. Nội dung đã viết lại theo kỷ luật nhà, không chép nguyên văn.

## Kỹ thuật này là gì, dùng ở pha nào

Khi bug sinh ra từ dữ liệu không hợp lệ, sửa xong ở một chỗ thường có cảm giác "đủ rồi". Không đủ: điểm kiểm tra duy nhất đó có thể bị vòng qua bởi một đường gọi khác, một lần tái cấu trúc sau này, hoặc một bản giả lập (mock — đối tượng giả thay thế phụ thuộc thật trong test) không đi qua nó. **Kiểm chứng nhiều lớp** — defense-in-depth, mượn khái niệm phòng thủ chiều sâu của ngành an toàn: đặt kiểm tra (validation) tại *mọi lớp* mà dữ liệu đi qua, để bug trở nên **không thể xảy ra về mặt cấu trúc**, thay vì chỉ "đã sửa ở một chỗ".

Trong khung 6 pha của skill `diagnosing-bugs`, kỹ thuật này thuộc **Pha 5 (sửa và test hồi quy)**: sau khi đã sửa tại nguyên nhân gốc (xem `truy-vet-nguyen-nhan-goc.md`), đây là bước biến thuốc sửa một điểm thành hàng rào nhiều lớp. Nó không thay thuốc sửa tại gốc — sửa tại gốc trước, bịt các lớp sau.

## Bốn lớp

### Lớp 1 — Kiểm tra ở cửa vào (entry point)

Chặn dữ liệu hiển nhiên sai ngay tại biên của API/hàm công khai, trước khi nó đi sâu vào hệ thống:

```typescript
function createProject(name: string, workingDirectory: string) {
  if (!workingDirectory || workingDirectory.trim() === '') {
    throw new Error('workingDirectory cannot be empty');
  }
  if (!existsSync(workingDirectory)) {
    throw new Error(`workingDirectory does not exist: ${workingDirectory}`);
  }
  if (!statSync(workingDirectory).isDirectory()) {
    throw new Error(`workingDirectory is not a directory: ${workingDirectory}`);
  }
  // ... mới làm việc thật
}
```

### Lớp 2 — Kiểm tra ở logic nghiệp vụ

Đảm bảo dữ liệu *có nghĩa* đối với thao tác cụ thể, ngay trong hàm làm việc đó — kể cả khi người gọi đã kiểm tra rồi, vì người gọi tương lai có thể không kiểm:

```typescript
function initializeWorkspace(projectDir: string, sessionId: string) {
  if (!projectDir) {
    throw new Error('projectDir required for workspace initialization');
  }
  // ... mới làm việc thật
}
```

### Lớp 3 — Chốt chặn theo môi trường (environment guard)

Chặn các thao tác nguy hiểm trong những ngữ cảnh cụ thể — ví dụ trong test thì cấm thao tác phá hoại chạy ra ngoài thư mục tạm:

```typescript
async function gitInit(directory: string) {
  if (process.env.NODE_ENV === 'test') {
    const normalized = normalize(resolve(directory));
    const tmpDir = normalize(resolve(tmpdir()));
    if (!normalized.startsWith(tmpDir)) {
      throw new Error(`Refusing git init outside temp dir during tests: ${directory}`);
    }
  }
  // ... mới chạy thật
}
```

### Lớp 4 — Đo đạc để lại dấu vết (debug instrumentation)

Khi ba lớp trên vẫn bị xuyên, lớp này đảm bảo lần sau điều tra được ngay: ghi log kèm stack trace (chuỗi lời gọi) và ngữ cảnh ngay trước thao tác nguy hiểm. Log này khác log gỡ lỗi tạm của Pha 4 — nó là đo đạc *thường trực có chủ đích* ở điểm nguy hiểm, giữ lại sau khi sửa, với mức log thấp (debug) để không làm nhiễu vận hành.

```typescript
async function gitInit(directory: string) {
  logger.debug('About to git init', {
    directory,
    cwd: process.cwd(),
    stack: new Error().stack,
  });
  // ... mới chạy thật
}
```

## Cách áp, từng bước

1. **Vẽ đường đi của dữ liệu hỏng.** Giá trị sai sinh ra ở đâu (điểm gốc đã tìm ở Pha 3–4), và nó đi qua những điểm nào trước khi gây hại?
2. **Liệt kê mọi điểm kiểm tra khả thi** dọc đường đi đó — cửa vào, từng hàm nghiệp vụ chạm vào nó, thao tác nguy hiểm ở cuối.
3. **Đặt kiểm tra ở từng lớp** theo bốn lớp trên. Mỗi lớp kiểm theo đúng vai của nó: lớp 1 kiểm tính hợp lệ hình thức, lớp 2 kiểm ý nghĩa nghiệp vụ, lớp 3 kiểm ngữ cảnh môi trường, lớp 4 để lại dấu vết.
4. **Thử xuyên từng lớp.** Cố tình vòng qua lớp 1 (gọi thẳng hàm trong, dùng mock) và xác nhận lớp 2 bắt được; tương tự xuống các lớp dưới. Lớp nào không bắt được ca xuyên thử của nó thì lớp đó chỉ là trang trí — sửa hoặc bỏ.

## Ví dụ xuyên suốt (tiếp ví dụ ở file truy vết)

Bug: `projectDir` rỗng làm `git init` chạy trong thư mục mã nguồn. Bốn lớp đã đặt:

- Lớp 1: hàm tạo project kiểm tra thư mục không rỗng, tồn tại, ghi được.
- Lớp 2: tầng quản lý workspace kiểm tra `projectDir` không rỗng.
- Lớp 3: tầng worktree từ chối `git init` ngoài thư mục tạm khi đang chạy test.
- Lớp 4: log stack trace ngay trước `git init`.

Trong quá trình kiểm thử các lớp này, *từng lớp đều bắt được những ca mà các lớp khác bỏ sót*: đường gọi khác vòng qua lớp 1, mock vòng qua lớp 2, ca biên trên nền tảng khác cần lớp 3, và lớp 4 chỉ ra các ca lạm dụng cấu trúc còn lại. Đó là bằng chứng thực tế cho luận điểm trung tâm: một lớp là không đủ, kể cả khi lớp đó trông rất chắc.

## Luật chốt

- Thứ tự không đổi: **sửa tại gốc trước** (Pha 5, theo truy vết), kiểm chứng nhiều lớp là bước bịt đường quay lại — đừng dùng nhiều lớp để che một nguyên nhân gốc chưa sửa; dữ liệu sai vẫn sinh ra và sẽ tìm đường khác.
- Mỗi lớp phải bắt được ca xuyên thử của chính nó ở bước 4; không kiểm chứng được thì đừng tính nó là một lớp.
- Lớp 4 (đo đạc thường trực) phải phân biệt với đo đạc tạm `[DEBUG-...]` của Pha 4: đo đạc tạm bị dọn ở Pha 6, đo đạc lớp 4 là một phần của thuốc sửa và ở lại — ghi rõ trong commit để người sau không dọn nhầm.
