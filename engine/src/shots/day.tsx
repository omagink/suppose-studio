// DAY 1 shots
import React from 'react';
import { useCurrentFrame, interpolate, Easing, pop, clamp, rand } from '../engine';
import { INK, W, H, FONT, FONT_HEAD, C } from '../theme';
import type { ShotProps } from '../types';
import { Stickman, solve } from '../components/Stickman';
import { walk, idle, cheer, sit, hang, holdPhone } from '../components/poses';
import { Camera } from '../components/Camera';
import { Car, Confetti, Table, Sundae, TrafficLight, StreetLamp, Phone, Tumbleweed } from '../components/Props';
import { CityBG, STREET, wf, seg, Shadow, ShopFront, Bunting, Balloon, SpeedLines } from './common';

export const DayParty: React.FC<ShotProps> = ({ d }) => {
  const f = useCurrentFrame();
  const hopY = -Math.abs(Math.sin(f * 0.33)) * 110;
  const s = 1.3;
  return (
    <Camera keys={[{ f: 0, x: 540, y: 1100, z: 1.3 }, { f: 14, x: 540, y: 1000, z: 1.0 }, { f: d, x: 540, y: 1000, z: 1.06 }]} shake={{ amp: 10, from: 0, to: 12 }} ease={Easing.out}>
      <CityBG f={f} tod={0} id="sky3" />
      <Bunting y={640} f={f} />
      {[['#ff4d5e', 120], ['#ffd84d', 960], ['#4cd964', 230], ['#a78bfa', 860]].map(([c, x], i) => <Balloon key={i} x={x as number} y={1150 - ((f * 5 + i * 120) % 700) + 300} color={c as string} s={1.3} />)}
      <Shadow x={540} y={STREET + 70} w={110 - hopY * -0.2} />
      <Stickman pose={{ x: 540, y: STREET + 70 - 158 * s + hopY, s, ...cheer(f), hat: 'party', expr: 'laugh', wind: 18, lLeg: [10, -20], rLeg: [-10, -20] }} />
      <Confetti frame={f - 3} x={540} y={900} n={70} />
    </Camera>
  );
};

export const DayDrive: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const yours = wf(cfg, 'yours'), too = wf(cfg, 'too');
  const sp = f * 36;
  const bounce = Math.sin(f * 0.9) * 5;
  const honk1 = f >= yours && f < yours + 9, honk2 = f >= too && f < too + 9;
  const shops = [['PIZZA', C.coral], ['TOYS', C.teal], ['BOOKS', C.lav], ['CAFE', C.yellow]];
  const carY = 1500, S = 1.6, roof = carY - 150 * S;
  return (
    <Camera keys={[{ f: 0, x: 540, y: 1000, z: 1.0 }, { f: d, x: 540, y: 1040, z: 1.12 }]} shake={{ amp: 14, from: yours, to: yours + 8 }}>
      <CityBG f={f} tod={0} scroll={sp} id="sky4" cloudSpeed={2} />
      {shops.map(([label, col], i) => {
        const x = (((1500 + i * 780 - sp * 1.0) % 3120) + 3120) % 3120 - 500;
        return <ShopFront key={i} x={x} y={STREET + 4} w={340} h={420} color={col as string} label={label as string} />;
      })}
      <SpeedLines f={f} o={0.35} />
      <Car x={540} y={carY + bounce} s={S} color={C.red} wheel={sp * 1.6} honk={honk1 || honk2} />
      <Stickman pose={{ x: 520, y: roof + bounce - 158 * 1.0 + 6, s: 1.0, ...cheer(f), lLeg: [12, -10], rLeg: [-8, -10], expr: 'laugh', wind: 30 + Math.sin(f) * 8, look: [0.8, -0.2] }} />
      {(honk1 || honk2) && <g transform={`translate(760 ${1150}) scale(${pop(f, honk1 ? yours : too)}) rotate(-6)`}><rect x={-120} y={-52} width={240} height={104} rx={24} fill="#ffd84d" stroke={INK} strokeWidth={7} /><text y={24} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={66} fill={INK}>BEEP!</text></g>}
    </Camera>
  );
};

export const DaySundae: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const nobody = wf(cfg, 'Nobody');
  const left = 1 - 0.75 * seg(f, 10, 74, Easing.linear);
  const spoon = 100 + 38 * Math.sin(f * 0.38);
  const S = 1.15;
  const hipX = 735, hipYv = 1485;
  const pose = { x: hipX, y: hipYv, s: S, flip: true, ...sit(), lean: 18, rArm: [spoon, 38] as [number, number], lArm: [60, 30] as [number, number], expr: (f > 70 ? 'smug' : 'yum') as any, look: [-0.8, 0.4] as [number, number] };
  const j = solve(pose);
  const tl = (i: number) => (Math.floor((f + i * 9) / 16) % 3 === 0 ? 'green' : Math.floor((f + i * 9) / 16) % 3 === 1 ? 'yellow' : 'red') as any;
  return (
    <Camera keys={[{ f: 0, x: 640, y: 1330, z: 1.8 }, { f: nobody - 4, x: 640, y: 1330, z: 1.8 }, { f: nobody + 26, x: 540, y: 980, z: 1.0 }]} ease={Easing.inOut}>
      <CityBG f={f} tod={0.1} id="sky5" />
      {Array.from({ length: 7 }, (_, i) => <rect key={i} x={40 + i * 150} y={1370} width={90} height={190} fill="#f4e9b1" opacity={0.85} />)}
      <TrafficLight x={90} y={STREET + 76} state={tl(0)} h={400} /><TrafficLight x={990} y={STREET + 76} state={tl(1)} h={400} />
      <Table x={470} y={1470} w={300} />
      <Sundae x={480} y={1442} s={1.15} left={left} />
      <rect x={hipX - 50} y={hipYv + 10} width={100} height={20} rx={8} fill="#a8734a" stroke={INK} strokeWidth={5} /><rect x={hipX - 10} y={hipYv + 28} width={20} height={130} fill="#8a5a3a" stroke={INK} strokeWidth={5} />
      <Stickman pose={pose} />
      <g transform={`translate(${j.hand.r[0]} ${j.hand.r[1]}) rotate(${-30 + Math.sin(f * 0.38) * 20})`}><path d="M 0 0 L -22 -16" stroke="#cfd6e6" strokeWidth={6} strokeLinecap="round" /><ellipse cx={-26} cy={-19} rx={9} ry={6} fill="#cfd6e6" stroke={INK} strokeWidth={3} /></g>
      {f > nobody + 8 && <Tumbleweed x={-100 + (f - nobody - 8) * 24} y={1640} s={1.2} spin={f * 12} />}
    </Camera>
  );
};

export const DayLonely: React.FC<ShotProps> = ({ d }) => {
  const f = useCurrentFrame();
  const tod = interpolate(f, [0, d], [0.9, 1.75], { easing: Easing.linear });
  const lampOn = f > 38;
  const pose = { x: 540, y: STREET + 70, s: 1.15, ...sit(), ...hang(), ...holdPhone(), lean: 8, headRot: 14, expr: (f > 36 ? 'cry' : 'sad') as any, look: [0.5, 0.8] as [number, number] };
  return (
    <Camera keys={[{ f: 0, x: 540, y: 1080, z: 1.05 }, { f: d, x: 560, y: 1150, z: 1.75 }]} ease={Easing.quadInOut}>
      <CityBG f={f} tod={tod} id="sky6" lit={(bx, r, c) => (f > 10 + rand(bx * 0.7 + r) * 40 && rand(bx + c * 3 + r) > 0.5 ? 1 : 0)} />
      <StreetLamp x={250} y={STREET + 76} on={lampOn} h={420} />
      <StreetLamp x={900} y={STREET + 76} on={lampOn} h={420} />
      <Shadow x={540} y={STREET + 78} w={90} />
      <Stickman pose={pose} />
      <Phone x={pose.x + 108} y={STREET + 70 - 158 * 1.15 - 46} w={86} h={150} rot={-8} glow screen={<g><rect width={68} height={132} rx={10} fill="#232b6e" /><text x={34} y={62} textAnchor="middle" fontFamily={FONT} fontWeight={700} fontSize={13} fill="#ff6b7a">No</text><text x={34} y={80} textAnchor="middle" fontFamily={FONT} fontWeight={700} fontSize={13} fill="#ff6b7a">Signal</text></g>} />
      {['chirp...', 'chirp...'].map((t, i) => <text key={i} x={780 + i * 40} y={900 - i * 90 - ((f * 0.8 + i * 20) % 30)} fontFamily={FONT} fontWeight={700} fontSize={34} fill="#fff" opacity={0.5 * Math.abs(Math.sin(f * 0.1 + i))}>{t}</text>)}
    </Camera>
  );
};
