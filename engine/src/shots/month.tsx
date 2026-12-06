// MONTH 1 shots
import React from 'react';
import { useCurrentFrame, interpolate, Easing, pop, clamp, rand } from '../engine';
import { INK, W, H, FONT, FONT_HEAD, C } from '../theme';
import type { ShotProps } from '../types';
import { Stickman } from '../components/Stickman';
import { idle, point, hop } from '../components/poses';
import { Camera } from '../components/Camera';
import { Sky, Cloud } from '../components/Scenery';
import { Tuft, Bush, Bird, Cat, Car, TrafficLight, Confetti, StreetLamp, Bubble } from '../components/Props';
import { CityBG, STREET, wf, seg, Shadow, Flower } from './common';

export const MonthNature: React.FC<ShotProps> = ({ d }) => {
  const f = useCurrentFrame();
  const tod = 1 - Math.cos((f / 60) * Math.PI * 2) * 1; // 0..2..0 twice
  const t = Math.max(0, Math.min(2, tod));
  const vines = seg(f, 0, d - 10, Easing.linear) * 0.7;
  const S = 1.1;
  const sprout = seg(f, 60, 84, Easing.out);
  const jump = hop(seg(f, 82, 98, Easing.linear), 100);
  return (
    <Camera keys={[{ f: 0, x: 540, y: 960, z: 1.0 }, { f: 52, x: 540, y: 960, z: 1.0 }, { f: 76, x: 360, y: 1230, z: 2.1 }, { f: 104, x: 360, y: 1230, z: 2.1 }, { f: d, x: 540, y: 980, z: 1.05 }]} ease={Easing.quadInOut}>
      <CityBG f={f} tod={t} vines={vines} cracks={seg(f, 0, 80, Easing.linear)} id="sky9" cloudSpeed={5} broken={0.05} />
      {Array.from({ length: 15 }, (_, i) => <Tuft key={i} x={30 + i * 72} y={STREET + 12 + (i % 2) * 30} s={0.8 + rand(i) * 0.5} grow={seg(f, 8 + i * 4, 34 + i * 4, Easing.back)} flower={i % 4 === 0 ? ['#ff9ec5', '#ffd84d', '#fff'][i % 3] : undefined} />)}
      <Tuft x={420} y={STREET + 70} s={1.6} grow={sprout} flower="#ff9ec5" />
      <Shadow x={290} y={STREET + 70} w={90} />
      <Stickman pose={{ x: 290, y: STREET + 70 - 158 * S + jump, s: S, ...idle(f), ...(f > 82 && f < 100 ? { lArm: [150, 10], rArm: [-150, 10] } : {}), expr: f > 76 ? 'shock' : 'wow', look: [0.9, 0.6] }} />
    </Camera>
  );
};

export const MonthLight: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const birds = wf(cfg, 'Birds');
  const fl = (i: number) => seg(f, 6 + i * 7, 22 + i * 7, Easing.back);
  const bx = 540 + Math.sin(f * 0.07) * 260, by = 560 + Math.cos(f * 0.11) * 60;
  return (
    <Camera keys={[{ f: 0, x: 540, y: 960, z: 1.0 }, { f: d, x: 560, y: 820, z: 1.3 }]} ease={Easing.quadInOut}>
      <CityBG f={f} tod={0.05} vines={0.6} id="sky10" />
      <TrafficLight x={540} y={1380} s={1.7} state="off" h={430} nest={seg(f, birds - 8, birds + 12, Easing.back)} />
      <Bush x={170} y={1384} s={1.2} grow={fl(0)} /><Bush x={760} y={1390} s={1.1} grow={fl(3)} />
      {[[130, '#ff9ec5'], [330, '#ffd84d'], [720, '#ffffff'], [900, '#ff9ec5'], [450, '#a78bfa'], [640, '#ffd84d']].map(([x, c], i) => <Flower key={i} x={x as number} y={1400 + (i % 2) * 28} color={c as string} s={fl(i + 1) * 1.5} />)}
      <Bird x={462} y={540} s={0.7} head={Math.sin(f * 0.5) * 10} color="#7fa8e8" flap={0} />
      <Bird x={620} y={528} s={0.6} flip head={Math.sin(f * 0.5 + 2) * 10} color="#f2a05a" />
      {f > birds + 8 && <g opacity={Math.abs(Math.sin(f * 0.2))}><text x={380} y={420} fontFamily={FONT} fontWeight={700} fontSize={44} fill="#fff" stroke={INK} strokeWidth={8} paintOrder="stroke">tweet!</text></g>}
      <g transform={`translate(${bx} ${by})`}><ellipse cx={-14} cy={0} rx={16} ry={Math.abs(Math.sin(f * 0.9)) * 20 + 4} fill="#ff9ec5" stroke={INK} strokeWidth={3} /><ellipse cx={14} cy={0} rx={16} ry={Math.abs(Math.sin(f * 0.9)) * 20 + 4} fill="#ffd84d" stroke={INK} strokeWidth={3} /><rect x={-3} y={-12} width={6} height={24} rx={3} fill={INK} /></g>
      <Shadow x={880} y={STREET + 70} w={80} />
      <Stickman pose={{ x: 880, y: STREET + 70 - 158 * 1.0, s: 1.0, flip: true, ...idle(f), ...point(130), expr: 'happy', look: [-0.5, -0.8] }} />
    </Camera>
  );
};

export const MonthSubway: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const flood = wf(cfg, 'flood');
  const level = interpolate(f, [0, d - 4], [1700, 1190], { easing: Easing.quadInOut });
  const wave = (k: number) => `M -50 ${level + Math.sin(f * 0.18 + k) * 10} ` + Array.from({ length: 14 }, (_, i) => `L ${-50 + (i + 1) * 90} ${level + Math.sin(f * 0.18 + i * 0.9 + k) * 12}`).join(' ') + ` V 2000 H -50 Z`;
  const flick = f % 14 < 2 ? 0.5 : 1;
  const hopY = f > 40 ? -Math.abs(Math.sin(f * 0.4)) * 60 : 0;
  return (
    <Camera keys={[{ f: 0, x: 540, y: 1000, z: 1.0 }, { f: d, x: 540, y: 1060, z: 1.12 }]} ease={Easing.quadInOut} shake={{ amp: 8, from: flood, to: flood + 10 }}>
      <rect x={-300} y={-300} width={W + 600} height={H + 600} fill="#3d6a70" />
      {Array.from({ length: 10 }, (_, i) => <line key={i} x1={-300} y1={i * 130} x2={W + 300} y2={i * 130} stroke="#2f5359" strokeWidth={5} />)}
      {Array.from({ length: 10 }, (_, i) => <line key={`v${i}`} x1={i * 130} y1={-300} x2={i * 130} y2={1300} stroke="#2f5359" strokeWidth={5} />)}
      <path d="M 200 1300 V 760 Q 200 520 540 520 Q 880 520 880 760 V 1300 Z" fill="#0a0f1f" stroke={INK} strokeWidth={8} />
      <rect x={380} y={300} width={320} height={22} rx={8} fill="#eaf6ff" opacity={flick} stroke={INK} strokeWidth={5} />
      <g transform="translate(540 450)"><rect x={-250} y={-46} width={500} height={92} rx={14} fill="#fff" stroke={INK} strokeWidth={6} /><text y={16} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={42} fill={INK}>MIND THE GAP</text></g>
      <rect x={-300} y={1300} width={W + 600} height={H} fill="#262b3c" />
      <rect x={-300} y={1250} width={W + 600} height={52} fill="#9fb5bd" stroke={INK} strokeWidth={6} /><rect x={-300} y={1250} width={W + 600} height={12} fill="#ffd84d" />
      <path d="M -300 1400 H 1400 M -300 1480 H 1400" stroke="#6b7390" strokeWidth={10} />
      {Array.from({ length: 12 }, (_, i) => <rect key={i} x={-100 + i * 110} y={1385} width={70} height={14} fill="#8a6a4a" />)}
      <rect x={780} y={1110} width={220} height={26} rx={8} fill="#a8734a" stroke={INK} strokeWidth={5} /><rect x={800} y={1136} width={18} height={116} fill="#8a5a3a" stroke={INK} strokeWidth={4} /><rect x={960} y={1136} width={18} height={116} fill="#8a5a3a" stroke={INK} strokeWidth={4} />
      <Stickman pose={{ x: 640, y: 1250 - 158 * 1.1 + hopY, s: 1.1, flip: true, lArm: [150 + Math.sin(f) * 20, 10], rArm: [-150 - Math.sin(f) * 20, 10], lLeg: [12, -50], rLeg: [-6, -30], expr: 'panic', look: [-0.6, 0.8] }} />
      <path d={wave(0)} fill="#4fb3e8" opacity={0.78} />
      <path d={wave(2)} fill="#8fd4ff" opacity={0.35} transform="translate(0 -14)" />
      <g transform={`translate(${300 + Math.sin(f * 0.07) * 70} ${level - 6 + Math.sin(f * 0.18) * 8})`}>
        <ellipse rx={50} ry={32} fill="#ffd84d" stroke={INK} strokeWidth={5} /><circle cx={38} cy={-30} r={26} fill="#ffd84d" stroke={INK} strokeWidth={5} /><path d="M 58 -28 l 26 6 l -26 10 z" fill="#ff9f43" stroke={INK} strokeWidth={4} strokeLinejoin="round" /><circle cx={44} cy={-36} r={5} fill={INK} />
      </g>
      {f >= flood && f < flood + 18 && Array.from({ length: 10 }, (_, i) => { const t = (f - flood) / 18, a = -Math.PI * (0.15 + 0.7 * (i / 9)); return <circle key={i} cx={400 + Math.cos(a) * t * 220 + i * 6} cy={level + Math.sin(a) * t * 260 + t * t * 160} r={10 - t * 6} fill="#bfe8ff" stroke={INK} strokeWidth={3} />; })}
    </Camera>
  );
};

export const MonthCat: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const cat = wf(cfg, 'cat'), mayor = wf(cfg, 'mayor');
  const clap = Math.sin(f * 1.3);
  return (
    <Camera keys={[{ f: 0, x: 540, y: 1050, z: 1.0 }, { f: d, x: 560, y: 1130, z: 1.38 }]} ease={Easing.quadInOut}>
      <CityBG f={f} tod={0.2} vines={0.5} id="sky11" />
      <StreetLamp x={120} y={STREET + 76} h={460} on={false} /><StreetLamp x={960} y={STREET + 76} h={460} on={false} />
      <g transform="translate(540 700) rotate(-2)"><path d="M -430 -60 L 430 -30" stroke={INK} strokeWidth={6} /><rect x={-390} y={-40} width={780} height={150} rx={20} fill="#ff4d5e" stroke={INK} strokeWidth={7} transform="rotate(1)" /><text y={52} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={104} fill="#fff" stroke={INK} strokeWidth={10} paintOrder="stroke">VOTE CAT</text></g>
      {[[210, 0], [330, 1], [770, 2], [880, 3]].map(([x, i]) => <Bird key={i} x={x as number} y={STREET - 84 + 0} s={0.6} flap={f * 1.2 + (i as number)} fly head={0} />)}
      <Car x={540} y={1500} s={1.5} color={C.pink} vines={0.4} />
      <Cat x={540} y={1500 - 150 * 1.5 + 8} s={1.5} crown frame={f} />
      {f >= cat && f < cat + 22 && <Bubble x={780} y={1000} text="MEOW" size={64} s={pop(f, cat)} />}
      <Shadow x={190} y={STREET + 70} w={90} />
      <Stickman pose={{ x: 190, y: STREET + 70 - 158 * 1.1, s: 1.1, ...idle(f), lArm: [70 + clap * 14, 55], rArm: [82 - clap * 14, 45], expr: 'happy', look: [0.9, -0.3] }} />
      <Confetti frame={f - mayor} x={540} y={760} n={60} />
    </Camera>
  );
};
