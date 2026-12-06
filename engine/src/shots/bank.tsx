// TOPIC: "What if your bank balance appeared above your head?" – shots (made-up luxury boutique, no real logos)
import React from 'react';
import { useCurrentFrame, interpolate, Easing, pop, clamp } from '../engine';
import { INK, W, FONT, FONT_HEAD } from '../theme';
import type { ShotProps } from '../types';
import { Stickman, solve } from '../components/Stickman';
import { walk, walkBob, idle, shrug, point } from '../components/poses';
import { Camera } from '../components/Camera';
import { Table } from '../components/Props';
import { Say } from '../components/Box';
import { CROWD } from '../components/looks';
import { CityBG, wf, Shadow } from './common';

const FL = 1250;
const hip = (s: number, g = FL) => g - 158 * s;
type TagTone = 'poor' | 'mid' | 'rich';
const TONE: Record<TagTone, string> = { poor: '#ff8f8f', mid: '#ffe14d', rich: '#7be3a8' };

/** Floating balance tag that follows a character's head. */
const Tag: React.FC<{ pose: any; text: string; tone?: TagTone; f: number; show?: boolean; big?: number }> = ({ pose, text, tone = 'poor', f, show = true, big = 1 }) => {
  if (!show) return null;
  const g = solve(pose); const s = pose.s ?? 1;
  const w = 64 + text.length * 34;
  return (
    <g transform={`translate(${g.head[0]} ${g.head[1] - 124 * s + Math.sin(f * 0.12) * 5}) scale(${big})`}>
      <rect x={-w / 2} y={-40} width={w} height={80} rx={40} fill={TONE[tone]} stroke={INK} strokeWidth={7} />
      <text y={20} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={54} fill={INK}>{text}</text>
      <path d="M -12 40 L 0 60 L 12 40" fill={TONE[tone]} stroke={INK} strokeWidth={5} strokeLinejoin="round" />
    </g>
  );
};
/** Head accessories */
const Acc: React.FC<{ pose: any; kind: 'cap' | 'glasses' | 'tophat' | 'beanie' | 'mask' | 'monocle' | 'bigHat' }> = ({ pose, kind }) => {
  const g = solve(pose); const s = pose.s ?? 1; const fx = pose.flip ? -1 : 1;
  const [x, y] = g.head;
  if (kind === 'cap') return <g><path d={`M ${x - 44 * s} ${y - 20 * s} Q ${x} ${y - 78 * s} ${x + 44 * s} ${y - 20 * s} Z`} fill="#2f4b9c" stroke={INK} strokeWidth={5} /><rect x={x + (fx > 0 ? 8 : -62) * s} y={y - 26 * s} width={54 * s} height={12 * s} rx={5} fill="#2f4b9c" stroke={INK} strokeWidth={5} /></g>;
  if (kind === 'glasses') return <g transform={`translate(${x + fx * 8 * s} ${y - 4 * s}) scale(${s})`}><circle cx={-16} r={13} fill="none" stroke={INK} strokeWidth={4} /><circle cx={16} r={13} fill="none" stroke={INK} strokeWidth={4} /><path d="M -3 0 h 6" stroke={INK} strokeWidth={4} /></g>;
  if (kind === 'tophat') return <g><rect x={x - 28 * s} y={y - 120 * s} width={56 * s} height={64 * s} fill="#222" stroke={INK} strokeWidth={5} /><rect x={x - 46 * s} y={y - 62 * s} width={92 * s} height={12 * s} rx={5} fill="#222" stroke={INK} strokeWidth={5} /><rect x={x - 28 * s} y={y - 76 * s} width={56 * s} height={12 * s} fill="#c0392b" /></g>;
  if (kind === 'bigHat') return <g><rect x={x - 40 * s} y={y - 270 * s} width={80 * s} height={214 * s} rx={6} fill="#2a2a3f" stroke={INK} strokeWidth={6} /><rect x={x - 62 * s} y={y - 62 * s} width={124 * s} height={16 * s} rx={7} fill="#2a2a3f" stroke={INK} strokeWidth={6} /><rect x={x - 40 * s} y={y - 110 * s} width={80 * s} height={18 * s} fill="#ffd84d" /></g>;
  if (kind === 'beanie') return <g><path d={`M ${x - 40 * s} ${y - 24 * s} Q ${x} ${y - 84 * s} ${x + 40 * s} ${y - 24 * s} Z`} fill="#444" stroke={INK} strokeWidth={5} /><rect x={x - 42 * s} y={y - 30 * s} width={84 * s} height={12 * s} rx={5} fill="#666" stroke={INK} strokeWidth={4} /></g>;
  if (kind === 'mask') return <g transform={`translate(${x + fx * 9 * s} ${y - 6 * s}) scale(${s})`}><rect x={-48} y={-20} width={96} height={30} rx={15} fill="#111" stroke={INK} strokeWidth={4} />{[-17, 17].map((cx, i) => <g key={i}><ellipse cx={cx} cy={-4} rx={12} ry={10} fill="#fff" /><circle cx={cx + 3} cy={-3} r={5.5} fill={INK} /></g>)}</g>;
  return <g transform={`translate(${x + fx * 12 * s} ${y - 2 * s}) scale(${s})`}><circle r={14} fill="none" stroke="#d4a017" strokeWidth={5} /><path d="M 0 14 v 30" stroke="#d4a017" strokeWidth={3} /></g>;
};

const Boutique: React.FC = () => (
  <g>
    <rect x={-400} y={-400} width={1880} height={1700} fill="#fbf3e4" />
    <rect x={-400} y={0} width={1880} height={30} fill="#d4a017" />
    <rect x={-400} y={FL - 36} width={1880} height={900} fill="#7a1f2b" />
    <rect x={-400} y={FL - 36} width={1880} height={10} fill="#d4a017" />
    <g transform="translate(540 560)"><rect x={-260} y={-60} width={520} height={120} rx={14} fill="#111" stroke="#d4a017" strokeWidth={9} /><text y={26} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={70} fill="#d4a017" letterSpacing={14}>LUXE</text></g>
    {[120, 960].map((x, i) => <g key={i} transform={`translate(${x} 760)`}><rect x={-90} y={0} width={180} height={14} fill="#c9a24a" stroke={INK} strokeWidth={4} /><rect x={-70} y={-120} width={140} height={120} rx={14} fill={['#e0577a', '#4a6fa5'][i]} stroke={INK} strokeWidth={5} /><path d="M -34 -120 q 34 -64 68 0" fill="none" stroke={INK} strokeWidth={6} /></g>)}
  </g>
);
const Office: React.FC = () => (
  <g><rect x={-400} y={-400} width={1880} height={1700} fill="#d9e2ee" /><rect x={-400} y={FL - 36} width={1880} height={900} fill="#8a96a8" />
    <rect x={200} y={620} width={300} height={160} fill="#bfe0ff" stroke={INK} strokeWidth={6} /><rect x={600} y={620} width={300} height={160} fill="#fff" stroke={INK} strokeWidth={6} /><text x={750} y={715} textAnchor="middle" fontFamily={FONT} fontWeight={700} fontSize={36} fill={INK}>WE'RE HIRING</text></g>
);
const Cafe: React.FC = () => (
  <g><rect x={-400} y={-400} width={1880} height={1700} fill="#ffe3d0" /><rect x={-400} y={FL - 36} width={1880} height={900} fill="#b9835a" />
    {[200, 540, 880].map((x, i) => <g key={i} transform={`translate(${x} 700)`}><g><path d="M 0 -180 v 70" stroke={INK} strokeWidth={5} /><path d="M -50 -60 q 50 -70 100 0 z" fill="#ffd84d" stroke={INK} strokeWidth={5} /></g></g>)}
  </g>
);

// ---------- 1. hook ----------
export const BankHook: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const gu = wf(cfg, 'Gucci'), fl = wf(cfg, 'floating');
  const x = interpolate(f, [0, 50], [-120, 420], { easing: Easing.out });
  const dist = x * 2;
  const kid = { x, y: hip(1.1) + (f < 50 ? walkBob(dist) * 0.5 : 0), s: 1.1, ...(f < 50 ? walk(dist, 0.9) : idle(f)), expr: f > fl ? 'worried' : 'happy' } as any;
  const flash = f > 6 && f < 18;
  return (
    <Camera keys={[{ f: 0, x: 420, y: 1030, z: 1.35 }, { f: d, x: 460, y: 1000, z: 1.5 }]} ease={Easing.quadInOut}>
      <Boutique />
      <Shadow x={x} y={FL + 6} />
      <Stickman pose={kid} />
      <Tag pose={kid} text="$3.72" f={f} show={f > 4} big={pop(f, 4)} />
      {flash && <g opacity={1 - (f - 6) / 12} transform={`translate(${x} ${solve(kid).head[1] - 140})`}>{[0, 1, 2, 3, 4, 5].map((i) => <path key={i} d={`M ${Math.cos(i * 1.05) * 90} ${Math.sin(i * 1.05) * 50} l ${Math.cos(i * 1.05) * 30} ${Math.sin(i * 1.05) * 20}`} stroke="#ffe14d" strokeWidth={8} strokeLinecap="round" />)}</g>}
      {/* doorman's staff watching from the right */}
      <Shadow x={920} y={FL + 6} w={70} />
      <Stickman pose={{ x: 920, y: hip(1.0), s: 1.0, flip: true, who: 'guard', ...idle(f + 8), expr: f > fl + 6 ? 'shock' : 'neutral' } as any} />
    </Camera>
  );
};

// ---------- 2. staff react ----------
export const BankStare: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const gd = wf(cfg, 'guard'), cs = wf(cfg, 'cashier'), mn = wf(cfg, 'mannequin');
  const kid = { x: 540, y: hip(1.0), s: 1.0, ...idle(f), expr: 'worried' } as any;
  const guard = { who: 'guard', x: 200, y: hip(1.15), s: 1.15, ...idle(f), expr: f > gd ? 'shock' : 'neutral', headRot: f > gd ? 14 : 0 } as any;
  const cash = { who: 'cashier', x: 880, y: hip(1.1), s: 1.1, flip: true, ...idle(f + 4), expr: f > cs ? 'shock' : 'neutral', headRot: f > cs ? -12 : 0 } as any;
  const man = { who: 'mannequin', x: 700, y: hip(1.2), s: 1.2, flip: true, lArm: [4, 0], rArm: [-4, 0], lLeg: [2, 0], rLeg: [-2, 0], expr: 'deadpan', headRot: f > mn ? 55 : 0 } as any;
  return (
    <Camera keys={[{ f: 0, x: 540, y: 1030, z: 1.2 }, { f: d, x: 540, y: 1010, z: 1.35 }]} ease={Easing.quadInOut}>
      <Boutique />
      <Shadow x={200} y={FL + 6} /><Shadow x={540} y={FL + 6} /><Shadow x={880} y={FL + 6} /><Shadow x={700} y={FL + 6} />
      <Stickman pose={man} />
      <Stickman pose={kid} /><Tag pose={kid} text="$3.72" f={f} />
      <Stickman pose={guard} /><Acc pose={guard} kind="cap" />
      <Stickman pose={cash} />
      {f > gd && f < cs && <g transform={`translate(330 ${FL - 390}) scale(${pop(f, gd)})`}><text textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={90} fill="#ff3b4e" stroke={INK} strokeWidth={12} paintOrder="stroke">!?</text></g>}
      {f > cs && f < mn && <g transform={`translate(740 ${FL - 440}) scale(${pop(f, cs)})`}><text textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={90} fill="#ff3b4e" stroke={INK} strokeWidth={12} paintOrder="stroke">!?</text></g>}
      {f > mn && <g transform={`translate(700 ${FL - 490}) scale(${pop(f, mn)})`}><text textAnchor="middle" fontFamily={FONT} fontWeight={700} fontSize={60} fill="#fff" stroke={INK} strokeWidth={10} paintOrder="stroke">*looks away*</text></g>}
    </Camera>
  );
};

// ---------- 3. interview ----------
export const BankInterview: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const why = wf(cfg, 'Why'), bc = wf(cfg, 'Because');
  const cand = { x: 330, y: hip(1.05), s: 1.05, ...idle(f), expr: f > bc ? 'worried' : 'neutral' } as any;
  const boss = { who: 'boss', x: 790, y: hip(1.15), s: 1.15, flip: true, ...idle(f + 5), expr: 'smug' } as any;
  return (
    <Camera keys={[{ f: 0, x: 540, y: 1030, z: 1.25 }, { f: d, x: 540, y: 1010, z: 1.42 }]} ease={Easing.quadInOut}>
      <Office />
      <Shadow x={330} y={FL + 6} /><Shadow x={790} y={FL + 6} />
      <Stickman pose={boss} /><Tag pose={boss} text="$84,200" tone="rich" f={f + 9} />
      <Table x={600} y={FL - 130} w={300} />
      <Stickman pose={cand} /><Tag pose={cand} text="$3.72" f={f} />
      {f >= why - 2 && f < bc && <Say x={690} y={540} lines={['Why should','we hire you?']} size={50} s={pop(f, why - 2)} tailX={60} />}
      {f >= bc - 2 && <Say x={520} y={540} lines={['Because my head says','I really need this.']} size={46} s={pop(f, bc - 2)} tailX={-40} />}
    </Camera>
  );
};

// ---------- 4. dating ----------
export const BankDate: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const no = wf(cfg, 'Nobody'), lk = wf(cfg, 'look');
  const left = f > lk + 8;
  const date = { who: 'date_f', x: left ? 740 + (f - lk - 8) * 12 : 760, y: hip(1.05), s: 1.05, flip: true, ...(left ? walk(f * 7, 0.9) : idle(f)), expr: f > no ? 'shock' : 'happy', ...(left ? { flip: false } : {}) } as any;
  const me = { x: 340, y: hip(1.05), s: 1.05, ...idle(f), expr: f > lk + 8 ? 'cry' : f > no ? 'worried' : 'happy' } as any;
  return (
    <Camera keys={[{ f: 0, x: 540, y: 1030, z: 1.25 }, { f: d, x: 540, y: 1010, z: 1.4 }]} ease={Easing.quadInOut}>
      <Cafe />
      <Shadow x={340} y={FL + 6} /><Shadow x={date.x} y={FL + 6} />
      <Table x={550} y={FL - 130} w={240} />
      <Stickman pose={date} /><Tag pose={date} text="$12,450" tone="rich" f={f + 9} />
      <Stickman pose={me} /><Tag pose={me} text="$3.72" f={f} />
      {f > no && f < lk + 8 && <g transform={`translate(760 ${FL - 520}) scale(${pop(f, no)})`}><text textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={110} fill="#ff3b4e" stroke={INK} strokeWidth={14} paintOrder="stroke">$ $</text></g>}
      {f > lk + 4 && <g transform={`translate(340 ${FL - 560}) scale(${pop(f, lk + 4)})`}><text textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={90} fill="#ff9aa8" stroke={INK} strokeWidth={12} paintOrder="stroke">x_x</text></g>}
    </Camera>
  );
};

// ---------- 5. billionaires in giant hats ----------
export const BankHats: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const hat = wf(cfg, 'hats'), st = wf(cfg, 'stares');
  const rich = [{ x: 260, n: '$2.1B' }, { x: 540, n: '$8.8B' }, { x: 820, n: '$5.4B' }];
  return (
    <Camera keys={[{ f: 0, x: 540, y: 880, z: 1.0 }, { f: d, x: 540, y: 960, z: 1.2 }]} ease={Easing.quadInOut}>
      <CityBG f={f} tod={0} id="sky_h" />
      {rich.map((r, i) => {
        const gy = FL + 20 + (i % 2) * 30;
        const pose = { who: ['rich1', 'rich2', 'rich3'][i], x: r.x, y: hip(1.2, gy), s: 1.2, ...idle(f + i * 6), expr: 'worried' } as any;
        const g = solve(pose);
        const drop = f < hat + i * 5 ? -500 : 0;
        return (
          <g key={i}>
            <Shadow x={r.x} y={gy + 6} />
            <Stickman pose={pose} />
            <g transform={`translate(0 ${drop * (1 - clamp((f - hat - i * 5 + 8) / 8))})`}><Acc pose={pose} kind="bigHat" /></g>
            {f > hat + 14 && <text x={r.x} y={g.head[1] - 290 * 1.2 - 14} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={58} fill="#5fd38d" stroke={INK} strokeWidth={10} paintOrder="stroke" opacity={0.65 + Math.sin(f * 0.4 + i) * 0.35}>{r.n}</text>}
          </g>
        );
      })}
      {f > st && [160, 420, 680, 920].map((x, i) => {
        const pose = { who: CROWD[i + 1], x, y: hip(0.7, FL + 60), s: 0.7, ...idle(f + i * 3), expr: 'shock', lArm: [160, 0] } as any;
        return <g key={i}><Shadow x={x} y={FL + 66} w={50} /><Stickman pose={pose} /></g>;
      })}
    </Camera>
  );
};

// ---------- 6. split the bill ----------
export const BankBill: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const sp = wf(cfg, 'precise'), wal = wf(cfg, 'wallet'), ret = wf(cfg, 'retired');
  const xs = [200, 420, 660, 880];
  return (
    <Camera keys={[{ f: 0, x: 540, y: 1030, z: 1.2 }, { f: d, x: 540, y: 1010, z: 1.35 }]} ease={Easing.quadInOut}>
      <Cafe />
      <Table x={540} y={FL - 130} w={560} />
      {xs.map((x, i) => {
        const pose = { who: [undefined, 'friend_m', 'rich3', 'c4'][i], x, y: hip(0.95), s: 0.95, flip: i > 1, ...idle(f + i * 4), expr: i === 0 && f > wal ? 'smug' : 'neutral' } as any;
        return <g key={i}><Shadow x={x} y={FL + 6} /><Stickman pose={pose} /><Tag pose={pose} text={['$3.72', '$120', '$2.4K', '$55'][i]} tone={['poor', 'mid', 'rich', 'mid'][i] as TagTone} f={f + i * 4} /></g>;
      })}
      {f < wal && <g transform={`translate(540 ${FL - 640}) scale(${pop(f, sp - 6)})`}>
        <rect x={-190} y={-150} width={380} height={290} rx={12} fill="#fff" stroke={INK} strokeWidth={6} />
        {[['Salad', '$9.50'], ['Pasta', '$14.25'], ['Water', '$0.00'], ['Split 4', '$5.94']].map(([a, b], i) => <g key={i} fontFamily={FONT} fontWeight={700} fontSize={38} fill={INK}><text x={-170} y={-84 + i * 66}>{a}</text><text x={170} y={-84 + i * 66} textAnchor="end">{b}</text></g>)}
      </g>}
      {f > wal && f < ret && <Say x={300} y={700} lines={['I forgot', 'my wallet...']} size={52} s={pop(f, wal)} tailX={-60} />}
      {f > ret && <g transform={`translate(540 600) scale(${pop(f, ret)}) rotate(-6)`}><rect x={-370} y={-100} width={740} height={200} rx={18} fill="#1b1b2f" stroke="#ff4d5e" strokeWidth={10} /><text y={-8} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={62} fill="#ff4d5e">EXCUSE DENIED</text><text y={64} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={52} fill="#fff">RETIRED FOREVER</text></g>}
    </Camera>
  );
};

// ---------- 7. pickpockets ----------
export const BankThief: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const tw = wf(cfg, 'twist'), pi = wf(cfg, 'pick'), look = wf(cfg, 'look');
  const crowd = [{ x: 180, n: '$310', t: 'mid' }, { x: 440, n: '$450K', t: 'rich' }, { x: 900, n: '$62', t: 'poor' }];
  const grab = f > pi;
  const thief = { who: 'thief', x: 640 - (grab ? 0 : 0), y: hip(1.0, FL + 20), s: 1.0, flip: true, ...idle(f), expr: f > look ? 'smug' : 'neutral', lArm: f > look && f < pi ? [-10, 60] : [10, 10], rArm: grab ? [-70, 30] : [-6, 12], headRot: f > look && f < pi ? -18 : 0 } as any;
  return (
    <Camera keys={[{ f: 0, x: 540, y: 960, z: 1.1 }, { f: d, x: 480, y: 990, z: 1.35 }]} ease={Easing.quadInOut}>
      <CityBG f={f} tod={0} id="sky_t" />
      {crowd.map((c, i) => {
        const pose = { who: ['c1', 'c5', 'c4'][i], x: c.x, y: hip(1.05, FL + 20), s: 1.05, ...idle(f + i * 7), expr: 'happy' } as any;
        return <g key={i}><Shadow x={c.x} y={FL + 26} /><Stickman pose={pose} /><Tag pose={pose} text={c.n} tone={c.t as TagTone} f={f + i * 5} big={c.t === 'rich' && f > look ? 1.15 + Math.sin(f * 0.4) * 0.05 : 1} /></g>;
      })}
      <Shadow x={640} y={FL + 26} />
      <Stickman pose={thief} /><Acc pose={thief} kind="beanie" /><Acc pose={thief} kind="mask" />
      {f > look && f < pi + 10 && <g transform={`translate(640 ${FL - 400})`}><text textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={64} fill="#ffe14d" stroke={INK} strokeWidth={10} paintOrder="stroke">👀</text></g>}
      {grab && [0, 1, 2].map((i) => { const t = clamp((f - pi - i * 3) / 26); return <g key={i} transform={`translate(${440 + (640 - 440) * t} ${FL - 160 - Math.sin(t * Math.PI) * 140}) rotate(${i * 30 + t * 240})`} opacity={1 - Math.max(0, t - 0.8) * 5}><rect x={-34} y={-20} width={68} height={40} rx={6} fill="#5fd38d" stroke={INK} strokeWidth={4} /></g>; })}
    </Camera>
  );
};

// ---------- 8. poorest = safest ----------
export const BankSafe: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const sf = wf(cfg, 'safe'), pr = wf(cfg, 'poorest');
  const kid = { x: 540, y: hip(1.3, FL + 20), s: 1.3, ...idle(f), expr: f > sf ? 'smug' : 'worried', rArm: f > sf ? [150, 10] : [-6, 12] } as any;
  const thiefX = interpolate(f, [0, 30], [-100, 330], { easing: Easing.out });
  const thief = { who: 'thief', x: f < 50 ? thiefX : 330 - (f - 50) * 8, y: hip(1.0, FL + 20), s: 1.0, ...(f < 50 ? walk(thiefX * 2, 0.8) : walk(f * 10, 0.8)), flip: f >= 50, expr: f > 30 ? 'sad' : 'neutral' } as any;
  return (
    <Camera keys={[{ f: 0, x: 540, y: 1010, z: 1.15 }, { f: d, x: 540, y: 1000, z: 1.4 }]} ease={Easing.quadInOut}>
      <CityBG f={f} tod={0} id="sky_s" />
      <Shadow x={540} y={FL + 26} /><Shadow x={thief.x} y={FL + 26} />
      <Stickman pose={thief} /><Acc pose={thief} kind="beanie" /><Acc pose={thief} kind="mask" />
      <Stickman pose={kid} /><Tag pose={kid} text="$3.72" f={f} />
      {f > 30 && f < 60 && <Say x={300} y={720} lines={['...nothing.']} size={58} s={pop(f, 30)} fill="#f3f3f3" tailX={-60} />}
      {f > pr && (
        <g transform={`translate(540 ${FL - 520}) scale(${pop(f, pr)}) rotate(-5)`}>
          <rect x={-380} y={-100} width={760} height={200} rx={28} fill="#5fd38d" stroke={INK} strokeWidth={10} />
          <text y={-8} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={66} fill="#fff" stroke={INK} strokeWidth={9} paintOrder="stroke">POOREST =</text>
          <text y={70} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={80} fill="#ffe14d" stroke={INK} strokeWidth={10} paintOrder="stroke">SAFEST</text>
        </g>
      )}
    </Camera>
  );
};
