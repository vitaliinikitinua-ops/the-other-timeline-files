"""Objective A/V checks on build/EP02_swap_your_day.mp4.
1) stream durations; 2) picture timing: decoded frames vs frames re-rendered at the same timestamps (0 offset => tiny diff,
   and the diff must be smallest at offset 0 among -2..+2 frames); 3) voice timing: cross-correlation of the final mix
   with the clean narration (lag in ms); 4) loudness; 5) a sheet of frames at exact spoken key words for visual review."""
import subprocess, json, os, sys, numpy as np, wave
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from render import frame_at, FPS, W, H, END
from PIL import Image, ImageDraw
from common import font, DMS
B = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "build"); V = os.path.join(B, "EP02_swap_your_day.mp4")
rep = {}
pr = json.loads(subprocess.check_output(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", V]))
for s in pr["streams"]:
    rep[s["codec_type"] + "_duration"] = float(s.get("duration", 0))
    if s["codec_type"] == "video": rep["frames"] = int(s.get("nb_frames", 0)); rep["fps"] = s["r_frame_rate"]
def grab(t):
    raw = subprocess.check_output(["ffmpeg", "-v", "error", "-ss", f"{t:.4f}", "-i", V, "-frames:v", "1", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"])
    return np.frombuffer(raw, np.uint8).reshape(H, W, 3).astype(np.float32)
def ref(t):
    return np.asarray(frame_at(t).convert("RGB"), dtype=np.float32)
# key events (word time -> what should be on screen)
KEY = [(1.1, "BORING stamp"), (5.8, "SAME + 7:00"), (13.6, "6:59->7:00"), (21.5, "8 billion"), (36.6, "who's living MY day?"),
       (46.5, "MARTA revealed"), (52.6, "FOUR."), (63.0, "FLAT."), (66.1, "modern art label"), (72.3, "Same as always"),
       (97.3, "SKYE revealed"), (102.9, "THE DREAM"), (106.4, "20,000"), (116.7, "NOT ONCE."), (128.7, "5 MIN"),
       (131.9, "WALTER revealed"), (145.0, "0 calls"), (154.8, "SAM contact"), (158.8, "40 MIN"), (168.5, "SMILING"),
       (180.4, "NO CARD"), (191.4, "EXCEPT"), (196.8, "HA!"), (213.0, "4 GOODNIGHTS"), (219.5, "THIS LIFE IS GOOD"),
       (224.7, "BEST DAY"), (236.7, "WHOSE DAY"), (240.9, "COMMENTS")]
diffs = []; best_off = []
for t, _ in KEY[::3]:
    tf = round(t * FPS) / FPS  # exact frame timestamp (seek lands on frame k)
    g = grab(tf)
    errs = {o: float(np.abs(g - ref((round(t * FPS) + o) / FPS)).mean()) for o in (-2, -1, 0, 1, 2)}
    diffs.append(errs[0]); best_off.append(min(errs, key=errs.get))
rep["picture_mean_abs_diff_at_0"] = round(float(np.mean(diffs)), 2)
rep["picture_best_offset_frames"] = best_off
# voice lag: envelope cross-correlation (10 ms hop) of final mix vs clean narration
def env(path, start=0, dur=60):
    raw = subprocess.check_output(["ffmpeg", "-v", "error", "-ss", str(start), "-t", str(dur), "-i", path, "-ac", "1", "-ar", "8000", "-f", "s16le", "-"])
    a = np.frombuffer(raw, np.int16).astype(np.float32); h = 80
    e = np.sqrt(np.convolve(a ** 2, np.ones(h) / h, "same"))[::h]
    return (e - e.mean()) / (e.std() + 1e-9)
NARR = os.path.join(B, "..", "audio", "narration.mp3")
lags = []
for st in (5, 100, 200):
    a, b = env(V, st, 30), env(NARR, st, 30)
    n = min(len(a), len(b)); a, b = a[:n], b[:n]
    c = [float(np.dot(a[max(0, k):n + min(0, k)], b[max(0, -k):n - max(0, k)])) for k in range(-30, 31)]
    lags.append((int(np.argmax(c)) - 30) * 10)
rep["voice_lag_ms_at_5s_100s_200s"] = lags
lo = subprocess.run(["ffmpeg", "-hide_banner", "-i", V, "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
import re
rep["integrated_LUFS"] = float(re.findall(r"I:\s+(-?[\d.]+) LUFS", lo)[-1]); rep["true_peak_dBFS"] = float(re.findall(r"Peak:\s+(-?[\d.]+) dBFS", lo)[-1])
json.dump(rep, open(os.path.join(B, "verify.json"), "w"), indent=1); print(json.dumps(rep, indent=1))
# review sheet: decoded frames at key words (+0.25 s so pop-in animations are visible)
tiles = []
for t, lab in KEY:
    im = Image.fromarray(grab(t + 0.25).astype(np.uint8)).resize((480, 270))
    d = ImageDraw.Draw(im); d.rectangle([0, 0, 480, 30], fill=(0, 0, 0)); d.text((6, 4), f"{t:.1f}s  word: {lab}", fill=(255, 230, 0), font=font(DMS, 20, "Bold"))
    tiles.append(im)
sheet = Image.new("RGB", (480 * 4, 270 * ((len(tiles) + 3) // 4)))
for i, im in enumerate(tiles): sheet.paste(im, ((i % 4) * 480, (i // 4) * 270))
sheet.save(os.path.join(B, "verify_keywords.jpg"), quality=85)
