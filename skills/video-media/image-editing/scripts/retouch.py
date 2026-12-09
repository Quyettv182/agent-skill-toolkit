#!/usr/bin/env python3
"""
retouch.py — Chuyển prompt retouch "cinematic emerald" từ LLM tạo sinh sang Python thuần.

Nguyên tắc: KHÔNG sinh pixel mới bằng mô hình tạo sinh. Mọi pixel đầu ra đều suy ra
từ pixel gốc bằng phép biến đổi xác định (deterministic), nên danh tính, khuôn mặt,
tỉ lệ cơ thể, trang phục, bố cục được giữ nguyên theo đúng nghĩa đen — điều mà
LLM tạo sinh chỉ hứa chứ không đảm bảo được.

Pipeline (thứ tự thực thi, khác thứ tự liệt kê trong prompt vì phụ thuộc dữ liệu):
  1. Denoise            — fastNlMeans (OpenCV)
  2. White balance + exposure + CLAHE trên kênh L (LAB)
  3. Mặt nạ chủ thể     — GrabCut (hoặc --mask do người dùng cấp, hoặc rembg nếu có)
     Mặt nạ da          — ngưỡng YCrCb kinh điển, giao với mặt nạ chủ thể
     Bản đồ sâu (proxy) — distance transform của vùng nền
  4. DOF / bokeh        — nền mờ tiến triển theo độ sâu + lớp highlight nở (bokeh balls)
  5. Sharpen chủ thể    — unsharp mask, chỉ áp lên chủ thể
  6. Grading emerald    — dịch hue xanh lá/vàng sang emerald trong HSV, bảo vệ vùng da
  7. Split-tone + S-curve — bóng nhuốm emerald-teal, highlight nhuốm vàng ấm
  8. Sương mù           — nhiễu fractal (value noise, seed cố định) x độ sâu x nền
  9. Tia nắng           — chùm tia hình học từ 1 điểm nguồn, screen blend, + bloom
 10. Vignette + hạt film — làm tối góc kiểu moody + grain đơn sắc
 11. (Tuỳ chọn) inpaint cổ điển cho vật gây nhiễu NHỎ qua --inpaint-mask
     (Tuỳ chọn) upscale Lanczos --upscale 2 (không tạo chi tiết mới)

Giới hạn trung thực (xem PHAN-TICH-PROMPT.md):
  - "Remove distractions" lớn / ngữ nghĩa: Python cổ điển KHÔNG làm được.
    Chỉ inpaint được vật nhỏ khi người dùng tự vẽ mask.
  - "Recover fine details": chỉ làm lộ chi tiết ĐÃ CÓ (CLAHE/unsharp),
    không khôi phục được chi tiết đã mất. LLM "khôi phục" là bịa chi tiết mới.
  - "High-resolution": không có super-resolution trong bản thuần này.

Dùng:
  python retouch.py input.jpg -o output.jpg [--fog 0.4] [--rays 0.55]
                    [--sun 0.8,0.05] [--mask subject.png] [--debug-dir debug/]
Yêu cầu: opencv-python-headless, numpy, pillow (chỉ cho ghi file dự phòng).
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

import cv2
import numpy as np

# ---------------------------------------------------------------- utilities

def to_u8(img_f: np.ndarray) -> np.ndarray:
    return np.clip(img_f * 255.0, 0, 255).astype(np.uint8)


def to_f(img_u8: np.ndarray) -> np.ndarray:
    return img_u8.astype(np.float32) / 255.0


def feather(mask_u8: np.ndarray, k: int) -> np.ndarray:
    """Mask 0..255 -> float 0..1 đã làm mềm biên."""
    if k % 2 == 0:
        k += 1
    m = cv2.GaussianBlur(mask_u8.astype(np.float32) / 255.0, (k, k), 0)
    return np.clip(m, 0, 1)


def blend(base: np.ndarray, over: np.ndarray, alpha: np.ndarray) -> np.ndarray:
    """base/over: HxWx3 float; alpha: HxW float 0..1."""
    a = alpha[..., None]
    return base * (1 - a) + over * a


def value_noise(h: int, w: int, rng: np.random.Generator,
                octaves=(4, 8, 16, 32, 64)) -> np.ndarray:
    """Nhiễu fractal từ value noise nhiều octave — sương mù thủ tục, seed cố định."""
    total = np.zeros((h, w), np.float32)
    amp_sum = 0.0
    for i, cells in enumerate(octaves):
        amp = 1.0 / (i + 1)
        small = rng.random((cells, cells)).astype(np.float32)
        up = cv2.resize(small, (w, h), interpolation=cv2.INTER_CUBIC)
        total += up * amp
        amp_sum += amp
    total /= amp_sum
    total = (total - total.min()) / (total.max() - total.min() + 1e-6)
    return total

# ---------------------------------------------------------------- stage 1-2

def denoise(img_u8: np.ndarray, strength: int = 7) -> np.ndarray:
    if strength <= 0:
        return img_u8
    return cv2.fastNlMeansDenoisingColored(img_u8, None, strength, strength, 7, 21)


def white_balance_grayworld(img_f: np.ndarray) -> np.ndarray:
    means = img_f.reshape(-1, 3).mean(axis=0)
    gray = means.mean()
    # kẹp chặt: gray-world vỡ khi cảnh bị một màu áp đảo (rừng xanh) -> da bị hồng/giả
    gains = np.clip(gray / np.maximum(means, 1e-6), 0.88, 1.15)
    return np.clip(img_f * gains, 0, 1)


def correct_exposure(img_f: np.ndarray, target: float = 0.42) -> np.ndarray:
    """Gamma tự động đưa độ sáng trung bình về target (0.42 = hơi tối kiểu moody)."""
    lum = float((0.114 * img_f[..., 0] + 0.587 * img_f[..., 1] + 0.299 * img_f[..., 2]).mean())
    if lum <= 1e-4:
        return img_f
    gamma = np.log(max(target, 1e-4)) / np.log(lum)
    gamma = float(np.clip(gamma, 0.6, 1.6))
    return np.clip(img_f ** gamma, 0, 1)


def clahe_lightness(img_u8: np.ndarray, clip: float = 2.0) -> np.ndarray:
    lab = cv2.cvtColor(img_u8, cv2.COLOR_BGR2LAB)
    l, a, b = cv2.split(lab)
    l2 = cv2.createCLAHE(clipLimit=clip, tileGridSize=(8, 8)).apply(l)
    return cv2.cvtColor(cv2.merge([l2, a, b]), cv2.COLOR_LAB2BGR)

# ---------------------------------------------------------------- stage 3: masks

def subject_mask_grabcut(img_u8: np.ndarray) -> np.ndarray:
    """GrabCut khởi tạo bằng MASK (không dùng RECT thuần — bản RECT đã test và
    rớt mất đầu chủ thể vì chỉ giữ vùng màu khác biệt nhất).
    - viền ảnh = nền chắc chắn
    - ellipse trung tâm + vùng da trong khung trung tâm = tiền cảnh chắc chắn/khả thi
    - còn lại trong khung trung tâm = tiền cảnh khả thi"""
    h, w = img_u8.shape[:2]
    mask = np.full((h, w), cv2.GC_PR_BGD, np.uint8)
    x0, x1, y0, y1 = int(w * 0.14), int(w * 0.86), int(h * 0.03), int(h * 0.97)
    mask[y0:y1, x0:x1] = cv2.GC_PR_FGD
    b = max(6, int(min(h, w) * 0.03))
    mask[:b, :] = mask[-b:, :] = cv2.GC_BGD
    mask[:, :b] = mask[:, -b:] = cv2.GC_BGD
    # lõi chủ thể chắc chắn: ellipse giữa khung, hơi lệch lên (đầu/thân trên)
    core = np.zeros((h, w), np.uint8)
    cv2.ellipse(core, (w // 2, int(h * 0.52)), (int(w * 0.13), int(h * 0.30)), 0, 0, 360, 255, -1)
    mask[core == 255] = cv2.GC_FGD
    # pixel da nằm trong khung trung tâm -> tiền cảnh chắc chắn (mặt/tay)
    ycrcb = cv2.cvtColor(img_u8, cv2.COLOR_BGR2YCrCb)
    skin = cv2.inRange(ycrcb, np.array([0, 133, 77], np.uint8), np.array([255, 173, 127], np.uint8))
    central = np.zeros((h, w), np.uint8)
    central[y0:y1, x0:x1] = 255
    mask[(skin > 0) & (central > 0)] = cv2.GC_FGD
    bgd = np.zeros((1, 65), np.float64)
    fgd = np.zeros((1, 65), np.float64)
    cv2.grabCut(img_u8, mask, None, bgd, fgd, 6, cv2.GC_INIT_WITH_MASK)
    out = np.where((mask == cv2.GC_FGD) | (mask == cv2.GC_PR_FGD), 255, 0).astype(np.uint8)
    # dọn mask: đóng lỗ, bỏ đảo nhỏ
    kernel = np.ones((7, 7), np.uint8)
    out = cv2.morphologyEx(out, cv2.MORPH_CLOSE, kernel, iterations=2)
    out = cv2.morphologyEx(out, cv2.MORPH_OPEN, kernel, iterations=1)
    n, labels, stats, _ = cv2.connectedComponentsWithStats(out, 8)
    if n > 1:  # giữ vùng lớn nhất
        biggest = 1 + int(np.argmax(stats[1:, cv2.CC_STAT_AREA]))
        out = np.where(labels == biggest, 255, 0).astype(np.uint8)
    return out


def subject_mask(img_u8: np.ndarray, mask_path: str | None) -> np.ndarray:
    if mask_path:
        m = cv2.imread(mask_path, cv2.IMREAD_GRAYSCALE)
        if m is None:
            raise SystemExit(f"Không đọc được mask: {mask_path}")
        if m.shape != img_u8.shape[:2]:
            m = cv2.resize(m, (img_u8.shape[1], img_u8.shape[0]))
        return (m > 127).astype(np.uint8) * 255
    try:  # rembg (mô hình U2Net chạy local) nếu môi trường có — tốt hơn GrabCut
        from rembg import remove, new_session  # type: ignore
        from PIL import Image
        import io
        pil = Image.fromarray(cv2.cvtColor(img_u8, cv2.COLOR_BGR2RGB))
        out = remove(pil, session=new_session("u2net_human_seg"), only_mask=True)
        m = np.array(out)
        # Guard: model có thể trả mask gần rỗng (ảnh vẽ/tổng hợp, tư thế lạ,
        # người quay lưng...) — mask rỗng nghĩa là chủ thể sẽ bị xử như nền
        # (mờ + phủ sương). Dưới 2% diện tích thì rơi về GrabCut thay vì tin model.
        if m.size and float((m > 127).mean()) >= 0.02:
            return m
    except Exception:
        pass
    return subject_mask_grabcut(img_u8)


def skin_mask(img_u8: np.ndarray, subject: np.ndarray) -> np.ndarray:
    """Da theo ngưỡng YCrCb kinh điển: Cr 133-173, Cb 77-127."""
    ycrcb = cv2.cvtColor(img_u8, cv2.COLOR_BGR2YCrCb)
    lo = np.array([0, 133, 77], np.uint8)
    hi = np.array([255, 173, 127], np.uint8)
    skin = cv2.inRange(ycrcb, lo, hi)
    skin = cv2.bitwise_and(skin, subject)
    kernel = np.ones((5, 5), np.uint8)
    skin = cv2.morphologyEx(skin, cv2.MORPH_CLOSE, kernel, iterations=2)
    return skin


def depth_proxy(subject_f: np.ndarray) -> np.ndarray:
    """Độ sâu giả lập: khoảng cách từ biên chủ thể vào sâu trong nền, chuẩn hoá 0..1."""
    bg = ((1 - subject_f) > 0.5).astype(np.uint8)
    dist = cv2.distanceTransform(bg, cv2.DIST_L2, 5)
    p95 = np.percentile(dist, 95) if dist.max() > 0 else 1.0
    return np.clip(dist / max(p95, 1e-6), 0, 1).astype(np.float32)

# ---------------------------------------------------------------- stage 4-5: DOF

def disc_kernel(radius: int) -> np.ndarray:
    k = np.zeros((2 * radius + 1, 2 * radius + 1), np.float32)
    cv2.circle(k, (radius, radius), radius, 1.0, -1)
    return k / k.sum()


def apply_dof(img_f: np.ndarray, subject_f: np.ndarray, depth: np.ndarray,
              strength: float = 1.0) -> np.ndarray:
    """Nền mờ tiến triển theo độ sâu + highlight nở thành bokeh tròn.
    Chủ thể giữ nguyên 100% (không blur)."""
    if strength <= 0:
        return img_f
    h, w = img_f.shape[:2]
    scale = min(h, w) / 800.0  # bán kính tỉ lệ theo kích thước ảnh
    # nền mờ 2 cấp
    blur_near = cv2.GaussianBlur(img_f, (0, 0), sigmaX=max(2, 6 * scale * strength))
    blur_far = cv2.GaussianBlur(img_f, (0, 0), sigmaX=max(4, 16 * scale * strength))
    d = cv2.GaussianBlur(depth, (0, 0), 8)[..., None]
    bg = blur_near * (1 - d) + blur_far * d
    # lớp bokeh: highlight trên ngưỡng nở ra bằng kernel đĩa tròn
    highlights = np.clip(img_f - 0.68, 0, 1) * 2.2
    r = max(5, int(13 * scale * strength))
    bokeh = cv2.filter2D(highlights, -1, disc_kernel(r))
    bg = np.clip(bg + bokeh * 0.85, 0, 1)
    return blend(bg, img_f, subject_f)


def sharpen_subject(img_f: np.ndarray, subject_f: np.ndarray,
                    amount: float = 0.55) -> np.ndarray:
    blur = cv2.GaussianBlur(img_f, (0, 0), 3)
    sharp = np.clip(img_f + amount * (img_f - blur), 0, 1)
    return blend(img_f, sharp, subject_f * 0.9)

# ---------------------------------------------------------------- stage 6-7: grade

def emerald_grade(img_f: np.ndarray, skin_f: np.ndarray, strength: float = 1.0) -> np.ndarray:
    """Dịch hue vùng xanh lá / vàng-xanh / cyan sang emerald (H~75 trên thang OpenCV 0-179
    = 150 độ), tăng bão hoà riêng cho xanh, giảm bão hoà tổng thể nhẹ cho moody.
    Vùng da được loại trừ hoàn toàn khỏi dịch hue."""
    if strength <= 0:
        return img_f
    hsv = cv2.cvtColor(to_u8(img_f), cv2.COLOR_BGR2HSV).astype(np.float32)
    h, s, v = hsv[..., 0], hsv[..., 1], hsv[..., 2]
    # trọng số theo khoảng hue cần dịch: 22..95 (vàng-xanh -> cyan-xanh)
    weight = np.clip(1 - np.abs(h - 58) / 38.0, 0, 1) ** 2  # đỉnh tại xanh lá H=58
    target = 75.0  # emerald
    h_new = h + (target - h) * weight * 0.65 * strength
    s_new = s * (1 + 0.30 * weight * strength)          # xanh giàu hơn
    s_new = s_new * (1 - 0.10 * strength * (1 - weight))  # phần còn lại lặng đi (moody)
    hsv[..., 0] = np.mod(h_new, 180)
    hsv[..., 1] = np.clip(s_new, 0, 255)
    graded = to_f(cv2.cvtColor(hsv.astype(np.uint8), cv2.COLOR_HSV2BGR))
    # bảo vệ da: vùng da lấy lại màu TRƯỚC grade
    return blend(graded, img_f, skin_f)


def split_tone_and_scurve(img_f: np.ndarray, strength: float = 1.0) -> np.ndarray:
    lum = (0.114 * img_f[..., 0] + 0.587 * img_f[..., 1] + 0.299 * img_f[..., 2])[..., None]
    # S-curve (smoothstep blend) — tương phản điện ảnh, vẫn giữ chi tiết vùng tối
    s_curve = 3 * img_f ** 2 - 2 * img_f ** 3
    out = (1 - 0.35 * strength) * img_f + 0.35 * strength * s_curve
    # split tone: bóng -> emerald-teal (BGR: 0.06,0.10,0.02), highlight -> vàng ấm (0.02,0.06,0.10)
    shadow_tint = np.array([0.06, 0.10, 0.02], np.float32)
    high_tint = np.array([0.02, 0.06, 0.10], np.float32)
    out += shadow_tint * (1 - lum) ** 2 * 0.5 * strength
    out += high_tint * lum ** 2 * 0.5 * strength
    # nâng nhẹ vùng tối nhất để giữ chi tiết bóng (detailed shadows)
    out = np.clip(out, 0, 1)
    out = out * 0.96 + 0.02 * (1 - lum)
    return np.clip(out, 0, 1)

# ---------------------------------------------------------------- stage 8-9: atmosphere

def apply_fog(img_f: np.ndarray, subject_f: np.ndarray, depth: np.ndarray,
              strength: float = 0.4, seed: int = 42) -> tuple[np.ndarray, np.ndarray]:
    if strength <= 0:
        return img_f, np.zeros(img_f.shape[:2], np.float32)
    h, w = img_f.shape[:2]
    rng = np.random.default_rng(seed)
    noise = value_noise(h, w, rng)
    # sương dày hơn ở nền xa + dải thấp của khung hình (sương đọng vùng trũng)
    vertical = np.linspace(0.35, 1.0, h, dtype=np.float32)[:, None]
    density = (1 - subject_f) * (0.30 + 0.70 * depth) * (0.55 + 0.45 * noise) * vertical
    density = cv2.GaussianBlur(density, (0, 0), 12)
    alpha = np.clip(density * strength, 0, 0.85)
    fog_color = np.array([0.78, 0.83, 0.74], np.float32)  # xám-xanh ngọc nhạt (BGR)
    out = blend(img_f, np.broadcast_to(fog_color, img_f.shape).copy(), alpha)
    # màn sương toàn cục rất nhẹ cho không khí
    out = out * 0.97 + fog_color * 0.03 * strength
    return np.clip(out, 0, 1), alpha


def apply_sun_rays(img_f: np.ndarray, subject_f: np.ndarray,
                   sun_xy: tuple[float, float] = (0.80, 0.04),
                   strength: float = 0.55, seed: int = 7,
                   skin_f: np.ndarray | None = None) -> tuple[np.ndarray, np.ndarray]:
    if strength <= 0:
        return img_f, np.zeros(img_f.shape[:2], np.float32)
    h, w = img_f.shape[:2]
    sx, sy = int(sun_xy[0] * w), int(sun_xy[1] * h)
    rng = np.random.default_rng(seed)
    rays = np.zeros((h, w), np.float32)
    # chùm tia hình học: các nêm tam giác hẹp toả xuống-trái từ điểm nguồn
    for angle_deg in rng.uniform(118, 168, size=14):  # hướng tia (độ, hệ ảnh)
        width_deg = rng.uniform(1.2, 4.5)
        length = max(h, w) * 1.6
        a1 = np.deg2rad(angle_deg - width_deg / 2)
        a2 = np.deg2rad(angle_deg + width_deg / 2)
        pts = np.array([[sx, sy],
                        [sx + length * np.cos(a1), sy - length * np.sin(a1) * -1],
                        [sx + length * np.cos(a2), sy - length * np.sin(a2) * -1]], np.int32)
        # hệ ảnh: y hướng xuống; tia đi xuống nên dùng +sin
        pts = np.array([[sx, sy],
                        [int(sx + length * np.cos(a1)), int(sy + length * np.sin(a1))],
                        [int(sx + length * np.cos(a2)), int(sy + length * np.sin(a2))]], np.int32)
        cv2.fillPoly(rays, [pts], float(rng.uniform(0.25, 1.0)))
    rays = cv2.GaussianBlur(rays, (0, 0), 18)
    # tia yếu dần theo khoảng cách từ nguồn
    yy, xx = np.mgrid[0:h, 0:w]
    dist = np.sqrt((xx - sx) ** 2 + (yy - sy) ** 2) / (max(h, w) * 1.1)
    rays *= np.clip(1.15 - dist, 0, 1)
    # tia mạnh trên nền/sương, nhẹ trên chủ thể, nhẹ nhất trên da (tránh cháy mặt)
    rays *= (0.35 + 0.65 * (1 - subject_f))
    if skin_f is not None:
        rays *= (1 - 0.55 * skin_f)
    # quầng sáng tại nguồn
    glow = np.exp(-dist ** 2 * 6) * 0.8
    rays = np.clip(rays + glow, 0, 1) * strength
    warm = np.array([0.75, 0.92, 1.0], np.float32)  # vàng ấm (BGR)
    # screen blend
    light = rays[..., None] * warm
    out = 1 - (1 - img_f) * (1 - light)
    return np.clip(out, 0, 1), rays

# ---------------------------------------------------------------- stage 10

def vignette_and_grain(img_f: np.ndarray, subject_f: np.ndarray,
                       vignette: float = 0.32, grain: float = 0.5, seed: int = 3) -> np.ndarray:
    h, w = img_f.shape[:2]
    yy, xx = np.mgrid[0:h, 0:w]
    cx, cy = w / 2, h / 2
    dist = np.sqrt(((xx - cx) / (w * 0.72)) ** 2 + ((yy - cy) / (h * 0.72)) ** 2)
    vig = 1 - vignette * np.clip(dist - 0.45, 0, 1) ** 2
    out = img_f * vig[..., None]
    if grain > 0:
        rng = np.random.default_rng(seed)
        g = rng.normal(0, 0.018 * grain, (h, w, 1)).astype(np.float32)
        out = out + g * (1.2 - (0.114 * out[..., 0] + 0.587 * out[..., 1] + 0.299 * out[..., 2])[..., None])
    return np.clip(out, 0, 1)

# ---------------------------------------------------------------- pipeline

def retouch(img_u8: np.ndarray, args) -> tuple[np.ndarray, dict]:
    debug: dict[str, np.ndarray] = {}
    img = denoise(img_u8, args.denoise)
    if args.inpaint_mask:
        m = cv2.imread(args.inpaint_mask, cv2.IMREAD_GRAYSCALE)
        if m is None:
            raise SystemExit(f"Không đọc được inpaint mask: {args.inpaint_mask}")
        img = cv2.inpaint(img, (m > 127).astype(np.uint8) * 255, 6, cv2.INPAINT_TELEA)
    img_f = correct_exposure(white_balance_grayworld(to_f(img)))
    img_f = to_f(clahe_lightness(to_u8(img_f)))

    subj_u8 = subject_mask(to_u8(img_f), args.mask)
    coverage = float((subj_u8 > 0).mean())
    if not (0.04 < coverage < 0.85):
        print(f"CẢNH BÁO: mask chủ thể phủ {coverage:.0%} ảnh — khả nghi. "
              "Cân nhắc cấp --mask thủ công hoặc cài rembg để tách chủ thể tốt hơn.",
              file=sys.stderr)
    subject_f = feather(subj_u8, 15)
    skin_f = feather(skin_mask(to_u8(img_f), subj_u8), 9)
    depth = depth_proxy(subject_f)
    debug.update(mask_subject=to_u8(subject_f[..., None].repeat(3, 2)),
                 mask_skin=to_u8(skin_f[..., None].repeat(3, 2)),
                 depth=to_u8(depth[..., None].repeat(3, 2)))

    img_f = apply_dof(img_f, subject_f, depth, args.dof)
    img_f = sharpen_subject(img_f, subject_f)
    img_f = emerald_grade(img_f, skin_f, args.emerald)
    img_f = split_tone_and_scurve(img_f, args.emerald)
    img_f, fog_a = apply_fog(img_f, subject_f, depth, args.fog)
    img_f, rays = apply_sun_rays(img_f, subject_f, args.sun, args.rays, skin_f=skin_f)
    debug.update(fog_alpha=to_u8(fog_a[..., None].repeat(3, 2)),
                 rays=to_u8(rays[..., None].repeat(3, 2)))
    img_f = vignette_and_grain(img_f, subject_f, grain=args.grain)
    if args.upscale and args.upscale != 1:
        img_f = cv2.resize(img_f, None, fx=args.upscale, fy=args.upscale,
                           interpolation=cv2.INTER_LANCZOS4)
    return to_u8(img_f), debug


def parse_sun(s: str) -> tuple[float, float]:
    x, y = s.split(",")
    return float(x), float(y)


def main() -> None:
    p = argparse.ArgumentParser(description="Retouch cinematic emerald bằng Python thuần (không LLM).")
    p.add_argument("input")
    p.add_argument("-o", "--output", default="output.jpg")
    p.add_argument("--mask", help="PNG mask chủ thể (trắng=chủ thể). Tin cậy nhất.")
    p.add_argument("--inpaint-mask", help="PNG mask vật nhỏ cần xoá bằng inpaint cổ điển.")
    p.add_argument("--fog", type=float, default=0.40)
    p.add_argument("--rays", type=float, default=0.55)
    p.add_argument("--sun", type=parse_sun, default=(0.80, 0.04), help="x,y tương đối 0..1, vd 0.8,0.04")
    p.add_argument("--dof", type=float, default=1.0, help="Độ mạnh xoá phông/bokeh")
    p.add_argument("--emerald", type=float, default=1.0)
    p.add_argument("--denoise", type=int, default=7)
    p.add_argument("--grain", type=float, default=0.5)
    p.add_argument("--upscale", type=int, default=1, choices=[1, 2])
    p.add_argument("--debug-dir", help="Thư mục ghi mask/depth/fog/rays để kiểm chứng.")
    args = p.parse_args()

    img = cv2.imread(args.input, cv2.IMREAD_COLOR)
    if img is None:
        raise SystemExit(f"Không đọc được ảnh: {args.input}")
    out, debug = retouch(img, args)
    if not cv2.imwrite(args.output, out, [cv2.IMWRITE_JPEG_QUALITY, 95]):
        raise SystemExit(f"Không ghi được: {args.output}")
    print(f"OK {args.input} {img.shape[1]}x{img.shape[0]} -> {args.output} {out.shape[1]}x{out.shape[0]}")
    if args.debug_dir:
        d = Path(args.debug_dir)
        d.mkdir(parents=True, exist_ok=True)
        for name, im in debug.items():
            cv2.imwrite(str(d / f"{name}.png"), im)
        print(f"debug -> {d}/ ({', '.join(debug)})")


if __name__ == "__main__":
    main()
