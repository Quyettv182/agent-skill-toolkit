'use strict';
// TEMPLATE: Gộp sự kiện tần suất cao + broadcast state có coalesce.
// Sửa lỗi AI điển hình: mỗi like/comment đều tính lại leaderboard từ toàn bộ dữ liệu,
// serialize toàn bộ state và broadcast cho mọi client, khiến chi phí mỗi sự kiện tăng theo tuổi của phiên.

class EventAggregator {
  // Gộp theo key trong cửa sổ windowMs, gọi flush(key, summedCount, lastItem) 1 lần.
  constructor({ windowMs = 500, maxPerKey = 50, flush }) {
    this.windowMs = windowMs;
    this.maxPerKey = maxPerKey;
    this.flush = flush;
    this.pending = new Map();
    this.timer = null;
  }

  add(key, count, item) {
    const cur = this.pending.get(key) || { count: 0, item: null };
    cur.count = Math.min(this.maxPerKey, cur.count + count);
    cur.item = item;
    this.pending.set(key, cur);
    if (!this.timer) {
      this.timer = setTimeout(() => {
        this.timer = null;
        for (const [k, v] of this.pending) this.flush(k, v.count, v.item);
        this.pending.clear();
      }, this.windowMs);
    }
  }
}

class CoalescedBroadcaster {
  // Nhiều lần yêu cầu broadcast state trong khoảng windowMs chỉ thành 1 lần gửi với state mới nhất.
  constructor({ windowMs = 250, getState, send }) {
    this.windowMs = windowMs;
    this.getState = getState;
    this.send = send;
    this.timer = null;
  }

  request() {
    if (this.timer) return;
    this.timer = setTimeout(() => {
      this.timer = null;
      this.send(this.getState());
    }, this.windowMs);
  }
}

// Memo hoá render theo chữ ký dữ liệu: chỉ dựng lại DOM khi phần dữ liệu liên quan thật sự đổi.
function memoSignature(items, pick) {
  return JSON.stringify(items.map(pick));
}

module.exports = { EventAggregator, CoalescedBroadcaster, memoSignature };
