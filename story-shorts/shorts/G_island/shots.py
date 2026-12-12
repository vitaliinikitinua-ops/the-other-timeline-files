# Long B: the island that sank (Ferdinandea / Graham Island, 1831). Wide 1920x1080, beat table -> engine/beats.Director.
import math, os, json
from core import ease
from chars import OUT, text, rrect, fill_stroke, hexc, col, INK, panel
from beats import Director, draw_flag
from act import words

FORMAT = 'wide'
HERE = os.path.dirname(os.path.abspath(__file__))
SEGS = json.load(open(os.path.join(HERE, 'segs.json')))
END = round(SEGS[-1][2] + 2.4, 2)
EMPH = {'1831', 'island', 'sinks', 'flags', 'five', 'waiting', 'boiling', 'smoke', 'rocks', 'explodes', 'nobody', 'everybody', 'british', 'steaming',
        'graham', 'splendid', 'furious', 'volcano', 'ferdinandea', 'french', 'julia', 'three', 'spain', 'famous', 'picnic', 'first', 'sea', 'prettiest',
        'stops', 'sandcastle', 'smaller', 'lean', 'half', 'gone', 'water', 'no', 'wait', 'bigger', 'eiffel', 'alive', 'back', 'argument', 'divers',
        'plaque', 'smashed', 'who', 'seven', 'took', 'again', 'names'}
wt = words(HERE)
T = [s[1] for s in SEGS]
def at(word, n=1, line=None, pre=0.05):
    try: return max(0.05, wt(word, n) - T[line] - pre)
    except Exception: return 0.4

KX, AX, UX = 600.0, 700.0, 1000.0
OUT.update({
    'sailor1': dict(body='#f4f4f0', shirt='tee', hat='bucket', stubble=True),
    'sailor2': dict(body='#2a4a8a', shirt='tee', hair=('messy', '#5a3a22')),
    'skipper': dict(body='#5a4030', shirt='jacket', hat='flatcap', beard='#8a6a4a', buttons='#e8c35a'),
    'senhouse': dict(body='#1f2f5a', shirt='jacket', buttons='#e8c35a', hat='bicorne', mustache='#5a3a22'),
    'graham': dict(body='#2a2a32', shirt='suit', tie='#f2f2f2', hair=('short', '#c9c2b8'), glasses=True),
    'clerk': dict(body='#5a5a62', shirt='suit', tie='#2b5aa8', hair=('short', '#5a3a22')),
    'king': dict(body='#1f3f8a', shirt='imperial', hat='crown', crown_col='#f4d36a', mustache='#2b2420', long='#1f3f8a'),
    'minister': dict(body='#2a2a2a', shirt='suit', tie='#b8282e', hair=('short', '#e8e4dc'), glasses=True),
    'minister2': dict(body='#4a2a3a', shirt='suit', tie='#d8b040', hair=('short', '#2b2420'), mustache='#2b2420'),
    'sicoff': dict(body='#f2f2f2', shirt='jacket', buttons='#d8b040', hat='bicorne', mustache='#2b2420'),
    'prevost': dict(body='#5a4a3a', shirt='suit', tie='#2a2a2a', hat='top', glasses=True, beard='#6a5a4a'),
    'painter': dict(body='#c86a3a', shirt='apron', hat='bucket', mustache='#2b2420'),
    'lady': dict(body='#d77fb0', shirt='plain', long='#d77fb0', hair=('bun', '#5a3a22'), lashes=True, cheeks=True),
    'gent': dict(body='#3a5a4a', shirt='suit', tie='#f2f2f2', hat='top', mustache='#5a3a22'),
    'sci': dict(body='#4a4a52', shirt='suit', tie='#2a2a2a', hat='top', glasses=True, beard='#e8e4dc'),
    'sci2006': dict(body='#f4f4f0', shirt='labcoat', hair=('short', '#2b2420'), glasses=True),
    'diver1': dict(body='#1a1c24', shirt='plain', hat='hood', mask=True),
    'diver2': dict(body='#1a1c24', shirt='plain', hat='hood', mask=True, stubble=True),
    'fisher': dict(body='#3a6a8a', shirt='tee', hat='flatcap', stubble=True),
})

CAMS = {
    's_wide': ((70, 14, 110), (0, 7, 0), 34), 's_far': ((150, 30, 230), (0, 8, 0), 28), 's_low': ((24, 1.8, 62), (0, 9, 0), 38),
    's_beach': ((2.5, 2.1, 39.5), (0, 1.5, 31.5), 36), 's_beach_w': ((10, 3.4, 44), (0, 2.6, 30), 40), 's_flag': ((0.8, 2.3, 39.6), (0, 1.9, 31), 40), 's_flag_uk': ((-3.4, 2.7, 40.4), (-3.9, 2.5, 31), 40), 's_flag_fr': ((4.4, 2.7, 40.4), (4.8, 2.5, 31), 40),
    's_crater': ((34, 48, 42), (0, 17, 0), 40), 's_ftop': ((9, 7, 34), (0, 3, 12), 38), 's_climb': ((6, 10.5, 33), (0, 9.2, 22), 36),
    's_paint': ((-6, 2.1, 38), (-8.5, 1.5, 30.5), 36), 's_picnic': ((11, 2.2, 38), (8.5, 1.2, 31), 36),
    's_ship': ((-6, 6, 98), (-31, 6, 70), 38), 's_deck': ((-27, 3.7, 77), (-32, 2.9, 70.6), 38), 's_deckv': ((-33.5, 4.2, 75.5), (0, 8, 0), 34),
    's_water': ((-6, 3.5, 26), (0, 0, 8), 40), 's_ships': ((-10, 12, 160), (5, 6, 50), 34), 's_row': ((17, 2.6, 49), (5, 1.0, 38), 36),
    's_shadow': ((22, 55, 45), (0, -2, 0), 40),
    'k_wide': ((KX + 6, 4, 7.4), (KX - 1, 2.2, -3), 46), 'k_throne': ((KX + 1.6, 2.2, 1.8), (KX, 2.0, -5.4), 36), 'k_close': ((KX + 0.6, 2.3, -1.3), (KX, 2.1, -5.4), 32),
    'k_min': ((KX + 6.5, 1.9, 5.2), (KX + 4, 1.2, 0.8), 36),
    'a_wide': ((AX + 4, 3, 4.6), (AX - 0.5, 1.6, -2.6), 44), 'a_desk': ((AX + 2.0, 1.75, 2.0), (AX + 0.8, 1.4, -2.8), 36), 'a_map': ((AX + 0.5, 2.4, -0.5), (AX, 2.6, -5.9), 40),
    'u_wide': ((UX + 12, 9.5, 14), (UX, 4.5, -6), 44), 'u_divers': ((UX + 2.6, 7.6, 1.8), (UX, 7.0, -5.4), 38), 'u_plaque': ((UX + 0.4, 7.2, -2.2), (UX, 6.7, -5.0), 34),
    'u_deep': ((UX + 46, -2, 62), (UX, -10, -6), 44),
}
TINTS = {'palace': (0.95, 1.0, 1.05), 'admiralty': (0.95, 1.0, 1.05), 'under': (1.08, 1.0, 0.9)}

def C(o, x, y, z, fc='calm', **kw): d = dict(o=o, at=(x, y, z), fc=fc); d.update(kw); return d
BY = 0.62  # beach height
def deck(fc=('puzzled',), pose=None, fx=None):
    P = [('sailor1', -31.6, 71.2, 0.3), ('sailor2', -29.9, 70.7, -0.2), ('skipper', -34.6, 71.0, 0.4)]
    return [C(o, x, 2.0, z, fc[k % len(fc)], look=lk, pose=(pose[k % len(pose)] if isinstance(pose, tuple) else pose), fx=fx) for k, (o, x, z, lk) in enumerate(P)]
def king(fc, pose=None, **kw): return C('king', KX, 0.6, -5.4, fc, pose=pose, **kw)
def graham(fc, pose=None, **kw): return C('graham', AX, 0, -3.4, fc, pose=pose, cut=((AX - 2.5, 0.92, -1.3), (AX + 2.5, 0.92, -1.3)), **kw)
def trio(fc, pose=None, fx=None):
    return [C('senhouse', -4.2, BY, 32.4, fc[0] if isinstance(fc, tuple) else fc, look=0.3, pose=pose, fx=fx),
            C('sicoff', 0.4, BY, 33.0, fc[1 % len(fc)] if isinstance(fc, tuple) else fc, pose=pose, fx=fx),
            C('prevost', 4.6, BY, 32.4, fc[2 % len(fc)] if isinstance(fc, tuple) else fc, look=-0.3, pose=pose, fx=fx)]
DIVERS = lambda fc, pose=None: [C('diver1', UX - 0.9, 6.05, -4.6, fc, pose=pose, hop=1.3, shadow=False), C('diver2', UX + 1.0, 6.05, -4.8, fc, pose=pose, hop=1.1, look=-0.3, shadow=False)]

# ---------------- overlay panels ----------------
def map_panel(x, y, show_isl=True):
    def fn(c, t, k, u):
        def draw(c, w_, h_):
            col(c, hexc('#7fb8e0')); c.paint(); col(c, hexc('#c8d898'))
            c.move_to(80, 40); c.line_to(420, 30); c.line_to(560, 90); c.line_to(420, 140); c.line_to(250, 150); c.line_to(130, 120); c.close_path(); c.fill()   # Sicily
            c.move_to(0, 330); c.line_to(0, 250); c.line_to(120, 230); c.line_to(200, 270); c.line_to(260, 330); c.close_path(); c.fill()                      # Tunisia
            c.move_to(400, 330); c.line_to(560, 300); c.line_to(w_, 290); c.line_to(w_, 330); c.close_path(); c.fill()
            text(c, 320, 95, 'SICILY', 34, '#1c1c22'); text(c, 110, 300, 'AFRICA', 28, '#1c1c22')
            if show_isl:
                p = 0.5 + 0.5 * math.sin(t * 6); c.arc(250, 205, 10 + 8 * p, 0, 2 * math.pi); col(c, hexc('#d0202e', 0.5)); c.fill()
                c.arc(250, 205, 9, 0, 2 * math.pi); fill_stroke(c, hexc('#d0202e'), 3); text(c, 330, 212, '?', 40, '#d0202e')
        panel(c, x, y, 640, 330, k * 1.2, draw, 1.0, 0.03)
    return ('fn', fn)
def paper_panel(x, y, lines, title=None, w=760, h=420, size=34, color='#f2e8cc', ink='#2a1c12', rot=-0.03):
    def fn(c, t, k, u):
        def draw(c, w_, h_):
            col(c, hexc(color)); c.paint(); yy = 70
            if title: text(c, w_ / 2, yy, title, 40, '#7a2a2a'); yy += 64
            for ln in lines: text(c, w_ / 2, yy, ln, size, ink); yy += size * 1.45
        panel(c, x, y, w, h, k * 1.2, draw, 1.0, rot)
    return ('fn', fn)
def flags_panel(x, y, kinds, title):
    def fn(c, t, k, u):
        def draw(c, w_, h_):
            col(c, hexc('#f2e8cc')); c.paint(); text(c, w_ / 2, 60, title, 38, '#2a1c12')
            n = len(kinds)
            for i, kd in enumerate(kinds):
                if k < 0.3 * i: continue
                c.save(); c.translate(40 + i * (w_ - 80) / n + 10, 110); draw_flag(c, kd, (w_ - 80) / n - 30, 120, t); c.restore()
        panel(c, x, y, 120 + 200 * len(kinds), 280, k * 1.2, draw, 1.0, 0.02)
    return ('fn', fn)
def volcano_panel(x, y):
    def fn(c, t, k, u):
        def draw(c, w_, h_):
            col(c, hexc('#1f5a7a')); c.paint()
            col(c, hexc('#9fd8ff')); c.rectangle(0, 0, w_, 70); c.fill(); text(c, 90, 52, 'SEA LEVEL', 22, '#1f3a5a')
            v = ease(min(1, k / 1.2))
            c.move_to(20, h_); c.line_to(w_ * 0.5 - 30, 80 + (1 - v) * 260); c.line_to(w_ * 0.5 + 30, 80 + (1 - v) * 260); c.line_to(w_ - 20, h_); c.close_path(); fill_stroke(c, hexc('#5a5450'), 5)
            if k > 1.0:  # eiffel tower silhouette for scale
                ex, eb, eh = w_ - 120, h_ - 10, 180
                c.move_to(ex - 40, eb); c.line_to(ex - 6, eb - eh); c.line_to(ex + 6, eb - eh); c.line_to(ex + 40, eb); c.line_to(ex + 22, eb); c.line_to(ex, eb - 50); c.line_to(ex - 22, eb); c.close_path(); fill_stroke(c, hexc('#c8a060'), 3)
                text(c, ex, eb - eh - 14, 'EIFFEL', 20, '#ffffff')
            text(c, w_ * 0.5, h_ - 30, '30 KM WIDE', 30, '#ffffff')
        panel(c, x, y, 640, 380, k * 1.2, draw, 1.0, 0.02)
    return ('fn', fn)

# ---------------- scene-state helpers ----------------
def ramp(a, b, w0=0.0, w1=1.0): return lambda u, t: a + (b - a) * ease((u - w0) / max(1e-6, w1 - w0))

B = {}
# --- cold open ---
B[0] = dict(loc='sea', cams=['s_wide', 's_crater'], opts=dict(sink=0, smoke=1, ash=0.4, flags='uk sic fr', hms=True, sicship=True, frship=True, waves=0.6),
            over=[('label', '1831', 960, 200, {'at': 0.3})])
B[1] = dict(shots=['s_flag', 's_ships', 'k_throne'], cast=trio(('determined', 'angry', 'smug'), pose='hips') + [king('angry', pose='holdR', prop='letter')])
B[2] = dict(cams=['s_wide'], move='pull', opts=dict(sink=ramp(0, 30, 0.15, 0.9), smoke=ramp(1, 0, 0, 0.6), ash=0), cast=[], shake=8, flash=0.1)
B[3] = dict(cams=['s_low'], opts=dict(sink=30, flags='', smoke=0), over=[('stamp', '5 MONTHS', 1450, 260, {'at': at('five', 1, 3), 'color': '#2e5a9a'})])
B[4] = dict(loc='under', cams=['u_wide'], cut='dissolve', move='push', amt=1.4, opts=dict(plaque=False))
# --- chapter 1: the sea is boiling ---
B[5] = dict(loc='sea', chapter=('CHAPTER 1', 'The Sea Is Boiling'), cut='dissolve', cams=['s_far'], opts=dict(sink=40, smoke=0, hms=False, sicship=False, frship=False, brig=True),
            over=[('label', 'JULY 1831', 520, 260, {'at': 0.6}), map_panel(1400, 360)])
B[6] = dict(cams=['s_ship'], opts=dict(brig_dx=ramp(-6, 0), waves=0.4))
B[7] = dict(cams=['s_deck'], opts=dict(brig_dx=0), cast=deck(('calm', 'puzzled', 'calm')))
B[8] = dict(shots=['s_water', 's_deck', 's_deck'], opts=dict(bubble=1, fish=True), cast=deck(('shock', 'puzzled', 'angry'), fx='stink'),
            over=[('label', 'BUBBLING', 600, 240, {'at': 0.3, 'dur': 1.8}), ('label', 'DEAD FISH', 960, 240, {'at': at('Dead', 1, 8), 'dur': 1.8}), ('label', 'ROTTEN EGGS', 1360, 240, {'at': at('rotten', 1, 8)})])
B[9] = dict(cams=['s_deck'], cast=deck(('yell', 'shock', 'shock'), pose=('point', None, 'up')), over=[('bubble', 'THE SEA IS BOILING!', 1200, 240, {'at': 0.3})], shake=5)
B[10] = dict(cams=['s_deckv', 's_low'], opts=dict(smoke=1, bubble=1, sink=34), cast=deck(('shock',), pose=('point', 'up', None)),
             over=[('label', 'THE NEXT DAY', 960, 200, {'at': 0.2})])
B[11] = dict(cams=['s_low', 's_wide'], opts=dict(sink=ramp(22, 19), ash=0.6, fish=False, bubble=0), cast=[], over=[('label', 'DAY 3', 960, 200, {'at': 0.2})])
B[12] = dict(shots=['s_wide', 's_deck', 's_low'], opts=dict(sink=ramp(15, 11), bombs=1, ash=1, glow=1), cast=deck(('shock', 'yell'), pose='up'), shake=9)
B[13] = dict(cams=['s_deck'], opts=dict(bombs=0.6, sink=8), cast=deck(('shock',)) + [C('sci', -28.6, 2.0, 70.2, 'determined', pose='holdR', prop='telescope', look=-0.2)],
             over=[('label', 'NAPLES', 600, 240, {'at': at('Naples', 1, 13)}), ('label', 'MALTA', 1320, 240, {'at': at('Malta', 1, 13)})])
B[14] = dict(cams=['s_wide', 's_low'], opts=dict(sink=ramp(8, 0), bombs=0.4, ash=0.5, glow=0.6), cast=[], over=[('stamp', '20 STORIES', 1460, 260, {'at': at('twenty', 1, 14), 'color': '#3a3a40'})])
B[15] = dict(cams=['s_crater'], opts=dict(sink=0, bombs=0, glow=0.4, brig=False), over=[('stamp', 'NO OWNER', 1460, 260, {'at': at('nobody', 1, 15), 'color': '#2e5a9a'})])
B[16] = dict(cams=['s_far'], over=[('stamp', 'PROBLEM', 1460, 260, {'at': at('problem', 1, 16)})])
B[17] = dict(cams=['s_ships'], opts=dict(hms=True, sicship=True, frship=True), over=[('stamp', 'EVERYBODY WANTS IT', 960, 220, {'at': at('everybody', 1, 17), 'w': 900})])
# --- chapter 2: flags ---
B[18] = dict(chapter=('CHAPTER 2', 'Three Flags'), cams=['s_ships'], opts=dict(sicship=False, frship=False), over=[('label', 'ROYAL NAVY', 1460, 300, {'at': 0.4})])
B[19] = dict(cams=['s_row', 's_beach_w'], opts=dict(row=True, row_p=ramp(0, 1)),
             cast=[C('senhouse', 9.6, 0.1, 46, 'determined', to=(3.6, 0.1, 36), cut_dy=0.55, shadow=False), C('sailor1', 10.6, 0.1, 46.3, 'calm', to=(4.6, 0.1, 36.3), cut_dy=0.55, shadow=False)],
             over=[('label', 'CAPT. HUMPHREY SENHOUSE', 960, 200, {'at': at('Humphrey', 1, 19)})])
B[20] = dict(cams=['s_beach'], opts=dict(row_p=1, steam=1), cast=[C('senhouse', 0, BY, 32.6, ('shock', 'grin'), extra=['sweat'], hop=9)], over=[('label', 'STILL WARM', 1460, 260, {'at': 0.3})])
B[21] = dict(cams=['s_flag_uk', 's_beach_w'], opts=dict(flags='uk', steam=0), cast=[C('senhouse', -2.2, BY, 32.6, 'determined', pose='point', look=-0.3)],
             over=[('stamp', 'GRAHAM ISLAND', 1440, 250, {'at': at('Graham', 1, 21), 'color': '#20306a'})])
B[22] = dict(cams=['s_beach'], cast=[C('senhouse', -2.2, BY, 32.6, 'smug', pose='hips')], over=[('bubble', 'SPLENDID!', 1300, 260, {'at': 0.2})])
B[23] = dict(loc='admiralty', cams=['a_desk', 'a_wide'], cut='dissolve', cast=[graham('happy', pose='hold', prop='letter'), C('clerk', AX - 2.4, 0, -0.6, 'grin', look=0.4)],
             over=[('news', 'NEW BRITISH ISLAND!', 'Captain plants the flag', 'LONDON, 1831', 1500, 380, {'at': 0.3})])
B[24] = dict(loc='sea', cams=['s_far'], cut='dissolve', cast=[], over=[map_panel(1380, 360)])
B[25] = dict(loc='palace', cams=['k_wide', 'k_throne'], cut='dissolve', cast=[king('calm'), C('minister', KX + 2.6, 0, -2.4, 'calm', look=-0.4), C('minister2', KX + 3.9, 0, -1.6, 'calm', look=-0.4)],
             over=[('label', 'KING FERDINAND II', 960, 200, {'at': at('Ferdinand', 1, 25)})])
B[26] = dict(cams=['k_throne', 'k_close'], cast=[king(('shock', 'angry'), pose='fist', extra=['vein'])], shake=8)
B[27] = dict(cams=['k_close'], move='push', amt=1.5, cast=[king('yell', pose='up', extra=['vein'], fx='shout')], over=[('bubble', 'MY VOLCANO?!', 1350, 260, {'at': at('my', 1, 27)})], shake=10)
B[28] = dict(shots=['k_min', 'a_desk', 'k_min'], cast=[C('minister', KX + 3.2, 0, 0.6, 'angry', pose='holdR', prop='letter'), C('minister2', KX + 4.6, 0, 1.4, 'determined', pose='holdR', prop='letter'),
             graham('smug', pose='holdR', prop='letter')], over=[('label', 'PROTEST', 600, 240, {'at': 0.3}), ('label', 'POLITE REPLY', 1320, 240, {'at': at('polite', 1, 28)})])
B[29] = dict(loc='sea', cams=['s_ships', 's_flag'], cut='dissolve', opts=dict(flags=lambda u, t: 'uk' if u < 0.55 else 'sic', sicship=True, hms=False, row=False),
             cast=[C('sicoff', 0.8, BY, 32.6, ('determined', 'grin'), pose=('fist', 'point')), C('sailor2', 2.4, BY, 33.2, 'grin', pose='up')])
B[30] = dict(cams=['s_flag'], opts=dict(flags='sic'), cast=[C('sicoff', 0.8, BY, 32.6, 'smug', pose='hips')], over=[('stamp', 'FERDINANDEA', 1440, 250, {'at': at('Ferdinandea', 1, 30), 'color': '#2a4aa0'})])
B[31] = dict(loc='palace', cams=['k_close'], cut='cut', cast=[king('smug', pose='hips', fx='spark')])
B[32] = dict(loc='sea', cams=['s_ships'], opts=dict(frship=True), over=[('label', 'FRANCE', 1460, 300, {'at': 0.3})])
B[33] = dict(cams=['s_beach', 's_climb'], cast=[C('prevost', 2.0, BY, 32.6, ('determined', 'puzzled'), pose='holdR', prop='rock'), C('prevost', 0, 9.0, 22.4, 'determined', pose='chin')],
             over=[('label', 'CONSTANT PRÉVOST, GEOLOGIST', 960, 200, {'at': at('Constant', 1, 33)})])
B[34] = dict(cams=['s_flag_fr'], opts=dict(flags='sic fr'), cast=[C('prevost', 3.4, BY, 32.6, 'happy', pose='point', look=0.3)],
             over=[('stamp', 'JULIA', 1440, 250, {'at': at('Julia', 1, 34), 'color': '#1f3f9a'}), ('label', 'BORN IN JULY', 520, 260, {'at': at('July', 1, 34)})])
B[35] = dict(cams=['s_beach_w', 's_flag'], opts=dict(flags='uk sic fr', hms=True), cast=trio(('angry', 'angry', 'smug'), pose='hips'),
             over=[('label', '3 NAMES', 520, 230, {'at': at('names', 1, 35)}), ('label', '3 FLAGS', 960, 230, {'at': at('flags', 1, 35)}), ('label', '3 OWNERS', 1400, 230, {'at': at('owners', 1, 35)})])
B[36] = dict(cams=['s_wide'], over=[flags_panel(1400, 330, ['es'], 'SPAIN: "A PIECE?"')])
B[37] = dict(cams=['s_crater', 's_wide'], over=[('stamp', 'GRAHAM', 520, 260, {'at': 0.4, 'color': '#20306a', 's': 0.6}), ('stamp', 'FERDINANDEA', 960, 330, {'at': 1.2, 'color': '#2a4aa0', 's': 0.6}),
             ('stamp', 'JULIA', 1400, 260, {'at': 2.0, 'color': '#1f3f9a', 's': 0.6})])
# --- chapter 3: famous ---
B[38] = dict(chapter=('CHAPTER 3', 'The Most Famous Rock'), cams=['s_wide'], opts=dict(tour=True), over=[('sparkle', 1460, 300, {'at': 0.3})])
B[39] = dict(shots=['s_paint', 's_climb', 's_picnic'], cast=[C('painter', -10.6, BY, 31.2, 'happy', pose='holdR', look=0.4), C('sci', 0, 9.0, 22.4, 'determined', pose='point'),
             C('lady', 7.6, BY, 32.0, 'happy', pose='hold', prop='mug'), C('gent', 9.6, BY, 31.6, 'grin', look=-0.3)],
             over=[('label', 'PAINTERS', 960, 200, {'at': 0.2, 'dur': 2.0}), ('label', 'SCIENTISTS', 960, 200, {'at': at('Scientists', 1, 39), 'dur': 1.6}), ('label', 'PICNIC ON A VOLCANO', 960, 200, {'at': at('picnic', 1, 39) - 0.6})])
B[40] = dict(loc='admiralty', cams=['a_desk'], cut='dissolve', opts=dict(tour=False), cast=[graham('puzzled', pose='hold', prop='letter')],
             over=[('news', 'OURS!', 'says London', 'LONDON', 1350, 370, {'at': 0.2, 'dur': 1.4}), ('news', 'A NOUS!', 'says Paris', 'PARIS', 1350, 370, {'at': at('Paris', 1, 40), 'dur': 1.4}),
                   ('news', 'NOSTRA!', 'says Naples', 'NAPLES', 1350, 370, {'at': at('Naples', 1, 40)})])
B[41] = dict(loc='sea', cams=['s_ships', 's_far'], opts=dict(hms=True, sicship=True, frship=True), over=[('label', 'NAVIES WATCHING', 960, 200, {'at': at('Navies', 1, 41)})])
B[42] = dict(cams=['s_flag_uk'], opts=dict(flags='uk sic fr'), cast=trio(('angry', 'calm', 'calm'), pose=('point',)), over=[('bubble', 'WE WERE HERE FIRST!', 1250, 240, {'at': 0.5})])
B[43] = dict(cams=['s_flag'], cast=trio(('calm', 'angry', 'calm')), over=[('bubble', "IT'S IN OUR SEA!", 1250, 220, {'at': 0.5})])
B[44] = dict(cams=['s_flag_fr'], cast=trio(('calm', 'calm', 'smug'), pose=None), over=[('bubble', 'PRETTIEST NAME!', 1250, 240, {'at': 0.5})])
B[45] = dict(cams=['s_beach_w'], move='push', cast=trio(('angry', 'angry', 'angry'), pose='hips', fx=None), shake=6)
for a_ in B[45]['cast']: a_['extra'] = ['vein']
B[46] = dict(cams=['s_low'], move='push', amt=1.4, cast=[], opts=dict(smoke=1, glow=0.3), shake=4)
# --- chapter 4: the sandcastle ---
B[47] = dict(chapter=('CHAPTER 4', 'The Sandcastle'), cams=['s_wide'], opts=dict(smoke=ramp(1, 0), ash=0, glow=0), over=[('label', 'LATE SUMMER', 1460, 300, {'at': 0.4})])
B[48] = dict(cams=['s_climb', 's_crater'], opts=dict(smoke=0), cast=[C('sci', 0, 9.0, 22.4, ('puzzled', 'shock'), pose='holdR', prop='rock')],
             over=[('label', 'ASH + CINDERS', 960, 200, {'at': at('ash', 1, 48)}), ('stamp', 'SANDCASTLE', 1450, 300, {'at': at('sandcastle', 1, 48), 'color': '#c89a3a'})])
B[49] = dict(cams=['s_flag'], opts=dict(waves=1.6), cast=[])
B[50] = dict(cams=['s_beach_w'], opts=dict(sink=ramp(0, 1.4), waves=1.8))
B[51] = dict(cams=['s_deckv', 's_deck'], opts=dict(sink=ramp(1.4, 3), brig=True), cast=deck(('shock', 'puzzled', 'sad'), pose=('point', None, 'chin')),
             over=[('label', 'SMALLER EVERY WEEK', 960, 200, {'at': 0.5})])
B[52] = dict(cams=['s_flag', 's_ftop'], opts=dict(sink=3.2, lean=ramp(0, 0.4), brig=False))
B[53] = dict(cams=['s_wide'], opts=dict(sink=ramp(4, 11), lean=0.4), over=[('stamp', 'HALF', 1450, 260, {'at': at('half', 1, 53), 'color': '#3a3a40'})])
B[54] = dict(cams=['s_low'], opts=dict(sink=ramp(11, 15)))
B[55] = dict(cams=['s_ftop'], opts=dict(sink=ramp(19, 21.4), lean=0.5, waves=1.4), over=[('label', 'DECEMBER', 960, 200, {'at': 0.3})])
B[56] = dict(cams=['s_wide'], opts=dict(sink=ramp(23, 32, 0, 0.5), flags=lambda u, t: 'uk sic fr' if u < 0.4 else '', waves=1.0), flash=0.1)
B[57] = dict(cams=['s_shadow'], opts=dict(sink=26, clear=True, waves=0.5, flags=''), move='push')
B[58] = dict(shots=['k_close', 'a_desk'], opts=dict(clear=False), cast=[king('sad', pose='shrug'), graham('puzzled', pose='shrug')])
# --- chapter 5: still alive ---
B[59] = dict(loc='sea', cams=['s_low'], cut='cut', opts=dict(sink=40), move='push', amt=1.6, over=[('q', 1460, 300, {'at': 0.5})], shake=10, flash=0.1)
B[60] = dict(loc='under', chapter=('CHAPTER 5', 'Still Alive'), cams=['u_wide'], cut='dissolve')
B[61] = dict(cams=['u_deep'], move='pull', amt=1.6)
B[62] = dict(cams=['u_deep', 'u_wide'], cast=[], over=[('label', '2006', 520, 220, {'at': 0.3}), volcano_panel(1380, 380)])
B[63] = dict(cams=['u_wide'], move='push', amt=1.3, shake=4)
B[64] = dict(loc='sea', cams=['s_wide'], cut='dissolve', opts=dict(sink=ramp(30, 12), smoke=ramp(0, 0.7), lean=0, waves=0.6), over=[('label', 'IF IT ERUPTS...', 960, 200, {'at': 0.3})])
B[65] = dict(cams=['s_beach_w'], opts=dict(sink=0, smoke=0.5, flags='uk sic fr'), cast=trio(('angry', 'angry', 'angry'), pose='point'),
             over=[('stamp', 'SAME ARGUMENT', 1450, 250, {'at': at('argument', 1, 65), 'w': 760})])
B[66] = dict(cams=['s_low'], opts=dict(sink=40, smoke=0, flags='', bubble=1), shake=8)
B[67] = dict(cams=['s_far'], opts=dict(bubble=0.5), over=[flags_panel(1380, 330, ['uk', 'sic', 'fr'], 'ROUND TWO?')])
B[68] = dict(loc='under', cams=['u_wide'], cut='dissolve', opts=dict(bubble=0), over=[('label', 'EARLY 2000s', 960, 200, {'at': 0.3})], shake=8)
B[69] = dict(loc='sea', cams=['s_row'], cut='cut', opts=dict(sink=40, row=True, row_p=0.3), cast=[C('fisher', 8.2, 0.1, 43, ('puzzled', 'shock'), cut_dy=0.55, shadow=False, look=-0.3)],
             over=[('bubble', 'THE BRITISH ARE COMING?', 1300, 240, {'at': 0.6})])
B[70] = dict(loc='under', cams=['u_divers', 'u_wide'], cut='dissolve', opts=dict(tour=False, row=False), cast=DIVERS('determined'))
B[71] = dict(cams=['u_plaque', 'u_divers'], opts=dict(plaque=True), cast=DIVERS(('determined', 'happy'), pose='hold'))
B[72] = dict(cams=['u_plaque'], move='push', cast=[], over=[paper_panel(1350, 340, ['THIS PIECE OF LAND,', 'ONCE FERDINANDEA,', 'BELONGED AND WILL ALWAYS', 'BELONG TO THE SICILIAN PEOPLE'], w=820, h=340, size=36)])
B[73] = dict(cams=['u_plaque', 'u_wide'], opts=dict(plaque=False, broken=True), over=[('stamp', 'SMASHED', 1450, 260, {'at': at('smashed', 1, 73)})], shake=10, flash=0.12)
B[74] = dict(cams=['u_divers'], cast=DIVERS(('puzzled', 'sad'), pose='shrug'), over=[('q', 1460, 300, {'at': 0.3})])
B[75] = dict(loc='sea', cams=['s_shadow'], cut='dissolve', opts=dict(sink=31, clear=True, broken=False), cast=[], over=[('label', '7 METERS DOWN', 960, 200, {'at': at('seven', 1, 75)})])
B[76] = dict(cams=['s_low'], opts=dict(clear=False, sink=40), over=[('label', 'GRAHAM?', 520, 250, {'at': 0.3}), ('label', 'FERDINANDEA?', 960, 330, {'at': 0.9}), ('label', 'JULIA?', 1400, 250, {'at': 1.5})])
B[77] = dict(cams=['s_ships'], cut='dissolve', opts=dict(hms=True, sicship=True, frship=True))
B[78] = dict(cams=['s_wide'], opts=dict(hms=False, sicship=False, frship=False, waves=1.2), move='pull')
B[79] = dict(cams=['s_water'], move='push', amt=1.6, opts=dict(bubble=1, waves=0.8))

D = Director(HERE, CAMS, B, END, tints=TINTS)
D.export(globals())
