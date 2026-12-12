# Shared compositing engine for story Shorts.
# A scene module (shots.py in each short's folder) defines:
#   END, SHOTS (list of Shot), actors(t) -> list of Actor, overlays(c, t) (optional), scene_opts(t) (optional),
#   tint(t) (optional, BGR multipliers for the character layer), EMPH (set of caption words to highlight)
import sys, os, re, math, json, base64, subprocess, time, importlib
import numpy as np, cv2, cairocffi as cairo
from PIL import Image, ImageDraw, ImageFont

FPS, OW, OH = 30, 1080, 1920   # set_format('wide') -> 1920x1080 (long horizontal videos)
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
FONT = os.environ.get('CAP_FONT', os.path.join(ROOT, 'fonts', 'Montserrat.ttf'))
WIDE = False

def set_format(fmt):
    """'short' = 1080x1920 vertical, 'wide' = 1920x1080 horizontal. Read from shots.py: FORMAT = 'wide'."""
    global OW, OH, WIDE
    WIDE = fmt == 'wide'; OW, OH = (1920, 1080) if WIDE else (1080, 1920)

def chrome_path():
    for p in (os.environ.get('CHROME'), '/usr/bin/google-chrome', '/opt/pw-browsers/chromium'):
        if p and os.path.exists(p): return p
    return None

def ease(x):
    x = min(1, max(0, x)); return x*x*(3-2*x)
def ease5(x):
    x = min(1, max(0, x)); return x*x*x*(x*(6*x-15)+10)
def lerp(a, b, u): return tuple(a[i]+(b[i]-a[i])*u for i in range(len(a)))

class Shot:
    """keys: [(t, cam, look, fov)] ; mode 'glide' = one smooth move through all keys (Catmull-Rom, eased at ends),
    'step' = ease between each pair of keys (holds at keys). fn(t) -> (cam, look, fov) overrides keys."""
    def __init__(self, t0, t1, keys=None, mode='glide', fn=None, into='cut', into_dur=0.0, name=''):
        self.t0, self.t1, self.keys, self.mode, self.fn, self.into, self.into_dur, self.name = t0, t1, keys or [], mode, fn, into, into_dur, name
    def cam(self, t):
        if self.fn: return self.fn(t)
        K = self.keys
        if len(K) == 1: return K[0][1], K[0][2], K[0][3]
        if self.mode == 'step':
            if t <= K[0][0]: a = b = K[0]
            elif t >= K[-1][0]: a = b = K[-1]
            else:
                for a, b in zip(K, K[1:]):
                    if a[0] <= t <= b[0]: break
            u = 0 if a is b else ease((t-a[0])/(b[0]-a[0]))
            return lerp(a[1], b[1], u), lerp(a[2], b[2], u), a[3]+(b[3]-a[3])*u
        # glide: eased global time, Catmull-Rom through keys
        T0, T1 = K[0][0], K[-1][0]
        g = T0 + (T1-T0)*ease((t-T0)/(T1-T0)) if T1 > T0 else T0
        g = min(max(g, T0), T1)
        i = 0
        while i < len(K)-2 and g > K[i+1][0]: i += 1
        u = (g-K[i][0])/max(1e-6, K[i+1][0]-K[i][0])
        def cr(j):
            p0 = K[max(0, i-1)][j]; p1 = K[i][j]; p2 = K[i+1][j]; p3 = K[min(len(K)-1, i+2)][j]
            if j == 3: return p1+(p2-p1)*u
            return tuple(0.5*((2*p1[k]) + (-p0[k]+p2[k])*u + (2*p0[k]-5*p1[k]+4*p2[k]-p3[k])*u*u + (-p0[k]+3*p1[k]-3*p2[k]+p3[k])*u**3) for k in range(3))
        return cr(1), cr(2), cr(3)

class Actor:
    """anchors: 3D points to project; draw(c, P, t) with P = list of (x, y, ndcz). shadow: index of a ground anchor
    to draw a soft contact shadow under (radius in metres)."""
    def __init__(self, anchors, draw, shadow=None, layer=0):
        self.anchors, self.draw, self.shadow, self.layer = anchors, draw, shadow, layer

def scale_of(P, i_feet, i_head, height=1.75):
    return max(0.01, (P[i_feet][1]-P[i_head][1])/440*(1.75/height))

# ---------------- captions ----------------
_cap, _fc = {}, {}
def cap_sprite(txt, sz, color=(255, 255, 255)):
    key = (txt, sz, color)
    if key not in _cap:
        if sz not in _fc:
            f = ImageFont.truetype(FONT, sz); f.set_variation_by_name('Black'); _fc[sz] = f
        f = _fc[sz]; sw = max(6, sz//8)
        bb = ImageDraw.Draw(Image.new('L', (1, 1))).textbbox((0, 0), txt, font=f, stroke_width=sw)
        im = Image.new('RGBA', (bb[2]-bb[0]+14, bb[3]-bb[1]+18), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        d.text((7-bb[0]+3, 7-bb[1]+6), txt, font=f, fill=(0, 0, 0, 120), stroke_width=sw, stroke_fill=(0, 0, 0, 120))  # drop shadow
        d.text((7-bb[0], 7-bb[1]), txt, font=f, fill=color+(255,), stroke_width=sw, stroke_fill=(0, 0, 0, 255))
        ar = np.array(im); _cap[key] = (ar[:, :, 2::-1].astype(np.float32), ar[:, :, 3:4].astype(np.float32)/255)
    return _cap[key]

def norm_word(w): return w.strip(',.?!:;"“”').strip()

class Captions:
    def __init__(self, words, end, emph=(), y=None):
        self.W = words; self.end = end; self.emph = {e.lower() for e in emph}; self.y = y if y is not None else (0.80 if WIDE else 0.70)
    def draw(self, img, t):
        cur = None
        for i, (w, st, en) in enumerate(self.W):
            nxt = self.W[i+1][1] if i+1 < len(self.W) else self.end
            if st <= t < min(nxt, st+1.0): cur = (w, st)
        if not cur: return
        txt = norm_word(cur[0])
        if not txt: return
        em = txt.lower().strip("'") in self.emph
        k = min(1, (t-cur[1])/0.09)
        base = (100 if em else 90) if not WIDE else (84 if em else 74)
        sz = int(base*(0.80+0.20*(1-(1-k)**3) + (0.06*math.sin(k*math.pi) if em else 0)))//2*2
        if len(txt) > 9: sz = int(sz*9.5/len(txt))//2*2
        rgb, a = cap_sprite(txt, sz, (255, 214, 64) if em else (255, 255, 255))
        h, w = a.shape[:2]; x = (OW-w)//2; y = int(OH*self.y)-h//2
        x = max(0, x); w = min(w, OW-x)
        roi = img[y:y+h, x:x+w].astype(np.float32)
        img[y:y+h, x:x+w] = (roi*(1-a[:, :w])+rgb[:, :w]*a[:, :w]).astype(np.uint8)

# ---------------- post ----------------
_vig = None
def vignette():
    global _vig
    if _vig is None:
        y, x = np.mgrid[0:OH, 0:OW]; d = np.sqrt(((x-OW/2)/(OW*0.62))**2 + ((y-OH*0.48)/(OH*0.6))**2)
        _vig = np.clip(1.0-0.34*np.clip(d-0.55, 0, 1)**1.4, 0, 1).astype(np.float32)[..., None]
    return _vig

class Engine:
    def __init__(self, mod_dir):
        sys.path.insert(0, mod_dir); sys.path.insert(0, HERE)
        src = open(os.path.join(mod_dir, 'shots.py')).read()
        set_format('wide' if re.search(r"^FORMAT\s*=\s*['\"]wide", src, re.M) else 'short')
        self.dir = mod_dir; self.S = importlib.import_module('shots')
        S = self.S
        self.words = json.load(open(os.path.join(mod_dir, 'words.json')))
        self.cap = Captions(self.words, S.END, getattr(S, 'EMPH', ()))
        self.page = os.path.basename(mod_dir) + '/index.html'
    def shot_at(self, t):
        for s in self.S.SHOTS:
            if s.t0 <= t < s.t1: return s
        return self.S.SHOTS[-1]
    def opts(self, t, shot):
        cam, look, fov = shot.cam(t)
        A = [a for a in self.S.actors(t)]
        pts = []
        for a in A: pts += [list(map(float, p)) for p in a.anchors]
        o = dict(t=t, cam=list(cam), look=list(look), fov=fov, pts=pts, shot=shot.name)
        if hasattr(self.S, 'scene_opts'): o.update(self.S.scene_opts(t) or {})
        return o, A
    def layer(self, t, A, P):
        lay = np.zeros((OH, OW, 4), np.uint8)
        s = cairo.ImageSurface.create_for_data(memoryview(lay.reshape(-1)), cairo.FORMAT_ARGB32, OW, OH, OW*4); c = cairo.Context(s)
        i = 0; items = []
        for a in A:
            n = len(a.anchors); items.append((a, P[i:i+n])); i += n
        items.sort(key=lambda it: (it[0].layer, -(it[1][0][2] if it[1] else 0)))
        for a, Pa in items:
            if not Pa or any(p[2] > 1 for p in Pa[:1]): continue
            if a.shadow is not None:
                gi, rad = a.shadow
                if gi + 1 < len(Pa):
                    fx, fy = Pa[gi][0], Pa[gi][1]; w = rad*max(1, (Pa[gi][1]-Pa[gi+1][1]))
                    c.save(); c.translate(fx, fy); c.scale(1, 0.2); c.arc(0, 0, w, 0, 2*math.pi); c.restore()
                    g = cairo.RadialGradient(fx, fy, 0, fx, fy, w); g.add_color_stop_rgba(0, 0.03, 0.02, 0.06, 0.5); g.add_color_stop_rgba(1, 0.03, 0.02, 0.06, 0)
                    c.set_source(g); c.fill()
            c.save(); a.draw(c, Pa, t); c.restore()
        if hasattr(self.S, 'overlays'): self.S.overlays(c, t)
        s.flush()
        return lay
    def compose(self, img, t, A, P):
        lay = self.layer(t, A, P)
        al = lay[..., 3:4].astype(np.float32)/255
        tn = np.array(self.S.tint(t) if hasattr(self.S, 'tint') else (1, 1, 1), np.float32)
        rgb = np.minimum(lay[..., :3].astype(np.float32)*tn, lay[..., 3:4].astype(np.float32))
        out = img.astype(np.float32)*(1-al) + rgb
        if hasattr(self.S, 'grade'): out = self.S.grade(out, t)
        return out
    def finish(self, out, t):
        out = np.clip(out*vignette(), 0, 255).astype(np.uint8)
        for b, d0 in getattr(self.S, 'WHIPS', []):
            d = t-b
            if -0.13 <= d < 0.13:
                k = 1-abs(d)/0.13; ks = int(10+170*k) | 1
                if d0 in 'hl':
                    sgn = 1 if d0 == 'h' else -1
                    out = cv2.blur(out, (ks, 1)); out = np.roll(out, int(sgn*(-d/0.13)*90*k), axis=1)
                else:
                    sgn = 1 if d0 == 'v' else -1
                    out = cv2.blur(out, (1, ks)); out = np.roll(out, int(sgn*(-d/0.13)*120*k), axis=0)
        for ts, amp in getattr(self.S, 'SHAKES', []):
            if 0 <= t-ts < 0.32:
                u = (t-ts)/0.32
                M = np.float32([[1, 0, math.sin((t-ts)*90)*amp*(1-u)], [0, 1, math.cos((t-ts)*70)*amp*(1-u)]])
                out = cv2.warpAffine(out, M, (OW, OH), borderMode=cv2.BORDER_REPLICATE)
        for ts, dur in getattr(self.S, 'FLASHES', []):
            if 0 <= t-ts < dur:
                k = 1-(t-ts)/dur; out = cv2.addWeighted(out, 1-0.6*k, np.full_like(out, 255), 0.6*k, 0)
        self.cap.draw(out, t)
        return out
    def frame(self, pg, t):
        shot = self.shot_at(t)
        img, A, P = self.render(pg, t, shot)
        out = self.compose(img, t, A, P)
        # dissolve into this shot from the previous one
        if shot.into == 'dissolve' and t < shot.t0 + shot.into_dur:
            idx = self.S.SHOTS.index(shot)
            if idx > 0:
                prev = self.S.SHOTS[idx-1]
                img2, A2, P2 = self.render(pg, t, prev)
                out2 = self.compose(img2, t, A2, P2)
                k = ease((t-shot.t0)/shot.into_dur)
                out = out*k + out2*(1-k)
        return self.finish(out, t)
    def render(self, pg, t, shot):
        o, A = self.opts(t, shot)
        r = pg.evaluate('o => window.renderAt(o)', o)
        img = cv2.imdecode(np.frombuffer(base64.b64decode(r['img'].split(',')[1]), np.uint8), cv2.IMREAD_COLOR)
        return img, A, r['pts']

def run(mod_dir, times, port, outname=None):
    from playwright.sync_api import sync_playwright
    E = Engine(mod_dir)
    srv = subprocess.Popen(['python3', '-m', 'http.server', str(port)], cwd=ROOT, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    time.sleep(0.7); frames = []
    try:
        with sync_playwright() as p:
            b = p.chromium.launch(executable_path=chrome_path(), args=['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
            pg = b.new_page(viewport={'width': OW, 'height': OH})
            logs = []; pg.on('pageerror', lambda e: logs.append(str(e))); pg.on('console', lambda m: logs.append(m.text) if m.type == 'error' else None)
            pg.goto(f'http://localhost:{port}/{E.page}?w={OW}&h={OH}')
            try: pg.wait_for_function('window.ready === true', timeout=90000)
            except Exception: print('\n'.join(logs)); raise
            o0, _ = E.opts(times[0], E.shot_at(times[0]))
            pg.evaluate('o => window.renderAt(o)', o0); pg.wait_for_timeout(3500); pg.evaluate('o => window.renderAt(o)', o0)
            enc = None
            if outname:
                enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{OW}x{OH}', '-r', str(FPS), '-i', '-',
                                        '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', outname], stdin=subprocess.PIPE)
            for n, t in enumerate(times):
                fr = E.frame(pg, t)
                if enc: enc.stdin.write(fr.tobytes())
                else: frames.append(fr)
                if n % 100 == 0: print(outname, n, len(times), flush=True)
            if logs: print('page logs:', logs[:5])
            b.close()
            if enc: enc.stdin.close(); enc.wait()
    finally:
        srv.terminate()
    return frames

if __name__ == '__main__':
    sys.modules['core'] = sys.modules['__main__']   # shots.py 'from core import ...' shares OW/OH/WIDE
    mode, mod_dir = sys.argv[1], os.path.abspath(sys.argv[2])
    if mode == 'stills':
        ts = [float(x) for x in sys.argv[3:]]
        fr = run(mod_dir, ts, 8790); n = 4 if WIDE else 6
        fr = [cv2.resize(f, (480, 270) if WIDE else (360, 640)) for f in fr]
        rows = [np.hstack(fr[i:i+n] + [np.zeros_like(fr[0])]*(n-len(fr[i:i+n]))) for i in range(0, len(fr), n)]
        cv2.imwrite(os.path.join(mod_dir, 'stills.jpg'), np.vstack(rows))
    elif mode == 'big':
        f = run(mod_dir, [float(sys.argv[3])], 8791)[0]; cv2.imwrite(os.path.join(mod_dir, 'big.jpg'), cv2.resize(f, (960, 540) if WIDE else (540, 960)))
    elif mode == 'part':
        f0, f1, port, out = int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), sys.argv[6]
        run(mod_dir, [i/FPS for i in range(f0, f1)], port, out); print('done', out)
