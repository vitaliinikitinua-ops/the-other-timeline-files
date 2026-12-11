// SIDE HUSTLE AUTOPSY — channel trailer. THE SCORE: voice lines + music clock.
// Picture is rendered in Remotion (sha-studio/src/Trailer.tsx); it reads out/voice.json + out/events.json.
const MU = require('../sha-engine/music');
const { m, makeClock, makeChords } = MU;
const DURATION = 50;
const clock = makeClock({ bpm: 80, offset: 0 }); // 1 beat = 0.75 s, 1 bar = 3 s
const { T, BEAT } = clock;
// measured with piper Ryan @ length_scale 1.15 (seconds in comments)
const vo = [
  { at: 0.40, text: "Before you pay for a course, a store, or an app idea in 2026, find out what's left after every cost." }, // 7.94
  { at: 8.90, text: 'In our example store, a forty-dollar sale lost twenty dollars, once we paid for the ad that brought it in.' }, // 6.26
  { at: 15.70, text: 'Screenshots show you the sales. Nobody shows you that part.' }, // 3.59
  { at: 20.20, text: "This is Side Hustle Autopsy. I'm the Coroner." }, // 2.82
  { at: 23.70, text: 'Every video, one business goes on the table. A side hustle. A startup. An app you use every day.' }, // 6.16
  { at: 30.40, text: "We cut it open. Who pays. What it costs. And what's left." }, // 3.58
  { at: 34.60, text: "Real numbers, with sources, where they exist. Example numbers where they don't. And I'll always tell you which is which." }, // 6.59
  { at: 41.80, text: 'No hype. Just the math.' }, // 1.37
  { at: 43.90, text: 'Subscribe. The next body is already on the table.' }, // 3.23
];
const { chords } = makeChords(clock, {
  Am: { notes: ['A3', 'C4', 'E4'], bass: 'A1' },
  F: { notes: ['A3', 'C4', 'F4'], bass: 'F1' },
  C: { notes: ['G3', 'C4', 'E4'], bass: 'C2' },
  E: { notes: ['G#3', 'B3', 'E4'], bass: 'E1' },
}, Array.from({ length: 17 }, (_, b) => [b, 0, 4, ['Am', 'F', 'C', 'E'][b % 4]]));
module.exports = { DURATION, clock, T, BEAT, m, chords, vo };
