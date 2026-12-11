// SIDE HUSTLE AUTOPSY — channel trailer (16:9, 50 s).
// Sound + event times come from sha-trailer/song.js (out/events.json) and the measured piper voice.
// Picture: a stylized 3D morgue (three.js in Remotion) + 2D brand overlays + the Coroner.
import React, { useMemo } from "react";
import { AbsoluteFill, interpolate, spring, staticFile, useCurrentFrame, Easing } from "remotion";
import { Audio } from "@remotion/media";
import { ThreeCanvas } from "@remotion/three";
import { useThree } from "@react-three/fiber";
import * as THREE from "three";
import { BODY, C, glow, HEAD, MONO } from "./brand";
import { Coroner, Pose } from "./Coroner";
import VO from "./trailer-voice.json";
import EVJ from "./trailer-events.json";

export const TR_FPS = 30;
export const TR_DURATION = 50;
const EV = EVJ as Record<string, number>;
const SC = {
  hook: [0, 8.75], ex: [8.75, 15.5], shot: [15.5, 19.85], title: [19.85, 23.55], table: [23.55, 30.2],
  cut: [30.2, 34.45], real: [34.45, 41.6], math: [41.6, 43.75], close: [43.75, TR_DURATION],
} as const;
type SceneName = keyof typeof SC;
const sceneAt = (t: number): SceneName => (Object.keys(SC) as SceneName[]).find((k) => t >= SC[k][0] && t < SC[k][1]) ?? "close";

const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;
const pop = (t: number, t0: number, damping = 12, stiffness = 170) => (t < t0 ? 0 : spring({ frame: (t - t0) * TR_FPS, fps: TR_FPS, config: { damping, stiffness } }));
const decay = (t: number, t0: number, k = 6) => (t < t0 ? 0 : Math.exp(-(t - t0) * k));
const ease = (t: number, a: number, b: number) => interpolate(t, [a, b], [0, 1], { ...clamp, easing: Easing.inOut(Easing.cubic) });
const talk = (t: number) => VO.mouth.open[Math.min(VO.mouth.open.length - 1, Math.max(0, Math.round(t * TR_FPS)))] ?? 0;


// ---------- 3D building blocks ----------
const NeonBox: React.FC<{ size: [number, number, number]; position?: [number, number, number]; rotation?: [number, number, number]; color?: string; edge?: string; emissive?: number; edgeOpacity?: number; scale?: number | [number, number, number] }> = ({
  size, position = [0, 0, 0], rotation = [0, 0, 0], color = "#0E1A12", edge = C.green, emissive = 0.05, edgeOpacity = 1, scale = 1,
}) => {
  const edges = useMemo(() => new THREE.EdgesGeometry(new THREE.BoxGeometry(...size)), [size[0], size[1], size[2]]);
  return (
    <group position={position} rotation={rotation} scale={scale}>
      <mesh castShadow receiveShadow>
        <boxGeometry args={size} />
        <meshStandardMaterial color={color} metalness={0.35} roughness={0.45} emissive={color} emissiveIntensity={emissive} />
      </mesh>
      <lineSegments geometry={edges}>
        <lineBasicMaterial color={edge} transparent opacity={edgeOpacity} toneMapped={false} />
      </lineSegments>
    </group>
  );
};

const Glow: React.FC<{ size: [number, number, number]; position?: [number, number, number]; rotation?: [number, number, number]; intensity?: number; color?: string }> = ({ size, position = [0, 0, 0], rotation = [0, 0, 0], intensity = 2, color = C.green }) => (
  <mesh position={position} rotation={rotation}>
    <boxGeometry args={size} />
    <meshStandardMaterial color={color} emissive={color} emissiveIntensity={intensity} toneMapped={false} />
  </mesh>
);

// Morgue: floor grid, wall of drawers, steel table, overhead lamp with a visible cone
const Room: React.FC<{ t: number; lamp: number }> = ({ t, lamp }) => {
  const drawers: [number, number][] = [];
  for (let c = -4; c <= 4; c++) for (let r = 0; r < 3; r++) drawers.push([c * 1.5, 0.9 + r * 1.35]);
  return (
    <group>
      <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, -0.01, 0]} receiveShadow>
        <planeGeometry args={[60, 60]} />
        <meshStandardMaterial color="#060C08" metalness={0.5} roughness={0.55} />
      </mesh>
      <gridHelper args={[60, 60, C.greenDim, "#0F2614"]} position={[0, 0.001, 0]} />
      {/* wall of morgue drawers */}
      <group position={[0, 0, -6]}>
        <mesh position={[0, 3, -0.3]} receiveShadow>
          <boxGeometry args={[16, 6.5, 0.4]} />
          <meshStandardMaterial color="#0A110C" metalness={0.6} roughness={0.5} />
        </mesh>
        {drawers.map(([x, y], i) => (
          <group key={i}>
            <NeonBox size={[1.35, 1.2, 0.2]} position={[x, y, 0]} color="#111B14" edge={C.greenDim} edgeOpacity={0.9} />
            <Glow size={[0.45, 0.06, 0.08]} position={[x, y - 0.25, 0.14]} intensity={0.6 + 0.4 * Math.sin(i * 1.7 + t * 0.8) ** 2} />
          </group>
        ))}
      </group>
      {/* autopsy table */}
      <mesh position={[0, 1.05, 0]} castShadow receiveShadow>
        <boxGeometry args={[4.4, 0.14, 1.9]} />
        <meshStandardMaterial color="#26302B" metalness={0.85} roughness={0.28} />
      </mesh>
      <lineSegments position={[0, 1.05, 0]} geometry={useMemo(() => new THREE.EdgesGeometry(new THREE.BoxGeometry(4.4, 0.14, 1.9)), [])}>
        <lineBasicMaterial color={C.green} transparent opacity={0.6} toneMapped={false} />
      </lineSegments>
      <mesh position={[0, 0.5, 0]} castShadow>
        <cylinderGeometry args={[0.28, 0.45, 1.0, 24]} />
        <meshStandardMaterial color="#1A221E" metalness={0.8} roughness={0.35} />
      </mesh>
      {/* overhead lamp */}
      <group position={[0, 5.2, 0]}>
        <mesh>
          <cylinderGeometry args={[0.9, 1.2, 0.3, 40]} />
          <meshStandardMaterial color="#1B231E" metalness={0.8} roughness={0.3} />
        </mesh>
        <mesh position={[0, -0.16, 0]} rotation={[Math.PI / 2, 0, 0]}>
          <circleGeometry args={[1.05, 40]} />
          <meshStandardMaterial color="#DFFFD6" emissive="#C8FFB8" emissiveIntensity={3 * lamp} side={THREE.DoubleSide} toneMapped={false} />
        </mesh>
        <mesh position={[0, -2.2, 0]}>
          <coneGeometry args={[2.6, 4.0, 48, 1, true]} />
          <meshBasicMaterial color={C.green} transparent opacity={0.045 * lamp} depthWrite={false} side={THREE.DoubleSide} blending={THREE.AdditiveBlending} />
        </mesh>
      </group>
      <spotLight position={[0, 5, 0]} target-position={[0, 1, 0]} angle={0.62} penumbra={0.55} intensity={160 * lamp} distance={14} decay={2} color="#E4FFDC" castShadow shadow-mapSize={[1024, 1024]} />
      <pointLight position={[0, 2.2, -5.2]} intensity={10} distance={9} color={C.green} />
      <ambientLight intensity={0.12 + 0.1 * lamp} color="#9FC9A6" />
    </group>
  );
};

const Laptop: React.FC<{ p: number; position: [number, number, number] }> = ({ p, position }) => (
  <group position={[position[0], position[1] + (1 - p) * 2.5, position[2]]} scale={Math.max(0.001, p)} rotation={[0, 0.35, 0]}>
    <NeonBox size={[1.1, 0.06, 0.75]} />
    <group position={[0, 0.36, -0.36]} rotation={[-0.25, 0, 0]}>
      <NeonBox size={[1.1, 0.7, 0.05]} />
      <Glow size={[0.98, 0.58, 0.01]} position={[0, 0, 0.03]} intensity={0.5} color="#0F3A12" />
      <mesh position={[0.03, 0, 0.045]}>
        <circleGeometry args={[0.14, 3]} />
        <meshStandardMaterial color={C.green} emissive={C.green} emissiveIntensity={3} toneMapped={false} />
      </mesh>
    </group>
  </group>
);

const Bag: React.FC<{ p: number; position: [number, number, number] }> = ({ p, position }) => (
  <group position={[position[0], position[1] + (1 - p) * 2.5, position[2]]} scale={Math.max(0.001, p)} rotation={[0, -0.2, 0]}>
    <NeonBox size={[0.8, 0.9, 0.45]} position={[0, 0.45, 0]} />
    <mesh position={[0, 0.98, 0]}>
      <torusGeometry args={[0.2, 0.035, 12, 32, Math.PI]} />
      <meshStandardMaterial color={C.green} emissive={C.green} emissiveIntensity={2} toneMapped={false} />
    </mesh>
    <Glow size={[0.3, 0.06, 0.01]} position={[0, 0.55, 0.23]} intensity={2} />
  </group>
);

const Phone: React.FC<{ p: number; position: [number, number, number]; lie?: boolean; screen?: number }> = ({ p, position, lie = false, screen = 1 }) => (
  <group position={[position[0], position[1] + (1 - p) * 2.5, position[2]]} scale={Math.max(0.001, p)} rotation={lie ? [-Math.PI / 2 + 0.15, 0, 0.3] : [-0.2, -0.3, 0]}>
    <NeonBox size={[0.5, 1.0, 0.07]} position={[0, 0.5, 0]} />
    <Glow size={[0.42, 0.86, 0.01]} position={[0, 0.5, 0.04]} intensity={0.5 * screen} color="#155A1A" />
    {[0.75, 0.55, 0.35].map((y, i) => (
      <Glow key={i} size={[0.3, 0.06, 0.01]} position={[0, y, 0.05]} intensity={1.6 * screen} />
    ))}
  </group>
);

// Server tower = "startup"
const Tower: React.FC<{ p: number; position: [number, number, number]; t: number }> = ({ p, position, t }) => (
  <group position={position} scale={Math.max(0.001, p)}>
    <NeonBox size={[0.7, 1.4, 0.7]} position={[0, 0.7, 0]} />
    {[0.25, 0.5, 0.75, 1.0, 1.25].map((y, i) => (
      <Glow key={i} size={[0.5, 0.04, 0.01]} position={[0, y, 0.36]} intensity={0.8 + 1.5 * (Math.sin(t * 6 + i * 1.3) > 0.3 ? 1 : 0)} />
    ))}
  </group>
);

// Camera rig: keyframed per scene
const CamRig: React.FC<{ pos: [number, number, number]; look: [number, number, number]; fov?: number }> = ({ pos, look, fov = 38 }) => {
  const { camera } = useThree();
  camera.position.set(...pos);
  camera.lookAt(...look);
  const pc = camera as THREE.PerspectiveCamera;
  if (pc.fov !== fov) { pc.fov = fov; pc.updateProjectionMatrix(); }
  return null;
};
const lerp3 = (a: number[], b: number[], k: number) => a.map((v, i) => v + (b[i] - v) * k) as [number, number, number];

const camFor = (t: number): { pos: [number, number, number]; look: [number, number, number]; fov?: number } => {
  const s = sceneAt(t);
  const k = (r: readonly [number, number]) => ease(t, r[0], r[1]);
  switch (s) {
    case "hook": return { pos: lerp3([0, 6.2, 9.5], [0, 3.4, 5.6], k(SC.hook)), look: lerp3([0, 1.6, 0], [0, 1.2, 0], k(SC.hook)) };
    case "ex": return { pos: lerp3([3.2, 2.6, 6.4], [2.4, 2.3, 5.4], k(SC.ex)), look: [0, 1.9, 0] };
    case "shot": return { pos: lerp3([-3, 2.5, 6], [-2, 2.3, 5.5], k(SC.shot)), look: [0, 1.4, 0] };
    case "title": return { pos: lerp3([0, 2.4, 8.5], [0, 2.2, 7.4], k(SC.title)), look: [0, 1.6, 0], fov: 42 };
    case "table": return { pos: lerp3([0, 4.2, 7.2], [1.8, 2.9, 5.0], k(SC.table)), look: [0, 1.4, 0] };
    case "cut": return { pos: lerp3([-1.2, 2.9, 4.4], [0, 2.6, 3.8], k(SC.cut)), look: [0, 1.6, 0] };
    case "real": { const a = interpolate(t, SC.real as unknown as number[], [-0.5, 0.5]); return { pos: [Math.sin(a) * 8, 3.2, Math.cos(a) * 8], look: [0, 1.5, 0] }; }
    case "math": return { pos: [0, 3, 6], look: [0, 1.4, 0] };
    case "close": return { pos: lerp3([-3.2, 3.4, 6.4], [0, 3.0, 5.4], k([SC.close[0], SC.close[0] + 4])), look: [0, 1.3, 0] };
  }
};

// The business box: a package that is cut in two
const BusinessBox: React.FC<{ t: number }> = ({ t }) => {
  const s = sceneAt(t);
  if (s !== "table" && s !== "cut") return null;
  const drop = pop(t, EV.table - 0.35, 10, 140);
  const y = 1.12 + (1 - drop) * 3;
  // which shape is on the table
  const shape = s === "cut" ? "box" : t >= EV.appday ? "phone" : t >= EV.startup ? "tower" : "box";
  const swap = (t0: number) => 0.6 + 0.4 * pop(t, t0, 9, 200);
  if (s === "table") {
    if (shape === "tower") return <Tower p={swap(EV.startup)} position={[0, 1.12, 0]} t={t} />;
    if (shape === "phone") return <Phone p={swap(EV.appday)} position={[0, 1.15, 0]} />;
    return (
      <group position={[0, y, 0]} scale={t >= EV.hustle ? swap(EV.hustle) : 1}>
        <NeonBox size={[1.4, 0.9, 1.0]} position={[0, 0.45, 0]} color="#13201A" />
        <Glow size={[1.41, 0.06, 0.25]} position={[0, 0.9, 0]} intensity={1.2} />
      </group>
    );
  }
  // cut: a laser line sweeps, then the halves slide apart and the inside glows
  const laser = interpolate(t, [EV.cut - 0.5, EV.cut], [-0.8, 0.8], clamp);
  const open = ease(t, EV.cut, EV.cut + 0.7);
  return (
    <group position={[0, 1.12, 0]}>
      <group position={[-0.36 - open * 0.55, 0, 0]} rotation={[0, 0, open * 0.18]}>
        <NeonBox size={[0.7, 0.9, 1.0]} position={[0, 0.45, 0]} color="#13201A" />
        <Glow size={[0.01, 0.86, 0.96]} position={[0.355, 0.45, 0]} intensity={2.5 * open} />
      </group>
      <group position={[0.36 + open * 0.55, 0, 0]} rotation={[0, 0, -open * 0.18]}>
        <NeonBox size={[0.7, 0.9, 1.0]} position={[0, 0.45, 0]} color="#13201A" />
        <Glow size={[0.01, 0.86, 0.96]} position={[-0.355, 0.45, 0]} intensity={2.5 * open} />
      </group>
      {t < EV.cut + 0.1 && <Glow size={[0.02, 1.2, 0.02]} position={[0, 0.5, laser]} intensity={6} />}
      <pointLight position={[0, 0.8, 0]} intensity={14 * open} distance={4} color={C.green} />
    </group>
  );
};

// Example-store bar: rises to $39.99, the AD block slams it below zero
const MoneyBar: React.FC<{ t: number }> = ({ t }) => {
  if (sceneAt(t) !== "ex") return null;
  const rise = pop(t, EV.forty, 13, 120);
  const crush = pop(t, EV.lost, 9, 200);
  const h = Math.max(0.05, 2.0 * rise * (1 - crush) + 0.05);
  const adY = interpolate(crush, [0, 1], [4.5, 0.4], clamp);
  return (
    <group position={[0, 1.12, 0]}>
      <mesh position={[0, h / 2, 0]} castShadow>
        <boxGeometry args={[0.8, h, 0.8]} />
        <meshStandardMaterial color={C.green} emissive={C.green} emissiveIntensity={1.1 - 0.7 * crush} toneMapped={false} transparent opacity={0.95} />
      </mesh>
      {t >= EV.lost - 0.5 && <NeonBox size={[1.1, 0.7, 1.1]} position={[0, adY + h, 0]} color="#C9D8CC" edge={C.green} emissive={0.15} />}
    </group>
  );
};

const NextBody: React.FC<{ t: number }> = ({ t }) => {
  if (sceneAt(t) !== "close") return null;
  const slide = pop(t, EV.body - 0.25, 14, 110);
  return (
    <group position={[(1 - slide) * -6, 1.12, 0]}>
      <mesh position={[0, 0.28, 0]} rotation={[0, 0, Math.PI / 2]} scale={[1, 1, 1.25]} castShadow>
        <capsuleGeometry args={[0.38, 2.6, 8, 24]} />
        <meshStandardMaterial color="#D9E6DB" roughness={0.9} metalness={0} />
      </mesh>
      <group position={[1.95, 0.15, 0.45]} rotation={[0, 0, -0.3]}>
        <NeonBox size={[0.32, 0.18, 0.01]} color="#E8F2EA" edge={C.green} emissive={0.3} />
      </group>
    </group>
  );
};

const World: React.FC<{ t: number }> = ({ t }) => {
  const s = sceneAt(t);
  const lamp = Math.min(1, interpolate(t, [EV.lamp, EV.lamp + 0.08, EV.lamp + 0.16, EV.lamp + 0.3, EV.lamp + 0.4], [0, 1, 0.2, 1, 1], clamp));
  const cam = camFor(t);
  const hp = (t0: number) => (s === "hook" ? pop(t, t0, 11, 160) : 0);
  return (
    <>
      <CamRig {...cam} />
      <fog attach="fog" args={["#020403", 9, 22]} />
      <Room t={t} lamp={lamp} />
      {s === "hook" && (
        <>
          <Laptop p={hp(EV.course)} position={[-1.35, 1.12, 0.1]} />
          <Bag p={hp(EV.store)} position={[0, 1.12, 0]} />
          <Phone p={hp(EV.app)} position={[1.35, 1.12, 0.1]} />
        </>
      )}
      <MoneyBar t={t} />
      <BusinessBox t={t} />
      <NextBody t={t} />
    </>
  );
};

// ---------- 2D overlays ----------
const Abs: React.FC<React.PropsWithChildren<{ style?: React.CSSProperties }>> = ({ children, style }) => <div style={{ position: "absolute", ...style }}>{children}</div>;

const Tag: React.FC<{ t: number; t0: number; x: number; y: number; text: string; size?: number; color?: string; mono?: boolean }> = ({ t, t0, x, y, text, size = 34, color = C.green, mono = true }) => {
  if (t < t0) return null;
  const p = pop(t, t0, 12, 200);
  return (
    <Abs style={{ left: x, top: y, translate: "-50% -50%", scale: String(interpolate(p, [0, 1], [0.6, 1])), opacity: Math.min(1, p * 2), fontFamily: mono ? MONO : HEAD, fontWeight: 800, fontSize: size, letterSpacing: mono ? 3 : 1, color, textShadow: glow(color, 0.45), whiteSpace: "nowrap", padding: mono ? "6px 16px" : 0, border: mono ? `3px solid ${color}` : "none", background: mono ? "rgba(4,7,5,0.75)" : "none", borderRadius: 8 }}>
      {text}
    </Abs>
  );
};

const Slam: React.FC<{ t: number; t0: number; text: React.ReactNode; size: number; top: number; color?: string; from?: number }> = ({ t, t0, text, size, top, color = C.white, from = 2.2 }) => {
  if (t < t0) return null;
  const p = pop(t, t0, 13, 200);
  return (
    <Abs style={{ top, left: 0, right: 0, textAlign: "center", fontFamily: HEAD, fontSize: size, lineHeight: 1, color, scale: String(interpolate(p, [0, 1], [from, 1])), opacity: Math.min(1, p * 3), textShadow: `0 8px 0 #000, ${glow(C.green, 0.7)}` }}>
      {text}
    </Abs>
  );
};

type Chunk = { t: number; end: number; words: { w: string; t: number; end: number }[] };
const CHUNKS: Chunk[] = (() => {
  const out: Chunk[] = [];
  for (const l of VO.lines) {
    const ws = l.words;
    let i = 0;
    while (i < ws.length) {
      let j = i + 1;
      // up to 5 words, break after punctuation
      while (j < ws.length && j - i < 5 && !/[.,]$/.test(ws[j - 1].w)) j++;
      const part = ws.slice(i, j);
      out.push({ t: part[0].t, end: part[part.length - 1].end + 0.2, words: part });
      i = j;
    }
  }
  for (let k = 0; k < out.length - 1; k++) out[k].end = Math.min(out[k].end, out[k + 1].t);
  return out;
})();

const Captions: React.FC<{ t: number }> = ({ t }) => {
  const c = CHUNKS.find((k) => t >= k.t && t < k.end);
  if (!c) return null;
  return (
    <Abs style={{ bottom: 70, left: 200, right: 200, textAlign: "center", fontFamily: BODY, fontWeight: 900, fontSize: 52, lineHeight: 1.1, textTransform: "uppercase", WebkitTextStroke: "3px #000", paintOrder: "stroke fill" }}>
      {c.words.map((w, i) => {
        const on = t >= w.t && t < w.end + 0.1;
        return (
          <span key={i} style={{ color: on ? C.green : C.white, textShadow: on ? glow(C.green, 0.4) : "0 4px 0 #000", marginRight: 16, display: "inline-block" }}>
            {w.w}
          </span>
        );
      })}
    </Abs>
  );
};

// A store dashboard card that flips over to show what the screenshot hides
const ScreenshotCard: React.FC<{ t: number }> = ({ t }) => {
  const inP = pop(t, SC.shot[0], 13, 150);
  const flip = pop(t, EV.flip, 11, 160);
  const rot = interpolate(flip, [0, 1], [0, 180]);
  const face: React.CSSProperties = { position: "absolute", inset: 0, backfaceVisibility: "hidden", borderRadius: 28, padding: "40px 48px", boxSizing: "border-box", background: "#0A120C", border: `4px solid ${C.green}`, boxShadow: `0 30px 80px #000, ${glow(C.green, 0.35)}` };
  return (
    <Abs style={{ left: 960, top: 470, translate: "-50% -50%", width: 760, height: 470, perspective: 1600, scale: String(interpolate(inP, [0, 1], [0.7, 1])), opacity: inP }}>
      <div style={{ position: "absolute", inset: 0, transformStyle: "preserve-3d", transform: `rotateY(${rot}deg) rotateX(${8 - 8 * inP}deg)` }}>
        <div style={face}>
          <div style={{ fontFamily: MONO, fontWeight: 800, fontSize: 26, color: C.grey, letterSpacing: 3 }}>STORE DASHBOARD · TODAY</div>
          <div style={{ fontFamily: BODY, fontWeight: 900, fontSize: 40, color: C.white, marginTop: 34 }}>New order #1001</div>
          <div style={{ fontFamily: HEAD, fontSize: 150, color: C.green, textShadow: glow(C.green, 0.8), marginTop: 10 }}>+$39.99</div>
          <div style={{ fontFamily: MONO, fontWeight: 800, fontSize: 26, color: C.greenSoft, letterSpacing: 2, marginTop: 6 }}>SALES ▲</div>
        </div>
        <div style={{ ...face, transform: "rotateY(180deg)", background: "#0B0F0C" }}>
          <div style={{ fontFamily: MONO, fontWeight: 800, fontSize: 24, color: C.grey, letterSpacing: 2, lineHeight: 1.5 }}>AFTER PRODUCT, SHIPPING,<br />FEES, REFUNDS AND ADS</div>
          <div style={{ fontFamily: HEAD, fontSize: 170, color: C.white, textShadow: glow(C.green, 0.5), marginTop: 18 }}>−$20.27</div>
          <div style={{ fontFamily: MONO, fontWeight: 800, fontSize: 26, color: C.green, letterSpacing: 3 }}>PER ORDER · EXAMPLE NUMBERS</div>
        </div>
      </div>
    </Abs>
  );
};

const SourceCards: React.FC<{ t: number }> = ({ t }) => {
  const a = pop(t, EV.real, 12, 170);
  const b = pop(t, EV.example, 12, 170);
  const hl = t >= EV.which - 0.6 ? 0.5 + 0.5 * Math.sin((t - EV.which) * 10) ** 2 : 0;
  const card = (p: number, x: number, rot: number, head: string, line1: string, line2: string, stamp: string, solid: boolean) => (
    <Abs style={{ left: x, top: 455, translate: "-50% -50%", width: 620, height: 400, scale: String(interpolate(p, [0, 1], [0.6, 1])), rotate: `${rot * (1 - p) * 3 + rot}deg`, opacity: Math.min(1, p * 2), background: "rgba(8,14,10,0.92)", border: `4px ${solid ? "solid" : "dashed"} ${C.green}`, borderRadius: 24, padding: "34px 40px", boxSizing: "border-box", boxShadow: `0 30px 70px #000, ${glow(C.green, 0.25 + 0.4 * hl)}` }}>
      <div style={{ fontFamily: MONO, fontWeight: 800, fontSize: 24, letterSpacing: 3, color: C.grey }}>{head}</div>
      <div style={{ fontFamily: BODY, fontWeight: 900, fontSize: 44, color: C.white, marginTop: 26, lineHeight: 1.15 }}>{line1}</div>
      <div style={{ fontFamily: MONO, fontWeight: 500, fontSize: 26, color: C.greenSoft, marginTop: 16 }}>{line2}</div>
      <div style={{ position: "absolute", right: 30, bottom: 26, rotate: "-8deg", fontFamily: HEAD, fontSize: 56, color: solid ? C.bg : C.green, background: solid ? C.green : "transparent", border: `5px solid ${C.green}`, padding: "2px 18px", borderRadius: 10, textShadow: solid ? "none" : glow(C.green, 0.5) }}>{stamp}</div>
    </Abs>
  );
  return (
    <>
      {card(a, 610, -2, "REAL NUMBER", "Shopify Basic card fee: 2.9% + 30¢", "source: shopify.com/pricing", "SOURCED", true)}
      {card(b, 1310, 2, "EXAMPLE NUMBER", "Product cost: $12 per order", "illustration, said out loud", "EXAMPLE", false)}
    </>
  );
};

const Title: React.FC<{ t: number }> = ({ t }) => {
  const p = pop(t, EV.title, 12, 160);
  const flash = decay(t, EV.title, 5);
  const ecgX = interpolate(t, [EV.title, EV.title + 1.4], [0, 1920], clamp);
  const pts: string[] = [];
  for (let x = 0; x <= ecgX; x += 8) {
    const ph = ((x + 40) % 480) / 480;
    let y = 0;
    if (ph > 0.42 && ph < 0.46) y = -24; else if (ph > 0.46 && ph < 0.5) y = 90; else if (ph > 0.5 && ph < 0.55) y = -60;
    pts.push(`${x},${640 - y}`);
  }
  const corP = pop(t, VO.lines[3].words[5].t - 0.3, 11, 150);
  return (
    <>
      <AbsoluteFill style={{ background: `radial-gradient(ellipse at 50% 40%, rgba(57,255,20,${0.25 * flash}) 0%, rgba(0,0,0,0) 60%)` }} />
      <Abs style={{ top: 250, left: 0, right: 0, textAlign: "center", scale: String(interpolate(p, [0, 1], [1.6, 1])), opacity: Math.min(1, p * 3) }}>
        <div style={{ fontFamily: MONO, fontWeight: 800, fontSize: 40, letterSpacing: 18, color: C.white, opacity: 0.85 }}>SIDE HUSTLE</div>
        <div style={{ fontFamily: HEAD, fontSize: 230, lineHeight: 1, color: C.green, textShadow: glow(C.green, 1.2), letterSpacing: 6 }}>AUTOPSY</div>
      </Abs>
      <svg width={1920} height={1080} style={{ position: "absolute", inset: 0 }}>
        <polyline points={pts.join(" ")} fill="none" stroke={C.green} strokeWidth={5} style={{ filter: `drop-shadow(0 0 10px ${C.green})` }} />
      </svg>
      {corP > 0 && (
        <Abs style={{ left: 1430, top: 560 + (1 - corP) * 500 }}>
          <Coroner pose="point" eyes="smug" look={-0.6} scale={0.78} talk={talk(t)} />
        </Abs>
      )}
      <AbsoluteFill style={{ background: C.white, opacity: 0.55 * decay(t, EV.title, 14) }} />
    </>
  );
};

const Overlays: React.FC<{ t: number }> = ({ t }) => {
  const s = sceneAt(t);
  const coronerAt = (pose: Pose, x: number, y: number, t0: number, sc = 0.62, look = -0.5) => {
    const p = pop(t, t0, 12, 150);
    return <Abs style={{ left: x, top: y + (1 - p) * 420 }}><Coroner pose={pose} look={look} scale={sc} talk={talk(t)} /></Abs>;
  };
  return (
    <>
      {s === "hook" && (
        <>
          <Tag t={t} t0={EV.course + 0.15} x={700} y={370} text="COURSE" />
          <Tag t={t} t0={EV.store + 0.15} x={960} y={320} text="STORE" />
          <Tag t={t} t0={EV.app + 0.15} x={1225} y={370} text="APP IDEA" />
          <Slam t={t} t0={VO.lines[0].words.find((w) => w.w.startsWith("what"))!.t} text={<>WHAT'S <span style={{ color: C.green }}>LEFT?</span></>} size={150} top={110} />
        </>
      )}
      {s === "ex" && (
        <>
          <Tag t={t} t0={SC.ex[0] + 0.2} x={260} y={90} text="EXAMPLE NUMBERS" size={28} />
          {t < EV.lost + 0.1 && <Tag t={t} t0={EV.forty} x={600} y={300} text="$39.99 SALE" size={44} />}
          <Slam t={t} t0={EV.lost + 0.15} text={<>−$20.27 <span style={{ fontSize: 70, color: C.green }}>PER ORDER</span></>} size={170} top={120} color={C.white} />
          <Tag t={t} t0={EV.ad} x={1440} y={540} text="AD COST ≈ $39" size={40} />
          <Tag t={t} t0={EV.ad + 0.4} x={1440} y={610} text="median Meta CPA, 2025–26" size={22} color={C.greenSoft} />
        </>
      )}
      {s === "shot" && (
        <>
          <AbsoluteFill style={{ background: "rgba(2,4,3,0.55)" }} />
          <ScreenshotCard t={t} />
          {t >= EV.flip && coronerAt("magnify", 1470, 560, EV.flip, 0.6, -0.8)}
        </>
      )}
      {s === "title" && <Title t={t} />}
      {s === "table" && (
        <>
          <Tag t={t} t0={EV.table} x={960} y={110} text="ONE BUSINESS" size={40} />
          {t >= EV.hustle && t < EV.startup && <Tag t={t} t0={EV.hustle} x={960} y={185} text="SIDE HUSTLE" size={56} mono={false} color={C.white} />}
          {t >= EV.startup && t < EV.appday && <Tag t={t} t0={EV.startup} x={960} y={185} text="STARTUP" size={56} mono={false} color={C.white} />}
          {t >= EV.appday && <Tag t={t} t0={EV.appday} x={960} y={185} text="AN APP YOU USE EVERY DAY" size={56} mono={false} color={C.white} />}
        </>
      )}
      {s === "cut" && (
        <>
          <Tag t={t} t0={EV.pays} x={420} y={330} text="WHO PAYS" size={46} />
          <Tag t={t} t0={EV.costs} x={960} y={200} text="WHAT IT COSTS" size={46} />
          <Tag t={t} t0={EV.left} x={1500} y={330} text="WHAT'S LEFT" size={46} />
        </>
      )}
      {s === "real" && (
        <>
          <AbsoluteFill style={{ background: "rgba(2,4,3,0.6)" }} />
          <SourceCards t={t} />
        </>
      )}
      {s === "math" && (
        <AbsoluteFill style={{ background: C.bg, justifyContent: "center", alignItems: "center" }}>
          <div style={{ fontFamily: MONO, fontWeight: 800, fontSize: 30, letterSpacing: 10, color: C.grey, opacity: ease(t, EV.hype - 0.2, EV.hype) }}>NO HYPE.</div>
          <div style={{ fontFamily: MONO, fontWeight: 800, fontSize: 64, color: C.white, marginTop: 30 }}>
            {(() => {
              const full = "PRICE − COSTS − ADS = ";
              const n = Math.floor(interpolate(t, [EV.hype + 0.2, EV.math], [0, full.length], clamp));
              return <>{full.slice(0, n)}<span style={{ color: C.green, textShadow: glow(C.green, 0.8), opacity: t >= EV.math ? 1 : 0 }}>WHAT'S LEFT</span></>;
            })()}
          </div>
        </AbsoluteFill>
      )}
      {s === "close" && (
        <>
          {coronerAt("point", 1400, 520, EV.sub - 0.2, 0.7, -0.7)}
          {(() => {
            const p = pop(t, EV.sub, 10, 220);
            const pulse = t > EV.sub + 0.6 ? 1 + 0.04 * Math.sin((t - EV.sub) * 6) : 1;
            return (
              <Abs style={{ left: 960, top: 210, translate: "-50% -50%", scale: String(interpolate(p, [0, 1], [0.3, 1]) * pulse), opacity: Math.min(1, p * 3), background: C.green, color: C.bg, fontFamily: HEAD, fontSize: 84, padding: "10px 60px", borderRadius: 18, boxShadow: glow(C.green, 1) }}>
                SUBSCRIBE
              </Abs>
            );
          })()}
          <Tag t={t} t0={EV.body + 0.3} x={960} y={330} text="NEXT BODY: ALREADY ON THE TABLE" size={30} />
          {t >= EV.end && (
            <AbsoluteFill style={{ background: `rgba(4,7,5,${ease(t, EV.end, EV.end + 0.6) * 0.92})`, justifyContent: "center", alignItems: "center" }}>
              <div style={{ opacity: ease(t, EV.end + 0.2, EV.end + 0.8), textAlign: "center" }}>
                <div style={{ fontFamily: MONO, fontWeight: 800, fontSize: 38, letterSpacing: 16, color: C.white }}>SIDE HUSTLE</div>
                <div style={{ fontFamily: HEAD, fontSize: 170, color: C.green, textShadow: glow(C.green, 1) }}>AUTOPSY</div>
                <div style={{ fontFamily: MONO, fontWeight: 500, fontSize: 28, color: C.grey, letterSpacing: 4 }}>every business, cut open</div>
              </div>
            </AbsoluteFill>
          )}
        </>
      )}
      {/* scene-cut flash */}
      {(["ex", "shot", "table", "cut", "real", "close"] as SceneName[]).map((k) => (
        <AbsoluteFill key={k} style={{ background: C.green, opacity: 0.18 * decay(t, SC[k][0], 16), pointerEvents: "none" }} />
      ))}
      {/* channel bug */}
      {s !== "title" && s !== "math" && !(s === "close" && t >= EV.end) && (
        <Abs style={{ top: 44, right: 56, fontFamily: MONO, fontWeight: 800, fontSize: 24, letterSpacing: 4, color: C.green, opacity: 0.85, textShadow: glow(C.green, 0.3) }}>
          <span style={{ color: C.white, opacity: 0.7 }}>SIDE HUSTLE </span>AUTOPSY
        </Abs>
      )}
      {s !== "title" && !(s === "close" && t >= EV.end) && <Captions t={t} />}
    </>
  );
};

export const Trailer: React.FC = () => {
  const t = useCurrentFrame() / TR_FPS;
  const s = sceneAt(t);
  return (
    <AbsoluteFill style={{ background: "#020403" }}>
      <Audio src={staticFile("trailer-audio.wav")} />
      {s !== "math" && (
        <ThreeCanvas width={1920} height={1080} shadows gl={{ antialias: true }} camera={{ fov: 38, near: 0.1, far: 80 }}>
          <World t={t} />
        </ThreeCanvas>
      )}
      <Overlays t={t} />
      {/* film grain-ish scanlines */}
      <AbsoluteFill style={{ backgroundImage: "repeating-linear-gradient(0deg, rgba(0,0,0,0.18) 0px, rgba(0,0,0,0.18) 2px, transparent 2px, transparent 5px)", opacity: 0.35, pointerEvents: "none" }} />
    </AbsoluteFill>
  );
};
