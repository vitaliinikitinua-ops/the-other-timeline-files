import json, sys, re, difflib
import soundfile as sf, numpy as np
from faster_whisper import WhisperModel
m = WhisperModel("small.en", device="cpu", compute_type="int8")
a, sr = sf.read(sys.argv[1]); a = np.interp(np.arange(int(len(a)*16000/sr))*sr/16000, np.arange(len(a)), a).astype(np.float32)
segs, _ = m.transcribe(a, word_timestamps=True, language="en")
H = [(w.word.strip(), w.start, w.end) for s in segs for w in s.words]
norm = lambda x: re.sub(r"[^a-z']", "", x.lower())
S = open(sys.argv[2]+'/script.txt').read().split()
sm = difflib.SequenceMatcher(a=[norm(x) for x in S], b=[norm(h[0]) for h in H], autojunk=False)
T = [None]*len(S)
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag == 'equal':
        for k in range(i2-i1): T[i1+k] = (H[j1+k][1], H[j1+k][2])
    elif j2 > j1:  # replace: spread hyp span over script words
        st, en = H[j1][1], H[j2-1][2]
        n = i2-i1
        for k in range(n): T[i1+k] = (st+(en-st)*k/n, st+(en-st)*(k+1)/n)
# fill gaps by interpolation
for i in range(len(S)):
    if T[i] is None:
        p = T[i-1][1] if i else 0.0
        j = i
        while j < len(S) and T[j] is None: j += 1
        q = T[j][0] if j < len(S) else p + 0.3
        T[i] = (p, p + (q-p)/(j-i+0))
W = [[S[i], round(float(T[i][0]), 3), round(float(T[i][1]), 3)] for i in range(len(S))]
json.dump(W, open(sys.argv[2]+'/words.json', 'w'))
print(' | '.join(f"{w} {s:.2f}" for w, s, e in W))
print('hyp:', ' '.join(h[0] for h in H))
