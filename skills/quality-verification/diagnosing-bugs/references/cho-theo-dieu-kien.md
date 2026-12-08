# Chờ theo điều kiện (condition-based waiting)

> **Ghi công:** Thích nghi từ `systematic-debugging` (file `condition-based-waiting.md` và `condition-based-waiting-example.ts`) của bộ superpowers (obra/superpowers) của Jesse Vincent / Prime Radiant, giấy phép MIT · Bản nguồn: superpowers v7.0.2, commit `22f0b463e7a5e579904dd6211a520321035526f7` · Thích nghi 2026-11-27. Nội dung đã viết lại theo kỷ luật nhà; mã ví dụ ở cuối được tổng quát hoá từ ví dụ gốc (vốn gắn với một hệ thống sự kiện cụ thể) sang dạng dùng chung.

## Kỹ thuật này là gì, dùng ở pha nào

Test chập chờn (flaky test — test lúc đạt lúc trượt dù code không đổi) rất thường sinh ra từ một thói quen: *đoán* thời gian bằng độ trễ tuỳ tiện — `sleep 50ms`, `setTimeout(..., 300)` — rồi kiểm tra kết quả. Máy nhanh thì kịp, máy tải nặng hoặc CI (máy chạy kiểm thử tự động) chậm thì trượt. Đó là điều kiện đua (race condition — kết quả phụ thuộc vào thứ tự/thời điểm hai việc chạy song song hoàn thành) do chính test tạo ra.

**Chờ theo điều kiện** thay phép đoán bằng phép chờ đúng thứ mình cần: chờ cho tới khi *điều kiện quan tâm thực sự đúng* (sự kiện đã xuất hiện, trạng thái đã chuyển, file đã tồn tại), có trần thời gian chờ (timeout) rõ ràng.

Trong khung 6 pha của skill `diagnosing-bugs`, kỹ thuật này phục vụ:

- **Pha 1 (dựng vòng phản hồi):** vòng phản hồi cho bug chập chờn muốn *tất định* (cùng phán quyết mỗi lần chạy) thì khâu chờ trong vòng phải chờ theo điều kiện — vòng còn chứa `sleep` đoán mò là vòng chưa siết xong, và tỉ lệ tái hiện đo được sẽ nhiễu.
- **Pha 5 (test hồi quy):** test hồi quy viết từ ca tái hiện cũng phải chờ theo điều kiện, nếu không chính test hồi quy lại thành test chập chờn mới.

## Mẫu cốt lõi

```typescript
// TRƯỚC: đoán thời gian
await new Promise(r => setTimeout(r, 50));
const result = getResult();
expect(result).toBeDefined();

// SAU: chờ điều kiện
await waitFor(() => getResult() !== undefined);
const result = getResult();
expect(result).toBeDefined();
```

## Các dạng thường gặp

| Tình huống | Mẫu chờ |
|---|---|
| Chờ một sự kiện | `waitFor(() => events.find(e => e.type === 'DONE'))` |
| Chờ trạng thái | `waitFor(() => machine.state === 'ready')` |
| Chờ đủ số lượng | `waitFor(() => items.length >= 5)` |
| Chờ file xuất hiện | `waitFor(() => fs.existsSync(path))` |
| Điều kiện phức hợp | `waitFor(() => obj.ready && obj.value > 10)` |

## Hàm chờ dùng chung

```typescript
async function waitFor<T>(
  condition: () => T | undefined | null | false,
  description: string,
  timeoutMs = 5000
): Promise<T> {
  const startTime = Date.now();
  while (true) {
    const result = condition();
    if (result) return result;
    if (Date.now() - startTime > timeoutMs) {
      throw new Error(`Timeout waiting for ${description} after ${timeoutMs}ms`);
    }
    await new Promise(r => setTimeout(r, 10)); // thăm dò mỗi 10ms
  }
}
```

Ba lỗi hay gặp khi tự viết hàm chờ:

- **Thăm dò quá dày** (mỗi 1ms): đốt CPU vô ích. 10ms là nhịp mặc định đủ mịn cho gần như mọi test.
- **Không có timeout:** điều kiện không bao giờ đúng thì test treo vô hạn thay vì trượt kèm thông báo rõ. Luôn có trần, và thông báo lỗi phải nêu đang chờ cái gì.
- **Đọc dữ liệu cũ:** lưu trạng thái vào biến *trước* vòng chờ rồi kiểm biến đó — vòng chờ phải gọi hàm đọc (getter) *bên trong* vòng lặp để luôn thấy dữ liệu tươi.

## Ví dụ đầy đủ: ba hàm chờ theo sự kiện

Tổng quát hoá từ một ca gỡ lỗi thật (sửa 15 test chập chờn trong hạ tầng test của một hệ thống agent): nguồn sự kiện là bất kỳ đối tượng nào trả về danh sách sự kiện hiện có qua một hàm đọc.

```typescript
// Chờ một sự kiện thuộc loại cho trước xuất hiện
export function waitForEvent(
  getEvents: () => Array<{ type: string }>,
  eventType: string,
  timeoutMs = 5000
) {
  return new Promise((resolve, reject) => {
    const startTime = Date.now();
    const check = () => {
      const event = getEvents().find(e => e.type === eventType);
      if (event) {
        resolve(event);
      } else if (Date.now() - startTime > timeoutMs) {
        reject(new Error(`Timeout waiting for ${eventType} event after ${timeoutMs}ms`));
      } else {
        setTimeout(check, 10);
      }
    };
    check();
  });
}

// Chờ đủ số lượng sự kiện thuộc một loại
// (ví dụ chờ 2 sự kiện AGENT_MESSAGE: câu trả lời đầu + phần tiếp nối)
export function waitForEventCount(
  getEvents: () => Array<{ type: string }>,
  eventType: string,
  count: number,
  timeoutMs = 5000
) {
  return new Promise((resolve, reject) => {
    const startTime = Date.now();
    const check = () => {
      const matching = getEvents().filter(e => e.type === eventType);
      if (matching.length >= count) {
        resolve(matching);
      } else if (Date.now() - startTime > timeoutMs) {
        reject(new Error(
          `Timeout waiting for ${count} ${eventType} events after ${timeoutMs}ms (got ${matching.length})`
        ));
      } else {
        setTimeout(check, 10);
      }
    };
    check();
  });
}

// Chờ sự kiện khớp một điều kiện tự định nghĩa trên dữ liệu sự kiện
// (ví dụ sự kiện TOOL_RESULT mang đúng id lời gọi đang xét)
export function waitForEventMatch<T extends { type: string }>(
  getEvents: () => T[],
  predicate: (event: T) => boolean,
  description: string,
  timeoutMs = 5000
) {
  return new Promise((resolve, reject) => {
    const startTime = Date.now();
    const check = () => {
      const event = getEvents().find(predicate);
      if (event) {
        resolve(event);
      } else if (Date.now() - startTime > timeoutMs) {
        reject(new Error(`Timeout waiting for ${description} after ${timeoutMs}ms`));
      } else {
        setTimeout(check, 10);
      }
    };
    check();
  });
}
```

Ca thật tương ứng, trước và sau:

```typescript
// TRƯỚC (chập chờn): hy vọng tool bắt đầu trong 300ms, kết quả về trong 50ms
const messagePromise = agent.sendMessage('Execute tools');
await new Promise(r => setTimeout(r, 300));
agent.abort();
await messagePromise;
await new Promise(r => setTimeout(r, 50));
expect(toolResults.length).toBe(2); // trượt ngẫu nhiên

// SAU (tất định): chờ đúng sự kiện cần
const messagePromise = agent.sendMessage('Execute tools');
await waitForEventCount(getEvents, 'TOOL_CALL', 2);   // chờ tool thực sự bắt đầu
agent.abort();
await messagePromise;
await waitForEventCount(getEvents, 'TOOL_RESULT', 2); // chờ kết quả thực sự về
expect(toolResults.length).toBe(2); // luôn đạt
```

Kết quả đo được trong ca đó: tỉ lệ đạt 60% → 100%, thời gian chạy còn *nhanh hơn* 40% (vì không còn chờ thừa theo số đoán).

## Khi nào độ trễ cố định mới là đúng

Chỉ khi bản thân đối tượng kiểm thử *là* hành vi theo thời gian (debounce — gộp các lần gọi liên tiếp trong một khoảng lặng; throttle — giới hạn nhịp gọi): khi đó độ trễ cố định là một phần của khẳng định, không phải phép đoán. Ba điều kiện bắt buộc:

1. Trước hết vẫn chờ theo điều kiện cho sự kiện kích hoạt xảy ra.
2. Độ trễ tính từ một nhịp thời gian *đã biết* của hệ thống (ví dụ công cụ phát nhịp mỗi 100ms, cần 2 nhịp = 200ms), không phải số đoán.
3. Ghi chú ngay tại chỗ vì sao con số đó đúng.

```typescript
await waitForEvent(getEvents, 'TOOL_STARTED');        // 1) chờ điều kiện kích hoạt
await new Promise(r => setTimeout(r, 200));           // 2)+3) 200ms = 2 nhịp × 100ms, để kiểm tra đầu ra dở dang
```

## Luật chốt

- Thấy `sleep`/`setTimeout` trần trong test hoặc trong vòng phản hồi mà không kèm ghi chú thuộc trường hợp ngoại lệ trên: coi là nợ phải sửa trong chính lượt chẩn đoán đó, không để lại.
- Chờ theo điều kiện không có nghĩa là chờ vô hạn: mọi phép chờ đều có timeout và thông báo lỗi nêu rõ đang chờ gì — test trượt kèm câu "Timeout waiting for X" chẩn đoán được, test treo thì không.
