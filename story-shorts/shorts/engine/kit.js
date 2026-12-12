// Shared Three.js kit for story Shorts: renderer + post, sky presets, helpers, renderAt protocol.
import * as THREE from 'three';
import { EffectComposer } from 'three/addons/postprocessing/EffectComposer.js';
import { RenderPass } from 'three/addons/postprocessing/RenderPass.js';
import { UnrealBloomPass } from 'three/addons/postprocessing/UnrealBloomPass.js';
import { OutputPass } from 'three/addons/postprocessing/OutputPass.js';
export { THREE };
const _q = new URLSearchParams(location.search);
export const W = +(_q.get('w') || 1080), H = +(_q.get('h') || 1920);   // core.py passes ?w=&h= (short 1080x1920, wide 1920x1080)
export const TX = '../engine/tx/';

export function setup(o = {}) {
  const renderer = new THREE.WebGLRenderer({ antialias: true, preserveDrawingBuffer: true });
  renderer.setSize(W, H); renderer.setPixelRatio(1);
  renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFSoftShadowMap;
  renderer.toneMapping = THREE.ACESFilmicToneMapping; renderer.toneMappingExposure = o.exposure ?? 1.0;
  renderer.outputColorSpace = THREE.SRGBColorSpace;
  document.body.appendChild(renderer.domElement);
  const scene = new THREE.Scene();
  if (o.fog) scene.fog = new THREE.FogExp2(new THREE.Color(o.fog[0]), o.fog[1]);
  const cam = new THREE.PerspectiveCamera(50, W / H, 0.05, 2000);
  const composer = new EffectComposer(renderer);
  composer.addPass(new RenderPass(scene, cam));
  const bloom = new UnrealBloomPass(new THREE.Vector2(W / 2, H / 2), o.bloom?.[0] ?? 0.45, o.bloom?.[1] ?? 0.55, o.bloom?.[2] ?? 0.85);
  composer.addPass(bloom); composer.addPass(new OutputPass());
  const K = { renderer, scene, cam, composer, bloom };
  Object.assign(K, helpers(K));
  return K;
}

function helpers(K) {
  const { scene } = K;
  const tl = new THREE.TextureLoader();
  const cache = {};
  const tex = (n, rx = 1, ry = 1, srgb = true) => {
    const t = tl.load(n.includes('/') ? n : TX + n); if (srgb) t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8;
    t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(rx, ry); return t;
  };
  const canvasTex = (w, h, draw) => { const c = document.createElement('canvas'); c.width = w; c.height = h; draw(c.getContext('2d'), w, h); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t; };
  const M = (c, o = {}) => new THREE.MeshStandardMaterial({ color: c, roughness: 0.85, metalness: 0.0, ...o });
  const Mb = (c, o = {}) => new THREE.MeshBasicMaterial({ color: c, ...o });
  function add(geo, mat, x, y, z, cast = true, parent = scene) { const m = new THREE.Mesh(geo, mat); m.position.set(x, y, z); m.castShadow = cast; m.receiveShadow = true; parent.add(m); return m; }
  const box = (w, h, d, mat, x, y, z, cast = true, parent = scene) => add(new THREE.BoxGeometry(w, h, d), mat, x, y, z, cast, parent);
  function plane(w, h, mat, x, y, z, ry = 0, rx = 0, parent = scene) { const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), mat); m.position.set(x, y, z); m.rotation.set(rx, ry, 0); m.receiveShadow = true; parent.add(m); return m; }
  const cyl = (rt, rb, h, mat, x, y, z, seg = 16, cast = true, parent = scene) => add(new THREE.CylinderGeometry(rt, rb, h, seg), mat, x, y, z, cast, parent);
  const sph = (r, mat, x, y, z, cast = true, parent = scene) => add(new THREE.SphereGeometry(r, 20, 14), mat, x, y, z, cast, parent);
  const glowTex = tex('glow.png');
  function sprite(t, x, y, z, s, color = 0xffffff, op = 1, fog = false, additive = true, parent = scene) {
    const m = new THREE.Sprite(new THREE.SpriteMaterial({ map: t || glowTex, color, transparent: true, opacity: op, fog, depthWrite: false, blending: additive ? THREE.AdditiveBlending : THREE.NormalBlending }));
    m.position.set(x, y, z); m.scale.set(s, s, 1); parent.add(m); return m;
  }
  function lamp(x, y, z, color = 0xffad5c, I = 22, dist = 16, glowS = 2.4, bulb = true) {
    const l = new THREE.PointLight(color, I, dist, 1.6); l.position.set(x, y, z); scene.add(l);
    if (bulb) add(new THREE.SphereGeometry(0.14, 12, 8), Mb(0xffe2b0), x, y, z, false);
    sprite(glowTex, x, y, z, glowS, color, 0.85, true); return l;
  }
  // sky dome presets
  function sky(kind = 'day', sunDir = [0.4, 0.35, -1]) {
    const P = {
      day: [0x3f86d9, 0x9fc8f0, 0xe8eef2, 0xfff3d6],
      sunset: [0x3a4a8a, 0xf0a070, 0xffd2a0, 0xfff0c0],
      night: [0x070b24, 0x1d2b63, 0x4a4f86, 0x8fa6ff],
    }[kind];
    const sd = new THREE.Vector3(...sunDir).normalize();
    const mat = new THREE.ShaderMaterial({ side: THREE.BackSide, depthWrite: false, fog: false,
      uniforms: { top: { value: new THREE.Color(P[0]) }, mid: { value: new THREE.Color(P[1]) }, bot: { value: new THREE.Color(P[2]) }, sunC: { value: new THREE.Color(P[3]) }, sunDir: { value: sd } },
      vertexShader: 'varying vec3 vP; void main(){ vP = normalize(position); gl_Position = projectionMatrix*modelViewMatrix*vec4(position,1.0);}',
      fragmentShader: `uniform vec3 top; uniform vec3 mid; uniform vec3 bot; uniform vec3 sunC; uniform vec3 sunDir; varying vec3 vP;
        void main(){ float h=vP.y; vec3 c = h>0.03? mix(mid, top, smoothstep(0.03,0.65,h)) : mix(bot, mid, smoothstep(-0.05,0.03,h));
          float m = max(dot(normalize(vP), sunDir), 0.0); c += sunC*(pow(m, 40.0)*0.8 + pow(m, 6.0)*0.25);
          gl_FragColor=vec4(c,1.0);}` });
    scene.add(new THREE.Mesh(new THREE.SphereGeometry(1500, 32, 16), mat));
    return sd;
  }
  function clouds(n, seed, color, op, yr = [120, 300], dist = 900, arc = [-2.6, -0.5]) {
    let s = seed; const r = () => (s = (s * 16807) % 2147483647) / 2147483647;
    const out = [];
    for (let i = 0; i < n; i++) {
      const a = arc[0] + r() * (arc[1] - arc[0]), y = yr[0] + r() * (yr[1] - yr[0]);
      const g = new THREE.Group(); g.position.set(Math.cos(a) * dist, y, Math.sin(a) * dist); scene.add(g);
      const k = 3 + Math.floor(r() * 4), base = 60 + r() * 90;
      for (let j = 0; j < k; j++) { const sp = sprite(null, (j - k / 2) * base * 0.55, r() * base * 0.25, 0, base * (0.9 + r() * 0.7), color, op, false, false, g); }
      out.push(g);
    }
    return out;
  }
  function trees(P, opt = {}) { // P: [x,z,h]
    const kind = opt.kind || 'round';
    const o = new THREE.Object3D(); let s = opt.seed || 3; const r = () => (s = (s * 16807) % 2147483647) / 2147483647;
    const trunk = new THREE.InstancedMesh(new THREE.CylinderGeometry(0.12, 0.18, 1, 6), M(opt.trunk || 0x5a3e2b), P.length);
    let crown;
    if (kind === 'pine') { const g = new THREE.ConeGeometry(1, 1, 7); g.translate(0, 0.5, 0); crown = new THREE.InstancedMesh(g, M(opt.color || 0x1d3b30, { roughness: 1 }), P.length * 3); }
    else { const g = new THREE.IcosahedronGeometry(1, 1); crown = new THREE.InstancedMesh(g, M(opt.color || 0x4f8a3a, { roughness: 1, flatShading: true }), P.length * 3); }
    let k = 0;
    P.forEach(([x, z, h], i) => {
      o.rotation.set(0, r() * 6, 0);
      o.position.set(x, h * 0.25, z); o.scale.set(1, h * 0.5, 1); o.updateMatrix(); trunk.setMatrixAt(i, o.matrix);
      for (let j = 0; j < 3; j++) {
        if (kind === 'pine') { const w = h * (0.36 - j * 0.08); o.position.set(x, h * (0.18 + j * 0.22), z); o.scale.set(w, h * 0.45, w); }
        else { const w = h * (0.34 - j * 0.04) * (0.85 + r() * 0.3); o.position.set(x + (r() - 0.5) * h * 0.25, h * (0.62 + j * 0.12), z + (r() - 0.5) * h * 0.25); o.scale.set(w, w * 0.85, w); }
        o.updateMatrix(); crown.setMatrixAt(k++, o.matrix);
      }
    });
    crown.castShadow = true; trunk.castShadow = true; crown.receiveShadow = true; scene.add(trunk, crown); return crown;
  }
  function gable(w, h, d, mat, x, y, z, ry = 0, parent = scene) { // triangular roof prism along x (width w), ridge height h
    const sh = new THREE.Shape(); sh.moveTo(-d / 2, 0); sh.lineTo(d / 2, 0); sh.lineTo(0, h); sh.closePath();
    const g = new THREE.ExtrudeGeometry(sh, { depth: w, bevelEnabled: false }); g.translate(0, 0, -w / 2); g.rotateY(Math.PI / 2);
    const m = new THREE.Mesh(g, mat); m.position.set(x, y, z); m.rotation.y = ry; m.castShadow = true; m.receiveShadow = true; parent.add(m); return m;
  }
  return { tex, canvasTex, M, Mb, add, box, plane, cyl, sph, sprite, lamp, sky, clouds, trees, gable, glowTex };
}

// renderAt protocol: o = {t, cam, look, fov, roll, pts, ...}; update(t, o) may animate the scene.
export function install(K, update) {
  const v = new THREE.Vector3();
  window.renderAt = (o) => {
    const { cam } = K;
    cam.fov = o.fov || 50; cam.updateProjectionMatrix();
    cam.position.set(...o.cam); cam.up.set(Math.sin(o.roll || 0), Math.cos(o.roll || 0), 0); cam.lookAt(...o.look); cam.updateMatrixWorld();
    if (update) update(o.t, o);
    K.composer.render();
    const pts = (o.pts || []).map(p => { v.set(...p).project(cam); return [(v.x + 1) / 2 * W, (1 - v.y) / 2 * H, v.z]; });
    return { img: K.renderer.domElement.toDataURL('image/jpeg', 0.94), pts };
  };
  window.ready = true;
}
