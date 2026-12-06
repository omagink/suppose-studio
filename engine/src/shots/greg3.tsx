// GREG'S COUNTRY Day 2 (flag vote): the stranger steals from the treasury and leaves a skull flag. Original art only.
import React from 'react';
import { useCurrentFrame, Easing, pop, clamp, interpolate } from '../engine';
import { FONT_HEAD } from '../theme';
import type { ShotProps } from '../types';
import { wf } from './common';
import { mkKeys, gregMood } from './greg';
import type { Pt } from './greg';
import { Stage, Hud, T_CIT, T_TRE, Chest, CH } from './greg2';

const lerp = (a: number, b: number, t: number) => a + (b - a) * t;
const REST_L: Pt = [-88, -132], REST_R: Pt = [88, -132];
const SKX = 300, SKY = 1330;

/** screen-space mood: dawn tint (fades out) + dark vignette that deepens with drama */
const Mood: React.FC<{ dawn: number; vig: number; red?: number }> = ({ dawn, vig, red = 0 }) => (
  <g pointerEvents="none">
    <defs>
      <linearGradient id="d2Dawn" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#1b2a6b" /><stop offset="0.55" stopColor="#ff8a5c" /><stop offset="1" stopColor="#ffd08a" /></linearGradient>
      <radialGradient id="d2Vig" cx="0.5" cy="0.5" r="0.75"><stop offset="0.55" stopColor="#000" stopOpacity={0} /><stop offset="1" stopColor="#0a0414" stopOpacity={0.85} /></radialGradient>
    </defs>
    {dawn > 0 && <rect x={0} y={0} width={1080} height={1920} fill="url(#d2Dawn)" opacity={dawn * 0.45} />}
    <rect x={0} y={0} width={1080} height={1920} fill="url(#d2Vig)" opacity={vig} />
    {red > 0 && <rect x={0} y={0} width={1080} height={1920} fill="#ff1f3d" opacity={red * 0.22} />}
  </g>
);

const DayPill: React.FC<{ f: number; at: number; text: string; y?: number }> = ({ f, at, text, y = 440 }) => {
  if (f < at) return null;
  const p = Math.min(pop(f, at), 1.06);
  return (
    <g transform={`translate(540 ${y}) scale(${p})`}>
      <rect x={-250} y={-44} width={500} height={88} rx={44} fill="#14182e" stroke="#ffd84d" strokeWidth={6} />
      <text y={20} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={52} fill="#ffd84d" letterSpacing={3}>{text}</text>
    </g>
  );
};

const SkullFlag: React.FC<{ f: number; at: number }> = ({ f, at }) => {
  if (f < at) return null;
  const t = f - at, rise = Easing.out(clamp(t / 12)), w = Math.sin(f * 0.3) * 5;
  return (
    <g transform={`translate(${SKX} ${SKY})`}>
      <ellipse cx={0} cy={4} rx={44} ry={10} fill="#1f6e3e" opacity={0.55} />
      <g transform={`scale(1 ${rise})`}>
        <rect x={-5} y={-230} width={10} height={232} rx={4} fill="#1a1624" />
        <circle cy={-234} r={9} fill="#5b4b7a" />
        <path d={`M 5 -222 Q ${60 + w} ${-236 + w} 124 -222 L 124 ${-132 + w * 0.4} Q ${64 + w} ${-120 - w} 5 ${-134} Z`} fill="#15101f" stroke="#5b4b7a" strokeWidth={4} />
        <g transform={`translate(${64 + w * 0.5} ${-178})`}>
          <ellipse rx={30} ry={28} fill="#f4f0ff" /><rect x={-16} y={14} width={32} height={20} rx={5} fill="#f4f0ff" />
          <ellipse cx={-11} cy={-2} rx={8} ry={10} fill="#15101f" /><ellipse cx={11} cy={-2} rx={8} ry={10} fill="#15101f" />
          <circle cx={-11} cy={-2} r={3.5} fill="#ff2f4d" /><circle cx={11} cy={-2} r={3.5} fill="#ff2f4d" />
          <path d="M 0 8 L -4 16 L 4 16 Z" fill="#15101f" />
          <path d="M -8 24 V 32 M 0 24 V 32 M 8 24 V 32" stroke="#15101f" strokeWidth={3} />
        </g>
      </g>
    </g>
  );
};

/* ------------------------------------------------------------------ beat 1: "Day 2. Greg woke up. And the treasury was light." */
export const GrD2Open: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const wDay = wf(cfg, 'Day'), wWoke = wf(cfg, 'woke'), wTre = wf(cfg, 'treasury'), wLight = wf(cfg, 'light');
  const keys = mkKeys(d, (g) => {
    const t = clamp(g / d), e = Easing.inOut(t), toChest = Easing.inOut(clamp((g - wTre) / 24));
    return { x: lerp(lerp(520, 545, e), 670, toChest), y: lerp(lerp(1050, 1030, e), 1060, toChest), z: lerp(lerp(3.3, 2.5, e), 2.1, toChest), r: lerp(-2, 2, e) };
  }, [{ at: wWoke, amt: 0.07 }, { at: wLight, amt: 0.06 }]);
  const sleepy = 1 - clamp((f - wWoke) / 10);
  const mood = gregMood(cfg, f, { blink: sleepy > 0.2 ? 0.25 : (f % 58) < 3 ? 0.1 : 1, brow: -0.3 * clamp((f - wTre) / 8), look: [lerp(0, 8, clamp((f - wTre) / 10)), 2] });
  const before = <Chest x={CH.x} y={CH.y} open f={f} />;
  return (
    <>
      <Stage f={f} keys={keys} mood={mood} before={before} />
      <Mood dawn={1 - clamp(f / 70)} vig={0.55} />
      <DayPill f={f} at={wDay} text="DAY 2" />
      <Hud f={f} tiles={[T_CIT(wTre, '23'), T_TRE(wTre, '$93')]} hot={{ tre: wLight }} />
    </>
  );
};

/* ------------------------------------------------------------------ beat 2: the theft: $93 -> $41, skull flag on the beach */
export const GrD2Theft: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const wYes = wf(cfg, 'yesterday'), wNow = wf(cfg, 'Now'), wSome = wf(cfg, 'Somebody'), wFlag = wf(cfg, 'flag'), wBeach = wf(cfg, 'beach');
  const keys = mkKeys(d, (g) => {
    const toChest = Easing.inOut(clamp(g / 18)), toBeach = Easing.inOut(clamp((g - (wFlag - 6)) / 22));
    return { x: lerp(lerp(560, 670, toChest), 400, toBeach), y: lerp(lerp(1050, 1060, toChest), 1230, toBeach), z: lerp(lerp(2.4, 2.1, toChest), 1.9, toBeach), r: lerp(1, -2, toBeach) };
  }, [{ at: wNow, amt: 0.1 }, { at: wSome, amt: 0.07 }, { at: wFlag, amt: 0.1 }]);
  const shock = clamp((f - wNow) / 5);
  const mood = gregMood(cfg, f, { brow: 0.9 * shock, look: [lerp(0, 8, clamp((f - wSome) / 8)), 3], tilt: Math.sin(f * 0.07) * 1.2 - shock * 3 });
  const lost = f >= wNow + 4;
  const shake = f >= wNow && f < wNow + 12 ? Math.sin(f * 2.2) * 8 * (1 - (f - wNow) / 12) : 0;
  const before = (
    <g>
      <Chest x={CH.x} y={CH.y} open f={f} bump={f >= wNow && f < wNow + 8 ? 1 : 0} />
      {[[690, 1170], [630, 1220], [560, 1262], [480, 1300], [400, 1320]].map(([x, y], i) => f >= wSome + i * 3 && (
        <g key={i} transform={`translate(${x} ${y}) scale(${0.28 * Math.min(pop(f, wSome + i * 3), 1.05)})`}>
          <circle r={26} fill="url(#gCoin)" stroke="#b97a0a" strokeWidth={4} />
        </g>
      ))}
    </g>
  );
  const after = <SkullFlag f={f} at={wFlag + 4} />;
  const treV = f >= wYes ? (lost ? '$41' : '$93') : '$93';
  return (
    <>
      <g transform={`translate(${shake} 0)`}>
        <Stage f={f} keys={keys} mood={mood} before={before} after={after} />
      </g>
      <Mood dawn={0} vig={0.6 + 0.2 * clamp((f - wFlag) / 20)} red={lost ? clamp(1 - (f - wNow) / 24) : 0} />
      <Hud f={f} tiles={[T_CIT(0, '23'), T_TRE(0, treV)]} hot={{ tre: wNow + 2 }} plus={[{ k: 'tre', at: wNow + 4, text: '-$52' }]} />
      {f >= wBeach && f < wBeach + 40 && (
        <g transform={`translate(540 450) scale(${Math.min(pop(f, wBeach), 1.06)})`} opacity={clamp(1 - (f - wBeach - 28) / 12)}>
          <rect x={-230} y={-40} width={460} height={80} rx={40} fill="#15101f" stroke="#ff2f4d" strokeWidth={6} />
          <text y={18} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={44} fill="#ff2f4d" letterSpacing={3}>NOT GREG'S FLAG</text>
        </g>
      )}
    </>
  );
};
