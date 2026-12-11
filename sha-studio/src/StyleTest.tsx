// Style test (Dec 2026): the SAME scene — "where the $39.99 goes" — in three new looks, so the user can pick one.
// Same palette family (black + neon green) + ONE loss colour. Recognisable objects, small people, little text.
import React, { useMemo } from "react";
import { AbsoluteFill } from "remotion";
import { ThreeCanvas } from "@remotion/three";
import * as THREE from "three";
import { RoundedBoxGeometry } from "three/examples/jsm/geometries/RoundedBoxGeometry.js";
import { C, HEAD, MONO, BODY } from "./brand";
import { Coroner } from "./Coroner";
import { CamRig, project, V3 } from "./kit3d";

type Look = "diorama" | "holo" | "clay";
type Sty = {
  look: Look;
  bg: string; // CSS behind the canvas
  ground: string; island: string; road: string; wall: string; wall2: string; roof: string; trim: string;
  green: string; glowK: number; loss: string; skin: string; shirts: string[]; tree: string; trunk: string;
  radius: number; glass: boolean;
};

const STY: Record<Look, Sty> = {
  diorama: {
    look: "diorama",
    bg: "radial-gradient(ellipse at 50% 40%, #12301B 0%, #081209 55%, #040705 100%)",
    ground: "#1F4A26", island: "#0E1F12", road: "#1A221C", wall: "#DDE8DC", wall2: "#2B3B2E", roof: "#174D1F", trim: "#39FF14",
    green: "#39FF14", glowK: 1.2, loss: "#FF3B4E", skin: "#F2D7C0", shirts: ["#39FF14", "#E9F3EA", "#2E7D32", "#9DFF7A", "#C8D6C9"],
    tree: "#2F8F3A", trunk: "#4A3A2A", radius: 0.06, glass: false,
  },
  holo: {
    look: "holo",
    bg: "linear-gradient(180deg, #020403 0%, #04140A 58%, #0B3315 100%)",
    ground: "#06180B", island: "#020604", road: "#041008", wall: "#39FF14", wall2: "#39FF14", roof: "#39FF14", trim: "#39FF14",
    green: "#39FF14", glowK: 2.2, loss: "#FFB020", skin: "#9DFF7A", shirts: ["#9DFF7A", "#39FF14", "#C9FFB8", "#39FF14", "#9DFF7A"],
    tree: "#39FF14", trunk: "#1E5A16", radius: 0.02, glass: true,
  },
  clay: {
    look: "clay",
    bg: "radial-gradient(ellipse at 50% 35%, #2E4A36 0%, #18281C 60%, #0C140E 100%)",
    ground: "#4F8F57", island: "#2A4A30", road: "#38463B", wall: "#EEF4E6", wall2: "#7FBF7A", roof: "#2E7D3A", trim: "#39FF14",
    green: "#5BE84A", glowK: 0.5, loss: "#FF5A5F", skin: "#F6D2B8", shirts: ["#39FF14", "#FFFFFF", "#2E7D32", "#B8F5A8", "#FFD9DA"],
    tree: "#46B04F", trunk: "#7A5A3E", radius: 0.16, glass: false,
  },
};

// ---------- primitives that change with the look ----------
const Blk: React.FC<{ s: Sty; size: V3; pos: V3; color: string; glow?: number; rot?: V3; r?: number; cast?: boolean }> = ({ s, size, pos, color, glow = 0, rot = [0, 0, 0], r, cast = true }) => {
  const rad = Math.min(r ?? s.radius, Math.min(...size) / 2 - 0.001);
  const geo = useMemo(() => new RoundedBoxGeometry(size[0], size[1], size[2], 3, Math.max(0.001, rad)), [size[0], size[1], size[2], rad]);
  const edges = useMemo(() => new THREE.EdgesGeometry(new THREE.BoxGeometry(...size)), [size[0], size[1], size[2]]);
  if (s.glass) {
    return (
      <group position={pos} rotation={rot}>
        <mesh geometry={geo}>
          <meshStandardMaterial color={color} transparent opacity={0.10 + 0.25 * glow} emissive={color} emissiveIntensity={0.35 + glow * 1.5} depthWrite={false} />
        </mesh>
        <lineSegments geometry={edges}>
          <lineBasicMaterial color={color} transparent opacity={0.95} />
        </lineSegments>
      </group>
    );
  }
  return (
    <mesh geometry={geo} position={pos} rotation={rot} castShadow={cast} receiveShadow>
      <meshStandardMaterial color={color} roughness={s.look === "clay" ? 0.95 : 0.6} metalness={0} emissive={color} emissiveIntensity={glow * s.glowK} />
    </mesh>
  );
};

const Cyl: React.FC<{ s: Sty; r: number; h: number; pos: V3; color: string; glow?: number; rot?: V3; seg?: number; rTop?: number }> = ({ s, r, h, pos, color, glow = 0, rot = [0, 0, 0], seg = 24, rTop }) => (
  <mesh position={pos} rotation={rot} castShadow={!s.glass} receiveShadow={!s.glass}>
    <cylinderGeometry args={[rTop ?? r, r, h, seg]} />
    <meshStandardMaterial color={color} roughness={0.8} transparent={s.glass} opacity={s.glass ? 0.35 + 0.4 * glow : 1} emissive={color} emissiveIntensity={s.glass ? 0.6 + glow * 1.5 : glow * s.glowK} depthWrite={!s.glass} />
  </mesh>
);

// tiny person: capsule body + head (+ optional phone)
const Person: React.FC<{ s: Sty; pos: V3; shirt: string; rotY?: number; phone?: boolean; scale?: number; step?: number }> = ({ s, pos, shirt, rotY = 0, phone, scale = 1, step = 0 }) => (
  <group position={pos} rotation={[0, rotY, 0]} scale={scale}>
    {/* legs */}
    <Blk s={s} size={[0.09, 0.32, 0.09]} pos={[-0.06, 0.16, 0.03 * step]} color={s.glass ? s.green : "#20302A"} r={0.04} />
    <Blk s={s} size={[0.09, 0.32, 0.09]} pos={[0.06, 0.16, -0.03 * step]} color={s.glass ? s.green : "#20302A"} r={0.04} />
    <mesh position={[0, 0.48, 0]} castShadow={!s.glass}>
      <capsuleGeometry args={[0.13, 0.2, 6, 14]} />
      <meshStandardMaterial color={shirt} roughness={0.9} transparent={s.glass} opacity={s.glass ? 0.45 : 1} emissive={shirt} emissiveIntensity={s.glass ? 0.8 : 0} />
    </mesh>
    <mesh position={[0, 0.78, 0]} castShadow={!s.glass}>
      <sphereGeometry args={[0.12, 20, 16]} />
      <meshStandardMaterial color={s.skin} roughness={0.9} transparent={s.glass} opacity={s.glass ? 0.5 : 1} emissive={s.skin} emissiveIntensity={s.glass ? 0.8 : 0} />
    </mesh>
    {phone && <Blk s={s} size={[0.12, 0.2, 0.025]} pos={[0.08, 0.62, 0.2]} rot={[-0.5, 0, 0]} color={s.green} glow={1.4} r={0.01} />}
  </group>
);

const Tree: React.FC<{ s: Sty; pos: V3; k?: number }> = ({ s, pos, k = 1 }) => (
  <group position={pos} scale={k}>
    <Cyl s={s} r={0.06} h={0.35} pos={[0, 0.17, 0]} color={s.trunk} />
    {s.look === "clay" ? (
      <mesh position={[0, 0.62, 0]} castShadow>
        <sphereGeometry args={[0.34, 24, 18]} />
        <meshStandardMaterial color={s.tree} roughness={1} />
      </mesh>
    ) : (
      <Cyl s={s} r={0.32} rTop={0.0} h={0.8} pos={[0, 0.72, 0]} color={s.tree} seg={s.glass ? 6 : 18} glow={s.glass ? 0.2 : 0} />
    )}
  </group>
);

const Coin: React.FC<{ s: Sty; pos: V3; color: string; tilt?: number }> = ({ s, pos, color, tilt = 0 }) => {
  const q = useMemo(() => {
    const d = new THREE.Vector3(CAM.pos[0] - pos[0], CAM.pos[1] - pos[1], CAM.pos[2] - pos[2]).normalize();
    const base = new THREE.Quaternion().setFromUnitVectors(new THREE.Vector3(0, 1, 0), d);
    return base.multiply(new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(1, 0, 0), tilt));
  }, [pos[0], pos[1], pos[2], tilt]);
  return (
    <group position={pos} quaternion={q}>
      <mesh castShadow={!s.glass}>
        <cylinderGeometry args={[0.17, 0.17, 0.06, 28]} />
        <meshStandardMaterial color={color} roughness={0.35} metalness={s.look === "clay" ? 0 : 0.3} emissive={color} emissiveIntensity={s.glass ? 1.8 : s.look === "clay" ? 0.25 : 0.9} />
      </mesh>
      <mesh position={[0, 0.035, 0]}>
        <cylinderGeometry args={[0.1, 0.1, 0.01, 24]} />
        <meshStandardMaterial color={s.glass ? "#020403" : "#FFFFFF"} transparent opacity={0.45} />
      </mesh>
    </group>
  );
};

// street lamp: pole + glowing head (a real light only in the night diorama)
const Lamp: React.FC<{ s: Sty; pos: V3 }> = ({ s, pos }) => (
  <group position={pos}>
    <Cyl s={s} r={0.035} h={1.3} pos={[0, 0.65, 0]} color={s.glass ? s.green : s.look === "clay" ? "#E8F0E0" : "#3A4A3D"} />
    <mesh position={[0, 1.36, 0]}>
      <sphereGeometry args={[0.1, 16, 12]} />
      <meshStandardMaterial color="#EFFFE0" emissive={s.look === "clay" ? "#FFFFFF" : "#C9FFB0"} emissiveIntensity={s.look === "clay" ? 0.3 : 2.5} />
    </mesh>
    {s.look === "diorama" && <pointLight position={[0, 1.25, 0.1]} color="#B8FF9A" intensity={4} distance={3.2} />}
  </group>
);

// points on a quadratic arc a -> b with height h
const arc = (a: V3, b: V3, h: number, k: number): V3 => {
  const m: V3 = [(a[0] + b[0]) / 2, Math.max(a[1], b[1]) + h, (a[2] + b[2]) / 2];
  const u = 1 - k;
  return [0, 1, 2].map((i) => u * u * a[i] + 2 * u * k * m[i] + k * k * b[i]) as V3;
};

// ---------- places ----------
const CAM = { pos: [8.4, 8.6, 12.8] as V3, look: [0.3, 0.7, -0.3] as V3, fov: 32 };

export const P = {
  house: [-4.6, 0, 0.2] as V3,
  customer: [-3.3, 0, 1.25] as V3,
  store: [-0.2, 0, -0.2] as V3,
  warehouse: [4.4, 0, -0.9] as V3,
  board: [2.0, 0, -3.3] as V3,
  van: [2.3, 0, 2.25] as V3,
};
const COIN_IN: [V3, V3] = [[-3.2, 1.2, 1.2], [-0.8, 1.7, 0.7]];
const COIN_AD: [V3, V3] = [[0.2, 2.2, -0.4], [1.5, 2.6, -2.7]];
const COIN_SUP: [V3, V3] = [[1.0, 1.4, 0.5], [3.3, 1.2, 0.2]];

const Scene: React.FC<{ s: Sty }> = ({ s }) => {
  const g = s.green;
  return (
    <>
      {/* lights */}
      {s.look === "diorama" && (
        <>
          <hemisphereLight args={["#D8FFD0", "#0A1A0E", 0.8]} />
          <directionalLight position={[6, 11, 5]} intensity={2.0} color="#FFFFFF" castShadow shadow-mapSize={[2048, 2048]} shadow-camera-left={-9} shadow-camera-right={9} shadow-camera-top={9} shadow-camera-bottom={-9} shadow-bias={-0.0005} />
          <pointLight position={[-0.2, 1.2, 1.4]} color={g} intensity={6} distance={5} />
        </>
      )}
      {s.look === "clay" && (
        <>
          <ambientLight intensity={0.7} color="#F4FFF0" />
          <hemisphereLight args={["#FFFFFF", "#2A4A30", 0.9]} />
          <directionalLight position={[-5, 10, 7]} intensity={2.4} color="#FFF8EE" castShadow shadow-mapSize={[2048, 2048]} shadow-camera-left={-9} shadow-camera-right={9} shadow-camera-top={9} shadow-camera-bottom={-9} shadow-radius={6} shadow-bias={-0.0005} />
        </>
      )}
      {s.look === "holo" && <ambientLight intensity={0.4} />}

      {/* island / floor */}
      {s.glass ? (
        <>
          <gridHelper args={[16, 32, g, "#0E3A14"]} position={[0, 0.001, 0]} />
          <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, -0.01, 0]}>
            <circleGeometry args={[8.5, 64]} />
            <meshBasicMaterial color="#03140A" />
          </mesh>
        </>
      ) : (
        <>
          <Blk s={s} size={[14.5, 0.7, 8.6]} pos={[0, -0.36, 0]} color={s.island} r={s.look === "clay" ? 0.3 : 0.08} />
          <Blk s={s} size={[14.1, 0.04, 8.2]} pos={[0, 0.0, 0]} color={s.ground} r={0.02} cast={false} />
        </>
      )}

      {/* road + sidewalk */}
      <Blk s={s} size={[14.1, 0.03, 1.2]} pos={[0, 0.03, 2.25]} color={s.road} r={0.01} cast={false} />
      {[-6, -4.4, -2.8, -1.2, 0.4, 2, 3.6, 5.2].map((x) => (
        <Blk key={x} s={s} size={[0.7, 0.012, 0.08]} pos={[x + 0.4, 0.05, 2.25]} color={s.glass ? g : "#CFE3CF"} glow={s.glass ? 0.5 : 0.1} r={0.005} cast={false} />
      ))}
      <Blk s={s} size={[14.1, 0.06, 0.55]} pos={[0, 0.04, 1.35]} color={s.glass ? g : s.look === "clay" ? "#C9D8C2" : "#7E907F"} r={0.02} cast={false} />

      {/* customer's house */}
      <group position={P.house}>
        <Blk s={s} size={[1.7, 1.2, 1.4]} pos={[0, 0.6, 0]} color={s.wall} />
        <mesh position={[0, 1.55, 0]} rotation={[0, Math.PI / 4, 0]} castShadow={!s.glass}>
          <coneGeometry args={[1.35, 0.75, 4]} />
          <meshStandardMaterial color={s.roof} roughness={0.8} transparent={s.glass} opacity={s.glass ? 0.25 : 1} emissive={s.roof} emissiveIntensity={s.glass ? 0.8 : 0} />
        </mesh>
        <Blk s={s} size={[0.36, 0.62, 0.04]} pos={[0.35, 0.31, 0.71]} color={s.glass ? g : s.wall2} />
        <Blk s={s} size={[0.38, 0.3, 0.04]} pos={[-0.4, 0.75, 0.71]} color={g} glow={0.9} r={0.01} />
      </group>
      <Person s={s} pos={P.customer} shirt={s.shirts[1]} rotY={0.5} phone />

      {/* the store: awning + glowing window + sign with a cart */}
      <group position={P.store}>
        <Blk s={s} size={[2.4, 1.6, 1.6]} pos={[0, 0.8, 0]} color={s.wall} />
        <Blk s={s} size={[2.5, 0.12, 1.7]} pos={[0, 1.66, 0]} color={s.wall2} />
        <Blk s={s} size={[1.5, 0.75, 0.04]} pos={[-0.3, 0.72, 0.81]} color={g} glow={0.8} r={0.01} />
        <Blk s={s} size={[0.42, 0.95, 0.04]} pos={[0.75, 0.48, 0.81]} color={s.wall2} r={0.01} />
        {Array.from({ length: 6 }).map((_, i) => (
          <Blk key={i} s={s} size={[0.42, 0.06, 0.6]} pos={[-1.05 + i * 0.42, 1.35, 1.05]} rot={[0.45, 0, 0]} color={i % 2 ? (s.glass ? g : "#F4FAF2") : g} glow={i % 2 ? 0 : 0.35} r={0.02} />
        ))}
        {/* sign: a cart */}
        <group position={[0, 2.2, 0.2]}>
          <Blk s={s} size={[1.2, 0.7, 0.1]} pos={[0, 0, 0]} color={s.glass ? g : "#0E1A10"} r={0.05} />
          <Blk s={s} size={[0.5, 0.06, 0.03]} pos={[0.04, 0.12, 0.07]} color={g} glow={1.6} r={0.01} />
          <Blk s={s} size={[0.4, 0.06, 0.03]} pos={[0.04, -0.06, 0.07]} color={g} glow={1.6} r={0.01} rot={[0, 0, 0]} />
          <Blk s={s} size={[0.06, 0.24, 0.03]} pos={[-0.2, 0.03, 0.07]} color={g} glow={1.6} r={0.01} rot={[0, 0, 0.35]} />
          <Blk s={s} size={[0.06, 0.24, 0.03]} pos={[0.28, 0.03, 0.07]} color={g} glow={1.6} r={0.01} rot={[0, 0, -0.35]} />
          <Cyl s={s} r={0.05} h={0.03} pos={[-0.1, -0.17, 0.07]} rot={[Math.PI / 2, 0, 0]} color={g} glow={1.6} />
          <Cyl s={s} r={0.05} h={0.03} pos={[0.2, -0.17, 0.07]} rot={[Math.PI / 2, 0, 0]} color={g} glow={1.6} />
          <Cyl s={s} r={0.03} h={0.5} pos={[-0.4, -0.6, -0.05]} color={s.wall2} />
          <Cyl s={s} r={0.03} h={0.5} pos={[0.4, -0.6, -0.05]} color={s.wall2} />
        </group>
      </group>
      <Person s={s} pos={[0.65, 0, 1.0]} shirt={s.shirts[0]} rotY={0.2} />

      {/* supplier warehouse: rounded roof, roller door, parcels, a forklift-ish cart */}
      <group position={P.warehouse}>
        <Blk s={s} size={[2.8, 1.3, 2.0]} pos={[0, 0.65, 0]} color={s.wall2} />
        <mesh position={[0, 1.3, 0]} rotation={[0, 0, Math.PI / 2]} castShadow={!s.glass}>
          <cylinderGeometry args={[1.0, 1.0, 2.8, 32, 1, false, 0, Math.PI]} />
          <meshStandardMaterial color={s.roof} roughness={0.7} side={THREE.DoubleSide} transparent={s.glass} opacity={s.glass ? 0.2 : 1} emissive={s.roof} emissiveIntensity={s.glass ? 0.8 : 0} />
        </mesh>
        <Blk s={s} size={[1.1, 0.9, 0.04]} pos={[-0.4, 0.45, 1.01]} color={s.glass ? g : "#C9D6C8"} r={0.01} />
        {[[0.75, 0.18, 1.35], [1.05, 0.18, 1.35], [0.9, 0.5, 1.35], [0.45, 0.18, 1.5]].map((p, i) => (
          <Blk key={i} s={s} size={[0.3, 0.3, 0.3]} pos={p as V3} color={s.glass ? g : "#C89B5F"} r={0.03} glow={s.glass ? 0.2 : 0} />
        ))}
      </group>
      <Person s={s} pos={[3.35, 0, 0.75]} shirt={s.shirts[2]} rotY={-0.6} />

      {/* delivery van on the road, parcel on the way to the customer */}
      <group position={P.van} rotation={[0, Math.PI, 0]}>
        <Blk s={s} size={[1.3, 0.75, 0.7]} pos={[0.15, 0.55, 0]} color={s.glass ? g : "#F4FAF2"} r={s.look === "clay" ? 0.14 : 0.06} />
        <Blk s={s} size={[0.55, 0.55, 0.68]} pos={[-0.72, 0.45, 0]} color={s.glass ? g : s.look === "clay" ? "#39C94A" : "#2E7D32"} r={s.look === "clay" ? 0.14 : 0.06} />
        <Blk s={s} size={[0.04, 0.24, 0.5]} pos={[-1.0, 0.56, 0]} color={s.glass ? g : "#BFEFFF"} glow={s.glass ? 0.4 : 0.2} r={0.01} />
        <Blk s={s} size={[1.0, 0.08, 0.02]} pos={[0.15, 0.6, -0.36]} color={g} glow={1} r={0.01} />
        {[[-0.7, 0.18, 0.36], [-0.7, 0.18, -0.36], [0.45, 0.18, 0.36], [0.45, 0.18, -0.36]].map((p, i) => (
          <Cyl key={i} s={s} r={0.17} h={0.1} pos={p as V3} rot={[Math.PI / 2, 0, 0]} color={s.glass ? g : "#141A16"} />
        ))}
      </group>

      {/* ad billboard: where the loss goes */}
      <group position={P.board}>
        <Cyl s={s} r={0.06} h={2.0} pos={[-0.8, 1.0, 0]} color={s.glass ? s.loss : "#5B6A5D"} />
        <Cyl s={s} r={0.06} h={2.0} pos={[0.8, 1.0, 0]} color={s.glass ? s.loss : "#5B6A5D"} />
        <Blk s={s} size={[2.6, 1.4, 0.14]} pos={[0, 2.5, 0]} color={s.glass ? s.loss : "#141C16"} r={0.05} />
        <Blk s={s} size={[2.4, 1.2, 0.02]} pos={[0, 2.5, 0.08]} color={s.loss} glow={s.glass ? 0.4 : 0.55} r={0.01} />
        {/* a "play" mark + like bars, generic ad */}
        <mesh position={[-0.55, 2.55, 0.1]} rotation={[0, 0, -Math.PI / 2]}>
          <circleGeometry args={[0.28, 3]} />
          <meshBasicMaterial color={s.glass ? "#020403" : "#FFFFFF"} />
        </mesh>
        {[0, 1, 2].map((i) => (
          <Blk key={i} s={s} size={[0.9 - i * 0.2, 0.1, 0.02]} pos={[0.35 - i * 0.1, 2.8 - i * 0.25, 0.1]} color={s.glass ? "#020403" : "#FFFFFF"} r={0.01} cast={false} />
        ))}
      </group>

      {/* money: customer -> store (green), store -> ads (loss colour, more coins), store -> supplier (green) */}
      {[0.12, 0.3, 0.48, 0.66, 0.84].map((k, i) => <Coin key={"a" + i} s={s} pos={arc(COIN_IN[0], COIN_IN[1], 1.1, k)} color={g} tilt={0.3 * i} />)}
      {[0.1, 0.24, 0.38, 0.52, 0.66, 0.8, 0.94].map((k, i) => <Coin key={"b" + i} s={s} pos={arc(COIN_AD[0], COIN_AD[1], 1.0, k)} color={s.loss} tilt={-0.3 * i} />)}
      {[0.2, 0.5, 0.8].map((k, i) => <Coin key={"c" + i} s={s} pos={arc(COIN_SUP[0], COIN_SUP[1], 0.6, k)} color={g} tilt={0.2 * i} />)}

      {/* trees + walkers for life */}
      {[[-6.4, 0, -3.2, 1.1], [-5.6, 0, -2.0, 0.8], [-6.5, 0, 0.9, 0.9], [2.0, 0, -3.3, 1.0], [6.2, 0, -3.1, 1.2], [6.5, 0, 0.8, 0.8], [-2.9, 0, -3.2, 0.75], [-0.6, 0, -3.4, 0.9]].map((t, i) => (
        <Tree key={i} s={s} pos={[t[0], t[1], t[2]]} k={t[3]} />
      ))}
      <Person s={s} pos={[-1.8, 0, 1.4]} shirt={s.shirts[3]} rotY={Math.PI / 2} step={1} scale={0.95} />
      <Person s={s} pos={[0.2, 0, 1.38]} shirt={s.shirts[4]} rotY={-Math.PI / 2} step={-1} scale={0.9} />
      <Person s={s} pos={[5.4, 0, 1.35]} shirt={s.shirts[1]} rotY={-Math.PI / 2} step={1} scale={0.92} />
      <Person s={s} pos={[-5.6, 0, 1.4]} shirt={s.shirts[0]} rotY={Math.PI / 2} step={-1} scale={0.9} />
      {[-5.0, -1.0, 3.0, 6.4].map((x) => <Lamp key={x} s={s} pos={[x, 0, 1.68]} />)}
      {/* a car going the other way */}
      <group position={[-1.2, 0, 2.55]}>
        <Blk s={s} size={[0.9, 0.3, 0.5]} pos={[0, 0.25, 0]} color={s.glass ? g : s.look === "clay" ? "#FFFFFF" : "#9DFF7A"} r={s.look === "clay" ? 0.12 : 0.05} />
        <Blk s={s} size={[0.5, 0.24, 0.44]} pos={[-0.05, 0.5, 0]} color={s.glass ? g : "#BFEFFF"} r={s.look === "clay" ? 0.1 : 0.04} />
        {[[-0.28, 0.1, 0.26], [-0.28, 0.1, -0.26], [0.28, 0.1, 0.26], [0.28, 0.1, -0.26]].map((p, i) => (
          <Cyl key={i} s={s} r={0.1} h={0.06} pos={p as V3} rot={[Math.PI / 2, 0, 0]} color={s.glass ? g : "#141A16"} />
        ))}
      </group>
    </>
  );
};


const Frame: React.FC<{ look: Look }> = ({ look }) => {
  const s = STY[look];
  const [bx, by] = project(CAM, [P.board[0], 3.55, P.board[2]]);
  const [sx, sy] = project(CAM, [-3.2, 2.5, 1.2]);
  return (
    <AbsoluteFill style={{ background: s.bg }}>
      <ThreeCanvas width={1920} height={1080} shadows gl={{ antialias: true, alpha: true }} camera={{ fov: CAM.fov, near: 0.1, far: 80 }}>
        <CamRig pos={CAM.pos} look={CAM.look} fov={CAM.fov} />
        <Scene s={s} />
      </ThreeCanvas>
      {/* the ONE number of the shot, in the loss colour, pinned to the billboard */}
      <div style={{ position: "absolute", left: bx - 160, top: by - 120, width: 320, textAlign: "center", fontFamily: HEAD, fontSize: 104, lineHeight: 1, color: s.loss, textShadow: s.look === "clay" ? "0 6px 0 rgba(0,0,0,0.35)" : `0 0 18px ${s.loss}AA, 0 6px 0 #000` }}>−$20</div>
      <div style={{ position: "absolute", left: sx - 140, top: sy - 70, width: 280, textAlign: "center", fontFamily: HEAD, fontSize: 64, lineHeight: 1, color: s.look === "holo" ? C.green : "#FFFFFF", textShadow: s.look === "clay" ? "0 5px 0 rgba(0,0,0,0.35)" : `0 0 14px ${C.green}99, 0 5px 0 #000` }}>$39.99</div>
      <div style={{ position: "absolute", left: 48, top: 40, fontFamily: MONO, fontWeight: 800, fontSize: 22, letterSpacing: 3, color: C.bg, background: C.green, padding: "6px 14px", borderRadius: 6 }}>EXAMPLE NUMBERS</div>
      <div style={{ position: "absolute", left: 48, bottom: 44, fontFamily: BODY, fontWeight: 900, fontSize: 40, color: "#FFFFFF", textShadow: "0 3px 0 rgba(0,0,0,0.6)" }}>
        Where your <span style={{ color: C.green }}>$39.99</span> goes
      </div>
      <div style={{ position: "absolute", right: -40, bottom: -70 }}>
        <Coroner pose="stop" eyes="shock" look={-1} scale={0.46} />
      </div>
    </AbsoluteFill>
  );
};

export const StyleDiorama: React.FC = () => <Frame look="diorama" />;
export const StyleHolo: React.FC = () => <Frame look="holo" />;
export const StyleClay: React.FC = () => <Frame look="clay" />;
