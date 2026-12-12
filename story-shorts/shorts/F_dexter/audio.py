import sys, os, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, '..', 'engine'))
from sfx import Track, music_sections, mix_and_master, SR, bandnoise, env, fades, lp, meow, squeak, murmur, shaker
import shots as S

END = S.END; T = S.T
def w(word, n=1):
    try: return S.wt(word, n)
    except Exception: return None
def W(word, n=1, d=0.0):
    v = w(word, n); return (v if v is not None else d)

# one bed per chapter, so five minutes never loop the same tune
SEC = [
    (0.0, dict(bpm=112, bass=[48, 48, 43, 43, 45, 45, 43, 43], mel=[72, None, 76, 79, None, 76, 74, None, 72, None, 76, 77, None, 76, 74, None], pad=(60, 64, 67), key_vol=(0.5, 0.2, 0.03), seed=1)),
    (T[6], dict(bpm=96, bass=[50, 50, 48, 48, 46, 46, 45, 45], mel=[74, None, None, 77, 76, None, 74, None, 72, None, 74, None, None, None, 69, None], pad=(62, 65, 69), key_vol=(0.5, 0.17, 0.035), seed=2)),
    (T[22], dict(bpm=118, bass=[41, 41, 45, 45, 46, 46, 48, 48], mel=[77, None, 81, None, 84, 81, None, 77, 79, None, 82, None, 81, 79, 77, None], pad=(65, 69, 72), key_vol=(0.5, 0.2, 0.03), bell=True, seed=3)),
    (T[51], dict(bpm=104, bass=[46, 46, 53, 53, 51, 51, 53, 53], mel=[70, None, 74, 77, None, 82, None, 81, 79, None, 77, 74, None, 75, 74, None], pad=(58, 62, 65), key_vol=(0.55, 0.2, 0.035), seed=4)),
    (T[59], dict(bpm=84, bass=[45, 45, 41, 41, 43, 43, 40, 40], mel=[69, None, None, 72, None, 71, None, None, 69, None, 67, None, 64, None, None, None], pad=(57, 60, 64), key_vol=(0.45, 0.18, 0.04), bell=True, seed=5)),
    (T[72], dict(bpm=108, bass=[43, 43, 47, 47, 48, 48, 50, 50], mel=[79, None, 83, None, 86, None, 83, 81, 79, None, 76, None, 79, None, None, None], pad=(55, 59, 62), key_vol=(0.5, 0.2, 0.03), bell=True, seed=6)),
]
mus = music_sections(END, SEC)
t = np.arange(mus.N) / SR
me = np.ones(mus.N)
def dip(a, b, lvl=0.0, r=0.1):
    k = np.clip(np.minimum((t - a) / r, (b - t) / r), 0, 1); me[:] = np.minimum(me, 1 - (1 - lvl) * k)
dip(T[57] + 0.5, T[59] - 0.1, 0.35)            # "will anyone even care?"
dip(T[68] - 0.1, T[69] + 0.3, 0.1)             # Wait.
dip(T[80] - 0.2, END, 0.4)                     # punchline

x = Track(END)
def crate(at, g=0.35): x.thump(at, g, 110); x.knock(at + 0.02, g * 0.4, 2, 0.08)
def splash(at, d=1.0, g=0.2):
    n = int(d * SR); x.add(lp(bandnoise(n, 200, 6000), 4000) * env(n, 0.01, d * 0.5), at, g)

for b, d in S.WHIPS: x.whoosh(b, 0.32, 0.3)
# cold open
x.ambience(0, T[3], 150, 1200, 0.03); splash(0.2, 1.2, 0.18)
murmur(x, T[1], T[2] + 0.4, 0.09)
x.coins(W('money', 1, T[2] + 2), 14, 0.22); x.chime(T[3] + 0.6, (84, 88, 91), 0.15)
for k in range(3): x.pop(T[4] + 1.0 + k * 0.6, 0.15, 700 + 200 * k)
# chapter 1
x.ambience(T[6], T[9], 120, 900, 0.02)
x.thump(T[7] + 1.4, 0.25, 90); x.thump(T[7] + 3.0, 0.25, 90)
x.paper(T[8] + 0.6, 0.5, 0.15)
x.bell(T[9] + 1.2, 0.2, 523, 2, 0.35)
x.paper(T[10] + 2.8, 0.5, 0.15); x.paper(T[11] + 0.3, 0.6, 0.2)
x.pop(T[12] + 2.6, 0.18, 420)
x.thump(T[14] + 0.2, 0.3, 80)
for k in range(4): x.paper(T[15] + 0.4 + k * 0.55, 0.4, 0.15)
x.coins(T[15] + 2.4, 5, 0.12, 0.5)
murmur(x, T[16], T[17], 0.06); x.pop(T[16] + 2.4, 0.15, 900)
x.bell(T[17] + 0.2, 0.35, 196, 3, 0.6)
x.chime(T[19] + 1.4, (84, 88, 91, 96), 0.16); x.coins(T[19] + 1.8, 10, 0.2)
x.coins(T[20] + 0.3, 24, 0.28, 1.6); x.thump(T[20] + 0.2, 0.4, 70)
# chapter 2: harbor
x.birds(T[22], T[27], 0.06); x.ambience(T[22], T[32], 150, 1500, 0.025)
x.pop(W('ships', 1, T[23] + 2.4), 0.18, 600)
murmur(x, T[24], T[25] + 3.3, 0.05)
x.pop(T[27] + 0.3, 0.18, 800)
x.add(lp(bandnoise(int(1.2 * SR), 300, 3000), 1500) * env(int(1.2 * SR), 0.05, 0.6), T[28] + 3.0, 0.12)   # hot coals hiss
for k in range(6): crate(T[30] + 2.0 + k * 0.22, 0.2)
murmur(x, T[31], T[32] + 0.2, 0.12)
x.ambience(T[32], T[40], 100, 900, 0.04); splash(T[32] + 0.2, 1.5, 0.2)
x.birds(T[33], T[39], 0.07)
crate(T[34] + 1.4); murmur(x, T[34] + 1.5, T[36], 0.06)
x.add(lp(bandnoise(int(2.0 * SR), 80, 600), 400) * fades(int(2.0 * SR), 0.3, 0.6), T[36] + 3.0, 0.2)        # bubbling molasses
for k, ww in enumerate(('lids', 'ladles', 'days')): x.pop(W(ww, 1, T[38] + 1.2 * k + 0.4), 0.2, 600 + 250 * k)
x.coins(T[39] + 0.6, 22, 0.26, 1.4)
murmur(x, T[40], T[40] + 1.4, 0.08)
x.pop(T[41] + 0.3, 0.18, 800)
for k in range(5): x.thump(T[43] + 0.6 + k * 0.18, 0.18, 70)
murmur(x, T[44] + 1.0, T[45] + 0.6, 0.05)
x.coins(T[45] + 0.3, 16, 0.24)
meow(x, T[46] + 2.3, 0.22, 700); meow(x, T[46] + 3.1, 0.18, 820)
for k in range(5): squeak(x, T[47] + 0.4 + k * 0.17, 0.12)
meow(x, T[48] + 0.2, 0.2, 760); x.coins(T[48] + 0.5, 10, 0.2)
x.chime(T[49] + 1.4, (84, 88, 91, 96), 0.15)
x.thump(T[50] + 0.2, 0.3, 80)
# chapter 3: lord
x.chime(T[51] + 0.2, (72, 76, 79, 84), 0.22, 0.12); x.birds(T[51], T[57], 0.04)
for k, ww in enumerate(('Washington', 'Jefferson', 'Napoleon')): x.thump(W(ww, 1, T[53] + 3 + k), 0.3, 90)
x.thump(T[54] + 3.0, 0.5, 60); x.chime(T[54] + 3.0, (72, 79, 84), 0.15)
x.chime(T[56] + 2.0, (84, 86, 88), 0.12)
# chapter 4: fake funeral
x.knock(T[60] + 0.8, 0.3, 3); x.paper(T[60] + 2.0, 0.6, 0.15)
x.bell(T[60] + 3.6, 0.25, 147, 2, 1.0)
murmur(x, T[61], T[66], 0.06); x.glass(T[62] + 0.8, 0.15)
x.thump(W('jumps', 1, T[66] + 1.2), 0.5, 70); x.bang(W('jumps', 1, T[66] + 1.2) + 0.05, 0.3)
murmur(x, T[67], T[68] - 0.2, 0.1)
x.thump(T[68], 0.55, 55)
# chapter 5: pickle
x.paper(T[72] + 1.6, 0.6, 0.18)
for k, ww in enumerate(('commas', 'periods', 'Nothing')): x.pop(W(ww, 1, T[74] + 3 + k), 0.2, 900 - 150 * k)
murmur(x, T[75], T[75] + 1.4, 0.06); x.paper(T[75] + 3.2, 0.6, 0.16)
for k in range(10): x.pop(T[76] + 0.4 + k * 0.17, 0.1, 600 + 90 * k)
shaker(x, W('pepper', 1, T[77] + 2), 6, 0.12); shaker(x, W('salt', 1, T[77] + 2.6), 6, 0.1)
x.bell(T[78] + 1.0, 0.25, 131, 2, 1.0)
x.chime(T[80] + 0.6, (72, 76, 79, 84, 88), 0.2, 0.09); x.thump(T[80] + 0.6, 0.3, 80)
mix_and_master(HERE, END, os.path.join(HERE, 'vo.wav'), mus.b, x.b, mus_db=-15, mus_env=me)
