#!/usr/bin/env bash
# Mix narration + ducked music + SFX, loudnorm to -14 LUFS (two-pass), mux with the rendered picture.
set -euo pipefail
cd "$(dirname "$0")/.."
B=build; END=252
# 1) raw mix: music ducks under the voice (sidechain), SFX on top
ffmpeg -v error -y -i audio/narration.mp3 -i $B/music.wav -i $B/sfx.wav -filter_complex "\
[0:a]aresample=44100,pan=stereo|c0=c0|c1=c0,apad=whole_dur=${END},asplit=2[v][vsc];\
[1:a]volume=0.55[m];[m][vsc]sidechaincompress=threshold=0.02:ratio=6:attack=30:release=500:makeup=1[md];\
[2:a]volume=0.8[s];\
[v][md][s]amix=inputs=3:normalize=0:duration=first,atrim=0:${END}[out]" -map "[out]" -c:a pcm_s16le $B/mix_raw.wav
# 2) two-pass loudnorm to -14 LUFS, TP -1
J=$(ffmpeg -hide_banner -i $B/mix_raw.wav -af loudnorm=I=-14:TP=-2:LRA=11:print_format=json -f null - 2>&1 | sed -n '/^{/,/^}/p')
g(){ echo "$J" | python3 -c "import json,sys;print(json.load(sys.stdin)['$1'])"; }
ffmpeg -v error -y -i $B/mix_raw.wav -af "loudnorm=I=-14:TP=-2:LRA=11:measured_I=$(g input_i):measured_TP=$(g input_tp):measured_LRA=$(g input_lra):measured_thresh=$(g input_thresh):offset=$(g target_offset):linear=true,aresample=48000" -c:a pcm_s16le $B/mix.wav
# 3) mux: copy video stream, AAC audio, exact length of the picture
ffmpeg -v error -y -i $B/video_noaudio.mp4 -i $B/mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart $B/EP02_swap_your_day.mp4
echo done
