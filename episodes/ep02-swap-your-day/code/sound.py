"""Music bed + SFX synthesized in numpy, keyed to the same timeline as scenes.py.
Writes build/music.wav, build/sfx.wav (44.1 kHz stereo). Mixing is done in final_mix.sh."""
import numpy as np, wave, os, math, random
SR = 44100
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "build"); os.makedirs(OUT, exist_ok=True)
END = 252.0
N = int(END * SR)
rng = np.random.default_rng(7)


def midi(m):
    return 440.0 * 2 ** ((m - 69) / 12)


def env_adsr(n, a=0.01, d=0.1, s=0.7, r=0.2):
    t = np.arange(n) / SR
    dur = n / SR
    e = np.where(t < a, t / max(a, 1e-4), np.where(t < a + d, 1 - (1 - s) * (t - a) / max(d, 1e-4), s))
    rel = np.clip((dur - t) / max(r, 1e-4), 0, 1)
    return e * rel


def add(buf, t0, sig, gain=1.0, pan=0.0):
    i = int(t0 * SR)
    if i >= len(buf) or i + len(sig) <= 0:
        return
    j = min(len(buf), i + len(sig))
    s = sig[: j - i] * gain
    buf[i:j, 0] += s * math.cos((pan + 1) * math.pi / 4)
    buf[i:j, 1] += s * math.sin((pan + 1) * math.pi / 4)


def lowpass(x, cutoff):
    a = math.exp(-2 * math.pi * cutoff / SR)
    y = np.empty_like(x); acc = 0.0
    # vectorised one-pole via lfilter-like loop in chunks
    for k in range(len(x)):
        acc = (1 - a) * x[k] + a * acc
        y[k] = acc
    return y


def pad(freqs, dur, vol=0.12):
    n = int(dur * SR); t = np.arange(n) / SR
    sig = np.zeros(n)
    for f in freqs:
        for det in (-0.12, 0.0, 0.13):
            ff = f * 2 ** (det / 12)
            vib = 1 + 0.003 * np.sin(2 * np.pi * 4.5 * t)
            sig += np.sin(2 * np.pi * ff * vib * t) + 0.35 * np.sin(4 * np.pi * ff * t) + 0.12 * np.sin(6 * np.pi * ff * t)
    sig /= (len(freqs) * 3)
    return sig * env_adsr(n, min(1.2, dur / 3), 0.5, 0.85, min(1.2, dur / 3)) * vol


def pluck(f, dur=0.6, vol=0.2, bright=0.5):
    n = int(dur * SR); p = max(2, int(SR / f))
    buf = rng.uniform(-1, 1, p)
    out = np.zeros(n)
    for k in range(n):
        out[k] = buf[k % p]
        buf[k % p] = 0.5 * (buf[k % p] + buf[(k + 1) % p]) * (0.993 + 0.006 * bright)
    return out * vol * env_adsr(n, 0.002, 0.05, 1, 0.1)


def keys(f, dur=1.6, vol=0.2):
    n = int(dur * SR); t = np.arange(n) / SR
    e = np.exp(-t * 2.8)
    sig = np.sin(2 * np.pi * f * t) + 0.4 * np.sin(4 * np.pi * f * t) * np.exp(-t * 5) + 0.15 * np.sin(6 * np.pi * f * t) * np.exp(-t * 8)
    return sig * e * vol * env_adsr(n, 0.004, 0.1, 1, 0.2)


def kick(vol=0.5):
    n = int(0.35 * SR); t = np.arange(n) / SR
    f = 50 + 90 * np.exp(-t * 25)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 9) * vol


def hat(vol=0.08):
    n = int(0.06 * SR)
    return rng.uniform(-1, 1, n) * np.exp(-np.arange(n) / SR * 70) * vol


def noise(dur):
    return rng.uniform(-1, 1, int(dur * SR))


# chord helpers (MIDI roots)
CH = {"Am": [57, 60, 64], "F": [53, 57, 60], "C": [48, 55, 60, 64], "G": [55, 59, 62], "Em": [52, 55, 59],
      "Dm": [50, 57, 62], "Fmaj7": [53, 57, 60, 64], "Cadd9": [48, 55, 62, 64]}


def music():
    m = np.zeros((N, 2))
    def prog(t0, t1, chords, bar, vol=0.12, arp=None, arp_vol=0.08, arp_div=4, inst="pluck", oct_=12, beat=None):
        t = t0; k = 0
        while t < t1 - 0.05:
            name = chords[k % len(chords)]
            dur = min(bar, t1 - t)
            add(m, t, pad([midi(x) for x in CH[name]], dur + 0.4, vol), 1.0, 0)
            if arp:
                notes = CH[name] + [CH[name][0] + 12]
                for j in range(arp_div):
                    tt = t + j * bar / arp_div
                    if tt >= t1: break
                    f = midi(notes[j % len(notes)] + oct_)
                    sig = pluck(f, 0.5, arp_vol) if inst == "pluck" else keys(f, 1.4, arp_vol)
                    add(m, tt, sig, 1.0, (-0.4, 0.4)[j % 2])
            if beat:
                for j in range(4):
                    tt = t + j * bar / 4
                    if tt >= t1: break
                    if beat in ("kick", "both"): add(m, tt, kick(0.22), 1.0)
                    if beat == "both": add(m, tt + bar / 8, hat(0.05), 1.0, 0.3)
            t += bar; k += 1
    # cold open — curious, mysterious
    prog(0.0, 12.3, ["Am", "F", "C", "G"], 3.2, 0.10, arp=True, arp_vol=0.05)
    prog(12.3, 43.3, ["Am", "F", "Dm", "Em"], 3.9, 0.11, arp=True, arp_vol=0.06, arp_div=6)
    # Marta — playful bakery
    prog(44.6, 88.6, ["C", "Am", "F", "G"], 2.4, 0.08, arp=True, arp_vol=0.09, arp_div=8, oct_=12)
    # Skye — pop
    prog(90.0, 101.6, ["F", "C", "G", "Am"], 2.2, 0.09, arp=True, arp_vol=0.07, arp_div=8, beat="kick")
    prog(101.6, 114.6, ["F", "C", "G", "Am"], 2.2, 0.11, arp=True, arp_vol=0.08, arp_div=8, beat="both")
    prog(114.6, 129.6, ["Am", "F"], 3.8, 0.08)
    # Walter — sparse keys
    prog(131.1, 158.1, ["Am", "Em", "F", "C"], 4.0, 0.05, arp=True, arp_vol=0.12, arp_div=3, inst="keys", oct_=12)
    prog(158.1, 176.0, ["C", "G", "Am", "F"], 3.4, 0.07, arp=True, arp_vol=0.12, arp_div=4, inst="keys", oct_=12)
    # twist — near silence
    add(m, 176.3, pad([midi(45), midi(52)], 11.5, 0.06))
    # warm build
    prog(187.9, 214.3, ["F", "C", "G", "Am"], 3.0, 0.09, arp=True, arp_vol=0.07, arp_div=6)
    prog(214.3, 242.3, ["Fmaj7", "C", "G", "Cadd9"], 3.5, 0.12, arp=True, arp_vol=0.08, arp_div=6, inst="keys")
    prog(242.3, END, ["F", "C"], 4.8, 0.10, arp=True, arp_vol=0.06, arp_div=4, inst="keys")
    # master fade-out
    fo = np.clip((END - np.arange(N) / SR) / 3.0, 0, 1)
    m *= fo[:, None]
    return m


# ------------------------------------------------------------------ SFX
def pop_sfx(vol=0.35, f=600):
    n = int(0.12 * SR); t = np.arange(n) / SR
    ff = f * (1 + 2 * np.exp(-t * 60))
    return np.sin(2 * np.pi * np.cumsum(ff) / SR) * np.exp(-t * 30) * vol


def thump(vol=0.5):
    n = int(0.25 * SR); t = np.arange(n) / SR
    body = np.sin(2 * np.pi * np.cumsum(90 + 120 * np.exp(-t * 30)) / SR) * np.exp(-t * 14)
    clk = rng.uniform(-1, 1, n) * np.exp(-t * 120) * 0.4
    return (body + clk) * vol


def whoosh(dur=0.9, vol=0.35, up=True):
    x = noise(dur); n = len(x); t = np.arange(n) / SR
    env = np.sin(np.pi * np.clip(t / dur, 0, 1)) ** 2
    # crude sweep: mix of lowpassed versions via moving average lengths
    out = np.zeros(n)
    for k, w in enumerate((40, 20, 10, 5)):
        sm = np.convolve(x, np.ones(w) / w, mode="same")
        seg = np.clip((t / dur * 4 - k) if up else ((1 - t / dur) * 4 - k), 0, 1)
        out += sm * seg * (1.0 / (k + 1))
    return out * env * vol * 2


def shimmer(vol=0.18):
    out = np.zeros(int(1.4 * SR))
    for k, m_ in enumerate((84, 88, 91, 96)):
        s = keys(midi(m_), 1.2, 1.0)
        i = int(k * 0.06 * SR); out[i:i + len(s)] += s[: len(out) - i]
    return out * vol


def ding(vol=0.25, m_=88):
    return keys(midi(m_), 1.2, vol) + keys(midi(m_ + 7), 1.2, vol * 0.5)


def boom(vol=0.6):
    n = int(1.6 * SR); t = np.arange(n) / SR
    s = np.sin(2 * np.pi * np.cumsum(40 + 40 * np.exp(-t * 6)) / SR) * np.exp(-t * 2.5)
    return s * vol


def beep(vol=0.18, f=2000, dur=0.09):
    n = int(dur * SR); t = np.arange(n) / SR
    return np.sign(np.sin(2 * np.pi * f * t)) * 0.5 * vol * env_adsr(n, 0.003, 0.01, 1, 0.01)


def alarm(buf, t0, t1, vol=0.16):
    t = t0
    while t < t1:
        for k in range(3):
            add(buf, t + k * 0.12, beep(vol))
        t += 0.6


def tick(vol=0.25, f=2500):
    n = int(0.03 * SR)
    return rng.uniform(-1, 1, n) * np.exp(-np.arange(n) / SR * 200) * vol + np.sin(2 * np.pi * f * np.arange(n) / SR) * np.exp(-np.arange(n) / SR * 150) * vol


def creak(vol=0.25):
    n = int(0.5 * SR); t = np.arange(n) / SR
    f = 180 + 60 * np.sin(t * 9)
    return np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * (0.5 + 0.5 * np.sin(2 * np.pi * 37 * t)) * np.sin(np.pi * t / 0.5) * vol * 0.3


def ring(vol=0.18, dur=1.4):
    n = int(dur * SR); t = np.arange(n) / SR
    s = (np.sin(2 * np.pi * 440 * t) + np.sin(2 * np.pi * 480 * t)) * 0.5
    gate = (np.sin(2 * np.pi * 20 * t) > 0).astype(float)
    return s * gate * vol * env_adsr(n, 0.01, 0.1, 1, 0.05)


def trombone(vol=0.25):
    out = np.array([])
    for k, (m_, d) in enumerate(((58, 0.32), (57, 0.32), (56, 0.32), (55, 0.9))):
        n = int(d * SR); t = np.arange(n) / SR
        f = midi(m_) * (1 - (0.03 * t if k == 3 else 0)) * (1 + 0.01 * np.sin(2 * np.pi * 6 * t))
        ph = np.cumsum(f) / SR
        s = sum(np.sin(2 * np.pi * h * ph) / h for h in range(1, 8))
        out = np.concatenate([out, s * env_adsr(n, 0.03, 0.05, 0.8, 0.08)])
    return out * vol * 0.5


def knock(vol=0.4):
    n = int(0.12 * SR); t = np.arange(n) / SR
    return (np.sin(2 * np.pi * 180 * t) + 0.5 * rng.uniform(-1, 1, n) * np.exp(-t * 80)) * np.exp(-t * 35) * vol


def shutter(vol=0.35):
    n = int(0.15 * SR); t = np.arange(n) / SR
    s = rng.uniform(-1, 1, n) * (np.exp(-t * 60) + 0.6 * np.exp(-np.abs(t - 0.07) * 120))
    return s * vol


def cheer(dur, vol=0.18):
    x = noise(dur); n = len(x); t = np.arange(n) / SR
    sm = np.convolve(x, np.ones(12) / 12, mode="same")
    mod = 0.7 + 0.3 * np.sin(2 * np.pi * 1.7 * t) * np.sin(2 * np.pi * 0.4 * t)
    return sm * mod * env_adsr(n, 0.4, 0.2, 1, 0.8) * vol * 3


def scribble(dur, vol=0.07):
    x = noise(dur); n = len(x); t = np.arange(n) / SR
    strokes = (np.sin(2 * np.pi * 5.5 * t + np.sin(2 * np.pi * 1.3 * t)) > -0.2).astype(float)
    hp = x - np.convolve(x, np.ones(8) / 8, mode="same")
    return hp * strokes * vol * 3


def poof(vol=0.3):
    x = noise(0.6); t = np.arange(len(x)) / SR
    return np.convolve(x, np.ones(30) / 30, mode="same") * np.exp(-t * 6) * vol * 4


def sfx():
    s = np.zeros((N, 2))
    big = [1.1, 5.8, 7.0, 8.3, 9.2, 10.2, 11.1, 12.3, 21.5, 38.3, 42.0, 50.2, 52.6, 53.6, 55.9, 63.0, 91.7, 95.3, 102.6, 106.4,
           109.4, 116.7, 128.6, 157.1, 158.8, 180.4, 188.9, 191.4, 196.8, 199.0, 213.0, 219.5, 240.9]
    for k, t in enumerate(big):
        add(s, t, thump(0.42), 1.0, (-0.2, 0.2)[k % 2])
    small = [17.1, 18.4, 19.8, 24.3, 25.4, 26.2, 27.1, 28.5, 29.6, 30.0, 31.7, 34.1, 41.1, 47.2, 48.2, 61.2, 66.1, 74.4, 94.0, 98.0, 99.8,
             103.9, 105.2, 112.9, 132.7, 133.5, 146.0, 160.6, 161.9, 163.3, 168.5, 181.4, 183.0, 200.4, 207.1, 207.9, 208.7, 212.9,
             229.2, 237.0, 237.3, 237.6, 237.9, 239.4, 242.4, 243.0, 243.4]
    for k, t in enumerate(small):
        add(s, t, pop_sfx(0.22, 700 + (k % 4) * 120), 1.0, (-0.3, 0.3)[k % 2])
    for t in (3.5, 30.3, 36.6, 71.3, 86.4, 108.8, 114.8, 186.0, 194.4, 211.9, 57.8, 58.0, 58.3, 58.5, 58.7, 59.0, 59.2):
        add(s, t, pop_sfx(0.18, 1100), 1.0, 0.1)
    for t in (14.8, 32.6, 76.45, 118.25, 169.45):
        add(s, t - 0.25, whoosh(1.1, 0.4), 1.0)
        add(s, t + 0.35, shimmer(0.16), 1.0)
    for t in (43.3, 88.9, 129.9, 176.3):
        add(s, t, boom(0.5)); add(s, t + 0.1, shimmer(0.12))
    for t in (46.4, 97.2, 131.8):
        add(s, t, ding(0.22))
    for t in (80.4, 119.6, 170.8, 228.0, 197.6, 203.8):
        add(s, t, ding(0.16, 93))
    alarm(s, 5.9, 6.9); alarm(s, 50.0, 52.3); alarm(s, 52.6, 53.4, 0.2); alarm(s, 13.6, 14.6, 0.1); alarm(s, 177.3, 178.4, 0.12)
    alarm(s, 31.6, 32.5, 0.1)
    add(s, 54.9, poof(0.35))
    add(s, 62.6, trombone(0.3))
    add(s, 66.1, ding(0.12, 76))
    for t in (69.9, 70.6):
        add(s, t, knock(0.45))
    add(s, 101.6, cheer(2.3, 0.14)); add(s, 106.3, cheer(8.3, 0.16))
    for t in (104.4, 105.6):
        add(s, t, shutter(0.4))
    for k in range(12):
        add(s, 95.3 + k * 0.18, pop_sfx(0.08, 1400 + k * 40), 1.0, (-0.5, 0.5)[k % 2])
    add(s, 102.6, shimmer(0.14)); add(s, 168.4, shimmer(0.14))
    # Walter: clock ticks (loud in the tick beat), creaks, phone
    t = 134.4
    while t < 165.1:
        loud = 141.3 <= t < 149.0
        add(s, t, tick(0.32 if loud else 0.08, 2500 if int(t) % 2 else 2000), 1.0, 0.3)
        t += 1.0
    for t in (135.5, 136.5):
        add(s, t, creak(0.5))
    for t in (138.85, 139.75, 140.95, 202.25):
        add(s, t, whoosh(0.25, 0.25))
    add(s, 155.0, ring(0.16, 1.2)); add(s, 156.4, ring(0.16, 0.6))
    add(s, 157.1, pop_sfx(0.2, 900))
    for (a, b) in ((81.8, 85.8), (121.1, 125.4), (171.7, 176.2), (231.2, 234.8)):
        add(s, a, scribble(b - a, 0.06))
    for t in (214.4, 214.9, 215.4):
        add(s, t, pop_sfx(0.15, 500))
    return s


def write_wav(path, x):
    x = np.clip(x, -1, 1)
    with wave.open(path, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((x * 32767).astype(np.int16).tobytes())


if __name__ == "__main__":
    write_wav(os.path.join(OUT, "music.wav"), music() * 0.9)
    write_wav(os.path.join(OUT, "sfx.wav"), sfx())
    print("ok")
