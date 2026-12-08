#!/usr/bin/env python3
"""Script keo của nhà cho SAM 2: một đoạn clip -> dãy PNG mask theo vật thể + manifest.

Mã gốc tự viết của nhà (không chép mã Meta). Chỉ gọi thư viện `sam2` ở bản ghim
2b90b9f5ceec907a1c18123530e92e794ad901a4 như một thư viện đã cài trong môi trường
chạy (xem SKILL.md mục 3-4). Script này KHÔNG tự tải trọng số và KHÔNG được chạy
trên máy phân tích — chỉ chạy trong lượt thử cô lập / môi trường đã duyệt.

Hợp đồng (theo mẫu đầu ra của tools/vos_inference.py upstream):
  Vào : --frames-dir  thư mục khung hình của MỘT đoạn clip (JPEG/PNG, tên tăng dần)
        --prompts     file JSON {"objects": [{"obj_id": 1, "frame_idx": 0,
                        "points": [[x, y], ...], "labels": [1, 0, ...],
                        "box": [x0, y0, x1, y1]}]}  (points/labels/box: có cái nào dùng cái đó)
        --checkpoint  file .pt SAM 2.1 đã đối chiếu SHA-256 hai kênh (SKILL.md mục 3)
  Ra  : <output-dir>/masks/<obj_id:03d>/<frame:05d>.png  PNG nhị phân 0/255
        <output-dir>/manifest.json  truy vết: biến thể, SHA-256 trọng số, prompt, thống kê mask
"""
import argparse
import hashlib
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

SAM2_COMMIT = "2b90b9f5ceec907a1c18123530e92e794ad901a4"
VARIANTS = {
    "tiny": ("configs/sam2.1/sam2.1_hiera_t.yaml", "sam2.1_hiera_tiny.pt"),
    "small": ("configs/sam2.1/sam2.1_hiera_s.yaml", "sam2.1_hiera_small.pt"),
    "base_plus": ("configs/sam2.1/sam2.1_hiera_b+.yaml", "sam2.1_hiera_base_plus.pt"),
    "large": ("configs/sam2.1/sam2.1_hiera_l.yaml", "sam2.1_hiera_large.pt"),
}


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def load_prompts(path: Path) -> list:
    data = json.loads(path.read_text(encoding="utf-8"))
    objects = data.get("objects")
    if not isinstance(objects, list) or not objects:
        raise ValueError("File prompt phải có danh sách 'objects' không rỗng.")
    for obj in objects:
        if "obj_id" not in obj or "frame_idx" not in obj:
            raise ValueError("Mỗi vật thể bắt buộc có obj_id và frame_idx: %r" % obj)
        if not obj.get("points") and not obj.get("box"):
            raise ValueError("Vật thể %s cần ít nhất points hoặc box." % obj["obj_id"])
        if obj.get("points") and len(obj["points"]) != len(obj.get("labels", [])):
            raise ValueError("Vật thể %s: points và labels phải dài bằng nhau." % obj["obj_id"])
    return objects


def main() -> int:
    ap = argparse.ArgumentParser(description="SAM 2: sinh mask bám vật thể cho một đoạn clip.")
    ap.add_argument("--frames-dir", required=True, help="Thư mục khung hình của một đoạn clip")
    ap.add_argument("--prompts", required=True, help="File JSON prompt theo hợp đồng ở đầu file")
    ap.add_argument("--checkpoint", required=True, help="File .pt SAM 2.1 đã đối chiếu SHA-256")
    ap.add_argument("--variant", required=True, choices=sorted(VARIANTS),
                    help="Biến thể mô hình; tên file checkpoint phải khớp biến thể")
    ap.add_argument("--output-dir", required=True, help="Thư mục đầu ra (masks/ + manifest.json)")
    ap.add_argument("--offload-state", action="store_true",
                    help="Dỡ trạng thái suy luận sang CPU khi VRAM chật (chậm hơn)")
    args = ap.parse_args()

    frames_dir = Path(args.frames_dir)
    ckpt = Path(args.checkpoint)
    out_dir = Path(args.output_dir)
    config, ckpt_name = VARIANTS[args.variant]
    if ckpt.name != ckpt_name:
        print("LỖI: biến thể %s cần checkpoint %s, nhận %s" % (args.variant, ckpt_name, ckpt.name),
              file=sys.stderr)
        return 2
    if not frames_dir.is_dir() or not ckpt.is_file():
        print("LỖI: frames-dir hoặc checkpoint không tồn tại.", file=sys.stderr)
        return 2
    objects = load_prompts(Path(args.prompts))
    ckpt_sha = sha256_file(ckpt)
    frame_files = sorted(p for p in frames_dir.iterdir()
                         if p.suffix.lower() in (".jpg", ".jpeg", ".png"))
    if not frame_files:
        print("LỖI: frames-dir không có khung hình nào.", file=sys.stderr)
        return 2

    # Nạp thư viện ghim tại đây (không nạp ở đầu file) để --help và kiểm tra
    # đầu vào chạy được cả ở nơi chưa cài torch/sam2.
    import numpy as np
    from PIL import Image
    from sam2.build_sam import build_sam2_video_predictor

    predictor = build_sam2_video_predictor(config, str(ckpt))
    state = predictor.init_state(video_path=str(frames_dir),
                                 offload_video_to_cpu=args.offload_state,
                                 offload_state_to_cpu=args.offload_state)
    for obj in objects:
        kwargs = {}
        if obj.get("points"):
            kwargs["points"] = np.array(obj["points"], dtype=np.float32)
            kwargs["labels"] = np.array(obj["labels"], dtype=np.int32)
        if obj.get("box"):
            kwargs["box"] = np.array(obj["box"], dtype=np.float32)
        predictor.add_new_points_or_box(state, frame_idx=int(obj["frame_idx"]),
                                        obj_id=int(obj["obj_id"]), **kwargs)

    masks_root = out_dir / "masks"
    stats = {int(o["obj_id"]): {"frames_with_mask": 0, "empty_frames": []} for o in objects}
    n_frames = 0
    for frame_idx, obj_ids, mask_logits in predictor.propagate_in_video(state):
        n_frames += 1
        for i, obj_id in enumerate(obj_ids):
            mask = (mask_logits[i] > 0.0).cpu().numpy().squeeze()
            obj_dir = masks_root / ("%03d" % int(obj_id))
            obj_dir.mkdir(parents=True, exist_ok=True)
            Image.fromarray((mask.astype(np.uint8)) * 255, mode="L").save(
                obj_dir / ("%05d.png" % frame_idx))
            st = stats[int(obj_id)]
            if mask.any():
                st["frames_with_mask"] += 1
            else:
                st["empty_frames"].append(frame_idx)

    manifest = {
        "tool": "sam2-object-tracking/scripts/sam2_mask_theo_lo.py",
        "sam2_commit": SAM2_COMMIT,
        "variant": args.variant,
        "config": config,
        "checkpoint_file": ckpt.name,
        "checkpoint_sha256": ckpt_sha,
        "frames_dir": str(frames_dir),
        "num_frames": n_frames,
        "created_utc": datetime.now(timezone.utc).isoformat(),
        "objects": [
            {
                "obj_id": int(o["obj_id"]),
                "start_frame": int(o["frame_idx"]),
                "points": o.get("points"),
                "labels": o.get("labels"),
                "box": o.get("box"),
                "frames_with_mask": stats[int(o["obj_id"])]["frames_with_mask"],
                "empty_frames": stats[int(o["obj_id"])]["empty_frames"],
            }
            for o in objects
        ],
    }
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "manifest.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    print("Xong: %d khung, %d vật thể -> %s (manifest: %s)"
          % (n_frames, len(objects), masks_root, out_dir / "manifest.json"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
