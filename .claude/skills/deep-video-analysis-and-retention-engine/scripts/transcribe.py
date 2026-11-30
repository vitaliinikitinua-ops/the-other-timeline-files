"""transcribe.py <audio.wav> <out.txt> [model=small.en]  -> '[start-end] text' per segment.
Loads audio via wave+numpy because some faster-whisper/PyAV version combos crash in decode_audio
(TypeError: open() got an unexpected keyword argument 'metadata_errors'). Use --lang for non-English."""
import sys, wave, numpy as np
from faster_whisper import WhisperModel
audio, out = sys.argv[1], sys.argv[2]
model = sys.argv[3] if len(sys.argv) > 3 else "small.en"
lang = sys.argv[sys.argv.index("--lang")+1] if "--lang" in sys.argv else "en"
w = wave.open(audio); a = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32)/32768
m = WhisperModel(model, device="cpu", compute_type="int8")
segs, _ = m.transcribe(a, language=lang)
with open(out, "w") as f:
    for s in segs: f.write(f"[{s.start:7.2f}-{s.end:7.2f}] {s.text.strip()}\n"); f.flush()
print("done")
