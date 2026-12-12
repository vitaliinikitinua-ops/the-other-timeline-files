# Synth music + SFX toolkit for story Shorts (numpy only), plus voice ducking mix and -14 LUFS master.
import numpy as np, soundfile as sf, subprocess, os
SR = 44100
rng = np.random.default_rng(7)

def note(m): return 440 * 2 ** ((m - 69) / 12)
def env(n, a, d):
    e = np.ones(n); ka = max(1, int(a * SR)); e[:ka] = np.linspace(0, 1, ka); e *= np.exp(-np.arange(n) / (d * SR)); return e
def bandnoise(n, lo, hi):
    x = rng.standard_normal(max(n, 2)); X = np.fft.rfft(x); fr = np.fft.rfftfreq(len(x), 1 / SR)
    X[(fr < lo) | (fr > hi)] = 0; y = np.fft.irfft(X, len(x)); return (y / (np.max(np.abs(y)) + 1e-9))[:n]
def lp(x, f):
    X = np.fft.rfft(x); fr = np.fft.rfftfreq(len(x), 1 / SR); X *= 1 / (1 + (fr / f) ** 2); return np.fft.irfft(X, len(x))
def fades(n, a=0.05, b=0.05):
    e = np.ones(n); ka, kb = max(1, int(a * SR)), max(1, int(b * SR)); e[:ka] *= np.linspace(0, 1, ka); e[-kb:] *= np.linspace(1, 0, kb); return e

class Track:
    def __init__(self, end): self.N = int(SR * end); self.b = np.zeros(self.N); self.end = end
    def add(self, x, at, g=1.0):
        i = int(at * SR); j = min(self.N, i + len(x))
        if i < 0: x = x[-i:]; j = min(self.N, len(x)); i = 0
        if j > i: self.b[i:j] += x[:j - i] * g
    # ---- generic sfx ----
    def whoosh(self, at, d=0.32, g=0.45, lo=300, hi=3500):
        n = int(d * SR); self.add(bandnoise(n, lo, hi) * np.sin(np.linspace(0, np.pi, n)) ** 2, at - d / 2, g)
    def thump(self, at, g=0.8, f=60):
        n = int(0.35 * SR); tt = np.arange(n) / SR
        self.add(np.sin(2 * np.pi * (f + 70 * np.exp(-tt * 25)) * tt) * env(n, 0.002, 0.11) + bandnoise(n, 600, 3000) * env(n, 0.001, 0.025) * 0.6, at, g)
    def pop(self, at, g=0.3, f=900):
        n = int(0.12 * SR); tt = np.arange(n) / SR
        self.add(np.sin(2 * np.pi * (f * (1 + 0.8 * np.exp(-tt * 40))) * tt) * env(n, 0.001, 0.03), at, g)
    def chime(self, at, notes=(84, 88, 91), g=0.2, step=0.06):
        for i, m in enumerate(notes):
            n = int(0.8 * SR); tt = np.arange(n) / SR
            self.add((np.sin(2 * np.pi * note(m) * tt) + 0.3 * np.sin(2 * np.pi * note(m) * 2.01 * tt)) * env(n, 0.002, 0.25), at + i * step, g)
    def ambience(self, a, b, lo, hi, g):
        n = int((b - a) * SR); self.add(bandnoise(n, lo, hi) * fades(n, 0.3, 0.3), a, g)
    def glass(self, at, g=0.5, big=False):
        n = int((0.9 if big else 0.35) * SR); tt = np.arange(n) / SR
        x = sum(a * np.sin(2 * np.pi * f * tt) * env(n, 0.001, 0.05 + 0.1 * a) for f, a in [(2900, 1), (4300, 0.7), (6100, 0.5), (3600, 0.6)])
        if big:
            for k in range(14):
                n2 = int(0.05 * SR); self.add(bandnoise(n2, 3000, 11000) * env(n2, 0.001, 0.012), at + 0.02 + rng.random() * 0.5, g * 0.6)
            x += bandnoise(n, 1500, 9000) * env(n, 0.001, 0.12)
        self.add(x, at, g)
    def bark(self, at, g=0.5):
        n = int(0.16 * SR); tt = np.arange(n) / SR
        f = 520 + 260 * np.exp(-tt * 18); ph = 2 * np.pi * np.cumsum(f) / SR
        x = (np.sign(np.sin(ph)) * 0.4 + np.sin(ph)) * env(n, 0.005, 0.06) + bandnoise(n, 400, 2500) * env(n, 0.002, 0.03) * 0.4
        self.add(lp(x, 2500), at, g)
    def motor(self, a, b, g=0.25, f0=38, start=True):
        n = int((b - a) * SR); tt = np.arange(n) / SR
        f = f0 * (1 + (0.6 * np.exp(-tt * 3) if start else 0)) * (1 + 0.04 * np.sin(2 * np.pi * 7 * tt))
        ph = 2 * np.pi * np.cumsum(f) / SR
        x = ((ph / np.pi) % 2 - 1) * 0.6 + np.sign(np.sin(ph * 2)) * 0.25 + bandnoise(n, 200, 1200) * 0.3
        self.add(lp(x, 900) * fades(n, 0.05, 0.25), a, g)
    def cordpull(self, at, g=0.35):
        n = int(0.35 * SR); tt = np.arange(n) / SR
        self.add(bandnoise(n, 800, 4000) * np.sin(np.linspace(0, np.pi, n)) * (0.5 + 0.5 * np.sign(np.sin(2 * np.pi * 40 * tt))), at, g)
    def swish(self, at, g=0.25):  # curtain
        n = int(0.45 * SR); self.add(bandnoise(n, 1500, 7000) * np.sin(np.linspace(0, np.pi, n)) ** 1.5, at, g)
    def bang(self, at, g=0.6):  # window flung open
        self.thump(at, g * 0.8, 110); n = int(0.25 * SR); self.add(bandnoise(n, 1500, 6000) * env(n, 0.001, 0.04), at, g * 0.5)
    def paper(self, at, d=0.5, g=0.2):
        n = int(d * SR); self.add(bandnoise(n, 2000, 9000) * (np.abs(np.sin(np.arange(n) / SR * 2 * np.pi * 11)) ** 3) * fades(n), at, g)
    def bell(self, at, g=0.35, f=196, n_hits=2, gap=1.3):
        for k in range(n_hits):
            n = int(3.0 * SR); tt = np.arange(n) / SR
            x = sum(a * np.sin(2 * np.pi * f * r * tt) * env(n, 0.003, d) for r, a, d in [(1, 1, 1.4), (2.0, 0.6, 0.9), (2.4, 0.5, 0.7), (3.0, 0.35, 0.5), (4.2, 0.25, 0.35)])
            self.add(x, at + k * gap, g)
    def coins(self, at, n_coins=14, g=0.25, spread=1.4):
        for k in range(n_coins):
            n = int(0.25 * SR); tt = np.arange(n) / SR; f = 2600 + rng.random() * 1800
            self.add((np.sin(2 * np.pi * f * tt) + 0.5 * np.sin(2 * np.pi * f * 1.48 * tt)) * env(n, 0.001, 0.05), at + rng.random() * spread, g)
    def drill(self, at, d=0.5, g=0.25):
        n = int(d * SR); tt = np.arange(n) / SR; ph = 2 * np.pi * np.cumsum(180 + 40 * np.sin(2 * np.pi * 3 * tt)) / SR
        self.add(lp(np.sign(np.sin(ph)) * 0.5 + bandnoise(n, 1000, 5000) * 0.3, 3000) * fades(n, 0.03, 0.08), at, g)
    def knock(self, at, g=0.4, n_hits=3, gap=0.16):
        for k in range(n_hits): self.thump(at + k * gap, g, 180)
    def birds(self, a, b, g=0.08, rate=1.2):
        t = a
        while t < b:
            n = int(0.12 * SR); tt = np.arange(n) / SR; f0 = 3200 + rng.random() * 1500
            f = f0 * (1 + 0.25 * np.sin(2 * np.pi * (8 + rng.random() * 8) * tt)); ph = 2 * np.pi * np.cumsum(f) / SR
            for r in range(1 + int(rng.random() * 3)): self.add(np.sin(ph) * np.sin(np.linspace(0, np.pi, n)), t + r * 0.15, g)
            t += rate * (0.4 + rng.random())
    def snore(self, a, b, g=0.08):
        t = a
        while t < b - 1:
            n = int(1.0 * SR); tt = np.arange(n) / SR
            self.add(lp(bandnoise(n, 60, 600) * (0.6 + 0.4 * np.sign(np.sin(2 * np.pi * 30 * tt))), 500) * np.sin(np.linspace(0, np.pi, n)), t, g); t += 2.2
    def doorslam(self, at, g=0.4): self.thump(at, g, 70)

def music_bed(end, bpm, bass, mel, pad, key_vol=(0.55, 0.22, 0.04), bell=False, seed=3):
    """light pizzicato bed; bass list of midi per beat, mel list of midi/None per 8th, pad chord midi list"""
    T = Track(end); beat = 60 / bpm; N = T.N; t = np.arange(N) / SR
    for b in range(int(end / beat) + 2):
        t0 = b * beat; m = bass[b % len(bass)]; n = int(0.24 * SR); tt = np.arange(n) / SR
        T.add((np.sin(2 * np.pi * note(m) * tt) + 0.35 * np.sin(4 * np.pi * note(m) * tt)) * env(n, 0.004, 0.08), t0, key_vol[0])
        for h in (0, 1):
            mm = mel[(b * 2 + h) % len(mel)]
            if mm is None: continue
            n2 = int(0.5 * SR); t2 = np.arange(n2) / SR
            if bell: y = (np.sin(2 * np.pi * note(mm) * t2) + 0.25 * np.sin(2 * np.pi * note(mm) * 2.76 * t2) + 0.1 * np.sin(2 * np.pi * note(mm) * 5.4 * t2)) * env(n2, 0.002, 0.14)
            else: y = (np.sin(2 * np.pi * note(mm) * t2) + 0.4 * np.sin(4 * np.pi * note(mm) * t2)) * env(n2, 0.002, 0.07)
            T.add(y, t0 + h * beat / 2, key_vol[1])
        nn = int(0.04 * SR); T.add(bandnoise(nn, 5000, 11000) * env(nn, 0.001, 0.012), t0 + beat / 2, 0.04)
    T.b += sum(np.sin(2 * np.pi * note(m) * t) for m in pad) * key_vol[2] * (0.6 + 0.4 * np.sin(2 * np.pi * t / 7))
    T.b *= np.minimum(1, t / 0.2)
    return T

def mix_and_master(d, end, voice_wav, mus, sfx, mus_db=-14, sfx_gain=0.85, mus_env=None):
    N = int(SR * end)
    vo, vsr = sf.read(voice_wav)
    if vo.ndim > 1: vo = vo.mean(1)
    vo = np.interp(np.arange(int(len(vo) * SR / vsr)) / SR, np.arange(len(vo)) / vsr, vo)
    voice = np.zeros(N); voice[:min(N, len(vo))] = vo[:N]
    venv = np.convolve(np.abs(voice), np.ones(4410) / 4410, 'same'); duck = 1 - 0.5 * np.clip(venv / 0.04, 0, 1)
    vr = np.sqrt(np.mean(voice[np.abs(voice) > 0.01] ** 2)); mr = np.sqrt(np.mean(mus ** 2)) + 1e-9
    m = mus * duck * (vr / mr) * 10 ** (mus_db / 20)
    if mus_env is not None: m *= mus_env
    mix = voice + m + sfx * duck * (vr / 0.3) * sfx_gain
    k = int(0.08 * SR); mix[-k:] *= np.linspace(1, 0, k)
    mix /= np.max(np.abs(mix)) * 1.05
    p = os.path.join(d, 'mix.wav'); sf.write(p, mix.astype(np.float32), SR)
    import re
    vol = 13.8; out = os.path.join(d, 'master.wav')
    for it in range(3):
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', p, '-af', f'acompressor=threshold=0.08:ratio=3.5:attack=4:release=90:makeup=1,volume={vol:.2f}dB,alimiter=limit=0.82:attack=2:release=60:level=false',
                        '-ar', '48000', out], check=True)
        r = subprocess.run(['ffmpeg', '-hide_banner', '-i', out, '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True).stderr
        I = float(re.findall(r'I:\s+(-?[\d.]+) LUFS', r)[-1])
        print('master pass', it, 'vol', round(vol, 2), 'I', I)
        if abs(I + 14) < 0.25: break
        vol += (-14 - I)
    print('master ok')

def music_sections(end, sections, xf=1.6):
    """chapter-wise beds so a long video never loops one tune. sections = [(t_start, dict(bpm, bass, mel, pad, key_vol, bell, seed)), ...]"""
    out = np.zeros(int(SR * end))
    for i, (a, kw) in enumerate(sections):
        b = sections[i + 1][0] if i + 1 < len(sections) else end
        a0 = max(0.0, a - xf / 2); b1 = min(end, b + xf / 2)
        kw = dict(kw); bpm = kw.pop('bpm')
        T = music_bed(b1 - a0, bpm, kw.pop('bass'), kw.pop('mel'), kw.pop('pad'), **kw)
        y = T.b; n = len(y); k = int(xf * SR)
        if a0 > 0: y[:k] *= np.linspace(0, 1, k)
        if b1 < end: y[-k:] *= np.linspace(1, 0, k)
        i0 = int(a0 * SR); out[i0:i0 + n] += y[:len(out) - i0]
    T = Track(end); T.b = out; return T

def meow(tr, at, g=0.3, f0=700):
    n = int(0.55 * SR); tt = np.arange(n) / SR; u = tt / 0.55
    f = f0 * (1 + 0.55 * np.sin(np.pi * u) - 0.25 * u); ph = 2 * np.pi * np.cumsum(f) / SR
    y = (np.sin(ph) + 0.5 * np.sin(2 * ph) + 0.25 * np.sin(3 * ph)) * env(n, 0.03, 0.2) * (0.6 + 0.4 * np.sin(np.pi * u))
    tr.add(y, at, g)

def squeak(tr, at, g=0.15):
    n = int(0.09 * SR); tt = np.arange(n) / SR
    tr.add(np.sin(2 * np.pi * (2600 + 1800 * tt / 0.09) * tt) * env(n, 0.003, 0.03), at, g)

def murmur(tr, a, b, g=0.05):
    """crowd murmur / laughter bed: band noise with syllable-rate wobble"""
    n = int((b - a) * SR); tt = np.arange(n) / SR
    y = lp(bandnoise(n, 250, 1800), 1600) * (0.6 + 0.4 * np.sin(2 * np.pi * 4.3 * tt) * np.sin(2 * np.pi * 0.7 * tt)) * fades(n, 0.25, 0.4)
    tr.add(y, a, g)

def shaker(tr, at, n_hits=6, g=0.12, gap=0.13):
    for i in range(n_hits):
        n = int(0.07 * SR); tr.add(bandnoise(n, 4000, 11000) * env(n, 0.002, 0.025), at + i * gap, g)
