// TOPIC: "What if you could skip boring moments in life?"
import React from 'react';
import { useCurrentFrame, interpolate, Easing, pop, clamp } from '../engine';
import { INK, FONT, FONT_HEAD } from '../theme';
import type { ShotProps } from '../types';
import { Stickman, solve } from '../components/Stickman';
import { walk, walkBob, idle } from '../components/poses';
import { Camera } from '../components/Camera';
import { Table } from '../components/Props';
import { Say } from '../components/Box';
import { CityBG, wf, Shadow } from './common';

const FL = 1250;
const hip = (s: number, g = FL) => g - 158 * s;

const SkipBtn: React.FC<{ x: number; y: number; f: number; press?: number; s?: number; label?: string; dead?: boolean }> = ({ x, y, f, press = 99999, s = 1, label = 'SKIP ▶▶', dead }) => {
  const down = f >= press && f < press + 6;
  const pulse = 1 + Math.sin(f * 0.3) * 0.04;
  return (
    <g transform={`translate(${x} ${y}) scale(${s * pulse})`}>
      <rect x={-200} y={-60 + (down ? 8 : 0)} width={400} height={120} rx={60} fill={dead ? '#888' : '#ff3b4e'} stroke={INK} strokeWidth={9} />
      <text y={24 + (down ? 8 : 0)} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={64} fill="#fff" stroke={INK} strokeWidth={10} paintOrder="stroke">{label}</text>
    </g>
  );
};
const Stamp: React.FC<{ x: number; y: number; f: number; at: number; text?: string; rot?: number; size?: number }> = ({ x, y, f, at, text = 'SKIPPED', rot = -8, size = 64 }) => f < at ? null : (
  <g transform={`translate(${x} ${y}) rotate(${rot}) scale(${pop(f, at)})`}>
    <rect x={-(text.length * size * 0.36 + 40)} y={-size * 0.85} width={text.length * size * 0.72 + 80} height={size * 1.7} rx={16} fill="#fff" stroke="#ff3b4e" strokeWidth={10} />
    <text y={size * 0.34} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={size} fill="#ff3b4e">{text}</text>
  </g>
);
const Old: React.FC<{ pose: any }> = ({ pose }) => {
  const g = solve(pose); const s = pose.s ?? 1; const [x, y] = g.head;
  return <g>
    <path d={`M ${x - 40 * s} ${y - 8 * s} Q ${x} ${y - 70 * s} ${x + 40 * s} ${y - 8 * s} Q ${x} ${y - 26 * s} ${x - 40 * s} ${y - 8 * s} Z`} fill="#eee" stroke={INK} strokeWidth={4} />
    <path d={`M ${x - 26 * s} ${y + 22 * s} Q ${x} ${y + 76 * s} ${x + 26 * s} ${y + 22 * s} Q ${x} ${y + 36 * s} ${x - 26 * s} ${y + 22 * s} Z`} fill="#eee" stroke={INK} strokeWidth={4} />
  </g>;
};
const Glasses: React.FC<{ pose: any }> = ({ pose }) => {
  const g = solve(pose); const s = pose.s ?? 1; const fx = pose.flip ? -1 : 1; const [x, y] = g.head;
  return <g transform={`translate(${x + fx * 8 * s} ${y - 4 * s}) scale(${s})`}><circle cx={-16} r={13} fill="none" stroke={INK} strokeWidth={4} /><circle cx={16} r={13} fill="none" stroke={INK} strokeWidth={4} /><path d="M -3 0 h 6" stroke={INK} strokeWidth={4} /></g>;
};
/** seated pose (hip on chair, thighs horizontal, feet on the floor) */
const sit = (x: number, f: number, s = 1, flip = false, lean = 6): any => ({
  x, y: FL - 96 * s, s, flip, lean, lArm: [68, 18], rArm: [60, 22], lLeg: [86, -86], rLeg: [80, -80], look: [0.5, 0], ...(f ? {} : {}),
});
const Chair: React.FC<{ x: number; flip?: boolean; s?: number }> = ({ x, flip, s = 1 }) => {
  const fx = flip ? -1 : 1;
  return <g stroke={INK} strokeWidth={6} strokeLinecap="round" strokeLinejoin="round">
    <rect x={x - fx * 62 * s - 7} y={FL - 205 * s} width={14} height={118 * s} rx={5} fill="#9a6a3c" />
    <path d={`M ${x - fx * 46 * s} ${FL - 4} V ${FL - 82 * s} M ${x + fx * 40 * s} ${FL - 4} V ${FL - 82 * s}`} fill="none" />
    <rect x={x - 56 * s} y={FL - 92 * s} width={112 * s} height={16} rx={7} fill="#c98b57" />
  </g>;
};
const Desk: React.FC<{ x: number; w?: number }> = ({ x, w = 170 }) => <Table x={x} y={FL - 144} w={w} />;

const Class: React.FC<{ f?: number }> = ({ f = 0 }) => (
  <g><rect x={-400} y={-400} width={1880} height={1700} fill="#e9efe2" /><rect x={-400} y={FL - 36} width={1880} height={900} fill="#c8a977" />
    <rect x={120} y={640} width={560} height={300} rx={8} fill="#2f5d46" stroke="#8a5a2b" strokeWidth={12} />
    <text x={400} y={780} textAnchor="middle" fontFamily={FONT} fontWeight={700} fontSize={64} fill="#fff" opacity={0.9}>x² + 7x = ?</text>
    <g transform="translate(900 700)"><circle r={70} fill="#fff" stroke={INK} strokeWidth={7} /><path d={`M 0 0 L 0 -48`} stroke={INK} strokeWidth={7} strokeLinecap="round" transform={`rotate(${f * 14})`} /><path d="M 0 0 L 30 0" stroke={INK} strokeWidth={7} strokeLinecap="round" transform={`rotate(${f})`} /></g>
  </g>
);
const Kitchen: React.FC = () => (
  <g><rect x={-400} y={-400} width={1880} height={1700} fill="#fff1d6" /><rect x={-400} y={FL - 36} width={1880} height={900} fill="#9fc3b8" />
    <rect x={-400} y={FL - 300} width={1880} height={130} fill="#dcd2c0" stroke={INK} strokeWidth={6} /></g>
);
const Home: React.FC = () => (
  <g><rect x={-400} y={-400} width={1880} height={1700} fill="#f4e4ff" /><rect x={-400} y={FL - 36} width={1880} height={900} fill="#a78bc4" />
    <rect x={720} y={640} width={260} height={320} fill="#bfe0ff" stroke={INK} strokeWidth={6} /></g>
);

// 1 hook: press skip in math class
export const SkipHook: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const bor = wf(cfg, 'math'), gone = wf(cfg, 'Gone');
  const t = gone - 2; const warp = f > t && f < t + 14;
  const kid = { ...sit(400, f), ...{ expr: f > gone ? 'happy' : 'deadpan', headRot: f < bor ? 0 : 6 } } as any;
  const showAll = f < t + 6 || f > t + 14;
  return (
    <Camera keys={[{ f: 0, x: 540, y: 1030, z: 1.2 }, { f: d, x: 540, y: 1000, z: 1.4 }]} ease={Easing.quadInOut}>
      <Class f={f < t ? f : f * 6} />
      <Shadow x={400} y={FL + 6} />
      {showAll && <>
        <Shadow x={900} y={FL + 6} />
        <Stickman pose={{ who: 'teacher', x: 920, y: hip(1.2), s: 1.2, flip: true, ...idle(f), expr: 'neutral' } as any} />
        <Chair x={130} /><Desk x={260} />
        <Stickman pose={{ who: 'friend_f', ...sit(130, f), expr: f < bor ? 'sleepy' : 'deadpan' } as any} />
        <Chair x={400} /><Desk x={530} />
        <Stickman pose={kid} />
        <Chair x={660} /><Desk x={790} />
        <Stickman pose={{ who: 'c4', ...sit(660, f), expr: 'deadpan' } as any} />
      </>}
      <SkipBtn x={540} y={620} f={f} press={t} s={pop(f, 3)} />
      {f < t && <g transform="translate(400 540)"><text textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={84} fill="#7a7a7a">zzz...</text></g>}
      {warp && <g>{[0, 1, 2, 3, 4, 5, 6, 7].map((i) => <rect key={i} x={-400 + ((f - t) * 220 + i * 260) % 1900} y={300 + i * 130} width={460} height={12} rx={6} fill="#fff" opacity={0.85} />)}<rect x={-400} y={-400} width={1880} height={1700} fill="#fff" opacity={0.18 + Math.sin(f) * 0.1} /></g>}
      {f > t + 14 && <Stamp x={700} y={820} f={f} at={t + 14} text="GONE" size={100} />}
    </Camera>
  );
};

// 2 montage: traffic / chores / awkward
export const SkipMontage: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const tr = wf(cfg, 'Traffic'), ch = wf(cfg, 'Chores'), aw = wf(cfg, 'awkward');
  const seg = f < ch - 3 ? 0 : f < aw - 3 ? 1 : 2;
  const loc = f - [0, ch - 3, aw - 3][seg];
  const kid = { x: 540, y: hip(1.1), s: 1.1, ...idle(f), expr: 'happy' } as any;
  const Bg = seg === 0 ? <CityBG f={f} tod={0} id="sk_c" /> : seg === 1 ? <Kitchen /> : <Home />;
  return (
    <Camera keys={[{ f: 0, x: 540, y: 1020, z: 1.15 }, { f: d, x: 540, y: 1000, z: 1.3 }]} ease={Easing.quadInOut}>
      {Bg}
      {seg === 0 && [0, 1, 2].map((i) => <g key={i} transform={`translate(${(loc * (i === 1 ? 26 : 18) + i * 330) % 1500 - 200} ${FL - 10})`}><rect x={-120} y={-100} width={240} height={90} rx={30} fill={['#e0577a', '#4a6fa5', '#ffd84d'][i]} stroke={INK} strokeWidth={6} /><circle cx={-70} cy={-8} r={26} fill="#333" stroke={INK} strokeWidth={5} /><circle cx={70} cy={-8} r={26} fill="#333" stroke={INK} strokeWidth={5} /></g>)}
      {seg === 1 && [0, 1, 2].map((i) => <g key={i} transform={`translate(${300 + i * 220} ${FL - 305})`}><ellipse rx={80} ry={16} fill="#fff" stroke={INK} strokeWidth={5} /><ellipse rx={50} ry={8} fill="#e8e8e8" /></g>)}
      <Shadow x={540} y={FL + 6} />
      {seg === 2 && <><Shadow x={860} y={FL + 6} /><Stickman pose={{ who: 'friend_m', x: 860, y: hip(1.1), s: 1.1, flip: true, ...idle(f), expr: 'worried' } as any} /></>}
      {seg === 1 && <><Shadow x={860} y={FL + 6} /><Stickman pose={{ who: 'dad', x: 860, y: hip(1.1), s: 1.1, flip: true, ...idle(f), expr: 'neutral' } as any} /></>}
      {seg === 0 && <><Shadow x={860} y={FL + 6} /><Stickman pose={{ who: 'c6', x: 860, y: hip(1.1), s: 1.1, flip: true, ...idle(f), expr: 'neutral' } as any} /></>}
      <Stickman pose={kid} />
      <Stamp x={540} y={560} f={loc + 1} at={4} text={['TRAFFIC', 'CHORES', 'AWKWARD'][seg]} size={62} rot={-6} />
      {loc > 14 && <Stamp x={540} y={720} f={loc} at={14} text="SKIPPED" size={64} rot={5} />}
    </Camera>
  );
};

// 3 dishes become mountain
export const SkipDishes: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const dirty = wf(cfg, 'dirty'), mt = wf(cfg, 'mountain');
  const h = f < dirty ? 1 : 1 + clamp((f - dirty) / (mt - dirty + 20)) * 4.5;
  const kid = { x: 180, y: hip(1.05), s: 1.05, ...idle(f), expr: f > mt ? 'shock' : 'worried' } as any;
  const plates = Math.round(h * 4);
  const sp = 26;
  return (
    <Camera keys={[{ f: 0, x: 540, y: 1000, z: 1.1 }, { f: d, x: 560, y: 900, z: 1.0 }]} ease={Easing.quadInOut}>
      <Kitchen />
      <Shadow x={180} y={FL + 6} /><Shadow x={420} y={FL + 6} />
      <Stickman pose={{ who: 'mom', x: 420, y: hip(1.1), s: 1.1, ...idle(f + 4), expr: f > mt ? 'angry' : 'neutral' } as any} />
      <Stickman pose={kid} />
      <g transform={`translate(700 ${FL - 20})`}>
        {Array.from({ length: plates }).map((_, i) => <g key={i} transform={`translate(${Math.sin(i * 1.7) * (30 + i * 3)} ${-i * sp})`}><ellipse rx={110 - i * 1.2} ry={20} fill={['#fff', '#f3e6c4', '#d8e8f0'][i % 3]} stroke={INK} strokeWidth={5} /><circle cx={Math.sin(i) * 30} cy={-4} r={6} fill="#8a5a2b" opacity={0.7} /></g>)}
        {f > mt && Array.from({ length: 4 }).map((_, i) => <path key={i} d={`M ${-60 + i * 40} ${-plates * sp - 20} q 10 -30 0 -50`} stroke="#8fd16a" strokeWidth={6} fill="none" opacity={0.8} />)}
      </g>
      {f > dirty && f < mt + 30 && <g transform={`translate(700 ${FL - 20 - plates * sp - 80}) scale(${pop(f, dirty)})`}><text textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={90} fill="#ff3b4e" stroke={INK} strokeWidth={13} paintOrder="stroke">x{plates}</text></g>}
    </Camera>
  );
};

// 4 apology skipped -> still furious
export const SkipAngry: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const fur = wf(cfg, 'furious'), ap = wf(cfg, 'apology');
  const kid = { x: 300, y: hip(1.05), s: 1.05, ...idle(f), expr: f > fur ? 'worried' : 'happy' } as any;
  const mad = { who: 'friend_f', x: 790, y: hip(1.2), s: 1.2, flip: true, ...idle(f + 3), expr: 'angry' } as any;
  const gm = solve(mad);
  return (
    <Camera keys={[{ f: 0, x: 540, y: 1030, z: 1.25 }, { f: d, x: 600, y: 1000, z: 1.5 }]} ease={Easing.quadInOut}>
      <Home />
      <Shadow x={300} y={FL + 6} /><Shadow x={790} y={FL + 6} />
      <Stickman pose={mad} />
      <circle cx={gm.head[0]} cy={gm.head[1]} r={52 * 1.2} fill="#ff3b4e" opacity={0.28 + 0.2 * Math.sin(f * 0.6)} />
      {[0, 1, 2].map((i) => <path key={i} d={`M ${gm.head[0] - 40 + i * 40} ${gm.head[1] - 80} q 12 -30 0 -60`} stroke="#fff" strokeWidth={8} fill="none" strokeLinecap="round" opacity={0.5 + 0.4 * Math.sin(f * 0.5 + i)} transform={`translate(0 ${-((f * 3 + i * 20) % 40)})`} />)}
      <Stickman pose={kid} />
      {f > ap - 6 && f < fur && <Stamp x={300} y={FL - 520} f={f} at={ap - 6} text="SKIPPED" size={64} rot={-6} />}
      {f > fur && <g transform={`translate(790 ${FL - 520}) scale(${pop(f, fur)})`}><text textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={110} fill="#ff3b4e" stroke={INK} strokeWidth={14} paintOrder="stroke">#@$%!</text></g>}
    </Camera>
  );
};

// 5 calendar flipping
export const SkipCalendar: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const tu = wf(cfg, 'Tuesday'), wk = wf(cfg, 'week'), yr = wf(cfg, 'year');
  const stage = f < wk ? 0 : f < yr ? 1 : 2;
  const label = ['TUESDAY', 'ONE WEEK', 'ONE YEAR'][stage];
  const seg0 = [tu - 4, wk - 4, yr - 4][stage];
  const loc = f - seg0;
  const flips = stage === 0 ? 1 : stage === 1 ? 7 : 24;
  const idx = Math.min(flips, Math.floor(Math.max(0, loc) / (stage === 2 ? 2 : 4)));
  const pressF = [tu - 6, wk - 6, yr - 6][stage];
  const kid = { x: 210, y: hip(1.0), s: 1.0, ...idle(f), expr: stage === 2 && loc > 16 ? 'worried' : 'deadpan' } as any;
  return (
    <Camera keys={[{ f: 0, x: 540, y: 1000, z: 1.1 }, { f: d, x: 540, y: 980, z: 1.2 }]} ease={Easing.quadInOut}>
      <Home />
      <Shadow x={210} y={FL + 6} />
      <Stickman pose={kid} />
      <g transform="translate(700 760)">
        <rect x={-190} y={-210} width={380} height={420} rx={20} fill="#fff" stroke={INK} strokeWidth={8} />
        <rect x={-190} y={-210} width={380} height={96} rx={20} fill="#ff3b4e" stroke={INK} strokeWidth={8} />
        <text y={-142} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={54} fill="#fff">{['MON', 'TUE', 'WED', 'THU', 'FRI', 'SAT', 'SUN'][(1 + idx) % 7]}</text>
        <text y={50} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={190} fill={INK}>{((idx * (stage === 2 ? 15 : 1)) % 28) + 3}</text>
        {stage === 2 && <text y={150} textAnchor="middle" fontFamily={FONT} fontWeight={700} fontSize={40} fill="#777">month {1 + Math.floor(idx / 2)}</text>}
      </g>
      <SkipBtn x={540} y={470} f={f} press={pressF} s={0.8} />
      <g transform="translate(540 1500)"><text textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={0}>{label}</text></g>
      <Stamp x={300} y={FL - 480} f={f} at={seg0 + 2} text={label} size={64} rot={-6} />
    </Camera>
  );
};

// 6 whisper joke
export const SkipWhisper: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const wh = wf(cfg, 'whispers'), tr = wf(cfg, 'trouble');
  const lean = f > wh ? 20 : 6;
  const a = { ...sit(300, f, 1.1, false, lean), expr: f > wh ? 'happy' : 'neutral', headRot: f > wh ? 10 : 0 } as any;
  const b = { who: 'friend_m', ...sit(660, f, 1.1, true, lean), expr: f > wh + 20 ? 'laugh' : 'neutral', headRot: f > wh ? -8 : 0 } as any;
  const t = { who: 'teacher', x: 960, y: hip(1.2), s: 1.2, flip: true, ...idle(f), expr: f > tr ? 'angry' : 'neutral' } as any;
  return (
    <Camera keys={[{ f: 0, x: 540, y: 1030, z: 1.2 }, { f: d, x: 520, y: 1000, z: 1.4 }]} ease={Easing.quadInOut}>
      <Class f={0} />
      <Shadow x={960} y={FL + 6} />
      <Stickman pose={t} />
      <Chair x={300} s={1.1} /><Desk x={430} w={150} /><Chair x={660} s={1.1} flip /><Desk x={530} w={150} />
      <Stickman pose={a} /><Stickman pose={b} />
      {f > wh && f < wh + 24 && <Say x={480} y={560} lines={['psst...']} size={64} s={pop(f, wh)} />}
      {f > wh + 24 && f < tr && <g transform={`translate(480 ${FL - 600})`}>{['ha', 'ha', 'ha'].map((s, i) => <text key={i} x={i * 110 - 110} y={-i * 6 + Math.sin(f * 0.8 + i) * 8} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={76} fill="#ffe14d" stroke={INK} strokeWidth={10} paintOrder="stroke">{s}</text>)}</g>}
      {f > tr && <g transform={`translate(940 ${FL - 560}) scale(${pop(f, tr)})`}><text textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={86} fill="#ff3b4e" stroke={INK} strokeWidth={12} paintOrder="stroke">!!</text></g>}
    </Camera>
  );
};

// 7 grandpa lunch + car sing
export const SkipMemories: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const gp = wf(cfg, 'grandpa'), car = wf(cfg, 'car');
  const inCar = f >= car - 3;
  const loc = f - (car - 3);
  const kid = { ...(inCar ? { x: 380, y: hip(1.1), s: 1.1, ...idle(f) } : sit(300, f, 1.1)), expr: inCar ? 'laugh' : 'happy', headRot: inCar ? Math.sin(f * 0.5) * 10 : 0 } as any;
  const gpa = { who: 'grandpa', ...sit(800, f, 1.1, true), expr: 'happy' } as any;
  return (
    <Camera keys={[{ f: 0, x: 540, y: 1030, z: 1.2 }, { f: d, x: 540, y: 1000, z: 1.35 }]} ease={Easing.quadInOut}>
      {inCar ? <CityBG f={f} tod={1} id="sk_car" /> : <Kitchen />}
      {!inCar && <>
        <Shadow x={300} y={FL + 6} /><Shadow x={800} y={FL + 6} />
        <Chair x={300} s={1.1} /><Chair x={800} s={1.1} flip />
        <Stickman pose={gpa} />
        <Stickman pose={kid} />
        <Table x={550} y={FL - 144} w={330} />
        <g transform={`translate(550 ${FL - 190})`}><ellipse rx={70} ry={14} fill="#fff" stroke={INK} strokeWidth={5} /><path d="M -40 -8 q 40 -30 80 0" fill="#ff9a5a" stroke={INK} strokeWidth={5} /></g>
        {f > gp && <g transform={`translate(560 ${FL - 480}) scale(${pop(f, gp)})`}><path d="M 0 40 C -90 -20 -50 -80 0 -34 C 50 -80 90 -20 0 40 Z" fill="#ff4d6d" stroke={INK} strokeWidth={7} /></g>}
      </>}
      {inCar && <>
        <g transform={`translate(540 ${FL - 10})`}><rect x={-330} y={-250} width={660} height={190} rx={60} fill="#ffd84d" stroke={INK} strokeWidth={8} /><rect x={-210} y={-370} width={420} height={140} rx={40} fill="#bfe0ff" stroke={INK} strokeWidth={8} /><circle cx={-190} cy={-50} r={52} fill="#333" stroke={INK} strokeWidth={7} /><circle cx={190} cy={-50} r={52} fill="#333" stroke={INK} strokeWidth={7} /></g>
        <g transform={`translate(540 ${hip(1.0) - 340})`}><Stickman pose={{ x: 0, y: 0, s: 0.6, ...idle(f), expr: 'laugh', headRot: Math.sin(f * 0.5) * 10 } as any} /></g>
        {[0, 1, 2].map((i) => <text key={i} x={300 + i * 130} y={FL - 640 - ((loc * 5 + i * 50) % 160)} fontFamily={FONT_HEAD} fontWeight={800} fontSize={80} fill="#ffe14d" stroke={INK} strokeWidth={8} paintOrder="stroke" opacity={0.9}>♪</text>)}
      </>}
    </Camera>
  );
};

// 8 old, alone, button, rewind not available
export const SkipOld: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const eig = wf(cfg, 'eighty'), alo = wf(cfg, 'alone'), pr = wf(cfg, 'press'), rw = wf(cfg, 'Rewind');
  const age = f < eig ? 0 : 1;
  const hunch = age ? 8 : 0;
  const p = { who: age ? 'hero_old' : undefined, x: 540, y: hip(1.25), s: 1.25, ...idle(f), expr: f > rw ? 'sad' : age ? 'sad' : 'happy', headRot: hunch } as any;
  const g = solve(p);
  const dark = clamp((f - alo) / 40) * 0.35;
  return (
    <Camera keys={[{ f: 0, x: 540, y: 1000, z: 1.2 }, { f: d, x: 540, y: 1010, z: 1.5 }]} ease={Easing.quadInOut}>
      <Home />
      <rect x={-400} y={-400} width={1880} height={1700} fill="#101a2b" opacity={dark + (f > rw ? 0.25 : 0)} />
      <Shadow x={540} y={FL + 6} />
      <Stickman pose={p} />
      {age === 1 && <g stroke={INK} strokeWidth={10} strokeLinecap="round"><path d={`M ${g.hands?.[1]?.[0] ?? 640} ${FL - 260} L ${(g.hands?.[1]?.[0] ?? 640) + 20} ${FL}`} /></g>}
      {f > eig && f < alo + 10 && <g transform={`translate(540 760) scale(${pop(f, eig)})`}><text textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={150} fill="#fff" stroke={INK} strokeWidth={16} paintOrder="stroke">AGE 80</text></g>}
      <SkipBtn x={540} y={520} f={f} press={pr} s={0.9} dead={f > rw} />
      {f > rw && (
        <g transform={`translate(540 720) scale(${pop(f, rw)}) rotate(-4)`}>
          <rect x={-400} y={-110} width={800} height={220} rx={26} fill="#1b1b2f" stroke="#ff4d5e" strokeWidth={11} />
          <text y={-10} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={76} fill="#ff4d5e">◀◀ REWIND</text>
          <text y={72} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={66} fill="#fff">NOT AVAILABLE</text>
        </g>
      )}
    </Camera>
  );
};
