import sys, os, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, '..', 'engine'))
from sfx import Track, music_bed, mix_and_master, SR, bandnoise, env, fades, lp
import shots as S

END = S.END; T = S.T
rng = np.random.default_rng(5)
def W(word, n=1, d=0.0):
    try: return S.wt(word, n)
    except Exception: return d
# marchy Bb major, 116 bpm
mus = music_bed(END, 116, [46, 46, 53, 53, 46, 46, 51, 53], [70, None, 70, 74, None, 77, None, 74, 75, None, 74, 72, None, 70, None, None], (58, 62, 65), key_vol=(0.55, 0.2, 0.03), bell=True, seed=23)
t = np.arange(mus.N) / SR; me = np.ones(mus.N)
def dip(a, b, lvl=0.0, r=0.08):
    k = np.clip(np.minimum((t - a) / r, (b - t) / r), 0, 1); me[:] = np.minimum(me, 1 - (1 - lvl) * k)
dip(T[10] - 0.1, T[11] + 0.2, 0.1)      # Wait.
dip(T[14] - 0.1, T[15] + 0.5, 0.45)     # the island is gone
dip(T[16] - 0.1, END, 0.4)              # punchline

x = Track(END)
def rumble(at, d=2.5, g=0.4): n = int(d * SR); x.add(lp(bandnoise(n, 25, 260), 180) * env(n, 0.15, d * 0.45), at, g)
def boom(at, g=0.45): x.thump(at, g, 55); n = int(1.4 * SR); x.add(lp(bandnoise(n, 60, 2500), 900) * env(n, 0.004, 0.35), at, g * 0.8)
def splash(at, d=1.0, g=0.2): n = int(d * SR); x.add(lp(bandnoise(n, 200, 6000), 4000) * env(n, 0.01, d * 0.5), at, g)
def gurgle(at, d=1.5, g=0.12, rate=9):
    k = at
    while k < at + d:
        n = int(0.06 * SR); tt = np.arange(n) / SR; f = 300 + rng.random() * 700
        x.add(np.sin(2 * np.pi * (f + 1500 * tt / 0.06) * tt) * env(n, 0.003, 0.02), k, g * (0.6 + 0.4 * rng.random())); k += rng.exponential(1 / rate)
def flutter(at, d=1.0, g=0.12):
    n = int(d * SR); tt = np.arange(n) / SR; x.add(bandnoise(n, 600, 5000) * (0.5 + 0.5 * np.abs(np.sin(2 * np.pi * 7 * tt))) * fades(n, 0.1, 0.3), at, g)
for b, d in S.WHIPS: x.whoosh(b, 0.3, 0.3)
x.ambience(0, T[15], 120, 1600, 0.03); x.ambience(T[16], END, 120, 1600, 0.03)
for k in (0.1, 1.2, 2.3): flutter(k, 0.9, 0.13); x.thump(k, 0.25, 90)
rumble(T[1] + 0.5, 3.0, 0.5); splash(T[1] + 1.2, 1.5, 0.25); gurgle(T[1] + 1.4, 1.2, 0.12)
x.chime(W('1831', 1, T[2] + 1) if W('1831', 1, 0) else T[2] + 1.0, (79, 83, 86), 0.12)
gurgle(T[3], 2.5, 0.14, 10)
x.whoosh(T[4] + 0.8, 1.2, 0.3, 200, 2000); n = int(2.0 * SR); x.add(bandnoise(n, 3000, 10000) * fades(n, 0.2, 0.5), T[4] + 1.0, 0.1)
for k in (0.2, 1.0, 1.9, 2.7): boom(T[5] + k, 0.4)
for k in np.arange(T[6] + 0.5, T[6] + 2.2, 0.9): splash(k, 0.5, 0.1)
x.thump(W('plant', 1, T[6] + 2.5), 0.3, 90); flutter(W('plant', 1, T[6] + 2.5) + 0.2, 1.2, 0.13); x.chime(W('Graham', 1, T[6] + 3), (79, 83, 86), 0.14); x.pop(W('Splendid', 1, T[6] + 4), 0.18, 900)
x.thump(T[7] + 0.2, 0.4, 70); x.bell(W('ship', 1, T[7] + 1.5), 0.18, 330, 1, 0.3); flutter(W('down', 1, T[7] + 2.5), 1.0, 0.14)
x.chime(W('Ferdinandea', 1, T[7] + 4), (76, 79, 84, 88), 0.15, 0.08)
flutter(W('flag', 1, T[8] + 2) - 0.2, 1.2, 0.14); x.chime(W('Julia', 1, T[8] + 3), (81, 84, 88), 0.15)
for ww in ('We', 'our', 'gave'): x.pop(W(ww, 1, T[9] + 1) - 0.1, 0.18, 750)
x.thump(T[10] + 0.05, 0.55, 55)
x.add(lp(bandnoise(int(1.2 * SR), 800, 6000), 3000) * fades(int(1.2 * SR), 0.1, 0.5), W('sandcastle', 1, T[11] + 3), 0.12)
for k in np.arange(T[12], T[14], 1.6): splash(k + rng.random() * 0.3, 1.3, 0.15)
gurgle(T[13] + 0.5, 1.5, 0.1, 6)
splash(T[14] + 0.3, 2.0, 0.3); gurgle(T[14] + 0.6, 2.0, 0.12, 8)
n = int((T[16] - T[15]) * SR); x.add(lp(bandnoise(n, 40, 500), 300) * fades(n, 0.4, 0.6), T[15], 0.05)
x.thump(W('alive', 1, T[15] + 4), 0.45, 45); x.thump(W('alive', 1, T[15] + 4) + 0.45, 0.35, 45)
rumble(T[16] + 0.3, 2.0, 0.25); flutter(T[16] + 1.6, 1.5, 0.14); x.chime(W('ready', 1, T[16] + 2.5), (70, 74, 77, 82), 0.16, 0.08)
mix_and_master(HERE, END, os.path.join(HERE, 'vo.wav'), mus.b, x.b, mus_db=-15, mus_env=me)
