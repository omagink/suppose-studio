// GREG'S COUNTRY Day 6 (built 2026-12-08): the housing build (vote reveal), the FLAG goes up, the water crisis, new vote.
// Growth rule (owner 12-07): what gets built stays in every later episode. HOUSING = '1' tower | '2' ten small houses.
import React from 'react';
import { useCurrentFrame, pop, clamp } from '../engine';
import { FONT_HEAD } from '../theme';
import type { ShotProps } from '../types';
import { wf } from './common';
import { mkKeys, gregMood, LAKE, GX, GY } from './greg';
import type { Pt } from './greg';
import { Stage, Hud, Opt, CH } from './greg2';
import { Vig, Pill } from './greg4';
import { hudT, way, DOOR, lerp, ease, REST_L, REST_R } from './greg5';
import { Hero, Casino, Tank } from './greg6';
import { Base, Tent, TENTS, Coins } from './greg7';
import FLAG6 from '../../topics/greg6-flag.json';
const FLAGC: string[] = (FLAG6 as { colors: string[] }).colors;
const HAS_FLAG = FLAGC.length > 0;

// HUD numbers. Citizens = IG followers + YT subscribers (40 + 162, read 2026-12-08 13:10 ET).
// Treasury: Day 5 showed $248 (+ casino tax). Building costs: tower $200, ten houses $100 (said on screen).
// The posting run may update these from fresh reads and re-render (see ready/greg-day6/notes.md).
export const CIT6 = '202', TRE6 = '$248';
export const TWX = 960, TWY = 1050;
export const COST: Record<string, number> = { '1': 200, '2': 100 };
const after$ = (opt: string) => `$${248 - COST[opt]}`;

/* ------------------------------------------------------------------ housing props */
export const TowerBig: React.FC<{ f: number; x: number; y: number; s?: number; rise?: number }> = ({ f, x, y, s = 1, rise = 1 }) => {
  const h = 300 * ease(clamp(rise));
  if (h < 2) return null;
  const floors = Math.ceil(6 * clamp(rise));
  return (
    <g transform={`translate(${x} ${y}) scale(${s})`}>
      <ellipse cx={0} cy={4} rx={90} ry={16} fill="#000" opacity={0.2} />
      <rect x={-64} y={-h} width={128} height={h} rx={8} fill="#c9d3e6" stroke="#2a3350" strokeWidth={6} />
      {Array.from({ length: floors }, (_, r) => [0, 1, 2].map((c) => {
        const yy = -40 - (r + 1) * 44;
        if (-yy > h - 6) return null;
        const lit = (r * 3 + c + Math.floor(f / 20)) % 5 !== 0;
        return <rect key={`${r}${c}`} x={-46 + c * 33} y={yy} width={24} height={30} rx={3} fill={lit ? '#ffd86b' : '#5a6a90'} />;
      }))}
      <rect x={-18} y={-42} width={36} height={42} fill="#2a3350" />
      {rise >= 1 && <g><rect x={-70} y={-h - 10} width={140} height={14} rx={5} fill="#2a3350" /><rect x={-4} y={-h - 52} width={8} height={44} fill="#2a3350" /></g>}
    </g>
  );
};
const HCOL = ['#ffb36b', '#8fd18f', '#8fbfff', '#ff9fc8', '#ffe07a'];
export const SmallHouse: React.FC<{ x: number; y: number; s: number; k: number }> = ({ x, y, s, k }) => (
  <g transform={`translate(${x} ${y}) scale(${s})`}>
    <ellipse cx={0} cy={4} rx={62} ry={10} fill="#000" opacity={0.18} />
    <rect x={-50} y={-62} width={100} height={62} rx={4} fill={HCOL[k % 5]} stroke="#2a1d14" strokeWidth={6} />
    <path d="M -62 -58 L 0 -112 L 62 -58 Z" fill={['#c0396b', '#3d6fd1', '#7a4b26'][k % 3]} stroke="#2a1d14" strokeWidth={6} strokeLinejoin="round" />
    <rect x={-12} y={-36} width={24} height={36} rx={3} fill="#5a3a20" />
    <rect x={-40} y={-48} width={20} height={18} rx={3} fill="#bfe6ff" stroke="#2a1d14" strokeWidth={3} />
    <rect x={20} y={-48} width={20} height={18} rx={3} fill="#bfe6ff" stroke="#2a1d14" strokeWidth={3} />
  </g>
);
// ten small houses on the old tent field (two staggered rows of five)
export const HOUSES10: [number, number][] = [[560, 960], [660, 945], [760, 960], [870, 945], [975, 960], [610, 1045], [715, 1035], [820, 1050], [925, 1035], [1035, 1050]];
export const Houses10: React.FC<{ f: number; at: number }> = ({ f, at }) => (
  <g>{HOUSES10.map(([x, y], k) => {
    const t0 = at + k * 4;
    if (f < t0) return null;
    return <SmallHouse key={k} x={x} y={y} s={0.62 * Math.min(pop(f, t0), 1.1)} k={k} />;
  })}</g>
);
/* the built housing, as it stands after Day 6 (used in every later shot) */
export const Housing: React.FC<{ f: number; opt: string }> = ({ f, opt }) => opt === '1'
  ? <TowerBig f={f} x={TWX} y={TWY} s={1.15} />
  : <Houses10 f={f} at={-99} />;

/* tents collapsing: each tent shrinks and drops away, staggered */
const TentsDown: React.FC<{ f: number; at: number }> = ({ f, at }) => (
  <g>{TENTS.map(([x, y, c], k) => {
    const t = clamp((f - at - k * 2) / 8);
    if (t >= 1) return null;
    const wob = f < at ? Math.sin(f * 0.9 + k) * 4 : 0;
    return <g key={k} transform={`translate(${x + wob} ${y + t * 30}) scale(${1 - t}) translate(${-x} ${-y})`}><Tent f={f} x={x} y={y} s={0.62} col={c} at={-99} k={k} /></g>;
  })}</g>
);
const Dust: React.FC<{ f: number; at: number; x: number; y: number }> = ({ f, at, x, y }) => {
  const t = (f - at) / 22;
  if (t < 0 || t > 1) return null;
  return <g opacity={1 - t}>{Array.from({ length: 9 }, (_, i) => {
    const a = (i / 9) * Math.PI * 2;
    return <circle key={i} cx={x + Math.cos(a) * 170 * t} cy={y + Math.sin(a) * 50 * t - 20} r={26 + 30 * t} fill="#efe3c8" />;
  })}</g>;
};

/* ------------------------------------------------------------------ reveal: the tents come down, the build goes up */
export const Gr6Build: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const opt: string = cfg.props?.opt ?? '1';
  const wDown = wf(cfg, 'down...'), wUp = opt === '1' ? wf(cfg, 'tower') : wf(cfg, 'houses'), wBed = wf(cfg, 'bed.');
  const keys = mkKeys(d, (g) => { const [x, y, z] = way(g, [[0, 800, 1010, 1.45], [10, 780, 1000, 1.3], [wUp, 740, 970, 1.15], [wBed, 600, 1010, 1.06], [d, 600, 1020, 1.1]]); return { x, y, z, r: lerp(-1, 1, clamp(g / d)) }; },
    [{ at: 0, amt: 0.1 }, { at: wDown, amt: 0.08 }, { at: wUp + 6, amt: 0.1 }, { at: wBed, amt: 0.05 }]);
  const cheer = f >= wBed;
  const mood = gregMood(cfg, f, { brow: cheer ? 0.8 : 0.3, look: [6, -2], tilt: Math.sin(f * 0.1) * 2 });
  const arms = cheer || (f >= wUp && f < wUp + 30);
  const hl: Pt = arms ? [-128 + Math.sin(f * 0.5) * 12, -300] : REST_L;
  const hr: Pt = arms ? [132 + Math.sin(f * 0.5 + 1) * 12, -300] : REST_R;
  const rise = clamp((f - wUp + 4) / 26);
  const coinsAt = wUp + 10;
  return (
    <>
      <Stage f={f} keys={keys} mood={mood} hl={hl} hr={hr}
        before={<Base f={f} mouth={cheer ? 'o' : 'smile'}>
          <Casino f={f} b={1} />
          <TentsDown f={f} at={0} />
          <Dust f={f} at={4} x={800} y={1000} />
          {opt === '1' ? <TowerBig f={f} x={TWX} y={TWY} s={1.15} rise={rise} /> : <Houses10 f={f} at={wUp - 4} />}
          <Coins f={f} from={{ x: CH.x, y: CH.y - 40 }} to={{ x: opt === '1' ? TWX : 800, y: 900 }} at={coinsAt} n={8} />
        </Base>}
        after={<Hero f={f} x={470} y={1250} at={-99} />} />
      <Vig a={0.4} />
      <Hud f={f} tiles={hudT(CIT6, f >= coinsAt + 20 ? after$(opt) : TRE6)} hot={{ tre: coinsAt + 20 }} plus={[{ k: 'tre', at: coinsAt + 22, text: `-$${COST[opt]}` }]} />
      <Pill f={f} at={0} until={wBed} text={opt === '1' ? '1 WON: APARTMENT TOWER' : '2 WON: 10 SMALL HOUSES'} y={440} w={880} size={46} col={opt === '1' ? '#7ea8ff' : '#ffb36b'} />
      <Pill f={f} at={wBed} text="NO MORE TENTS" y={440} w={620} size={52} col="#7dff9a" />
    </>
  );
};

/* ------------------------------------------------------------------ the flag goes up (props.colors = stripe colours, props.names = labels) */
export const Flag: React.FC<{ f: number; x: number; y: number; s: number; up: number; colors: string[] }> = ({ f, x, y, s, up, colors }) => {
  const top = -560, h = 150, w = 230, yTop = lerp(-150, top, ease(clamp(up)));
  const sw = (k: number) => Math.sin(f * 0.22 + k) * 6;
  const n = Math.max(1, colors.length), band = h / n;
  const clip = `flagclip${x}`;
  const wave = `M 8 ${yTop} Q ${w * 0.3} ${yTop - 12 + sw(0)} ${w * 0.55} ${yTop + sw(1)} Q ${w * 0.8} ${yTop + 12 + sw(2)} ${w} ${yTop + sw(3)} L ${w} ${yTop + h + sw(3)} Q ${w * 0.8} ${yTop + h + 12 + sw(2)} ${w * 0.55} ${yTop + h + sw(1)} Q ${w * 0.3} ${yTop + h - 12 + sw(0)} 8 ${yTop + h} Z`;
  return (
    <g transform={`translate(${x} ${y}) scale(${s})`}>
      <ellipse cx={0} cy={6} rx={46} ry={12} fill="#1a6a3a" opacity={0.5} />
      <rect x={-8} y={top - 10} width={16} height={-top + 14} rx={8} fill="#e9e3d6" stroke="#9a9484" strokeWidth={3} />
      <circle cx={0} cy={top - 18} r={15} fill="#ffd84d" stroke="#b98a00" strokeWidth={3} />
      <defs><clipPath id={clip}><path d={wave} /></clipPath></defs>
      <g clipPath={`url(#${clip})`}>
        {colors.map((c, k) => <rect key={k} x={0} y={yTop - 20 + k * band + (k ? 20 : 0)} width={w + 20} height={band + (k ? 0 : 20) + (k === n - 1 ? 30 : 0)} fill={c} />)}
        <circle cx={w * 0.5} cy={yTop + h / 2} r={30} fill="#fff" opacity={0.92} />
        <text x={w * 0.5} y={yTop + h / 2 + 14} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={40} fill="#14182e">G</text>
      </g>
      <path d={wave} fill="none" stroke="#14182e" strokeWidth={5} opacity={0.5} />
    </g>
  );
};
const Confetti: React.FC<{ f: number; at: number; colors: string[] }> = ({ f, at, colors }) => {
  if (f < at) return null;
  return <g>{Array.from({ length: 36 }, (_, i) => {
    const t = (f - at) / 40 + (i % 6) * 0.02;
    const x = 140 + ((i * 97) % 800) + Math.sin(f * 0.1 + i) * 30, y = 380 + t * 900 + ((i * 53) % 200);
    if (y > 1500) return null;
    return <rect key={i} x={x} y={y} width={18} height={30} rx={4} fill={colors[i % colors.length]} transform={`rotate(${(f * 7 + i * 40) % 360} ${x} ${y})`} opacity={0.95} />;
  })}</g>;
};
export const Gr6Flag: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const opt: string = cfg.props?.opt ?? '1';
  const colors: string[] = HAS_FLAG ? FLAGC : ['#e84a4a', '#ffffff', '#3d6fd1'];
  const names: string = (FLAG6 as { names: string }).names ?? '';
  const wCol = wf(cfg, 'colors...'), wFlag = wf(cfg, 'flag!');
  const FX = GX - 122, FY = GY - 14;
  const keys = mkKeys(d, (g) => { const [x, y, z] = way(g, [[0, FX + 120, FY - 260, 1.25], [wCol, FX + 100, FY - 300, 1.35], [wFlag, FX + 120, FY - 330, 1.5], [d, FX + 140, FY - 300, 1.42]]); return { x, y, z, r: 0 }; },
    [{ at: 0, amt: 0.06 }, { at: wFlag, amt: 0.12 }]);
  const up = clamp((f - 2) / Math.max(10, wFlag - 2));
  const mood = gregMood(cfg, f, { brow: 0.8, look: [-6, -4], tilt: Math.sin(f * 0.12) * 2 });
  const salute = f >= wFlag;
  const hl: Pt = salute ? [-128 + Math.sin(f * 0.5) * 12, -300] : REST_L;
  return (
    <>
      <Stage f={f} keys={keys} mood={mood} hl={hl} hr={REST_R} flag={0}
        before={<Base f={f} mouth="o"><Casino f={f} b={1} /><Housing f={f} opt={opt} /></Base>}
        after={<g><Hero f={f} x={470} y={1250} at={-99} /><Flag f={f} x={FX} y={FY} s={0.62} up={up} colors={colors} /></g>} />
      <Vig a={0.35} />
      <Confetti f={f} at={wFlag} colors={colors} />
      <Hud f={f} tiles={hudT(CIT6, after$(opt))} />
      <Pill f={f} at={0} until={wFlag} text={names ? `YOUR COLOURS: ${names}` : 'YOUR COLOURS'} y={440} w={names.length > 14 ? 960 : 820} size={names.length > 14 ? 40 : 46} col="#ffd84d" />
      <Pill f={f} at={wFlag} text="WE HAVE A FLAG!" y={440} w={700} size={54} col="#7dff9a" />
      {f >= wFlag && f < wFlag + 3 && <rect width={1080} height={1920} fill="#fff" opacity={0.3} />}
    </>
  );
};

/* ------------------------------------------------------------------ water crisis: the lake turns green */
const Slime: React.FC<{ f: number; g: number }> = ({ f, g }) => {
  if (g <= 0) return null;
  return (
    <g opacity={g}>
      <ellipse cx={LAKE.x} cy={LAKE.y} rx={LAKE.rx} ry={LAKE.ry} fill="#55701a" stroke="#2f3f0c" strokeWidth={6} />
      <ellipse cx={LAKE.x - 30} cy={LAKE.y - 12} rx={LAKE.rx * 0.6} ry={LAKE.ry * 0.45} fill="#6e8f22" opacity={0.8} />
      {[[-60, 8], [50, -6]].map(([dx, dy], i) => <g key={i} transform={`translate(${LAKE.x + dx} ${LAKE.y + dy}) rotate(${i ? 170 : 10})`}><path d="M -26 0 Q 0 -16 22 0 Q 0 16 -26 0 Z" fill="#d9d2b8" stroke="#2f3f0c" strokeWidth={3} /><path d="M 22 0 L 36 -12 L 36 12 Z" fill="#d9d2b8" stroke="#2f3f0c" strokeWidth={3} /><path d="M -14 -6 L -10 6 M -4 -8 L 0 8 M 6 -7 L 10 7" stroke="#2f3f0c" strokeWidth={2.5} /><path d="M -20 -4 l 5 5 m 0 -5 l -5 5" stroke="#2f3f0c" strokeWidth={2.5} /></g>)}
      {Array.from({ length: 7 }, (_, i) => <circle key={i} cx={LAKE.x - 110 + i * 36} cy={LAKE.y - 10 + ((i * 17) % 26)} r={(6 + ((f / 5 + i * 3) % 8)) * g} fill="#a9c94a" opacity={0.8} />)}
      {[0, 1, 2].map((i) => <path key={i} d={`M ${LAKE.x - 60 + i * 50} ${LAKE.y - 60 - ((f * 1.2 + i * 20) % 50)} q 8 -12 0 -24 q -8 -12 0 -24`} stroke="#9bc43c" strokeWidth={6} fill="none" strokeLinecap="round" opacity={0.6} />)}
    </g>
  );
};
const Cup: React.FC<{ x: number; y: number; s?: number }> = ({ x, y, s = 1 }) => (
  <g transform={`translate(${x} ${y}) scale(${s})`}>
    <path d="M -22 -40 L 22 -40 L 16 10 L -16 10 Z" fill="#fff" stroke="#2a3350" strokeWidth={5} />
    <path d="M -19 -20 L 19 -20 L 16 8 L -16 8 Z" fill="#7fae2e" />
  </g>
);
export const Gr6Water: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const opt: string = cfg.props?.opt ?? '1';
  const wGreen = wf(cfg, 'green...'), wDrink = wf(cfg, 'drink.');
  const keys = mkKeys(d, (g) => { const [x, y, z] = way(g, [[0, 640, 1020, 1.08], [wGreen - 6, LAKE.x - 40, LAKE.y + 60, 1.5], [wDrink, LAKE.x - 60, LAKE.y + 90, 1.6], [d, LAKE.x - 80, LAKE.y + 110, 1.66]]); return { x, y, z, r: 0 }; },
    [{ at: 0, amt: 0.05 }, { at: wGreen, amt: 0.1 }, { at: wDrink, amt: 0.08 }]);
  const g = clamp((f - wGreen + 6) / 20);
  const mood = gregMood(cfg, f, { brow: -0.8 * g, look: [8, -4], tilt: f >= wDrink ? -3 : 0 });
  return (
    <>
      <Stage f={f} keys={keys} mood={mood} flag={HAS_FLAG ? 0 : 1}
        before={<Base f={f} mouth={f >= wGreen ? 'o' : 'smile'}><Casino f={f} b={1} /><Slime f={f} g={g} /><Housing f={f} opt={opt} /></Base>}
        after={<g><Hero f={f} x={470} y={1250} at={-99} /><FlagUp f={f} opt={opt} cfg={cfg} />
          {f >= wDrink && <g><Cup x={LAKE.x - 150} y={LAKE.y + 150 - Math.abs(Math.sin(f * 0.3)) * 10} /><Cup x={LAKE.x + 20} y={LAKE.y + 170 - Math.abs(Math.sin(f * 0.3 + 1)) * 10} /></g>}</g>} />
      <Vig a={0.45} />
      <Hud f={f} tiles={hudT(CIT6, after$(opt))} />
      <Pill f={f} at={0} until={wGreen} text="NEW PROBLEM" y={440} w={560} col="#ff9f6b" size={54} />
      <Pill f={f} at={wGreen} text="WATER CRISIS" y={440} w={620} col="#ff4d6d" size={54} />
    </>
  );
};
// the flag stays up in every shot after it is raised
const FlagUp: React.FC<{ f: number; opt: string; cfg: ShotProps['cfg'] }> = ({ f }) => {
  if (!HAS_FLAG) return null;
  return <Flag f={f} x={GX - 122} y={GY - 14} s={0.62} up={1} colors={FLAGC} />;
};

/* ------------------------------------------------------------------ the choice: a well or a water tower (+ name the street) */
const Well: React.FC<{ x: number; y: number; s?: number }> = ({ x, y, s = 1 }) => (
  <g transform={`translate(${x} ${y}) scale(${s})`}>
    <ellipse cx={0} cy={6} rx={80} ry={16} fill="#000" opacity={0.2} />
    <rect x={-60} y={-50} width={120} height={56} rx={12} fill="#a9a9b8" stroke="#4a4a5a" strokeWidth={6} />
    {[-36, 0, 36].map((bx) => <rect key={bx} x={bx - 14} y={-44} width={26} height={18} rx={4} fill="#8d8d9e" />)}
    <rect x={-54} y={-150} width={10} height={100} fill="#7a4b26" /><rect x={44} y={-150} width={10} height={100} fill="#7a4b26" />
    <path d="M -76 -140 L 0 -196 L 76 -140 Z" fill="#c0396b" stroke="#2a1d14" strokeWidth={6} strokeLinejoin="round" />
    <rect x={-10} y={-120} width={20} height={26} rx={4} fill="#8a5a33" />
  </g>
);
const WaterTower: React.FC<{ x: number; y: number; s?: number }> = ({ x, y, s = 1 }) => (
  <g transform={`translate(${x} ${y}) scale(${s})`}>
    <ellipse cx={0} cy={6} rx={90} ry={16} fill="#000" opacity={0.2} />
    <path d="M -60 0 L -40 -200 M 60 0 L 40 -200 M -55 -60 L 50 -130 M 55 -60 L -50 -130" stroke="#5a6a90" strokeWidth={10} strokeLinecap="round" />
    <rect x={-80} y={-300} width={160} height={110} rx={40} fill="#5fb8ff" stroke="#2a3350" strokeWidth={7} />
    <path d="M -80 -300 Q 0 -350 80 -300" fill="#3d8fd1" stroke="#2a3350" strokeWidth={7} />
    <text y={-230} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={40} fill="#fff">H2O</text>
  </g>
);
export const Gr6Cta: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const opt: string = cfg.props?.opt ?? '1';
  const wOne = wf(cfg, 'One:'), wTwo = wf(cfg, 'Two:'), wCom = wf(cfg, 'Comment'), wSt = wf(cfg, 'street!'), wFol = wf(cfg, 'Follow');
  const keys = mkKeys(d, (g) => { const [x, y, z] = way(g, [[0, 600, 1030, 1.1], [wCom, 580, 1040, 1.06], [d, 570, 1035, 1.12]]); return { x, y, z, r: lerp(-1, 1, clamp(g / d)) }; },
    [{ at: wOne, amt: 0.05 }, { at: wTwo, amt: 0.05 }, { at: wCom, amt: 0.05 }, { at: wSt, amt: 0.08 }]);
  const exc = clamp((f - wCom) / 6);
  const mood = gregMood(cfg, f, { brow: 0.6 * exc, tilt: Math.sin(f * 0.09) * 2 });
  const hl: Pt = f >= wCom && f < wSt ? [-128 + Math.sin(f * 0.5) * 12, -300] : REST_L;
  const hr: Pt = f >= wCom && f < wSt ? [132 + Math.sin(f * 0.5 + 1) * 12, -300] : REST_R;
  const ghost = (at: number, until: number) => clamp((f - at) / 8) * (1 - clamp((f - until) / 8)) * 0.9;
  const sp = clamp((f - wSt) / 10);
  return (
    <>
      <Stage f={f} keys={keys} mood={mood} hl={hl} hr={hr} flag={HAS_FLAG ? 0 : 1}
        before={<Base f={f}><Casino f={f} b={1} /><Slime f={f} g={1} /><Housing f={f} opt={opt} />
          <g opacity={ghost(wOne, wTwo)}><Well x={880} y={1200} s={1.25} /></g>
          <g opacity={ghost(wTwo, wCom)}><WaterTower x={880} y={1210} s={1.1} /></g>
          {sp > 0 && <g transform={`translate(830 1230) scale(${ease(sp)})`}>
            <rect x={-6} y={-150} width={12} height={150} fill="#5a6a90" />
            <rect x={-160} y={-204} width={320} height={66} rx={12} fill="#2f8f4e" stroke="#fff" strokeWidth={5} />
            <text y={-158} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={34} fill="#fff">??? STREET</text>
          </g>}
        </Base>}
        after={<g><Hero f={f} x={470} y={1250} at={-99} /><FlagUp f={f} opt={opt} cfg={cfg} /></g>} />
      <Vig a={0.4} />
      <Hud f={f} tiles={hudT(CIT6, after$(opt))} hot={{ cit: wFol }} plus={[{ k: 'cit', at: wFol + 2, text: '+1' }]} />
      <Pill f={f} at={0} until={wSt} text="DAY 6: CLEAN WATER?" y={440} w={760} size={48} />
      {f < wSt && <Opt f={f} at={wOne} y={560} n={1} text="DIG A WELL" col="#9be07a" />}
      {f < wSt && <Opt f={f} at={wTwo} y={690} n={2} text="WATER TOWER" col="#5fb8ff" />}
      <Pill f={f} at={wSt} text="NAME OUR FIRST STREET" y={560} w={880} size={44} col="#ffe14d" />
      <Pill f={f} at={wSt} text="COMMENT:  1  or  2" y={690} w={600} size={44} col="#7dff9a" />
    </>
  );
};
