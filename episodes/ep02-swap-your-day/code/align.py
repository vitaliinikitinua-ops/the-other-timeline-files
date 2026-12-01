"""Word-level timings for the narration (faster-whisper), then map each script paragraph to start/end.
Output: audio/words.json, audio/paragraphs.json"""
import json, re, wave, numpy as np, difflib
from faster_whisper import WhisperModel
w = wave.open("audio/narr16k.wav"); a = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768
m = WhisperModel("small.en", device="cpu", compute_type="int8")
segs, _ = m.transcribe(a, language="en", word_timestamps=True)
words = [dict(w=x.word.strip(), s=round(x.start, 3), e=round(x.end, 3)) for s in segs for x in s.words]
json.dump(words, open("audio/words.json", "w"), indent=0)
norm = lambda s: re.sub(r"[^a-z0-9]", "", s.lower())
paras = [p for p in open("narration.txt").read().split("\n\n") if p.strip()]
script_tokens = []  # (para_idx, token)
for i, p in enumerate(paras):
    for tok in re.sub(r"\[[a-z ]+\]", "", p).split():
        if norm(tok): script_tokens.append((i, norm(tok)))
asr = [norm(x["w"]) for x in words]
sm = difflib.SequenceMatcher(None, [t for _, t in script_tokens], asr, autojunk=False)
map_ = {}
for blk in sm.get_matching_blocks():
    for k in range(blk.size): map_[blk.a + k] = blk.b + k
out = []
for i, p in enumerate(paras):
    idx = [j for j, (pi, _) in enumerate(script_tokens) if pi == i]
    hits = [map_[j] for j in idx if j in map_]
    out.append(dict(i=i, text=re.sub(r"\[[a-z ]+\]\s*", "", p).strip(), s=words[min(hits)]["s"] if hits else None,
                    e=words[max(hits)]["e"] if hits else None, matched=f"{len(hits)}/{len(idx)}"))
json.dump(out, open("audio/paragraphs.json", "w"), indent=1)
for o in out: print(o["i"], o["s"], o["e"], o["matched"], o["text"][:60])
