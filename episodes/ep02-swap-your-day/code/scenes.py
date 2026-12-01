"""EP02 'What If You Could Swap Your Day With Someone Else Every Morning?' — beat list.
Every on-screen event is keyed to a word time from audio/words.json (narration clock = video clock).
BEATS: list of (start, end, name, draw_fn). draw_fn(t) -> RGBA frame."""
import json
from kit import *

HERE = os.path.dirname(os.path.abspath(__file__))
WORDS = json.load(open(os.path.join(HERE, "..", "audio", "words.json")))
NARR_END = 242.05
END = 252.0  # 10 s end card after narration


# ------------------------------------------------------------------ helpers
def back_out(u):
    u = clamp01(u); c1 = 1.70158; c3 = c1 + 1
    return 1 + c3 * (u - 1) ** 3 + c1 * (u - 1) ** 2


def pop(c, spr, x, y, t, t0, dur=0.28, t_out=None, rot=0):
    if t < t0 or spr is None:
        return
    a = 1.0
    if t_out is not None:
        if t > t_out + 0.25:
            return
        a = clamp01((t_out + 0.25 - t) / 0.25)
    s = max(0.05, back_out((t - t0) / dur))
    if abs(s - 1) > 0.01 or rot:
        spr = spr.resize((max(1, int(spr.width * s)), max(1, int(spr.height * s))), Image.BILINEAR)
        if rot:
            spr = spr.rotate(rot, resample=Image.BICUBIC, expand=True)
    paste_center(c, spr, x, y, a * clamp01((t - t0) / 0.08))


def slide(c, spr, x0, y0, x1, y1, t, t0, dur=0.5, alpha=1.0):
    if t < t0:
        return
    u = ease_out((t - t0) / dur)
    paste_center(c, spr, lerp(x0, x1, u), lerp(y0, y1, u), alpha * clamp01((t - t0) / 0.12))


def blink(t, seed=0.0):
    ph = (t + seed) % 3.4
    return 0.1 if ph < 0.12 else 1.0


def q(v, step=0.25):
    return round(v / step) * step


def YOU(size=300, outfit="hoodie", t=0.0, look=(0, 0), arm="down", eyes=None):
    e = blink(t) if eyes is None else eyes
    return you(size, outfit, q(e, 0.1), (q(look[0]), q(look[1])), arm)


def bob(t, amp=6, sp=2.2, ph=0):
    return math.sin(t * sp + ph) * amp


def push(frame, t, t0, t1, z0=1.0, z1=1.06, cx=W / 2, cy=H / 2):
    u = clamp01((t - t0) / max(0.01, t1 - t0))
    return camera(frame, lerp(z0, z1, u), cx, cy)


def title_top(c, t, t0, t1, text, size=86, col=CREAM):
    if not (t0 <= t <= t1 + 0.3):
        return
    a = clamp01((t - t0) / 0.25) * clamp01((t1 + 0.3 - t) / 0.3)
    spr = kinetic_cached(text, size, col, 10)
    paste_center(c, spr, W / 2, 110 + (1 - ease_out((t - t0) / 0.4)) * -40, a)


@functools.lru_cache(maxsize=256)
def kinetic_cached(text, size=150, col=AMBER, g=16):
    return kinetic(text, size, col, g)


@functools.lru_cache(maxsize=128)
def label_cached(text, size=46, col=CREAM, bgc=NAVY):
    return label(text, size, col, bgc)


@functools.lru_cache(maxsize=64)
def bubble_cached(text, size=1.0, tail="left"):
    return bubble(text, size, tail)


def stamp(c, text, x, y, t, t0, size=150, col=AMBER, t_out=None, rot=-4):
    pop(c, kinetic_cached(text, size, col), x, y, t, t0, 0.3, t_out, rot)


def swap_fx(c, t, t0, dur=0.9):
    """Channel motif: amber timeline splits into teal + flash. Returns frame."""
    u = (t - t0) / dur
    if u < 0 or u > 1:
        return c
    img, d = canvas(W, H)
    head = ease_out(min(1, u * 2.2))
    xm = W * 0.45
    ln(d, [(0, H / 2), (min(xm, W * head), H / 2)], AMBER + (255,), 14)
    if u > 0.3:
        v = ease_out((u - 0.3) / 0.5)
        ln(d, [(xm, H / 2), (lerp(xm, W, v), lerp(H / 2, H * 0.22, v))], TEAL + (255,), 14)
        ln(d, [(xm, H / 2), (lerp(xm, W, v), lerp(H / 2, H * 0.78, v))], AMBER + (255,), 14)
    lines, pad = glow(down(img), 18, 1.0)
    c.alpha_composite(lines.crop((pad, pad, pad + W, pad + H)))
    flash = clamp01(1 - abs(u - 0.45) / 0.25)
    return fade(c, flash * 0.85, CREAM)


def day_card(t, t0, n, sub, accent=AMBER):
    c = gradient_bg((8, 12, 24), (2, 4, 10), 0.7)
    u = t - t0
    img, d = canvas(W, H)
    v = ease_out(u / 0.6)
    ln(d, [(W * 0.15, H * 0.66), (lerp(W * 0.15, W * 0.85, v), H * 0.66)], accent + (255,), 6)
    lines, pad = glow(down(img), 12, 0.9)
    c.alpha_composite(lines.crop((pad, pad, pad + W, pad + H)))
    pop(c, kinetic_cached(f"DAY {n}", 230, accent, 22), W / 2, H * 0.44, t, t0, 0.35)
    if u > 0.3:
        paste_center(c, label_cached(sub, 44, CREAM, (10, 14, 26)), W / 2, H * 0.76, clamp01((u - 0.3) / 0.3))
    return c


def note_scene(t, t0, lines, line_times, sign, sign_t, t_end):
    """Note close-up with handwriting synced to narration (line_times = [(start,end),...])."""
    c = set_desk().copy()
    total = sum(len(l) for l in lines) + len(sign)
    # convert time to number of characters
    done = 0
    shown = 0
    for (s, e), l in zip(line_times, lines):
        if t >= e:
            shown += len(l)
        elif t > s:
            shown += int(len(l) * (t - s) / max(0.1, e - s))
        done += len(l)
    if t >= sign_t:
        shown += int(len(sign) * clamp01((t - sign_t) / 0.4))
    prog = shown / total
    n = note(tuple(lines), sign, 1.25, prog, -2)
    paste_center(c, n, W / 2 + bob(t, 3, 0.7), H / 2 + bob(t, 4, 0.9, 1))
    return push(c, t, t0, t_end, 1.0, 1.05)


def arrive_note(t, t0, t_note, t_end, label_txt):
    """Night room, desk lights up, note fades in on the desk."""
    c = set_bedroom("night").copy()
    paste_center(c, YOU(240, "pajama", t, (0.6, 0.2)), 560, 640 + bob(t, 3))
    if t >= t_note:
        a = clamp01((t - t_note) / 0.4)
        n = note(("...",), "", 0.22, 1.0, -6)
        g, pad = glow(n, 18, 0.9)
        paste_center(c, g, 1770, 735, a)
        pop(c, label_cached(label_txt, 40, AMBER), 1600, 560, t, t_note + 0.2)
    c = swap_fx(c, t, t0 - 0.15, 0.8)
    return push(c, t, t0, t_end, 1.0, 1.12, 1500, 640)


def card_closeup(t, t0, name, age, job, t_name, t_age, t_job, t_end, accent=AMBER):
    c = set_desk().copy()
    reveal = clamp01((t - t_name + 0.15) / 0.35)
    card = day_pass(name, age, job, reveal, 1.2, accent)
    paste_center(c, card, W / 2, H / 2 + bob(t, 4, 0.8))
    if t >= t_age:
        pop(c, label_cached(f"AGE {age}", 44, accent), W / 2 - 330, 880, t, t_age, t_out=None)
    if t >= t_job:
        pop(c, label_cached(job.upper(), 44, accent), W / 2 + 300, 880, t, t_job)
    return push(c, t, t0, t_end, 1.0, 1.06)


def icon_x(c, spr, x, y, t, t0):
    pop(c, spr, x, y, t, t0)
    if t > t0 + 0.25:
        img, d = canvas(220, 220)
        v = clamp01((t - t0 - 0.25) / 0.2)
        ln(d, [(20, 20), (lerp(20, 200, v), lerp(20, 200, v))], CORAL + (255,), 22)
        if v >= 1:
            ln(d, [(200, 20), (20, 200)], CORAL + (255,), 22)
        paste_center(c, down(img), x, y)


def check_inset(c, t, t0, text, x=1500, y=260):
    if t < t0:
        return
    n = note((text,), "", 0.7, 1.0, 3)
    pop(c, n, x, y, t, t0)
    if t > t0 + 0.35:
        pop(c, kinetic_cached("TRUE", 90, TEAL, 10), x + 300, y + 110, t, t0 + 0.35)


# ------------------------------------------------------------------ beats
def b_open(t):
    c = set_bedroom("morning").copy()
    paste_center(c, YOU(330, "hoodie", t, (0, 0.3), eyes=0.45 if blink(t) > 0.5 else 0.1), 700, 600 + bob(t, 4, 1.2))
    title_top(c, t, 0.0, 3.4, "WHAT IF YOU SWAPPED LIVES EVERY MORNING?", 72, CREAM)
    stamp(c, "BORING", 1300, 700, t, 1.1, 170, CORAL)
    if t > 3.3:
        pop(c, bubble_cached("...right?", 0.9, "left"), 960, 330, t, 3.5)
    return push(c, t, 0, 5.8, 1.0, 1.08, 760, 560)


def b_alarm(t):
    c = set_bedroom("morning").copy()
    c = camera(c, 1.6, 1090, 760)
    paste_center(c, alarm_clock("7:00", 1.4, 1.0 if t < 6.9 else 0.0, t), W / 2, H / 2 + 40)
    stamp(c, "SAME", 380, 260, t, 5.8, 140, AMBER)
    return c


def b_cereal(t):
    c = set_kitchen().copy()
    paste_center(c, YOU(300, "hoodie", t, (0, 0.6), eyes=0.5), 960, 560)
    paste_center(c, bowl(1.3), 960, 760)
    stamp(c, "SAME", 380, 260, t, 7.0, 140, AMBER)
    return push(c, t, 7.0, 8.3, 1.05, 1.1)


def b_bus(t):
    c = set_bus().copy()
    rain(c, t, (120, 160, 1920, 600), 70)
    paste_center(c, YOU(280, "hoodie", t, (-0.8, 0), eyes=0.5), 520, 560 + bob(t, 6, 9))
    stamp(c, "SAME", 380, 260, t, 8.3, 140, AMBER)
    stamp(c, "SAME", 1520, 260, t, 9.2, 140, AMBER, rot=4)
    return c


def b_window(t):
    c = set_bus().copy()
    c = camera(c, 2.2, 1020, 380)
    rain(c, t, (0, 0, W, H), 120)
    paste_center(c, with_alpha(YOU(420, "hoodie", t, (0, 0), eyes=0.5), 0.25), 960, 640)
    stamp(c, "SAME", 960, 220, t, 10.2, 160, AMBER)
    stamp(c, "x5", 1500, 760, t, 11.1, 120, CORAL)
    return fade(c, 0.15, (20, 30, 50))


def b_except(t):
    c = set_bedroom("night").copy()
    paste_center(c, YOU(240, "pajama", t, eyes=0.1), 560, 640 + bob(t, 3, 1.0))
    ck = alarm_clock("6:59" if t < 13.6 else "7:00", 0.7, 0.8 if t >= 13.6 else 0, t)
    paste_center(c, ck, 1090, 640)
    stamp(c, "EXCEPT...", 960, 200, t, 12.3, 170, CORAL)
    c = push(c, t, 12.3, 16.2, 1.0, 1.15, 900, 600)
    return swap_fx(c, t, 14.8, 1.2)


def b_stranger(t):
    c = set_bedroom("dawn_warm").copy()
    lx = math.sin(t * 2.4)
    paste_center(c, YOU(330, "pajama", t, (lx, -0.2), eyes=1.0), 700, 600)
    pop(c, label_cached("STRANGER'S BED", 46, AMBER), 700, 230, t, 17.1)
    pop(c, label_cached("STRANGER'S LIFE", 46, TEAL), 1400, 820, t, 18.4)
    for k, (x, y) in enumerate(((1100, 420), (420, 380), (1300, 600))):
        pop(c, kinetic_cached("?", 120, CREAM, 10), x, y, t, 16.8 + k * 0.4)
    return push(c, t, 16.2, 19.7, 1.04, 1.0)


def b_globe(t):
    c = set_space().copy()
    g = globe(330)
    paste_center(c, g, W / 2, H / 2 + 30)
    # dots
    rng = random.Random(1)
    n = int(lerp(0, 160, clamp01((t - 20.5) / 1.5)))
    img, d = canvas(W, H)
    for k in range(n):
        a = rng.uniform(0, 2 * math.pi); r = rng.uniform(0, 300)
        x, y = W / 2 + math.cos(a) * r, H / 2 + 30 + math.sin(a) * r
        el(d, (x - 5, y - 5, x + 5, y + 5), fill=CREAM + (220,))
    c.alpha_composite(down(img))
    if t >= 19.7:
        pul = 1 + 0.25 * math.sin(t * 8)
        img, d = canvas(W, H)
        el(d, (W / 2 + 120 - 14 * pul, H / 2 - 60 - 14 * pul, W / 2 + 120 + 14 * pul, H / 2 - 60 + 14 * pul), fill=AMBER + (255,))
        gg, pad = glow(down(img), 14, 1.0)
        c.alpha_composite(gg.crop((pad, pad, pad + W, pad + H)))
        pop(c, label_cached("ONE RANDOM PERSON", 40, AMBER), W / 2 + 330, H / 2 - 150, t, 19.8)
    stamp(c, "8,000,000,000", W / 2, 150, t, 21.5, 130, TEAL, rot=0)
    return push(c, t, 19.7, 22.9, 1.0, 1.08)


def b_rules(t):
    c = gradient_bg(NAVY2, NAVY)
    pop(c, kinetic_cached("THE RULES", 120, AMBER), W / 2, 170, t, 22.9, rot=0)
    items = [("1 DAY ONLY", 24.3), ("THEIR HOME", 25.4), ("THEIR JOB", 26.2), ("THEIR FAMILY", 27.1)]
    for k, (s, ts) in enumerate(items):
        slide(c, label_cached(s, 58, CREAM, (20, 30, 54)), W / 2 - 300, 330 + k * 120, W / 2, 330 + k * 120, t, ts, 0.35)
    if t >= 27.5:
        pop(c, label_cached("LANGUAGE: YES   NAMES: NO", 50, TEAL), W / 2, 850, t, 28.5)
    paste_center(c, YOU(200, "hoodie", t, (-0.6, -0.6)), 1650, 860)
    return c


def b_names(t):
    c = set_kitchen().copy()
    for k, (x, sh, st) in enumerate(((560, CORAL, "bun"), (1360, (90, 110, 150), "short"))):
        paste_center(c, person(250, CREAM if k else SKIN2, (60, 40, 30), st, sh), x, 560)
        pop(c, label_cached("HELLO, MY NAME IS ???", 32, NAVY, CREAM), x, 860, t, 29.6 + k * 0.4)
    paste_center(c, YOU(260, "hoodie", t, (math.sin(t * 3), 0)), 960, 620)
    pop(c, bubble_cached("Hi... um... you!", 0.85, "left"), 1060, 230, t, 30.3)
    return push(c, t, 27.5, 31.5, 1.0, 1.05)


def b_midnight(t):
    c = set_bedroom("night").copy()
    c = camera(c, 1.6, 1090, 760)
    paste_center(c, alarm_clock("12:00", 1.4, 1.0, t), W / 2, H / 2 + 40)
    pop(c, label_cached("MIDNIGHT = SWAP BACK", 54, AMBER), W / 2, 150, t, 31.7)
    return swap_fx(c, t, 32.6, 0.9)


def b_question(t):
    c = gradient_bg(NAVY2, NAVY)
    paste_center(c, YOU(360, "hoodie", t, (0.9, 0)), 520, 600)
    if t >= 36.4:
        room = set_bedroom("morning").resize((760, 428), Image.BILINEAR)
        img, d = canvas(800, 470)
        rr(d, (0, 0, 800, 470), 26, fill=TEAL + (255,))
        frame = down(img); frame.alpha_composite(room, (20, 21))
        sil, sd = canvas(220, 300)
        el(sd, (50, 0, 170, 120), fill=(10, 14, 30, 255)); rr(sd, (20, 110, 200, 300), 60, fill=(10, 14, 30, 255))
        frame.alpha_composite(down(sil), (330, 120))
        pop(c, frame, 1340, 560, t, 36.5)
        pop(c, kinetic_cached("?", 200, AMBER, 18), 1440, 470, t, 38.3)
    pop(c, label_cached("ONE QUESTION. HOLD ON TO IT.", 52, AMBER), 1340, 300, t, 34.1, t_out=36.3)
    pop(c, bubble_cached("Wait... who's living MY day?", 0.95, "left"), 640, 180, t, 36.6)
    stamp(c, "YOURS?", 1340, 900, t, 38.3, 120, CORAL)
    return push(c, t, 33.7, 39.7, 1.0, 1.05)


def b_notyet(t):
    c = set_bedroom("night").copy()
    if t >= 41.0:
        soft_glow(c, (1620, 620, 1920, 860), AMBER, int(int(60 * clamp01((t - 41) / 0.6))) + 20)
        pop(c, label_cached("YOUR DESK", 40, AMBER), 1720, 560, t, 41.1)
    stamp(c, "NOT YET.", 760, 260, t, 42.0, 150, CORAL)
    return push(c, t, 39.7, 43.4, 1.0, 1.18, 1500, 700)


def b_day1(t):
    return day_card(t, 43.3, 1, "THE BAKER", AMBER)


def b_card_marta(t):
    return card_closeup(t, 44.6, "Marta", 52, "Baker", 46.5, 47.2, 48.2, 49.2, AMBER)


def b_4am(t):
    c = set_bedroom("night").copy()
    c = camera(c, 1.5, 1050, 720)
    ring = 1.0 if 50.0 <= t < 52.3 or t >= 52.6 else 0.0
    paste_center(c, alarm_clock("4:00", 1.3, ring, t), W / 2 - 260, H / 2 + 60)
    paste_center(c, YOU(260, "pajama", t, (0, 0.5), eyes=0.25), W / 2 + 420, H / 2 + 120)
    stamp(c, "4:00 AM", W / 2 - 260, 170, t, 50.2, 130, CORAL)
    stamp(c, "FOUR.", W / 2 + 420, 260, t, 52.6, 180, CORAL)
    if t >= 52.6:
        c = camera(c, 1.0, W / 2, H / 2, shake=1.0, t=t)
    return c


def flour(c, t, t0, x, y, n=40):
    if t < t0:
        return
    u = t - t0
    rng = random.Random(3)
    img, d = canvas(W, H)
    for k in range(n):
        a = rng.uniform(0, 2 * math.pi); sp = rng.uniform(120, 420)
        px, py = x + math.cos(a) * sp * u, y + math.sin(a) * sp * u - 60 * u
        r = rng.uniform(6, 18) * (1 + u)
        al = int(220 * clamp01(1 - u / 2.5))
        el(d, (px - r, py - r, px + r, py + r), fill=(250, 248, 240, al))
    c.alpha_composite(down(img))


def b_flour(t):
    c = set_bakery().copy()
    queue_silhouettes(c, t, 2)
    paste_center(c, YOU(300, "baker", t, (0, 0.3), eyes=0.5), 1200, 560)
    flour(c, t, 54.9, 1200, 520)
    stamp(c, "5:00 AM", 420, 150, t, 53.6, 110, AMBER)
    return push(c, t, 53.5, 55.7, 1.0, 1.06, 1200, 520)


def b_line(t):
    c = set_bakery().copy()
    n = 2 + int(5 * clamp01((t - 56.6) / 1.0))
    queue_silhouettes(c, t, n)
    paste_center(c, YOU(260, "baker", t, (0.9, -0.3)), 760, 620)
    stamp(c, "6:00 AM", 420, 150, t, 55.9, 110, AMBER)
    if t >= 58.6:
        for k in range(min(n, 7)):
            x = 1110 + 680 * k / 6
            orders = ["2 croissants!", "Rye!", "The usual!", "Sourdough!", "3 buns!", "Rye!", "Baguette!"]
            pop(c, bubble_cached(orders[k], 0.62, "left"), x + 10, 290 + (k % 2) * 90, t, 57.8 + k * 0.22)
    return push(c, t, 55.7, 61.2, 1.0, 1.08, 1300, 450)


def b_flat(t):
    c = set_bakery().copy()
    c = camera(c, 1.8, 1200, 760)
    paste_center(c, YOU(240, "baker", t, (0.6, 0.9), eyes=0.6), 330, 640)
    for k in range(3):
        paste_center(c, bread("flat" if t >= 62.6 else "good", 1.7), 1060 + (k - 1) * 420, 700)
    pop(c, label_cached("YOU DON'T.", 50, CORAL), 960, 220, t, 61.2)
    stamp(c, "FLAT.", 1400, 420, t, 63.0, 150, CORAL)
    return c


def b_art(t):
    c = gradient_bg((40, 36, 52), (16, 14, 24), 0.7)
    img, d = canvas(W, H)
    el(d, (560, -260, 1360, 420), fill=AMBER + (40,))
    rr(d, (650, 260, 1270, 760), 10, outline=(214, 170, 80, 255), width=28)
    rr(d, (680, 290, 1240, 730), 4, fill=(236, 230, 214, 255))
    c.alpha_composite(down(img))
    paste_center(c, bread("art", 1.6), 960, 520)
    pop(c, label_cached("\"MODERN ART\"  — bread, 2026", 36, NAVY, CREAM), 960, 860, t, 66.1)
    paste_center(c, YOU(200, "baker", t, (-0.6, -0.4)), 1600, 820)
    return push(c, t, 63.7, 67.3, 1.08, 1.0)


def b_customer(t):
    c = set_bakery().copy()
    paste_center(c, YOU(250, "baker", t, (-0.8, 0.2)), 760, 600)
    man_y = 560 + (8 if (69.9 <= t < 70.1 or 70.6 <= t < 70.8) else 0)
    paste_center(c, person(250, SKIN3, (200, 200, 205), "bald", (70, 90, 120), True), 1400, man_y)
    for k, tt in enumerate((69.9, 70.6)):
        pop(c, kinetic_cached("TAP", 60, CREAM, 6), 1250 + k * 90, 690, t, tt, t_out=tt + 0.5)
    pop(c, bubble_cached("Same as always, Marta.", 0.85, "right"), 1300, 230, t, 71.3)
    return push(c, t, 67.3, 73.7, 1.0, 1.06, 1100, 560)


def b_bestpart(t):
    c = set_bakery().copy()
    c = camera(c, 1.6, 1400, 560)
    soft_glow(c, (500, 100, 1420, 1020), AMBER, int(60) + 20)
    paste_center(c, person(420, SKIN3, (200, 200, 205), "bald", (70, 90, 120), True, eyes_open=0.1 if 74.4 < t < 75.4 else 1.0), W / 2, 620)
    pop(c, label_cached("BEST PART OF HIS DAY", 46, AMBER), W / 2, 150, t, 74.4)
    pop(c, heart(70), W / 2 + 260, 300 + (t - 74.7) * -40, t, 74.7)
    return push(c, t, 73.7, 76.6, 1.0, 1.05)


def b_back1(t):
    return arrive_note(t, 76.6, 80.4, 81.8, "A NOTE YOU DIDN'T WRITE")


def b_note1(t):
    return note_scene(t, 81.8, ["Your bed is way too soft.", "Your little brother laughed", "at all my jokes."],
                      [(81.8, 83.1), (83.5, 84.6), (84.6, 85.3)], "— M.", 85.4, 86.4)


def b_huh(t):
    c = set_kitchen().copy()
    paste_center(c, YOU(330, "hoodie", t, (0.9, 0.3)), 640, 600)
    pop(c, bubble_cached("Huh.", 1.0, "left"), 700, 200, t, 86.4)
    if t >= 87.0:
        slide(c, person(220, CREAM, (100, 70, 40), "kid", TEAL), 1700, 660, 1300, 660, t, 87.0, 0.4)
    stamp(c, "NEVER", 1300, 300, t, 87.3, 130, CORAL)
    return c


def b_day2(t):
    return day_card(t, 88.9, 2, "THE STAR", CORAL)


def b_scream(t):
    c = set_bedroom("dawn_warm").copy()
    paste_center(c, YOU(300, "pajama", t, (0.8, 0), eyes=1.0 if t > 90.4 else 0.1), 620, 640)
    if t >= 91.2:
        slide(c, person(260, SKIN2, (230, 120, 160), "bun", (240, 200, 120)), 2100, 600, 1400, 600, t, 91.2, 0.3)
        stamp(c, "AAAAH!", 1400, 220, t, 91.7, 170, CORAL)
    c = push(c, t, 90.0, 94.0, 1.0, 1.04)
    if 91.7 <= t < 92.4:
        c = camera(c, 1.02, W / 2, H / 2, shake=1.0, t=t)
    return c


def b_joy(t):
    c = gradient_bg((60, 30, 70), (20, 12, 30))
    paste_center(c, person(320, SKIN2, (230, 120, 160), "bun", (240, 200, 120), eyes_open=0.1), W / 2, 600)
    pop(c, label_cached("NOT FEAR", 50, CREAM), 520, 240, t, 94.0)
    stamp(c, "JOY!", 1420, 240, t, 95.3, 170, AMBER)
    rng = random.Random(5)
    if t >= 95.3:
        for k in range(12):
            x = rng.uniform(300, 1620); sp = rng.uniform(80, 180); ph = rng.uniform(0, 1.5)
            u = t - 95.3 - ph * 0.3
            if u > 0:
                paste_center(c, heart(int(rng.uniform(40, 80))), x + math.sin(u * 3 + k) * 20, 1000 - u * sp * 2.2)
    return c


def b_card_skye(t):
    return card_closeup(t, 96.4, "Skye", 24, "Pop star", 97.3, 98.0, 99.8, 101.6, CORAL)


def sparkle(c, t, x, y, r=300, n=14):
    img, d = canvas(W, H)
    for k in range(n):
        a = k * 2 * math.pi / n + t * 0.8
        rr_ = r * (0.7 + 0.3 * math.sin(t * 3 + k))
        star(d, x + math.cos(a) * rr_, y + math.sin(a) * rr_, 14 + 8 * math.sin(t * 5 + k), AMBER + (230,))
    c.alpha_composite(down(img))


def b_dream(t):
    c = set_stage().copy()
    crowd(c, t, phones=False)
    paste_center(c, YOU(340, "star", t, arm="up"), W / 2, 520 + bob(t, 8, 5))
    sparkle(c, t, W / 2, 470)
    stamp(c, "THE DREAM", W / 2, 140, t, 102.6, 150, AMBER, rot=0)
    return c


def b_cameras(t):
    c = set_kitchen().copy()
    paste_center(c, YOU(280, "star", t, (0.2, 0.4)), 960, 560)
    paste_center(c, bowl(1.1), 960, 760)
    for k, (tt, x) in enumerate(((104.4, 360), (105.6, 1560))):
        pop(c, camera_icon(1.3), x, 420, t, tt)
        if tt <= t < tt + 0.15:
            c = fade(c, 0.7, WHITE)
    pop(c, label_cached("BREAKFAST", 44, CREAM), 360, 600, t, 103.9)
    pop(c, label_cached("LUNCH", 44, CREAM), 1560, 600, t, 105.2)
    return c


def b_stage(t):
    c = set_stage().copy()
    crowd(c, t)
    paste_center(c, YOU(300, "star", t, (math.sin(t * 2) * 0.8, 0), arm="wave"), W / 2, 500 + bob(t, 6, 6))
    stamp(c, "20,000", 420, 180, t, 106.4, 140, TEAL)
    if t >= 107.3:
        for k in range(5):
            xs = (420, 600, 1320, 1500, 1660)
            pop(c, kinetic_cached("LA", 64, AMBER, 6), xs[k], 470 - (k % 2) * 60, t, 107.3 + k * 0.15)
    if t >= 108.7:
        pop(c, bubble_cached("...la? la?", 0.85, "left"), W / 2 + 230, 210, t, 108.8)
        stamp(c, "0 WORDS", 1500, 180, t, 109.4, 110, CORAL)
    return c


def b_chant(t):
    c = set_stage().copy()
    crowd(c, t)
    paste_center(c, YOU(240, "star", t, (0, 0.5)), W / 2, 470)
    rng = random.Random(9)
    for k in range(9):
        tt = 112.0 + k * 0.28
        side = rng.choice([(200, 700), (1220, 1720)])
        pop(c, kinetic_cached("SKYE!", int(rng.uniform(60, 110)), rng.choice([AMBER, CORAL, CREAM]), 8), rng.uniform(*side), rng.uniform(150, 560), t, tt)
    pop(c, label_cached("THOUSANDS SAY HER NAME", 44, TEAL), W / 2, 960, t, 112.9)
    return c


def b_alone(t):
    c = gradient_bg((20, 14, 30), (4, 4, 10), 0.8)
    img, d = canvas(W, H)
    poly(d, [(900, 0), (1020, 0), (1260, 1080), (660, 1080)], CREAM + (24,))
    c.alpha_composite(down(img))
    paste_center(c, YOU(320, "star", t, (0, 0.6), eyes=0.6), W / 2, 600)
    pop(c, bubble_cached("How are you?", 0.9, "left"), 600, 250, t, 114.8)
    if t >= 115.6:
        img, d = canvas(W, H)
        ln(d, [(380, 250), (820, 250)], CORAL + (255,), 12)
        c.alpha_composite(down(img))
    stamp(c, "NOT ONCE.", 1400, 300, t, 116.7, 120, CREAM, rot=0)
    return push(c, t, 114.6, 118.4, 1.0, 1.1, W / 2, 560)


def b_back2(t):
    return arrive_note(t, 118.4, 119.6, 121.0, "ANOTHER NOTE")


def b_note2(t):
    return note_scene(t, 121.0, ["I had dinner with your family.", "Nobody took a photo.", "Best night I've had in years."],
                      [(121.1, 121.9), (122.6, 123.3), (123.9, 125.0)], "— S.", 125.1, 125.9)


def family(c, t, x0=960, eat_fast=False, happy=False):
    paste_center(c, person(220, SKIN2, (110, 70, 40), "bun", CORAL, eyes_open=0.1 if happy and blink(t, 1) > 0.5 and int(t * 2) % 5 == 0 else blink(t, 1)), x0 - 560, 560)
    paste_center(c, person(230, CREAM, (50, 40, 36), "short", (70, 100, 150), True, eyes_open=blink(t, 2)), x0 + 560, 560)
    paste_center(c, person(190, CREAM, (100, 70, 40), "kid", TEAL, eyes_open=blink(t, 0.5)), x0 + 300, 620)
    paste_center(c, dog(140), x0 - 300, 900)


def b_dinner_fast(t):
    c = set_kitchen().copy()
    family(c, t)
    paste_center(c, YOU(260, "hoodie", t, (0, 0.8), eyes=0.6), 960 - 60, 560 + bob(t, 10, 25))
    paste_center(c, bowl(1.0), 900, 760)
    stamp(c, "5 MIN", 960, 160, t, 128.6, 150, CORAL)
    return c


def b_day3(t):
    return day_card(t, 129.9, 3, "THE QUIET ONE", TEAL)


def b_card_walter(t):
    return card_closeup(t, 131.1, "Walter", 81, "Retired", 131.9, 132.7, 133.5, 134.4, TEAL)


def b_creak(t):
    c = set_walter().copy()
    wall_clock(c, t)
    rise = ease((t - 135.0) / 1.6)
    paste_center(c, YOU(260, "walter", t, (0, 0.4)), 810, lerp(640, 560, rise))
    for k, tt in enumerate((135.5, 136.5)):
        stamp(c, "CREAK", 1200 + k * 200, 520 - k * 80, t, tt, 90, CREAM)
    return push(c, t, 134.4, 137.1, 1.0, 1.05)


def b_noalarm(t):
    c = set_walter().copy()
    wall_clock(c, t)
    paste_center(c, YOU(240, "walter", t, (0.6, -0.4)), 810, 640)
    for k, (spr, tt) in enumerate(((alarm_clock("7:00", 0.45), 138.6), (label_cached("BUS", 60, CREAM, (30, 90, 120)), 139.5), (label_cached("LINE", 60, CREAM, (10, 14, 30)), 140.7))):
        icon_x(c, spr, 1150 + k * 300, 820, t, tt)
    return c


def b_tick(t):
    c = set_walter().copy()
    c = camera(c, 2.8, 960, 270)
    wall_clock(c, t, 960, 540, 330)
    ph = t - 141.0
    if t >= 141.8:
        stamp(c, "TICK" if int(ph * 2) % 2 == 0 else "TOCK", 1600 if int(ph * 2) % 2 == 0 else 320, 300, t, 141.8 + int((t - 141.8) * 2) / 2, 110, CREAM, rot=0)
    if t >= 143.8:
        c = fade(c, 0.6, NAVY)
        paste_center(c, phone((("NO CALLS", 52, GREY), ("TODAY", 40, GREY)), 1.1, False), W / 2, H / 2)
        stamp(c, "0", W / 2 + 330, 360, t, 145.0, 180, CORAL)
    return c


def b_lonely(t):
    c = set_walter().copy()
    wall_clock(c, t)
    paste_center(c, YOU(260, "walter", t, (0, -0.8)), 810, 640)
    pop(c, label_cached("LUNCH", 44, CREAM), 810, 260, t, 146.0)
    c = fade(c, 0.25, NAVY)
    return push(c, t, 145.9, 149.0, 1.0, 1.12, 900, 400)


def b_pickup(t):
    c = set_walter().copy()
    wall_clock(c, t)
    arm = "phone" if t >= 152.3 else "down"
    paste_center(c, YOU(280, "walter", t, (0.8, 0), arm=arm), 900, 620)
    if t >= 153.6:
        p = phone((("CONTACTS", 34, CREAM), ("SAM", 70, AMBER), ("grandson", 36, CREAM)), 1.0)
        pop(c, p, 1500, 520, t, 153.6)
    return push(c, t, 149.0, 155.0, 1.0, 1.06)


def b_ring(t):
    c = gradient_bg(NAVY2, NAVY)
    if t < 157.1:
        p = phone((("CALLING...", 40, CREAM), ("SAM", 80, AMBER), ("grandson", 36, CREAM)), 1.3)
        c = camera(c, 1.0, shake=0.0)
        paste_center(c, p, W / 2 + math.sin(t * 50) * 4 * (int(t * 2) % 2), H / 2)
    else:
        p = phone((("CONNECTED", 40, (110, 220, 140)), ("SAM", 80, AMBER), ("00:0" + str(int(t - 157.1)), 40, CREAM)), 1.3)
        paste_center(c, p, W / 2, H / 2)
        stamp(c, "FIRST RING", W / 2 + 480, 300, t, 157.1, 100, TEAL)
    return c


def b_talk(t):
    c = set_walter().copy()
    wall_clock(c, t, speed=12)  # time flies
    paste_center(c, YOU(280, "walter", t, (0.4, -0.2), arm="phone", eyes=0.1 if int(t * 1.5) % 4 == 0 else 1.0), 820, 620 + bob(t, 6, 3))
    stamp(c, "40 MIN", 1460, 200, t, 158.8, 120, AMBER)
    pop(c, label_cached("FOOTBALL", 44, CREAM, (40, 110, 70)), 1460, 420, t, 160.6)
    pop(c, label_cached("SOUP", 44, CREAM, (150, 80, 40)), 1460, 540, t, 161.9)
    if t >= 163.2:
        n = note(("Biscuit, 1962",), "", 0.5, 1.0, 4)
        pop(c, n, 1460, 730, t, 163.3)
        paste_center(c, dog(110), 1460, 760)
    return c


def b_mirror(t):
    c = set_walter().copy()
    c = camera(c, 2.2, 1610, 365)
    soft_glow(c, (560, 60, 1360, 1060), AMBER, int(int(50 * clamp01((t - 167) / 1.2))) + 20)
    paste_center(c, YOU(380, "walter", t, (0, 0)), W / 2, 640)
    if t >= 168.4:
        sparkle(c, t, W / 2, 520, 280, 10)
        pop(c, label_cached("SMILING", 50, AMBER), W / 2, 150, t, 168.5)
    return c


def b_back3(t):
    return arrive_note(t, 169.6, 170.8, 171.6, "ONE MORE NOTE")


def b_note3(t):
    return note_scene(t, 171.6, ["Count the people who say", "goodnight to you. I counted four.", "That's a lot."],
                      [(171.7, 172.9), (172.9, 174.4), (175.2, 175.7)], "— W.", 175.8, 176.3)


def b_day4(t):
    if t < 177.3:
        return day_card(t, 176.3, 4, "...", CREAM)
    c = set_bedroom("morning").copy()
    paste_center(c, alarm_clock("7:00", 0.7, 0.8 if t < 178.4 else 0, t), 1090, 640)
    paste_center(c, YOU(300, "pajama", t, (1.0, 0.4), arm="point" if t >= 178.5 else "down"), 640, 620)
    if t >= 180.1:
        img, d = canvas(W, H)
        for k in range(12):
            a0 = k * 30
            d.arc([(1280 - 90) * S2, (720 - 50) * S2, (1280 + 90) * S2, (720 + 50) * S2], a0, a0 + 15, fill=CREAM + (200,), width=5 * S2)
        c.alpha_composite(down(img))
        stamp(c, "NO CARD", 1280, 460, t, 180.4, 130, CORAL)
    return push(c, t, 177.3, 181.2, 1.0, 1.08, 1000, 640)


def b_same_again(t):
    if t < 182.8:
        c = set_bedroom("morning").copy()
        paste_center(c, YOU(300, "pajama", t, (0, 0.2)), 700, 640)
        pop(c, label_cached("NO STRANGER'S BED", 46, CREAM), 700, 240, t, 181.4)
        return c
    if t < 183.9:
        c = gradient_bg((60, 76, 110), (40, 52, 80))
        img, d = canvas(W, H)
        rr(d, (0, 0, W, 300), 0, fill=(230, 230, 220, 60))
        el(d, (860, 140, 1060, 260), fill=CREAM + (200,))
        c.alpha_composite(down(img))
        pop(c, label_cached("CEILING", 50, CREAM), W / 2, 700, t, 183.0)
        return c
    if t < 184.9:
        c = set_bedroom("morning").copy(); c = camera(c, 1.6, 1090, 760)
        paste_center(c, alarm_clock("7:00", 1.3, 0.5, t), W / 2, H / 2 + 40)
        return c
    c = set_kitchen().copy()
    paste_center(c, YOU(300, "hoodie", t, (0, 0.6), eyes=0.5), 960, 560)
    paste_center(c, bowl(1.3), 960, 760)
    return c


def b_over(t):
    c = gradient_bg(NAVY2, NAVY)
    paste_center(c, YOU(420, "hoodie", t, (0, 0.6), eyes=0.55), W / 2, 620)
    pop(c, bubble_cached("That's it? It's over?", 1.0, "left"), W / 2 + 120, 180, t, 186.0)
    return push(c, t, 185.9, 187.9, 1.0, 1.06)


def b_bus_warm(t):
    c = set_bus().copy()
    rain(c, t, (120, 160, 1920, 600), 70)
    paste_center(c, YOU(280, "hoodie", t, (-0.8, -0.3)), 520, 560 + bob(t, 6, 9))
    warm = clamp01((t - 191.4) / 1.5)
    if warm < 1:
        c = fade(c, 0.35 * (1 - warm), (40, 44, 56))
    img = Image.new("RGBA", (W, H), AMBER + (int(46 * warm),))
    c.alpha_composite(img)
    stamp(c, "BORING", 1300, 300, t, 188.9, 140, CREAM)
    if t >= 191.4:
        img, d = canvas(W, H)
        ln(d, [(1060, 300), (1540, 300)], CORAL + (255,), 14)
        c.alpha_composite(down(img))
        stamp(c, "EXCEPT...", 1300, 520, t, 191.4, 150, AMBER)
    return push(c, t, 187.9, 194.0, 1.0, 1.05)


def b_joke(t):
    c = set_kitchen().copy()
    paste_center(c, person(240, CREAM, (100, 70, 40), "kid", TEAL), 1320, 620 + bob(t, 4, 3))
    pop(c, bubble_cached("Why did the toast blush?", 0.8, "right"), 1180, 230, t, 194.4, t_out=196.3)
    laughing = t >= 196.7
    paste_center(c, YOU(300, "hoodie", t, (0.8, 0), eyes=0.1 if laughing and int(t * 6) % 2 == 0 else 1.0), 620, 600 + (bob(t, 10, 18) if laughing else 0))
    if laughing:
        stamp(c, "HA!", 620, 230, t, 196.8, 150, AMBER)
    check_inset(c, t, 197.6, "...laughed at all my jokes.", 1440, 840)
    stamp(c, "FUNNY", 1420, 420, t, 199.0, 110, TEAL)
    return c


def b_dinner_slow(t):
    c = set_kitchen("night").copy()
    family(c, t, happy=True)
    paste_center(c, YOU(260, "hoodie", t, (0.5, 0)), 900, 560)
    paste_center(c, bowl(1.0), 900, 760)
    pop(c, label_cached("FOREVER", 50, AMBER), 960, 140, t, 200.4)
    if t >= 202.0:
        icon_x(c, camera_icon(0.8), 1650, 300, t, 202.0)
    check_inset(c, t, 203.8, "Nobody took a photo.", 440, 190)
    return c


def b_count(t):
    c = set_bedroom("night").copy()
    soft_glow(c, (1580, 520, 1920, 860), AMBER, int(50) + 20)
    paste_center(c, YOU(240, "pajama", t, (0.6, -0.3)), 560, 640)
    items = [("MOM", 207.1), ("DAD", 207.9), ("BROTHER", 208.7)]
    for k, (s, tt) in enumerate(items):
        pop(c, label_cached(f"{k + 1}  {s}", 50, CREAM), 1250, 240 + k * 110, t, tt)
    if t >= 209.6:
        paste_center(c, dog(170), 1050, 860)
        if t >= 211.9:
            pop(c, bubble_cached("woof?", 0.7, "left"), 1110, 680, t, 211.9)
    if t >= 212.9:
        pop(c, label_cached("4  DOG (TRIES)", 50, AMBER), 1250, 570, t, 212.9)
        stamp(c, "4 GOODNIGHTS", W / 2, 120, t, 213.0, 130, AMBER, rot=0)
    return push(c, t, 205.1, 214.3, 1.0, 1.05)


def b_three_notes(t):
    c = set_desk().copy()
    for k, (lines, sign, tt) in enumerate(((("Your brother", "laughed..."), "— M.", 214.4), (("Nobody took", "a photo."), "— S.", 214.9), (("Count the", "goodnights."), "— W.", 215.4))):
        n = note(lines, sign, 0.55, 1.0, (-5, 2, 6)[k])
        pop(c, n, 420 + k * 540, 380, t, tt)
    if t >= 219.4:
        stamp(c, "THIS LIFE IS GOOD.", W / 2, 820, t, 219.5, 130, AMBER, rot=0)
    return push(c, t, 214.3, 223.0, 1.0, 1.06)


def b_thesis(t):
    c = gradient_bg((10, 16, 30), (2, 4, 10), 0.7)
    img, d = canvas(W, H)
    v = ease_out((t - 222.9) / 1.2)
    ln(d, [(0, 620), (W * 0.45 * v, 620)], AMBER + (255,), 8)
    if t > 224.5:
        w2 = ease_out((t - 224.5) / 0.8)
        ln(d, [(W * 0.45, 620), (lerp(W * 0.45, W, w2), lerp(620, 420, w2))], TEAL + (255,), 8)
    lines, pad = glow(down(img), 14, 1.0)
    c.alpha_composite(lines.crop((pad, pad, pad + W, pad + H)))
    pop(c, kinetic_cached("THE LIFE YOU CALL BORING", 96, CREAM, 10), W / 2, 330, t, 223.0, rot=0)
    pop(c, kinetic_cached("IS SOMEBODY ELSE'S BEST DAY", 96, AMBER, 18), W / 2, 760, t, 224.6, rot=0)
    return push(c, t, 222.9, 226.7, 1.0, 1.04)


def b_write(t):
    c = set_bedroom("night").copy()
    soft_glow(c, (1300, 400, 1920, 1000), AMBER, int(60) + 20)
    c = camera(c, 1.4, 1500, 700)
    paste_center(c, YOU(330, "pajama", t, (0.3, 0.8), arm="write"), 900, 560)
    if t >= 228.0:
        pop(c, note(("...",), "", 0.35, 1.0, -4), 1000, 930, t, 228.0)
    pop(c, label_cached("FOR WHOEVER WAKES UP HERE NEXT", 40, AMBER), W / 2, 120, t, 229.2)
    return c


def b_mynote(t):
    return note_scene(t, 231.1, ["Laugh at the jokes.", "Stay for dinner.", "Count the goodnights."],
                      [(231.2, 231.9), (232.4, 233.0), (233.6, 234.4)], "— You", 234.5, 234.9)


def b_question_end(t):
    c = gradient_bg(NAVY2, NAVY)
    paste_center(c, YOU(260, "hoodie", t, (0, 0)), W / 2, 620 + bob(t, 4, 1.5))
    pop(c, kinetic_cached("WHOSE DAY WOULD YOU SWAP?", 100, AMBER, 14), W / 2, 120, t, 236.7, rot=0)
    for nm, acc, tt, x, y in (("THE BAKER", AMBER, 237.0, 400, 480), ("THE STAR", CORAL, 237.3, 1520, 480), ("THE QUIET ONE", TEAL, 237.6, 400, 640), ("YOURS?", CREAM, 237.9, 1520, 640)):
        pop(c, label_cached(nm, 48, acc), x, y, t, tt)
    if t >= 239.4:
        pop(c, label_cached("...and what would they write about yours?", 42, CREAM), W / 2, 250, t, 239.4)
    if t >= 240.9:
        stamp(c, "TELL ME IN THE COMMENTS", W / 2, 1000, t, 240.9, 90, TEAL, rot=0)
    return c


def b_endcard(t):
    c = gradient_bg((10, 16, 30), (2, 4, 10), 0.7)
    paste_center(c, YOU(300, "hoodie", t), W / 2, 470 + bob(t, 6, 1.4))
    pop(c, kinetic_cached("THE OTHER TIMELINE", 110, TEAL, 16), W / 2, 820, t, 242.4, rot=0)
    pop(c, label_cached("What if your life went the other way?", 42, CREAM), W / 2, 940, t, 243.0)
    pop(c, label_cached("SUBSCRIBE", 50, NAVY, AMBER), W / 2, 120, t, 243.4)
    return fade(c, clamp01((t - (END - 0.8)) / 0.8))


BEATS = [
    (0.0, 5.8, "open", b_open), (5.8, 7.0, "alarm", b_alarm), (7.0, 8.3, "cereal", b_cereal), (8.3, 10.2, "bus", b_bus),
    (10.2, 12.3, "window", b_window), (12.3, 16.2, "except", b_except), (16.2, 19.7, "stranger", b_stranger),
    (19.7, 22.9, "globe", b_globe), (22.9, 27.5, "rules", b_rules), (27.5, 31.5, "names", b_names),
    (31.5, 33.6, "midnight", b_midnight), (33.6, 39.7, "question", b_question), (39.7, 43.3, "notyet", b_notyet),
    (43.3, 44.6, "day1", b_day1), (44.6, 49.2, "card_marta", b_card_marta), (49.2, 53.5, "4am", b_4am),
    (53.5, 55.7, "flour", b_flour), (55.7, 61.2, "line", b_line), (61.2, 63.7, "flat", b_flat), (63.7, 67.3, "art", b_art),
    (67.3, 73.7, "customer", b_customer), (73.7, 76.6, "bestpart", b_bestpart), (76.6, 81.8, "back1", b_back1),
    (81.8, 86.4, "note1", b_note1), (86.4, 88.9, "huh", b_huh), (88.9, 90.0, "day2", b_day2), (90.0, 94.0, "scream", b_scream),
    (94.0, 96.4, "joy", b_joy), (96.4, 101.6, "card_skye", b_card_skye), (101.6, 103.8, "dream", b_dream),
    (103.8, 106.3, "cameras", b_cameras), (106.3, 110.6, "stage", b_stage), (110.6, 114.6, "chant", b_chant),
    (114.6, 118.4, "alone", b_alone), (118.4, 121.0, "back2", b_back2), (121.0, 125.9, "note2", b_note2),
    (125.9, 129.9, "dinner_fast", b_dinner_fast), (129.9, 131.1, "day3", b_day3), (131.1, 134.4, "card_walter", b_card_walter),
    (134.4, 137.1, "creak", b_creak), (137.1, 141.3, "noalarm", b_noalarm), (141.3, 145.9, "tick", b_tick),
    (145.9, 149.0, "lonely", b_lonely), (149.0, 155.0, "pickup", b_pickup), (155.0, 158.1, "ring", b_ring),
    (158.1, 165.1, "talk", b_talk), (165.1, 169.6, "mirror", b_mirror), (169.6, 171.6, "back3", b_back3),
    (171.6, 176.3, "note3", b_note3), (176.3, 181.2, "day4", b_day4), (181.2, 185.9, "same_again", b_same_again),
    (185.9, 187.9, "over", b_over), (187.9, 194.0, "bus_warm", b_bus_warm), (194.0, 200.1, "joke", b_joke),
    (200.1, 205.1, "dinner_slow", b_dinner_slow), (205.1, 214.3, "count", b_count), (214.3, 222.9, "three_notes", b_three_notes),
    (222.9, 226.7, "thesis", b_thesis), (226.7, 231.1, "write", b_write), (231.1, 234.9, "mynote", b_mynote),
    (234.9, 242.3, "question_end", b_question_end), (242.3, END, "endcard", b_endcard),
]


def check():
    for (a, b, n, _), (a2, *_r) in zip(BEATS, BEATS[1:]):
        assert abs(b - a2) < 1e-6, (n, b, a2)
    assert BEATS[0][0] == 0 and BEATS[-1][1] == END
    return True
