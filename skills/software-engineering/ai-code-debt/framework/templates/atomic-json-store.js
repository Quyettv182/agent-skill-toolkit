'use strict';
// TEMPLATE: Lưu state ra file JSON một cách an toàn.
// Thay thế mẫu AI hay sinh: fs.writeFile đè trực tiếp lên file chính, lỗi parse thì về mặc định và mất hết dữ liệu.
// Đảm bảo: ghi qua file .tmp rồi rename (nguyên tử trên cùng filesystem), giữ 1 bản .bak,
// nạp hỏng file chính thì thử .bak trước khi dùng mặc định, có móc prune() để cắt tỉa dữ liệu phình vô hạn.
const fs = require('fs');
const path = require('path');

class AtomicJsonStore {
  constructor(filePath, defaultValue, { debounceMs = 1000, prune = null } = {}) {
    this.filePath = filePath;
    this.defaultValue = defaultValue;
    this.debounceMs = debounceMs;
    this.prune = prune;
    this.timer = null;
    fs.mkdirSync(path.dirname(filePath), { recursive: true });
  }

  load() {
    for (const candidate of [this.filePath, this.filePath + '.bak']) {
      try {
        if (fs.existsSync(candidate)) {
          return JSON.parse(fs.readFileSync(candidate, 'utf8'));
        }
      } catch (_) { /* thử ứng viên tiếp theo */ }
    }
    return JSON.parse(JSON.stringify(this.defaultValue));
  }

  scheduleSave(getValue) {
    clearTimeout(this.timer);
    this.timer = setTimeout(() => this.saveNow(getValue).catch(() => {}), this.debounceMs);
  }

  async saveNow(getValue) {
    const value = getValue();
    if (this.prune) this.prune(value);
    const tmp = this.filePath + '.tmp';
    await fs.promises.writeFile(tmp, JSON.stringify(value, null, 2), 'utf8');
    try { await fs.promises.copyFile(this.filePath, this.filePath + '.bak'); } catch (_) {}
    await fs.promises.rename(tmp, this.filePath);
  }
}

module.exports = { AtomicJsonStore };
