#!/usr/bin/env python3
"""Kiểm mask sau khi lan: đếm khung rỗng và bắt mask "nhảy" giữa hai khung kề.

Mã gốc tự viết của nhà; chỉ cần numpy + Pillow, không cần SAM 2/torch — chạy
được ở bất kỳ máy nào có thư mục mask. Phục vụ cổng chất lượng (SKILL.md mục 6)
và bước kiểm trong quy trình chuẩn (mục 2).

Vào : thư mục masks/ do sam2_mask_theo_lo.py sinh ra (masks/<obj_id>/<frame>.png)
Ra  : báo cáo chữ + JSON (--json-out): mỗi vật thể gồm tổng số khung, số khung
      rỗng, và danh sách khung "nhảy" — độ chồng lấp (IoU) với khung trước tụt
      dưới --iou-nguong (mặc định 0.5) trong khi cả hai khung đều có mask.
"""
import argparse
import json
from pathlib import Path

import numpy as np
from PIL import Image


def load_mask(path: Path) -> np.ndarray:
    return np.array(Image.open(path).convert("L")) > 0


def check_object(obj_dir: Path, iou_threshold: float) -> dict:
    files = sorted(obj_dir.glob("*.png"))
    empty, jumps = [], []
    prev = None
    prev_name = None
    for f in files:
        mask = load_mask(f)
        if not mask.any():
            empty.append(f.stem)
            prev = None
            prev_name = None
            continue
        if prev is not None:
            inter = np.logical_and(mask, prev).sum()
            union = np.logical_or(mask, prev).sum()
            iou = float(inter) / float(union) if union else 1.0
            if iou < iou_threshold:
                jumps.append({"frame": f.stem, "prev_frame": prev_name,
                              "iou": round(iou, 3)})
        prev = mask
        prev_name = f.stem
    return {"obj_id": obj_dir.name, "total_frames": len(files),
            "empty_frames": empty, "empty_count": len(empty), "jumps": jumps}


def main() -> int:
    ap = argparse.ArgumentParser(description="Kiểm dãy PNG mask: khung rỗng + mask nhảy.")
    ap.add_argument("--masks-dir", required=True, help="Thư mục masks/ cần kiểm")
    ap.add_argument("--iou-nguong", type=float, default=0.5,
                    help="Ngưỡng IoU tối thiểu giữa hai khung kề (mặc định 0.5)")
    ap.add_argument("--json-out", help="Ghi báo cáo JSON ra file này (tuỳ chọn)")
    args = ap.parse_args()

    root = Path(args.masks_dir)
    obj_dirs = sorted(d for d in root.iterdir() if d.is_dir())
    if not obj_dirs:
        print("Không thấy thư mục vật thể nào trong %s" % root)
        return 2
    report = {"masks_dir": str(root), "iou_threshold": args.iou_nguong,
              "objects": [check_object(d, args.iou_nguong) for d in obj_dirs]}
    for o in report["objects"]:
        print("Vật thể %s: %d khung, %d rỗng, %d điểm nhảy"
              % (o["obj_id"], o["total_frames"], o["empty_count"], len(o["jumps"])))
        if o["empty_frames"]:
            print("  khung rỗng: %s" % ", ".join(o["empty_frames"]))
        for j in o["jumps"]:
            print("  nhảy tại khung %s (IoU với %s = %.3f)"
                  % (j["frame"], j["prev_frame"], j["iou"]))
    if args.json_out:
        Path(args.json_out).write_text(
            json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
