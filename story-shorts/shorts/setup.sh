#!/bin/bash
# One-time setup for the cartoon engine (run from story-shorts/shorts). Safe to re-run.
set -e
cd "$(dirname "$0")"
pip install -q playwright kokoro-onnx soundfile cairocffi opencv-python-headless faster-whisper numpy pillow
[ -d node_modules/three ] || npm install --silent
mkdir -p fonts kmodel
[ -f fonts/Montserrat.ttf ] || curl -sL -o fonts/Montserrat.ttf "https://github.com/google/fonts/raw/main/ofl/montserrat/Montserrat%5Bwght%5D.ttf"
R=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
[ -f kmodel/kokoro-v1.0.int8.onnx ] || curl -sL -o kmodel/kokoro-v1.0.int8.onnx $R/kokoro-v1.0.int8.onnx
[ -f kmodel/voices-v1.0.bin ] || curl -sL -o kmodel/voices-v1.0.bin $R/voices-v1.0.bin
[ -d engine/tx ] || (cd engine && python3 tex_day.py && python3 tex_night.py)
command -v ffmpeg >/dev/null || echo "WARNING: ffmpeg missing (apt-get install -y ffmpeg)"
python3 -c "import sys; sys.path.insert(0,'engine'); import core; print('chrome:', core.chrome_path())"
echo SETUP OK
