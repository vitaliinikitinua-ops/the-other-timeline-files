# Short A: "He mowed his lawn on a Sunday morning" - shot list, actors and overlays.
import math, json, os
from core import Shot, Actor, ease, scale_of
from chars import fig, stamp, bubble, qmark, music_notes, zzz, cross_icon, panel, dog, sparkle, shout_lines, rrect, fill_stroke, hexc, col, text, INK
import cairocffi as cairo

HERE = os.path.dirname(os.path.abspath(__file__))
WD = json.load(open(os.path.join(HERE, 'words.json')))
def wt(word, n=1):
    k = 0
    for w, s, e in WD:
        if w.strip(',.?!"“”').lower() == word.lower():
            k += 1
            if k == n: return s
    raise KeyError(word)

END = 82.6
EMPH = {'sunday', 'fine', 'rest', 'noise', 'thousands', 'closed', 'quiet', 'nothing', 'sonntag', 'clink', 'crash', 'smash'}
T_CORD, T_FLIES, T_ES1 = wt('cord'), wt('flies'), wt('Es')
T_CLINK, T_CRASH, T_SMASH = wt('Clink'), wt('Crash'), wt('Smash')
T_FINE, T_REST, T_LAWNM, T_THOU = wt('fine'), wt('rest'), wt('lawnmowers'), wt('thousands')
T_DRILL, T_HAMMER, T_CORD2, T_WIN2, T_ES2 = wt('drilling'), wt('hammering'), wt('cord', 2), wt('window', 2), wt('Es', 2)
T_NODS, T_BANK = wt('nods'), wt('robbed')

def V(a, b, u): return tuple(a[i] + (b[i] - a[i]) * u for i in range(3))

# ---------------- shots ----------------
GUY0 = (-2.6, 0, -7.7)
SHOTS = [
    Shot(0.0, 2.3, [(0.0, (-5.4, 1.1, -5.9), (-1.6, 1.0, -7.7), 50), (2.3, (-3.9, 1.15, -6.1), (-0.9, 1.05, -7.7), 46)], name='hook'),
    Shot(2.3, 4.1, [(2.3, (2.0, 3.0, -1.6), (2.0, 3.9, 6.4), 56), (4.1, (2.0, 3.3, -0.4), (2.0, 4.0, 6.4), 50)], name='neigh'),
    Shot(4.1, 7.1, [(4.1, (38, 44, -46), (2, 0, 2), 42), (7.1, (16, 26, -30), (0, 0, 0), 46)], name='drone'),
    Shot(7.1, 10.0, [(7.1, (-7.5, 1.65, -2.2), (-4.5, 1.6, 5.0), 50), (10.0, (1.5, 1.65, -2.2), (3.0, 1.8, 5.0), 50)], into='dissolve', into_dur=0.35, name='dolly'),
    Shot(10.0, 13.4, [(10.0, (2.6, 1.2, -5.9), (-0.9, 1.0, -7.8), 48), (13.4, (1.8, 1.15, -6.0), (-0.9, 0.95, -7.8), 42)], name='cord'),
    Shot(13.4, 15.2, [(13.4, (4.0, 4.3, 2.4), (4.0, 4.6, 6.4), 40), (15.2, (4.0, 4.45, 3.1), (4.0, 4.6, 6.4), 36)], name='cur1'),
    Shot(15.2, 16.1, [(15.2, (-9.5, 4.3, 2.8), (-9.5, 4.6, 6.4), 38), (16.1, (-9.5, 4.4, 3.2), (-9.5, 4.6, 6.4), 36)], name='cur2'),
    Shot(16.1, 20.0, [(16.1, (0.0, 3.9, 1.4), (0.0, 4.5, 6.4), 40), (18.6, (0.0, 4.1, 2.6), (0.0, 4.6, 6.4), 36), (20.0, (0.0, 4.3, 3.4), (0.0, 4.7, 6.4), 32)], name='becker'),
    Shot(20.0, 23.4, [(20.0, (1.4, 1.35, -5.9), (-1.6, 1.25, -7.8), 44), (23.4, (0.6, 1.4, -6.2), (-1.6, 1.3, -7.8), 38)], name='wave'),
    Shot(23.4, 27.3, fn=None, into='dissolve', into_dur=0.3, name='walk'),
    Shot(27.3, 28.7, [(27.3, (-23.2, 1.9, 0.0), (-22.8, 1.1, -3.9), 50), (28.7, (-23.1, 1.85, -0.7), (-22.8, 1.1, -3.9), 45)], name='clink'),
    Shot(28.7, 33.1, [(28.7, (-20.85, 1.5, 4.4), (-20.85, 0.75, -3.8), 50), (30.8, (-20.85, 1.5, 3.9), (-20.85, 0.75, -3.8), 50), (33.1, (-19.5, 1.5, -0.4), (-19.3, 1.35, -3.9), 40)], mode='step', name='dogman'),
    Shot(33.1, 37.1, [(33.1, (1.0, 1.5, -1.2), (2.0, 1.2, -5.0), 46), (37.1, (1.6, 1.5, -2.2), (2.2, 1.3, -5.0), 42)], name='mail'),
    Shot(37.1, 39.2, [(37.1, (2.3, 1.45, -1.9), (2.3, 1.45, -4.6), 46), (39.2, (2.3, 1.45, -2.7), (2.3, 1.5, -4.6), 42)], name='what'),
    Shot(39.2, 43.7, [(39.2, (7.75, 1.7, -1.0), (8.0, 16, 40), 46), (43.7, (7.75, 5.5, 2.0), (8.0, 24, 40), 42)], name='church'),
    Shot(43.7, 49.0, [(43.7, (-3, 21, 7), (-1, 0, -6), 46), (49.0, (5, 17, 6), (2, 0, -6.5), 46)], into='dissolve', into_dur=0.35, name='lawns'),
    Shot(49.0, 52.0, [(49.0, (0.4, 1.4, -6.0), (-2.2, 1.35, -7.8), 42), (52.0, (-0.5, 1.45, -6.2), (-2.2, 1.45, -7.8), 34)], name='coins'),
    Shot(52.0, 57.7, [(52.0, (-26.0, 1.5, -1.0), (-24.2, 1.2, -4.2), 46), (54.0, (-23.4, 1.2, -0.6), (-23.4, 0.85, -3.9), 46), (57.7, (-23.4, 1.05, -1.3), (-23.4, 0.8, -3.9), 44)], name='sign'),
    Shot(57.7, 60.65, [(57.7, (-18.0, 1.6, 2.4), (-20.6, 1.5, 6.3), 48), (60.65, (-18.8, 1.55, 3.4), (-20.0, 1.45, 6.3), 40)], into='dissolve', into_dur=0.3, name='bakery'),
    Shot(60.65, 65.15, [(60.65, (34, 26, -34), (0, 4, 8), 44), (65.15, (-26, 30, -38), (0, 2, 6), 44)], name='quiet'),
    Shot(65.15, 66.15, [(65.15, (0.8, 1.4, -5.9), (-1.6, 1.25, -7.8), 46), (66.15, (0.4, 1.4, -6.0), (-1.6, 1.3, -7.8), 42)], name='learns'),
    Shot(66.15, 70.95, [(66.15, (1.2, 1.2, -5.8), (-2.2, 0.85, -7.9), 46), (70.95, (2.6, 2.0, -5.7), (-2.0, 1.0, -7.9), 52)], into='dissolve', into_dur=0.35, name='chair'),
    Shot(70.95, 72.65, [(70.95, (0.0, 4.2, 2.6), (0.0, 4.6, 6.4), 38), (72.65, (0.0, 4.35, 3.2), (0.0, 4.65, 6.4), 35)], name='nod'),
    Shot(72.65, 75.3, [(72.65, (5.2, 1.6, -1.0), (13.0, 1.5, -0.4), 50), (75.3, (6.6, 1.6, -1.0), (13.5, 1.4, -0.6), 46)], name='van'),
    Shot(75.3, 78.7, [(75.3, (17.6, 1.15, -6.0), (13.2, 1.0, -7.8), 46), (78.7, (16.6, 1.05, -6.2), (13.4, 0.95, -7.8), 40)], into='dissolve', into_dur=0.3, name='cord2'),
    Shot(78.7, END + 0.1, [(78.7, (-3.0, 4.3, -5.2), (-3.0, 4.45, -9.0), 40), (80.6, (-3.0, 4.4, -5.8), (-3.0, 4.5, -9.0), 38), (END, (-3.0, 4.45, -6.15), (-3.0, 4.52, -9.0), 37)], name='end'),
]
# tracking walk: camera follows the guy along the north sidewalk
def walk_x(t): return -11.0 - 10.6 * ease((t - 23.4) / 3.9) if t < 27.3 else -21.6
def walk_cam(t):
    x = walk_x(t)
    return (x + 2.0, 1.4, -1.5), (x - 0.3, 1.0, -4.1), 48
SHOTS[9].fn = walk_cam

WHIPS = [(2.3, 'h'), (4.1, 'v'), (13.4, 'h'), (20.0, 'l'), (27.3, 'h'), (28.7, 'l'), (33.1, 'u'), (39.2, 'v'), (49.0, 'h'),
         (52.0, 'l'), (60.65, 'v'), (65.15, 'h'), (70.95, 'u'), (72.65, 'h'), (78.7, 'l')]
SHAKES = [(T_CORD + 0.25, 14), (T_FLIES + 0.15, 16), (T_ES1, 10), (T_CLINK, 8), (T_CRASH, 14), (T_SMASH, 22), (T_FINE, 10),
          (37.16, 8), (T_CORD2 + 0.25, 14), (T_WIN2, 12), (T_ES2, 16)]
FLASHES = [(T_SMASH, 0.12), (T_ES2, 0.1)]

def scene_opts(t):
    o = {'cur': {}, 'open': {}}
    o['cur']['b2'] = ease((t - 14.2) / 0.5)
    o['cur']['c1'] = ease((t - 15.35) / 0.4)
    o['cur']['d1'] = ease((t - 2.4) / 0.6)
    o['cur']['c2'] = ease((t - 2.6) / 0.6)
    o['open']['becker'] = ease((t - T_FLIES) / 0.25) if t < 66 else (1.0 if t >= 70.9 else 0.0)
    o['open']['guy'] = ease((t - T_WIN2) / 0.25)
    o['van'] = t >= 72.0
    return o

def tint(t): return (0.97, 1.0, 1.02)

# ---------------- props ----------------
def mower(c, x, y, s, run=0.0, t=0.0, flip=False, handle=True):
    """2D push mower, x,y ground centre of the deck; handle rises to the -x side (towards the figure) unless flip"""
    d = -1 if not flip else 1
    jx = math.sin(t * 90) * 3 * s * run; jy = math.cos(t * 73) * 2 * s * run
    c.save(); c.translate(x + jx, y + jy)
    if handle:
        c.move_to(d * 40 * s, -70 * s); c.line_to(d * 150 * s, -230 * s); col(c, INK + (1,)); c.set_line_width(12 * s); c.stroke()
        c.move_to(d * 150 * s - 25 * s, -230 * s); c.line_to(d * 150 * s + 25 * s, -230 * s); c.set_line_width(16 * s); c.stroke()
    rrect(c, -110 * s, -95 * s, 220 * s, 70 * s, 26 * s); fill_stroke(c, hexc('#d33a35'), 7 * s)
    rrect(c, -55 * s, -125 * s, 90 * s, 40 * s, 12 * s); fill_stroke(c, hexc('#3a3a42'), 6 * s)
    for wx in (-75, 75):
        c.arc(wx * s, -22 * s, 26 * s, 0, 2 * math.pi); fill_stroke(c, hexc('#222226'), 6 * s)
        c.arc(wx * s, -22 * s, 9 * s, 0, 2 * math.pi); col(c, hexc('#b8bcc4')); c.fill()
    if run > 0:
        col(c, (1, 1, 1, 0.8 * run)); c.set_line_width(6 * s); c.set_line_cap(cairo.LINE_CAP_ROUND)
        for i in range(3):
            ph = (t * 3 + i / 3) % 1
            c.move_to(-130 * s - ph * 60 * s, -60 * s + i * 20 * s); c.line_to(-160 * s - ph * 60 * s, -62 * s + i * 20 * s); c.stroke()
        for i in range(5):  # grass clippings
            ph = (t * 2.3 + i / 5) % 1
            col(c, hexc('#5fae3a', 1 - ph)); c.arc(120 * s + ph * 90 * s, -40 * s - math.sin(ph * 3) * 70 * s + i * 4 * s, 7 * s, 0, 2 * math.pi); c.fill()
    c.restore()

def crate(c, hands, s):
    (ax, ay), (bx, by) = hands
    x, y = (ax + bx) / 2, max(ay, by) - 10 * s
    for i in range(4):
        rrect(c, x - 70 * s + i * 36 * s, y - 120 * s, 24 * s, 80 * s, 10 * s); fill_stroke(c, hexc(['#3f8a4a', '#8a5a2a', '#e8f0e8', '#3f8a4a'][i]), 4 * s)
    rrect(c, x - 90 * s, y - 60 * s, 180 * s, 80 * s, 8 * s); fill_stroke(c, hexc('#e9a13b'), 6 * s)
    col(c, INK + (0.5,)); c.rectangle(x - 70 * s, y - 40 * s, 140 * s, 10 * s); c.fill()

def bottle(c, hands, s):
    x, y = hands[1]
    c.save(); c.translate(x, y); c.rotate(-0.5)
    rrect(c, -14 * s, -110 * s, 28 * s, 90 * s, 10 * s); fill_stroke(c, hexc('#3f8a4a'), 4 * s)
    c.rectangle(-6 * s, -140 * s, 12 * s, 34 * s); fill_stroke(c, hexc('#3f8a4a'), 4 * s)
    c.restore()

def letter(c, hands, s):
    (ax, ay), (bx, by) = hands
    x, y = (ax + bx) / 2, (ay + by) / 2 - 40 * s
    c.save(); c.translate(x, y); c.rotate(-0.06)
    rrect(c, -95 * s, -65 * s, 190 * s, 130 * s, 6 * s); fill_stroke(c, hexc('#fbfaf4'), 5 * s)
    col(c, INK + (0.35,))
    for i in range(4): c.rectangle(-70 * s, -35 * s + i * 22 * s, 140 * s * (0.6 if i == 3 else 1), 7 * s); c.fill()
    col(c, hexc('#d33a35')); c.rectangle(-70 * s, -55 * s, 60 * s, 10 * s); c.fill()
    c.restore()

def boxprop(c, hands, s):
    (ax, ay), (bx, by) = hands
    x, y = (ax + bx) / 2, (ay + by) / 2
    rrect(c, x - 85 * s, y - 120 * s, 170 * s, 130 * s, 6 * s); fill_stroke(c, hexc('#c8a070'), 6 * s)
    col(c, hexc('#b08a5a')); c.rectangle(x - 85 * s, y - 70 * s, 170 * s, 16 * s); c.fill()

def deckchair(c, x, y, s):
    col(c, hexc('#7a5230')); c.set_line_width(12 * s); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.move_to(x - 120 * s, y); c.line_to(x + 60 * s, y - 330 * s); c.stroke()
    c.move_to(x + 110 * s, y); c.line_to(x - 40 * s, y - 170 * s); c.stroke()
    c.move_to(x - 150 * s, y - 175 * s); c.line_to(x + 90 * s, y - 175 * s); c.stroke()
    c.move_to(x + 150 * s, y - 40 * s); c.curve_to(x + 40 * s, y - 70 * s, x - 10 * s, y - 120 * s, x + 50 * s, y - 330 * s)
    c.line_to(x - 20 * s, y - 345 * s); c.curve_to(x - 80 * s, y - 120 * s, x - 10 * s, y - 40 * s, x + 110 * s, y - 10 * s); c.close_path()
    col(c, hexc('#e8eef4')); c.fill_preserve(); c.save(); c.clip()
    col(c, hexc('#3a83c9'))
    for i in range(-6, 8): c.rectangle(x - 200 * s + i * 50 * s, y - 400 * s, 22 * s, 500 * s); c.fill()
    c.restore(); c.move_to(x + 150 * s, y - 40 * s); c.curve_to(x + 40 * s, y - 70 * s, x - 10 * s, y - 120 * s, x + 50 * s, y - 330 * s)
    c.line_to(x - 20 * s, y - 345 * s); c.curve_to(x - 80 * s, y - 120 * s, x - 10 * s, y - 40 * s, x + 110 * s, y - 10 * s); c.close_path()
    col(c, INK + (1,)); c.set_line_width(6 * s); c.stroke()

def birds(c, t, x0, y0, s=1.0):
    col(c, INK + (0.85,)); c.set_line_width(5 * s); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for i in range(4):
        x = x0 + ((t * 70 + i * 160) % 900) * s - 300 * s; y = y0 + math.sin(t * 1.3 + i * 2) * 30 * s + i * 25 * s
        f = math.sin(t * 12 + i) * 14 * s
        c.move_to(x - 22 * s, y - f); c.curve_to(x - 10 * s, y - 12 * s, x - 4 * s, y - 6 * s, x, y); c.curve_to(x + 4 * s, y - 6 * s, x + 10 * s, y - 12 * s, x + 22 * s, y - f); c.stroke()

def coins(c, t, t0):
    u = t - t0
    if u < 0: return
    for i in range(14):
        ph = u * 1.4 - i * 0.07
        if ph < 0: continue
        x = 120 + (i * 137) % 840 + math.sin(i) * 30; y = -80 + ph * ph * 1400 + (i % 3) * 40
        if y > 2000: continue
        c.new_path(); c.save(); c.translate(x, y); c.scale(abs(math.cos(u * 6 + i)) * 0.8 + 0.2, 1)
        c.arc(0, 0, 46, 0, 2 * math.pi); fill_stroke(c, hexc('#f2c23a'), 6); text(c, 0, 17, '€', 50, '#8a6a10'); c.restore()

# ---------------- actor helpers ----------------
def person(pos, outfit, draw_kw, shadow=True, clip=None, layer=0, height=1.75, extra_anchors=()):
    """pos: feet world pos; draw_kw(t, P, s) -> dict for fig (fc etc) or callable doing the drawing"""
    x, y, z = pos
    anchors = [pos, (x, y + 1.75, z)] + list(extra_anchors) + (list(clip) if clip else [])
    def draw(c, P, t):
        s = scale_of(P, 0, 1)
        if clip:
            Q = P[-len(clip):]
            c.move_to(Q[0][0], Q[0][1])
            for q in Q[1:]: c.line_to(q[0], q[1])
            c.close_path(); c.clip()
        kw = draw_kw(t, P, s)
        if callable(kw): kw(c, P, s); return
        fig(c, P[0][0], P[0][1], s, outfit, t=t, **kw)
    return Actor(anchors, draw, shadow=(0, 0.22) if shadow else None, layer=layer)

def winquad(x, y, z, w=1.1, h=1.3, pad=0.02):
    return [(x - w / 2 - pad, y + h / 2 + pad, z), (x + w / 2 + pad, y + h / 2 + pad, z), (x + w / 2 + pad, y - h / 2 - pad, z), (x - w / 2 - pad, y - h / 2 - pad, z)]

def at_window(wx, wy, wz, outfit, fc_fn, extra_fn=None, dx=0.0, dz=0.12, hands_up=None):
    feet = (wx + dx, wy - 1.42, wz + dz)
    def kw(t, P, s):
        fc = fc_fn(t)
        k = {'fc': fc, 'legs': False, 'blink_seed': wx}
        if fc in ('yell', 'angry'): k['extra'] = ['vein']; k['flush'] = 0.5 if fc == 'yell' else 0.25
        if hands_up and hands_up(t):
            hx, hy = P[0][0], P[0][1] - 345 * s
            k['hands'] = [(hx - 150 * s, hy + 30 * s + math.sin(t * 22) * 10 * s), (hx + 150 * s, hy + 30 * s - math.sin(t * 22) * 10 * s)]
        return k
    return person(feet, outfit, kw, shadow=False, clip=winquad(wx, wy, wz + (0.0 if dz > 0 else 0)))

def guy_mowing(t, pos, run, fc='happy', notes=False):
    def kw(t_, P, s):
        def d(c, P, s):
            x, y = P[0][0], P[0][1]
            mower(c, x + 190 * s, y, s, run, t_)
            hx = x + 40 * s
            fig(c, x, y, s, 'newbie', fc, t_, walk=t_ * 1.2 if run else 0, hands=[(x + 40 * s + 20 * s, y - 222 * s), (x + 75 * s, y - 232 * s)], lean=0.08)
            if notes: music_notes(c, x - 120 * s, y - 420 * s, t_, s)
        return d
    return person(pos, 'newbie', kw)

# ---------------- actors per shot ----------------
def actors(t):
    A = []
    # main guy on the lawn
    if t < 2.3:
        x = GUY0[0] + 0.55 * t
        A.append(guy_mowing(t, (x, 0, -7.7), 1.0, 'happy', notes=True))
    if 2.3 <= t < 4.1:  # angry neighbours in their windows
        A.append(at_window(0.0, 4.6, 6.4, 'frau', lambda t: 'angry'))
        A.append(at_window(4.0, 4.6, 6.4, 'commuter2', lambda t: 'angry'))
        A.append(at_window(3.0, 1.8, 6.4, 'official', lambda t: 'angry'))
        A.append(at_window(-9.5, 4.6, 6.4, 'dealer3', lambda t: 'angry'))
    if 7.1 <= t < 10.0:  # polite street
        A.append(person((-1.2, 0.12, 5.0), 'frau', lambda t, P, s: dict(fc='happy', hands=[(P[0][0] - 70 * s, P[0][1] - 230 * s), (P[0][0] + 150 * s, P[0][1] - 420 * s + math.sin(t * 9) * 25 * s)])))
        dx = -9.0 + (t - 7.1) * 0.9
        A.append(person((dx, 0.12, 4.1), 'dogman', lambda t, P, s: dict(fc='happy', walk=t * 1.4)))
        A.append(Actor([(dx + 0.9, 0.12, 4.1), (dx + 0.9, 1.87, 4.1)], lambda c, P, t: dog(c, P[0][0], P[0][1], scale_of(P, 0, 1) * 0.55, t, walk=t * 2)))
        A.append(person((6.5, 0.12, -4.2), 'kid', lambda t, P, s: dict(fc='happy', hands=[(P[0][0] - 80 * s, P[0][1] - 120 * s), (P[0][0] + 150 * s, P[0][1] - 400 * s + math.sin(t * 9) * 25 * s)])))
    if 10.0 <= t < 13.4:  # pulls the cord
        def kw(t_, P, s):
            def d(c, P, s):
                x, y = P[0][0], P[0][1]
                u = ease((t_ - (T_CORD - 0.55)) / 0.55); run = 1.0 if t_ > T_CORD + 0.25 else 0.0
                mower(c, x + 210 * s, y, s, run, t_, handle=True)
                gx, gy = x + 120 * s, y - 120 * s
                hx, hy = gx + (-20 - 180 * u) * s, gy + (0 - 230 * u) * s
                if u < 1: col(c, INK + (1,)); c.set_line_width(3 * s); c.move_to(x + 200 * s, y - 100 * s); c.line_to(hx, hy); c.stroke()
                fc = 'determined' if t_ < T_CORD + 0.2 else 'grin'
                fig(c, x, y, s, 'newbie', fc, t_, hands=[(hx, hy), (x + 60 * s, y - 230 * s)], lean=0.25 - 0.25 * u)
                if t_ < T_CORD: sparkle(c, x - 260 * s, y - 520 * s, ((t_ - 11.2) / 0.8), s)
                if run: shout_lines(c, x + 210 * s, y - 80 * s, t_, s * 1.2, side=1)
            return d
        A.append(person((-1.9, 0, -7.7), 'newbie', kw))
    if 13.4 <= t < 15.2:
        A.append(at_window(4.0, 4.6, 6.4, 'commuter2', lambda t: 'puzzled' if t < 14.6 else 'angry', dx=-0.25))
    if 15.2 <= t < 16.1:
        A.append(at_window(-9.5, 4.6, 6.4, 'dealer3', lambda t: 'angry', dx=0.25))
    if 16.1 <= t < 20.0 or 70.95 <= t < 72.65:
        def fcb(t):
            if t > 70: return 'happy' if t < T_NODS else 'calm'
            return 'shock' if t < T_FLIES + 0.2 else ('angry' if t < T_ES1 - 0.25 else 'yell')
        hu = (lambda t: T_ES1 - 0.2 < t < 20) if t < 30 else None
        bob = 0
        A.append(at_window(0.0, 4.6, 6.4, 'frau', fcb, dz=0.12, hands_up=hu))
        if t > 70: pass
    if 20.0 <= t < 23.4:
        def kw(t_, P, s):
            def d(c, P, s):
                x, y = P[0][0], P[0][1]
                mower(c, x + 210 * s, y, s, 1.0, t_)
                fc = 'happy' if t_ < 21.1 else 'grin'
                fig(c, x, y, s, 'newbie', fc, t_, hands=[(x - 190 * s + math.sin(t_ * 10) * 30 * s, y - 470 * s), (x + 80 * s, y - 230 * s)])
                if t_ > 21.1: sparkle(c, x - 230 * s, y - 520 * s, (t_ - 21.1) / 0.8, s * 1.2)
            return d
        A.append(person((-1.9, 0, -7.7), 'newbie', kw))
    if 23.4 <= t < 27.3:
        x = walk_x(t)
        A.append(person((x, 0.12, -4.0), 'newbie', lambda t_, P, s: dict(fc='happy', walk=t_ * 1.6, hold=crate, arms_front=True,
                                                                            hands=[(P[0][0] - 70 * s, P[0][1] - 140 * s), (P[0][0] + 70 * s, P[0][1] - 140 * s)])))
    if 27.3 <= t < 28.7:
        def kw(t_, P, s):
            fc = 'happy' if t_ < T_CRASH else ('shock' if t_ < T_SMASH else 'shock')
            return dict(fc=fc, hold=bottle, hands=[(P[0][0] + 70 * s, P[0][1] - 130 * s), (P[0][0] - 230 * s, P[0][1] - 330 * s)], extra=['sweat'] if t_ > T_SMASH else None)
        A.append(person((-22.3, 0.12, -3.4), 'newbie', kw))
    if 28.7 <= t < 33.1:
        A.append(person((-22.3, 0.12, -3.6), 'newbie', lambda t_, P, s: dict(fc='grin' if t_ < 30.5 else 'shock', hold=bottle, extra=['sweat'] if t_ > 30.5 else None,
                                                                            hands=[(P[0][0] - 60 * s, P[0][1] - 230 * s), (P[0][0] + 170 * s, P[0][1] - 330 * s)])))
        stop = 29.84
        dx = -17.6 - 1.8 * ease((t - 28.7) / (stop - 28.7))
        wk = 0 if t > stop else t * 1.4
        A.append(person((dx, 0.12, -3.85), 'dogman', lambda t_, P, s: dict(fc='happy' if t_ < stop else ('shock' if t_ < T_BANK else 'angry'), walk=wk, look=-0.6 if t_ > stop else 0,
                                                                         extra=['vein'] if t_ > T_BANK else None)))
        A.append(Actor([(dx + 0.85, 0.12, -3.6), (dx + 0.85, 1.87, -3.6)], lambda c, P, t_: dog(c, P[0][0], P[0][1], scale_of(P, 0, 1) * 0.55, t_, walk=wk * 1.5, fc='shock' if t_ > stop else 'calm', flip=True, bark=1 if t_ > 31.0 and (t_ * 6) % 1 < 0.5 else 0)))
    if 33.1 <= t < 39.2:
        def kw(t_, P, s):
            if t_ < 34.1:
                hands = [(P[0][0] - 70 * s, P[0][1] - 120 * s), (P[0][0] + 170 * s, P[0][1] - 300 * s)]; hold = None; fc = 'happy'
            else:
                hands = [(P[0][0] - 100 * s, P[0][1] - 250 * s), (P[0][0] + 100 * s, P[0][1] - 250 * s)]; hold = letter
                fc = 'puzzled' if t_ < T_FINE else 'shock'
            ex = ['sweat'] if t_ > T_FINE + 0.3 else None
            return dict(fc=fc, hands=hands, hold=hold, extra=ex, flush=0.0, arms_front=hold is not None)
        A.append(person((2.3, 0.12, -4.6), 'newbie', kw))
    if 49.0 <= t < 52.0 or 65.15 <= t < 66.15:
        def kw(t_, P, s):
            def d(c, P, s):
                x, y = P[0][0], P[0][1]
                mower(c, x + 220 * s, y, s, 0.0, t_)
                if t_ < 60:
                    fig(c, x, y, s, 'newbie', 'shock', t_, extra=['sweat'], hands=[(x - 120 * s, y - 380 * s), (x + 120 * s, y - 380 * s)])
                else:
                    nod = math.sin(max(0, t_ - 65.4) * 9) * 0.06
                    fig(c, x, y, s, 'newbie', 'calm', t_, lean=nod)
            return d
        A.append(person((-2.2, 0, -7.8), 'newbie', kw))
    if 52.0 <= t < 57.7 and t > 55.4:
        def ring(c, P, t_):
            k = ease((t_ - 55.4) / 0.5); rx = abs(P[1][0] - P[0][0]) * 1.15
            col(c, hexc('#ff3b30', 0.95)); c.set_line_width(12); c.save(); c.translate(P[0][0], P[0][1]); c.scale(1.0, 0.3)
            c.arc(0, 0, rx, -math.pi / 2, -math.pi / 2 + 2 * math.pi * k); c.restore(); c.stroke()
        A.append(Actor([(-23.4, 0.57, -3.86), (-22.95, 0.57, -3.86)], ring, layer=5))
    if 57.7 <= t < 60.65:
        pass
    if 66.15 <= t < 70.95:
        def kw(t_, P, s):
            def d(c, P, s):
                x, y = P[0][0], P[0][1]
                mower(c, x - 420 * s, y + 10 * s, s * 0.9, 0.0, t_, flip=True)
                c.save(); c.translate(x, 0); c.scale(-1, 1); c.translate(-x, 0); deckchair(c, x, y, s * 1.1); c.restore()
                fig(c, x, y, s, 'newbie', 'sleep' if t_ > 68.6 else 'calm', t_, hip=(x - 10 * s, y - 100 * s), lean=-0.28, bob=False,
                    feet=[(x + 230 * s, y - 10 * s), (x + 280 * s, y)], hands=[(x - 150 * s, y - 300 * s), (x + 80 * s, y - 320 * s)])
                if t_ > 68.6: zzz(c, x + 40 * s, y - 520 * s, t_, s * 1.3)
            return d
        A.append(person((-2.2, 0, -7.9), 'newbie', kw))
    if 72.65 <= t < 75.3:
        u = (t - 72.65)
        A.append(person((10.4 + u * 0.4, 0.0, -1.7), 'newguy', lambda t_, P, s: dict(fc='happy', walk=t_ * 1.4, hold=boxprop,
                                                                                     hands=[(P[0][0] - 80 * s, P[0][1] - 240 * s), (P[0][0] + 80 * s, P[0][1] - 240 * s)])))
        A.append(person((11.6 + u * 0.3, 0.0, -1.1), 'kid', lambda t_, P, s: dict(fc='grin', walk=t_ * 1.6), height=1.75))
    if 75.3 <= t < 78.7:
        def kw(t_, P, s):
            def d(c, P, s):
                x, y = P[0][0], P[0][1]
                u = ease((t_ - (T_CORD2 - 0.55)) / 0.55); run = 1.0 if t_ > T_CORD2 + 0.25 else 0.0
                mower(c, x + 210 * s, y, s, run, t_)
                gx, gy = x + 120 * s, y - 120 * s
                hx, hy = gx + (-20 - 180 * u) * s, gy - 230 * u * s
                if u < 1: col(c, INK + (1,)); c.set_line_width(3 * s); c.move_to(x + 200 * s, y - 100 * s); c.line_to(hx, hy); c.stroke()
                fig(c, x, y, s, 'newguy', 'happy' if t_ < T_CORD2 else 'grin', t_, hands=[(hx, hy), (x + 60 * s, y - 230 * s)], lean=0.25 - 0.25 * u)
                if run: shout_lines(c, x + 210 * s, y - 80 * s, t_, s * 1.2)
                music_notes(c, x - 140 * s, y - 430 * s, t_, s)
            return d
        A.append(person((13.0, 0, -7.7), 'newguy', kw))
    if t >= 78.7:
        A.append(at_window(-3.0, 4.5, -9.0 + 0.0, 'newbie', lambda t: 'angry' if t < T_ES2 - 0.2 else 'yell', dz=-0.12,
                           hands_up=lambda t: t > T_ES2 - 0.2))
    return A

# ---------------- overlays (screen space) ----------------
def overlays(c, t):
    if 0.3 < t < 2.3: pass
    if 16.1 <= t < 20.0:
        bubble(c, 540, 400, 'ES IST SONNTAG!', (t - T_ES1) * 1.2, 1.0, tail=(-1, 1), size=92)
        if t > T_ES1: shout_lines(c, 540, 820, t, 2.0, side=1); shout_lines(c, 540, 820, t + 1, 2.0, side=-1)
    if 27.3 <= t < 28.7:
        for tt, txt, x, y, r, colr in ((T_CLINK, 'CLINK!', 300, 420, -0.18, '#3f8a4a'), (T_CRASH, 'CRASH!', 760, 600, 0.14, '#e9a13b'), (T_SMASH, 'SMASH!', 540, 860, -0.08, '#d33a35')):
            stamp(c, x, y, t - tt, txt, 0.85, colr, r, 440)
    if 33.1 <= t < 37.1 and t > T_FINE:
        stamp(c, 540, 470, t - T_FINE, 'BUSSGELD', 0.9, '#d33a35', -0.12, 560)
    if 37.1 <= t < 39.2:
        qmark(c, 820, 420, (t - 37.3) * 1.5, 1.2); qmark(c, 250, 520, (t - 37.6) * 1.5, 0.8)
    if 39.2 <= t < 43.7 and t > T_REST:
        stamp(c, 540, 1050, t - T_REST, 'RUHETAG', 1.0, '#2b5aa8', -0.1, 520)
    if 43.7 <= t < 49.0:
        cross_icon(c, 540, 520, (t - T_LAWNM) * 1.2, 'mower', 1.4)
        if t > 46.7: stamp(c, 540, 1050, t - 46.7, 'ALL DAY', 0.85, '#d33a35', 0.08, 500)
    if 49.0 <= t < 52.0:
        coins(c, t, 49.9)
        if t > T_THOU: stamp(c, 540, 470, t - T_THOU, '€€€€', 1.0, '#d33a35', -0.1, 440)
    if 60.65 <= t < 65.15:
        cross_icon(c, 330, 560, (t - T_DRILL) * 1.3, 'drill', 1.15)
        cross_icon(c, 750, 560, (t - T_HAMMER) * 1.3, 'hammer', 1.15)
        if t < 63.3 and t > 62.7: stamp(c, 540, 1050, t - 62.7, 'SHHH', 0.9, '#2b5aa8', -0.06, 380)
    if 66.15 <= t < 70.95:
        if t > 69.6: birds(c, t, 540, 340, 1.0)
    if 70.95 <= t < 72.65:
        birds(c, t, 540, 260, 0.8)
    if t >= 78.7:
        bubble(c, 540, 400, 'ES IST SONNTAG!', (t - T_ES2) * 1.2, 1.0, tail=(-1, 1), size=92)
        if t > T_ES2: shout_lines(c, 540, 820, t, 2.0, side=1); shout_lines(c, 540, 820, t + 1, 2.0, side=-1)
