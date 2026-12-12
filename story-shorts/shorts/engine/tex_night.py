# procedural textures for the prison night scene
import numpy as np, random, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
FONT = os.environ.get('CAP_FONT', os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'fonts', 'Montserrat.ttf'))
rng = np.random.default_rng(3); R = random.Random(3)
os.makedirs(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'tx'), exist_ok=True); os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'tx'))
def font(sz, w='Black'):
    f = ImageFont.truetype(FONT, sz); f.set_variation_by_name(w); return f
def noise(h, w, k=6, amp=18):
    n = rng.standard_normal((h // k + 2, w // k + 2))
    n = np.array(Image.fromarray(((n * 40) + 128).clip(0, 255).astype(np.uint8)).resize((w, h), Image.BICUBIC), np.float32) - 128
    return n / 40 * amp
def save(a, name): Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).save(name)

# red brick, 512 px = 4 m (16 rows of 0.25 m)
W = 512; a = np.zeros((W, W, 3), np.float32); a[:] = (120, 108, 98)  # mortar
im = Image.new('RGB', (W, W)); d = ImageDraw.Draw(im); d.rectangle([0, 0, W, W], fill=(118, 106, 96))
for row in range(16):
    off = 0 if row % 2 == 0 else 32
    for k in range(-1, 9):
        x0 = k * 64 + off; y0 = row * 32
        base = np.array(R.choice([(150, 62, 44), (162, 72, 50), (138, 56, 42), (170, 84, 58), (128, 50, 40), (155, 66, 48)]))
        base = base + R.randint(-10, 10)
        d.rectangle([x0 + 3, y0 + 3, x0 + 61, y0 + 29], fill=tuple(int(v) for v in base))
a = np.array(im, np.float32) + noise(W, W, 3, 10)[..., None] + noise(W, W, 40, 14)[..., None]
save(a, 'brick.png')
# concrete wall blocks, 512 = 4 m
im = Image.new('RGB', (W, W), (150, 146, 138)); d = ImageDraw.Draw(im)
for row in range(8):
    for k in range(-1, 5):
        x0 = k * 128 + (64 if row % 2 else 0); y0 = row * 64; c = 168 + R.randint(-12, 10)
        d.rectangle([x0 + 2, y0 + 2, x0 + 126, y0 + 62], fill=(c, c - 4, c - 12))
a = np.array(im, np.float32) + noise(W, W, 2, 8)[..., None] + noise(W, W, 30, 16)[..., None]
# vertical rain stains
for i in range(40):
    x = R.randint(0, W - 1); w = R.randint(2, 10); L = R.randint(60, 300)
    a[:L, x:x + w] *= np.linspace(0.8, 1.0, L)[:, None, None]
save(a, 'concrete.png')
# fachwerk facade with windows: 512x512 = one house front (8 m x 8 m, 2 floors)
def fachwerk(seed, plaster):
    r = random.Random(seed)
    im = Image.new('RGB', (W, W), plaster); em = Image.new('RGB', (W, W), (0, 0, 0))
    d = ImageDraw.Draw(im); e = ImageDraw.Draw(em); T = (58, 36, 26); bw = 14
    for y in (0, 250, 498): d.rectangle([0, y, W, y + bw], fill=T)
    for x in (0, 128, 256, 384, 498): d.rectangle([x, 0, x + bw, W], fill=T)
    for fy in (0, 250):
        for cx in (0, 128, 256, 384):
            kind = r.choice(['win', 'win', 'brace', 'x'])
            if kind == 'win':
                x0, y0 = cx + 30, fy + 60; lit = r.random() < 0.65
                d.rectangle([x0 - 8, y0 - 8, x0 + 82, y0 + 128], fill=T)
                gc = r.choice([(255, 196, 110), (255, 176, 90), (255, 214, 140)]) if lit else (40, 50, 78)
                d.rectangle([x0, y0, x0 + 74, y0 + 120], fill=gc)
                if lit: e.rectangle([x0, y0, x0 + 74, y0 + 120], fill=tuple(int(v * 0.95) for v in gc))
                d.rectangle([x0 + 34, y0, x0 + 40, y0 + 120], fill=T); d.rectangle([x0, y0 + 56, x0 + 74, y0 + 62], fill=T)
                # flower box
                d.rectangle([x0 - 6, y0 + 124, x0 + 80, y0 + 140], fill=(120, 60, 40))
                for k in range(6): d.ellipse([x0 - 4 + k * 14, y0 + 112, x0 + 10 + k * 14, y0 + 126], fill=r.choice([(200, 40, 50), (230, 80, 90), (60, 120, 60)]))
            elif kind == 'brace':
                d.line([cx + 7, fy + 245, cx + 135, fy + 7], fill=T, width=bw)
            else:
                d.line([cx + 7, fy + 7, cx + 135, fy + 245], fill=T, width=bw); d.line([cx + 7, fy + 245, cx + 135, fy + 7], fill=T, width=bw)
    a = np.array(im, np.float32) + noise(W, W, 2, 6)[..., None]
    return a, np.array(em)
for i, pl in enumerate([(236, 222, 196), (232, 206, 170), (226, 214, 200), (240, 200, 160)]):
    a, e = fachwerk(10 + i, pl); save(a, f'fw{i}.png'); save(e, f'fw{i}_e.png')
# roof tiles
im = Image.new('RGB', (256, 256), (96, 38, 30)); d = ImageDraw.Draw(im)
for row in range(16):
    for k in range(-1, 9):
        x0 = k * 32 + (16 if row % 2 else 0); c = R.randint(-14, 14)
        d.rounded_rectangle([x0 + 1, row * 16, x0 + 31, row * 16 + 18], 6, fill=(128 + c, 50 + c // 2, 38))
a = np.array(im, np.float32) + noise(256, 256, 2, 8)[..., None]; save(a, 'roof.png')
# prison windows (bars painted) lit/dark 128x192
for name, gc, em in [('pwin_lit', (255, 190, 105), True), ('pwin_dark', (28, 36, 60), False)]:
    im = Image.new('RGB', (128, 192), (70, 64, 60)); d = ImageDraw.Draw(im); e = Image.new('RGB', (128, 192)); ed = ImageDraw.Draw(e)
    d.rectangle([10, 10, 118, 182], fill=gc)
    if em: ed.rectangle([10, 10, 118, 182], fill=gc)
    for x in range(22, 118, 22): d.rectangle([x - 3, 10, x + 3, 182], fill=(25, 25, 30)); ed.rectangle([x - 3, 10, x + 3, 182], fill=(0, 0, 0))
    for y in (60, 130): d.rectangle([10, y - 3, 118, y + 3], fill=(25, 25, 30)); ed.rectangle([10, y - 3, 118, y + 3], fill=(0, 0, 0))
    im.save(name + '.png'); e.save(name + '_e.png')
# JVA sign
im = Image.new('RGB', (1024, 340), (238, 238, 232)); d = ImageDraw.Draw(im)
d.rectangle([0, 0, 1023, 339], outline=(30, 60, 120), width=22)
f = font(170); tw = d.textlength('JVA', font=f); d.text(((1024 - tw) / 2, 30), 'JVA', font=f, fill=(25, 45, 95))
f2 = font(58, 'ExtraBold'); t2 = 'JUSTIZVOLLZUGSANSTALT'; tw = d.textlength(t2, font=f2); d.text(((1024 - tw) / 2, 228), t2, font=f2, fill=(25, 45, 95))
im.save('sign.png')
# grass
a = np.zeros((512, 512, 3), np.float32); n = noise(512, 512, 2, 30) + noise(512, 512, 24, 30)
a[..., 0] = 70 + n * 0.5; a[..., 1] = 112 + n; a[..., 2] = 62 + n * 0.4; save(a, 'grass.png')
# road (asphalt/cobble)
im = Image.new('RGB', (256, 256), (88, 84, 82)); d = ImageDraw.Draw(im)
for row in range(16):
    for k in range(-1, 9):
        x0 = k * 32 + (16 if row % 2 else 0); c = 100 + R.randint(-16, 16)
        d.rounded_rectangle([x0 + 2, row * 16 + 2, x0 + 30, row * 16 + 14], 5, fill=(c, c - 3, c - 6))
a = np.array(im, np.float32) + noise(256, 256, 2, 6)[..., None]; save(a, 'cobble.png')
# moon
s = 512; y, x = np.mgrid[0:s, 0:s] / s * 2 - 1; r = np.sqrt(x * x + y * y)
m = np.zeros((s, s, 4), np.float32)
disk = np.clip((0.62 - r) * 60, 0, 1); glow = np.exp(-((r / 0.62) ** 2) * 2.2) * 0.55
cr = noise(s, s, 30, 1.0)
m[..., 0] = 255; m[..., 1] = 246; m[..., 2] = 222
shade = 1 - 0.12 * np.clip(cr, 0, 1) * disk
m[..., :3] *= np.where(disk > 0, shade, 1)[..., None]
m[..., 3] = np.clip(disk + glow * (1 - disk), 0, 1) * 255
Image.fromarray(m.astype(np.uint8), 'RGBA').save('moon.png')
# soft glow sprite
g = np.exp(-(r ** 2) * 4.0); gg = np.zeros((s, s, 4), np.uint8); gg[..., :3] = 255; gg[..., 3] = (g * 255).astype(np.uint8)
Image.fromarray(gg, 'RGBA').save('glow.png')
print('textures ok')
# cell interior seen through the escape window (0.95 x 1.4 m -> 190x280 px)
w, h = 190, 280; y, x = np.mgrid[0:h, 0:w]
lamp = np.exp(-(((x-140)/90.0)**2 + ((y-40)/110.0)**2))
a = np.zeros((h, w, 3), np.float32); a[..., 0] = 28 + 120*lamp; a[..., 1] = 18 + 72*lamp; a[..., 2] = 12 + 34*lamp
im = Image.fromarray(a.clip(0, 255).astype(np.uint8)); d = ImageDraw.Draw(im)
d.rectangle([12, 150, 120, 170], fill=(70, 46, 30)); d.rectangle([12, 138, 120, 152], fill=(170, 160, 150))   # bunk
d.rectangle([12, 168, 18, 280], fill=(40, 30, 24)); d.rectangle([114, 168, 120, 280], fill=(40, 30, 24))
d.rectangle([12, 70, 18, 150], fill=(40, 30, 24)); d.rectangle([114, 70, 120, 150], fill=(40, 30, 24))
d.rectangle([12, 66, 120, 74], fill=(60, 40, 28))
d.ellipse([132, 22, 152, 42], fill=(255, 230, 170))                                                           # bulb
d.rectangle([140, 0, 143, 24], fill=(30, 22, 18))
d.rectangle([150, 120, 182, 168], fill=(200, 190, 160)); d.ellipse([154, 140, 166, 152], outline=(40, 40, 40), width=2); d.ellipse([168, 140, 180, 152], outline=(40, 40, 40), width=2)  # bike poster
for k in range(0, 40, 9): d.line([28 + k, 90, 28 + k, 120], fill=(120, 110, 100), width=2)                   # tally marks
d.line([24, 112, 70, 96], fill=(120, 110, 100), width=2)
im.save('cell.png'); print('cell ok')
