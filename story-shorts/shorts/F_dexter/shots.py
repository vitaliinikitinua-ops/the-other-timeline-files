# Long A: Timothy Dexter, the luckiest fool (1776-1806). Wide 1920x1080, beat table -> engine/beats.Director.
import math, os, json
from core import ease
from chars import OUT, text, rrect, fill_stroke, hexc, col, INK, panel
from beats import Director, draw_flag
from act import words

FORMAT = 'wide'
HERE = os.path.dirname(os.path.abspath(__file__))
SEGS = json.load(open(os.path.join(HERE, 'segs.json')))
END = round(SEGS[-1][2] + 2.2, 2)
EMPH = {'bed', 'warmers', 'hottest', 'laughs', 'money', 'fool', 'richer', 'stranger', '1776', 'leather', 'smells', 'widow', 'continental', 'bread',
        'dumbest', 'buys', 'rich', 'respect', 'clown', 'worst', 'broke', 'tropical', 'thousands', 'laughing', 'ninety', 'pans', 'molasses', 'ladles',
        'coal', 'newcastle', 'strike', 'cats', 'rats', 'gold', 'lord', 'statues', 'biggest', 'greatest', 'poet', 'die', 'coffin', 'dead', 'thousand',
        'free', 'wife', 'tear', 'crying', 'wait', 'genius', 'luck', 'book', 'pickle', 'punctuation', 'pepper', 'salt', 'statue', 'week', 'sell'}
wt = words(HERE)
T = [s[1] for s in SEGS]
def at(word, n=1, line=None, pre=0.05):
    """seconds from the start of `line` to the n-th occurrence of `word`"""
    try: return max(0.05, wt(word, n) - T[line] - pre)
    except Exception: return 0.4

IX, GX, NZ, TX, PX, VX = 400.0, -400.0, 600.0, 900.0, 1000.0, 1100.0
W, H = 1920, 1080
OUT.update({
    'dexter': dict(body='#7a3a8a', shirt='suit', tie='#f2e6c8', hat='tricorn', trim_hat='#e8c35a', hair=('short', '#7a5a3a')),
    'dexter_young': dict(body='#8a6a4a', shirt='apron', hair=('messy', '#7a5a3a'), stubble=True),
    'widow': dict(body='#3a5a8a', shirt='plain', long='#3a5a8a', hair=('bun', '#7a5a3a'), lashes=True, cheeks=True),
    'wife': dict(body='#5a2a4a', shirt='plain', long='#5a2a4a', hair=('bun', '#b9b2a6'), lashes=True, glasses=True),
    'neighbor1': dict(body='#6a7a4a', shirt='jacket', hat='tricorn', hat_col='#3a2a1a', mustache='#4a3426'),
    'neighbor2': dict(body='#a05a3a', shirt='apron', hair=('bun', '#2b2420'), lashes=True, cheeks=True),
    'merch1': dict(body='#2a3a5a', shirt='suit', tie='#f2f2f2', hat='tricorn', hair=('short', '#e8e4dc'), glasses=True),
    'merch2': dict(body='#5a2a2a', shirt='suit', tie='#f2f2f2', hat='tricorn', hat_col='#2a2a2a', beard='#4a3a2a'),
    'merch3': dict(body='#2f5a3a', shirt='suit', tie='#f2f2f2', hair=('short', '#e8e4dc'), mustache='#c9c2b8'),
    'merch4': dict(body='#4a4a52', shirt='jacket', hat='tricorn', stubble=True, buttons='#e8c35a'),
    'captain': dict(body='#1f3f7a', shirt='jacket', hat='tricorn', buttons='#e8c35a', beard='#5a3a22'),
    'isl1': dict(body='#e8e0c8', shirt='tee', hat='straw'),
    'isl2': dict(body='#c86a3a', shirt='tee', hair=('short', '#2b2420'), hat='straw'),
    'isl3': dict(body='#4a8a6a', shirt='apron', hair=('bun', '#2b2420'), lashes=True),
    'isl4': dict(body='#d8b040', shirt='tee', hair=('messy', '#2b2420'), stubble=True),
    'miner1': dict(body='#3a3a40', shirt='overall', hat='flatcap', stubble=True),
    'miner2': dict(body='#4a4a52', shirt='jacket', hat='flatcap', mustache='#2b2420'),
    'miner3': dict(body='#5a4a3a', shirt='tee', hair=('messy', '#2b2420'), stubble=True),
    'poet': dict(body='#3f6f8f', shirt='apron', hat='flatcap', beard='#8a6a4a'),
    'guest1': dict(body='#2a2a32', shirt='suit', tie='#2a2a32', hat='tricorn', hair=('short', '#e8e4dc')),
    'guest2': dict(body='#3a3a3a', shirt='plain', long='#3a3a3a', hair=('bun', '#5a3a22'), lashes=True),
    'guest3': dict(body='#2a2a2a', shirt='jacket', hat='tricorn', mustache='#2b2420'),
    'guest4': dict(body='#4a3a4a', shirt='plain', long='#4a3a4a', hair=('bun', '#c9c2b8'), lashes=True, glasses=True),
    's_wash': dict(skin='#c99a62', body='#a0703a', shirt='suit', tie='#8a5a2a', hat='tricorn', hat_col='#8a5a2a', hair=('short', '#b88a52')),
    's_jeff': dict(skin='#c99a62', body='#9a6a3a', shirt='suit', tie='#8a5a2a', hair=('messy', '#b88a52')),
    's_napo': dict(skin='#c99a62', body='#a0703a', shirt='jacket', hat='bicorne', hat_col='#8a5a2a', buttons='#8a5a2a'),
    's_gen': dict(skin='#c99a62', body='#9a6a3a', shirt='jacket', hair=('short', '#b88a52'), buttons='#8a5a2a'),
    's_dex': dict(skin='#d4a46a', body='#b07a40', shirt='suit', tie='#8a5a2a', hat='tricorn', hat_col='#8a5a2a', trim_hat='#e8c35a', hair=('short', '#b88a52')),
})

# ---------------- cameras: name -> (pos, look, vertical fov) ----------------
CAMS = {
    # harbor
    'h_wide': ((9, 5.5, 15), (-4, 2.2, -10), 40), 'h_ship': ((-1, 2.6, 4), (-12, 4.5, -14), 40), 'h_drone': ((34, 26, 52), (0, 3, -2), 38),
    'h_dex': ((2.4, 1.7, 4.4), (0, 1.15, -2), 34), 'h_low': ((1.3, 0.7, 2.6), (0, 1.6, -2), 40), 'h_close': ((0.9, 1.55, 1.3), (0, 1.35, -2), 32),
    'h_merch': ((-0.6, 1.8, 6.2), (-4.2, 1.1, 0), 36), 'h_crates': ((-9, 2.4, 1.5), (-13.5, 1.4, -6), 38),
    'h_street': ((2.4, 1.8, 11.2), (0.4, 1.3, 18), 36), 'h_street_w': ((8, 4, 8), (-1, 2.6, 22), 40),
    # islands
    'i_wide': ((IX + 16, 6, -18), (IX, 2.5, 6), 40), 'i_dock': ((IX + 3.2, 1.8, 7.4), (IX - 1.5, 1.1, -0.6), 36),
    'i_crates': ((IX + 0.6, 2.6, 4.6), (IX + 0.6, 0.9, 0.2), 34), 'i_shed': ((IX + 6, 2.3, 16), (IX + 6, 1.4, 6.5), 36),
    'i_cauld': ((IX + 7.8, 2.4, 10.6), (IX + 6, 1.5, 6.8), 30), 'i_beach': ((IX - 8, 1.8, 12), (IX - 2, 1.4, 2), 38),
    'i_cats': ((IX - 1, 1.6, 8.5), (IX - 3, 0.6, 3), 36),
    # garden
    'g_wide': ((GX + 17, 6.5, 36), (GX, 5, -8), 40), 'g_statue': ((GX + 2.4, 1.5, 4.5), (GX, 6.6, -4), 44), 'g_row': ((GX - 1.5, 3.6, 25), (GX - 6, 4.3, 3), 36),
    'g_dex': ((GX + 3.8, 1.7, 13), (GX + 1.2, 1.3, 5), 34), 'g_drone': ((GX + 44, 32, 64), (GX, 3, -4), 38), 'g_sign': ((GX + 0.3, 2.0, 6.0), (GX, 1.9, -2.45), 30),
    'g_top': ((GX + 3.5, 7.2, 1.0), (GX, 6.6, -4), 36),
    # newcastle
    'n_wide': ((-15, 4, NZ - 4.5), (8, 3, NZ + 2), 40), 'n_miners': ((1.2, 1.8, NZ - 5.4), (3.4, 1.2, NZ + 1), 36),
    'n_coal': ((-0.8, 2.3, NZ + 2.6), (-2.5, 0.6, NZ - 2), 34), 'n_chimney': ((0, 3, NZ), (6, 18, NZ - 26), 44),
    # tannery
    't_med': ((TX + 2.6, 1.7, 5.2), (TX, 1.2, -0.4), 38), 't_wide': ((TX + 6, 3.2, 5.4), (TX - 1, 1.3, -2), 44), 't_close': ((TX + 1.0, 1.6, 3.0), (TX, 1.4, 0), 34),
    # parlor
    'p_wide': ((PX + 6.5, 3.6, 6.3), (PX - 1, 1.6, -2), 46), 'p_table': ((PX + 2.6, 1.9, 4.6), (PX, 1.3, 0), 36), 'p_gal': ((PX + 2.7, 1.8, 0.9), (PX + 1.5, 3.9, -5), 44),
    'p_galc': ((PX + 6.6, 4.45, -4.5), (PX + 1.6, 4.15, -5.3), 38), 'p_crowd': ((PX - 5.5, 1.9, 5.8), (PX + 1, 1.2, 0), 42), 'p_food': ((PX - 2.0, 1.9, -2.4), (PX - 5.2, 1.1, 3.4), 40),
    'p_wife': ((PX - 1.0, 1.6, 3.2), (PX - 1.6, 1.35, 1.2), 32), 'p_desk': ((PX + 1.8, 1.7, 3.8), (PX, 1.2, 1.0), 34),
    # tavern
    'v_wide': ((VX + 6.2, 3.2, 6.3), (VX - 1, 1.3, -1), 44), 'v_table': ((VX - 2.6, 1.8, 5.8), (VX - 4, 1.1, 1.2), 36), 'v_dex': ((VX + 2.4, 1.7, 6.0), (VX + 4, 1.15, 1.2), 36),
    'v_close': ((VX - 4.2, 1.65, 5.8), (VX - 4.4, 1.35, 1.4), 32), 'v_close2': ((VX - 2.8, 1.65, 5.8), (VX - 3.6, 1.35, 1.4), 32),
}
TINTS = {'islands': (0.98, 1.0, 1.05), 'newcastle': (1.04, 1.0, 0.96), 'parlor': (0.95, 1.0, 1.05), 'tavern': (0.94, 0.99, 1.06), 'tannery': (0.96, 1.0, 1.04)}

def C(o, x, y, z, fc='calm', **kw): d = dict(o=o, at=(x, y, z), fc=fc); d.update(kw); return d
# reusable casts
def merchants_table(fc=('grin',), pose=None, fx=None, extra=None):
    P = [(VX - 5.2, 0, 1.4, 'merch1', 0.3), (VX - 3.9, 0, 2.2, 'merch2', -0.2), (VX - 2.8, 0, 1.3, 'merch3', -0.4), (VX - 4.6, 0, 0.3, 'merch4', 0.2)]
    out = []
    for k, (x, y, z, o, lk) in enumerate(P):
        f = fc[k % len(fc)] if isinstance(fc, tuple) else fc
        out.append(C(o, x, y, z, f, look=lk, pose=(pose[k % len(pose)] if isinstance(pose, tuple) else pose), fx=fx, extra=extra))
    return out
def statues():
    out = []; names = ['s_wash', 's_jeff', 's_napo', 's_gen', 's_gen']
    for i in range(5):
        for sx in (-1, 1):
            out.append(C(names[(i + (sx > 0)) % 5], GX + 6 * sx, 3.8, -4 + i * 6, 'calm', bob=False, shadow=False, pose=('point' if (i + sx) % 3 == 0 else ('hips' if i % 2 else None))))
    out.append(C('s_dex', GX, 5.45, -4, 'smug', bob=False, shadow=False, pose='hips'))
    return out
def crowd(fc, xs=None, food=False):
    G = ['guest1', 'guest2', 'guest3', 'guest4', 'merch3', 'neighbor1', 'neighbor2', 'merch1']
    P = [(-3.2, 1.6), (-2.2, 2.6), (2.4, 1.8), (3.4, 2.8), (-1.0, 3.4), (1.2, 3.6), (-4.4, 3.0), (4.6, 1.2)]
    if food: P = [(-6.6, 3.0), (-5.4, 3.1), (-4.2, 2.9), (-7.6, 2.4), (-3.0, 2.5), (2.4, 1.8), (3.4, 2.8), (1.2, 3.6)]
    return [C(G[k], PX + x, 0, z, fc[k % len(fc)] if isinstance(fc, tuple) else fc, look=(0.3 if x < 0 else -0.3), extra=None) for k, (x, z) in enumerate(P)]

# ---------------- overlay panels ----------------
def note_panel(x, y, w=620, h=330, big=False):
    def fn(c, t, k, u):
        def draw(c, w_, h_):
            col(c, hexc('#e8e2c8')); c.paint()
            rrect(c, 14, 14, w_ - 28, h_ - 28, 10); col(c, hexc('#5a6a4a')); c.set_line_width(6); c.stroke()
            text(c, w_ / 2, 74, 'CONTINENTAL CURRENCY', 40, '#3a4a2a')
            c.arc(w_ / 2, h_ / 2 + 30, 70, 0, 2 * math.pi); col(c, hexc('#5a6a4a')); c.set_line_width(5); c.stroke()
            text(c, w_ / 2, h_ / 2 + 52, '$3', 64, '#3a4a2a')
            text(c, 110, h_ - 44, 'THREE', 30, '#3a4a2a'); text(c, w_ - 110, h_ - 44, 'DOLLARS', 30, '#3a4a2a')
        panel(c, x, y, w, h, k * 1.2, draw, 1.15 if big else 0.9, -0.05)
    return ('fn', fn)
def map_panel(x, y, kind):
    def fn(c, t, k, u):
        def draw(c, w_, h_):
            col(c, hexc('#7fb8e0')); c.paint()
            col(c, hexc('#a8c878'))
            if kind == 'south':
                c.move_to(0, 0); c.line_to(260, 0); c.line_to(250, 60); c.line_to(300, 110); c.line_to(220, 160); c.line_to(170, 250); c.line_to(120, 330); c.line_to(0, 330); c.close_path(); c.fill()
                for (ix, iy, rw) in [(330, 300, 40), (400, 320, 26), (460, 330, 18), (500, 300, 14)]: c.save(); c.translate(ix, iy); c.scale(1, 0.5); c.arc(0, 0, rw, 0, 2 * math.pi); c.restore(); c.fill()
                text(c, 150, 60, 'NEWBURYPORT', 24, '#1c1c22'); text(c, 420, 270, 'WEST INDIES', 26, '#1c1c22')
                path = [(260, 70), (380, 140), (420, 230), (400, 290)]
            else:
                c.move_to(0, 0); c.line_to(150, 0); c.line_to(130, 120); c.line_to(170, 220); c.line_to(80, 330); c.line_to(0, 330); c.close_path(); c.fill()
                c.move_to(560, 0); c.line_to(w_, 0); c.line_to(w_, 200); c.line_to(600, 160); c.line_to(540, 80); c.close_path(); c.fill()
                text(c, 90, 60, 'USA', 26, '#1c1c22'); text(c, 600, 50, 'ENGLAND', 26, '#1c1c22')
                path = [(150, 140), (300, 160), (450, 130), (590, 110)]
            c.set_line_width(5); c.set_dash([14, 12]); col(c, (1, 1, 1, 0.9))
            c.move_to(*path[0]); [c.line_to(*p) for p in path[1:]]; c.stroke(); c.set_dash([])
            v = ease(min(1, k / 2.4)); n = len(path) - 1; i = min(n - 1, int(v * n)); f = v * n - i
            sx = path[i][0] + (path[i + 1][0] - path[i][0]) * f; sy = path[i][1] + (path[i + 1][1] - path[i][1]) * f
            c.move_to(sx - 22, sy); c.line_to(sx + 22, sy); c.line_to(sx + 14, sy + 14); c.line_to(sx - 14, sy + 14); c.close_path(); fill_stroke(c, hexc('#6a4a30'), 4)
            c.move_to(sx, sy); c.line_to(sx, sy - 34); c.line_to(sx + 18, sy - 8); c.close_path(); fill_stroke(c, hexc('#f2ead6'), 3)
        panel(c, x, y, 680, 330, k * 1.2, draw, 1.0, 0.03)
    return ('fn', fn)
def paper_panel(x, y, lines, title=None, w=760, h=420, size=34, color='#f2e8cc', ink='#2a1c12', rot=-0.03):
    def fn(c, t, k, u):
        def draw(c, w_, h_):
            col(c, hexc(color)); c.paint()
            yy = 70
            if title: text(c, w_ / 2, yy, title, 40, '#7a2a2a'); yy += 64
            for ln in lines: text(c, w_ / 2, yy, ln, size, ink); yy += size * 1.45
        panel(c, x, y, w, h, k * 1.2, draw, 1.0, rot)
    return ('fn', fn)
def bed_panel(x, y):
    def fn(c, t, k, u):
        def draw(c, w_, h_):
            col(c, hexc('#2a3560')); c.paint()
            rrect(c, 60, 180, 420, 90, 14); fill_stroke(c, hexc('#8a5a3a'), 6)
            rrect(c, 70, 140, 400, 60, 20); fill_stroke(c, hexc('#e8e0f0'), 6)
            v = ease(min(1, k / 1.5)); px = 600 - 330 * v
            c.save(); c.translate(px, 170); c.rotate(0.05)
            c.arc(0, 0, 40, 0, 2 * math.pi); fill_stroke(c, hexc('#d08a38'), 6); rrect(c, 40, -8, 170, 16, 6); fill_stroke(c, hexc('#7a4a2a'), 4); c.restore()
            for i in range(4): c.arc(px - 20 + i * 14, 168 + (i % 2) * 6, 5, 0, 2 * math.pi); col(c, hexc('#ff7a2a')); c.fill()
            text(c, w_ / 2, 70, 'HOT COALS + COLD NIGHT', 34, '#ffffff')
        panel(c, x, y, 640, 330, k * 1.2, draw, 1.0, 0.02)
    return ('fn', fn)
def punct_panel(x, y):
    def fn(c, t, k, u):
        def draw(c, w_, h_):
            col(c, hexc('#f2e8cc')); c.paint(); text(c, w_ / 2, 64, 'THE EXTRA PAGE', 40, '#7a2a2a')
            marks = '. , ; : ! ? . , ; : ! ? . , ; : ! ? . , . ; : , ! ? . ,'.split()
            n = int(min(len(marks), k * 30))
            for i in range(n):
                text(c, 80 + (i % 9) * 75, 150 + (i // 9) * 80, marks[i], 64, '#2a1c12')
        panel(c, x, y, 760, 440, k * 1.2, draw, 1.0, 0.03)
    return ('fn', fn)

# ---------------- beats (line index -> what we see) ----------------
DEX_H = (0, 0.2, -2)
B = {}
# --- cold open (harbor) ---
B[0] = dict(loc='harbor', cams=['h_wide', 'h_dex', 'h_crates'], cast=[C('dexter', 0, 0.2, -2, ('smug', 'grin'), pose='holdR', prop='warmer'), C('captain', -11, 0.2, -4.2, 'puzzled', look=0.4)],
            over=[('label', 'BED WARMERS', 1560, 240, {'at': 1.2})])
B[1] = dict(cams=['h_merch', 'h_dex'], cast=[C('dexter', 0, 0.2, -2, 'happy', pose='holdR', prop='warmer'), C('merch1', -4.6, 0.2, 0.2, 'grin', pose='point', look=0.4, hop=9),
            C('merch2', -3.4, 0.2, 1.0, 'happy', pose='up', hop=8), C('merch3', -5.6, 0.2, 1.2, 'grin', hop=10)], shake=6)
B[2] = dict(cams=['h_ship', 'h_dex'], opts={'gold': True}, cast=[C('dexter', 0, 0.2, -2, ('shock', 'happy'), pose='cheer', prop='bag', fx='dollar'), C('captain', -11, 0.2, -4.2, 'happy', pose='up')],
            over=[('stamp', 'FULL OF MONEY', 1450, 250, {'color': '#2e7d4a', 'at': 1.4})], flash=0.15)
B[3] = dict(cams=['h_close', 'h_low'], cast=[C('dexter', 0, 0.2, -2, ('grin', 'smug'), pose='hips')],
            over=[('label', 'TIMOTHY DEXTER', 960, 190, {'at': at('Timothy', 1, 3), 'size': 46}), ('fn', lambda c, t, k, u: None)])
B[4] = dict(cams=['h_merch', 'h_close'], cast=[C('dexter', 0, 0.2, -2, ('puzzled', 'happy'), pose='shrug', fx='dollar'), C('merch1', -4.6, 0.2, 0.2, 'shock', look=0.4), C('merch2', -3.4, 0.2, 1.0, 'angry', extra=['vein'])],
            over=[('stamp', 'TERRIBLE IDEA', 560, 240, {'at': 0.3}), ('stamp', 'RICHER', 1380, 240, {'color': '#2e7d4a', 'at': at('richer', 1, 4)})])
B[5] = dict(cams=['h_drone'], cast=[C('dexter', 0, 0.2, -2, 'smug')], over=[('q', 1500, 330, {'at': 1.0})])
# --- chapter 1: the worthless money ---
B[6] = dict(loc='tannery', chapter=('CHAPTER 1', 'Worthless Money'), cut='dissolve', cams=['t_wide', 't_med'], opts={'indoor': True},
            cast=[C('dexter_young', TX, 0, 0, 'determined', pose='hold')], over=[('label', 'MASSACHUSETTS, 1776', 1480, 300, {'at': 1.0})])
B[7] = dict(cams=['t_med', 't_close', 't_wide'], cast=[C('dexter_young', TX, 0, 0, ('grin', 'happy', 'smug'), pose='hold', fx='stink'), C('neighbor2', TX + 4.4, 0, 1.6, ('puzzled', 'shock', 'angry'), look=-0.5)])
B[8] = dict(cams=['t_close', 't_med'], cast=[C('dexter_young', TX, 0, 0, ('puzzled', 'grin'), pose='holdR', prop='letter')], over=[('bubble', 'I SPEL GUD!', 1340, 300, {'at': 1.2, 'tail': (-1, 1)})])
B[9] = dict(loc='parlor', cams=['p_table', 'p_wide'], cut='dissolve', cast=[C('dexter', PX + 0.8, 0, 0.6, ('happy', 'grin'), fx='heart'), C('widow', PX - 0.6, 0, 0.8, 'happy', look=0.4, fx='heart')],
            over=[('stamp', 'JUST MARRIED', 1440, 240, {'color': '#c8507a', 'at': 0.8})])
B[10] = dict(loc='harbor', cams=['h_street_w', 'h_street'], cast=[C('neighbor1', 0, 0.2, 18, 'determined', pose='holdR', prop='money'), C('neighbor2', 1.4, 0.2, 18.6, 'calm', look=-0.4)],
             over=[note_panel(1400, 330)])
B[11] = dict(cams=['h_street'], over=[note_panel(1400, 360, big=True), ('stamp', 'CONTINENTAL', 1400, 640, {'color': '#3a5a3a', 'at': 0.5, 's': 0.6})])
B[12] = dict(cams=['h_street', 'h_street_w'], cast=[C('neighbor1', 0, 0.2, 18, ('puzzled', 'angry'), pose='holdR', prop='money'), C('neighbor2', 1.4, 0.2, 18.6, ('shock', 'yell'), look=-0.4, pose='shrug')],
             over=[('bubble', 'ONE LOAF?!', 1380, 260, {'at': 1.5})])
B[13] = dict(cams=['h_street'], cast=[C('neighbor1', 0, 0.2, 18, 'grin', pose='point'), C('neighbor2', 1.4, 0.2, 18.6, 'happy', look=-0.4, hop=8)],
             over=[('stamp', 'NOT WORTH A CONTINENTAL', 960, 230, {'w': 1100, 's': 0.62, 'at': 0.6})])
B[14] = dict(loc='parlor', cams=['p_desk'], cast=[C('dexter', PX + 0.2, 0, 1.0, ('sly', 'grin'), pose='chin')], over=[('q', 1460, 300, {'at': 0.6})])
B[15] = dict(cams=['p_table', 'p_wide'], opts={'money': True}, cast=[C('dexter', PX + 0.8, 0, 0.9, ('grin', 'happy'), pose='hold', prop='money'), C('neighbor1', PX - 1.6, 0, 1.4, 'happy', pose='holdR', prop='money', look=0.4)],
             over=[('label', 'PENNIES', 1500, 260, {'at': at('pennies', 1, 15)})])
B[16] = dict(cams=['p_table', 'p_crowd'], cast=[C('dexter', PX + 0.8, 0, 0.9, 'happy', pose='hold', prop='money'), C('neighbor1', PX - 1.6, 0, 1.4, 'grin', pose='hold', prop='box', look=0.4), C('neighbor2', PX - 2.8, 0, 2.0, 'happy', pose='wave', look=0.4)],
             over=[('bubble', 'TAKE THE WHOLE BOX!', 640, 260, {'at': at('Thank', 1, 16), 'tail': (1, 1)})])
B[17] = dict(loc='harbor', cams=['h_drone'], cut='dissolve', cast=[], over=[('stamp', 'WAR IS OVER', 960, 260, {'color': '#2e5a9a', 'at': 0.4})], flash=0.12)
B[18] = dict(cams=['h_street_w'], cast=[C('neighbor1', 0, 0.2, 18, 'shock', pose='up'), C('neighbor2', 1.4, 0.2, 18.6, 'shock', look=-0.4)],
             over=[('news', 'DEBTS PAID IN FULL', 'Old war money to be paid back', '1790', 960, 400, {'at': 0.5})])
B[19] = dict(loc='parlor', cams=['p_table', 'p_desk'], opts={'money': True}, cast=[C('dexter', PX + 0.8, 0, 0.9, ('shock', 'happy'), pose=('up', 'hold'), prop='money', fx='spark')])
B[20] = dict(cams=['p_wide', 'p_table'], cast=[C('dexter', PX + 0.8, 0, 0.9, 'happy', pose='cheer', prop='bag', fx='dollar', hop=7)], over=[('stamp', 'RICH!', 1450, 250, {'color': '#c99a1a', 'at': 0.3})], shake=8)
B[21] = dict(cams=['p_desk'], cast=[C('dexter', PX + 0.2, 0, 1.0, ('calm', 'determined'), pose='chin')], over=[('bubble', 'NOW... RESPECT.', 1350, 280, {'at': at('respect', 1, 21)})])
# --- chapter 2: the worst advice ---
B[22] = dict(loc='harbor', chapter=('CHAPTER 2', 'The Worst Advice'), cut='dissolve', cams=['h_drone', 'h_wide'], opts={'money': None},
             cast=[C('dexter', -3, 0.2, 3, 'happy', to=(2, 0.2, -1), pose=None)], over=[('label', 'NEWBURYPORT', 1500, 300, {'at': at('Newburyport', 1, 22)})])
B[23] = dict(loc='garden', cams=['g_wide', 'g_dex'], cast=[C('dexter', GX + 1.2, 0.15, 5, 'smug', pose='hips')], over=[('label', 'THE MANSION', 560, 260, {'at': 0.6}), ('label', '+ 2 SHIPS', 1400, 260, {'at': at('ships', 1, 23)})])
B[24] = dict(loc='tavern', cams=['v_wide', 'v_dex', 'v_table'], cut='dissolve', opts={'indoor': True},
             cast=merchants_table(('sly', 'grin')) + [C('dexter', VX + 4, 0, 1.2, 'happy', fx='nose', pose='wave')])
B[25] = dict(cams=['v_close', 'v_table'], cast=merchants_table(('sly', 'grin', 'smug'), pose=('point', None)) + [C('dexter', VX + 4, 0, 1.2, 'happy', fx='nose')],
             over=[('bubble', 'A TRADER? HA!', 1350, 260, {'at': 0.4})])
B[26] = dict(cams=['v_table', 'v_close2'], cast=merchants_table(('whisper', 'sly')), over=[('stamp', 'GO BROKE', 1460, 260, {'at': at('broke', 1, 26)})])
B[27] = dict(cams=['v_wide', 'v_dex'], cast=merchants_table(('sly', 'grin'), pose=('point', None)) + [C('dexter', VX + 4, 0, 1.2, ('puzzled', 'happy'), look=-0.4)],
             over=[('bubble', 'BED WARMERS!', 640, 250, {'at': at('bed', 1, 27), 'tail': (1, 1)})])
B[28] = dict(cams=['v_dex'], cast=[C('dexter', VX + 4, 0, 1.2, 'happy', pose='holdR', prop='warmer')], over=[bed_panel(560, 340)])
B[29] = dict(loc='islands', cams=['i_wide', 'i_beach'], cut='dissolve', cast=[C('isl1', IX - 3, 0.2, 1, 'calm', extra=['sweat']), C('isl2', IX - 1.6, 0.2, 1.6, 'calm', extra=['sweat'])],
             over=[('label', 'WEST INDIES', 960, 210, {'at': 0.4}), ('stamp', 'NEVER COLD', 1450, 300, {'color': '#e07a1a', 'at': at('never', 1, 29)})])
B[30] = dict(loc='harbor', cams=['h_crates', 'h_dex'], cut='cut', cast=[C('dexter', -11, 0.2, -3.6, ('happy', 'grin'), pose='cheer', hop=6), C('captain', -14, 0.2, -3.8, 'puzzled')],
             over=[('stamp', 'THOUSANDS', 1460, 250, {'at': at('thousands', 1, 30)})])
B[31] = dict(loc='tavern', cams=['v_table', 'v_close'], cast=merchants_table(('happy', 'grin'), pose=('up', None), extra=None) , shake=7)
for c_ in B[31]['cast']: c_['hop'] = 9
B[32] = dict(loc='harbor', cams=['h_wide'], opts={'shipA_dx': lambda u, t: -30 * ease(u)}, cast=[], over=[map_panel(1400, 300, 'south')])
B[33] = dict(loc='islands', cams=['i_wide', 'i_beach'], cut='dissolve', opts={'shipA_dx': None, 'warmers': True},
             cast=[C('isl1', IX - 3, 0.2, 1, 'sad', extra=['sweat']), C('isl3', IX - 1.6, 0.2, 1.8, 'calm', extra=['sweat']), C('captain', IX + 0.5, 0.2, -1.8, 'determined', extra=['sweat'])],
             over=[('label', '90° IN THE SHADE', 1460, 260, {'at': at('ninety', 1, 33)})])
ISL_CROWD = [C('isl1', IX - 3.2, 0.2, 1.4, 'puzzled', look=0.4), C('isl2', IX - 1.8, 0.2, 2.1, 'puzzled', look=0.3), C('isl3', IX + 2.6, 0.2, 1.8, 'calm', look=-0.3), C('isl4', IX + 3.8, 0.2, 1.2, 'puzzled', look=-0.4)]
B[34] = dict(cams=['i_dock', 'i_crates'], cast=[C('captain', IX + 0.6, 0.2, -1.6, 'determined', pose='hold')] + ISL_CROWD)
B[35] = dict(cams=['i_crates', 'i_dock'], cast=[C('captain', IX + 0.6, 0.2, -1.6, 'puzzled', pose='shrug')] + [dict(a, fc=('puzzled', 'grin')) for a in ISL_CROWD], over=[('q', 1500, 300, {'at': 0.5})])
B[36] = dict(cams=['i_shed', 'i_cauld'], cast=[C('isl2', IX + 4.4, 0, 6.2, 'determined', extra=['sweat']), C('isl4', IX + 7.6, 0, 6.4, 'calm', extra=['sweat'])],
             over=[('label', 'SUGAR', 600, 240, {'at': at('sugar', 1, 36)}), ('label', 'MOLASSES', 1320, 240, {'at': at('molasses', 1, 36)})])
B[37] = dict(cams=['i_shed', 'i_cauld'], cast=[C('isl2', IX + 4.4, 0, 6.2, ('puzzled', 'sad'), pose='shrug'), C('isl4', IX + 7.6, 0, 6.4, 'puzzled', pose='chin')],
             over=[('bubble', 'NEED A LONG SPOON!', 960, 230, {'at': 1.0})])
B[38] = dict(cams=['i_cauld', 'i_shed', 'i_dock'], cast=[C('isl2', IX + 4.4, 0, 6.2, ('grin', 'happy'), pose='holdR', prop='ladle'), C('isl4', IX + 7.6, 0, 6.4, 'happy', pose='holdR', prop='ladle'),
             C('isl1', IX - 3.2, 0.2, 1.4, 'happy', pose='holdR', prop='ladle'), C('isl3', IX + 2.6, 0.2, 1.8, 'happy', pose='holdR', prop='ladle')],
             over=[('stamp', 'SOLD OUT', 1460, 260, {'color': '#2e7d4a', 'at': at('sell', 1, 38)})])
B[39] = dict(loc='harbor', cams=['h_ship', 'h_dex'], cut='dissolve', opts={'gold': True, 'warmers': None}, cast=[C('dexter', 0, 0.2, -2, 'happy', pose='cheer', prop='bag', fx='dollar', hop=7)], flash=0.12)
B[40] = dict(loc='tavern', cams=['v_table', 'v_close'], opts={'gold': None}, cast=merchants_table(('shock', 'sad')), over=[('label', 'ABOUT A WEEK', 1460, 260, {'at': at('week', 1, 40)})])
B[41] = dict(cams=['v_close2', 'v_dex'], cast=merchants_table(('angry', 'sly'), pose=('point', None)) + [C('dexter', VX + 4, 0, 1.2, ('puzzled', 'happy'), look=-0.4)],
             over=[('bubble', 'COAL TO NEWCASTLE!', 700, 250, {'at': 1.0, 'tail': (1, 1)})])
B[42] = dict(loc='newcastle', cams=['n_wide', 'n_chimney', 'n_coal'], cut='dissolve', cast=[C('miner1', 2.4, 0, NZ + 1.2, 'calm'), C('miner2', 4.6, 0, NZ + 0.4, 'calm', look=-0.3)],
             over=[('label', 'NEWCASTLE, ENGLAND', 960, 210, {'at': 0.3}), ('stamp', 'COAL CAPITAL', 1450, 330, {'color': '#3a3a40', 'at': 2.0})])
B[43] = dict(loc='harbor', cams=['h_dex', 'h_low'], cut='cut', cast=[C('dexter', 0, 0.2, -2, ('smug', 'grin'), pose='hold', prop='coal')], over=[map_panel(1400, 300, 'east')])
B[44] = dict(loc='newcastle', cams=['n_miners', 'n_wide'], opts={'no_coal': True}, cast=[C('miner1', 2.4, 0, NZ + 1.2, ('angry', 'sad'), pose='fist'), C('miner2', 4.6, 0, NZ + 0.4, 'angry', pose='hips', look=-0.3), C('miner3', 3.4, 0, NZ + 2.4, 'sad', pose='shrug')],
             over=[('stamp', 'STRIKE!', 1460, 260, {'at': at('strike', 1, 44)}), ('label', 'NO COAL', 520, 260, {'at': at('run', 1, 44)})])
B[45] = dict(cams=['n_miners', 'n_wide'], opts={'no_coal': None}, cast=[C('miner1', 2.4, 0, NZ + 1.2, 'happy', pose='holdR', prop='coal', hop=7), C('miner2', 4.6, 0, NZ + 0.4, 'grin', pose='cheer'), C('miner3', 3.4, 0, NZ + 2.4, 'happy', pose='holdR', prop='coal')],
             over=[('stamp', 'SOLD!', 1460, 260, {'color': '#2e7d4a', 'at': 0.4})])
B[46] = dict(loc='islands', cams=['i_cats', 'i_beach'], cut='dissolve', opts={'cats': True, 'cats_hop': True}, cast=[C('captain', IX - 5, 0.2, 0.4, 'puzzled', pose='holdR', prop='cat')],
             over=[('label', 'THE STORY GOES...', 960, 200, {'at': at('story', 1, 46)})])
B[47] = dict(cams=['i_beach'], opts={'rats': True}, cast=[C('isl1', IX - 2.4, 0.2, 2.0, 'shock', pose='up', hop=10), C('isl3', IX - 0.8, 0.2, 2.8, 'yell', pose='up', hop=12)], shake=6)
B[48] = dict(cams=['i_cats', 'i_dock'], opts={'rats': None}, cast=[C('isl1', IX - 3.2, 0.2, 1.4, 'happy', pose='hold', prop='cat'), C('isl3', IX - 1.8, 0.2, 2.1, 'grin', pose='hold', prop='cat'), C('captain', IX - 5, 0.2, 0.4, 'happy', pose='hold', prop='bag')],
             over=[('stamp', 'SOLD OUT', 1460, 250, {'color': '#2e7d4a', 'at': 0.5})])
B[49] = dict(loc='garden', cams=['g_dex', 'g_wide'], opts={'cats': None, 'cats_hop': None}, cast=[C('dexter', GX + 1.2, 0.15, 5, 'happy', pose='cheer', prop='bag', fx='dollar')], over=[('stamp', 'GOLD', 1450, 250, {'color': '#c99a1a', 'at': at('gold', 1, 49)})])
B[50] = dict(cams=['g_dex'], move='push', amt=1.6, cast=[C('dexter', GX + 1.2, 0.15, 5, 'sly', pose='chin')], shake=5)
# --- chapter 3: lord dexter ---
B[51] = dict(chapter=('CHAPTER 3', 'Lord Timothy Dexter'), cut='dissolve', cams=['g_drone', 'g_dex'], cast=[C('dexter', GX + 1.2, 0.15, 5, ('smug', 'grin'), pose='hips', fx='spark')],
             over=[('stamp', 'LORD', 1450, 260, {'color': '#c99a1a', 'at': at('Lord', 1, 51)})])
B[52] = dict(loc='tavern', cams=['v_table'], cut='cut', cast=merchants_table(('puzzled', 'grin')), over=[('q', 1500, 300, {'at': 0.4})])
B[53] = dict(loc='garden', cams=['g_row', 'g_wide', 'g_row'], cast=statues() + [C('dexter', GX + 1.2, 0.15, 8, 'happy', pose='point')],
             over=[('label', '40 STATUES', 960, 210, {'at': at('forty', 1, 53)}), ('label', 'WASHINGTON', 520, 330, {'at': at('Washington', 1, 53), 'size': 34}),
                   ('label', 'JEFFERSON', 960, 330, {'at': at('Jefferson', 1, 53), 'size': 34}), ('label', 'NAPOLEON', 1400, 330, {'at': at('Napoleon', 1, 53), 'size': 34})])
B[54] = dict(cams=['g_statue', 'g_top'], cast=statues() + [C('dexter', GX + 2.2, 0.15, -1.2, 'happy', pose='up')], flash=0.12, shake=6)
B[55] = dict(cams=['g_sign', 'g_statue'], over=[paper_panel(960, 300, ['I AM THE FIRST IN THE EAST,', 'THE FIRST IN THE WEST,', 'AND THE GREATEST PHILOSOPHER', 'IN THE WESTERN WORLD'], w=900, h=380, size=40)])
B[56] = dict(cams=['g_dex', 'g_wide'], cast=[C('dexter', GX + 1.2, 0.15, 5, 'smug', pose='hips'), C('poet', GX - 0.6, 0.15, 6, 'happy', pose='holdR', prop='letter', fx='notes', look=0.4)],
             over=[('stamp', 'PERSONAL POET', 1450, 250, {'color': '#2e5a9a', 'at': at('poet', 1, 56)})])
B[57] = dict(loc='parlor', cams=['p_desk'], cut='dissolve', opts={'indoor': True}, cast=[C('dexter', PX + 0.2, 0, 1.0, ('calm', 'sad'), pose='chin')])
B[58] = dict(cams=['p_desk'], move='push', amt=1.8, cast=[C('dexter', PX + 0.2, 0, 1.0, 'sad', pose='pray', fx='q')])
# --- chapter 4: the fake funeral ---
B[59] = dict(chapter=('CHAPTER 4', 'The Fake Funeral'), cams=['p_table', 'p_desk'], cast=[C('dexter', PX + 0.6, 0, 1.0, ('sly', 'grin'), pose='chin')], over=[('stamp', 'JUST A LITTLE', 1450, 260, {'at': at('little', 1, 59)})])
B[60] = dict(cams=['p_table', 'p_wide'], opts={'coffin': True}, cast=[C('dexter', PX + 2.0, 0, 1.4, ('smug', 'sleep'), pose=('point', 'pray'))],
             over=[('news', 'LORD DEXTER IS DEAD', 'Funeral at the mansion', 'NEWBURYPORT', 960, 380, {'at': at('news', 1, 60)})])
B[61] = dict(cams=['p_wide', 'p_crowd'], cast=crowd(('sad', 'calm')), over=[('stamp', '3,000 GUESTS', 1460, 250, {'at': 0.4})])
B[62] = dict(cams=['p_food'], opts={'food': True}, cast=crowd(('happy', 'grin'), food=True), over=[('label', 'FREE FOOD + WINE', 600, 230, {'at': 0.4})])
B[63] = dict(cams=['p_gal', 'p_galc'], cast=crowd(('sad',)) + [C('dexter', PX + 1.6, 3.35, -5.2, ('sly', 'grin'), look=0.2)])
B[64] = dict(cams=['p_crowd', 'p_wife'], cast=crowd(('sad',), xs=None) + [C('wife', PX - 1.6, 0, 1.2, 'calm', look=0.4)])
for a_ in B[64]['cast'][:8]: a_['fx'] = 'tears'
B[65] = dict(cams=['p_wife'], move='push', amt=1.6, cast=[C('wife', PX - 1.6, 0, 1.2, ('calm', 'smug'), look=0.4)], over=[('stamp', '0 TEARS', 1450, 260, {'at': at('tear', 1, 65)})])
B[66] = dict(cams=['p_galc', 'p_gal'], cast=crowd(('shock',)) + [C('dexter', PX + 1.6, 3.35, -5.2, ('angry', 'yell'), pose=('fist', 'up'), fx='shout', extra=['vein'])],
             over=[('bubble', "WHY AREN'T YOU CRYING?!", 960, 220, {'at': at('Why', 1, 66)}), ('bubble', "I'M DEAD!", 1400, 380, {'at': at('dead', 1, 66), 'size': 60})], shake=10)
B[67] = dict(cams=['p_wide', 'p_crowd'], cast=crowd(('shock',)) + [C('dexter', PX + 0.6, 0, 1.4, 'yell', pose='point', extra=['vein'], fx='shout'), C('wife', PX - 1.0, 0, 1.2, 'smug', look=0.4)])
B[68] = dict(cams=['p_desk'], cut='cut', move='push', amt=1.4, cast=[C('dexter', PX + 0.2, 0, 1.0, ('calm', 'sly'), pose='chin')], over=[('q', 1460, 300, {'at': 0.8})], shake=10, flash=0.1)
B[69] = dict(cams=['p_desk'], cast=[C('dexter', PX + 0.2, 0, 1.0, 'puzzled', pose='shrug')])
B[70] = dict(shots=['i_cauld', 'n_miners', 'i_beach'], cast=[C('isl2', IX + 4.4, 0, 6.2, 'happy', pose='holdR', prop='ladle'), C('miner1', 2.4, 0, NZ + 1.2, 'angry', pose='fist'), C('miner2', 4.6, 0, NZ + 0.4, 'angry', look=-0.3),
             C('isl1', IX - 2.4, 0.2, 2.0, 'shock', pose='up', hop=10)], opts={'rats': True, 'no_coal': True, 'cats': None},
             over=[('label', 'LUCK?', 960, 210, {'at': 0.2})])
B[71] = dict(loc='tavern', cams=['v_table', 'v_close'], opts={'rats': None, 'no_coal': None}, cast=merchants_table(('puzzled', 'sad', 'angry')), over=[('q', 1500, 300, {'at': 0.8})])
# --- chapter 5: the pickle ---
B[72] = dict(loc='parlor', chapter=('CHAPTER 5', 'A Pickle for the Knowing Ones'), cut='dissolve', cams=['p_desk', 'p_table'], opts={'coffin': None, 'food': None},
             cast=[C('dexter', PX + 0.2, 0, 1.0, ('determined', 'grin'), pose='hold', prop='book')])
B[73] = dict(cams=['p_desk'], cast=[C('dexter', PX + 0.2, 0, 1.0, 'smug', pose='hold', prop='book')], over=[paper_panel(1450, 360, ['A PICKLE', 'FOR THE', 'KNOWING ONES', '', 'by Lord Timothy Dexter'], w=560, h=420, size=46, color='#7a2a2a', ink='#f4e8c8')])
B[74] = dict(cams=['p_desk', 'p_table'], cast=[C('dexter', PX + 0.2, 0, 1.0, 'grin', pose='hold', prop='book')],
             over=[paper_panel(1380, 330, ['I AM THE FIRST LORD IN THE', 'YOUNITED STATES AND I SPEL', 'AS I PLESE AND I CANT HELP IT', 'IT IS THE VOISE OF THE PEPEL'], w=860, h=330, size=36)])
B[75] = dict(loc='tavern', cams=['v_table', 'v_close2'], cast=merchants_table(('angry', 'yell'), pose=('holdR', None)), over=[('bubble', 'WHERE ARE THE COMMAS?!', 1300, 230, {'at': 0.3})])
for a_ in B[75]['cast']: a_['prop'] = 'book' if a_.get('pose') == 'holdR' else None
B[76] = dict(loc='parlor', cams=['p_desk'], cast=[C('dexter', PX + 0.2, 0, 1.0, 'happy', pose='hold', prop='book')], over=[punct_panel(1400, 360)])
B[77] = dict(cams=['p_table', 'p_desk'], cast=[C('dexter', PX + 0.2, 0, 1.0, ('grin', 'happy'), pose='shrug')], over=[('bubble', 'PEPPER AND SALT IT!', 1350, 260, {'at': at('pepper', 1, 77)})])
B[78] = dict(loc='garden', cams=['g_wide'], cut='dissolve', cast=statues(), over=[('label', '1806', 960, 210, {'at': 0.4})])
B[79] = dict(loc='tavern', cams=['v_table', 'v_close'], cast=merchants_table(('sad', 'angry', 'puzzled')))
B[80] = dict(loc='garden', cams=['g_statue'], cut='cut', move='push', amt=1.5, cast=statues(), flash=0.1)

D = Director(HERE, CAMS, B, END, tints=TINTS)
D.export(globals())
