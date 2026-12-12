# Short: Timothy Dexter's bed warmers (vertical 1080x1920). Reuses the sets of ../F_dexter (index.html copied) and the
# outfits + panels of ../F_dexter/shots.py; own vertical cameras and beat table -> engine/beats.Director.
import os, json
from core import ease
from beats import Director
from act import words

HERE = os.path.dirname(os.path.abspath(__file__))
_long = os.path.join(HERE, '..', 'F_dexter', 'shots.py'); _src = open(_long).read()
_ns = {'__file__': _long, '__name__': 'dexter_long_prelude'}
exec(compile(_src[:_src.index('B = {}')], _long, 'exec'), _ns)          # outfits (into chars.OUT), C(), panels, set offsets
C, bed_panel, map_panel, merchants_table = _ns['C'], _ns['bed_panel'], _ns['map_panel'], _ns['merchants_table']
IX, NZ, VX = _ns['IX'], _ns['NZ'], _ns['VX']

SEGS = json.load(open(os.path.join(HERE, 'segs.json')))
END = round(SEGS[-1][2] + 0.45, 2)
EMPH = {'bed', 'warmers', 'hottest', 'laughs', 'rich', 'clown', 'advice', 'hot', 'cold', 'never', 'thousands', 'south', 'ninety', 'wait',
        'heater', 'tropical', 'sugar', 'molasses', 'ladles', 'days', 'coal', 'newcastle', 'strike', 'sold', 'money', 'only', 'tropics'}
wt = words(HERE)
T = [s[1] for s in SEGS]
def at(word, n=1, line=None, pre=0.05):
    try: return max(0.05, wt(word, n) - T[line] - pre)
    except Exception: return 0.4

CAMS = {
    'hv_dex': ((1.5, 1.55, 2.4), (0, 1.25, -2), 48), 'hv_close': ((0.9, 1.5, 1.2), (0, 1.3, -2), 46), 'hv_low': ((0.9, 0.7, 1.4), (0, 1.6, -2), 50),
    'hv_merch': ((-2.4, 1.6, 4.4), (-4.0, 1.15, 0.6), 48), 'hv_crates': ((-9.4, 1.9, 0.9), (-11.8, 1.2, -4.2), 48),
    'hv_ship': ((-2, 5.0, 6), (-17, 3.4, -14), 46), 'hv_drone': ((22, 22, 38), (0, 3, -3), 46),
    'vv_table': ((VX - 2.2, 1.8, 5.8), (VX - 4.0, 1.1, 1.2), 50), 'vv_close': ((VX - 3.5, 1.6, 5.4), (VX - 3.9, 1.35, 2.2), 40),
    'vv_dex': ((VX + 3.3, 1.6, 4.6), (VX + 4.0, 1.25, 1.2), 46),
    'iv_wide': ((IX + 12, 5, -14), (IX, 2.5, 6), 48), 'iv_dock': ((IX + 2.6, 1.45, 6.2), (IX - 0.6, 1.25, 0.4), 50),
    'iv_crates': ((IX + 0.6, 2.5, 6.6), (IX + 0.6, 1.0, 0.0), 44), 'iv_shed': ((IX + 6, 2.0, 12.0), (IX + 6, 1.3, 6.5), 48),
    'iv_cauld': ((IX + 5.0, 1.8, 9.8), (IX + 4.5, 1.3, 6.2), 44), 'iv_cauld2': ((IX + 8.2, 1.8, 9.8), (IX + 7.6, 1.3, 6.4), 44),
    'nv_miners': ((2.4, 1.8, NZ - 4.4), (3.3, 1.2, NZ + 1.3), 52), 'nv_wide': ((-12, 4, NZ - 4), (8, 3, NZ + 2), 48),
}
TINTS = {'islands': (0.98, 1.0, 1.05), 'newcastle': (1.04, 1.0, 0.96), 'tavern': (0.94, 0.99, 1.06)}
DEX = (0, 0.2, -2)
def dex(fc, **kw): return C('dexter', *DEX, fc, **kw)
ISL = [C('isl1', IX - 1.4, 0.2, 1.6, 'puzzled', look=0.4, extra=['sweat']), C('isl3', IX + 0.2, 0.2, 2.2, 'calm', extra=['sweat']), C('isl4', IX + 1.6, 0.2, 1.4, 'puzzled', look=-0.4, extra=['sweat'])]
CAPT = lambda fc, **kw: C('captain', IX + 0.6, 0.2, -1.6, fc, **kw)
LX, LY = 540, 300        # overlay anchor (top third, clear of faces and captions)

B = {}
B[0] = dict(loc='harbor', cams=['hv_crates', 'hv_dex'], cast=[C('dexter', -11, 0.2, -3.6, ('smug', 'grin'), pose='holdR', prop='warmer'), dex(('smug', 'grin'), pose='holdR', prop='warmer')],
            over=[('label', 'BED WARMERS', LX, LY, {'at': at('bed', 1, 0)}), ('label', 'TO THE TROPICS', LX, LY + 80, {'at': at('hottest', 1, 0)})])
B[1] = dict(cams=['hv_merch'], cast=[C('merch1', -4.6, 0.2, 0.2, 'grin', pose='point', look=0.4, hop=9), C('merch2', -3.4, 0.2, 1.0, 'happy', pose='up', hop=7), dex('puzzled')], shake=5)
B[2] = dict(cams=['hv_drone'], cut='dissolve', move='push', over=[('label', 'MASSACHUSETTS', LX, LY, {'at': 0.3}), ('label', 'AFTER THE REVOLUTION', LX, LY + 80, {'at': at('American', 1, 2)})])
B[3] = dict(cams=['hv_close', 'hv_low'], cast=[dex(('puzzled', 'grin'), pose=('chin', 'cheer'), prop=None, fx='dollar')],
            over=[('stamp', 'CAN\'T SPELL', LX, LY, {'at': 0.4, 'dur': at('suddenly', 1, 3) - 0.4, 'color': '#3a3a40'}), ('stamp', 'RICH', LX, LY, {'at': at('rich', 1, 3), 'color': '#2e7d4a'})])
B[4] = dict(loc='tavern', cams=['vv_table', 'vv_dex'], cut='cut', cast=merchants_table(('grin', 'sly')) + [C('dexter', VX + 4, 0, 1.2, 'happy', fx='nose')],
            over=[('label', 'THE MERCHANTS', LX, LY, {'at': 0.2, 'dur': 2.0})])
B[5] = dict(cams=['vv_close'], move='push', cast=merchants_table(('sly', 'grin', 'whisper'), pose=(None, 'point')), over=[('bubble', 'TRUST US, TIM!', LX + 60, LY, {'at': 0.4})])
B[6] = dict(cams=['vv_dex'], cast=[C('dexter', VX + 4, 0, 1.2, ('happy', 'grin'), pose='holdR', prop='warmer')], over=[bed_panel(LX, LY + 40)])
B[7] = dict(loc='islands', cams=['iv_wide'], cut='dissolve', cast=[], over=[('label', 'WEST INDIES', LX, LY, {'at': 0.2}), ('stamp', 'NEVER COLD', LX, LY + 120, {'at': at('never', 1, 7), 'color': '#d0402e'})])
B[8] = dict(loc='harbor', cams=['hv_crates'], cut='cut', cast=[C('dexter', -11, 0.2, -3.6, ('happy', 'grin'), pose='cheer', hop=6), C('captain', -13.2, 0.2, -4.4, 'puzzled')],
            over=[('stamp', 'THOUSANDS', LX, LY, {'at': at('thousands', 1, 8)})])
B[9] = dict(cams=['hv_ship'], opts={'shipA_dx': lambda u, t: -14 * ease(u)}, cast=[], over=[map_panel(LX, LY + 40, 'south')])
B[10] = dict(loc='islands', cams=['iv_dock'], cut='dissolve', opts={'shipA_dx': None, 'warmers': True}, cast=[CAPT('determined', pose='hold')] + ISL,
             over=[('label', '90° IN THE SHADE', LX, LY, {'at': at('ninety', 1, 10)})])
B[11] = dict(cams=['iv_crates'], move='push', cast=[CAPT('puzzled', pose='shrug')] + [dict(a, fc=('puzzled', 'shock')) for a in ISL], over=[('q', LX + 230, LY + 40, {'at': 0.3})], shake=6)
B[12] = dict(cams=['iv_cauld2'], cast=[C('isl2', IX + 4.4, 0, 6.2, 'determined', extra=['sweat']), C('isl4', IX + 7.6, 0, 6.4, 'calm', extra=['sweat'])],
             over=[('label', 'SUGAR FARMS', LX, LY, {'at': at('sugar', 1, 12)})])
B[13] = dict(cams=['iv_cauld'], move='push', cast=[C('isl2', IX + 4.4, 0, 6.2, ('puzzled', 'sad'), pose='shrug', extra=['sweat'])],
             over=[('label', 'BOILING MOLASSES', LX, LY, {'at': at('molasses', 1, 13) - 0.3}), ('bubble', 'NEED A LONG SPOON!', LX + 40, LY + 110, {'at': 0.8, 'dur': at('molasses', 1, 13) - 0.9})])
B[14] = dict(cams=['iv_cauld', 'iv_cauld2'], cast=[C('isl2', IX + 4.4, 0, 6.2, ('grin', 'happy'), pose='holdR', prop='ladle'), C('isl4', IX + 7.6, 0, 6.4, 'happy', pose='holdR', prop='ladle')],
             over=[('stamp', 'LADLES!', LX, LY, {'at': at('ladles', 1, 14), 'color': '#c99a1a'})], flash=0.1)
B[15] = dict(cams=['iv_dock'], cast=[CAPT('happy', pose='cheer', prop='bag', fx='dollar', hop=6)] + [dict(a, fc='happy', prop='ladle', pose='holdR') for a in ISL],
             over=[('stamp', 'SOLD OUT', LX, LY, {'at': 0.3, 'color': '#2e7d4a'})])
B[16] = dict(loc='tavern', cams=['vv_table', 'vv_close'], cut='cut', opts={'warmers': None}, cast=merchants_table(('angry', 'sly'), pose=('point', None)),
             over=[('bubble', 'COAL. NEWCASTLE.', LX + 60, LY, {'at': at('send', 1, 16)})])
B[17] = dict(loc='newcastle', cams=['nv_miners'], cut='dissolve', cast=[C('miner1', 2.4, 0, NZ + 1.2, ('angry', 'happy'), pose=('fist', 'holdR'), prop=(None, 'coal')),
             C('miner2', 4.6, 0, NZ + 0.4, ('angry', 'grin'), pose=('hips', 'cheer'), look=-0.3), C('miner3', 3.4, 0, NZ + 2.4, ('sad', 'happy'), pose=('shrug', 'holdR'))],
             over=[('stamp', 'STRIKE!', LX, LY, {'at': at('strike', 1, 17), 'dur': 1.2}), ('stamp', 'SOLD OUT', LX, LY, {'at': at('Sold', 1, 17), 'color': '#2e7d4a'})])
B[18] = dict(loc='tavern', shots=['vv_table', 'vv_dex'], cut='cut', cast=merchants_table(('shock', 'sad')) + [C('dexter', VX + 4, 0, 1.2, 'happy', pose='cheer', prop='bag', fx='dollar', hop=6)],
             over=[('stamp', 'JOKE = MONEY', LX, LY, {'at': at('money', 1, 18) - 0.2, 'color': '#c99a1a', 'w': 700})])
B[19] = dict(loc='harbor', cams=['hv_dex'], cut='cut', move='push', opts={'gold': True}, cast=[dex(('smug', 'grin'), pose='holdR', prop='warmer', fx='spark')],
             over=[('sparkle', LX + 260, LY + 60, {'at': 0.5})])

D = Director(HERE, CAMS, B, END, chunk=2.0, tints=TINTS)
D.export(globals())
