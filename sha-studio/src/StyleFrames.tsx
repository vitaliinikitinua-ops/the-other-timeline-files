import React from "react";
import { AbsoluteFill } from "remotion";
import { Backdrop, BODY, Bug, C, Caption, ECG, glow, HEAD, MONO } from "./brand";
import { Coroner } from "./Coroner";

// Frame 1 — the hook: "STOP."
export const FrameHook: React.FC = () => (
  <AbsoluteFill>
    <Backdrop />
    <Bug />
    <ECG y={560} offset={120} opacity={0.35} />
    <div style={{ position: "absolute", top: 330, left: 60, right: 140, textAlign: "center" }}>
      <div style={{ fontFamily: MONO, fontWeight: 800, fontSize: 40, color: C.grey, letterSpacing: 6 }}>DROPSHIPPING IN 2026?</div>
      <div
        style={{
          fontFamily: HEAD,
          fontSize: 330,
          lineHeight: 1,
          color: C.white,
          textShadow: glow(C.green, 1.2),
          rotate: "-4deg",
          marginTop: 10,
        }}
      >
        STOP.
      </div>
    </div>
    <div style={{ position: "absolute", left: 240, top: 640 }}>
      <Coroner pose="stop" eyes="squint" scale={1.0} />
    </div>
    <Caption words={["in", "2026,", "stop."]} active={2} />
  </AbsoluteFill>
);

// Frame 2 — the subtraction
const Chip: React.FC<{ label: string; y: number; struck?: boolean }> = ({ label, y, struck }) => (
  <div
    style={{
      position: "absolute",
      left: 540,
      top: y,
      padding: "14px 26px",
      border: `4px solid ${C.green}`,
      borderRadius: 14,
      fontFamily: MONO,
      fontWeight: 800,
      fontSize: 40,
      color: struck ? C.grey : C.green,
      background: "rgba(57,255,20,0.06)",
      boxShadow: struck ? "none" : glow(C.green, 0.4),
      textDecoration: struck ? "line-through" : "none",
      rotate: struck ? "4deg" : "0deg",
      opacity: struck ? 0.55 : 1,
    }}
  >
    − {label}
  </div>
);

export const FrameSubtract: React.FC = () => (
  <AbsoluteFill>
    <Backdrop />
    <Bug />
    <div style={{ position: "absolute", top: 320, left: 60, right: 140, textAlign: "center", fontFamily: HEAD, fontSize: 120, color: C.white, lineHeight: 1 }}>
      SALES <span style={{ color: C.green, textShadow: glow(C.green, 0.8) }}>≠</span> PROFIT
    </div>
    {/* price bar: full outline, the remaining slice filled */}
    <div style={{ position: "absolute", left: 140, top: 560, width: 300, height: 700, border: `5px dashed ${C.greenDim}`, borderRadius: 18 }} />
    <div style={{ position: "absolute", left: 140, top: 1140, width: 300, height: 120, background: C.green, borderRadius: 18, boxShadow: glow(C.green, 1) }} />
    <div style={{ position: "absolute", left: 140, top: 500, width: 300, textAlign: "center", fontFamily: MONO, fontWeight: 800, fontSize: 40, color: C.white }}>PRICE</div>
    <div style={{ position: "absolute", left: 140, top: 1160, width: 300, textAlign: "center", fontFamily: HEAD, fontSize: 64, color: "#041004" }}>WHAT'S LEFT</div>
    <Chip label="PRODUCT" y={580} struck />
    <Chip label="SHIPPING" y={700} struck />
    <Chip label="FEES" y={820} struck />
    <Chip label="REFUNDS" y={940} struck />
    <Chip label="ADS" y={1060} />
    <Caption words={["then", "subtract", "ADS"]} active={2} />
  </AbsoluteFill>
);

// Frame 3 — the verdict: flatline + toe tag + the Coroner
export const FrameVerdict: React.FC = () => (
  <AbsoluteFill>
    <Backdrop intensity={0.7} />
    <Bug />
    <ECG y={470} flat={1} />
    <div style={{ position: "absolute", top: 300, left: 60, right: 140, textAlign: "center", fontFamily: MONO, fontWeight: 800, fontSize: 38, color: C.grey, letterSpacing: 4 }}>
      PROFIT PER ORDER: <span style={{ color: C.green }}>≈ $0?</span>
    </div>
    <div
      style={{
        position: "absolute",
        top: 560,
        left: 90,
        width: 560,
        padding: "34px 40px",
        background: C.white,
        borderRadius: 26,
        rotate: "-6deg",
        boxShadow: `0 0 0 6px ${C.green}, ${glow(C.green, 1)}`,
      }}
    >
      <div style={{ fontFamily: MONO, fontWeight: 800, fontSize: 34, color: "#3C4A40" }}>CAUSE OF DEATH:</div>
      <div style={{ fontFamily: HEAD, fontSize: 130, lineHeight: 1.05, color: "#06200A" }}>GUESSING</div>
    </div>
    <div style={{ position: "absolute", left: 500, top: 700 }}>
      <Coroner pose="point" eyes="smug" look={-1} scale={0.95} />
    </div>
    <Caption words={["dropshipping", "isn't", "dead.", "guessing", "is."]} active={3} y={1340} />
    <div style={{ position: "absolute", bottom: 40, width: "100%", textAlign: "center", fontFamily: BODY, fontSize: 1, opacity: 0 }}>.</div>
  </AbsoluteFill>
);
