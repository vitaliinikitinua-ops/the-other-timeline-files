// Shared 3D kit for Side Hustle Autopsy (three.js inside Remotion). Neon-edged dark objects, the morgue room,
// a camera rig and a projector that turns 3D points into screen pixels for 2D labels.
import React, { useMemo } from "react";
import { useThree } from "@react-three/fiber";
import * as THREE from "three";
import { C } from "./brand";

export type V3 = [number, number, number];

// 3D point -> screen pixels for a camera pose (same maths as the canvas camera)
const _cam = new THREE.PerspectiveCamera(38, 16 / 9, 0.1, 80);
const _v = new THREE.Vector3();
export const project = (cam: { pos: V3; look: V3; fov?: number }, p: V3, W = 1920, H = 1080): [number, number] => {
  _cam.fov = cam.fov ?? 38; _cam.aspect = W / H; _cam.updateProjectionMatrix();
  _cam.position.set(...cam.pos); _cam.lookAt(...cam.look); _cam.updateMatrixWorld();
  _v.set(...p).project(_cam);
  return [((_v.x + 1) / 2) * W, ((1 - _v.y) / 2) * H];
};

// ---------- 3D building blocks ----------
export const NeonBox: React.FC<{ size: [number, number, number]; position?: [number, number, number]; rotation?: [number, number, number]; color?: string; edge?: string; emissive?: number; edgeOpacity?: number; scale?: number | [number, number, number] }> = ({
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

export const Glow: React.FC<{ size: [number, number, number]; position?: [number, number, number]; rotation?: [number, number, number]; intensity?: number; color?: string }> = ({ size, position = [0, 0, 0], rotation = [0, 0, 0], intensity = 2, color = C.green }) => (
  <mesh position={position} rotation={rotation}>
    <boxGeometry args={size} />
    <meshStandardMaterial color={color} emissive={color} emissiveIntensity={intensity} toneMapped={false} />
  </mesh>
);

// Morgue: floor grid, wall of drawers, steel table, overhead lamp with a visible cone
export const Room: React.FC<{ t: number; lamp: number }> = ({ t, lamp }) => {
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
          <meshStandardMaterial color="#9DFF7A" emissive="#7DE860" emissiveIntensity={1.1 * lamp} side={THREE.DoubleSide} toneMapped={false} />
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

export const Laptop: React.FC<{ p: number; position: [number, number, number] }> = ({ p, position }) => (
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

export const Bag: React.FC<{ p: number; position: [number, number, number] }> = ({ p, position }) => (
  <group position={[position[0], position[1] + (1 - p) * 2.5, position[2]]} scale={Math.max(0.001, p)} rotation={[0, -0.2, 0]}>
    <NeonBox size={[0.8, 0.9, 0.45]} position={[0, 0.45, 0]} />
    <mesh position={[0, 0.98, 0]}>
      <torusGeometry args={[0.2, 0.035, 12, 32, Math.PI]} />
      <meshStandardMaterial color={C.green} emissive={C.green} emissiveIntensity={2} toneMapped={false} />
    </mesh>
    <Glow size={[0.3, 0.06, 0.01]} position={[0, 0.55, 0.23]} intensity={2} />
  </group>
);

export const Phone: React.FC<{ p: number; position: [number, number, number]; lie?: boolean; screen?: number }> = ({ p, position, lie = false, screen = 1 }) => (
  <group position={[position[0], position[1] + (1 - p) * 2.5, position[2]]} scale={Math.max(0.001, p)} rotation={lie ? [-Math.PI / 2 + 0.15, 0, 0.3] : [-0.2, -0.3, 0]}>
    <NeonBox size={[0.5, 1.0, 0.07]} position={[0, 0.5, 0]} />
    <Glow size={[0.42, 0.86, 0.01]} position={[0, 0.5, 0.04]} intensity={0.5 * screen} color="#155A1A" />
    {[0.75, 0.55, 0.35].map((y, i) => (
      <Glow key={i} size={[0.3, 0.06, 0.01]} position={[0, y, 0.05]} intensity={1.6 * screen} />
    ))}
  </group>
);

// Server tower = "startup"
export const Tower: React.FC<{ p: number; position: [number, number, number]; t: number }> = ({ p, position, t }) => (
  <group position={position} scale={Math.max(0.001, p)}>
    <NeonBox size={[0.7, 1.4, 0.7]} position={[0, 0.7, 0]} />
    {[0.25, 0.5, 0.75, 1.0, 1.25].map((y, i) => (
      <Glow key={i} size={[0.5, 0.04, 0.01]} position={[0, y, 0.36]} intensity={0.8 + 1.5 * (Math.sin(t * 6 + i * 1.3) > 0.3 ? 1 : 0)} />
    ))}
  </group>
);

// Camera rig: keyframed per scene
export const CamRig: React.FC<{ pos: [number, number, number]; look: [number, number, number]; fov?: number }> = ({ pos, look, fov = 38 }) => {
  const { camera } = useThree();
  camera.position.set(...pos);
  camera.lookAt(...look);
  const pc = camera as THREE.PerspectiveCamera;
  if (pc.fov !== fov) { pc.fov = fov; pc.updateProjectionMatrix(); }
  return null;
};
export const lerp3 = (a: number[], b: number[], k: number) => a.map((v, i) => v + (b[i] - v) * k) as [number, number, number];

