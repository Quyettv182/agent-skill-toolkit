#!/usr/bin/env python3
"""Sinh ảnh test 'chân dung trong rừng' bằng hình học thuần, để kiểm chứng pipeline.
Không phải ảnh đẹp — nó có đủ 4 vùng cần đo: nền xanh lá, điểm sáng (bokeh),
chủ thể trung tâm, vùng da (đầu người)."""
import cv2
import numpy as np

rng = np.random.default_rng(11)
h, w = 800, 1200
img = np.zeros((h, w, 3), np.float32)
# nền rừng: gradient xanh đứng
for y in range(h):
    t = y / h
    img[y, :] = (0.10 + 0.05 * t, 0.32 - 0.10 * t, 0.08 + 0.03 * t)  # BGR xanh lá
img = np.clip(img + rng.normal(0, 0.02, img.shape), 0, 1)
u8 = (img * 255).astype(np.uint8)
# tán lá: vòng tròn xanh nhiều tông
for _ in range(500):
    c = (int(rng.integers(0, w)), int(rng.integers(0, h)))
    r = int(rng.integers(6, 34))
    g = int(rng.integers(50, 130))
    cv2.circle(u8, c, r, (int(g * 0.45), g, int(g * 0.35)), -1)
# điểm sáng nắng xuyên lá (để test bokeh)
for _ in range(60):
    c = (int(rng.integers(0, w)), int(rng.integers(0, int(h * 0.6))))
    cv2.circle(u8, c, int(rng.integers(3, 10)), (220, 245, 235), -1)
# thân cây hai bên
cv2.rectangle(u8, (60, 0), (130, h), (35, 55, 70), -1)
cv2.rectangle(u8, (1060, 0), (1140, h), (35, 55, 70), -1)
# --- chủ thể: người ở trung tâm ---
cx = w // 2
skin = (145, 185, 235)   # BGR tông da
shirt = (60, 70, 170)    # áo đỏ gỉ (tránh xanh, tránh da)
# thân
cv2.ellipse(u8, (cx, 880), (210, 300), 0, 0, 360, shirt, -1)
cv2.rectangle(u8, (cx - 210, 560), (cx + 210, 800), shirt, -1)
# đầu + tóc
cv2.circle(u8, (cx, 400), 105, skin, -1)
cv2.ellipse(u8, (cx, 345), (110, 70), 0, 180, 360, (30, 40, 60), -1)
# mắt đơn giản để có chi tiết đo độ nét
cv2.circle(u8, (cx - 38, 405), 7, (30, 30, 30), -1)
cv2.circle(u8, (cx + 38, 405), 7, (30, 30, 30), -1)
cv2.ellipse(u8, (cx, 465), (28, 12), 0, 0, 180, (90, 90, 150), 3)
cv2.imwrite("test_input.jpg", u8, [cv2.IMWRITE_JPEG_QUALITY, 95])
print("test_input.jpg", u8.shape)
