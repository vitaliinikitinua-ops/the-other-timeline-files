// THE SOUND — piper voice, a dark pulse bed, one sfx per event. Writes out/music.wav + out/events.json.
//   PATH=$PWD/bin:$PATH PIPER_MODEL=/path/en_US-ryan-high.onnx node song.js
const fs = require('fs');
const path = require('path');
const { SR, Bus, reverb } = require('../sha-engine/audio/dsp');
const I = require('../sha-engine/audio/instruments');
const MIX = require('../sha-engine/audio/mix');
const Voice = require('../sha-engine/audio/voice');
const sc = require('./score');
const { BEAT, DURATION, m, clock } = sc;
const out = path.join(__dirname, 'out');
const N = Math.ceil(DURATION * SR);
const bus = () => new Bus(N);
const drums = bus(), bass = bus(), keys = bus(), pad = bus(), fx = bus(), verb = bus();

const VO = Voice.speak(sc.vo, { out, length: DURATION });
const L = VO.lines;
const clean = (w) => w.toLowerCase().replace(/[^a-z0-9]/g, '');
const word = (li, w, n = 0) => { const hits = L[li].words.filter((x) => clean(x.w) === w); if (!hits[n]) throw new Error(`word ${w} not in line ${li}`); return hits[n]; };
const at = (li, w, n) => word(li, w, n).t;
const end = (li, w, n) => word(li, w, n).end;

// ---------- events: every one is a sound here and a visible change in Trailer.tsx ----------
const ev = {
  lamp: 0.15,
  course: at(0, 'course'), store: at(0, 'store'), app: at(0, 'app'),
  cost: at(0, 'cost'),
  forty: at(1, 'fortydollar'), lost: at(1, 'lost'), ad: at(1, 'ad'),
  shots: at(2, 'screenshots'), flip: end(2, 'part'),
  title: L[3].t - 0.35,
  table: at(4, 'table'), hustle: at(4, 'side'), startup: at(4, 'startup'), appday: at(4, 'an', 0),
  cut: at(5, 'open'), pays: at(5, 'pays'), costs: at(5, 'costs'), left: at(5, 'left'),
  real: at(6, 'real'), example: at(6, 'example'), which: at(6, 'which', 1),
  hype: at(7, 'hype'), math: at(7, 'math'),
  sub: at(8, 'subscribe'), body: at(8, 'body'),
  end: DURATION - 2.6,
};
fs.writeFileSync(path.join(out, 'events.json'), JSON.stringify(ev, null, 1));

// ---------- bed: heartbeat intro, then a dark pulse from the title on ----------
for (let t = 1.2; t < ev.title - 0.6; t += 1.1) drums.addMono(I.heartbeat(), t, 0.55);
const K = I.kick({ punch: 0.7, tail: 0.45 }), HC = I.hat(false, 3);
clock.eachStep(0, 17, 8, (t, b, s) => {
  if (t < ev.title || t > ev.end) return;
  if (t >= ev.hype - 0.2 && t < ev.math + 0.5) return; // silence for "no hype"
  if (s === 0 || s === 4) drums.addMono(K, t, 0.55);
  if (s % 2 === 1) drums.addMono(HC, t, 0.06, 0.15);
});
for (const c of sc.chords) {
  if (c.t0 > ev.end) break;
  const len = Math.min(c.t1, DURATION) - c.t0;
  c.notes.forEach((n, i) => pad.addMono(I.padNote(n, len, { cutoff: c.t0 < ev.title ? 700 : 1400, attack: 0.6, release: 1.2 }), c.t0, 0.10, i % 2 ? 0.3 : -0.3));
  if (c.t0 >= ev.title - 0.1) {
    bass.addMono(I.bass(c.bass + 12, BEAT * 1.8, { bright: 0.15, sub: 1 }), c.t0, 0.5);
    c.notes.forEach((n, i) => keys.addMono(I.epiano(n + 12, 0.9, { decay: 1.6 }), c.t0 + BEAT * 2 + i * 0.05, 0.08));
  }
}
pad.addMono(I.padNote(m('A1'), ev.title, { cutoff: 400, attack: 2, release: 1 }), 0, 0.25); // drone

// ---------- sfx ----------
fx.addMono(I.tvClick(), ev.lamp, 0.6); fx.addMono(I.glass(3, { size: 0.6 }), ev.lamp + 0.05, 0.12);
[ev.course, ev.store, ev.app].forEach((t, i) => fx.addMono(I.thud(110 + i * 25, 0.07), t, 0.5));
fx.addMono(I.noiseSweep(0.5, 400, 4000, { q: 1, pink: true }), ev.cost - 0.4, 0.25);
fx.addMono(I.pop(1400), ev.forty, 0.45);
fx.addMono(I.subBoom(1.2), ev.lost, 0.7); fx.addMono(I.thud(60, 0.18), ev.lost, 0.8);
fx.addMono(I.paperFwip(1.0, 3), ev.shots, 0.35);
fx.addMono(I.thwack(), ev.flip, 0.6);
fx.addMono(I.noiseSweep(1.2, 200, 6000, { q: 1.4, pink: true }), ev.title - 1.2, 0.35);
fx.addMono(I.subBoom(2.0), ev.title, 0.9); fx.addMono(I.thwack(), ev.title, 0.7); verb.addMono(I.thwack(), ev.title, 0.4);
fx.addMono(I.thud(70, 0.12), ev.table, 0.8);
[ev.hustle, ev.startup, ev.appday].forEach((t) => fx.addMono(I.woodTick(0.8), t, 0.4));
fx.addMono(I.noiseSweep(0.35, 6000, 800, { q: 1, pink: true }), ev.cut - 0.1, 0.4); fx.addMono(I.thwack(), ev.cut + 0.1, 0.5);
[ev.pays, ev.costs, ev.left].forEach((t, i) => fx.addMono(I.bell(660 + i * 220, 0.25), t, 0.12));
fx.addMono(I.thud(130, 0.06), ev.real, 0.6); fx.addMono(I.thud(130, 0.06), ev.example, 0.6);
fx.addMono(I.pop(2200), ev.math, 0.4);
fx.addMono(I.pop(1800), ev.sub, 0.5);
fx.addMono(I.noiseSweep(0.5, 5000, 400, { q: 1, pink: true }), ev.body, 0.35);
fx.addMono(I.subBoom(1.6), ev.end, 0.5);

MIX.duck([drums, bass, keys, pad], VO.bus, { depth: 0.55 });
const stems = { voice: VO.bus, drums, bass, keys, pad, fx, verb: reverb(verb, { room: 0.7, damp: 0.4 }) };
const GAIN = { voice: 1.0, drums: 0.45, bass: 0.5, keys: 0.45, pad: 0.6, fx: 0.7, verb: 0.6 };
const mix = MIX.mixdown(stems, GAIN, {});
MIX.highpass(mix, 30);
MIX.fadeOut(mix, DURATION - 1.2, DURATION);
const M = MIX.master(mix, 0.8, undefined, { lufs: -14 });
MIX.writeWav(path.join(out, 'music.wav'), mix);
console.log(`music.wav ${DURATION}s ${M.lufs !== undefined ? M.lufs.toFixed(1) + ' LUFS' : ''} voice=${VO.engine}`);
console.log(Object.entries(ev).map(([k, v]) => `${k}=${v.toFixed(2)}`).join(' '));
