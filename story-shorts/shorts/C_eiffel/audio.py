import sys, os, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, '..', 'engine'))
from sfx import Track, music_bed, mix_and_master, SR, bandnoise, env, fades, lp
import shots as S

END = S.END
# sneaky 1920s Paris pizzicato, G minor, 104 bpm
bass = [43, 50, 43, 50, 48, 51, 50, 46]
mel = [79, None, 78, 79, None, 74, None, None, 75, None, 74, 72, None, 70, None, None,
       79, None, 78, 79, None, 82, None, 81, 79, None, 77, 75, None, 74, None, None]
mus = music_bed(END, 104, bass, mel, (55, 58, 62), key_vol=(0.5, 0.2, 0.035))
t = np.arange(mus.N) / SR
me = np.ones(mus.N)
def dip(a, b, lvl=0.0, r=0.08):
    k = np.clip(np.minimum((t - a) / r, (b - t) / r), 0, 1); me[:] = np.minimum(me, 1 - (1 - lvl) * k)
dip(S.T_WAIT - 0.1, 47.3, 0.1)        # "Wait. Was he caught?"
dip(S.T_LEANED - 0.2, S.T_DID - 0.05, 0.45)  # whispered bribe
dip(62.55, 65.4, 0.5)                 # ashamed Poisson

x = Track(END)
x.ambience(0, END, 120, 900, 0.015)
x.ambience(0, 2.0, 250, 1800, 0.05); x.ambience(67.0, END, 250, 1800, 0.05)   # crowd at the tower
x.birds(4.6, 14.85, 0.05)
for b, d in S.WHIPS: x.whoosh(b, 0.34, 0.38)
x.thump(0.75, 0.4)                     # SOLD
x.coins(3.0, 8, 0.12, 0.6)
x.thump(S.T_RUSTY, 0.45, 80)
x.add(bandnoise(int(0.9 * SR), 1500, 5000) * env(int(0.9 * SR), 0.05, 0.4), S.T_RUSTY + 0.1, 0.08)   # creak
x.thump(S.T_UGLY, 0.35, 110)
x.chime(S.T_TWENTY, (76, 72), 0.12, 0.15)
x.paper(S.T_NEWS - 0.2, 0.5, 0.22)
x.chime(S.T_IDEA, (84, 88, 91, 96), 0.18, 0.05)
for k in np.arange(18.3, 19.8, 0.16): x.add(bandnoise(int(0.07 * SR), 800, 4000) * env(int(0.07 * SR), 0.002, 0.03), k, 0.12)  # printing press
x.thump(S.T_FAKE, 0.55, 90)
x.chime(S.T_SUITE, (91, 95), 0.08, 0.08)
for k in range(6): x.pop(S.T_SIX + 0.12 * k, 0.16, 600 + 60 * k)
x.thump(S.T_SECRET, 0.5)
x.knock(S.T_GENT - 0.5, 0.25, 2, 0.14)
x.thump(S.T_SCRAP2, 0.6, 70)
x.thump(S.T_SECRET2, 0.4)
x.motor(33.0, 36.25, 0.18, 34)
x.add(np.sin(2 * np.pi * 420 * np.arange(int(0.35 * SR)) / SR) * fades(int(0.35 * SR), 0.01, 0.1), 33.4, 0.05)  # horn
x.ambience(36.25, 60.55, 300, 2500, 0.03)   # wind up on the deck
x.chime(S.T_ANDRE, (79, 83, 86), 0.1, 0.07)
x.pop(S.T_BIG, 0.25, 500)
x.thump(S.T_SUSP, 0.35, 120)
x.thump(S.T_WAIT, 0.7, 55)
x.pop(S.T_TRICK, 0.3, 800)
x.coins(S.T_BRIBE1, 6, 0.1, 0.4)
x.thump(S.T_DID, 0.55)
x.coins(S.T_PAID1, 12, 0.16, 0.8)
x.coins(S.T_PAID2, 18, 0.2, 1.0)
x.paper(S.T_CASH, 0.4, 0.2)
x.motor(60.55, 62.55, 0.22, 40)
x.whoosh(S.T_VIENNA, 0.6, 0.3, 200, 1500)
x.thump(S.T_ASHAMED, 0.35, 90)
x.whoosh(S.T_MONTHS, 0.6, 0.25)
x.thump(S.T_AGAIN, 0.6, 70)
for k in np.arange(67.2, 69.8, 0.45): x.thump(k, 0.07, 140)   # footsteps
mix_and_master(HERE, END, os.path.join(HERE, 'vo.wav'), mus.b, x.b, mus_db=-15, mus_env=me)
