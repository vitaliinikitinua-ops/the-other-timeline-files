"""EP02 drawing kit: characters, outfits, sets and props in The Other Timeline style.
Everything is drawn at 2x and downsampled for clean edges. Static pieces are cached."""
import functools
from common import *

CAVEAT = "/usr/share/fonts/truetype/google-fonts/ofl/caveat/Caveat[wght].ttf"
SKIN2 = (232, 196, 160)
SKIN3 = (196, 150, 112)
GREY = (150, 158, 172)
WHITE = (255, 255, 255)
PAPER = (247, 240, 222)
WOOD = (92, 64, 48)
S2 = 2


def canvas(w, h):
    img = Image.new("RGBA", (int(w * S2), int(h * S2)), (0, 0, 0, 0))
    return img, ImageDraw.Draw(img)


def down(img):
    return img.resize((img.width // S2, img.height // S2), Image.LANCZOS)


def rr(d, box, r, fill=None, outline=None, width=0):
    d.rounded_rectangle([v * S2 for v in box], int(r * S2), fill=fill, outline=outline, width=int(width * S2))


def el(d, box, fill=None, outline=None, width=0):
    d.ellipse([v * S2 for v in box], fill=fill, outline=outline, width=int(width * S2))


def poly(d, pts, fill):
    d.polygon([(x * S2, y * S2) for x, y in pts], fill=fill)


def ln(d, pts, fill, width):
    d.line([(x * S2, y * S2) for x, y in pts], fill=fill, width=int(width * S2), joint="curve")


def txt(d, xy, s, f, fill, anchor="la"):
    d.text((xy[0] * S2, xy[1] * S2), s, font=f, fill=fill, anchor=anchor)


def F(path, size, var=None):
    return font(path, int(size * S2), var)


# ------------------------------------------------------------------ characters
@functools.lru_cache(maxsize=64)
def you(size=300, outfit="hoodie", eyes_open=1.0, look=(0, 0), arm="down"):
    """'You' waist-up: channel head (you_head, unchanged) + hoodie torso + arms + outfit layer.
    outfit: hoodie | baker | star | walter | pajama.  arm: down | wave | up | phone | point | write."""
    head = you_head(size, eyes_open=eyes_open, look=look)
    W_, H_ = int(size * 1.9), int(size * 2.45)
    img = Image.new("RGBA", (W_, H_), (0, 0, 0, 0))
    cx = W_ // 2
    top = int(size * 0.15)
    body, d = canvas(W_ / S2 * S2 / S2, H_ / S2 * S2 / S2)  # same size, 2x
    body = Image.new("RGBA", (W_ * S2, H_ * S2), (0, 0, 0, 0)); d = ImageDraw.Draw(body)
    ty = top + size * 1.12           # torso top
    tw = size * 0.88
    hood_col = AMBER
    if outfit == "pajama":
        hood_col = (120, 170, 220)
    # arms behind torso
    sh_l, sh_r = (cx - tw / 2 + size * 0.06, ty + size * 0.12), (cx + tw / 2 - size * 0.06, ty + size * 0.12)
    aw = size * 0.17
    sleeve = {"star": CORAL, "walter": (120, 128, 140), "baker": WHITE}.get(outfit, hood_col)
    hands = []
    def arm_to(sh, end):
        ln(d, [sh, end], sleeve + (255,), aw)
        hands.append(end)
    if arm == "down":
        arm_to(sh_l, (sh_l[0] - size * 0.08, ty + size * 0.72)); arm_to(sh_r, (sh_r[0] + size * 0.08, ty + size * 0.72))
    elif arm == "wave":
        arm_to(sh_l, (sh_l[0] - size * 0.08, ty + size * 0.72)); arm_to(sh_r, (sh_r[0] + size * 0.42, ty - size * 0.42))
    elif arm == "up":
        arm_to(sh_l, (sh_l[0] - size * 0.42, ty - size * 0.5)); arm_to(sh_r, (sh_r[0] + size * 0.42, ty - size * 0.5))
    elif arm == "phone":
        arm_to(sh_l, (sh_l[0] - size * 0.08, ty + size * 0.72)); arm_to(sh_r, (cx + size * 0.36, ty - size * 0.38))
    elif arm == "point":
        arm_to(sh_l, (sh_l[0] - size * 0.08, ty + size * 0.72)); arm_to(sh_r, (sh_r[0] + size * 0.6, ty + size * 0.05))
    elif arm == "write":
        arm_to(sh_l, (cx - size * 0.15, ty + size * 0.55)); arm_to(sh_r, (cx + size * 0.25, ty + size * 0.6))
    # torso
    rr(d, (cx - tw / 2, ty, cx + tw / 2, ty + size * 1.1), size * 0.26, fill=hood_col + (255,))
    rr(d, (cx - tw / 2, ty, cx + tw / 2, ty + size * 1.1), size * 0.26, outline=(214, 140, 40, 255) if outfit != "pajama" else (80, 120, 170, 255), width=4)
    if outfit == "pajama":
        for k in range(5):
            el(d, (cx - tw / 3 + k * tw / 6 - 6, ty + size * 0.4 + (k % 2) * 40, cx - tw / 3 + k * tw / 6 + 6, ty + size * 0.4 + (k % 2) * 40 + 12), fill=CREAM + (200,))
    else:
        # hoodie pocket
        rr(d, (cx - tw * 0.3, ty + size * 0.55, cx + tw * 0.3, ty + size * 0.85), size * 0.08, outline=(214, 140, 40, 255), width=4)
    if outfit == "baker":
        rr(d, (cx - tw * 0.36, ty + size * 0.05, cx + tw * 0.36, ty + size * 1.1), size * 0.1, fill=(250, 248, 240, 255))
        ln(d, [(cx - tw * 0.36, ty + size * 0.1), (cx - tw * 0.2, ty - size * 0.02)], (250, 248, 240, 255), 10)
        ln(d, [(cx + tw * 0.36, ty + size * 0.1), (cx + tw * 0.2, ty - size * 0.02)], (250, 248, 240, 255), 10)
        for fx, fy, fr in ((-0.12, 0.45, 30), (0.15, 0.7, 22), (-0.05, 0.85, 26)):
            el(d, (cx + tw * fx - fr, ty + size * fy - fr * 0.6, cx + tw * fx + fr, ty + size * fy + fr * 0.6), fill=(225, 220, 205, 255))
    if outfit == "star":
        rr(d, (cx - tw / 2, ty, cx + tw / 2, ty + size * 1.1), size * 0.26, fill=CORAL + (255,))
        poly(d, [(cx - tw * 0.18, ty), (cx, ty + size * 0.5), (cx + tw * 0.18, ty)], AMBER + (255,))
        for k in range(14):
            sx = cx - tw * 0.4 + (k * 37 % int(tw * 0.8)); sy = ty + size * 0.2 + (k * 53 % int(size * 0.8))
            el(d, (sx - 4, sy - 4, sx + 4, sy + 4), fill=(255, 240, 200, 230))
    if outfit == "walter":
        rr(d, (cx - tw / 2, ty, cx + tw / 2, ty + size * 1.1), size * 0.26, fill=(120, 128, 140, 255))
        poly(d, [(cx - tw * 0.16, ty), (cx, ty + size * 0.55), (cx + tw * 0.16, ty)], (238, 232, 218, 255))
        for k in range(4):
            el(d, (cx - 7, ty + size * (0.62 + k * 0.12) - 7, cx + 7, ty + size * (0.62 + k * 0.12) + 7), fill=(70, 74, 84, 255))
    for hx, hy in hands:
        el(d, (hx - size * 0.1, hy - size * 0.1, hx + size * 0.1, hy + size * 0.1), fill=CREAM + (255,), outline=(200, 185, 160, 255), width=2)
    if arm == "phone":
        hx, hy = hands[-1]
        rr(d, (hx - size * 0.07, hy - size * 0.3, hx + size * 0.09, hy + size * 0.02), size * 0.03, fill=(30, 32, 40, 255))
    img.alpha_composite(down(body))
    img.alpha_composite(head, (cx - head.width // 2, top))
    # accessories on top of head
    acc, d = canvas(W_, H_)
    hx0 = cx - size / 2
    if outfit == "baker":
        el(d, (cx - size * 0.32, top - size * 0.22, cx - size * 0.02, top + size * 0.08), fill=(252, 250, 244, 255))
        el(d, (cx - size * 0.12, top - size * 0.3, cx + size * 0.18, top + size * 0.02), fill=(252, 250, 244, 255))
        el(d, (cx + size * 0.04, top - size * 0.2, cx + size * 0.34, top + size * 0.1), fill=(252, 250, 244, 255))
        rr(d, (cx - size * 0.3, top - size * 0.02, cx + size * 0.32, top + size * 0.14), 10, fill=(240, 236, 226, 255))
    if outfit == "star":
        ey = top + size * 1.35 * 0.35
        for ex in (0.37, 0.63):
            rr(d, (hx0 + size * ex - size * 0.12, ey - size * 0.08, hx0 + size * ex + size * 0.12, ey + size * 0.08), size * 0.05, fill=(20, 20, 30, 245))
        ln(d, [(hx0 + size * 0.49, ey - size * 0.02), (hx0 + size * 0.51, ey - size * 0.02)], (20, 20, 30, 255), 8)
        for k, (sx, sy) in enumerate(((0.2, 0.1), (0.85, 0.05), (0.9, 0.5))):
            star(d, hx0 + size * sx, top + size * sy, size * 0.06, AMBER + (255,))
    if outfit == "walter":
        ey = top + size * 1.35 * 0.35
        for ex in (0.37, 0.63):
            el(d, (hx0 + size * ex - size * 0.11, ey - size * 0.1, hx0 + size * ex + size * 0.11, ey + size * 0.1), outline=(60, 60, 70, 255), width=5)
        ln(d, [(hx0 + size * 0.47, ey), (hx0 + size * 0.53, ey)], (60, 60, 70, 255), 5)
    img.alpha_composite(down(acc))
    return img


def star(d, x, y, r, fill):
    pts = []
    for k in range(10):
        a = -math.pi / 2 + k * math.pi / 5
        rad = r if k % 2 == 0 else r * 0.45
        pts.append((x + rad * math.cos(a), y + rad * math.sin(a)))
    poly(d, pts, fill)


@functools.lru_cache(maxsize=64)
def person(size=260, skin=CREAM, hair=(70, 48, 36), style="short", shirt=TEAL, glasses=False, eyes_open=1.0, look=(0, 0)):
    """Secondary characters: round head, hair shape, the channel's eye style, simple shirt."""
    W_, H_ = int(size * 1.6), int(size * 2.1)
    img, d = canvas(W_, H_)
    cx = W_ / 2; hy = size * 0.2; hr = size * 0.42
    # body
    rr(d, (cx - size * 0.42, hy + hr * 2 - size * 0.08, cx + size * 0.42, H_), size * 0.24, fill=shirt + (255,))
    # hair back
    if style == "bun":
        el(d, (cx - size * 0.16, hy - size * 0.2, cx + size * 0.16, hy + size * 0.08), fill=hair + (255,))
    if style in ("long", "pony"):
        rr(d, (cx - hr * 1.08, hy + hr * 0.2, cx + hr * 1.08, hy + hr * 2.3), hr * 0.5, fill=hair + (255,))
    el(d, (cx - hr, hy, cx + hr, hy + hr * 2), fill=skin + (255,), outline=INK + (255,), width=3)
    # hair front
    if style in ("short", "bun", "long", "pony", "kid"):
        d.chord([(cx - hr) * S2, hy * S2, (cx + hr) * S2, (hy + hr * 1.3) * S2], 180, 360, fill=hair + (255,))
        if style == "kid":
            poly(d, [(cx - hr * 0.2, hy + 2), (cx + hr * 0.1, hy - hr * 0.35), (cx + hr * 0.25, hy + 4)], hair + (255,))
    if style == "bald":
        for sx in (-1, 1):
            el(d, (cx + sx * hr * 0.95 - hr * 0.22, hy + hr * 0.55, cx + sx * hr * 0.95 + hr * 0.22, hy + hr * 1.05), fill=(225, 225, 230, 255))
    # eyes
    for ex in (-0.34, 0.34):
        x, y = cx + ex * hr, hy + hr * 1.05
        rx, ry = hr * 0.2, hr * 0.17 * max(0.08, eyes_open)
        el(d, (x - rx, y - ry, x + rx, y + ry), fill=WHITE + (255,), outline=INK + (255,), width=2.5)
        if eyes_open > 0.25:
            px, py = x + look[0] * rx * 0.4, y + look[1] * ry * 0.4
            pr = rx * 0.5
            el(d, (px - pr, py - pr, px + pr, py + pr), fill=INK + (255,))
            el(d, (px + pr * 0.1, py - pr * 0.55, px + pr * 0.5, py - pr * 0.15), fill=WHITE + (255,))
        if glasses:
            el(d, (x - rx * 1.35, y - rx * 1.25, x + rx * 1.35, y + rx * 1.25), outline=(50, 50, 60, 255), width=3)
    el(d, (cx - hr * 0.62, hy + hr * 1.3, cx - hr * 0.38, hy + hr * 1.45), fill=(255, 170, 150, 110))
    el(d, (cx + hr * 0.38, hy + hr * 1.3, cx + hr * 0.62, hy + hr * 1.45), fill=(255, 170, 150, 110))
    d.arc([(cx - hr * 0.16) * S2, (hy + hr * 1.32) * S2, (cx + hr * 0.16) * S2, (hy + hr * 1.55) * S2], 20, 160, fill=INK + (255,), width=3 * S2)
    return down(img)


@functools.lru_cache(maxsize=8)
def dog(size=200):
    img, d = canvas(size * 1.6, size * 1.2)
    c = (214, 160, 92)
    rr(d, (size * 0.3, size * 0.5, size * 1.4, size * 1.05), size * 0.25, fill=c + (255,))
    el(d, (size * 0.05, size * 0.15, size * 0.65, size * 0.75), fill=c + (255,))
    el(d, (size * 0.0, size * 0.15, size * 0.2, size * 0.55), fill=(150, 100, 60, 255))
    el(d, (size * 0.5, size * 0.15, size * 0.7, size * 0.55), fill=(150, 100, 60, 255))
    el(d, (size * 0.22, size * 0.38, size * 0.32, size * 0.48), fill=INK + (255,))
    el(d, (size * 0.4, size * 0.38, size * 0.5, size * 0.48), fill=INK + (255,))
    el(d, (size * 0.3, size * 0.52, size * 0.42, size * 0.6), fill=INK + (255,))
    ln(d, [(size * 1.38, size * 0.6), (size * 1.55, size * 0.35)], c + (255,), 16)
    return down(img)


# ------------------------------------------------------------------ sets (cached full-frame backgrounds)
def soft_glow(bg, box, col, alpha):
    img, d = canvas(W, H)
    el(d, box, fill=col + (alpha,))
    bg.alpha_composite(down(img).filter(ImageFilter.GaussianBlur(30)))


def _bg(top, bottom, vig=0.55):
    return gradient_bg(top, bottom, vig)


@functools.lru_cache(maxsize=8)
def set_bedroom(mode="morning"):
    """mode: morning | night | dawn_warm"""
    wall = {"morning": ((48, 66, 102), (30, 44, 72)), "night": (NAVY2, NAVY), "dawn_warm": ((86, 74, 92), (44, 44, 70))}[mode]
    bg = _bg(*wall)
    img, d = canvas(W, H)
    # window
    wx0, wy0, wx1, wy1 = 1180, 150, 1620, 560
    sky_top, sky_bot = {"morning": ((120, 150, 170), (170, 170, 170)), "night": ((10, 16, 34), (24, 36, 66)), "dawn_warm": ((62, 120, 160), (255, 190, 120))}[mode]
    for k in range(40):
        t = k / 39
        col = tuple(int(lerp(a, b, t)) for a, b in zip(sky_top, sky_bot)) + (255,)
        rr(d, (wx0, wy0 + (wy1 - wy0) * t, wx1, wy0 + (wy1 - wy0) * (t + 0.03)), 0, fill=col)
    if mode == "night":
        el(d, (1480, 200, 1560, 280), fill=CREAM + (255,))
        for k in range(18):
            x = wx0 + 20 + (k * 97) % 400; y = wy0 + 20 + (k * 61) % 300
            el(d, (x, y, x + 5, y + 5), fill=CREAM + (220,))
    rr(d, (wx0 - 14, wy0 - 14, wx1 + 14, wy1 + 14), 10, outline=(214, 200, 180, 255), width=14)
    ln(d, [((wx0 + wx1) / 2, wy0), ((wx0 + wx1) / 2, wy1)], (214, 200, 180, 255), 10)
    ln(d, [(wx0, (wy0 + wy1) / 2), (wx1, (wy0 + wy1) / 2)], (214, 200, 180, 255), 10)
    for x0 in (wx0 - 90, wx1 + 20):
        rr(d, (x0, wy0 - 40, x0 + 70, wy1 + 80), 30, fill=CORAL + (200,))
    # floor
    rr(d, (0, 860, W, H), 0, fill=(40, 34, 44, 255))
    # bed
    rr(d, (120, 640, 980, 900), 30, fill=(70, 60, 80, 255))
    rr(d, (90, 520, 160, 900), 20, fill=WOOD + (255,))
    rr(d, (170, 600, 420, 700), 40, fill=CREAM + (255,))
    rr(d, (330, 640, 980, 840), 40, fill=TEAL + (255,))
    for k in range(5):
        ln(d, [(380 + k * 120, 660), (420 + k * 120, 830)], (40, 150, 150, 255), 6)
    # nightstand + alarm clock area
    rr(d, (1000, 700, 1180, 900), 14, fill=WOOD + (255,))
    rr(d, (1010, 740, 1170, 760), 4, fill=(70, 48, 36, 255))
    # desk lamp glow if night
    rr(d, (1620, 760, 1920, 790), 6, fill=WOOD + (255,))
    rr(d, (1650, 790, 1680, 900), 4, fill=WOOD + (255,))
    ln(d, [(1760, 760), (1760, 640), (1820, 600)], (200, 190, 170, 255), 10)
    poly(d, [(1790, 590), (1860, 570), (1870, 640), (1810, 650)], AMBER + (255,))
    bg.alpha_composite(down(img))
    if mode == "night":
        bg = fade(bg, 0.25, (5, 8, 20))
        soft_glow(bg, (1640, 520, 1920, 840), AMBER, 70)
    return bg


@functools.lru_cache(maxsize=4)
def set_kitchen(mode="day"):
    bg = _bg((58, 74, 104), (34, 46, 74)) if mode == "day" else _bg((50, 50, 70), (26, 30, 50))
    img, d = canvas(W, H)
    for x in range(0, W, 120):
        ln(d, [(x, 0), (x, 700)], (255, 255, 255, 12), 50)
    rr(d, (720, 120, 1200, 460), 10, fill=(140, 180, 200, 255) if mode == "day" else (20, 30, 60, 255))
    rr(d, (706, 106, 1214, 474), 10, outline=(214, 200, 180, 255), width=14)
    # lamp
    ln(d, [(960, 0), (960, 150)], (40, 40, 50, 255), 6)
    poly(d, [(880, 230), (1040, 230), (1000, 150), (920, 150)], AMBER + (255,))
    # table
    rr(d, (260, 700, 1660, 760), 12, fill=WOOD + (255,))
    rr(d, (300, 760, 340, 1000), 6, fill=(70, 48, 36, 255)); rr(d, (1580, 760, 1620, 1000), 6, fill=(70, 48, 36, 255))
    rr(d, (0, 980, W, H), 0, fill=(36, 30, 40, 255))
    bg.alpha_composite(down(img))
    soft_glow(bg, (700, 180, 1220, 640), AMBER, 45)
    return bg


@functools.lru_cache(maxsize=2)
def set_bus():
    bg = _bg((44, 52, 70), (24, 30, 46))
    img, d = canvas(W, H)
    for k, x0 in enumerate((120, 760, 1400)):
        rr(d, (x0, 160, x0 + 520, 600), 30, fill=(70, 90, 110, 255))
        rr(d, (x0, 160, x0 + 520, 600), 30, outline=(150, 156, 170, 255), width=14)
        for b in range(6):  # blurry city
            bx = x0 + 30 + b * 80
            rr(d, (bx, 380 - (b * 37 % 120), bx + 60, 600), 4, fill=(50, 66, 86, 255))
    rr(d, (0, 600, W, 660), 0, fill=(110, 116, 130, 255))
    rr(d, (0, 900, W, H), 0, fill=(40, 40, 50, 255))
    for x0 in (60, 1300):
        rr(d, (x0, 640, x0 + 560, 980), 40, fill=(30, 90, 120, 255))
    ln(d, [(0, 120), (W, 120)], (200, 200, 210, 255), 12)
    bg.alpha_composite(down(img))
    return bg


@functools.lru_cache(maxsize=2)
def set_bakery():
    bg = _bg((86, 62, 52), (44, 32, 34), 0.5)
    img, d = canvas(W, H)
    # shelves with bread
    for row, y in enumerate((170, 330, 490)):
        rr(d, (80, y + 70, 860, y + 90), 4, fill=(70, 48, 36, 255))
        for k in range(6):
            x = 110 + k * 125 + (row % 2) * 30
            el(d, (x, y + 10, x + 100, y + 72), fill=(214, 150, 70, 255), outline=(160, 100, 40, 255), width=4)
            for s in range(3):
                ln(d, [(x + 25 + s * 22, y + 25), (x + 35 + s * 22, y + 55)], (240, 200, 140, 255), 4)
    # window with dark pre-dawn street + queue silhouettes
    rr(d, (1080, 140, 1820, 620), 14, fill=(20, 30, 56, 255))
    rr(d, (1066, 126, 1834, 634), 14, outline=(214, 200, 180, 255), width=14)
    txt(d, (1450, 200), "BAKERY", F(ANTON, 70), AMBER + (90,), "mm")
    # oven
    rr(d, (40, 640, 560, 980), 20, fill=(60, 60, 70, 255))
    rr(d, (90, 690, 510, 900), 14, fill=(255, 140, 60, 255))
    # counter
    rr(d, (560, 740, W, 1080), 10, fill=(120, 80, 56, 255))
    rr(d, (560, 720, W, 760), 8, fill=(230, 220, 200, 255))
    bg.alpha_composite(down(img))
    soft_glow(bg, (20, 600, 580, 1000), AMBER, 50)
    return bg


def queue_silhouettes(canvas_img, t, count=7, x0=1110, x1=1790, y=620, col=(10, 14, 30)):
    img, d = canvas(W, H)
    for k in range(count):
        x = x0 + (x1 - x0) * k / max(1, count - 1) + math.sin(t * 1.5 + k) * 4
        h = 210 + (k * 31) % 60
        el(d, (x - 34, y - h, x + 34, y - h + 68), fill=col + (255,))
        rr(d, (x - 46, y - h + 60, x + 46, y), 30, fill=col + (255,))
    canvas_img.alpha_composite(down(img))


@functools.lru_cache(maxsize=2)
def set_stage():
    bg = _bg((30, 18, 48), (8, 8, 20), 0.6)
    img, d = canvas(W, H)
    for k, x in enumerate((300, 760, 1160, 1620)):
        poly(d, [(x - 20, 0), (x + 20, 0), (x + 260 - k * 120, 1080), (x - 260 - k * 40, 1080)], ((255, 181, 71) if k % 2 else (62, 199, 194)) + (38,))
    rr(d, (0, 760, W, 820), 0, fill=(40, 30, 60, 255))
    bg.alpha_composite(down(img))
    return bg


def crowd(canvas_img, t, y=1080, rows=3, phones=True):
    img, d = canvas(W, H)
    rng = random.Random(7)
    for r in range(rows):
        yy = y - r * 70 + 40
        for k in range(26):
            x = k * 78 + (r * 37) % 78 + rng.uniform(-10, 10)
            bob = math.sin(t * 6 + k * 1.3 + r) * 10
            col = (12 + r * 6, 10 + r * 5, 24 + r * 8, 255)
            el(d, (x - 30, yy - 200 + bob, x + 30, yy - 140 + bob), fill=col)
            rr(d, (x - 40, yy - 150 + bob, x + 40, yy + 40), 26, fill=col)
            if phones and (k + r) % 3 == 0:
                a = int(160 + 90 * math.sin(t * 3 + k))
                rr(d, (x + 14, yy - 260 + bob, x + 36, yy - 222 + bob), 4, fill=(255, 250, 220, max(0, a)))
    canvas_img.alpha_composite(down(img))


@functools.lru_cache(maxsize=2)
def set_walter():
    bg = _bg((70, 74, 86), (40, 42, 52), 0.55)
    img, d = canvas(W, H)
    for x in range(0, W, 90):
        ln(d, [(x, 0), (x, 860)], (255, 255, 255, 10), 30)
    # window grey day
    rr(d, (120, 160, 520, 560), 8, fill=(150, 160, 170, 255))
    rr(d, (106, 146, 534, 574), 8, outline=(200, 190, 170, 255), width=14)
    # mirror (oval)
    el(d, (1460, 170, 1760, 560), fill=(120, 150, 170, 255), outline=(190, 150, 80, 255), width=14)
    # wall clock placeholder frame (hands animated elsewhere)
    el(d, (820, 120, 1100, 400), fill=CREAM + (255,), outline=WOOD + (255,), width=16)
    # armchair
    rr(d, (560, 520, 1060, 920), 80, fill=(130, 70, 60, 255))
    rr(d, (520, 640, 620, 940), 40, fill=(110, 58, 50, 255)); rr(d, (1000, 640, 1100, 940), 40, fill=(110, 58, 50, 255))
    # side table with old phone
    rr(d, (1180, 700, 1420, 730), 6, fill=WOOD + (255,)); rr(d, (1280, 730, 1320, 960), 4, fill=WOOD + (255,))
    rr(d, (1220, 640, 1380, 700), 18, fill=(40, 44, 52, 255))
    rr(d, (1210, 620, 1390, 650), 14, fill=(30, 32, 40, 255))
    rr(d, (0, 940, W, H), 0, fill=(56, 46, 44, 255))
    bg.alpha_composite(down(img))
    return bg


def wall_clock(canvas_img, t, cx=960, cy=260, r=124, speed=1.0):
    img, d = canvas(W, H)
    for k in range(12):
        a = k * math.pi / 6
        ln(d, [(cx + math.cos(a) * r * 0.82, cy + math.sin(a) * r * 0.82), (cx + math.cos(a) * r * 0.95, cy + math.sin(a) * r * 0.95)], INK + (255,), 6)
    am = -math.pi / 2 + t * speed * 0.6
    ah = -math.pi / 2 + t * speed * 0.05 + 1.0
    ln(d, [(cx, cy), (cx + math.cos(ah) * r * 0.5, cy + math.sin(ah) * r * 0.5)], INK + (255,), 10)
    ln(d, [(cx, cy), (cx + math.cos(am) * r * 0.8, cy + math.sin(am) * r * 0.8)], INK + (255,), 6)
    sec = -math.pi / 2 + math.floor(t * 1) * math.pi / 30
    ln(d, [(cx, cy), (cx + math.cos(sec) * r * 0.85, cy + math.sin(sec) * r * 0.85)], CORAL + (255,), 3)
    el(d, (cx - 10, cy - 10, cx + 10, cy + 10), fill=INK + (255,))
    canvas_img.alpha_composite(down(img))


@functools.lru_cache(maxsize=2)
def set_desk():
    """Top-down desk for note close-ups."""
    bg = _bg((70, 50, 40), (34, 24, 22), 0.75)
    img, d = canvas(W, H)
    for y in range(0, H, 46):
        ln(d, [(0, y), (W, y + 30)], (255, 255, 255, 8), 4)
    rr(d, (1500, 700, 1820, 760), 30, fill=(40, 120, 140, 255))  # pen-ish
    bg.alpha_composite(down(img))
    soft_glow(bg, (1320, -200, 2200, 560), AMBER, 60)
    return bg


@functools.lru_cache(maxsize=2)
def set_space():
    bg = _bg((14, 22, 44), (4, 6, 14), 0.7)
    img, d = canvas(W, H)
    rng = random.Random(4)
    for _ in range(260):
        x, y, r = rng.uniform(0, W), rng.uniform(0, H), rng.uniform(1, 3)
        el(d, (x - r, y - r, x + r, y + r), fill=CREAM + (rng.randint(80, 220),))
    bg.alpha_composite(down(img))
    return bg


@functools.lru_cache(maxsize=1)
def globe(r=330):
    img, d = canvas(r * 2 + 80, r * 2 + 80)
    c = r + 40
    el(d, (c - r, c - r, c + r, c + r), fill=(30, 90, 140, 255))
    for (dx, dy, rx, ry) in ((-0.3, -0.25, 0.32, 0.22), (0.25, -0.05, 0.28, 0.35), (-0.15, 0.35, 0.22, 0.18), (0.45, 0.45, 0.15, 0.12)):
        el(d, (c + (dx - rx) * r, c + (dy - ry) * r, c + (dx + rx) * r, c + (dy + ry) * r), fill=(70, 160, 120, 255))
    el(d, (c - r, c - r, c + r, c + r), outline=TEAL + (255,), width=6)
    g, pad = glow(down(img), 24, 0.7)
    return g


# ------------------------------------------------------------------ props
def alarm_clock(time_str="7:00", size=1.0, ring=0.0, t=0.0):
    w, h = int(420 * size), int(360 * size)
    img, d = canvas(w, h)
    s = size
    for sx in (-1, 1):
        el(d, (w / 2 + sx * 130 * s - 50 * s, 10 * s, w / 2 + sx * 130 * s + 50 * s, 90 * s), fill=CORAL + (255,))
    rr(d, (40 * s, 50 * s, w - 40 * s, h - 40 * s), 70 * s, fill=CORAL + (255,))
    rr(d, (80 * s, 100 * s, w - 80 * s, h - 90 * s), 40 * s, fill=(20, 24, 34, 255))
    txt(d, (w / 2, (h - 10 * s) / 2 + 5 * s), time_str, F(ANTON, 110 * s), AMBER + (255,), "mm")
    for sx in (-1, 1):
        ln(d, [(w / 2 + sx * 90 * s, h - 45 * s), (w / 2 + sx * 120 * s, h - 5 * s)], CORAL + (255,), 16 * s)
    out = down(img)
    if ring > 0:
        out = out.rotate(math.sin(t * 60) * 6 * ring, resample=Image.BICUBIC, expand=False)
        g, pad = glow(out, int(18 * size), 0.6 * ring)
        return g
    return out


def day_pass(name, age, job, reveal=1.0, size=1.0, accent=AMBER):
    """ID-style card. reveal<1 keeps a black redaction bar over the text block."""
    w, h = int(760 * size), int(460 * size)
    img, d = canvas(w, h)
    s = size
    rr(d, (0, 0, w, h), 36 * s, fill=(26, 38, 64, 255), outline=accent + (255,), width=6 * s)
    rr(d, (0, 0, w, 96 * s), 36 * s, fill=TEAL + (255,))
    rr(d, (0, 60 * s, w, 96 * s), 0, fill=TEAL + (255,))
    txt(d, (40 * s, 48 * s), "DAY PASS", F(ANTON, 58 * s), NAVY + (255,), "lm")
    txt(d, (w - 40 * s, 48 * s), "VALID: TODAY ONLY", F(DMS, 26 * s, "Bold"), NAVY + (255,), "rm")
    # portrait silhouette
    rr(d, (40 * s, 130 * s, 260 * s, 400 * s), 20 * s, fill=(60, 76, 110, 255))
    el(d, (95 * s, 160 * s, 205 * s, 270 * s), fill=CREAM + (180,))
    rr(d, (75 * s, 280 * s, 225 * s, 400 * s), 40 * s, fill=CREAM + (180,))
    txt(d, (300 * s, 175 * s), name.upper(), F(ANTON, 92 * s), CREAM + (255,), "lm")
    txt(d, (300 * s, 275 * s), f"AGE  {age}", F(DMS, 44 * s, "Bold"), accent + (255,), "lm")
    txt(d, (300 * s, 345 * s), job.upper(), F(DMS, 44 * s, "Bold"), accent + (255,), "lm")
    if reveal < 1.0:
        bw = (w - 330 * s) * (1 - ease(reveal))
        rr(d, (w - 40 * s - bw, 120 * s, w - 40 * s, 400 * s), 8 * s, fill=(5, 6, 10, 255))
    out = down(img)
    g, pad = glow(out, int(22 * size), 0.55)
    return g


def note(lines, sign="", size=1.0, progress=1.0, rot=-3):
    """Hand-written note; progress (0..1) reveals characters like writing."""
    w, h = int(1100 * size), int(560 * size)
    img, d = canvas(w, h)
    s = size
    rr(d, (0, 0, w, h), 10 * s, fill=PAPER + (255,))
    for k in range(6):
        y = (120 + k * 74) * s
        ln(d, [(50 * s, y), (w - 50 * s, y)], (180, 200, 220, 255), 2 * s)
    ln(d, [(110 * s, 0), (110 * s, h)], (240, 140, 140, 255), 2 * s)
    total = sum(len(l) for l in lines) + len(sign)
    show = int(total * clamp01(progress))
    f = F(CAVEAT, 64 * s, "Bold")
    for k, l in enumerate(lines):
        part = l[:max(0, show)]
        show -= len(l)
        if part:
            txt(d, (140 * s, (108 + k * 74) * s), part, f, (36, 48, 92, 255), "ls")
    if sign and show > 0:
        txt(d, (w - 80 * s, h - 50 * s), sign[:show], F(CAVEAT, 72 * s, "Bold"), CORAL + (255,), "rs")
    out = down(img)
    # tape
    tape, td = canvas(220 * s, 60 * s)
    rr(td, (0, 0, 220 * s, 60 * s), 6, fill=(255, 230, 160, 170))
    out.alpha_composite(down(tape), (int(w / 2 - 110 * s), 0))
    return out.rotate(rot, resample=Image.BICUBIC, expand=True)


def phone(screen_lines, size=1.0, glow_on=True, col=TEAL):
    w, h = int(330 * size), int(620 * size)
    img, d = canvas(w, h)
    s = size
    rr(d, (0, 0, w, h), 46 * s, fill=(20, 22, 30, 255))
    rr(d, (16 * s, 50 * s, w - 16 * s, h - 50 * s), 24 * s, fill=(30, 50, 80, 255))
    for k, (line, sz, c) in enumerate(screen_lines):
        txt(d, (w / 2, (170 + k * 90) * s), line, F(DMS, sz * s, "Bold"), c + (255,), "mm")
    el(d, (w / 2 - 60 * s, h - 190 * s, w / 2 + 60 * s, h - 70 * s), fill=(70, 200, 110, 255))
    out = down(img)
    if glow_on:
        out, _ = glow(out, int(20 * size), 0.5)
    return out


def bowl(size=1.0):
    img, d = canvas(360 * size, 200 * size)
    s = size
    el(d, (20 * s, 10 * s, 340 * s, 70 * s), fill=(240, 220, 170, 255))
    for k in range(9):
        x = 50 * s + k * 30 * s
        el(d, (x, 22 * s, x + 26 * s, 48 * s), fill=(214, 150, 70, 255))
    d.chord([20 * S2 * s, -40 * S2 * s, 340 * S2 * s, 190 * S2 * s], 0, 180, fill=TEAL + (255,))
    return down(img)


def bread(kind="good", size=1.0):
    img, d = canvas(260 * size, 160 * size)
    s = size
    if kind == "good":
        el(d, (10 * s, 20 * s, 250 * s, 150 * s), fill=(214, 150, 70, 255), outline=(160, 100, 40, 255), width=5 * s)
        for k in range(3):
            ln(d, [(70 * s + k * 50 * s, 50 * s), (90 * s + k * 50 * s, 115 * s)], (240, 200, 140, 255), 6 * s)
    elif kind == "flat":
        el(d, (10 * s, 100 * s, 250 * s, 150 * s), fill=(200, 140, 70, 255), outline=(150, 90, 40, 255), width=5 * s)
    else:  # "art": lumpy abstract
        poly(d, [(20 * s, 140 * s), (60 * s, 40 * s), (110 * s, 110 * s), (150 * s, 10 * s), (200 * s, 90 * s), (240 * s, 60 * s), (240 * s, 150 * s)], (160, 90, 40, 255))
        el(d, (90 * s, 60 * s, 130 * s, 100 * s), fill=(60, 30, 20, 255))
    return down(img)


def camera_icon(size=1.0):
    img, d = canvas(200 * size, 150 * size)
    s = size
    rr(d, (0, 30 * s, 200 * s, 150 * s), 20 * s, fill=(30, 30, 40, 255))
    rr(d, (60 * s, 10 * s, 140 * s, 40 * s), 10 * s, fill=(30, 30, 40, 255))
    el(d, (60 * s, 50 * s, 140 * s, 130 * s), fill=(70, 80, 100, 255), outline=CREAM + (255,), width=6 * s)
    return down(img)


def heart(size=60, col=CORAL):
    img, d = canvas(size, size)
    el(d, (0, 0, size * 0.55, size * 0.55), fill=col + (255,))
    el(d, (size * 0.45, 0, size, size * 0.55), fill=col + (255,))
    poly(d, [(size * 0.03, size * 0.38), (size * 0.97, size * 0.38), (size * 0.5, size * 0.95)], col + (255,))
    return down(img)


def bubble(text, size=1.0, tail="left", col=CREAM, tcol=NAVY):
    f = font(DMS, int(54 * size), "Bold")
    bb = f.getbbox(text)
    w, h = bb[2] - bb[0] + int(80 * size), bb[3] - bb[1] + int(70 * size)
    img, d = canvas(w, h + 50 * size)
    rr(d, (0, 0, w, h), 34 * size, fill=col + (255,))
    tx = w * 0.22 if tail == "left" else w * 0.78
    poly(d, [(tx - 26 * size, h - 4), (tx + 26 * size, h - 4), (tx - (30 if tail == "left" else -30) * size, h + 46 * size)], col + (255,))
    txt(d, (w / 2, h / 2), text, F(DMS, 54 * size, "Bold"), tcol + (255,), "mm")
    return down(img)


def kinetic(text, size=150, col=AMBER, glow_r=16):
    return text_sprite(text, font(ANTON, size), col + (255,), shadow=True, glow_r=glow_r, glow_col=col)


def label(text, size=46, col=CREAM, bg=NAVY):
    f = font(DMS, size, "Bold")
    bb = f.getbbox(text)
    w, h = bb[2] - bb[0] + 60, bb[3] - bb[1] + 40
    img, d = canvas(w, h)
    rr(d, (0, 0, w, h), h / 2, fill=bg + (225,), outline=col + (255,), width=3)
    txt(d, (w / 2, h / 2), text, F(DMS, size, "Bold"), col + (255,), "mm")
    return down(img)


def rain(canvas_img, t, box, n=40):
    img, d = canvas(W, H)
    x0, y0, x1, y1 = box
    rng = random.Random(11)
    for k in range(n):
        x = rng.uniform(x0, x1); sp = rng.uniform(300, 500); ph = rng.uniform(0, 1)
        y = y0 + ((t * sp + ph * (y1 - y0)) % (y1 - y0))
        ln(d, [(x, y), (x - 6, min(y1, y + 34))], (190, 210, 230, 150), 3)
    canvas_img.alpha_composite(down(img))
