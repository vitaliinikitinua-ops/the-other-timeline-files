# Deep video analysis framework (use when the user supplies a video to study)

Goal: understand the *mechanics* of a video well enough to reuse principles, never the script or unique characters.

## Honesty rules (non-negotiable)
- Every conclusion carries a timecode. No timecode → no claim.
- Retention maps are **qualitative judgments**; never invent percentages without YouTube Analytics data.
- If something cannot be resolved (voices, music, tiny on-screen text, transitions at low frame rate) → write "not verified" and say why.
- Separate **observed** (frame/transcript/metric) from **inferred** (psychology, intent).

## Pipeline (do it yourself; do not ask the user to do technical work)
1. `bash scripts/analyze_video.sh <video> <outdir> [step=3] [model=small.en]`
   - Creates timestamped contact sheets (12 frames each), dense first-40 s sheets (1.5 s step), `metrics.json`, `transcript.txt`.
   - Whisper on CPU runs ~0.7–1× real time: start it in the background and view frames meanwhile.
   - If `faster_whisper` is missing: `pip install faster-whisper Pillow numpy`. The script already works around the PyAV `metadata_errors` crash.
   - Non-English audio: `python3 scripts/transcribe.py audio.wav transcript.txt small --lang xx`.
2. **Read every contact sheet** (view images). For long videos use a 3–4 s step; for the hook use the dense sheets. Never judge from the transcript alone: titles, stamps, lower-thirds, gestures and cuts live only in the picture.
3. Read `transcript.txt` fully. Cross-check the visual labels against speech.
4. Read `metrics.json`: cuts/min, dark spans (= title cards/fades), silences, loudness. Use them as hard evidence for pacing claims.
5. Re-inspect any ambiguous moment with `ffmpeg -ss T -t 4 -i v -vf fps=4 ...` (dense frames) before concluding.
6. Write the analysis in the 6-part format below, then (only then) extract principles.

## Output format (mirror `case-study-blackstone-explained-like-im-5.md`)
0. **Passport**: duration, resolution/fps, words/min, cuts/min, avg shot length, audio facts, act structure table (measured).
1. **Scene table** per block: `time | what is on screen/camera/character action | speech or on-screen text | function`.
2. **Hooks**: first hook; visual / verbal / psychological hooks; curiosity-gap ledger (open → close time → duration); pattern interrupts; emotional hooks; re-hooks.
3. **Audience interaction**: direct address, questions, humor, provocations, proxy character, fairness beats, silences/reactions.
4. **Story & retention**: structure, pacing, twists, tension, midpoint, ending; qualitative retention map with ▲ (regain) / ▼ (risk) / ● (neutral) and the cause.
5. **Visual style & edit**: art style, palette, light, composition, character design rules, backgrounds, animation, cut rate, transitions, sound, sync points, text system.
6. **Extractable principles** → feed into the libraries in this skill (don't copy lines).

## What to log per fragment
Start/end time · action · each character's expression/gesture · spoken line or text on screen · composition change · camera move · transition · **function** (hook / explain / proof / joke / reset / payoff / bridge / CTA).

## Detecting devices — checklist
- **Plant → payoff**: a fact flagged with "remember that" and the time it returns.
- **Callback metaphors**: every recurrence of the central metaphor and a new use each time.
- **Proxy questions**: speech bubbles / interjections that voice the viewer's doubt.
- **Attention contract**: any sentence that promises time + reward.
- **Evidence shots**: close-ups of documents/data with source lines.
- **Reset cards**: dark/title cards and their spacing.
- **Fairness beats**: "to be fair", "can't settle that", "not a secret".
- **Bookends**: line, image or object that opens and closes the video.
- **Outside-the-video loops**: dates/events that keep curiosity alive after the video.
