# Beat-table director for long cartoons (also works for Shorts): one entry per script line (index into segs.json)
# -> SHOTS with auto camera moves, whips/dissolves, actors with faces/poses/props, overlays, scene options.
# A line without an entry inherits loc/cams/cast/opts from the line before; 'over', 'cut', 'shake', 'flash' do not inherit.
import math, json, os
import cairocffi as cairo
from core import Shot, ease
from chars import fig, stamp, bubble, qmark, sparkle, shout_lines, zzz, music_notes, newspaper, panel, text, rrect, fill_stroke, hexc, col, INK
from act import person

MOVES = ['push', 'driftL', 'pull', 'driftR', 'rise', 'orbitL', 'push', 'driftR', 'pull', 'orbitR', 'driftL', 'rise']

def moved(cam, kind, amt=1.0):
    P, L, f = cam
    d = [P[i] - L[i] for i in range(3)]; n = math.sqrt(sum(x * x for x in d)) or 1.0
    side = (-d[2] / n, 0.0, d[0] / n)
    a = 0.09 * amt
    add = lambda A, v, k: tuple(A[i] + v[i] * k for i in range(3))
    if kind == 'push': return (add(L, d, 1 + a), L, f * 1.02), (add(L, d, 1 - a), L, f * 0.98)
    if kind == 'pull': return (add(L, d, 1 - a), L, f * 0.98), (add(L, d, 1 + a), L, f * 1.02)
    if kind in ('driftL', 'driftR'):
        o = n * 0.07 * amt * (-1 if kind == 'driftL' else 1)
        return (add(P, side, -o), add(L, side, -o * 0.5), f), (add(P, side, o), add(L, side, o * 0.5), f)
    if kind == 'rise':
        o = n * 0.05 * amt
        return ((P[0], P[1] - o, P[2]), L, f), ((P[0], P[1] + o, P[2]), (L[0], L[1] + o * 0.3, L[2]), f * 0.97)
    if kind in ('orbitL', 'orbitR'):
        g = 0.11 * amt * (-1 if kind == 'orbitL' else 1)
        def rot(ang):
            c_, s_ = math.cos(ang), math.sin(ang)
            return (L[0] + d[0] * c_ - d[2] * s_, P[1], L[2] + d[0] * s_ + d[2] * c_)
        return (rot(-g), L, f), (rot(g), L, f * 0.97)
    return cam, cam

# ---------------- poses / props ----------------
def pose_hands(pose, x, y, s):
    if pose == 'up': return dict(hands=[(x - 130 * s, y - 330 * s), (x + 130 * s, y - 330 * s)])
    if pose == 'point': return dict(hands=[(x - 80 * s, y - 130 * s), (x + 175 * s, y - 290 * s)])
    if pose == 'pointL': return dict(hands=[(x - 175 * s, y - 290 * s), (x + 80 * s, y - 130 * s)])
    if pose == 'hips': return dict(hands=[(x - 70 * s, y - 140 * s), (x + 70 * s, y - 140 * s)], elbows=[(x - 125 * s, y - 205 * s), (x + 125 * s, y - 205 * s)])
    if pose == 'hold': return dict(hands=[(x - 42 * s, y - 205 * s), (x + 42 * s, y - 205 * s)], arms_front=True)
    if pose == 'holdR': return dict(hands=[(x - 80 * s, y - 130 * s), (x + 110 * s, y - 215 * s)], arms_front=True)
    if pose == 'shrug': return dict(hands=[(x - 150 * s, y - 255 * s), (x + 150 * s, y - 255 * s)])
    if pose == 'fist': return dict(hands=[(x - 80 * s, y - 130 * s), (x + 115 * s, y - 335 * s)])
    if pose == 'chin': return dict(hands=[(x - 80 * s, y - 130 * s), (x + 30 * s, y - 300 * s)], arms_front=True)
    if pose == 'wave': return dict(hands=[(x - 80 * s, y - 130 * s), (x + 150 * s + 25 * s * math.sin(x), y - 330 * s)])
    if pose == 'pray': return dict(hands=[(x - 18 * s, y - 225 * s), (x + 18 * s, y - 225 * s)], arms_front=True)
    if pose == 'cheer': return dict(hands=[(x - 160 * s, y - 360 * s), (x + 160 * s, y - 360 * s)])
    return {}

def draw_prop(c, kind, x, y, s, t=0.0):
    """prop centred near (x, y) in px, s = figure scale"""
    c.save(); c.translate(x, y); c.scale(s, s)
    if kind in ('warmer', 'ladle'):
        c.save(); c.rotate(-0.5)
        rrect(c, -8, -230, 16, 210, 6); fill_stroke(c, hexc('#7a4a2a'), 5)
        c.arc(0, 20, 58, 0, 2 * math.pi); fill_stroke(c, hexc('#d08a38'), 7)
        if kind == 'warmer':
            c.arc(0, 20, 44, 0, 2 * math.pi); col(c, hexc('#e8a850')); c.fill()
            for k in range(6): a = k / 6 * 2 * math.pi; c.arc(math.cos(a) * 24, 20 + math.sin(a) * 24, 5, 0, 2 * math.pi); col(c, INK + (0.6,)); c.fill()
        else:
            c.arc(0, 20, 44, 0, 2 * math.pi); col(c, hexc('#5a2a0a')); c.fill()
        c.restore()
    elif kind == 'money':
        for k in range(5):
            rrect(c, -75, -20 - k * 12, 150, 66, 8); fill_stroke(c, hexc('#cfe0b8' if k % 2 else '#b9d3a0'), 4)
        text(c, 0, 24 - 48, '$', 44, '#2e6b3a')
    elif kind == 'box':
        rrect(c, -90, -70, 180, 130, 8); fill_stroke(c, hexc('#a8783e'), 6)
        for k in range(4): rrect(c, -70 + k * 30, -100, 60, 40, 6); fill_stroke(c, hexc('#cfe0b8'), 3)
        c.move_to(-90, -30); c.line_to(90, -30); col(c, INK + (0.4,)); c.set_line_width(4); c.stroke()
    elif kind == 'coal':
        for k, (dx, dy, r) in enumerate([(-30, 0, 34), (20, -10, 40), (0, 20, 30)]):
            c.arc(dx, dy, r, 0, 2 * math.pi); fill_stroke(c, hexc('#22222a'), 5)
            c.arc(dx - r * 0.3, dy - r * 0.3, r * 0.2, 0, 2 * math.pi); col(c, (1, 1, 1, 0.25)); c.fill()
    elif kind == 'cat':
        c.save(); c.translate(0, 10)
        c.move_to(60, 10); c.curve_to(120, 0, 120, -80, 100, -90); col(c, INK + (1,)); c.set_line_width(14); c.stroke()
        c.move_to(60, 10); c.curve_to(120, 0, 120, -80, 100, -90); col(c, hexc('#f0a040')); c.set_line_width(8); c.stroke()
        c.save(); c.scale(1, 0.62); c.arc(10, 10, 72, 0, 2 * math.pi); c.restore(); fill_stroke(c, hexc('#f0a040'), 6)
        c.arc(-50, -45, 46, 0, 2 * math.pi); fill_stroke(c, hexc('#f0a040'), 6)
        for sx in (-1, 1):
            c.move_to(-50 + sx * 38, -70); c.line_to(-50 + sx * 30, -110); c.line_to(-50 + sx * 10, -86); c.close_path(); fill_stroke(c, hexc('#f0a040'), 5)
        for sx in (-1, 1): c.arc(-50 + sx * 16, -50, 6, 0, 2 * math.pi); col(c, INK + (1,)); c.fill()
        c.move_to(-56, -34); c.line_to(-50, -28); c.line_to(-44, -34); c.set_line_width(4); c.stroke()
        c.restore()
    elif kind == 'book':
        rrect(c, -80, -100, 160, 200, 8); fill_stroke(c, hexc('#7a2a2a'), 6)
        rrect(c, -60, -70, 120, 60, 4); col(c, hexc('#e8d8a8')); c.fill()
        text(c, 0, -32, 'PICKLE', 26, '#5a1a1a')
    elif kind == 'mug':
        rrect(c, -40, -60, 80, 110, 10); fill_stroke(c, hexc('#c8a060'), 6)
        c.arc(48, -5, 26, -1.4, 1.4); col(c, INK + (1,)); c.set_line_width(9); c.stroke()
        rrect(c, -44, -78, 88, 30, 14); fill_stroke(c, hexc('#fbf6e8'), 5)
    elif kind == 'letter':
        c.save(); c.rotate(-0.08); rrect(c, -70, -90, 140, 180, 6); fill_stroke(c, hexc('#f4ecd8'), 5)
        for k in range(6): c.move_to(-50, -60 + k * 24); c.line_to(50 - (k % 3) * 15, -60 + k * 24); col(c, INK + (0.45,)); c.set_line_width(4); c.stroke()
        c.arc(30, 60, 18, 0, 2 * math.pi); col(c, hexc('#b8282e')); c.fill(); c.restore()
    elif kind == 'bag':
        c.move_to(-70, 60); c.curve_to(-90, -20, -40, -70, -20, -80); c.line_to(20, -80); c.curve_to(40, -70, 90, -20, 70, 60); c.close_path(); fill_stroke(c, hexc('#c8a060'), 6)
        text(c, 0, 30, '$', 70, '#2e6b3a')
    elif kind == 'telescope':
        c.save(); c.rotate(-0.25); rrect(c, -10, -18, 190, 36, 10); fill_stroke(c, hexc('#c98a3a'), 5); rrect(c, -60, -13, 60, 26, 8); fill_stroke(c, hexc('#8a5a2a'), 5); c.restore()
    elif kind == 'rock':
        c.move_to(-50, 30); c.line_to(-40, -30); c.line_to(10, -50); c.line_to(55, -10); c.line_to(40, 35); c.close_path(); fill_stroke(c, hexc('#3a3a40'), 6)
    elif kind.startswith('flag_'):
        rrect(c, -6, -300, 12, 300, 4); fill_stroke(c, hexc('#8a6a4a'), 4)
        c.save(); c.translate(6, -290); draw_flag(c, kind[5:], 150, 100, t); c.restore()
    c.restore()

def draw_flag(c, kind, w, h, t=0.0):
    """flag in local coords 0..w, 0..h with a little wave"""
    c.save()
    wav = lambda x: math.sin(x / w * 5 + t * 6) * h * 0.06 * (x / w)
    def path():
        c.move_to(0, 0)
        for i in range(11): x = w * i / 10; c.line_to(x, wav(x))
        for i in range(10, -1, -1): x = w * i / 10; c.line_to(x, h + wav(x))
        c.close_path()
    path(); c.save(); c.clip()
    if kind == 'uk':
        col(c, hexc('#20306a')); c.paint()
        for lw, colr in ((h * 0.3, '#ffffff'), (h * 0.16, '#c8102e')):
            c.set_line_width(lw); col(c, hexc(colr))
            c.move_to(0, 0); c.line_to(w, h); c.stroke(); c.move_to(w, 0); c.line_to(0, h); c.stroke()
        for lw, colr in ((h * 0.34, '#ffffff'), (h * 0.2, '#c8102e')):
            c.set_line_width(lw); col(c, hexc(colr)); c.move_to(w / 2, -10); c.line_to(w / 2, h + 10); c.stroke(); c.move_to(-10, h / 2); c.line_to(w + 10, h / 2); c.stroke()
    elif kind == 'fr':
        for i, colr in enumerate(('#1f3f9a', '#ffffff', '#d0202e')): c.rectangle(w * i / 3, -20, w / 3 + 1, h + 40); col(c, hexc(colr)); c.fill()
    elif kind == 'sic':   # Two Sicilies: white field, royal arms
        col(c, hexc('#ffffff')); c.paint()
        c.arc(w / 2, h / 2, h * 0.3, 0, 2 * math.pi); col(c, hexc('#d8b040')); c.fill()
        c.arc(w / 2, h / 2, h * 0.2, 0, 2 * math.pi); col(c, hexc('#2a4aa0')); c.fill()
        for k in range(3): c.arc(w / 2 + (k - 1) * h * 0.08, h / 2, h * 0.035, 0, 2 * math.pi); col(c, hexc('#f0d060')); c.fill()
    elif kind == 'es':
        for i, colr in enumerate(('#c8102e', '#f1bf00', '#f1bf00', '#c8102e')): c.rectangle(-10, h * [0, 0.25, 0.5, 0.75][i], w + 20, h * 0.25 + 1); col(c, hexc(colr)); c.fill()
    elif kind == 'us':
        for i in range(7): c.rectangle(-10, h * i / 7 * 1.0 + h / 14 * 0, w + 20, h / 14); col(c, hexc('#c8102e')); c.fill()
        c.rectangle(-10, -10, w * 0.42, h * 0.52); col(c, hexc('#2a3a7a')); c.fill()
    c.restore()
    path(); col(c, INK + (1,)); c.set_line_width(5); c.stroke()
    c.restore()


def head_fx(c, kind, hx, hy, s, t):
    r = 95 * s
    if kind == 'stink':
        c.set_line_width(7 * s); c.set_line_cap(cairo.LINE_CAP_ROUND)
        for i in range(3):
            ph = (t * 0.7 + i / 3) % 1; x0 = hx + (i - 1) * r * 0.9 + r * 0.2; y0 = hy - r * 1.1 - ph * r * 1.6
            col(c, hexc('#7ab84a', 0.9 * math.sin(ph * math.pi)))
            c.move_to(x0, y0)
            for k in range(1, 7): c.line_to(x0 + math.sin(k * 1.4 + t * 6) * r * 0.14, y0 - k * r * 0.14)
            c.stroke()
    elif kind == 'heart':
        for i in range(2):
            ph = (t * 0.6 + i / 2) % 1; x0 = hx + r * (1.0 + 0.3 * i); y0 = hy - r * 0.6 - ph * r * 1.4; sz = r * 0.22 * (0.6 + 0.4 * math.sin(ph * math.pi))
            c.move_to(x0, y0 + sz); c.curve_to(x0 - sz * 1.6, y0 - sz * 0.4, x0 - sz * 0.6, y0 - sz * 1.6, x0, y0 - sz * 0.5)
            c.curve_to(x0 + sz * 0.6, y0 - sz * 1.6, x0 + sz * 1.6, y0 - sz * 0.4, x0, y0 + sz); c.close_path()
            col(c, hexc('#e2475a', math.sin(ph * math.pi))); c.fill_preserve(); col(c, INK + (math.sin(ph * math.pi),)); c.set_line_width(3 * s); c.stroke()
    elif kind == 'notes': music_notes(c, hx + r * 0.9, hy - r * 0.5, t, s)
    elif kind == 'zzz': zzz(c, hx + r * 0.7, hy - r * 0.7, t, s * 1.4)
    elif kind == 'tears':
        for i, dx in enumerate((-0.34, 0.34)):
            ph = (t * 1.5 + i * 0.5) % 1; x0 = hx + dx * r; y0 = hy + r * 0.1 + ph * r * 0.9
            c.arc(x0, y0, r * 0.07, 0, 2 * math.pi); col(c, hexc('#7fc8ff', 1 - ph)); c.fill()
    elif kind == 'nose':
        c.arc(hx, hy + r * 0.12, r * 0.17, 0, 2 * math.pi); fill_stroke(c, hexc('#e8322a'), 5 * s)
        c.arc(hx - r * 0.05, hy + r * 0.07, r * 0.05, 0, 2 * math.pi); col(c, (1, 1, 1, 0.8)); c.fill()
    elif kind == 'dollar':
        for i in range(3):
            ph = (t * 0.8 + i / 3) % 1; a = i * 2.1 + t * 2
            c.select_font_face('Montserrat', 0, 1); c.set_font_size(r * 0.55); x0 = hx + math.cos(a) * r * 1.3; y0 = hy - r * 0.8 - ph * r
            c.move_to(x0, y0); c.text_path('$'); col(c, hexc('#3aa05a', math.sin(ph * math.pi))); c.fill_preserve(); col(c, INK + (math.sin(ph * math.pi),)); c.set_line_width(3 * s); c.stroke()
    elif kind == 'shout':
        for sd in (-1, 1): shout_lines(c, hx + sd * r * 0.4, hy - r * 0.2, t, s * 1.1, side=sd)
    elif kind == 'q': qmark(c, hx + r * 0.9, hy - r * 1.3, 1.0, s * 0.5)
    elif kind == 'spark': sparkle(c, hx + r * 0.9, hy - r * 0.9, (t * 1.1) % 1, s * 1.2)

def chapter_card(c, k, num, title, W=1920):
    """slides in from the left at the top; k = seconds since start"""
    if k < 0 or k > 3.8: return
    u = ease(k / 0.35) * (1 - ease((k - 3.4) / 0.4)); x0 = -720 + 790 * u
    c.save(); c.translate(x0, 64)
    rrect(c, 0, 0, 660, 132, 24); col(c, (0.06, 0.07, 0.12, 0.88)); c.fill_preserve(); col(c, hexc('#ffd23f')); c.set_line_width(6); c.stroke()
    text(c, 32, 50, num, 30, '#ffd23f', center=False)
    fs = 50 if len(title) < 22 else int(50 * 22 / len(title))
    text(c, 32, 108, title, fs, '#ffffff', center=False)
    c.restore()

def label(c, k, txt, x, y, color='#1d2b63', size=40):
    if k <= 0: return
    a = min(1, k * 4); sc = 0.7 + 0.3 * ease(k * 4)
    c.save(); c.translate(x, y); c.scale(sc, sc)
    c.select_font_face('Montserrat', 0, 1); c.set_font_size(size); e = c.text_extents(txt)
    rrect(c, -e[2] / 2 - 28, -size * 0.85, e[2] + 56, size * 1.5, 18); col(c, hexc(color, 0.92 * a)); c.fill_preserve(); col(c, (1, 1, 1, a)); c.set_line_width(5); c.stroke()
    c.move_to(-e[2] / 2 - e[0], size * 0.32); col(c, (1, 1, 1, a)); c.show_text(txt)
    c.restore()

# ---------------- director ----------------
class Director:
    def __init__(self, here, cams, beats, end, chunk=2.7, tints=None):
        segs = json.load(open(os.path.join(here, 'segs.json')))
        self.n = len(segs); self.end = end; self.cams = cams; self.tints = tints or {}
        self.T = [s[1] for s in segs] + [end]
        self.B = []; cur = dict(loc=None, cams=[], cast=[], opts={})
        for i in range(self.n):
            b = beats.get(i, {})
            nb = dict(cur); nb.update(b)
            nb['opts'] = {**cur.get('opts', {}), **b.get('opts', {})} if not b.get('reset') else dict(b.get('opts', {}))
            nb['opts'] = {k: v for k, v in nb['opts'].items() if v is not None}
            for k in ('over', 'cut', 'shake', 'flash', 'chapter', 'shots'): nb[k] = b.get(k)
            nb['fresh_cams'] = 'cams' in b
            self.B.append(nb); cur = nb
        self.build()

    def line_at(self, t):
        lo, hi = 0, self.n - 1
        while lo < hi:
            m = (lo + hi + 1) // 2
            if self.T[m] <= t: lo = m
            else: hi = m - 1
        return lo

    def build(self):
        S, W, SH, FL = [], [], [], []
        k = 0; ci = 0; wd = 0
        for i, b in enumerate(self.B):
            t0, t1 = self.T[i], self.T[i + 1]; D = t1 - t0
            if b['fresh_cams']: ci = 0
            names = b['shots'] or None
            cams = b['cams']
            if names is None:
                m = 1 if len(cams) == 1 else max(1, int(round(D / b.get('chunk', 2.7))))
                names = []
                for j in range(m): names.append(cams[ci % len(cams)]); ci += 1
            m = len(names)
            # a shot may be weighted: ('cam_name', weight) gives it that share of the line instead of an equal split
            wts = [n[1] if (isinstance(n, tuple) and len(n) == 2 and isinstance(n[0], str)) else 1.0 for n in names]; acc = 0.0
            for j, nm in enumerate(names):
                if isinstance(nm, tuple) and len(nm) == 2 and isinstance(nm[0], str): nm = nm[0]
                a0 = t0 + D * acc / sum(wts); acc += wts[j]; a1 = t0 + D * acc / sum(wts)
                cam = self.cams[nm] if isinstance(nm, str) else nm
                mv = b.get('move') or MOVES[k % len(MOVES)]; k += 1
                c0, c1 = moved(cam, mv, b.get('amt', 1.0))
                into, dur = 'cut', 0.0
                if j == 0 and i > 0:
                    if b['cut'] == 'dissolve': into, dur = 'dissolve', 0.45
                    elif b['cut'] != 'cut':
                        W.append((t0, 'hl'[wd % 2])); wd += 1
                S.append(Shot(a0, a1, [(a0, c0[0], c0[1], c0[2]), (a1 + 0.0001, c1[0], c1[1], c1[2])], into=into, into_dur=dur, name=nm if isinstance(nm, str) else (b.get('loc') or '')))
            if b['shake']: SH.append((t0 + 0.08, b['shake']))
            if b['flash']: FL.append((t0 + 0.05, b['flash']))
        S[-1].t1 = self.end + 0.2
        self.SHOTS, self.WHIPS, self.SHAKES, self.FLASHES = S, W, SH, FL
        self.CH = [(self.T[i], b['chapter']) for i, b in enumerate(self.B) if b['chapter']]

    # ---- per-frame hooks ----
    def u(self, t):
        i = self.line_at(t); return i, (t - self.T[i]) / max(1e-6, self.T[i + 1] - self.T[i])

    def scene_opts(self, t):
        i, u = self.u(t); o = {}
        for k, v in self.B[i]['opts'].items(): o[k] = v(u, t) if callable(v) else v
        return o

    def actors(self, t):
        i, u = self.u(t); b = self.B[i]; A = []
        for n, a in enumerate(b['cast'] or []):
            A.append(self.make(a, t, u, n, self.T[i], self.T[i + 1]))
        return A

    def make(self, a, t, u, n, t0, t1):
        p0 = a['at']; p1 = a.get('to')
        if p1:
            w0, w1 = a.get('span', (0.0, 1.0)); v = ease((u - w0) / max(1e-6, w1 - w0))
            pos = tuple(p0[j] + (p1[j] - p0[j]) * v for j in range(3)); moving = 0 < (u - w0) / max(1e-6, w1 - w0) < 1
        else:
            pos, moving = p0, False
        if a.get('hop'): pos = (pos[0], pos[1] + abs(math.sin(t * a['hop'])) * 0.25, pos[2])
        def kw(tt, P, s, a=a, moving=moving):
            fc = a.get('fc', 'calm')
            if isinstance(fc, (list, tuple)): fc = fc[min(len(fc) - 1, int(u * len(fc)))]
            d = dict(fc=fc, blink_seed=n * 1.7 + 0.3, look=a.get('look', 0.0), lean=a.get('lean', 0.0))
            if moving: d['walk'] = tt * a.get('pace', 2.4)
            pose = a.get('pose')
            if isinstance(pose, (list, tuple)): pose = pose[min(len(pose) - 1, int(u * len(pose)))]
            d.update(pose_hands(pose, P[0][0], P[0][1], s))
            if a.get('extra'): d['extra'] = a['extra']
            if a.get('bob') is False: d['bob'] = False
            pr = a.get('prop')
            if isinstance(pr, (list, tuple)): pr = pr[min(len(pr) - 1, int(u * len(pr)))]
            if pr:
                def hold(c, hands, s_, pr=pr):
                    if pose in ('hold', 'pray', None, 'shrug', 'up', 'cheer'): hx, hy = (hands[0][0] + hands[1][0]) / 2, min(hands[0][1], hands[1][1]) - 10 * s_
                    else: hx, hy = hands[1]
                    draw_prop(c, pr, hx, hy, s_ * a.get('prop_s', 0.8), tt)
                d['hold'] = hold
            if a.get('fx'):
                fxs = a['fx'] if isinstance(a['fx'], (list, tuple)) else [a['fx']]
                def drawfx(c, P_, s_, d=d, fxs=fxs):
                    hx, hy = fig(c, P_[0][0], P_[0][1], s_, a['o'], t=tt, **d)
                    for f in fxs: head_fx(c, f, hx, hy, s_, tt)
                return drawfx
            return d
        cut = a.get('cut')
        if a.get('cut_dy') is not None: cut = ((pos[0] - 3, pos[1] + a['cut_dy'], pos[2]), (pos[0] + 3, pos[1] + a['cut_dy'], pos[2]))
        return person(pos, a['o'], kw, shadow=a.get('shadow', True), cut=cut, clip=a.get('clip'), layer=a.get('layer', 0))

    def overlays(self, c, t):
        i, u = self.u(t); t0 = self.T[i]; b = self.B[i]
        for (tc, ch) in self.CH:
            if tc <= t < tc + 4: chapter_card(c, t - tc, ch[0], ch[1])
        for ov in b['over'] or []:
            kind = ov[0]; opt = ov[-1] if isinstance(ov[-1], dict) else {}
            A = ov[1:-1] if opt else ov[1:]
            k = t - t0 - opt.get('at', 0.1)
            if k <= 0 or k > opt.get('dur', 99): continue
            if kind == 'stamp':      # ('stamp', txt, x, y, {color, w, s, rot, at})
                txt, x, y = A
                stamp(c, x, y, k, txt, opt.get('s', 0.75), opt.get('color', '#d33a35'), opt.get('rot', -0.1), opt.get('w', max(300, 72 * len(txt) + 120)))
            elif kind == 'bubble':   # ('bubble', txt, x, y, {tail, size})
                txt, x, y = A; bubble(c, x, y, txt, k * 1.3, opt.get('s', 1.0), opt.get('tail', (-1, 1)), opt.get('size', 50))
            elif kind == 'label':
                txt, x, y = A; label(c, k, txt, x, y, opt.get('color', '#1d2b63'), opt.get('size', 40))
            elif kind == 'q':
                qmark(c, A[0], A[1], k * 1.6, opt.get('s', 0.9))
            elif kind == 'sparkle':
                sparkle(c, A[0], A[1], (k * 1.2) % 1, opt.get('s', 1.2))
            elif kind == 'news':     # ('news', head, sub, date, x, y)
                newspaper(c, A[3], A[4], k * 1.2, A[0], A[1], A[2], opt.get('s', 0.85))
            elif kind == 'fn':
                A[0](c, t, k, u)

    def tint(self, t):
        b = self.B[self.u(t)[0]]; return self.tints.get(b.get('loc'), (1, 1, 1))

    def export(self, g):
        """put SHOTS/WHIPS/SHAKES/FLASHES/actors/overlays/scene_opts/tint into a shots.py module namespace g"""
        g.update(SHOTS=self.SHOTS, WHIPS=self.WHIPS, SHAKES=self.SHAKES, FLASHES=self.FLASHES)
        g.setdefault('actors', self.actors); g.setdefault('scene_opts', self.scene_opts); g.setdefault('tint', self.tint)
        if 'overlays' not in g: g['overlays'] = self.overlays
