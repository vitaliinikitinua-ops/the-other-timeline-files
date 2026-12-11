// THE SOUND — voiceover (piper), a quiet lo-fi bed ducked under it, and one sfx per event in score.js.
//   PIPER_MODEL=/path/en_US-ryan-high.onnx LUFS=-14 node song.js
const path = require('path');
const { SR, Bus, reverb } = require('./engine/audio/dsp');
const I = require('./engine/audio/instruments');
const MIX = require('./engine/audio/mix');
const Voice = require('./engine/audio/voice');
const sc = require('./score');
const { BEAT, DURATION, m, ev, clock } = sc;

const out = path.join(__dirname, 'out');
const N = Math.ceil(DURATION * SR);
const bus = () => new Bus(N);
const drums = bus(), bass = bus(), keys = bus(), fx = bus(), verb = bus(), noise = bus();

// ---------- voice ----------
const VO = Voice.speak(sc.vo, { out, length: DURATION });

// ---------- lo-fi bed (quiet; it lives under the voice) ----------
const K = I.kick({ punch: 0.4, tail: 0.5 }), SN = I.snare({ tone: 0.3, snap: 0.4, decay: 0.15 }), HC = I.hat(false, 3);
clock.eachStep(0, 16, 8, (t, b, s) => {
  if (t > ev.next + 0.5) return;
  if (t >= ev.stop - 0.35 && t < ev.oneNum + 0.2) return; // drop-out around STOP
  if (t >= ev.ads - 0.3 && t < ev.ads + 0.6) return; // and around the crush
  if (s === 0 || s === 5) drums.addMono(K, t, 0.5);
  if (s === 2 || s === 6) drums.addMono(SN, t, 0.25);
  drums.addMono(HC, t + (s % 2 ? 0.04 : 0), s % 2 ? 0.07 : 0.11, 0.2);
});
for (const c of sc.chords) {
  if (c.t0 > ev.next + 0.5) break;
  c.notes.forEach((n, i) => keys.addMono(I.epiano(n, Math.min(c.t1, DURATION) - c.t0 - 0.1, { decay: 1.4 }), c.t0 + i * 0.03, 0.16, i % 2 ? 0.25 : -0.25));
  bass.addMono(I.bass(c.bass + 12, BEAT * 1.6, { bright: 0.2, sub: 0.9 }), c.t0, 0.45);
  bass.addMono(I.bass(c.bass + 12, BEAT * 0.8, { bright: 0.2, sub: 0.9 }), c.t0 + BEAT * 2.5, 0.35);
}
noise.addMono(I.vinyl(DURATION, { crackle: 0.5, hiss: 0.3 }), 0, 0.5);

// ---------- sfx, one per event ----------
fx.addMono(I.thwack(), ev.stop, 0.9); fx.addMono(I.subBoom(0.8), ev.stop, 0.6);
fx.addMono(I.pop(1.2), ev.oneNum, 0.5);
fx.addMono(I.noiseSweep(0.35, 6000, 500, { q: 1, pink: true }), ev.morgue - 0.02, 0.35); // sheet whoosh
fx.addMono(I.thud(70, 0.1), ev.morgue, 0.6);
fx.addMono(I.thud(120, 0.06), ev.stamp, 0.8); fx.addMono(I.woodTick(0.6), ev.stamp, 0.5);
fx.addMono(I.paperFwip(1.0, 3), ev.priceIn - 0.03, 0.3);
const line5 = VO.lines[4];
const clean = (w) => w.toLowerCase().replace(/[^a-z]/g, '');
const blockTimes = sc.blockWords.map((bw) => (line5.words.find((w) => clean(w.w) === bw) || {}).t).filter((x) => x != null);
blockTimes.forEach((t, i) => fx.addMono(I.woodTick(1 - i * 0.1), t + 0.12, 0.35));
fx.addMono(I.noiseSweep(0.4, 300, 3000, { q: 1, pink: true }), ev.ads - 0.4, 0.25);
fx.addMono(I.subBoom(1.4), ev.ads, 0.8); fx.addMono(I.thud(55, 0.2), ev.ads, 0.9);
fx.addMono(I.bwomp(), ev.hobby, 0.45);
fx.addMono(I.thwack(), ev.tag, 0.8); fx.addMono(I.thud(140, 0.08), ev.tag, 0.8);
fx.addMono(I.bell(880, 1.2), ev.ppo, 0.18);
fx.addMono(I.noiseSweep(0.45, 5000, 400, { q: 1, pink: true }), ev.next - 0.05, 0.3);
verb.addMono(I.thwack(), ev.stop, 0.2);

// ---------- mix ----------
MIX.duck([drums, bass, keys], VO.bus, { depth: 0.6 });
const stems = { voice: VO.bus, drums, bass, keys, fx, noise, verb: reverb(verb, { room: 0.6, damp: 0.4 }) };
const GAIN = { voice: 1.0, drums: 0.35, bass: 0.5, keys: 0.55, fx: 0.7, noise: 0.25, verb: 0.6 };
const mix = MIX.mixdown(stems, GAIN, { stemDir: process.env.STEMS ? out : null });
MIX.highpass(mix, 30);
MIX.fadeOut(mix, DURATION - 1.5, DURATION);
const M = MIX.master(mix, 0.8, undefined, { lufs: process.env.LUFS ? parseFloat(process.env.LUFS) : -14 });
MIX.writeWav(path.join(out, 'music.wav'), mix);
console.log(`wrote out/music.wav (${DURATION}s, ${M.lufs !== undefined ? M.lufs.toFixed(1) + ' LUFS' : ''}), voice engine: ${VO.engine}, block words at ${blockTimes.map((t) => t.toFixed(2)).join(', ')}`);
