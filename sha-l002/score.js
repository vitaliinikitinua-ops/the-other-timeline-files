// SIDE HUSTLE AUTOPSY — Long #002 "Where Your $30 Uber Ride Actually Goes". THE SCORE.
// Voice lines: lines.txt (spoken form of scripts/L002-uber-two-prices.md); durations.txt = piper Ryan @ 1.15, measured.
const fs = require('fs');
const path = require('path');
const MU = require('../sha-engine/music');
const { m, makeClock, makeChords } = MU;
const texts = fs.readFileSync(path.join(__dirname, 'lines.txt'), 'utf8').trim().split('\n');
const durs = fs.readFileSync(path.join(__dirname, 'durations.txt'), 'utf8').trim().split('\n').map(Number);
const GAP = 1.4;
const EXTRA = { 0: 2.2, 3: 0.8, 4: 0.8, 6: 1.0, 7: 1.4, 9: 0.6, 10: 1.0, 11: 0.8, 12: 0.6, 13: 1.4 }; // room for visual beats
const vo = [];
let t = 1.2;
texts.forEach((text, i) => { vo.push({ at: +t.toFixed(2), text }); t += durs[i] + GAP + (EXTRA[i] || 0); });
const END_HOLD = 15;
const VOICE_END = vo[vo.length - 1].at + durs[durs.length - 1];
const DURATION = Math.ceil(VOICE_END + END_HOLD);
const clock = makeClock({ bpm: 84, offset: 0 });
const { BEAT } = clock;
const bars = Math.ceil(DURATION / (BEAT * 4)) + 1;
const { chords } = makeChords(clock, {
  C: { notes: ['G3', 'C4', 'E4'], bass: 'C2' },
  G: { notes: ['G3', 'B3', 'D4'], bass: 'G1' },
  Am: { notes: ['A3', 'C4', 'E4'], bass: 'A1' },
  F: { notes: ['A3', 'C4', 'F4'], bass: 'F1' },
  Dm: { notes: ['F3', 'A3', 'D4'], bass: 'D2' },
  E: { notes: ['G#3', 'B3', 'E4'], bass: 'E1' },
}, Array.from({ length: bars }, (_, b) => [b, 0, 4, ['Am', 'F', 'C', 'G', 'Am', 'F', 'Dm', 'E'][b % 8]]));
module.exports = { DURATION, VOICE_END, clock, BEAT, m, chords, vo };
if (require.main === module) { console.log('DURATION', DURATION, 'voice end', VOICE_END.toFixed(1)); vo.forEach((v, i) => console.log(i, v.at, v.text.slice(0, 40))); }
