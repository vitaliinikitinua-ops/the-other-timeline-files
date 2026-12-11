// SIDE HUSTLE AUTOPSY — Long #001 "Full Autopsy: Dropshipping". THE SCORE.
// Voice lines come from scripts/L001-full-autopsy-dropshipping.md (lines.txt), placed back to back with
// gaps; durations.txt holds the piper Ryan @ length_scale 1.15 lengths measured before placement.
const fs = require('fs');
const path = require('path');
const MU = require('../sha-engine/music');
const { m, makeClock, makeChords } = MU;
const texts = fs.readFileSync(path.join(__dirname, 'lines.txt'), 'utf8').trim().split('\n');
const durs = fs.readFileSync(path.join(__dirname, 'durations.txt'), 'utf8').trim().split('\n').map(Number);
const GAP = 1.4;
const EXTRA = { 0: 2.4, 3: 0.5, 10: 2.0, 12: 0.8, 13: 1.6, 17: 1.2, 18: 1.0, 19: 1.0 }; // breathing room for visual beats
const vo = [];
let t = 1.6; // ECG intro
texts.forEach((text, i) => { vo.push({ at: +t.toFixed(2), text }); t += durs[i] + GAP + (EXTRA[i] || 0); });
const END_HOLD = 15; // end screen (5–20 s allowed)
const VOICE_END = vo[vo.length - 1].at + durs[durs.length - 1];
const DURATION = Math.ceil(VOICE_END + END_HOLD);
const clock = makeClock({ bpm: 80, offset: 0 });
const { T, BEAT } = clock;
const bars = Math.ceil(DURATION / (BEAT * 4)) + 1;
const { chords } = makeChords(clock, {
  Am: { notes: ['A3', 'C4', 'E4'], bass: 'A1' },
  F: { notes: ['A3', 'C4', 'F4'], bass: 'F1' },
  C: { notes: ['G3', 'C4', 'E4'], bass: 'C2' },
  E: { notes: ['G#3', 'B3', 'E4'], bass: 'E1' },
  Dm: { notes: ['F3', 'A3', 'D4'], bass: 'D2' },
}, Array.from({ length: bars }, (_, b) => [b, 0, 4, ['Am', 'F', 'C', 'E', 'Am', 'F', 'Dm', 'E'][b % 8]]));
module.exports = { DURATION, VOICE_END, clock, T, BEAT, m, chords, vo };
if (require.main === module) { console.log('DURATION', DURATION, 'voice end', VOICE_END.toFixed(1)); vo.forEach((v, i) => console.log(i, v.at, v.text.slice(0, 40))); }
