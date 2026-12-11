import React from "react";
import { C } from "./brand";

// "The Coroner" — the channel mascot. Pure SVG, posed by props.
export type Pose = "idle" | "stop" | "point" | "magnify" | "shrug";
export type Eyes = "normal" | "shock" | "squint" | "smug";

export const Coroner: React.FC<{
  pose?: Pose;
  eyes?: Eyes;
  look?: number; // -1..1 pupils left/right
  scale?: number;
  talk?: number; // 0..1, the mask moves while he speaks
  style?: React.CSSProperties;
}> = ({ pose = "idle", eyes = "normal", look = 0, scale = 1, talk = 0, style }) => {
  const stroke = C.green;
  const coat = "#E9F3EA";
  const sw = 7;
  const f = `drop-shadow(0 0 12px ${C.green}88)`;
  const px = look * 10;

  const eye = (cx: number) => {
    if (eyes === "squint")
      return <path d={`M${cx - 22} ${232} Q${cx} ${218} ${cx + 22} ${232}`} stroke="#0B120D" strokeWidth={8} fill="none" strokeLinecap="round" />;
    if (eyes === "smug")
      return (
        <>
          <circle cx={cx + px} cy={232} r={11} fill="#0B120D" />
          <path d={`M${cx - 30} ${214} L${cx + 30} ${222}`} stroke="#0B120D" strokeWidth={8} strokeLinecap="round" />
        </>
      );
    const r = eyes === "shock" ? 7 : 12;
    return <circle cx={cx + px} cy={eyes === "shock" ? 230 : 234} r={r} fill="#0B120D" />;
  };

  // arms: shoulder at (110,360)/(290,360)
  const armR = {
    idle: "M290 360 Q330 430 320 500",
    stop: "M290 360 Q360 330 380 250",
    point: "M290 360 Q370 350 440 330",
    magnify: "M290 360 Q360 380 400 330",
    shrug: "M290 360 Q350 360 360 300",
  }[pose];
  const armL = {
    idle: "M110 360 Q70 430 80 500",
    stop: "M110 360 Q70 430 80 500",
    point: "M110 360 Q70 430 80 500",
    magnify: "M110 360 Q70 430 80 500",
    shrug: "M110 360 Q50 360 40 300",
  }[pose];
  const handR = { idle: [320, 505], stop: [384, 236], point: [446, 328], magnify: [404, 326], shrug: [362, 294] }[pose];
  const handL = { idle: [80, 505], stop: [80, 505], point: [80, 505], magnify: [80, 505], shrug: [38, 294] }[pose];

  return (
    <svg viewBox="-40 40 520 620" width={520 * scale} height={620 * scale} style={{ overflow: "visible", filter: f, ...style }}>
      {/* legs */}
      <path d="M160 540 L150 640 M240 540 L250 640" stroke="#0B120D" strokeWidth={34} strokeLinecap="round" />
      <path d="M160 540 L150 640 M240 540 L250 640" stroke={stroke} strokeWidth={4} strokeLinecap="round" opacity={0.6} fill="none" />
      {/* lab coat */}
      <path d="M120 330 Q200 300 280 330 L310 560 Q200 580 90 560 Z" fill={coat} stroke={stroke} strokeWidth={sw} strokeLinejoin="round" />
      <path d="M200 330 L200 560" stroke="#B9CBBB" strokeWidth={5} />
      <path d="M165 325 L200 395 L235 325" fill="none" stroke="#B9CBBB" strokeWidth={6} strokeLinejoin="round" />
      <rect x={222} y={420} width={50} height={34} rx={6} fill="#D3E3D4" stroke="#B9CBBB" strokeWidth={4} />
      <text x={247} y={444} fontSize={18} fontWeight={900} textAnchor="middle" fill="#0B120D" fontFamily="monospace">DR.</text>
      {/* arms */}
      <path d={armL} stroke={coat} strokeWidth={36} strokeLinecap="round" fill="none" />
      <path d={armR} stroke={coat} strokeWidth={36} strokeLinecap="round" fill="none" />
      <path d={armL} stroke={stroke} strokeWidth={4} strokeLinecap="round" fill="none" opacity={0.7} />
      <path d={armR} stroke={stroke} strokeWidth={4} strokeLinecap="round" fill="none" opacity={0.7} />
      {/* gloves */}
      <circle cx={handL[0]} cy={handL[1]} r={22} fill={C.green} />
      <circle cx={handR[0]} cy={handR[1]} r={pose === "stop" ? 30 : 22} fill={C.green} />
      {pose === "magnify" && (
        <g>
          <line x1={410} y1={320} x2={440} y2={270} stroke="#0B120D" strokeWidth={14} strokeLinecap="round" />
          <circle cx={460} cy={232} r={46} fill="rgba(57,255,20,0.12)" stroke={C.white} strokeWidth={9} />
        </g>
      )}
      {/* head */}
      <rect x={110} y={150} width={180} height={190} rx={80} fill="#C9A27E" stroke={stroke} strokeWidth={sw} />
      {/* hair */}
      <path d="M118 210 Q120 140 200 138 Q285 140 284 212 Q250 175 200 182 Q150 178 118 210 Z" fill="#141A15" />
      {/* head mirror + band */}
      <path d="M115 190 Q200 160 285 190" stroke="#141A15" strokeWidth={10} fill="none" />
      <circle cx={200} cy={168} r={30} fill="#DDEEDD" stroke={stroke} strokeWidth={6} />
      <circle cx={200} cy={168} r={9} fill="#0B120D" />
      <path d="M186 156 Q194 150 202 150" stroke="#fff" strokeWidth={5} strokeLinecap="round" fill="none" />
      {/* glasses */}
      <circle cx={162} cy={232} r={30} fill="#F4FFF2" stroke="#0B120D" strokeWidth={8} />
      <circle cx={238} cy={232} r={30} fill="#F4FFF2" stroke="#0B120D" strokeWidth={8} />
      <line x1={192} y1={232} x2={208} y2={232} stroke="#0B120D" strokeWidth={8} />
      {eye(162)}
      {eye(238)}
      {/* surgical mask */}
      <g transform={`translate(0 ${290}) scale(1 ${1 + 0.1 * talk}) translate(0 ${-290})`}>
      <path d="M128 268 Q200 252 272 268 L264 318 Q200 340 136 318 Z" fill="#BFE8C8" stroke="#0B120D" strokeWidth={5} />
      <path d="M140 284 Q200 272 260 284 M142 300 Q200 290 258 300" stroke="#8FBF9A" strokeWidth={4} fill="none" />
      </g>
    </svg>
  );
};
