// THE SOUND — piper voice, a dark pulse bed, one sfx per event. Writes out/music.wav + out/events.json.
//   PATH=../sha-trailer/bin:$PATH PIPER_MODEL=/path/en_US-ryan-high.onnx node song.js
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
const missing = [];
const at = (li, w, n = 0) => { const hits = L[li].words.filter((x) => clean(x.w) === w); if (!hits[n]) { missing.push(`${li}:${w}#${n}`); return L[li].t; } return hits[n].t; };
const lineEnd = (li) => L[li].end;

// ---------- events: each one is a sound here and a visible change in L001.tsx ----------
const ev = {
  courseAd: at(0, 'course'), title: lineEnd(0) + 0.35,
  box: at(1, 'table'), cards: at(1, 'open'), fiveMin: at(1, 'five'),
  customer: at(2, 'customer'), supplier: at(2, 'supplier'), ships: at(2, 'ships'), noInv: at(2, 'inventory'), noCost: at(2, 'cost'),
  poster: at(3, 'ninety'), study: at(3, 'study'), blogs: at(3, 'blogs'), frames: at(3, 'month'), ownMath: at(3, 'math'),
  price: at(4, 'thirtynine'), shot: at(4, 'screenshot'),
  product: at(5, 'twelve'), shipping: at(5, 'six'), gone: at(5, 'eighteen'),
  feeFormula: at(6, 'two'), fee: at(6, 'dollar'),
  nrf: at(7, 'nineteen'), tenBoxes: at(7, 'ten'), comesBack: at(7, 'comes'), refund: at(7, 'eighty'),
  left: at(8, 'seventythree'), customers: at(8, 'customers'),
  adsBlock: at(9, 'ads'), triple: at(9, 'triple'), range: at(9, 'thirtyeight'), round: at(9, 'thirtynine'),
  crush: at(10, 'minus'), dashboard: at(10, 'dashboard'), bank: at(10, 'bank'),
  r1: at(11, 'thirtynine'), r2: at(11, 'apps'), r3: at(11, 'theme'), r4: at(11, 'domain'), r5: at(11, 'test'),
  cause: at(12, 'cause'), formula: at(12, 'breakeven'), max: at(12, 'seventythree'), deeper: at(12, 'deeper'),
  lever1: at(13, 'one', 1), lever2: at(13, 'two'), lever3: at(13, 'three'), lever4: at(13, 'four'),
  bundle: at(14, 'bundle'), bundlePrice: at(14, 'sixtyfour'), product2: at(14, 'twentyfour'), shipping2: at(14, 'eight'),
  fee2: at(15, 'eighteen'), refund2: at(15, 'twenty'), left2: at(15, 'twentyseven'), ghost: at(15, 'from'),
  ads2: at(16, 'eleven'), doors: at(16, 'half'), avg: at(16, 'nineteen'), plus: at(16, 'plus'), pulse: at(16, 'pulse'),
  trick: at(17, 'trick'),
  step1: at(18, 'one'), step2: at(18, 'two'), step3: at(18, 'three'), step4: at(18, 'four'), step5: at(18, 'five'), step6: at(18, 'six'), rule: at(18, 'customer', 2),
  guessing: at(19, 'guessing'), vPrice: at(19, 'price'), vSub: at(19, 'subtract'), vLeft: at(19, 'left'), vBreak: at(19, 'breakeven'), vFix: at(19, 'fix'),
  close: L[20].t, passive: at(20, 'passive'), subscribe: at(20, 'subscribe'),
  endScreen: sc.VOICE_END + 0.8,
};
if (missing.length) console.warn('MISSING WORDS:', missing.join(' '));
fs.writeFileSync(path.join(out, 'events.json'), JSON.stringify(ev, null, 1));

// ---------- bed: heartbeat intro + under the crush; a dark pulse elsewhere ----------
const quiet = [[ev.crush - 0.4, ev.crush + 2.2], [ev.endScreen - 1, DURATION]];
const isQuiet = (t) => quiet.some(([a, b]) => t >= a && t < b);
for (let t = 0.3; t < ev.title - 0.5; t += 1.0) drums.addMono(I.heartbeat(), t, 0.5);
for (let t = ev.left; t < ev.crush - 0.4; t += Math.max(0.42, 0.9 - (t - ev.left) * 0.01)) drums.addMono(I.heartbeat(), t, 0.22); // the heart speeds up before the crush
const K = I.kick({ punch: 0.6, tail: 0.4 }), HC = I.hat(false, 3);
clock.eachStep(0, Math.ceil(DURATION / (BEAT * 4)), 8, (t, b, s) => {
  if (t < ev.title || isQuiet(t) || (t > ev.left && t < ev.crush)) return;
  if (s === 0 || s === 4) drums.addMono(K, t, 0.4);
  if (s % 2 === 1) drums.addMono(HC, t, 0.045, 0.15);
});
for (const c of sc.chords) {
  if (c.t0 > DURATION - 2) break;
  const len = Math.min(c.t1, DURATION) - c.t0;
  c.notes.forEach((n, i) => pad.addMono(I.padNote(n, len, { cutoff: 1100, attack: 0.6, release: 1.2 }), c.t0, 0.08, i % 2 ? 0.3 : -0.3));
  if (c.t0 >= ev.title - 0.1 && !isQuiet(c.t0)) {
    bass.addMono(I.bass(c.bass + 12, BEAT * 1.8, { bright: 0.15, sub: 1 }), c.t0, 0.42);
    c.notes.forEach((n, i) => keys.addMono(I.epiano(n + 12, 0.9, { decay: 1.6 }), c.t0 + BEAT * 2 + i * 0.05, 0.06));
  }
}

// ---------- sfx ----------
const S = (fn, t, g) => fx.addMono(fn, t, g);
const tick = (t) => S(I.woodTick(0.8), t, 0.35), thud = (t, f = 90) => S(I.thud(f, 0.1), t, 0.6), pop = (t, p = 1600) => S(I.pop(p), t, 0.4);
const whoosh = (t) => S(I.noiseSweep(0.45, 5000, 500, { q: 1, pink: true }), t - 0.1, 0.28);
const slice = (t) => { S(I.noiseSweep(0.22, 7000, 1500, { q: 1.2, pink: true }), t - 0.05, 0.3); thud(t + 0.15, 120); };
whoosh(ev.courseAd); S(I.subBoom(1.6), ev.title, 0.8); S(I.thwack(), ev.title, 0.6); verb.addMono(I.thwack(), ev.title, 0.4);
thud(ev.box, 70); [ev.cards].forEach(whoosh); pop(ev.fiveMin);
[ev.customer, ev.supplier].forEach((t) => pop(t)); whoosh(ev.ships); thud(ev.noInv, 130); thud(ev.noCost, 110);
thud(ev.poster, 80); S(I.tvClick(), ev.study, 0.5); [0, 0.25, 0.5].forEach((d) => tick(ev.blogs + d)); pop(ev.frames); S(I.paperFwip(1, 3), ev.ownMath, 0.4);
S(I.noiseSweep(0.6, 300, 3000, { q: 1, pink: true }), ev.price - 0.3, 0.3); S(I.paperFwip(1, 2), ev.shot, 0.3);
slice(ev.product); slice(ev.shipping); S(I.bell(880, 0.3), ev.gone, 0.12);
S(I.scribble(0.6), ev.feeFormula, 0.25); slice(ev.fee);
pop(ev.nrf); [0, 1, 2, 3, 4, 5, 6, 7, 8, 9].forEach((k) => tick(ev.tenBoxes + k * 0.06)); S(I.bwomp(), ev.comesBack, 0.35); slice(ev.refund);
S(I.bell(660, 0.4), ev.left, 0.15);
S(I.noiseSweep(1.0, 200, 1200, { q: 1, pink: true }), ev.adsBlock - 0.6, 0.25); thud(ev.adsBlock, 60); pop(ev.triple); pop(ev.range, 1200); thud(ev.round, 100);
S(I.subBoom(1.8), ev.crush, 0.9); thud(ev.crush, 50); S(I.thwack(), ev.crush, 0.7); verb.addMono(I.thwack(), ev.crush, 0.5); whoosh(ev.dashboard); thud(ev.bank, 90);
[ev.r1, ev.r2, ev.r3, ev.r4, ev.r5].forEach((t) => S(I.paperFwip(1.1, 3), t, 0.3));
thud(ev.cause, 120); S(I.scribble(1.0), ev.formula, 0.25); S(I.bell(880, 0.3), ev.max, 0.15); thud(ev.deeper, 60);
[ev.lever1, ev.lever2, ev.lever3, ev.lever4].forEach((t) => { S(I.paperFwip(1.2, 2), t, 0.35); tick(t + 0.15); });
whoosh(ev.bundle); S(I.noiseSweep(0.6, 300, 3000, { q: 1, pink: true }), ev.bundlePrice - 0.3, 0.3); slice(ev.product2); slice(ev.shipping2);
slice(ev.fee2); slice(ev.refund2); S(I.bell(880, 0.3), ev.left2, 0.15); pop(ev.ghost, 900);
thud(ev.ads2, 60); whoosh(ev.doors); pop(ev.avg); S(I.bell(1320, 0.5), ev.plus, 0.2); S(I.heartbeat(), ev.pulse, 0.6); S(I.heartbeat(), ev.pulse + 0.8, 0.6);
pop(ev.trick);
[ev.step1, ev.step2, ev.step3, ev.step4, ev.step5, ev.step6].forEach((t) => tick(t)); thud(ev.rule, 110); S(I.thwack(), ev.rule + 0.05, 0.4);
thud(ev.guessing, 90); [ev.vPrice, ev.vSub, ev.vLeft, ev.vBreak, ev.vFix].forEach((t) => tick(t));
whoosh(ev.passive); pop(ev.subscribe, 1800); S(I.subBoom(1.6), ev.endScreen, 0.4);

MIX.duck([drums, bass, keys, pad], VO.bus, { depth: 0.55 });
const stems = { voice: VO.bus, drums, bass, keys, pad, fx, verb: reverb(verb, { room: 0.7, damp: 0.4 }) };
const GAIN = { voice: 1.0, drums: 0.42, bass: 0.45, keys: 0.4, pad: 0.55, fx: 0.7, verb: 0.6 };
const mix = MIX.mixdown(stems, GAIN, {});
MIX.highpass(mix, 30);
MIX.fadeOut(mix, DURATION - 3, DURATION);
const M = MIX.master(mix, 0.8, undefined, { lufs: -14 });
MIX.writeWav(path.join(out, 'music.wav'), mix);
console.log(`music.wav ${DURATION}s ${M.lufs !== undefined ? M.lufs.toFixed(1) + ' LUFS' : ''} voice=${VO.engine}`);
