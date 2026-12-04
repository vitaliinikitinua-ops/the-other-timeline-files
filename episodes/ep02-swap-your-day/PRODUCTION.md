# EP02 — What If You Could Swap Your Day With Someone Else Every Morning?

Built with the `deep-video-analysis-and-retention-engine` skill (Mode B) + `other-timeline-studio` (look, character, palette, voice).
Narration: ElevenLabs "Christian – Warm Documentary Narrator" (KMLpM4tgKxYUlv81Ue0p), eleven_v4, one take, 242.05 s.
Video: 1920×1080, 30 fps, H.264 CRF 18; 252.0 s (242 s story + 10 s end card). Audio: −14 LUFS, TP −1.

## Assumptions (defaults taken, change on request)
- Length ≈4 min of narration (the take came out at 4:02, shorter than the ~5 min estimate; 655 words at ~162 wpm).
- English, channel character "You", channel palette/fonts, channel narrator.
- The official intro bumper and outro end screen (from `the-other-timeline-project-v2.zip`) were **not available**; a temporary 10 s end card is built in. `code/final_mix.sh` output can be wrapped with the real intro/outro later (concat).
- No real-world statistics except "about eight billion" people (UN World Population Prospects 2024 estimate ≈8.2 bn — **verify before publishing**). All other numbers (52, 24, 81, 20,000, 40 minutes, 1962) are story fiction, not factual claims.
- Characters (Marta, Skye, Walter, Sam) are fictional; no real people.

## Beat sheet (narration clock = video clock)
| # | Time | Beat | Device | Loop |
|---|---|---|---|---|
| 1 | 0:00–0:05 | "Most boring life on Earth… that's what you think." + top title card | persona + stake | opens L0 (is it really boring?) |
| 2 | 0:05–0:12 | SAME alarm / cereal / bus / seat / rain — 5 stamps | three anchors, rhythm | |
| 3 | 0:12–0:16 | "Except tomorrow… you won't wake up here." + swap flash | turn | |
| 4 | 0:16–0:23 | stranger's bed → globe, 8,000,000,000, one amber dot | scale shock | |
| 5 | 0:23–0:34 | THE RULES card + name tags "???" | rules | |
| 6 | 0:34–0:43 | Proxy bubble "Wait… who's living MY day?" + "NOT YET." on your desk | proxy question, plant | **opens L1** |
| 7 | 0:43–1:29 | DAY 1 Marta the baker: 4:00 AM, flour, queue, flat croissants, "modern art", old man "Same as always", note #1 | comedy → warmth | partial L1 (note) · plant P1 (brother laughs) |
| 8 | 1:29–2:10 | DAY 2 Skye the star: scream of joy, cameras, 20,000 fans, "nobody asks how she is", note #2 | dream → twist | partial L1 · plant P2 (dinner) |
| 9 | 2:10–2:56 | DAY 3 Walter: ticking clock, 0 calls, calls grandson Sam, mirror smile, note #3 | emotional peak | partial L1 · plant P3 (count goodnights) |
| 10 | 2:56–3:08 | DAY 4: "There is no card." + same montage | reversal, bookend | opens L2 (is it over?) |
| 11 | 3:08–3:34 | Same boring day — EXCEPT: brother's joke (P1 paid), dinner no photo (P2 paid), 4 goodnights (P3 paid) | triple payoff | closes L2 |
| 12 | 3:34–3:47 | Three notes on the desk → "THIS LIFE IS GOOD." → thesis card | thesis reveal (~89 %) | **closes L1**, closes L0 |
| 13 | 3:47–3:55 | You writes a note for the next person | bookend (notes) | |
| 14 | 3:55–4:02 | "Whose day would you swap…?" + TELL ME IN THE COMMENTS | viewer question | outside loop (comments) |
| 15 | 4:02–4:12 | End card: channel name, tagline, SUBSCRIBE | CTA (separate) | |

## Loop ledger
| ID | Question | Type | Opens | Partial | Closes |
|---|---|---|---|---|---|
| L0 | Is your life really boring? | video | 0:00 | notes 1:21, 2:01, 2:51 | 3:39 "This life is good" |
| L1 | Who is living MY day? | video | 0:37 | each note (1:21, 2:01, 2:51) | 3:34 three notes together |
| L-card | Whose name is on the card? | micro ×3 | 0:44 / 1:36 / 2:11 | — | +2 s each (redaction reveal synced to the name) |
| L2 | Is it over? | act | 3:06 | — | 3:14 "Except… it doesn't look boring anymore" |
| P1 | Brother laughed at Marta's jokes | plant→payoff | 1:23 | — | 3:16 (+1:53) |
| P2 | Dinner, nobody took a photo | plant→payoff | 2:02 | — | 3:22 (+1:20) |
| P3 | Count the goodnights | plant→payoff | 2:51 | — | 3:33 (+0:42) |
| Out | Whose day would you swap? | outside | 3:56 | — | comments |
At every moment ≥2 loops are open (L0+L1 from 0:37 to 3:34). Plants are paid back in order (callbacks with on-screen note insets + "TRUE").

## Qualitative retention map (no analytics yet)
| Zone | Time | Mark | Reason / rescue |
|---|---|---|---|
| Hook | 0:00–0:23 | ▲ | stake in 1st sentence, 5 rhythm stamps in 6 s, turn + flash at 0:12, globe 8 bn |
| Rules | 0:23–0:34 | ● | 11 s of rules — rescued by animated list + "???" name tags joke |
| Proxy question | 0:34–0:43 | ▲ | the core loop is opened |
| Bakery | 0:43–1:29 | ▲ | new joke every 3–5 s (4:00, flour, queue orders, FLAT + trombone, modern art) |
| Skye | 1:29–2:10 | ▲ / ● | high energy, then quiet beat "nobody asks" (intentional valley < 10 s) |
| Walter | 2:10–2:56 | ● → ▲ | slowest act on purpose; loud TICK stamps, 0 CALLS, phone ring keep motion; emotional payoff in the mirror |
| Twist | 2:56–3:08 | ▲ | reversal "There is no card" |
| Payoffs | 3:08–3:47 | ▲▲ | three callbacks in 25 s, thesis |
| End | 3:55–4:12 | ▼ | natural exit after the question; end card kept to 10 s |
No ▼ run longer than 30 s inside the story.

## Pre-flight checklist (retention-framework §7)
- [x] Stake by 3 s ("most boring life on Earth") · turn at 0:12 · scale shock at 0:21 · proxy question at 0:37 (target <45 s ✓)
- [x] Format/title promise in first 3 s (top title card)
- [x] Reset + new promise every act (DAY cards at 0:43, 1:29, 2:10, 2:56)
- [x] Plant → payoff (P1 1:53 apart; P2 1:20; P3 0:42 — shorter than the 3-min guideline because the whole video is 4 min; accepted)
- [x] Thesis reveal at ~89 % (target ~80 %; the 4-min runtime compresses it) · recap in pictures (three notes) · bookend (morning montage, notes) · viewer question · CTA separate
- [x] Visual change ≤3–4 s: 61 beats + in-beat pops (stamps/labels) every 1–2 s
- [x] No unsourced factual numbers except "8 billion" (flagged above)

## Files
- `narration.txt` — script sent to ElevenLabs · `audio/narration.mp3` — the take · `audio/words.json`, `audio/paragraphs.json` — word timings
- `code/` — `common.py` (channel shared code, verbatim), `kit.py` (characters/sets/props), `scenes.py` (61 beats keyed to word times), `render.py`, `sound.py` (music + SFX), `make_srt.py`, `final_mix.sh`, `align.py`
- `build/` — `EP02_swap_your_day.mp4` (final), `ep02_en.srt`, `mix.wav` (not committed: large binaries live in the release folder)

## Verification (code/verify.py → build/verify.json, build/verify_keywords.jpg)
| Check | Result |
|---|---|
| Video / audio duration | 252.0 s / 252.0 s, 7560 frames @ 30 fps |
| Picture timing | decoded frames match frames re-rendered at the same timestamps (mean abs diff ≈1.7/255); best match at offset **0 frames** (one tie at a static frame) |
| Voice timing | cross-correlation of the final mix vs clean narration: **0 ms** lag at 0:05, 1:40, 3:20 |
| Loudness | −14.5 LUFS integrated, −1.1 dBFS true peak (after AAC) |
| Key words | 28 spoken key words checked visually: every stamp/card/prop is on screen at its word |
| Not verifiable by me | how the narration *sounds* (e.g. the [groans]/[laughs] delivery tags) and the subjective music balance — needs a human listen |
