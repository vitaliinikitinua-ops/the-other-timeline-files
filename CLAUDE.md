# The Other Timeline — project instructions

## Video creation = always use the retention skill
When the user asks to create, write, plan, storyboard or improve a YouTube video, Short, script, hook, character or dialogue (any wording, any language):

1. **Load the `deep-video-analysis-and-retention-engine` skill first** and follow its **Mode B — CREATE** workflow (`.claude/skills/deep-video-analysis-and-retention-engine/SKILL.md`). Do not write a script from scratch without it.
2. **Visuals and production:** if the request is for the channel's own videos, also use `other-timeline-studio` (character, palette, workflow); for 30–60 s vertical Shorts, `story-shorts-studio` when it fits. This project's retention skill decides *structure*; the studio skills decide *look*.
3. **Deliver, every time:** (a) beat sheet, (b) full script with `[VISUAL]`/`[SFX]` tags, (c) scene table, (d) loop ledger, (e) qualitative retention map with ▲▼●, (f) list of assumptions and any unsourced numbers marked `[ILLUSTRATIVE]`.
4. **Run the pre-flight checklist** (`references/retention-framework.md` §7) before presenting; fix any ▼ longer than 30 s.
5. If the brief is thin, assume sensible defaults (state them) instead of interrogating the user; ask only when a missing fact would change the whole video.

## Analyzing a video the user supplies
Use Mode A of the same skill (`scripts/analyze_video.sh`, then view **all** contact sheets, transcript and metrics). Every claim needs a timecode; retention maps are qualitative unless real YouTube Analytics is provided. Add genuinely new devices to the libraries with timecode and source.

## Hard rules
- Original scripts only: reuse mechanisms from the case study (`references/case-study-blackstone-explained-like-im-5.md`), never its lines, names or characters.
- No invented facts or analytics. Real claims need sources; otherwise placeholders.
- Reply in the user's language (Ukrainian by default); scripts in the channel's language (English unless told otherwise).
- Work on branch `claude/video-analysis-retention-skill-jcyse5` unless told otherwise; no PRs unless asked.
