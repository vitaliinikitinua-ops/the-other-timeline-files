# day textures (shared): python3 tex_day.py -> tx/*.png
import numpy as np, random, os
from PIL import Image, ImageDraw, ImageFont
FONT = os.environ.get('CAP_FONT', os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'fonts', 'Montserrat.ttf'))
os.makedirs('tx', exist_ok=True)
rng = np.random.default_rng(5); R = random.Random(5)
def font(sz, w='Black'):
    f = ImageFont.truetype(FONT, sz); f.set_variation_by_name(w); return f
def noise(h, w, k=6, amp=18):
    n = rng.standard_normal((h//k+2, w//k+2))
    n = np.array(Image.fromarray(((n*40)+128).clip(0, 255).astype(np.uint8)).resize((w, h), Image.BICUBIC), np.float32)-128
    return n/40*amp
def save(a, name): Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).save('tx/'+name)
W = 512
# bright lawn
a = np.zeros((W, W, 3), np.float32); n = noise(W, W, 2, 22)+noise(W, W, 30, 18)
a[..., 0] = 96+n*0.5; a[..., 1] = 160+n; a[..., 2] = 70+n*0.4
# mowing stripes
for y in range(W): a[y, :, 1] += 10 if (y//64) % 2 else -6
save(a, 'lawn.png')
# asphalt
a = np.full((W, W, 3), 92, np.float32)+noise(W, W, 1, 10)[..., None]+noise(W, W, 20, 8)[..., None]; a[..., 2] += 4; save(a, 'asphalt.png')
# sidewalk pavers (grey/red pattern)
im = Image.new('RGB', (W, W), (150, 146, 140)); d = ImageDraw.Draw(im)
for row in range(8):
    for k in range(-1, 9):
        x0 = k*64+(32 if row % 2 else 0); c = 178+R.randint(-12, 8)
        d.rectangle([x0+2, row*64+2, x0+62, row*64+62], fill=(c, c-6, c-14))
a = np.array(im, np.float32)+noise(W, W, 2, 6)[..., None]; save(a, 'pavers.png')
# white render plaster
a = np.full((W, W, 3), 236, np.float32)+noise(W, W, 2, 5)[..., None]+noise(W, W, 40, 6)[..., None]; a[..., 2] -= 6; save(a, 'render.png')
# fachwerk plain (timbers only): 512 = 8 m wide x 8 m tall (2 floors)
def fw_plain(plaster, name):
    im = Image.new('RGB', (W, W), plaster); d = ImageDraw.Draw(im); T = (78, 46, 30); bw = 14
    for y in (0, 250, 498): d.rectangle([0, y, W, y+bw], fill=T)
    for x in (0, 128, 256, 384, 498): d.rectangle([x, 0, x+bw, W], fill=T)
    for fy in (0, 250):
        for cx in (0, 384):
            d.line([cx+7, fy+245, cx+135, fy+7], fill=T, width=bw)
        d.line([128+7, fy+180, 128+40, fy+7], fill=T, width=10); d.line([384-7, fy+180, 384-40, fy+7], fill=T, width=10)
    a = np.array(im, np.float32)+noise(W, W, 2, 5)[..., None]; save(a, name)
fw_plain((240, 228, 204), 'fwp0.png'); fw_plain((238, 214, 184), 'fwp1.png'); fw_plain((226, 232, 214), 'fwp2.png')
# roof tiles red and anthracite
for name, base in (('roof_red.png', (150, 62, 44)), ('roof_dark.png', (64, 66, 74))):
    im = Image.new('RGB', (256, 256), tuple(int(v*0.7) for v in base)); d = ImageDraw.Draw(im)
    for row in range(16):
        for k in range(-1, 9):
            x0 = k*32+(16 if row % 2 else 0); c = R.randint(-12, 12)
            d.rounded_rectangle([x0+1, row*16, x0+31, row*16+18], 6, fill=tuple(max(0, v+c) for v in base))
    a = np.array(im, np.float32)+noise(256, 256, 2, 7)[..., None]; save(a, name)
# hedge leaves
a = np.zeros((256, 256, 3), np.float32); n = noise(256, 256, 1, 40)+noise(256, 256, 6, 30)
a[..., 0] = 50+n*0.4; a[..., 1] = 105+n; a[..., 2] = 45+n*0.3; save(a, 'hedge.png')
# lace curtain (RGBA)
s = 256; y, x = np.mgrid[0:s, 0:s]
pat = 0.55+0.25*np.sin(x/6.0)*np.sin(y/6.0)+0.2*(((x//16+y//16) % 2) == 0)
img = np.zeros((s, s, 4), np.uint8); img[..., :3] = 250; img[..., 3] = (np.clip(pat, 0, 1)*235).astype(np.uint8)
img[:, :, 3][y > s-14] = 255
Image.fromarray(img, 'RGBA').save('tx/lace.png')
# room interior behind windows (warm dim)
s = 256; y, x = np.mgrid[0:s, 0:s]
a = np.zeros((s, s, 3), np.float32); g = np.exp(-(((x-80)/120.0)**2+((y-60)/140.0)**2))
a[..., 0] = 60+90*g; a[..., 1] = 48+70*g; a[..., 2] = 42+50*g
im = Image.fromarray(a.astype(np.uint8)); d = ImageDraw.Draw(im)
d.rectangle([150, 40, 230, 110], fill=(170, 140, 90)); d.rectangle([158, 48, 222, 102], fill=(110, 150, 170))   # picture
d.ellipse([30, 0, 70, 40], fill=(255, 230, 170))   # lamp
d.rectangle([0, 200, 256, 256], fill=(90, 60, 40))   # furniture
im.save('tx/room.png')
# glass container sign
im = Image.new('RGB', (768, 512), (250, 250, 246)); d = ImageDraw.Draw(im)
d.rectangle([0, 0, 767, 511], outline=(30, 90, 50), width=18)
d.rectangle([18, 18, 749, 130], fill=(30, 110, 60))
f = font(78); t = 'ALTGLAS'; d.text(((768-d.textlength(t, font=f))/2, 28), t, font=f, fill=(255, 255, 255))
f2 = font(52, 'ExtraBold'); f3 = font(66)
d.text((60, 165), 'Einwurfzeiten:', font=f2, fill=(30, 30, 30))
t = 'Mo - Sa  7 - 20 Uhr'; d.text(((768-d.textlength(t, font=f3))/2, 250), t, font=f3, fill=(20, 20, 20))
d.rectangle([40, 360, 728, 470], fill=(210, 40, 40))
t = 'SONNTAGS NICHT!'; f4 = font(64); d.text(((768-d.textlength(t, font=f4))/2, 378), t, font=f4, fill=(255, 255, 255))
im.save('tx/glas_sign.png')
# shop sign + closed sign
im = Image.new('RGB', (1024, 200), (40, 70, 120)); d = ImageDraw.Draw(im)
f = font(120); t = 'BÄCKEREI'; d.text(((1024-d.textlength(t, font=f))/2, 18), t, font=f, fill=(255, 226, 150)); im.save('tx/shop_sign.png')
im = Image.new('RGB', (512, 256), (250, 246, 236)); d = ImageDraw.Draw(im)
d.rectangle([0, 0, 511, 255], outline=(180, 30, 30), width=16)
f = font(92); t = 'GESCHLOSSEN'; f = font(70); d.text(((512-d.textlength(t, font=f))/2, 50), t, font=f, fill=(190, 30, 30))
f2 = font(40, 'Bold'); t = 'Sonntag Ruhetag'; d.text(((512-d.textlength(t, font=f2))/2, 160), t, font=f2, fill=(40, 40, 40)); im.save('tx/closed.png')
# moving van text
im = Image.new('RGB', (1024, 384), (246, 246, 242)); d = ImageDraw.Draw(im)
d.rectangle([0, 270, 1024, 384], fill=(232, 120, 40))
f = font(130); t = 'UMZÜGE'; d.text(((1024-d.textlength(t, font=f))/2, 60), t, font=f, fill=(232, 120, 40))
im.save('tx/van.png')
# street name sign
im = Image.new('RGB', (512, 128), (250, 250, 250)); d = ImageDraw.Draw(im)
d.rectangle([0, 0, 511, 127], outline=(20, 20, 20), width=10); f = font(70, 'Bold'); t = 'Sonnenweg'
d.text(((512-d.textlength(t, font=f))/2, 14), t, font=f, fill=(20, 20, 20)); im.save('tx/street_sign.png')
print('day textures ok')
