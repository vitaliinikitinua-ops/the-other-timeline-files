// SIDE HUSTLE AUTOPSY #001 — the picture. Every visual is a pure function of t, timed from score.js.
(function () {
  const U = globalThis.U, G = globalThis.G, Ch = globalThis.Ch, S = globalThis.SCORE, Studio = globalThis.Studio, Subs = globalThis.Subs;
  const { ev } = S;
  const { clamp, lerp, ease, pulse } = U;
  const W = G.W, H = G.H, SAFE = S.SAFE;
  const CX = SAFE.x + SAFE.w / 2; // centre of the safe column (the right edge is under the platform buttons)
  const FLOOR = 1300; // characters' feet
  const TITLE_Y = 330;
  const SUB_Y = 1430;

  const C = {
    night: '#1A2236', morgue: '#14303A', morgueWall: '#1C4250', tile: 'rgba(255,255,255,0.05)',
    yellow: '#FFD23F', red: '#E5484D', green: '#3DD68C', ink: '#0E1220', paper: '#F3EFE6', steel: '#9FB3C2', steelDark: '#5F7685',
  };
  const DOC = { outfit: 'shirt', shirt: '#F4F6F8', collar: '#D5DEE7', bottoms: 'pants', shorts: '#2E3A4F', sleeves: 'long', hairStyle: 'short', hair: '#2A2420', glasses: 'square', skin: Ch.SKIN_TONES[2], build: 'regular' };
  const APRON = { ...DOC, outfit: 'tee', shirt: '#E89B3C', print: 'HOBBY', printColor: '#3A2A10' };
  const NEWBIE = { outfit: 'hoodie', shirt: '#4C7DF0', bottoms: 'pants', shorts: '#30343F', hairStyle: 'quiff', hair: '#6B4A2E', skin: Ch.SKIN_TONES[1], build: 'slim' };
  globalThis.CAST = { doctor: DOC, newbie: NEWBIE };

  let VO = null, SUBS = [];
  const mouth = (t) => (VO ? Subs.mouth(VO, t, 'doc') : 'flat');
  const wordTimes = () => {
    if (!VO) return [];
    const line = VO.lines.find((l) => /refunds/i.test(l.text));
    const clean = (w) => w.toLowerCase().replace(/[^a-z]/g, '');
    return S.blockWords.map((bw) => { const w = line && line.words.find((x) => clean(x.w) === bw); return w ? w.t + 0.12 : null; });
  };

  const inS = (t, k) => t >= S.S[k][0] && t < S.S[k][1];
  const pop = (t, t0, d = 0.3) => ease.outBack(clamp((t - t0) / d), 2.4);

  // ---------- shared pieces ----------
  function bigText(ctx, str, y, t, t0, { size = 110, color = C.yellow, rot = 0, sub } = {}) {
    const p = pop(t, t0);
    if (p <= 0) return;
    ctx.save();
    ctx.translate(CX, y);
    ctx.rotate(rot);
    ctx.scale(p, p);
    G.text(ctx, str, 0, 0, { size, color, align: 'center', weight: 800, stroke: C.ink, strokeW: 14 });
    if (sub) G.text(ctx, sub, 0, size * 0.75, { size: size * 0.42, color: C.paper, align: 'center', weight: 700, stroke: C.ink, strokeW: 8 });
    ctx.restore();
  }

  function morgueRoom(ctx) {
    G.bg(ctx, C.morgue);
    ctx.fillStyle = C.morgueWall; ctx.fillRect(0, 0, W, FLOOR - 80);
    ctx.strokeStyle = C.tile; ctx.lineWidth = 3;
    for (let x = 0; x < W; x += 90) { ctx.beginPath(); ctx.moveTo(x, 0); ctx.lineTo(x, FLOOR - 80); ctx.stroke(); }
    for (let y = 0; y < FLOOR - 80; y += 90) { ctx.beginPath(); ctx.moveTo(0, y); ctx.lineTo(W, y); ctx.stroke(); }
    // lamp
    const g = ctx.createRadialGradient(CX, 500, 20, CX, 900, 650);
    g.addColorStop(0, 'rgba(210,255,250,0.22)'); g.addColorStop(1, 'rgba(210,255,250,0)');
    ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
    G.rrect(ctx, CX - 90, 470, 180, 36, 14, { fill: C.steel, lw: 4, seed: 2 });
    ctx.fillStyle = '#0B1A20'; ctx.fillRect(0, FLOOR - 80, W, H);
  }

  // the morgue table, with what lies on it
  function table(ctx, x, y, { label = 'DROPSHIPPING', sheet = 1, box = true, labelColor = C.ink } = {}) {
    G.rrect(ctx, x - 250, y, 500, 40, 10, { fill: C.steel, lw: 5, seed: 11 });
    G.line(ctx, [[x - 200, y + 40], [x - 200, FLOOR]], { lw: 10, color: C.steelDark, seed: 12 });
    G.line(ctx, [[x + 200, y + 40], [x + 200, FLOOR]], { lw: 10, color: C.steelDark, seed: 13 });
    if (box) { // the "body": a shipping box with X eyes
      G.rrect(ctx, x - 170, y - 150, 340, 150, 8, { fill: '#C8955A', lw: 5, seed: 14 });
      G.line(ctx, [[x - 170, y - 110], [x + 170, y - 110]], { lw: 4, color: '#8A5E2E', seed: 15 });
      for (const ex of [x - 60, x + 60]) {
        G.line(ctx, [[ex - 16, y - 80], [ex + 16, y - 48]], { lw: 6, seed: 16 });
        G.line(ctx, [[ex + 16, y - 80], [ex - 16, y - 48]], { lw: 6, seed: 17 });
      }
    }
    if (sheet > 0.01) { // the sheet slides to the right as `sheet` goes 1 → 0
      const sx = x - 320 + (1 - sheet) * 700;
      ctx.save(); ctx.beginPath(); ctx.rect(x - 330, y - 260, 680, 300); ctx.clip();
      G.shape(ctx, [[sx, y + 10], [sx + 20, y - 170], [sx + 320, y - 200], [sx + 620, y - 170], [sx + 640, y + 10]], { fill: '#E9EEF1', lw: 5, seed: 18 });
      G.text(ctx, label, sx + 320, y - 80, { size: 46, color: labelColor, align: 'center', weight: 800 });
      ctx.restore();
    }
  }

  function doctor(ctx, t, x, o = {}) {
    Ch.person(ctx, { x, y: FLOOR, pose: 'stand', s: 1.05, style: o.style || DOC, mouth: mouth(t), eyes: 'normal', brows: o.brows || 'neutral', ...o });
  }

  // ---------- scenes ----------
  function hook(ctx, t) {
    G.bg(ctx, C.night);
    // street + the glowing door
    ctx.fillStyle = '#10172A'; ctx.fillRect(0, FLOOR - 10, W, H);
    const door = { x: CX + 250, y: FLOOR - 420, w: 220, h: 420 };
    const glow = ctx.createRadialGradient(door.x + 110, door.y + 200, 10, door.x + 110, door.y + 200, 420);
    glow.addColorStop(0, 'rgba(255,210,63,0.55)'); glow.addColorStop(1, 'rgba(255,210,63,0)');
    ctx.fillStyle = glow; ctx.fillRect(0, 0, W, H);
    G.rrect(ctx, door.x, door.y, door.w, door.h, 10, { fill: '#FFE89A', lw: 6, seed: 21 });
    G.text(ctx, 'START', door.x + 110, door.y - 70, { size: 54, color: C.yellow, align: 'center', weight: 800 });
    G.text(ctx, 'STORE', door.x + 110, door.y - 18, { size: 54, color: C.yellow, align: 'center', weight: 800 });
    // the newbie walks toward it, and freezes on STOP
    const tw = Math.min(t, ev.stop);
    const walk = Ch.walk(tw, { x0: SAFE.x - 120, speed: 150, t0: 0.3 });
    const frozen = t >= ev.stop;
    Ch.person(ctx, { ...walk, y: FLOOR, s: 1.0, style: NEWBIE, eyes: frozen ? 'wide' : 'happy', brows: frozen ? 'worried' : 'up', mouth: frozen ? 'o' : 'smile', ...(frozen ? { pose: 'stand', gesture: t > ev.oneNum + 0.6 ? 'think' : undefined } : {}) });
    // the red hand
    if (t >= ev.stop - 0.12 && t < ev.oneNum + 0.3) {
      const u = clamp((t - (ev.stop - 0.12)) / 0.12);
      const out = ease.inCubic(clamp((t - ev.oneNum) / 0.25)); // leaves upward as "1 NUMBER" lands
      const y = lerp(-700, 700, ease.inQuad(u)) - out * 1500 + (t > ev.stop ? 10 * Math.exp(-(t - ev.stop) * 6) * Math.sin((t - ev.stop) * 40) : 0);
      ctx.save(); ctx.translate(CX - 40, y);
      G.rrect(ctx, -150, -150, 300, 300, 60, { fill: C.red, lw: 7, seed: 31 });
      for (let i = 0; i < 4; i++) G.rrect(ctx, -150 + i * 77, -330, 66, 200, 30, { fill: C.red, lw: 6, seed: 32 + i });
      G.rrect(ctx, 140, -60, 140, 70, 34, { fill: C.red, lw: 6, seed: 37 });
      G.text(ctx, 'STOP', 0, 40, { size: 96, color: '#FFFFFF', align: 'center', weight: 900 });
      ctx.restore();
    }
    if (t >= ev.oneNum) bigText(ctx, '1 NUMBER', TITLE_Y - 40, t, ev.oneNum, { size: 120, sub: 'decides everything' });
  }

  function morgue(ctx, t) {
    morgueRoom(ctx);
    const sheet = 1 - ease.outCubic(clamp((t - ev.morgue) / 0.35));
    table(ctx, CX - 130, 1080, { sheet: Math.max(sheet, 0) });
    doctor(ctx, t, CX + 290, { gesture: 'point', look: -1 });
    bigText(ctx, 'AUTOPSY #001', TITLE_Y, t, ev.morgue + 0.15, { size: 96, color: C.paper });
    if (t > 9.4) bigText(ctx, 'SALES ≠ PROFIT', TITLE_Y + 150, t, 9.4, { size: 70, color: C.yellow });
  }

  function screenshot(ctx, t) {
    morgueRoom(ctx);
    const p = pop(t, S.S.screenshot[0], 0.35);
    ctx.save(); ctx.translate(CX - 60, 760); ctx.scale(p, p); ctx.rotate(-0.03);
    G.rrect(ctx, -330, -260, 660, 520, 26, { fill: '#FFFFFF', lw: 6, seed: 41 });
    G.text(ctx, 'MY STORE', -290, -190, { size: 40, color: '#6B7280', weight: 700 });
    G.text(ctx, 'SALES', -290, -120, { size: 84, color: C.ink, weight: 900 });
    G.text(ctx, '▲ ▲ ▲', 290, -120, { size: 52, color: C.green, align: 'right', weight: 900 });
    const pts = [];
    for (let i = 0; i <= 10; i++) pts.push([-280 + i * 56, 200 - i * 26 - (U.hash(i, 3) * 40)]);
    const k = clamp((t - S.S.screenshot[0] - 0.3) / 1.2);
    G.line(ctx, pts.slice(0, Math.max(2, Math.ceil(k * pts.length))), { lw: 10, color: C.green, seed: 42 });
    ctx.restore();
    if (t >= ev.stamp) {
      const s = 1 + 1.5 * Math.exp(-(t - ev.stamp) * 18);
      ctx.save(); ctx.translate(CX - 60, 800); ctx.rotate(-0.22); ctx.scale(s, s);
      G.rrect(ctx, -300, -80, 600, 160, 18, { fill: 'rgba(229,72,77,0.12)', stroke: C.red, lw: 14, seed: 43 });
      G.text(ctx, 'NOT PROFIT', 0, 34, { size: 104, color: C.red, align: 'center', weight: 900 });
      ctx.restore();
    }
    bigText(ctx, 'COURSES SHOW YOU', TITLE_Y, t, S.S.screenshot[0] + 0.1, { size: 64, color: C.paper });
  }

  function subtract(ctx, t) {
    morgueRoom(ctx);
    const wt = wordTimes();
    const names = ['PRODUCT', 'SHIPPING', 'FEES', 'REFUNDS'];
    const colors = ['#7C9CF5', '#5CC8E0', '#B78CF0', '#F59E7C'];
    const BX = CX - 160, BW = 240, BOTTOM = 1240, FULL = 760;
    const fell = wt.map((w) => (w != null && t >= w ? 1 : 0));
    let h = FULL - fell.reduce((a, f) => a + f * 150, 0);
    const adsHit = t >= ev.ads;
    if (adsHit) h = 22;
    const ph = pop(t, ev.priceIn, 0.3);
    if (ph > 0) {
      // the price bar, shrinking each time a block falls off its top
      G.rrect(ctx, BX, BOTTOM - h * ph, BW, h * ph, 12, { fill: C.green, lw: 6, seed: 51 });
      if (!adsHit) G.text(ctx, 'PRICE', BX + BW / 2, BOTTOM - h * ph + 70, { size: 54, color: C.ink, align: 'center', weight: 900 });
      // the falling-off blocks
      names.forEach((n, i) => {
        if (wt[i] == null || t < wt[i]) return;
        const a = t - wt[i];
        const x = BX - 60 - a * 320 * (i % 2 ? 1 : 0.8);
        const y = BOTTOM - FULL + i * 150 + 75 + 900 * a * a;
        if (y > H + 200) return;
        ctx.save(); ctx.translate(x, y); ctx.rotate(a * (i % 2 ? 2 : -2));
        G.rrect(ctx, -140, -60, 280, 120, 12, { fill: colors[i], lw: 6, seed: 52 + i });
        G.text(ctx, '− ' + n, 0, 18, { size: 44, color: C.ink, align: 'center', weight: 900 });
        ctx.restore();
      });
    }
    // ADS block crashes down
    if (t >= ev.ads - 0.25) {
      const u = clamp((t - (ev.ads - 0.25)) / 0.25);
      const y = lerp(-500, BOTTOM - 22 - 300, ease.inQuad(u));
      const sq = t > ev.ads ? 1 - 0.15 * Math.exp(-(t - ev.ads) * 10) : 1;
      ctx.save(); ctx.translate(BX + BW / 2, y + 150); ctx.scale(1 / sq, sq);
      G.rrect(ctx, -190, -150, 380, 300, 16, { fill: C.red, lw: 7, seed: 58 });
      G.text(ctx, '− ADS', 0, 40, { size: 104, color: '#FFFFFF', align: 'center', weight: 900 });
      ctx.restore();
    }
    doctor(ctx, t, CX + 330, { gesture: t < ev.ads ? 'point' : 'shrug', look: -1, eyes: adsHit ? 'wide' : 'normal', brows: adsHit ? 'worried' : 'neutral' });
    bigText(ctx, t < 21.9 ? 'TAKE YOUR PRICE' : 'NOW PAY FOR ADS', TITLE_Y, t, t < 21.9 ? ev.priceIn : 21.9, { size: 72, color: C.paper });
  }

  function verdict(ctx, t) {
    morgueRoom(ctx);
    const BX = CX - 160, BW = 240, BOTTOM = 1240;
    G.rrect(ctx, BX, BOTTOM - 22, BW, 22, 6, { fill: C.green, lw: 5, seed: 51 });
    // magnifying glass over the sliver
    const mx = BX + BW / 2 + 40 * Math.sin(t * 2), my = BOTTOM - 120;
    G.ellipse(ctx, mx, my, 90, 90, { fill: 'rgba(200,240,255,0.25)', lw: 10, seed: 61 });
    G.line(ctx, [[mx + 64, my + 64], [mx + 150, my + 150]], { lw: 18, color: '#6B4A2E', seed: 62 });
    G.text(ctx, '$?', mx, my + 28, { size: 80, color: C.yellow, align: 'center', weight: 900 });
    const hobby = t >= ev.hobby;
    doctor(ctx, t, CX + 330, { style: hobby ? APRON : DOC, gesture: hobby ? 'facepalm' : 'think', look: -1 });
    bigText(ctx, 'CLOSE TO $0?', TITLE_Y, t, S.S.verdict[0] + 0.1, { size: 76, color: C.paper });
    if (hobby) bigText(ctx, 'EXPENSIVE HOBBY', TITLE_Y + 160, t, ev.hobby, { size: 90, color: C.yellow, rot: -0.04 });
  }

  function payoff(ctx, t) {
    morgueRoom(ctx);
    table(ctx, CX - 130, 1080, { sheet: 0 });
    // the toe tag, flipping to the cause of death
    const back = t >= ev.tag; // hard flip on the hit, with a punch
    const sx = back ? 1 + 0.35 * Math.exp(-(t - ev.tag) * 14) : 1;
    ctx.save(); ctx.translate(CX - 60, 720); ctx.rotate(-0.06 + 0.04 * Math.sin(t * 1.5)); ctx.scale(sx, sx);
    G.line(ctx, [[0, -230], [0, -150]], { lw: 5, color: C.paper, seed: 71 });
    G.rrect(ctx, -280, -150, 560, 300, 30, { fill: C.paper, lw: 6, seed: 72 });
    G.text(ctx, 'CAUSE OF DEATH:', 0, -60, { size: 50, color: '#5A6270', align: 'center', weight: 800 });
    G.text(ctx, back ? 'GUESSING' : '???', 0, 60, { size: back ? 100 : 110, color: back ? C.red : C.ink, align: 'center', weight: 900 });
    ctx.restore();
    doctor(ctx, t, CX + 330, { gesture: t < ev.ppo ? 'point' : 'pointUp', look: -1 });
    if (t >= ev.ppo) bigText(ctx, 'PROFIT PER ORDER', TITLE_Y, t, ev.ppo, { size: 84, color: C.yellow, sub: 'work it out first' });
    else bigText(ctx, 'NOT DEAD.', TITLE_Y, t, S.S.payoff[0] + 0.1, { size: 100, color: C.paper });
  }

  function close(ctx, t) {
    morgueRoom(ctx);
    const slide = ease.outCubic(clamp((t - S.S.close[0]) / 0.5));
    const sheet = ease.inOutCubic(clamp((t - (ev.next - 0.35)) / 0.35));
    table(ctx, lerp(W + 400, CX - 130, slide), 1080, { label: 'PASSIVE INCOME?', sheet: sheet > 0 ? sheet : 0.0001, box: true });
    doctor(ctx, t, CX + 330, { gesture: 'wave', eyes: 'happy', mouth: VO ? mouth(t) : 'smile' });
    bigText(ctx, 'NEXT AUTOPSY', TITLE_Y, t, S.S.close[0] + 0.1, { size: 96, color: C.yellow, sub: 'follow so you don\'t miss it' });
  }

  Studio.film({
    async init() {
      VO = await Studio.loadJSON('out/voice.json');
      SUBS = VO ? Subs.fromVoice(VO, { maxWords: 3, hold: 0.3 }) : [];
    },
    draw(ctx, t) {
      const shake = (t >= ev.stop ? 20 * Math.exp(-(t - ev.stop) * 7) : 0) + (t >= ev.ads ? 26 * Math.exp(-(t - ev.ads) * 7) : 0);
      ctx.save();
      ctx.translate(U.noise1(t * 30, 1) * shake, U.noise1(t * 30, 2) * shake);
      if (inS(t, 'hook')) hook(ctx, t);
      else if (inS(t, 'morgue')) morgue(ctx, t);
      else if (inS(t, 'screenshot')) screenshot(ctx, t);
      else if (inS(t, 'subtract')) subtract(ctx, t);
      else if (inS(t, 'verdict')) verdict(ctx, t);
      else if (inS(t, 'payoff')) payoff(ctx, t);
      else close(ctx, t);
      ctx.restore();
      // white flash on the big hits
      const fl = Math.max(t >= ev.stop ? 0.6 * Math.exp(-(t - ev.stop) * 14) : 0, t >= ev.ads ? 0.6 * Math.exp(-(t - ev.ads) * 14) : 0, t >= ev.tag && t < ev.tag + 1 ? 0.45 * Math.exp(-(t - ev.tag) * 14) : 0);
      if (fl > 0.01) { ctx.fillStyle = `rgba(255,255,255,${fl})`; ctx.fillRect(0, 0, W, H); }
      // word-by-word captions
      Subs.draw(ctx, t, SUBS, { style: 'pop', y: SUB_Y, size: 74, highlight: C.yellow, maxW: SAFE.w - 40, x: CX });
      // channel bug
      G.text(ctx, 'SIDE HUSTLE AUTOPSY', CX, SAFE.y + 10, { size: 30, color: 'rgba(243,239,230,0.55)', align: 'center', weight: 800 });
    },
    post: { paper: 0.15, vignette: 0.35, grain: 0.04 },
    fadeOut: 1.0,
  });
})();
