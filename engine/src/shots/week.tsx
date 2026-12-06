// WEEK 1 shots
import React from 'react';
import { useCurrentFrame, interpolate, Easing, pop, clamp, rand } from '../engine';
import { INK, W, H, FONT, FONT_HEAD, C } from '../theme';
import type { ShotProps } from '../types';
import { Stickman, solve } from '../components/Stickman';
import { walk, idle, point } from '../components/poses';
import { Camera } from '../components/Camera';
import { Sky, Stars } from '../components/Scenery';
import { Fridge, Faucet, Clock, StreetLamp, Tumbleweed } from '../components/Props';
import { CityBG, STREET, wf, seg, Shadow, Hills } from './common';

const Monitor: React.FC<{ x: number; y: number; f: number; k: number; dead?: boolean }> = ({ x, y, f, k, dead }) => {
  const pts = Array.from({ length: 24 }, (_, i) => `${i * 11},${60 + (dead ? 0 : Math.sin((i + f * 0.4) * 0.6 + k) * 26)}`).join(' ');
  return (
    <g transform={`translate(${x} ${y})`}>
      <rect x={-6} y={-6} width={272} height={152} rx={12} fill="#1f2433" stroke={INK} strokeWidth={6} />
      <rect width={260} height={140} rx={8} fill={dead ? '#10131c' : '#0f2a2a'} />
      <polyline points={pts} fill="none" stroke={dead ? '#ff4d5e' : '#4cf0a8'} strokeWidth={5} strokeLinejoin="round" />
      <path d="M 0 100 H 260 M 0 60 H 260" stroke="#fff" opacity={0.08} />
    </g>
  );
};

export const WeekGrid: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const fail = wf(cfg, 'fail');
  const cut = Math.max(46, Math.min(fail - 18, 70));
  const A = 1 - seg(f, cut, cut + 8, Easing.linear);
  const flash = 1 - Math.abs(2 * seg(f, cut - 2, cut + 8, Easing.linear) - 1);
  const spin = f * 0.28, chairX = 540 + Math.sin(f * 0.05) * 60;
  const blink = Math.floor(f / 8) % 2;
  const snap = f >= fail;
  const sp = clamp((f - fail) / 14);
  return (
    <>
      {A > 0 && (
        <Camera keys={[{ f: 0, x: 540, y: 1000, z: 1.0 }, { f: cut, x: 540, y: 1060, z: 1.18 }]} ease={Easing.quadInOut}>
          <rect x={-300} y={-300} width={W + 600} height={H + 600} fill="#2b3a55" />
          <rect x={-300} y={1280} width={W + 600} height={H} fill="#1b2438" />
          {[0, 1, 2].map((i) => <Monitor key={i} x={60 + (i % 2) * 380 + (i === 2 ? 190 : 0)} y={560 + Math.floor(i / 2) * 190} f={f} k={i * 2} />)}
          <g transform="translate(180 360)"><circle r={46} fill={blink ? '#ff4d5e' : '#7a2a35'} stroke={INK} strokeWidth={6} /><text y={16} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={52} fill="#fff">!</text></g>
          <rect x={80} y={1150} width={920} height={34} rx={10} fill="#5b6a8c" stroke={INK} strokeWidth={6} /><rect x={110} y={1184} width={30} height={170} fill="#47536f" stroke={INK} strokeWidth={5} /><rect x={940} y={1184} width={30} height={170} fill="#47536f" stroke={INK} strokeWidth={5} />
          <g transform="translate(880 1150)"><rect x={-34} y={-70} width={68} height={70} rx={10} fill="#fff" stroke={INK} strokeWidth={5} /><path d={`M -16 -80 q 8 -${20 + Math.sin(f * 0.3) * 6} 0 -40 M 8 -80 q 8 -20 0 -40`} stroke="#fff" strokeWidth={6} fill="none" strokeLinecap="round" opacity={0.7} /></g>
          {/* empty swivel chair */}
          <g transform={`translate(${chairX} 1330)`}>
            <path d="M -80 22 H 80 M 0 -20 V 22" stroke={INK} strokeWidth={10} strokeLinecap="round" />{[-80, 0, 80].map((wx) => <circle key={wx} cx={wx} cy={34} r={14} fill="#2b2b3c" stroke={INK} strokeWidth={4} />)}
            <rect x={-70} y={-62} width={140} height={44} rx={14} fill="#ff7e67" stroke={INK} strokeWidth={6} />
            <rect x={-Math.abs(Math.cos(spin)) * 60 - 4} y={-200} width={Math.abs(Math.cos(spin)) * 120 + 8} height={140} rx={16} fill="#ff7e67" stroke={INK} strokeWidth={6} />
          </g>
        </Camera>
      )}
      {A < 1 && (
        <g opacity={1 - A}>
          <Camera keys={[{ f: cut, x: 540, y: 1100, z: 1.0 }, { f: d, x: 560, y: 760, z: 1.5 }]} ease={Easing.quadInOut} shake={{ amp: 12, from: fail, to: fail + 10 }}>
            <Sky tod={0.95} id="sky7" />
            <Hills y={1330} c1="#6fbf84" c2="#4d9a68" />
            <g transform="translate(540 1340)">
              <path d="M -150 0 L -34 -520 H 34 L 150 0 M -112 -170 H 112 M -80 -330 H 80 M -150 0 L 34 -330 M 150 0 L -34 -330 M -112 -170 L 80 -330 M 112 -170 L -80 -330" fill="none" stroke={INK} strokeWidth={9} strokeLinejoin="round" />
              <path d="M -230 -520 H 230 M -150 -400 H 150" stroke={INK} strokeWidth={12} strokeLinecap="round" />
              <circle cx={0} cy={-548} r={16} fill={f % 6 < 3 && snap ? '#5a2a30' : '#ff4d5e'} stroke={INK} strokeWidth={5} />
              <g transform="translate(0 -230)"><circle r={48} fill="#ffd84d" stroke={INK} strokeWidth={6} /><path d="M 6 -30 L -16 4 H 2 L -6 30 L 18 -8 H 0 Z" fill={INK} /></g>
            </g>
            {/* wires */}
            {[-1, 1].map((sgn) => {
              const sx = 540 + sgn * 230, sy = 1340 - 520;
              const ex = sgn * 1000 + 540, ey = 1340 - 470;
              const mid = [(sx + ex) / 2, sy + 90];
              return snap && sgn === 1 ? (
                <g key={sgn}><path d={`M ${sx} ${sy} Q ${sx + 120} ${sy + 60 + sp * 200} ${sx + 200} ${sy + 80 + sp * 520}`} stroke={INK} strokeWidth={6} fill="none" /><path d={`M ${ex} ${ey} Q ${ex - 200} ${ey + 90} ${ex - 400} ${ey + 20 + sp * 300}`} stroke={INK} strokeWidth={6} fill="none" /></g>
              ) : <path key={sgn} d={`M ${sx} ${sy} Q ${mid[0]} ${mid[1]} ${ex} ${ey}`} stroke={INK} strokeWidth={6} fill="none" />;
            })}
            {snap && Array.from({ length: 12 }, (_, i) => { const a = (i / 12) * Math.PI * 2 + rand(i), r = sp * (60 + rand(i * 3) * 100); return f < fail + 20 ? <path key={i} d={`M ${770 + Math.cos(a) * r} ${820 + Math.sin(a) * r} l ${Math.cos(a) * 20} ${Math.sin(a) * 20}`} stroke="#ffe14d" strokeWidth={7} strokeLinecap="round" /> : null; })}
          </Camera>
        </g>
      )}
      {flash > 0 && <rect x={0} y={0} width={W} height={H} fill="#fff" opacity={flash * 0.9} />}
    </>
  );
};

export const WeekBlackout: React.FC<ShotProps> = ({ d }) => {
  const f = useCurrentFrame();
  const tod = interpolate(f, [0, d], [1.1, 2], { easing: Easing.linear });
  const lit = (bx: number, r: number, c: number) => {
    const base = rand(bx * 0.13 + r * 7 + c * 3) > 0.25 ? 1 : 0;
    const off = 6 + rand(bx * 0.37 + r) * 32 + c;
    return f < off ? base : f < off + 3 ? base * (Math.floor(f / 1) % 2) : 0;
  };
  const dark = f > 30;
  const S = 1.1;
  return (
    <Camera keys={[{ f: 0, x: 540, y: 1050, z: 1.45 }, { f: d, x: 560, y: 960, z: 1.0 }]} ease={Easing.out}>
      <CityBG f={f} tod={tod} lit={lit} id="sky8" />
      <StreetLamp x={220} y={STREET + 76} on={f < 18} h={420} /><StreetLamp x={900} y={STREET + 76} on={f < 24} h={420} />
      <Shadow x={540} y={STREET + 70} w={90} />
      {dark && <path d={`M ${540 + 80} ${STREET + 70 - 158 * S - 40} L ${540 + 700} ${STREET + 70 - 158 * S - 200} L ${540 + 700} ${STREET + 70 - 158 * S + 240} Z`} fill="#fff7c2" opacity={0.28} />}
      <Stickman pose={{ x: 540, y: STREET + 70 - 158 * S, s: S, ...idle(f), ...(dark ? point(78) : {}), expr: dark ? 'shock' : 'wow', look: [0.6, -0.5] }} />
      {dark && <circle cx={540 + 150} cy={STREET + 70 - 158 * S - 40} r={14} fill="#fff7c2" stroke={INK} strokeWidth={4} />}
    </Camera>
  );
};

const Kitchen: React.FC<{ f: number }> = ({ f }) => (
  <g>
    <rect x={-300} y={-300} width={W + 600} height={1700} fill="#e6f3f7" />
    {Array.from({ length: 12 }, (_, i) => <line key={i} x1={-300} y1={i * 110} x2={W + 300} y2={i * 110} stroke="#c3dbe3" strokeWidth={4} />)}
    {Array.from({ length: 12 }, (_, i) => <line key={`v${i}`} x1={i * 110} y1={-300} x2={i * 110} y2={1400} stroke="#c3dbe3" strokeWidth={4} />)}
    <rect x={-300} y={1390} width={W + 600} height={H} fill="#b78a63" />
    <rect x={-300} y={1382} width={W + 600} height={14} fill="#fff4e0" stroke={INK} strokeWidth={4} />
    {Array.from({ length: 8 }, (_, i) => <line key={i} x1={-300} y1={1460 + i * 100} x2={W + 300} y2={1460 + i * 100} stroke="#9c7350" strokeWidth={5} />)}
  </g>
);

export const WeekFridge: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const four = wf(cfg, 'four');
  const open = clamp(pop(f, 4) * 1.0, 0, 1);
  const stink = seg(f, 10, d - 6, Easing.linear);
  const hrs = seg(f, four, four + 26, Easing.out);
  const S = 1.2;
  const pose = { x: 780, y: 1390 - 158 * S, s: S, flip: true, ...idle(f), rArm: [110, 95] as [number, number], lArm: [60 + Math.sin(f * 0.8) * 25, 40] as [number, number], expr: 'disgust' as any, look: [-0.8, 0] as [number, number], lean: 6 };
  return (
    <Camera keys={[{ f: 0, x: 540, y: 1000, z: 1.0 }, { f: d, x: 520, y: 1020, z: 1.28 }]} ease={Easing.quadInOut}>
      <Kitchen f={f} />
      <Clock x={820} y={560} r={96} hour={hrs * 120} min={hrs * 120 * 12 + f * 2} />
      {hrs > 0 && <g transform={`translate(820 700) scale(${pop(f, four)})`}><rect x={-110} y={-36} width={220} height={72} rx={36} fill="#ff4d5e" stroke={INK} strokeWidth={6} /><text y={14} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={44} fill="#fff">4 HOURS</text></g>}
      <Shadow x={330} y={1396} w={150} />
      <Fridge x={330} y={1390} s={1.5} open={open} frame={f} stink={stink} />
      <Shadow x={780} y={1396} w={90} />
      <Stickman pose={pose} />
    </Camera>
  );
};

export const WeekWater: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const taps = wf(cfg, 'taps'), run = wf(cfg, 'running'), dry = wf(cfg, 'dry');
  const dropY = (t0: number) => { const t = (f - t0) / 15; return t >= 0 && t < 1 ? 1070 + t * t * 200 : null; };
  const d1 = dropY(taps + 4), d2 = dropY(run + 8);
  const crank = f > run - 2 && f < run + 20;
  const dust = f > dry;
  const S = 1.2;
  return (
    <Camera keys={[{ f: 0, x: 560, y: 1040, z: 1.1 }, { f: d, x: 520, y: 1100, z: 1.35 }]} ease={Easing.quadInOut}>
      <Kitchen f={f} />
      <rect x={300} y={1290} width={640} height={110} rx={10} fill="#a8734a" stroke={INK} strokeWidth={6} />
      <Faucet x={560} y={1290} s={1.3} frame={0} />
      {[d1, d2].map((y, i) => y && <path key={i} d={`M 677 ${y - 14} q 9 14 0 20 q -10 -6 0 -20 z`} fill="#7fd0ff" stroke={INK} strokeWidth={3} />)}
      <g transform="translate(677 1290)"><path d="M -34 -80 H 34 L 26 0 H -26 Z" fill="#dff3ff" opacity={0.9} stroke={INK} strokeWidth={5} strokeLinejoin="round" />{!dust && <path d="M -26 -14 H 26" stroke="#7fd0ff" strokeWidth={0} />}</g>
      <g transform={`translate(440 1050) rotate(${crank ? Math.sin(f) * 40 : 0})`}><rect x={-12} y={-12} width={24} height={24} rx={6} fill="#ff5a5f" stroke={INK} strokeWidth={4} /></g>
      {dust && <Tumbleweed x={380 + (f - dry) * 18} y={1290} s={0.9} spin={f * 14} />}
      {dust && <g opacity={clamp(1 - (f - dry) / 40)} fill="#cdbba0">{[0, 1, 2, 3, 4].map((i) => <circle key={i} cx={690 + i * 18 + (f - dry) * 3} cy={1210 - (f - dry) * 1.2 - i * 6} r={10 + i * 3} />)}</g>}
      <Shadow x={220} y={1396} w={90} />
      <Stickman pose={{ x: 200, y: 1390 - 158 * S, s: S, ...idle(f), rArm: [crank ? 70 + Math.sin(f * 1.2) * 12 : 75, 10], expr: dust ? 'deadpan' : f > run ? 'worried' : 'neutral', look: [0.8, 0.5], lean: 14 }} />
    </Camera>
  );
};
