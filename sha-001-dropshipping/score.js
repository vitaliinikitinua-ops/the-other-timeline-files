// SIDE HUSTLE AUTOPSY #001 — "Is Dropshipping Actually Dead in 2026?"
// THE SCORE: single source of truth for voice, music, sfx and picture.
(function () {
  const node = typeof require !== 'undefined';
  const U = node ? require('./engine/util') : globalThis.U;
  const MU = node ? require('./engine/music') : globalThis.MUSIC;
  const { m, makeClock, makeChords } = MU;

  const FPS = 30;
  const FORMAT = U.pickFormat('9:16');
  const [W, H] = U.formatSize(FORMAT);
  const SAFE = U.safeArea(W, H);
  const WIDE = W / H > 1.2;
  const STYLE = 'flat';
  const clock = makeClock({ bpm: 90, offset: 0 }); // lo-fi bed: 1 beat = 0.667 s, 1 bar = 2.667 s
  const { T, BEAT } = clock;
  const DURATION = 41;

  // ---------- voiceover (piper, measured lengths in comments) ----------
  const vo = [
    { at: 0.30, text: "If you're about to start dropshipping in 2026, stop.", who: 'doc' }, // 3.47
    { at: 4.35, text: "One number decides if you'll lose money. And nobody shows it.", who: 'doc' }, // 3.22
    { at: 8.20, text: "It's not your sales. It's what's left from one order, after ads.", who: 'doc' }, // 3.46
    { at: 12.30, text: 'Courses show you sales screenshots. Sales aren\'t profit.', who: 'doc' }, // 3.43
    { at: 16.40, text: 'Take your price. Subtract the product, shipping, payment fees, and refunds.', who: 'doc' }, // 4.88
    { at: 21.90, text: 'Then subtract what you paid in ads to get that one order.', who: 'doc' }, // 2.73
    { at: 25.40, text: "If that's close to zero, you don't have a business. You have an expensive hobby.", who: 'doc' }, // 3.83
    { at: 29.90, text: "So, dropshipping isn't dead. Guessing is.", who: 'doc' }, // 2.44
    { at: 33.10, text: 'That number is your profit per order. Work it out before you spend a dollar.', who: 'doc' }, // 3.51
    { at: 37.30, text: 'Follow for the next autopsy.', who: 'doc' }, // 1.66
  ];

  // ---------- scenes ----------
  const S = {
    hook: [0, 8.0],
    morgue: [8.0, 12.2],
    screenshot: [12.2, 16.3],
    subtract: [16.3, 25.3],
    verdict: [25.3, 29.8],
    payoff: [29.8, 37.2],
    close: [37.2, DURATION],
  };

  // ---------- hits (each one is a sound in song.js and a visible change in film.js) ----------
  const ev = {
    stop: 4.02, // red hand slams in, right after "stop."
    oneNum: 4.30, // "1 NUMBER" stamps in before line 2
    morgue: 8.00, // hard cut to the morgue + sheet pulled
    stamp: 15.90, // NOT PROFIT stamp, after "profit"
    priceIn: 16.30, // price bar appears
    ads: 24.80, // ADS block crushes what is left
    hobby: 29.40, // coat -> hobby apron, EXPENSIVE HOBBY
    tag: 32.55, // toe tag flips: CAUSE OF DEATH: GUESSING
    ppo: 33.00, // PROFIT PER ORDER
    next: 39.20, // sheet over the next body
  };
  // the four blocks fall on these words of line 5 (times come from out/voice.json, read by song AND film)
  const blockWords = ['product', 'shipping', 'fees', 'refunds'];

  const { chords, chordAt } = makeChords(clock, {
    Am7: { notes: ['G3', 'C4', 'E4'], bass: 'A1' },
    Fmaj7: { notes: ['A3', 'C4', 'E4'], bass: 'F1' },
    Dm7: { notes: ['F3', 'A3', 'C4'], bass: 'D2' },
    E7: { notes: ['G#3', 'D4', 'E4'], bass: 'E2' },
  }, Array.from({ length: 16 }, (_, b) => [b, 0, 4, ['Am7', 'Fmaj7', 'Dm7', 'E7'][b % 4]]));

  const markers = {
    stop: { t: ev.stop, sync: 'av' },
    morgue: { t: ev.morgue, sync: 'av' },
    stamp: { t: ev.stamp, sync: 'av' },
    ads: { t: ev.ads, sync: 'av' },
    hobby: ev.hobby,
    tag: { t: ev.tag, sync: 'av' },
    ppo: ev.ppo,
    next: ev.next,
  };

  const SCORE = { FPS, FORMAT, W, H, SAFE, WIDE, STYLE, DURATION, clock, T, BEAT, S, m, chords, chordAt, ev, markers, vo, blockWords };
  if (node) module.exports = SCORE; else globalThis.SCORE = SCORE;
})();
