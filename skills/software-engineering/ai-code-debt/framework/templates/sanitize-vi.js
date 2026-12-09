'use strict';
// TEMPLATE: Làm sạch văn bản tiếng Việt do người dùng nhập (tên hiển thị, lời nhắn, comment)
// và khớp từ khoá theo TỪ TRỌN VẸN.
// Sửa 2 lỗi AI điển hình: (1) không chuẩn hoá Unicode nên TTS/hiển thị vỡ với chữ kiểu toán học, ký tự lag;
// (2) dùng includes('que') trần để bắt ý định, bắt nhầm "quê", "quên", "quẹt"...

const WEIRD_SPAM_RE = /[\u{12000}-\u{1254F}\uFDFD\u2800-\u28FF\u2580-\u259F]|[\u0300-\u036F]{3,}/u;
const BRACKET_EMOTE_RE = /\[[^\]]{1,24}\]/g;
const ALLOWED_TEXT_RE = /[^0-9a-zA-ZÀÁÂÃÈÉÊÌÍÒÓÔÕÙÚÝàáâãèéêìíòóôõùúýĂăĐđĨĩŨũƠơƯưẠ-ỹ\s.,!?]/g;
const VI_LETTER_RE = /[a-zA-ZÀÁÂÃÈÉÊÌÍÒÓÔÕÙÚÝàáâãèéêìíòóôõùúýĂăĐđĨĩŨũƠơƯưẠ-ỹ]/g;
// Danh sách từ cấm phải dùng biên từ, không dùng substring trần. Mở rộng theo dữ kiện thật của sản phẩm.
const BAD_WORDS_RE = /(địt|lồn|cặc|lừa đảo|telegram)/i;

function normalize(raw) {
  return String(raw || '').normalize('NFKC').normalize('NFC');
}

function sanitizeText(raw, { maxLength = 120, fallback = '' } = {}) {
  const cleaned = normalize(raw)
    .replace(BRACKET_EMOTE_RE, ' ')
    .replace(ALLOWED_TEXT_RE, ' ')
    .replace(/([.,!?])\1+/g, '$1')
    .replace(/(.)\1{2,}/gi, '$1$1')
    .replace(/\s+/g, ' ')
    .replace(/^[.,!?\s-]+|[.,!?\s-]+$/g, '')
    .slice(0, maxLength);
  if (!cleaned || BAD_WORDS_RE.test(cleaned)) return fallback;
  const letters = cleaned.match(VI_LETTER_RE) || [];
  return letters.length >= 2 ? cleaned : fallback;
}

function isBlockedSpam(raw) {
  if (!raw) return true;
  const s = String(raw);
  return WEIRD_SPAM_RE.test(s) || BAD_WORDS_RE.test(s);
}

// Khớp ý định theo token: tách từ theo ranh giới không-phải-chữ, so sánh trọn từ.
function tokenize(text) {
  return new Set(String(text || '').toLowerCase().split(/[^\p{L}\p{N}]+/u).filter(Boolean));
}
function hasToken(tokens, ...words) {
  return words.some((w) => tokens.has(w));
}
function hasPhrase(lowerText, ...phrases) {
  return phrases.some((p) => lowerText.includes(p));
}

function sanitizeAvatarUrl(raw) {
  const u = String(raw || '').trim();
  if (!u || u.length > 500) return '';
  try {
    return new URL(u).protocol === 'https:' ? u : '';
  } catch (_) {
    return '';
  }
}

function escapeHtml(str) {
  return String(str || '')
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;');
}

module.exports = { sanitizeText, isBlockedSpam, tokenize, hasToken, hasPhrase, sanitizeAvatarUrl, escapeHtml, normalize };
