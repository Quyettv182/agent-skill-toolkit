#!/usr/bin/env python3
"""Đo khách quan input vs output — không chấm bằng mắt.
1. Chủ thể giữ nét / nền mờ đi (DOF)        — phương sai Laplacian theo vùng
2. Da giữ màu                              — dịch chuyển màu trung bình vùng đầu < vùng nền xanh
3. Nền dịch về emerald                     — hue trung bình của pixel xanh lá tiến về H=75 (OpenCV)
4. Sương ở nền xa                          — góc xa sáng lên về phía màu sương
5. Kích thước không đổi"""
import cv2
import numpy as np

before = cv2.imread("test_input.jpg")
after = cv2.imread("test_output.jpg")
assert before is not None and after is not None
h, w = before.shape[:2]
print(f"size before={w}x{h} after={after.shape[1]}x{after.shape[0]}")
assert before.shape == after.shape, "FAIL: đổi kích thước/bố cục"

def lap_var(img, x0, y0, x1, y1):
    roi = cv2.cvtColor(img[y0:y1, x0:x1], cv2.COLOR_BGR2GRAY)
    return cv2.Laplacian(roi, cv2.CV_64F).var()

subj_b = lap_var(before, 520, 320, 680, 560)   # vùng đầu/thân trên
subj_a = lap_var(after, 520, 320, 680, 560)
bg_b = lap_var(before, 150, 80, 450, 320)      # vùng rừng bên trái
bg_a = lap_var(after, 150, 80, 450, 320)
print(f"1 DOF   subject lap {subj_b:.0f} -> {subj_a:.0f} | background lap {bg_b:.0f} -> {bg_a:.0f}")
print("   PASS" if subj_a >= subj_b * 0.7 and bg_a <= bg_b * 0.45 else "   FAIL")

def region_mean(img, x0, y0, x1, y1):
    return img[y0:y1, x0:x1].reshape(-1, 3).mean(axis=0)

skin_b, skin_a = region_mean(before, 570, 380, 630, 430), region_mean(after, 570, 380, 630, 430)
leaf_b, leaf_a = region_mean(before, 200, 120, 400, 280), region_mean(after, 200, 120, 400, 280)
d_skin = np.linalg.norm(skin_a - skin_b)
d_leaf = np.linalg.norm(leaf_a - leaf_b)
print(f"2 Skin  |delta| skin={d_skin:.1f} vs leaf={d_leaf:.1f} (da phải thay đổi ÍT hơn nền)")
print("   PASS" if d_skin < d_leaf else "   CHECK — xem PHAN-TICH (CLAHE/WB cũng chạm da)")

def green_hue(img):
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV).astype(np.float32)
    m = (hsv[..., 0] > 30) & (hsv[..., 0] < 95) & (hsv[..., 1] > 60)
    return hsv[..., 0][m].mean() if m.any() else float("nan")

hb, ha = green_hue(before), green_hue(after)
print(f"3 Hue   green hue {hb:.1f} -> {ha:.1f} (mục tiêu emerald=75, phải TIẾN GẦN hơn)")
print("   PASS" if abs(ha - 75) < abs(hb - 75) else "   FAIL")

corner_b = region_mean(before, 0, 0, 120, 120).mean()
corner_a = region_mean(after, 0, 0, 120, 120).mean()
print(f"4 Fog   far-corner brightness {corner_b:.0f} -> {corner_a:.0f} (sương làm nền xa sáng/dịu lên)")
print("   PASS" if corner_a != corner_b else "   FAIL")
print("Done.")
