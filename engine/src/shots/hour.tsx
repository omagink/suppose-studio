// HOOK + HOUR 1 shots
import React from 'react';
import { useCurrentFrame, interpolate, spring, Easing, pop, rand, clamp } from '../engine';
import { INK, W, H, FONT, FONT_HEAD, C } from '../theme';
import type { ShotProps } from '../types';
import { Stickman, solve } from '../components/Stickman';
import { walk, walkBob, idle, holdPhone, cupMouth } from '../components/poses';
import { Camera, camAt } from '../components/Camera';
import { Sky, Skyline, Street, Cloud, Building, Stars } from '../components/Scenery';
import { AlarmClock, Bed, Zzz, Phone, Planet, TrafficLight, Car, Bird, Tumbleweed, Bubble, Bush } from '../components/Props';
import { Bedroom, Nightstand, wf, seg, Shadow } from './common';

const BED = { x: 500, y: 1300, s: 1.15 };
const HIP = { x: 479, y: 1182 };

export const HookBedroom: React.FC<ShotProps> = ({ d }) => {
  const f = useCurrentFrame();
  const br = Math.sin(f * 0.2) * 2.5;
  const bub = 14 + Math.sin(f * 0.22) * 8;
  return (
    <Camera keys={[{ f: 0, x: 560, y: 1000, z: 1.0 }, { f: d, x: 400, y: 1130, z: 1.55 }]} ease={Easing.quadInOut}>
      <Bedroom f={f} />
      <Nightstand x={960} y={1195} />
      <AlarmClock x={960} y={1195} frame={f} hour={210} min={0} />
      <Bed x={BED.x} y={BED.y} s={BED.s} part="bed" />
      <Stickman pose={{ x: HIP.x, y: HIP.y + br * 0.3, s: 1.15, rot: -90, headRot: 90, expr: 'sleepy', scarf: false, lLeg: [0, 0], rLeg: [0, 0], lArm: [8, 10], rArm: [-6, 10] }} />
      <circle cx={196} cy={1155} r={bub} fill="#cfeaff" stroke={INK} strokeWidth={3} opacity={0.85} />
      <Bed x={BED.x} y={BED.y} s={BED.s} part="blanket" />
      <Zzz x={330} y={1060} frame={f} />
    </Camera>
  );
};

export const HookEarth: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const earthWord = wf(cfg, 'Earth');
  const r = 520, cx = 540, cy = 1340;
  const stickY = cy - r;
  const popCount = Math.round(interpolate(f, [2, 40], [8000, 1], { easing: Easing.quadOut }) * 1);
  const pretty = f < 4 ? '8,000,000,000' : popCount <= 1 ? '1' : popCount > 1000 ? (popCount * 1000000).toLocaleString('en-US') : popCount.toLocaleString('en-US');
  const title = pop(f, earthWord);
  return (
    <>
      <Camera keys={[{ f: 0, x: 540, y: stickY - 40, z: 3.0 }, { f: 40, x: 540, y: 1000, z: 1.0 }]} ease={Easing.out}>
        <rect x={-300} y={-300} width={W + 600} height={H + 600} fill="#080c2a" />
        <Stars n={110} seed={9} frame={f} h={1500} />
        <Planet x={cx} y={cy} r={r} rot={f * 1.2} />
        <Stickman pose={{ x: 540, y: stickY - 158 * 0.45, s: 0.45, expr: f > earthWord - 4 ? 'worried' : 'shock', look: [Math.sin(f * 0.2), 0.2], lArm: [20, 30], rArm: [-30, 40] }} />
        <g transform={`translate(540 ${stickY - 250})`}><path d="M 0 0 v -60" stroke={INK} strokeWidth={0} /></g>
      </Camera>
      {/* population counter */}
      <g transform="translate(540 520)">
        <text x={0} y={-62} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={36} fill="#9fb4ff" letterSpacing={6}>PEOPLE ON EARTH</text>
        <text x={0} y={34} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={f > 38 ? 128 : 92} fill="#fff" stroke={INK} strokeWidth={10} paintOrder="stroke" strokeLinejoin="round" style={{ transformBox: 'fill-box' }}>{pretty}</text>
      </g>
      {title > 0.01 && (
        <g transform={`translate(540 760) scale(${title}) rotate(-3)`}>
          <rect x={-380} y={-70} width={760} height={140} rx={30} fill="#ffd84d" stroke={INK} strokeWidth={8} />
          <text x={0} y={22} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={72} fill={INK}>LAST ONE. ALONE.</text>
        </g>
      )}
    </>
  );
};

export const HourWake: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const feels = wf(cfg, 'feels');
  const tf = Math.max(30, feels - 9);          // throw frame
  const hit = tf + 9;
  const sitP = Easing.back(seg(f, 10, 24, Easing.linear));
  const rot = interpolate(f, [10, 24], [-90, 0], { easing: Easing.out });
  const sitting = f >= 10;
  const wind = seg(f, tf - 8, tf - 1, Easing.out), thr = seg(f, tf - 1, tf + 2, Easing.out);
  const rA: [number, number] = [interpolate(wind - thr * 0, [0, 1], [30, -115]) * (1 - thr) + 105 * thr, 20 + 40 * wind * (1 - thr)];
  const rAfinal: [number, number] = f < tf - 8 ? [30, 20] : rA;
  const pose = {
    x: HIP.x, y: HIP.y, s: 1.15, rot, headRot: interpolate(f, [10, 24], [90, 0], { easing: Easing.out }), scarf: sitting,
    lLeg: [90 + rot, -2] as [number, number], rLeg: [86 + rot, -4] as [number, number],
    lArm: [20, 30] as [number, number], rArm: rAfinal, lean: sitting ? 10 : 0,
    expr: (f < 10 ? 'sleepy' : f < hit ? 'angry' : f < hit + 10 ? 'smug' : 'worried') as any,
    look: [f > hit + 10 ? Math.sin((f - hit) * 0.25) : 0.5, 0] as [number, number],
  };
  const j = solve(pose);
  // pillow projectile
  const flying = f >= tf && f < hit;
  const pT = clamp((f - tf) / (hit - tf));
  const pstart = j.hand.r; const target = [950, 1125];
  const px = pstart[0] + (target[0] - pstart[0]) * pT, py = pstart[1] + (target[1] - pstart[1]) * pT - Math.sin(pT * Math.PI) * 90;
  // clock
  const hitT = clamp((f - hit) / 22);
  const ringing = f >= 14 && f < hit;
  const clockX = 960 + hitT * 150, clockY = 1195 - Math.sin(hitT * Math.PI) * 110 + hitT * hitT * 120, clockRot = hitT * 540;
  const bang = f >= hit ? spring({ frame: f - hit, fps: 30, config: { damping: 9, stiffness: 220, mass: 0.6 } }) : 0;
  const shakeFrom = hit;
  return (
    <Camera keys={[{ f: 0, x: 540, y: 1020, z: 1.0 }, { f: d, x: 560, y: 1060, z: 1.12 }]} shake={{ amp: 14, from: shakeFrom, to: shakeFrom + 10 }} ease={Easing.quadInOut}>
      <Bedroom f={f} beam={1} />
      <Nightstand x={960} y={1195} />
      <g transform={`translate(${f >= hit ? clockX - 960 : 0} ${f >= hit ? clockY - 1195 : 0})`}>
        <AlarmClock x={960} y={1195} frame={f} ringing={ringing} hour={210} min={0} rot={clockRot} />
      </g>
      <Bed x={BED.x} y={BED.y} s={BED.s} part="bed" pillow={f < tf} />
      <Stickman pose={pose} />
      <Bed x={BED.x} y={BED.y} s={BED.s} part="blanket" />
      {flying && <g transform={`translate(${px} ${py}) rotate(${f * 40})`}><ellipse rx={50} ry={22} fill="#cfe9ff" stroke={INK} strokeWidth={5} /></g>}
      {bang > 0 && f < hit + 26 && (
        <g transform={`translate(950 1020) scale(${bang * 1.1}) rotate(-8)`}>
          <path d="M 0 -80 L 22 -34 L 72 -52 L 44 -8 L 90 14 L 38 26 L 46 76 L 4 44 L -34 84 L -32 30 L -86 24 L -48 -6 L -70 -50 L -22 -34 Z" fill="#ffd84d" stroke={INK} strokeWidth={6} strokeLinejoin="round" />
          <text y={12} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={40} fill={INK}>WHAM!</text>
        </g>
      )}
    </Camera>
  );
};

export const HourPhone: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const z0 = wf(cfg, 'zero', 0), z1 = wf(cfg, 'zero', 1), z2 = wf(cfg, 'zero', 2), any = wf(cfg, 'anything');
  const pose = { x: 640, y: 1390 - 158 * 1.25, s: 1.25, ...idle(f), ...holdPhone(), expr: (f > any + 4 ? 'deadpan' : f > z0 - 10 ? 'wow' : 'neutral') as any, look: [0.5, -0.6] as [number, number] };
  const j = solve(pose);
  const pc = [j.hand.r[0] + 10, j.hand.r[1] - 62];
  const cam = [{ f: 0, x: 560, y: 1100, z: 1.0 }, { f: z0 - 14, x: 560, y: 1100, z: 1.0 }, { f: z0 + 2, x: pc[0] - 20, y: pc[1] - 10, z: 3.1 }, { f: any - 2, x: pc[0] - 20, y: pc[1] - 10, z: 3.1 }, { f: any + 20, x: 600, y: 1060, z: 1.25 }];
  const row = (label: string, y: number, at: number, i: number) => {
    const p = pop(f, at);
    return (
      <g key={i} transform={`translate(0 ${y})`}>
        <rect x={8} y={0} width={136} height={44} rx={10} fill="#fff" opacity={0.14} />
        <text x={16} y={28} fontFamily={FONT} fontWeight={700} fontSize={15} fill="#cfd8ff">{label}</text>
        <g transform={`translate(124 22) scale(${p})`}><text y={11} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={34} fill="#ffd84d">0</text></g>
      </g>
    );
  };
  const screen = (
    <g>
      <rect width={152} height={282} rx={16} fill="#232b6e" />
      <rect y={150} width={152} height={132} rx={16} fill="#2f3a8f" opacity={0.6} />
      <text x={76} y={74} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={46} fill="#fff">7:03</text>
      <text x={76} y={94} textAnchor="middle" fontFamily={FONT} fontSize={13} fill="#a9b6ff">Tuesday</text>
      <text x={10} y={22} fontFamily={FONT} fontWeight={700} fontSize={11} fill="#ff6b7a">No Service</text>
      <g transform="translate(120 12)">{[0, 1, 2, 3].map((i) => <rect key={i} x={i * 6} y={10 - i * 3} width={4} height={4 + i * 3} fill="#5b6399" />)}</g>
      <g transform="translate(0 112)">
        {row('Messages', 0, z0, 0)}{row('Missed calls', 52, z1, 1)}{row('Anything', 104, z2, 2)}
      </g>
    </g>
  );
  return (
    <Camera keys={cam} ease={Easing.quadInOut}>
      <Bedroom f={f} beam={0.6} />
      <Bed x={BED.x} y={BED.y} s={BED.s} />
      <Shadow x={640} y={1395} w={90} />
      <Stickman pose={pose} />
      <g transform={`rotate(-8 ${pc[0]} ${pc[1]})`}><Phone x={pc[0]} y={pc[1]} w={170} h={300} screen={screen} glow={f > z0 - 6} /></g>
    </Camera>
  );
};

export const HourStreet: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const STREET = 1230;
  const walkP = seg(f, 6, 52, Easing.quadOut);
  const dist = walkP * 400;
  const stopped = f > 54;
  const px = 150 + dist;
  const lookX = f < 58 ? 0.6 : f < 72 ? -1 : f < 86 ? 1 : 0.9;
  const cam = [{ f: 0, x: 540, y: 960, z: 1.0 }, { f: 58, x: 560, y: 980, z: 1.05 }, { f: 88, x: 560, y: 980, z: 1.05 }, { f: d - 6, x: 640, y: 1130, z: 2.1 }];
  const c = camAt(cam, f, Easing.quadInOut);
  const tl = Math.floor(f / 22) % 3;
  const pigeon = wf(cfg, 'pigeon');
  const swoop = seg(f, 46, 64, Easing.out);
  const birdY = interpolate(swoop, [0, 1], [-420, 0]);
  const tumble = seg(f, 56, d + 10, Easing.linear);
  return (
    <Camera keys={cam} ease={Easing.quadInOut}>
      <Sky tod={0} id="sky1" />
      <g transform={`translate(${(c.x - 540) * 0.7} 0)`}>
        <Cloud x={120 + f * 0.8} y={420} s={1.3} /><Cloud x={720 - f * 0.4} y={330} s={1.0} /><Cloud x={420} y={560} s={0.8} o={0.8} />
        <Skyline baseY={STREET - 40} seed={11} scale={0.7} palette={['#a8c4f0', '#c3b4f0', '#a8e0d6', '#f0c4d0']} tileW={1500} dim={0} outline={false} />
      </g>
      <g transform={`translate(${(c.x - 540) * 0.25} 0)`}>
        <Skyline baseY={STREET} seed={4} />
      </g>
      <Building x={-30} y={STREET} w={280} h={520} color="#ffd166" roof="pointed" door seed={7} rows={5} cols={3} lit={() => 0.9} />
      <Street y={STREET} />
      <TrafficLight x={930} y={STREET + 76} state={tl === 0 ? 'red' : tl === 1 ? 'green' : 'yellow'} h={400} />
      <Car x={760} y={1470} s={1.1} color="#ff7e67" />
      <Bird x={760} y={1470 - 150 * 1.1 + birdY} s={0.8} head={Math.sin(f * 0.25) * 14 + (f > 90 ? 18 : 0)} fly={swoop < 1} flap={f * 0.9} />
      {tumble > 0 && <Tumbleweed x={-120 + tumble * 1500} y={1590} s={1.2} spin={tumble * 1500 * 0.9} />}
      <Shadow x={px} y={STREET + 70} w={90} />
      <Stickman pose={{ x: px, y: STREET + 70 - 158 * 1.1 + (stopped ? 0 : walkBob(dist) * 1.1), s: 1.1, ...(stopped ? idle(f) : walk(dist)), expr: f < 58 ? 'neutral' : f < 90 ? 'worried' : 'deadpan', look: [lookX, 0.1] }} frame={f} />
    </Camera>
  );
};

export const HourShout: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const hello = wf(cfg, 'hello');
  const shouting = f >= hello - 4 && f < hello + 24;
  const GY = 1400, S = 1.6;
  const pose = { x: 400, y: GY - 158 * S, s: S, ...idle(f), ...(shouting || f < hello ? cupMouth() : {}), expr: (shouting ? 'shock' : f > hello + 24 ? 'deadpan' : 'neutral') as any, talk: shouting ? 0.5 + 0.5 * Math.sin(f * 1.6) : 0, look: [0.8, -0.2] as [number, number], lean: shouting ? -8 : 0 };
  const echoes = [0, 14, 28, 42].map((dly, i) => ({ at: hello + dly, x: 640 + i * 90, y: 880 - i * 120, s: 1 - i * 0.22, o: 1 - i * 0.22 }));
  return (
    <Camera keys={[{ f: 0, x: 540, y: 1000, z: 1.05 }, { f: hello, x: 540, y: 1000, z: 1.05 }, { f: d, x: 600, y: 940, z: 1.3 }]} ease={Easing.quadInOut}>
      <Sky tod={0.35} id="sky2" />
      <Cloud x={160} y={420} s={1.2} /><Cloud x={760} y={520} s={0.9} />
      <Skyline baseY={GY - 60} seed={21} scale={0.8} palette={['#b7c4ee', '#d0bff0', '#b4e6dc']} dim={0.05} outline={false} />
      <Street y={GY - 60} />
      <Shadow x={400} y={GY} w={110} />
      <Stickman pose={pose} />
      {echoes.map((e, i) => {
        const p = pop(f, e.at);
        return p > 0.01 ? (
          <g key={i} opacity={e.o * Math.min(1, p)}>
            <Bubble x={e.x} y={e.y} s={e.s * p} text={i === 0 ? 'HELLO?!' : 'hello...'} tail="down" size={i === 0 ? 76 : 64} />
          </g>
        ) : null;
      })}
      {Array.from({ length: 3 }, (_, i) => {
        const t = clamp((f - hello - i * 6) / 30);
        return f >= hello && t < 1 ? <path key={i} d="M 0 -50 Q 40 0 0 50" transform={`translate(${470 + t * 340} 960) scale(${1 + t * 2})`} stroke="#fff" strokeWidth={8} fill="none" opacity={1 - t} strokeLinecap="round" /> : null;
      })}
    </Camera>
  );
};
