import React from "react";
import { AbsoluteFill } from "remotion";
import { Backdrop, C, glow, HEAD, MONO } from "./brand";
import { Coroner } from "./Coroner";

// Shorts cover 1080x1920 — one focal point: the hidden number. Text in the top/middle (bottom is covered by the UI).
export const Thumb001: React.FC = () => (
  <AbsoluteFill>
    <Backdrop />
    <div style={{ position: "absolute", top: 250, left: 40, right: 40, textAlign: "center", fontFamily: HEAD, fontSize: 200, lineHeight: 0.95, color: C.white, textShadow: glow(C.green, 1.1), rotate: "-4deg" }}>
      THEY <span style={{ color: C.green }}>HIDE</span><br />THIS
    </div>
    <div style={{ position: "absolute", top: 760, left: 60, right: 60, display: "flex", justifyContent: "center" }}>
      <div style={{ padding: "26px 50px", border: `10px solid ${C.green}`, borderRadius: 34, background: "rgba(57,255,20,0.08)", boxShadow: glow(C.green, 1.2) }}>
        <div style={{ fontFamily: MONO, fontWeight: 800, fontSize: 46, color: C.white, textAlign: "center", letterSpacing: 4 }}>PROFIT / ORDER</div>
        <div style={{ fontFamily: HEAD, fontSize: 230, color: C.green, textAlign: "center", filter: "blur(14px)", textShadow: glow(C.green, 1) }}>$??.??</div>
      </div>
    </div>
    <div style={{ position: "absolute", left: 300, top: 1130 }}>
      <Coroner pose="magnify" eyes="shock" look={-1} scale={1.05} />
    </div>
  </AbsoluteFill>
);

// 1280x720 version (search / suggested surfaces)
export const Thumb001Wide: React.FC = () => (
  <AbsoluteFill>
    <Backdrop />
    <div style={{ position: "absolute", left: 60, top: 90, fontFamily: HEAD, fontSize: 150, lineHeight: 0.95, color: C.white, textShadow: glow(C.green, 1), rotate: "-3deg" }}>
      THEY <span style={{ color: C.green }}>HIDE</span><br />THIS
    </div>
    <div style={{ position: "absolute", left: 60, top: 420, padding: "14px 34px", border: `8px solid ${C.green}`, borderRadius: 26, background: "rgba(57,255,20,0.08)", boxShadow: glow(C.green, 1) }}>
      <div style={{ fontFamily: HEAD, fontSize: 150, color: C.green, filter: "blur(10px)", textShadow: glow(C.green, 1) }}>$??.??</div>
    </div>
    <div style={{ position: "absolute", left: 760, top: 40 }}>
      <Coroner pose="magnify" eyes="shock" look={-1} scale={1.0} />
    </div>
  </AbsoluteFill>
);
