// SIDE HUSTLE AUTOPSY — Long #002 "Where Your $30 Uber Ride Actually Goes" (16:9, ~8:44).
// Sound + events: sha-l002/song.js. Picture: clay world (L002World.tsx) + 2D brand overlays + the Coroner.
import React from "react";
import { AbsoluteFill, interpolate, staticFile, useCurrentFrame } from "remotion";
import { Audio } from "@remotion/media";
import { ThreeCanvas } from "@remotion/three";
import { BODY, C, glow, HEAD, MONO } from "./brand";
import { Coroner, Eyes, Pose } from "./Coroner";
import { project, V3 } from "./kit3d";
import { CL } from "./clay";
import {
  B, BASE, camAt, CUTS, decay, driverLeft, ease, EV, FPS, ICON_X, Key, LAMPS, LANES, P_CHART, P_CITY, P_CUT, P_DOC, pop, SEC, secAt, STACK_X, talk, U, World, X,
} from "./L002World";

export const L2_FPS = FPS;
export const L2_DURATION = Math.ceil(EV.endScreen + 14);
const RED = CL.loss;

const Abs: React.FC<React.PropsWithChildren<{ style?: React.CSSProperties }>> = ({ children, style }) => <div style={{ position: "absolute", ...style }}>{children}</div>;
const fadeOut = (t: number, until: number) => (until < 1e9 ? 1 - ease(t, until - 0.25, until) : 1);

// a label: big Anton number/word with an optional small mono line under it
const Label: React.FC<{ t: number; t0: number; x: number; y: number; big: React.ReactNode; small?: React.ReactNode; size?: number; color?: string; until?: number; align?: "center" | "left" }> = ({ t, t0, x, y, big, small, size = 56, color = C.white, until = 1e9, align = "center" }) => {
  if (t < t0 || t >= until) return null;
  const p = pop(t, t0, 12, 200);
  return (
    <Abs style={{ left: x, top: y, translate: align === "center" ? "-50% -50%" : "0 -50%", textAlign: align, scale: String(interpolate(p, [0, 1], [0.6, 1])), opacity: Math.min(1, p * 2) * fadeOut(t, until), whiteSpace: "nowrap" }}>
      <div style={{ fontFamily: HEAD, fontSize: size, lineHeight: 1, color, textShadow: "0 5px 0 rgba(0,0,0,0.55), 0 0 16px rgba(0,0,0,0.55)" }}>{big}</div>
      {small && <div style={{ display: "inline-block", marginTop: 8, fontFamily: MONO, fontWeight: 800, fontSize: Math.max(16, size * 0.3), letterSpacing: 2, color: "#EAF5E8", background: "rgba(10,18,12,0.72)", padding: "3px 10px", borderRadius: 6 }}>{small}</div>}
    </Abs>
  );
};
const Pin: React.FC<{ t: number; cam: Key; p: V3; t0: number; big: React.ReactNode; small?: React.ReactNode; dy?: number; size?: number; color?: string; until?: number }> = ({ cam, p, dy = 0, ...rest }) => {
  const [x, y] = project(cam, p, 1920, 1080);
  return <Label x={x} y={y + dy} {...rest} />;
};
const Slam: React.FC<{ t: number; t0: number; text: React.ReactNode; size: number; top: number; color?: string; until?: number }> = ({ t, t0, text, size, top, color = C.white, until = 1e9 }) => {
  if (t < t0 || t >= until) return null;
  const p = pop(t, t0, 13, 200);
  return (
    <Abs style={{ top, left: 0, right: 0, textAlign: "center", fontFamily: HEAD, fontSize: size, lineHeight: 1.02, color, scale: String(interpolate(p, [0, 1], [2.0, 1])), opacity: Math.min(1, p * 3) * fadeOut(t, until), textShadow: "0 8px 0 rgba(0,0,0,0.55), 0 0 30px rgba(0,0,0,0.4)" }}>
      {text}
    </Abs>
  );
};
const Card: React.FC<React.PropsWithChildren<{ t: number; t0: number; x: number; y: number; w: number; until?: number; border?: string }>> = ({ t, t0, x, y, w, until = 1e9, border = C.green, children }) => {
  if (t < t0 || t >= until) return null;
  const p = pop(t, t0, 13, 160);
  return (
    <Abs style={{ left: x, top: y, width: w, translate: "-50% -50%", scale: String(interpolate(p, [0, 1], [0.75, 1])), opacity: Math.min(1, p * 2) * fadeOut(t, until), background: "rgba(10,18,12,0.9)", border: `4px solid ${border}`, borderRadius: 26, padding: "24px 32px", boxSizing: "border-box", boxShadow: "0 24px 50px rgba(0,0,0,0.45)" }}>
      {children}
    </Abs>
  );
};
const Kicker: React.FC<React.PropsWithChildren<{ color?: string }>> = ({ children, color = C.grey }) => <div style={{ fontFamily: MONO, fontWeight: 800, fontSize: 21, letterSpacing: 3, color }}>{children}</div>;
const Src: React.FC<React.PropsWithChildren> = ({ children }) => <div style={{ fontFamily: MONO, fontWeight: 500, fontSize: 19, color: C.greenSoft, marginTop: 12 }}>{children}</div>;
const Stamp: React.FC<{ t: number; t0: number; x: number; y: number; text: string; size?: number; rot?: number; color?: string; until?: number }> = ({ t, t0, x, y, text, size = 54, rot = -6, color = C.green, until = 1e9 }) => {
  if (t < t0 || t >= until) return null;
  const p = pop(t, t0, 10, 260);
  return (
    <Abs style={{ left: x, top: y, translate: "-50% -50%", rotate: `${rot}deg`, scale: String(interpolate(p, [0, 1], [2.0, 1])), opacity: Math.min(1, p * 3) * fadeOut(t, until), fontFamily: HEAD, fontSize: size, color: C.bg, background: color, padding: "4px 24px", borderRadius: 12, whiteSpace: "nowrap", boxShadow: "0 10px 24px rgba(0,0,0,0.4)" }}>
      {text}
    </Abs>
  );
};
const Hl: React.FC<React.PropsWithChildren<{ k: number }>> = ({ k, children }) => (
  <span style={{ backgroundImage: `linear-gradient(${C.green}, ${C.green})`, backgroundRepeat: "no-repeat", backgroundSize: `${k * 100}% 100%`, color: k > 0.5 ? C.bg : C.white, borderRadius: 4, padding: "0 4px" }}>{children}</span>
);
// round dial for "if you drive"
const Dial: React.FC<{ x: number; y: number; k: number; value: string; label: string; color: string }> = ({ x, y, k, value, label, color }) => {
  const a = -120 + 240 * k;
  return (
    <Abs style={{ left: x, top: y, width: 260, height: 220, translate: "-50% -50%", textAlign: "center" }}>
      <svg width={260} height={160} viewBox="-130 -130 260 160">
        <path d="M -104 60 A 120 120 0 1 1 104 60" fill="none" stroke="rgba(255,255,255,0.18)" strokeWidth={18} strokeLinecap="round" />
        <path d="M -104 60 A 120 120 0 1 1 104 60" fill="none" stroke={color} strokeWidth={18} strokeLinecap="round" strokeDasharray={`${k * 503} 999`} />
        <line x1={0} y1={0} x2={Math.sin((a * Math.PI) / 180) * 95} y2={-Math.cos((a * Math.PI) / 180) * 95} stroke="#FFFFFF" strokeWidth={8} strokeLinecap="round" />
        <circle r={12} fill="#FFFFFF" />
      </svg>
      <div style={{ fontFamily: HEAD, fontSize: 52, color: "#FFFFFF", marginTop: -10 }}>{value}</div>
      <div style={{ fontFamily: MONO, fontWeight: 800, fontSize: 20, letterSpacing: 3, color: C.greenSoft }}>{label}</div>
    </Abs>
  );
};

const SECTION_NAMES = ["", "THE PLAN", "THE PATIENT", "THE LOSSES", "TWO PRICES", "THE OLD SPLIT", "HOW MUCH UBER KEEPS", "THE DRIVER'S MATH", "PAY PER HOUR", "HIDDEN MECHANIC · THE LOOP", "HIDDEN MECHANIC · THE PROFIT", "THE RISKS", "IF YOU DRIVE", "THE VERDICT", ""];
const money = (v: number) => `$${v.toFixed(2)}`;

const Overlays: React.FC<{ t: number; cam: Key }> = ({ t, cam }) => {
  const s = secAt(t);
  const cor = (pose: Pose, x: number, y: number, t0: number, sc = 0.55, look = -0.5, eyes: Eyes = "normal", until = 1e9) => {
    if (t < t0 || t >= until) return null;
    const p = pop(t, t0, 12, 150);
    const out = until < 1e9 ? ease(t, until - 0.4, until) : 0;
    return <Abs style={{ left: x, top: y + (1 - p) * 420 + out * 500 }}><Coroner pose={pose} eyes={eyes} look={look} scale={sc} talk={talk(t)} /></Abs>;
  };
  const examples = (s === 0 && t >= EV.pay) || s === 1 || s === 7 || (s === 12 && t >= EV.perMile - 0.5) || (s === 4 && t >= EV.upfront);
  const end = t >= EV.endScreen;
  return (
    <>
      {/* ---------- 0 HOOK ---------- */}
      {s === 0 && (
        <>
          <Pin t={t} cam={cam} p={[P_CITY.rider[0], 1.6, P_CITY.rider[2]]} t0={EV.pay} big="$30.00" size={84} until={EV.title} />
          <Pin t={t} cam={cam} p={[P_CITY.tower[0], 4.6, P_CITY.tower[2]]} t0={EV.rest} big="?" size={150} color={C.green} />
          <Slam t={t} t0={EV.title} text={<>WHERE YOUR <span style={{ color: C.green }}>$30</span> GOES</>} size={150} top={150} />
        </>
      )}
      {/* ---------- 1 THE PLAN ---------- */}
      {s === 1 && (
        <>
          <Label t={t} t0={EV.losses} x={960} y={170} big="−$32.8B" small="UBER'S ACCUMULATED LOSSES · END OF 2022" size={120} color={RED} until={EV.cut} />
          <Pin t={t} cam={cam} p={[X.table - 1.05, 0.95, 0.45]} t0={EV.cut + 0.3} big="TRIP #1 · $30" small="EXAMPLE, NOT A REAL RECEIPT" size={40} dy={-10} />
          {[["fPay", "YOU PAY", C.white], ["fKeeps", "UBER KEEPS", C.white], ["fGets", "DRIVER GETS", C.green], ["fEats", "THE CAR EATS", RED]].map(([k, txt, col], i) => (
            <Label key={k} t={t} t0={EV[k]} x={330 + i * 420} y={930} big={txt} size={50} color={col} />
          ))}
          {cor("idle", 1430, 380, EV.cut + 0.2, 0.5, -0.8)}
        </>
      )}
      {/* ---------- 2 THE PATIENT ---------- */}
      {s === 2 && (
        <>
          <Pin t={t} cam={cam} p={[3.2, 0.8, 0.2]} t0={EV.owns + 0.2} big="UBER'S OWN CARS" small="ALMOST NONE" size={40} until={EV.matches} />
          <Label t={t} t0={EV.users} x={1600} y={210} big="202M" small="PEOPLE A MONTH · 2025" size={110} color={C.green} />
          <Label t={t} t0={EV.trips} x={1600} y={420} big="13.6B" small="TRIPS + DELIVERIES · 2025" size={110} color={C.white} />
          <Label t={t} t0={EV.trips + 0.6} x={1600} y={560} big="" small="SOURCE: UBER 10-K, 2025" size={40} />
          <Pin t={t} cam={cam} p={[P_CITY.tower[0], 4.4, P_CITY.tower[2]]} t0={EV.software} big="SOFTWARE" size={60} color={C.green} />
        </>
      )}
      {/* ---------- 3 THE LOSSES ---------- */}
      {s === 3 && (
        <>
          <Pin t={t} cam={cam} p={[X.chart - 7.8, 1.6, 2.2]} t0={EV.discounts} big="DISCOUNTS" size={50} color={RED} until={EV.deficit - 0.6} />
          <Pin t={t} cam={cam} p={[X.chart - 3.1, 1.4, 2.3]} t0={EV.bonuses} big="BONUSES" size={50} color={RED} until={EV.deficit - 0.6} />
          <Pin t={t} cam={cam} p={[P_CHART.deficit + 2.2, BASE - 32.8 * B * 0.55, 0.5]} t0={EV.deficit + 0.3} big="−$32.8B" small="ACCUMULATED LOSSES · END OF 2022" size={96} color={RED} />
          <Card t={t} t0={EV.quote} x={1440} y={200} w={760} until={EV.turned}>
            <div style={{ fontFamily: BODY, fontWeight: 900, fontSize: 40, lineHeight: 1.2, color: C.white }}>“We have incurred significant losses since inception.”</div>
            <Src>— Uber, annual report (10-K), 2023</Src>
          </Card>
          <Pin t={t} cam={cam} p={[P_CHART.y23, BASE + 1.9 * B + 0.5, 0]} t0={EV.p23} big="+$1.9B" small="2023" size={54} color={C.green} />
          <Pin t={t} cam={cam} p={[P_CHART.y24, BASE + 9.9 * B + 0.5, 0]} t0={EV.p23 + 0.8} big="+$9.9B" small="2024" size={54} color={C.green} />
          <Pin t={t} cam={cam} p={[P_CHART.y25, BASE + 10.1 * B + 0.5, 0]} t0={EV.p25} big="+$10.1B" small="2025 · NET PROFIT" size={54} color={C.green} />
          {cor("magnify", 1480, 520, EV.changed - 0.3, 0.5, -0.8, "squint")}
        </>
      )}
      {/* ---------- 4 TWO PRICES ---------- */}
      {s === 4 && (
        <>
          <Card t={t} t0={EV.sentence + 0.4} x={960} y={860} w={1640} until={EV.upfront}>
            <Kicker>UBER ANNUAL REPORT (10-K, 2025) · HOW IT EARNS FROM RIDES</Kicker>
            <div style={{ fontFamily: BODY, fontWeight: 800, fontSize: 34, lineHeight: 1.45, color: C.white, marginTop: 10 }}>
              “…the service fee is either <Hl k={ease(t, EV.fixedPct - 0.3, EV.fixedPct + 0.5)}>a fixed percentage of the end-user fare</Hl> or <Hl k={ease(t, EV.diff - 0.3, EV.diff + 1.4)}>the difference between the amount paid by an end-user and the amount earned by Drivers.</Hl>”
            </div>
          </Card>
          <Pin t={t} cam={cam} p={[P_DOC.rider[0], 2.9, P_DOC.rider[2]]} t0={EV.upfront} big="$30.00" small="YOU: FIXED PRICE UP FRONT" size={64} />
          <Pin t={t} cam={cam} p={[P_DOC.driver[0], 2.9, P_DOC.driver[2]]} t0={EV.timeDist} big="TIME + DISTANCE" small="DRIVER: PAID SEPARATELY" size={50} color={C.green} />
          <Pin t={t} cam={cam} p={[X.doc + 1.5, 3.1, 1.6]} t0={EV.between + 0.2} big="THE GAP" small="UBER KEEPS IT" size={54} />
          <Stamp t={t} t0={EV.notComm} x={960} y={190} text="NOT A COMMISSION" until={EV.twoPrices} color={C.white} />
          <Slam t={t} t0={EV.twoPrices} text={<>TWO PRICES. <span style={{ color: C.green }}>ONE RIDE.</span></>} size={120} top={120} />
        </>
      )}
      {/* ---------- 5 THE OLD SPLIT ---------- */}
      {s === 5 && (
        <>
          <Pin t={t} cam={cam} p={[P_DOC.pie[0], 4.0, 0]} t0={EV.uk20} big={t < EV.uk25 ? "UBER: 20%" : "UBER: 25%"} small={t < EV.uk25 ? "UK, AT LAUNCH · FIXED" : "UK, LATER · STILL FIXED"} size={64} until={EV.oxford} />
          <Label t={t} t0={EV.replaced} x={960} y={1000} big="" small="FROM 2022 (US) · 2023 (UK): A DIFFERENT SPLIT EVERY TRIP" size={60} />
          <Card t={t} t0={EV.oxford} x={600} y={250} w={900}>
            <div style={{ fontFamily: BODY, fontWeight: 900, fontSize: 38, lineHeight: 1.2, color: C.white }}>“Uber's take rate (the percentage they keep) is no longer stable but varies trip-by-trip.”</div>
            <Src>— Binns et al., University of Oxford, FAccT 2025</Src>
          </Card>
        </>
      )}
      {/* ---------- 6 HOW MUCH UBER KEEPS ---------- */}
      {s === 6 && (
        <>
          <Slam t={t} t0={EV.s6 + 0.1} text={<>HOW MUCH OF THE <span style={{ color: C.green }}>$30</span> DOES UBER KEEP?</>} size={92} top={150} until={EV.s6 + 4.3} />
          <Slam t={t} t0={EV.s6 + 4.45} text={<>NOBODY OUTSIDE UBER<br />KNOWS EXACTLY</>} size={92} top={130} until={EV.disagree + 0.4} />
          {t < EV.offer - 0.8 && CUTS.map((c, i) => {
            const L = [["~21%", "UBER SAYS · Q3 2025", "after insurance & fees"], ["25→29%", "OXFORD · UK MEDIAN", "1.5M trips, 258 drivers"], ["~42%", "1 US DRIVER", "Columbia lecturer, 2024"], ["50%+", "3 US DRIVERS", "some cities, 2026"]][i];
            return (
              <React.Fragment key={i}>
                <Pin t={t} cam={cam} p={[X.cut + 0.5 + c.x, 3.55, 0]} t0={EV[c.at]} big={L[0]} size={70} color={i === 0 ? C.white : C.green} />
                <Pin t={t} cam={cam} p={[X.cut + 0.5 + c.x, -0.15, 0.6]} t0={EV[c.at] + 0.15} big="" small={<>{L[1]}<br /><span style={{ fontWeight: 500, opacity: 0.8 }}>{L[2]}</span></>} size={60} />
              </React.Fragment>
            );
          })}
          <Stamp t={t} t0={EV.small} x={960} y={1010} text="SMALL SAMPLES · DIFFERENT DEFINITIONS" size={40} color={RED} rot={-2} until={EV.offer - 0.8} />
          <Pin t={t} cam={cam} p={[P_CUT.driver[0], 2.5, P_CUT.driver[2]]} t0={EV.offer} big="OFFER" small="DRIVER SEES" size={60} color={C.green} />
          <Pin t={t} cam={cam} p={[P_CUT.rider[0], 2.5, P_CUT.rider[2]]} t0={EV.price} big="PRICE" small="RIDER SEES" size={60} />
          <Slam t={t} t0={EV.split} text={<>NEITHER SEES <span style={{ color: C.green }}>THE SPLIT</span></>} size={110} top={110} />
          <Pin t={t} cam={cam} p={[X.cut + 0.5, 1.45, 3.4]} t0={EV.split} big="?" size={110} color={C.bg} />
        </>
      )}
      {/* ---------- 7 THE DRIVER'S MATH ---------- */}
      {s === 7 && (
        <>
          {LANES.map((z, li) => {
            const t0 = li ? EV.d42 : EV.d21;
            const left = driverLeft(t, li);
            const final = (li ? EV.k676 : EV.k13);
            const col = t >= final ? (li ? RED : C.green) : C.white;
            return <Pin key={li} t={t} cam={cam} p={[STACK_X + 0.9, left * U + 0.4, z]} t0={t0} big={money(left)} small={li ? "IF UBER KEEPS 42%" : "IF UBER KEEPS 21%"} size={t >= final ? 76 : 58} color={col} />;
          })}
          <Pin t={t} cam={cam} p={[X.road + 1, 0.3, LANES[1] + 0.9]} t0={EV.tripMiles} big="10 MI TRIP" size={42} color={C.green} until={EV.irs} />
          <Pin t={t} cam={cam} p={[X.road - 5.2, 0.3, LANES[1] + 0.9]} t0={EV.pickup} big="+4 MI PICKUP" size={42} until={EV.irs} />
          <Card t={t} t0={EV.irs} x={1500} y={900} w={620} until={EV.same}>
            <Kicker>IRS STANDARD MILEAGE RATE</Kicker>
            <div style={{ fontFamily: HEAD, fontSize: 96, color: C.white, lineHeight: 1.05 }}>76¢ <span style={{ fontSize: 48 }}>/ MILE</span></div>
            <Src>Jul–Dec 2026 · fuel, wear, insurance, value</Src>
          </Card>
          {["FUEL", "WEAR", "INSURANCE", "VALUE"].map((w, i) => <Pin key={w} t={t} cam={cam} p={[ICON_X[i], 1.7, -3.0]} t0={EV[["fuel", "wear", "ins", "value"][i]]} big={w} size={34} color={RED} until={EV.same} />)}
          <Label t={t} t0={EV.fourteen} x={1420} y={170} big="14 MI × 76¢ = −$10.64" size={66} color={RED} until={EV.same} />
          <Slam t={t} t0={EV.same} text={<>SAME RIDE. <span style={{ color: C.green }}>TWO JOBS.</span></>} size={120} top={120} />
        </>
      )}
      {/* ---------- 8 PAY PER HOUR ---------- */}
      {s === 8 && (
        <>
          <Pin t={t} cam={cam} p={[X.clock + 1.6, 2.6, 0.4]} t0={EV.p22} big={t < EV.p19 ? "£22.20 / HR" : "£19.06 / HR"} size={70} color={t < EV.p19 ? C.white : RED} until={EV.weekly} />
          <Label t={t} t0={EV.fell} x={960} y={1000} big="" small="UK · OXFORD 2025 · AVERAGE PAY PER WORKING HOUR · INFLATION-ADJUSTED · BEFORE CAR COSTS" size={60} />
          <Card t={t} t0={EV.weekly} x={1480} y={300} w={560} until={EV.rightNow}>
            <Kicker>DRIVER APP · LAST WEEK</Kicker>
            {["DRIVER EARNINGS", "UBER", "INSURANCE", "TAXES + FEES"].map((r, i) => <div key={r} style={{ display: "flex", alignItems: "center", gap: 14, marginTop: 14 }}><div style={{ width: [260, 120, 80, 60][i], height: 22, borderRadius: 8, background: i === 0 ? C.green : "rgba(255,255,255,0.5)" }} /><div style={{ fontFamily: MONO, fontWeight: 800, fontSize: 20, color: C.white }}>{r}</div></div>)}
            <Src>a weekly average (Uber, as reported)</Src>
          </Card>
          <Card t={t} t0={EV.rightNow} x={1480} y={300} w={560} border={C.white}>
            <Kicker>NEW TRIP · ACCEPT?</Kicker>
            <div style={{ fontFamily: HEAD, fontSize: 120, color: C.white, lineHeight: 1 }}>$?.??</div>
          </Card>
        </>
      )}
      {/* ---------- 9 THE LOOP ---------- */}
      {s === 9 && (
        <>
          <Label t={t} t0={EV.loopA} x={340} y={300} big="MORE RIDERS" size={60} color={C.white} until={EV.newcomer - 0.3} />
          <Label t={t} t0={EV.loopB} x={1580} y={300} big="MORE DRIVERS" size={60} color={C.green} until={EV.newcomer - 0.3} />
          <Label t={t} t0={EV.loopC} x={960} y={1000} big="SHORTER WAITS" size={60} color={C.white} until={EV.rises} />
          <Label t={t} t0={EV.rises} x={960} y={1000} big="PRICE ↑ → MORE CARS" size={70} color={C.white} until={EV.newcomer - 0.3} />
          <Pin t={t} cam={cam} p={[X.loop + 6.2, 1.4, -3.2]} t0={EV.newcomer} big="NEWCOMER" small="SLOW · EMPTY" size={50} color={CL.grey} />
          <Slam t={t} t0={EV.buying} text={<>THE LOSSES BOUGHT <span style={{ color: C.green }}>THE LOOP</span></>} size={100} top={120} />
        </>
      )}
      {/* ---------- 10 THE PROFIT HEADLINE ---------- */}
      {s === 10 && (
        <>
          {t < EV.engine - 0.4 && (
            <>
              <Pin t={t} cam={cam} p={[P_CHART.y25, BASE + 10.1 * B + 0.45, 0]} t0={SEC[10]} big="$10.1B" small="NET PROFIT 2025" size={60} color={C.green} until={EV.tax} />
              <Pin t={t} cam={cam} p={[P_CHART.y25 + 1.1, BASE + 10.1 * B + 0.35, -0.6]} t0={EV.tax + 0.4} big="$5.0B" small="TAX ACCOUNTING" size={56} color={CL.grey} />
              <Pin t={t} cam={cam} p={[P_CHART.y24 + 1.1, BASE + 9.9 * B + 0.35, -0.6]} t0={EV.six4 + 0.4} big="$6.4B" small="TAX ACCOUNTING 2024" size={48} color={CL.grey} />
              <Pin t={t} cam={cam} p={[P_CHART.y24 - 0.35, BASE - 0.35, 1.2]} t0={EV.oi24} big="$2.8B" small="OPERATING INCOME 2024" size={46} />
              <Pin t={t} cam={cam} p={[P_CHART.y25 - 0.35, BASE - 0.35, 1.2]} t0={EV.oi25} big="$5.6B" small="2025" size={46} />
            </>
          )}
          <Pin t={t} cam={cam} p={[P_CHART.pie[0], P_CHART.pie[1] + 2.3, 0]} t0={EV.rev30} big="$29.7B FROM RIDES" small="OF $52.0B TOTAL REVENUE · 2025" size={64} color={C.green} />
          {cor("magnify", 1480, 560, EV.tax, 0.48, -0.8, "squint", EV.engine - 0.4)}
        </>
      )}
      {/* ---------- 11 THE RISKS ---------- */}
      {s === 11 && (
        <>
          {LAMPS.map((l, i) => {
            const L = [["+$851M", "INSURANCE COST · 2025"], ["EMPLOYEES?", "MEXICO 2024 · NEW ZEALAND 2025"], ["ROBOTAXIS", "WAYMO · ZOOX · TESLA"]][i];
            return <Pin key={l.at} t={t} cam={cam} p={[X.risk + l.x, 3.6, -1.8]} t0={EV[l.at]} big={L[0]} small={i === 2 ? (t >= EV.waymo ? L[1] : undefined) : L[1]} size={56} color={RED} />;
          })}
          <Label t={t} t0={EV.aurora} x={960} y={1000} big="" small="−$802M PAPER LOSS ON ITS AURORA (SELF-DRIVING) STAKE · 2025" size={60} />
          <Pin t={t} cam={cam} p={[X.risk + 6.5, 3.6, -0.6]} t0={EV.ownCars + 0.4} big="CAR COST" small="NOW UBER'S PROBLEM" size={50} color={RED} />
        </>
      )}
      {/* ---------- 12 IF YOU DRIVE ---------- */}
      {s === 12 && (
        <>
          <Card t={t} t0={EV.perMile - 0.4} x={420} y={250} w={620} until={EV.costLess - 0.5}>
            <Kicker>NEW TRIP OFFER · EXAMPLE</Kicker>
            <div style={{ fontFamily: HEAD, fontSize: 84, color: C.white, lineHeight: 1.05 }}>$11.50</div>
            <div style={{ fontFamily: MONO, fontWeight: 800, fontSize: 28, color: C.greenSoft }}>9 MI · 24 MIN</div>
          </Card>
          {t >= EV.perMile && t < EV.costLess - 0.5 && (
            <>
              <Dial x={1180} y={300} k={ease(t, EV.perMile, EV.perMile + 1)} value="$1.28" label="PER MILE" color={C.green} />
              <Dial x={1560} y={300} k={0.6 * ease(t, EV.perMile + 0.3, EV.perMile + 1.3)} value="$0.48" label="PER MINUTE" color={C.white} />
            </>
          )}
          <Card t={t} t0={EV.countMiles - 0.2} x={420} y={760} w={620} until={EV.costLess - 0.5}>
            <Kicker>BEFORE YOU ACCEPT</Kicker>
            {[["countMiles", "PICKUP MILES"], ["home", "MILES HOME"], ["know", "MY COST PER MILE"]].map(([k, txt]) => (
              <div key={k} style={{ fontFamily: HEAD, fontSize: 52, color: C.white, marginTop: 8, opacity: t >= EV[k] ? 1 : 0.25 }}><span style={{ color: t >= EV[k] ? C.green : C.grey }}>✓</span> {txt}</div>
            ))}
          </Card>
          <Pin t={t} cam={cam} p={[X.road + 3, 1.5, 2.9]} t0={EV.costLess} big="PAID OFF" small="CAN COST LESS" size={50} color={C.green} />
          <Pin t={t} cam={cam} p={[X.road + 6, 1.5, 2.9]} t0={EV.costMore} big="NEW, ON A LOAN" small="CAN COST MORE" size={50} color={RED} />
          <Slam t={t} t0={EV.yours} text={<>KNOW <span style={{ color: C.green }}>YOUR</span> NUMBERS</>} size={110} top={110} />
        </>
      )}
      {/* ---------- 13 THE VERDICT ---------- */}
      {s === 13 && (
        <>
          <Stamp t={t} t0={EV.riderPays} x={560} y={200} text="BOTH SIDES PAY" rot={-5} until={EV.copy} />
          <Stamp t={t} t0={EV.gap13} x={1360} y={200} text="UBER KEEPS THE GAP" rot={4} color={C.white} until={EV.copy} />
          <Stamp t={t} t0={EV.holds} x={960} y={930} text="THE DRIVER OWNS THE CAR" rot={-2} color={RED} until={EV.copy} />
          <Label t={t} t0={EV.idea} x={960} y={150} big="OWN THE APP, NOT THE ASSET" size={80} color={C.white} />
          {["CLEANERS", "TUTORS", "REPAIRS"].map((w, i) => <Pin key={w} t={t} cam={cam} p={[X.table - 3 + i * 3, 1.3, -3.2]} t0={EV.cleaners + i * 0.2} big={w} size={44} color={t >= EV.nobody ? CL.grey : C.green} />)}
          <Slam t={t} t0={EV.nobody} text={<>NO LOOP = <span style={{ color: RED }}>NOBODY OPENS IT</span></>} size={90} top={900} />
          {cor("point", 1500, 420, SEC[13] + 0.3, 0.5, -0.8, "smug", EV.copy)}
        </>
      )}
      {/* ---------- 14 CLOSE + END ---------- */}
      {s === 14 && (
        <>
          <Pin t={t} cam={cam} p={[P_CITY.rider[0], 1.75, P_CITY.rider[2]]} t0={SEC[14] + 0.3} big="$30.00" size={96} until={EV.endScreen} />
          {t >= EV.second && t < EV.endScreen && (() => {
            const [x, y] = project(cam, [P_CITY.rider[0] + 0.9, 1.4, P_CITY.rider[2]], 1920, 1080);
            return <Abs style={{ left: x, top: y, translate: "-50% -50%", fontFamily: HEAD, fontSize: 90, color: "rgba(255,255,255,0.75)", filter: "blur(7px)", opacity: ease(t, EV.second, EV.second + 0.8) }}>$??.??</Abs>;
          })()}
          <Label t={t} t0={EV.duolingo} x={1350} y={190} big="NEXT: DUOLINGO" small="WHO PAYS FOR THE FREE APP?" size={80} color={C.green} until={EV.endScreen} />
          {cor("point", 1460, 480, SEC[14] + 0.6, 0.55, -0.7, "smug", EV.endScreen)}
          {end && (
            <AbsoluteFill style={{ background: `rgba(4,7,5,${ease(t, EV.endScreen, EV.endScreen + 0.6)})` }}>
              <Abs style={{ left: 120, top: 330, opacity: ease(t, EV.endScreen + 0.2, EV.endScreen + 0.8) }}>
                <div style={{ fontFamily: MONO, fontWeight: 800, fontSize: 34, letterSpacing: 14, color: C.white }}>SIDE HUSTLE</div>
                <div style={{ fontFamily: HEAD, fontSize: 150, color: C.green, textShadow: glow(C.green, 1), lineHeight: 1 }}>AUTOPSY</div>
                <div style={{ fontFamily: MONO, fontWeight: 500, fontSize: 26, color: C.grey, letterSpacing: 3, marginTop: 14 }}>every business, cut open</div>
                <div style={{ fontFamily: BODY, fontWeight: 800, fontSize: 30, color: C.greenSoft, marginTop: 40 }}>Education, not financial advice. Example numbers are labelled.</div>
              </Abs>
            </AbsoluteFill>
          )}
        </>
      )}

      {/* ---------- HUD ---------- */}
      {SECTION_NAMES[s] && (
        <Abs style={{ top: 40, left: 52, fontFamily: MONO, fontWeight: 800, fontSize: 22, letterSpacing: 4, color: C.green, textShadow: "0 2px 6px rgba(0,0,0,0.6)" }}>
          <span style={{ color: C.white, opacity: 0.75 }}>AUTOPSY · </span>{SECTION_NAMES[s]}
        </Abs>
      )}
      {examples && !end && <Abs style={{ top: s === 0 ? 40 : 76, left: 52, fontFamily: MONO, fontWeight: 800, fontSize: 18, letterSpacing: 3, color: C.bg, background: C.green, padding: "3px 10px", borderRadius: 4 }}>EXAMPLE NUMBERS</Abs>}
      {!end && s !== 0 && (
        <Abs style={{ bottom: 34, left: 52, fontFamily: MONO, fontWeight: 800, fontSize: 18, letterSpacing: 4, color: C.green, opacity: 0.6 }}>SIDE HUSTLE AUTOPSY</Abs>
      )}
      {SEC.slice(1).map((t0, i) => <AbsoluteFill key={i} style={{ background: "#FFFFFF", opacity: 0.12 * decay(t, t0, 16), pointerEvents: "none" }} />)}
    </>
  );
};

export const L002: React.FC = () => {
  const t = useCurrentFrame() / FPS;
  const cam = camAt(t);
  return (
    <AbsoluteFill style={{ background: CL.bg }}>
      <Audio src={staticFile("l002-audio.wav")} />
      <ThreeCanvas width={1920} height={1080} shadows gl={{ antialias: true, alpha: true }} camera={{ fov: 36, near: 0.1, far: 120 }}>
        <World t={t} cam={cam} />
      </ThreeCanvas>
      <Overlays t={t} cam={cam} />
    </AbsoluteFill>
  );
};
