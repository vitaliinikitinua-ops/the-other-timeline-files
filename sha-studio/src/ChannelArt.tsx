import React from "react";
import { AbsoluteFill } from "remotion";
import { Backdrop, C, glow, HEAD, MONO } from "./brand";
import { Coroner } from "./Coroner";

// ECG across any width, flatlining after `flatFrom` (0..1 of the width)
const WideECG: React.FC<{ w: number; h: number; y: number; flatFrom?: number }> = ({ w, h, y, flatFrom = 0.78 }) => {
  const pts: string[] = [];
  for (let x = 0; x <= w; x += 6) {
    const p = (x % 420) / 420;
    let d = 0;
    if (x / w < flatFrom) {
      if (p > 0.42 && p < 0.46) d = -40;
      else if (p > 0.46 && p < 0.5) d = 150;
      else if (p > 0.5 && p < 0.55) d = -110;
      else if (p > 0.6 && p < 0.7) d = 22 * Math.sin(((p - 0.6) / 0.1) * Math.PI);
    }
    pts.push(`${x},${y - d}`);
  }
  return (
    <svg width={w} height={h} style={{ position: "absolute", inset: 0 }}>
      <polyline points={pts.join(" ")} fill="none" stroke={C.green} strokeWidth={6} opacity={0.55} style={{ filter: `drop-shadow(0 0 10px ${C.green})` }} />
    </svg>
  );
};

// YouTube banner 2560x1440. Everything that matters sits in the 1546x423 centre (visible on every device).
export const Banner: React.FC = () => (
  <AbsoluteFill>
    <Backdrop />
    <WideECG w={2560} h={1440} y={720} />
    {/* safe area box: x 507..2053, y 508..931 */}
    <div style={{ position: "absolute", left: 507, top: 508, width: 1546, height: 423, display: "flex", alignItems: "center" }}>
      <div style={{ width: 300, height: 423, position: "relative", overflow: "visible" }}>
        <div style={{ position: "absolute", left: -40, top: -50 }}>
          <Coroner pose="idle" eyes="squint" scale={0.72} />
        </div>
      </div>
      <div style={{ flex: 1, paddingLeft: 40 }}>
        <div style={{ fontFamily: MONO, fontWeight: 800, fontSize: 34, letterSpacing: 8, color: C.green, textShadow: glow(C.green, 0.4) }}>
          MONEY MYTHS · DISSECTED
        </div>
        <div style={{ fontFamily: HEAD, fontSize: 136, lineHeight: 1, whiteSpace: "nowrap", color: C.white, textShadow: glow(C.green, 0.9), marginTop: 6 }}>
          SIDE HUSTLE <span style={{ color: C.green }}>AUTOPSY</span>
        </div>
        <div style={{ fontFamily: MONO, fontWeight: 500, fontSize: 34, color: C.white, opacity: 0.85, marginTop: 14 }}>
          Real math on make-money-online. No hype. No gurus.
        </div>
      </div>
    </div>
  </AbsoluteFill>
);

// Avatar 800x800 (YouTube crops it to a circle)
export const Avatar: React.FC = () => (
  <AbsoluteFill style={{ backgroundColor: C.bg }}>
    <AbsoluteFill style={{ background: `radial-gradient(circle at 50% 50%, rgba(57,255,20,0.25) 0%, rgba(4,7,5,0) 60%)` }} />
    <div style={{ position: "absolute", left: -176, top: -40 }}>
      <Coroner pose="idle" eyes="squint" scale={2.4} />
    </div>
    <div style={{ position: "absolute", inset: 22, borderRadius: "50%", border: `16px solid ${C.green}`, boxShadow: glow(C.green, 1) }} />
  </AbsoluteFill>
);
