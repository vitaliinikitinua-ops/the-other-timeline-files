// L002 "Where Your $30 Uber Ride Actually Goes" — the 3D clay world: one island ("set") per idea, the camera cuts
// between sets on the voice. Event times come from sha-l002/song.js (l002-events.json).
import React from "react";
import { Easing, interpolate, spring } from "remotion";
import { CamRig, lerp3, V3 } from "./kit3d";
import { AppTower, arc, Ball, Blk, Car, CL, Coin, CoinStack, Cyl, House, Island, Lamp, Person, Phone3D, Pie, Sun, Tree } from "./clay";
import VO from "./l002-voice.json";
import EVJ from "./l002-events.json";

export const FPS = 30;
export const EV = EVJ as Record<string, number>;
export const LINES = VO.lines;
export const SEC = LINES.map((l) => l.t - 0.5);
export const secAt = (t: number) => { let s = 0; for (let i = 0; i < SEC.length; i++) if (t >= SEC[i]) s = i; return s; };
export const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;
export const pop = (t: number, t0: number, damping = 12, stiffness = 170) => (t < t0 ? 0 : spring({ frame: (t - t0) * FPS, fps: FPS, config: { damping, stiffness } }));
export const decay = (t: number, t0: number, k = 6) => (t < t0 ? 0 : Math.exp(-(t - t0) * k));
export const ease = (t: number, a: number, b: number) => interpolate(t, [a, b], [0, 1], { ...clamp, easing: Easing.inOut(Easing.cubic) });
export const talk = (t: number) => VO.mouth.open[Math.min(VO.mouth.open.length - 1, Math.max(0, Math.round(t * FPS)))] ?? 0;

// set centres (x)
export const X = { city: 0, table: 40, chart: 80, doc: 120, cut: 160, road: 200, clock: 240, loop: 280, risk: 320 };
export const B = 0.15; // world units per $1B (chart)
export const BASE = 5.2; // chart baseline height
export const U = 0.08; // world units per $1 (driver stacks)

// ---------- camera ----------
export type Key = { t: number; pos: V3; look: V3; fov?: number };
const K = (t: number, pos: V3, look: V3, fov = 36): Key => ({ t, pos, look, fov });
const S = (i: number) => SEC[i];
const e = (k: string) => EV[k];
const KEYS: Key[] = [
  K(0, [-1, 9, 15], [-1, 1, 0], 34), K(e("title"), [-2.6, 4.4, 8.6], [-1.9, 1.2, 0.6], 34),
  K(e("title") + 0.01, [-2.6, 4.4, 8.6], [-1.9, 1.2, 0.6], 34), K(S(1), [-2.2, 4.2, 8.0], [-1.8, 1.2, 0.6], 34),
  K(S(1), [1.5, 6, 13], [0, 1.2, 0], 34), K(e("cut") - 0.01, [1, 5.4, 11.5], [0, 1.2, 0], 34),
  K(e("cut"), [X.table + 4.5, 4.2, 7.4], [X.table, 1.4, 0]), K(S(2) - 0.01, [X.table + 2.6, 3.4, 5.6], [X.table, 1.4, 0]),
  K(S(2), [0, 13, 13], [0, 0, -0.5], 38), K(S(3) - 0.01, [0, 11, 11], [0, 0, -0.5], 38),
  K(S(3), [X.chart - 3, 3.6, 8.5], [X.chart - 5.5, 1.6, 0], 36), K(e("deficit") - 0.6, [X.chart - 3.5, 3.4, 7.6], [X.chart - 5.5, 1.6, 0], 36),
  K(e("deficit") - 0.59, [X.chart + 2.6, 3.6, 14.5], [X.chart + 2.6, 3.2, 0], 38), K(S(4) - 0.01, [X.chart + 2.6, 3.8, 13.2], [X.chart + 2.6, 3.4, 0], 38),
  K(S(4), [X.doc, 3.4, 10.5], [X.doc, 2.0, 0]), K(e("upfront") - 0.01, [X.doc, 3.2, 9.6], [X.doc, 2.0, 0]),
  K(e("upfront"), [X.doc, 3.9, 13.2], [X.doc, 1.9, 0]), K(S(5) - 0.01, [X.doc, 3.7, 12.4], [X.doc, 1.9, 0]),
  K(S(5), [X.doc + 9, 3.6, 11], [X.doc + 9, 1.9, 0]), K(S(6) - 0.01, [X.doc + 9.5, 3.4, 10.2], [X.doc + 9.5, 1.7, 0]),
  K(S(6), [X.cut + 0.5, 3.0, 11.5], [X.cut + 0.5, 1.7, 0]), K(e("offer") - 0.8, [X.cut + 0.5, 2.8, 10.2], [X.cut + 0.5, 1.6, 0]),
  K(e("offer") - 0.79, [X.cut + 0.5, 2.6, 9.6], [X.cut + 0.5, 1.4, 3.2]), K(S(7) - 0.01, [X.cut + 0.5, 2.4, 8.8], [X.cut + 0.5, 1.4, 3.2]),
  K(S(7), [X.road + 0.5, 6.5, 11], [X.road + 0.5, 0.8, 0]), K(S(8) - 0.01, [X.road + 1, 5.2, 9], [X.road + 1, 0.9, 0]),
  K(S(8), [X.clock, 3, 8.4], [X.clock, 1.8, 0]), K(S(9) - 0.01, [X.clock, 2.8, 7.4], [X.clock, 1.8, 0]),
  K(S(9), [X.loop, 9.5, 10.5], [X.loop, 0, 0]), K(e("newcomer") - 0.3, [X.loop + 1, 7.5, 9], [X.loop, 0, 0]),
  K(e("newcomer") - 0.29, [X.loop + 4, 6.5, 9], [X.loop + 2.5, 0, -1.5]), K(S(10) - 0.01, [X.loop + 3, 7.5, 10.5], [X.loop + 1.5, 0, -1]),
  K(S(10), [X.chart + 5.2, 6.0, 7.6], [X.chart + 5.2, 5.9, 0]), K(e("engine") - 0.4, [X.chart + 5.0, 5.9, 7.0], [X.chart + 5.0, 5.9, 0]),
  K(e("engine") - 0.39, [X.chart + 11, 4.6, 11.5], [X.chart + 11, 3.9, 0]), K(S(11) - 0.01, [X.chart + 11, 4.4, 10.6], [X.chart + 11, 3.9, 0]),
  K(S(11), [X.risk + 1.2, 4.4, 13], [X.risk + 1.2, 1.7, 0]), K(S(12) - 0.01, [X.risk + 1.8, 4.0, 11.6], [X.risk + 1.8, 1.6, 0]),
  K(S(12), [X.road - 4.4, 2.7, 6.2], [X.road, 0.9, -0.4]), K(e("costLess") - 0.5, [X.road - 3.6, 2.4, 5.4], [X.road, 0.9, -0.4]),
  K(e("costLess") - 0.49, [X.road + 4.5, 3.6, 10], [X.road + 4.5, 0.9, 2.9]), K(S(13) - 0.01, [X.road + 4.5, 3.3, 9.2], [X.road + 4.5, 0.9, 2.9]),
  K(S(13), [X.table + 3, 4.0, 8.2], [X.table, 1.4, 0]), K(e("copy") - 0.01, [X.table + 1.5, 3.6, 7.2], [X.table, 1.4, 0]),
  K(e("copy"), [X.table, 6.8, 7.2], [X.table, 0.6, -3.2]), K(S(14) - 0.01, [X.table, 6.4, 6.6], [X.table, 0.6, -3.2]),
  K(S(14), [-1.6, 2.2, 5.0], [-3.4, 1.1, 1.0], 34), K(e("endScreen"), [-2.0, 2.0, 4.2], [-3.4, 1.1, 1.0], 34), K(99999, [-2.0, 2.0, 4.2], [-3.4, 1.1, 1.0], 34),
];
export const camAt = (t: number): Key => {
  let i = 0;
  while (i < KEYS.length - 2 && t >= KEYS[i + 1].t) i++;
  const a = KEYS[i], b = KEYS[i + 1];
  const k = b.t - a.t < 0.05 ? 0 : ease(t, a.t, b.t);
  const shake = 0.06 * decay(t, EV.title, 5) + 0.07 * decay(t, EV.deficit, 4) + 0.04 * decay(t, EV.split, 5) + 0.04 * decay(t, EV.carry, 5);
  const pos = lerp3(a.pos, b.pos, k);
  pos[0] += shake * Math.sin(t * 73); pos[1] += shake * Math.sin(t * 59 + 1);
  return { t, pos, look: lerp3(a.look, b.look, k), fov: a.fov ?? 36 };
};

// a thin beam a -> b drawn to progress p
const Beam: React.FC<{ a: V3; b: V3; p: number; color?: string; r?: number }> = ({ a, b, p, color = CL.neon, r = 0.035 }) => {
  if (p <= 0) return null;
  const end: V3 = [a[0] + (b[0] - a[0]) * p, a[1] + (b[1] - a[1]) * p, a[2] + (b[2] - a[2]) * p];
  const d = [end[0] - a[0], end[1] - a[1], end[2] - a[2]];
  const len = Math.hypot(d[0], d[1], d[2]);
  const mid: V3 = [(a[0] + end[0]) / 2, (a[1] + end[1]) / 2, (a[2] + end[2]) / 2];
  const yaw = Math.atan2(d[0], d[2]);
  const pitch = Math.acos(Math.max(-1, Math.min(1, d[1] / Math.max(1e-6, len))));
  return (
    <group position={mid} rotation={[0, yaw, 0]}>
      <group rotation={[pitch, 0, 0]}>
        <mesh>
          <cylinderGeometry args={[r, r, len, 10]} />
          <meshStandardMaterial color={color} emissive={color} emissiveIntensity={0.8} />
        </mesh>
      </group>
    </group>
  );
};

// coin flight between two times
const fly = (t: number, t0: number, dur: number, a: V3, b: V3, h: number): V3 | null => {
  if (t < t0) return null;
  return arc(a, b, h, ease(t, t0, t0 + dur));
};

// ---------- CITY ----------
const ROAD_Z = 2.2;
export const P_CITY = { rider: [-3.6, 0, 1.15] as V3, car: [-2.0, 0, ROAD_Z] as V3, tower: [0.6, 0, -1.3] as V3 };
const City: React.FC<{ t: number }> = ({ t }) => {
  const s = secAt(t);
  const traffic = (off: number, speed: number, lane: number) => {
    const L = 15;
    const x = ((off + t * speed) % L + L) % L - L / 2;
    return <Car key={off} pos={[x, 0, ROAD_Z + lane]} rotY={speed > 0 ? 0 : Math.PI} color={off > 5 ? CL.mint : CL.white} s={0.8} wheelSpin={t * 8} />;
  };
  // hook: the $30 coin leaves the rider's phone and splits over the road
  const coinA = s <= 1 ? fly(t, EV.pay, Math.max(0.3, EV.driver - EV.pay), [-3.5, 1.0, 1.4], [-2.3, 2.6, 1.8], 0.6) : null;
  const split = t >= EV.driver;
  const toCar = split && s <= 1 ? arc([-2.3, 2.6, 1.8], [-2.0, 1.0, ROAD_Z], 0.4, ease(t, EV.driver, EV.driver + 0.8)) : null;
  const toApp = split && s <= 1 ? arc([-2.3, 2.6, 1.8], [0.6, 3.9, -0.7], 0.8, ease(t, EV.driver + 0.1, EV.driver + 1.1)) : null;
  // patient: riders <-> app <-> cars
  const riders: V3[] = [[-6.2, 0, -2.6], [-5.2, 0, -3.4], [-6.4, 0, -0.9], [-4.8, 0, -1.6], [-3.6, 0, -3.0]];
  const cars: V3[] = [[3.4, 0, -3.3], [5.0, 0, -2.4], [6.3, 0, -3.6], [4.4, 0, -0.8], [6.4, 0, -1.2]];
  const top: V3 = [0.6, 3.2, -1.0];
  const link = s === 2 ? ease(t, EV.matches, EV.matches + 1.2) : 0;
  const pulse = s === 2 ? 0.6 * decay(t, EV.software, 3) : s === 0 || s === 1 ? 0.4 * decay(t, EV.driver + 1.1, 3) : 0;
  return (
    <group>
      <Sun at={[0, 0, 0]} span={10} />
      <Island w={16} d={10.5} />
      <Blk size={[15.6, 0.03, 1.2]} pos={[0, 0.03, ROAD_Z]} color={CL.road} r={0.01} cast={false} />
      {[-7, -5.4, -3.8, -2.2, -0.6, 1, 2.6, 4.2, 5.8].map((x) => <Blk key={x} size={[0.7, 0.012, 0.08]} pos={[x + 0.4, 0.05, ROAD_Z]} color="#CFE3CF" r={0.005} cast={false} />)}
      <Blk size={[15.6, 0.06, 0.55]} pos={[0, 0.04, 1.35]} color={CL.walk} r={0.02} cast={false} />
      <Blk size={[15.6, 0.06, 0.55]} pos={[0, 0.04, 3.1]} color={CL.walk} r={0.02} cast={false} />
      <House pos={[-5.4, 0, -0.4]} />
      <House pos={[-2.4, 0, -3.3]} rotY={0.3} s={0.85} />
      <House pos={[4.2, 0, 4.4]} rotY={Math.PI} s={0.8} />
      <AppTower pos={P_CITY.tower} s={1.15} pulse={pulse} />
      {s === 2 && t >= EV.owns && (
        <group position={[3.2, 0, 0.2]}>
          {/* "Uber's own fleet": an empty, signed parking lot */}
          <Blk size={[2.6, 0.04, 1.4]} pos={[0, 0.05, 0]} color={CL.dark} r={0.02} cast={false} scale={[1, 1, pop(t, EV.owns)]} />
          {[-0.9, -0.3, 0.3, 0.9].map((x) => <Blk key={x} size={[0.04, 0.02, 1.0]} pos={[x, 0.08, 0]} color={CL.white} r={0.005} cast={false} />)}
        </group>
      )}
      {(s === 2 ? riders : []).map((p, i) => <Person key={i} pos={p} shirt={CL.shirts[i % 6]} phone rotY={0.6} scale={pop(t, EV.needs + i * 0.12)} />)}
      {(s === 2 ? cars : []).map((p, i) => <Car key={i} pos={p} rotY={-0.4} color={i % 2 ? CL.mint : CL.white} s={0.75 * pop(t, EV.withCar + i * 0.12)} />)}
      {s === 2 && riders.map((p, i) => <Beam key={"r" + i} a={[p[0], 1.0, p[2]]} b={top} p={ease(t, EV.matches + i * 0.15, EV.matches + i * 0.15 + 0.6)} />)}
      {s === 2 && cars.map((p, i) => <Beam key={"c" + i} a={top} b={[p[0], 0.8, p[2]]} p={link > 0 ? ease(t, EV.matches + 0.6 + i * 0.15, EV.matches + 1.2 + i * 0.15) : 0} />)}
      {[[-7.2, 0, -4.4, 1.1], [-7.0, 0, 0.6, 0.9], [-0.8, 0, -4.4, 1.0], [2.0, 0, -4.6, 0.8], [7.2, 0, -4.4, 1.2], [7.2, 0, 0.8, 0.8], [-1.0, 0, 4.4, 0.9], [6.8, 0, 4.4, 1.0]].map((q, i) => <Tree key={i} pos={[q[0], 0, q[2]]} k={q[3]} />)}
      {[-5.6, -1.4, 2.6, 6.6].map((x) => <Lamp key={x} pos={[x, 0, 1.68]} />)}
      {/* life: traffic + walkers */}
      {s !== 0 && s !== 1 && s !== 14 && [traffic(0, 1.6, -0.25), traffic(6, -1.3, 0.25), traffic(11, 1.6, -0.25)]}
      {(s === 0 || s === 1 || s === 14) && <Car pos={P_CITY.car} color={CL.white} />}
      {[0, 1, 2].map((i) => {
        const L = 15, x = ((i * 5 + t * (i % 2 ? -0.6 : 0.55)) % L + L) % L - L / 2;
        return <Person key={"w" + i} pos={[x, 0, i % 2 ? 3.15 : 1.33]} shirt={CL.shirts[(i + 2) % 6]} rotY={i % 2 ? -Math.PI / 2 : Math.PI / 2} walk={t * 7 + i} scale={0.9} />;
      })}
      {(s <= 1 || s === 14) && <Person pos={P_CITY.rider} shirt={CL.shirts[1]} rotY={0.5} phone />}
      {coinA && !split && <Coin pos={coinA} s={2.6} spin={t * 4} />}
      {toCar && t < EV.driver + 0.85 && <Coin pos={toCar} s={2.0} spin={t * 4} />}
      {toApp && t < EV.driver + 1.15 && <Coin pos={toApp} s={1.3} color={CL.white} spin={t * 4} />}
    </group>
  );
};

// ---------- TABLE (morgue) ----------
const Table: React.FC<{ t: number }> = ({ t }) => {
  const s = secAt(t);
  const icons = s === 13 ? [EV.cleaners, EV.cleaners + 0.2, EV.cleaners + 0.4] : [];
  const grey = s === 13 ? ease(t, EV.nobody, EV.nobody + 0.8) : 0;
  return (
    <group position={[X.table, 0, 0]}>
      <Sun at={[X.table, 0, 0]} span={8} />
      <Island w={12} d={10} />
      <Blk size={[4.2, 0.22, 2.0]} pos={[0, 1.1, 0]} color="#DCE5DD" r={0.08} />
      {[[-1.8, -0.8], [1.8, -0.8], [-1.8, 0.8], [1.8, 0.8]].map(([x, z], i) => <Cyl key={i} r={0.08} h={1.0} pos={[x, 0.5, z]} color={CL.grey} />)}
      <Car pos={[0, 1.22, 0]} s={1.45} color={CL.white} dead driver={false} />
      {/* toe tag on a string */}
      <Blk size={[0.02, 0.4, 0.02]} pos={[-1.05, 1.32, 0.35]} color={CL.dark} r={0.005} />
      <Blk size={[0.5, 0.28, 0.03]} pos={[-1.05, 1.05, 0.4]} rot={[0, 0, 0.15]} color={CL.white} r={0.03} />
      <Lamp pos={[2.8, 0, -1.6]} />
      {icons.map((t0, i) => {
        const p = pop(t, t0);
        const x = -3 + i * 3;
        const col = grey > 0 ? CL.grey : CL.wall;
        return (
          <group key={i} position={[x, 0, -3.2]} scale={p}>
            <Cyl r={1.0} h={0.05} pos={[0, 0.04, 0]} color={CL.road} />
            <Cyl r={0.6} h={0.07} pos={[0, 0.05, 0]} color={grey > 0 ? CL.grey : CL.ground} />
            {i === 0 && <Cyl r={0.28} rTop={0.34} h={0.45} pos={[0, 0.3, 0]} color={grey > 0 ? CL.grey : CL.neon} />}
            {i === 1 && <Blk size={[0.6, 0.12, 0.45]} pos={[0, 0.2, 0]} color={col} r={0.04} />}
            {i === 1 && <Blk size={[0.6, 0.1, 0.45]} pos={[0, 0.32, 0]} color={grey > 0 ? CL.grey : CL.neon} r={0.04} />}
            {i === 2 && <Blk size={[0.12, 0.6, 0.1]} pos={[0, 0.35, 0]} rot={[0, 0, 0.6]} color={col} r={0.04} />}
            {i === 2 && <Ball r={0.16} pos={[0.2, 0.62, 0]} color={grey > 0 ? CL.grey : CL.neon} />}
          </group>
        );
      })}
    </group>
  );
};

// ---------- CHART (losses, then the profit headline) ----------
const Bar: React.FC<{ x: number; z?: number; v: number; color: string; grow: number; w?: number; from?: number }> = ({ x, z = 0, v, color, grow, w = 1.3, from = 0 }) => {
  const h = Math.abs(v) * B * grow;
  if (h < 0.005) return null;
  const y = BASE + from * B + (v >= 0 ? h / 2 : -h / 2);
  return <Blk size={[w, h, 1.0]} pos={[x, y, z]} color={color} r={Math.min(0.12, h / 2.2)} />;
};
export const P_CHART = { deficit: X.chart - 1.6, y23: X.chart + 2.0, y24: X.chart + 4.0, y25: X.chart + 6.0, pie: [X.chart + 11, 3.8, 0] as V3 };
const Chart: React.FC<{ t: number }> = ({ t }) => {
  const s = secAt(t);
  const pour = s === 3 && t >= EV.discounts && t < EV.deficit;
  const g = (t0: number) => ease(t, t0, t0 + 1.0);
  const tax25 = s >= 10 ? ease(t, EV.tax, EV.tax + 1.0) : 0;
  const tax24 = s >= 10 ? ease(t, EV.six4, EV.six4 + 1.0) : 0;
  const op = s >= 10 ? ease(t, EV.opInc, EV.opInc + 1.0) : 0;
  const vaultX = X.chart - 5.5;
  return (
    <group>
      <Sun at={[X.chart + 2, 0, 0]} span={12} />
      <Island w={28} d={9} pos={[X.chart + 6.5, 0, 0]} />
      {/* the vault */}
      <group position={[vaultX, 0, -0.5]}>
        <Blk size={[2.4, 2.6, 2.0]} pos={[0, 1.3, 0]} color={CL.wall2} r={0.2} />
        <Cyl r={0.85} h={0.16} pos={[0, 1.35, 1.02]} rot={[Math.PI / 2, 0, 0]} color={CL.grey} />
        <Cyl r={0.2} h={0.2} pos={[0, 1.35, 1.12]} rot={[Math.PI / 2, 0, 0]} color={CL.dark} />
      </group>
      {pour && Array.from({ length: 14 }).map((_, i) => {
        const ph = ((t - EV.discounts) * 0.9 + i / 14) % 1;
        const side = i % 2 ? 1 : -1;
        const p = arc([vaultX, 1.6, 0.6], [vaultX + side * 2.2, 0.15, 1.8], 1.2, ph);
        return <Coin key={i} pos={p} color={CL.loss} s={1.2} spin={t * 5 + i} />;
      })}
      {s === 3 && t >= EV.discounts && <Person pos={[vaultX - 2.3, 0, 2.2]} shirt={CL.shirts[1]} rotY={0.6} phone />}
      {s === 3 && t >= EV.bonuses && <Car pos={[vaultX + 2.4, 0, 2.3]} rotY={Math.PI * 0.9} s={0.8} color={CL.mint} />}
      {/* chart: baseline beam */}
      {(s >= 3 && t >= EV.deficit - 0.6 && !(s >= 10 && t >= EV.engine - 0.4)) && (
        <>
          <Blk size={[11, 0.08, 1.3]} pos={[X.chart + 2.2, BASE, 0]} color={CL.dark} r={0.03} />
          <Bar x={P_CHART.deficit} v={-32.8} color={CL.loss} grow={ease(t, EV.deficit - 0.3, EV.deficit + 0.6)} w={1.6} />
          <Bar x={P_CHART.y23} v={1.9} color={CL.neon} grow={g(EV.p23)} />
          <Bar x={P_CHART.y24} v={9.9 - 6.4 * tax24} color={CL.neon} grow={g(EV.p23 + 0.8)} />
          <Bar x={P_CHART.y25} v={10.1 - 5.0 * tax25} color={CL.neon} grow={g(EV.p25)} />
          {/* tax-accounting slices slide off to the right and turn grey */}
          {tax24 > 0 && <Bar x={P_CHART.y24 + 0.9 * tax24} z={-0.6 * tax24} v={6.4} from={9.9 - 6.4} color={CL.grey} grow={1} />}
          {tax25 > 0 && <Bar x={P_CHART.y25 + 0.9 * tax25} z={-0.6 * tax25} v={5.0} from={10.1 - 5.0} color={CL.grey} grow={1} />}
          {op > 0 && <Bar x={P_CHART.y24 - 0.35} z={1.15} v={2.8} color={CL.white} grow={op} w={0.7} />}
          {op > 0 && <Bar x={P_CHART.y25 - 0.35} z={1.15} v={5.6} color={CL.white} grow={ease(t, EV.oi25, EV.oi25 + 1.0)} w={0.7} />}
        </>
      )}
      {/* revenue pie: rides vs the rest */}
      {s >= 10 && t >= EV.engine - 0.4 && (
        <Pie pos={P_CHART.pie} r={1.7} h={0.4} parts={[29.67 / 52.02, 1 - 29.67 / 52.02]} colors={[CL.neon, CL.grey]} pull={[0.25 * ease(t, EV.rev30, EV.rev30 + 0.8), 0]} rot={[Math.PI / 2, 0, -Math.PI * 0.05 + 0.6 * ease(t, EV.engine - 0.4, EV.engine + 1)]} />
      )}
    </group>
  );
};

// ---------- DOC (two prices) + the old split ----------
export const P_DOC = { rider: [X.doc - 3.4, 0, 1.6] as V3, driver: [X.doc + 3.4, 0, 1.6] as V3, pie: [X.doc + 9, 2.2, 0] as V3 };
const Doc: React.FC<{ t: number }> = ({ t }) => {
  const s = secAt(t);
  const up = s >= 4 ? pop(t, Math.min(EV.sentence, EV.s4 + 0.25), 14, 90) : 0;
  const hl1 = s >= 4 ? ease(t, EV.fixedPct - 0.3, EV.fixedPct + 0.5) : 0;
  const hl2 = s >= 4 ? ease(t, EV.diff - 0.3, EV.diff + 1.4) : 0;
  const phones = s === 4 ? pop(t, EV.upfront) : 0;
  const dPhone = s === 4 ? pop(t, EV.timeDist) : 0;
  const gap = s >= 4 ? ease(t, EV.between - 0.2, EV.between + 0.8) : 0;
  // old split pie: 80/20 -> 75/25, then a conveyor of pies with different splits
  const uber = s >= 5 ? (t < EV.uk25 ? 0.2 : interpolate(ease(t, EV.uk25, EV.uk25 + 0.6), [0, 1], [0.2, 0.25])) : 0.2;
  const belt = s >= 5 && t >= EV.replaced;
  return (
    <group>
      <Sun at={[X.doc + 3, 0, 0]} span={12} />
      <Island w={24} d={13} pos={[X.doc + 4, 0, 1.5]} />
      {/* the annual report */}
      <group position={[X.doc, 0, -1.6]} scale={[1, Math.max(0.001, up), 1]}>
        <Blk size={[3.4, 4.2, 0.24]} pos={[0, 2.1, 0]} color={CL.white} r={0.12} />
        <Blk size={[2.6, 0.34, 0.03]} pos={[0, 3.75, 0.13]} color={CL.dark} r={0.04} cast={false} />
        {Array.from({ length: 9 }).map((_, i) => {
          const y = 3.2 - i * 0.3;
          const lit = (i === 4 && hl1 > 0) || ((i === 5 || i === 6) && hl2 > 0);
          const k = i === 4 ? hl1 : i === 5 ? Math.min(1, hl2 * 2) : i === 6 ? Math.max(0, hl2 * 2 - 1) : 0;
          return (
            <group key={i}>
              <Blk size={[2.7 - (i % 3) * 0.3, 0.09, 0.03]} pos={[-(i % 3) * 0.15, y, 0.13]} color={CL.grey} r={0.03} cast={false} />
              {lit && <Blk size={[(2.8 - (i % 3) * 0.3) * k, 0.2, 0.03]} pos={[-(i % 3) * 0.15 - (2.8 - (i % 3) * 0.3) * (1 - k) / 2, y, 0.15]} color={CL.neon} glow={0.5} opacity={0.75} r={0.05} cast={false} />}
            </group>
          );
        })}
      </group>
      {phones > 0 && <Phone3D pos={P_DOC.rider} s={1.25 * phones} rotY={0.25} />}
      {dPhone > 0 && <Phone3D pos={P_DOC.driver} s={1.25 * dPhone} rotY={-0.25} screen={CL.mint} />}
      {/* rider pays a tall stack; driver gets a shorter one; the gap glows white and drops into the app */}
      {gap > 0 && (
        <group position={[X.doc, 0, 1.6]}>
          <CoinStack pos={[-1.5, 0, 0]} h={2.4} />
          <CoinStack pos={[1.5, 0, 0]} h={2.4 - 0.75} />
          <Blk size={[0.6, 0.75, 0.6]} pos={[1.5, 2.4 - 0.375 + 0.02, 0]} color={CL.white} glow={0.4} opacity={0.35 + 0.4 * Math.abs(Math.sin(t * 3))} r={0.1} cast={false} />
          {t >= EV.between + 0.3 && <Coin pos={arc([1.5, 2.1, 0], [0, 0.9, 0.6], 0.6, ease(t, EV.between + 0.3, EV.between + 1.1))} color={CL.white} s={1.8} spin={t * 4} />}
          <AppTower pos={[0, 0, 0.6]} s={0.45} pulse={0.6 * decay(t, EV.between + 1.1, 3)} />
        </group>
      )}
      {/* the old split */}
      {s >= 5 && (
        <group>
          <Pie pos={P_DOC.pie} r={1.4} h={0.35} parts={[1 - uber, uber]} colors={[CL.neon, CL.white]} pull={[0, 0.18]} rot={[Math.PI / 2, 0, 0.4]} />
          <Blk size={[12, 0.35, 1.4]} pos={[X.doc + 9, 0.3, 2.4]} color={CL.dark} r={0.1} />
          {belt && Array.from({ length: 7 }).map((_, i) => {
            const L = 12, x = ((i * (L / 7) + (t - EV.replaced) * 1.4) % L) - L / 2;
            const share = [0.18, 0.31, 0.24, 0.47, 0.27, 0.38, 0.22][i];
            const pp = pop(t, EV.replaced + i * 0.1);
            return <Pie key={i} pos={[X.doc + 9 + x, 1.0, 2.4]} r={0.5 * pp} h={0.18} parts={[1 - share, share]} colors={[CL.neon, CL.white]} pull={[0, 0.08]} rot={[Math.PI / 2, 0, t * 0.6 + i]} />;
          })}
        </group>
      )}
    </group>
  );
};

// ---------- CUT (how much Uber keeps) ----------
export const CUTS = [{ x: -4.5, v: 0.21, at: "c21" }, { x: -1.5, v: 0.29, at: "c29" }, { x: 1.5, v: 0.42, at: "c42" }, { x: 4.5, v: 0.52, at: "c50" }];
export const P_CUT = { rider: [X.cut - 1.6, 0, 3.2] as V3, driver: [X.cut + 2.6, 0, 3.2] as V3 };
const Cut: React.FC<{ t: number }> = ({ t }) => {
  return (
    <group>
      <Sun at={[X.cut, 0, 0]} span={10} />
      <Island w={14} d={10} pos={[X.cut + 0.5, 0, 0]} />
      {CUTS.map((c, i) => {
        const p = pop(t, EV[c.at] - 0.25);
        const v = c.at === "c29" ? interpolate(ease(t, EV.c29 - 0.6, EV.c29 + 0.2), [0, 1], [0.25, 0.29]) : c.v;
        return (
          <group key={i} position={[X.cut + 0.5 + c.x, 0, 0]}>
            <Cyl r={0.7} h={0.5} pos={[0, 0.25, 0]} color={CL.wall2} />
            {p > 0.01 && <Pie pos={[0, 1.95, 0]} r={1.1 * p} h={0.3} parts={[1 - v, v]} colors={[CL.neon, CL.white]} pull={[0, 0.25 * p]} rot={[Math.PI / 2, 0, Math.PI * v]} />}
          </group>
        );
      })}
      {secAt(t) === 6 && t >= EV.offer - 0.8 && (
        <>
          <Phone3D pos={P_CUT.rider} s={1.0} rotY={0.2} />
          <Phone3D pos={P_CUT.driver} s={1.0} rotY={-0.2} screen={CL.mint} />
          {t >= EV.split && <Ball r={0.3} pos={[X.cut + 0.5, 1.4 + 0.08 * Math.sin(t * 4), 3.4]} color={CL.white} glow={0.4} scale={pop(t, EV.split)} />}
        </>
      )}
    </group>
  );
};

// ---------- ROAD (the driver's math, "if you drive") ----------
export const LANES = [-0.9, 1.3];
export const STACK_X = X.road + 3.2;
export const BITES = ["fuel", "wear", "ins", "value"];
export const ICON_X = [X.road - 3.5, X.road - 1.2, X.road + 1.1, X.road + 6.8];
export const driverLeft = (t: number, lane: number) => {
  const start = lane === 0 ? 23.7 : 17.4;
  const bitten = BITES.reduce((a, k) => a + 2.66 * ease(t, EV[k], EV[k] + 0.5), 0);
  return start - bitten;
};
const Road: React.FC<{ t: number }> = ({ t }) => {
  const s = secAt(t);
  const math = s === 7;
  const icon = (k: string, i: number) => {
    const p = math ? pop(t, EV[k] - 0.15) : 0;
    if (p <= 0) return null;
    const x = ICON_X[i];
    return (
      <group key={k} position={[x, 0, -3.0]} scale={p}>
        {k === "fuel" && (<><Blk size={[0.6, 1.1, 0.45]} pos={[0, 0.55, 0]} color={CL.loss} /><Blk size={[0.4, 0.3, 0.05]} pos={[0, 0.8, 0.24]} color={CL.white} r={0.04} /></>)}
        {k === "wear" && <mesh position={[0, 0.55, 0]} castShadow><torusGeometry args={[0.4, 0.17, 16, 32]} /><meshStandardMaterial color={CL.tyre} roughness={0.9} /></mesh>}
        {k === "ins" && (<><Blk size={[0.8, 0.9, 0.2]} pos={[0, 0.65, 0]} color={CL.wall2} r={0.3} /><Blk size={[0.3, 0.08, 0.05]} pos={[0, 0.7, 0.12]} color={CL.white} r={0.02} /><Blk size={[0.08, 0.3, 0.05]} pos={[0, 0.7, 0.12]} color={CL.white} r={0.02} /></>)}
        {k === "value" && (<><Blk size={[0.18, 0.8, 0.18]} pos={[0, 0.6, 0]} color={CL.loss} r={0.06} /><mesh position={[0, 0.15, 0]} rotation={[Math.PI, 0, 0]}><coneGeometry args={[0.3, 0.4, 24]} /><meshStandardMaterial color={CL.loss} roughness={0.9} /></mesh></>)}
      </group>
    );
  };
  return (
    <group>
      <Sun at={[X.road, 0, 0]} span={10} />
      <Island w={16} d={10} pos={[X.road + 1, 0, 0.5]} />
      {LANES.map((z) => <Blk key={z} size={[15.4, 0.03, 1.3]} pos={[X.road + 1, 0.03, z]} color={CL.road} r={0.01} cast={false} />)}
      {LANES.map((z) => [-6, -4, -2, 0, 2, 4, 6].map((x) => <Blk key={`${z}${x}`} size={[0.6, 0.012, 0.07]} pos={[X.road + 1 + x, 0.05, z]} color="#CFE3CF" r={0.005} cast={false} />))}
      {/* trip miles (green) and pickup miles (dashed amber-ish) */}
      {math && LANES.map((z, li) => (
        <group key={"m" + z}>
          <Blk size={[8 * ease(t, EV.tripMiles, EV.tripMiles + 0.8), 0.02, 0.22]} pos={[X.road - 3 + 4 * ease(t, EV.tripMiles, EV.tripMiles + 0.8), 0.07, z + 0.35]} color={CL.neon} glow={0.4} r={0.01} cast={false} />
          {[0, 1, 2, 3].map((i) => <Blk key={i} size={[0.5, 0.02, 0.22]} pos={[X.road - 6.4 + i * 0.8, 0.07, z + 0.35]} color={CL.white} glow={0.2} r={0.01} cast={false} scale={ease(t, EV.pickup + i * 0.12, EV.pickup + 0.3 + i * 0.12)} />)}
        </group>
      ))}
      {LANES.map((z, li) => <Car key={"car" + li} pos={[X.road - 1.0 + (math ? 0 : 0.0), 0, z]} color={li ? CL.mint : CL.white} s={1.0} wheelSpin={0} />)}
      {(math || s === 8) && LANES.map((z, li) => {
        const left = driverLeft(t, li);
        const show = t >= (li ? EV.d42 : EV.d21);
        return show ? <CoinStack key={"st" + li} pos={[STACK_X, 0, z]} h={left * U * pop(t, li ? EV.d42 : EV.d21, 14, 120)} color={li === 1 && t >= EV.k676 ? CL.loss : CL.green} /> : null;
      })}
      {math && BITES.map((k, i) => icon(k, i))}
      {/* coins flying from both stacks to the cost icons */}
      {math && BITES.map((k, i) => (t >= EV[k] && t < EV[k] + 0.6 ? LANES.map((z, li) => <Coin key={k + li} pos={arc([STACK_X, 1.6 - li * 0.4, z], [ICON_X[i], 1.2, -3.0], 0.8, ease(t, EV[k], EV[k] + 0.55))} color={CL.green} s={1.4} spin={t * 6} />) : null))}
      {/* "if you drive": two parked cars, one old and paid off, one new on a loan */}
      {s === 12 && (
        <>
          <Car pos={[X.road + 3, 0, 2.9]} rotY={Math.PI * 0.85} color={CL.wall2} s={0.85} driver={false} />
          <Car pos={[X.road + 6, 0, 2.9]} rotY={Math.PI * 0.85} color={CL.white} s={1.05} driver={false} />
        </>
      )}
      <Tree pos={[X.road - 6.4, 0, -3.8]} /><Tree pos={[X.road + 7.6, 0, -3.6]} k={1.2} /><Tree pos={[X.road + 7.8, 0, 4.4]} k={0.9} /><Tree pos={[X.road - 6.2, 0, 4.4]} k={0.8} />
    </group>
  );
};

// ---------- CLOCK (pay per hour) ----------
const Clock: React.FC<{ t: number }> = ({ t }) => {
  const h = (t >= EV.fell ? interpolate(ease(t, EV.fell, EV.p19 + 0.5), [0, 1], [22.2, 19.06]) : 22.2) * U * pop(t, EV.p22 - 0.6, 14, 120);
  const ang = -t * 1.2;
  return (
    <group>
      <Sun at={[X.clock, 0, 0]} span={8} />
      <Island w={12} d={8} pos={[X.clock, 0, 0]} />
      <group position={[X.clock - 1.8, 2.1, -0.3]}>
        <Cyl r={1.5} h={0.3} rot={[Math.PI / 2, 0, 0]} color={CL.white} />
        <Cyl r={1.62} h={0.24} pos={[0, 0, -0.04]} rot={[Math.PI / 2, 0, 0]} color={CL.wall2} />
        {Array.from({ length: 12 }).map((_, i) => <Blk key={i} size={[0.07, 0.2, 0.05]} pos={[Math.sin(i * Math.PI / 6) * 1.25, Math.cos(i * Math.PI / 6) * 1.25, 0.17]} rot={[0, 0, -i * Math.PI / 6]} color={CL.dark} r={0.02} cast={false} />)}
        <group rotation={[0, 0, ang]}><Blk size={[0.08, 1.1, 0.05]} pos={[0, 0.5, 0.2]} color={CL.dark} r={0.03} /></group>
        <group rotation={[0, 0, ang / 12]}><Blk size={[0.1, 0.75, 0.05]} pos={[0, 0.33, 0.22]} color={CL.dark} r={0.03} /></group>
      </group>
      <CoinStack pos={[X.clock + 1.6, 0, 0.4]} h={h} r={0.36} />
      <Person pos={[X.clock + 2.9, 0, 0.9]} shirt={CL.shirts[0]} rotY={-0.5} phone={t >= EV.weekly} />
    </group>
  );
};

// ---------- LOOP (the network effect) ----------
const Loop: React.FC<{ t: number }> = ({ t }) => {
  const s = secAt(t);
  const grow = 1 + 0.12 * ease(t, EV.loopA, EV.loopA + 1) + 0.12 * ease(t, EV.loopB, EV.loopB + 1) + 0.12 * ease(t, EV.loopC, EV.loopC + 1);
  const spin = (t - SEC[9]) * (0.35 + 0.25 * (grow - 1) * 3);
  const nCars = 3 + (t >= EV.loopB ? 2 : 0) + (t >= EV.loopC ? 2 : 0);
  const nRiders = 4 + (t >= EV.loopA ? 3 : 0) + (t >= EV.loopC ? 3 : 0);
  const rain = s === 9 && t >= EV.spike && t < EV.newcomer;
  return (
    <group>
      <Sun at={[X.loop, 0, 0]} span={10} />
      <Island w={16} d={11} pos={[X.loop + 1.5, 0, -0.5]} />
      <group position={[X.loop, 0, 0]} scale={grow}>
        <Cyl r={3.0} h={0.05} pos={[0, 0.04, 0]} color={CL.road} />
        <Cyl r={1.9} h={0.08} pos={[0, 0.06, 0]} color={CL.ground} />
        <AppTower pos={[0, 0, 0]} s={0.55} pulse={0.5 * decay(t, EV.rises, 3)} />
        {Array.from({ length: nCars }).map((_, i) => {
          const a = spin + (i / nCars) * Math.PI * 2;
          return <Car key={i} pos={[Math.cos(a) * 2.45, 0, Math.sin(a) * 2.45]} rotY={-a - Math.PI / 2} s={0.55} color={i % 2 ? CL.mint : CL.white} wheelSpin={t * 8} />;
        })}
        {Array.from({ length: nRiders }).map((_, i) => {
          const a = (i / nRiders) * Math.PI * 2 + 0.3;
          return <Person key={i} pos={[Math.cos(a) * 3.4, 0, Math.sin(a) * 3.4]} shirt={CL.shirts[i % 6]} rotY={-a + Math.PI / 2} phone scale={0.8 * pop(t, SEC[9] + 0.3 + i * 0.08)} />;
        })}
      </group>
      {rain && Array.from({ length: 60 }).map((_, i) => {
        const x = X.loop - 6 + ((i * 7.3) % 12), z = -3 + ((i * 3.7) % 7);
        const y = 6 - (((t * 6 + i * 0.37) % 6));
        return <Blk key={i} size={[0.03, 0.35, 0.03]} pos={[x, y, z]} color="#CFEFFF" opacity={0.7} r={0.01} cast={false} />;
      })}
      {/* the newcomer: one car, one rider, nobody moving */}
      <group position={[X.loop + 6.2, 0, -3.2]}>
        <Cyl r={1.1} h={0.05} pos={[0, 0.04, 0]} color={CL.road} />
        <Cyl r={0.65} h={0.07} pos={[0, 0.05, 0]} color={CL.grey} />
        <Car pos={[0.85, 0, 0]} rotY={Math.PI / 2} s={0.45} color={CL.grey} />
        <Person pos={[-1.3, 0, 0.3]} shirt={CL.grey} rotY={0.6} scale={0.75} />
      </group>
    </group>
  );
};

// ---------- RISK ----------
export const LAMPS = [{ x: -4, at: "riskIns" }, { x: 0, at: "riskReg" }, { x: 4, at: "robo" }];
const Risk: React.FC<{ t: number }> = ({ t }) => {
  const roboIn = ease(t, EV.waymo, EV.waymo + 1.6);
  const out = ease(t, EV.removes, EV.removes + 1.0);
  const drop = t >= EV.ownCars ? ease(t, EV.ownCars, EV.ownCars + 0.5) : 0;
  return (
    <group>
      <Sun at={[X.risk, 0, 0]} span={10} />
      <Island w={16} d={9} pos={[X.risk + 1, 0, 0]} />
      {LAMPS.map((l) => {
        const on = t >= EV[l.at];
        return (
          <group key={l.at} position={[X.risk + l.x, 0, -1.8]}>
            <Cyl r={0.1} h={2.4} pos={[0, 1.2, 0]} color={CL.dark} />
            <Ball r={0.45} pos={[0, 2.7, 0]} color={on ? CL.loss : CL.grey} glow={on ? 0.6 + 0.3 * Math.sin(t * 6) : 0} />
          </group>
        );
      })}
      <Blk size={[15.4, 0.03, 1.3]} pos={[X.risk + 1, 0.03, 1.6]} color={CL.road} r={0.01} cast={false} />
      {/* an ordinary car whose driver steps out, then a robotaxi rolls in */}
      {t >= EV.waymo && <Car pos={[X.risk + 9 - 8 * roboIn, 0, 1.6]} rotY={Math.PI} color={CL.white} driver={false} robo wheelSpin={t * 8} />}
      {t < EV.waymo + 0.5 && <Car pos={[X.risk - 4.5, 0, 1.6]} color={CL.mint} driver={t < EV.removes} />}
      {t >= EV.removes && <Person pos={[X.risk - 4.5 - 1.5 * out, 0, 2.6 + 0.6 * out]} shirt={CL.shirts[0]} rotY={-Math.PI / 2} walk={t * 7} />}
      <AppTower pos={[X.risk + 6.5, 0, -0.6]} s={0.8} />
      {drop > 0 && <Blk size={[1.6, 1.0, 1.2]} pos={[X.risk + 6.5, 8 - 5.6 * drop, -0.6]} color={CL.loss} r={0.18} />}
      <Tree pos={[X.risk - 6.4, 0, -3.4]} /><Tree pos={[X.risk + 8.4, 0, -3.2]} k={1.1} />
    </group>
  );
};

export const World: React.FC<{ t: number; cam: Key }> = ({ t, cam }) => {
  const near = (x: number, r = 22) => Math.abs(cam.look[0] - x) < r;
  return (
    <>
      <CamRig pos={cam.pos} look={cam.look} fov={cam.fov} />
      <ambientLight intensity={0.7} color="#F4FFF0" />
      <hemisphereLight args={["#FFFFFF", "#2A4A30", 0.9]} />
      {near(X.city) && <City t={t} />}
      {near(X.table) && <Table t={t} />}
      {near(X.chart + 3) && <Chart t={t} />}
      {near(X.doc + 4) && <Doc t={t} />}
      {near(X.cut) && <Cut t={t} />}
      {near(X.road) && <Road t={t} />}
      {near(X.clock) && <Clock t={t} />}
      {near(X.loop) && <Loop t={t} />}
      {near(X.risk) && <Risk t={t} />}
    </>
  );
};
