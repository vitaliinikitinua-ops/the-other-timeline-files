#!/usr/bin/env bash
# Usage: analyze_video.sh <video> <outdir> [frame_interval_seconds=3] [whisper_model=small.en]
# Produces in <outdir>: audio.wav, transcript.txt, sheets/*.jpg (contact sheets, timestamped),
#   h/ (dense first-40s frames), metrics.json (cut rate, dark title-card spans, silences, loudness).
# Works offline except the first whisper model download. Needs ffmpeg, python3 (numpy, Pillow, faster-whisper).
set -euo pipefail
V="${1:?video path}"; OUT="${2:?outdir}"; STEP="${3:-3}"; MODEL="${4:-small.en}"
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
mkdir -p "$OUT/f" "$OUT/sheets" "$OUT/h"
echo "== probe"; ffprobe -v error -show_entries format=duration,size:stream=codec_name,width,height,r_frame_rate -of default=nw=1 "$V" | tee "$OUT/probe.txt"
echo "== audio"; ffmpeg -v error -y -i "$V" -ac 1 -ar 16000 "$OUT/audio.wav"
echo "== frames every ${STEP}s"; ffmpeg -v error -y -i "$V" -vf "fps=1/${STEP}" -q:v 3 "$OUT/f/%04d.jpg"
echo "== dense hook frames (0-40s, every 1.5s)"; ffmpeg -v error -y -t 40 -i "$V" -vf "fps=1/1.5" -q:v 3 "$OUT/h/%03d.jpg"
echo "== contact sheets"; python3 -I "$HERE/contact_sheets.py" "$OUT/f" "$OUT/sheets" "$STEP"
python3 -I "$HERE/contact_sheets.py" "$OUT/h" "$OUT" 1.5 --prefix hook_
echo "== metrics"; python3 -I "$HERE/metrics.py" "$V" "$OUT"
echo "== transcript (slow on CPU: ~0.7-1x realtime)"; (cd "$OUT" && python3 -I "$HERE/transcribe.py" audio.wav transcript.txt "$MODEL")
echo "DONE -> $OUT   (read sheets/*.jpg in order, then transcript.txt, then metrics.json)"
