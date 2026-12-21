#!/usr/bin/env python3
"""Beat-sync tool (house implementation).

Method distilled from Vincentwei1021/video-shotcraft references/music-beat-sync.md
(Apache-2.0, see ../LICENSE-video-shotcraft): measure the beat grid by linear
least-squares regression over detected beat times (never trust a scalar BPM),
accept the grid only against numeric thresholds, classify drum hits by
frequency band, write timelines in beat numbers, and re-measure after render.

Implementation is house-written on numpy/scipy + ffmpeg decode only.
No network, no upstream code.

Usage:
  beat_sync.py analyze <audio> [--out DIR]
      -> DIR/beat_data.json + DIR/grid_drift.json, prints acceptance verdict.
  beat_sync.py beatf <beat_data.json> <beat_number> [--fps 30]
      -> frame number for beat n (beatF), plus seconds.
  beat_sync.py verify <rendered_media> <cuts.json>
      cuts.json: {"fps": 30, "cuts": [{"beat": 16, "planned_frame": 240}, ...]}
      or {"fps": 30, "planned_seconds": [8.0, ...]}
      Re-measures the grid from the rendered audio track and reports the
      per-cut error in frames (pass <= 3 frames, ideal <= 1.5).
"""

import argparse
import json
import subprocess
import sys
from pathlib import Path

import numpy as np
from scipy.signal import find_peaks, stft

SR = 22050
HOP = 256
BANDS = {  # Hz ranges per distilled method
    "kick": (40, 160),
    "snare": (1500, 5000),
    "hihat": (6000, 14000),
}
EFFECT_HINT = {
    "kick": "cu dap / slam (toi da 2-3 lan toan khung hinh moi phim, cach nhau >=16 phach)",
    "snare": "thay canh / flash cut",
    "hihat": "mat do vi chuyen dong (lop phan tu, khong nhay may quay)",
}


def decode(path: str) -> np.ndarray:
    """Decode any media file to mono float32 PCM via ffmpeg."""
    cmd = [
        "ffmpeg", "-v", "error", "-i", path,
        "-ac", "1", "-ar", str(SR), "-f", "f32le", "-",
    ]
    raw = subprocess.run(cmd, capture_output=True, check=True).stdout
    return np.frombuffer(raw, dtype=np.float32).astype(np.float64)


def band_envelopes(y: np.ndarray):
    """Per-band onset envelopes (positive energy flux) + frame times."""
    freqs, times, z = stft(y, fs=SR, nperseg=2048, noverlap=2048 - HOP)
    mag = np.abs(z)
    envs = {}
    for name, (lo, hi) in BANDS.items():
        idx = (freqs >= lo) & (freqs <= hi)
        energy = mag[idx].sum(axis=0)
        flux = np.maximum(np.diff(energy, prepend=energy[0]), 0)
        envs[name] = flux
    full = np.maximum(np.diff(mag.sum(axis=0), prepend=mag.sum(axis=0)[0]), 0)
    return times, envs, full


def pick_onsets(times, env, min_gap_s=0.09):
    if env.max() <= 0:
        return np.array([]), np.array([])
    dist = max(1, int(min_gap_s * SR / HOP))
    peaks, props = find_peaks(env, distance=dist,
                               prominence=env.max() * 0.08)
    return times[peaks], env[peaks]


def estimate_grid(onset_times, onset_strength):
    """Grid search period/phase, then least-squares regression refinement.

    Returns dict with bpm, t0, period, residuals per matched beat.
    """
    if len(onset_times) < 8:
        raise ValueError("qua it onset de do luoi phach")
    best = None
    for bpm in np.arange(60, 200.5, 0.5):
        period = 60.0 / bpm
        # phase from strongest onsets modulo period
        phases = np.mod(onset_times, period)
        hist, edges = np.histogram(phases, bins=48, weights=onset_strength)
        t0 = (edges[np.argmax(hist)] + edges[np.argmax(hist) + 1]) / 2
        beats = np.round((onset_times - t0) / period)
        pred = t0 + beats * period
        err = np.abs(onset_times - pred)
        score = np.sum(onset_strength * np.exp(-(err / 0.03) ** 2))
        if best is None or score > best[0]:
            best = (score, period, t0)
    _, period, t0 = best
    # refine: match onsets to nearest grid beat, regress beat_index -> time
    for _ in range(3):
        beats = np.round((onset_times - t0) / period)
        pred = t0 + beats * period
        keep = np.abs(onset_times - pred) <= 0.045
        if keep.sum() < 8:
            break
        # one onset per beat: strongest
        chosen = {}
        for b, t, s in zip(beats[keep], onset_times[keep],
                           onset_strength[keep]):
            if b not in chosen or s > chosen[b][1]:
                chosen[b] = (t, s)
        idx = np.array(sorted(chosen))
        tt = np.array([chosen[b][0] for b in idx])
        slope, intercept = np.polyfit(idx, tt, 1)
        period, t0 = slope, intercept
    beats = np.round((onset_times - t0) / period)
    pred = t0 + beats * period
    keep = np.abs(onset_times - pred) <= 0.045
    chosen = {}
    for b, t, s in zip(beats[keep], onset_times[keep], onset_strength[keep]):
        if b not in chosen or s > chosen[b][1]:
            chosen[b] = (t, s)
    idx = np.array(sorted(chosen), dtype=float)
    tt = np.array([chosen[b][0] for b in idx])
    resid = tt - (t0 + idx * period)
    return {
        "bpm": 60.0 / period,
        "period_s": period,
        "t0_s": t0,
        "beat_index": idx,
        "beat_times": tt,
        "residuals_s": resid,
    }


def acceptance(grid, duration):
    resid_ms = grid["residuals_s"] * 1000
    n_expected = int((duration - grid["t0_s"]) / grid["period_s"]) + 1
    match_ratio = len(grid["beat_index"]) / max(n_expected, 1)
    mean_err = float(np.mean(np.abs(resid_ms))) if len(resid_ms) else 999
    # drift: residual trend across the track (first vs last third)
    if len(resid_ms) >= 6:
        k = len(resid_ms) // 3
        drift = float(np.mean(resid_ms[-k:]) - np.mean(resid_ms[:k]))
    else:
        drift = 999.0
    checks = {
        "match_ratio>=0.98": match_ratio >= 0.98,
        "mean_err_ms<10": mean_err < 10,
        "drift_ms<5": abs(drift) < 5,
        "residual_max_ms<=15": bool(len(resid_ms) and
                                    np.max(np.abs(resid_ms)) <= 15),
    }
    return {
        "match_ratio": round(float(match_ratio), 4),
        "mean_abs_err_ms": round(mean_err, 2),
        "drift_ms": round(drift, 2),
        "residual_max_ms": round(float(np.max(np.abs(resid_ms))), 2)
        if len(resid_ms) else None,
        "checks": checks,
        "verdict": "DAT" if all(checks.values()) else "CHUA DAT",
    }


def analyze(path, out_dir):
    y = decode(path)
    duration = len(y) / SR
    times, envs, full = band_envelopes(y)
    # grid from kick+snare onsets (the beat carriers); fallback full band
    kt, ks = pick_onsets(times, envs["kick"] + envs["snare"])
    if len(kt) < 8:
        kt, ks = pick_onsets(times, full)
    grid = estimate_grid(kt, ks)
    acc = acceptance(grid, duration)
    hits = {}
    for name, env in envs.items():
        ht, hs = pick_onsets(times, env)
        order = np.argsort(hs)[::-1][:12]
        hits[name] = {
            "effect_hint": EFFECT_HINT[name],
            "top_hits": [
                {"t_s": round(float(ht[i]), 3),
                 "beat": round(float((ht[i] - grid["t0_s"])
                                      / grid["period_s"]), 2),
                 "strength": round(float(hs[i]), 2)}
                for i in sorted(order)
            ],
            "count": int(len(ht)),
        }
    # RMS energy curve in 1s windows (structure / breakdown spotting)
    win = SR
    rms = [round(float(np.sqrt(np.mean(y[i:i + win] ** 2))), 4)
           for i in range(0, len(y), win)]
    beat_data = {
        "source": str(path),
        "duration_s": round(duration, 3),
        "bpm": round(grid["bpm"], 3),
        "period_s": round(grid["period_s"], 6),
        "t0_s": round(grid["t0_s"], 6),
        "beats": [
            {"n": int(n), "t_s": round(float(t), 4),
             "residual_ms": round(float(r * 1000), 2)}
            for n, t, r in zip(grid["beat_index"], grid["beat_times"],
                               grid["residuals_s"])
        ],
        "hits": hits,
        "rms_1s": rms,
        "acceptance": acc,
        "note": "Timeline viet bang so phach; beatF(n) doi phach->frame o "
                "buoc cuoi. Trong am thua ghim vao transient that trong "
                "hits, khong ghim diem noi suy.",
    }
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    (out / "beat_data.json").write_text(
        json.dumps(beat_data, ensure_ascii=False, indent=2))
    drift = {
        "bpm": beat_data["bpm"], "t0_s": beat_data["t0_s"],
        "acceptance": acc,
        "residuals_ms": [b["residual_ms"] for b in beat_data["beats"]],
    }
    (out / "grid_drift.json").write_text(
        json.dumps(drift, ensure_ascii=False, indent=2))
    print(json.dumps({"bpm": beat_data["bpm"], "t0_s": beat_data["t0_s"],
                      "beats_matched": len(beat_data["beats"]),
                      "acceptance": acc,
                      "out": str(out)}, ensure_ascii=False, indent=2))
    return beat_data


def beatf(beat_data_path, n, fps):
    d = json.loads(Path(beat_data_path).read_text())
    t = d["t0_s"] + n * d["period_s"]
    print(json.dumps({"beat": n, "t_s": round(t, 4), "fps": fps,
                      "frame": int(round(t * fps))}, ensure_ascii=False))


def verify(media, cuts_path):
    spec = json.loads(Path(cuts_path).read_text())
    fps = spec.get("fps", 30)
    y = decode(media)
    times, envs, full = band_envelopes(y)
    kt, ks = pick_onsets(times, envs["kick"] + envs["snare"])
    if len(kt) < 8:
        kt, ks = pick_onsets(times, full)
    grid = estimate_grid(kt, ks)
    rows = []
    if "planned_seconds" in spec:
        planned = spec["planned_seconds"]
    else:
        planned = [c["planned_frame"] / fps for c in spec["cuts"]]
    for p in planned:
        n = round((p - grid["t0_s"]) / grid["period_s"])
        actual = grid["t0_s"] + n * grid["period_s"]
        err_frames = (p - actual) * fps
        rows.append({"planned_s": round(p, 4), "nearest_beat": int(n),
                     "grid_s": round(float(actual), 4),
                     "err_frames": round(float(err_frames), 2),
                     "pass<=3f": bool(abs(err_frames) <= 3),
                     "ideal<=1.5f": bool(abs(err_frames) <= 1.5)})
    errs = [r["err_frames"] for r in rows]
    print(json.dumps({
        "rendered_bpm": round(grid["bpm"], 3),
        "rendered_t0_s": round(grid["t0_s"], 4),
        "cuts": rows,
        "mean_err_frames": round(float(np.mean(errs)), 2) if errs else None,
        "verdict": "DAT" if rows and all(r["pass<=3f"] for r in rows)
                   else "CHUA DAT",
        "note": "Lech he thong cung huong: tra do tre track tieng dau ra "
                "(AAC priming ~1,28 frame o 48kHz), sua bang hang so bu "
                "rieng, khong sua nguoc vao so do goc.",
    }, ensure_ascii=False, indent=2))


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    sub = ap.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("analyze")
    a.add_argument("audio")
    a.add_argument("--out", default=".")
    b = sub.add_parser("beatf")
    b.add_argument("beat_data")
    b.add_argument("n", type=float)
    b.add_argument("--fps", type=float, default=30)
    v = sub.add_parser("verify")
    v.add_argument("media")
    v.add_argument("cuts")
    args = ap.parse_args()
    if args.cmd == "analyze":
        analyze(args.audio, args.out)
    elif args.cmd == "beatf":
        beatf(args.beat_data, args.n, args.fps)
    else:
        verify(args.media, args.cuts)


if __name__ == "__main__":
    sys.exit(main())
