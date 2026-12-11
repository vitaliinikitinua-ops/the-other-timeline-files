import { loadFont as loadAnton } from "@remotion/google-fonts/Anton";
import { loadFont as loadInter } from "@remotion/google-fonts/Inter";
import { loadFont as loadMono } from "@remotion/google-fonts/JetBrainsMono";
import React from "react";
import { AbsoluteFill, useCurrentFrame } from "remotion";

export const { fontFamily: HEAD } = loadAnton("normal", { weights: ["400"], subsets: ["latin"] });
export const { fontFamily: BODY } = loadInter("normal", { weights: ["600", "800", "900"], subsets: ["latin"] });
export const { fontFamily: MONO } = loadMono("normal", { weights: ["500", "800"], subsets: ["latin"] });

// Side Hustle Autopsy brand: black + neon green
export const C = {
  bg: "#040705",
  bg2: "#0A120C",
  green: "#39FF14",
  greenSoft: "#9DFF7A",
  greenDim: "#1E5A16",
  line: "rgba(57,255,20,0.10)",
  white: "#F2FFF0",
  grey: "#7C8F80",
};

export const glow = (c = C.green, s = 1) =>
  `0 0 ${8 * s}px ${c}, 0 0 ${24 * s}px ${c}AA, 0 0 ${60 * s}px ${c}55`;

// Background: near-black, faint green grid, vignette, moving scanline
export const Backdrop: React.FC<{ intensity?: number }> = ({ intensity = 1 }) => {
  const frame = useCurrentFrame();
  return (
    <AbsoluteFill style={{ backgroundColor: C.bg }}>
      <AbsoluteFill
        style={{
          backgroundImage: `linear-gradient(${C.line} 2px, transparent 2px), linear-gradient(90deg, ${C.line} 2px, transparent 2px)`,
          backgroundSize: "90px 90px",
          backgroundPosition: `0px ${(frame * 1.5) % 90}px`,
          opacity: 0.8 * intensity,
        }}
      />
      <AbsoluteFill
        style={{
          background: `radial-gradient(ellipse at 50% 42%, rgba(57,255,20,${0.16 * intensity}) 0%, rgba(4,7,5,0) 55%)`,
        }}
      />
      <AbsoluteFill
        style={{
          background:
            "radial-gradient(ellipse at 50% 50%, rgba(0,0,0,0) 45%, rgba(0,0,0,0.85) 100%)",
        }}
      />
      <AbsoluteFill
        style={{
          backgroundImage:
            "repeating-linear-gradient(0deg, rgba(0,0,0,0.25) 0px, rgba(0,0,0,0.25) 2px, transparent 2px, transparent 5px)",
          opacity: 0.5,
        }}
      />
    </AbsoluteFill>
  );
};

// Channel bug, top of the safe area
export const Bug: React.FC<{ n?: string }> = ({ n = "#001" }) => (
  <div
    style={{
      position: "absolute",
      top: 230,
      left: 0,
      right: 0,
      display: "flex",
      justifyContent: "center",
      gap: 18,
      fontFamily: MONO,
      fontWeight: 800,
      fontSize: 30,
      letterSpacing: 4,
      color: C.green,
      textShadow: glow(C.green, 0.4),
    }}
  >
    <span style={{ color: C.white, opacity: 0.7 }}>SIDE HUSTLE</span>
    <span>AUTOPSY {n}</span>
  </div>
);

// Word-by-word caption chunk: the active word is green
export const Caption: React.FC<{ words: string[]; active: number; y?: number }> = ({ words, active, y = 1330 }) => (
  <div
    style={{
      position: "absolute",
      top: y,
      left: 80,
      right: 160,
      textAlign: "center",
      fontFamily: BODY,
      fontWeight: 900,
      fontSize: 76,
      lineHeight: 1.1,
      color: C.white,
      textTransform: "uppercase",
      WebkitTextStroke: "3px #000",
      paintOrder: "stroke fill",
      textShadow: "0 6px 0 #000",
    }}
  >
    {words.map((w, i) => (
      <span key={i} style={{ color: i === active ? C.green : C.white, textShadow: i === active ? glow(C.green, 0.5) : "0 6px 0 #000" }}>
        {w}{" "}
      </span>
    ))}
  </div>
);

// ECG line: the channel's signature motif. `flat` 0..1 flattens it.
export const ECG: React.FC<{ y: number; flat?: number; offset?: number; opacity?: number }> = ({ y, flat = 0, offset = 0, opacity = 1 }) => {
  const W = 1080;
  const beat = (x: number) => {
    const p = ((x + offset) % 360) / 360;
    const k = 1 - flat;
    if (p > 0.42 && p < 0.46) return -40 * k;
    if (p > 0.46 && p < 0.5) return 170 * k;
    if (p > 0.5 && p < 0.55) return -120 * k;
    if (p > 0.6 && p < 0.7) return 25 * k * Math.sin(((p - 0.6) / 0.1) * Math.PI);
    return 0;
  };
  const pts: string[] = [];
  for (let x = 0; x <= W; x += 6) pts.push(`${x},${y - beat(x)}`);
  return (
    <svg width={1080} height={1920} style={{ position: "absolute", inset: 0, opacity }}>
      <polyline points={pts.join(" ")} fill="none" stroke={C.green} strokeWidth={6} strokeLinejoin="round" style={{ filter: `drop-shadow(0 0 10px ${C.green})` }} />
    </svg>
  );
};
