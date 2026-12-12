# Short E: Brother Odo's water alarm clock (a legend-style fictional story, year 950).
import math, os
import cairocffi as cairo
from core import Shot, Actor, ease
from chars import fig, stamp, bubble, qmark, sparkle, shout_lines, zzz, panel, rrect, fill_stroke, hexc, col, text, INK, OUT
from act import person, words

HERE = os.path.dirname(os.path.abspath(__file__))
wt = words(HERE)
END = 66.2
EMPH = {'flooded', 'bedroom', 'furious', 'late', 'easter', 'drips', 'drops', 'rings', 'works', 'bigger', 'rain', 'ten', 'snaps',
        'tips', 'stairs', 'wait', 'soaking', 'overslept', 'entire', 'forty', 'three', 'slept', 'two'}
HX, UP, CX = 600.0, 3.4, 700.0
T_FLOOD, T_JUST, T_950, T_TWO1, T_BELL1, T_ODO1, T_SLEEPS = wt('flooded'), wt('just'), wt('950'), wt('two'), wt('bell'), wt('Odo'), wt('sleeps')
T_FURIOUS, T_LATE, T_ODO2, T_POTS, T_EASTER, T_BUILDS = wt('furious'), wt('Late'), wt('Odo', 2), wt('pots'), wt('Easter'), wt('builds')
T_DRIPS, T_HEAVY, T_DROPS, T_PULLS, T_RINGS1, T_BELL2 = wt('drips'), wt('heavy'), wt('drops'), wt('pulls'), wt('rings'), wt('bell', 2)
T_WORKS, T_BELL3, T_TWO2, T_FIRST2, T_ABBOT2, T_BELIEVE = wt('works'), wt('bell', 3), wt('two', 2), wt('first', 2), wt('abbot', 2), wt('believe')
T_SECOND2, T_BIGGER, T_THIRD, T_RAIN1, T_FILLS, T_MIN, T_BELL4, T_TEN2 = wt('second', 3), wt('bigger'), wt('third'), wt('rain'), wt('fills'), wt('minutes'), wt('bell', 4), wt('ten', 2)
T_SNAPS, T_TIPS, T_WATER, T_STAIRS, T_STRAIGHT, T_ROOM = wt('snaps'), wt('tips'), wt('water', 2), wt('stairs'), wt('straight'), wt('room')
T_WAIT, T_TROUBLE, T_WOKE1, T_SOAK, T_HEARD, T_BELL5, T_OVER = wt('Wait'), wt('trouble'), wt('woke'), wt('soaking'), wt('heard'), wt('bell', 5), wt('overslept')
T_RAN, T_SHIRT, T_RANG, T_BELL6, T_WOKE2, T_MONAST2, T_TEN3 = wt('ran'), wt('nightshirt'), wt('rang'), wt('bell', 6), wt('woke', 2), wt('monastery', 2), wt('ten', 3)
T_FORTY, T_HOURS, T_DARK, T_ODO7, T_SLEPT = wt('Forty'), wt('hours'), wt('dark'), wt('Odo', 7), wt('slept')

# ---------------- scene state ----------------
def scene_opts(t):
    o = {}
    # contraption state per beat
    if t < 3.85:                       o.update(snap=1, tip=1, flood=3.0, level=0, big=1)
    elif 20.15 <= t < 28.35:
        lv = min(1, max(0, (t - 20.6) / 3.3)); o.update(drip=1, level=lv)
        if t >= T_DROPS - 0.1: o['drop'] = ease((t - T_DROPS + 0.1) / 0.5)
        if t >= T_RINGS1 - 0.1: o['ring'] = 1
    elif 28.35 <= t < 30.95:          o.update(drop=1, level=1, ring=1 if t > T_BELL3 - 0.2 else 0)
    elif 34.05 <= t < 37.45:          o.update(big=1, drip=1, level=0.1)
    elif 39.3 <= t < 48.85:
        o.update(big=1, overflow=1, drip=1)
        lv = min(1, max(0, (t - 39.6) / 1.8)); o['level'] = lv
        if t >= 41.4: o['drop'] = ease((t - 41.4) / 0.4)
        if t >= T_BELL4 - 0.05 and t < T_SNAPS: o['ring'] = 1
        if t >= T_SNAPS - 0.05: o['snap'] = 1; o['drop'] = 1
        if t >= T_TIPS - 0.1: o['tip'] = ease((t - T_TIPS + 0.1) / 0.35)
        if t >= T_WATER - 0.3: o['flood'] = min(3.0, (t - T_WATER + 0.3) * 1.25)
    elif 48.85 <= t < 55.55:          o.update(big=1, snap=1, tip=1, flood=3.0, ring=1 if T_HEARD - 0.1 < t < T_OVER + 0.4 else 0)
    elif t >= 63.95:                  o.update(big=1, snap=1, tip=1, flood=3.0)
    # weather / exterior
    if 37.45 <= t < 48.85 or 51.0 <= t < 61.45 or t >= 63.95: o['rain'] = 1
    if 39.3 <= t < 48.85 or 51.0 <= t < 55.55 or t >= 63.95: o['rain_near'] = 1; o['rain_y0'] = 3.0
    if 37.45 <= t < 39.3: o['flash'] = max(0, 1 - abs(t - 38.0) / 0.12) + max(0, 1 - abs(t - 38.35) / 0.08) * 0.6
    if 7.65 <= t < 10.55: o['bell'] = 1
    if 58.45 <= t < 61.45: o['bell'] = 1.4; o['wake'] = min(1, max(0, (t - T_WOKE2) / 1.0))
    if 56.9 <= t < 58.45: o['pullrope'] = 1
    return o

# ---------------- shots ----------------
SIDE = lambda x, y, z, lx, ly, fov: ((HX + x, y, z), (HX + lx, ly, -1.0), fov)
SHOTS = [
    Shot(0.0, 3.85, [(0.0, (HX + 9.3, 1.7, 4.4), (HX + 9.3, 0.9, -1.2), 46), (1.6, (HX + 7.2, 2.4, 7.4), (HX + 6.4, 1.6, -1.2), 52), (3.85, (HX - 1.4, 4.9, 6.0), (HX - 2.2, 4.0, -1.2), 50)]),
    Shot(3.85, 7.65, [(3.85, (40, 46, 110), (0, 10, -10), 44), (7.65, (24, 26, 70), (0, 12, -10), 44)], into='dissolve', into_dur=0.35),
    Shot(7.65, 10.55, [(7.65, (12, 21, -3), (3, 25.5, -16), 42), (10.55, (10, 24, -6), (3, 25.8, -16), 38)]),
    Shot(10.55, 13.25, [(10.55, (HX - 1.6, 5.2, 4.2), (HX - 1.8, 4.0, -1.2), 46), (13.25, (HX - 1.7, 4.8, 3.0), (HX - 1.9, 4.0, -1.2), 42)]),
    Shot(13.25, 15.9, [(13.25, (CX, 1.9, -2.2), (CX, 1.5, -7.4), 50), (15.9, (CX, 1.85, -3.0), (CX, 1.5, -7.4), 46)]),
    Shot(15.9, 18.6, [(15.9, (CX + 1.0, 1.7, 3.6), (CX, 1.5, -2.0), 46), (18.6, (CX + 0.8, 1.7, 2.8), (CX, 1.5, -2.0), 42)]),
    Shot(18.6, 20.15, [(18.6, (HX - 2.2, 5.0, 4.4), (HX - 3.4, 4.6, -1.5), 48), (20.15, (HX - 2.6, 5.0, 3.6), (HX - 3.6, 4.6, -1.5), 46)]),
    Shot(20.15, 23.6, [(20.15, (HX - 3.6, 5.4, 1.8), (HX - 4.6, 4.9, -1.9), 44), (23.6, (HX - 3.6, 5.0, 2.4), (HX - 4.5, 4.5, -1.9), 46)]),
    Shot(23.6, 28.35, [(23.6, (HX - 2.6, 5.2, 4.6), (HX - 3.6, 4.6, -1.6), 50), (25.9, (HX - 2.2, 5.3, 4.6), (HX - 2.6, 4.9, -1.6), 50), (28.35, (HX - 1.9, 5.3, 3.8), (HX - 1.8, 4.8, -1.4), 46)]),
    Shot(28.35, 30.95, [(28.35, (HX - 1.6, 5.0, 3.6), (HX - 1.8, 4.3, -1.2), 46), (30.95, (HX - 1.6, 5.0, 3.0), (HX - 1.8, 4.4, -1.2), 42)]),
    Shot(30.95, 32.65, [(30.95, (CX + 0.6, 1.8, -0.6), (CX, 1.3, -5.0), 50), (32.65, (CX + 0.4, 1.75, -1.4), (CX, 1.3, -5.0), 46)]),
    Shot(32.65, 34.05, [(32.65, (CX + 0.4, 1.7, 1.6), (CX - 0.6, 1.4, 6.0), 46), (34.05, (CX + 0.4, 1.7, 2.2), (CX - 0.6, 1.4, 6.0), 42)]),
    Shot(34.05, 37.45, [(34.05, (HX - 2.2, 5.0, 4.6), (HX - 3.6, 4.4, -1.6), 48), (37.45, (HX - 2.4, 5.0, 3.6), (HX - 3.8, 4.4, -1.6), 44)], into='dissolve', into_dur=0.3),
    Shot(37.45, 39.3, [(37.45, (-16, 5, 46), (0, 12, -10), 48), (39.3, (-12, 6, 38), (1, 14, -10), 46)]),
    Shot(39.3, 43.3, [(39.3, (HX - 3.0, 5.4, 4.6), (HX - 4.0, 4.6, -1.8), 48), (43.3, (HX - 2.6, 5.3, 5.2), (HX - 3.0, 4.4, -1.6), 50)]),
    Shot(43.3, 48.85, [(43.3, (HX - 2.6, 5.0, 6.0), (HX - 3.2, 4.0, -1.6), 52), (45.4, (HX - 1.0, 4.4, 7.2), (HX - 1.0, 3.4, -1.4), 54), (47.0, (HX + 3.2, 3.0, 8.0), (HX + 2.8, 1.6, -1.4), 54), (48.85, (HX + 9.3, 2.0, 5.0), (HX + 9.3, 0.9, -1.4), 46)]),
    Shot(48.85, 51.0, [(48.85, (HX - 1.6, 5.2, 4.6), (HX - 1.8, 4.0, -1.2), 46), (51.0, (HX - 1.7, 5.0, 3.8), (HX - 1.8, 4.0, -1.2), 42)]),
    Shot(51.0, 55.55, [(51.0, (HX + 9.0, 1.9, 5.6), (HX + 9.0, 0.9, -1.3), 46), (55.55, (HX + 8.8, 1.9, 4.6), (HX + 8.8, 1.1, -1.3), 42)]),
    Shot(55.55, 58.45, fn=None, name='run'),
    Shot(58.45, 61.45, [(58.45, (28, 12, 44), (4, 13, -6), 44), (61.45, (22, 15, 36), (3, 17, -10), 42)]),
    Shot(61.45, 63.95, [(61.45, (CX, 2.4, 9.4), (CX, 1.4, -6.0), 50), (63.95, (CX, 2.2, 7.6), (CX, 1.4, -6.0), 46)], into='dissolve', into_dur=0.3),
    Shot(63.95, END + 0.1, [(63.95, (HX - 1.4, 5.2, 4.8), (HX - 1.8, 4.0, -1.2), 48), (END, (HX - 1.6, 4.9, 3.0), (HX - 1.8, 4.1, -1.2), 40)]),
]
def abbot_run_x(t): return 12.0 - 5.6 * (t - 55.55)
def run_cam(t):
    x = abbot_run_x(t)
    return (x + 2.6, 1.7, 15.2), (x, 1.2, 12.2), 50
SHOTS[18].fn = run_cam

WHIPS = [(7.65, 'u'), (10.55, 'h'), (13.25, 'l'), (15.9, 'h'), (18.6, 'l'), (20.15, 'h'), (23.6, 'l'), (28.35, 'h'), (30.95, 'l'), (32.65, 'h'),
         (37.45, 'v'), (39.3, 'h'), (48.85, 'l'), (51.0, 'h'), (55.55, 'l'), (58.45, 'u'), (63.95, 'h')]
SHAKES = [(0.3, 8), (T_FURIOUS, 8), (T_EASTER, 6), (T_DROPS, 6), (T_RINGS1, 5), (T_BELL3, 6), (38.0, 10), (T_SNAPS, 8), (T_TIPS, 6),
          (T_WAIT, 10), (T_SOAK, 8), (T_OVER, 8), (T_RANG, 10), (T_BELL6, 10), (T_TEN3, 6)]
FLASHES = [(T_BUILDS, 0.1), (38.0, 0.15), (38.35, 0.1)]

def tint(t):
    if 13.25 <= t < 18.6 or 30.95 <= t < 34.05 or 61.45 <= t < 63.95: return (0.92, 0.98, 1.06)   # candle-lit chapel
    if 3.85 <= t < 10.55 or 37.45 <= t < 39.3 or 55.55 <= t < 61.45: return (1.02, 0.99, 0.96)    # moonlit outside
    return (0.98, 0.98, 1.0)
def grade(out, t):
    if 61.45 <= t < 63.95: return out * [0.92, 0.92, 0.95]
    return out

# ---------------- props / drawing ----------------
def lying(c, x, y, s, outfit, fc, t, ang, blanket='#8a5a8a', extra=None):
    c.save(); c.translate(x, y); c.rotate(ang)
    fig(c, 0, 0, s, outfit, fc, t, bob=False, extra=extra, hands=[(-70 * s, -150 * s), (70 * s, -150 * s)], arms_front=False)
    rrect(c, -95 * s, -230 * s, 190 * s, 240 * s, 30 * s); fill_stroke(c, hexc(blanket), 7 * s)
    c.restore()
def clock(c, x, y, k, label, s=1.0):
    if k <= 0: return
    sc = s * (0.4 + 0.6 * ease(k * 3)); c.save(); c.translate(x, y); c.scale(sc, sc)
    c.arc(0, 0, 90, 0, 2 * math.pi); fill_stroke(c, hexc('#f4ecd8'), 9)
    for i in range(12): a = i / 12 * 2 * math.pi; c.move_to(math.sin(a) * 72, -math.cos(a) * 72); c.line_to(math.sin(a) * 82, -math.cos(a) * 82)
    col(c, INK + (1,)); c.set_line_width(6); c.stroke()
    hh = {'2:00': 2, '10:00': 10}[label.split()[0]]
    a = hh / 12 * 2 * math.pi; c.move_to(0, 0); c.line_to(math.sin(a) * 45, -math.cos(a) * 45); c.set_line_width(11); c.stroke()
    c.move_to(0, 0); c.line_to(0, -66); c.set_line_width(7); c.stroke()
    rrect(c, -95, 104, 190, 58, 14); fill_stroke(c, hexc('#1d2b63'), 6); text(c, 0, 145, label, 36, '#ffffff')
    c.restore()
def bulb(c, x, y, k, s=1.0):
    if k <= 0: return
    sc = s * (0.4 + 0.6 * ease(k * 3)); c.save(); c.translate(x, y); c.scale(sc, sc)
    for i in range(8):
        a = i / 8 * 2 * math.pi; c.move_to(math.cos(a) * 70, math.sin(a) * 70 - 10); c.line_to(math.cos(a) * 95, math.sin(a) * 95 - 10)
    col(c, hexc('#ffd23f')); c.set_line_width(8); c.stroke()
    c.arc(0, -10, 48, 0, 2 * math.pi); fill_stroke(c, hexc('#ffe46a'), 7)
    rrect(c, -22, 34, 44, 30, 6); fill_stroke(c, hexc('#9aa0a8'), 5); c.restore()
def ring_lines(c, x, y, t, s=1.0):
    for side in (-1, 1): shout_lines(c, x, y, t, s, side=side, color=(1, 0.92, 0.55, 0.95))
def splash(c, x, y, t, s=1.0):
    for i in range(7):
        ph = (t * 1.6 + i / 7) % 1; a = -math.pi / 2 + (i - 3) * 0.35
        px, py = x + math.cos(a) * 120 * s * ph, y + math.sin(a) * 120 * s * ph + 160 * s * ph * ph
        c.arc(px, py, 14 * s * (1 - ph * 0.5), 0, 2 * math.pi); col(c, hexc('#7fb2ff', 0.9 * (1 - ph))); c.fill()
def pot(c, x, y, s):
    c.save(); c.translate(x, y)
    rrect(c, -60 * s, -50 * s, 120 * s, 90 * s, 24 * s); fill_stroke(c, hexc('#5a5a62'), 6 * s)
    c.rectangle(-75 * s, -60 * s, 150 * s, 16 * s); fill_stroke(c, hexc('#6a6a72'), 5 * s); c.restore()

# ---------------- actors ----------------
def odo_sleeping(fcfn=lambda t_: 'sleep'):
    def draw(t_, P, s):
        return lambda c, P_, s_: lying(c, P_[0][0], P_[0][1], s_ * 0.92, 'odo', fcfn(t_), t_, -math.pi / 2, '#7a6a9a')
    return person((HX - 0.6, UP + 0.62, -1.0), 'odo', draw, shadow=False)
def abbot_lying(fcfn, wet=False):
    def draw(t_, P, s):
        return lambda c, P_, s_: lying(c, P_[0][0], P_[0][1], s_ * 0.92, 'abbot_night', fcfn(t_), t_, math.pi / 2, '#9a8ac8', extra=['sweat'] if wet else None)
    return person((HX + 7.55, 0.66, -1.0), 'abbot_night', draw, shadow=False)
def zzz_actor(pos):
    def draw(c, P, t_):
        sc = max(0.5, min(2.2, (P[1][1] - P[2][1]) / 150)); zzz(c, P[0][0], P[0][1], t_, sc)
    return Actor([pos, (pos[0], 0, pos[2]), (pos[0], 1.0, pos[2])], draw, layer=5)
def ring_actor(pos, k=1.0):
    def draw(c, P, t_):
        if k > 0: sc = max(0.5, min(2.4, (P[1][1] - P[2][1]) / 150)); ring_lines(c, P[0][0], P[0][1], t_, sc * 0.9)
    return Actor([pos, (pos[0], pos[1] - 1.0, pos[2]), (pos[0], pos[1], pos[2])], draw, layer=6)
def splash_actor(pos):
    def draw(c, P, t_):
        sc = max(0.5, min(2.4, (P[1][1] - P[2][1]) / 150)); splash(c, P[0][0], P[0][1], t_, sc); splash(c, P[0][0] + 60 * sc, P[0][1], t_ + 0.3, sc * 0.8)
    return Actor([pos, (pos[0], pos[1] - 1.0, pos[2]), (pos[0], pos[1], pos[2])], draw, layer=6)

LBELL = (HX - 1.6, UP + 2.15, -1.6)
MONKS = ['monk1', 'monk2', 'monk3']
def chapel_monks(fcfn, rows=3, cols=5, z0=-4.0, odo_missing=True, sleepy=False):
    A = []
    for r_ in range(rows):
        for c_ in range(cols):
            x = CX - 2.4 + c_ * 1.2 + (0.3 if r_ % 2 else 0); z = z0 + r_ * 1.5
            o = MONKS[(r_ * 3 + c_) % 3]
            A.append(person((x, 0, z), o, lambda t_, P, s, k=r_ * 7 + c_: dict(fc=fcfn(t_, k), blink_seed=k * 1.3,
                hands=[(P[0][0] - 20 * s, P[0][1] - 190 * s), (P[0][0] + 20 * s, P[0][1] - 190 * s)], arms_front=True,
                lean=(0.15 * math.sin(t_ * 1.3 + k) if sleepy else 0))))
    return A

def actors(t):
    A = []
    if t < 3.85:
        A.append(abbot_lying(lambda t_: 'shock' if t_ > 0.25 else 'sleep', wet=True))
        A.append(splash_actor((HX + 7.0, 0.7, -0.6)))
        A.append(odo_sleeping())
        A.append(zzz_actor((HX - 2.4, UP + 1.4, -1.0)))
    if 10.55 <= t < 13.25:
        A.append(odo_sleeping()); A.append(zzz_actor((HX - 2.4, UP + 1.4, -1.0)))
    if 13.25 <= t < 15.9:
        for x, o in ((CX - 0.95, 'monk1'), (CX + 0.95, 'monk2')):
            A.append(person((x, 0, -6.9), o, lambda t_, P, s: dict(fc='calm' if t_ < T_FURIOUS else 'shock', extra=['sweat'] if t_ > T_FURIOUS else None, look=-0.3 if P[0][0] > 540 else 0.3)))
        A.append(person((CX, 0, -7.4), 'abbot', lambda t_, P, s: dict(fc='angry' if t_ < T_FURIOUS else 'yell', extra=['vein'] if t_ > T_FURIOUS else None,
                                                                   hands=[(P[0][0] - 90 * s, P[0][1] - 130 * s), (P[0][0] + 100 * s, P[0][1] - 130 * s)])))
    if 15.9 <= t < 18.6:
        A.append(person((CX - 0.6, 0, -2.0), 'abbot', lambda t_, P, s: dict(fc='yell', extra=['vein'], hands=[(P[0][0] - 90 * s, P[0][1] - 130 * s), (P[0][0] + 170 * s, P[0][1] - 300 * s)])))
        A.append(person((CX + 0.75, 0, -1.6), 'odo', lambda t_, P, s: dict(fc='sleep' if t_ < T_ODO2 else ('sad' if t_ < T_POTS else 'shock'), extra=['sweat'] if t_ > T_ODO2 else None, look=-0.4)))
    if 18.6 <= t < 20.15:
        A.append(person((HX - 3.4, UP, -0.4), 'odo', lambda t_, P, s: dict(fc='determined' if t_ < T_BUILDS + 0.2 else 'grin',
                                                                          hands=[(P[0][0] - 80 * s, P[0][1] - 130 * s), (P[0][0] + 110 * s, P[0][1] - 300 * s)])))
    if 20.15 <= t < 28.35:
        A.append(odo_sleeping()); A.append(zzz_actor((HX - 2.4, UP + 1.4, -1.0)))
        if t >= T_RINGS1 - 0.1: A.append(ring_actor(LBELL))
    if 28.35 <= t < 30.95:
        if t < T_BELL3: A.append(odo_sleeping())
        else:
            k = ease((t - T_BELL3) / 0.25)
            A.append(person((HX - 1.6, UP + 0.05 + 0.5 * math.sin(min(1, (t - T_BELL3) / 0.5) * math.pi), -0.6), 'odo', lambda t_, P, s: dict(fc='shock' if t_ < T_TWO2 else 'happy',
                                                                                                                                   hands=[(P[0][0] - 130 * s, P[0][1] - 330 * s), (P[0][0] + 130 * s, P[0][1] - 330 * s)])))
        if t >= T_BELL3 - 0.2: A.append(ring_actor(LBELL))
    if 30.95 <= t < 32.65:
        A.append(person((CX, 0, -4.4), 'odo', lambda t_, P, s: dict(fc='grin', hands=[(P[0][0] - 20 * s, P[0][1] - 190 * s), (P[0][0] + 20 * s, P[0][1] - 190 * s)], arms_front=True)))
    if 32.65 <= t < 34.05:
        A.append(person((CX - 0.6, 0, 6.0), 'abbot', lambda t_, P, s: dict(fc='shock', hands=[(P[0][0] - 60 * s, P[0][1] - 330 * s), (P[0][0] + 60 * s, P[0][1] - 330 * s)], arms_front=True)))
    if 34.05 <= t < 37.45:
        A.append(person((HX - 3.0, UP, -0.4), 'odo', lambda t_, P, s: dict(fc='smug' if t_ < T_BIGGER else 'grin',
                                                                          hands=[(P[0][0] - 170 * s, P[0][1] - 260 * s), (P[0][0] + 80 * s, P[0][1] - 130 * s)])))
    if 39.3 <= t < 43.3:
        A.append(odo_sleeping()); A.append(zzz_actor((HX - 2.4, UP + 1.4, -1.0)))
        if t >= T_BELL4 - 0.05: A.append(ring_actor(LBELL))
    if 43.3 <= t < 48.85:
        A.append(odo_sleeping()); A.append(zzz_actor((HX - 2.4, UP + 1.4, -1.0)))
        A.append(abbot_lying(lambda t_: 'sleep' if t_ < 48.3 else 'shock'))
    if 48.85 <= t < 51.0:
        A.append(odo_sleeping(lambda t_: 'sleep')); A.append(zzz_actor((HX - 2.4, UP + 1.4, -1.0)))
    if 51.0 <= t < 55.55:
        if t < T_WOKE1 + 0.15: A.append(abbot_lying(lambda t_: 'sleep', wet=True))
        else:
            A.append(person((HX + 8.1, 0.0, -0.2), 'abbot_night', lambda t_, P, s: dict(fc='shock' if t_ < T_HEARD else ('puzzled' if t_ < T_OVER - 0.1 else 'yell'), extra=['sweat'], look=-0.5 if T_HEARD < t_ < T_OVER else 0,
                                                                                        hands=[(P[0][0] - 130 * s, P[0][1] - 330 * s), (P[0][0] + 130 * s, P[0][1] - 330 * s)] if t_ > T_OVER - 0.1 else None)))
        A.append(splash_actor((HX + 7.6, 0.4, 0.2)))
        if T_HEARD - 0.1 < t < T_OVER + 0.4: A.append(ring_actor((HX + 6.6, 3.0, -1.4), 1.0))
    if 55.55 <= t < 58.45:
        x = abbot_run_x(t)
        A.append(person((x, 0.02, 12.4), 'abbot_night', lambda t_, P, s: dict(fc='yell', walk=t_ * 3.2, lean=-0.35, hands=[(P[0][0] - 150 * s, P[0][1] - 300 * s), (P[0][0] + 150 * s, P[0][1] - 300 * s)])))
    if 61.45 <= t < 63.95:
        A += chapel_monks(lambda t_, k: ('sleep' if (k % 4 == 1 or t_ > 62.9 + (k % 5) * 0.2) else 'sad'), rows=4, cols=5, z0=-5.0, sleepy=True)
    if t >= 63.95:
        A.append(odo_sleeping(lambda t_: 'sleep' if t_ < T_SLEPT else 'happy' if False else 'sleep'))
        A.append(zzz_actor((HX - 2.4, UP + 1.4, -1.0)))
    return A

def overlays(c, t):
    if 3.85 <= t < 7.65 and t > T_950 - 0.05: stamp(c, 540, 520, t - T_950, '950 AD', 1.0, '#3a4a8a', -0.1, 440)
    if 7.65 <= t < 10.55 and t > T_TWO1 - 0.05: clock(c, 540, 470, (t - T_TWO1) * 1.4, '2:00 AM', 1.1)
    if 15.9 <= t < 18.6:
        if t > T_LATE - 0.1: bubble(c, 340, 380, 'Late again?!', (t - T_LATE + 0.1) * 1.3, 1.0, (1, 1), 62)
        if t > T_POTS - 0.1:
            k = ease((t - T_POTS + 0.1) * 3)
            for i in range(3): pot(c, 700 + i * 90 - 90, 520 - i * 18, 0.9 * k)
        if t > T_EASTER - 0.05: stamp(c, 540, 760, t - T_EASTER, 'UNTIL EASTER', 0.8, '#d33a35', -0.08, 560)
    if 18.6 <= t < 20.15: bulb(c, 540, 380, (t - T_BUILDS + 0.15), 1.1)
    if 28.35 <= t < 30.95 and t > T_TWO2 - 0.3: clock(c, 820, 420, (t - T_TWO2 + 0.3) * 1.4, '2:00 AM', 0.9)
    if 28.35 <= t < 30.95: stamp(c, 260, 330, t - 28.5, 'NIGHT 1', 0.8, '#3a4a8a', -0.1, 360)
    if 30.95 <= t < 32.65 and t > T_FIRST2 - 0.1: stamp(c, 540, 420, t - T_FIRST2, '1ST!', 0.9, '#2e7d4a', -0.1, 300)
    if 32.65 <= t < 34.05: qmark(c, 720, 480, (t - 32.9) * 1.6, 1.2)
    if 34.05 <= t < 37.45: stamp(c, 260, 330, t - 34.2, 'NIGHT 2', 0.8, '#3a4a8a', -0.1, 360)
    if 37.45 <= t < 39.3: stamp(c, 540, 520, t - 37.6, 'NIGHT 3', 1.0, '#3a4a8a', -0.1, 420)
    if 39.3 <= t < 43.3 and t > T_TEN2 - 0.3: clock(c, 800, 420, (t - T_TEN2 + 0.3) * 1.4, '10:00 PM', 0.9)
    if 43.3 <= t < 48.85 and t > T_SNAPS - 0.05 and t < T_SNAPS + 1.0: stamp(c, 540, 380, t - T_SNAPS, 'SNAP!', 0.9, '#d33a35', -0.12, 320)
    if 48.85 <= t < 51.0 and t > T_TROUBLE - 0.2: qmark(c, 760, 520, (t - T_TROUBLE + 0.2) * 1.6, 1.3)
    if 51.0 <= t < 55.55 and t > T_OVER - 0.1: bubble(c, 330, 420, 'I OVERSLEPT!', (t - T_OVER + 0.1) * 1.3, 1.0, (1, 1), 60)
    if 58.45 <= t < 61.45 and t > T_TEN3 - 0.3: clock(c, 540, 1000, (t - T_TEN3 + 0.3) * 1.4, '10:00 PM', 0.9)
    if 61.45 <= t < 63.95 and t > T_HOURS - 0.2: stamp(c, 540, 380, t - T_HOURS + 0.2, '3 HOURS', 0.9, '#3a4a8a', -0.08, 400)
