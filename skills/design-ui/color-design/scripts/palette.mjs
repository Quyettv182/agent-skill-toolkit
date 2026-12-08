#!/usr/bin/env node
// palette.mjs — sinh thang màu (tonal ramp) từ một màu hạt giống theo nguyên lý
// của recipe "astryx-oklch-v1" của Meta Astryx (MIT), viết lại gọn cho Muse:
//   - Làm việc trong OKLCH; tone 0..100 ánh xạ sang độ sáng OKLab bằng nghịch đảo CIE L*.
//   - Chroma đi theo đường bao (envelope) sin: thấp ở hai đầu sáng/tối, cao nhất ở giữa,
//     chuẩn hoá theo chroma của chính màu hạt giống.
//   - Hue cam/vàng (40–70°) được kéo nhẹ về đỏ ở các tone tối; hue xanh lá/cyan
//     (115–200°) bị giảm chroma ở tone cao, như bản gốc.
//   - Mọi màu xuất ra đều bị kẹp vào gamut sRGB bằng cách giảm chroma.
//   - Chế độ tối (dark): chroma x 0.85 như bản gốc.
// Dùng:
//   node palette.mjs <hex> [--name brand] [--stops 11|21] [--dark] [--css]
//   node palette.mjs contrast <hex-nen> <hex-chu>   → tỉ lệ tương phản WCAG
// Ví dụ: node palette.mjs '#B33A2B' --name retro --css

const clamp = (v, lo, hi) => Math.min(hi, Math.max(lo, v));
const normHue = (h) => ((h % 360) + 360) % 360;

// ---------- chuyển đổi hex <-> OKLCH (toán OKLab chuẩn của Björn Ottosson) ----------
function hexToRgb(hex) {
  const m = /^#?([0-9a-f]{6})$/i.exec(String(hex).trim());
  if (!m) throw new Error(`hex không hợp lệ: ${hex}`);
  const n = parseInt(m[1], 16);
  return [((n >> 16) & 255) / 255, ((n >> 8) & 255) / 255, (n & 255) / 255];
}
const srgbToLinear = (c) => (c <= 0.04045 ? c / 12.92 : Math.pow((c + 0.055) / 1.055, 2.4));
const linearToSrgb = (c) => (c <= 0.0031308 ? 12.92 * c : 1.055 * Math.pow(c, 1 / 2.4) - 0.055);

function rgbToOklch([r, g, b]) {
  const R = srgbToLinear(r), G = srgbToLinear(g), B = srgbToLinear(b);
  const l = Math.cbrt(0.4122214708 * R + 0.5363325363 * G + 0.0514459929 * B);
  const m = Math.cbrt(0.2119034982 * R + 0.6806995451 * G + 0.1073969566 * B);
  const s = Math.cbrt(0.0883024619 * R + 0.2817188376 * G + 0.6299787005 * B);
  const L = 0.2104542553 * l + 0.7936177850 * m - 0.0040720468 * s;
  const A = 1.9779984951 * l - 2.4285922050 * m + 0.4505937099 * s;
  const Bv = 0.0259040371 * l + 0.7827717662 * m - 0.8086757660 * s;
  return { L, C: Math.sqrt(A * A + Bv * Bv), H: normHue((Math.atan2(Bv, A) * 180) / Math.PI) };
}
function oklchToRgbRaw({ L, C, H }) {
  const rad = (H * Math.PI) / 180;
  const A = C * Math.cos(rad), Bv = C * Math.sin(rad);
  const l = Math.pow(L + 0.3963377774 * A + 0.2158037573 * Bv, 3);
  const m = Math.pow(L - 0.1055613458 * A - 0.0638541728 * Bv, 3);
  const s = Math.pow(L - 0.0894841775 * A - 1.2914855480 * Bv, 3);
  return [
    linearToSrgb(+4.0767416621 * l - 3.3077115913 * m + 0.2309699292 * s),
    linearToSrgb(-1.2684380046 * l + 2.6097574011 * m - 0.3413193965 * s),
    linearToSrgb(-0.0041960863 * l - 0.7034186147 * m + 1.7076147010 * s),
  ];
}
const inGamut = (rgb) => rgb.every((c) => c >= -0.0001 && c <= 1.0001);
function oklchToHex(oklch) {
  let { L, C, H } = oklch;
  let rgb = oklchToRgbRaw({ L, C, H });
  while (!inGamut(rgb) && C > 0.001) { C *= 0.92; rgb = oklchToRgbRaw({ L, C, H }); }
  const hex = rgb.map((c) => Math.round(clamp(c, 0, 1) * 255).toString(16).padStart(2, '0')).join('');
  return `#${hex.toUpperCase()}`;
}

// ---------- các hàm của recipe astryx-oklch-v1 ----------
function toneToOklabLightness(tone) {
  if (tone <= 0) return 0;
  if (tone >= 100) return 1;
  const relative = tone > 8 ? Math.pow((tone + 16) / 116, 3) : tone / 903.3;
  return Math.cbrt(relative);
}
const toneChromaEnvelope = (tone) => 0.18 + 0.82 * Math.sqrt(Math.max(0, Math.sin(Math.PI * clamp(tone / 100, 0, 1))));
function toneAdjustedHue(hue, tone) {
  const h = normHue(hue);
  if (h < 40 || h >= 70 || tone >= 50) return h;
  return normHue(h - 8 * Math.sqrt(clamp((50 - tone) / 40, 0, 1)));
}
function highToneChromaFactor(hue, tone) {
  if (tone <= 60) return 1;
  const t = clamp((tone - 60) / 35, 0, 1);
  const smooth = t * t * (3 - 2 * t);
  const h = normHue(hue);
  if (h >= 115 && h < 175) return 1 - 0.28 * smooth;
  if (h >= 175 && h < 200) return 1 - 0.4 * smooth;
  return 1;
}
const STOPS = {
  21: [0, 5, 10, 15, 20, 25, 30, 35, 40, 45, 50, 55, 60, 65, 70, 75, 80, 85, 90, 95, 100],
  11: [0, 10, 20, 30, 40, 50, 60, 70, 80, 90, 100],
};
const DARK_CHROMA_FACTOR = 0.85;

function buildRamp(seedHex, { stops = 11, dark = false } = {}) {
  const seed = rgbToOklch(hexToRgb(seedHex));
  const seedTone = clamp(116 * seed.L - 16, 0, 100);
  const seedEnv = toneChromaEnvelope(seedTone) || 1;
  return STOPS[stops].map((tone) => {
    const hue = toneAdjustedHue(seed.H, tone);
    let chroma = (seed.C * toneChromaEnvelope(tone)) / seedEnv;
    chroma *= highToneChromaFactor(hue, tone);
    if (dark) chroma *= DARK_CHROMA_FACTOR;
    return { tone, hex: oklchToHex({ L: toneToOklabLightness(tone), C: chroma, H: hue }) };
  });
}

// ---------- tương phản WCAG ----------
function luminance(hex) {
  const [r, g, b] = hexToRgb(hex).map(srgbToLinear);
  return 0.2126 * r + 0.7152 * g + 0.0722 * b;
}
function contrastRatio(a, b) {
  const [l1, l2] = [luminance(a), luminance(b)].sort((x, y) => y - x);
  return (l1 + 0.05) / (l2 + 0.05);
}

// ---------- CLI ----------
const args = process.argv.slice(2);
if (args[0] === 'contrast') {
  const ratio = contrastRatio(args[1], args[2]);
  const verdict = ratio >= 7 ? 'AAA' : ratio >= 4.5 ? 'AA (chữ thường)' : ratio >= 3 ? 'AA (chỉ chữ lớn / yếu tố đồ hoạ)' : 'KHÔNG ĐẠT';
  console.log(`${args[1]} trên ${args[2]}: ${ratio.toFixed(2)}:1 — ${verdict}`);
  process.exit(0);
}
const seedHex = args[0];
if (!seedHex) { console.error('Thiếu màu hạt giống. Xem hướng dẫn ở đầu file.'); process.exit(1); }
const opt = (flag, dflt) => { const i = args.indexOf(flag); return i >= 0 ? args[i + 1] : dflt; };
const name = opt('--name', 'brand');
const stops = Number(opt('--stops', '11'));
const dark = args.includes('--dark');
const ramp = buildRamp(seedHex, { stops, dark });
if (args.includes('--css')) {
  console.log(`:root {`);
  for (const { tone, hex } of ramp) console.log(`  --${name}-${tone}: ${hex};`);
  console.log(`}`);
} else {
  console.log(`Ramp từ ${seedHex.toUpperCase()}${dark ? ' (dark, chroma x0.85)' : ''} — ${stops} stops`);
  for (const { tone, hex } of ramp) console.log(`  tone ${String(tone).padStart(3)}  ${hex}`);
}
const seedToneHex = ramp.reduce((best, s) => (Math.abs(s.tone - 50) < Math.abs(best.tone - 50) ? s : best), ramp[0]).hex;
console.log(`Gợi ý kiểm nhanh: chữ trắng trên tone 50 (${seedToneHex}) = ${contrastRatio('#FFFFFF', seedToneHex).toFixed(2)}:1; chữ đen = ${contrastRatio('#000000', seedToneHex).toFixed(2)}:1`);
