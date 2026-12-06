// YEAR 10 + OUTRO shots
import React from 'react';
import { useCurrentFrame, interpolate, Easing, pop, clamp, rand } from '../engine';
import { INK, W, H, FONT, FONT_HEAD, C } from '../theme';
import type { ShotProps } from '../types';
import { Stickman, solve } from '../components/Stickman';
import { walk, walkBob, idle, sit, shrug } from '../components/poses';
import { Camera } from '../components/Camera';
import { Sky, Stars, Moon, mixColor } from '../components/Scenery';
import { Clock, Tree, Bush, Tuft, Car, TrafficLight, Deer, Bird, Rock, Bubble, Confetti } from '../components/Props';
import { CityBG, STREET, wf, seg, Shadow, Rain, Hills } from './common';

const Overgrown: React.FC<{ f: number; id: string; tod?: number; camX?: number; scroll?: number }> = ({ f, id, tod = 0.3, camX = 540, scroll = 0 }) => (
  <CityBG f={f} tod={tod} vines={0.95} broken={0.35} dim={0.3} cracks={1} lit={() => 0} id={id} camX={camX} scroll={scroll} cloudSpeed={0.3} roadColor="#4a5062" />
);

export const YearTimelapse: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const A = 1 - seg(f, 54, 74, Easing.linear);
  const tod = 1 - Math.cos((f / 9) * Math.PI * 2);
  const year = 2026 + Math.floor(seg(f, 6, 54, Easing.linear) * 10);
  const cs = interpolate(f, [54, 78], [1, 0.05], { easing: Easing.in });
  return (
    <>
      <Camera keys={[{ f: 0, x: 540, y: 1000, z: 1.25 }, { f: d, x: 540, y: 960, z: 1.0 }]}>
        <Overgrown f={f} id="sky12" tod={0.2} />
      </Camera>
      <g opacity={A}>
        <Sky tod={Math.max(0, Math.min(2, tod))} id="sky12b" />
        <Stars n={60} seed={2} frame={f} o={clamp(tod - 1)} />
        {Array.from({ length: 8 }, (_, i) => { const t = ((f * 0.04 + i / 8) % 1); const a = i * 0.9; return <g key={i} transform={`translate(${540 + Math.cos(a) * t * 760} ${860 + Math.sin(a) * t * 760}) rotate(${t * 300})`} opacity={1 - t}><rect x={-50} y={-60} width={100} height={120} rx={10} fill="#fff" stroke={INK} strokeWidth={6} /><rect x={-50} y={-60} width={100} height={30} rx={10} fill="#ff4d5e" stroke={INK} strokeWidth={6} /></g>; })}
        <g transform={`translate(540 860) scale(${cs})`}><Clock x={0} y={0} r={300} hour={f * 22} min={f * 264} /></g>
        <g transform={`translate(540 1250) scale(${f > 52 ? pop(f, 52) * 0.4 + 1 : 1})`}>
          <text textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={190} fill="#ffe14d" stroke={INK} strokeWidth={16} paintOrder="stroke" strokeLinejoin="round">{year}</text>
        </g>
      </g>
    </>
  );
};

export const YearOvergrown: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const rainF = wf(cfg, 'rain');
  const rain = seg(f, rainF - 4, rainF + 14, Easing.linear);
  const dist = seg(f, 0, d, Easing.linear) * 520;
  const S = 1.0;
  const pose = { x: 90 + dist, y: STREET + 70 - 158 * S + walkBob(dist), s: S, ...walk(dist, 0.9), expr: rain > 0.2 ? 'worried' : 'neutral', look: [0.7, 0] };
  const pose2: any = { ...pose, ...(rain > 0.3 ? { rArm: [172, 0] } : {}) };
  const j = solve(pose2);
  return (
    <Camera keys={[{ f: 0, x: 440, y: 1000, z: 1.05 }, { f: d, x: 640, y: 1000, z: 1.12 }]} ease={Easing.quadInOut}>
      <Overgrown f={f} id="sky13" tod={0.3 + rain * 0.2} camX={440 + (f / d) * 200} />
      <Tree x={170} y={STREET + 90} s={1.7} dark />
      <Tree x={900} y={STREET + 80} s={1.5} />
      <Bush x={380} y={STREET + 76} s={1.2} /><Bush x={650} y={STREET + 80} s={1.0} />
      <Car x={560} y={1520} s={1.5} color={C.blue} tree={1.3} vines={0.8} rust={1} flat />
      <Shadow x={pose.x} y={STREET + 70} w={90} />
      <Stickman pose={pose2} />
      {rain > 0.3 && <g transform={`translate(${j.hand.r[0]} ${j.hand.r[1] - 30})`}><path d="M 0 0 L 0 -10" stroke={INK} strokeWidth={5} /><path d="M -90 0 Q 0 -90 90 0 Q 0 -28 -90 0 Z" fill={C.leaf} stroke={INK} strokeWidth={6} /><path d="M -60 -8 Q 0 -40 60 -8" stroke={C.leafDark} strokeWidth={5} fill="none" /></g>}
      <Rain f={f} amt={rain} />
      <rect x={-200} y={-200} width={W + 400} height={H + 400} fill="#51607f" opacity={rain * 0.25} />
    </Camera>
  );
};

export const YearDeer: React.FC<ShotProps> = ({ d }) => {
  const f = useCurrentFrame();
  const dx = interpolate(f, [0, d], [-120, 600], { easing: Easing.linear });
  const ph = f * 0.28;
  return (
    <Camera keys={[{ f: 0, x: 400, y: 1050, z: 1.15 }, { f: d, x: 640, y: 1090, z: 1.2 }]} ease={Easing.linear}>
      <Overgrown f={f} id="sky14" tod={0.15} camX={520} />
      {Array.from({ length: 7 }, (_, i) => <rect key={i} x={-120 + i * 190} y={1400} width={110} height={26} fill="#e9e1b8" opacity={0.55} />)}
      <TrafficLight x={120} y={STREET + 76} state="off" h={400} nest={1} />
      <Bush x={20} y={STREET + 82} s={1.4} grow={1} />
      {[0, 1, 2].map((i) => <Bird key={i} x={((f * 7 + i * 400) % 1500) - 200} y={430 + i * 70 + Math.sin(f * 0.2 + i) * 14} s={0.5} fly flap={f * 0.9 + i} color="#6c7896" />)}
      <Deer x={dx} y={1470} s={1.25} walkPh={ph} />
      <Deer x={dx - 330} y={1450} s={0.7} walkPh={ph + 1} />
      <Shadow x={900} y={STREET + 78} w={80} />
      <Stickman pose={{ x: 960, y: STREET + 74 - 158 * 1.0, s: 1.0, flip: true, ...idle(f), rArm: [150 + Math.sin(f * 0.6) * 24, 10], expr: 'happy', look: [-1, 0] }} />
      <Bush x={940} y={STREET + 90} s={0.9} />
    </Camera>
  );
};

export const YearStars: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const stars = wf(cfg, 'stars');
  const sh = clamp((f - stars) / 18);
  const fire = (k: number) => `M ${-34 + k * 4} 0 Q ${-30} ${-60 - Math.sin(f * 0.5 + k) * 14} ${k * 10 - 8} ${-120 - Math.sin(f * 0.7 + k * 2) * 24} Q ${28} ${-50} ${34 - k * 4} 0 Z`;
  return (
    <Camera keys={[{ f: 0, x: 540, y: 1400, z: 1.1 }, { f: d - 10, x: 540, y: 800, z: 1.05 }]} ease={Easing.inOut}>
      <Sky tod={2} id="sky15" y2={2700} />
      <Stars n={240} seed={7} frame={f} h={1500} />
      <g transform="translate(540 700) rotate(-28)"><rect x={-1100} y={-130} width={2200} height={260} rx={130} fill="#cfd6ff" opacity={0.14} />{Array.from({ length: 140 }, (_, i) => <circle key={i} cx={-1000 + rand(i) * 2000} cy={-110 + rand(i * 3) * 220} r={1.2 + rand(i * 5) * 2.4} fill="#fff" opacity={0.4 + 0.5 * Math.abs(Math.sin(f * 0.1 + i))} />)}</g>
      <Moon x={140} y={300} r={0} />
      {sh > 0 && sh < 1 && <g><line x1={900 - sh * 700} y1={300 + sh * 380} x2={900 - sh * 700 + 220} y2={300 + sh * 380 - 126} stroke="#fff" strokeWidth={8} strokeLinecap="round" opacity={1 - sh * 0.4} /><circle cx={900 - sh * 700} cy={300 + sh * 380} r={10} fill="#fff" /></g>}
      <g transform="translate(0 40)"><CityBGSilhouette f={f} /></g>
      <Hills y={1480} c1="#2e6b4a" c2="#1f4a3a" />
      {Array.from({ length: 14 }, (_, i) => { const x = 100 + rand(i) * 880 + Math.sin(f * 0.04 + i) * 30, y = 1180 + rand(i * 7) * 380 + Math.cos(f * 0.05 + i) * 24; return <circle key={i} cx={x} cy={y} r={7} fill="#e9ff7a" opacity={0.4 + 0.6 * Math.abs(Math.sin(f * 0.12 + i * 2))} />; })}
      <circle cx={800} cy={1530} r={190} fill="#ff9f43" opacity={0.2} />
      <g transform="translate(800 1560)"><path d="M -60 10 L 60 -6 M -60 -6 L 60 10" stroke={INK} strokeWidth={14} strokeLinecap="round" />{[0, 1, 2].map((k) => <path key={k} d={fire(k)} fill={['#ff4d5e', '#ff9f43', '#ffe14d'][k]} stroke={INK} strokeWidth={4} transform={`scale(${1 - k * 0.22})`} />)}</g>
      <Stickman pose={{ x: 330, y: 1530, s: 1.2, rot: 90, headRot: -90, scarf: true, lLeg: [0, 0], rLeg: [0, 0], lArm: [8, 10], rArm: [-8, 10], expr: 'happy', look: [0, -1] }} />
    </Camera>
  );
};

const CityBGSilhouette: React.FC<{ f: number }> = ({ f }) => (
  <g opacity={0.9}>
    {Array.from({ length: 9 }, (_, i) => { const x = i * 130 - 20, h = 260 + rand(i * 3) * 380; return <g key={i}><rect x={x} y={1420 - h} width={100} height={h} fill="#0c1230" /><circle cx={x + 30} cy={1420 - h + 24} r={30 + rand(i) * 20} fill="#10261f" />{rand(i + 20) > 0.5 && <rect x={x + 20} y={1420 - h - 40} width={60} height={50} rx={20} fill="#10261f" />}</g>; })}
  </g>
);

export const OutroGary: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const gary = wf(cfg, 'Gary'), rock = wf(cfg, 'rock');
  const talk = f > 8;
  return (
    <Camera keys={[{ f: 0, x: 540, y: 1100, z: 1.0 }, { f: d, x: 580, y: 1230, z: 1.4 }]} ease={Easing.quadInOut}>
      <Sky tod={0.95} id="sky16" />
      <Cloud2 />
      <Hills y={1330} c1="#7bd88f" c2="#4fb36e" />
      <Tuft x={120} y={1450} s={1.2} flower="#ff9ec5" /><Tuft x={960} y={1460} s={1.2} flower="#ffd84d" />
      <Shadow x={330} y={1450} w={110} />
      <Stickman pose={{ x: 330, y: 1450 - 20, s: 1.3, ...idle(f), lLeg: [90, -4], rLeg: [84, -6], rArm: [70 + Math.sin(f * 0.4) * 22, 40], expr: f > gary + 14 ? 'smug' : 'happy', look: [0.9, 0.1], lean: 4 }} />
      <Rock x={740} y={1450} s={1.4} frame={f} />
      {talk && f < gary + 40 && <Bubble x={430} y={960} text="How was your day?" size={46} s={pop(f, 8)} tail="down" />}
      {f > rock + 24 && <Bubble x={820} y={1070} text="..." size={64} s={pop(f, rock + 24)} tail="down" />}
      {f > gary + 4 && <g transform={`translate(740 ${1450 - 150 * 1.4}) scale(${pop(f, gary + 4)})`}><rect x={-60} y={-8} width={120} height={22} rx={8} fill="#ff4d5e" stroke={INK} strokeWidth={4} transform="translate(0 -40)" /><text y={-24} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={20} fill="#fff">GARY</text></g>}
    </Camera>
  );
};
const Cloud2 = () => <g><ellipse cx={200} cy={400} rx={150} ry={36} fill="#ffe3c9" opacity={0.8} /><ellipse cx={800} cy={520} rx={190} ry={40} fill="#ffe3c9" opacity={0.7} /></g>;

export const OutroCta: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const first = wf(cfg, 'first');
  const p = pop(f, 4);
  const end = pop(f, 50);
  return (
    <Camera keys={[{ f: 0, x: 540, y: 960, z: 1.12 }, { f: d, x: 540, y: 960, z: 1.0 }]} ease={Easing.out}>
      <Sky tod={0.85} id="sky17" />
      <Hills y={1360} c1="#6bcf8c" c2="#47a56a" />
      <Shadow x={540} y={1486} w={110} />
      <Stickman pose={{ x: 540, y: 1480 - 158 * 1.3, s: 1.3, ...idle(f), ...shrug(), expr: 'smug', look: [0, -0.2] }} />
      <g transform={`translate(540 590) scale(${p}) rotate(${-3 + Math.sin(f * 0.1) * 1.5})`}>
        {['WHAT WOULD', 'YOU DO', 'FIRST?'].map((t, i) => <g key={i} transform={`translate(0 ${i * 120 - 100})`}><text textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={i === 2 ? 150 : 108} fill={i === 2 ? '#ffe14d' : '#fff'} stroke={INK} strokeWidth={18} paintOrder="stroke" strokeLinejoin="round">{t}</text></g>)}
      </g>
      {[[200, 1050], [880, 1000]].map(([x, y], i) => <text key={i} x={x} y={(y as number) + Math.sin(f * 0.2 + i) * 14} fontFamily={FONT_HEAD} fontWeight={800} fontSize={120} fill="#fff" stroke={INK} strokeWidth={10} paintOrder="stroke" transform={`rotate(${i ? 14 : -14} ${x} ${y})`} opacity={pop(f, first + i * 6)}>?</text>)}
      {f > 48 && (
        <g transform={`translate(540 1250) scale(${end})`}>
          <rect x={-330} y={-52} width={660} height={104} rx={52} fill="#ff4d5e" stroke={INK} strokeWidth={8} transform={`scale(${1 + Math.sin(f * 0.25) * 0.03})`} />
          <text y={16} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={50} fill="#fff" letterSpacing={2}>FOLLOW FOR MORE</text>
        </g>
      )}
      <Confetti frame={f - 6} x={540} y={600} n={60} seed={11} />
    </Camera>
  );
};
