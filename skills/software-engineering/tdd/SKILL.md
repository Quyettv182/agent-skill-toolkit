---
name: "tdd"
description: "Phát triển tính năng hoặc sửa bug theo TDD đúng cách: test kiểm hành vi qua giao diện công khai chứ không kiểm chi tiết triển khai, và đi theo lát cắt dọc từng viên đạn rạch (một test, một phần triển khai) thay vì viết hết test rồi mới viết hết code. Dùng khi người dùng muốn làm test-first, nhắc red-green-refactor, hoặc khi giao việc code cần tiêu chí nghiệm thu bằng test."
---
# Phát triển theo test (TDD lát cắt dọc)

> **Credits:** Thích nghi từ skill `tdd` của Matt Pocock (MIT) trong kho VAS (huytran1120/vie-agentic-skills)

_Thích nghi cho Muse từ skill `tdd` của Matt Pocock (repo mattpocock/skills, MIT) trong kho VAS `được lưu kèm trong thư viện cá nhân Ba file tham chiếu gốc (ví dụ test tốt/xấu, hướng dẫn mock, tín hiệu refactor) được giữ nguyên ở thư mục `references/` kèm thư mục này, cùng `UPSTREAM-LICENSE.txt`._

## Khi nào dùng (When to Use)

- Người dùng muốn làm test-first, nhắc red-green-refactor, hoặc giao việc code cần tiêu chí nghiệm thu bằng test.
- Phát triển tính năng hoặc sửa bug theo TDD: test kiểm hành vi qua giao diện công khai (không kiểm chi tiết triển khai), đi theo lát cắt dọc từng viên đạn rạch — một test, một phần triển khai.


## Triết lý

**Nguyên tắc lõi**: Test phải kiểm **hành vi** qua giao diện công khai, không kiểm chi tiết triển khai. Code có thể thay toàn bộ bên trong; test không nên phải thay theo.

- **Test tốt** mang tính tích hợp: chạy đường code thật qua API công khai, đọc như một bản spec — "user can checkout with valid cart" nói đúng năng lực nào tồn tại. Test như vậy sống sót qua refactor vì nó không quan tâm cấu trúc bên trong.
- **Test xấu** dính vào triển khai: mock cộng tác viên nội bộ, test method private, hoặc kiểm chứng vòng ngoài (truy vấn thẳng database thay vì qua giao diện). Dấu hiệu cảnh báo: đổi tên một hàm nội bộ mà test vỡ, dù hành vi không đổi — test đó đang test triển khai, không phải hành vi.

Xem ví dụ ở `references/tests.md` và hướng dẫn mock ở `references/mocking.md`.

## Chống khuôn mẫu: lát cắt ngang

**KHÔNG viết toàn bộ test trước rồi mới viết toàn bộ code.** Đó là "lát cắt ngang" — coi RED là "viết hết test" và GREEN là "viết hết code". Nó sinh ra test kém:

- Test viết hàng loạt kiểm hành vi *tưởng tượng*, không phải hành vi *thật*.
- Cuối cùng test hình dạng của sự vật (cấu trúc dữ liệu, chữ ký hàm) thay vì hành vi người dùng thấy.
- Test trở nên vô cảm với thay đổi thật: đạt khi hành vi đã hỏng, trượt khi hành vi vẫn đúng.
- Tự chạy vượt đèn pha: chốt cấu trúc test trước khi hiểu phần triển khai.

**Cách đúng**: lát cắt dọc bằng viên đạn rạch (tracer bullet). Một test → một phần triển khai → lặp lại. Mỗi test đáp lại điều đã học từ vòng trước; vì vừa viết code xong, ta biết chính xác hành vi nào quan trọng và kiểm nó thế nào.

```
SAI (ngang):                    ĐÚNG (dọc):
RED:   test1..test5             RED→GREEN: test1→impl1
GREEN: impl1..impl5             RED→GREEN: test2→impl2
                                RED→GREEN: test3→impl3 ...
```

## Quy trình

### 1. Lên kế hoạch

- Khi khám phá codebase, đọc `CONTEXT.md`, `AGENTS.md`, `GOAL.md`/`SPEC*.md` nếu có, để tên test và từ vựng giao diện khớp ngôn ngữ nghiệp vụ của dự án, và tôn trọng các quyết định kiến trúc đã ghi trong khu vực sắp chạm.
- Trước khi viết code, chốt với người dùng:
  - [ ] Giao diện công khai cần thay đổi những gì
  - [ ] Những hành vi nào sẽ test (theo thứ tự ưu tiên)
  - [ ] Cơ hội tạo module sâu (giao diện nhỏ, triển khai sâu) ở đâu
  - [ ] Danh sách các hành vi cần test (hành vi, không phải bước triển khai)
  - [ ] Người dùng duyệt kế hoạch
- Hỏi đúng trọng tâm: "Giao diện công khai nên trông thế nào? Những hành vi nào quan trọng nhất cần test?" Không thể test mọi thứ — tập trung sức vào đường trọng yếu và logic phức tạp, không dàn đều cho mọi trường hợp biên.
- Khi skill này được dùng trong một phiếu việc của `coding-agent-orchestrator`, danh sách hành vi ở bước này chính là tiêu chí nghiệm thu ghi trong phiếu; lệnh chạy test của dự án là bằng chứng nghiệm thu.

### 2. Viên đạn rạch

Viết MỘT test khẳng định MỘT điều về hệ thống:

```
RED:   Viết test cho hành vi đầu tiên → test trượt
GREEN: Viết code tối thiểu để đạt → test đạt
```

Viên đạn này chứng minh đường đi thông suốt đầu-cuối.

### 3. Vòng lặp tăng dần

Với mỗi hành vi còn lại:

```
RED:   Viết test tiếp theo → trượt
GREEN: Code tối thiểu để đạt → đạt
```

Luật trong vòng lặp:

- Mỗi lần một test.
- Chỉ đủ code để đạt test hiện tại.
- Không đoán trước test tương lai.
- Test bám hành vi quan sát được.

### 4. Refactor

Sau khi mọi test đều đạt, tìm ứng viên refactor theo `references/refactoring.md`:

- [ ] Trích xuất phần trùng lặp
- [ ] Làm module sâu hơn (giấu độ phức tạp sau giao diện đơn giản)
- [ ] Áp SOLID ở chỗ tự nhiên
- [ ] Xem code mới hé lộ điều gì về code cũ
- [ ] Chạy lại test sau mỗi bước refactor

**Không bao giờ refactor khi đang RED.** Về GREEN trước.

## Checklist mỗi vòng

```
[ ] Test mô tả hành vi, không mô tả triển khai
[ ] Test chỉ dùng giao diện công khai
[ ] Test vẫn đạt nếu refactor nội bộ
[ ] Code là tối thiểu cho test này
[ ] Không thêm tính năng suy đoán
```

## Báo cáo kết quả

- Báo cáo nghiệm thu phải kèm số liệu thật đã chạy: lệnh test đã dùng, số test đạt/trượt, trích output chính. Không báo "xong" chỉ bằng khẳng định.
- Khối mang logic trạng thái/quy tắc không được phép sai (tiền, điểm, quyền, máy trạng thái, parser, giao thức) thì kiểm bằng thuộc tính theo skill `property-verification`, không chỉ bằng ví dụ của TDD.

## Điểm agent hay đoán sai

- Viết hết test trước rồi mới viết code (đi ngang) thay vì lát cắt dọc từng viên đạn rạch: một test, một phần triển khai.
- Viết test kiểm chi tiết triển khai thay vì hành vi qua giao diện công khai.
