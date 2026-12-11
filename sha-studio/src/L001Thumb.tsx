// Thumbnail for Long #001 (1280×720): the crush moment from the film + "−$20 PER SALE" + the Coroner.
import React from "react";
import { AbsoluteFill } from "remotion";
import { ThreeCanvas } from "@remotion/three";
import { C, glow, HEAD, MONO } from "./brand";
import { Coroner } from "./Coroner";
import { World, Key } from "./L001";
import EVJ from "./l001-events.json";

const EV = EVJ as Record<string, number>;
export const L001Thumb: React.FC = () => {
  const t = EV.crush + 1.5;
  const cam: Key = { t, pos: [-1.6, 2.7, 5.2], look: [-2.0, 2.1, 0], fov: 40 };
  return (
    <AbsoluteFill style={{ background: "#020403" }}>
      <ThreeCanvas width={1280} height={720} shadows gl={{ antialias: true }} camera={{ fov: 40, near: 0.1, far: 80 }}>
        <World t={t} cam={cam} />
      </ThreeCanvas>
      <AbsoluteFill style={{ background: "linear-gradient(90deg, rgba(2,4,3,0.92) 0%, rgba(2,4,3,0.7) 42%, rgba(2,4,3,0) 62%)" }} />
      <div style={{ position: "absolute", left: 54, top: 70, fontFamily: HEAD, lineHeight: 0.9 }}>
        <div style={{ fontSize: 270, color: C.white, textShadow: `0 10px 0 #000, ${glow(C.green, 0.9)}` }}>−$20</div>
        <div style={{ display: "inline-block", marginTop: 14, fontSize: 104, color: C.bg, background: C.green, padding: "6px 24px", borderRadius: 12, boxShadow: glow(C.green, 0.8) }}>PER SALE</div>
      </div>
      <div style={{ position: "absolute", left: 60, bottom: 40, fontFamily: MONO, fontWeight: 800, fontSize: 30, letterSpacing: 4, color: C.greenSoft }}>FULL AUTOPSY · 2026</div>
      <div style={{ position: "absolute", right: -70, bottom: -60 }}>
        <Coroner pose="stop" eyes="shock" look={-0.8} scale={0.62} />
      </div>
    </AbsoluteFill>
  );
};
