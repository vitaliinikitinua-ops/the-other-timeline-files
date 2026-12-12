# Actor helpers shared by the Shorts: a person standing at a 3D point, optional clip polygon or horizontal cut line.
import json, os
from core import Actor, scale_of
from chars import fig

def words(d):
    W = json.load(open(os.path.join(d, 'words.json')))
    def wt(word, n=1):
        k = 0
        for w, s, e in W:
            if w.strip(',.?!"“”').lower() == word.lower():
                k += 1
                if k == n: return s
        raise KeyError(word)
    return wt

def person(pos, outfit, draw_kw, shadow=True, clip=None, cut=None, layer=0, extra=()):
    """pos: feet world pos. draw_kw(t, P, s) -> dict of fig kwargs, or a callable(c, P, s) that draws.
    clip: list of 3D points (polygon) the figure is clipped to. cut: (a, b) 3D points; figure is hidden below that line
    (counters, podiums). extra: more anchors, available to draw_kw as P[2:]."""
    x, y, z = pos
    anchors = [pos, (x, y + 1.75, z)] + list(extra) + (list(clip) if clip else []) + (list(cut) if cut else [])
    nc, nk = len(clip) if clip else 0, len(cut) if cut else 0
    def draw(c, P, t):
        s = scale_of(P, 0, 1)
        if clip:
            Q = P[len(P) - nk - nc:len(P) - nk]
            c.move_to(Q[0][0], Q[0][1])
            for q in Q[1:]: c.line_to(q[0], q[1])
            c.close_path(); c.clip()
        if cut:
            (ax, ay, _), (bx, by, _) = P[-2], P[-1]
            k = (by - ay) / (bx - ax) if abs(bx - ax) > 1e-3 else 0
            yl, yr = ay + k * (-4000 - ax), ay + k * (5000 - ax)
            c.move_to(-4000, -4000); c.line_to(5000, -4000); c.line_to(5000, yr); c.line_to(-4000, yl); c.close_path(); c.clip()
        kw = draw_kw(t, P, s)
        if callable(kw): kw(c, P, s); return
        fig(c, P[0][0], P[0][1], s, outfit, t=t, **kw)
    return Actor(anchors, draw, shadow=(0, 0.22) if shadow else None, layer=layer)
