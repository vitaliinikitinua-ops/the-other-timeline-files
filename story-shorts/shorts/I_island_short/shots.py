# Short: the island three countries fought over (Ferdinandea, 1831). Vertical 1080x1920. Reuses the sets of ../G_island
# (index.html copied) and the outfits + helpers of ../G_island/shots.py; own vertical cameras and beat table.
import os, json
from core import ease
from beats import Director
from act import words

HERE = os.path.dirname(os.path.abspath(__file__))
_long = os.path.join(HERE, '..', 'G_island', 'shots.py'); _src = open(_long).read()
_ns = {'__file__': _long, '__name__': 'island_long_prelude'}
exec(compile(_src[:_src.index('B = {}')], _long, 'exec'), _ns)          # outfits (into chars.OUT), C(), helpers, set offsets
C, BY, king, map_panel, ramp = _ns['C'], _ns['BY'], _ns['king'], _ns['map_panel'], _ns['ramp']
KX, UX = _ns['KX'], _ns['UX']

SEGS = json.load(open(os.path.join(HERE, 'segs.json')))
END = round(SEGS[-1][2] + 0.45, 2)
EMPH = {'three', 'flags', 'island', 'gone', 'five', '1831', 'boiling', 'smoke', 'brand', 'british', 'graham', 'splendid', 'king', 'ferdinandea',
        'french', 'julia', 'first', 'sea', 'prettiest', 'wait', 'won', 'ash', 'sandcastle', 'wave', 'december', 'water', 'no', 'seven', 'alive', 'ready'}
wt = words(HERE)
T = [s[1] for s in SEGS]
def at(word, n=1, line=None, pre=0.05):
    try: return max(0.05, wt(word, n) - T[line] - pre)
    except Exception: return 0.4

CAMS = {
    'sv_uk': ((-4.4, 2.6, 38.4), (-4.8, 2.4, 31), 48), 'sv_sic': ((0.3, 2.6, 39.0), (0.2, 2.4, 31), 48), 'sv_fr': ((4.8, 2.6, 38.4), (5.0, 2.4, 31), 48),
    'sv_beachw': ((0.5, 4.5, 50), (0, 2.6, 31), 48), 'sv_trio': ((0.2, 2.6, 41.2), (0, 1.7, 32.6), 50), 'sv_wide': ((55, 12, 85), (0, 8, 0), 46), 'sv_low': ((20, 1.8, 54), (0, 8, 0), 48),
    'sv_far': ((110, 25, 170), (0, 6, 0), 40), 'sv_deck': ((-28.6, 3.6, 76.4), (-31.4, 2.8, 70.9), 46),
    'sv_row': ((3.0, 2.0, 33.5), (8.5, 0.8, 43.5), 48), 'sv_shipsic': ((-36, 4, 80), (-52, 5, 60), 44),
    'sv_crater': ((24, 38, 34), (0, 17, 0), 46), 'sv_ftop': ((6, 6, 32), (0, 2.5, 12), 46), 'sv_shadow': ((16, 46, 38), (0, -2, 0), 50),
    'kv_close': ((KX + 0.7, 2.3, -1.0), (KX, 2.1, -5.4), 46), 'uv_wide': ((UX + 8, 8.5, 8), (UX, 5, -6), 50),
}
TINTS = {'palace': (0.95, 1.0, 1.05), 'under': (1.08, 1.0, 0.9)}
LX, LY = 540, 300
SEN = lambda fc, **kw: C('senhouse', -4.0, BY, 32.6, fc, look=0.2, **kw)
SIC = lambda fc, **kw: C('sicoff', 0.6, BY, 33.0, fc, **kw)
PRE = lambda fc, **kw: C('prevost', 4.4, BY, 32.6, fc, look=-0.2, **kw)
TRIO = lambda fc, pose=None, **kw: [SEN(fc[0], pose=pose, **kw), SIC(fc[1], pose=pose, **kw), PRE(fc[2], pose=pose, **kw)]
DECK3 = [C('senhouse', -32.6, 2.0, 71.2, 'smug', pose='holdR', prop='flag_uk', look=0.2), C('sicoff', -31.4, 2.0, 71.0, 'determined', pose='holdR', prop='flag_sic'),
         C('prevost', -30.2, 2.0, 71.2, 'smug', pose='holdR', prop='flag_fr', look=-0.2)]
SAIL = lambda fc, pose=None: [C('sailor1', -32.4, 2.0, 71.2, fc[0], pose=pose, look=0.3), C('sailor2', -31.0, 2.0, 70.8, fc[1], pose=pose), C('skipper', -29.8, 2.0, 71.1, fc[2], look=-0.3, pose=pose)]

B = {}
B[0] = dict(loc='sea', shots=['sv_uk', 'sv_sic', 'sv_fr'], opts=dict(sink=0, smoke=0.5, flags='uk sic fr', waves=0.6),
            cast=TRIO(('determined', 'determined', 'smug'), pose='fist'), over=[('stamp', '1 ISLAND · 3 FLAGS', LX, LY, {'at': at('same', 1, 0), 'w': 760})])
B[1] = dict(cams=['sv_wide'], opts=dict(sink=ramp(0, 30, 0.25, 0.9), smoke=ramp(0.5, 0), flags=lambda u, t: 'uk sic fr' if u < 0.6 else ''), cast=[],
            over=[('stamp', '5 MONTHS LATER', LX, LY, {'at': at('Five', 1, 1), 'color': '#2e5a9a', 'w': 700})], shake=6)
B[2] = dict(cams=['sv_far'], cut='dissolve', opts=dict(sink=40, smoke=0, flags='', brig=True), over=[('label', '1831', LX, LY - 60, {'at': 0.3}), map_panel(LX, LY + 160)])
B[3] = dict(cams=['sv_deck'], opts=dict(bubble=1), cast=SAIL(('shock', 'puzzled', 'yell'), pose=('point', None, 'up')), over=[('bubble', 'THE SEA IS BOILING?!', LX, LY, {'at': 0.5})], shake=4)
B[4] = dict(cams=['sv_low'], opts=dict(sink=34, smoke=1, bubble=0.5), cast=[], over=[('label', 'THE NEXT DAY', LX, LY, {'at': 0.2})])
B[5] = dict(cams=['sv_wide', 'sv_low'], opts=dict(sink=ramp(26, 0), bombs=1, ash=0.8, glow=1, smoke=1, bubble=0, brig=False), shake=8,
            over=[('stamp', 'NEW ISLAND!', LX, LY, {'at': at('island', 1, 5), 'color': '#c8541a'})])
B[6] = dict(shots=['sv_row', 'sv_uk'], opts=dict(sink=0, bombs=0, ash=0, glow=0.3, smoke=0.6, row=True, row_p=ramp(0, 0.8, 0, 0.5), flags=lambda u, t: '' if u < 0.55 else 'uk'),
            cast=[C('senhouse', 9.6, 0.1, 46, 'determined', to=(4.8, 0.1, 38), span=(0, 0.5), cut_dy=0.55, shadow=False), C('sailor1', 10.6, 0.1, 46.3, 'calm', to=(5.8, 0.1, 38.3), span=(0, 0.5), cut_dy=0.55, shadow=False),
                  SEN(('determined', 'smug'), pose=('fist', 'hips'))],
            over=[('stamp', 'GRAHAM ISLAND', LX, LY, {'at': at('Graham', 1, 6), 'color': '#20306a', 'w': 700}), ('bubble', 'SPLENDID!', LX + 120, LY + 150, {'at': at('Splendid', 1, 6)})])
B[7] = dict(shots=['kv_close', 'sv_shipsic', 'sv_sic'], opts=dict(row=False, sicship=True, flags=lambda u, t: 'uk' if u < 0.66 else 'sic'),
            cast=[king(('angry', 'yell'), pose=('fist', 'point'), extra=['vein']), SIC(('determined', 'smug'), pose=('fist', 'hips'))],
            over=[('stamp', 'FERDINANDEA', LX, LY, {'at': at('names', 1, 7), 'color': '#2a4aa0', 'w': 700})])
B[8] = dict(loc='sea', cams=['sv_fr'], opts=dict(frship=True, flags='sic fr'), cast=[PRE(('determined', 'happy'), pose=('holdR', 'point'), prop=('rock', None))],
            over=[('label', 'FRENCH SCIENTIST', LX, LY - 40, {'at': at('French', 1, 8), 'dur': 2.0}), ('stamp', 'JULIA', LX, LY + 40, {'at': at('Julia', 1, 8), 'color': '#1f3f9a'})])
_d9 = T[10] - T[9]; _c1, _c2 = 0.25 * _d9, 0.54 * _d9   # cut points of the three quote shots (weights below)
B[9] = dict(shots=[('sv_uk', 0.25), ('sv_sic', 0.29), ('sv_fr', 0.46)], opts=dict(flags='uk sic fr', hms=True), cast=TRIO(('angry', 'angry', 'smug'), pose='point'),
    over=[('bubble', 'WE WERE HERE FIRST!', LX, LY, {'at': at('We', 1, 9), 'dur': _c1 - at('We', 1, 9) - 0.05}),
          ('bubble', "IT'S IN OUR SEA!", LX, LY, {'at': _c1 + 0.05, 'dur': _c2 - _c1 - 0.1}),
          ('bubble', 'PRETTIEST NAME!', LX, LY, {'at': _c2 + 0.05})])
B[10] = dict(cams=['sv_trio'], move='push', cast=[C('senhouse', -1.9, BY, 32.8, 'puzzled', pose='shrug', look=0.3), C('sicoff', 0, BY, 33.2, 'puzzled', pose='shrug'), C('prevost', 1.9, BY, 32.8, 'puzzled', pose='shrug', look=-0.3)], over=[('q', LX + 220, LY, {'at': 0.3})], shake=5)
B[11] = dict(cams=['sv_crater'], opts=dict(smoke=0, glow=0), cast=[], over=[('label', 'LOOSE ASH', LX, LY, {'at': at('ash', 1, 11)}), ('stamp', 'SANDCASTLE', LX, LY + 90, {'at': at('sandcastle', 1, 11), 'color': '#c89a3a'})])
B[12] = dict(cams=['sv_beachw'], opts=dict(sink=ramp(0, 2.5), waves=1.8, hms=False, sicship=False, frship=False))
B[13] = dict(cams=['sv_ftop'], opts=dict(sink=21, lean=0.5, waves=1.4), over=[('label', 'DECEMBER', LX, LY, {'at': 0.2})])
B[14] = dict(cams=['sv_wide'], opts=dict(sink=ramp(23, 34, 0, 0.6), flags=lambda u, t: 'uk sic fr' if u < 0.35 else '', lean=0.5, waves=1.0), flash=0.1)
B[15] = dict(shots=['sv_shadow', 'uv_wide'], cut='dissolve', opts=dict(sink=31, clear=True, flags='', lean=0, waves=0.5),
             over=[('label', '7 METERS DOWN', LX, LY, {'at': at('seven', 1, 15)}), ('stamp', 'STILL ALIVE', LX, LY + 90, {'at': at('alive', 1, 15), 'color': '#c8541a'})])
B[16] = dict(loc='sea', cams=['sv_deck'], cut='cut', move='push', opts=dict(clear=False, sink=40, brig=True, waves=0.7), cast=DECK3,
             over=[('sparkle', LX + 240, LY + 40, {'at': 0.6})])

D = Director(HERE, CAMS, B, END, chunk=2.0, tints=TINTS)
D.export(globals())
