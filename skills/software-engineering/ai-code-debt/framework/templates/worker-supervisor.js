'use strict';
// TEMPLATE: Tiến trình con thường trú (TTS, inference, transcoder...) có giám sát.
// Sửa lỗi AI điển hình: spawn 1 lần, worker chết thì tính năng chết theo tới khi restart tay,
// và ghi vào stdin đã chết gây lỗi không xử lý.
// Giao thức: JSON từng dòng qua stdin/stdout, request có id, response khớp id.
const { spawn } = require('child_process');

class WorkerSupervisor {
  constructor({ command, args = [], cwd, timeoutMs = 30000, maxRestartDelayMs = 30000, onStatus = null }) {
    this.command = command;
    this.args = args;
    this.cwd = cwd;
    this.timeoutMs = timeoutMs;
    this.maxRestartDelayMs = maxRestartDelayMs;
    this.onStatus = onStatus;
    this.proc = null;
    this.ready = false;
    this.buffer = '';
    this.pending = new Map();
    this.counter = 0;
    this.restartAttempts = 0;
    this.stopped = false;
  }

  start() {
    this.proc = spawn(this.command, this.args, { cwd: this.cwd, stdio: ['pipe', 'pipe', 'pipe'] });
    this.proc.stdout.on('data', (chunk) => {
      this.buffer += chunk.toString('utf8');
      const lines = this.buffer.split('\n');
      this.buffer = lines.pop() || '';
      for (const line of lines) {
        if (!line.trim()) continue;
        let msg;
        try { msg = JSON.parse(line); } catch (_) { continue; }
        if (msg.type === 'ready') {
          this.ready = true;
          this.restartAttempts = 0;
          if (this.onStatus) this.onStatus('ready');
        } else if (msg.type === 'result' && msg.id != null) {
          const entry = this.pending.get(msg.id);
          if (entry) {
            clearTimeout(entry.timer);
            this.pending.delete(msg.id);
            entry.resolve(msg);
          }
        }
      }
    });
    this.proc.stdin.on('error', () => {});
    this.proc.on('exit', (code) => {
      this.ready = false;
      for (const [, item] of this.pending) {
        clearTimeout(item.timer);
        item.resolve({ ok: false, error: `worker exited (${code})` });
      }
      this.pending.clear();
      if (!this.stopped) {
        this.restartAttempts += 1;
        const delay = Math.min(1000 * 2 ** (this.restartAttempts - 1), this.maxRestartDelayMs);
        setTimeout(() => { if (!this.stopped) this.start(); }, delay);
      }
    });
  }

  call(payload) {
    return new Promise((resolve) => {
      if (!this.proc || !this.ready) return resolve({ ok: false, error: 'worker not ready' });
      const id = ++this.counter;
      const timer = setTimeout(() => {
        this.pending.delete(id);
        resolve({ ok: false, error: 'worker timeout' });
      }, this.timeoutMs);
      this.pending.set(id, { resolve, timer });
      try {
        if (!this.proc.stdin.writable) throw new Error('stdin not writable');
        this.proc.stdin.write(JSON.stringify({ id, ...payload }) + '\n');
      } catch (e) {
        clearTimeout(timer);
        this.pending.delete(id);
        resolve({ ok: false, error: String(e.message || e) });
      }
    });
  }

  stop() {
    this.stopped = true;
    if (this.proc) this.proc.kill();
  }
}

module.exports = { WorkerSupervisor };
