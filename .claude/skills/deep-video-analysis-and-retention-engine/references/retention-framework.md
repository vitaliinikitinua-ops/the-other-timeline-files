# Retention engineering framework

All numbers are qualitative targets derived from one analyzed video + general craft; real YouTube Analytics always override them.

## 1. Retention budget (per runtime)
| Window | Job | Required devices |
|---|---|---|
| 0–3 s | Stop the scroll | movement or a stake in picture AND voice |
| 3–20 s | Promise + first gap | persona, turn, scale shock, 1 open gap |
| 20–110 s | Prove it's worth it | thesis, formula, proxy question, personalization, paradox, format promise |
| every 2–3 min | Re-hook | dark card + new promise in the previous sentence |
| every 20–40 s | Pattern interrupt | stamp / bubble / location / speaker change |
| every 3–4 s | Visual change | new shot, framing or element |
| ~40–50 % | Mid-video lift | the first big twist or emotional peak |
| ~80 % | Payoff | thesis reveal |
| last 60 s | Close loops | recap in pictures → viewer question → CTA |

## 2. The loop ledger (mandatory planning tool)
Keep a table while scripting: `ID | question | opens @ | partial answer @ | closes @ | type(micro/act/video/outside)`. Rules: ≥2 open at any moment; no gap >4 min without partial answer; every loop closes (or is explicitly "outside").

## 3. Risk detection → fix
| Risk pattern (seen in source) | Fix |
|---|---|
| Slow persona intro (0–6 s) | Put stake/number into first 3 s |
| Name-dump (≥4 proper nouns in 15 s) | Add a lower-third per name + a proxy question or stamp |
| Number-dump (≥4 numbers in 30 s) | One stamp per number, one chart per two numbers, insert a joke/bubble |
| Step-board (Step 1–4) | Round numbers, hero face on every step, final image = "pie/slice" |
| Abstract term | image first → term second ("grown-up words") |
| Long section (≥3 min) | explicit attention contract + stopwatch |
| Silent end-card | keep ≤15 s, never before the question |

## 4. Peaks & valleys design
Alternate **explain (valley)** and **feel (peak)** beats; never two valleys in a row longer than ~45 s. Place the strongest emotional beat in the act that is hardest to follow (Act IV in source: night scene + injustice).

## 5. Qualitative retention-map procedure
1. List every beat (10–30 s granularity).
2. Mark ▲ (regains attention: twist, joke, payoff, personal stake), ▼ (risk: density, static, repetition), ● (neutral).
3. For each ▼ write the rescuing device already present, or add one.
4. Review: no ▼ run longer than 30 s without a rescuing device.

## 6. After publishing (when real data exists)
Use `yt-retention` skill (if available) with the retention CSV: compare real dips against ▼ marks, update this skill's thresholds, and log the lesson in `references/lessons-learned.md` (create it on first use).

## 7. Pre-flight checklist (run before final script/storyboard)
- [ ] Stake or turn by 3 s; first gap by 12–18 s
- [ ] Scale shock before 30 s; proxy question before 45 s; personalization before 70 s
- [ ] Format promise & title/thumbnail promise delivered by ~2 min
- [ ] Reset+new promise every 2–3 min
- [ ] Planted fact + payoff ≥3 min apart
- [ ] Fairness beat per act; no claim without source
- [ ] Thesis reveal at ~80 %; recap in pictures; viewer question; CTA separate
- [ ] Loop ledger closed
