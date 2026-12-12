import sys, os, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, '..', 'engine'))
from sfx import Track, music_bed, mix_and_master, SR
import shots as S

END = S.END
# cheerful Sunday-morning glockenspiel bed, C major, 112 bpm
bass = [48, 48, 55, 55, 53, 53, 55, 55]
mel = [72, None, 76, 79, None, 76, 77, None, 74, 77, None, 76, 72, None, None, 79,
       72, None, 76, 79, None, 81, 79, None, 77, 74, None, 71, 72, None, None, None]
mus = music_bed(END, 112, bass, mel, (60, 64, 67), key_vol=(0.45, 0.2, 0.03), bell=True)
t = np.arange(mus.N) / SR
me = np.ones(mus.N)
def dip(a, b, lvl=0.0, r=0.08):  # music drops out (beat of silence) between a and b
    k = np.clip(np.minimum((t - a) / r, (b - t) / r), 0, 1); me[:] = np.minimum(me, 1 - (1 - lvl) * k)
dip(37.0, 39.3, 0.15)      # "Wait. A fine?"
dip(16.5, 19.9, 0.45)      # Frau Becker shouting
dip(78.6, END, 0.35)       # punchline

x = Track(END)
x.birds(0, END, 0.035, rate=1.6)
x.ambience(0, END, 150, 1200, 0.015)
for b, d in S.WHIPS: x.whoosh(b, 0.34, 0.4)
# mower: hook, after the cord, the wave shot, and the new guy
x.motor(0.0, 2.3, 0.3, start=False)
x.cordpull(S.T_CORD - 0.5); x.motor(S.T_CORD + 0.2, 13.4, 0.32)
x.motor(13.4, 20.0, 0.08, start=False)   # heard from across the street
x.motor(20.0, 23.4, 0.28, start=False)
x.cordpull(S.T_CORD2 - 0.5); x.motor(S.T_CORD2 + 0.2, 78.7, 0.32)
x.motor(78.7, END, 0.08, start=False)
x.swish(14.25, 0.3); x.swish(15.35, 0.3)
x.bang(S.T_FLIES + 0.1, 0.6); x.bang(S.T_WIN2 + 0.05, 0.6)
x.glass(S.T_CLINK, 0.4); x.glass(S.T_CRASH, 0.55, big=True); x.glass(S.T_SMASH, 0.75, big=True)
x.thump(S.T_SMASH, 0.5)
x.bark(31.1, 0.4); x.bark(31.45, 0.4); x.bark(32.3, 0.35)
x.paper(34.2, 0.6, 0.25); x.thump(S.T_FINE, 0.7)
x.pop(37.3, 0.3, 700); x.pop(37.6, 0.25, 900)
x.bell(39.4, 0.22, 196, 3, 1.4)
x.thump(S.T_REST, 0.7)
x.pop(S.T_LAWNM, 0.35); x.thump(46.7, 0.6)
x.coins(49.9, 18, 0.18, 1.6); x.thump(S.T_THOU, 0.6)
x.drill(S.T_DRILL - 0.35, 0.45, 0.25); x.pop(S.T_DRILL, 0.35)
x.knock(S.T_HAMMER - 0.4, 0.35, 2, 0.15); x.pop(S.T_HAMMER, 0.35)
x.snore(68.7, 70.9, 0.1)
x.chime(S.T_NODS, (84, 88, 91), 0.14)
x.doorslam(73.4, 0.3)
for k in (21.2, 36.9, 72.8): x.pop(k, 0.12, 1200)
mix_and_master(HERE, END, os.path.join(HERE, 'vo.wav'), mus.b, x.b, mus_db=-15, mus_env=me)
