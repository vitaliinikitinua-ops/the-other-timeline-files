import sys, os, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, '..', 'engine'))
from sfx import Track, music_bed, mix_and_master, SR, bandnoise, env, fades, lp, murmur
import shots as S

END = S.END; T = S.T
def W(word, n=1, d=0.0):
    try: return S.wt(word, n)
    except Exception: return d
# bouncy F major pizzicato, 118 bpm
mus = music_bed(END, 118, [41, 41, 45, 45, 46, 46, 48, 48], [77, None, 81, None, 84, 81, None, 77, 79, None, 82, None, 81, 79, 77, None], (65, 69, 72), key_vol=(0.5, 0.2, 0.03), bell=True, seed=21)
t = np.arange(mus.N) / SR; me = np.ones(mus.N)
def dip(a, b, lvl=0.0, r=0.08):
    k = np.clip(np.minimum((t - a) / r, (b - t) / r), 0, 1); me[:] = np.minimum(me, 1 - (1 - lvl) * k)
dip(T[11] - 0.1, T[12] + 0.2, 0.1)      # Wait.
dip(T[19] - 0.1, END, 0.4)              # punchline

x = Track(END)
def splash(at, d=1.0, g=0.2): n = int(d * SR); x.add(lp(bandnoise(n, 200, 6000), 4000) * env(n, 0.01, d * 0.5), at, g)
for b, d in S.WHIPS: x.whoosh(b, 0.3, 0.3)
x.ambience(0, T[2], 150, 1500, 0.025); x.birds(0, T[2], 0.05)
x.thump(0.15, 0.3, 110); x.knock(0.4, 0.2, 2)
murmur(x, T[1], T[2], 0.1)
x.coins(W('rich', 1, T[3] + 2), 14, 0.22)
murmur(x, T[4], T[5], 0.05)
x.pop(T[5] + 0.3, 0.18, 800)
x.add(lp(bandnoise(int(1.0 * SR), 300, 3000), 1500) * env(int(1.0 * SR), 0.05, 0.5), W('hot', 1, T[6] + 1.5), 0.12)
x.birds(T[7], T[8], 0.06); x.thump(W('Not', 1, T[7] + 1.5), 0.3, 90)
for k in range(5): x.thump(T[8] + 0.4 + k * 0.2, 0.18, 110)
x.ambience(T[9], T[16], 100, 900, 0.035); splash(T[9] + 0.2, 1.4, 0.2); x.whoosh(T[9] + 0.3, 1.0, 0.2, 200, 1500)
x.birds(T[10], T[16], 0.06)
x.thump(T[11] + 0.05, 0.55, 55)
x.add(lp(bandnoise(int(2.0 * SR), 80, 600), 400) * fades(int(2.0 * SR), 0.3, 0.6), T[13] + 0.6, 0.18)     # bubbling molasses
for k, ww in enumerate(('lids', 'pans', 'ladles')): x.pop(W(ww, 1, T[14] + 0.7 * k + 0.2), 0.2, 600 + 250 * k)
x.chime(W('ladles', 1, T[14] + 1.6), (84, 88, 91), 0.14)
x.coins(T[15] + 0.3, 20, 0.26, 1.2)
murmur(x, T[16], T[17], 0.05); x.pop(W('send', 1, T[16] + 1.5), 0.18, 700)
for k in range(4): x.thump(T[17] + 0.3 + k * 0.15, 0.15, 70)
x.bell(W('Sold', 1, T[17] + 2), 0.2, 523, 1, 0.3); x.coins(W('Sold', 1, T[17] + 2) + 0.1, 12, 0.2)
x.coins(W('money', 1, T[18] + 1.5), 16, 0.22); x.thump(T[18] + 0.1, 0.3, 80)
x.chime(T[19] + 0.4, (72, 76, 79, 84, 88), 0.18, 0.09)
mix_and_master(HERE, END, os.path.join(HERE, 'vo.wav'), mus.b, x.b, mus_db=-15, mus_env=me)
