// SIDE HUSTLE AUTOPSY — Long #001 "Full Autopsy: Dropshipping" (16:9, ~8 min).
// Sound + event times: sha-l001/song.js (out/events.json) and the measured piper voice.
// Picture: the stylized 3D morgue (kit3d) + 2D brand overlays + the Coroner. Money is drawn to one scale (U per dollar).
import React from "react";
import { AbsoluteFill, interpolate, spring, staticFile, useCurrentFrame, Easing } from "remotion";
import { Audio } from "@remotion/media";
import { ThreeCanvas } from "@remotion/three";
import * as THREE from "three";
import { BODY, C, glow, HEAD, MONO } from "./brand";
import { Coroner, Eyes, Pose } from "./Coroner";
import { Bag, CamRig, Glow, lerp3, NeonBox, Phone, project, Room, Tower, V3 } from "./kit3d";
import VO from "./l001-voice.json";
import EVJ from "./l001-events.json";

export const L1_FPS = 30;
const EV = EVJ as Record<string, number>;
const L = VO.lines;
export const L1_DURATION = Math.ceil(EV.endScreen + 14);
const SEC = L.map((l) => l.t - 0.5);
const secAt = (t: number) => { let s = 0; for (let i = 0; i < SEC.length; i++) if (t >= SEC[i]) s = i; return s; };
const clean = (w: string) => w.toLowerCase().replace(/[^a-z0-9]/g, "");
const wordT = (li: number, w: string, n = 0) => L[li].words.filter((x) => clean(x.w) === w)[n]?.t ?? L[li].t;

const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;
const pop = (t: number, t0: number, damping = 12, stiffness = 170) => (t < t0 ? 0 : spring({ frame: (t - t0) * L1_FPS, fps: L1_FPS, config: { damping, stiffness } }));
const decay = (t: number, t0: number, k = 6) => (t < t0 ? 0 : Math.exp(-(t - t0) * k));
const ease = (t: number, a: number, b: number) => interpolate(t, [a, b], [0, 1], { ...clamp, easing: Easing.inOut(Easing.cubic) });
const talk = (t: number) => VO.mouth.open[Math.min(VO.mouth.open.length - 1, Math.max(0, Math.round(t * L1_FPS)))] ?? 0;
const money = (v: number) => `$${v.toFixed(2)}`;

const U = 0.05; // world units per dollar
const TOP = 1.12; // table top

// ---------- camera: pairs of keys per section; the jump between pairs is a cut ----------
export type Key = { t: number; pos: V3; look: V3; fov?: number };
const K = (t: number, pos: V3, look: V3, fov = 38): Key => ({ t, pos, look, fov });
const S_ = (i: number) => SEC[i];
const KEYS: Key[] = [
  K(0, [0, 3.2, 10], [0, 1.6, 0]), K(S_(1) - 0.01, [0, 3.0, 8.4], [0, 1.6, 0]),
  K(S_(1), [0, 4.2, 6.5], [0, 1.2, 0]), K(S_(2) - 0.01, [1.2, 3.3, 5.2], [0, 1.3, 0]),
  K(S_(2), [0, 4.6, 6.9], [0, 1.1, 0]), K(S_(3) - 0.01, [0, 4.0, 6.1], [0, 1.1, 0]),
  K(S_(3), [0, 2.6, 3.6], [0, 2.9, -6]), K(S_(4) - 0.01, [0, 2.8, 2.2], [0, 3.0, -6]),
  K(S_(4), [2.8, 2.5, 6.2], [-0.2, 1.9, 0]), K(S_(9) - 0.01, [1.9, 2.3, 5.1], [-0.2, 1.8, 0]),
  K(S_(9), [3.2, 3.4, 7.8], [-0.4, 2.1, 0]), K(EV.crush - 0.01, [2.6, 3.1, 6.9], [-0.4, 2.0, 0]),
  K(EV.crush, [2.3, 2.5, 6.0], [-0.4, 2.1, 0]), K(S_(11) - 0.01, [2.0, 2.7, 6.2], [-0.4, 2.1, 0]),
  K(S_(11), [0.4, 4.6, 5.6], [0.3, 1.1, 0]), K(S_(12) - 0.01, [0.8, 4.1, 5.0], [0.3, 1.1, 0]),
  K(S_(12), [-2.6, 2.7, 6.2], [0, 1.8, 0]), K(S_(13) - 0.01, [-1.6, 2.5, 5.6], [0, 1.8, 0]),
  K(S_(13), [0, 3.8, 7.4], [0.3, 1.7, 0]), K(S_(14) - 0.01, [1.0, 3.4, 6.6], [0.3, 1.7, 0]),
  K(S_(14), [3.4, 3.1, 7.8], [0, 2.4, 0]), K(S_(16) - 0.01, [2.6, 2.9, 7.0], [0, 2.3, 0]),
  K(S_(16), [0, 4.4, 10.8], [0, 1.6, -0.6]), K(S_(17) - 0.01, [0, 3.8, 9.4], [0, 1.7, -0.3]),
  K(S_(17), [2.4, 2.9, 6.8], [0, 2.2, 0]), K(S_(18) - 0.01, [2.0, 2.7, 6.1], [0, 2.2, 0]),
  K(S_(18), [-5.5, 3.6, 7.4], [0, 1.5, 0]), K(S_(19) - 0.01, [5.5, 3.6, 7.4], [0, 1.5, 0]),
  K(S_(19), [0, 3.0, 7.6], [0, 1.6, 0]), K(S_(20) - 0.01, [0, 2.7, 6.5], [0, 1.6, 0]),
  K(S_(20), [-3.0, 3.3, 6.6], [0, 1.4, 0]), K(EV.endScreen, [0, 3.0, 5.8], [0, 1.4, 0]), K(99999, [0, 3.0, 5.8], [0, 1.4, 0]),
];
export const camAt = (t: number): Key => {
  let i = 0;
  while (i < KEYS.length - 2 && t >= KEYS[i + 1].t) i++;
  const a = KEYS[i], b = KEYS[i + 1];
  const k = b.t - a.t < 0.05 ? 0 : ease(t, a.t, b.t);
  const shake = 0.08 * decay(t, EV.crush, 4) + 0.04 * decay(t, EV.title, 6) + 0.03 * decay(t, EV.ads2, 6);
  const pos = lerp3(a.pos, b.pos, k);
  pos[0] += shake * Math.sin(t * 73); pos[1] += shake * Math.sin(t * 59 + 1);
  return { t, pos, look: lerp3(a.look, b.look, k), fov: a.fov ?? 38 };
};

// ---------- money stacks ----------
type Seg = { v: number; cut?: number; label?: string; to?: V3 };
// segs bottom -> top; a cut segment flies to `to` (scaled down) and stays there
const Stack: React.FC<{ t: number; x: number; segs: Seg[]; riseAt: number; hideAt?: number; dim?: number }> = ({ t, x, segs, riseAt, hideAt = 1e9, dim = 0 }) => {
  if (t < riseAt || t >= hideAt) return null;
  const rise = pop(t, riseAt, 14, 90);
  let y = 0;
  return (
    <group>
      {segs.map((s, i) => {
        const h = s.v * U;
        const base: V3 = [x, TOP + (y + h / 2) * rise, 0];
        y += h;
        let pos = base, sc = 1;
        if (s.cut !== undefined && s.to && t >= s.cut) {
          const k = ease(t, s.cut, s.cut + 0.75);
          pos = lerp3(base, [s.to[0], TOP + h * 0.5 * 0.55, s.to[2]], k);
          pos[1] += Math.sin(k * Math.PI) * 0.5;
          sc = 1 - 0.45 * k;
        }
        const cutDone = s.cut !== undefined && t >= s.cut;
        const glowI = cutDone ? 0.35 : 1.0 - dim;
        return (
          <mesh key={i} position={pos} scale={[sc, rise * sc, sc]} castShadow>
            <boxGeometry args={[0.8, Math.max(0.001, h - 0.012), 0.8]} />
            <meshStandardMaterial color={cutDone ? "#5DFF3A" : C.green} emissive={C.green} emissiveIntensity={glowI} toneMapped={false} />
          </mesh>
        );
      })}
    </group>
  );
};
const remaining = (t: number, total: number, segs: Seg[]) => segs.reduce((acc, s) => acc - (s.cut !== undefined && t >= s.cut + 0.3 ? s.v : 0), total);

// Ad cost drawn over the bar from the table up: if it is taller than the bar, the excess is the loss.
const AdBox: React.FC<{ t: number; x: number; cost: number; margin: number; appearAt: number; lowerUntil: number; slamAt: number; hideAt?: number; chains?: boolean }> = ({ t, x, cost, margin, appearAt, lowerUntil, slamAt, hideAt = 1e9, chains = true }) => {
  if (t < appearAt || t >= hideAt) return null;
  const h = cost * U;
  const hangBottom = TOP + margin * U + 0.35;
  const startBottom = 5.6;
  let bottom: number;
  if (t < slamAt) bottom = interpolate(ease(t, appearAt, lowerUntil), [0, 1], [startBottom, hangBottom]);
  else bottom = interpolate(pop(t, slamAt, 9, 260), [0, 1], [hangBottom, TOP + 0.004]);
  const slammed = t >= slamAt;
  const over = Math.max(0, cost - margin) * U;
  return (
    <group>
      <mesh position={[x, bottom + h / 2, 0]}>
        <boxGeometry args={[1.0, h, 1.0]} />
        <meshStandardMaterial color="#E8F2EA" transparent opacity={slammed ? 0.16 : 0.85} emissive="#E8F2EA" emissiveIntensity={0.15} depthWrite={!slammed} />
      </mesh>
      <lineSegments position={[x, bottom + h / 2, 0]} geometry={new THREE.EdgesGeometry(new THREE.BoxGeometry(1.0, h, 1.0))}>
        <lineBasicMaterial color={C.white} toneMapped={false} />
      </lineSegments>
      {slammed && over > 0.001 && (
        <mesh position={[x, TOP + margin * U + over / 2, 0]}>
          <boxGeometry args={[1.02, over, 1.02]} />
          <meshBasicMaterial color={C.green} wireframe transparent opacity={0.8} toneMapped={false} />
        </mesh>
      )}
      {chains && !slammed && [-0.35, 0.35].map((dx) => (
        <mesh key={dx} position={[x + dx, (bottom + h + 6.5) / 2, 0]}>
          <cylinderGeometry args={[0.025, 0.025, Math.max(0.01, 6.5 - bottom - h), 6]} />
          <meshStandardMaterial color="#5B6B60" metalness={0.9} roughness={0.3} />
        </mesh>
      ))}
    </group>
  );
};

// a shipping box with X eyes: the patient
const PackageBox: React.FC<{ t: number; t0: number; position?: V3; s?: number }> = ({ t, t0, position = [0, TOP, 0], s = 1 }) => {
  if (t < t0) return null;
  const d = pop(t, t0, 10, 140);
  return (
    <group position={[position[0], position[1] + (1 - d) * 3, position[2]]} scale={s}>
      <NeonBox size={[1.3, 0.85, 0.95]} position={[0, 0.425, 0]} color="#16231B" />
      <Glow size={[1.31, 0.05, 0.22]} position={[0, 0.85, 0]} intensity={1.2} />
      {[-0.28, 0.28].map((ex) => (
        <group key={ex} position={[ex, 0.52, 0.48]}>
          <Glow size={[0.2, 0.035, 0.01]} rotation={[0, 0, Math.PI / 4]} intensity={2.5} />
          <Glow size={[0.2, 0.035, 0.01]} rotation={[0, 0, -Math.PI / 4]} intensity={2.5} />
        </group>
      ))}
    </group>
  );
};

const WORLD_FIRST: Seg[] = [
  { v: 18.73 },
  { v: 1.8, cut: EV.refund, to: [1.85, 0, -0.25] },
  { v: 1.46, cut: EV.fee, to: [1.4, 0, -0.25] },
  { v: 6, cut: EV.shipping, to: [0.95, 0, -0.25] },
  { v: 12, cut: EV.product, to: [0.45, 0, -0.25] },
];
const WORLD_SECOND: Seg[] = [
  { v: 27.61 },
  { v: 3.2, cut: EV.refund2, to: [2.0, 0, -0.3] },
  { v: 2.18, cut: EV.fee2, to: [1.55, 0, -0.3] },
  { v: 8, cut: EV.shipping2, to: [1.1, 0, -0.3] },
  { v: 24, cut: EV.product2, to: [0.65, 0, -0.3] },
];
const B1X = -0.7, B2X = -0.2;

// schematic lever animation (no numbers shown): margin grows, ad cost shrinks
const leverState = (t: number) => {
  const a = ease(t, EV.lever1, EV.lever1 + 1), b = ease(t, EV.lever2, EV.lever2 + 1), c = ease(t, EV.lever3, EV.lever3 + 1), d = ease(t, EV.lever4, EV.lever4 + 1);
  return { margin: 18.73 + 7 * a + 5 * d, cost: 39 - 9 * b - 9 * c };
};
// second store: ad cost falls from 39 to the blended 19.50 at "nineteen fifty"
const cost2 = (t: number) => interpolate(ease(t, EV.avg - 0.2, EV.avg + 1.0), [0, 1], [39, 19.5]);

const DOOR_L: V3 = [-3.6, 0, -1.6], DOOR_R: V3 = [3.6, 0, -1.6];
const Door: React.FC<{ p: number; at: V3 }> = ({ p, at }) => (
  <group position={at} scale={Math.max(0.001, p)}>
    <NeonBox size={[0.12, 2.2, 0.12]} position={[-0.6, 1.1, 0]} />
    <NeonBox size={[0.12, 2.2, 0.12]} position={[0.6, 1.1, 0]} />
    <NeonBox size={[1.32, 0.12, 0.12]} position={[0, 2.2, 0]} />
    <Glow size={[1.08, 2.08, 0.02]} position={[0, 1.08, -0.05]} intensity={0.35} />
  </group>
);
const Walkers: React.FC<{ t: number; from: V3; t0: number }> = ({ t, from, t0 }) => {
  if (t < t0) return null;
  return (
    <>
      {[0, 1, 2, 3].map((k) => {
        const ph = ((t - t0) / 3.2 + k / 4) % 1;
        const p = lerp3(from, [from[0] * 0.25, 0, 1.4], ph);
        const fade = Math.min(1, ph * 6, (1 - ph) * 6);
        return (
          <mesh key={k} position={[p[0], 0.45 + Math.abs(Math.sin(ph * 30)) * 0.04, p[2]]} scale={Math.max(0.001, fade)}>
            <capsuleGeometry args={[0.16, 0.5, 6, 12]} />
            <meshStandardMaterial color="#CFE3D2" emissive={C.green} emissiveIntensity={0.25} />
          </mesh>
        );
      })}
    </>
  );
};

export const World: React.FC<{ t: number; cam: Key }> = ({ t, cam }) => {
  const s = secAt(t);
  const lamp = t < EV.title ? 0.18 : Math.min(1, interpolate(t, [EV.title, EV.title + 0.08, EV.title + 0.16, EV.title + 0.3], [0.18, 1, 0.3, 1], clamp));
  const rec: [number, V3][] = [[EV.r1, [0.1, 0, 0.62]], [EV.r2, [0.55, 0, 0.66]], [EV.r3, [1.0, 0, 0.6]], [EV.r4, [1.45, 0, 0.66]], [EV.r5, [1.9, 0, 0.62]]];
  const lv = leverState(t);
  return (
    <>
      <CamRig pos={cam.pos} look={cam.look} fov={cam.fov} />
      <fog attach="fog" args={["#020403", 10, 26]} />
      <Room t={t} lamp={lamp} />
      {/* the plan + the checklist: the patient on the table */}
      {(s === 1 || s === 18) && <PackageBox t={t} t0={s === 1 ? EV.box - 0.3 : SEC[18]} />}
      {/* how dropshipping works */}
      {s === 2 && (
        <>
          <Bag p={pop(t, SEC[2] + 0.6)} position={[0, TOP, 0]} />
          <Phone p={pop(t, EV.customer)} position={[-1.6, TOP, 0.1]} />
          <Tower p={pop(t, EV.supplier)} position={[1.6, TOP, 0]} t={t} />
          {t >= EV.ships && (() => {
            const k = ease(t, EV.ships, EV.ships + 1.8);
            const p = lerp3([1.6, TOP + 1.5, 0.2], [-1.6, TOP + 1.2, 0.2], k);
            p[1] += Math.sin(k * Math.PI) * 0.9;
            return <NeonBox size={[0.3, 0.22, 0.24]} position={p} rotation={[0, k * 4, 0]} color="#1C3022" />;
          })()}
        </>
      )}
      {/* the myth poster on the wall of drawers */}
      {s === 3 && (
        <group position={[0, 3.0, -5.62]}>
          <NeonBox size={[3.4, 2.1, 0.05]} color="#0D1510" emissive={0.2} edgeOpacity={t > EV.ownMath + 0.4 ? 0.25 : 1} />
        </group>
      )}
      {/* first store */}
      {s >= 4 && s <= 12 && <Stack t={t} x={B1X} segs={WORLD_FIRST} riseAt={EV.price} dim={t >= EV.crush ? 0.6 : 0} />}
      {s >= 9 && s <= 12 && <AdBox t={t} x={B1X} cost={39} margin={18.73} appearAt={EV.adsBlock} lowerUntil={EV.round} slamAt={EV.crush} />}
      {/* refunds: one order in ten comes back */}
      {s === 7 && t >= EV.tenBoxes && Array.from({ length: 10 }, (_, i) => {
        const p = pop(t, EV.tenBoxes + i * 0.06, 12, 200);
        const back = i === 6 ? ease(t, EV.comesBack, EV.comesBack + 0.8) : 0;
        return <NeonBox key={i} size={[0.24, 0.2, 0.24]} position={[-1.85 + i * 0.41, TOP + 0.1 + back * 0.6, 0.72 - back * 0.9]} rotation={[back * Math.PI, 0, 0]} scale={Math.max(0.001, p)} color={i === 6 ? "#2A4A30" : "#16231B"} />;
      })}
      {/* fixed costs: receipts flutter down */}
      {s === 11 && rec.map(([t0, p], i) => {
        if (t < t0 - 0.9) return null;
        const k = ease(t, t0 - 0.9, t0);
        return (
          <mesh key={i} position={[p[0] + Math.sin(k * 6 + i) * 0.15 * (1 - k), interpolate(k, [0, 1], [4.6, TOP + 0.02 + i * 0.004]), p[2]]} rotation={[-Math.PI / 2 + (1 - k) * Math.sin(k * 9 + i) * 0.8, 0, (1 - k) * 2 + (i - 2) * 0.12]}>
            <boxGeometry args={[0.3, 0.42, 0.006]} />
            <meshStandardMaterial color="#E8F2EA" emissive="#E8F2EA" emissiveIntensity={0.3} side={THREE.DoubleSide} />
          </mesh>
        );
      })}
      {/* who still wins: schematic margin vs ad cost, four lever cards */}
      {s === 13 && (
        <>
          <mesh position={[B1X, TOP + (lv.margin * U) / 2, 0]}>
            <boxGeometry args={[0.8, lv.margin * U, 0.8]} />
            <meshStandardMaterial color={C.green} emissive={C.green} emissiveIntensity={0.9} toneMapped={false} />
          </mesh>
          <AdBox t={t} x={B1X} cost={lv.cost} margin={lv.margin} appearAt={SEC[13]} lowerUntil={SEC[13] + 0.01} slamAt={SEC[13] + 0.02} chains={false} />
          {[EV.lever1, EV.lever2, EV.lever3, EV.lever4].map((t0, i) => {
            if (t < t0) return null;
            const k = ease(t, t0, t0 + 0.5);
            return <NeonBox key={i} size={[0.5, 0.03, 0.7]} position={[interpolate(k, [0, 1], [3.5, 0.35 + i * 0.58]), TOP + 0.02, 0.35]} rotation={[0, (1 - k) * 2, 0]} color="#16231B" emissive={0.2} />;
          })}
        </>
      )}
      {/* second autopsy */}
      {s >= 14 && s <= 17 && (
        <>
          <Stack t={t} x={B2X} segs={WORLD_SECOND} riseAt={EV.bundlePrice} />
          {t >= EV.bundle && (
            <group position={[-1.7, 0, 0.45]} scale={pop(t, EV.bundle)}>
              <NeonBox size={[0.42, 0.34, 0.38]} position={[-0.23, TOP + 0.17, 0]} color="#16231B" />
              <NeonBox size={[0.42, 0.34, 0.38]} position={[0.23, TOP + 0.17, 0]} color="#16231B" />
              <Glow size={[0.9, 0.04, 0.1]} position={[0, TOP + 0.34, 0]} intensity={1.4} />
            </group>
          )}
          {t >= EV.ghost && (
            <mesh position={[-1.25, TOP + (18.73 * U) / 2, -0.2]} scale={[1, pop(t, EV.ghost), 1]}>
              <boxGeometry args={[0.6, 18.73 * U, 0.6]} />
              <meshBasicMaterial color={C.green} wireframe transparent opacity={0.45} toneMapped={false} />
            </mesh>
          )}
          <AdBox t={t} x={B2X} cost={cost2(t)} margin={27.61} appearAt={EV.ads2 - 1.2} lowerUntil={EV.ads2 - 0.4} slamAt={EV.ads2} />
          {s >= 16 && (
            <>
              <Door p={pop(t, EV.doors)} at={DOOR_L} />
              <Door p={pop(t, EV.doors + 0.3)} at={DOOR_R} />
              <Walkers t={t} from={DOOR_L} t0={EV.doors + 0.5} />
              <Walkers t={t} from={DOOR_R} t0={EV.doors + 0.8} />
            </>
          )}
        </>
      )}
      {/* verdict: the patient again */}
      {s === 19 && <PackageBox t={t} t0={SEC[19]} />}
      {/* close: the next body */}
      {s === 20 && t >= EV.passive - 0.3 && (
        <group position={[(1 - pop(t, EV.passive - 0.3, 14, 110)) * -6, TOP, 0]}>
          <mesh position={[0, 0.28, 0]} rotation={[0, 0, Math.PI / 2]} scale={[1, 1, 1.25]} castShadow>
            <capsuleGeometry args={[0.38, 2.6, 8, 24]} />
            <meshStandardMaterial color="#D9E6DB" roughness={0.9} />
          </mesh>
        </group>
      )}
    </>
  );
};

// ---------- 2D overlays ----------
const Abs: React.FC<React.PropsWithChildren<{ style?: React.CSSProperties }>> = ({ children, style }) => <div style={{ position: "absolute", ...style }}>{children}</div>;

const Tag: React.FC<{ t: number; t0: number; x: number; y: number; text: React.ReactNode; size?: number; color?: string; mono?: boolean; until?: number; boxed?: boolean }> = ({ t, t0, x, y, text, size = 32, color = C.green, mono = true, until = 1e9, boxed = true }) => {
  if (t < t0 || t >= until) return null;
  const p = pop(t, t0, 12, 200);
  const out = until < 1e9 ? 1 - ease(t, until - 0.25, until) : 1;
  return (
    <Abs style={{ left: x, top: y, translate: "-50% -50%", scale: String(interpolate(p, [0, 1], [0.6, 1])), opacity: Math.min(1, p * 2) * out, fontFamily: mono ? MONO : HEAD, fontWeight: 800, fontSize: size, letterSpacing: mono ? 2 : 1, color, textShadow: glow(color, 0.4), whiteSpace: "nowrap", padding: boxed ? "6px 16px" : 0, border: boxed ? `3px solid ${color}` : "none", background: boxed ? "rgba(4,7,5,0.8)" : "none", borderRadius: 8 }}>
      {text}
    </Abs>
  );
};
// a tag pinned to a 3D point
const Pin: React.FC<{ t: number; cam: Key; p: V3; t0: number; text: React.ReactNode; dy?: number; size?: number; color?: string; until?: number }> = ({ t, cam, p, t0, text, dy = 0, size = 28, color, until }) => {
  const [x, y] = project(cam, p);
  return <Tag t={t} t0={t0} x={x} y={y + dy} text={text} size={size} color={color} until={until} />;
};
const Slam: React.FC<{ t: number; t0: number; text: React.ReactNode; size: number; top: number; color?: string; from?: number; until?: number }> = ({ t, t0, text, size, top, color = C.white, from = 2.2, until = 1e9 }) => {
  if (t < t0 || t >= until) return null;
  const p = pop(t, t0, 13, 200);
  return (
    <Abs style={{ top, left: 0, right: 0, textAlign: "center", fontFamily: HEAD, fontSize: size, lineHeight: 1.02, color, scale: String(interpolate(p, [0, 1], [from, 1])), opacity: Math.min(1, p * 3), textShadow: `0 8px 0 #000, ${glow(C.green, 0.7)}` }}>
      {text}
    </Abs>
  );
};
const Card: React.FC<React.PropsWithChildren<{ t: number; t0: number; x: number; y: number; w: number; until?: number; dashed?: boolean; rot?: number }>> = ({ t, t0, x, y, w, until = 1e9, dashed = false, rot = 0, children }) => {
  if (t < t0 || t >= until) return null;
  const p = pop(t, t0, 13, 160);
  const out = until < 1e9 ? 1 - ease(t, until - 0.3, until) : 1;
  return (
    <Abs style={{ left: x, top: y, width: w, translate: "-50% -50%", scale: String(interpolate(p, [0, 1], [0.7, 1])), rotate: `${rot}deg`, opacity: Math.min(1, p * 2) * out, background: "rgba(8,14,10,0.93)", border: `4px ${dashed ? "dashed" : "solid"} ${C.green}`, borderRadius: 22, padding: "26px 34px", boxSizing: "border-box", boxShadow: `0 26px 60px #000, ${glow(C.green, 0.25)}` }}>
      {children}
    </Abs>
  );
};
const Kicker: React.FC<React.PropsWithChildren> = ({ children }) => <div style={{ fontFamily: MONO, fontWeight: 800, fontSize: 22, letterSpacing: 3, color: C.grey }}>{children}</div>;
const Big: React.FC<React.PropsWithChildren<{ size?: number; color?: string }>> = ({ children, size = 44, color = C.white }) => <div style={{ fontFamily: BODY, fontWeight: 900, fontSize: size, color, lineHeight: 1.15, marginTop: 10 }}>{children}</div>;
const Src: React.FC<React.PropsWithChildren> = ({ children }) => <div style={{ fontFamily: MONO, fontWeight: 500, fontSize: 20, color: C.greenSoft, marginTop: 12 }}>{children}</div>;
const Stamp: React.FC<{ t: number; t0: number; x: number; y: number; text: string; size?: number; rot?: number; solid?: boolean }> = ({ t, t0, x, y, text, size = 70, rot = -8, solid = true }) => {
  if (t < t0) return null;
  const p = pop(t, t0, 10, 260);
  return (
    <Abs style={{ left: x, top: y, translate: "-50% -50%", rotate: `${rot}deg`, scale: String(interpolate(p, [0, 1], [2.2, 1])), opacity: Math.min(1, p * 3), fontFamily: HEAD, fontSize: size, color: solid ? C.bg : C.green, background: solid ? C.green : "rgba(4,7,5,0.85)", border: `6px solid ${C.green}`, padding: "4px 26px", borderRadius: 12, whiteSpace: "nowrap", boxShadow: glow(C.green, 0.6) }}>
      {text}
    </Abs>
  );
};

// ECG strip in the HUD: rate in beats per second, flat 0..1
const ECGStrip: React.FC<{ t: number; rate: number; flat: number; x: number; y: number; w?: number }> = ({ t, rate, flat, x, y, w = 360 }) => {
  const pts: string[] = [];
  for (let px = 0; px <= w; px += 3) {
    const ph = ((t * rate * 120 - px) % 120 + 120) % 120 / 120;
    const k = 1 - flat;
    let v = 0;
    if (ph > 0.40 && ph < 0.44) v = -8 * k; else if (ph > 0.44 && ph < 0.48) v = 32 * k; else if (ph > 0.48 && ph < 0.53) v = -22 * k;
    pts.push(`${px},${40 - v}`);
  }
  return (
    <svg width={w} height={80} style={{ position: "absolute", left: x, top: y }}>
      <polyline points={pts.join(" ")} fill="none" stroke={C.green} strokeWidth={3} style={{ filter: `drop-shadow(0 0 6px ${C.green})` }} />
    </svg>
  );
};

const SECTION_NAMES = ["", "THE PLAN", "THE PATIENT", "THE MYTH", "THE CUT · REVENUE", "THE CUT · PRODUCT + SHIPPING", "THE CUT · PAYMENT FEES", "THE CUT · REFUNDS", "WHAT'S LEFT", "THE ADS", "THE CRUSH", "FIXED COSTS", "CAUSE OF DEATH", "WHO STILL WINS", "SECOND AUTOPSY", "SECOND AUTOPSY", "SECOND AUTOPSY", "SECOND AUTOPSY", "YOUR $0 CHECK", "THE VERDICT", ""];

const Overlays: React.FC<{ t: number; cam: Key }> = ({ t, cam }) => {
  const s = secAt(t);
  const cor = (pose: Pose, x: number, y: number, t0: number, sc = 0.6, look = -0.5, eyes: Eyes = "normal", until = 1e9) => {
    if (t < t0 || t >= until) return null;
    const p = pop(t, t0, 12, 150);
    const out = until < 1e9 ? ease(t, until - 0.4, until) : 0;
    return <Abs style={{ left: x, top: y + (1 - p) * 420 + out * 500 }}><Coroner pose={pose} eyes={eyes} look={look} scale={sc} talk={talk(t)} /></Abs>;
  };
  const rem1 = remaining(t, 39.99, WORLD_FIRST);
  const rem2 = remaining(t, 64.99, WORLD_SECOND);
  const barTop1: V3 = [B1X, TOP + rem1 * U + 0.25, 0];
  const barTop2: V3 = [B2X, TOP + rem2 * U + 0.25, 0];
  const ecgShow = (s >= 8 && s <= 13) || s === 16;
  const ecgRate = s === 8 ? interpolate(t, [EV.left, EV.customers + 2], [1.2, 2.4], clamp) : s === 9 ? 2.6 : s === 16 && t >= EV.pulse ? 1.3 : s === 16 ? 0.6 : 1.1;
  const ecgFlat = s >= 10 && s <= 12 ? (t >= EV.crush ? 1 : 0) : s === 13 ? 1 - ease(t, EV.lever4, EV.lever4 + 1.5) : s === 16 ? (t >= EV.pulse ? 0 : 0.65) : 0;
  const examples = (s >= 4 && s <= 12) || (s >= 14 && s <= 17);

  return (
    <>
      {/* ---------- 0 HOOK ---------- */}
      {s === 0 && (
        <>
          <ECGStrip t={t} rate={1} flat={0} x={0} y={500} w={1920} />
          {(() => {
            if (t < EV.courseAd) return null;
            const inP = pop(t, EV.courseAd, 13, 140);
            const pull = ease(t, EV.title - 1.4, EV.title - 0.4);
            return (
              <Abs style={{ left: 960 + (1 - inP) * 900, top: 470 + pull * 900, translate: "-50% -50%", rotate: `${pull * 14 - 3}deg`, width: 820, padding: "34px 42px", boxSizing: "border-box", background: "linear-gradient(160deg,#1A1F1B,#0B0F0C)", border: "3px solid #586B5C", borderRadius: 20, boxShadow: "0 30px 80px #000" }}>
                <div style={{ fontFamily: MONO, fontWeight: 800, fontSize: 20, color: C.grey, letterSpacing: 3 }}>SPONSORED · ONLINE COURSE</div>
                <div style={{ fontFamily: HEAD, fontSize: 78, color: C.white, lineHeight: 1, marginTop: 16 }}>DROPSHIPPING MASTERCLASS</div>
                <div style={{ fontFamily: BODY, fontWeight: 800, fontSize: 34, color: "#B9C9BC", marginTop: 14 }}>"Make money while you sleep!"</div>
                <div style={{ display: "flex", gap: 14, marginTop: 22 }}>
                  {[0, 1, 2].map((i) => <div key={i} style={{ flex: 1, height: 74, borderRadius: 10, background: "#26302A", filter: "blur(1.5px)", display: "flex", alignItems: "center", justifyContent: "center", fontFamily: HEAD, fontSize: 30, color: "#8FA393" }}>SALES ▲</div>)}
                </div>
                <div style={{ marginTop: 22, display: "inline-block", background: "#C9D8CC", color: "#0B0F0C", fontFamily: HEAD, fontSize: 36, padding: "8px 30px", borderRadius: 10 }}>ENROLL NOW</div>
              </Abs>
            );
          })()}
          {cor("stop", 1440, 520, EV.title - 1.8, 0.75, -0.8, "squint", EV.title + 0.2)}
        </>
      )}
      {t >= EV.title && t < SEC[1] && (
        <>
          <AbsoluteFill style={{ background: C.white, opacity: 0.5 * decay(t, EV.title, 12) }} />
          <Slam t={t} t0={EV.title} text={<><div style={{ fontFamily: MONO, fontWeight: 800, fontSize: 44, letterSpacing: 14, color: C.white }}>FULL AUTOPSY</div><div style={{ color: C.green, textShadow: glow(C.green, 1.1) }}>DROPSHIPPING 2026</div></>} size={170} top={300} />
        </>
      )}

      {/* ---------- 1 THE PLAN ---------- */}
      {s === 1 && (
        <>
          <Pin t={t} cam={cam} p={[0.75, TOP + 0.95, 0.5]} t0={EV.box + 0.4} text="TOE TAG: ORDER #1001" size={26} />
          {["THE PATIENT", "THE CUT", "THE VERDICT"].map((n, i) => (
            <Card key={n} t={t} t0={EV.cards + i * 0.25} x={560 + i * 400} y={880} w={340} rot={(i - 1) * 4}>
              <Kicker>CHAPTER {i + 1}</Kicker>
              <Big size={40} color={C.green}>{n}</Big>
            </Card>
          ))}
          <Tag t={t} t0={EV.fiveMin} x={960} y={140} text="YOUR IDEA → 5 MINUTES" size={36} />
        </>
      )}

      {/* ---------- 2 THE PATIENT ---------- */}
      {s === 2 && (() => {
        const pc = project(cam, [-1.6, TOP + 1.3, 0.1]), ps = project(cam, [0, TOP + 1.3, 0]), pp = project(cam, [1.6, TOP + 1.7, 0]);
        const arrow = (a: [number, number], b: [number, number], t0: number, lift = 70, dashed = false) => {
          if (t < t0) return null;
          const k = ease(t, t0, t0 + 0.6);
          const mx = (a[0] + b[0]) / 2, my = Math.min(a[1], b[1]) - lift;
          const len = 900;
          return <path d={`M${a[0]},${a[1]} Q${mx},${my} ${b[0]},${b[1]}`} fill="none" stroke={C.green} strokeWidth={6} strokeDasharray={dashed ? "18 14" : `${len}`} strokeDashoffset={dashed ? -t * 60 : len * (1 - k)} markerEnd="url(#ah)" style={{ filter: `drop-shadow(0 0 8px ${C.green})` }} />;
        };
        return (
          <>
            <svg width={1920} height={1080} style={{ position: "absolute", inset: 0 }}>
              <defs><marker id="ah" markerWidth="10" markerHeight="10" refX="6" refY="5" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill={C.green} /></marker></defs>
              {arrow([pc[0] + 40, pc[1] - 40], [ps[0] - 40, ps[1] - 60], EV.customer + 0.7)}
              {arrow([ps[0] + 40, ps[1] - 60], [pp[0] - 40, pp[1] - 40], EV.supplier + 0.4)}
              {arrow([pp[0], pp[1] - 70], [pc[0], pc[1] - 70], EV.ships, 260, true)}
            </svg>
            <Pin t={t} cam={cam} p={[-1.6, TOP, 0.6]} dy={40} t0={EV.customer} text="CUSTOMER" />
            <Pin t={t} cam={cam} p={[0, TOP, 0.6]} dy={40} t0={SEC[2] + 0.6} text="YOUR STORE" />
            <Pin t={t} cam={cam} p={[1.6, TOP, 0.6]} dy={40} t0={EV.supplier} text="SUPPLIER" />
            <Tag t={t} t0={EV.ships + 0.4} x={960} y={150} text="SHIPS STRAIGHT TO THE CUSTOMER" size={30} until={EV.noInv} />
            <Stamp t={t} t0={EV.noInv} x={960} y={140} text="NO INVENTORY ✓" size={64} rot={-3} />
            <Stamp t={t} t0={EV.noCost} x={960} y={270} text="≠ NO COST PER SALE" size={56} rot={2} solid={false} />
          </>
        );
      })()}

      {/* ---------- 3 THE MYTH ---------- */}
      {s === 3 && (() => {
        const [px, py] = project(cam, [0, 3.0, -5.6]);
        const off = t > EV.ownMath + 0.4 ? 0.25 : 1;
        const ring = ["BLOG", "COURSE SITE", "BLOG", "TOOL VENDOR", "BLOG"];
        return (
          <>
            {t >= EV.study - 0.6 && <AbsoluteFill style={{ background: `radial-gradient(circle 330px at ${px}px ${py}px, rgba(220,255,210,0.16), rgba(0,0,0,0) 70%)`, opacity: ease(t, EV.study - 0.6, EV.study) }} />}
            <Abs style={{ left: px, top: py, translate: "-50% -50%", textAlign: "center", opacity: pop(t, EV.poster) * off }}>
              <div style={{ fontFamily: HEAD, fontSize: 240, lineHeight: 0.9, color: C.white, textShadow: glow(C.green, 0.6) }}>90%</div>
              <div style={{ fontFamily: MONO, fontWeight: 800, fontSize: 34, color: C.green, letterSpacing: 3 }}>OF DROPSHIPPERS FAIL</div>
            </Abs>
            <Stamp t={t} t0={EV.study + 0.3} x={px + 60} y={py + 250} text="SOURCE: NOT FOUND" size={54} rot={-6} />
            {t >= EV.blogs && t < EV.frames && (
              <>
                <svg width={1920} height={1080} style={{ position: "absolute", inset: 0, opacity: ease(t, EV.blogs, EV.blogs + 0.5) }}>
                  <circle cx={px} cy={py} r={430} fill="none" stroke={C.green} strokeWidth={4} strokeDasharray="26 18" strokeDashoffset={-t * 80} style={{ filter: `drop-shadow(0 0 6px ${C.green})` }} />
                </svg>
                {ring.map((n, i) => {
                  const a = (i / ring.length) * Math.PI * 2 + t * 0.35;
                  return <Tag key={i} t={t} t0={EV.blogs + i * 0.15} x={px + Math.cos(a) * 430} y={py + Math.sin(a) * 430} text={`${n} → "90%"`} size={22} />;
                })}
              </>
            )}
            {[["1 MONTH?", EV.frames], ["4 MONTHS?", wordT(3, "four")], ["1 YEAR?", wordT(3, "year")]].map(([txt, t0], i) => (
              <Tag key={i} t={t} t0={t0 as number} x={560 + i * 400} y={930} text={txt} size={40} until={EV.ownMath + 2} />
            ))}
            <Slam t={t} t0={EV.ownMath} text={<>WE'LL DO THE <span style={{ color: C.green }}>MATH</span></>} size={110} top={90} />
            {cor("magnify", 1420, 520, EV.study - 1.2, 0.68, -0.9)}
          </>
        );
      })()}

      {/* ---------- 4–8 THE CUT ---------- */}
      {s >= 4 && s <= 8 && (
        <>
          {t >= EV.price && <Pin t={t} cam={cam} p={barTop1} t0={EV.price + 0.3} text={s === 4 ? "$39.99 PRICE" : `${money(rem1)} LEFT`} size={34} />}
          {WORLD_FIRST.slice(1).map((sg, i) => sg.to && sg.cut !== undefined && (
            <Pin key={i} t={t} cam={cam} p={[sg.to[0], TOP + sg.v * U * 0.55 + 0.05, sg.to[2]]} dy={-34 - (i % 2) * 44} t0={sg.cut + 0.7} text={`−${money(sg.v)}`} size={22} />
          ))}
          <Tag t={t} t0={EV.shot} x={330} y={330} text="SCREENSHOT: SALE +$39.99 ✓" size={24} until={SEC[5]} />
          {/* fees */}
          <Card t={t} t0={EV.feeFormula} x={1380} y={270} w={780} until={SEC[7]}>
            <Kicker>PAYMENT FEE · SHOPIFY BASIC · US ONLINE CARD</Kicker>
            <Big size={46}>2.9% × $39.99 + $0.30 ≈ <span style={{ color: C.green }}>$1.46</span></Big>
            <Src>source: shopify.com/pricing</Src>
          </Card>
          {/* refunds */}
          <Card t={t} t0={EV.nrf} x={1380} y={270} w={820} until={EV.tenBoxes}>
            <Kicker>NATIONAL RETAIL FEDERATION · 2025</Kicker>
            <Big size={44}>≈19.3% of US online sales were returned</Big>
            <Src>all online retail, not only dropshipping · nrf.com</Src>
          </Card>
          <Tag t={t} t0={EV.tenBoxes} x={960} y={150} text="OUR ASSUMPTION: 1 ORDER IN 10 COMES BACK" size={30} until={SEC[8]} />
          <Card t={t} t0={EV.refund - 2.2} x={1460} y={330} w={560} until={SEC[8]}>
            <Kicker>REFUND COST PER ORDER</Kicker>
            <Big size={42}>$18 ÷ 10 = <span style={{ color: C.green }}>$1.80</span></Big>
            <Src>lost product + shipping, spread over 10 orders</Src>
          </Card>
          {/* what's left */}
          {s === 8 && <Slam t={t} t0={EV.left} text={<>$18.73 <span style={{ fontSize: 70, color: C.green }}>LEFT PER ORDER</span></>} size={150} top={90} />}
          {s === 8 && <Tag t={t} t0={EV.customers} x={960} y={300} text="NOT PAID YET: CUSTOMERS" size={34} />}
          {s === 8 && cor(t >= EV.customers ? "stop" : "point", 1560, 540, EV.left + 0.5, 0.62, -0.8, t >= EV.customers ? "shock" : "smug")}
        </>
      )}

      {/* ---------- 9 ADS / 10 CRUSH / 11 RENT / 12 CAUSE ---------- */}
      {s === 9 && (
        <>
          <Pin t={t} cam={cam} p={[B1X + 0.55, 3.6, 0.5]} t0={EV.adsBlock + 0.6} text={t >= EV.round ? "− $39 ADS" : "ADS"} size={36} />
          <Card t={t} t0={EV.triple} x={430} y={300} w={740}>
            <Kicker>MEDIAN META COST PER PURCHASE · ECOMMERCE</Kicker>
            {t >= EV.range ? <Big size={46}>$38.19 – $39.73 → <span style={{ color: C.green }}>≈ $39</span></Big> : <Big size={46}>Triple Whale benchmark</Big>}
            <Src>Triple Whale data via raintreeads.com, balistro.com</Src>
          </Card>
          <Tag t={t} t0={wordT(9, "median", 1)} x={430} y={470} text="MEDIAN · MANY ESTABLISHED BRANDS · YOURS MAY DIFFER" size={20} />
          <Pin t={t} cam={cam} p={barTop1} t0={SEC[9]} text="$18.73 LEFT" size={30} />
        </>
      )}
      {s === 10 && (
        <>
          <Slam t={t} t0={EV.crush + 0.1} until={EV.dashboard} text={<>−$20.27 <span style={{ fontSize: 70, color: C.green }}>PER ORDER</span></>} size={170} top={90} />
          {t >= EV.dashboard && <AbsoluteFill style={{ background: `rgba(2,4,3,${0.6 * ease(t, EV.dashboard, EV.dashboard + 0.4)})` }} />}
          <Card t={t} t0={EV.dashboard} x={560} y={500} w={680}>
            <Kicker>STORE DASHBOARD</Kicker>
            <Big size={40}>New sale</Big>
            <div style={{ fontFamily: HEAD, fontSize: 150, color: C.green, textShadow: glow(C.green, 0.8) }}>+$39.99</div>
          </Card>
          <Card t={t} t0={EV.bank} x={1360} y={500} w={680}>
            <Kicker>YOUR BANK · AFTER ADS</Kicker>
            <Big size={40}>Per order</Big>
            <div style={{ fontFamily: HEAD, fontSize: 150, color: C.white, textShadow: glow(C.green, 0.4) }}>−$20.27</div>
          </Card>
          <Tag t={t} t0={EV.dashboard} x={960} y={150} text="EXAMPLE NUMBERS · MEDIAN AD COST" size={24} />
        </>
      )}
      {s === 11 && (
        <Card t={t} t0={EV.r1 - 0.2} x={1440} y={330} w={620}>
          <Kicker>FIXED COSTS · EVEN WITH ZERO SALES</Kicker>
          {[["SHOPIFY BASIC · $39/mo", EV.r1], ["APPS", EV.r2], ["THEME", EV.r3], ["DOMAIN", EV.r4], ["TEST ORDERS", EV.r5]].map(([x, t0], i) => (
            <Big key={i} size={i === 0 ? 40 : 34} color={t >= (t0 as number) ? (i === 0 ? C.green : C.white) : "#26322A"}>{x}</Big>
          ))}
          <Src>$39/mo billed monthly · shopify.com/pricing</Src>
        </Card>
      )}
      {s === 12 && (
        <>
          <Card t={t} t0={EV.cause} x={1440} y={260} w={640} rot={-3}>
            <Kicker>TOE TAG · ORDER #1001</Kicker>
            <Big size={34} color={C.grey}>CAUSE OF DEATH:</Big>
            <div style={{ fontFamily: HEAD, fontSize: 84, color: C.green, lineHeight: 1, textShadow: glow(C.green, 0.6) }}>NO BREAK-EVEN NUMBER</div>
          </Card>
          <Card t={t} t0={EV.formula} x={560} y={300} w={900}>
            <Kicker>BREAK-EVEN COST PER CUSTOMER</Kicker>
            <Big size={36}>PRICE − PRODUCT − SHIPPING − FEES − REFUNDS</Big>
            <Big size={40} color={C.green}>= THE MOST YOU CAN PAY FOR ONE CUSTOMER</Big>
          </Card>
          <Slam t={t} t0={EV.max} text={<>$18.73 <span style={{ fontSize: 60, color: C.green }}>= MAX PER CUSTOMER</span></>} size={120} top={840} until={EV.deeper - 0.3} />
          {t >= EV.deeper - 0.3 && (
            <Abs style={{ left: 1440, top: 560, translate: "-50% 0", fontFamily: MONO, fontWeight: 800, fontSize: 38, color: C.white, lineHeight: 1.5 }}>
              {[1, 2, 3, 4].map((n) => t >= EV.deeper - 0.3 + n * 0.45 && <div key={n}>{n} ORDER{n > 1 ? "S" : " "} → <span style={{ color: C.green }}>−{money(20.27 * n)}</span></div>)}
            </Abs>
          )}
        </>
      )}

      {/* ---------- 13 WHO STILL WINS ---------- */}
      {s === 13 && (
        <>
          <Card t={t} t0={EV.lever1 - 0.2} x={1440} y={420} w={620}>
            <Kicker>HOW SURVIVORS FIX THE NUMBER</Kicker>
            {[["1  ↑ ORDER VALUE", EV.lever1], ["2  ↻ REPEAT BUYERS", EV.lever2], ["3  ↓ CHEAPER TRAFFIC", EV.lever3], ["4  ↑ MARGIN", EV.lever4]].map(([x, t0], i) => (
              <Big key={i} size={38} color={t >= (t0 as number) ? C.green : "#26322A"}>{x}</Big>
            ))}
          </Card>
          <Pin t={t} cam={cam} p={[B1X - 0.75, TOP + leverState(t).margin * U - 0.15, 0]} t0={SEC[13] + 0.5} text="BREAK-EVEN" size={22} />
          <Pin t={t} cam={cam} p={[B1X + 0.75, TOP + leverState(t).cost * U - 0.15, 0]} t0={SEC[13] + 0.5} text="AD COST" size={22} color={C.white} />
          <Tag t={t} t0={SEC[13] + 0.5} x={240} y={1000} text="SCHEMATIC" size={20} />
          <Slam t={t} t0={wordT(13, "no")} until={EV.lever1 - 0.3} text={<>DEAD? <span style={{ color: C.green }}>NO.</span></>} size={140} top={110} />
        </>
      )}

      {/* ---------- 14–17 SECOND AUTOPSY ---------- */}
      {s >= 14 && s <= 17 && (
        <>
          <Tag t={t} t0={SEC[14] + 0.3} x={960} y={1010} text="SECOND AUTOPSY · SAME STORE, FIXED" size={26} until={SEC[16]} />
          {s <= 16 && <Pin t={t} cam={cam} p={[-1.7, TOP + 0.4, 0.45]} dy={-30} t0={EV.bundle + 0.3} text="BUNDLE: 2 FOR $64.99" size={24} />}
          {t >= EV.bundlePrice && t < EV.ads2 && <Pin t={t} cam={cam} p={barTop2} t0={EV.bundlePrice + 0.3} text={t < EV.product2 + 0.3 ? "$64.99 PRICE" : t >= EV.left2 ? "$27.61 BREAK-EVEN" : `${money(rem2)} LEFT`} size={30} />}
          {WORLD_SECOND.slice(1).map((sg, i) => sg.to && sg.cut !== undefined && s <= 15 && (
            <Pin key={i} t={t} cam={cam} p={[sg.to[0], TOP + sg.v * U * 0.55 + 0.05, sg.to[2]]} dy={-34 - (i % 2) * 44} t0={sg.cut + 0.7} text={`−${money(sg.v)}`} size={22} />
          ))}
          <Tag t={t} t0={EV.shipping2 + 0.4} x={1450} y={250} text="SHIPS TOGETHER: $8, NOT $12" size={24} until={SEC[15]} />
          <Card t={t} t0={EV.fee2 - 1.2} x={1400} y={270} w={640} until={EV.left2 - 0.2}>
            <Kicker>FEES + REFUNDS</Kicker>
            <Big size={32}>2.9% × $64.99 + $0.30 ≈ $2.18</Big>
            <Big size={32}>$32 ÷ 10 = $3.20</Big>
          </Card>
          {s === 15 && <Pin t={t} cam={cam} p={[-1.25, TOP + 18.73 * U + 0.25, -0.2]} t0={EV.ghost + 0.3} text="OLD: $18.73" size={22} color={C.greenSoft} />}
          {s === 16 && (
            <>
              <Slam t={t} t0={EV.ads2 + 0.1} until={EV.doors} text={<>−$11.39 <span style={{ fontSize: 56, color: C.green }}>STILL DEAD</span></>} size={130} top={90} />
              <Pin t={t} cam={cam} p={[DOOR_L[0], 2.5, DOOR_L[2]]} t0={EV.doors + 0.3} dy={-40} text="OWN SHORT VIDEOS · $0 ADS" size={22} />
              <Pin t={t} cam={cam} p={[DOOR_R[0], 2.5, DOOR_R[2]]} t0={EV.doors + 0.5} dy={-40} text="PAID ADS · $39" size={22} color={C.white} />
              <Tag t={t} t0={EV.avg} x={960} y={150} text="AVERAGE AD COST: ($0 + $39) ÷ 2 ≈ $19.50" size={30} until={EV.plus} />
              <Slam t={t} t0={EV.plus} text={<>+$8.11 <span style={{ fontSize: 60, color: C.green }}>PER ORDER</span></>} size={150} top={80} />
            </>
          )}
          {s === 17 && (
            <>
              <Card t={t} t0={SEC[17] + 0.3} x={560} y={330} w={720}>
                <Kicker>WHAT CHANGED</Kicker>
                {["BUNDLE OF TWO ✓", "COMBINED SHIPPING ✓", "HALF THE CUSTOMERS FROM OWN CONTENT ✓"].map((x, i) => <Big key={i} size={34} color={C.green}>{x}</Big>)}
              </Card>
              <Stamp t={t} t0={EV.trick} x={560} y={600} text="NO SINGLE TRICK" size={64} rot={-4} />
              {cor("point", 1450, 520, SEC[17] + 0.6, 0.62, -0.7, "smug")}
            </>
          )}
          {s === 16 && t >= EV.pulse && cor("idle", 1500, 560, EV.pulse, 0.6, -0.5, "smug")}
        </>
      )}

      {/* ---------- 18 YOUR $0 CHECK ---------- */}
      {s === 18 && (
        <>
          <AbsoluteFill style={{ background: "linear-gradient(90deg, rgba(2,4,3,0.92) 0%, rgba(2,4,3,0.75) 52%, rgba(2,4,3,0) 75%)" }} />
          <Abs style={{ left: 110, top: 120, fontFamily: HEAD, fontSize: 76, color: C.white }}>RUN THE AUTOPSY <span style={{ color: C.green }}>BEFORE</span> YOU LAUNCH</Abs>
          {[
            ["GET A REAL SUPPLIER QUOTE", "product + shipping to your customers' country", EV.step1],
            ["LOOK UP YOUR PAYMENT FEES", "published for your plan and country", EV.step2],
            ["PICK A REFUND RATE", "unknown category? start at 1 in 10 (optimistic)", EV.step3],
            ["PRICE − ALL OF THAT = BREAK-EVEN", "the most you can pay per customer", EV.step4],
            ["ESTIMATE COST PER CUSTOMER", "category benchmarks, or a small test you can afford", EV.step5],
            ["THE RULE", "", EV.step6],
          ].map(([h, sub, t0], i) => {
            if (t < (t0 as number)) return null;
            const p = pop(t, t0 as number, 13, 180);
            return (
              <Abs key={i} style={{ left: 110 + (1 - p) * -80, top: 250 + i * 108, opacity: p, display: "flex", gap: 26, alignItems: "center" }}>
                <div style={{ width: 70, height: 70, borderRadius: 14, border: `4px solid ${C.green}`, color: C.green, fontFamily: HEAD, fontSize: 46, display: "flex", alignItems: "center", justifyContent: "center", textShadow: glow(C.green, 0.5) }}>{i + 1}</div>
                <div>
                  <div style={{ fontFamily: BODY, fontWeight: 900, fontSize: 38, color: C.white }}>{h}</div>
                  {sub && <div style={{ fontFamily: MONO, fontWeight: 500, fontSize: 22, color: C.greenSoft }}>{sub}</div>}
                </div>
              </Abs>
            );
          })}
          <Stamp t={t} t0={EV.rule} x={1300} y={900} text="CUSTOMER COST > BREAK-EVEN = DON'T LAUNCH" size={50} rot={-3} />
          <Tag t={t} t0={SEC[18] + 0.5} x={1700} y={1000} text="COST: $0" size={24} />
        </>
      )}

      {/* ---------- 19 THE VERDICT ---------- */}
      {s === 19 && (
        <>
          <Slam t={t} t0={wordT(19, "dropshipping")} text={<>DROPSHIPPING ISN'T DEAD.<br /><span style={{ color: C.green }}>{t >= EV.guessing ? "GUESSING IS." : " "}</span></>} size={104} top={70} until={EV.vPrice - 0.2} />
          <Card t={t} t0={EV.vPrice - 0.3} x={960} y={560} w={1000}>
            <Kicker>THE AUTOPSY IN ONE CARD</Kicker>
            {[["TAKE YOUR PRICE", EV.vPrice], ["SUBTRACT EVERY COST", EV.vSub], ["LOOK AT WHAT'S LEFT", EV.vLeft], ["= YOUR BREAK-EVEN", EV.vBreak], ["CUSTOMER COSTS MORE? FIX THE NUMBER FIRST", EV.vFix]].map(([x, t0], i) => (
              <div key={i} style={{ fontFamily: BODY, fontWeight: 900, fontSize: 40, color: t >= (t0 as number) ? C.white : "#3A4A3E", marginTop: 12, display: "flex", gap: 20, alignItems: "center" }}>
                <span style={{ width: 44, height: 44, border: `4px solid ${C.green}`, borderRadius: 8, display: "inline-flex", alignItems: "center", justifyContent: "center", color: C.green, fontSize: 34 }}>{t >= (t0 as number) ? "✓" : ""}</span>{x}
              </div>
            ))}
          </Card>
        </>
      )}

      {/* ---------- 20 CLOSE + END SCREEN ---------- */}
      {s === 20 && (
        <>
          <Pin t={t} cam={cam} p={[1.9, TOP + 0.3, 0.45]} t0={EV.passive + 0.3} dy={-30} text="NEXT: PASSIVE INCOME" size={30} until={EV.endScreen} />
          {cor("point", 1440, 520, SEC[20], 0.66, -0.7, "smug", EV.endScreen)}
          {t >= EV.subscribe && t < EV.endScreen && <Tag t={t} t0={EV.subscribe} x={960} y={160} text="SUBSCRIBE" size={60} mono={false} />}
          {t >= EV.endScreen && (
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
      {SECTION_NAMES[s] && !(s === 20 && t >= EV.endScreen) && (
        <Abs style={{ top: 40, left: 52, fontFamily: MONO, fontWeight: 800, fontSize: 22, letterSpacing: 4, color: C.green, opacity: 0.9, textShadow: glow(C.green, 0.3) }}>
          <span style={{ color: C.white, opacity: 0.6 }}>AUTOPSY · </span>{SECTION_NAMES[s]}
        </Abs>
      )}
      {examples && <Abs style={{ top: 76, left: 52, fontFamily: MONO, fontWeight: 800, fontSize: 18, letterSpacing: 3, color: C.bg, background: C.green, padding: "3px 10px", borderRadius: 4 }}>EXAMPLE NUMBERS</Abs>}
      {s >= 4 && s <= 8 && t >= EV.price && (
        <Abs style={{ top: 36, right: 52, textAlign: "right" }}>
          <div style={{ fontFamily: MONO, fontWeight: 800, fontSize: 18, letterSpacing: 3, color: C.grey }}>LEFT FROM ONE ORDER</div>
          <div style={{ fontFamily: HEAD, fontSize: 64, color: C.green, textShadow: glow(C.green, 0.6), scale: String(1 + 0.12 * decay(t, Math.max(...WORLD_FIRST.map((x) => (x.cut !== undefined && t >= x.cut + 0.3 ? x.cut + 0.3 : 0))), 8)) }}>{money(rem1)}</div>
        </Abs>
      )}
      {ecgShow && <ECGStrip t={t} rate={ecgRate} flat={ecgFlat} x={1520} y={980} w={340} />}
      {!(s === 20 && t >= EV.endScreen) && s !== 0 && (
        <Abs style={{ bottom: 34, left: 52, fontFamily: MONO, fontWeight: 800, fontSize: 18, letterSpacing: 4, color: C.green, opacity: 0.55 }}>SIDE HUSTLE AUTOPSY</Abs>
      )}
      {/* cut flash on section changes */}
      {SEC.slice(1).map((t0, i) => <AbsoluteFill key={i} style={{ background: C.green, opacity: 0.12 * decay(t, t0, 16), pointerEvents: "none" }} />)}
    </>
  );
};

export const L001: React.FC = () => {
  const t = useCurrentFrame() / L1_FPS;
  const cam = camAt(t);
  return (
    <AbsoluteFill style={{ background: "#020403" }}>
      <Audio src={staticFile("l001-audio.wav")} />
      <ThreeCanvas width={1920} height={1080} shadows gl={{ antialias: true }} camera={{ fov: 38, near: 0.1, far: 80 }}>
        <World t={t} cam={cam} />
      </ThreeCanvas>
      <Overlays t={t} cam={cam} />
      <AbsoluteFill style={{ backgroundImage: "repeating-linear-gradient(0deg, rgba(0,0,0,0.16) 0px, rgba(0,0,0,0.16) 2px, transparent 2px, transparent 5px)", opacity: 0.3, pointerEvents: "none" }} />
    </AbsoluteFill>
  );
};
