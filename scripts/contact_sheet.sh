#!/usr/bin/env bash
# Dense review sheet: 2 frames per second, 10 x 4 tiles (20 s per sheet).
# This supplements beat-end snapshots; it is not a replacement for watching the full video.
# Usage: scripts/contact_sheet.sh VIDEO.mp4 [OUT_PREFIX]
# Optional: MM_CONTACT_SHEET_FPS=1 MM_CONTACT_SHEET_SECONDS=40
set -e
IN="$1"; P="${2:-${IN%.*}_sheet}"
FPS="${MM_CONTACT_SHEET_FPS:-2}"
CHUNK="${MM_CONTACT_SHEET_SECONDS:-20}"
DUR=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$IN")
s=0; n=1
while (( $(python3 -c 'import sys; print(int(float(sys.argv[1]) < float(sys.argv[2])))' "$s" "$DUR") )); do
  ffmpeg -v error -y -ss "$s" -t "$CHUNK" -i "$IN" -vf "fps=${FPS},scale=216:384,tile=10x4" -frames:v 1 -q:v 4 "${P}_${n}.jpg"
  echo "${P}_${n}.jpg  (${s}-$((s+CHUNK)) s, ${FPS} fps sampling)"
  s=$((s+CHUNK)); n=$((n+1))
done
