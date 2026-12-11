// THE SOUND — piper voice, a warm pulse bed, one sfx per event. Writes out/music.wav + out/events.json.
//   PATH=../sha-trailer/bin:$PATH PIPER_MODEL=/path/en_US-ryan-high.onnx node song.js
const fs = require('fs');
const path = require('path');
const { SR, Bus, reverb } = require('../sha-engine/audio/dsp');
const I = require('../sha-engine/audio/instruments');
const MIX = require('../sha-engine/audio/mix');
const Voice = require('../sha-engine/audio/voice');
const sc = require('./score');
const { BEAT, DURATION, clock } = sc;
const out = path.join(__dirname, 'out');
fs.mkdirSync(out, { recursive: true });
const N = Math.ceil(DURATION * SR);
const bus = () => new Bus(N);
const drums = bus(), bass = bus(), keys = bus(), pad = bus(), fx = bus(), verb = bus();

const VO = Voice.speak(sc.vo, { out, length: DURATION });
const L = VO.lines;
const clean = (w) => w.toLowerCase().replace(/[^a-z0-9]/g, '');
const missing = [];
const at = (li, w, n = 0) => { const hits = L[li].words.filter((x) => clean(x.w) === w); if (!hits[n]) { missing.push(`${li}:${w}#${n}`); return L[li].t; } return hits[n].t; };
const lineEnd = (li) => L[li].end;

// ---------- events: each one is a sound here and a visible change in L002.tsx ----------
const ev = {
  pay: at(0, 'pay'), driver: at(0, 'driver'), rest: at(0, 'rest'), title: lineEnd(0) + 0.3,
  s1: L[1].t, losses: at(1, 'losses'), cut: at(1, 'cut'), example: at(1, 'example'), fPay: at(1, 'pay'), fKeeps: at(1, 'keeps'), fGets: at(1, 'gets'), fEats: at(1, 'eats'), finally: at(1, 'finally'),
  s2: L[2].t, owns: at(2, 'owns'), employees: at(2, 'employees'), matches: at(2, 'matches'), needs: at(2, 'needs'), withCar: at(2, 'car'), users: at(2, 'million'), trips: at(2, 'trips'), software: at(2, 'software'),
  s3: L[3].t, discounts: at(3, 'discounts'), bonuses: at(3, 'bonuses'), wins: at(3, 'wins'), deficit: at(3, 'accumulated'), quote: at(3, 'incurred'), turned: at(3, 'turned'), p23: at(3, 'profit'), p25: at(3, 'ten'), changed: at(3, 'changed'),
  s4: L[4].t, sentence: at(4, 'sentence'), fixedPct: at(4, 'percentage'), diff: at(4, 'difference'), again: at(4, 'again'), upfront: at(4, 'up'), timeDist: at(4, 'distance'), between: at(4, 'between', 1), notComm: at(4, 'commission'), twoPrices: at(4, 'prices'),
  s5: L[5].t, uk20: at(5, 'twenty'), uk25: at(5, 'twentyfive'), math: at(5, 'math'), replaced: at(5, 'replaced'), algorithm: at(5, 'algorithm'), oxford: at(5, 'oxford'), varies: at(5, 'varies'),
  s6: L[6].t, disagree: at(6, 'disagree'), c21: at(6, 'twentyone'), oxTeam: at(6, 'oxford'), c29: at(6, 'twentynine'), half: at(6, 'half', 1), columbia: at(6, 'columbia'), c42: at(6, 'fortytwo'), c50: at(6, 'fifty'), small: at(6, 'small'), offer: at(6, 'offer'), price: at(6, 'price'), split: at(6, 'split'),
  s7: L[7].t, d21: at(7, 'twentyone'), d42: at(7, 'fortytwo'), brings: at(7, 'brings'), tripMiles: at(7, 'ten'), pickup: at(7, 'pick'), irs: at(7, 'irs'), rate: at(7, 'seventysix'), fuel: at(7, 'fuel'), wear: at(7, 'wear'), ins: at(7, 'insurance'), value: at(7, 'value'), fourteen: at(7, 'fourteen'), k13: at(7, 'thirteen'), k676: at(7, 'seventysix', 1), same: at(7, 'same'), jobs: at(7, 'jobs'),
  s8: L[8].t, shift: at(8, 'shift'), fell: at(8, 'fell'), p22: at(8, 'twentytwo'), p19: at(8, 'nineteen'), carCosts: at(8, 'costs'), weekly: at(8, 'weekly'), rightNow: at(8, 'now', 1),
  s9: L[9].t, loop: at(9, 'loop'), loopA: at(9, 'riders'), loopB: at(9, 'attract'), loopC: at(9, 'even'), spike: at(9, 'spikes'), rain: at(9, 'rain'), rises: at(9, 'rises'), newcomer: at(9, 'newcomer'), empty: at(9, 'empty'), buying: at(9, 'buying'), loopEnd: at(9, 'loop', 1),
  s10: L[10].t, profit10: at(10, 'ten'), tax: at(10, 'tax'), six4: at(10, 'six'), notRides: at(10, 'rides'), opInc: at(10, 'operating'), oi24: at(10, 'two'), oi25: at(10, 'five', 1), engine: at(10, 'engine'), rev30: at(10, 'thirty'), rev52: at(10, 'fiftytwo'),
  s11: L[11].t, riskIns: at(11, 'insurance'), riskReg: at(11, 'regulation'), mexico: at(11, 'mexicos'), nz: at(11, 'zealands'), robo: at(11, 'robotaxis'), waymo: at(11, 'waymo'), aurora: at(11, 'aurora'), removes: at(11, 'removes'), ownCars: at(11, 'own'), carry: at(11, 'carry'),
  s12: L[12].t, smallBiz: at(12, 'business'), perMile: at(12, 'mile'), screen: at(12, 'screen'), countMiles: at(12, 'count'), home: at(12, 'home'), know: at(12, 'know'), costLess: at(12, 'less'), costMore: at(12, 'more'), yours: at(12, 'yours'),
  s13: L[13].t, problem: at(13, 'problem'), loop13: at(13, 'loop'), riderPays: at(13, 'rider'), gap13: at(13, 'gap'), holds: at(13, 'holds'), copy: at(13, 'copy'), idea: at(13, 'idea'), cleaners: at(13, 'cleaners'), nobody: at(13, 'nobody'),
  s14: L[14].t, second: at(14, 'second'), duolingo: at(14, 'duolingo'),
  endScreen: sc.VOICE_END + 0.8,
};
if (missing.length) console.warn('MISSING WORDS:', missing.join(' '));
// sanity: events inside each line must be in time order
fs.writeFileSync(path.join(out, 'events.json'), JSON.stringify(ev, null, 1));

// ---------- bed ----------
const quiet = [[ev.deficit - 0.3, ev.deficit + 2.0], [ev.split - 0.2, ev.split + 1.6], [ev.endScreen - 1, DURATION]];
const isQuiet = (t) => quiet.some(([a, b]) => t >= a && t < b);
const K = I.kick({ punch: 0.5, tail: 0.35 }), HC = I.hat(false, 3);
clock.eachStep(0, Math.ceil(DURATION / (BEAT * 4)), 8, (t, b, s) => {
  if (t < ev.title || isQuiet(t)) return;
  if (s === 0 || s === 4) drums.addMono(K, t, 0.36);
  if (s % 2 === 1) drums.addMono(HC, t, 0.04, 0.15);
});
for (const c of sc.chords) {
  if (c.t0 > DURATION - 2) break;
  const len = Math.min(c.t1, DURATION) - c.t0;
  c.notes.forEach((n, i) => pad.addMono(I.padNote(n, len, { cutoff: 1300, attack: 0.6, release: 1.2 }), c.t0, 0.08, i % 2 ? 0.3 : -0.3));
  if (c.t0 >= ev.title - 0.1 && !isQuiet(c.t0)) {
    bass.addMono(I.bass(c.bass + 12, BEAT * 1.8, { bright: 0.2, sub: 1 }), c.t0, 0.4);
    c.notes.forEach((n, i) => keys.addMono(I.epiano(n + 12, 0.9, { decay: 1.6 }), c.t0 + BEAT * 2 + i * 0.05, 0.06));
  }
}

// ---------- sfx ----------
const S = (fn, t, g) => fx.addMono(fn, t, g);
const tick = (t) => S(I.woodTick(0.8), t, 0.35), thud = (t, f = 90) => S(I.thud(f, 0.1), t, 0.6), pop = (t, p = 1600) => S(I.pop(p), t, 0.4);
const whoosh = (t) => S(I.noiseSweep(0.45, 5000, 500, { q: 1, pink: true }), t - 0.1, 0.28);
const coin = (t) => S(I.bell(1760, 0.25), t, 0.1);
const slice = (t) => { S(I.noiseSweep(0.22, 7000, 1500, { q: 1.2, pink: true }), t - 0.05, 0.3); thud(t + 0.15, 120); };
const fwip = (t) => S(I.paperFwip(1.1, 3), t, 0.3);
for (let t = 0.2; t < ev.title - 0.4; t += 1.0) drums.addMono(I.heartbeat(), t, 0.4);
coin(ev.pay); slice(ev.driver); pop(ev.rest); S(I.subBoom(1.6), ev.title, 0.8); S(I.thwack(), ev.title, 0.6); verb.addMono(I.thwack(), ev.title, 0.4);
thud(ev.losses, 60); whoosh(ev.cut); fwip(ev.example); [ev.fPay, ev.fKeeps, ev.fGets, ev.fEats].forEach((t) => tick(t)); pop(ev.finally);
pop(ev.owns, 900); pop(ev.employees, 1100); whoosh(ev.matches); pop(ev.needs); pop(ev.withCar, 1200); [0, 0.15, 0.3].forEach((d) => tick(ev.users + d)); [0, 0.15, 0.3].forEach((d) => tick(ev.trips + d)); S(I.bell(880, 0.3), ev.software, 0.12);
[ev.discounts, ev.bonuses].forEach((t) => [0, 0.12, 0.24, 0.36].forEach((d) => coin(t + d))); thud(ev.wins, 110);
S(I.subBoom(1.8), ev.deficit, 0.8); thud(ev.deficit, 50); S(I.tvClick(), ev.quote, 0.5); whoosh(ev.turned); S(I.bell(660, 0.4), ev.p23, 0.15); S(I.bell(990, 0.4), ev.p25, 0.18); pop(ev.changed, 700);
fwip(ev.sentence); S(I.scribble(0.6), ev.fixedPct, 0.22); S(I.scribble(0.9), ev.diff, 0.25); thud(ev.again, 110); pop(ev.upfront); pop(ev.timeDist, 1100); S(I.noiseSweep(0.5, 300, 2500, { q: 1, pink: true }), ev.between - 0.2, 0.3); coin(ev.between + 0.3); thud(ev.notComm, 90); S(I.thwack(), ev.twoPrices, 0.5);
pop(ev.uk20); pop(ev.uk25, 1300); tick(ev.math); whoosh(ev.replaced); [0, 0.3, 0.6, 0.9].forEach((d) => tick(ev.algorithm + d)); fwip(ev.oxford); thud(ev.varies, 100);
thud(ev.disagree, 90); [ev.c21, ev.c29, ev.c42, ev.c50].forEach((t) => thud(t, 140)); [ev.oxTeam, ev.columbia].forEach(fwip); pop(ev.half); S(I.bwomp(), ev.small, 0.3); pop(ev.offer, 1300); pop(ev.price, 1000); S(I.subBoom(1.4), ev.split, 0.6); S(I.thwack(), ev.split, 0.5);
[ev.d21, ev.d42].forEach((t) => [0, 0.1, 0.2].forEach((d) => coin(t + d))); thud(ev.brings, 80); whoosh(ev.tripMiles); whoosh(ev.pickup); fwip(ev.irs); pop(ev.rate); [ev.fuel, ev.wear, ev.ins, ev.value].forEach(slice); S(I.bell(880, 0.3), ev.k13, 0.15); S(I.bell(587, 0.4), ev.k676, 0.15); thud(ev.jobs, 90);
whoosh(ev.shift); S(I.bwomp(), ev.fell, 0.3); pop(ev.p22); pop(ev.p19, 1000); fwip(ev.weekly); pop(ev.rightNow, 1800);
whoosh(ev.loop); [ev.loopA, ev.loopB, ev.loopC].forEach((t) => tick(t)); S(I.noiseSweep(1.2, 200, 1800, { q: 1, pink: true }), ev.rain - 0.4, 0.2); pop(ev.rises); S(I.bwomp(), ev.empty, 0.3); S(I.bell(880, 0.4), ev.loopEnd, 0.15);
S(I.bell(990, 0.4), ev.profit10, 0.12); slice(ev.tax); pop(ev.six4); thud(ev.opInc, 110); pop(ev.oi24); pop(ev.oi25, 1300); whoosh(ev.engine); thud(ev.rev30, 100);
[ev.riskIns, ev.riskReg, ev.robo].forEach((t) => S(I.tvClick(), t, 0.4)); pop(ev.mexico); pop(ev.nz); whoosh(ev.waymo); S(I.bwomp(), ev.aurora, 0.3); whoosh(ev.removes); thud(ev.carry, 60);
thud(ev.smallBiz, 100); tick(ev.perMile); tick(ev.countMiles); tick(ev.home); tick(ev.know); pop(ev.costLess); pop(ev.costMore, 1000); S(I.bell(880, 0.4), ev.yours, 0.15);
thud(ev.problem, 90); [ev.riderPays, ev.gap13, ev.holds].forEach((t) => S(I.paperFwip(1.2, 2), t, 0.35)); whoosh(ev.copy); [0, 0.2, 0.4].forEach((d) => pop(ev.cleaners + d, 1200 + d * 800)); S(I.bwomp(), ev.nobody, 0.3);
pop(ev.second, 700); whoosh(ev.duolingo); S(I.subBoom(1.6), ev.endScreen, 0.4);

MIX.duck([drums, bass, keys, pad], VO.bus, { depth: 0.55 });
const stems = { voice: VO.bus, drums, bass, keys, pad, fx, verb: reverb(verb, { room: 0.7, damp: 0.4 }) };
const GAIN = { voice: 1.0, drums: 0.4, bass: 0.42, keys: 0.42, pad: 0.55, fx: 0.7, verb: 0.6 };
const mix = MIX.mixdown(stems, GAIN, {});
MIX.highpass(mix, 30);
MIX.fadeOut(mix, DURATION - 3, DURATION);
const M = MIX.master(mix, 0.8, undefined, { lufs: -14 });
MIX.writeWav(path.join(out, 'music.wav'), mix);
console.log(`music.wav ${DURATION}s ${M.lufs !== undefined ? M.lufs.toFixed(1) + ' LUFS' : ''} voice=${VO.engine}`);
