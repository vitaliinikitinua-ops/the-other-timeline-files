import soundfile as sf, numpy as np, sys, json
from kokoro_onnx import Kokoro
K = Kokoro("m/kokoro-v1.0.int8.onnx", "m/voices-v1.0.bin")
voice = sys.argv[1] if len(sys.argv) > 1 else "am_michael"
speed = float(sys.argv[2]) if len(sys.argv) > 2 else 1.25
lines = [l.strip() for l in open('script.txt') if l.strip()]
# pause after each line (s); short, longer before twists
gaps = [0.22, 0.18, 0.30, 0.12, 0.38, 0.10, 0.25, 0.10, 0.35, 0.12, 0.0]
out = []; segs = []; t = 0.0
for i, l in enumerate(lines):
    a, sr = K.create(l, voice=voice, speed=speed, lang="en-us")
    a = np.asarray(a, np.float32)
    # trim leading/trailing silence
    thr = 0.01 * np.max(np.abs(a)); nz = np.where(np.abs(a) > thr)[0]
    a = a[max(0, nz[0] - int(0.01*sr)): nz[-1] + int(0.04*sr)]
    segs.append([l, round(t, 3), round(t + len(a)/sr, 3)])
    out.append(a); t += len(a)/sr
    g = gaps[i] if i < len(gaps) else 0.2
    out.append(np.zeros(int(g*sr), np.float32)); t += g
y = np.concatenate(out); sf.write(f'vo_{voice}.wav', y, sr)
json.dump(segs, open(f'segs_{voice}.json', 'w'), indent=0)
print(voice, speed, round(len(y)/sr, 2))
