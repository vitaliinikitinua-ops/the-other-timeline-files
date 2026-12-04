"""Two thumbnail variants 1280x720 + a 320x180 readability check sheet."""
from kit import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "build")

def base():
    bg = gradient_bg((40, 30, 70), (8, 10, 24), 0.5)
    img, d = canvas(W, H)
    for k, (col, ang) in enumerate(((AMBER, -12), (TEAL, 14))):
        pass
    return bg

def v1():
    c = base()
    img, d = canvas(W, H)
    ln(d, [(0, 760), (820, 760)], AMBER + (255,), 22)
    ln(d, [(820, 760), (1920, 300)], TEAL + (255,), 22)
    ln(d, [(820, 760), (1920, 1080)], CORAL + (255,), 22)
    g, pad = glow(down(img), 26, 1.0); c.alpha_composite(g.crop((pad, pad, pad + W, pad + H)))
    paste_center(c, you(470, "hoodie", 1.0, (0.5, -0.25), "down"), 540, 860)
    for k, (o, x, y) in enumerate((("baker", 1180, 700), ("star", 1480, 820), ("walter", 1760, 720))):
        paste_center(c, you(250, o, 1.0, (-0.5, 0), "down"), x, y)
    t1 = text_sprite("NEW LIFE EVERY DAY", font(ANTON, 210), AMBER + (255,), stroke=10, stroke_fill=INK + (255,))
    paste_center(c, t1, W / 2, 150)
    return c

def v2():
    c = base()
    paste_center(c, day_pass("???", "??", "Stranger", 0.0, 1.5, CORAL), 1300, 560)
    paste_center(c, you(560, "pajama", 1.0, (0.75, 0.25), "point"), 470, 690)
    t = text_sprite("WHO'S LIVING", font(ANTON, 190), CREAM + (255,), stroke=10, stroke_fill=INK + (255,))
    t2 = text_sprite("MY DAY?", font(ANTON, 230), CORAL + (255,), stroke=10, stroke_fill=INK + (255,))
    paste_center(c, t, 1200, 130); paste_center(c, t2, 1320, 980)
    return c

if __name__ == "__main__":
    out = []
    for n, f in (("A", v1), ("B", v2)):
        im = f().convert("RGB").resize((1280, 720), Image.LANCZOS)
        p = os.path.join(OUT, f"thumb_{n}.jpg"); im.save(p, quality=90); out.append(im)
        print(p, os.path.getsize(p) // 1024, "KB")
    sheet = Image.new("RGB", (1280 + 360, 720 + 200), (30, 30, 30))
    sheet.paste(out[0].resize((640, 360)), (0, 0)); sheet.paste(out[1].resize((640, 360)), (640, 0))
    sheet.paste(out[0].resize((320, 180)), (1300, 0)); sheet.paste(out[1].resize((320, 180)), (1300, 200))
    sheet.save(os.path.join(OUT, "thumb_check.jpg"), quality=85)
