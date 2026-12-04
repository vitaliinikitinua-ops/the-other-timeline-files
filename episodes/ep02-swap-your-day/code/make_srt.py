"""English .srt from the SCRIPT text (correct spelling: Marta, Skye) timed by the narration's word timings."""
import json, re, difflib, os
HERE = os.path.dirname(os.path.abspath(__file__)); R = lambda p: os.path.join(HERE, "..", p)
words = json.load(open(R("audio/words.json")))
norm = lambda s: re.sub(r"[^a-z0-9]", "", s.lower())
paras = [re.sub(r"\[[a-z ]+\]\s*", "", p).strip() for p in open(R("narration.txt")).read().split("\n\n") if p.strip()]
toks = [(i, w) for i, p in enumerate(paras) for w in p.split()]
sm = difflib.SequenceMatcher(None, [norm(w) for _, w in toks], [norm(x["w"]) for x in words], autojunk=False)
mp = {}
for b in sm.get_matching_blocks():
    for k in range(b.size): mp[b.a + k] = b.b + k
times = []
for j in range(len(toks)):
    if j in mp: times.append((words[mp[j]]["s"], words[mp[j]]["e"]))
    else: times.append(None)
for j in range(len(times)):  # interpolate gaps
    if times[j] is None:
        prev = next((times[k] for k in range(j - 1, -1, -1) if times[k]), (0, 0))
        nxt = next((times[k] for k in range(j + 1, len(times)) if times[k]), (prev[1] + 0.4, prev[1] + 0.8))
        times[j] = (prev[1], max(prev[1] + 0.2, min(nxt[0], prev[1] + 0.5)))
cues = []; cur = []
for j, (pi, w) in enumerate(toks):
    cur.append(j)
    text = " ".join(toks[k][1] for k in cur)
    end_para = j + 1 == len(toks) or toks[j + 1][0] != pi
    sentence_end = w.endswith((".", "?", "!", '."', '?"'))
    if end_para or len(text) > 38 or (sentence_end and len(text) > 18):
        cues.append((times[cur[0]][0], times[cur[-1]][1], text)); cur = []
fmt = lambda t: f"{int(t // 3600):02d}:{int(t % 3600 // 60):02d}:{int(t % 60):02d},{int(t * 1000 % 1000):03d}"
with open(R("build/ep02_en.srt"), "w") as f:
    for n, (a, b, tx) in enumerate(cues, 1):
        b = max(b + 0.25, a + 0.8)
        if n < len(cues): b = min(b, cues[n][0] - 0.02)
        f.write(f"{n}\n{fmt(a)} --> {fmt(b)}\n{tx}\n\n")
print(len(cues), "cues")
