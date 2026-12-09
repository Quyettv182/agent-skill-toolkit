// Kiểm chứng các template trong ../templates — chạy: node --test tests/templates.test.js
const { test } = require('node:test');
const assert = require('node:assert');
const fs = require('fs');
const os = require('os');
const path = require('path');

const { sanitizeText, tokenize, hasToken, sanitizeAvatarUrl } = require('../templates/sanitize-vi');
const { validateSettings } = require('../templates/settings-schema');
const { AtomicJsonStore } = require('../templates/atomic-json-store');
const { assertAllowedHost } = require('../templates/rpc-guard');
const { EventAggregator } = require('../templates/event-aggregator');

test('sanitize + token: không bắt nhầm từ chứa chuỗi con', () => {
  const tokens = tokenize('quê em mùa nước lũ');
  assert.ok(!hasToken(tokens, 'quẻ', 'que'));
  assert.ok(hasToken(tokenize('cho con gieo quẻ'), 'quẻ'));
  assert.strictEqual(sanitizeAvatarUrl('javascript:alert(1)'), '');
  assert.ok(sanitizeText('Cầu bình an cho gia đình').includes('bình an'));
});

test('settings: key lạ bị bỏ, số bị kẹp khoảng', () => {
  const out = validateSettings({ musicVolume: 9, hack: 1, featureEnabled: true }, {
    musicVolume: [0, 1], featureEnabled: 'boolean'
  });
  assert.deepStrictEqual(out, { musicVolume: 1, featureEnabled: true });
});

test('atomic store: lưu có .bak, nạp lại được, file chính hỏng thì dùng .bak', async () => {
  const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'store-'));
  const file = path.join(dir, 'state.json');
  const store = new AtomicJsonStore(file, { n: 0 }, { debounceMs: 10 });
  assert.deepStrictEqual(store.load(), { n: 0 });
  await store.saveNow(() => ({ n: 1 }));
  await store.saveNow(() => ({ n: 2 }));
  assert.deepStrictEqual(store.load(), { n: 2 });
  fs.writeFileSync(file, '{hỏng json', 'utf8');
  assert.deepStrictEqual(store.load(), { n: 1 }); // rơi về .bak
  fs.rmSync(dir, { recursive: true, force: true });
});

test('SSRF guard: chỉ host trong allowlist qua được', () => {
  const allowed = new Set(['tiktok.com', 'www.tiktok.com']);
  assert.strictEqual(assertAllowedHost('https://www.tiktok.com/@x/live', allowed), 'www.tiktok.com');
  assert.throws(() => assertAllowedHost('http://169.254.169.254/latest', allowed));
});

test('aggregator: gộp nhiều sự kiện trong cửa sổ thành 1 lần flush', async () => {
  const flushed = [];
  const agg = new EventAggregator({ windowMs: 30, maxPerKey: 50, flush: (k, c) => flushed.push([k, c]) });
  agg.add('u1', 10, null);
  agg.add('u1', 15, null);
  agg.add('u2', 5, null);
  await new Promise((r) => setTimeout(r, 70));
  assert.deepStrictEqual(flushed.sort(), [['u1', 25], ['u2', 5]]);
});
