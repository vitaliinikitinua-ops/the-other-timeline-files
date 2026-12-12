import sys, os, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, '..', 'engine'))
from sfx import Track, music_bed, mix_and_master, SR, bandnoise, env, fades, lp
import shots as S

END = S.END
# bouncy, slightly mischievous pizzicato in D minor -> major-ish lift, 118 bpm
bass = [50, 50, 57, 57, 53, 53, 55, 57]
mel = [74, None, 77, 76, None, 74, 72, None, 74, None, 69, None, 70, 72, None, None,
       74, None, 77, 79, None, 77, 76, None, 74, 72, None, 70, 69, None, None, None]
mus = music_bed(END, 118, bass, mel, (62, 65, 69), key_vol=(0.5, 0.22, 0.03))
t = np.arange(mus.N) / SR
me = np.ones(mus.N)
def dip(a, b, lvl=0.0, r=0.08):
    k = np.clip(np.minimum((t - a) / r, (b - t) / r), 0, 1); me[:] = np.minimum(me, 1 - (1 - lvl) * k)
dip(S.T_WAIT - 0.1, 48.5, 0.15)
dip(23.5, 26.6, 0.4)          # the pink blob reveal
dip(71.9, END, 0.3)           # whisper punchline

x = Track(END)
def train_hum(a, b, g, f=55):
    n = int((b - a) * SR); tt = np.arange(n) / SR
    y = np.sin(2 * np.pi * f * tt) * 0.5 + bandnoise(n, 80, 600) * 0.5
    x.add(lp(y, 700) * fades(n, 0.4, 0.4), a, g)
def chime_door(at, g=0.25):  # door-closing chime (three descending notes)
    x.chime(at, (88, 84, 79), g, 0.18)
def door_slide(at, g=0.3):
    n = int(0.6 * SR); x.add(bandnoise(n, 300, 2500) * np.sin(np.linspace(0, np.pi, n)), at, g)
def crowd(a, b, g=0.06):
    x.ambience(a, b, 250, 1800, g)

x.ambience(0, END, 120, 900, 0.015)
crowd(0, 4.7, 0.05); crowd(9.95, 13.75, 0.04); crowd(19.5, 21.1, 0.08); crowd(44.8, 48.4, 0.07)
for b, d in S.WHIPS: x.whoosh(b, 0.34, 0.4)
x.pop(1.15, 0.35, 500)                       # squish
chime_door(2.0, 0.18); door_slide(2.6, 0.2); door_slide(3.4, 0.2)
x.pop(S.T_BUY, 0.3)
x.whoosh(5.2, 1.2, 0.2, 200, 1500)
train_hum(7.3, 9.95, 0.35, 48); x.add(bandnoise(int(0.8 * SR), 2500, 7000) * np.sin(np.linspace(0, np.pi, int(0.8 * SR))), 9.0, 0.08)  # brakes
x.chime(S.T_SHINY, (91, 96, 100), 0.12, 0.05)
for k in (S.T_CLEAN, S.T_FAST, S.T_PERF): x.thump(k, 0.45, 90)
chime_door(12.2, 0.2); door_slide(12.6, 0.25)
for k in np.arange(12.9, 13.7, 0.25): door_slide(k, 0.12)
train_hum(13.75, 16.0, 0.35, 48); door_slide(15.85, 0.3)
chime_door(16.4, 0.2)
for k in np.arange(16.9, 30.0, 0.5): x.add(bandnoise(int(0.12 * SR), 400, 2000) * env(int(0.12 * SR), 0.005, 0.04), k, 0.06)   # stuck door bumping
for k in (17.7, 18.2, 18.7): x.pop(k, 0.2, 1500)  # driver buttons
x.thump(S.T_NOTHING, 0.6)
x.add(np.sin(2 * np.pi * 1000 * np.arange(int(0.25 * SR)) / SR) * fades(int(0.25 * SR), 0.01, 0.05), 20.0, 0.06)
for k in (21.4, 21.9, 22.5): x.thump(k, 0.25, 180)   # engineers knocking
x.chime(S.T_SENSOR, (76, 83), 0.14, 0.12)
x.thump(S.T_FREEZE, 0.6); x.add(bandnoise(int(0.8 * SR), 3000, 9000) * env(int(0.8 * SR), 0.01, 0.3), S.T_FREEZE, 0.15)  # ice
for k in (S.T_KEY, S.T_LIFT, S.T_BUS): x.pop(k, 0.3, 700)
for k in np.arange(35.2, 37.6, 0.22): x.add(bandnoise(int(0.12 * SR), 1500, 6000) * np.sin(np.linspace(0, np.pi, int(0.12 * SR))), k, 0.12)  # scraping
for k in np.arange(38.0, 44.8, 0.9): x.add(bandnoise(int(0.08 * SR), 2000, 8000) * env(int(0.08 * SR), 0.001, 0.02), k, 0.15)  # camera clicks
x.whoosh(S.T_JAN, 0.6, 0.35); x.paper(S.T_JAN + 0.2, 0.5, 0.2); x.thump(S.T_JAN + 0.55, 0.5)
x.pop(S.T_CHEW, 0.3)
for k in np.arange(44.9, 46.8, 0.18): x.pop(k + np.random.rand() * 0.05, 0.05, 300 + np.random.rand() * 200)  # chuckles
x.pop(47.3, 0.3, 700)
x.pop(49.9, 0.35, 300)   # gum bubble pop
x.thump(S.T_SELL, 0.6)
for k in np.arange(S.T_SHOPS, S.T_SHOPS + 0.6, 0.06): x.pop(k, 0.08, 900 + np.random.rand() * 900)   # packs tumbling
x.thump(S.T_FINE, 0.7)
door_slide(S.T_DCLOSE, 0.3); x.thump(S.T_DCLOSE + 0.45, 0.25, 120)
train_hum(S.T_LEAVE, 59.35, 0.4, 48)
x.chime(S.T_RIGHT, (84, 88, 91), 0.16)
x.thump(S.T_ONE, 0.45)
x.chime(61.9, (79, 84), 0.1, 0.1)   # shop door bell
x.thump(S.T_2004, 0.45)
for k in np.arange(66.9, 70.1, 0.42): x.thump(k, 0.08, 140)   # footsteps
mix_and_master(HERE, END, os.path.join(HERE, 'vo.wav'), mus.b, x.b, mus_db=-15, mus_env=me)
