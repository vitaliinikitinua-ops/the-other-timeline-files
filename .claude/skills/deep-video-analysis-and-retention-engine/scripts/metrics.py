"""metrics.py <video> <outdir> -> metrics.json
Objective numbers for the retention map: hard-cut rate per minute, dark spans (title/act cards),
silences >=0.8 s, loudness per minute. Everything is measured, nothing is guessed."""
import sys, subprocess, json, numpy as np, wave
v, out = sys.argv[1], sys.argv[2]
raw = f"{out}/_all.raw"
subprocess.run(["ffmpeg","-v","error","-y","-i",v,"-vf","scale=64:36,format=gray","-f","rawvideo","-pix_fmt","gray",raw],check=True)
a = np.fromfile(raw, dtype=np.uint8).reshape(-1,36,64).astype(np.float32)
fps = 30.0
try:
    r = subprocess.check_output(["ffprobe","-v","error","-select_streams","v","-show_entries","stream=r_frame_rate","-of","csv=p=0",v]).decode().strip()
    n,d = r.split("/"); fps = float(n)/float(d)
except Exception: pass
diff = np.abs(np.diff(a,axis=0)).mean((1,2))
cuts = (np.where(diff>12)[0]/fps).tolist()
per_min = {}
for c in cuts: per_min[int(c//60)] = per_min.get(int(c//60),0)+1
lum = a.mean((1,2)); dark=[]; i=0
while i < len(lum):
    if lum[i] < 25:
        j=i
        while j < len(lum) and lum[j] < 25: j+=1
        if (j-i)/fps >= 1.0: dark.append([round(i/fps,1), round((j-i)/fps,1)])
        i=j
    else: i+=1
w = wave.open(f"{out}/audio.wav"); s = np.frombuffer(w.readframes(w.getnframes()),dtype=np.int16).astype(np.float32)/32768; sr=w.getframerate()
loud = {m: round(float(20*np.log10(np.sqrt((s[m*60*sr:(m+1)*60*sr]**2).mean())+1e-9)),1) for m in range(int(len(s)/sr//60)+1) if len(s[m*60*sr:(m+1)*60*sr])}
fr = sr//20; e = np.array([np.sqrt((s[k:k+fr]**2).mean()) for k in range(0,len(s)-fr,fr)])
sil=[]; st=None
for k,x in enumerate(e<0.004):
    if x and st is None: st=k
    if not x and st is not None:
        if (k-st)*0.05 >= 0.8: sil.append([round(st*.05,1), round((k-st)*.05,1)])
        st=None
m = {"duration_s": round(len(a)/fps,1), "hard_cuts_total": len(cuts), "hard_cuts_per_minute": [per_min.get(k,0) for k in range(int(len(a)/fps//60)+1)],
     "avg_seconds_per_shot": round(len(a)/fps/max(len(cuts),1),2), "dark_spans_start_len_s (title cards / fades to black)": dark,
     "silences_ge_0.8s": sil, "loudness_db_per_minute": loud}
json.dump(m, open(f"{out}/metrics.json","w"), indent=1); print(json.dumps(m, indent=1)[:1500])
import os; os.remove(raw)
