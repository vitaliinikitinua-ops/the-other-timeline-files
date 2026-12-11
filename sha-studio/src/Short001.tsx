// SIDE HUSTLE AUTOPSY #001 — "Is Dropshipping Actually Dead in 2026?"
// Timings come from the approved score (sha-001-dropshipping/score.js) and the measured voiceover.
import React from "react";
import { AbsoluteFill, Easing, interpolate, Sequence, spring, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { Audio } from "@remotion/media";
import { Backdrop, BODY, Bug, C, ECG, glow, HEAD, MONO } from "./brand";
import { Coroner, Eyes, Pose } from "./Coroner";
import VO from "./sha001-voice.json";

export const FPS = 30;
export const DURATION = 41;

// ---------- the score (seconds) ----------
const EV = { stop: 4.02, oneNum: 4.3, morgue: 8.0, stamp: 15.9, priceIn: 16.3, ads: 24.8, hobby: 29.4, tag: 32.55, ppo: 33.0, next: 39.2 };
const SC = { hook: [0, 4.3], number: [4.3, 8.0], morgue: [8.0, 12.2], shot: [12.2, 16.3], sub: [16.3, 25.3], verdict: [25.3, 29.8], payoff: [29.8, 37.2], close: [37.2, DURATION] } as const;

const clean = (w: string) => w.toLowerCase().replace(/[^a-z0-9]/g, "");
const L5 = VO.lines.find((l) => /refunds/i.test(l.text))!;
const BLOCK_WORDS = ["product", "shipping", "fees", "refunds"];
const BLOCK_T = BLOCK_WORDS.map((b) => (L5.words.find((w) => clean(w.w) === b)?.t ?? 0) + 0.12);
const wordT = (lineIdx: number, word: string) => VO.lines[lineIdx].words.find((w) => clean(w.w) === word)?.t ?? VO.lines[lineIdx].t;

// ---------- helpers ----------
const useT = () => useCurrentFrame() / FPS;
const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;
const pop = (t: number, t0: number, damping = 11) => (t < t0 ? 0 : spring({ frame: (t - t0) * FPS, fps: FPS, config: { damping, stiffness: 180 } }));
const decay = (t: number, t0: number, k = 8) => (t < t0 ? 0 : Math.exp(-(t - t0) * k));
const between = (t: number, r: readonly [number, number]) => t >= r[0] && t < r[1];
const talk = (t: number) => (VO.mouth.open[Math.min(VO.mouth.open.length - 1, Math.max(0, Math.round(t * FPS)))] ?? 0);

const Abs: React.FC<React.PropsWithChildren<{ style?: React.CSSProperties }>> = ({ children, style }) => (
  <div style={{ position: "absolute", ...style }}>{children}</div>
);

// Big kinetic word: slams in from `from` scale
const Slam: React.FC<{ t: number; t0: number; text: React.ReactNode; size: number; top: number; color?: string; rot?: number; from?: number; font?: string }> = ({
  t, t0, text, size, top, color = C.white, rot = 0, from = 2.4, font = HEAD,
}) => {
  if (t < t0) return null;
  const p = pop(t, t0, 13);
  const s = interpolate(p, [0, 1], [from, 1]);
  return (
    <Abs style={{ top, left: 60, right: 140, textAlign: "center", fontFamily: font, fontSize: size, lineHeight: 1, color, scale: String(s), rotate: `${rot}deg`, opacity: Math.min(1, p * 3), textShadow: glow(C.green, 0.9) }}>
      {text}
    </Abs>
  );
};

// ---------- captions: 3-word chunks from the voice, active word green ----------
type Chunk = { t: number; end: number; words: { w: string; t: number; end: number }[] };
const CHUNKS: Chunk[] = (() => {
  const out: Chunk[] = [];
  for (const l of VO.lines) {
    for (let i = 0; i < l.words.length; i += 3) {
      const ws = l.words.slice(i, i + 3);
      out.push({ t: ws[0].t, end: ws[ws.length - 1].end + 0.15, words: ws });
    }
  }
  return out;
})();

const Captions: React.FC<{ t: number }> = ({ t }) => {
  const c = CHUNKS.find((k) => t >= k.t && t < k.end);
  if (!c) return null;
  const p = pop(t, c.t, 14);
  return (
    <Abs style={{ top: 1330, left: 70, right: 150, textAlign: "center", fontFamily: BODY, fontWeight: 900, fontSize: 80, lineHeight: 1.08, textTransform: "uppercase", scale: String(interpolate(p, [0, 1], [0.8, 1])), WebkitTextStroke: "4px #000", paintOrder: "stroke fill" }}>
      {c.words.map((w, i) => {
        const on = t >= w.t && t < w.end + 0.1;
        return (
          <span key={i} style={{ color: on ? C.green : C.white, textShadow: on ? glow(C.green, 0.5) : "0 6px 0 #000", display: "inline-block", scale: on ? "1.08" : "1", marginRight: 22 }}>
            {w.w}
          </span>
        );
      })}
    </Abs>
  );
};

// ---------- props ----------
const Box: React.FC<{ x: number; y: number; s?: number; dead?: boolean; rot?: number }> = ({ x, y, s = 1, dead, rot = 0 }) => (
  <Abs style={{ left: x, top: y, width: 300 * s, height: 220 * s, rotate: `${rot}deg` }}>
    <svg viewBox="0 0 300 220" width={300 * s} height={220 * s} style={{ overflow: "visible", filter: `drop-shadow(0 0 14px ${C.green}99)` }}>
      <path d="M20 60 L150 20 L280 60 L280 190 L150 215 L20 190 Z" fill="#0E1A10" stroke={C.green} strokeWidth={7} strokeLinejoin="round" />
      <path d="M20 60 L150 100 L280 60 M150 100 L150 215" stroke={C.green} strokeWidth={6} fill="none" />
      {dead ? (
        <g stroke={C.white} strokeWidth={9} strokeLinecap="round">
          <path d="M55 120 L85 150 M85 120 L55 150" />
          <path d="M195 120 L225 150 M225 120 L195 150" />
        </g>
      ) : (
        <text x={85} y={165} fontSize={70} fontFamily={HEAD} fill={C.green}>$</text>
      )}
    </svg>
  </Abs>
);

const Table: React.FC<{ x: number; y: number }> = ({ x, y }) => (
  <svg width={1080} height={1920} style={{ position: "absolute", inset: 0, filter: `drop-shadow(0 0 10px ${C.green}77)` }}>
    <rect x={x - 260} y={y} width={520} height={26} rx={10} fill="#0E1A10" stroke={C.green} strokeWidth={6} />
    <path d={`M${x - 200} ${y + 26} L${x - 200} ${y + 230} M${x + 200} ${y + 26} L${x + 200} ${y + 230}`} stroke={C.greenDim} strokeWidth={10} />
  </svg>
);

const Doc: React.FC<{ t: number; x: number; y: number; pose?: Pose; eyes?: Eyes; s?: number; look?: number; t0?: number }> = ({ t, x, y, pose = "idle", eyes = "normal", s = 0.9, look = 0, t0 = -1 }) => {
  const p = t0 >= 0 ? pop(t, t0, 12) : 1;
  const bob = Math.sin(t * 3) * 6;
  return (
    <Abs style={{ left: x, top: y + bob + (1 - p) * 500 }}>
      <Coroner pose={pose} eyes={eyes} look={look} scale={s} talk={talk(t)} />
    </Abs>
  );
};

// Neon stamp that slams down
const Stamp: React.FC<{ t: number; t0: number; text: string; top: number; size?: number; rot?: number }> = ({ t, t0, text, top, size = 120, rot = -10 }) => {
  if (t < t0) return null;
  const s = 1 + 1.8 * decay(t, t0, 16);
  return (
    <Abs style={{ top, left: 60, right: 140, display: "flex", justifyContent: "center" }}>
      <div style={{ padding: "14px 40px", border: `10px solid ${C.green}`, borderRadius: 20, fontFamily: HEAD, fontSize: size, color: C.green, rotate: `${rot}deg`, scale: String(s), background: "rgba(4,7,5,0.85)", boxShadow: glow(C.green, 1), textShadow: glow(C.green, 0.6), lineHeight: 1.05 }}>
        {text}
      </div>
    </Abs>
  );
};

// ---------- scenes ----------
const Hook: React.FC<{ t: number }> = ({ t }) => {
  const stopped = t >= EV.stop;
  const tDrop = wordT(0, "dropshipping"), t2026 = wordT(0, "2026");
  return (
    <>
      <ECG y={1150} offset={t * 420} opacity={0.5} />
      {!stopped && <Slam t={t} t0={0.25} text="ABOUT TO START" size={90} top={330} from={1.6} font={HEAD} />}
      {!stopped && <Slam t={t} t0={tDrop} text={<span style={{ color: C.green }}>DROPSHIPPING</span>} size={150} top={440} rot={-3} />}
      {!stopped && <Slam t={t} t0={t2026} text="IN 2026?" size={130} top={610} />}
      {!stopped && <Box x={380} y={860 + Math.sin(t * 4) * 14} s={1.1} rot={Math.sin(t * 2) * 4} />}
      {stopped && <Slam t={t} t0={EV.stop} text="STOP." size={290} top={380} from={3.2} rot={-4} />}
      <Doc t={t} x={stopped ? 280 : 560} y={stopped ? 760 : 820} pose={stopped ? "stop" : "idle"} eyes={stopped ? "squint" : "normal"} s={stopped ? 0.95 : 0.8} t0={1.0} />
    </>
  );
};

const OneNumber: React.FC<{ t: number }> = ({ t }) => {
  const tNobody = wordT(1, "nobody");
  const blur = t >= tNobody ? 18 : 0;
  return (
    <>
      <Slam t={t} t0={EV.oneNum} text={<span><span style={{ color: C.green }}>1</span> NUMBER</span>} size={170} top={330} />
      <Slam t={t} t0={wordT(1, "decides") } text="DECIDES IF YOU LOSE" size={70} top={520} from={1.4} />
      {/* the hidden number */}
      <Abs style={{ top: 700, left: 60, right: 140, display: "flex", justifyContent: "center", scale: String(pop(t, EV.oneNum + 0.4)) }}>
        <div style={{ padding: "30px 60px", border: `6px solid ${C.green}`, borderRadius: 26, boxShadow: glow(C.green, 0.8), background: "rgba(57,255,20,0.06)" }}>
          <div style={{ fontFamily: MONO, fontWeight: 800, fontSize: 40, color: C.grey, textAlign: "center" }}>PROFIT / ORDER</div>
          <div style={{ fontFamily: HEAD, fontSize: 190, color: C.green, textAlign: "center", filter: `blur(${blur}px)`, textShadow: glow(C.green, 0.8) }}>$??.??</div>
        </div>
      </Abs>
      {t >= tNobody && <Stamp t={t} t0={tNobody} text="NOBODY SHOWS IT" top={1080} size={86} rot={-6} />}
    </>
  );
};

const Morgue: React.FC<{ t: number }> = ({ t }) => {
  const sheet = interpolate(t, [EV.morgue, EV.morgue + 0.4], [0, 1], { ...clamp, easing: Easing.out(Easing.cubic) });
  return (
    <>
      <Slam t={t} t0={EV.morgue + 0.1} text="AUTOPSY #001" size={120} top={320} from={1.8} />
      <Table x={420} y={1080} />
      <Box x={270} y={870} s={1.0} dead />
      {/* sheet sliding away */}
      <Abs style={{ left: 150 + sheet * 900, top: 830, width: 540, height: 260, background: "#E9F3EA", borderRadius: "40px 40px 10px 10px", border: `6px solid ${C.green}`, display: "flex", alignItems: "center", justifyContent: "center", fontFamily: HEAD, fontSize: 70, color: "#06200A", rotate: `${sheet * 20}deg`, opacity: 1 - sheet * 0.6 }}>
        DROPSHIPPING
      </Abs>
      <Slam t={t} t0={wordT(2, "sales")} text={<span>SALES <span style={{ color: C.green }}>≠</span> PROFIT</span>} size={110} top={480} from={1.5} />
      <Slam t={t} t0={wordT(2, "left")} text="WHAT'S LEFT AFTER ADS" size={64} top={630} from={1.3} />
      <Doc t={t} x={600} y={760} pose="point" eyes="normal" look={-1} s={0.85} />
    </>
  );
};

const Screenshot: React.FC<{ t: number }> = ({ t }) => {
  const t0 = SC.shot[0];
  const k = interpolate(t, [t0 + 0.3, t0 + 2.2], [0, 1], { ...clamp, easing: Easing.out(Easing.quad) });
  const pts = Array.from({ length: 12 }, (_, i) => [40 + i * 50, 330 - i * 22 - (i % 3) * 18]);
  const n = Math.max(2, Math.ceil(k * pts.length));
  return (
    <>
      <Slam t={t} t0={t0 + 0.05} text="COURSES SHOW YOU THIS" size={78} top={320} from={1.4} />
      <Abs style={{ left: 150, top: 470, width: 640, height: 640, scale: String(pop(t, t0 + 0.1)), rotate: "-3deg", background: "#0B140D", border: `6px solid ${C.green}`, borderRadius: 40, boxShadow: glow(C.green, 0.7) }}>
        <div style={{ position: "absolute", left: 40, top: 36, fontFamily: MONO, fontWeight: 800, fontSize: 34, color: C.grey }}>MY STORE · TODAY</div>
        <div style={{ position: "absolute", left: 40, top: 80, fontFamily: HEAD, fontSize: 110, color: C.white }}>SALES</div>
        <div style={{ position: "absolute", right: 40, top: 100, fontFamily: HEAD, fontSize: 80, color: C.green, textShadow: glow(C.green, 0.6) }}>▲▲▲</div>
        <svg width={640} height={640} style={{ position: "absolute", inset: 0, top: 200 }}>
          <polyline points={pts.slice(0, n).map((p) => p.join(",")).join(" ")} fill="none" stroke={C.green} strokeWidth={12} strokeLinejoin="round" style={{ filter: `drop-shadow(0 0 10px ${C.green})` }} />
        </svg>
      </Abs>
      <Stamp t={t} t0={EV.stamp} text="NOT PROFIT" top={720} size={150} rot={-14} />
    </>
  );
};

const Subtract: React.FC<{ t: number }> = ({ t }) => {
  const names = ["PRODUCT", "SHIPPING", "FEES", "REFUNDS"];
  const FULL = 760, BOTTOM = 1250;
  const fallen = BLOCK_T.filter((bt) => t >= bt).length;
  const adsHit = t >= EV.ads;
  const target = adsHit ? 26 : FULL - fallen * 150;
  // ease each shrink
  const last = fallen > 0 ? BLOCK_T[fallen - 1] : EV.priceIn;
  const prev = adsHit ? FULL - 4 * 150 : FULL - Math.max(0, fallen - 1) * 150;
  const from = adsHit ? prev : fallen > 0 ? prev : FULL;
  const tt = adsHit ? EV.ads : last;
  const h = interpolate(t, [tt, tt + 0.25], [from, target], { ...clamp, easing: Easing.out(Easing.back(2)) });
  const ph = pop(t, EV.priceIn, 14);
  const tAds = wordT(5, "ads");
  return (
    <>
      {t < tAds - 0.2 && <Slam t={t} t0={EV.priceIn} text="TAKE YOUR PRICE" size={96} top={320} from={1.4} />}
      {t >= tAds - 0.2 && <Slam t={t} t0={tAds - 0.2} text={<span>NOW <span style={{ color: C.green }}>−</span> ADS</span>} size={120} top={330} from={1.6} />}
      <Abs style={{ left: 170, top: BOTTOM - h * ph, width: 280, height: h * ph, background: C.green, borderRadius: 18, boxShadow: glow(C.green, 1) }}>
        {!adsHit && <div style={{ fontFamily: HEAD, fontSize: 70, color: "#041004", textAlign: "center", marginTop: 20 }}>PRICE</div>}
      </Abs>
      <Abs style={{ left: 170, top: BOTTOM - FULL, width: 280, height: FULL, border: `5px dashed ${C.greenDim}`, borderRadius: 18, opacity: ph }} />
      {names.map((n, i) => {
        const bt = BLOCK_T[i];
        if (t < bt) return null;
        const a = t - bt;
        const y = BOTTOM - FULL + i * 150 + 900 * a * a - 260 * a;
        if (y > 2100) return null;
        return (
          <Abs key={n} style={{ left: 200 - a * 320, top: y, rotate: `${a * 120 * (i % 2 ? 1 : -1)}deg`, padding: "14px 26px", border: `5px solid ${C.green}`, borderRadius: 14, background: "#0B140D", fontFamily: MONO, fontWeight: 800, fontSize: 44, color: C.green, boxShadow: glow(C.green, 0.5) }}>
            − {n}
          </Abs>
        );
      })}
      {/* the ADS block */}
      {t >= EV.ads - 0.22 && (
        <Abs style={{ left: 110, width: 400, height: 260, top: interpolate(t, [EV.ads - 0.22, EV.ads], [-400, BOTTOM - 26 - 260], { ...clamp, easing: Easing.in(Easing.quad) }), background: C.white, borderRadius: 20, border: `8px solid ${C.green}`, boxShadow: glow(C.green, 1), display: "flex", alignItems: "center", justifyContent: "center", fontFamily: HEAD, fontSize: 150, color: "#041004", scale: `${1 + 0.15 * decay(t, EV.ads, 10)} ${1 - 0.15 * decay(t, EV.ads, 10)}` }}>
          − ADS
        </Abs>
      )}
      <Doc t={t} x={560} y={780} pose={adsHit ? "shrug" : "point"} eyes={adsHit ? "shock" : "normal"} look={-1} s={0.85} />
    </>
  );
};

const Verdict: React.FC<{ t: number }> = ({ t }) => {
  const hobby = t >= EV.hobby;
  const flat = interpolate(t, [SC.verdict[0], SC.verdict[0] + 1.2], [0, 1], clamp);
  return (
    <>
      <ECG y={1170} offset={t * 420} flat={flat} />
      <Slam t={t} t0={SC.verdict[0] + 0.1} text={<span>CLOSE TO <span style={{ color: C.green }}>$0</span>?</span>} size={130} top={330} from={1.6} />
      <Abs style={{ left: 170, top: 1224, width: 280, height: 26, background: C.green, borderRadius: 8, boxShadow: glow(C.green, 1) }} />
      {/* magnifier */}
      <Abs style={{ left: 200 + Math.sin(t * 2.2) * 40, top: 900 }}>
        <svg width={320} height={360} style={{ overflow: "visible", filter: `drop-shadow(0 0 12px ${C.green})` }}>
          <circle cx={130} cy={130} r={110} fill="rgba(57,255,20,0.08)" stroke={C.white} strokeWidth={14} />
          <line x1={210} y1={210} x2={300} y2={320} stroke={C.white} strokeWidth={26} strokeLinecap="round" />
          <text x={130} y={165} textAnchor="middle" fontFamily={HEAD} fontSize={100} fill={C.green}>$?</text>
        </svg>
      </Abs>
      <Doc t={t} x={560} y={780} pose={hobby ? "shrug" : "magnify"} eyes={hobby ? "squint" : "normal"} look={-1} s={0.85} />
      {!hobby && t >= wordT(6, "business") && <Slam t={t} t0={wordT(6, "business")} text="NOT A BUSINESS" size={100} top={520} from={1.5} />}
      <Stamp t={t} t0={EV.hobby} text="EXPENSIVE HOBBY" top={540} size={104} rot={-8} />
    </>
  );
};

const Payoff: React.FC<{ t: number }> = ({ t }) => {
  const back = t >= EV.tag;
  const punch = 1 + 0.3 * decay(t, EV.tag, 12);
  const formula = ["PRICE", "− COSTS", "− ADS", "= PROFIT / ORDER"];
  const ft = wordT(8, "profit");
  return (
    <>
      {t < EV.ppo && <Slam t={t} t0={SC.payoff[0] + 0.1} text={<span>NOT <span style={{ color: C.green }}>DEAD.</span></span>} size={170} top={320} />}
      {t < EV.ppo + 0.2 && (
        <Abs style={{ left: 120, top: 620, width: 640, padding: "34px 40px", background: C.white, borderRadius: 30, rotate: "-6deg", scale: String(punch * pop(t, SC.payoff[0] + 0.3)), boxShadow: `0 0 0 8px ${C.green}, ${glow(C.green, 1)}` }}>
          <div style={{ fontFamily: MONO, fontWeight: 800, fontSize: 38, color: "#3C4A40" }}>CAUSE OF DEATH:</div>
          <div style={{ fontFamily: HEAD, fontSize: 150, lineHeight: 1.05, color: "#06200A" }}>{back ? "GUESSING" : "???"}</div>
        </Abs>
      )}
      {t >= EV.ppo && (
        <>
          <Slam t={t} t0={EV.ppo} text="DO THIS FIRST:" size={110} top={320} from={1.5} />
          <Abs style={{ left: 80, top: 500, width: 600, padding: "36px 44px", border: `6px solid ${C.green}`, borderRadius: 30, background: "#0B140D", boxShadow: glow(C.green, 0.8) }}>
            {formula.map((f, i) => {
              const fi = ft + i * 0.45;
              return (
                <div key={f} style={{ fontFamily: i === 3 ? HEAD : MONO, fontWeight: 800, fontSize: i === 3 ? 76 : 64, color: i === 3 ? C.green : C.white, opacity: t >= fi ? 1 : 0, translate: `${(1 - pop(t, fi, 14)) * -60}px 0px`, textShadow: i === 3 ? glow(C.green, 0.7) : "none", marginTop: i === 3 ? 16 : 0 }}>
                  {f}
                </div>
              );
            })}
          </Abs>
        </>
      )}
      <Doc t={t} x={t < EV.ppo ? 580 : 660} y={t < EV.ppo ? 850 : 930} pose={t < EV.ppo ? "point" : "stop"} eyes={t < EV.ppo ? "smug" : "normal"} look={-1} s={t < EV.ppo ? 0.8 : 0.66} />
    </>
  );
};

const Close: React.FC<{ t: number }> = ({ t }) => {
  const slide = interpolate(t, [SC.close[0], SC.close[0] + 0.5], [900, 0], { ...clamp, easing: Easing.out(Easing.cubic) });
  const cover = interpolate(t, [EV.next - 0.3, EV.next], [0, 1], { ...clamp, easing: Easing.inOut(Easing.cubic) });
  return (
    <>
      <Slam t={t} t0={SC.close[0] + 0.05} text="NEXT AUTOPSY:" size={110} top={320} from={1.5} />
      <Slam t={t} t0={SC.close[0] + 0.35} text={<span style={{ color: C.green }}>PASSIVE INCOME?</span>} size={120} top={450} rot={-3} />
      <Abs style={{ translate: `${slide}px 0px`, inset: 0 }}>
        <Table x={420} y={1080} />
        <Box x={270} y={870} dead />
        <Abs style={{ left: 150 + (1 - cover) * 900, top: 830, width: 540, height: 260, background: "#E9F3EA", borderRadius: "40px 40px 10px 10px", border: `6px solid ${C.green}`, display: "flex", alignItems: "center", justifyContent: "center", fontFamily: HEAD, fontSize: 64, color: "#06200A", opacity: cover }}>
          PASSIVE INCOME
        </Abs>
      </Abs>
      <Doc t={t} x={690} y={800} pose="stop" eyes="squint" s={0.72} />
      {t >= EV.next && (
        <Abs style={{ top: 1180, left: 60, right: 140, textAlign: "center", scale: String(pop(t, EV.next)) }}>
          <span style={{ fontFamily: BODY, fontWeight: 900, fontSize: 56, color: "#041004", background: C.green, padding: "14px 34px", borderRadius: 16, boxShadow: glow(C.green, 1) }}>FOLLOW FOR #002</span>
        </Abs>
      )}
    </>
  );
};

// ---------- the film ----------
export const Short001: React.FC = () => {
  const { fps } = useVideoConfig();
  const t = useT();
  const hits = [EV.stop, EV.morgue, EV.stamp, EV.ads, EV.tag];
  const shake = Math.max(...hits.map((h) => (h === EV.morgue ? 0 : 28) * decay(t, h, 9)));
  const flash = Math.max(...hits.map((h) => 0.7 * decay(t, h, 14)));
  // slow push-in per scene + punch on hits
  const sceneStart = Object.values(SC).map((r) => r[0]).filter((s) => s <= t).pop() ?? 0;
  const zoom = 1 + (t - sceneStart) * 0.012 + Math.max(...hits.map((h) => 0.06 * decay(t, h, 10)));
  const sx = Math.sin(t * 91) * shake, sy = Math.cos(t * 77) * shake;
  return (
    <AbsoluteFill style={{ backgroundColor: C.bg }}>
      <Audio src={staticFile("sha001-audio.wav")} />
      <Backdrop intensity={between(t, SC.verdict as unknown as [number, number]) ? 0.6 : 1} />
      <AbsoluteFill style={{ scale: String(zoom), translate: `${sx}px ${sy}px` }}>
        {between(t, [SC.hook[0], SC.hook[1]]) && <Hook t={t} />}
        {between(t, [SC.number[0], SC.number[1]]) && <OneNumber t={t} />}
        {between(t, [SC.morgue[0], SC.morgue[1]]) && <Morgue t={t} />}
        {between(t, [SC.shot[0], SC.shot[1]]) && <Screenshot t={t} />}
        {between(t, [SC.sub[0], SC.sub[1]]) && <Subtract t={t} />}
        {between(t, [SC.verdict[0], SC.verdict[1]]) && <Verdict t={t} />}
        {between(t, [SC.payoff[0], SC.payoff[1]]) && <Payoff t={t} />}
        {t >= SC.close[0] && <Close t={t} />}
      </AbsoluteFill>
      <AbsoluteFill style={{ backgroundColor: "#EFFFEA", opacity: flash }} />
      <Bug />
      <Captions t={t} />
      <Sequence from={Math.round((DURATION - 0.6) * fps)}>
        <AbsoluteFill style={{ backgroundColor: "#000", opacity: interpolate(t, [DURATION - 0.6, DURATION], [0, 1], clamp) }} />
      </Sequence>
    </AbsoluteFill>
  );
};
