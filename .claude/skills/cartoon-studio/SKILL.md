---
name: cartoon-studio
description: Make an animated cartoon video in the user's channel style - 2D meme-face characters in a 3D Three.js world, Kokoro voice, word-pop captions, synth music and SFX. Two modes - "створи мультик шорц" (vertical Short, 1080x1920, 40-120 s) and "створи мультик на 5 хв" / long cartoon (horizontal 1920x1080, ~5 min). Use for any request to create a cartoon, мультик, шорц, Short, or long animated video about a story, fact, law, history or fiction topic.
---

# Cartoon studio (Shorts + 5-minute horizontal cartoons)

The engine and seven finished examples live in the repo `vitaliinikitinua-ops/the-other-timeline-files`:
- `story-shorts/shorts/engine/` – shared engine (Three.js kit, compositor, characters, SFX/music, TTS, alignment)
- `story-shorts/shorts/A_sunday`, `B_gum`, `C_eiffel` – finished Shorts (copy one as a template)
- finished videos in the repo root: `Short4_…` … `Short7_…mp4`

If the repo is not in the session, attach it (add_repo) and clone it. Work in `story-shorts/shorts/`.

## The user
- Speaks Ukrainian. Replies short. Ask at most 2 questions, always with clickable options (AskUserQuestion).
- Wants low cost: everything is local and free (Kokoro TTS, procedural textures, synth audio). No paid generation.
- Never publish anywhere. Commit + push only to the session's branch. No PR.
- At the end give **title, hashtags and description each in its own code block**, so they can be copied.

## Two modes

| | Short ("мультик шорц") | Long ("мультик на 5 хв") |
|---|---|---|
| Frame | 1080x1920 vertical | 1920x1080 horizontal: put `FORMAT = 'wide'` in shots.py |
| Length | 40-120 s (user allows up to 2 min) | 4.5-5.5 min |
| Words | 3.3 words/s at speed 1.25 → 60 s ≈ 200 words | ≈ 950-1050 words |
| Camera FOV (vertical FOV!) | 38-58 | 30-42 (wider frame, lower FOV) |
| Captions | 1 word pop at y=0.70 (auto) | 1 word pop at y=0.80, smaller (auto) |
| Render (4 CPU) | ~1.3 s/frame/process, 3 parts → 80 s ≈ 50 min | 9000 frames, `render.sh DIR END 4` ≈ 2-3 h: render in chapters |
| Loop | last line is the punchline, voice ends ≤0.5 s before end | end on the payoff + 1-2 s hold, no outro |

## Step 1 – Topic (ask with buttons)
Offer 4 topics as options: mix of real lesser-known stories ("Why X…", "The man who…", strange laws, history tricks)
and, if the user wants, fiction (mark as "legend/fiction" in the description). Avoid topics the internet has done to
death; check with a quick web search. For REAL topics verify the core fact with 2+ sources and keep the URLs.

## Step 2 – Script (`X/script.txt`, one sentence per line)
Short beats (measured from viral references):
1. **Hook** (2-4 s): the weird act with no explanation ("He sold the Eiffel Tower for scrap…") or a paradox. Never a question.
2. "**You see,** it's <place>, <year>." + 1-2 lines of context.
3. **Skeptic** line in quotes ("Late again, Odo? …").
4. **Escalation** with time markers ("The first night… The second night… The third night…") – rule of three.
5. **Twist**: "**Wait.** <doubt>?" (music dips here).
6. **Reveal**: "**You see,** <real mechanism>" – plain words, everyday comparison.
7. **Punchline** as the last line, ideally echoing the hook so the Short loops. No moral, no CTA.

Long (5 min) structure:
- 0-15 s cold open = the hook scene, no intro/logo. 15-30 s: promise ("…and the reason is stranger than the trick").
- 4-5 chapters of 50-70 s. Each chapter: new location/time marker, its own mini-hook, ends on a cliffhanger line.
- Re-hook every 45-60 s ("But that's not the strange part."). One "Wait." twist at ~60-70 %.
- Final chapter = reveal + payoff image; last line is the punchline. Give chapter timestamps in the description.
Rules: present tense, short sentences, dialogue as short quoted lines, no gore (slapstick only).
Hard names → add a phonetic spelling to `SAY` in `engine/tts.py` (e.g. "Liudprand": "Lee-ood-prand", years as words).

## Step 3 – Voice + timings
```
./setup.sh                                  # once per machine: pip, three, font, Kokoro model, textures
python3 engine/tts.py X                     # X/vo.wav + segs.json (am_michael, speed 1.25)
python3 engine/align.py X/vo.wav X          # X/words.json; prints the whisper transcript
```
**Check the printed transcript**: every name and number must be heard right; if not, fix SAY and redo.

## Step 4 – Sets (`X/index.html`)
Copy a finished example's index.html. Pattern: `setup({exposure, fog, bloom})`, `sky('day'|'sunset'|'night')`,
lights, then sets. Put every location in ONE scene at a different x offset (exterior at 0, interiors at x=600, 700 …),
each interior as a closed room. `update(t, o)` reads options from `scene_opts(t)` in shots.py (doors, props, night…).
Helpers: box, plane, cyl, sph, gable, trees, clouds, sprite, lamp, canvasTex (signs, paintings, labels).
Lessons learned:
- metalness > 0.3 without an env map renders BLACK – use colour + low metalness.
- Interiors: add 2 point lights, check exposure (overexposure is common); give rooms a ceiling so the sky does not leak.
- Rails/counters in front of characters: ≤ 0.75 m (2D heads sit lower than real heads), or use `cut=` to hide legs.
- Nothing between camera and subject: check trees, hedges, roofs, benches, undersides of platforms.

## Step 5 – Shots (`X/shots.py`)
Copy an example. Contains: `END`, `EMPH` (gold caption words), word times via `wt = words(HERE)` → `T_X = wt('word', n)`
(n = n-th occurrence – count it!), `SHOTS = [Shot(t0, t1, [(t, cam, look, fov), …], into='cut'|'dissolve')]`,
`WHIPS` (shot boundaries), `SHAKES` (impacts), `FLASHES` (reveals), `actors(t)` with `person(pos, outfit, draw_kw, clip=, cut=)`,
`overlays(c, t)` (stamps, bubbles, newspaper, panel, maps – pixel coords of the 1080x1920 or 1920x1080 frame),
optional `scene_opts(t)`, `tint(t)`, `grade(out, t)`.
Characters: `fig(..., fc=face)`. Faces: determined smug happy grin shock angry yell puzzled sly sad whisper sleep.
Outfits: dict with body, shirt (suit tee robe jacket overall apron labcoat), hat (top bowler flatcap peaked beanie
hardhat cap_back bucket rollers), hair, beard, glasses, shades, tie… (see `chars.OUT` for 24 ready ones).
Editing rules (the look):
- New composition every 1.5-3 s; the camera never stops (slow push-ins, orbits, drone moves).
- Whip pan on most cuts, dissolve on time jumps, shake on impacts, flash on the reveal.
- Change a face on every beat; characters bob/blink (automatic).
- Overlays never cover faces; keep captions free (y 0.62-0.78 in Shorts).
- Night/tension = cool tint + grade; reveal = warm.

## Step 6 – Check BEFORE the full render (repeat until clean)
```
python3 engine/core.py stills X 0.5 3 6 …     # X/stills.jpg, one still per shot + every key beat
```
Look at every still: subject visible and big enough, no geometry in front, no cropped heads, no overlay on faces,
caption readable, lighting not blown out/black. Fix and re-check. Typically 3-6 passes.

## Step 7 – Render, audio, master
```
engine/render.sh X END [PARTS]                 # background; X/video.mp4
python3 X/audio.py                             # music bed + SFX + ducking → X/master.wav at -14 LUFS (auto-gain)
ffmpeg -i X/video.mp4 -i X/master.wav -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart X/final.mp4
```
audio.py (copy an example): `music_bed(END, bpm, bass, mel, pad)` – pick key/tempo for the mood; `dip()` the music at
"Wait" and the punchline; SFX on whips (whoosh), impacts (thump), reveals (chime), plus ambience and story sounds
(coins, paper, bell, knock, motor, birds, snore, glass, bark, drill…). Voice stays dominant.
Long mode: change the music phrase per chapter (call music_bed per chapter and concatenate) so 5 min does not loop.

## Step 8 – Final check
- Contact sheet of 25 frames of final.mp4 (ffmpeg -ss … per time, tile 9x3); look at first 3 s and last 3 s.
- `ffprobe` duration = END; loudness -14 ±0.5 LUFS.
- Fix a bad shot without a full re-render: `python3 engine/core.py part X F0 F1 8804 X/pend.mp4`, then
  splice with ffmpeg trim/concat (frames = seconds × 30) and re-mux the audio.

## Step 9 – Deliver
- Copy to repo root: `Short<N>_<Title_With_Underscores>.mp4` or `Long<N>_<Title>.mp4`; copy the X folder code
  (no mp4/wav masters) to `story-shorts/shorts/X/`; commit, push to the session branch.
- Send the file(s) with SendUserFile.
- Reply in Ukrainian, short: what was fixed during checks, then code blocks:
  title, hashtags (2-3), description (one line + source URLs; for fiction "A legend-style fictional story.";
  long mode adds chapter timestamps). Mention names to listen for by ear.
