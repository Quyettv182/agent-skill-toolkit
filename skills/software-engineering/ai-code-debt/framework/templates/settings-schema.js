'use strict';
// TEMPLATE: Settings có schema thay vì spread tự do `{...state.settings, ...params}`.
// Lỗi AI điển hình: client gửi key gì server nhận key đó và lưu xuống đĩa (kể cả key lạ, sai kiểu,
// ngoài khoảng), đồng thời key client cần thì server mặc định lại không có.
// Cách dùng: định nghĩa SCHEMA 1 lần, mọi lần cập nhật đều qua validateSettings().

// rule: 'boolean' | 'string' | [min, max] cho số
const SETTINGS_SCHEMA = {
  featureEnabled: 'boolean',
  voiceName: 'string',
  musicVolume: [0, 1],
  ttsVolume: [0, 1],
  density: [0, 2],
  intervalMs: [2000, 60000]
};

const SETTINGS_DEFAULTS = {
  featureEnabled: true,
  voiceName: 'default',
  musicVolume: 0.65,
  ttsVolume: 0.95,
  density: 1.0,
  intervalMs: 9500
};

function validateSettings(params = {}, schema = SETTINGS_SCHEMA) {
  const out = {};
  for (const [key, rule] of Object.entries(schema)) {
    if (!(key in params)) continue;
    const v = params[key];
    if (rule === 'boolean' && typeof v === 'boolean') out[key] = v;
    else if (rule === 'string' && typeof v === 'string' && v.length > 0 && v.length <= 40) out[key] = v;
    else if (Array.isArray(rule) && typeof v === 'number' && Number.isFinite(v)) {
      out[key] = Math.min(rule[1], Math.max(rule[0], v));
    }
  }
  return out;
}

function mergeSettings(current, params, schema = SETTINGS_SCHEMA) {
  return { ...current, ...validateSettings(params, schema) };
}

module.exports = { SETTINGS_SCHEMA, SETTINGS_DEFAULTS, validateSettings, mergeSettings };
