# Shorts engine (Shorts 5-7)

Three.js 3D sets + 2D meme-face characters + word captions, rendered in headless Chromium.

| Folder | Short | Length |
|---|---|---|
| `A_sunday` | Why Germans Can't Mow the Lawn on Sunday | 82.6 s |
| `B_gum` | Why Singapore Banned Chewing Gum | 74.5 s |
| `C_eiffel` | The Man Who Sold the Eiffel Tower (Twice) | 70.2 s |

## Setup
`./setup.sh` (pip packages, three 0.170, Montserrat font, Kokoro model, procedural textures). Needs ffmpeg + Chrome/Chromium.

Formats: vertical Short 1080x1920 (default) or horizontal 1920x1080: put `FORMAT = 'wide'` in `X/shots.py`.
Full workflow for Claude: `.claude/skills/cartoon-studio/SKILL.md` (say "створи мультик шорц" or "створи мультик на 5 хв").

## Make a Short (run from this folder)
```
python3 engine/tts.py X                        # vo.wav + segs.json (am_michael, 1.25x)
python3 engine/align.py X/vo.wav X              # words.json (word timings)
python3 engine/core.py stills X 1.0 10.0 30.0  # contact sheet X/stills.jpg
engine/render.sh X END [PARTS]                 # parallel parts (default 3) -> X/video.mp4
python3 X/audio.py                             # music + SFX + ducking -> X/master.wav (-14 LUFS)
ffmpeg -i X/video.mp4 -i X/master.wav -c:v copy -c:a aac -b:a 192k -shortest X/final.mp4
```
Re-render one shot: `python3 engine/core.py part X F0 F1 8804 X/pend.mp4`, then concat with the head of video.mp4.

## Files
- `engine/kit.js` scene helpers (boxes, gables, trees, sky, clouds, bloom) + `renderAt(t)`
- `engine/core.py` Shot / Actor / Captions / whips, shakes, flashes, dissolves; stills and part renders
- `engine/act.py` `person()` actor with window clip polygon or horizontal `cut` (counters, railings)
- `engine/chars.py` cairo characters and overlays (stamps, bubbles, newspaper, maps)
- `engine/sfx.py` numpy synth SFX + music bed + master with auto-gain to -14 LUFS
- `X/shots.py` shot list, camera keys, actors, overlays timed to words.json; `X/audio.py` the mix
