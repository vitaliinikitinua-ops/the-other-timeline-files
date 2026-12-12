import sys, os, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, '..', 'engine'))
from sfx import Track, music_bed, mix_and_master, SR, bandnoise, env, fades, lp
import shots as S

END = S.END
# mysterious Byzantine court bed: D phrygian-dominant, 96 bpm, with bells
bass = [38, 38, 39, 39, 38, 38, 36, 37]
mel = [74, None, 75, 78, None, 77, 75, None, 74, None, 72, 74, None, None, 75, None,
       74, None, 78, 81, None, 79, 78, None, 75, 74, None, 72, 74, None, None, None]
mus = music_bed(END, 96, bass, mel, (62, 66, 69), key_vol=(0.5, 0.2, 0.035), bell=True)
t = np.arange(mus.N) / SR
me = np.ones(mus.N)
def dip(a, b, lvl=0.0, r=0.08):
    k = np.clip(np.minimum((t - a) / r, (b - t) / r), 0, 1); me[:] = np.minimum(me, 1 - (1 - lvl) * k)
dip(S.T_WAIT - 0.1, 40.6, 0.1)
dip(S.T_ROAR - 0.1, S.T_ROAR + 1.0, 0.3)
dip(S.T_GUESS - 0.1, S.T_GUESS + 0.8, 0.3)

x = Track(END)
def roar(at, g=0.5, d=1.3):
    n = int(d * SR); tt = np.arange(n) / SR
    y = bandnoise(n, 70, 900) * (0.6 + 0.4 * np.sin(2 * np.pi * 28 * tt)) + 0.5 * np.sign(np.sin(2 * np.pi * (85 - 25 * tt / d) * tt))
    x.add(lp(y, 1200) * env(n, 0.08, 0.6), at, g)
def creak(a, b, g=0.12, f0=180):
    n = int((b - a) * SR); tt = np.arange(n) / SR
    y = np.sin(2 * np.pi * (f0 + 40 * np.sin(tt * 3)) * tt) * (0.5 + 0.5 * np.sign(np.sin(2 * np.pi * 9 * tt)))
    x.add((y * 0.6 + bandnoise(n, 300, 1500) * 0.4) * fades(n, 0.3, 0.3), a, g)
def clank(at, g=0.2):
    n = int(0.3 * SR); x.add(bandnoise(n, 1500, 5000) * env(n, 0.002, 0.08), at, g); x.thump(at, g, 140)

x.ambience(0, END, 120, 900, 0.015)
x.ambience(0, 4.75, 250, 1800, 0.03); x.ambience(12.5, 42.4, 250, 1800, 0.025); x.ambience(49.5, 54.15, 250, 1800, 0.025); x.ambience(57.3, END, 250, 1800, 0.025)
x.ambience(4.75, 12.5, 300, 2500, 0.05)          # city
x.birds(4.75, 10.3, 0.05)
for b, d in S.WHIPS: x.whoosh(b, 0.34, 0.36)
for k in (0.2, 0.58, 0.94): x.thump(k, 0.3, 110)
x.chime(2.8, (86, 90, 93), 0.16, 0.06)
for k in np.arange(7.5, 10.3, 0.42): x.thump(k, 0.06, 150)   # footsteps
x.paper(S.T_MSG - 0.2, 0.4, 0.15)
for k in np.arange(12.6, 17.4, 0.45): x.thump(k, 0.05, 160)
x.chime(S.T_TREE, (91, 95, 98), 0.12, 0.05)
x.chime(S.T_LIONS1, (79, 83), 0.12, 0.1)
x.birds(S.T_BIRDS2 - 0.1, 29.6, 0.16, rate=3.0)
for k in np.arange(S.T_TAILS - 0.1, 26.7, 0.33): x.thump(k, 0.28, 90)   # tails thumping the floor
roar(S.T_ROAR - 0.15, 0.55, 1.6)
x.thump(S.T_PANIC + 0.3, 0.4, 70)
x.thump(30.4, 0.3, 100)
for k in (S.T_ONCE, S.T_TWICE, S.T_THREE): x.thump(k, 0.4, 100); x.pop(k + 0.05, 0.15, 500)
creak(31.2, 33.3, 0.14); clank(33.2)
x.whoosh(S.T_GONE, 0.4, 0.3)
x.chime(S.T_DIFF, (88, 92, 95, 100), 0.18, 0.05)
x.thump(S.T_WAIT, 0.6, 55)
x.thump(S.T_CHEAT, 0.5, 90)
x.ambience(42.4, 49.5, 200, 1200, 0.03)          # tavern murmur
for k in (S.T_BIRDS3, S.T_LIONS3, S.T_FLY): x.pop(k, 0.3, 900)
x.birds(49.5, 51.4, 0.12, rate=3.0); roar(49.6, 0.3, 1.5)
x.chime(S.T_CALM, (84, 88), 0.1, 0.1)
x.pop(S.T_FIGURE, 0.25, 600)
creak(54.6, END - 0.2, 0.16, 150)
for k in np.arange(54.9, 57.3, 0.8): clank(k, 0.12)
x.thump(S.T_WINE, 0.5)
mix_and_master(HERE, END, os.path.join(HERE, 'vo.wav'), mus.b, x.b, mus_db=-15, mus_env=me)
