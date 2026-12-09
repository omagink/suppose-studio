// UNKNOWN NUMBER - Part 2. Two-layer build: a 4-5 s reveal per Part 1 vote (RUN / HIDE) + one shared body.
// Body is location-free (only your phone and the dark), so it follows either reveal.
import React from 'react';
import { AbsoluteFill, useCurrentFrame, useVideoConfig, interpolate, Easing } from 'remotion';
import { ThreeCanvas } from '@remotion/three';
import { useThree } from '@react-three/fiber';
import * as THREE from 'three';
import { Toon, Figure, grad } from './Hall';
import TA from './h2a_timeline.json';
import TB from './h2b_timeline.json';
import TBody from './h2body_timeline.json';

const FPS = 30;
const EO = { extrapolateLeft: 'clamp' as const, extrapolateRight: 'clamp' as const };
const clamp = (x: number, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const n1 = (t: number, s = 0) => Math.sin(t * 1.7 + s) * 0.6 + Math.sin(t * 3.1 + s * 2) * 0.3 + Math.sin(t * 7.3 + s) * 0.1;
type TL = { duration: number; lines: { id: string; start: number; end: number; words: { w: string; s: number; e: number }[] }[] };
const wordAt = (T: TL, id: string, w: string, nth = 0) => {
  const l = T.lines.find((q) => q.id === id)!;
  const xs = l.words.filter((q) => q.w.toLowerCase().replace(/[^a-z0-9]/g, '') === w);
  const x = xs[nth] ?? xs[0];
  return Math.round((x ? x.s : l.start) * FPS);
};
const lineAt = (T: TL, id: string) => Math.round(T.lines.find((q) => q.id === id)!.start * FPS);

const Caption: React.FC<{ T: TL; f: number; top?: number }> = ({ T, f, top = 1330 }) => {
  const t = f / FPS;
  const words = T.lines.flatMap((l) => l.words);
  const i = words.findIndex((w, k) => t >= w.s && t < (words[k + 1]?.s ?? w.e + 0.4));
  if (i < 0) return null;
  const groups: number[][] = []; let cur: number[] = [];
  words.forEach((w, k) => { cur.push(k); if (cur.length === 3 || /[.,!?]$/.test(w.w)) { groups.push(cur); cur = []; } }); if (cur.length) groups.push(cur);
  const gi = groups.find((g) => g.includes(i))!; const g0 = gi[0];
  return (
    <div style={{ position: 'absolute', top, width: '100%', textAlign: 'center', fontFamily: 'Anton, Impact, Arial Black, sans-serif', fontSize: 94, letterSpacing: 1,
      color: '#fff', textShadow: '5px 5px 0 #000, -3px -3px 0 #000, 3px -3px 0 #000, -3px 3px 0 #000, 0 10px 30px rgba(0,0,0,0.85)', textTransform: 'uppercase' }}>
      {gi.map((k, j) => <span key={k} style={{ color: g0 + j === i ? '#ff2b45' : '#fff', margin: '0 12px', display: 'inline-block', transform: g0 + j === i ? 'scale(1.1)' : 'none' }}>{words[k].w.replace(/[.,?]/g, '')}</span>)}
    </div>
  );
};

/* ---------------- dark school hallway (all lights dead, red emergency lights) ---------------- */
const Hallway: React.FC<{ f: number; redOn: boolean; amb?: number }> = ({ f, redOn, amb = 0.1 }) => (
  <>
    <ambientLight intensity={amb} color="#7f8bb0" />
    <fog attach="fog" args={['#05060a', 3, 40]} />
    <color attach="background" args={['#020205']} />
    {[-6, -16, -27, -35].map((z) => <group key={z}>
      <Toon pos={[1.9, 2.9, z]} size={[0.18, 0.18, 0.18]} color="#400" emissive="#ff1a1a" ei={redOn ? 1.4 : 0.15} outline={0.01} />
      <pointLight position={[1.5, 2.7, z]} intensity={redOn ? 7 : 0.8} distance={10} decay={1.5} color="#ff2a2a" />
    </group>)}
    <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, 0, -18]}><planeGeometry args={[4.4, 50]} /><meshToonMaterial color="#5d5a52" gradientMap={grad} /></mesh>
    {Array.from({ length: 24 }, (_, i) => <mesh key={i} rotation={[-Math.PI / 2, 0, 0]} position={[0, 0.003, -1 - i * 2]}><planeGeometry args={[4.4, 0.04]} /><meshBasicMaterial color="#2b2924" /></mesh>)}
    <mesh rotation={[Math.PI / 2, 0, 0]} position={[0, 3.2, -18]}><planeGeometry args={[4.4, 50]} /><meshToonMaterial color="#3a3c44" gradientMap={grad} /></mesh>
    <mesh rotation={[0, Math.PI / 2, 0]} position={[-2.2, 1.6, -18]}><planeGeometry args={[50, 3.2]} /><meshToonMaterial color="#6b7f7a" gradientMap={grad} /></mesh>
    <mesh rotation={[0, -Math.PI / 2, 0]} position={[2.2, 1.6, -18]}><planeGeometry args={[50, 3.2]} /><meshToonMaterial color="#6b7f7a" gradientMap={grad} /></mesh>
    {Array.from({ length: 26 }, (_, i) => [-1, 1].map((s) => (
      <group key={`${i}${s}`}>
        <Toon pos={[s * 2.0, 1.05, -1.2 - i * 1.55]} size={[0.38, 2.1, 0.7]} color={i % 7 === 3 ? '#7a2f2f' : '#2f5f6e'} />
        <Toon pos={[s * 1.8, 1.65, -1.2 - i * 1.55 + 0.2]} size={[0.02, 0.05, 0.22]} color="#c9d2d8" outline={0} />
      </group>
    )))}
    {/* exit door */}
    <Toon pos={[0, 1.15, -39]} size={[1.5, 2.3, 0.12]} color="#3d2e24" />
    <Toon pos={[0, 2.55, -38.9]} size={[0.8, 0.28, 0.08]} color="#0c3" emissive="#1aff6a" ei={2.2 + (Math.sin(f * 0.9) > 0.85 ? -1.6 : 0)} outline={0.015} />
    <pointLight position={[0, 2.2, -37.6]} intensity={7} distance={9} color="#3dff88" />
    <Toon pos={[0, 1.05, -38.85]} size={[1.25, 0.08, 0.1]} color="#b8bcc0" outline={0.015} />
  </>
);

/* a heavy chain across the exit door, with a padlock */
const Chain: React.FC<{ f: number; rattle: number }> = ({ f, rattle }) => (
  <group position={[0, 1.15, -38.72]} rotation={[0, 0, Math.sin(f * 1.9) * 0.03 * rattle]}>
    {Array.from({ length: 15 }, (_, i) => { const x = -0.84 + i * 0.12; const sag = -0.12 * (1 - Math.pow((x / 0.84), 2));
      return <mesh key={i} position={[x, sag + Math.sin(f * 2.3 + i) * 0.012 * rattle, 0]} rotation={[i % 2 ? Math.PI / 2 : 0, 0, 0]}>
        <torusGeometry args={[0.055, 0.016, 6, 12]} /><meshToonMaterial color="#9aa0a6" gradientMap={grad} /></mesh>; })}
    <group position={[0.05, -0.24, 0.03]} rotation={[0, 0, Math.sin(f * 1.4) * 0.2 * rattle]}>
      <Toon pos={[0, 0, 0]} size={[0.2, 0.2, 0.08]} color="#c8a24a" outline={0.012} />
      <mesh position={[0, 0.13, 0]}><torusGeometry args={[0.065, 0.016, 6, 12, Math.PI]} /><meshToonMaterial color="#9aa0a6" gradientMap={grad} /></mesh>
    </group>
  </group>
);

const RunScene: React.FC = () => {
  const f = useCurrentFrame(); const t = f / FPS;
  const ch = wordAt(TA as TL, 'ra', 'chained');
  const end = Math.round((TA as TL).lines[0].end * FPS);
  const z = interpolate(f, [0, ch - 6], [-6, -36.3], { ...EO, easing: Easing.out(Easing.quad) });
  const running = f < ch - 6 ? 1 : 0;
  const impact = interpolate(f, [ch - 6, ch - 4, ch + 10], [0, 1, 0], EO);
  const turn = interpolate(f, [end + 6, end + 30], [0, Math.PI * 0.94], { ...EO, easing: Easing.inOut(Easing.cubic) });
  const redOn = Math.sin(f * 0.9) + Math.sin(f * 0.37) > -0.6;
  const cam = useThree((s) => s.camera) as THREE.PerspectiveCamera;
  const shake = 0.02 * running + impact * 0.06 + 0.008;
  cam.fov = 84 - 10 * impact; cam.near = 0.05; cam.far = 60; cam.aspect = 1080 / 1920; cam.rotation.order = 'YXZ'; cam.updateProjectionMatrix();
  cam.position.set(n1(t * 3, 1) * shake * 2, 1.6 + Math.sin(f * 0.9) * 0.09 * running + n1(t * 2, 2) * shake, z);
  cam.rotation.set(-0.03 + n1(t * 1.6, 3) * shake, turn + n1(t * 1.3, 4) * shake, n1(t * 1.1, 5) * shake + 0.05 * Math.sin(f * 0.45) * running);
  const behind = f >= end + 20;
  return (
    <>
      {/* 12-09 hook fix: frame 0 is bright (emergency lights slam on), then settles into the dark */}
      <Hallway f={f} redOn={redOn || f < 16} amb={interpolate(f, [0, 22], [0.75, 0.16], EO)} />
      {f < 24 && <pointLight position={[0, 2.6, z - 4]} intensity={interpolate(f, [0, 24], [22, 0], EO)} distance={16} decay={1.2} color="#ff3a3a" />}
      <Chain f={f} rattle={f >= ch - 6 ? 1 : 0} />
      {/* when you turn around: it is standing in the hallway behind you */}
      <Figure z={-27} x={0} vis={behind && redOn ? 1 : 0} f={f} />
      {behind && redOn && <pointLight position={[0, 1.8, -25.5]} intensity={14} distance={6} decay={1.4} color="#ff1e2e" />}
    </>
  );
};

export const H2Run: React.FC = () => {
  const f = useCurrentFrame(); const { width, height } = useVideoConfig();
  const ch = wordAt(TA as TL, 'ra', 'chained');
  const flash = interpolate(f, [ch - 7, ch - 6, ch - 5, ch - 2], [0, 0.12, 0.12, 0], EO) + interpolate(f, [0, 5], [0.18, 0], EO);
  // zoom punch on frame 0, and a second smaller punch when you hit the chained door
  const punch = interpolate(f, [0, 9], [1.22, 1], { ...EO, easing: Easing.out(Easing.cubic) }) + interpolate(f, [ch - 6, ch - 4, ch + 8], [0, 0.07, 0], EO);
  const endF = Math.round((TA as TL).lines[0].end * FPS);
  return (
    <AbsoluteFill style={{ background: '#000' }}>
      <AbsoluteFill style={{ transform: `scale(${punch})` }}>
        <ThreeCanvas width={width} height={height} gl={{ antialias: true }}><RunScene /></ThreeCanvas>
      </AbsoluteFill>
      <AbsoluteFill style={{ background: 'radial-gradient(ellipse 75% 60% at 50% 45%, rgba(0,0,0,0) 45%, rgba(0,0,0,0.85) 100%)' }} />
      <AbsoluteFill style={{ background: '#fff', opacity: flash }} />
      <Pill f={f} text="YOU CHOSE: 1 RUN" col="#1d6cff" />
      <Stakes f={f} a={1} b={ch - 6} text={<>40 STEPS TO THE <span style={{ color: '#3dff88' }}>EXIT</span></>} />
      <Stakes f={f} a={ch - 6} b={endF + 14} text={<span style={{ color: '#ff2b45' }}>IT'S CHAINED.</span>} big />
      <Caption T={TA as TL} f={f} />
    </AbsoluteFill>
  );
};

/* ---------------- HIDE: through the locker vents, it walks past... then stops ---------------- */
const HideScene: React.FC = () => {
  const f = useCurrentFrame(); const t = f / FPS;
  const stop = wordAt(TB as TL, 'rb', 'stopped');
  const fz = interpolate(f, [0, stop - 4], [-6.9, -8.6], { ...EO, easing: Easing.inOut(Easing.sin) });
  const redOn = Math.sin(f * 0.9) + Math.sin(f * 0.37) > -0.9;
  const cam = useThree((s) => s.camera) as THREE.PerspectiveCamera;
  const lean = interpolate(f, [stop, stop + 30], [0, 0.35], { ...EO, easing: Easing.inOut(Easing.cubic) });
  cam.fov = 62 - 10 * lean; cam.near = 0.05; cam.far = 60; cam.aspect = 1080 / 1920; cam.rotation.order = 'YXZ'; cam.updateProjectionMatrix();
  cam.position.set(1.7 - lean * 0.6, 1.55 + n1(t, 2) * 0.006, -8.6);
  cam.rotation.set(0.27 + n1(t * 1.3, 3) * 0.006, Math.PI / 2 + n1(t, 4) * 0.008, n1(t * 0.9, 5) * 0.004);
  return (
    <>
      <Hallway f={f} redOn={redOn} />
      <group position={[-1.65, 0, fz]} rotation={[0, interpolate(f, [stop + 2, stop + 22], [Math.PI, Math.PI / 2], { ...EO, easing: Easing.inOut(Easing.cubic) }), 0]}>
        <Figure z={0} x={0} vis={1} f={f} />
      </group>
      <pointLight position={[0.3, 2.3, fz]} intensity={9} distance={5} decay={1.3} color="#ff2a2a" />
    </>
  );
};

/* the vent slats: you see the hallway only through four thin horizontal gaps */
const Vents: React.FC = () => {
  const gaps = [560, 690, 820, 950, 1080];
  return (
    <svg width={1080} height={1920} style={{ position: 'absolute', left: 0, top: 0 }}>
      <defs><mask id="v"><rect width="1080" height="1920" fill="white" />{gaps.map((y) => <rect key={y} x={150} y={y} width={780} height={96} rx={22} fill="black" />)}</mask>
        <linearGradient id="metal" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#0f1d22" /><stop offset="1" stopColor="#04080a" /></linearGradient></defs>
      <rect width="1080" height="1920" fill="url(#metal)" mask="url(#v)" />
      {gaps.map((y) => <rect key={y} x={150} y={y + 92} width={780} height={6} rx={3} fill="#3c6573" />)}
      {[[90, 300], [990, 300], [90, 1500], [990, 1500]].map(([x, y], k) => <circle key={k} cx={x} cy={y} r={12} fill="#1c2b31" stroke="#35525c" strokeWidth={3} />)}
      <path d="M 200 1350 l 240 -30 M 640 1420 l 180 40 M 260 380 l 120 -20" stroke="#24353b" strokeWidth={4} />
      <rect x={120} y={530} width={840} height={680} rx={30} fill="none" stroke="#3c6573" strokeWidth={6} />
    </svg>
  );
};

export const H2Hide: React.FC = () => {
  const f = useCurrentFrame(); const { width, height } = useVideoConfig();
  const stop = wordAt(TB as TL, 'rb', 'stopped');
  const red = interpolate(f, [stop, stop + 4, stop + 28], [0, 0.3, 0.12], EO);
  return (
    <AbsoluteFill style={{ background: '#000' }}>
      <ThreeCanvas width={width} height={height} gl={{ antialias: true }}><HideScene /></ThreeCanvas>
      <AbsoluteFill style={{ background: '#b0001a', opacity: red, mixBlendMode: 'multiply' }} />
      <Vents />
      <Pill f={f} text="YOU CHOSE: 2 HIDE" col="#e0203c" />
      <Caption T={TB as TL} f={f} />
    </AbsoluteFill>
  );
};

const Stakes: React.FC<{ f: number; a: number; b: number; text: React.ReactNode; big?: boolean }> = ({ f, a, b, text, big }) => {
  if (f < a || f >= b) return null;
  const p = interpolate(f, [a, a + 6], [1.45, 1], { ...EO, easing: Easing.out(Easing.back(1.6)) });
  const o = interpolate(f, [a, a + 2, b - 5, b], [0, 1, 1, 0], EO);
  return (
    <div style={{ position: 'absolute', top: big ? 600 : 390, width: '100%', textAlign: 'center', opacity: o, transform: `scale(${p})`, fontFamily: 'Anton, Impact, Arial Black, sans-serif',
      fontSize: big ? 150 : 112, lineHeight: 1.05, color: '#fff', letterSpacing: 2, textShadow: '6px 6px 0 #000, -4px -4px 0 #000, 4px -4px 0 #000, -4px 4px 0 #000, 0 14px 40px rgba(0,0,0,0.9)' }}>{text}</div>
  );
};

const Pill: React.FC<{ f: number; text: string; col: string }> = ({ f, text, col }) => {
  const p = interpolate(f, [0, 6], [0.6, 1], { ...EO, easing: Easing.out(Easing.back(2)) });
  return (
    <div style={{ position: 'absolute', top: 260, left: '50%', transform: `translate(-50%,0) scale(${p})`, background: col, color: '#fff', borderRadius: 50, padding: '12px 34px',
      fontFamily: 'Anton, Impact, sans-serif', fontSize: 58, letterSpacing: 3, border: '5px solid #fff', boxShadow: '0 10px 30px rgba(0,0,0,0.6)', whiteSpace: 'nowrap' }}>{text}</div>
  );
};

/* ---------------- BODY: only your phone and the dark ---------------- */

// 12-08 fix (body scored 89: "phone on black"): a dim school hallway behind the phone, lit only by the screen glow.
// One-point perspective, vanishing point above the phone, lockers on both walls; parallaxes with the phone zoom.
const VP = { x: 540, y: 560 };
const HallBG: React.FC<{ t: number; glow: number; zoom: number; sway: number; dark: number }> = ({ t, glow, zoom, sway, dark }) => {
  const k = 1 + (zoom - 1) * 0.35;
  const lockers = (side: number) => Array.from({ length: 14 }, (_, i) => {
    // depth slices: d=1 near, small = far
    const d0 = Math.pow(0.8, i), d1 = Math.pow(0.8, i + 1);
    const x0 = VP.x + side * 760 * d0, x1 = VP.x + side * 760 * d1;
    const top0 = VP.y - 900 * d0, top1 = VP.y - 900 * d1, bot0 = VP.y + 1500 * d0, bot1 = VP.y + 1500 * d1;
    const lt0 = VP.y - 520 * d0, lt1 = VP.y - 520 * d1, lb0 = VP.y + 900 * d0, lb1 = VP.y + 900 * d1;
    const shade = 0.55 + 0.45 * d0;
    return <g key={`${side}-${i}`}>
      <path d={`M ${x0} ${top0} L ${x1} ${top1} L ${x1} ${bot1} L ${x0} ${bot0} Z`} fill={`rgb(${Math.round(30 * shade)},${Math.round(38 * shade)},${Math.round(58 * shade)})`} />
      <path d={`M ${x0} ${lt0} L ${x1} ${lt1} L ${x1} ${lb1} L ${x0} ${lb0} Z`} fill={`rgb(${Math.round(44 * shade)},${Math.round(62 * shade)},${Math.round(96 * shade)})`} stroke="#0a0d16" strokeWidth={6 * d0 + 1} />
      {[0.25, 0.45, 0.65].map((v) => <line key={v} x1={x0 + (x1 - x0) * 0.15} x2={x0 + (x1 - x0) * 0.6} y1={lt0 + (lb0 - lt0) * v * 0.3 + (lt1 - lt0) * 0.15} y2={lt0 + (lb0 - lt0) * v * 0.3 + (lt1 - lt0) * 0.6} stroke="#0c1020" strokeWidth={4 * d0 + 0.5} opacity={0.7} />)}
      <circle cx={x0 + (x1 - x0) * 0.8} cy={(lt0 + lb0) / 2 + (lt1 - lt0) * 0.8 * 0.5} r={7 * d0 + 1} fill="#8ea2cc" opacity={0.6} />
    </g>;
  });
  return (
    <svg width={1080} height={1920} style={{ position: 'absolute', left: 0, top: 0 }}>
      <defs>
        <radialGradient id="hlight" cx="50%" cy="54%" r="62%"><stop offset="0" stopColor="#fff" stopOpacity={1} /><stop offset="0.55" stopColor="#fff" stopOpacity={0.45} /><stop offset="1" stopColor="#fff" stopOpacity={0} /></radialGradient>
        <mask id="hmask"><rect width={1080} height={1920} fill="url(#hlight)" /></mask>
        <linearGradient id="hfloor" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#05060a" /><stop offset="1" stopColor="#2a3550" /></linearGradient>
      </defs>
      <g mask="url(#hmask)" opacity={(0.75 + 0.25 * glow) * dark}>
        <g transform={`translate(${540 + sway} 960) scale(${k}) translate(-540 -960)`}>
          <path d={`M ${VP.x - 760} 2060 L ${VP.x} ${VP.y} L ${VP.x + 760} 2060 Z`} fill="url(#hfloor)" />
          <path d={`M ${VP.x - 760} -340 L ${VP.x} ${VP.y} L ${VP.x + 760} -340 Z`} fill="#0b0e18" />
          {/* floor tile lines + the glossy reflection of your screen */}
          {Array.from({ length: 9 }, (_, i) => { const d = Math.pow(0.75, i); return <line key={i} x1={VP.x - 760 * d} x2={VP.x + 760 * d} y1={VP.y + 1500 * d} y2={VP.y + 1500 * d} stroke="#3c4a6c" strokeWidth={3 * d + 0.5} opacity={0.5} />; })}
          <ellipse cx={540} cy={1600} rx={260} ry={60} fill="#7f9cff" opacity={0.10 * glow} />
          {lockers(-1)}{lockers(1)}
          {/* ceiling lights, all dead */}
          {Array.from({ length: 6 }, (_, i) => { const d = Math.pow(0.7, i); return <rect key={i} x={VP.x - 130 * d} y={VP.y - 760 * d} width={260 * d} height={26 * d} rx={6 * d} fill="#1c2233" />; })}
          {/* the far end of the hall: pure black */}
          <rect x={VP.x - 46} y={VP.y - 60} width={92} height={150} fill="#000" />
        </g>
      </g>
    </svg>
  );
};

export const H2Body: React.FC = () => {
  const f = useCurrentFrame(); const t = f / FPS; const T = TBody as TL;
  const buzz = wordAt(T, 'b1', 'buzzes'), r3 = lineAt(T, 'b2'), b3 = lineAt(T, 'b3'), b4 = lineAt(T, 'b4'), b5 = lineAt(T, 'b5');
  const turns = wordAt(T, 'b4', 'turns');
  const one = wordAt(T, 'b5', 'one'), two = wordAt(T, 'b5', 'two'), cm = wordAt(T, 'b5', 'comment');
  // hand-held phone: breathing sway, a hard shake on every buzz
  const buzzShake = [0, buzz].some((b) => f >= b && f < b + 14) ? Math.sin(f * 3.3) * 9 : 0;
  const px = 540 + Math.sin(t * 1.1) * 10 + buzzShake, py = 1040 + Math.sin(t * 0.8) * 8;
  const rot = Math.sin(t * 0.7) * 1.2 + buzzShake * 0.15;
  const pin = interpolate(f, [0, 8], [1.25, 1], { ...EO, easing: Easing.out(Easing.cubic) });   // frame 1: the phone punches into view
  const ez = { ...EO, easing: Easing.inOut(Easing.cubic) };
  // camera beats: punch in on RULE 3, pull back into the dark on "only light in the building", push in as it turns
  const zoom = interpolate(f, [r3 - 2, r3 + 6, b3 - 4, b3 + 14, b4 + 10, turns, turns + 12, b5, b5 + 10], [1.15, 1.42, 1.42, 0.82, 0.82, 0.82, 1.0, 1.0, 1.12], ez);
  const glow = 0.85 + 0.15 * Math.sin(f * 0.21) + (f >= b3 && f < b3 + 50 ? 0.25 * Math.sin((f - b3) * 0.4) : 0);
  // the eyes: open far away during b4, then turn and grow toward you
  const eyeOpen = interpolate(f, [wordAt(T, 'b4', 'dark') - 2, wordAt(T, 'b4', 'dark') + 6], [0, 1], EO);
  const eyeTurn = interpolate(f, [turns, turns + 10], [0, 1], { ...EO, easing: Easing.out(Easing.cubic) });
  const eyeNear = interpolate(f, [turns, turns + 20, T.duration * FPS], [0, 0.45, 1], { ...EO, easing: Easing.inOut(Easing.quad) });
  const blink = (f % 70) > 66 ? 0.1 : 1;
  const eyeS = (0.45 + 1.25 * eyeNear), ex = 540 + (1 - eyeTurn) * 60, ey = 540 - eyeNear * 150;
  const motes = Array.from({ length: 26 }, (_, i) => {
    const a = (i * 137.5) % 360, r = 80 + (i * 53) % 330;
    return { x: 540 + Math.cos(a) * r + Math.sin(t * 0.6 + i) * 20, y: 900 + Math.sin(a) * r * 1.2 - ((t * 18 + i * 31) % 240), o: 0.25 + 0.3 * ((i * 7) % 3) / 2 };
  });
  const screen = f < buzz ? 'lock' : f < r3 ? 'notif' : f < b5 ? 'rule' : 'choice';
  return (
    <AbsoluteFill style={{ background: '#000' }}>
      {/* the light your screen throws into the dark */}
      <AbsoluteFill style={{ background: `radial-gradient(ellipse 52% 40% at 50% 54%, rgba(110,150,255,${0.32 * glow}) 0%, rgba(40,60,130,${0.14 * glow}) 45%, rgba(0,0,0,0) 75%)` }} />
      {/* faint floor line, so the dark has depth */}
      <AbsoluteFill style={{ background: `linear-gradient(180deg, rgba(0,0,0,0) 62%, rgba(60,70,100,${0.18 * glow}) 63%, rgba(0,0,0,0) 85%)` }} />
      <HallBG t={t} glow={glow} zoom={zoom} sway={Math.sin(t * 1.1) * -6} dark={interpolate(f, [0, 6], [0.6, 1], EO)} />
      <svg width={1080} height={1920} style={{ position: 'absolute', left: 0, top: 0 }}>
        <defs><filter id="bl" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="9" /></filter></defs>
        {motes.map((m, i) => <circle key={i} cx={m.x} cy={m.y} r={2.5} fill="#bcd0ff" opacity={m.o * glow} />)}
        {eyeOpen > 0 && <g transform={`translate(${ex} ${ey}) scale(${eyeS})`} opacity={eyeOpen * eyeNear * 0.95}>
          {/* the shape behind the eyes, rim-lit by your screen */}
          <path d="M -150 -40 Q -150 -190 0 -200 Q 150 -190 150 -40 Q 150 70 90 110 L 260 220 L 340 1700 L -340 1700 L -260 220 L -90 110 Q -150 70 -150 -40 Z" fill="#05060a" stroke="#5a78c8" strokeWidth={4} strokeOpacity={0.45 * glow} />
        </g>}
        {eyeOpen > 0 && <g transform={`translate(${ex} ${ey}) scale(${eyeS})`} opacity={eyeOpen}>
          {[-70, 70].map((dx) => <g key={dx}>
            <ellipse cx={dx} cy={0} rx={34} ry={22 * blink * eyeOpen} fill="#ff1a2a" filter="url(#bl)" opacity={0.9} />
            <ellipse cx={dx} cy={0} rx={20} ry={13 * blink * eyeOpen} fill="#ff4a4a" />
            <ellipse cx={dx + 4} cy={0} rx={5} ry={11 * blink * eyeOpen} fill="#200" />
          </g>)}
        </g>}
      </svg>
      {/* hand + phone */}
      <div style={{ position: 'absolute', left: px - 230, top: py - 400, width: 460, height: 860, transform: `rotate(${rot}deg) scale(${pin * zoom})`, transformOrigin: '50% 80%' }}>
        <svg width={460} height={1000} style={{ position: 'absolute', left: 0, top: 380 }}>
          <path d="M 40 300 Q 20 160 70 120 L 120 90 Q 150 80 170 120 L 175 250 L 300 250 L 330 120 Q 350 80 390 95 L 430 130 Q 460 170 440 320 L 420 620 L 60 620 Z" fill="#2a1d18" />
          <path d="M 40 300 Q 20 160 70 120 L 120 90 Q 150 80 170 120 L 175 250" fill="none" stroke="#4a342b" strokeWidth={5} />
        </svg>
        <div style={{ position: 'absolute', left: 30, top: 0, width: 400, height: 780, borderRadius: 56, background: '#0d0e12', border: '6px solid #2c2f36',
          boxShadow: `0 0 ${90 * glow}px rgba(120,160,255,${0.55 * glow})` }}>
          <div style={{ position: 'absolute', inset: 14, borderRadius: 44, overflow: 'hidden', background: screen === 'lock' || screen === 'notif' ? 'linear-gradient(160deg,#1b2850,#0b1022)' : '#0a0b10' }}>
            <div style={{ position: 'absolute', top: 18, left: 0, right: 0, display: 'flex', justifyContent: 'space-between', padding: '0 26px', fontFamily: 'Inter, Arial, sans-serif', fontWeight: 700, fontSize: 22, color: '#dfe6ff' }}>
              <span>3:33</span><span style={{ color: '#ff3b3b' }}>1%</span>
            </div>
            {(screen === 'lock' || screen === 'notif') && <div style={{ position: 'absolute', top: 70, width: '100%', textAlign: 'center', fontFamily: 'Inter, Arial, sans-serif', fontWeight: 300, fontSize: 104, color: '#e8eeff' }}>3:33</div>}
            {screen === 'notif' && <div style={{ position: 'absolute', top: 250, left: 16, right: 16, background: 'rgba(245,245,248,0.95)', borderRadius: 26, padding: '16px 18px',
              transform: `translateY(${interpolate(f, [buzz, buzz + 7], [-60, 0], { ...EO, easing: Easing.out(Easing.back(1.6)) })}px)`, fontFamily: 'Inter, Arial, sans-serif' }}>
              <div style={{ fontSize: 19, color: '#555', fontWeight: 800, letterSpacing: 1 }}>UNKNOWN NUMBER · now</div>
              <div style={{ fontSize: 30, color: '#111', fontWeight: 900, marginTop: 6 }}>New message</div>
            </div>}
            {screen === 'rule' && <div style={{ position: 'absolute', top: 120, left: 22, right: 22, fontFamily: 'Inter, Arial, sans-serif', fontWeight: 900, color: '#fff', textAlign: 'center' }}>
              <div style={{ fontSize: 26, color: '#9aa3b8', letterSpacing: 2 }}>UNKNOWN NUMBER</div>
              <div style={{ marginTop: 40, fontSize: 72, color: '#ff2b45', transform: `scale(${interpolate(f, [r3, r3 + 6], [1.4, 1], EO)})` }}>RULE 3</div>
              <div style={{ marginTop: 26, fontSize: 52, lineHeight: 1.15, opacity: clamp((f - wordAt(T, 'b2', 'it')) / 5) }}>It follows<br />the light.</div>
            </div>}
            {screen === 'choice' && <div style={{ position: 'absolute', top: 150, left: 24, right: 24, display: 'flex', flexDirection: 'column', gap: 28, fontFamily: 'Anton, Impact, sans-serif' }}>
              {[[one, '1', 'THROW IT', '#1d6cff'], [two, '2', 'TURN IT OFF', '#e0203c']].map(([at, n, txt, col]) => {
                const p = interpolate(f, [at as number, (at as number) + 8], [0, 1], { ...EO, easing: Easing.out(Easing.back(2)) });
                return <div key={n as string} style={{ transform: `scale(${p})`, display: 'flex', alignItems: 'center', gap: 16, background: '#fff', borderRadius: 24, padding: '14px 18px', border: `6px solid ${col}` }}>
                  <div style={{ width: 70, height: 70, borderRadius: 35, background: col as string, color: '#fff', fontSize: 52, display: 'flex', alignItems: 'center', justifyContent: 'center' }}>{n}</div>
                  <div style={{ fontSize: 46, color: '#111' }}>{txt}</div>
                </div>;
              })}
              <div style={{ textAlign: 'center', color: '#fff', fontSize: 40, letterSpacing: 2, opacity: clamp((f - cm) / 5) }}>COMMENT 1 OR 2</div>
            </div>}
          </div>
        </div>
      </div>
      <AbsoluteFill style={{ background: 'radial-gradient(ellipse 80% 65% at 50% 50%, rgba(0,0,0,0) 50%, rgba(0,0,0,0.75) 100%)' }} />
      <div style={{ position: 'absolute', top: 262, width: '100%', textAlign: 'center', fontFamily: 'Anton, Impact, sans-serif', fontSize: 54, color: '#fff', letterSpacing: 6, opacity: 0.92 * clamp((95 - f) / 8),
        textShadow: '0 4px 20px #000' }}>UNKNOWN NUMBER <span style={{ color: '#ff2b45' }}>· PART 2</span></div>
      <Caption T={T} f={f} top={1420} />
    </AbsoluteFill>
  );
};
