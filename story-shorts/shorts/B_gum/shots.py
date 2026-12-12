# Short B: why Singapore banned chewing gum.
import math, os
import cairocffi as cairo
from core import Shot, Actor, ease, scale_of
from chars import fig, stamp, bubble, qmark, cross_icon, panel, sparkle, shout_lines, newspaper, rrect, fill_stroke, hexc, col, text, INK
from act import person, words

HERE = os.path.dirname(os.path.abspath(__file__))
wt = words(HERE)
END = 74.5
EMPH = {'gum', 'billions', 'clean', 'fast', 'nothing', 'pink', 'freeze', 'bans', 'wait', 'never', 'selling', 'fine', 'medical', 'reasons', 'weird'}
T_BUY, T_1991, T_SHINY, T_CLEAN, T_FAST, T_PERF = wt('buy'), wt('1991'), wt('shiny'), wt('Clean'), wt('fast'), wt('perfectly')
T_NOTHING, T_SENSOR, T_FREEZE = wt('Nothing'), wt('sensor'), wt('freeze')
T_KEY, T_LIFT, T_BUS, T_JAN, T_CHEW = wt('keyholes'), wt('lift'), wt('bus'), wt('January'), wt('chewing')
T_YOU2, T_WAIT, T_NEVER, T_SELL, T_SHOPS, T_FINE = wt("You", 2), wt('Wait'), wt('never'), wt('Selling'), wt('Shops'), wt('fine')
T_DCLOSE, T_LEAVE, T_RIGHT, T_ONE, T_2004, T_NIC, T_LEANS, T_PACK = wt('Doors', 3), wt('leave'), wt('Right', 3), wt('one', 2), wt('2004'), wt('nicotine'), wt('leans'), wt('pack')

# ---------------- train state ----------------
def train_state(t):
    o = dict(tx=0.0, door=1.0, gum=False, stuck=False)
    if 7.3 <= t < 9.95: o['tx'] = 70 * (1 - ease((t - 7.3) / 2.5) ** 0.5) if t < 9.8 else 0; o['door'] = 0.0
    if 13.75 <= t < 17.5:
        o['tx'] = 70 * (1 - min(1, (t - 13.85) / 1.9)) ** 2 if t > 13.85 else 70
        o['door'] = ease((t - 15.85) / 0.35)
        if t > 16.85: o['stuck'] = True
    if 17.5 <= t < 30.1: o['stuck'] = True
    if 12.1 <= t < 13.75: o['door'] = 1.0 - 0.75 * ease((t - 12.4) / 0.4); o['jit'] = 0.4 if t > 12.8 else 0
    if t < 30.1: o['gum'] = t > 1.05
    if 55.9 <= t < 59.35:
        o['door'] = 1 - ease((t - T_DCLOSE) / 0.45)
        if t > T_LEAVE: o['tx'] = -9 * (t - T_LEAVE) ** 2
    return o

def scene_opts(t):
    o = train_state(t)
    o['spots'] = 30.0 < t < 38.0 or 48.4 < t < 50.6
    o['cleared'] = t > T_SHOPS + 0.6
    o['nic'] = t > T_NIC - 0.1
    o['flash'] = 60 * max(0.0, 1 - abs(((t - 38.0) % 0.9) - 0.05) / 0.05) if 37.7 <= t < 44.8 else 0
    return o

def V(*a): return a
GUMP = lambda t: (2.5 - (train_state(t)['door'] * 0.7 if not train_state(t)['stuck'] else 0.1), 2.25, -0.12)

SHOTS = [
    Shot(0.0, 2.35, [(0.0, (5.6, 2.1, 3.4), (2.5, 1.95, -0.2), 46), (2.35, (5.0, 2.1, 2.9), (2.3, 2.0, -0.2), 44)], name='hook'),
    Shot(2.35, 4.7, [(2.35, (1.6, 2.5, 8.6), (1.6, 1.9, 0.0), 56), (4.7, (1.6, 2.4, 7.4), (1.8, 1.95, 0.0), 50)], name='stuckwide'),
    Shot(4.7, 7.3, [(4.7, (-80, 48, 75), (0, 4, 0), 44), (7.3, (-46, 30, 46), (0, 3, 0), 46)], name='drone'),
    Shot(7.3, 9.95, [(7.3, (-12, 2.3, 5.0), (8, 2.3, -1.5), 52), (9.95, (-9, 2.3, 5.4), (4, 2.2, -1.5), 50)], into='dissolve', into_dur=0.35, name='arrive'),
    Shot(9.95, 12.1, [(9.95, (3.6, 2.4, 6.8), (0.6, 2.0, 0.5), 48), (12.1, (3.0, 2.35, 6.0), (0.6, 2.0, 0.5), 44)], name='ontime'),
    Shot(12.1, 13.75, [(12.1, (3.2, 2.3, 3.0), (2.4, 2.05, -0.2), 46), (13.75, (2.9, 2.3, 2.4), (2.4, 2.05, -0.2), 42)], name='weird'),
    Shot(13.75, 17.5, [(13.75, (-8, 2.4, 6.4), (6, 2.0, -1.0), 52), (16.0, (-3, 2.3, 5.0), (3, 2.0, -0.5), 50), (17.5, (1.0, 2.2, 2.8), (2.5, 2.1, -0.2), 44)], name='pullin'),
    Shot(17.5, 19.5, [(17.5, (40.5, 2.7, -1.2), (34.8, 2.5, -1.75), 46), (19.5, (39.3, 2.75, -1.4), (34.8, 2.55, -1.75), 40)], name='driver'),
    Shot(19.5, 21.1, [(19.5, (-2.8, 2.7, 12.5), (-2.8, 1.9, 2.0), 50), (21.1, (-2.8, 2.6, 11.2), (-2.6, 1.95, 2.0), 46)], name='crowd'),
    Shot(21.1, 23.55, [(21.1, (7.0, 3.0, 5.0), (2.6, 2.5, -0.8), 50), (23.55, (5.6, 2.8, 4.0), (2.6, 2.4, -0.8), 46)], name='engineers'),
    Shot(23.55, 26.6, [(23.55, (2.4, 2.3, 1.1), (2.4, 2.25, -0.12), 42), (26.6, (2.4, 2.26, 0.38), (2.4, 2.25, -0.12), 30)], name='blob'),
    Shot(26.6, 30.1, [(26.6, (2.4, 2.26, 0.4), (2.4, 2.25, -0.12), 30), (28.0, (4.0, 2.4, 3.2), (2.4, 2.2, -0.5), 46), (30.1, (-8.0, 4.5, 9.0), (3.0, 2.0, -1.0), 50)], name='freeze'),
    Shot(30.1, 31.55, [(30.1, (-43.0, 0.9, 7.0), (-45.0, 0.0, 2.0), 50), (31.55, (-43.8, 0.7, 5.6), (-45.0, 0.0, 2.0), 48)], name='plaza'),
    Shot(31.55, 35.1, [(31.55, (-41.0, 3.0, 9.0), (-45.0, 0.0, 2.0), 50), (35.1, (-47.0, 3.2, 8.5), (-44.5, 0.0, 2.0), 50)], name='panels'),
    Shot(35.1, 37.7, [(35.1, (-41.8, 1.3, 6.8), (-44.8, 0.6, 3.0), 48), (37.7, (-42.8, 1.2, 5.8), (-44.8, 0.6, 3.0), 42)], into='dissolve', into_dur=0.3, name='cleaner'),
    Shot(37.7, 39.5, [(37.7, (130.0, 1.75, 3.0), (130.0, 1.55, -2.0), 46), (39.5, (130.0, 1.7, 1.6), (130.0, 1.6, -2.0), 40)], name='press'),
    Shot(39.5, 44.8, [(39.5, (131.5, 1.8, 2.6), (130.0, 1.6, -2.0), 52), (44.8, (128.5, 1.9, 2.8), (130.0, 1.6, -2.0), 50)], name='paper'),
    Shot(44.8, 47.0, [(44.8, (-10.0, 2.3, 6.6), (-10.0, 2.0, 1.5), 54), (47.0, (-10.0, 2.25, 5.8), (-10.0, 2.05, 1.5), 48)], name='laugh'),
    Shot(47.0, 48.45, [(47.0, (-10.3, 2.5, 4.8), (-10.3, 2.5, 2.0), 46), (48.45, (-10.3, 2.5, 4.0), (-10.3, 2.5, 2.0), 40)], name='wait'),
    Shot(48.45, 50.6, [(48.45, (-42.5, 1.5, 7.4), (-45.0, 1.2, 3.5), 48), (50.6, (-43.2, 1.5, 6.4), (-45.0, 1.3, 3.5), 42)], name='chew'),
    Shot(50.6, 55.9, [(50.6, (72.8, 1.8, 3.0), (69.6, 1.3, -0.6), 50), (53.4, (71.8, 1.7, 2.4), (69.4, 1.3, -0.8), 46), (55.9, (71.6, 1.75, 2.4), (69.6, 1.45, -1.0), 44)], name='shop'),
    Shot(55.9, 59.35, [(55.9, (12.0, 2.6, 4.6), (2.0, 2.0, -1.0), 50), (59.35, (11.0, 2.8, 4.9), (-2.0, 2.0, -1.0), 54)], into='dissolve', into_dur=0.3, name='leave'),
    Shot(59.35, 61.85, [(59.35, (40, 40, -30), (0, 4, 0), 44), (61.85, (26, 30, -20), (0, 3, 0), 46)], name='today'),
    Shot(61.85, 66.85, [(61.85, (103.4, 1.8, 3.8), (100.0, 1.5, -1.2), 52), (66.85, (101.8, 1.7, 2.6), (100.0, 1.45, -1.2), 46)], into='dissolve', into_dur=0.3, name='pharm'),
    Shot(66.85, 71.95, [(66.85, (97.0, 1.7, 3.6), (100.5, 1.4, -0.5), 52), (71.95, (98.6, 1.65, 2.6), (100.3, 1.5, -0.6), 44)], name='walkup'),
    Shot(71.95, END + 0.1, [(71.95, (100.3, 1.7, 4.4), (100.55, 1.4, -0.6), 50), (END, (100.4, 1.68, 3.9), (100.55, 1.45, -0.6), 47)], name='whisper'),
]
WHIPS = [(2.35, 'h'), (4.7, 'v'), (9.95, 'h'), (12.1, 'l'), (13.75, 'h'), (17.5, 'h'), (19.5, 'l'), (21.1, 'h'), (23.55, 'u'), (30.1, 'v'),
         (37.7, 'h'), (44.8, 'l'), (48.45, 'h'), (50.6, 'h'), (59.35, 'v'), (66.85, 'h'), (71.95, 'l')]
SHAKES = [(1.15, 6), (T_NOTHING, 12), (T_SENSOR, 8), (T_FREEZE, 14), (T_JAN, 10), (T_WAIT, 10), (T_SELL, 10), (T_FINE, 12), (T_LEAVE, 6)]
FLASHES = [(T_FREEZE, 0.15)]
def tint(t): return (0.98, 1.0, 1.02)

# ---------------- 2D props ----------------
def gum_blob(c, x, y, s, k=1.0):
    if k <= 0: return
    c.save(); c.translate(x, y); c.scale(s * k, s * k)
    c.move_to(-30, 0); c.curve_to(-34, -26, -8, -36, 6, -28); c.curve_to(30, -34, 38, -6, 30, 8); c.curve_to(26, 30, -20, 30, -30, 0); c.close_path()
    fill_stroke(c, hexc('#ff8fc0'), 5); col(c, (1, 1, 1, 0.6)); c.arc(-8, -14, 7, 0, 2 * math.pi); c.fill(); c.restore()

def pk_keyhole(c, w, h):
    col(c, hexc('#b88a4a')); c.rectangle(0, 0, w, h); c.fill()
    rrect(c, w * 0.3, h * 0.2, w * 0.4, h * 0.6, 20); fill_stroke(c, hexc('#d8b040'), 6)
    c.arc(w / 2, h * 0.42, 22, 0, 2 * math.pi); col(c, INK + (1,)); c.fill(); c.move_to(w / 2 - 12, h * 0.44); c.line_to(w / 2 + 12, h * 0.44); c.line_to(w / 2 + 8, h * 0.6); c.line_to(w / 2 - 8, h * 0.6); c.close_path(); c.fill()
    gum_blob(c, w / 2 + 6, h * 0.47, 1.1)
def pk_lift(c, w, h):
    col(c, hexc('#a8b0b8')); c.rectangle(0, 0, w, h); c.fill()
    for i in range(4):
        c.arc(w / 2, h * 0.2 + i * h * 0.2, 26, 0, 2 * math.pi); fill_stroke(c, hexc('#e8ecef'), 5); text(c, w / 2, h * 0.2 + i * h * 0.2 + 10, str(4 - i), 28, '#333333')
    gum_blob(c, w / 2 + 4, h * 0.42, 1.0)
def pk_seat(c, w, h):
    col(c, hexc('#3f6fb0')); c.rectangle(0, 0, w, h); c.fill()
    rrect(c, w * 0.1, h * 0.55, w * 0.8, h * 0.18, 12); fill_stroke(c, hexc('#d33a35'), 6)
    col(c, hexc('#2a2a2a')); c.rectangle(w * 0.1, h * 0.73, w * 0.8, h * 0.05); c.fill()
    for dx in (0.3, 0.55, 0.72): gum_blob(c, w * dx, h * 0.8, 0.7)
def pk_skip(c, w, h): pass

def scraper(c, hands, s):
    x, y = hands[1]
    c.move_to(x, y); c.line_to(x + 90 * s, y + 120 * s); col(c, hexc('#7a5230')); c.set_line_width(12 * s); c.stroke()
    rrect(c, x + 70 * s, y + 110 * s, 60 * s, 18 * s, 4 * s); fill_stroke(c, hexc('#b8bcc4'), 4 * s)

def gumpack(c, hands, s):
    x, y = hands[1]
    rrect(c, x - 30 * s, y - 60 * s, 60 * s, 40 * s, 6 * s); fill_stroke(c, hexc('#3fc97a'), 4 * s)

def clock(c, x, y, k, t):
    if k <= 0: return
    sc = 0.5 + 0.5 * ease(k * 3); c.save(); c.translate(x, y); c.scale(sc, sc)
    c.arc(0, 0, 90, 0, 2 * math.pi); fill_stroke(c, hexc('#ffffff'), 10)
    for i in range(12):
        a = i / 12 * 2 * math.pi; c.move_to(math.cos(a) * 70, math.sin(a) * 70); c.line_to(math.cos(a) * 80, math.sin(a) * 80)
    col(c, INK + (1,)); c.set_line_width(6); c.stroke()
    a = -math.pi / 2 + t * 1.2; c.move_to(0, 0); c.line_to(math.cos(a) * 62, math.sin(a) * 62); c.set_line_width(7); c.stroke()
    c.move_to(0, 0); c.line_to(0, -42); c.set_line_width(10); c.stroke(); c.restore()

# ---------------- actors ----------------
def P_(x, y, z): return (x, y, z)
PLAT = 1.1

def actors(t):
    A = []
    st = train_state(t)
    if t < 2.35:  # kid presses gum onto the door edge
        g = GUMP(max(t, 1.06))
        def kw(t_, P, s):
            gx, gy = P[2][0], P[2][1]
            reach = ease((t_ - 0.3) / 0.7)
            hx, hy = P[0][0] + (gx - P[0][0]) * reach + 120 * s * (1 - reach), P[0][1] - 230 * s + (gy - P[0][1] + 230 * s) * reach
            def hold(c, hands, s):
                if t_ < 1.05: gum_blob(c, hands[1][0], hands[1][1] - 10 * s, s * 1.2)
            return dict(fc='sly' if t_ < 1.6 else 'grin', hands=[(P[0][0] - 80 * s, P[0][1] - 140 * s), (hx, hy)], hold=hold, arms_front=True, look=-0.5)
        A.append(person((3.05, PLAT, 0.55), 'kid', kw, extra=[g]))
    if 2.35 <= t < 4.7:
        for x, z, o, f in [(0.0, 1.6, 'commuter', 'angry'), (1.0, 2.8, 'commuter2', 'angry'), (3.3, 1.5, 'official', 'yell'), (2.3, 3.3, 'customer', 'angry')]:
            A.append(person((x, PLAT, z), o, lambda t_, P, s, f=f: dict(fc=f, extra=['vein'] if f != 'angry' else None, flush=0.3 if f == 'yell' else 0)))
    if 9.95 <= t < 12.1:
        A.append(person((0.3, PLAT, 2.4), 'commuter', lambda t_, P, s: dict(fc='happy', hands=[(P[0][0] - 70 * s, P[0][1] - 120 * s), (P[0][0] + 40 * s, P[0][1] - 300 * s)])))
        A.append(person((-1.0 + (t - 9.95) * 0.5, PLAT, 1.4), 'commuter2', lambda t_, P, s: dict(fc='happy', walk=t_ * 1.5)))
    if 12.1 <= t < 13.75: pass
    if 13.75 <= t < 17.5:
        for x, z, o in [(4.4, 2.8, 'commuter'), (5.8, 3.6, 'commuter2'), (3.2, 4.0, 'customer')]:
            A.append(person((x, PLAT, z), o, lambda t_, P, s: dict(fc='happy' if t_ < 16.9 else 'puzzled', look=-0.4 if t_ > 16.9 else 0)))
    if 17.5 <= t < 19.5:  # driver in the cab
        q = [(34.84, 3.25, -0.6), (34.84, 3.25, -2.9), (34.84, 2.25, -2.9), (34.84, 2.25, -0.6)]
        def kw(t_, P, s):
            fc = 'determined' if t_ < T_NOTHING else 'shock'
            push = 1 if (t_ % 0.5) < 0.25 and t_ < T_NOTHING else 0
            return dict(fc=fc, legs=False, hands=[(P[0][0] - 90 * s, P[0][1] - 130 * s), (P[0][0] + 120 * s, P[0][1] - 150 * s - push * 25 * s)], extra=['sweat'] if t_ > T_NOTHING else None)
        A.append(person((34.4, 1.3, -1.75), 'driver', kw, shadow=False, clip=q))
    if 19.5 <= t < 21.1:
        for i, (x, z, o) in enumerate([(-6.0, 2.0, 'commuter'), (-4.4, 3.2, 'commuter2'), (-2.6, 1.8, 'customer'), (-1.0, 3.0, 'official'), (0.6, 2.2, 'kid'), (-3.6, 4.6, 'dealer4'), (-0.2, 4.4, 'commuter')]):
            A.append(person((x, PLAT, z), o, lambda t_, P, s, i=i: dict(fc=['angry', 'puzzled', 'angry', 'yell', 'sad', 'angry', 'puzzled'][i], blink_seed=i,
                                                                      hands=[(P[0][0] - 80 * s, P[0][1] - 120 * s), (P[0][0] + 30 * s, P[0][1] - 290 * s)] if i % 2 == 0 else None)))
    if 21.1 <= t < 23.55:
        A.append(person((3.4, PLAT, 0.7), 'engineer', lambda t_, P, s: dict(fc='puzzled' if t_ < 22.9 else 'shock', hip=(P[0][0], P[0][1] - 70 * s),
                                                                        feet=[(P[0][0] - 60 * s, P[0][1]), (P[0][0] + 80 * s, P[0][1])], hands=[(P[0][0] - 140 * s, P[0][1] - 260 * s), (P[0][0] + 60 * s, P[0][1] - 150 * s)], look=-0.6)))
        A.append(person((1.6, 3.7, -1.6), 'engineer2', lambda t_, P, s: dict(fc='determined', hip=(P[0][0], P[0][1] - 40 * s), lean=0.4, bob=False,
                                                                         feet=[(P[0][0] - 120 * s, P[0][1]), (P[0][0] + 60 * s, P[0][1])], hands=[(P[0][0] + 120 * s, P[0][1] - 20 * s), (P[0][0] + 220 * s, P[0][1] - 40 * s)]), shadow=False))
    if 26.6 <= t < 30.1 and t > 27.6:
        A.append(person((5.2, PLAT, 2.4), 'kid', lambda t_, P, s: dict(fc='sly' if t_ < T_FREEZE else 'grin', look=-0.5)))
    if 23.55 <= t < 30.1 and t < 29.0 and t > T_SENSOR - 0.05:
        def ring(c, P, t_):
            k = ease((t_ - T_SENSOR) / 0.4); R = abs(P[1][0] - P[0][0]) * 2.2 + 30
            col(c, hexc('#ff3b30', 0.95)); c.set_line_width(12); c.arc(P[0][0], P[0][1], R, -math.pi / 2, -math.pi / 2 + 2 * math.pi * k); c.stroke()
        g = GUMP(t); A.append(Actor([g, (g[0] + 0.06, g[1], g[2])], ring, layer=5))
    if 31.55 <= t < 35.1:
        A.append(person((-46.6 + (t - 31.55) * 0.5, 0.02, 1.0), 'customer', lambda t_, P, s: dict(fc='puzzled', walk=t_ * 1.4)))
    if 35.1 <= t < 37.7:
        def kw(t_, P, s):
            sx = math.sin(t_ * 9) * 30 * s
            return dict(fc='angry' if t_ < 36.6 else 'sad', hip=(P[0][0], P[0][1] - 80 * s), lean=0.35, bob=False, extra=['sweat'],
                        feet=[(P[0][0] - 80 * s, P[0][1]), (P[0][0] + 70 * s, P[0][1])], hands=[(P[0][0] + 60 * s + sx, P[0][1] - 110 * s), (P[0][0] + 130 * s + sx, P[0][1] - 90 * s)], hold=scraper)
        A.append(person((-45.3, 0.02, 3.2), 'cleaner', kw))
    if 37.7 <= t < 44.8:
        cut = [(129.5, 1.16, -1.5), (130.5, 1.16, -1.5)]
        A.append(person((130.0, 0.0, -2.3), 'official', lambda t_, P, s: dict(fc='determined' if t_ < 41 else 'smug', hands=[(P[0][0] - 90 * s, P[0][1] - 260 * s), (P[0][0] + 90 * s, P[0][1] - 260 * s)]), cut=cut, shadow=False))
    if 44.8 <= t < 48.45:
        def kw(i):
            def f(t_, P, s):
                if i == 0:
                    fc = 'happy' if t_ < T_YOU2 else ('yell' if t_ < T_WAIT else ('shock' if t_ < T_WAIT + 0.35 else 'puzzled'))
                    hands = [(P[0][0] - 150 * s, P[0][1] - 300 * s), (P[0][0] + 150 * s, P[0][1] - 300 * s)] if t_ < T_WAIT else None
                    return dict(fc=fc, hands=hands, extra=['sweat'] if t_ > T_WAIT else None, bob=t_ < T_WAIT)
                return dict(fc='happy' if (t_ + i) % 0.6 < 0.3 else 'grin', blink_seed=i)
            return f
        for i, (x, z, o) in enumerate([(-10.3, 2.0, 'commuter'), (-11.6, 3.2, 'commuter2'), (-8.9, 3.1, 'kid'), (-12.8, 2.2, 'dealer4')]):
            A.append(person((x, PLAT, z), o, kw(i)))
    if 48.45 <= t < 50.6:
        def kw(t_, P, s):
            def d(c, P, s):
                x, y = P[0][0], P[0][1]
                hd = fig(c, x, y, s, 'kid', 'happy', t_)
                b = 0.5 + 0.5 * math.sin(t_ * 3.0)
                c.arc(hd[0] + 10 * s, hd[1] + 60 * s, (20 + 55 * b) * s, 0, 2 * math.pi); fill_stroke(c, hexc('#ff8fc0', 0.95), 5 * s)
            return d
        A.append(person((-45.0, 0.02, 3.4), 'kid', kw))
    if 50.6 <= t < 55.9:
        cut = [(68.5, 1.1, -0.15), (71.5, 1.1, -0.15)]
        def kw(t_, P, s):
            if t_ < T_SHOPS: return dict(fc='happy')
            if t_ < T_SHOPS + 0.7:
                sw = ease((t_ - T_SHOPS) / 0.6)
                return dict(fc='determined', hands=[(P[0][0] - 220 * s + sw * 200 * s, P[0][1] - 260 * s), (P[0][0] + 100 * s, P[0][1] - 200 * s)])
            return dict(fc='shock' if t_ > T_FINE else 'sad', extra=['sweat'] if t_ > T_FINE else None)
        A.append(person((69.0, 0.0, -1.2), 'shopkeeper', kw, cut=cut, shadow=False))
    if 61.85 <= t < END + 0.2:
        cut = [(98.0, 1.1, -0.2), (102.0, 1.1, -0.2)]
        A.append(person((100.0, 0.0, -1.3), 'pharmacist', lambda t_, P, s: dict(fc='calm' if t_ < T_PACK else 'puzzled', look=0.3 if t_ > 66.85 else 0), cut=cut, shadow=False))
    if 66.85 <= t < END + 0.2:
        u = ease((t - 66.85) / 3.3)
        x = 103.5 - 2.5 * u
        lean = 0.55 * ease((t - T_LEANS) / 0.4)
        A.append(person((x, 0.0, 0.35), 'customer', lambda t_, P, s: dict(fc='sly' if t_ < 71.4 else 'whisper', walk=t_ * 1.4 if t_ < 70.1 else 0, lean=-lean, look=-0.5,
                                                                        hands=[(P[0][0] - 170 * s - lean * 60 * s, P[0][1] - 330 * s - lean * 60 * s), (P[0][0] + 60 * s, P[0][1] - 120 * s)] if t_ > 71.4 else None)))
    return A

def overlays(c, t):
    if 2.35 <= t < 4.7:
        cross_icon(c, 540, 430, (t - T_BUY) * 1.2, 'gum', 1.4)
    if 4.7 <= t < 7.3:
        stamp(c, 540, 470, t - T_1991, '1991', 1.0, '#d33a35', -0.1, 420)
    if 7.3 <= t < 9.95:
        sparkle(c, 760, 760, (t - T_SHINY) / 0.7, 1.6); sparkle(c, 380, 900, (t - T_SHINY - 0.25) / 0.7, 1.2)
    if 9.95 <= t < 12.1:
        for tt, txt, x, y, rr, cc in ((T_CLEAN, 'CLEAN', 300, 380, -0.12, '#2f9a5a'), (T_FAST, 'FAST', 780, 560, 0.1, '#2f7fd5'), (T_PERF, 'ON TIME', 540, 790, -0.06, '#d33a35')):
            stamp(c, x, y, t - tt, txt, 0.8, cc, rr, 460)
    if 12.1 <= t < 13.75: qmark(c, 800, 420, (t - 12.9) * 1.4, 1.0)
    if 17.5 <= t < 19.5 and t > T_NOTHING: stamp(c, 540, 470, t - T_NOTHING, 'NOTHING', 0.9, '#555b66', -0.08, 520)
    if 19.5 <= t < 21.1: clock(c, 820, 330, (t - 19.7), t * 4)
    if 23.55 <= t < 26.6: pass
    if 26.6 <= t < 30.1 and t > T_FREEZE: stamp(c, 540, 450, t - T_FREEZE, 'FROZEN', 1.0, '#2f7fd5', -0.1, 480)
    if 31.55 <= t < 35.1:
        panel(c, 300, 420, 380, 380, (t - T_KEY) * 1.3, pk_keyhole, 1.25, -0.06)
        panel(c, 790, 660, 340, 420, (t - T_LIFT) * 1.3, pk_lift, 1.25, 0.07)
        panel(c, 400, 1000, 460, 300, (t - T_BUS) * 1.3, pk_seat, 1.25, -0.04)
    if 39.5 <= t < 44.8:
        newspaper(c, 540, 470, (t - T_JAN + 0.1) / 1.2, 'GUM BANNED', 'Import and sale outlawed', '3 JANUARY 1992', 1.0)
        cross_icon(c, 820, 1060, (t - T_CHEW) * 1.3, 'gum', 0.95)
    if 44.8 <= t < 47.0 and t > T_YOU2 - 0.1:
        bubble(c, 540, 430, "YOU CAN'T BAN GUM!", (t - T_YOU2 + 0.1) * 1.2, 1.0, (-1, 1), 70)
    if 47.0 <= t < 48.45:
        qmark(c, 830, 470, (t - T_WAIT - 0.2) * 1.4, 1.2)
    if 48.45 <= t < 50.6 and t > T_NEVER: stamp(c, 540, 430, t - T_NEVER, 'NOT A CRIME', 0.8, '#2f9a5a', -0.08, 620)
    if 50.6 <= t < 55.9:
        if t < 51.6: stamp(c, 540, 470, t - T_SELL, 'ILLEGAL', 1.0, '#d33a35', -0.12, 480)
        if t > T_FINE: stamp(c, 540, 470, t - T_FINE, 'FINE', 1.0, '#d33a35', 0.1, 380)
    if 55.9 <= t < 59.35:
        clock(c, 820, 360, (t - 56.0), 0.0)
        if t > T_RIGHT: stamp(c, 540, 1050, t - T_RIGHT, 'ON TIME', 0.9, '#2f9a5a', -0.08, 500)
    if 59.35 <= t < 61.85: stamp(c, 540, 470, t - T_ONE, 'ONE WAY', 0.9, '#2f9a5a', -0.08, 500)
    if 61.85 <= t < 66.85:
        stamp(c, 540, 400, t - T_2004, 'SINCE 2004', 0.8, '#2f9a5a', -0.08, 620)
    if 71.95 <= t:
        bubble(c, 760, 560, 'psst...', (t - 72.0) * 1.3, 0.9, (-1, 1), 60)
