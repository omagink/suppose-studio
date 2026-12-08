// UNKNOWN NUMBER - Part 1 (test). First-person, toon-shaded horror in a dark school hallway.
import React, { useMemo } from 'react';
import { AbsoluteFill, useCurrentFrame, useVideoConfig, interpolate, Easing } from 'remotion';
import { ThreeCanvas } from '@remotion/three';
import { useThree } from '@react-three/fiber';
import * as THREE from 'three';
import T from './timeline.json';

const FPS = 30;
const L = (id: string) => (T.lines as any[]).find((l) => l.id === id);
const at = (id: string, k = 0) => Math.round((L(id).start + k) * FPS);
const wordAt = (id: string, w: string) => {
  const l = L(id); const x = (l.words as any[]).find((q) => q.w.toLowerCase().replace(/[^a-z0-9]/g, '') === w);
  return Math.round((x ? x.s : l.start) * FPS);
};
const clamp = (x: number, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const n1 = (t: number, s = 0) => Math.sin(t * 1.7 + s) * 0.6 + Math.sin(t * 3.1 + s * 2) * 0.3 + Math.sin(t * 7.3 + s) * 0.1;

/* ---------- toon material + outline ---------- */
export const grad = (() => {
  const d = new Uint8Array([40, 110, 255]);
  const t = new THREE.DataTexture(d, 3, 1, THREE.RedFormat); t.minFilter = THREE.NearestFilter; t.magFilter = THREE.NearestFilter; t.needsUpdate = true; return t;
})();
export const Toon: React.FC<{ pos: [number, number, number]; size: [number, number, number]; color: string; emissive?: string; ei?: number; rot?: [number, number, number]; outline?: number }> =
  ({ pos, size, color, emissive, ei = 0, rot = [0, 0, 0], outline = 0.035 }) => (
  <group position={pos} rotation={rot}>
    <mesh><boxGeometry args={size} /><meshToonMaterial color={color} gradientMap={grad} emissive={emissive ?? '#000'} emissiveIntensity={ei} /></mesh>
    {outline > 0 && <mesh scale={[1 + outline / size[0] * 2, 1 + outline / size[1] * 2, 1 + outline / size[2] * 2]}><boxGeometry args={size} /><meshBasicMaterial color="#05050a" side={THREE.BackSide} /></mesh>}
  </group>
);

/* ---------- light schedule: far lights die first, racing toward you ---------- */
const NL = 9, LZ = (i: number) => -3 - i * 4.2; // i=0 nearest
const lightOn = (i: number, f: number) => {
  const killAt = 4 + (NL - 1 - i) * 7;           // far end first
  if (f < killAt) return 1 - (f >= killAt - 3 ? ((f % 2) ? 0.85 : 0) : 0);
  return 0;
};

/* ---------- the figure ---------- */
export const Figure: React.FC<{ z: number; x?: number; vis: number; f: number }> = ({ z, x = 0.15, vis, f }) => {
  if (vis <= 0) return null;
  const C = '#050507', sway = Math.sin(f * 0.07) * 0.03;
  const twitch = (Math.sin(f * 12.9898) * 43758.5453) % 1 > 0.82 ? 0.35 : 0;   // sudden head snaps
  const M = ({ p, sz, r = [0, 0, 0] }: any) => <mesh position={p} rotation={r}><boxGeometry args={sz} /><meshBasicMaterial color={C} /></mesh>;
  const Claw = ({ side }: { side: number }) => (
    <group position={[side * 0.36, 0.2, 0.02]}>
      {[-1, 0, 1].map((k) => <mesh key={k} position={[side * 0.02 + k * 0.035, -0.12, 0]} rotation={[0, 0, k * 0.25]}><coneGeometry args={[0.022, 0.26, 6]} /><meshBasicMaterial color={C} /></mesh>)}
    </group>
  );
  return (
    <group position={[x, 0, z]} rotation={[0, 0, sway]} scale={[1.05, 1.08, 1.05]}>
      <M p={[-0.1, 0.62, 0]} sz={[0.1, 1.25, 0.11]} r={[0, 0, 0.03]} /><M p={[0.1, 0.62, 0]} sz={[0.1, 1.25, 0.11]} r={[0, 0, -0.03]} />
      <M p={[0, 1.72, 0]} sz={[0.38, 1.05, 0.2]} />
      <M p={[0, 2.18, 0]} sz={[0.62, 0.12, 0.2]} />
      <M p={[-0.35, 1.32, 0]} sz={[0.07, 1.75, 0.08]} r={[0, 0, 0.05]} /><M p={[0.35, 1.32, 0]} sz={[0.07, 1.75, 0.08]} r={[0, 0, -0.05]} />
      <group position={[-0.03, 0.42, 0]}><Claw side={-1} /><Claw side={1} /></group>
      <M p={[0, 2.33, 0]} sz={[0.07, 0.18, 0.07]} />
      <group position={[0.04, 2.62, 0]} rotation={[0.1, 0, 0.35 + twitch]}>
        <mesh scale={[0.82, 1.25, 0.8]}><sphereGeometry args={[0.22, 18, 18]} /><meshBasicMaterial color={C} /></mesh>
        {[-0.075, 0.075].map((ex) => <mesh key={ex} position={[ex, 0.07, 0.165]} scale={[1, 1.4, 1]}><sphereGeometry args={[0.028, 10, 10]} /><meshBasicMaterial color="#ff3030" /></mesh>)}
        {/* jagged grin */}
        {Array.from({ length: 9 }, (_, i) => { const u = (i - 4) / 4; return (
          <mesh key={i} position={[u * 0.13, -0.1 - Math.abs(u) * -0.04, 0.17 - Math.abs(u) * 0.02]} rotation={[0, 0, Math.PI]}>
            <coneGeometry args={[0.016, 0.07, 4]} /><meshBasicMaterial color="#f4f0e0" />
          </mesh>); })}
      </group>
    </group>
  );
};

const Scene: React.FC = () => {
  const f = useCurrentFrame();
  const t = f / FPS;
  const fl2 = at('l2'), fl3 = at('l3'), fl4 = at('l4'), fl6 = at('l6'), fl7 = at('l7');
  const dark = f >= 4 + NL * 7 ? 1 : 0;
  // camera: running forward in the opening, freezes as lights die, flinch at the whisper, pans at the choice
  const run = interpolate(f, [0, 40, 70], [0, 3.2, 3.6], { extrapolateRight: 'clamp', easing: Easing.out(Easing.quad) });
  const bob = f < 60 ? Math.sin(f * 0.55) * 0.07 : 0;
  const flinch = interpolate(f, [fl4, fl4 + 6, fl4 + 30], [0, 1, 0.3], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' });
  const look = interpolate(f, [at('l5') + 10, at('l5') + 40, fl6 + 30, fl7, fl7 + 25], [0, -0.42, -0.42, -0.42, -0.15], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: Easing.inOut(Easing.cubic) });
  const shake = 0.012 + flinch * 0.04 + (f < 60 ? 0.02 : 0);
  const cam = useThree((st) => st.camera) as THREE.PerspectiveCamera;
  cam.fov = 92 - 22 * interpolate(f, [8, 14, 30, 38], [0, 1, 1, 0], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' }); cam.near = 0.05; cam.far = 80; cam.aspect = 1080 / 1920; cam.rotation.order = 'YXZ'; cam.updateProjectionMatrix();
  cam.position.set(n1(t * 2, 1) * shake * 2, 1.62 + bob + n1(t * 2.3, 2) * shake, -run);
  cam.rotation.set(n1(t * 1.6, 3) * shake + (flinch * -0.04), look + n1(t * 1.3, 4) * shake, n1(t * 1.1, 5) * shake * 0.8 + 0.04 * Math.sin(f * 0.06));

  // figure: glimpsed at the far end while the last lights die, gone in the dark
  const figKill = 4 + (NL - 1 - 2) * 7; // the light it stands under
  const figVis = f < figKill ? 1 : 0;
  // after the blackout: seen only in red flickers, a little closer each time, gone when Rule 1 lands
  const redOn = Math.sin(f * 0.9) + Math.sin(f * 0.37) > -0.6;
  const appr = [[fl2 - 4, -19], [fl2 + 22, -15], [fl2 + 48, -11.5], [fl3 - 6, -8.5], [fl3 + 10, -6.2]];
  let az = 0; for (const [s0, zz] of appr) if (f >= s0) az = zz;
  const apprVis = f >= appr[0][0] && f < fl3 + 22 && redOn ? 1 : 0;
  const lockerOpen = interpolate(f, [at('l5'), at('l6') + 20], [0.05, 1.25], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: Easing.inOut(Easing.quad) });
  // phone glow on the hallway once the buzz arrives
  const phone = f >= fl2 ? 1 : 0;
  // exit sign flicker
  const exitI = 2.2 + (Math.sin(f * 0.9) > 0.85 ? -1.6 : 0);
  return (
    <>
      <ambientLight intensity={0.12 + 0.21 * (1 - dark)} color="#7f8bb0" />
      {dark > 0 && [-6, -16, -27].map((z, i) => <group key={z}>
        <Toon pos={[1.9, 2.9, z]} size={[0.18, 0.18, 0.18]} color="#400" emissive="#ff1a1a" ei={redOn ? 1.4 : 0.15} outline={0.01} />
        <pointLight position={[1.5, 2.7, z]} intensity={redOn ? 7 : 0.6} distance={10} decay={1.5} color="#ff2a2a" />
      </group>)}
      <fog attach="fog" args={['#05060a', 4, dark ? 50 : 38]} />
      <color attach="background" args={['#020205']} />
      {/* floor / ceiling / walls */}
      <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, 0, -18]}><planeGeometry args={[4.4, 50]} /><meshToonMaterial color="#5d5a52" gradientMap={grad} /></mesh>
      {Array.from({ length: 24 }, (_, i) => <mesh key={i} rotation={[-Math.PI / 2, 0, 0]} position={[0, 0.003, -1 - i * 2]}><planeGeometry args={[4.4, 0.04]} /><meshBasicMaterial color="#2b2924" /></mesh>)}
      <mesh rotation={[Math.PI / 2, 0, 0]} position={[0, 3.2, -18]}><planeGeometry args={[4.4, 50]} /><meshToonMaterial color="#3a3c44" gradientMap={grad} /></mesh>
      <mesh rotation={[0, Math.PI / 2, 0]} position={[-2.2, 1.6, -18]}><planeGeometry args={[50, 3.2]} /><meshToonMaterial color="#6b7f7a" gradientMap={grad} /></mesh>
      <mesh rotation={[0, -Math.PI / 2, 0]} position={[2.2, 1.6, -18]}><planeGeometry args={[50, 3.2]} /><meshToonMaterial color="#6b7f7a" gradientMap={grad} /></mesh>
      {/* lockers */}
      {Array.from({ length: 26 }, (_, i) => [-1, 1].map((s) => (
        <group key={`${i}${s}`}>
          <Toon pos={[s * 2.0, 1.05, -1.2 - i * 1.55]} size={[0.38, 2.1, 0.7]} color={i % 7 === 3 ? '#7a2f2f' : '#2f5f6e'} />
          <Toon pos={[s * 1.8, 1.65, -1.2 - i * 1.55 + 0.2]} size={[0.02, 0.05, 0.22]} color="#c9d2d8" outline={0} />
        </group>
      )))}
      {/* the hiding locker right next to you (right side, slightly open) */}
      <group position={[1.81, 0, -8.27]} rotation={[0, -lockerOpen, 0]}><Toon pos={[0, 1.05, -0.33]} size={[0.05, 2.0, 0.66]} color="#2f5f6e" /></group>
      <mesh position={[1.99, 1.05, -8.6]}><boxGeometry args={[0.02, 1.9, 0.6]} /><meshBasicMaterial color="#000" /></mesh>
      {/* ceiling lights */}
      {Array.from({ length: NL }, (_, i) => {
        const on = lightOn(i, f);
        return (
          <group key={i}>
            <Toon pos={[0, 3.12, LZ(i)]} size={[0.5, 0.08, 1.6]} color={on ? '#fffbe8' : '#1a1a20'} emissive="#fff3c8" ei={on ? 1.6 : 0} outline={0.02} />
            {on > 0 && <pointLight position={[0, 2.8, LZ(i)]} intensity={on * 9} distance={7.5} decay={1.6} color="#ffe9b8" />}
          </group>
        );
      })}
      {/* exit door at the far end */}
      <Toon pos={[0, 1.15, -39]} size={[1.5, 2.3, 0.12]} color="#3d2e24" />
      <Toon pos={[0, 2.55, -38.9]} size={[0.8, 0.28, 0.08]} color="#0c3" emissive="#1aff6a" ei={exitI} outline={0.015} />
      <pointLight position={[0, 2.4, -38]} intensity={dark ? 6 : 1} distance={10} color="#3dff88" />
      <Toon pos={[0, 1.15, -38.92]} size={[1.2, 2.0, 0.04]} color="#123" emissive="#1aff6a" ei={f >= fl7 ? 0.35 + 0.15 * Math.sin(f * 0.3) : 0} outline={0} />
      <Figure z={LZ(2) - 0.5} vis={figVis} f={f} />
      <Figure z={az} x={0.0} vis={apprVis} f={f} />
      {apprVis > 0 && <pointLight position={[0, 1.8, az - 1.6]} intensity={14} distance={6} decay={1.4} color="#ff1e2e" />}
      {/* cold phone glow on your hands */}
      {phone > 0 && <pointLight position={[0.15, 1.2, -run - 0.4]} intensity={6 + Math.sin(f * 0.3) * 0.4} distance={7} color="#8fb4ff" />}
    </>
  );
};

/* ---------- 2D overlay pieces ---------- */
const Notif: React.FC<{ f: number; from: number; title: string; body: string; y: number }> = ({ f, from, title, body, y }) => {
  if (f < from) return null;
  const p = interpolate(f, [from, from + 7], [0, 1], { extrapolateRight: 'clamp', easing: Easing.out(Easing.back(1.6)) });
  const shake = f < from + 12 ? Math.sin(f * 2.2) * 6 * (1 - (f - from) / 12) : 0;
  return (
    <div style={{ position: 'absolute', left: 60, right: 60, top: y, transform: `translate(${shake}px, ${(1 - p) * -160}px) scale(${0.9 + 0.1 * p})`, opacity: clamp(p * 1.5),
      background: 'rgba(245,245,248,0.96)', borderRadius: 34, padding: '26px 34px', boxShadow: '0 20px 60px rgba(0,0,0,0.6)', fontFamily: 'Inter, Helvetica, Arial, sans-serif' }}>
      <div style={{ display: 'flex', alignItems: 'center', gap: 14, fontSize: 26, color: '#555', fontWeight: 700, letterSpacing: 1 }}>
        <div style={{ width: 40, height: 40, borderRadius: 10, background: '#111', color: '#fff', display: 'flex', alignItems: 'center', justifyContent: 'center', fontSize: 22 }}>?</div>
        UNKNOWN NUMBER <span style={{ marginLeft: 'auto', fontWeight: 500 }}>now</span>
      </div>
      <div style={{ marginTop: 12, fontSize: 46, fontWeight: 900, color: '#111', lineHeight: 1.15 }}><span style={{ color: '#d1122e' }}>{title}</span> {body}</div>
    </div>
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
    <div style={{ position: 'absolute', top: 1180, width: '100%', textAlign: 'center', fontFamily: 'Anton, Impact, Arial Black, sans-serif', fontSize: 92, fontWeight: 900, letterSpacing: 1,
      color: '#fff', textShadow: '0 0 0 #000, 5px 5px 0 #000, -3px -3px 0 #000, 3px -3px 0 #000, -3px 3px 0 #000, 0 10px 30px rgba(0,0,0,0.8)', textTransform: 'uppercase' }}>
      {grp.map((w: any, k: number) => <span key={k} style={{ color: g0 + k === i ? '#ff2b45' : '#fff', margin: '0 12px', display: 'inline-block', transform: g0 + k === i ? 'scale(1.1)' : 'none' }}>{w.w.replace(/[.,]/g, '')}</span>)}
    </div>
  );
};

const Hand: React.FC<{ f: number; from: number; to: number }> = ({ f, from, to }) => {
  if (f < from || f > to + 12) return null;
  const inP = interpolate(f, [from, from + 40], [0, 1], { extrapolateRight: 'clamp', easing: Easing.out(Easing.cubic) });
  const out = interpolate(f, [to, to + 6], [0, 1], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: Easing.in(Easing.quad) });
  const x = 1080 - 430 * inP + 600 * out, tw = Math.sin(f * 0.6) * 1.5;
  return (
    <svg width={1080} height={1920} style={{ position: 'absolute', left: 0, top: 0 }}>
      <g transform={`translate(${x} 980) rotate(${-12 + tw})`}>
        <path d="M 600 60 L 120 40 Q 60 38 40 10 L -10 -70 Q -20 -86 -6 -90 Q 8 -92 18 -76 L 60 -20 L 30 -120 Q 26 -140 42 -142 Q 58 -144 62 -126 L 92 -24 L 96 -140 Q 98 -160 114 -158 Q 128 -156 128 -138 L 126 -22 L 160 -118 Q 168 -134 182 -128 Q 194 -122 188 -106 L 158 4 L 600 0 Z" fill="#120709" stroke="#ff2b45" strokeWidth={4} strokeLinejoin="round" />
        {[[-6,-90],[42,-142],[114,-158],[182,-128]].map(([cx, cy], k) => <path key={k} d={`M ${cx} ${cy} l ${-6 - k} ${-38} l 12 ${30}`} fill="#d8d2c0" />)}
      </g>
    </svg>
  );
};

const Tag: React.FC<{ f: number; from: number; n: number; text: string; x: number; y: number; col: string }> = ({ f, from, n, text, x, y, col }) => {
  if (f < from) return null;
  const p = interpolate(f, [from, from + 8], [0, 1], { extrapolateRight: 'clamp', easing: Easing.out(Easing.back(2)) });
  return (
    <div style={{ position: 'absolute', left: x, top: y, transform: `translate(-50%,-50%) scale(${p})`, display: 'flex', alignItems: 'center', gap: 12, background: '#fff', borderRadius: 18,
      padding: '12px 24px 12px 12px', fontFamily: 'Inter, Arial, sans-serif', fontWeight: 900, fontSize: 40, color: '#111', boxShadow: '0 10px 30px rgba(0,0,0,0.6)', border: `5px solid ${col}` }}>
      <div style={{ width: 52, height: 52, borderRadius: 26, background: col, color: '#fff', display: 'flex', alignItems: 'center', justifyContent: 'center' }}>{n}</div>{text}
    </div>
  );
};

export const Hall: React.FC = () => {
  const f = useCurrentFrame();
  const { width, height } = useVideoConfig();
  const fl2 = at('l2'), fl3 = at('l3'), fl4 = at('l4'), fl5 = at('l5'), fl7 = at('l7');
  // each light death = a white pop; the final blackout = hard cut to black
  const lastKill = 4 + NL * 7;
  const pop = Array.from({ length: NL }, (_, i) => 4 + (NL - 1 - i) * 7).some((k) => f >= k && f < k + 2) ? 0.18 : 0;
  const black = f >= lastKill - 2 && f < lastKill + 8 ? 1 : 0;
  const whisper = wordAt('l4', 'name');
  const red = interpolate(f, [whisper, whisper + 4, whisper + 30], [0, 0.35, 0], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' });
  return (
    <AbsoluteFill style={{ background: '#000' }}>
      <ThreeCanvas width={width} height={height} gl={{ antialias: true }}>
        <Scene />
      </ThreeCanvas>
      {/* fisheye vignette + grain */}
      <AbsoluteFill style={{ background: 'radial-gradient(ellipse 75% 60% at 50% 45%, rgba(0,0,0,0) 45%, rgba(0,0,0,0.85) 100%)' }} />
      <AbsoluteFill style={{ background: '#fff', opacity: pop }} />
      <AbsoluteFill style={{ background: '#000', opacity: black }} />
      <AbsoluteFill style={{ background: '#b0001a', opacity: red, mixBlendMode: 'multiply' }} />
      {/* hook title in the first 3 seconds */}
      {f < 75 && <div style={{ position: 'absolute', top: 250, width: '100%', textAlign: 'center', fontFamily: 'Anton, Impact, sans-serif', fontSize: 60, color: '#fff', letterSpacing: 6,
        opacity: clamp((f - 2) / 4) * clamp((75 - f) / 8), textShadow: '0 4px 20px #000' }}>UNKNOWN NUMBER <span style={{ color: '#ff2b45' }}>· PART 1</span></div>}
      <Notif f={f} from={wordAt('l2', 'buzzes')} title="RULE 1:" body="Don't turn around." y={170} />
      {f >= fl5 && <Notif f={f} from={fl5} title="RULE 2:" body="If it says your name, do not answer." y={430} />}
      <Tag f={f} from={wordAt('l7', 'one')} n={1} text="RUN" x={400} y={830} col="#1d6cff" />
      <Tag f={f} from={wordAt('l7', 'two')} n={2} text="HIDE" x={900} y={1000} col="#e0203c" />
      <Hand f={f} from={wordAt('l4', 'something')} to={at('l5') - 4} />
      <Caption f={f} />
    </AbsoluteFill>
  );
};
