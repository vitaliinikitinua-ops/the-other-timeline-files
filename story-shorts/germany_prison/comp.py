# Timeline + compositing for "Why Escaping Prison Isn't a Crime in Germany"
# python3 comp.py stills t1 t2 ...        -> stills.jpg
# python3 comp.py part F0 F1 PORT OUT      -> renders frames [F0,F1) to OUT
import sys, math, json, base64, subprocess, time
import numpy as np, cv2, cairocffi as cairo
from PIL import Image, ImageDraw, ImageFont
import chars as C

FPS, OW, OH = 30, 1080, 1920
END = 19.45
WORDS = json.load(open('words.json'))
ease = C.ease

# ---------------- camera ----------------
# (start, end, [(t, cam, look, fov)])
SHOTS = [
    (0.0, 3.6, [(0.0, (1.55, 3.5, 4.5), (0.1, 4.15, 0.5), 52), (1.4, (1.5, 2.7, 4.6), (0.1, 3.2, 0.5), 51), (2.9, (1.4, 1.55, 4.9), (0.1, 2.0, 0.5), 50), (3.6, (1.35, 1.5, 4.8), (0.1, 1.85, 0.5), 49)]),
    (3.6, 6.22, [(3.6, (1.35, 1.5, 4.8), (0.1, 1.85, 0.5), 49), (4.45, (2.6, 4.5, 9.5), (4.2, 16.4, -2.4), 52),
                 (6.22, (15.5, 11.5, 33.0), (5.0, 4.2, 0.0), 46)]),
    (6.22, 9.1, [(6.22, (5.6, 0.55, 8.9), (2.55, 1.25, 5.0), 50), (9.1, (3.9, 0.7, 9.3), (2.45, 1.35, 5.0), 48)]),
    (9.1, 11.2, [(9.1, (11.95, 9.0, 6.3), (10.3, 10.5, 1.8), 48), (10.05, (11.7, 9.3, 5.7), (10.3, 10.6, 1.8), 47),
                 (10.45, (11.25, 9.85, 4.9), (10.4, 10.62, 1.8), 46), (11.2, (11.1, 9.95, 4.6), (10.4, 10.62, 1.8), 45)]),
    (11.2, 12.15, [(11.2, (4.6, 1.25, 8.0), (2.5, 1.3, 5.0), 48), (12.15, (4.2, 1.35, 7.5), (2.5, 1.35, 5.0), 47)]),
    (12.15, 14.75, [(12.15, (4.2, 1.35, 7.5), (2.5, 1.35, 5.0), 47), (12.95, (1.9, 4.6, 4.6), (0.0, 5.9, 0.0), 50),
                    (13.55, (0.95, 5.25, 2.35), (0.0, 5.95, 0.1), 50), (14.75, (0.8, 5.3, 2.1), (0.0, 5.98, 0.1), 49)]),
    (14.75, 16.85, [(14.75, (10.9, 0.75, 5.6), (12.6, 0.9, 3.3), 46), (16.85, (10.2, 1.25, 6.9), (12.7, 1.4, 3.2), 50)]),
    (16.85, END, []),  # tracking shot, computed
]
WHIPS = [(6.22, 'h'), (9.1, 'h'), (11.2, 'h'), (14.75, 'v'), (16.85, 'h')]
SHAKES = [(2.85, 12), (10.3, 12), (13.85, 16), (16.4, 16), (18.45, 10)]

def ride_x(t):  # prisoner x on the road in the tracking shot
    u = max(0.0, t - 16.85)
    x = 9.0 - (1.6*u*u if u < 1.0 else 1.6 + 3.2*(u-1.0))
    if t > 18.45: x = ride_x(18.45) - 0.9*ease((t-18.45)/0.5)
    return x

def camera(t):
    for st in SHOTS:
        if st[0] <= t < st[1] or (st is SHOTS[-1] and t >= st[0]): break
    if st[0] == 16.85:
        px = ride_x(t); k = ease((t-18.4)/0.6)
        cam = (px-3.4+0.9*k, 1.35-0.05*k, 11.3-1.6*k); look = (px+0.05, 1.45+0.05*k, 7.2)
        return st, cam, look, 50
    keys = st[2]
    if t <= keys[0][0]: a = b = keys[0]
    elif t >= keys[-1][0]: a = b = keys[-1]
    else:
        for a, b in zip(keys, keys[1:]):
            if a[0] <= t <= b[0]: break
    u = 0 if a is b else ease((t-a[0])/(b[0]-a[0]))
    L = lambda p, q: tuple(p[i]+(q[i]-p[i])*u for i in range(3))
    return st, L(a[1], b[1]), L(a[2], b[2]), a[3]+(b[3]-a[3])*u

# ---------------- actors ----------------
ROPE_T, ROPE_B = np.array([0.05, 5.32, 0.28]), np.array([0.14, 0.06, 0.46])
def rope_at(y):
    k = (ROPE_T[1]-y)/(ROPE_T[1]-ROPE_B[1]); return list(ROPE_T+(ROPE_B-ROPE_T)*k)
PRIS_MEADOW = (2.5, 0.0, 5.0)
GUARD = (10.25, 9.15, 1.85)
SILL = [(10.6-1.7, 10.1, 2.31), (10.6+1.7, 10.1, 2.31)]

def actors(t):
    A = []
    if t < 3.6:
        if t < 2.85:
            u = t/2.85; yF = 3.1*(1-ease(u)) + 0.05*math.sin(t*15)*(1-u)
            ph = math.sin(t*14)
            A.append(dict(k='pris', pose='climb', p=(0.16, yF, 0.66), extra=[rope_at(yF+2.3+0.12*ph), rope_at(yF+2.0-0.12*ph)],
                          face='determined' if t < 1.9 else 'smug'))
        else:
            A.append(dict(k='pris', pose='stand', p=(0.16, 0, 0.66), face='smug', hands='dust'))
    elif t < 6.22:
        u = ease((t-3.75)/2.3)
        p = (0.16+(PRIS_MEADOW[0]-0.16)*u, 0, 0.66+(PRIS_MEADOW[2]-0.66)*u)
        A.append(dict(k='pris', pose='walk', p=p, face='happy', walk=t*1.7))
    elif t < 9.1:
        A.append(dict(k='pris', pose='free', p=PRIS_MEADOW, face='calm' if t < 7.45 else 'happy'))
    elif t < 11.2:
        A.append(dict(k='guard', p=GUARD, face='yell' if t > 10.1 else 'angry', clip=SILL))
    elif t < 14.75:
        A.append(dict(k='pris', pose='shrug', p=PRIS_MEADOW, face='smug'))
    elif t < 16.85:
        A.append(dict(k='pris', pose='bike', p=(12.55, 0, 3.35), face='grin', spin=0.0))
    else:
        x = ride_x(t)
        A.append(dict(k='pris', pose='bike', p=(x, 0, 7.25), face='grin' if t < 18.45 else 'shock', spin=(9.0-x)/0.36,
                      extra2=['sweat'] if t > 18.5 else None))
    return A

def beam_target(t):
    if 9.1 <= t < 12.4: return [PRIS_MEADOW[0]+0.2*math.sin(t*3), 0, PRIS_MEADOW[2]+0.15*math.cos(t*2.5)]
    if 6.22 <= t < 9.1: return [PRIS_MEADOW[0]+3.5-4.0*ease((t-6.22)/2.8), 0, PRIS_MEADOW[2]+1.0]
    return None

def police(t):
    if t < 18.38: return 0.0, None
    k = t*8.0; on = 1.0 if (k % 2.0) < 0.55 or 0.9 < (k % 2.0) < 1.3 else 0.15
    return on*ease((t-18.38)/0.12), [ride_x(t)-6.5, 1.3, 7.6]

# ---------------- drawing ----------------
VIG = None
def vignette():
    global VIG
    if VIG is None:
        y, x = np.mgrid[0:OH, 0:OW]; d = np.sqrt(((x-OW/2)/(OW*0.62))**2 + ((y-OH*0.48)/(OH*0.6))**2)
        VIG = np.clip(1.0-0.38*np.clip(d-0.55, 0, 1)**1.4, 0, 1).astype(np.float32)[..., None]
    return VIG

def draw_actor(c, a, scr, t):
    (fx, fy, fz), (hx, hy, hz) = scr[0], scr[1]
    if fz > 1 or hz > 1: return
    s = max(0.01, (fy-hy)/440)
    if a['k'] == 'guard':
        c.save()
        (ax, ay, _), (bx, by, _) = a['_clip']
        dx, dy = bx-ax, by-ay; L = max(1, math.hypot(dx, dy)); nx, ny = dx/L, dy/L
        far = 5000
        c.move_to(ax-nx*far, ay-ny*far); c.line_to(bx+nx*far, by+ny*far); c.line_to(bx+nx*far, by+ny*far-far); c.line_to(ax-nx*far, ay-ny*far-far); c.close_path(); c.clip()
        shake = math.sin(t*38)*10*s
        yell = a['face'] == 'yell'
        hx2, hy2 = fx, fy-345*s
        hands = [(fx-95*s, fy-250*s), (fx+130*s+shake, fy-430*s+shake*0.5)]
        hd = C.fig(c, fx, fy, s, 'guard', a['face'], t, hands=hands, lean=0.12 if yell else 0.05, flush=0.85 if yell else 0.45, blink_seed=1.3, extra=['vein'])
        # fist
        c.restore()
        if yell: C.shout_lines(c, hd[0], hd[1], t, s*1.2, side=-1)
        return
    # contact shadow
    if a['pose'] != 'climb':
        w = 120*s if a['pose'] != 'bike' else 250*s
        c.save(); c.translate(fx, fy+4*s); c.scale(1, 0.22); c.arc(0, 0, w, 0, 2*math.pi); c.restore()
        g = cairo.RadialGradient(fx, fy, 0, fx, fy, w); g.add_color_stop_rgba(0, 0.02, 0.02, 0.06, 0.55); g.add_color_stop_rgba(1, 0.02, 0.02, 0.06, 0)
        c.set_source(g); c.fill()
    pose = a['pose']; fc = a['face']
    if pose == 'climb':
        (h1x, h1y, _), (h2x, h2y, _) = a['_extra']
        sw = math.sin(t*3)*12*s
        C.fig(c, fx+sw*0.3, fy, s, 'prisoner', fc, t, hands=[(h1x-14*s, h1y), (h2x+14*s, h2y)], feet=[(fx-26*s+sw, fy+6*s), (fx+38*s+sw, fy-34*s)], bob=False, blink_seed=0.4,
              elbows=[(fx-150*s, fy-330*s), (fx+150*s, fy-300*s)])
    elif pose == 'stand':
        k = (t*7) % 2; dust = abs(k-1)
        hands = [(fx-40*s+dust*30*s, fy-210*s), (fx+40*s-dust*30*s, fy-200*s)] if t < 3.35 else None
        C.fig(c, fx, fy, s, 'prisoner', fc, t, hands=hands, blink_seed=0.4)
    elif pose == 'walk':
        C.fig(c, fx, fy, s, 'prisoner', fc, t, walk=a['walk'], blink_seed=0.4)
    elif pose == 'free':
        k = ease((t-7.45)/0.35)
        hands = [(fx-(90+100*k)*s, fy-(230+230*k)*s), (fx+(90+100*k)*s, fy-(230+230*k)*s)]
        hd = C.fig(c, fx, fy, s, 'prisoner', fc, t, hands=hands, lean=0.0, blink_seed=0.4)
        C.badge(c, hd[0]+170*s, hd[1]-150*s, (t-6.42)/0.9 if t < 8.75 else max(0, 1-(t-8.75)/0.2)*0.6, s*0.85)
        for i, (dx, dy, t0) in enumerate([(-200, -120, 7.5), (210, -60, 7.62), (-150, 120, 7.75), (180, 160, 7.85)]):
            C.sparkle(c, hd[0]+dx*s, hd[1]+dy*s, (t-t0)/0.6, s*1.1)
    elif pose == 'shrug':
        k = ease((t-11.3)/0.3)
        hands = [(fx-(110+60*k)*s, fy-(210+60*k)*s), (fx+(110+60*k)*s, fy-(210+60*k)*s)]
        C.fig(c, fx, fy, s, 'prisoner', fc, t, hands=hands, lean=0.05, blink_seed=0.4)
    elif pose == 'bike':
        b = C.bike(c, fx, fy, s, t, spin=a['spin'], flip=True)
        seat, bar = b['seat'], b['bar']
        hip = (seat[0]+6*s, seat[1]-14*s + (math.sin(t*5)*3*s))
        hd = C.fig(c, fx, fy, s, 'prisoner', fc, t, hands=[(bar[0]+14*s, bar[1]+4*s), (bar[0]-12*s, bar[1]+10*s)], feet=b['pedals'], hip=hip, lean=-0.22, blink_seed=0.4,
                   extra=a.get('extra2'))

def caption(img, t):
    cur = None
    for i, (w, st, en) in enumerate(WORDS):
        nxt = WORDS[i+1][1] if i+1 < len(WORDS) else END
        if st <= t < min(nxt, st+1.1): cur = (w, st)
    if not cur: return
    txt = cur[0].strip(',.?!:;"').upper() if False else cur[0].strip(',.?!:;"')
    k = min(1, (t-cur[1])/0.1)
    sz = int(92*(0.84+0.16*(1-(1-k)**3)))//2*2
    rgb, a = cap_sprite(txt, sz)
    h, w = a.shape[:2]; x = (OW-w)//2; y = int(OH*0.70)-h//2
    roi = img[y:y+h, x:x+w].astype(np.float32)
    img[y:y+h, x:x+w] = (roi*(1-a)+rgb*a).astype(np.uint8)

FONT = 'fonts/Montserrat.ttf'
_cap, _fc = {}, {}
def cap_sprite(txt, sz):
    if (txt, sz) not in _cap:
        if sz not in _fc:
            f = ImageFont.truetype(FONT, sz); f.set_variation_by_name('Black'); _fc[sz] = f
        f = _fc[sz]; sw = max(6, sz//8)
        bb = ImageDraw.Draw(Image.new('L', (1, 1))).textbbox((0, 0), txt, font=f, stroke_width=sw)
        im = Image.new('RGBA', (bb[2]-bb[0]+10, bb[3]-bb[1]+10), (0, 0, 0, 0))
        ImageDraw.Draw(im).text((5-bb[0], 5-bb[1]), txt, font=f, fill=(255, 255, 255, 255), stroke_width=sw, stroke_fill=(0, 0, 0, 255))
        ar = np.array(im); _cap[(txt, sz)] = (ar[:, :, 2::-1].astype(np.float32), ar[:, :, 3:4].astype(np.float32)/255)
    return _cap[(txt, sz)]

def tint_for(t):
    if 11.2 <= t < 12.4 or 9.1 <= t < 11.2: return (1.02, 1.0, 0.98)       # in the searchlight / warm cabin (B,G,R)
    if t >= 16.85: return (0.97, 0.97, 0.98)
    return (1.0, 0.94, 0.9)

def compose(img, t, A, scr_all):
    lay = np.zeros((OH, OW, 4), np.uint8)
    s = cairo.ImageSurface.create_for_data(memoryview(lay.reshape(-1)), cairo.FORMAT_ARGB32, OW, OH, OW*4); c = cairo.Context(s)
    i = 0
    for a in A:
        scr = scr_all[i:i+2]; i += 2
        if 'extra' in a: a['_extra'] = scr_all[i:i+len(a['extra'])]; i += len(a['extra'])
        if 'clip' in a: a['_clip'] = scr_all[i:i+2]; i += 2
        draw_actor(c, a, scr, t)
    # stamps
    if t >= 13.8: C.stamp(c, OW*0.5, OH*0.30, (t-13.82)/0.9 if t < 14.75 else 0, '§ 303')
    if t >= 16.35: C.stamp(c, OW*0.5, OH*0.17, (t-16.38)/0.9 if t < 16.85 else 0, '§ 242')
    s.flush()
    al = lay[..., 3:4].astype(np.float32)/255
    tn = np.array(tint_for(t), np.float32)
    pp, _ = police(t)
    if pp > 0: tn = tn*(1-0.5*pp) + np.array([1.35, 0.9, 0.55], np.float32)*0.5*pp
    rgb = np.minimum(lay[..., :3].astype(np.float32)*tn, lay[..., 3:4].astype(np.float32))
    out = img.astype(np.float32)*(1-al) + rgb
    if pp > 0: out = out*(1-0.18*pp) + np.array([255, 120, 40], np.float32)*0.18*pp
    out = out*vignette()
    out = np.clip(out, 0, 255).astype(np.uint8)
    for b, d0 in WHIPS:
        d = t-b
        if -0.13 <= d < 0.13:
            k = 1-abs(d)/0.13; ks = int(10+170*k) | 1
            if d0 == 'h': out = cv2.blur(out, (ks, 1)); out = np.roll(out, int((-d/0.13)*90*k), axis=1)
            else: out = cv2.blur(out, (1, ks)); out = np.roll(out, int((-d/0.13)*120*k), axis=0)
    for ts, amp in SHAKES:
        if 0 <= t-ts < 0.3:
            M = np.float32([[1, 0, math.sin((t-ts)*90)*amp*(1-(t-ts)/0.3)], [0, 1, math.cos((t-ts)*70)*amp*(1-(t-ts)/0.3)]])
            out = cv2.warpAffine(out, M, (OW, OH), borderMode=cv2.BORDER_REPLICATE)
    caption(out, t)
    return out

def frame_opts(t):
    st, cam, look, fov = camera(t)
    A = actors(t); pts = []
    for a in A:
        p = a['p']; pts += [list(p), [p[0], p[1]+1.75, p[2]]]
        if 'extra' in a: pts += a['extra']
        if 'clip' in a: pts += [list(q) for q in a['clip']]
    o = dict(t=t, cam=list(cam), look=list(look), fov=fov, pts=pts)
    bt = beam_target(t)
    if bt: o['beam'] = bt
    pp, ppos = police(t)
    if pp > 0: o['police'] = pp; o['policePos'] = ppos
    return o, A

def run(times, port, outname=None):
    from playwright.sync_api import sync_playwright
    srv = subprocess.Popen(['python3', '-m', 'http.server', str(port)], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    time.sleep(0.6)
    frames = []
    try:
        with sync_playwright() as p:
            b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
            pg = b.new_page(viewport={'width': OW, 'height': OH})
            pg.goto(f'http://localhost:{port}/index.html'); pg.wait_for_function('window.ready === true', timeout=60000)
            o0, _ = frame_opts(0.0)
            pg.evaluate('o => window.renderAt(o)', o0); pg.wait_for_timeout(3000); pg.evaluate('o => window.renderAt(o)', o0)
            enc = None
            if outname:
                enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{OW}x{OH}', '-r', str(FPS), '-i', '-',
                                        '-c:v', 'libx264', '-preset', 'medium', '-crf', '17', '-pix_fmt', 'yuv420p', outname], stdin=subprocess.PIPE)
            for n, t in enumerate(times):
                o, A = frame_opts(t)
                r = pg.evaluate('o => window.renderAt(o)', o)
                img = cv2.imdecode(np.frombuffer(base64.b64decode(r['img'].split(',')[1]), np.uint8), cv2.IMREAD_COLOR)
                fr = compose(img, t, A, r['pts'])
                if enc: enc.stdin.write(fr.tobytes())
                else: frames.append(fr)
                if n % 60 == 0: print(outname, n, len(times), flush=True)
            b.close()
            if enc: enc.stdin.close(); enc.wait()
    finally:
        srv.terminate()
    return frames

if __name__ == '__main__':
    if sys.argv[1] == 'stills':
        ts = [float(x) for x in sys.argv[2:]]
        fr = [cv2.resize(f, (360, 640)) for f in run(ts, 8770)]
        rows = [np.hstack(fr[i:i+5] + [np.zeros_like(fr[0])]*(5-len(fr[i:i+5]))) for i in range(0, len(fr), 5)]
        cv2.imwrite('stills.jpg', np.vstack(rows))
    elif sys.argv[1] == 'big':
        f = run([float(sys.argv[2])], 8771)[0]; cv2.imwrite('big.jpg', f)
    else:
        f0, f1, port, out = int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]
        run([i/FPS for i in range(f0, f1)], port, out); print('done', out)
