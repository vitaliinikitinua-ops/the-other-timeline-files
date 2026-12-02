---
name: deep-video-analysis-and-retention-engine
description: Analyze a video frame-by-frame (hooks, retention, storytelling, visual style, editing) and/or create ORIGINAL YouTube video scripts, hooks, characters, dialogues, scene plans and retention maps using a proven explainer system (proxy-hero + central metaphor + act structure + loop ledger). Use when the user supplies a video to study ("analyze this video", "why does it hold attention", "break down hooks/retention"), or asks to write/plan a YouTube video, script, hook, storyboard, re-hooks, or to improve audience retention — especially animated explainers, "explained like I'm 5", story/finance/history/tech explainers and shorts.
---

# Deep Video Analysis & Retention Engine

Two modes. Pick by the request; both can run in sequence.

| Mode | Trigger | Do |
|---|---|---|
| **A. ANALYZE** | user gives a video/URL and wants understanding | follow `references/analysis-framework.md` |
| **B. CREATE** | user wants a script / hook / storyboard / video plan | follow "Creation workflow" below |

Respond in the user's language (the case study is in Ukrainian; method files are in English). Never ask the user to do technical work you can do (frames, transcription, metrics).

## Core principles (distilled from the case study — details with timecodes in the references)
1. **Hook is a ladder, not a line**: persona+stake (0–6 s) → relatable anchors → *"Except…"* turn with a redacted reveal → scale shock by ~25 s.
2. **Proxy hero**: a character with the audience's bias asks their questions in bubbles/short lines (every 2–3 min).
3. **One central metaphor**, taught once with round numbers, then called back as a one-liner with one noun swapped.
4. **Acts of 2–3 min** separated by a reset (dark title card) and a **new promise inside the previous act's last sentence**.
5. **Loop ledger**: ≥2 open curiosity gaps at all times; resolve in stages (partial → twist → full); plant → payoff ≥3 min apart.
6. **One number per beat**, shown as one stamp + chart with a source line + (when possible) a document close-up.
7. **Visual change every 3–4 s**, never >6–7 s static; hard cuts; faster montage at the thesis.
8. **Trust beats** (fair, legal, "can't settle that", "not a secret") disarm skeptics — use only when true.
9. **Thesis reveal at ~80 %**, recap in pictures, bookend, **a viewer question with no single right answer**, CTA on a separate card.
10. Everything factual is sourced; unknown numbers are marked `[ILLUSTRATIVE]` and never presented as real.

## Mode A — ANALYZE (summary)
1. `bash scripts/analyze_video.sh <video> <outdir> [3] [small.en]` (frames → contact sheets, dense hook frames, `metrics.json`, transcript).
2. View **all** sheets in order, read the transcript, read `metrics.json`; re-check ambiguous moments with dense frames.
3. Write the 6-part report (passport · scene table · hooks · audience interaction · story & retention map · visual/edit) in the format of `references/case-study-blackstone-explained-like-im-5.md`.
4. Every claim has a timecode; retention is *qualitative*; unknowns are stated ("not verified").
5. Extract **principles**, update the libraries if a new device is found (add it with timecode + source video), never copy lines/characters.
Full procedure and checklists: `references/analysis-framework.md`.

## Mode B — CREATE (workflow)
1. **Brief** (assume defaults, state them): topic, length, audience, tone, language, visual universe, facts available. If the user has a channel style (e.g. *The Other Timeline* studio skill), use it for visuals and this skill for structure/retention.
2. **Research & facts**: list sourced numbers; mark unknowns `[ILLUSTRATIVE]`.
3. **Pick the metaphor & proxy hero** → `references/storytelling-techniques.md` §2–3.
4. **Beat sheet + loop ledger** → `templates/beat-sheet.md`, `templates/loop-ledger.md`.
5. **Cold open** via the ladder in `references/hooks-library.md` §A + templates §B.
6. **Acts** via `references/scriptwriting-rules.md` §3; place re-hooks (§G), proxy questions, fairness beats, plant/payoff.
7. **Thesis reveal → recap loop → bookend → viewer question → CTA**.
8. **Scene table** (`templates/scene-table.md`) + visuals/editing per `references/scene-and-visual-rules.md`.
9. **Retention map + pre-flight checklist** (`references/retention-framework.md` §5, §7). Fix every ▼ longer than 30 s.
10. Deliver: script (with `[VISUAL]`/`[SFX]` tags), scene table, loop ledger, retention map, list of assumptions and unsourced numbers.

## Reference map (load only what you need)
| File | Use |
|---|---|
| `references/analysis-framework.md` | how to analyze any video, honesty rules, output format |
| `references/case-study-blackstone-explained-like-im-5.md` | full timestamped analysis (stages 1–5) of the source video |
| `references/hooks-library.md` | hook ladder, verbal/visual/psychological hooks, gaps, interrupts, re-hooks |
| `references/storytelling-techniques.md` | structure, metaphor engine, characters, conflict, pace, twists, ending |
| `references/audience-engagement.md` | proxy/narrator/quote voices, 14 engagement techniques, comment-bait ethics |
| `references/retention-framework.md` | retention budget, loop ledger, risk→fix table, checklist |
| `references/scriptwriting-rules.md` | script anatomy, sentence & dialogue rules, factual hygiene, formats |
| `references/scene-and-visual-rules.md` | scene breakdown, data-visual grammar, character/style bible, camera, edit rates, sound |
| `references/worked-example.md` | test run: original cold open + Act-1 skeleton with checks |
| `scripts/` | `analyze_video.sh`, `contact_sheets.py`, `metrics.py`, `transcribe.py` |
| `templates/` | beat sheet, scene table, loop ledger |

## Hard rules
- **No copying**: do not reuse the source's script lines, names, characters, or exact visual layouts. Use mechanisms.
- **No invented analytics**: only qualitative retention judgments unless real YouTube data is provided.
- **No unverifiable facts in scripts**: real claims need sources; defamation-safe wording ("on paper", "by the company's own filing").
- **Honest limits**: say what could not be verified (voices, music, tiny text, low-fps transitions).
- If real retention data is later supplied, compare with ▼ marks, and record lessons in `references/lessons-learned.md` (create on first use).
