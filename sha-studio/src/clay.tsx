// Clay kit (style C, chosen Dec 2026): soft matte rounded objects, daylight, black+green brand + ONE loss colour.
// Used by L002 and later videos. All sizes in world units (a person is ~1 unit tall).
import React, { useMemo } from "react";
import * as THREE from "three";
import { RoundedBoxGeometry } from "three/examples/jsm/geometries/RoundedBoxGeometry.js";
import { V3 } from "./kit3d";

export const CL = {
  bg: "radial-gradient(ellipse at 50% 35%, #2E4A36 0%, #18281C 60%, #0C140E 100%)",
  ground: "#4F8F57", island: "#2A4A30", road: "#38463B", walk: "#C9D8C2",
  wall: "#EEF4E6", wall2: "#7FBF7A", roof: "#2E7D3A", dark: "#1A231D",
  green: "#5BE84A", neon: "#39FF14", mint: "#B8F5A8", loss: "#FF5A5F", grey: "#9AA59C", white: "#F4FAF2",
  skin: "#F6D2B8", tree: "#46B04F", trunk: "#7A5A3E", tyre: "#141A16", glass: "#BFEFFF", parcel: "#C89B5F",
  shirts: ["#39FF14", "#FFFFFF", "#2E7D32", "#B8F5A8", "#FFD9DA", "#7FBF7A"],
};

const geoCache = new Map<string, THREE.BufferGeometry>();
const rbox = (w: number, h: number, d: number, r: number) => {
  const rad = Math.max(0.001, Math.min(r, Math.min(w, h, d) / 2 - 0.001));
  const k = `${w.toFixed(3)}|${h.toFixed(3)}|${d.toFixed(3)}|${rad.toFixed(3)}`;
  let g = geoCache.get(k);
  if (!g) { g = new RoundedBoxGeometry(w, h, d, 3, rad); geoCache.set(k, g); }
  return g;
};

export const Mat: React.FC<{ color: string; glow?: number; opacity?: number; rough?: number }> = ({ color, glow = 0, opacity = 1, rough = 0.95 }) => (
  <meshStandardMaterial color={color} roughness={rough} metalness={0} emissive={color} emissiveIntensity={glow} transparent={opacity < 1} opacity={opacity} />
);

export const Blk: React.FC<{ size: V3; pos?: V3; color: string; glow?: number; rot?: V3; r?: number; cast?: boolean; opacity?: number; scale?: number | V3 }> = ({ size, pos = [0, 0, 0], color, glow = 0, rot = [0, 0, 0], r = 0.14, cast = true, opacity = 1, scale = 1 }) => (
  <mesh geometry={rbox(size[0], size[1], size[2], r)} position={pos} rotation={rot} castShadow={cast} receiveShadow scale={scale}>
    <Mat color={color} glow={glow} opacity={opacity} />
  </mesh>
);

export const Cyl: React.FC<{ r: number; h: number; pos?: V3; color: string; glow?: number; rot?: V3; seg?: number; rTop?: number; t0?: number; tl?: number; opacity?: number }> = ({ r, h, pos = [0, 0, 0], color, glow = 0, rot = [0, 0, 0], seg = 32, rTop, t0 = 0, tl = Math.PI * 2, opacity = 1 }) => (
  <mesh position={pos} rotation={rot} castShadow receiveShadow>
    <cylinderGeometry args={[rTop ?? r, r, h, seg, 1, false, t0, tl]} />
    <Mat color={color} glow={glow} opacity={opacity} />
  </mesh>
);

export const Ball: React.FC<{ r: number; pos?: V3; color: string; glow?: number; scale?: number | V3 }> = ({ r, pos = [0, 0, 0], color, glow = 0, scale = 1 }) => (
  <mesh position={pos} castShadow scale={scale}>
    <sphereGeometry args={[r, 24, 18]} />
    <Mat color={color} glow={glow} />
  </mesh>
);

// a floating island (the ground every set stands on)
export const Island: React.FC<{ w: number; d: number; pos?: V3 }> = ({ w, d, pos = [0, 0, 0] }) => (
  <group position={pos}>
    <Blk size={[w, 0.7, d]} pos={[0, -0.36, 0]} color={CL.island} r={0.3} />
    <Blk size={[w - 0.4, 0.04, d - 0.4]} pos={[0, 0, 0]} color={CL.ground} r={0.02} cast={false} />
  </group>
);

// tiny person; `walk` swings the legs, `phone` adds a glowing phone
export const Person: React.FC<{ pos: V3; shirt: string; rotY?: number; phone?: boolean; scale?: number; walk?: number; arms?: number }> = ({ pos, shirt, rotY = 0, phone, scale = 1, walk = 0, arms = 0 }) => {
  const sw = Math.sin(walk) * 0.35;
  return (
    <group position={pos} rotation={[0, rotY, 0]} scale={scale}>
      <group position={[-0.06, 0.32, 0]} rotation={[sw, 0, 0]}><Blk size={[0.09, 0.32, 0.09]} pos={[0, -0.16, 0]} color="#20302A" r={0.04} /></group>
      <group position={[0.06, 0.32, 0]} rotation={[-sw, 0, 0]}><Blk size={[0.09, 0.32, 0.09]} pos={[0, -0.16, 0]} color="#20302A" r={0.04} /></group>
      <mesh position={[0, 0.48, 0]} castShadow>
        <capsuleGeometry args={[0.13, 0.2, 6, 14]} />
        <Mat color={shirt} />
      </mesh>
      {arms !== 0 && (
        <>
          <group position={[-0.17, 0.6, 0]} rotation={[0, 0, arms]}><Blk size={[0.07, 0.26, 0.07]} pos={[0, 0.12, 0]} color={shirt} r={0.03} /></group>
          <group position={[0.17, 0.6, 0]} rotation={[0, 0, -arms]}><Blk size={[0.07, 0.26, 0.07]} pos={[0, 0.12, 0]} color={shirt} r={0.03} /></group>
        </>
      )}
      <Ball r={0.12} pos={[0, 0.78, 0]} color={CL.skin} />
      {phone && <Blk size={[0.12, 0.2, 0.025]} pos={[0.08, 0.62, 0.2]} rot={[-0.5, 0, 0]} color={CL.neon} glow={0.9} r={0.01} />}
    </group>
  );
};

export const Tree: React.FC<{ pos: V3; k?: number }> = ({ pos, k = 1 }) => (
  <group position={pos} scale={k}>
    <Cyl r={0.06} h={0.35} pos={[0, 0.17, 0]} color={CL.trunk} />
    <Ball r={0.34} pos={[0, 0.62, 0]} color={CL.tree} />
  </group>
);

export const Lamp: React.FC<{ pos: V3 }> = ({ pos }) => (
  <group position={pos}>
    <Cyl r={0.035} h={1.3} pos={[0, 0.65, 0]} color={CL.wall} />
    <Ball r={0.1} pos={[0, 1.36, 0]} color="#FFFFFF" glow={0.3} />
  </group>
);

// a coin facing +z; `edge` darker rim
export const Coin: React.FC<{ pos: V3; color?: string; s?: number; tilt?: number; spin?: number }> = ({ pos, color = CL.green, s = 1, tilt = 0, spin = 0 }) => (
  <group position={pos} rotation={[Math.PI / 2 + tilt, spin, 0]} scale={s}>
    <mesh castShadow>
      <cylinderGeometry args={[0.17, 0.17, 0.06, 28]} />
      <Mat color={color} glow={0.15} rough={0.6} />
    </mesh>
    <mesh position={[0, 0.035, 0]}>
      <cylinderGeometry args={[0.1, 0.1, 0.01, 24]} />
      <meshStandardMaterial color="#FFFFFF" transparent opacity={0.45} />
    </mesh>
  </group>
);

// a vertical stack of flat coins, height h (world units)
export const CoinStack: React.FC<{ pos: V3; h: number; color?: string; r?: number }> = ({ pos, h, color = CL.green, r = 0.26 }) => {
  const n = Math.max(0, Math.round(h / 0.07));
  return (
    <group position={pos}>
      {Array.from({ length: n }).map((_, i) => (
        <mesh key={i} position={[Math.sin(i * 1.7) * 0.015, 0.035 + i * 0.07, Math.cos(i * 2.3) * 0.015]} castShadow>
          <cylinderGeometry args={[r, r, 0.06, 28]} />
          <Mat color={i % 2 ? color : color} glow={0.08} rough={0.6} />
        </mesh>
      ))}
    </group>
  );
};

// small car facing +x; `dead` gives X eyes on the windscreen, `driver` seats a person
export const Car: React.FC<{ pos: V3; rotY?: number; color?: string; s?: number; dead?: boolean; driver?: boolean; robo?: boolean; wheelSpin?: number }> = ({ pos, rotY = 0, color = CL.white, s = 1, dead, driver = true, robo, wheelSpin = 0 }) => (
  <group position={pos} rotation={[0, rotY, 0]} scale={s}>
    <Blk size={[1.3, 0.36, 0.66]} pos={[0, 0.3, 0]} color={color} r={0.15} />
    <Blk size={[0.72, 0.32, 0.6]} pos={[-0.08, 0.6, 0]} color={CL.glass} r={0.13} />
    {driver && <Ball r={0.11} pos={[0.02, 0.66, 0.12]} color={CL.skin} />}
    {robo && <Cyl r={0.12} h={0.14} pos={[-0.08, 0.82, 0]} color={CL.dark} glow={0} />}
    {dead && (
      <group position={[0.29, 0.62, 0]} rotation={[0, Math.PI / 2, 0]}>
        {[-0.14, 0.14].map((x) => (
          <group key={x} position={[x, 0, 0.02]}>
            <Blk size={[0.16, 0.035, 0.02]} rot={[0, 0, 0.785]} color={CL.dark} r={0.01} />
            <Blk size={[0.16, 0.035, 0.02]} rot={[0, 0, -0.785]} color={CL.dark} r={0.01} />
          </group>
        ))}
      </group>
    )}
    <Blk size={[0.05, 0.08, 0.5]} pos={[0.66, 0.3, 0]} color="#FFF6C8" glow={0.4} r={0.02} />
    {[[-0.4, 0.14, 0.33], [-0.4, 0.14, -0.33], [0.4, 0.14, 0.33], [0.4, 0.14, -0.33]].map((p, i) => (
      <Cyl key={i} r={0.15} h={0.1} pos={p as V3} rot={[Math.PI / 2, wheelSpin, 0]} color={CL.tyre} />
    ))}
  </group>
);

// a standing clay phone; the screen is a coloured panel (numbers go on top as 2D pins)
export const Phone3D: React.FC<{ pos: V3; s?: number; screen?: string; glow?: number; rotY?: number }> = ({ pos, s = 1, screen = CL.neon, glow = 0.5, rotY = 0 }) => (
  <group position={pos} scale={s} rotation={[0, rotY, 0]}>
    <Blk size={[0.9, 1.7, 0.14]} pos={[0, 0.85, 0]} color={CL.dark} r={0.12} />
    <Blk size={[0.76, 1.42, 0.02]} pos={[0, 0.88, 0.07]} color={screen} glow={glow} r={0.06} cast={false} />
    <Blk size={[0.5, 0.18, 0.03]} pos={[0, 0.32, 0.085]} color={CL.white} glow={0.2} r={0.06} cast={false} />
  </group>
);

// the ride app, as a building: a giant rounded phone-tower with a pin glyph (generic, no real logo)
export const AppTower: React.FC<{ pos: V3; s?: number; pulse?: number }> = ({ pos, s = 1, pulse = 0 }) => (
  <group position={pos} scale={s}>
    <Blk size={[1.4, 2.6, 0.9]} pos={[0, 1.3, 0]} color={CL.dark} r={0.28} />
    <Blk size={[1.15, 2.2, 0.04]} pos={[0, 1.35, 0.46]} color={CL.neon} glow={0.35 + pulse} r={0.18} cast={false} />
    <Ball r={0.26} pos={[0, 1.7, 0.52]} color={CL.white} glow={0.3} />
    <mesh position={[0, 1.38, 0.5]} rotation={[0, 0, Math.PI]}>
      <coneGeometry args={[0.2, 0.42, 24]} />
      <Mat color={CL.white} glow={0.3} />
    </mesh>
  </group>
);

export const House: React.FC<{ pos: V3; rotY?: number; s?: number }> = ({ pos, rotY = 0, s = 1 }) => (
  <group position={pos} rotation={[0, rotY, 0]} scale={s}>
    <Blk size={[1.7, 1.2, 1.4]} pos={[0, 0.6, 0]} color={CL.wall} />
    <mesh position={[0, 1.55, 0]} rotation={[0, Math.PI / 4, 0]} castShadow>
      <coneGeometry args={[1.35, 0.75, 4]} />
      <Mat color={CL.roof} />
    </mesh>
    <Blk size={[0.36, 0.62, 0.04]} pos={[0.35, 0.31, 0.71]} color={CL.wall2} />
    <Blk size={[0.38, 0.3, 0.04]} pos={[-0.4, 0.75, 0.71]} color={CL.mint} glow={0.3} r={0.03} />
  </group>
);

// pie made of wedges; parts are fractions (sum 1), colours per part; `pull` lifts/pushes a wedge out
export const Pie: React.FC<{ pos: V3; r?: number; h?: number; parts: number[]; colors: string[]; pull?: number[]; rot?: V3 }> = ({ pos, r = 1, h = 0.3, parts, colors, pull = [], rot = [Math.PI / 2, 0, 0] }) => {
  let a = 0;
  return (
    <group position={pos} rotation={rot}>
      {parts.map((p, i) => {
        const len = Math.max(0.0001, p * Math.PI * 2);
        const mid = a + len / 2;
        const off = pull[i] ?? 0;
        const el = (
          <group key={i} position={[Math.sin(mid) * off, 0, Math.cos(mid) * off]}>
            <Cyl r={r} h={h} color={colors[i]} t0={a} tl={len} seg={48} />
          </group>
        );
        a += len;
        return el;
      })}
    </group>
  );
};

// directional light + shadow box centred on a set (each set carries its own sun)
export const Sun: React.FC<{ at: V3; span?: number }> = ({ at, span = 10 }) => {
  const target = useMemo(() => new THREE.Object3D(), []);
  return (
    <>
      <primitive object={target} position={at} />
      <directionalLight position={[at[0] - 5, at[1] + 10, at[2] + 7]} target={target} intensity={2.4} color="#FFF8EE" castShadow shadow-mapSize={[2048, 2048]} shadow-camera-left={-span} shadow-camera-right={span} shadow-camera-top={span} shadow-camera-bottom={-span} shadow-radius={6} shadow-bias={-0.0005} />
    </>
  );
};

// position along a quadratic arc a -> b with height h, k in 0..1
export const arc = (a: V3, b: V3, h: number, k: number): V3 => {
  const m: V3 = [(a[0] + b[0]) / 2, Math.max(a[1], b[1]) + h, (a[2] + b[2]) / 2];
  const u = 1 - k;
  return [0, 1, 2].map((i) => u * u * a[i] + 2 * u * k * m[i] + k * k * b[i]) as V3;
};
