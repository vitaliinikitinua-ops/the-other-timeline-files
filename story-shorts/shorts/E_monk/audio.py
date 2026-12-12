import sys, os, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, '..', 'engine'))
from sfx import Track, music_bed, mix_and_master, SR, bandnoise, env, fades, lp
import shots as S

END = S.END
# sneaky night-monastery bed: A dorian, 100 bpm, plucky and mischievous
bass = [45, 45, 43, 43, 41, 41, 43, 44]
mel = [76, None, 79, 81, None, 79, 76, None, 74, None, 76, 72, None, None, 74, None,
       76, None, 81, 83, None, 81, 79, None, 76, 74, None, 76, 74, None, None, None]
mus = music_bed(END, 100, bass, mel, (57, 60, 64), key_vol=(0.5, 0.2, 0.035), bell=True, seed=5)
t = np.arange(mus.N) / SR
me = np.ones(mus.N)
def dip(a, b, lvl=0.0, r=0.08):
    k = np.clip(np.minimum((t - a) / r, (b - t) / r), 0, 1); me[:] = np.minimum(me, 1 - (1 - lvl) * k)
dip(S.T_WAIT - 0.1, S.T_TROUBLE + 0.8, 0.1)
dip(S.T_ODO7 - 0.1, END, 0.35)

x = Track(END)
def drip(at, g=0.12):
    n = int(0.12 * SR); tt = np.arange(n) / SR
    x.add(np.sin(2 * np.pi * (900 + 1400 * tt / 0.12) * tt) * env(n, 0.002, 0.04), at, g)
def splash(at, d=1.2, g=0.3):
    n = int(d * SR); x.add(lp(bandnoise(n, 200, 6000), 5000) * env(n, 0.01, d * 0.5), at, g)
def thunder(at, g=0.5):
    n = int(2.5 * SR); x.add(lp(bandnoise(n, 30, 400), 300) * env(n, 0.05, 1.2), at, g)
def snap(at, g=0.4):
    n = int(0.15 * SR); x.add(bandnoise(n, 1500, 7000) * env(n, 0.001, 0.03), at, g); x.thump(at, 0.2, 200)

x.ambience(0, END, 120, 900, 0.015)                 # night air
x.ambience(0, 4.6, 300, 6000, 0.035)                # hook: water in the room
splash(0.25, 1.4, 0.25)
x.snore(10.4, 13.2, 0.09)
x.bell(S.T_BELL1 - 0.2, 0.3, 196, 2, 1.0)
for b, d in S.WHIPS: x.whoosh(b, 0.32, 0.34)
x.thump(S.T_FURIOUS, 0.45, 90)
x.pop(S.T_POTS, 0.2, 500); x.thump(S.T_EASTER, 0.35, 100)
x.chime(S.T_BUILDS, (84, 88, 91), 0.16, 0.06)
for k in np.arange(S.T_DRIPS, 24.6, 0.55): drip(k, 0.13)
x.thump(S.T_DROPS, 0.45, 80)
x.add(lp(bandnoise(int(0.5 * SR), 300, 2000), 1500) * env(int(0.5 * SR), 0.02, 0.25), S.T_PULLS, 0.15)   # rope
x.bell(S.T_BELL2 - 0.05, 0.18, 880, 3, 0.25)
x.bell(S.T_BELL3 - 0.05, 0.2, 880, 4, 0.22)
for k in np.arange(30.6, 31.8, 0.18): x.thump(k, 0.06, 160)   # Odo running
x.chime(S.T_FIRST2, (86, 90, 93), 0.14, 0.05)
x.pop(S.T_BELIEVE, 0.2, 400)
x.pop(S.T_BIGGER, 0.18, 700)
# rain from the third night
x.ambience(S.T_THIRD, 49.0, 1500, 9000, 0.07)
x.ambience(58.4, 61.7, 1500, 9000, 0.06)
thunder(38.0, 0.5); thunder(48.9, 0.3); thunder(58.5, 0.3)
for k in np.arange(S.T_FILLS, 41.6, 0.25): drip(k, 0.1)
x.bell(S.T_BELL4 - 0.05, 0.2, 880, 4, 0.22)
snap(S.T_SNAPS)
x.thump(S.T_TIPS, 0.4, 90); splash(S.T_TIPS + 0.1, 1.4, 0.35)
x.ambience(S.T_WATER, 49.0, 200, 3000, 0.06)        # water running down the stairs
splash(S.T_ROOM, 1.0, 0.25)
x.thump(S.T_WAIT, 0.6, 55)
splash(S.T_SOAK - 0.1, 0.8, 0.25)
x.bell(S.T_BELL5 - 0.05, 0.15, 880, 3, 0.25)
x.thump(S.T_OVER, 0.4, 80)
for k in np.arange(S.T_RAN, 57.2, 0.16): x.thump(k, 0.07, 150)
x.bell(S.T_RANG, 0.45, 110, 3, 0.9)                 # big bell
x.ambience(59.0, 61.7, 200, 1200, 0.03)             # monks waking murmur
x.ambience(61.7, 64.0, 150, 700, 0.03)              # chant drone
x.snore(64.0, END - 0.1, 0.1)
mix_and_master(HERE, END, os.path.join(HERE, 'vo.wav'), mus.b, x.b, mus_db=-15, mus_env=me)
