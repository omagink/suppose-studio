// PICK A DOOR - test format (2026-12-08 overnight lab). First-person, toon-shaded 3D.
// You stumble into a concrete room with three numbered doors. Clue per door, 10-second timer, comment 1/2/3.
// Hidden rewatch clue: door 2's handle turns by itself for half a second during "total silence".
import React from 'react';
import { AbsoluteFill, useCurrentFrame, useVideoConfig, interpolate, Easing } from 'remotion';
import { ThreeCanvas } from '@remotion/three';
import { useThree } from '@react-three/fiber';
import * as THREE from 'three';
import T from './doors_timeline.json';

const FPS = 30;
const L = (id: string) => (T.lines as any[]).find((l) => l.id === id);
const at = (id: string, k = 0) => Math.round((L(id).start + k) * FPS);
const wordAt = (id: string, w: string) => {
  const l = L(id); const x = (l.words as any[]).find((q) => q.w.toLowerCase().replace(/[^a-z0-9]/g, '') === w);
  return Math.round((x ? x.s : l.start) * FPS);
};
const clamp = (x: number, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const n1 = (t: number, s = 0) => Math.sin(t * 1.7 + s) * 0.6 + Math.sin(t * 3.1 + s * 2) * 0.3 + Math.sin(t * 7.3 + s) * 0.1;
const EO = { extrapolateLeft: 'clamp' as const, extrapolateRight: 'clamp' as const };

const grad = (() => {
  const d = new Uint8Array([40, 110, 255]);
  const t = new THREE.DataTexture(d, 3, 1, THREE.RedFormat); t.minFilter = THREE.NearestFilter; t.magFilter = THREE.NearestFilter; t.needsUpdate = true; return t;
})();
const Toon: React.FC<{ pos: [number, number, number]; size: [number, number, number]; color: string; emissive?: string; ei?: number; rot?: [number, number, number]; outline?: number }> =
  ({ pos, size, color, emissive, ei = 0, rot = [0, 0, 0], outline = 0.03 }) => (
  <group position={pos} rotation={rot}>
    <mesh><boxGeometry args={size} /><meshToonMaterial color={color} gradientMap={grad} emissive={emissive ?? '#000'} emissiveIntensity={ei} /></mesh>
    {outline > 0 && <mesh scale={[1 + outline / size[0] * 2, 1 + outline / size[1] * 2, 1 + outline / size[2] * 2]}><boxGeometry args={size} /><meshBasicMaterial color="#05050a" side={THREE.BackSide} /></mesh>}
  </group>
);

/* 7-segment digit built from boxes, so the number stays glued to its door */
const SEG: Record<number, string> = { 1: 'bc', 2: 'abged', 3: 'abgcd' };
const Digit: React.FC<{ n: number; pos: [number, number, number]; col: string; glow: number }> = ({ n, pos, col, glow }) => {
  const w = 0.3, h = 0.5, th = 0.075;
  const S: Record<string, [number, number, number, number]> = {
    a: [0, h / 2, w, th], d: [0, -h / 2, w, th], g: [0, 0, w, th],
    b: [w / 2, h / 4, th, h / 2], c: [w / 2, -h / 4, th, h / 2], f: [-w / 2, h / 4, th, h / 2], e: [-w / 2, -h / 4, th, h / 2],
  };
  return (
    <group position={pos}>
      <Toon pos={[0, 0, -0.03]} size={[0.62, 0.78, 0.04]} color="#15161b" outline={0.02} />
      {SEG[n].split('').map((k) => { const [x, y, sw, sh] = S[k]; return (
        <mesh key={k} position={[x, y, 0.01]}><boxGeometry args={[sw, sh, 0.03]} /><meshToonMaterial color={col} gradientMap={grad} emissive={col} emissiveIntensity={glow} /></mesh>); })}
    </group>
  );
};

const DX = [-1.85, 0, 1.85], DZ = -7, DW = 1.0, DH = 2.15;
const Door: React.FC<{ i: number; jolt: number; open?: number; handle: number; under: string; underI: number; digitGlow: number; digitCol: string }> =
  ({ i, jolt, open = 0, handle, under, underI, digitGlow, digitCol }) => {
  const x = DX[i];
  return (
    <group position={[x, 0, DZ]}>
      {/* frame */}
      <Toon pos={[-DW / 2 - 0.07, DH / 2 + 0.04, 0.03]} size={[0.12, DH + 0.1, 0.16]} color="#2a211c" />
      <Toon pos={[DW / 2 + 0.07, DH / 2 + 0.04, 0.03]} size={[0.12, DH + 0.1, 0.16]} color="#2a211c" />
      <Toon pos={[0, DH + 0.12, 0.03]} size={[DW + 0.26, 0.12, 0.16]} color="#2a211c" />
      {/* panel (jolts toward you on knocks) */}
      {open > 0 && <>
        <mesh position={[0, DH / 2, -0.06]}><planeGeometry args={[DW, DH]} /><meshBasicMaterial color="#000" fog={false} /></mesh>
        {[-0.07, 0.07].map((ex) => <group key={ex} position={[DW / 2 - 0.2 + ex * 1.7, 1.62, 0.02]}>
          <mesh scale={[1, 0.62, 1]}><sphereGeometry args={[0.11 * open, 14, 14]} /><meshBasicMaterial color="#ff4040" fog={false} /></mesh>
          <mesh position={[0, 0, 0.05]} scale={[0.35, 0.62, 1]}><sphereGeometry args={[0.11 * open, 12, 12]} /><meshBasicMaterial color="#1a0000" fog={false} /></mesh>
          <mesh position={[0, 0, -0.02]}><circleGeometry args={[0.24 * open, 20]} /><meshBasicMaterial color="#ff1a1a" transparent opacity={0.35} fog={false} /></mesh>
        </group>)}
        <pointLight position={[DW / 2 - 0.12, 1.5, 0.3]} intensity={0.8 * open} distance={1.2} color="#ff2030" />
      </>}
      <group position={[-DW / 2, 0, 0]} rotation={[0, open * 0.55, 0]}><group position={[DW / 2, 0, 0]}>
      <group position={[0, 0, jolt * 0.06]} rotation={[jolt * -0.015, 0, jolt * 0.01]}>
        <Toon pos={[0, DH / 2, 0]} size={[DW, DH, 0.08]} color={['#5b3f2e', '#4a4f57', '#5a2a26'][i]} />
        <Toon pos={[0, DH * 0.72, 0.05]} size={[DW * 0.7, DH * 0.32, 0.02]} color={['#6a4a36', '#555b64', '#6a332d'][i]} outline={0.015} />
        <Toon pos={[0, DH * 0.3, 0.05]} size={[DW * 0.7, DH * 0.32, 0.02]} color={['#6a4a36', '#555b64', '#6a332d'][i]} outline={0.015} />
        <group position={[DW * 0.36, 1.0, 0.08]} rotation={[0, 0, handle]}>
          <Toon pos={[-0.07, 0, 0]} size={[0.2, 0.045, 0.045]} color="#c9b98a" outline={0.012} />
        </group>
        <mesh position={[DW * 0.36, 1.0, 0.06]}><sphereGeometry args={[0.045, 10, 10]} /><meshToonMaterial color="#c9b98a" gradientMap={grad} /></mesh>
      </group></group></group>
      {/* light leaking under the door */}
      <mesh position={[0, 0.012, 0.25]} rotation={[-Math.PI / 2, 0, 0]}><planeGeometry args={[DW * 1.1, 0.5]} /><meshBasicMaterial color={under} transparent opacity={0.55 * underI} /></mesh>
      <mesh position={[0, 0.02, 0.05]}><boxGeometry args={[DW, 0.03, 0.02]} /><meshBasicMaterial color={underI > 0.05 ? under : '#000'} /></mesh>
      {underI > 0.05 && <pointLight position={[0, 0.15, 0.6]} intensity={3.5 * underI} distance={2.6} decay={1.6} color={under} />}
      <Digit n={i + 1} pos={[0, DH + 0.62, 0.02]} col={digitCol} glow={digitGlow} />
    </group>
  );
};

const Scene: React.FC = () => {
  const f = useCurrentFrame();
  const t = f / FPS;
  const a2 = at('l2'), a3 = at('l3'), a4 = at('l4'), a5 = at('l5'), a6 = at('l6');
  const pick = wordAt('l6', 'picks');
  // camera path: stumble in -> door 1 (left) -> door 2 (centre) -> door 3 (right) -> pull back wide for the choice
  const K = [0, 34, a2 - 4, a2 + 10, a3 - 4, a3 + 10, a4 - 4, a4 + 10, a5 - 2, a5 + 16, a6, a6 + 70];
  const ez = { ...EO, easing: Easing.inOut(Easing.cubic) };
  const cz = interpolate(f, K, [1.6, -1.0, -1.3, -2.0, -2.3, -2.0, -2.5, -2.0, -2.3, -0.75, -0.75, -1.1], ez);
  const cx = interpolate(f, K, [0, 0, 0, -0.55, -0.6, 0, 0, 0.55, 0.6, 0, 0, 0], ez);
  const yaw = interpolate(f, K, [0, 0, 0, 0.3, 0.31, 0, 0, -0.3, -0.31, 0, 0, 0], ez);
  const bob = f < 36 ? Math.sin(f * 0.5) * 0.08 : 0;
  const knocks = [wordAt('l4', 'knocking'), wordAt('l4', 'knocking') + 9, wordAt('l4', 'knocking') + 18, 2];
  const hit = Math.max(...knocks.map((k) => (f >= k && f < k + 10 ? 1 - (f - k) / 10 : 0)));
  const shake = 0.01 + (f < 36 ? 0.025 : 0) + hit * 0.03 + (f >= pick ? 0.03 : 0);
  const cam = useThree((st) => st.camera) as THREE.PerspectiveCamera;
  const wide = interpolate(f, [a5, a5 + 16], [0, 1], EO);
  cam.fov = 70 + 6 * wide - 8 * interpolate(f, [0, 2, 10], [0, 1, 0], EO) - 4 * hit; cam.near = 0.05; cam.far = 60; cam.aspect = 1080 / 1920; cam.rotation.order = 'YXZ'; cam.updateProjectionMatrix();
  cam.position.set(cx + n1(t * 2, 1) * shake * 2, 1.42 + bob + n1(t * 2.3, 2) * shake, cz);
  cam.rotation.set(0.07 + n1(t * 1.6, 3) * shake, yaw + n1(t * 1.3, 4) * shake, n1(t * 1.1, 5) * shake * 0.8);

  // the bulb: swings, flickers on the timer, cuts out on "picks you"
  const swing = 0.22 * Math.sin(t * 2.1);
  const flick = f >= a5 ? (Math.sin(f * 1.7) + Math.sin(f * 0.61) > 1.1 ? 0.25 : 1) : 1;
  const out = f >= pick && f < pick + 7 ? 0.04 : 1;
  const bulb = flick * out;
  const bx = Math.sin(swing) * 0.6, by = 3.0 - 0.6 * Math.cos(swing);
  // door 1: warm party light flickering; door 2: dark; door 3: red pulse, jolts on each knock
  const warm = f >= a2 - 6 ? 0.75 + 0.25 * Math.sin(f * 0.8) * Math.sin(f * 0.23) : 0.5;
  const red = 0.45 + 0.35 * Math.sin(f * 0.25) + hit * 0.6;
  const clueTurn = interpolate(f, [wordAt('l3', 'total') - 2, wordAt('l3', 'total') + 4, wordAt('l3', 'total') + 14, wordAt('l3', 'total') + 20], [0, -0.55, -0.55, 0], EO);
  const rattle = f >= pick ? Math.sin(f * 3.1) * 0.35 : 0;
  const glow = (k: number) => (f >= wordAt('l6', ['one', 'two', 'three'][k]) ? 1.6 : 0.35);
  return (
    <>
      <ambientLight intensity={0.16 * bulb + 0.05} color="#8a93b5" />
      <fog attach="fog" args={['#07070b', 5, 16]} />
      <color attach="background" args={['#030306']} />
      {/* room */}
      <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, 0, -2.5]}><planeGeometry args={[6.4, 10]} /><meshToonMaterial color="#4c4a46" gradientMap={grad} /></mesh>
      {Array.from({ length: 6 }, (_, i) => <mesh key={i} rotation={[-Math.PI / 2, 0, 0]} position={[0, 0.004, -6.5 + i * 1.6]}><planeGeometry args={[6.4, 0.03]} /><meshBasicMaterial color="#2a2927" /></mesh>)}
      <mesh rotation={[Math.PI / 2, 0, 0]} position={[0, 3.3, -2.5]}><planeGeometry args={[6.4, 10]} /><meshToonMaterial color="#2c2d33" gradientMap={grad} /></mesh>
      <mesh position={[0, 1.65, DZ - 0.05]}><planeGeometry args={[6.4, 3.3]} /><meshToonMaterial color="#6d6f6c" gradientMap={grad} /></mesh>
      <mesh rotation={[0, Math.PI / 2, 0]} position={[-3.2, 1.65, -2.5]}><planeGeometry args={[10, 3.3]} /><meshToonMaterial color="#5e605e" gradientMap={grad} /></mesh>
      <mesh rotation={[0, -Math.PI / 2, 0]} position={[3.2, 1.65, -2.5]}><planeGeometry args={[10, 3.3]} /><meshToonMaterial color="#5e605e" gradientMap={grad} /></mesh>
      {/* pipes along the ceiling + a damp stain: concrete basement feel */}
      <Toon pos={[-2.6, 3.05, -2.5]} size={[0.14, 0.14, 10]} color="#3b4045" outline={0.015} />
      <Toon pos={[2.75, 2.9, -2.5]} size={[0.1, 0.1, 10]} color="#5a3b2c" outline={0.015} />
      {/* the bulb */}
      <mesh position={[bx / 2, 3.3 - (3.3 - by) / 2 + 0.15, -3.2]} rotation={[0, 0, swing]}><cylinderGeometry args={[0.008, 0.008, 0.6, 4]} /><meshBasicMaterial color="#111" /></mesh>
      <mesh position={[bx, by, -3.2]}><sphereGeometry args={[0.09, 14, 14]} /><meshBasicMaterial color={bulb > 0.5 ? '#fff2c0' : '#2a2620'} /></mesh>
      <pointLight position={[bx, by - 0.1, -3.2]} intensity={14 * bulb} distance={11} decay={1.5} color="#ffe3a8" />
      {/* doors */}
      <Door i={0} jolt={0} handle={rattle} under="#ffb347" underI={warm * bulb + (1 - bulb) * warm} digitGlow={glow(0)} digitCol="#4d8dff" />
      <Door i={1} jolt={0} open={interpolate(f, [pick + 7, pick + 30], [0, 1], { ...EO, easing: Easing.out(Easing.cubic) })} handle={clueTurn + rattle} under="#000" underI={0} digitGlow={glow(1)} digitCol="#f2f2f2" />
      <Door i={2} jolt={hit} handle={rattle} under="#ff2030" underI={red} digitGlow={glow(2)} digitCol="#ff2b45" />
    </>
  );
};

const Caption: React.FC<{ f: number }> = ({ f }) => {
  const t = f / FPS;
  const words = (T.lines as any[]).flatMap((l) => l.words);
  const i = words.findIndex((w: any, k: number) => t >= w.s && t < (words[k + 1]?.s ?? w.e + 0.4));
  if (i < 0) return null;
  const groups: number[][] = []; let cur: number[] = [];
  words.forEach((w: any, k: number) => { cur.push(k); if (cur.length === 3 || /[.,!?]$/.test(w.w)) { groups.push(cur); cur = []; } }); if (cur.length) groups.push(cur);
  const gi = groups.find((g) => g.includes(i))!; const g0 = gi[0], grp = gi.map((k) => words[k]);
  return (
    <div style={{ position: 'absolute', top: 1360, width: '100%', textAlign: 'center', fontFamily: 'Anton, Impact, Arial Black, sans-serif', fontSize: 96, fontWeight: 900, letterSpacing: 1,
      color: '#fff', textShadow: '5px 5px 0 #000, -3px -3px 0 #000, 3px -3px 0 #000, -3px 3px 0 #000, 0 10px 30px rgba(0,0,0,0.85)', textTransform: 'uppercase' }}>
      {grp.map((w: any, k: number) => <span key={k} style={{ color: g0 + k === i ? '#ff2b45' : '#fff', margin: '0 12px', display: 'inline-block', transform: g0 + k === i ? 'scale(1.1)' : 'none' }}>{w.w.replace(/[.,?]/g, '').replace(/\.\.\./g, '')}</span>)}
    </div>
  );
};

const Timer: React.FC<{ f: number; from: number }> = ({ f, from }) => {
  if (f < from) return null;
  const p = interpolate(f, [from, from + 8], [0, 1], { ...EO, easing: Easing.out(Easing.back(2)) });
  const left = Math.max(0, 10 - (f - from) / FPS);
  const s = Math.ceil(left);
  const tickPulse = 1 + 0.08 * Math.max(0, 1 - ((f - from) % FPS) / 6);
  return (
    <div style={{ position: 'absolute', top: 262, left: '50%', transform: `translate(-50%,0) scale(${p * tickPulse})`, display: 'flex', alignItems: 'center', gap: 16,
      background: 'rgba(12,12,16,0.92)', border: '5px solid #ff2b45', borderRadius: 60, padding: '10px 34px', fontFamily: 'Anton, Impact, sans-serif', fontSize: 70, color: '#fff', letterSpacing: 3,
      boxShadow: '0 10px 40px rgba(255,30,50,0.35)' }}>
      <div style={{ width: 26, height: 26, borderRadius: 13, background: '#ff2b45', opacity: (f % 20) < 10 ? 1 : 0.3 }} />0:{String(s).padStart(2, '0')}
    </div>
  );
};

const Tag: React.FC<{ f: number; from: number; n: number; x: number; col: string; txtCol?: string }> = ({ f, from, n, x, col, txtCol = '#fff' }) => {
  if (f < from) return null;
  const p = interpolate(f, [from, from + 8], [0, 1], { ...EO, easing: Easing.out(Easing.back(2.2)) });
  const wob = Math.sin((f - from) * 0.15 + n) * 3;
  return (
    <div style={{ position: 'absolute', left: x, top: 1215, transform: `translate(-50%,-50%) scale(${p}) rotate(${wob}deg)`, width: 150, height: 150, borderRadius: 75, background: col,
      border: '7px solid #fff', boxShadow: '0 12px 40px rgba(0,0,0,0.7)', display: 'flex', alignItems: 'center', justifyContent: 'center',
      fontFamily: 'Anton, Impact, sans-serif', fontSize: 104, color: txtCol }}>{n}</div>
  );
};

export const Doors: React.FC = () => {
  const f = useCurrentFrame();
  const { width, height } = useVideoConfig();
  const pick = wordAt('l6', 'picks');
  const flash = 0;       // frame-1 impact: door 3 bangs as you stumble in
  const black = f >= pick && f < pick + 7 ? 0.82 : 0;
  const redWash = interpolate(f, [pick + 7, pick + 10, pick + 30], [0, 0.3, 0.12], EO);
  return (
    <AbsoluteFill style={{ background: '#000' }}>
      <ThreeCanvas width={width} height={height} gl={{ antialias: true }}>
        <Scene />
      </ThreeCanvas>
      <AbsoluteFill style={{ background: 'radial-gradient(ellipse 78% 62% at 50% 50%, rgba(0,0,0,0) 48%, rgba(0,0,0,0.82) 100%)' }} />
      <AbsoluteFill style={{ background: '#fff', opacity: flash }} />
      <AbsoluteFill style={{ background: '#000', opacity: black }} />
      <AbsoluteFill style={{ background: '#b0001a', opacity: redWash, mixBlendMode: 'multiply' }} />
      {f < at('l2') && <div style={{ position: 'absolute', top: 285, width: '100%', textAlign: 'center', fontFamily: 'Anton, Impact, sans-serif', fontSize: 64, color: '#fff', letterSpacing: 8,
        opacity: clamp(f / 3) * clamp((at('l2') - f) / 6), textShadow: '0 4px 20px #000' }}>PICK A DOOR <span style={{ color: '#ff2b45' }}>· ONLY ONE IS SAFE</span></div>}
      <Timer f={f} from={wordAt('l5', 'ten')} />
      <Tag f={f} from={wordAt('l6', 'one')} n={1} x={175} col="#1d6cff" />
      <Tag f={f} from={wordAt('l6', 'two')} n={2} x={540} col="#f2f2f2" txtCol="#111" />
      <Tag f={f} from={wordAt('l6', 'three')} n={3} x={905} col="#e0203c" />
      <Caption f={f} />
    </AbsoluteFill>
  );
};
