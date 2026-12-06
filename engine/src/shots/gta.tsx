// TOPIC: "What if everyone on Earth played GTA 6 at the exact same time?" – made-up game screens, no real logos/characters
import React from 'react';
import { useCurrentFrame, Easing, pop, clamp } from '../engine';
import { INK, FONT, FONT_HEAD } from '../theme';
import type { ShotProps } from '../types';
import { Stickman } from '../components/Stickman';
import { idle } from '../components/poses';
import { Camera } from '../components/Camera';
import { Say } from '../components/Box';
import { Table } from '../components/Props';
import { CROWD } from '../components/looks';
import { wf, Shadow, CityBG } from './common';

const FL = 1250;
const hip = (s: number, g = FL) => g - 158 * s;
const sit = (x: number, s = 1, flip = false, lean = 8): any => ({ x, y: FL - 96 * s, s, flip, lean, lArm: [62, 22], rArm: [54, 26], lLeg: [86, -86], rLeg: [80, -80], look: [0.5, 0] });

const Chair: React.FC<{ x: number; flip?: boolean; s?: number }> = ({ x, flip, s = 1 }) => {
  const fx = flip ? -1 : 1;
  return <g stroke={INK} strokeWidth={6} strokeLinecap="round" strokeLinejoin="round">
    <rect x={x - fx * 62 * s - 7} y={FL - 205 * s} width={14} height={118 * s} rx={5} fill="#9a6a3c" />
    <path d={`M ${x - fx * 46 * s} ${FL - 4} V ${FL - 82 * s} M ${x + fx * 40 * s} ${FL - 4} V ${FL - 82 * s}`} fill="none" />
    <rect x={x - 56 * s} y={FL - 92 * s} width={112 * s} height={16} rx={7} fill="#c98b57" />
  </g>;
};
const TvStand: React.FC<{ x: number; y: number; w: number; h: number; f?: number; loading?: number; off?: boolean }> = ({ x, y, w, h, f = 0, loading, off }) => (
  <g>
    <g transform={`translate(${x} ${y})`}><GameScreen w={w} h={h} f={f} loading={loading} off={off} /></g>
    <rect x={x - w * 0.5} y={y + h / 2 + 6} width={w} height={FL - 36 - (y + h / 2 + 6)} rx={10} fill="#46506b" stroke={INK} strokeWidth={7} />
    <rect x={x - w * 0.42} y={y + h / 2 + 30} width={w * 0.84} height={14} rx={6} fill="#2a3147" />
  </g>
);
const TimeCard: React.FC<{ f: number; text: string; at?: number }> = ({ f, text, at = 2 }) => f < at ? null : (
  <g transform={`translate(540 330) scale(${pop(f, at)})`}>
    <rect x={-(text.length * 30 + 50)} y={-56} width={text.length * 60 + 100} height={112} rx={30} fill="#1b1b2f" stroke="#ffe14d" strokeWidth={9} />
    <text y={26} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={70} fill="#ffe14d" letterSpacing={4}>{text}</text>
  </g>
);
const Room: React.FC<{ c?: string; fl?: string }> = ({ c = '#2a2447', fl = '#3d3566' }) => (
  <g><rect x={-400} y={-400} width={1880} height={1700} fill={c} /><rect x={-400} y={FL - 36} width={1880} height={900} fill={fl} /></g>
);
/** Made-up game screen: neon sunset city, no real art */
const GameScreen: React.FC<{ w: number; h: number; f?: number; loading?: number; off?: boolean }> = ({ w, h, f = 0, loading, off }) => (
  <g>
    <rect x={-w / 2} y={-h / 2} width={w} height={h} rx={10} fill={off ? '#1d4fd7' : '#ff6fae'} stroke={INK} strokeWidth={7} />
    {!off && loading === undefined && <g clipPath="none"><rect x={-w / 2 + 6} y={-h / 2 + 6} width={w - 12} height={h * 0.5} fill="#6d4bd8" /><circle cx={0} cy={h * 0.02} r={h * 0.2} fill="#ffd84d" />
      {[-0.32, -0.16, 0.05, 0.22, 0.34].map((k, i) => <rect key={i} x={w * k - 14} y={h * (0.06 + (i % 3) * 0.05)} width={28} height={h * 0.4 - (i % 3) * h * 0.05} fill="#241b4d" />)}
      <rect x={-w / 2 + 6} y={h * 0.3} width={w - 12} height={h * 0.2 - 6} fill="#241b4d" /></g>}
    {!off && loading !== undefined && <g><rect x={-w / 2 + 6} y={-h / 2 + 6} width={w - 12} height={h - 12} fill="#241b4d" /><rect x={-w * 0.32} y={h * 0.12} width={w * 0.64} height={16} rx={8} fill="#443a7a" /><rect x={-w * 0.32} y={h * 0.12} width={w * 0.64 * loading} height={16} rx={8} fill="#7be3a8" /><text y={-h * 0.08} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={Math.max(26, w * 0.14)} fill="#fff">LOADING...</text></g>}
    {off && <g><text y={-h * 0.05} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={Math.max(28, w * 0.13)} fill="#fff">OFFLINE</text><text y={h * 0.18} textAnchor="middle" fontFamily={FONT} fontWeight={700} fontSize={Math.max(20, w * 0.08)} fill="#cfe0ff">maintenance</text></g>}
  </g>
);
const Couch: React.FC<{ x: number; w?: number }> = ({ x, w = 360 }) => (
  <g stroke={INK} strokeWidth={7} strokeLinejoin="round"><rect x={x - w / 2} y={FL - 230} width={w} height={150} rx={26} fill="#7b5cff" /><rect x={x - w / 2 - 20} y={FL - 150} width={w + 40} height={86} rx={22} fill="#9a82ff" /></g>
);
const Server: React.FC<{ x: number; y: number; f: number; hot: number; s?: number }> = ({ x, y, f, hot, s = 1 }) => {
  const sh = hot > 0 ? Math.sin(f * 2.4) * Math.min(7, hot * 0.5) : 0;
  return (
    <g transform={`translate(${x + sh} ${y}) scale(${s})`}>
      <rect x={-85} y={-260} width={170} height={260} rx={14} fill="#46506b" stroke={INK} strokeWidth={8} />
      {[0, 1, 2, 3].map((i) => <g key={i}><rect x={-65} y={-232 + i * 40} width={130} height={26} rx={6} fill="#2a3147" stroke={INK} strokeWidth={4} /><circle cx={45} cy={-219 + i * 40} r={6} fill={hot > 0 ? '#ff3b4e' : '#7be3a8'} /></g>)}
      <g transform="translate(0 -110)"><circle cx={-24} r={14} fill="#fff" stroke={INK} strokeWidth={4} /><circle cx={24} r={14} fill="#fff" stroke={INK} strokeWidth={4} /><circle cx={-24 + 4} cy={2} r={6} fill={INK} /><circle cx={24 + 4} cy={2} r={6} fill={INK} />
        <path d="M -26 38 Q 0 22 26 38" fill="none" stroke={INK} strokeWidth={6} strokeLinecap="round" /></g>
      {hot > 0 && [0, 1, 2].map((i) => <path key={i} d={`M ${60 + i * 8} ${-210 + ((f * 4 + i * 30) % 90)} q 8 14 0 20 q -9 -6 0 -20 z`} fill="#6ec6ff" stroke={INK} strokeWidth={3} />)}
    </g>
  );
};

// 1
export const GtaHook: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const la = wf(cfg, 'launch'), fi = wf(cfg, 'fighting');
  const xs = [110, 250, 390];
  return (
    <>
      <Camera keys={[{ f: 0, x: 540, y: 1000, z: 1.1 }, { f: d, x: 540, y: 1000, z: 1.3 }]} ease={Easing.quadInOut}>
        <Room />
        <TvStand x={640} y={900} w={300} h={210} loading={f > la ? clamp((f - la) / 80) : undefined} />
        <Couch x={250} w={440} />
        {xs.map((x, i) => (
          <g key={i}><Shadow x={x} y={FL + 6} w={50} />
            <Stickman pose={{ who: ['c3', 'c5', 'c6'][i], ...sit(x, 0.95, false, 10), expr: f > la ? 'happy' : 'neutral' } as any} /></g>
        ))}
        <Server x={920} y={FL} f={f} hot={f > fi - 10 ? 5 : 0} s={1.2} />
        <Shadow x={920} y={FL + 6} w={110} />
      </Camera>
      {f > la && <g transform={`translate(540 640) scale(${pop(f, la)})`}><rect x={-250} y={-60} width={500} height={120} rx={60} fill="#ff3b4e" stroke={INK} strokeWidth={9} /><text y={24} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={72} fill="#fff" stroke={INK} strokeWidth={9} paintOrder="stroke">PRESS START</text></g>}
      <TimeCard f={f} text="SECOND 1" />
    </>
  );
};
// 2
export const GtaNet: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const em = wf(cfg, 'emergency'), lo = wf(cfg, 'loading');
  const xs = [180, 900];
  return (
    <>
      <Camera keys={[{ f: 0, x: 540, y: 1000, z: 1.1 }, { f: d, x: 540, y: 1000, z: 1.25 }]} ease={Easing.quadInOut}>
        <Room c="#1f1b3a" fl="#322b58" />
        {[0, 1, 2, 3, 4, 5].map((i) => <g key={i} transform={`translate(${130 + (i % 3) * 280} ${520 + Math.floor(i / 3) * 190})`}><GameScreen w={190} h={130} loading={f > lo - 20 ? 0.45 + Math.sin(f * 0.1 + i) * 0.03 : 0.1 + clamp(f / 80) * 0.4} /></g>)}
        {xs.map((x, i) => (
          <g key={i}>
            <Shadow x={x} y={FL + 6} />
            <Stickman pose={{ who: ['c3', 'dad'][i], x, y: hip(1.1), s: 1.1, flip: i === 1, ...idle(f + i * 7), expr: f > lo ? 'sad' : 'worried' } as any} />
          </g>
        ))}
        <Table x={540} y={FL - 144} w={300} />
        <g transform={`translate(540 ${FL - 174})`}>
          <rect x={-120} y={-60} width={240} height={60} rx={14} fill="#2b2b3d" stroke={INK} strokeWidth={7} />
          <circle cx={-70} cy={-30} r={9} fill={f % 10 < 5 ? '#ff3b4e' : '#444'} /><circle cx={-35} cy={-30} r={9} fill={f % 14 < 7 ? '#ffb84d' : '#444'} />
          <g stroke={INK} strokeWidth={6}><path d="M -80 -60 l -20 -70 M 80 -60 l 20 -70" /></g>
          <circle cx={30} cy={-30} r={11} fill="#fff" stroke={INK} strokeWidth={4} /><circle cx={60} cy={-30} r={11} fill="#fff" stroke={INK} strokeWidth={4} />
          {f > em && <g>{[0, 1].map((i) => <path key={i} d={`M ${-100 + i * 200} ${-80} q 6 -26 -6 -46`} stroke="#aaa" strokeWidth={8} fill="none" opacity={0.7} />)}</g>}
        </g>
      </Camera>
      {f > em && f < lo && <Say x={540} y={760} lines={['STATE OF', 'EMERGENCY']} size={64} fill="#ff3b4e" color="#fff" head tail="none" s={pop(f, em)} />}
      {f > lo && <Say x={540} y={800} lines={['"I can\'t."']} size={72} s={pop(f, lo)} tailX={0} />}
      <TimeCard f={f} text="MINUTE 1" />
    </>
  );
};
// 3
export const GtaEmpty: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const sc = wf(cfg, 'Schools'), of = wf(cfg, 'Offices'), gm = wf(cfg, 'grandma');
  const seg = f < of - 3 ? 0 : f < gm - 3 ? 1 : 2;
  return (
    <>
      <Camera keys={[{ f: 0, x: 540, y: 1000, z: 1.1 }, { f: d, x: 540, y: 1000, z: 1.3 }]} ease={Easing.quadInOut}>
        {seg === 0 && <g><Room c="#e9efe2" fl="#c8a977" /><rect x={120} y={560} width={560} height={300} rx={8} fill="#2f5d46" stroke="#8a5a2b" strokeWidth={12} /><text x={400} y={730} textAnchor="middle" fontFamily={FONT} fontWeight={700} fontSize={80} fill="#fff" opacity={0.9}>(empty)</text>
          {[220, 480, 740].map((x, i) => <g key={i}><Table x={x} y={FL - 144} w={170} /><rect x={x - 100} y={FL - 220} width={14} height={140} rx={5} fill="#9a6a3c" stroke={INK} strokeWidth={5} /></g>)}</g>}
        {seg === 1 && <g><Room c="#d9e2ee" fl="#8a96a8" />{[240, 540, 840].map((x, i) => <g key={i}><Table x={x} y={FL - 144} w={240} /><rect x={x - 60} y={FL - 330} width={120} height={90} rx={8} fill="#2a2a3f" stroke={INK} strokeWidth={6} /></g>)}{[0, 1, 2].map((i) => <text key={i} x={300 + i * 200} y={560 - ((f * 1.5 + i * 40) % 40)} fontSize={80} fill="#9aa" fontFamily={FONT_HEAD} opacity={0.5}>·</text>)}</g>}
        {seg === 2 && <g><Room c="#ffe7ef" fl="#d9a2b0" /><Couch x={420} /><g transform="translate(800 740)"><GameScreen w={300} h={200} /></g>
          <Shadow x={420} y={FL + 6} /><Stickman pose={{ who: 'grandma', ...sit(420, 1.15, false, 10), expr: 'laugh', headRot: Math.sin(f * 0.4) * 8 } as any} /></g>}
      </Camera>
      {seg === 2 && f > gm && <Say x={400} y={640} lines={['Hehe...', 'new car!']} size={56} s={pop(f, gm)} tailX={-30} />}
      <TimeCard f={f} text="MINUTE 10" />
    </>
  );
};
// 4
export const GtaDelivery: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const dd = wf(cfg, 'DoorDash'), sd = wf(cfg, 'side');
  return (
    <>
      <Camera keys={[{ f: 0, x: 540, y: 1000, z: 1.15 }, { f: d, x: 540, y: 1000, z: 1.3 }]} ease={Easing.quadInOut}>
        <Room c="#ffe3d0" fl="#b9835a" />
        <Shadow x={240} y={FL + 6} w={90} />
        <Stickman pose={{ who: 'c8', x: 240, y: hip(1.2), s: 1.2, ...idle(f), expr: f > sd ? 'angry' : 'worried' } as any} />
        <g transform={`translate(740 800) scale(${pop(f, dd)})`}>
          <rect x={-150} y={-190} width={300} height={380} rx={34} fill="#1b1b2f" stroke={INK} strokeWidth={8} /><rect x={-130} y={-160} width={260} height={320} rx={18} fill="#fff" />
          <text y={-100} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={38} fill={INK}>Your order</text>
          <rect x={-110} y={-60} width={220} height={30} rx={15} fill="#e8e8e8" /><rect x={-110} y={-60} width={110} height={30} rx={15} fill="#7be3a8" />
          {f > sd && <g transform={`scale(${pop(f, sd)})`}><rect x={-125} y={-10} width={250} height={140} rx={16} fill="#ffe14d" stroke={INK} strokeWidth={5} /><text y={36} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={30} fill={INK}>Driver is on</text><text y={82} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={30} fill={INK}>a side mission</text></g>}
        </g>
      </Camera>
      <TimeCard f={f} text="HOUR 3" />
    </>
  );
};
// 5
export const GtaMoney: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const wk = wf(cfg, 'work'), mo = wf(cfg, 'money');
  return (
    <>
      <Camera keys={[{ f: 0, x: 540, y: 1000, z: 1.1 }, { f: d, x: 540, y: 1000, z: 1.25 }]} ease={Easing.quadInOut}>
        <Room c="#2a2447" fl="#3d3566" />
        <TvStand x={780} y={900} w={300} h={210} />
        <g transform="translate(780 900)">{f > mo - 6 && [0, 1, 2, 3, 4, 5].map((i) => <text key={i} x={-110 + i * 44} y={-140 - ((f * 5 + i * 30) % 120)} fontSize={60} fontFamily={FONT_HEAD} fontWeight={800} fill="#5fd38d" stroke={INK} strokeWidth={5} paintOrder="stroke">$</text>)}</g>
        <Couch x={240} w={340} /><Shadow x={240} y={FL + 6} />
        <Stickman pose={{ who: 'c4', ...sit(240, 1.1, false, 12), expr: 'laugh' } as any} />
        {f > wk && <g transform={`translate(520 ${FL - 70}) scale(${pop(f, wk)})`}><rect x={-70} y={-40} width={140} height={80} rx={12} fill="#8a5a3b" stroke={INK} strokeWidth={6} /><text y={14} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={40} fill="#fff">$0.00</text></g>}
      </Camera>
      {f > wk && f < mo && <Say x={540} y={560} lines={['NOBODY GOES', 'TO WORK']} size={64} fill="#ffe14d" head tail="none" s={pop(f, wk)} />}
      {f > mo && <Say x={540} y={560} lines={['GAME MONEY', '> REAL MONEY']} size={60} fill="#5fd38d" head tail="none" s={pop(f, mo)} />}
      <TimeCard f={f} text="HOUR 6" />
    </>
  );
};
// 6
export const GtaEconomy: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const co = wf(cfg, 'collapsing'), st = wf(cfg, 'stronger');
  const t1 = clamp(f / (co + 20)), t2 = clamp((f - co) / (st - co + 30));
  return (
    <>
      <Camera keys={[{ f: 0, x: 540, y: 1000, z: 1.0 }, { f: d, x: 540, y: 1000, z: 1.1 }]} ease={Easing.quadInOut}>
        <Room c="#1f1b3a" fl="#322b58" />
        <g transform="translate(270 690)">
          <rect x={-230} y={-170} width={460} height={340} rx={24} fill="#fff" stroke={INK} strokeWidth={8} />
          <text y={-110} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={44} fill={INK}>REAL WORLD</text>
          <path d={`M -180 -60 L ${-180 + 360 * t1} ${-60 + 150 * t1}`} stroke="#ff3b4e" strokeWidth={14} strokeLinecap="round" fill="none" />
          <text y={140} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={44} fill="#ff3b4e">CRASH ↓</text>
        </g>
        <g transform="translate(810 690)">
          <rect x={-230} y={-170} width={460} height={340} rx={24} fill="#241b4d" stroke={INK} strokeWidth={8} />
          <text y={-110} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={44} fill="#ff6fae">GAME CITY</text>
          <path d={`M -180 90 L ${-180 + 360 * t2} ${90 - 150 * t2}`} stroke="#5fd38d" strokeWidth={14} strokeLinecap="round" fill="none" />
          <text y={140} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={44} fill="#5fd38d">BOOM ↑</text>
        </g>
        <Shadow x={270} y={FL + 6} /><Shadow x={810} y={FL + 6} />
        <Stickman pose={{ who: 'boss', x: 270, y: hip(1.1), s: 1.1, ...idle(f), expr: f > co ? 'cry' : 'worried' } as any} />
        <Stickman pose={{ who: 'c6', x: 810, y: hip(1.1), s: 1.1, flip: true, ...idle(f + 5), expr: f > st ? 'laugh' : 'smug' } as any} />
      </Camera>
      <TimeCard f={f} text="HOUR 12" />
    </>
  );
};
// 7
export const GtaLobby: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const em = wf(cfg, 'emergency'), lb = wf(cfg, 'lobby');
  const xs = [200, 400, 680, 880];
  const who = ['boss', 'rich1', 'boss_f', 'rich3'];
  return (
    <>
      <Camera keys={[{ f: 0, x: 540, y: 1000, z: 1.1 }, { f: d, x: 540, y: 1000, z: 1.3 }]} ease={Easing.quadInOut}>
        <Room c="#e6efff" fl="#9db4d8" />
        {xs.map((x, i) => <Chair key={'c' + i} x={x} flip={i > 1} s={1.05} />)}
        <Table x={540} y={FL - 144} w={560} />
        {xs.map((x, i) => (
          <g key={i}>
            <Shadow x={x} y={FL + 6} w={50} />
            <Stickman pose={{ who: who[i], ...sit(x, 1.05, i > 1, 10), expr: f > lb ? 'laugh' : 'neutral', headRot: Math.sin(f * 0.3 + i) * 4 } as any} />
            <g transform={`translate(${x + (i > 1 ? -70 : 70)} ${FL - 215})`}><rect x={-26} y={-12} width={52} height={24} rx={10} fill="#222" stroke={INK} strokeWidth={4} /></g>
          </g>
        ))}
      </Camera>
      {f > em && f < lb && <Say x={540} y={640} lines={['EMERGENCY', 'MEETING']} size={64} fill="#ff3b4e" color="#fff" head tail="none" s={pop(f, em)} />}
      {f > lb && <Say x={540} y={640} lines={['LOBBY FULL']} size={64} fill="#ffe14d" head tail="none" s={pop(f, lb)} />}
      <TimeCard f={f} text="DAY 1" />
    </>
  );
};
// 8
export const GtaMaint: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const mn = wf(cfg, 'maintenance');
  return (
    <>
      <Camera keys={[{ f: 0, x: 540, y: 1000, z: 1.0 }, { f: d, x: 540, y: 1000, z: 1.2 }]} ease={Easing.quadInOut}>
        <Room />
        {[150, 400, 650, 900].map((x, i) => <g key={i} transform={`translate(${x} 800)`}><GameScreen w={200} h={140} off={f > mn - 10} loading={f > mn - 10 ? undefined : 0.9} /></g>)}
        {[150, 400, 650, 900].map((x, i) => <g key={i}><Chair x={x - 40} s={0.9} /><Shadow x={x - 40} y={FL + 6} w={50} /><Stickman pose={{ who: CROWD[(i + 3) % 8], ...sit(x - 40, 0.9, false, 10), expr: f > mn ? 'shock' : 'happy' } as any} /></g>)}
      </Camera>
      {f > mn - 6 && <g transform={`translate(540 560) scale(${pop(f, mn - 6)})`}><rect x={-380} y={-90} width={760} height={180} rx={24} fill="#ffd84d" stroke={INK} strokeWidth={10} /><text y={-8} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={68} fill={INK}>SCHEDULED</text><text y={64} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={68} fill="#ff3b4e">MAINTENANCE</text></g>}
      <TimeCard f={f} text="DAY 2" />
    </>
  );
};
// 9
export const GtaOutside: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const ou = wf(cfg, 'outside'), gr = wf(cfg, 'graphics');
  const xs = [160, 330, 500, 670, 840];
  return (
    <>
      <Camera keys={[{ f: 0, x: 540, y: 980, z: 1.0 }, { f: d, x: 540, y: 1000, z: 1.2 }]} ease={Easing.quadInOut}>
        <CityBG f={f} tod={0} id="gta_o" />
        {xs.map((x, i) => {
          const t = clamp((f - ou + 30) / 30);
          const px = x + (1 - t) * -500;
          return <g key={i}><Shadow x={px} y={FL + 26} w={60} /><Stickman pose={{ who: CROWD[i], x: px, y: hip(1.0, FL + 20), s: 1.0, ...idle(f + i * 6), expr: f > gr ? 'disgust' : 'deadpan', headRot: -8 } as any} /></g>;
        })}
      </Camera>
      {f > gr - 10 && <Say x={300} y={600} lines={['the textures', 'are so bad']} size={52} s={pop(f, gr - 10)} tailX={-30} />}
      {f > gr + 14 && <Say x={780} y={760} lines={['this frame rate', 'is unplayable']} size={52} s={pop(f, gr + 14)} tailX={30} />}
      <TimeCard f={f} text="48 HOURS LATER" />
    </>
  );
};
