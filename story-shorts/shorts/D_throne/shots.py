# Short D: the rising throne of Constantinople (Liudprand of Cremona, 949).
import math, os
import cairocffi as cairo
from core import Shot, Actor, ease
from chars import fig, stamp, bubble, qmark, sparkle, shout_lines, music_notes, panel, rrect, fill_stroke, hexc, col, text, INK, OUT
from act import person, words

HERE = os.path.dirname(os.path.abspath(__file__))
wt = words(HERE)
END = 60.8
EMPH = {'bowed', 'floating', 'ceiling', 'golden', 'lions', 'roar', 'panic', 'once', 'twice', 'three', 'gone', 'different',
        'wait', 'cheated', 'calm', 'wine', 'fly', 'sing'}
HX = 600.0; TZ = -14.2; DAIS = 0.9; LMAX = 5.4; BY = -6.5
T_BOWED, T_LOOKED, T_FLOAT = wt('bowed'), wt('looked'), wt('floating')
T_949, T_ITAL, T_PALACE, T_MSG, T_KING = wt('949'), wt('Italian'), wt('palace'), wt('message'), wt('king')
T_WALKED, T_SERV, T_TREE, T_BIRDS1, T_LIONS1 = wt('walked'), wt('servants'), wt('tree'), wt('birds'), wt('lions')
T_CLOSER, T_BIRDS2, T_SING, T_TAILS, T_OPEN, T_ROAR = wt('closer'), wt('birds', 2), wt('sing'), wt('tails'), wt('open'), wt('roar')
T_WHOLE, T_PANIC, T_BOWS, T_ONCE, T_TWICE, T_THREE = wt('whole'), wt('panic'), wt('bows'), wt('Once'), wt('Twice'), wt('Three', 2)
T_LIFTS, T_GONE, T_CEIL2, T_DIFF = wt('lifts'), wt('gone'), wt('ceiling', 2), wt('different')
T_WAIT, T_SCARED, T_CHEAT, T_BEFORE, T_SHOW2 = wt('Wait'), wt('scared'), wt('cheated'), wt('Before'), wt('show', 2)
T_K1, T_K2, T_K3, T_BIRDS3, T_LIONS3, T_FLY = wt('knew'), wt('knew', 2), wt('knew', 3), wt('birds', 3), wt('lions', 3), wt('fly')
T_STOOD, T_CALM, T_FIGURE, T_WORKED, T_GUESS = wt('stood'), wt('calm'), wt('figure'), wt('worked'), wt('guess')
T_POWER, T_LIFTED, T_MACHINE, T_PRESS, T_WINE = wt('powerful'), wt('lifted'), wt('machine'), wt('press'), wt('wine')

# ---------------- scene state ----------------
def lift_at(t):
    if t < 4.75: return LMAX                                  # hook: already up
    if t < 31.2: return 0.0
    if t < 54.15: return LMAX * ease((t - 31.2) / 2.0)        # rises while he bows
    return LMAX * ease((t - 54.6) / 5.4)                       # the "best guess" re-run, ends at the top

def scene_opts(t):
    o = {'lift': lift_at(t), 'cut': 54.15 <= t < 57.3}
    if 23.05 <= t < 29.65 or 49.5 <= t < 51.4:
        o['tail'] = 1.0 if t >= T_TAILS - 0.1 or t >= 49.5 else 0.0
        o['roar'] = ease((t - T_OPEN) / 0.3) * (0.75 + 0.25 * math.sin(t * 18)) if t >= T_OPEN - 0.05 and t < 29.65 else 0.0
        if 49.5 <= t < 51.4: o['roar'] = 0.6 + 0.4 * math.sin(t * 16)
    if 21.7 <= t < 29.65 or 45.0 <= t < 51.4: o['sing'] = 1.0
    if 17.45 <= t < 19.85: o['tail'] = 0.25
    return o

# ---------------- shots ----------------
def walk_z(t, t0, z0, v): return z0 - v * max(0, t - t0)
SHOTS = [
    Shot(0.0, 2.55, [(0.0, (602.6, 1.15, -4.4), (599.5, 0.85, -8.5), 50), (2.55, (602.2, 1.1, -5.0), (599.6, 0.9, -8.5), 46)]),
    Shot(2.55, 4.75, [(2.55, (600.6, 1.4, -7.0), (600.0, 2.4, -14.0), 52), (3.6, (600.6, 1.5, -7.2), (600.0, 7.2, -14.2), 50), (4.75, (600.5, 1.6, -7.4), (600.0, 7.6, -14.2), 24)]),
    Shot(4.75, 7.45, [(4.75, (70, 62, 120), (-10, 10, -50), 44), (7.45, (40, 38, 70), (-6, 12, -40), 44)], name='city'),
    Shot(7.45, 10.3, fn=None, name='road'),
    Shot(10.3, 12.5, [(10.3, (0.8, 1.8, 3.6), (0.0, 1.7, -5.5), 50), (12.5, (0.6, 1.75, 2.4), (0.0, 1.7, -5.5), 46)], name='gate'),
    Shot(12.5, 15.1, fn=None, name='enter', into='dissolve', into_dur=0.3),
    Shot(15.1, 17.45, [(15.1, (601.6, 2.2, 0.8), (597.8, 2.4, -5.8), 52), (17.45, (601.2, 2.3, -0.2), (597.4, 2.7, -5.6), 50)]),
    Shot(17.45, 19.85, [(17.45, (600.0, 2.5, 2.0), (600.0, 1.9, -13.4), 40), (19.85, (600.0, 2.35, 0.4), (600.0, 1.9, -13.4), 40)]),
    Shot(19.85, 23.05, [(19.85, (598.8, 2.4, -0.4), (596.5, 3.6, -5.4), 50), (23.05, (598.3, 3.0, -1.4), (596.5, 3.9, -5.5), 44)]),
    Shot(23.05, 26.75, [(23.05, (600.5, 1.8, -6.8), (597.8, 1.6, -12.6), 46), (25.0, (600.0, 1.9, -7.6), (597.7, 1.8, -12.4), 44), (26.75, (599.6, 2.0, -8.2), (597.6, 1.9, -12.2), 42)]),
    Shot(26.75, 29.65, [(26.75, (600.0, 1.6, -0.6), (600.0, 1.5, -8.0), 50), (29.65, (600.0, 1.55, -1.6), (600.0, 1.5, -8.0), 46)]),
    Shot(29.65, 33.3, [(29.65, (602.6, 1.2, -4.4), (599.5, 0.9, -8.5), 50), (33.3, (602.2, 1.15, -5.0), (599.6, 0.95, -8.5), 46)]),
    Shot(33.3, 35.65, [(33.3, (601.0, 1.4, -4.2), (600.2, 1.3, -14.0), 50), (35.65, (600.9, 1.45, -4.8), (600.2, 1.4, -14.0), 46)]),
    Shot(35.65, 38.2, [(35.65, (600.6, 1.7, -8.6), (600.0, 3.0, -14.0), 54), (36.6, (600.6, 1.8, -8.4), (600.0, 7.6, -14.2), 50), (38.2, (600.5, 2.0, -8.2), (600.0, 7.9, -14.2), 30)]),
    Shot(38.2, 40.6, [(38.2, (600.0, 1.75, -4.6), (600.0, 1.45, -8.5), 44), (40.6, (600.0, 1.7, -5.6), (600.0, 1.45, -8.5), 38)]),
    Shot(40.6, 42.4, [(40.6, (601.2, 1.6, -5.4), (600.0, 1.4, -8.5), 46), (42.4, (600.8, 1.6, -5.9), (600.0, 1.4, -8.5), 42)]),
    Shot(42.4, 45.55, [(42.4, (700.0, 1.75, 4.6), (700.0, 1.3, -0.6), 50), (45.55, (700.0, 1.7, 4.0), (700.0, 1.3, -0.6), 48)], name='tavern', into='dissolve', into_dur=0.35),
    Shot(45.55, 49.5, [(45.55, (700.7, 1.75, 4.4), (700.0, 1.7, -0.6), 50), (49.5, (700.5, 1.7, 3.9), (700.0, 1.7, -0.6), 48)], name='tavern'),
    Shot(49.5, 51.4, [(49.5, (600.0, 1.9, -0.8), (600.0, 1.7, -11.0), 50), (51.4, (600.0, 1.85, -1.8), (600.0, 1.7, -11.0), 48)], into='dissolve', into_dur=0.3),
    Shot(51.4, 54.15, [(51.4, (601.2, 0.9, -3.4), (600.2, 3.4, -12.0), 54), (54.15, (601.0, 0.95, -3.9), (600.2, 3.9, -12.0), 50)]),
    Shot(54.15, 57.3, [(54.15, (614.5, -1.0, -10.4), (600.0, -0.6, -14.2), 62), (57.3, (613.5, -0.6, -10.8), (600.0, 0.6, -14.2), 60)], name='cut'),
    Shot(57.3, END + 0.1, [(57.3, (600.0, 1.6, 9.0), (600.0, 4.0, -14.0), 50), (END, (600.0, 2.2, 5.0), (600.0, 6.5, -14.0), 44)]),
]
def road_cam(t):
    z = walk_z(t, 7.45, 34.0, 1.7)
    return (0.7, 1.8, z + 5.2), (0.0, 3.0, -10.0), 46
def enter_cam(t):
    z = walk_z(t, 12.5, 11.0, 1.15)
    return (600.0, 1.75, z - 4.4), (600.0, 1.5, z), 48
SHOTS[3].fn = road_cam
SHOTS[5].fn = enter_cam

WHIPS = [(2.55, 'u'), (4.75, 'v'), (7.45, 'h'), (10.3, 'l'), (15.1, 'h'), (17.45, 'l'), (19.85, 'h'), (23.05, 'l'), (26.75, 'h'),
         (29.65, 'l'), (33.3, 'h'), (35.65, 'u'), (38.2, 'h'), (40.6, 'l'), (51.4, 'h'), (54.15, 'v'), (57.3, 'u')]
SHAKES = [(T_ROAR, 12), (T_PANIC, 8), (T_ONCE, 5), (T_TWICE, 5), (T_THREE, 7), (T_GONE, 8), (T_CHEAT, 8), (T_CALM, 6), (T_WINE, 8)]
FLASHES = [(T_DIFF, 0.12), (T_CHEAT, 0.1)]

def tint(t):
    if 42.4 <= t < 49.5: return (0.94, 0.97, 1.02)    # candle-lit tavern (BGR)
    if 4.75 <= t < 12.5: return (0.92, 0.98, 1.04)     # sunset outside
    return (0.9, 0.97, 1.05)                           # warm gold hall
def grade(out, t):
    return out

# ---------------- props ----------------
def scroll(c, hands, s):
    (ax, ay), (bx, by) = hands; x, y = bx, by - 10 * s
    c.save(); c.translate(x, y); c.rotate(-0.25)
    rrect(c, -22 * s, -110 * s, 44 * s, 150 * s, 10 * s); fill_stroke(c, hexc('#f2e6c4'), 5 * s)
    for yy in (-110, 40): c.save(); c.translate(0, yy * s); c.scale(1, 0.35); c.arc(0, 0, 30 * s, 0, 2 * math.pi); c.restore(); fill_stroke(c, hexc('#c9a050'), 4 * s)
    c.arc(0, 10 * s, 14 * s, 0, 2 * math.pi); fill_stroke(c, hexc('#c0392b'), 3 * s)
    c.restore()
def notebook(c, hands, s):
    (ax, ay), (bx, by) = hands; x, y = (ax + bx) / 2, (ay + by) / 2 - 20 * s
    rrect(c, x - 70 * s, y - 50 * s, 140 * s, 95 * s, 6 * s); fill_stroke(c, hexc('#f2e6c4'), 5 * s)
    col(c, INK + (0.35,))
    for i in range(3): c.rectangle(x - 50 * s, y - 25 * s + i * 22 * s, 100 * s, 7 * s); c.fill()
def checklist(ticks):
    def d(c, w, h):
        col(c, hexc('#f2e6c4')); c.rectangle(0, 0, w, h); c.fill()
        text(c, w / 2, 62, 'THE SHOW', 44, '#5a2a1a', font='DejaVu Serif')
        for i, (lab, k) in enumerate(zip(('BIRDS', 'LIONS', 'FLYING THRONE'), ticks)):
            y = 150 + i * 92
            rrect(c, 40, y - 34, 56, 56, 8); fill_stroke(c, hexc('#ffffff'), 5)
            text(c, 330, y + 4, lab, 44, '#222222')
            if k > 0:
                kk = ease(k * 4); col(c, hexc('#2e9d4a')); c.set_line_width(12); c.set_line_cap(cairo.LINE_CAP_ROUND)
                c.move_to(50, y - 6); c.line_to(50 + 16 * min(1, kk * 2), y - 6 + 18 * min(1, kk * 2))
                if kk > 0.5: c.line_to(66 + 36 * (kk - 0.5) * 2, y + 12 - 52 * (kk - 0.5) * 2)
                c.stroke()
    return d
def wine_press(c, w, h):
    col(c, hexc('#efe0c0')); c.rectangle(0, 0, w, h); c.fill()
    text(c, w / 2, 58, 'ITALIAN WINE PRESS', 38, '#5a2a1a', font='DejaVu Serif')
    col(c, hexc('#6a4a2a')); c.rectangle(80, 120, 26, 300); c.fill(); c.rectangle(w - 106, 120, 26, 300); c.fill()
    c.rectangle(60, 110, w - 120, 34); c.fill()
    col(c, hexc('#8a5a2a')); c.rectangle(w / 2 - 16, 140, 32, 170); c.fill()
    col(c, hexc('#4a2a10')); c.set_line_width(6)
    for y in range(150, 300, 22): c.move_to(w / 2 - 16, y); c.line_to(w / 2 + 16, y + 11); c.stroke()
    col(c, hexc('#5a3a1a')); c.rectangle(110, 300, w - 220, 26); c.fill()
    col(c, hexc('#6a2a6a'))
    for i in range(14): c.arc(130 + (i % 7) * 46, 352 + (i // 7) * 38, 20, 0, 2 * math.pi); c.fill()
    col(c, hexc('#6a4a2a')); c.rectangle(90, 410, w - 180, 24); c.fill()

# ---------------- actors ----------------
def bow_fig(c, x, y, s, outfit, k, fc, t, dirn=-1):
    o = OUT[outfit]
    if k < 0.03: fig(c, x, y, s, outfit, fc, t); return
    hipx, hipy = x - dirn * 10 * s * k, y - (120 - 62 * k) * s
    sk = o.get('long', o.get('body'))
    c.move_to(hipx - 56 * s, hipy - 8 * s); c.line_to(hipx + 56 * s, hipy - 8 * s)
    c.line_to(hipx + (70 + (80 if dirn > 0 else 0) * k) * s, y - 6 * s); c.line_to(hipx - (70 + (80 if dirn < 0 else 0) * k) * s, y - 6 * s); c.close_path()
    fill_stroke(c, hexc(sk), 7 * s)
    for fx in (-1, 1): c.move_to(hipx - dirn * (60 + fx * 10) * s, y - 4 * s); c.line_to(hipx - dirn * (95 + fx * 10) * s, y - 4 * s); col(c, INK + (1,)); c.set_line_width(16 * s); c.stroke()
    c.save(); c.translate(hipx, hipy); c.rotate(dirn * 1.05 * k)
    fig(c, 0, 120 * s, s, outfit, fc, t, legs=False, bob=False,
        hands=[(-80 * s - 40 * s * k, 120 * s - 20 * s * k), (80 * s - 40 * s * k * 0, 120 * s - 30 * s * k)])
    c.restore()

def bow_k(t, times, down=0.16, up=0.22, hold_until=None):
    """1 = face down. times: when each bow starts going down."""
    k = 0.0
    for i, b in enumerate(times):
        last = i == len(times) - 1
        if t >= b:
            d = t - b
            if d < down: k = ease(d / down)
            elif last and hold_until is not None and t < hold_until: k = 1.0
            elif last and hold_until is not None: k = max(0.0, 1 - ease((t - hold_until) / up))
            elif d < down + up: k = 1 - ease((d - down) / up)
            else: k = 0.0
    return k

def L_bowing(pos, kfn, fcfn, dirn=-1):
    def draw(t_, P, s):
        return lambda c, P_, s_: bow_fig(c, P_[0][0], P_[0][1], s_, 'liudprand', kfn(t_), fcfn(t_), t_, dirn)
    return person(pos, 'liudprand', draw)

def emperor(t, outfit=None, fcfn=None, kw=None):
    lift = lift_at(t)
    o = outfit or ('emperor' if lift < 0.5 else 'emperor2')
    cut = [(HX - 1.2, DAIS + lift + 0.6, TZ + 0.66), (HX + 1.2, DAIS + lift + 0.6, TZ + 0.66)]
    def f(t_, P, s):
        d = dict(fc=fcfn(t_) if fcfn else 'smug', bob=True)
        if kw: d.update(kw(t_, P, s))
        return d
    return person((HX, DAIS + lift + 0.1, TZ + 0.05), o, f, cut=cut, shadow=False)

def wave(P, s, t_, side=1):
    return [(P[0][0] - 80 * s, P[0][1] - 130 * s), (P[0][0] + side * (150 + 25 * math.sin(t_ * 9)) * s, P[0][1] - 360 * s)]

def lion_mouths():
    return [(HX - 2.4, DAIS + 1.12, -11.4), (HX + 2.4, DAIS + 1.12, -11.4)]
def roar_actor(t, k):
    def draw(c, P, t_):
        if k <= 0: return
        for i, p in enumerate(P[:2]):
            if p[2] > 1: continue
            sc = max(0.5, min(2.4, (P[2][1] - P[3][1]) / 140)) if len(P) > 3 else 1.0
            shout_lines(c, p[0], p[1], t_, 0.9 * sc, side=-1 if i == 0 else 1, color=(1, 0.95, 0.7, 0.95))
    pts = lion_mouths() + [(HX, 0.0, -11.4), (HX, 1.0, -11.4)]
    return Actor(pts, draw, layer=5)
def bird_notes(t):
    def draw(c, P, t_):
        sc = max(0.5, min(2.2, (P[2][1] - P[3][1]) / 150))
        for i, p in enumerate(P[:2]):
            if p[2] < 1: music_notes(c, p[0], p[1], t_ + i * 0.4, sc * 1.6)
    pts = [(HX - 4.9, 3.7, -5.3), (HX - 2.6, 4.2, -5.6), (HX - 3.6, 0.0, -5.5), (HX - 3.6, 1.0, -5.5)]
    return Actor(pts, draw, layer=5)

def actors(t):
    A = []
    if t < 2.55:   # hook: bowing three times, then looks up
        k = lambda t_: bow_k(t_, [0.12, 0.5, 0.86], hold_until=1.95)
        A.append(L_bowing((HX, 0, -8.5), k, lambda t_: 'calm' if t_ < 2.0 else 'shock', dirn=-1))
        A.append(emperor(t, 'emperor2'))
    if 2.55 <= t < 4.75:
        A.append(emperor(t, 'emperor2', lambda t_: 'smug', lambda t_, P, s: dict(hands=wave(P, s, t_))))
    if 7.45 <= t < 10.3:
        z = walk_z(t, 7.45, 34.0, 1.7)
        A.append(person((0.0, 0.0, z), 'liudprand', lambda t_, P, s: dict(fc='happy' if t_ < T_PALACE else 'determined', walk=t_ * 1.7,
                                                                       hold=scroll, hands=[(P[0][0] - 80 * s, P[0][1] - 120 * s), (P[0][0] + 95 * s, P[0][1] - 150 * s)])))
    if 10.3 <= t < 12.5:
        A.append(person((0.0, 0.0, -2.4), 'liudprand', lambda t_, P, s: dict(fc='smug' if t_ < T_KING else 'grin', hold=scroll,
                                                                           hands=[(P[0][0] - 80 * s, P[0][1] - 120 * s), (P[0][0] + 110 * s, P[0][1] - 330 * s)])))
        g = dict(body='#9a2a2a', shirt='tunic', trim='#e8b83a', hat='hardhat', beard='#3a2a1a', long='#9a2a2a')
        for x in (-1.7, 1.7): A.append(person((x, 0.0, -6.0), g, lambda t_, P, s: dict(fc='puzzled' if t_ < T_MSG else 'calm', look=0.4 if P[0][0] < 540 else -0.4)))
    if 12.5 <= t < 17.45:
        z = walk_z(t, 12.5, 11.0, 1.15) if t < 15.1 else -3.9 - 0.5 * (t - 15.1)
        x0 = HX if t < 15.1 else HX - 1.3
        L = (x0, 0.0, z); E1 = (x0 - 0.85, 0.0, z + 0.1); E2 = (x0 + 0.85, 0.0, z + 0.1)
        A.append(person(E1, 'eunuch1', lambda t_, P, s: dict(fc='calm', walk=t_ * 1.6, hands=[(P[0][0] - 80 * s, P[0][1] - 120 * s), (P[0][0] + 110 * s, P[0][1] - 280 * s)])))
        A.append(person(E2, 'eunuch2', lambda t_, P, s: dict(fc='calm', walk=t_ * 1.6 + 0.5, hands=[(P[0][0] - 110 * s, P[0][1] - 280 * s), (P[0][0] + 80 * s, P[0][1] - 120 * s)])))
        A.append(person(L, 'liudprand', lambda t_, P, s: dict(fc='happy' if t_ < T_TREE else 'grin', walk=t_ * 1.6 + 0.25, look=-0.5 if t_ > 15.1 else 0,
                                                            hands=[(P[0][0] - 130 * s, P[0][1] - 290 * s), (P[0][0] + 130 * s, P[0][1] - 290 * s)])))
    if 17.45 <= t < 19.85:
        A.append(emperor(t, 'emperor', lambda t_: 'smug'))
    if 19.85 <= t < 23.05:
        if t >= T_BIRDS2 - 0.15: A.append(bird_notes(t))
    if 23.05 <= t < 26.75:
        A.append(roar_actor(t, 1.0 if t >= T_ROAR - 0.05 else 0.0))
    if 26.75 <= t < 29.65:
        for x, o, fc0 in [(HX - 1.05, 'envoy1', 'shock'), (HX, 'envoy2', 'yell'), (HX + 1.05, 'envoy3', 'shock')]:
            if o == 'envoy3':
                def drawf(t_, P, s, o=o):
                    k = ease((t_ - T_PANIC) / 0.35) if t_ > T_PANIC else 0
                    def d(c, P_, s_):
                        c.save(); c.translate(P_[0][0], P_[0][1]); c.rotate(1.35 * k); fig(c, 0, 0, s_, o, 'sleep' if k > 0.5 else 'shock', t_, extra=['sweat'], bob=k < 0.1); c.restore()
                    return d
                A.append(person((x, 0.0, -8.0), o, drawf))
            else:
                A.append(person((x, 0.0, -8.0), o, lambda t_, P, s, fc0=fc0: dict(fc=fc0, extra=['sweat'], hands=[(P[0][0] - 120 * s, P[0][1] - 330 * s), (P[0][0] + 120 * s, P[0][1] - 330 * s)])))
        A.append(roar_actor(t, 1.0))
    if 29.65 <= t < 33.3:
        k = lambda t_: bow_k(t_, [30.25, T_ONCE - 0.1, T_TWICE - 0.1, T_THREE - 0.1], hold_until=33.6)
        A.append(L_bowing((HX, 0, -8.5), k, lambda t_: 'calm', dirn=-1))
        A.append(emperor(t))
    if 33.3 <= t < 35.65:
        k = lambda t_: 1 - ease((t_ - T_LIFTS) / 0.3) if t_ > T_LIFTS else 1.0
        A.append(L_bowing((HX + 0.7, 0, -8.2), k, lambda t_: 'calm' if t_ < T_GONE - 0.2 else 'shock', dirn=-1))
    if 35.65 <= t < 38.2:
        A.append(emperor(t, 'emperor2', lambda t_: 'smug' if t_ < T_DIFF else 'grin', lambda t_, P, s: dict(hands=wave(P, s, t_))))
    if 38.2 <= t < 42.4:
        A.append(person((HX, 0, -8.5), 'liudprand', lambda t_, P, s: dict(fc='calm' if t_ < 40.6 else ('sly' if t_ < T_CHEAT else 'grin'), look=0.3 if t_ < 40 else 0,
                                                                         hands=[(P[0][0] - 90 * s, P[0][1] - 140 * s), (P[0][0] + 90 * s, P[0][1] - 140 * s)] if t_ < 40.6 else None)))
    if 42.4 <= t < 49.5:
        A.append(person((700.0, 0.0, -0.05), 'liudprand', lambda t_, P, s: dict(fc='happy' if t_ < 45.6 else 'smug', hold=notebook, arms_front=True,
                                                                              hands=[(P[0][0] - 70 * s, P[0][1] - 190 * s), (P[0][0] + 70 * s, P[0][1] - 190 * s)]),
                        cut=[(698.5, 0.92, -0.05), (701.5, 0.92, -0.05)], shadow=False))
        for x, o in ((699.05, 'oldenvoy1'), (700.95, 'oldenvoy2')):
            A.append(person((x, 0.0, -1.3), o, lambda t_, P, s, x=x: dict(fc='yell' if (t_ * 2 + x) % 2 < 1 else 'grin',
                                                                        hands=[(P[0][0] - (150 + 40 * math.sin(t_ * 7 + x)) * s, P[0][1] - 330 * s), (P[0][0] + (150 + 40 * math.sin(t_ * 6 + x)) * s, P[0][1] - 330 * s)]),
                            cut=[(697, 0.92, -0.6 + 0.0), (703, 0.92, -0.6 + 0.0)], shadow=False))
    if 49.5 <= t < 51.4:
        A.append(person((HX, 0, -6.4), 'liudprand', lambda t_, P, s: dict(fc='calm' if t_ < T_CALM else 'smug', hands=[(P[0][0] - 40 * s, P[0][1] - 150 * s), (P[0][0] + 40 * s, P[0][1] - 150 * s)], arms_front=True)))
        for x, o in ((HX - 1.0, 'eunuch1'), (HX + 1.0, 'eunuch2')):
            A.append(person((x, 0, -6.9), o, lambda t_, P, s: dict(fc='shock', extra=['sweat'], hands=[(P[0][0] - 60 * s, P[0][1] - 300 * s), (P[0][0] + 60 * s, P[0][1] - 300 * s)], arms_front=True)))
        A.append(roar_actor(t, 1.0))
        A.append(emperor(t, 'emperor', lambda t_: 'puzzled'))
    if 51.4 <= t < 54.15:
        A.append(person((HX + 0.5, 0, -6.4), 'liudprand', lambda t_, P, s: dict(fc='puzzled', look=-0.4, hands=[(P[0][0] - 80 * s, P[0][1] - 120 * s), (P[0][0] + 60 * s, P[0][1] - 300 * s)])))
        A.append(emperor(t, 'emperor2', lambda t_: 'smug'))
    if 54.15 <= t < 57.3:
        A.append(emperor(t, 'emperor2', lambda t_: 'smug' if t_ < 55.5 else 'grin'))
        for x, z, ph in ((HX - 2.2, -13.0, 0.0), (HX + 2.0, -15.4, 0.5)):
            A.append(person((x, BY, z), 'worker', lambda t_, P, s, ph=ph: dict(fc='angry' if ph else 'determined', walk=t_ * 1.4 + ph, extra=['sweat'],
                                                                          hands=[(P[0][0] - 130 * s, P[0][1] - 250 * s), (P[0][0] - 60 * s, P[0][1] - 230 * s)])))
    if t >= 57.3:
        A.append(emperor(t, 'emperor2', lambda t_: 'smug' if t_ < T_WINE else 'grin', lambda t_, P, s: dict(hands=wave(P, s, t_))))
        A.append(person((HX + 0.6, 0, -6.0), 'liudprand', lambda t_, P, s: dict(fc='puzzled' if t_ < T_MACHINE else 'smug', look=-0.4)))
    return A

def overlays(c, t):
    if 0.9 <= t < 2.55:
        n = 1 + (t >= 0.5 - 0.0) + 0
    if 4.75 <= t < 7.45: stamp(c, 540, 520, t - T_949, '949 AD', 1.0, '#7a3a8a', -0.1, 460)
    if 12.5 <= t < 15.1 and t > T_SERV: pass
    if 17.45 <= t < 19.85 and t > T_LIONS1 - 0.1: sparkle(c, 300, 900, (t - T_LIONS1) * 1.5, 1.2); sparkle(c, 780, 900, (t - T_LIONS1 - 0.15) * 1.5, 1.2)
    if 26.75 <= t < 29.65 and t > T_PANIC - 0.1: stamp(c, 540, 420, t - T_PANIC, 'PANIC!', 0.9, '#d33a35', -0.1, 440)
    if 29.65 <= t < 33.3:
        for i, (tt, lab) in enumerate(((T_ONCE, '1'), (T_TWICE, '2'), (T_THREE, '3'))):
            if t > tt - 0.05: stamp(c, 330 + i * 210, 470, t - tt, lab, 1.0, '#7a3a8a', (-0.12, 0.05, 0.14)[i], 150)
    if 33.3 <= t < 35.65 and t > T_GONE - 0.1: qmark(c, 640, 520, (t - T_GONE) * 1.6, 1.3)
    if 35.65 <= t < 38.2 and t > T_DIFF - 0.05: sparkle(c, 540, 330, (t - T_DIFF) * 1.2, 1.6)
    if 38.2 <= t < 40.6 and t > T_SCARED - 0.1: qmark(c, 760, 430, (t - T_SCARED) * 1.6, 1.2)
    if 40.6 <= t < 42.4 and t > T_CHEAT - 0.05: stamp(c, 540, 420, t - T_CHEAT, 'CHEATED', 0.85, '#d33a35', -0.1, 440)
    if 45.55 <= t < 49.5:
        ticks = [max(0, t - x) for x in (T_BIRDS3, T_LIONS3, T_FLY)]
        panel(c, 540, 420, 600, 400, (t - 45.6) * 1.4, checklist(ticks), 1.0, -0.03)
    if 49.5 <= t < 51.4 and t > T_CALM - 0.1: stamp(c, 540, 380, t - T_CALM, 'TOTALLY CALM', 0.8, '#2e7d4a', -0.08, 600)
    if 51.4 <= t < 54.15 and t > T_FIGURE - 0.1: qmark(c, 700, 620, (t - T_FIGURE) * 1.6, 1.4)
    if 54.15 <= t < 57.3 and t > T_GUESS - 0.1: bubble(c, 300, 330, 'best guess:', (t - T_GUESS + 0.1) * 1.3, 1.0, (1, 1), 56)
    if t >= 57.3 and t > T_MACHINE - 0.1: panel(c, 540, 980, 520, 460, (t - T_MACHINE + 0.1) * 1.3, wine_press, 0.8, 0.04)
