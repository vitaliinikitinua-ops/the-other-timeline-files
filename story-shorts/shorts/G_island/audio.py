import sys, os, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, '..', 'engine'))
from sfx import Track, music_sections, mix_and_master, SR, bandnoise, env, fades, lp, murmur
import shots as S

END = S.END; T = S.T
rng = np.random.default_rng(11)
def W(word, n=1, d=0.0):
    try: return S.wt(word, n)
    except Exception: return d

SEC = [
    (0.0, dict(bpm=108, bass=[50, 50, 46, 46, 48, 48, 45, 45], mel=[74, None, 77, None, 81, None, 79, 77, 76, None, 74, None, 73, None, None, None], pad=(62, 65, 69), key_vol=(0.55, 0.2, 0.035), seed=11)),
    (T[5], dict(bpm=92, bass=[40, 40, 41, 41, 40, 40, 38, 38], mel=[76, None, None, 77, None, 76, None, None, 74, None, 72, None, 71, None, None, None], pad=(52, 55, 59), key_vol=(0.5, 0.16, 0.04), seed=12)),
    (T[18], dict(bpm=116, bass=[46, 46, 53, 53, 46, 46, 51, 53], mel=[70, None, 70, 74, None, 77, None, 74, 75, None, 74, 72, None, 70, None, None], pad=(58, 62, 65), key_vol=(0.55, 0.2, 0.03), bell=True, seed=13)),
    (T[38], dict(bpm=120, bass=[41, 41, 45, 45, 46, 46, 48, 48], mel=[81, None, 84, 81, None, 77, None, 79, 81, None, 77, None, 76, 77, None, None], pad=(65, 69, 72), key_vol=(0.5, 0.2, 0.03), bell=True, seed=14)),
    (T[47], dict(bpm=86, bass=[45, 45, 41, 41, 43, 43, 40, 40], mel=[72, None, None, 71, None, 69, None, None, 67, None, None, 64, None, None, None, None], pad=(57, 60, 64), key_vol=(0.45, 0.16, 0.045), seed=15)),
    (T[60], dict(bpm=96, bass=[36, 36, 39, 39, 41, 41, 43, 43], mel=[72, None, None, 75, None, None, 79, None, 77, None, 75, None, 74, None, None, None], pad=(48, 51, 55), key_vol=(0.5, 0.17, 0.04), bell=True, seed=16)),
]
mus = music_sections(END, SEC)
t = np.arange(mus.N) / SR
me = np.ones(mus.N)
def dip(a, b, lvl=0.0, r=0.1):
    k = np.clip(np.minimum((t - a) / r, (b - t) / r), 0, 1); me[:] = np.minimum(me, 1 - (1 - lvl) * k)
dip(T[56] + 0.4, T[58] + 0.5, 0.4)             # the island is gone
dip(T[59] - 0.1, T[60] + 0.2, 0.1)             # Wait.
dip(T[79] - 0.2, END, 0.45)

x = Track(END)
def rumble(at, d=2.5, g=0.4): n = int(d * SR); x.add(lp(bandnoise(n, 25, 260), 180) * env(n, 0.15, d * 0.45), at, g)
def boom(at, g=0.45): x.thump(at, g, 55); n = int(1.4 * SR); x.add(lp(bandnoise(n, 60, 2500), 900) * env(n, 0.004, 0.35), at, g * 0.8)
def hiss(at, d=1.5, g=0.12): n = int(d * SR); x.add(bandnoise(n, 3000, 10000) * fades(n, 0.2, 0.5), at, g)
def splash(at, d=1.0, g=0.2): n = int(d * SR); x.add(lp(bandnoise(n, 200, 6000), 4000) * env(n, 0.01, d * 0.5), at, g)
def gurgle(at, d=1.5, g=0.12, rate=9):
    k = at
    while k < at + d:
        n = int(0.06 * SR); tt = np.arange(n) / SR; f = 300 + rng.random() * 700
        x.add(np.sin(2 * np.pi * (f + 1500 * tt / 0.06) * tt) * env(n, 0.003, 0.02), k, g * (0.6 + 0.4 * rng.random())); k += rng.exponential(1 / rate)
def flutter(at, d=1.0, g=0.12):
    n = int(d * SR); tt = np.arange(n) / SR
    x.add(bandnoise(n, 600, 5000) * (0.5 + 0.5 * np.abs(np.sin(2 * np.pi * 7 * tt))) * fades(n, 0.1, 0.3), at, g)
def under(a, b, g=0.05): n = int((b - a) * SR); x.add(lp(bandnoise(n, 40, 500), 300) * fades(n, 0.4, 0.6), a, g)
def sea(a, b, g=0.03): x.ambience(a, b, 120, 1600, g)

for b, d in S.WHIPS: x.whoosh(b, 0.32, 0.3)
# --- ambiences by location ---
sea(0, T[4]); under(T[4], T[5]); sea(T[5], T[23]); sea(T[24], T[25]); sea(T[29], T[31]); sea(T[32], T[40]); sea(T[41], T[58])
sea(T[59], T[60]); under(T[60], T[64]); sea(T[64], T[68]); under(T[68], T[69] - 0.1); sea(T[69], T[70]); under(T[70], T[75]); sea(T[75], END)
x.birds(T[5], T[8], 0.05); x.birds(T[19], T[23], 0.05); x.birds(T[38], T[47], 0.06)
# cold open
rumble(0.2, 3.0, 0.3)
flutter(T[1] + 0.1, 1.0, 0.14); x.whoosh(T[1] + 1.2, 0.5, 0.25); x.paper(T[1] + 2.4, 0.6, 0.18)
rumble(T[2], 3.0, 0.55); splash(T[2] + 0.8, 1.6, 0.3); gurgle(T[2] + 1.0, 1.6, 0.14)
x.chime(W('five', 1, T[3] + 3), (84, 88, 91), 0.15)
gurgle(T[4] + 0.5, 3.0, 0.08, 5)
# chapter 1
x.thump(T[7] + 0.4, 0.15, 120); x.thump(T[7] + 1.6, 0.12, 110)
gurgle(T[8], 5.0, 0.12, 10); x.pop(W('Dead', 1, T[8] + 1.5), 0.15, 500); x.pop(W('rotten', 1, T[8] + 3.5), 0.15, 350)
x.pop(T[9] + 0.3, 0.2, 800)
x.whoosh(T[10] + 1.2, 1.2, 0.3, 200, 2000); hiss(T[10] + 1.4, 2.4, 0.1)
rumble(T[11], 3.0, 0.4); splash(T[11] + 1.6, 1.2, 0.2)
for k in (0.4, 1.6, 2.9, 4.0): boom(T[12] + k, 0.4)
for k in np.arange(T[12] + 3.0, T[13], 0.3): x.thump(k + rng.random() * 0.2, 0.05, 200)   # stones raining
x.pop(W('Naples', 1, T[13] + 2.5), 0.15, 600); x.pop(W('Malta', 1, T[13] + 3.0), 0.15, 750)
rumble(T[14], 3.0, 0.3); x.chime(W('twenty', 1, T[14] + 3) + 0.2, (79, 84, 88), 0.12)
for k, ww in enumerate(('new', 'Hot', 'nobody')): x.pop(W(ww, 1, T[15] + k), 0.16, 600 + 200 * k)
x.thump(T[16] + 1.0, 0.3, 80); x.chime(T[17] + 2.2, (72, 76, 79), 0.12)
# chapter 2: flags
x.bell(T[18] + 0.1, 0.25, 262, 2, 0.4)
for k in np.arange(T[19] + 1.2, T[20], 1.05): splash(k, 0.5, 0.1)          # oars
hiss(T[20] + 1.4, 1.8, 0.1); x.thump(T[20] + 0.4, 0.15, 120)
x.thump(W('plants', 1, T[21] + 0.5), 0.35, 90); flutter(W('plants', 1, T[21] + 0.5) + 0.2, 1.6, 0.14); x.chime(W('Graham', 1, T[21] + 3), (79, 83, 86), 0.15)
x.pop(T[22] + 0.2, 0.18, 900)
x.paper(T[23] + 0.3, 0.7, 0.2); murmur(x, T[23] + 0.4, T[24], 0.05)
x.thump(T[26] + 2.0, 0.4, 60)
x.thump(T[27] + 0.1, 0.5, 70); rumble(T[27], 1.0, 0.15)
for k, ww in enumerate(('protest', 'polite', 'Nobody')): x.paper(W(ww, 1, T[28] + 2 * k), 0.5, 0.16)
x.whoosh(T[29] + 1.0, 0.5, 0.25); flutter(T[29] + 2.6, 1.6, 0.14); x.thump(T[29] + 2.6, 0.3, 90)
x.chime(W('Ferdinandea', 1, T[30] + 2), (76, 79, 84, 88), 0.16, 0.08)
x.pop(T[31] + 1.0, 0.15, 700)
x.bell(T[32] + 0.2, 0.2, 330, 2, 0.35)
x.knock(T[33] + 2.6, 0.25, 3, 0.2)
flutter(T[34] + 0.4, 1.4, 0.14); x.chime(W('Julia', 1, T[34] + 2.5), (81, 84, 88), 0.16)
for k, ww in enumerate(('names', 'flags', 'owners')): x.pop(W(ww, 1, T[35] + 2 + k), 0.2, 600 + 200 * k)
x.pop(T[36] + 1.0, 0.18, 500)
for k in range(3): x.pop(T[37] + 0.4 + k * 0.8, 0.16, 700 + 150 * k)
# chapter 3: famous
x.chime(T[38] + 0.2, (84, 88, 91, 96), 0.18, 0.07)
murmur(x, W('picnic', 1, T[39] + 6) - 1.5, T[40], 0.06)
for k, ww in enumerate(('London', 'Paris', 'Naples')): x.paper(W(ww, 1, T[40] + k) - 0.1, 0.5, 0.16)
x.whoosh(T[41] + 2.0, 0.6, 0.2)
for i in (42, 43, 44): x.pop(T[i] + 0.4, 0.18, 700)
x.thump(T[45] + 0.3, 0.4, 70); rumble(T[46], 2.5, 0.35)
# chapter 4: sandcastle
rumble(T[47], 2.0, 0.15)
x.add(lp(bandnoise(int(1.2 * SR), 800, 6000), 3000) * fades(int(1.2 * SR), 0.1, 0.5), W('sandcastle', 1, T[48] + 4), 0.12)   # sand trickle
for k in np.arange(T[49], T[57], 2.3): splash(k + rng.random() * 0.4, 1.4, 0.13)                                       # waves eating the island
x.add(lp(bandnoise(int(1.0 * SR), 200, 1200), 800) * fades(int(1.0 * SR), 0.2, 0.4), T[52] + 0.6, 0.12)                  # creak / lean
gurgle(T[55] + 0.5, 2.0, 0.1, 6)
splash(T[56] + 1.0, 2.0, 0.3); gurgle(T[56] + 1.4, 2.5, 0.12, 8)
x.thump(T[58] + 2.5, 0.2, 90)
# chapter 5: still down there
x.thump(T[59] + 0.05, 0.6, 55)
gurgle(T[60] + 0.3, 2.0, 0.08, 4)
x.chime(W('2006', 1, T[62] + 1) if W('2006', 1, 0) else T[62] + 1.0, (72, 79, 84), 0.12)
x.thump(T[63] + 0.3, 0.45, 45); x.thump(T[63] + 0.75, 0.35, 45)     # heartbeat: still alive
rumble(T[64] + 0.5, 3.5, 0.3)
x.pop(T[65] + 0.6, 0.12, 600); x.pop(T[65] + 1.4, 0.12, 700); x.pop(T[65] + 2.4, 0.16, 900)
rumble(T[66], 2.5, 0.45); rumble(T[67] + 0.5, 2.0, 0.3)
rumble(T[68] + 0.3, 3.0, 0.45)
x.pop(T[69] + 1.0, 0.15, 500)
gurgle(T[70] + 0.2, 3.0, 0.1, 6)
for k in range(4): x.knock(T[71] + 1.2 + k * 0.5, 0.15, 1)
x.chime(T[72] + 0.5, (76, 79, 84), 0.1)
x.glass(W('smashed', 1, T[73] + 2.5) - 0.1, 0.35, True); x.thump(W('smashed', 1, T[73] + 2.5) - 0.1, 0.4, 70)
x.pop(T[74] + 0.6, 0.15, 400)
for k, ww in enumerate(('flags', 'name')): x.pop(W(ww, 3 if ww == 'flags' else 1, T[76] + 1 + k), 0.12, 600 + 200 * k)
x.bell(T[77] + 0.4, 0.15, 196, 2, 1.0)
splash(T[78] + 0.6, 2.0, 0.2)
rumble(T[79] + 0.8, 3.5, 0.35); gurgle(T[79] + 1.2, 2.5, 0.1, 6)
mix_and_master(HERE, END, os.path.join(HERE, 'vo.wav'), mus.b, x.b, mus_db=-15, mus_env=me)
