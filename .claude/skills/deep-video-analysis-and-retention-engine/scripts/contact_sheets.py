"""contact_sheets.py <frames_dir> <out_dir> <seconds_per_frame> [--prefix s]
Tiles frames 3x4 into one JPEG each, stamping the timestamp (m:ss) in the corner so a reader
can map every thumbnail to a timecode. 12 frames per sheet keeps token cost low."""
import sys, glob, os
from PIL import Image, ImageDraw
src, out, step = sys.argv[1], sys.argv[2], float(sys.argv[3])
prefix = sys.argv[sys.argv.index("--prefix")+1] if "--prefix" in sys.argv else "s"
fs = sorted(glob.glob(os.path.join(src, "*.jpg")))
if not fs: sys.exit("no frames")
w, h = Image.open(fs[0]).size
for i in range(0, len(fs), 12):
    sheet = Image.new("RGB", (w*3, h*4))
    for j, fp in enumerate(fs[i:i+12]):
        im = Image.open(fp).convert("RGB")
        t = (i+j)*step
        d = ImageDraw.Draw(im); d.rectangle([0,0,56,16], fill="black")
        d.text((3,2), f"{int(t//60)}:{t%60:04.1f}" if step % 1 else f"{int(t//60)}:{int(t%60):02d}", fill="yellow")
        sheet.paste(im, ((j%3)*w, (j//3)*h))
    sheet.save(os.path.join(out, f"{prefix}{i//12:02d}.jpg"), quality=80)
print(len(fs), "frames ->", (len(fs)+11)//12, "sheets")
