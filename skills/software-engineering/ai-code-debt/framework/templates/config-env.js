'use strict';
// TEMPLATE: Cấu hình qua biến môi trường + token quản trị an toàn.
// Dùng cho mọi tool AI-generated vốn hay hardcode kênh/tên/đường dẫn của tác giả.
// Cách dùng:
//   const { config, tokenMatches } = require('./config-env');
//   config.port, config.adminToken, config.isGeneratedToken
const crypto = require('crypto');

function parseOrigins(raw, fallback) {
  const list = String(raw || '').split(',').map((s) => s.trim()).filter(Boolean);
  return list.length ? list : fallback;
}

const generatedToken = process.env.ADMIN_TOKEN ? null : crypto.randomBytes(18).toString('hex');

const config = {
  port: Number(process.env.PORT) || 3000,
  adminToken: process.env.ADMIN_TOKEN || generatedToken,
  isGeneratedToken: Boolean(generatedToken),
  corsOrigins: parseOrigins(process.env.CORS_ORIGINS, ['http://localhost:3000', 'http://127.0.0.1:3000']),
  // Mọi tích hợp ngoài (kênh live, tài khoản mặc định...) PHẢI opt-in qua env, không giá trị mặc định của tác giả.
  externalTarget: process.env.EXTERNAL_TARGET || ''
};

function tokenMatches(candidate) {
  if (!candidate || typeof candidate !== 'string') return false;
  const a = Buffer.from(candidate);
  const b = Buffer.from(config.adminToken);
  return a.length === b.length && crypto.timingSafeEqual(a, b);
}

function isAdminHttp(req) {
  const header = req.headers['x-admin-token'] || '';
  const bearer = String(req.headers.authorization || '').replace(/^Bearer\s+/i, '');
  return tokenMatches(header) || tokenMatches(bearer);
}

module.exports = { config, tokenMatches, isAdminHttp };
