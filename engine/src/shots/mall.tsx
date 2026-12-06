// TOPIC: "What if you went to Spencer's with your parents?" – shots (generic mall gift shop, no real logos)
import React from 'react';
import { useCurrentFrame, interpolate, Easing, pop, clamp } from '../engine';
import { INK, W, FONT, FONT_HEAD } from '../theme';
import type { ShotProps } from '../types';
import { Stickman, solve } from '../components/Stickman';
import { walk, walkBob, idle, shrug, point } from '../components/poses';
import { Camera } from '../components/Camera';
import { Bubble, Tumbleweed } from '../components/Props';
import { ShopFront, wf, Shadow } from './common';

const FL = 1250;
const hip = (s: number, g = FL) => g - 158 * s;

// ---------- characters ----------
const Mom: React.FC<{ pose: any }> = ({ pose }) => {
  const g = solve(pose); const s = pose.s ?? 1;
  return (<g><Stickman pose={pose} />
    <circle cx={g.head[0] + (pose.flip ? 6 : -6) * s} cy={g.head[1] - 66 * s} r={22 * s} fill="#7b4a2d" stroke={INK} strokeWidth={5} />
    <path d={`M ${g.head[0] - 40 * s} ${g.head[1] - 28 * s} Q ${g.head[0]} ${g.head[1] - 74 * s} ${g.head[0] + 40 * s} ${g.head[1] - 28 * s}`} fill="none" stroke="#7b4a2d" strokeWidth={14 * s} strokeLinecap="round" /></g>);
};
const Dad: React.FC<{ pose: any; shades?: boolean }> = ({ pose, shades }) => {
  const g = solve(pose); const s = pose.s ?? 1; const fx = pose.flip ? -1 : 1;
  return (<g><Stickman pose={pose} />
    <path d={`M ${g.head[0] - 36 * s} ${g.head[1] - 36 * s} Q ${g.head[0]} ${g.head[1] - 72 * s} ${g.head[0] + 36 * s} ${g.head[1] - 36 * s}`} fill="#4a3a2a" stroke={INK} strokeWidth={5} />
    <path d={`M ${g.head[0] + fx * 6 * s - 20 * s} ${g.head[1] + 24 * s} q ${20 * s} ${10 * s} ${40 * s} 0`} stroke="#4a3a2a" strokeWidth={9 * s} strokeLinecap="round" fill="none" />
    {shades && <g transform={`translate(${g.head[0] + fx * 9 * s} ${g.head[1] - 2 * s}) scale(${s})`}><rect x={-34} y={-12} width={30} height={22} rx={8} fill="#111" stroke={INK} strokeWidth={4} /><rect x={4} y={-12} width={30} height={22} rx={8} fill="#111" stroke={INK} strokeWidth={4} /><path d="M -4 -4 h 8" stroke={INK} strokeWidth={4} /></g>}
  </g>);
};
const Kid = Stickman;

// ---------- backgrounds ----------
const MallBG: React.FC<{ scroll?: number }> = ({ scroll = 0 }) => {
  const shops = [['SHOES', '#7bc4ff'], ['PRETZELS', '#ffb86b'], ['GIFT SHOP', '#b58cff'], ['TOYS', '#ff8fa3'], ['PHONES', '#7be3a8'], ['SHOES', '#7bc4ff']];
  return (
    <g>
      <rect x={-400} y={-400} width={1880} height={1700} fill="#f3ead9" />
      <rect x={-400} y={-400} width={1880} height={600} fill="#cfe7ff" />
      {shops.map(([l, c], i) => { const x = ((i * 420 - scroll) % 2520 + 2520) % 2520 - 450; return <ShopFront key={i} x={x} y={FL - 30} w={340} h={460} color={c} label={l} />; })}
      <rect x={-400} y={FL - 36} width={1880} height={900} fill="#e9dcc4" />
      {Array.from({ length: 12 }, (_, i) => <path key={i} d={`M ${((i * 260 - scroll * 1.4) % 3120 + 3120) % 3120 - 500} ${FL - 36} l -120 700`} stroke="#d5c5a5" strokeWidth={4} />)}
      <rect x={-400} y={FL + 90} width={1880} height={5} fill="#d5c5a5" />
    </g>
  );
};
const StoreBG: React.FC<{ f?: number; glow?: number }> = ({ f = 0, glow = 1 }) => (
  <g>
    <rect x={-400} y={-400} width={1880} height={1700} fill="#2a1b4d" />
    <rect x={-400} y={FL - 30} width={1880} height={900} fill="#16102b" />
    <rect x={-400} y={FL - 36} width={1880} height={8} fill="#6b4fd1" />
    {[0, 1, 2].map((i) => <rect key={i} x={-400} y={560 + i * 190} width={1880} height={14} fill="#3d2a73" />)}
  </g>
);

const Shirt: React.FC<{ x: number; y: number; c: string; t: string; s?: number }> = ({ x, y, c, t, s = 1 }) => (
  <g transform={`translate(${x} ${y}) scale(${s})`}>
    <path d="M -50 -60 l 30 -12 q 20 18 40 0 l 30 12 l 22 36 l -26 12 l -10 -18 v 74 h -80 v -74 l -10 18 l -26 -12 z" fill={c} stroke={INK} strokeWidth={5} strokeLinejoin="round" />
    <text y={4} textAnchor="middle" fontFamily={FONT} fontWeight={700} fontSize={20} fill={INK}>{t}</text>
  </g>
);
const Lava: React.FC<{ x: number; y: number; f: number; c?: string; s?: number }> = ({ x, y, f, c = '#ff5ac8', s = 1 }) => (
  <g transform={`translate(${x} ${y}) scale(${s})`}>
    <path d="M -22 0 L -34 -130 Q 0 -160 34 -130 L 22 0 Z" fill="#3a2a66" stroke={INK} strokeWidth={5} opacity={0.9} />
    <path d="M -26 -8 L -30 -120 Q 0 -146 30 -120 L 26 -8 Z" fill="#ffe14d" opacity={0.35} />
    {[0, 1, 2].map((i) => <circle key={i} cx={Math.sin(f * 0.05 + i * 2) * 8} cy={-30 - ((f * 0.9 + i * 38) % 96)} r={14 - i * 2} fill={c} />)}
    <rect x={-40} y={-4} width={80} height={24} rx={6} fill="#9b7bff" stroke={INK} strokeWidth={5} />
  </g>
);

// ---------- 1. hook ----------
const AwkOpen: React.FC<{ f: number }> = ({ f }) => {
  if (f > 36) return null;
  const p = pop(f, 1), out = clamp((f - 26) / 8);
  return (
    <g opacity={1 - out}>
      <rect x={0} y={0} width={W} height={1920} fill="#1b1b2f" opacity={0.78 * (1 - out)} />
      <g transform={`translate(540 700) scale(${p * (1 + out * 0.4)}) rotate(-4)`}>
        <text y={-130} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={96} fill="#fff" stroke={INK} strokeWidth={16} paintOrder="stroke" strokeLinejoin="round">MALL TRIP +</text>
        <text y={0} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={118} fill="#ffe14d" stroke={INK} strokeWidth={18} paintOrder="stroke" strokeLinejoin="round">YOUR PARENTS</text>
        <text y={140} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={132} fill="#ff4d5e" stroke={INK} strokeWidth={18} paintOrder="stroke" strokeLinejoin="round">= DANGER</text>
      </g>
      <g transform={`translate(540 1010) scale(${pop(f, 10)})`}><rect x={-330} y={-44} width={660} height={88} rx={44} fill="#ff4d5e" stroke={INK} strokeWidth={7} /><text y={14} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={40} fill="#fff" letterSpacing={2}>WAIT FOR THE ENDING</text></g>
    </g>
  );
};
export const MallHook: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const dist = f * 5;
  const mk = (x: number, s: number, extra: any = {}) => ({ x, y: hip(s) + walkBob(dist + x) * 0.5, s, ...walk(dist + x * 0.7, 0.8), ...extra });
  return (
    <>
      <Camera keys={[{ f: 0, x: 540, y: 1040, z: 1.15 }, { f: d, x: 540, y: 1020, z: 1.35 }]} ease={Easing.quadInOut}>
        <MallBG scroll={f * 5} />
        <Shadow x={780} y={FL + 6} /><Shadow x={540} y={FL + 6} /><Shadow x={310} y={FL + 6} />
        <Dad pose={mk(780, 1.1, { expr: 'smug' })} />
        <Mom pose={mk(540, 1.1, { expr: 'happy' })} />
        <Kid pose={mk(310, 0.9, { expr: f > 40 ? 'worried' : 'neutral' })} />
      </Camera>
      <AwkOpen f={f} />
    </>
  );
};

// ---------- 2. mom picks the store ----------
export const MallDecide: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const dec = wf(cfg, 'decides'), sp = wf(cfg, "Spencer's");
  const dist = f * 4;
  const stop = f > dec;
  const walkp = (x: number, s: number) => stop ? idle(f + x) : walk(dist + x, 0.8);
  return (
    <Camera keys={[{ f: 0, x: 480, y: 1040, z: 1.25 }, { f: d, x: 560, y: 1020, z: 1.4 }]} ease={Easing.quadInOut}>
      <MallBG scroll={stop ? dec * 4 : f * 4} />
      <Shadow x={780} y={FL + 6} /><Shadow x={560} y={FL + 6} /><Shadow x={330} y={FL + 6} />
      <Dad pose={{ x: 780, y: hip(1.1), s: 1.1, ...walkp(780, 1.1), expr: 'smug' }} />
      <Mom pose={{ x: 560, y: hip(1.1), s: 1.1, ...walkp(560, 1.1), ...(stop ? point(88) : {}), expr: stop ? 'happy' : 'neutral' }} />
      <Kid pose={{ x: 330, y: hip(0.9), s: 0.9, ...walkp(330, 0.9), expr: f > sp ? 'shock' : 'neutral' }} />
      {stop && <g transform={`translate(${900 - 40} ${FL - 520}) scale(${pop(f, dec)})`}><path d="M -70 0 h 120 v -40 l 80 70 l -80 70 v -40 h -120 z" fill="#ffd84d" stroke={INK} strokeWidth={6} strokeLinejoin="round" /></g>}
    </Camera>
  );
};

// ---------- 3. inside: everything is fine ----------
export const MallFine: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const sh = wf(cfg, 'shirts'), lv = wf(cfg, 'lamps'), dc = wf(cfg, 'decorations');
  const k = { x: 300, y: hip(0.9), s: 0.9, ...idle(f), expr: 'happy' } as any;
  const bob = (a: number) => Math.sin(f * 0.3 + a) * 4;
  return (
    <Camera keys={[{ f: 0, x: 540, y: 1000, z: 1.2 }, { f: d, x: 560, y: 990, z: 1.35 }]} ease={Easing.quadInOut}>
      <StoreBG f={f} />
      <Shirt x={170} y={740} c="#ffd84d" t="LOL" s={1 + (f > sh && f < sh + 10 ? 0.15 : 0)} />
      <Shirt x={400} y={740} c="#7be3a8" t="NOPE" />
      <Shirt x={630} y={740} c="#ff8fa3" t="MEH" />
      <Lava x={880} y={700 + 0} f={f} s={1 + (f > lv && f < lv + 10 ? 0.15 : 0)} />
      <Lava x={170} y={930} f={f + 30} c="#4cd9ff" />
      <Lava x={600} y={930} f={f + 60} c="#7bff8f" />
      {/* decorations: disco ball, skull, cactus */}
      <g transform={`translate(430 ${960 + bob(0)})`}><circle r={44} fill="#c9d4ff" stroke={INK} strokeWidth={5} />{[-20, 0, 20].map((o) => <path key={o} d={`M ${o} -40 v 80`} stroke="#8aa0ff" strokeWidth={3} />)}</g>
      <g transform={`translate(860 ${940 + bob(2)})`}><circle r={40} fill="#f5f5f5" stroke={INK} strokeWidth={5} /><circle cx={-14} cy={-4} r={9} fill={INK} /><circle cx={14} cy={-4} r={9} fill={INK} /><path d="M -14 22 v 14 M 0 22 v 14 M 14 22 v 14" stroke={INK} strokeWidth={5} /></g>
      <Shadow x={300} y={FL + 6} />
      <Kid pose={k} />
      {f > dc && <g transform={`translate(540 ${FL - 100}) scale(${pop(f, dc)})`}><rect x={-180} y={-44} width={360} height={80} rx={40} fill="#4cd964" stroke={INK} strokeWidth={6} /><text y={14} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={44} fill="#fff" stroke={INK} strokeWidth={8} paintOrder="stroke">ALL GOOD</text></g>}
    </Camera>
  );
};

// ---------- 4. the ENTIRE store ----------
export const MallExplore: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const en = wf(cfg, 'ENTIRE') || wf(cfg, 'entire');
  const pan = interpolate(f, [0, d], [300, 1700], { easing: Easing.quadInOut });
  const mx = 360 + interpolate(f, [8, d], [0, 1500], { easing: Easing.quadInOut });
  const dist = mx * 1.0;
  return (
    <Camera keys={[{ f: 0, x: 400, y: 1010, z: 1.15 }, { f: d, x: 1500, y: 1010, z: 1.15 }]} ease={Easing.quadInOut}>
      <g>
        <rect x={-400} y={-400} width={3600} height={1700} fill="#2a1b4d" />
        <rect x={-400} y={FL - 30} width={3600} height={900} fill="#16102b" />
        {[0, 1, 2].map((i) => <rect key={i} x={-400} y={560 + i * 190} width={3600} height={14} fill="#3d2a73" />)}
        {Array.from({ length: 9 }, (_, i) => <g key={i}><Shirt x={150 + i * 320} y={740} c={['#ffd84d', '#7be3a8', '#ff8fa3'][i % 3]} t="?!" /><Lava x={290 + i * 320} y={940} f={f + i * 20} c={['#ff5ac8', '#4cd9ff', '#7bff8f'][i % 3]} /></g>)}
        {/* beaded curtain + sign (PG) */}
        <g transform="translate(2100 0)">
          <rect x={-120} y={560} width={240} height={FL - 590} fill="#7a2848" stroke={INK} strokeWidth={6} />
          {Array.from({ length: 10 }, (_, i) => <path key={i} d={`M ${-108 + i * 24} 570 v ${FL - 610}`} stroke="#ffb3c7" strokeWidth={5} strokeDasharray="10 8" />)}
          <g transform="translate(0 500)"><rect x={-110} y={-46} width={220} height={92} rx={14} fill="#ff4d5e" stroke={INK} strokeWidth={6} /><text y={26} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={74} fill="#fff">18+</text></g>
        </g>
        <Shadow x={mx} y={FL + 6} />
        <Mom pose={{ x: mx, y: hip(1.1) + walkBob(dist) * 0.5, s: 1.1, ...walk(dist, 1), expr: 'happy' }} />
        <Shadow x={mx - 500} y={FL + 6} w={70} />
        <Kid pose={{ x: Math.max(300, mx - 500), y: hip(0.9), s: 0.9, ...idle(f), expr: 'panic', rArm: [-150, 40] }} />
      </g>
    </Camera>
  );
};

// ---------- 5. heart rate ----------
export const MallHeart: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const bpm = Math.round(interpolate(f, [4, d - 4], [78, 160], { easing: Easing.out }));
  const beat = 1 + Math.max(0, Math.sin(f * (0.25 + (bpm - 78) * 0.004))) * 0.18;
  const ecg = Array.from({ length: 60 }, (_, i) => { const x = i * 16, ph = (i * (0.5 + (bpm - 78) / 160) - f * 0.5) % 6; const y = Math.abs(ph) < 0.6 ? -90 * Math.sin(ph / 0.6 * Math.PI) : 0; return `${i ? 'L' : 'M'} ${x} ${y}`; }).join(' ');
  return (
    <Camera keys={[{ f: 0, x: 540, y: 1000, z: 1.0 }, { f: d, x: 540, y: 960, z: 1.15 }]} ease={Easing.quadInOut}>
      <rect x={-300} y={-300} width={1680} height={2200} fill="#2a1b3d" />
      <g transform={`translate(540 760) scale(${beat})`}>
        <path d="M 0 150 C -260 -20 -150 -190 0 -70 C 150 -190 260 -20 0 150 Z" fill="#ff3b4e" stroke={INK} strokeWidth={10} strokeLinejoin="round" />
      </g>
      <text x={540} y={1060} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={150} fill="#fff" stroke={INK} strokeWidth={16} paintOrder="stroke">{bpm}</text>
      <text x={540} y={1130} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={44} fill="#ff9aa8" letterSpacing={6}>BPM</text>
      <g transform="translate(-40 1260)"><path d={ecg} fill="none" stroke="#6bff9a" strokeWidth={8} strokeLinejoin="round" strokeLinecap="round" /></g>
    </Camera>
  );
};

// ---------- 6. suddenly hungry ----------
export const MallHungry: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const hg = wf(cfg, 'hungry');
  const k = { x: 440, y: hip(1.1), s: 1.1, ...idle(f), expr: f > hg - 4 ? 'smug' : 'neutral', lArm: [-20, 120], rArm: [0, 20] } as any;
  const food = (i: number) => (
    <g key={i} transform={`translate(${760 + (i - 1) * 0} ${620 + i * 190}) scale(${pop(f, hg + i * 4)})`}>
      {i === 0 && <g><path d="M -70 -50 L 70 -50 L 0 70 Z" fill="#ffd166" stroke={INK} strokeWidth={6} strokeLinejoin="round" /><circle cx={-20} cy={-20} r={13} fill="#ff4d5e" /><circle cx={18} cy={-14} r={13} fill="#ff4d5e" /></g>}
      {i === 1 && <g><rect x={-60} y={-40} width={120} height={50} rx={22} fill="#e8a45a" stroke={INK} strokeWidth={6} /><rect x={-60} y={4} width={120} height={22} rx={10} fill="#7bd88f" stroke={INK} strokeWidth={5} /><rect x={-60} y={22} width={120} height={36} rx={18} fill="#e8a45a" stroke={INK} strokeWidth={6} /></g>}
      {i === 2 && <g><path d="M -40 -50 h 80 l -10 100 h -60 z" fill="#ff4d5e" stroke={INK} strokeWidth={6} strokeLinejoin="round" /><rect x={-46} y={-62} width={92} height={18} rx={8} fill="#fff" stroke={INK} strokeWidth={5} /></g>}
    </g>
  );
  return (
    <Camera keys={[{ f: 0, x: 540, y: 1010, z: 1.2 }, { f: d, x: 560, y: 1000, z: 1.4 }]} ease={Easing.quadInOut}>
      <StoreBG f={f} />
      <Shadow x={440} y={FL + 6} />
      <Kid pose={k} />
      {f > 4 && f % 22 < 12 && <text x={440} y={FL - 330} textAnchor="middle" fontFamily={FONT} fontWeight={700} fontSize={50} fill="#ffd84d" stroke={INK} strokeWidth={8} paintOrder="stroke">grrrrr</text>}
      {f > hg && [0, 1, 2].map(food)}
      {f > hg - 2 && <Bubble x={420} y={720} text="I'm SO hungry!" size={56} s={pop(f, hg - 2)} tail="down" />}
    </Camera>
  );
};

// ---------- 7. wait / fake sale / she doesn't care ----------
export const MallWait: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const wait = wf(cfg, 'wait'), pre = wf(cfg, 'pretend'), care = wf(cfg, 'care');
  return (
    <Camera keys={[{ f: 0, x: 540, y: 1020, z: 1.25 }, { f: d, x: 540, y: 1000, z: 1.38 }]} ease={Easing.quadInOut}>
      <StoreBG f={f} />
      <Shadow x={780} y={FL + 6} /><Shadow x={330} y={FL + 6} />
      <Mom pose={{ x: 780, y: hip(1.1), s: 1.1, flip: true, ...idle(f), ...(f > wait ? { rArm: [-80, 10] } : {}), expr: f > care - 6 ? 'deadpan' : 'happy' }} />
      <Kid pose={{ x: 330, y: hip(0.95), s: 0.95, ...idle(f), expr: f > pre ? 'smug' : 'worried', ...(f > pre ? shrug() : {}) }} />
      {f >= wait && f < pre && <Bubble x={730} y={760} text="Wait here." size={54} s={pop(f, wait)} tail="down" />}
      {f >= pre && f < care - 4 && (
        <g>
          <Bubble x={360} y={700} text="Huge sale elsewhere!" size={46} s={pop(f, pre)} tail="down" />
          <g transform={`translate(270 520) scale(${pop(f, pre + 10)}) rotate(-8)`}><rect x={-90} y={-34} width={180} height={68} rx={12} fill="#ff4d5e" stroke={INK} strokeWidth={6} /><text y={14} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={40} fill="#fff">SALE 90%</text></g>
        </g>
      )}
      {f >= care && <Bubble x={730} y={760} text="Nope." size={64} s={pop(f, care)} tail="down" fill="#f3f3f3" />}
    </Camera>
  );
};

// ---------- 8. dad + sunglasses ----------
export const MallDad: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const sun = wf(cfg, 'sunglasses');
  const spin = f * 3;
  const pose = { x: 640, y: hip(1.15), s: 1.15, flip: true, ...idle(f), expr: 'smug', headRot: Math.sin(f * 0.18) * 10, rArm: [-40, 100] } as any;
  return (
    <Camera keys={[{ f: 0, x: 600, y: 1010, z: 1.25 }, { f: d, x: 580, y: 990, z: 1.45 }]} ease={Easing.quadInOut}>
      <StoreBG f={f} />
      <g transform="translate(240 1110)">
        <rect x={-14} y={-40} width={28} height={140} fill="#aaa" stroke={INK} strokeWidth={5} />
        {[0, 1, 2, 3].map((i) => { const a = (spin + i * 90) * Math.PI / 180; return <g key={i} transform={`translate(${Math.sin(a) * 110} ${-120 - i * 0 + Math.cos(a) * 0}) `} opacity={Math.cos(a) > -0.2 ? 1 : 0.35}><rect x={-34} y={-14} width={30} height={22} rx={8} fill="#222" stroke={INK} strokeWidth={4} /><rect x={4} y={-14} width={30} height={22} rx={8} fill="#222" stroke={INK} strokeWidth={4} /></g>; })}
      </g>
      <Shadow x={640} y={FL + 6} />
      <Dad pose={pose} shades={f > sun - 4} />
      {f > sun + 10 && <g transform={`translate(560 ${FL - 480}) scale(${pop(f, sun + 10)})`}><text textAnchor="middle" fontFamily={FONT} fontWeight={700} fontSize={56} fill="#ffe14d" stroke={INK} strokeWidth={9} paintOrder="stroke">*vibing*</text></g>}
      <Shadow x={200} y={FL + 6} w={60} />
      <Kid pose={{ x: 190, y: hip(0.7), s: 0.7, ...idle(f), expr: 'panic', rArm: [-150, 40] }} />
    </Camera>
  );
};

// ---------- 9. "Why are you acting so weird?" ----------
export const MallWeird: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const ask = wf(cfg, 'asks');
  return (
    <Camera keys={[{ f: 0, x: 540, y: 1030, z: 1.3 }, { f: d, x: 480, y: 1000, z: 1.6 }]} ease={Easing.quadInOut}>
      <StoreBG f={f} />
      <Shadow x={780} y={FL + 6} /><Shadow x={330} y={FL + 6} />
      <Mom pose={{ x: 780, y: hip(1.15), s: 1.15, flip: f < ask - 8, ...idle(f), expr: f > ask ? 'deadpan' : 'neutral' }} />
      <Kid pose={{ x: 330, y: hip(1.0), s: 1.0, ...idle(f), expr: 'worried', lean: 0 }} />
      {f > ask && <Bubble x={700} y={720} text="Why are you acting so weird?" size={42} w={640} s={pop(f, ask)} tail="down" />}
    </Camera>
  );
};

// ---------- 10. no explanation ----------
export const MallNoExplain: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const ex = wf(cfg, 'explanation');
  const k = { x: 540, y: hip(1.3), s: 1.3, ...idle(f), expr: 'panic', headRot: Math.sin(f * 0.4) * 2 } as any;
  return (
    <Camera keys={[{ f: 0, x: 540, y: 1050, z: 1.2 }, { f: d, x: 540, y: 1000, z: 1.5 }]} ease={Easing.quadInOut}>
      <StoreBG f={f} />
      <Shadow x={540} y={FL + 6} />
      <Kid pose={k} />
      <Bubble x={540} y={600} text="..." size={90} w={300} s={pop(f, 4)} tail="down" fill="#f3f3f3" />
      {f > ex && (
        <g transform={`translate(540 ${FL - 120}) scale(${pop(f, ex)}) rotate(-3)`}>
          <rect x={-330} y={-70} width={660} height={140} rx={16} fill="#1b1b2f" stroke="#ff4d5e" strokeWidth={8} />
          <text y={-6} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={46} fill="#ff4d5e">ERROR 404</text>
          <text y={42} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={40} fill="#fff">EXCUSE NOT FOUND</text>
        </g>
      )}
      <Tumbleweed x={((f * 6) % 1500) - 200} y={FL - 10} spin={f * 10} />
    </Camera>
  );
};

// ---------- 11. longest five minutes + relief ----------
export const MallLeave: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const fin = wf(cfg, 'finally'), sigh = wf(cfg, 'sigh');
  const phase2 = f >= fin - 6;
  const hand = f * 14;
  const walkIn = clamp((f - fin) / 70);
  const dist = f * 5;
  return (
    <Camera keys={[{ f: 0, x: 540, y: 1000, z: 1.0 }, { f: d, x: 540, y: 1020, z: 1.25 }]} ease={Easing.quadInOut}>
      {!phase2 ? (
        <g>
          <rect x={-300} y={-300} width={1680} height={2200} fill="#2a1b3d" />
          <g transform="translate(540 820)">
            <circle r={300} fill="#fff" stroke={INK} strokeWidth={14} />
            {Array.from({ length: 12 }, (_, i) => <path key={i} d={`M ${Math.sin(i * 0.5236) * 250} ${-Math.cos(i * 0.5236) * 250} L ${Math.sin(i * 0.5236) * 280} ${-Math.cos(i * 0.5236) * 280}`} stroke={INK} strokeWidth={10} />)}
            <path d={`M 0 0 L ${Math.sin(hand * 0.0174) * 230} ${-Math.cos(hand * 0.0174) * 230}`} stroke={INK} strokeWidth={14} strokeLinecap="round" />
            <path d={`M 0 0 L ${Math.sin(hand * 0.00145) * 150} ${-Math.cos(hand * 0.00145) * 150}`} stroke="#ff4d5e" strokeWidth={18} strokeLinecap="round" />
            <circle r={18} fill={INK} />
          </g>
          <text x={540} y={1260} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={90} fill="#ffe14d" stroke={INK} strokeWidth={14} paintOrder="stroke">5 MINUTES</text>
        </g>
      ) : (
        <g>
          <rect x={-300} y={-300} width={1680} height={1550} fill="#f3ead9" />
          <rect x={-300} y={FL - 36} width={1680} height={900} fill="#e9dcc4" />
          <g transform="translate(540 0)"><rect x={-200} y={FL - 560} width={400} height={560} fill="#cfe7ff" stroke={INK} strokeWidth={8} /><text y={FL - 600} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={60} fill="#4cd964" stroke={INK} strokeWidth={9} paintOrder="stroke">EXIT</text></g>
          {[[300, 1.1], [540, 1.1], [760, 0.95]].map(([x, s], i) => {
            const px = (x as number) + (i - 1) * 0; const outp = walkIn;
            const pose = { x: px, y: hip(s as number) + walkBob(dist + i * 50) * 0.4, s: s as number, ...walk(dist + i * 50, 0.8), ...(f > sigh && i === 2 ? { ...idle(f), lArm: [-150, 30], rArm: [150, 30] } : {}), expr: i === 2 ? (f > sigh ? 'happy' : 'sleepy') : 'neutral' } as any;
            return <g key={i}><Shadow x={px} y={FL + 6} />{i === 0 ? <Mom pose={pose} /> : i === 1 ? <Dad pose={pose} /> : <Kid pose={pose} />}</g>;
          })}
          {f > sigh && <g transform={`translate(740 ${FL - 380 - (f - sigh) * 1.2}) scale(${pop(f, sigh)})`} opacity={1 - clamp((f - sigh - 25) / 20)}><text textAnchor="middle" fontFamily={FONT} fontWeight={700} fontSize={64} fill="#fff" stroke={INK} strokeWidth={9} paintOrder="stroke">phew...</text></g>}
        </g>
      )}
    </Camera>
  );
};

// ---------- 12. grandma ----------
export const MallGrandma: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const gm = wf(cfg, 'Grandma'), nm = wf(cfg, 'next');
  const gp = pop(f, gm);
  return (
    <Camera keys={[{ f: 0, x: 540, y: 1020, z: 1.2 }, { f: d, x: 540, y: 1000, z: 1.4 }]} ease={Easing.quadInOut}>
      <MallBG scroll={0} />
      <Shadow x={760} y={FL + 6} /><Shadow x={540} y={FL + 6} /><Shadow x={320} y={FL + 6} />
      <Dad pose={{ x: 760, y: hip(1.1), s: 1.1, flip: true, ...idle(f), expr: 'laugh' }} />
      <Mom pose={{ x: 540, y: hip(1.1), s: 1.1, ...idle(f + 4), expr: f > gm ? 'happy' : 'neutral' }} />
      <Kid pose={{ x: 320, y: hip(0.9), s: 0.9, ...idle(f), expr: f > gm ? 'cry' : 'shock', rArm: [-150, 40] }} />
      {f > gm && (
        <g transform={`translate(330 ${FL - 600}) scale(${gp})`}>
          <ellipse cx={0} cy={0} rx={160} ry={120} fill="#fff" stroke={INK} strokeWidth={6} />
          {/* grandma: bun, glasses, cane */}
          <circle cx={0} cy={-6} r={44} fill="#ffe0b8" stroke={INK} strokeWidth={6} /><circle cx={0} cy={-54} r={22} fill="#d9d9e8" stroke={INK} strokeWidth={5} />
          <circle cx={-16} cy={-6} r={12} fill="none" stroke={INK} strokeWidth={4} /><circle cx={16} cy={-6} r={12} fill="none" stroke={INK} strokeWidth={4} /><path d="M -10 22 q 10 8 20 0" stroke={INK} strokeWidth={4} fill="none" />
          <path d="M 0 40 v 50 M 0 56 l 50 -20 M 50 -30 v 80" stroke={INK} strokeWidth={6} strokeLinecap="round" fill="none" />
          <circle cx={-170} cy={110} r={14} fill="#fff" stroke={INK} strokeWidth={5} /><circle cx={-196} cy={150} r={8} fill="#fff" stroke={INK} strokeWidth={4} />
        </g>
      )}
      {f > 4 && f < nm + 30 && <Bubble x={640} y={700} text="We should bring Grandma!" size={36} w={560} s={pop(f, 4)} tail="down" />}
    </Camera>
  );
};

// ---------- 13. canceled ----------
export const MallCanceled: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const can = wf(cfg, 'canceled');
  const st = pop(f, can);
  return (
    <Camera keys={[{ f: 0, x: 540, y: 1000, z: 1.1 }, { f: d, x: 540, y: 990, z: 1.25 }]} ease={Easing.quadInOut}>
      <rect x={-300} y={-300} width={1680} height={2200} fill="#e7e0ff" />
      <g transform="translate(540 760)">
        <rect x={-380} y={-300} width={760} height={600} rx={24} fill="#fff" stroke={INK} strokeWidth={10} />
        <text y={-210} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={60} fill={INK}>FAMILY MALL TRIPS</text>
      </g>
      <Shadow x={400} y={FL - 280} w={60} /><Shadow x={540} y={FL - 280} w={60} /><Shadow x={690} y={FL - 280} w={60} />
      <Mom pose={{ x: 400, y: hip(0.72, FL - 270), s: 0.72, ...idle(f), expr: 'happy' }} />
      <Dad pose={{ x: 690, y: hip(0.72, FL - 270), s: 0.72, flip: true, ...idle(f + 5), expr: 'happy' }} />
      <Kid pose={{ x: 540, y: hip(0.6, FL - 270), s: 0.6, ...idle(f), expr: f > can ? 'happy' : 'worried' }} />
      {f >= can && (
        <g transform={`translate(540 800) scale(${st * 1.05}) rotate(-12)`}>
          <rect x={-380} y={-100} width={760} height={200} rx={26} fill="none" stroke="#ff3b4e" strokeWidth={22} />
          <text y={50} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={150} fill="#ff3b4e" letterSpacing={4}>CANCELED</text>
        </g>
      )}
    </Camera>
  );
};
