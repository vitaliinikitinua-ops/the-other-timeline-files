"""render.py stills t1 t2 ... -> preview sheet ; render.py video [workers] -> build/video_noaudio.mp4
Frame k is drawn at time k/FPS on the narration clock, so picture and voice share one timeline."""
import sys, os, subprocess, multiprocessing as mp
from scenes import *
OUT = os.path.join(HERE, "..", "build"); os.makedirs(OUT, exist_ok=True)

def frame_at(t):
    for a, b, n, fn in BEATS:
        if a <= t < b:
            return fn(t)
    return BEATS[-1][3](t)

def stills(ts, path):
    tiles = []
    for t in ts:
        im = frame_at(t).convert("RGB").resize((640, 360))
        ImageDraw.Draw(im).text((8, 6), f"{t:.1f}s", fill=(255, 255, 0), font=font(DMS, 22, "Bold"))
        tiles.append(im)
    cols = 3; rows = (len(tiles) + cols - 1) // cols
    sheet = Image.new("RGB", (640 * cols, 360 * rows))
    for i, im in enumerate(tiles): sheet.paste(im, ((i % cols) * 640, (i // cols) * 360))
    sheet.save(path, quality=85)

def render_beat(i):
    a, b, n, fn = BEATS[i]
    f0, f1 = round(a * FPS), round(b * FPS)
    path = os.path.join(OUT, f"seg_{i:03d}.mp4")
    if os.path.exists(path): return path, f1 - f0
    enc = Encoder(path)
    for k in range(f0, f1):
        enc.write(fn(k / FPS))
    enc.close()
    return path, f1 - f0

if __name__ == "__main__":
    check()
    if sys.argv[1] == "stills":
        stills([float(x) for x in sys.argv[3:]], sys.argv[2])
    else:
        nw = int(sys.argv[2]) if len(sys.argv) > 2 else 4
        order = sorted(range(len(BEATS)), key=lambda i: -(BEATS[i][1] - BEATS[i][0]))
        with mp.Pool(nw) as p:
            res = dict(zip(order, p.map(render_beat, order, chunksize=1)))
        with open(os.path.join(OUT, "concat.txt"), "w") as f:
            for i in range(len(BEATS)): f.write(f"file '{os.path.basename(res[i][0])}'\n")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", os.path.join(OUT, "concat.txt"), "-c", "copy", os.path.join(OUT, "video_noaudio.mp4")], check=True)
        print("frames", sum(r[1] for r in res.values()), "expected", round(END * FPS))
