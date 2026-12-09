'use strict';
// TEMPLATE: Phân tầng method/endpoint thành PUBLIC và CONTROL + chặn URL ngoài allowlist.
// Sửa 3 lỗi AI điển hình: (1) mọi method đều gọi được không cần token, kể cả reset/kết nối ra ngoài;
// (2) CORS mở *; (3) server fetch bất kỳ URL nào người gọi đưa vào (SSRF).
// Giả định dùng kèm config-env.js (isAdminHttp).

// PUBLIC: chỉ đọc hoặc hành động tự phục vụ, hoàn nguyên được, đã có rate limit/cooldown ở tầng nghiệp vụ.
// CONTROL: phá huỷ dữ liệu, đổi cấu hình, kết nối ra hệ thống ngoài, phát nội dung tuỳ ý. Bắt buộc token.
const CONTROL_METHODS = new Set([
  'admin.reset',
  'admin.updateSettings',
  'external.connect',
  'external.disconnect',
  'content.speakArbitrary'
]);

function rpcAuthError(id) {
  return {
    status: 401,
    body: {
      jsonrpc: '2.0',
      id: id ?? null,
      error: { code: -32001, message: 'Method này cần token quản trị (X-Admin-Token)' }
    }
  };
}

// Middleware kiểu Express cho endpoint /rpc
function makeRpcGuard({ isAdminHttp, controlMethods = CONTROL_METHODS }) {
  return function guard(req, res, next) {
    const { id, method } = req.body || {};
    if (method && controlMethods.has(method) && !isAdminHttp(req)) {
      const err = rpcAuthError(id);
      return res.status(err.status).json(err.body);
    }
    return next();
  };
}

// CORS theo allowlist, không mở *
function corsOrigin(allowlist) {
  return function origin(origin, cb) {
    if (!origin || allowlist.includes(origin)) return cb(null, true);
    return cb(null, false);
  };
}

// Chỉ cho fetch tới host trong allowlist khi URL do người dùng cung cấp.
function assertAllowedHost(rawUrl, allowedHosts) {
  let host = '';
  try { host = new URL(rawUrl).hostname.toLowerCase(); } catch (_) {}
  if (!allowedHosts.has(host)) {
    throw new Error(`Chỉ chấp nhận link thuộc: ${[...allowedHosts].join(', ')}`);
  }
  return host;
}

module.exports = { CONTROL_METHODS, rpcAuthError, makeRpcGuard, corsOrigin, assertAllowedHost };
