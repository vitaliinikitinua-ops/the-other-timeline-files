# Short C: the con man who sold the Eiffel Tower (Victor Lustig, 1925).
import math, os
import cairocffi as cairo
from core import Shot, Actor, ease, scale_of
from chars import fig, stamp, bubble, qmark, sparkle, shout_lines, newspaper, panel, rrect, fill_stroke, hexc, col, text, INK
from act import person, words

HERE = os.path.dirname(os.path.abspath(__file__))
wt = words(HERE)
END = 70.2
EMPH = {'sold', 'scrap', 'embarrassed', 'rusty', 'ugly', 'twenty', 'fake', 'six', 'secret', 'badly', 'suspicious', 'wait', 'trick', 'bribe', 'ashamed', 'again', 'vienna', 'idea'}
T_RUSTY, T_EXP, T_UGLY, T_TWENTY, T_NEWS, T_IDEA = wt('rusty'), wt('expensive'), wt('ugly'), wt('twenty'), wt('newspaper'), wt('idea')
T_FAKE, T_SUITE, T_SIX, T_SECRET, T_GENT, T_SCRAP2, T_SECRET2 = wt('fake'), wt('suite'), wt('six'), wt('secret'), wt('Gentlemen'), wt('scrap', 3), wt('secret', 2)
T_LIMO, T_ANDRE, T_BIG, T_SUSP, T_HURRY, T_WAIT, T_TRICK = wt('limousine'), wt('André'), wt('big'), wt('suspicious'), wt('hurry'), wt('Wait'), wt('trick')
T_LEANED, T_MUCH, T_BRIBE1, T_DID, T_BRIBE2, T_PAID1, T_PAID2, T_CASH, T_VIENNA = wt('leaned'), wt('much'), wt('bribe'), wt('did'), wt('bribe', 2), wt('paid'), wt('paid', 2), wt('cash'), wt('Vienna')
T_ASHAMED, T_MONTHS, T_AGAIN = wt('ashamed'), wt('months'), wt('again')

def scene_opts(t):
    o = {'letters': 18.0 < t < 33.0, 'night': 60.5 <= t < 62.55}
    if 33.0 <= t < 36.25:
        cz = 150 - 26 * (t - 33.0); o['car'] = (14.0, 0.0, cz)
    elif t < 2.0 or t >= 67.0: o['car_park'] = True
    return o

HOT, OFF = 600.0, 700.0
def car_z(t): return 150 - 26 * (t - 33.0)
DECK = 60.2

SHOTS = [
    Shot(0.0, 2.0, [(0.0, (6.6, 1.35, 160.0), (3.0, 30.0, 0.0), 58), (2.0, (6.5, 1.4, 158.6), (3.2, 30.0, 0.0), 52)], name='hook'),
    Shot(2.0, 4.6, [(2.0, (OFF + 1.2, 1.55, 2.4), (OFF, 1.2, -1.5), 50), (4.6, (OFF + 0.7, 1.5, 1.6), (OFF, 1.25, -1.5), 44)], name='shame0'),
    Shot(4.6, 7.1, [(4.6, (-230, 170, 460), (0, 110, 0), 42), (7.1, (-140, 110, 280), (0, 120, 0), 44)], name='drone'),
    Shot(7.1, 10.3, [(7.1, (72, 3, 78), (52, 30, 52), 50), (10.3, (62, 12, 70), (45, 45, 45), 46)], into='dissolve', into_dur=0.35, name='rust'),
    Shot(10.3, 12.25, [(10.3, (-14.0, 1.5, 147.0), (-10.0, 14.0, 0.0), 56), (12.25, (-14.2, 1.55, 146.2), (-10.0, 16.0, 0.0), 52)], name='ugly'),
    Shot(12.25, 14.85, [(12.25, (40, 4, 160), (0, 40, 0), 46), (14.85, (60, 30, 150), (0, 200, 0), 44)], name='twenty'),
    Shot(14.85, 18.2, [(14.85, (HOT - 1.4, 1.6, -0.4), (HOT - 3.6, 1.25, -4.4), 48), (18.2, (HOT - 1.9, 1.6, -1.2), (HOT - 3.6, 1.3, -4.4), 44)], name='reads'),
    Shot(18.2, 20.0, [(18.2, (HOT - 0.4, 2.0, 1.4), (HOT - 0.2, 0.9, -0.4), 44), (20.0, (HOT - 0.3, 1.8, 0.9), (HOT - 0.2, 0.9, -0.4), 40)], name='letter'),
    Shot(20.0, 22.9, [(20.0, (HOT + 0.0, 1.9, 5.6), (HOT, 2.0, -3.0), 56), (22.9, (HOT + 0.5, 1.7, 4.6), (HOT, 1.8, -3.0), 52)], into='dissolve', into_dur=0.3, name='suite'),
    Shot(22.9, 26.1, [(22.9, (HOT - 4.6, 2.1, 5.2), (HOT + 0.6, 1.0, -1.2), 54), (26.1, (HOT - 4.0, 2.0, 4.6), (HOT + 0.8, 1.0, -1.2), 50)], name='dealers'),
    Shot(26.1, 29.9, [(26.1, (HOT + 1.4, 1.7, 2.6), (HOT + 3.7, 1.6, -0.2), 48), (29.9, (HOT + 2.0, 1.7, 2.0), (HOT + 3.7, 1.65, -0.2), 42)], name='gentlemen'),
    Shot(29.9, 33.0, [(29.9, (HOT - 4.2, 2.0, 4.8), (HOT + 0.4, 1.0, -1.2), 50), (33.0, (HOT - 3.2, 1.9, 4.0), (HOT + 0.6, 1.05, -1.2), 46)], name='secret'),
    Shot(33.0, 36.25, fn=None, name='limo'),
    Shot(36.25, 39.0, [(36.25, (3.0, DECK + 1.45, 46.5), (1.0, DECK + 1.85, 37.0), 50), (39.0, (2.0, DECK + 1.45, 44.5), (1.4, DECK + 1.85, 37.0), 42)], into='dissolve', into_dur=0.3, name='deck'),
    Shot(39.0, 41.45, [(39.0, (1.6, DECK + 1.45, 43.0), (1.6, DECK + 1.85, 37.0), 44), (41.45, (1.6, DECK + 1.45, 42.2), (1.6, DECK + 1.85, 37.0), 40)], name='dream'),
    Shot(41.45, 45.95, [(41.45, (3.6, DECK + 1.45, 45.0), (2.4, DECK + 1.85, 37.0), 48), (43.5, (3.0, DECK + 1.45, 43.4), (1.8, DECK + 1.85, 37.0), 44), (45.95, (2.0, DECK + 1.45, 42.0), (1.6, DECK + 1.85, 37.0), 38)], name='susp'),
    Shot(45.95, 47.2, [(45.95, (-0.6, DECK + 1.45, 42.6), (-0.6, DECK + 1.85, 37.0), 44), (47.2, (-0.6, DECK + 1.45, 41.9), (-0.6, DECK + 1.85, 37.0), 38)], name='caught'),
    Shot(47.2, 49.1, [(47.2, (-0.6, DECK + 1.45, 41.6), (-0.6, DECK + 1.85, 37.0), 38), (49.1, (-0.3, DECK + 1.45, 43.0), (0.2, DECK + 1.85, 37.0), 46)], name='trick'),
    Shot(49.1, 53.85, [(49.1, (0.6, DECK + 1.45, 44.4), (0.4, DECK + 1.85, 37.0), 46), (53.85, (0.5, DECK + 1.45, 43.2), (0.4, DECK + 1.85, 37.0), 40)], into='dissolve', into_dur=0.25, name='bribe'),
    Shot(53.85, 57.25, [(53.85, (1.4, DECK + 1.45, 42.4), (1.4, DECK + 1.85, 37.0), 42), (57.25, (1.4, DECK + 1.45, 41.6), (1.4, DECK + 1.85, 37.0), 36)], name='didit'),
    Shot(57.25, 60.55, [(57.25, (0.5, DECK + 1.45, 44.6), (0.5, DECK + 1.85, 37.0), 48), (60.55, (0.6, DECK + 1.45, 43.4), (0.6, DECK + 1.85, 37.0), 44)], name='pay'),
    Shot(60.55, 62.55, fn=None, name='flee'),
    Shot(62.55, 65.4, [(62.55, (OFF + 1.2, 1.55, 2.4), (OFF, 1.2, -1.5), 48), (65.4, (OFF + 0.6, 1.5, 1.4), (OFF, 1.3, -1.5), 40)], into='dissolve', into_dur=0.3, name='ashamed'),
    Shot(65.4, 67.0, [(65.4, (180, 60, 260), (0, 150, 0), 44), (67.0, (120, 30, 180), (0, 120, 0), 46)], name='months'),
    Shot(67.0, END + 0.1, [(67.0, (6.6, 1.35, 161.0), (3.0, 30.0, 0.0), 60), (END, (6.5, 1.4, 159.0), (3.2, 30.0, 0.0), 54)], name='back'),
]
def limo_cam(t):
    cz = car_z(t)
    return (27.0, 2.2, cz + 5.0), (14.0, 2.4, cz + 0.5), 52
def flee_x(t): return 20 - 7 * (t - 60.55)
def flee_cam(t):
    x = flee_x(t)
    return (x - 3.5, 1.7, -104.5), (x, 1.3, -109.0), 50
SHOTS[12].fn = limo_cam
SHOTS[21].fn = flee_cam

WHIPS = [(2.0, 'h'), (4.6, 'v'), (10.3, 'h'), (12.25, 'u'), (14.85, 'h'), (18.2, 'l'), (22.9, 'h'), (26.1, 'l'), (29.9, 'h'), (33.0, 'v'),
         (39.0, 'h'), (41.45, 'l'), (45.95, 'h'), (47.2, 'u'), (53.85, 'h'), (57.25, 'l'), (60.55, 'h'), (65.4, 'v'), (67.0, 'h')]
SHAKES = [(T_RUSTY, 6), (T_IDEA, 8), (T_FAKE, 10), (T_SECRET, 8), (T_SCRAP2, 10), (T_WAIT, 12), (T_BRIBE1, 10), (T_DID, 8), (T_PAID2, 12), (T_VIENNA, 8)]
FLASHES = [(T_IDEA, 0.1), (T_DID, 0.12)]
def tint(t):
    if 60.55 <= t < 62.55: return (0.89, 1.04, 1.16)
    if 14.85 <= t < 33.0: return (0.88, 0.95, 1.05)   # warm chandelier light
    return (0.92, 0.98, 1.04)

def grade(out, t):
    if 60.55 <= t < 62.55: return out * [1.12, 0.96, 0.86]   # night blue (BGR)
    return out

# ---------------- props ----------------
def cash(c, x, y, s, n=3):
    for i in range(n):
        rrect(c, x - 60 * s + i * 4 * s, y - 32 * s - i * 9 * s, 120 * s, 56 * s, 6 * s); fill_stroke(c, hexc('#8fbf7a'), 4 * s)
        c.arc(x + i * 4 * s, y - 4 * s - i * 9 * s, 13 * s, 0, 2 * math.pi); col(c, hexc('#5a8f4a')); c.fill()
def suitcase(c, x, y, s):
    rrect(c, x - 80 * s, y - 120 * s, 160 * s, 110 * s, 12 * s); fill_stroke(c, hexc('#7a4a2a'), 6 * s)
    c.move_to(x - 25 * s, y - 120 * s); c.curve_to(x - 25 * s, y - 150 * s, x + 25 * s, y - 150 * s, x + 25 * s, y - 120 * s); col(c, INK + (1,)); c.set_line_width(8 * s); c.stroke()
    for dx in (-60, 60): c.rectangle(x + dx * s - 6 * s, y - 120 * s, 12 * s, 110 * s); col(c, hexc('#c9a050')); c.fill()
def phone(c, hands, s):
    x, y = hands[1]
    c.save(); c.translate(x, y); c.rotate(-0.7)
    rrect(c, -18 * s, -80 * s, 36 * s, 160 * s, 16 * s); fill_stroke(c, hexc('#222222'), 4 * s); c.restore()
def paper_small(c, hands, s):
    (ax, ay), (bx, by) = hands; x, y = (ax + bx) / 2, (ay + by) / 2 - 30 * s
    c.save(); c.translate(x, y); c.rotate(-0.04)
    rrect(c, -130 * s, -90 * s, 260 * s, 170 * s, 4 * s); fill_stroke(c, hexc('#f2ecd9'), 5 * s)
    text(c, 0, -50 * s, 'LE MATIN', 30 * s, '#111111', font='DejaVu Serif')
    col(c, INK + (0.3,))
    for i in range(4): c.rectangle(-110 * s, -30 * s + i * 24 * s, 220 * s, 9 * s); c.fill()
    c.restore()
def letterhead(c, w, h):
    col(c, hexc('#f6f1e2')); c.rectangle(0, 0, w, h); c.fill()
    text(c, w / 2, 70, 'RÉPUBLIQUE FRANÇAISE', 30, '#1a1a1a', font='DejaVu Serif')
    text(c, w / 2, 112, 'Ministère des Postes', 28, '#1a1a1a', font='DejaVu Serif', bold=False)
    text(c, w / 2, 146, 'et Télégraphes', 28, '#1a1a1a', font='DejaVu Serif', bold=False)
    c.move_to(40, 168); c.line_to(w - 40, 168); col(c, INK + (1,)); c.set_line_width(3); c.stroke()
    col(c, INK + (0.28,))
    for i in range(7): c.rectangle(50, 200 + i * 30, (w - 100) * (0.65 if i == 6 else 1), 10); c.fill()
    c.arc(w - 95, h - 85, 50, 0, 2 * math.pi); col(c, hexc('#c0392b', 0.85)); c.set_line_width(7); c.stroke()
    text(c, w - 95, h - 75, 'OFFICIEL', 18, '#c0392b')
    c.move_to(60, h - 70); c.curve_to(110, h - 110, 140, h - 40, 200, h - 85); col(c, hexc('#1a3a8a')); c.set_line_width(4); c.stroke()
def dream_paper(c, w, h):
    col(c, hexc('#f2ecd9')); c.rectangle(0, 0, w, h); c.fill()
    text(c, w / 2, 60, 'LE MATIN', 40, '#111111', font='DejaVu Serif')
    c.move_to(30, 78); c.line_to(w - 30, 78); col(c, INK + (1,)); c.set_line_width(3); c.stroke()
    text(c, w / 2, 140, 'POISSON BUYS', 46, '#111111'); text(c, w / 2, 196, 'THE EIFFEL TOWER!', 40, '#111111')
    col(c, hexc('#7a5236')); c.move_to(w / 2 - 3, 225); c.line_to(w / 2 + 3, 225); c.line_to(w / 2 + 50, h - 20); c.line_to(w / 2 - 50, h - 20); c.close_path(); c.fill()
def map_panel(k_arrow):
    def d(c, w, h):
        col(c, hexc('#efe4c8')); c.rectangle(0, 0, w, h); c.fill()
        col(c, hexc('#cdbf9c')); c.move_to(40, 300); c.curve_to(120, 220, 260, 260, 360, 180); c.curve_to(460, 120, 520, 200, 560, 160); c.line_to(560, 380); c.line_to(40, 380); c.close_path(); c.fill()
        for (x, y, n) in ((120, 150, 'PARIS'), (480, 250, 'VIENNA')):
            c.arc(x, y, 14, 0, 2 * math.pi); fill_stroke(c, hexc('#d33a35'), 5); text(c, x, y - 28, n, 34, '#222222')
        k = ease(k_arrow)
        col(c, INK + (1,)); c.set_line_width(7); c.set_dash([18, 12])
        n = 40
        for i in range(int(n * k)):
            u0, u1 = i / n, (i + 1) / n
            p0 = (120 + 360 * u0, 150 + 100 * u0 - 120 * math.sin(u0 * math.pi)); p1 = (120 + 360 * u1, 150 + 100 * u1 - 120 * math.sin(u1 * math.pi))
            c.move_to(*p0); c.line_to(*p1)
        c.stroke(); c.set_dash([])
    return d
def bulb(c, x, y, k, s=1.0):
    if k <= 0: return
    sc = s * (0.4 + 0.6 * ease(k * 3)); c.save(); c.translate(x, y); c.scale(sc, sc)
    for i in range(8):
        a = i / 8 * 2 * math.pi; c.move_to(math.cos(a) * 70, math.sin(a) * 70 - 10); c.line_to(math.cos(a) * 95, math.sin(a) * 95 - 10)
    col(c, hexc('#ffd23f')); c.set_line_width(8); c.stroke()
    c.arc(0, -10, 48, 0, 2 * math.pi); fill_stroke(c, hexc('#ffe46a'), 7)
    rrect(c, -22, 34, 44, 30, 6); fill_stroke(c, hexc('#9aa0a8'), 5); c.restore()

# ---------------- actors ----------------
def sit(x, z, outfit, fcfn, cutz=0.9, sink=0.45, kw_extra=None):
    cut = [(HOT - 3, 0.92, cutz), (HOT + 3, 0.92, cutz)]
    def f(t_, P, s):
        d = dict(fc=fcfn(t_), blink_seed=x * 3)
        if kw_extra: d.update(kw_extra(t_, P, s))
        return d
    return person((HOT + x, -sink, z), outfit, f, cut=cut, shadow=False)

DEALERS = [(-2.5, 'dealer1'), (-1.5, 'dealer2'), (-0.5, 'poisson'), (0.5, 'dealer3'), (1.5, 'dealer4'), (2.5, 'dealer5')]
RAIL = [(-6, DECK + 0.77, 38.5), (6, DECK + 0.77, 38.5)]

def lustig_rail(fcfn, x=-0.6, kw=None, z=37.6):
    def f(t_, P, s):
        d = dict(fc=fcfn(t_)); d.update(kw(t_, P, s) if kw else {}); return d
    return person((x, DECK, z), 'lustig', f, cut=RAIL, shadow=False)
def poisson_rail(fcfn, x=1.6, kw=None, z=37.6):
    def f(t_, P, s):
        d = dict(fc=fcfn(t_)); d.update(kw(t_, P, s) if kw else {}); return d
    return person((x, DECK, z), 'poisson', f, cut=RAIL, shadow=False)

def actors(t):
    A = []
    if t < 2.0 or t >= 67.0:  # Lustig "selling" the tower
        back = t >= 67.0
        A.append(person((5.3, 0, 154.6), 'lustig', lambda t_, P, s: dict(fc='smug' if not back or t_ < 69.0 else 'sly', look=-0.3,
                                                                        hands=[(P[0][0] - 80 * s, P[0][1] - 130 * s), (P[0][0] + 170 * s, P[0][1] - 330 * s)])))
        if not back:
            A.append(person((7.2, 0, 154.9), 'poisson', lambda t_, P, s: dict(fc='happy', hold=lambda c, h, s: cash(c, h[0][0], h[0][1], s, 4),
                                                                             hands=[(P[0][0] - 130 * s, P[0][1] - 220 * s), (P[0][0] + 80 * s, P[0][1] - 130 * s)], arms_front=True)))
        else:
            A.append(person((7.3, 0, 154.9), 'dealer2', lambda t_, P, s: dict(fc='happy' if t_ < T_AGAIN else 'grin', look=-0.4)))
    if 2.0 <= t < 4.6 or 62.55 <= t < 65.4:
        cut = [(OFF - 1.4, 0.9, -0.2), (OFF + 1.4, 0.9, -0.2)]
        def kw(t_, P, s):
            if t_ < 10:
                if t_ < 3.5: return dict(fc='puzzled', flush=0.6, hold=phone, hands=[(P[0][0] - 80 * s, P[0][1] - 130 * s), (P[0][0] + 95 * s, P[0][1] - 330 * s)], extra=['sweat'])
                return dict(fc='sad', flush=0.85, extra=['sweat'])
            return dict(fc='sad', flush=0.9, hands=[(P[0][0] - 50 * s, P[0][1] - 330 * s), (P[0][0] + 50 * s, P[0][1] - 330 * s)], arms_front=True, extra=['sweat'])
        A.append(person((OFF, -0.15, -1.6), 'poisson', kw, cut=cut, shadow=False))
    if 10.3 <= t < 12.25:
        A.append(person((-13.0, 0, 142.9), 'dealer4', lambda t_, P, s: dict(fc='sad' if t_ < T_UGLY else 'angry', look=0.6)))
        A.append(person((-14.6, 0, 142.7), 'commuter2', lambda t_, P, s: dict(fc='puzzled' if t_ < T_UGLY else 'angry', look=0.6, hands=[(P[0][0] - 60 * s, P[0][1] - 120 * s), (P[0][0] + 160 * s, P[0][1] - 330 * s)])))
    if 14.85 <= t < 18.2:
        def kw(t_, P, s):
            if t_ < T_IDEA - 0.1:
                return dict(fc='calm', hold=paper_small, hands=[(P[0][0] - 120 * s, P[0][1] - 150 * s), (P[0][0] + 120 * s, P[0][1] - 150 * s)], arms_front=True, look=0.0)
            return dict(fc='sly', hands=[(P[0][0] - 80 * s, P[0][1] - 130 * s), (P[0][0] + 110 * s, P[0][1] - 330 * s)])
        A.append(person((HOT - 3.6, 0, -4.4), 'lustig', kw))
    if 18.2 <= t < 20.0:
        A.append(person((HOT + 0.6, 0, -0.9), 'lustig', lambda t_, P, s: dict(fc='sly', hands=[(P[0][0] - 120 * s, P[0][1] - 200 * s), (P[0][0] + 60 * s, P[0][1] - 120 * s)]), shadow=False))
    if 20.0 <= t < 22.9:
        A.append(person((HOT + 0.0, 0, -3.2), 'lustig', lambda t_, P, s: dict(fc='smug', hands=[(P[0][0] - 170 * s, P[0][1] - 330 * s), (P[0][0] + 170 * s, P[0][1] - 330 * s)]), cut=[(HOT - 3, 0.92, -0.9), (HOT + 3, 0.92, -0.9)], shadow=False))
    if 22.9 <= t < 33.0:
        n_in = 6 if t >= 26.1 else max(0, min(6, int((t - 23.4) / 0.35) + 1))
        for i, (x, o) in enumerate(DEALERS[:n_in]):
            def fcfn(t_, i=i):
                if t_ < T_SCRAP2: return 'calm' if i % 2 else 'puzzled'
                if t_ < T_SECRET2 - 0.2: return 'shock' if i % 2 else 'grin'
                return 'whisper' if i == 2 else 'sly'
            A.append(sit(x, -1.25, o, fcfn))
        lx = 3.75
        def lkw(t_, P, s):
            if T_SECRET2 - 0.3 < t_ < 33.0:
                return dict(fc='whisper', hands=[(P[0][0] - 60 * s, P[0][1] - 130 * s), (P[0][0] + 20 * s, P[0][1] - 300 * s)])
            return dict(fc='smug' if t_ < T_GENT else 'calm', hands=[(P[0][0] - 170 * s, P[0][1] - 250 * s), (P[0][0] + 170 * s, P[0][1] - 250 * s)] if t_ > T_GENT else None)
        A.append(person((HOT + lx, 0, -0.1), 'lustig', lkw, shadow=True))
    if 33.0 <= t < 36.25:
        cz = car_z(t)
        q = [(14.9, 2.32, cz + 2.0), (14.9, 2.32, cz - 0.2), (14.9, 1.7, cz - 0.2), (14.9, 1.7, cz + 2.0)]
        A.append(person((14.6, 1.0, cz + 0.6), 'lustig', lambda t_, P, s: dict(fc='smug', legs=False), clip=q, shadow=False))
        A.append(person((14.6, 0.95, cz + 1.5), 'dealer3', lambda t_, P, s: dict(fc='happy', legs=False), clip=q, shadow=False))
    if 36.25 <= t < 39.0:
        for x, o, f in [(-2.4, 'dealer1', 'happy'), (-1.2, 'dealer2', 'calm'), (2.8, 'dealer4', 'happy'), (4.0, 'dealer5', 'calm')]:
            A.append(person((x, DECK, 37.4), o, lambda t_, P, s, f=f: dict(fc=f), cut=RAIL, shadow=False))
        A.append(lustig_rail(lambda t_: 'smug', x=0.0, kw=lambda t_, P, s: dict(hands=[(P[0][0] - 80 * s, P[0][1] - 130 * s), (P[0][0] + 160 * s, P[0][1] - 360 * s)])))
        A.append(poisson_rail(lambda t_: 'happy' if t_ < T_ANDRE else 'grin', x=1.4, kw=lambda t_, P, s: dict(extra=None)))
    if 39.0 <= t < 41.45:
        A.append(poisson_rail(lambda t_: 'happy', x=1.6, kw=lambda t_, P, s: dict(look=-0.4)))
    if 41.45 <= t < 45.95:
        A.append(lustig_rail(lambda t_: 'smug', x=0.0))
        A.append(poisson_rail(lambda t_: 'happy' if t_ < T_SUSP else ('sly' if t_ < 44.0 else 'puzzled'), x=1.6, kw=lambda t_, P, s: dict(look=-0.6 if t_ > T_SUSP else 0)))
    if 45.95 <= t < 49.1:
        def fc(t_):
            if t_ < T_TRICK - 0.3: return 'shock'
            return 'sly'
        A.append(lustig_rail(fc, x=-0.6, kw=lambda t_, P, s: dict(extra=['sweat'] if t_ < T_TRICK - 0.3 else None)))
        if t >= 47.2: A.append(poisson_rail(lambda t_: 'puzzled', x=1.4, kw=lambda t_, P, s: dict(look=-0.5)))
    if 49.1 <= t < 53.85:
        lean = 0.45 * ease((t - T_LEANED) / 0.4)
        A.append(lustig_rail(lambda t_: 'whisper' if t_ < T_MUCH else 'sly', x=-0.2,
                             kw=lambda t_, P, s: dict(lean=lean, hands=[(P[0][0] - 60 * s, P[0][1] - 130 * s), (P[0][0] + 150 * s + lean * 60 * s, P[0][1] - 250 * s + math.sin(t_ * 14) * 6 * s * (t_ > 52.8))])))
        A.append(poisson_rail(lambda t_: 'puzzled' if t_ < 52.8 else 'shock', x=1.3, kw=lambda t_, P, s: dict(look=-0.5)))
    if 53.85 <= t < 57.25:
        A.append(poisson_rail(lambda t_: 'happy' if t_ < 55.0 else 'grin', x=1.4))
    if 57.25 <= t < 60.55:
        def pk(t_, P, s):
            if t_ < T_PAID1 + 0.2: return dict()
            if t_ < T_PAID2: return dict(hold=lambda c, h, s: cash(c, h[0][0], h[0][1], s, 3), hands=[(P[0][0] - 170 * s, P[0][1] - 230 * s), (P[0][0] + 60 * s, P[0][1] - 130 * s)], arms_front=True)
            return dict(hold=lambda c, h, s: suitcase(c, h[0][0], h[0][1] + 40 * s, s * 1.1), hands=[(P[0][0] - 170 * s, P[0][1] - 230 * s), (P[0][0] + 60 * s, P[0][1] - 130 * s)], arms_front=True)
        A.append(lustig_rail(lambda t_: 'smug' if t_ < T_PAID2 else 'grin', x=-0.6))
        A.append(poisson_rail(lambda t_: 'happy', x=1.6, kw=pk))
    if 60.55 <= t < 62.55:
        x = flee_x(t)
        A.append(person((x, 0.03, -109.0), 'lustig', lambda t_, P, s: dict(fc='grin', walk=t_ * 2.6, lean=-0.15,
                                                                           hold=lambda c, h, s: suitcase(c, h[1][0], h[1][1] + 40 * s, s * 0.8), hands=[(P[0][0] - 90 * s, P[0][1] - 260 * s), (P[0][0] + 110 * s, P[0][1] - 110 * s)])))
    return A

def overlays(c, t):
    if 4.6 <= t < 7.1: stamp(c, 540, 470, t - 5.94, '1925', 1.0, '#7a5236', -0.1, 420)
    if 7.1 <= t < 10.3:
        stamp(c, 330, 430, t - T_RUSTY, 'RUSTY', 0.85, '#a0522d', -0.12, 420)
        stamp(c, 720, 700, t - T_EXP, '$$$', 0.85, '#d33a35', 0.1, 360)
    if 10.3 <= t < 12.25 and t > T_UGLY - 0.1: bubble(c, 330, 440, 'UGLY!', (t - T_UGLY + 0.1) * 1.3, 1.1, (1, 1), 80)
    if 12.25 <= t < 14.85: stamp(c, 540, 470, t - T_TWENTY, '20 YEARS', 0.9, '#7a5236', -0.08, 520)
    if 14.85 <= t < 18.2:
        if T_NEWS - 0.1 < t < T_IDEA - 0.1: newspaper(c, 540, 470, (t - T_NEWS + 0.1) / 1.0, 'TOWER IN DISREPAIR', 'Repairs would cost a fortune', 'PARIS, 1925', 0.95)
        bulb(c, 540, 330, (t - T_IDEA + 0.05), 1.1)
    if 18.2 <= t < 20.0: panel(c, 540, 560, 520, 700, (t - 18.3) * 1.4, letterhead, 1.0, -0.04)
    if 18.2 <= t < 20.0 and t > T_FAKE: stamp(c, 760, 300, t - T_FAKE, 'FAKE', 0.8, '#d33a35', 0.14, 340)
    if 22.9 <= t < 26.1 and t > T_SECRET: stamp(c, 540, 430, t - T_SECRET, 'SECRET', 0.9, '#2b2b33', -0.1, 460)
    if 26.1 <= t < 29.9: bubble(c, 560, 380, 'Gentlemen...', (t - T_GENT) * 1.3, 1.0, (1, 1), 72)
    if 29.9 <= t < 33.0:
        if t < T_SECRET2: stamp(c, 540, 430, t - T_SCRAP2, 'FOR SCRAP', 0.85, '#7a5236', -0.08, 520)
        else: bubble(c, 540, 400, 'Shhh...', (t - T_SECRET2) * 1.3, 1.0, (1, 1), 72)
    if 36.25 <= t < 39.0 and t > T_ANDRE: sparkle(c, 700, 560, (t - T_ANDRE) / 0.8, 1.4)
    if 39.0 <= t < 41.45: panel(c, 540, 430, 560, 380, (t - 39.4) * 1.3, dream_paper, 1.0, 0.05)
    if 41.45 <= t < 45.95: qmark(c, 860, 420, (t - T_HURRY) * 1.3, 1.1)
    if 45.95 <= t < 47.2: qmark(c, 270, 430, (t - 46.4) * 1.4, 1.0)
    if 47.2 <= t < 49.1: sparkle(c, 380, 560, (t - T_TRICK) / 0.8, 1.6)
    if 49.1 <= t < 53.85 and t > T_BRIBE1 - 0.1: stamp(c, 540, 430, t - T_BRIBE1, 'BRIBE?', 0.85, '#2f9a5a', -0.08, 440)
    if 53.85 <= t < 57.25:
        bulb(c, 540, 330, (t - T_DID), 1.1)
        if t > 55.3: stamp(c, 540, 1060, t - 55.3, 'LEGIT!', 0.85, '#2f9a5a', 0.08, 420)
    if 57.25 <= t < 60.55 and t > T_PAID2: stamp(c, 540, 430, t - T_PAID2, 'SOLD!', 1.0, '#d33a35', -0.1, 400)
    if 60.55 <= t < 62.55: panel(c, 540, 470, 600, 400, (t - 60.65) * 1.6, map_panel((t - 60.9) / 1.2), 1.0, -0.04)
    if 62.55 <= t < 65.4 and t > T_ASHAMED: bubble(c, 540, 400, '...', (t - T_ASHAMED) * 1.3, 0.9, (1, 1), 80)
    if 65.4 <= t < 67.0: stamp(c, 540, 470, t - 65.7, 'MONTHS LATER', 0.8, '#7a5236', -0.06, 640)
    if t >= 67.0 and t > 68.6: bubble(c, 400, 420, 'Gentlemen...', (t - 68.6) * 1.3, 1.0, (1, 1), 72)
