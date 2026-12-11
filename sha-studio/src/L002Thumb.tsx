// Thumbnail for Long #002 (1280×720): the two-prices moment (rider stack vs driver stack, the gap
// flying into the app) + "TWO PRICES" + the Coroner.
import React from "react";
import { AbsoluteFill } from "remotion";
import { ThreeCanvas } from "@remotion/three";
import { C, glow, HEAD, MONO } from "./brand";
import { Coroner } from "./Coroner";
import { CL } from "./clay";
import { project, V3 } from "./kit3d";
import { World, EV, X, Key } from "./L002World";

const Tag: React.FC<{ cam: Key; p: V3; text: string; color: string; size: number }> = ({ cam, p, text, color, size }) => {
  const [x, y] = project(cam, p, 1280, 720);
  return (
    <div style={{ position: "absolute", left: x, top: y, transform: "translate(-50%,-100%)", fontFamily: HEAD, fontSize: size, color, lineHeight: 1, textShadow: "0 6px 0 #000, 0 0 24px rgba(0,0,0,0.6)" }}>{text}</div>
  );
};

export const L002Thumb: React.FC = () => {
  const t = EV.between + 1.0;
  const cam: Key = { t, pos: [X.doc + 0.4, 3.4, 10.2], look: [X.doc - 1.6, 1.7, 1.0], fov: 34 };
  return (
    <AbsoluteFill style={{ background: CL.bg }}>
      <ThreeCanvas width={1280} height={720} shadows gl={{ antialias: true, alpha: true }} camera={{ fov: 34, near: 0.1, far: 120 }}>
        <World t={t} cam={cam} />
      </ThreeCanvas>
      <AbsoluteFill style={{ background: "linear-gradient(90deg, rgba(2,4,3,0.94) 0%, rgba(2,4,3,0.75) 34%, rgba(2,4,3,0) 52%)" }} />
      <Tag cam={cam} p={[X.doc - 1.5, 2.75, 1.6]} text="$30" color={C.white} size={96} />
      <Tag cam={cam} p={[X.doc + 1.5, 2.0, 1.6]} text="$?" color={C.green} size={96} />
      <div style={{ position: "absolute", left: 54, top: 120, fontFamily: HEAD, lineHeight: 0.88 }}>
        <div style={{ fontSize: 196, color: C.white, textShadow: `0 10px 0 #000` }}>TWO</div>
        <div style={{ display: "inline-block", marginTop: 12, fontSize: 132, color: C.bg, background: C.green, padding: "6px 24px", borderRadius: 12, boxShadow: glow(C.green, 0.8) }}>PRICES</div>
      </div>
      <div style={{ position: "absolute", left: 60, bottom: 40, fontFamily: MONO, fontWeight: 800, fontSize: 28, letterSpacing: 4, color: C.greenSoft }}>ONE RIDE · FULL AUTOPSY</div>
      <div style={{ position: "absolute", right: -80, bottom: -70 }}>
        <Coroner pose="point" eyes="smug" look={-0.8} scale={0.42} />
      </div>
    </AbsoluteFill>
  );
};
