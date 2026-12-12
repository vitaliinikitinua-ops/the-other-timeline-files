# 2D characters for the night-prison Short: prisoner (stripes, beanie, 4711) and guard (cap, moustache),
# plus the guard's bike, stamps and small effects. Cairo, drawn in screen pixels; s = 1 -> 440 px tall.
import math, cairocffi as cairo

INK = (0.08, 0.08, 0.1)
def hexc(h, a=1.0):
    h = h.lstrip('#'); return tuple(int(h[i:i+2], 16)/255 for i in (0, 2, 4)) + (a,)
def col(c, rgba): c.set_source_rgba(*rgba)
def ease(x):
    x = min(1, max(0, x)); return x*x*(3-2*x)
def rrect(c, x, y, w, h, r):
    c.new_sub_path(); c.arc(x+w-r, y+r, r, -math.pi/2, 0); c.arc(x+w-r, y+h-r, r, 0, math.pi/2)
    c.arc(x+r, y+h-r, r, math.pi/2, math.pi); c.arc(x+r, y+r, r, math.pi, 1.5*math.pi); c.close_path()
def fill_stroke(c, fill, lw=7):
    col(c, fill); c.fill_preserve(); col(c, INK+(1,)); c.set_line_width(lw); c.stroke()

def face(c, x, y, r, kind, blink=False, look=0.0):
    col(c, INK+(1,)); e = r*0.34; ey = y - r*0.02; lw = max(4, r*0.075)
    c.set_line_width(lw); c.set_line_cap(cairo.LINE_CAP_ROUND)
    lx = look*r*0.1
    def dots(rad=0.09, dy=0):
        for dx in (-e, e):
            if blink: c.move_to(x+dx-r*0.1+lx, ey+dy); c.line_to(x+dx+r*0.1+lx, ey+dy); c.stroke()
            else: c.arc(x+dx+lx, ey+dy, r*rad, 0, 2*math.pi); c.fill()
    if kind == 'determined':
        dots(0.095)
        c.move_to(x-e-r*0.2, ey-r*0.32); c.line_to(x-e+r*0.16, ey-r*0.18); c.stroke()
        c.move_to(x+e+r*0.2, ey-r*0.32); c.line_to(x+e-r*0.16, ey-r*0.18); c.stroke()
        c.move_to(x-r*0.2, y+r*0.45); c.line_to(x+r*0.2, y+r*0.42); c.stroke()
    elif kind == 'smug':
        for dx in (-e, e):  # half-closed eyes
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
    elif kind == 'grin':  # wide toothy grin
        dots(0.09)
        c.move_to(x-e-r*0.16, ey-r*0.28); c.line_to(x-e+r*0.14, ey-r*0.32); c.stroke()
        c.move_to(x+e-r*0.14, ey-r*0.32); c.line_to(x+e+r*0.16, ey-r*0.28); c.stroke()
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
        dots(0.085, r*0.04)
        c.set_line_width(lw*1.3)
        c.move_to(x-e-r*0.22, ey-r*0.34); c.line_to(x-e+r*0.18, ey-r*0.12); c.stroke()
        c.move_to(x+e+r*0.22, ey-r*0.34); c.line_to(x+e-r*0.18, ey-r*0.12); c.stroke()
        c.set_line_width(lw)
    elif kind == 'yell':
        dots(0.085, r*0.04)
        c.set_line_width(lw*1.3)
        c.move_to(x-e-r*0.22, ey-r*0.34); c.line_to(x-e+r*0.18, ey-r*0.12); c.stroke()
        c.move_to(x+e+r*0.22, ey-r*0.34); c.line_to(x+e-r*0.18, ey-r*0.12); c.stroke()
        c.set_line_width(lw)
        c.save(); c.translate(x, y+r*0.5); c.scale(1.25, 1.0); c.arc(0, 0, r*0.2, 0, 2*math.pi); c.restore()
        col(c, hexc('#5a1218')); c.fill_preserve(); col(c, INK+(1,)); c.stroke()
        c.save(); c.translate(x, y+r*0.6); c.scale(1.4, 0.6); c.arc(0, 0, r*0.1, 0, 2*math.pi); c.restore(); col(c, hexc('#e2575a')); c.fill(); col(c, INK+(1,))
    else:  # calm
        dots(0.085)
        c.move_to(x-r*0.18, y+r*0.38); c.curve_to(x-r*0.06, y+r*0.48, x+r*0.06, y+r*0.48, x+r*0.18, y+r*0.38); c.stroke()

def vein(c, x, y, r, k=1.0):
    vx, vy = x+r*0.66, y-r*0.12; col(c, hexc('#c0262d')); c.set_line_width(max(3, r*0.07))
    for a in range(4):
        ang = a*math.pi/2+math.pi/4
        c.move_to(vx+math.cos(ang)*r*0.05*k, vy+math.sin(ang)*r*0.05*k)
        c.line_to(vx+math.cos(ang)*r*0.18*k, vy+math.sin(ang)*r*0.18*k); c.stroke()

def sweat(c, x, y, r):
    sx, sy = x-r*0.7, y-r*0.35
    c.move_to(sx, sy-r*0.2); c.curve_to(sx+r*0.14, sy, sx+r*0.12, sy+r*0.14, sx, sy+r*0.14)
    c.curve_to(sx-r*0.12, sy+r*0.14, sx-r*0.14, sy, sx, sy-r*0.2); c.close_path()
    col(c, hexc('#9fd8ff')); c.fill_preserve(); col(c, INK+(1,)); c.set_line_width(max(3, r*0.05)); c.stroke()

def torso(c, s, outfit, t):
    """drawn in hip-local coords (hip at 0,0), body up to -150*s"""
    rrect(c, -62*s, -150*s, 124*s, 160*s, 40*s)
    if outfit == 'prisoner':
        c.save(); col(c, hexc('#f1ede2')); c.fill_preserve(); c.clip()
        col(c, hexc('#23252c'))
        for k in range(7): c.rectangle(-80*s, (-150+k*24)*s, 160*s, 12*s); c.fill()
        c.restore(); rrect(c, -62*s, -150*s, 124*s, 160*s, 40*s); col(c, INK+(1,)); c.set_line_width(7*s); c.stroke()
        rrect(c, -40*s, -118*s, 70*s, 30*s, 5*s); fill_stroke(c, hexc('#fbf7ec'), 3.5*s)
        c.select_font_face('Montserrat', 0, 1); c.set_font_size(24*s); col(c, INK+(1,))
        e = c.text_extents('4711'); c.move_to(-5*s-e[2]/2-e[0], -95*s); c.show_text('4711')
    else:
        fill_stroke(c, hexc('#20304f'), 7*s)
        c.move_to(0, -150*s); c.line_to(0, 8*s); col(c, INK+(0.5,)); c.set_line_width(3*s); c.stroke()
        for by in (-118, -82, -46): c.arc(10*s, by*s, 6.5*s, 0, 2*math.pi); col(c, hexc('#e8c35a')); c.fill()
        c.rectangle(-62*s, -12*s, 124*s, 16*s); col(c, hexc('#141a26')); c.fill()
        rrect(c, -48*s, -132*s, 30*s, 14*s, 3*s); col(c, hexc('#c9a54a')); c.fill()  # badge
        # shoulder straps
        for k in (-1, 1): rrect(c, k*40*s-14*s, -150*s, 28*s, 12*s, 4*s); col(c, hexc('#3a4c74')); c.fill()

def hat(c, hx, hy, r, s, outfit):
    if outfit == 'prisoner':  # striped beanie
        c.save(); c.arc(hx, hy, r*1.02, math.pi*1.12, math.pi*1.88); c.close_path(); c.clip_preserve()
        col(c, hexc('#f1ede2')); c.fill()
        col(c, hexc('#23252c'))
        for k in range(5): c.rectangle(hx-r*1.1, hy-r*1.05+k*r*0.16, r*2.2, r*0.08); c.fill()
        c.restore()
        c.arc(hx, hy, r*1.02, math.pi*1.12, math.pi*1.88); c.close_path(); col(c, INK+(1,)); c.set_line_width(7*s); c.stroke()
        c.arc(hx+r*0.05, hy-r*0.98, r*0.13, 0, 2*math.pi); fill_stroke(c, hexc('#f1ede2'), 4*s)
    else:  # peaked cap
        c.move_to(hx-r*0.98, hy-r*0.42); c.curve_to(hx-r*0.9, hy-r*1.25, hx+r*0.9, hy-r*1.25, hx+r*0.98, hy-r*0.42); c.close_path()
        fill_stroke(c, hexc('#20304f'), 7*s)
        c.rectangle(hx-r*0.98, hy-r*0.5, r*1.96, r*0.14); col(c, hexc('#141a26')); c.fill()
        c.move_to(hx-r*0.85, hy-r*0.38); c.curve_to(hx-r*0.2, hy-r*0.22, hx+r*0.5, hy-r*0.22, hx+r*1.1, hy-r*0.42)
        c.set_line_width(15*s); col(c, INK+(1,)); c.stroke()
        c.arc(hx, hy-r*0.78, r*0.13, 0, 2*math.pi); fill_stroke(c, hexc('#e8c35a'), 4*s)

def fig(c, x, y, s, outfit, fc, t, hands=None, feet=None, hip=None, lean=0.0, walk=0.0, flush=0.0,
        blink_seed=0.0, bob=True, look=0.0, extra=None, flip=False, elbows=None):
    """x,y feet centre in px; s scale (head radius 95*s). hands/feet absolute px points."""
    c.save()
    if flip: c.translate(x, 0); c.scale(-1, 1); c.translate(-x, 0)
    r = 95*s
    by = math.sin(t*5+blink_seed)*4*s if bob else 0
    if hip is None: hip = (x+lean*25*s, y-120*s+by)
    sh = (hip[0]+lean*55*s, hip[1]-115*s)
    hx, hy = hip[0]+lean*95*s, hip[1]-225*s
    blink = ((t+blink_seed) % 3.4) < 0.12
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    # legs (prisoner trousers striped -> plain dark legs keep the stick style)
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
    c.save(); c.translate(*hip); c.rotate(lean*0.35); torso(c, s, outfit, t); c.restore()
    if hands is None:
        sw = math.sin(walk*math.pi*2)*40*s if walk else 0
        hands = [(sh[0]-78*s-sw*0.3, sh[1]+118*s), (sh[0]+78*s+sw*0.3, sh[1]+118*s)]
    col(c, INK+(1,)); c.set_line_width(12*s)
    for k, (px, py) in enumerate(hands):
        sx = sh[0] + (-42 if k == 0 else 42)*s
        mx = (sx+px)/2 + (-25 if k == 0 else 25)*s; my = (sh[1]+py)/2 + 25*s
        if elbows: mx, my = elbows[k]
        c.move_to(sx, sh[1]); c.curve_to(mx, my, mx, my, px, py); c.stroke()
    for px, py in hands:
        c.arc(px, py, 24*s, 0, 2*math.pi); fill_stroke(c, hexc('#ffffff'), 6*s)
    headc = (1, 1-0.5*flush, 1-0.55*flush, 1) if flush else hexc('#fbf9f3')
    c.arc(hx, hy, r, 0, 2*math.pi); fill_stroke(c, headc, 9*s)
    if outfit == 'prisoner':  # stubble
        col(c, INK+(0.35,))
        for (dx, dy) in [(-0.3, 0.55), (-0.15, 0.68), (0.0, 0.72), (0.15, 0.68), (0.3, 0.55), (-0.45, 0.4), (0.45, 0.4), (-0.22, 0.8), (0.22, 0.8)]:
            c.arc(hx+dx*r, hy+dy*r, r*0.028, 0, 2*math.pi); c.fill()
    hat(c, hx, hy, r, s, outfit)
    face(c, hx, hy, r, fc, blink, look)
    if outfit == 'guard':  # moustache
        c.save(); c.translate(hx, hy+r*0.27)
        for k in (-1, 1):
            c.move_to(0, 0); c.curve_to(k*r*0.18, -r*0.12, k*r*0.38, -r*0.04, k*r*0.42, r*0.12)
            c.curve_to(k*r*0.3, r*0.06, k*r*0.15, r*0.1, 0, r*0.06); c.close_path()
        col(c, hexc('#4a3426')); c.fill_preserve(); col(c, INK+(1,)); c.set_line_width(3*s); c.stroke(); c.restore()
    if extra:
        for e in extra:
            if e == 'vein': vein(c, hx, hy, r)
            if e == 'sweat': sweat(c, hx, hy, r)
    c.restore()
    if flip: return (2*x-hx, hy)
    return (hx, hy)

def bike(c, x, y, s, t, spin=0.0, flip=False, rider=None):
    """bike facing right (flip -> left), x,y = ground point under the seat. returns pedal points + seat/handle."""
    c.save()
    if flip: c.translate(x, 0); c.scale(-1, 1); c.translate(-x, 0)
    R = 72*s; bw = (x-105*s, y-R); fw = (x+125*s, y-R)
    bb = (x+5*s, y-R-8*s); seat = (x-25*s, y-232*s); head = (x+95*s, y-222*s); bar = (x+78*s, y-262*s)
    frame = hexc('#2f5a44')
    # wheels
    for wc in (bw, fw):
        c.arc(*wc, R, 0, 2*math.pi); col(c, INK+(1,)); c.set_line_width(12*s); c.stroke()
        c.arc(*wc, R*0.86, 0, 2*math.pi); col(c, hexc('#9aa0a8')); c.set_line_width(3*s); c.stroke()
        for k in range(8):
            a = spin + k*math.pi/4
            c.move_to(*wc); c.line_to(wc[0]+math.cos(a)*R*0.86, wc[1]+math.sin(a)*R*0.86); col(c, hexc('#c7ccd3', 0.9)); c.set_line_width(2.2*s); c.stroke()
        c.arc(*wc, 9*s, 0, 2*math.pi); col(c, INK+(1,)); c.fill()
    # mudguards
    for wc in (bw, fw):
        c.arc(*wc, R*1.12, math.pi*1.05, math.pi*1.95); col(c, frame); c.set_line_width(9*s); c.stroke()
    # frame (step-through city bike)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    for p, q in [(bw, bb), (bw, (seat[0]+6*s, seat[1]+30*s)), ((seat[0]+6*s, seat[1]+30*s), bb), (bb, (head[0]-6*s, head[1]+60*s)), ((head[0], head[1]+70*s), fw), (head, (head[0]+5*s, head[1]+75*s)), (head, bar)]:
        c.move_to(*p); c.line_to(*q); col(c, INK+(1,)); c.set_line_width(17*s); c.stroke()
        c.move_to(*p); c.line_to(*q); col(c, frame); c.set_line_width(10*s); c.stroke()
    c.move_to(bar[0]-24*s, bar[1]+6*s); c.line_to(bar[0]+30*s, bar[1]-4*s); col(c, INK+(1,)); c.set_line_width(12*s); c.stroke()
    # saddle
    c.move_to(seat[0]-38*s, seat[1]); c.curve_to(seat[0]-20*s, seat[1]-18*s, seat[0]+30*s, seat[1]-14*s, seat[0]+34*s, seat[1]+2*s); c.close_path()
    fill_stroke(c, hexc('#4a2e1f'), 5*s)
    # basket + plate
    bx0 = head[0]+18*s; rrect(c, bx0, head[1]+8*s, 82*s, 56*s, 6*s); fill_stroke(c, hexc('#8a6a3c'), 5*s)
    col(c, INK+(0.45,)); c.set_line_width(2.5*s)
    for k in range(1, 5): c.move_to(bx0+k*16*s, head[1]+10*s); c.line_to(bx0+k*16*s, head[1]+62*s); c.stroke()
    c.restore()
    # plate text drawn unflipped so it stays readable
    px = (2*x-(head[0]+59*s)) if flip else head[0]+59*s
    rrect(c, px-34*s, head[1]+22*s, 68*s, 30*s, 4*s); fill_stroke(c, hexc('#f4f1e6'), 3.5*s)
    c.select_font_face('Montserrat', 0, 1); c.set_font_size(24*s); col(c, hexc('#1b2d5f'))
    e = c.text_extents('JVA'); c.move_to(px-e[2]/2-e[0], head[1]+46*s); c.show_text('JVA')
    # crank + pedals
    pr = 30*s; peds = []
    for k in (0, 1):
        a = spin*1.6 + k*math.pi
        p = (bb[0]+math.cos(a)*pr, bb[1]+math.sin(a)*pr); peds.append(p)
    for p in peds:
        c.move_to(*((2*x-bb[0], bb[1]) if flip else bb)); q = (2*x-p[0], p[1]) if flip else p
        c.line_to(*q); col(c, INK+(1,)); c.set_line_width(7*s); c.stroke()
    mir = (lambda p: (2*x-p[0], p[1])) if flip else (lambda p: p)
    return dict(pedals=[mir(p) for p in peds], seat=mir(seat), bar=mir(bar), head=mir(head))

def stamp(c, x, y, k, text, s=1.0):
    if k <= 0: return
    a = min(1, k*5)
    sc = (2.0-1.0*ease(k*4))*s; c.save(); c.translate(x, y); c.rotate(-0.14); c.scale(sc, sc)
    rrect(c, -200, -92, 400, 184, 26); col(c, hexc('#d33a35', 0.92*a)); c.fill_preserve(); col(c, (1, 1, 1, a)); c.set_line_width(13); c.stroke()
    c.select_font_face('Montserrat', 0, 1); c.set_font_size(124); ext = c.text_extents(text)
    c.move_to(-ext[2]/2-ext[0], 46); c.text_path(text); col(c, (1, 1, 1, a)); c.fill()
    c.restore()

def badge(c, x, y, k, s=1.0):
    """gold paragraph sign medallion"""
    if k <= 0: return
    sc = s*(0.4+0.6*ease(k*3))*(1+0.04*math.sin(k*12)); c.save(); c.translate(x, y); c.scale(sc, sc)
    c.arc(0, 0, 92, 0, 2*math.pi); col(c, hexc('#ffd23f')); c.fill_preserve(); col(c, INK+(1,)); c.set_line_width(10); c.stroke()
    c.arc(0, 0, 72, 0, 2*math.pi); col(c, hexc('#e0a92a')); c.set_line_width(6); c.stroke()
    c.select_font_face('DejaVu Serif', 0, 1); c.set_font_size(120); ext = c.text_extents('§')
    c.move_to(-ext[2]/2-ext[0], -(ext[1]+ext[3]/2)); c.text_path('§'); col(c, INK+(1,)); c.fill()
    c.restore()

def sparkle(c, x, y, k, s=1.0):
    if k <= 0 or k >= 1: return
    a = math.sin(k*math.pi); col(c, (1, 0.95, 0.55, a)); c.set_line_width(9*s); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for i in range(4):
        ang = i*math.pi/2
        c.move_to(x+math.cos(ang)*14*s*k, y+math.sin(ang)*14*s*k); c.line_to(x+math.cos(ang)*58*s*k, y+math.sin(ang)*58*s*k); c.stroke()

def shout_lines(c, x, y, k, s=1.0, side=1):
    if k <= 0: return
    col(c, (1, 1, 1, 0.9)); c.set_line_width(9*s); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for i, ang in enumerate((-0.5, 0, 0.5)):
        L = 40*s + 18*s*math.sin(k*20+i)
        c.move_to(x+side*math.cos(ang)*60*s, y+math.sin(ang)*60*s); c.line_to(x+side*math.cos(ang)*(60*s+L), y+math.sin(ang)*(60*s+L)); c.stroke()
