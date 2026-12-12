# 2D cartoon characters (round white heads, thick outline, stick limbs) + props, drawn with cairo in screen px.
# s = 1 -> 440 px tall figure (head radius 95).
import math, cairocffi as cairo

INK = (0.08, 0.08, 0.1)
def hexc(h, a=1.0):
    h = h.lstrip('#'); return tuple(int(h[i:i+2], 16)/255 for i in (0, 2, 4)) + (a,)
def col(c, rgba): c.set_source_rgba(*rgba)
def ease(x):
    x = min(1, max(0, x)); return x*x*(3-2*x)
def rrect(c, x, y, w, h, r):
    r = min(r, w/2, h/2)
    c.new_sub_path(); c.arc(x+w-r, y+r, r, -math.pi/2, 0); c.arc(x+w-r, y+h-r, r, 0, math.pi/2)
    c.arc(x+r, y+h-r, r, math.pi/2, math.pi); c.arc(x+r, y+r, r, math.pi, 1.5*math.pi); c.close_path()
def fill_stroke(c, fill, lw=7):
    col(c, fill if len(fill) == 4 else fill+(1,)); c.fill_preserve(); col(c, INK+(1,)); c.set_line_width(lw); c.stroke()
def text(c, x, y, s, size, color='#111111', font='Montserrat', bold=True, center=True):
    c.select_font_face(font, 0, 1 if bold else 0); c.set_font_size(size); col(c, hexc(color))
    e = c.text_extents(s); c.move_to(x-(e[2]/2+e[0] if center else 0), y); c.show_text(s)

# ---------------- outfits ----------------
OUT = {
    'prisoner': dict(body='stripes', hat='beanie', stubble=True, badge='4711'),
    'guard': dict(body='#20304f', hat='peaked', mustache='#4a3426', buttons='#e8c35a'),
    'newbie': dict(body='#e0533d', shirt='tee', hair=('messy', '#5b3a22')),
    'newguy': dict(body='#3a83c9', shirt='tee', hair=('messy', '#d9b35c')),
    'frau': dict(body='#d77fb0', shirt='robe', hat='rollers', hair=('bun', '#b9b2a6'), glasses=True, lashes=True, cheeks=True),
    'dogman': dict(body='#556b3f', shirt='jacket', hat='flatcap', mustache='#8a8178', glasses=False),
    'driver': dict(body='#1f3f7a', shirt='jacket', hat='peaked_white', buttons='#e8c35a'),
    'engineer': dict(body='#f08a24', shirt='overall', hat='hardhat'),
    'engineer2': dict(body='#f08a24', shirt='overall', hat='hardhat', glasses=True),
    'kid': dict(body='#7a4fc4', shirt='tee', hat='cap_back', hair=('short', '#2b2420')),
    'cleaner': dict(body='#3f8f6a', shirt='overall', hat='bucket'),
    'shopkeeper': dict(body='#c94f3c', shirt='apron', hair=('short', '#2b2420'), mustache='#2b2420'),
    'pharmacist': dict(body='#f4f4f0', shirt='labcoat', hair=('bun', '#2b2420'), glasses=True, lashes=True),
    'customer': dict(body='#2f7f8f', shirt='tee', hair=('short', '#2b2420'), shades=True),
    'commuter': dict(body='#6f7480', shirt='suit', tie='#d33a35', hair=('short', '#2b2420')),
    'commuter2': dict(body='#8a6f4a', shirt='tee', hair=('bun', '#2b2420'), lashes=True),
    'official': dict(body='#3a4250', shirt='suit', tie='#2b5aa8', hair=('short', '#2b2420'), glasses=True),
    'emperor': dict(body='#5b2a86', shirt='imperial', hat='crown', beard='#5a3a22', long='#5b2a86'),
    'emperor2': dict(body='#b8282e', shirt='imperial', hat='crown', beard='#5a3a22', long='#e8b83a', crown_col='#f4d36a'),
    'liudprand': dict(body='#2c3e63', shirt='tunic', hat='skullcap', cap_col='#1c1c22', long='#2c3e63', trim='#d8c8a0', belt='#7a5a3a', stubble=True),
    'eunuch1': dict(body='#f2efe6', shirt='tunic', hair=('short', '#2b2420'), long='#f2efe6', trim='#c9a050'),
    'eunuch2': dict(body='#f2efe6', shirt='tunic', hat='skullcap', cap_col='#c9a050', long='#f2efe6', trim='#c9a050'),
    'envoy1': dict(body='#2f7f5f', shirt='tunic', hat='turban', beard='#2b2420', long='#2f7f5f'),
    'envoy2': dict(body='#8a4a2a', shirt='tunic', hat='fez', mustache='#2b2420', long='#8a4a2a'),
    'envoy3': dict(body='#3a5a8a', shirt='tunic', hair=('messy', '#d9b35c'), beard='#d9b35c', long='#3a5a8a'),
    'oldenvoy1': dict(body='#6a4a6a', shirt='tunic', hair=('short', '#d8d4cc'), beard='#e8e4dc', long='#6a4a6a'),
    'oldenvoy2': dict(body='#4a5a3a', shirt='tunic', hat='skullcap', cap_col='#7a2a2a', beard='#c8c4bc', long='#4a5a3a'),
    'worker': dict(body='#8a6a4a', shirt='tunic', hair=('messy', '#3a2a1a'), stubble=True, trim='#6a4a2a', belt='#4a3020'),
    'odo': dict(body='#7a5236', shirt='habit', hair=('tonsure', '#5b3a22'), long='#7a5236'),
    'abbot': dict(body='#3a2a22', shirt='habit', hair=('tonsure', '#c9c2b8'), beard='#d8d2c8', long='#3a2a22'),
    'abbot_night': dict(body='#f4f1e6', shirt='nightshirt', hat='nightcap', beard='#d8d2c8', long='#f4f1e6'),
    'monk1': dict(body='#6a4a32', shirt='habit', hair=('tonsure', '#2b2420'), long='#6a4a32'),
    'monk2': dict(body='#5a4030', shirt='habit', hair=('tonsure', '#8a6a4a'), beard='#8a6a4a', long='#5a4030'),
    'monk3': dict(body='#7a5a3e', shirt='habit', hair=('tonsure', '#c9c2b8'), long='#7a5a3e'),
    'lustig': dict(body='#26262e', shirt='suit', tie='#b8282e', hat='top', mustache_thin='#1c1c22', monocle=False),
    'poisson': dict(body='#7a5a3a', shirt='suit', tie='#2f5f3a', hat='bowler', mustache='#5a3a22', cheeks=True),
    'dealer1': dict(body='#4a4a52', shirt='suit', tie='#7a2a6a', hat='bowler', mustache='#2b2420', glasses=True),
    'dealer2': dict(body='#5a4a3a', shirt='suit', tie='#a07a2a', hat='flatcap', beard='#6b5a4a'),
    'dealer3': dict(body='#3a4a5a', shirt='suit', tie='#2a2a2a', hat='bowler', mustache='#c9c2b8'),
    'dealer4': dict(body='#6a3a3a', shirt='suit', tie='#d8c060', hair=('short', '#c9c2b8')),
    'dealer5': dict(body='#2f4f3f', shirt='suit', tie='#d33a35', hat='flatcap', mustache='#2b2420'),
}

def face(c, x, y, r, kind, blink=False, look=0.0, lashes=False):
    col(c, INK+(1,)); e = r*0.34; ey = y - r*0.02; lw = max(3.5, r*0.075)
    c.set_line_width(lw); c.set_line_cap(cairo.LINE_CAP_ROUND)
    lx = look*r*0.12
    def dots(rad=0.09, dy=0):
        for dx in (-e, e):
            if blink: c.move_to(x+dx-r*0.1+lx, ey+dy); c.line_to(x+dx+r*0.1+lx, ey+dy); c.stroke()
            else: c.arc(x+dx+lx, ey+dy, r*rad, 0, 2*math.pi); c.fill()
        if lashes and not blink:
            for dx, sg in ((-e, -1), (e, 1)):
                c.move_to(x+dx+lx+sg*r*0.06, ey+dy-r*0.07); c.line_to(x+dx+lx+sg*r*0.16, ey+dy-r*0.14); c.stroke()
    def brows(a, b):  # a: inner y offset, b: outer y offset (negative = up)
        c.move_to(x-e-r*0.18, ey+b*r); c.line_to(x-e+r*0.16, ey+a*r); c.stroke()
        c.move_to(x+e+r*0.18, ey+b*r); c.line_to(x+e-r*0.16, ey+a*r); c.stroke()
    if kind == 'determined':
        dots(0.095); brows(-0.18, -0.32)
        c.move_to(x-r*0.2, y+r*0.45); c.line_to(x+r*0.2, y+r*0.42); c.stroke()
    elif kind == 'smug':
        for dx in (-e, e):
            c.move_to(x+dx-r*0.15, ey); c.line_to(x+dx+r*0.15, ey); c.stroke()
            c.arc(x+dx+r*0.02, ey+r*0.035, r*0.07, 0, math.pi); c.fill()
        c.move_to(x+e-r*0.18, ey-r*0.3); c.line_to(x+e+r*0.16, ey-r*0.38); c.stroke()
        c.move_to(x-r*0.28, y+r*0.36); c.curve_to(x-r*0.05, y+r*0.56, x+r*0.22, y+r*0.5, x+r*0.36, y+r*0.24); c.stroke()
    elif kind == 'happy':
        for dx in (-e, e):
            c.move_to(x+dx-r*0.15, ey+r*0.05); c.curve_to(x+dx-r*0.05, ey-r*0.15, x+dx+r*0.05, ey-r*0.15, x+dx+r*0.15, ey+r*0.05); c.stroke()
        c.move_to(x-r*0.34, y+r*0.28); c.curve_to(x-r*0.15, y+r*0.72, x+r*0.15, y+r*0.72, x+r*0.34, y+r*0.28); c.close_path()
        c.fill_preserve(); c.stroke()
        c.move_to(x-r*0.16, y+r*0.53); c.curve_to(x-r*0.05, y+r*0.45, x+r*0.05, y+r*0.45, x+r*0.16, y+r*0.53)
        col(c, hexc('#e2575a')); c.set_line_width(lw*1.3); c.stroke(); col(c, INK+(1,)); c.set_line_width(lw)
    elif kind == 'grin':
        dots(0.09); brows(-0.32, -0.28)
        c.move_to(x-r*0.4, y+r*0.26); c.curve_to(x-r*0.2, y+r*0.66, x+r*0.2, y+r*0.66, x+r*0.4, y+r*0.26); c.close_path()
        col(c, (1, 1, 1, 1)); c.fill_preserve(); col(c, INK+(1,)); c.stroke()
        for k in (-0.2, 0, 0.2): c.move_to(x+r*k, y+r*0.3); c.line_to(x+r*k, y+r*0.55); c.stroke()
        c.move_to(x-r*0.36, y+r*0.4); c.line_to(x+r*0.36, y+r*0.4); c.stroke()
    elif kind == 'shock':
        for dx in (-e, e):
            c.arc(x+dx, ey, r*0.17, 0, 2*math.pi); col(c, (1, 1, 1, 1)); c.fill_preserve(); col(c, INK+(1,)); c.stroke()
            c.arc(x+dx, ey+r*0.02, r*0.07, 0, 2*math.pi); c.fill()
        c.save(); c.translate(x, y+r*0.52); c.scale(1, 1.35); c.arc(0, 0, r*0.14, 0, 2*math.pi); c.restore(); c.fill()
    elif kind == 'angry':
        dots(0.085, r*0.04); c.set_line_width(lw*1.3); brows(-0.12, -0.34); c.set_line_width(lw)
        c.move_to(x-r*0.22, y+r*0.5); c.curve_to(x-r*0.1, y+r*0.4, x+r*0.1, y+r*0.4, x+r*0.22, y+r*0.5); c.stroke()
    elif kind == 'yell':
        dots(0.085, r*0.04); c.set_line_width(lw*1.3); brows(-0.12, -0.34); c.set_line_width(lw)
        c.save(); c.translate(x, y+r*0.5); c.scale(1.25, 1.0); c.arc(0, 0, r*0.2, 0, 2*math.pi); c.restore()
        col(c, hexc('#5a1218')); c.fill_preserve(); col(c, INK+(1,)); c.stroke()
        c.save(); c.translate(x, y+r*0.6); c.scale(1.4, 0.6); c.arc(0, 0, r*0.1, 0, 2*math.pi); c.restore(); col(c, hexc('#e2575a')); c.fill(); col(c, INK+(1,))
    elif kind == 'puzzled':
        dots(0.085)
        c.move_to(x-e-r*0.16, ey-r*0.22); c.line_to(x-e+r*0.14, ey-r*0.24); c.stroke()
        c.move_to(x+e-r*0.14, ey-r*0.36); c.curve_to(x+e, ey-r*0.46, x+e+r*0.1, ey-r*0.44, x+e+r*0.18, ey-r*0.32); c.stroke()
        c.move_to(x-r*0.2, y+r*0.45); c.curve_to(x-r*0.07, y+r*0.38, x+r*0.07, y+r*0.52, x+r*0.2, y+r*0.42); c.stroke()
    elif kind == 'sly':  # side-eye scheming
        for dx in (-e, e):
            c.move_to(x+dx-r*0.15, ey-r*0.02); c.line_to(x+dx+r*0.15, ey-r*0.06); c.stroke()
            c.arc(x+dx+r*0.08, ey+r*0.03, r*0.065, 0, 2*math.pi); c.fill()
        c.move_to(x-r*0.3, y+r*0.42); c.curve_to(x-r*0.1, y+r*0.5, x+r*0.15, y+r*0.42, x+r*0.32, y+r*0.3); c.stroke()
    elif kind == 'sad':
        dots(0.08, r*0.03); brows(-0.3, -0.18)
        c.move_to(x-r*0.2, y+r*0.5); c.curve_to(x-r*0.08, y+r*0.4, x+r*0.08, y+r*0.4, x+r*0.2, y+r*0.5); c.stroke()
    elif kind == 'whisper':
        dots(0.08); brows(-0.26, -0.22)
        c.save(); c.translate(x+r*0.05, y+r*0.47); c.scale(1.0, 0.7); c.arc(0, 0, r*0.08, 0, 2*math.pi); c.restore(); c.fill()
    elif kind == 'sleep':
        for dx in (-e, e):
            c.move_to(x+dx-r*0.14, ey); c.curve_to(x+dx-r*0.05, ey+r*0.08, x+dx+r*0.05, ey+r*0.08, x+dx+r*0.14, ey); c.stroke()
        c.move_to(x-r*0.15, y+r*0.42); c.curve_to(x-r*0.05, y+r*0.5, x+r*0.05, y+r*0.5, x+r*0.15, y+r*0.42); c.stroke()
    else:  # calm
        dots(0.085)
        c.move_to(x-r*0.18, y+r*0.38); c.curve_to(x-r*0.06, y+r*0.48, x+r*0.06, y+r*0.48, x+r*0.18, y+r*0.38); c.stroke()

def vein(c, x, y, r):
    vx, vy = x+r*0.66, y-r*0.12; col(c, hexc('#c0262d')); c.set_line_width(max(3, r*0.07))
    for a in range(4):
        ang = a*math.pi/2+math.pi/4
        c.move_to(vx+math.cos(ang)*r*0.05, vy+math.sin(ang)*r*0.05); c.line_to(vx+math.cos(ang)*r*0.18, vy+math.sin(ang)*r*0.18); c.stroke()
def sweat(c, x, y, r):
    sx, sy = x-r*0.72, y-r*0.35
    c.move_to(sx, sy-r*0.2); c.curve_to(sx+r*0.14, sy, sx+r*0.12, sy+r*0.14, sx, sy+r*0.14)
    c.curve_to(sx-r*0.12, sy+r*0.14, sx-r*0.14, sy, sx, sy-r*0.2); c.close_path()
    col(c, hexc('#9fd8ff')); c.fill_preserve(); col(c, INK+(1,)); c.set_line_width(max(3, r*0.05)); c.stroke()

def torso(c, s, o, t):
    body = o.get('body', '#6f7480'); kind = o.get('shirt', 'plain')
    rrect(c, -62*s, -150*s, 124*s, 160*s, 40*s)
    if body == 'stripes':
        c.save(); col(c, hexc('#f1ede2')); c.fill_preserve(); c.clip(); col(c, hexc('#23252c'))
        for k in range(7): c.rectangle(-80*s, (-150+k*24)*s, 160*s, 12*s); c.fill()
        c.restore(); rrect(c, -62*s, -150*s, 124*s, 160*s, 40*s); col(c, INK+(1,)); c.set_line_width(7*s); c.stroke()
    else:
        fill_stroke(c, hexc(body), 7*s)
    c.save(); rrect(c, -62*s, -150*s, 124*s, 160*s, 40*s); c.clip()
    if kind == 'suit':
        c.move_to(-24*s, -150*s); c.line_to(0, -92*s); c.line_to(24*s, -150*s); c.close_path(); col(c, (1, 1, 1, 1)); c.fill()
        c.move_to(-9*s, -142*s); c.line_to(9*s, -142*s); c.line_to(12*s, -70*s); c.line_to(0, -58*s); c.line_to(-12*s, -70*s); c.close_path()
        fill_stroke(c, hexc(o.get('tie', '#d33a35')), 3.5*s)
        col(c, INK+(0.6,)); c.set_line_width(4*s)
        for k in (-1, 1): c.move_to(k*24*s, -150*s); c.line_to(k*6*s, -75*s); c.stroke()
        for by in (-50, -25): c.arc(0, by*s, 4.5*s, 0, 2*math.pi); col(c, INK+(1,)); c.fill()
    elif kind == 'tee':
        c.arc(0, -150*s, 26*s, 0, math.pi); col(c, INK+(0.25,)); c.fill()
        c.arc(0, -150*s, 26*s, 0, math.pi); col(c, INK+(1,)); c.set_line_width(4*s); c.stroke()
    elif kind == 'robe':
        c.move_to(-30*s, -150*s); c.line_to(14*s, -40*s); col(c, INK+(0.8,)); c.set_line_width(5*s); c.stroke()
        c.rectangle(-62*s, -62*s, 124*s, 14*s); col(c, hexc('#a8507f')); c.fill()
        for k in range(5):  # dots pattern
            for j in range(4): c.arc((-45+k*22)*s, (-130+j*30)*s, 3.5*s, 0, 2*math.pi); col(c, (1, 1, 1, 0.55)); c.fill()
    elif kind == 'jacket':
        c.move_to(0, -150*s); c.line_to(0, 10*s); col(c, INK+(0.6,)); c.set_line_width(4*s); c.stroke()
        for by in (-115, -80, -45): c.arc(10*s, by*s, 6*s, 0, 2*math.pi); col(c, hexc(o.get('buttons', '#2b2420'))); c.fill()
        c.move_to(-22*s, -150*s); c.line_to(0, -122*s); c.line_to(22*s, -150*s); c.close_path(); col(c, (1, 1, 1, 0.9)); c.fill()
    elif kind == 'overall':
        rrect(c, -40*s, -110*s, 80*s, 120*s, 10*s); col(c, hexc('#2f4f7a')); c.fill_preserve(); col(c, INK+(1,)); c.set_line_width(4*s); c.stroke()
        for k in (-1, 1): c.move_to(k*32*s, -110*s); c.line_to(k*40*s, -152*s); c.set_line_width(10*s); col(c, hexc('#2f4f7a')); c.stroke()
        rrect(c, -18*s, -90*s, 36*s, 24*s, 4*s); col(c, hexc('#244063')); c.fill()
    elif kind == 'apron':
        rrect(c, -46*s, -120*s, 92*s, 135*s, 12*s); fill_stroke(c, hexc('#f4efe2'), 4*s)
        c.rectangle(-30*s, -70*s, 60*s, 26*s); col(c, INK+(0.25,)); c.set_line_width(3*s); c.stroke()
    elif kind == 'labcoat':
        c.move_to(-26*s, -150*s); c.line_to(0, -100*s); c.line_to(26*s, -150*s); c.close_path(); col(c, hexc('#7fb7d9')); c.fill()
        c.move_to(0, -100*s); c.line_to(0, 10*s); col(c, INK+(0.5,)); c.set_line_width(3.5*s); c.stroke()
        rrect(c, 16*s, -90*s, 30*s, 26*s, 4*s); col(c, INK+(0.5,)); c.set_line_width(3*s); c.stroke()
        rrect(c, -46*s, -88*s, 26*s, 10*s, 3*s); col(c, hexc('#3aa05a')); c.fill()
    elif kind == 'imperial':  # loros: jewelled gold band crossing the chest
        c.move_to(-62*s, -150*s); c.line_to(-30*s, -150*s); c.line_to(62*s, -40*s); c.line_to(62*s, -5*s); c.close_path(); col(c, hexc('#e8b83a')); c.fill()
        for k in range(5): c.arc((-38+k*22)*s, (-138+k*25)*s, 5*s, 0, 2*math.pi); col(c, hexc(['#c0392b', '#2e86de', '#27ae60', '#c0392b', '#2e86de'][k])); c.fill()
        c.arc(0, -150*s, 30*s, 0, math.pi); col(c, hexc('#e8b83a')); c.fill()
    elif kind == 'tunic':
        c.rectangle(-62*s, -58*s, 124*s, 12*s); col(c, hexc(o.get('belt', '#c9a050'))); c.fill()
        c.arc(0, -150*s, 24*s, 0, math.pi); col(c, hexc(o.get('trim', '#c9a050'))); c.fill()
        c.rectangle(-62*s, -150*s, 124*s, 8*s); col(c, hexc(o.get('trim', '#c9a050'))); c.fill()
    elif kind == 'habit':  # monk habit with rope belt and hood behind the neck
        c.move_to(-34*s, -150*s); c.curve_to(-30*s, -118*s, 30*s, -118*s, 34*s, -150*s); col(c, INK+(0.35,)); c.set_line_width(5*s); c.stroke()
        c.move_to(-62*s, -55*s); c.curve_to(-20*s, -48*s, 20*s, -48*s, 62*s, -55*s); col(c, hexc('#d8c8a0')); c.set_line_width(7*s); c.stroke()
        c.move_to(8*s, -50*s); c.line_to(14*s, 5*s); c.stroke()
    elif kind == 'nightshirt':
        c.move_to(-14*s, -150*s); c.line_to(0, -118*s); c.line_to(14*s, -150*s); col(c, INK+(0.5,)); c.set_line_width(4*s); c.stroke()
        for by in (-108, -84): c.arc(0, by*s, 4.5*s, 0, 2*math.pi); col(c, INK+(0.6,)); c.fill()
    if o.get('buttons') and kind not in ('jacket',):
        for by in (-118, -82, -46): c.arc(10*s, by*s, 6.5*s, 0, 2*math.pi); col(c, hexc(o['buttons'])); c.fill()
    if o.get('badge'):
        rrect(c, -40*s, -118*s, 70*s, 30*s, 5*s); fill_stroke(c, hexc('#fbf7ec'), 3.5*s)
        text(c, -5*s, -95*s, o['badge'], 24*s)
    c.restore()
    rrect(c, -62*s, -150*s, 124*s, 160*s, 40*s); col(c, INK+(1,)); c.set_line_width(7*s); c.stroke()

def hair(c, hx, hy, r, s, o):
    h = o.get('hair')
    if not h: return
    style, colr = h
    if style == 'short':
        c.arc(hx, hy, r*1.0, math.pi*1.02, math.pi*1.98); c.close_path(); col(c, hexc(colr)); c.fill()
    elif style == 'messy':
        c.move_to(hx-r*0.98, hy-r*0.1)
        for k in range(9):
            a = math.pi*(1.0+k/8)
            rr = r*(1.18 if k % 2 else 0.98)
            c.line_to(hx+math.cos(a)*rr, hy+math.sin(a)*rr*1.05)
        c.line_to(hx+r*0.98, hy-r*0.1); c.curve_to(hx+r*0.5, hy-r*0.55, hx-r*0.5, hy-r*0.55, hx-r*0.98, hy-r*0.1); c.close_path()
        fill_stroke(c, hexc(colr), 6*s)
    elif style == 'tonsure':  # monk ring of hair, bald top
        c.arc(hx, hy, r*1.0, math.pi*1.0, math.pi*1.25); c.arc_negative(hx, hy, r*0.78, math.pi*1.25, math.pi*1.0); c.close_path(); col(c, hexc(colr)); c.fill()
        c.arc(hx, hy, r*1.0, math.pi*1.75, math.pi*2.0); c.arc_negative(hx, hy, r*0.78, math.pi*2.0, math.pi*1.75); c.close_path(); col(c, hexc(colr)); c.fill()
    elif style == 'bun':
        c.arc(hx, hy-r*1.05, r*0.38, 0, 2*math.pi); fill_stroke(c, hexc(colr), 6*s)
        c.arc(hx, hy, r*1.0, math.pi*1.05, math.pi*1.95); c.close_path(); col(c, hexc(colr)); c.fill()
    c.arc(hx, hy, r, 0, 2*math.pi); col(c, INK+(1,)); c.set_line_width(9*s); c.stroke()

def hat(c, hx, hy, r, s, o, t=0):
    h = o.get('hat')
    if not h: return
    if h == 'beanie':
        c.save(); c.arc(hx, hy, r*1.02, math.pi*1.12, math.pi*1.88); c.close_path(); c.clip_preserve(); col(c, hexc('#f1ede2')); c.fill()
        col(c, hexc('#23252c'))
        for k in range(5): c.rectangle(hx-r*1.1, hy-r*1.05+k*r*0.16, r*2.2, r*0.08); c.fill()
        c.restore(); c.arc(hx, hy, r*1.02, math.pi*1.12, math.pi*1.88); c.close_path(); col(c, INK+(1,)); c.set_line_width(7*s); c.stroke()
        c.arc(hx+r*0.05, hy-r*0.98, r*0.13, 0, 2*math.pi); fill_stroke(c, hexc('#f1ede2'), 4*s)
    elif h in ('peaked', 'peaked_white'):
        top = '#20304f' if h == 'peaked' else '#f4f4f0'
        c.move_to(hx-r*0.98, hy-r*0.42); c.curve_to(hx-r*0.9, hy-r*1.25, hx+r*0.9, hy-r*1.25, hx+r*0.98, hy-r*0.42); c.close_path()
        fill_stroke(c, hexc(top), 7*s)
        c.rectangle(hx-r*0.98, hy-r*0.5, r*1.96, r*0.14); col(c, hexc('#141a26')); c.fill()
        c.move_to(hx-r*0.85, hy-r*0.38); c.curve_to(hx-r*0.2, hy-r*0.22, hx+r*0.5, hy-r*0.22, hx+r*1.1, hy-r*0.42)
        c.set_line_width(15*s); col(c, INK+(1,)); c.stroke()
        c.arc(hx, hy-r*0.78, r*0.13, 0, 2*math.pi); fill_stroke(c, hexc('#e8c35a'), 4*s)
    elif h == 'top':
        rrect(c, hx-r*0.62, hy-r*2.05, r*1.24, r*1.3, r*0.08); fill_stroke(c, hexc('#1c1c22'), 7*s)
        c.rectangle(hx-r*0.62, hy-r*0.98, r*1.24, r*0.2); col(c, hexc('#8a1f2a')); c.fill()
        c.save(); c.translate(hx, hy-r*0.76); c.scale(1, 0.22); c.arc(0, 0, r*1.05, 0, 2*math.pi); c.restore(); fill_stroke(c, hexc('#1c1c22'), 6*s)
    elif h == 'bowler':
        c.arc(hx, hy-r*0.72, r*0.72, math.pi, 2*math.pi); c.close_path(); fill_stroke(c, hexc('#2a2420'), 7*s)
        c.save(); c.translate(hx, hy-r*0.72); c.scale(1, 0.2); c.arc(0, 0, r*1.02, 0, 2*math.pi); c.restore(); fill_stroke(c, hexc('#2a2420'), 6*s)
        c.rectangle(hx-r*0.7, hy-r*0.98, r*1.4, r*0.14); col(c, hexc('#4a3a2a')); c.fill()
    elif h == 'flatcap':
        c.move_to(hx-r*0.96, hy-r*0.45); c.curve_to(hx-r*0.9, hy-r*1.2, hx+r*0.8, hy-r*1.25, hx+r*1.25, hy-r*0.55)
        c.line_to(hx+r*0.9, hy-r*0.42); c.close_path(); fill_stroke(c, hexc('#6b5a48'), 7*s)
        col(c, INK+(0.3,)); c.set_line_width(3*s)
        for k in range(4): c.move_to(hx-r*0.7+k*r*0.4, hy-r*1.0); c.line_to(hx-r*0.8+k*r*0.4, hy-r*0.5); c.stroke()
    elif h == 'hardhat':
        c.arc(hx, hy-r*0.5, r*0.9, math.pi, 2*math.pi); c.close_path(); fill_stroke(c, hexc('#ffd23f'), 7*s)
        rrect(c, hx-r*1.15, hy-r*0.6, r*2.3, r*0.2, r*0.08); fill_stroke(c, hexc('#ffd23f'), 6*s)
        c.move_to(hx, hy-r*1.38); c.line_to(hx, hy-r*0.62); col(c, INK+(0.5,)); c.set_line_width(4*s); c.stroke()
    elif h == 'cap_back':
        c.arc(hx, hy, r*1.02, math.pi*1.1, math.pi*1.9); c.close_path(); fill_stroke(c, hexc('#d33a35'), 7*s)
        c.move_to(hx-r*0.85, hy-r*0.6); c.curve_to(hx-r*1.3, hy-r*0.75, hx-r*1.45, hy-r*0.5, hx-r*1.35, hy-r*0.35)
        c.line_to(hx-r*0.9, hy-r*0.45); c.close_path(); fill_stroke(c, hexc('#a82a26'), 6*s)
    elif h == 'bucket':
        c.move_to(hx-r*0.7, hy-r*1.1); c.line_to(hx+r*0.7, hy-r*1.1); c.line_to(hx+r*1.05, hy-r*0.55); c.line_to(hx-r*1.05, hy-r*0.55); c.close_path()
        fill_stroke(c, hexc('#e8e2c8'), 6*s)
    elif h == 'crown':  # Byzantine stemma: gold band, jewels, cross, hanging pendants
        gold = hexc(o.get('crown_col', '#e8b83a'))
        rrect(c, hx-r*0.78, hy-r*1.28, r*1.56, r*0.52, r*0.1); fill_stroke(c, gold, 6*s)
        c.arc(hx, hy-r*1.28, r*0.78, math.pi, 2*math.pi); c.close_path(); fill_stroke(c, gold, 6*s)
        for k, dx in enumerate((-0.5, -0.17, 0.17, 0.5)):
            c.arc(hx+dx*r, hy-r*1.02, r*0.09, 0, 2*math.pi); fill_stroke(c, hexc(['#c0392b', '#2e86de', '#27ae60', '#c0392b'][k]), 3*s)
        c.move_to(hx, hy-r*2.2); c.line_to(hx, hy-r*1.95); col(c, INK+(1,)); c.set_line_width(5*s); c.stroke()
        rrect(c, hx-r*0.06, hy-r*2.25, r*0.12, r*0.32, r*0.03); fill_stroke(c, gold, 4*s)
        rrect(c, hx-r*0.16, hy-r*2.15, r*0.32, r*0.1, r*0.03); fill_stroke(c, gold, 4*s)
        for dx in (-0.82, 0.82):
            c.move_to(hx+dx*r, hy-r*0.8); c.line_to(hx+dx*r*1.02, hy-r*0.1); col(c, INK+(1,)); c.set_line_width(3*s); c.stroke()
            for k in range(3): c.arc(hx+dx*r*1.02, hy-r*0.6+k*r*0.22, r*0.06, 0, 2*math.pi); fill_stroke(c, hexc('#fbf3e0'), 2.5*s)
    elif h == 'tricorn':   # 18th-century three-cornered hat, optional gold trim
        hc = hexc(o.get('hat_col', '#1c1c22'))
        c.move_to(hx-r*1.18, hy-r*0.52); c.curve_to(hx-r*0.85, hy-r*0.9, hx-r*0.75, hy-r*1.5, hx, hy-r*1.38)
        c.curve_to(hx+r*0.75, hy-r*1.5, hx+r*0.85, hy-r*0.9, hx+r*1.18, hy-r*0.52)
        c.curve_to(hx+r*0.5, hy-r*0.82, hx-r*0.5, hy-r*0.82, hx-r*1.18, hy-r*0.52); c.close_path(); fill_stroke(c, hc, 7*s)
        if o.get('trim_hat'):
            c.move_to(hx-r*1.1, hy-r*0.56); c.curve_to(hx-r*0.5, hy-r*0.8, hx+r*0.5, hy-r*0.8, hx+r*1.1, hy-r*0.56); col(c, hexc(o['trim_hat'])); c.set_line_width(6*s); c.stroke()
    elif h == 'bicorne':   # naval officer's hat worn side-to-side
        c.save(); c.translate(hx, hy-r*0.78); c.scale(1, 0.48); c.arc(0, 0, r*1.25, math.pi, 2*math.pi); c.restore(); c.close_path()
        fill_stroke(c, hexc(o.get('hat_col', '#1c1c22')), 7*s)
        c.move_to(hx-r*1.2, hy-r*0.8); c.line_to(hx+r*1.2, hy-r*0.8); col(c, hexc('#e8c35a')); c.set_line_width(7*s); c.stroke()
        c.arc(hx, hy-r*1.05, r*0.12, 0, 2*math.pi); fill_stroke(c, hexc('#e8c35a'), 3*s)
    elif h == 'straw':
        c.save(); c.translate(hx, hy-r*0.62); c.scale(1, 0.24); c.arc(0, 0, r*1.45, 0, 2*math.pi); c.restore(); fill_stroke(c, hexc('#e8cf7a'), 6*s)
        c.arc(hx, hy-r*0.66, r*0.7, math.pi, 2*math.pi); c.close_path(); fill_stroke(c, hexc('#e8cf7a'), 6*s)
        c.rectangle(hx-r*0.7, hy-r*0.8, r*1.4, r*0.12); col(c, hexc('#b8282e')); c.fill()
    elif h == 'hood':      # diver hood + mask
        c.arc(hx, hy, r*1.06, math.pi*0.95, math.pi*2.05); c.close_path(); fill_stroke(c, hexc('#1a1c24'), 7*s)
    elif h == 'skullcap':
        c.arc(hx, hy, r*1.0, math.pi*1.2, math.pi*1.8); c.close_path(); fill_stroke(c, hexc(o.get('cap_col', '#2a2a2a')), 6*s)
    elif h == 'nightcap':
        c.move_to(hx-r*0.95, hy-r*0.5); c.curve_to(hx-r*0.7, hy-r*1.5, hx+r*0.6, hy-r*1.4, hx+r*1.5, hy-r*0.6)
        c.line_to(hx+r*0.95, hy-r*0.5); c.close_path(); fill_stroke(c, hexc('#f4f1e6'), 6*s)
        c.arc(hx+r*1.55, hy-r*0.5, r*0.18, 0, 2*math.pi); fill_stroke(c, hexc('#f4f1e6'), 4*s)
    elif h == 'turban':
        c.save(); c.translate(hx, hy-r*0.85); c.scale(1, 0.62); c.arc(0, 0, r*0.95, 0, 2*math.pi); c.restore(); fill_stroke(c, hexc(o.get('cap_col', '#f0ead8')), 6*s)
        c.move_to(hx-r*0.7, hy-r*1.1); c.curve_to(hx-r*0.2, hy-r*0.6, hx+r*0.3, hy-r*1.2, hx+r*0.8, hy-r*0.8); col(c, INK+(0.4,)); c.set_line_width(4*s); c.stroke()
    elif h == 'fez':
        c.move_to(hx-r*0.55, hy-r*0.82); c.line_to(hx-r*0.42, hy-r*1.55); c.line_to(hx+r*0.42, hy-r*1.55); c.line_to(hx+r*0.55, hy-r*0.82); c.close_path(); fill_stroke(c, hexc('#b8282e'), 6*s)
    elif h == 'rollers':
        for k, (dx, dy) in enumerate([(-0.62, -0.62), (-0.22, -0.92), (0.22, -0.92), (0.62, -0.62)]):
            rrect(c, hx+dx*r-r*0.2, hy+dy*r-r*0.14, r*0.4, r*0.28, r*0.1); fill_stroke(c, hexc(['#ff8fb8', '#7fd0ff', '#ffe07a', '#9fe08a'][k]), 4*s)

def fig(c, x, y, s, outfit, fc, t, hands=None, feet=None, hip=None, lean=0.0, walk=0.0, flush=0.0,
        blink_seed=0.0, bob=True, look=0.0, extra=None, elbows=None, hold=None, legs=True, arms_front=False):
    """x,y feet centre (px); outfit name or dict; hands/feet absolute px; hold(c, hands, s) draws a prop between arms and hands."""
    o = OUT[outfit] if isinstance(outfit, str) else outfit
    r = 95*s
    by = math.sin(t*5+blink_seed)*4*s if bob else 0
    if hip is None: hip = (x+lean*25*s, y-120*s+by)
    sh = (hip[0]+lean*55*s, hip[1]-115*s)
    hx, hy = hip[0]+lean*95*s, hip[1]-225*s
    blink = ((t+blink_seed) % 3.4) < 0.12
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    if legs:
        col(c, INK+(1,)); c.set_line_width(13*s)
        if feet is None:
            feet = []
            for k in (-1, 1):
                ph = math.sin(walk*math.pi*2 + (0 if k < 0 else math.pi)) if walk else 0
                feet.append((x+k*30*s+ph*45*s, y-(max(0, -ph)*20*s)))
        for k, (fx, fy) in zip((-1, 1), feet):
            kx, ky = (hip[0]+k*22*s+fx)/2 + 12*s, (hip[1]+fy)/2
            c.move_to(hip[0]+k*22*s, hip[1]); c.curve_to(kx, ky, kx, ky, fx, fy); c.stroke()
            c.move_to(fx-12*s, fy); c.line_to(fx+24*s, fy); c.set_line_width(16*s); c.stroke(); c.set_line_width(13*s)
    if o.get('long') and legs:
        fy = max(f[1] for f in feet) if feet else y
        c.move_to(hip[0]-56*s, hip[1]-10*s); c.line_to(hip[0]+56*s, hip[1]-10*s)
        c.line_to(max(hip[0]+70*s, max(f[0] for f in feet)+20*s), fy-14*s); c.line_to(min(hip[0]-70*s, min(f[0] for f in feet)-20*s), fy-14*s); c.close_path()
        fill_stroke(c, hexc(o['long'] if isinstance(o['long'], str) else o.get('body', '#6f7480')), 7*s)
    c.save(); c.translate(*hip); c.rotate(lean*0.35); torso(c, s, o, t); c.restore()
    if hands is None:
        sw = math.sin(walk*math.pi*2)*40*s if walk else 0
        hands = [(sh[0]-78*s-sw*0.3, sh[1]+118*s), (sh[0]+78*s+sw*0.3, sh[1]+118*s)]
    def draw_arms():
        col(c, INK+(1,)); c.set_line_width(12*s)
        for k, (px, py) in enumerate(hands):
            sx = sh[0] + (-42 if k == 0 else 42)*s
            mx = (sx+px)/2 + (-25 if k == 0 else 25)*s; my = (sh[1]+py)/2 + 25*s
            if elbows: mx, my = elbows[k]
            c.move_to(sx, sh[1]); c.curve_to(mx, my, mx, my, px, py); c.stroke()
        if hold: hold(c, hands, s)
        for px, py in hands:
            c.arc(px, py, 24*s, 0, 2*math.pi); fill_stroke(c, hexc(o.get('skin', '#ffffff')), 6*s)
    if not arms_front: draw_arms()
    headc = (1, 1-0.5*flush, 1-0.55*flush, 1) if flush else hexc(o.get('skin', '#fbf9f3'))
    if o.get('hair') and o['hair'][0] == 'bun': hair(c, hx, hy, r, s, o)
    c.arc(hx, hy, r, 0, 2*math.pi); fill_stroke(c, headc, 9*s)
    if o.get('hair') and o['hair'][0] != 'bun': hair(c, hx, hy, r, s, o)
    elif o.get('hair'):
        c.arc(hx, hy, r*1.0, math.pi*1.05, math.pi*1.95); c.close_path(); col(c, hexc(o['hair'][1])); c.fill()
        c.arc(hx, hy, r, 0, 2*math.pi); col(c, INK+(1,)); c.set_line_width(9*s); c.stroke()
    if o.get('stubble'):
        col(c, INK+(0.35,))
        for (dx, dy) in [(-0.3, 0.55), (-0.15, 0.68), (0.0, 0.72), (0.15, 0.68), (0.3, 0.55), (-0.45, 0.4), (0.45, 0.4)]:
            c.arc(hx+dx*r, hy+dy*r, r*0.028, 0, 2*math.pi); c.fill()
    if o.get('beard'):
        c.move_to(hx-r*0.62, hy+r*0.3); c.curve_to(hx-r*0.5, hy+r*1.1, hx+r*0.5, hy+r*1.1, hx+r*0.62, hy+r*0.3)
        c.curve_to(hx+r*0.3, hy+r*0.62, hx-r*0.3, hy+r*0.62, hx-r*0.62, hy+r*0.3); c.close_path(); fill_stroke(c, hexc(o['beard']), 5*s)
    if o.get('cheeks'):
        for dx in (-0.55, 0.55): c.arc(hx+dx*r, hy+r*0.3, r*0.13, 0, 2*math.pi); col(c, hexc('#ff8f8f', 0.45)); c.fill()
    hat(c, hx, hy, r, s, o, t)
    face(c, hx, hy, r, fc, blink, look, o.get('lashes', False))
    if o.get('glasses'):
        col(c, INK+(1,)); c.set_line_width(5*s)
        for dx in (-0.34, 0.34): c.arc(hx+dx*r, hy-r*0.02, r*0.22, 0, 2*math.pi); c.stroke()
        c.move_to(hx-r*0.12, hy-r*0.02); c.line_to(hx+r*0.12, hy-r*0.02); c.stroke()
    if o.get('mask'):
        rrect(c, hx-r*0.62, hy-r*0.34, r*1.24, r*0.58, r*0.22); col(c, hexc('#9fd8ff', 0.55)); c.fill_preserve(); col(c, INK+(1,)); c.set_line_width(7*s); c.stroke()
    if o.get('shades'):
        c.move_to(hx-r*0.62, hy-r*0.14); c.line_to(hx+r*0.62, hy-r*0.14); c.line_to(hx+r*0.5, hy+r*0.14); c.line_to(hx+r*0.1, hy+r*0.14)
        c.line_to(hx, hy); c.line_to(hx-r*0.1, hy+r*0.14); c.line_to(hx-r*0.5, hy+r*0.14); c.close_path(); col(c, INK+(1,)); c.fill()
    for key, thin in (('mustache', False), ('mustache_thin', True)):
        if o.get(key):
            c.save(); c.translate(hx, hy+r*0.27)
            for k in (-1, 1):
                if thin:
                    c.move_to(0, 0); c.curve_to(k*r*0.2, -r*0.08, k*r*0.35, -r*0.02, k*r*0.45, -r*0.12)
                    c.curve_to(k*r*0.35, r*0.04, k*r*0.15, r*0.04, 0, r*0.03); c.close_path()
                else:
                    c.move_to(0, 0); c.curve_to(k*r*0.18, -r*0.12, k*r*0.38, -r*0.04, k*r*0.42, r*0.12)
                    c.curve_to(k*r*0.3, r*0.06, k*r*0.15, r*0.1, 0, r*0.06); c.close_path()
            col(c, hexc(o[key])); c.fill_preserve(); col(c, INK+(1,)); c.set_line_width(3*s); c.stroke(); c.restore()
    if extra:
        for e in extra:
            if e == 'vein': vein(c, hx, hy, r)
            if e == 'sweat': sweat(c, hx, hy, r)
    if arms_front: draw_arms()
    return (hx, hy)

# ---------------- effects / overlays ----------------
def stamp(c, x, y, k, txt, s=1.0, color='#d33a35', rot=-0.14, w=400):
    if k <= 0: return
    a = min(1, k*5); sc = (2.0-1.0*ease(k*4))*s
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(sc, sc)
    rrect(c, -w/2, -92, w, 184, 26); col(c, hexc(color, 0.94*a)); c.fill_preserve(); col(c, (1, 1, 1, a)); c.set_line_width(13); c.stroke()
    c.select_font_face('Montserrat', 0, 1); c.set_font_size(124 if len(txt) < 7 else int(124*7/len(txt)))
    e = c.text_extents(txt); c.move_to(-e[2]/2-e[0], -(e[1]+e[3]/2)); c.text_path(txt); col(c, (1, 1, 1, a)); c.fill()
    c.restore()
def sparkle(c, x, y, k, s=1.0):
    if k <= 0 or k >= 1: return
    a = math.sin(k*math.pi); col(c, (1, 0.95, 0.55, a)); c.set_line_width(9*s); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for i in range(4):
        ang = i*math.pi/2
        c.move_to(x+math.cos(ang)*14*s*k, y+math.sin(ang)*14*s*k); c.line_to(x+math.cos(ang)*58*s*k, y+math.sin(ang)*58*s*k); c.stroke()
def shout_lines(c, x, y, k, s=1.0, side=1, color=(1, 1, 1, 0.92)):
    col(c, color); c.set_line_width(9*s); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for i, ang in enumerate((-0.5, 0, 0.5)):
        L = 40*s + 18*s*math.sin(k*20+i)
        c.move_to(x+side*math.cos(ang)*60*s, y+math.sin(ang)*60*s); c.line_to(x+side*math.cos(ang)*(60*s+L), y+math.sin(ang)*(60*s+L)); c.stroke()
def bubble(c, x, y, txt, k, s=1.0, tail=(-1, 1), size=64, color='#ffffff'):
    """speech bubble centred at x,y; pops in with k in [0,1]"""
    if k <= 0: return
    sc = s*(0.5+0.5*ease(k*3))*(1+0.06*math.sin(min(k*3, 1)*math.pi))
    c.save(); c.translate(x, y); c.scale(sc, sc)
    c.select_font_face('Montserrat', 0, 1); c.set_font_size(size); e = c.text_extents(txt)
    w, h = e[2]+70, size*1.45+20
    rrect(c, -w/2, -h/2, w, h, h*0.42)
    c.move_to(tail[0]*w*0.18, h/2-6); c.line_to(tail[0]*w*0.34, h/2+46*tail[1]); c.line_to(tail[0]*w*0.04, h/2-6)
    col(c, hexc(color)); c.fill_preserve(); col(c, INK+(1,)); c.set_line_width(8); c.stroke()
    rrect(c, -w/2+6, -h/2+6, w-12, h-12, h*0.38); col(c, hexc(color)); c.fill()
    c.move_to(-e[2]/2-e[0], -(e[1]+e[3]/2)); col(c, INK+(1,)); c.show_text(txt)
    c.restore()
def qmark(c, x, y, k, s=1.0):
    if k <= 0: return
    sc = s*(0.6+0.4*ease(k*3)); c.save(); c.translate(x, y); c.scale(sc, sc); c.rotate(0.12*math.sin(k*8))
    c.select_font_face('Montserrat', 0, 1); c.set_font_size(190)
    c.move_to(-55, 60); c.text_path('?'); col(c, hexc('#ffd23f')); c.fill_preserve(); col(c, INK+(1,)); c.set_line_width(10); c.stroke()
    c.restore()
def music_notes(c, x, y, t, s=1.0):
    for i in range(3):
        ph = (t*0.8+i/3) % 1
        px, py = x+math.sin(ph*6+i)*30*s+i*40*s, y-ph*160*s
        a = math.sin(ph*math.pi)
        col(c, INK+(a,)); c.arc(px, py, 12*s, 0, 2*math.pi); c.fill()
        c.set_line_width(5*s); c.move_to(px+11*s, py); c.line_to(px+11*s, py-45*s); c.line_to(px+30*s, py-35*s); c.stroke()
def zzz(c, x, y, t, s=1.0):
    for i in range(3):
        ph = (t*0.6+i/3) % 1; a = math.sin(ph*math.pi)
        c.select_font_face('Montserrat', 0, 1); c.set_font_size((30+20*ph)*s); col(c, (1, 1, 1, a))
        c.move_to(x+ph*60*s, y-ph*140*s); c.text_path('z'); c.fill_preserve(); col(c, INK+(a,)); c.set_line_width(3*s); c.stroke()
def cross_icon(c, x, y, k, kind, s=1.0):
    """circle with an icon and a red slash; kind: drill, hammer, mower"""
    if k <= 0: return
    sc = s*(0.3+0.7*ease(k*3)); c.save(); c.translate(x, y); c.scale(sc, sc)
    c.arc(0, 0, 110, 0, 2*math.pi); col(c, (1, 1, 1, 1)); c.fill_preserve(); col(c, INK+(1,)); c.set_line_width(10); c.stroke()
    col(c, INK+(1,)); c.set_line_width(9); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    if kind == 'drill':
        rrect(c, -60, -40, 80, 44, 14); fill_stroke(c, hexc('#3a7bd5'), 7)
        rrect(c, -40, 0, 30, 55, 8); fill_stroke(c, hexc('#3a7bd5'), 7)
        c.move_to(20, -18); c.line_to(70, -18); c.set_line_width(10); col(c, hexc('#9aa0a8')); c.stroke()
    elif kind == 'hammer':
        c.save(); c.rotate(-0.6)
        rrect(c, -10, -20, 20, 100, 6); fill_stroke(c, hexc('#b07a45'), 6)
        rrect(c, -45, -50, 90, 34, 8); fill_stroke(c, hexc('#6f7480'), 6); c.restore()
    elif kind == 'mower':
        rrect(c, -60, 0, 100, 40, 12); fill_stroke(c, hexc('#d33a35'), 7)
        c.arc(-40, 45, 14, 0, 2*math.pi); fill_stroke(c, hexc('#222222'), 5); c.arc(25, 45, 14, 0, 2*math.pi); fill_stroke(c, hexc('#222222'), 5)
        c.move_to(30, 0); c.line_to(70, -70); c.set_line_width(9); col(c, INK+(1,)); c.stroke()
    elif kind == 'gum':
        rrect(c, -55, -30, 110, 60, 10); fill_stroke(c, hexc('#ff7fb0'), 7)
        text(c, 0, 12, 'GUM', 34, '#ffffff')
    c.set_line_width(16); col(c, hexc('#d33a35')); c.move_to(-78, -78); c.line_to(78, 78); c.stroke()
    c.arc(0, 0, 110, 0, 2*math.pi); c.set_line_width(16); c.stroke()
    c.restore()

def newspaper(c, x, y, k, head, sub, date, s=1.0):
    """spinning newspaper reveal, k 0..1 (spin in during first 0.5)"""
    if k <= 0: return
    u = ease(min(1, k*2)); sc = s*(0.1+0.9*u); rot = (1-u)*math.pi*4
    c.save(); c.translate(x, y); c.rotate(rot+(-0.05)); c.scale(sc, sc)
    rrect(c, -380, -270, 760, 540, 8); col(c, hexc('#f2ecd9')); c.fill_preserve(); col(c, INK+(1,)); c.set_line_width(8); c.stroke()
    c.move_to(-350, -180); c.line_to(350, -180); c.set_line_width(4); c.stroke()
    text(c, 0, -200, 'THE DAILY TIMES', 44, '#1a1a1a', font='DejaVu Serif')
    text(c, 0, -150+12, date, 26, '#333333', font='DejaVu Serif', bold=False)
    c.move_to(-350, -128); c.line_to(350, -128); c.set_line_width(3); c.stroke()
    fs = 86 if len(head) < 14 else int(86*14/len(head))
    text(c, 0, -40, head, fs, '#111111')
    text(c, 0, 30, sub, 34, '#333333', font='DejaVu Serif')
    for i in range(5):
        col(c, INK+(0.25,)); c.rectangle(-340, 70+i*30, 330, 12); c.fill(); c.rectangle(20, 70+i*30, 320, 12); c.fill()
    c.restore()

def panel(c, x, y, w, h, k, drawfn, s=1.0, rot=0.0):
    """comic inset panel that pops in; drawfn(c, w, h) draws in panel-local coords (0..w, 0..h)"""
    if k <= 0: return
    sc = s*(0.4+0.6*ease(k*3)); c.save(); c.translate(x, y); c.rotate(rot); c.scale(sc, sc); c.translate(-w/2, -h/2)
    rrect(c, -8, -8, w+16, h+16, 22); col(c, (1, 1, 1, 1)); c.fill_preserve(); col(c, INK+(1,)); c.set_line_width(8); c.stroke()
    c.save(); rrect(c, 0, 0, w, h, 16); c.clip(); drawfn(c, w, h); c.restore()
    c.restore()

def dog(c, x, y, s, t, walk=0.0, fc='calm', flip=False, bark=0.0):
    """small cartoon dachshund; x,y = ground centre"""
    c.save()
    if flip: c.translate(x, 0); c.scale(-1, 1); c.translate(-x, 0)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    col(c, INK+(1,)); c.set_line_width(10*s)
    for k, dx in enumerate((-70, -40, 40, 70)):
        ph = math.sin(walk*math.pi*2+(k % 2)*math.pi)*12*s if walk else 0
        c.move_to(x+dx*s, y-40*s); c.line_to(x+dx*s+ph, y); c.stroke()
    rrect(c, x-100*s, y-85*s, 200*s, 60*s, 30*s); fill_stroke(c, hexc('#a0603a'), 7*s)
    c.move_to(x-95*s, y-70*s); c.curve_to(x-130*s, y-90*s, x-140*s, y-120*s, x-135*s, y-130*s); col(c, INK+(1,)); c.set_line_width(9*s); c.stroke()
    hx, hy = x+105*s, y-105*s
    c.save(); c.translate(hx, hy); c.scale(1.15, 1); c.arc(0, 0, 45*s, 0, 2*math.pi); c.restore(); fill_stroke(c, hexc('#a0603a'), 7*s)
    c.save(); c.translate(hx-30*s, hy+5*s); c.rotate(0.3); c.scale(0.5, 1); c.arc(0, 0, 30*s, 0, 2*math.pi); c.restore(); fill_stroke(c, hexc('#6b3a22'), 5*s)
    c.arc(hx+50*s, hy+8*s, 10*s, 0, 2*math.pi); col(c, INK+(1,)); c.fill()
    if fc == 'shock':
        c.arc(hx+10*s, hy-10*s, 12*s, 0, 2*math.pi); col(c, (1, 1, 1, 1)); c.fill_preserve(); col(c, INK+(1,)); c.set_line_width(4*s); c.stroke()
        c.arc(hx+10*s, hy-10*s, 5*s, 0, 2*math.pi); c.fill()
    else:
        c.arc(hx+12*s, hy-10*s, 6*s, 0, 2*math.pi); col(c, INK+(1,)); c.fill()
    if bark > 0:
        c.arc(hx+38*s, hy+28*s, 10*s, 0, math.pi); col(c, INK+(1,)); c.fill()
    c.restore()
