#!/usr/bin/env python3
"""Scan every decoded frame for technical playback problems and low-change intervals.

Usage:
  python3 frame_audit.py VIDEO.mp4 [--csv OUT.csv] [--json OUT.json]

Requires ffmpeg/ffprobe and numpy (both are already part of this skill's setup).
The scan downsamples each decoded frame for diagnostics; it does not replace visual
inspection of the dense contact sheet and beat-end snapshots.
"""
from __future__ import annotations
import argparse
import csv
import json
import subprocess
import sys
from fractions import Fraction
from pathlib import Path

import numpy as np

SCAN_W, SCAN_H = 96, 160
FREEZE_DIFF = 0.08       # mean luma difference on the small diagnostic frame (0-255)
FREEZE_FAIL_SECONDS = 1.5
BLACK_MEAN = 3.0
BLACK_SHARE = 0.985
BLACK_FAIL_SECONDS = 0.25
LOW_CHANGE_2S = 0.45


def probe(path: Path) -> dict:
    cmd = [
        "ffprobe", "-v", "error", "-select_streams", "v:0",
        "-show_entries", "stream=codec_name,width,height,avg_frame_rate,r_frame_rate,nb_frames,duration",
        "-show_entries", "format=duration", "-of", "json", str(path),
    ]
    data = json.loads(subprocess.run(cmd, check=True, capture_output=True, text=True).stdout)
    if not data.get("streams"):
        raise RuntimeError("No video stream found")
    st = data["streams"][0]
    rate = st.get("avg_frame_rate") or st.get("r_frame_rate") or "30/1"
    try:
        fps = float(Fraction(rate))
    except (ValueError, ZeroDivisionError):
        fps = 30.0
    duration = float(st.get("duration") or data.get("format", {}).get("duration") or 0.0)
    return {
        "codec": st.get("codec_name"), "width": st.get("width"), "height": st.get("height"),
        "fps": fps, "duration_seconds": duration,
        "reported_frames": int(st["nb_frames"]) if st.get("nb_frames", "N/A").isdigit() else None,
    }


def decode_every_frame(path: Path) -> tuple[np.ndarray, str]:
    vf = (
        f"scale={SCAN_W}:{SCAN_H}:force_original_aspect_ratio=decrease:flags=area,"
        f"pad={SCAN_W}:{SCAN_H}:(ow-iw)/2:(oh-ih)/2,format=gray"
    )
    cmd = ["ffmpeg", "-hide_banner", "-v", "warning", "-i", str(path), "-map", "0:v:0",
           "-vf", vf, "-vsync", "0", "-f", "rawvideo", "-pix_fmt", "gray", "pipe:1"]
    run = subprocess.run(cmd, capture_output=True)
    frame_bytes = SCAN_W * SCAN_H
    usable = len(run.stdout) - (len(run.stdout) % frame_bytes)
    if usable == 0:
        raise RuntimeError(run.stderr.decode("utf-8", "replace")[-2000:] or "No frames decoded")
    arr = np.frombuffer(run.stdout[:usable], dtype=np.uint8).reshape(-1, SCAN_H, SCAN_W)
    return arr, run.stderr.decode("utf-8", "replace")


def runs(mask: np.ndarray, min_len: int) -> list[tuple[int, int]]:
    out = []
    start = None
    for i, flag in enumerate(mask):
        if flag and start is None:
            start = i
        elif not flag and start is not None:
            if i - start >= min_len:
                out.append((start, i - 1))
            start = None
    if start is not None and len(mask) - start >= min_len:
        out.append((start, len(mask) - 1))
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("video", type=Path)
    ap.add_argument("--csv", type=Path)
    ap.add_argument("--json", type=Path)
    args = ap.parse_args()
    video = args.video.expanduser().resolve()
    if not video.is_file():
        ap.error(f"video not found: {video}")

    info = probe(video)
    frames, decode_log = decode_every_frame(video)
    count = len(frames)
    fps = max(info["fps"], 1.0)
    means = frames.mean(axis=(1, 2)).astype(float)
    dark_share = (frames < 8).mean(axis=(1, 2)).astype(float)
    diffs = np.zeros(count, dtype=float)
    if count > 1:
        diffs[1:] = np.abs(frames[1:].astype(np.int16) - frames[:-1].astype(np.int16)).mean(axis=(1, 2))

    freeze_mask = diffs <= FREEZE_DIFF
    black_mask = (means <= BLACK_MEAN) & (dark_share >= BLACK_SHARE)
    freeze_runs = runs(freeze_mask[1:], max(2, int(round(FREEZE_FAIL_SECONDS * fps))))
    freeze_runs = [(a + 1, b + 1) for a, b in freeze_runs]
    black_runs = runs(black_mask, max(2, int(round(BLACK_FAIL_SECONDS * fps))))

    win_frames = max(1, int(round(2 * fps)))
    low_windows = []
    per_frame_mean = diffs[1:]
    for start in range(0, max(len(per_frame_mean), 1), win_frames):
        end = min(start + win_frames, len(per_frame_mean))
        if end <= start:
            continue
        val = float(per_frame_mean[start:end].mean())
        if val < LOW_CHANGE_2S:
            low_windows.append({
                "start_seconds": round((start + 1) / fps, 3),
                "end_seconds": round((end + 1) / fps, 3),
                "mean_frame_difference": round(val, 4),
            })

    def span(items):
        return [{"start_seconds": round(a / fps, 3), "end_seconds": round((b + 1) / fps, 3),
                 "frames": b - a + 1} for a, b in items]

    csv_path = args.csv or video.with_name(video.stem + "_frame_audit.csv")
    json_path = args.json or video.with_name(video.stem + "_frame_audit.json")
    csv_path.parent.mkdir(parents=True, exist_ok=True)
    with csv_path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["frame", "time_seconds", "mean_luma", "dark_pixel_share", "mean_diff_from_previous"])
        for i in range(count):
            writer.writerow([i, f"{i / fps:.4f}", f"{means[i]:.3f}", f"{dark_share[i]:.5f}", f"{diffs[i]:.4f}"])

    decode_errors = [line for line in decode_log.splitlines() if "error" in line.lower()]
    report = {
        "video": str(video), **info,
        "frames_decoded_and_scanned": count,
        "estimated_duration_from_frames": round(count / fps, 3),
        "freeze_threshold_mean_diff": FREEZE_DIFF,
        "freeze_runs_over_seconds": FREEZE_FAIL_SECONDS,
        "freeze_runs": span(freeze_runs),
        "black_frame_runs": span(black_runs),
        "low_change_2s_windows": low_windows,
        "decode_error_lines": decode_errors,
        "csv_report": str(csv_path),
        "status": "PASS" if not freeze_runs and not black_runs and not decode_errors else "REVIEW_REQUIRED",
        "note": "Every decoded frame was scanned numerically at 96x160. This does not judge physical accuracy or replace visual review.",
    }
    json_path.write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(f"{report['status']}  {video}")
    print(f"  scanned: {count} frames at {fps:.3f} fps; {info['width']}x{info['height']}; {info['duration_seconds']:.2f}s")
    print(f"  long freeze runs: {len(freeze_runs)}; black-frame runs: {len(black_runs)}; low-change 2s windows: {len(low_windows)}")
    print(f"  CSV: {csv_path}\n  JSON: {json_path}")
    if low_windows:
        print("  low-change windows (review visually): " + ", ".join(f"{x['start_seconds']}-{x['end_seconds']}s" for x in low_windows[:20]))
    if freeze_runs:
        print("  freeze runs: " + ", ".join(f"{a / fps:.2f}-{(b + 1) / fps:.2f}s" for a, b in freeze_runs))
    if black_runs:
        print("  black runs: " + ", ".join(f"{a / fps:.2f}-{(b + 1) / fps:.2f}s" for a, b in black_runs))
    return 1 if report["status"] != "PASS" else 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except subprocess.CalledProcessError as e:
        print(f"frame audit command failed: {e}", file=sys.stderr)
        raise SystemExit(2)
    except Exception as e:
        print(f"frame audit failed: {e}", file=sys.stderr)
        raise SystemExit(2)
