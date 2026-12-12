import numpy as np, soundfile as sf
SR = 44100; END = 19.45; N = int(SR*END)
rng = np.random.default_rng(7); t = np.arange(N)/SR
def note(m): return 440*2**((m-69)/12)
def env(n, a, d):
    e = np.ones(n); ka = max(1, int(a*SR)); e[:ka] = np.linspace(0, 1, ka); e *= np.exp(-np.arange(n)/(d*SR)); return e
def bandnoise(n, lo, hi):
    x = rng.standard_normal(n); X = np.fft.rfft(x); fr = np.fft.rfftfreq(n, 1/SR)
    X[(fr < lo) | (fr > hi)] = 0; y = np.fft.irfft(X, n); return y/(np.max(np.abs(y))+1e-9)
def add(buf, x, at, g=1.0):
    i = max(0, int(at*SR)); j = min(len(buf), i+len(x))
    if j > i: buf[i:j] += x[:j-i]*g
def lp(x, a=0.15):
    y = np.zeros_like(x); acc = 0.0
    for i in range(0, len(x), 1): pass
    X = np.fft.rfft(x); fr = np.fft.rfftfreq(len(x), 1/SR); X *= 1/(1+(fr/a)**2); return np.fft.irfft(X, len(x))

# ---- music: sneaky minor staccato, 104 bpm ----
mus = np.zeros(N); beat = 60/104
bass = [45, 45, 52, 45, 48, 48, 47, 44]          # A2 A2 E3 A2 C3 C3 B2 G#2
mel = [69, None, 72, 71, None, 69, 76, None, 74, 72, None, 71, 69, None, 68, None]
for b in range(int(END/beat)+2):
    t0 = b*beat; m = bass[b % 8]; n = int(0.22*SR); tt = np.arange(n)/SR
    x = (np.sin(2*np.pi*note(m)*tt) + 0.35*np.sin(4*np.pi*note(m)*tt) + 0.15*np.sin(6*np.pi*note(m)*tt))*env(n, 0.004, 0.07)
    add(mus, x, t0, 0.55)
    for h in (0, 1):   # pizzicato melody on 8ths
        k = (b*2+h) % 16; mm = mel[k]
        if mm is None: continue
        n2 = int(0.3*SR); t2 = np.arange(n2)/SR
        y = (np.sin(2*np.pi*note(mm)*t2) + 0.4*np.sin(4*np.pi*note(mm)*t2) + 0.2*np.sin(2*np.pi*note(mm+12)*t2*1.002))*env(n2, 0.002, 0.06)
        add(mus, y, t0+h*beat/2, 0.22)
    nn = int(0.04*SR); add(mus, bandnoise(nn, 5000, 11000)*env(nn, 0.001, 0.012), t0+beat/2, 0.05)
# soft pad underneath
pad = sum(np.sin(2*np.pi*note(m)*t) for m in (57, 60, 64))*0.04*(0.6+0.4*np.sin(2*np.pi*t/7))
mus += pad
mus *= np.minimum(1, t/0.3)
mus[int(18.38*SR):] *= np.linspace(1, 0.35, N-int(18.38*SR))  # music steps back for the punchline

# ---- sfx ----
sfx = np.zeros(N)
def whoosh(at, d=0.32, g=0.5, lo=300, hi=3500):
    n = int(d*SR); x = bandnoise(n, lo, hi); e = np.sin(np.linspace(0, np.pi, n))**2; add(sfx, x*e, at-d/2, g)
def thump(at, g=0.8, f=60):
    n = int(0.35*SR); tt = np.arange(n)/SR
    x = np.sin(2*np.pi*(f+70*np.exp(-tt*25))*tt)*env(n, 0.002, 0.11) + bandnoise(n, 600, 3000)*env(n, 0.001, 0.025)*0.6
    add(sfx, x, at, g)
def chime(at, notes=(84, 88, 91), g=0.22, step=0.06):
    for i, m in enumerate(notes):
        n = int(0.8*SR); tt = np.arange(n)/SR
        add(sfx, (np.sin(2*np.pi*note(m)*tt)+0.3*np.sin(2*np.pi*note(m)*2.01*tt))*env(n, 0.002, 0.25), at+i*step, g)
def bell(at, g=0.35):
    for k in range(2):
        n = int(0.5*SR); tt = np.arange(n)/SR
        x = sum(a*np.sin(2*np.pi*f*tt) for f, a in [(2350, 1), (3420, 0.6), (5100, 0.35)])*env(n, 0.001, 0.12)
        add(sfx, x, at+k*0.16, g)
def rub(at, g=0.12):
    n = int(0.12*SR); add(sfx, bandnoise(n, 900, 5000)*np.sin(np.linspace(0, np.pi, n)), at, g)
def crickets(a, b, g):
    n = int((b-a)*SR); tt = np.arange(n)/SR
    chirp = (np.sin(2*np.pi*30*tt) > 0.2) * (np.sin(2*np.pi*1.6*tt) > -0.1)
    x = np.sin(2*np.pi*4700*tt)*chirp + 0.6*np.sin(2*np.pi*5300*tt)*np.roll(chirp, 9000)
    e = np.minimum(1, tt/0.4)*np.minimum(1, (tt[-1]-tt)/0.4); add(sfx, x*e, a, g)
def ambience(a, b, lo, hi, g):
    n = int((b-a)*SR); x = bandnoise(n, lo, hi); e = np.minimum(1, np.arange(n)/(0.3*SR))*np.minimum(1, (n-np.arange(n))/(0.3*SR)); add(sfx, x*e, a, g)
def siren(a, b, g):  # German two-tone horn
    n = int((b-a)*SR); tt = np.arange(n)/SR
    f = np.where((tt % 1.2) < 0.6, 440.0, 585.0); ph = 2*np.pi*np.cumsum(f)/SR
    x = np.sign(np.sin(ph))*0.5 + np.sin(ph)*0.5
    x = lp(x, 1800); e = np.minimum(1, tt/0.08); add(sfx, x*e, a, g)

crickets(0, END, 0.025); ambience(0, END, 120, 900, 0.03)
for k in np.arange(0.15, 2.8, 0.42): rub(k, 0.10)
thump(2.85, 0.7)
whoosh(4.0, 0.9, 0.35, 400, 2500)
n = int(1.2*SR); add(sfx, bandnoise(n, 200, 1800)*(0.5+0.5*np.abs(np.sin(np.arange(n)/SR*2*np.pi*7)))*np.sin(np.linspace(0, np.pi, n)), 3.9, 0.12)  # flag flutter
for b in [6.22, 9.1, 11.2, 14.75, 16.85]: whoosh(b, 0.34, 0.45)
chime(6.45, (79, 84, 88), 0.16); chime(7.5, (88, 91, 96), 0.12, 0.05)
ambience(9.1, 12.2, 50, 140, 0.08)    # searchlight hum
thump(10.3, 0.35, 90)
whoosh(12.6, 0.8, 0.3, 300, 2200)
thump(13.84, 0.85); thump(16.4, 0.85)
bell(15.85, 0.28)
for k in np.arange(16.9, 18.4, 0.11): add(sfx, bandnoise(int(0.012*SR), 3000, 8000), k, 0.05)   # chain ticks
n = int(0.5*SR); add(sfx, bandnoise(n, 2500, 7000)*env(n, 0.01, 0.2), 18.42, 0.18)           # brake squeal-ish
siren(18.36, END, 0.11)

vo, vsr = sf.read('vo.wav')
vo = np.interp(np.arange(int(len(vo)*SR/vsr))/SR, np.arange(len(vo))/vsr, vo)
voice = np.zeros(N); voice[:min(N, len(vo))] = vo[:N]
venv = np.convolve(np.abs(voice), np.ones(4410)/4410, 'same'); duck = 1-0.5*np.clip(venv/0.04, 0, 1)
vr = np.sqrt(np.mean(voice[np.abs(voice) > 0.01]**2)); mr = np.sqrt(np.mean(mus**2)); sr_ = np.sqrt(np.mean(sfx**2))+1e-9
mix = voice + mus*duck*(vr/mr)*10**(-13/20) + sfx*duck*(vr/0.3)*0.85
fade = np.ones(N); fade[-int(0.08*SR):] = np.linspace(1, 0, int(0.08*SR)); mix *= fade
mix /= np.max(np.abs(mix))*1.05
sf.write('mix.wav', mix.astype(np.float32), SR); print('mix ok', round(len(mix)/SR, 2))
# master to -14 LUFS (short clips undershoot with plain loudnorm):
# ffmpeg -i mix.wav -af "acompressor=threshold=0.08:ratio=3.5:attack=4:release=90:makeup=1,volume=13.8dB,alimiter=limit=0.82:attack=2:release=60:level=false" -ar 48000 master.wav
# ffmpeg -i video.mp4 -i master.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest final.mp4
