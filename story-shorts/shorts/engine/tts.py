# usage: python3 tts.py DIR [voice] [speed] -> DIR/vo.wav, DIR/segs.json
import soundfile as sf, numpy as np, sys, json, re, os
from kokoro_onnx import Kokoro
MD = os.environ.get('KOKORO_DIR', os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'kmodel'))
K = Kokoro(f"{MD}/kokoro-v1.0.int8.onnx", f"{MD}/voices-v1.0.bin")
D = sys.argv[1]; voice = sys.argv[2] if len(sys.argv) > 2 else "am_michael"; speed = float(sys.argv[3]) if len(sys.argv) > 3 else 1.25
SAY = {"Es ist Sonntag": "Ess isst Zonn-tahk", "Frau ": "Frow ", "André Poisson": "Ahndray Pwassohn", "Poisson": "Pwassohn",
       "1991": "nineteen ninety-one", "1992": "nineteen ninety-two", "1925": "nineteen twenty-five", "2004": "two thousand four",
       "Lustig": "Loostig", "Liudprand": "Lee-ood-prand", "949": "nine forty-nine", "950": "nine fifty", "Odo": "Oh-doh",
       "1776": "seventeen seventy-six", "1806": "eighteen oh six", "1831": "eighteen thirty-one", "2006": "two thousand six",
       "Prevost": "Pray-voh", "Ferdinandea": "Fair-dee-nahn-day-ah", "Senhouse": "Sen-howss"}
lines = [l.strip() for l in open(f'{D}/script.txt') if l.strip()]
out, segs, t, sr = [], [], 0.0, 24000
for i, l in enumerate(lines):
    say = l
    for a, b in SAY.items(): say = say.replace(a, b)
    a, sr = K.create(say, voice=voice, speed=speed, lang="en-us"); a = np.asarray(a, np.float32)
    thr = 0.01*np.max(np.abs(a)); nz = np.where(np.abs(a) > thr)[0]
    a = a[max(0, nz[0]-int(0.01*sr)): nz[-1]+int(0.04*sr)]
    segs.append([l, round(t, 3), round(t+len(a)/sr, 3)]); out.append(a); t += len(a)/sr
    nxt = lines[i+1] if i+1 < len(lines) else None
    g = 0.0 if nxt is None else 0.2
    if nxt and (nxt.startswith('Wait') or nxt.startswith('You see')): g = 0.4
    if l.startswith('Wait'): g = 0.34
    if l.endswith('?'): g = max(g, 0.3)
    out.append(np.zeros(int(g*sr), np.float32)); t += g
y = np.concatenate(out); sf.write(f'{D}/vo.wav', y, sr); json.dump(segs, open(f'{D}/segs.json', 'w'), indent=0)
print(D, round(len(y)/sr, 2))
