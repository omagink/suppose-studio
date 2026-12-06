// TOPIC: "What if every lie cost you $100?" – shots
import React from 'react';
import { useCurrentFrame, interpolate, Easing, pop, clamp, rand } from '../engine';
import { INK, W, FONT, FONT_HEAD } from '../theme';
import type { ShotProps } from '../types';
import { Stickman, solve } from '../components/Stickman';
import { walk, walkBob, idle, sit, shrug, cheer, holdPhone } from '../components/poses';
import { Camera } from '../components/Camera';
import { Window, Bubble, Phone, Tumbleweed, Table } from '../components/Props';
import { CityBG, STREET, wf, seg, Shadow } from './common';

const FL = 1250; // room floor
const hip = (s: number, ground = FL) => ground - 158 * s;

// ---------- small reusable bits ----------
const Room: React.FC<{ wall?: string; floor?: string; win?: boolean }> = ({ wall = '#ffd9b8', floor = '#c98b5a', win = true }) => (
  <g>
    <rect x={-300} y={-300} width={1680} height={1550} fill={wall} />
    <rect x={-300} y={FL - 6} width={1680} height={1100} fill={floor} />
    <rect x={-300} y={FL - 12} width={1680} height={14} fill="#a96f43" />
    {win && <Window x={800} y={560} w={240} h={320} />}
  </g>
);

const Bill: React.FC<{ x: number; y: number; r?: number; o?: number; s?: number }> = ({ x, y, r = 0, o = 1, s = 1 }) => (
  <g transform={`translate(${x} ${y}) rotate(${r}) scale(${s})`} opacity={o}>
    <rect x={-46} y={-26} width={92} height={52} rx={7} fill="#5fd38d" stroke={INK} strokeWidth={5} />
    <circle r={13} fill="#b6f2cf" stroke={INK} strokeWidth={3} />
    <text y={7} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={20} fill={INK}>$</text>
  </g>
);

/** Bills flying off in an arc, starting at frame `at`. */
const Bills: React.FC<{ f: number; at: number; from: [number, number]; to?: [number, number]; n?: number }> = ({ f, at, from, to, n = 5 }) => {
  const dst = to ?? [from[0] + 240, from[1] - 520];
  return (
    <g>
      {Array.from({ length: n }, (_, i) => {
        const t = (f - at - i * 2) / 36;
        if (t < 0 || t > 1) return null;
        const e = Easing.out(t);
        const x = from[0] + (dst[0] - from[0]) * e + Math.sin(i * 2.1) * 70 * e;
        const y = from[1] + (dst[1] - from[1]) * e - Math.sin(t * Math.PI) * 120;
        return <Bill key={i} x={x} y={y} r={(i - 2) * 25 + t * 200} o={1 - Math.max(0, t - 0.7) * 3.3} />;
      })}
    </g>
  );
};

/** Slam-in red "-$100" stamp. */
const Cost: React.FC<{ f: number; at: number; x: number; y: number; s?: number; text?: string; color?: string }> = ({ f, at, x, y, s = 1, text = '-$100', color = '#ff3b4e' }) => {
  const p = pop(f, at);
  if (f < at || p <= 0.01) return null;
  const fade = clamp((f - at - 50) / 14);
  return (
    <g transform={`translate(${x} ${y - (f - at) * 0.6}) scale(${p * s}) rotate(-6)`} opacity={1 - fade}>
      <text textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={120} fill={color} stroke={INK} strokeWidth={16} paintOrder="stroke" strokeLinejoin="round">{text}</text>
    </g>
  );
};

const Mom: React.FC<{ pose: any }> = ({ pose }) => {
  const g = solve(pose);
  const s = pose.s ?? 1;
  return (
    <g>
      <Stickman pose={pose} />
      <circle cx={g.head[0] + (pose.flip ? 6 : -6) * s} cy={g.head[1] - 66 * s} r={22 * s} fill="#7b4a2d" stroke={INK} strokeWidth={5} />
      <path d={`M ${g.head[0] - 40 * s} ${g.head[1] - 28 * s} Q ${g.head[0]} ${g.head[1] - 74 * s} ${g.head[0] + 40 * s} ${g.head[1] - 28 * s}`} fill="none" stroke="#7b4a2d" strokeWidth={14 * s} strokeLinecap="round" />
    </g>
  );
};

const Zip: React.FC<{ x: number; y: number; s?: number; p?: number }> = ({ x, y, s = 1, p = 1 }) => (
  <g transform={`translate(${x} ${y}) scale(${s})`} opacity={clamp(p * 2)}>
    <path d={`M -26 0 H ${-26 + 52 * p}`} stroke={INK} strokeWidth={9} strokeLinecap="round" />
    {Array.from({ length: 6 }, (_, i) => <path key={i} d={`M ${-24 + i * 9} -7 v 14`} stroke="#ffd84d" strokeWidth={4} opacity={i * 9 < 52 * p ? 1 : 0} />)}
    <rect x={-26 + 52 * p - 5} y={-9} width={12} height={18} rx={3} fill="#ffd84d" stroke={INK} strokeWidth={3} />
  </g>
);

const Thumb: React.FC<{ x: number; y: number; s?: number }> = ({ x, y, s = 1 }) => (
  <g transform={`translate(${x} ${y}) scale(${s})`}>
    <rect x={-13} y={-8} width={30} height={24} rx={9} fill="#ffe0b8" stroke={INK} strokeWidth={4} />
    <rect x={-8} y={-30} width={13} height={26} rx={6} fill="#ffe0b8" stroke={INK} strokeWidth={4} />
  </g>
);

// ---------- 1. mom ----------
export const LieMom: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const hw = wf(cfg, 'homework'), minus = wf(cfg, 'Minus');
  const ks = 0.95, ms = 1.18;
  const kid = { x: 390, y: hip(ks), s: ks, ...idle(f), expr: f > hw ? 'smug' : 'neutral', talk: f > hw && f < hw + 30 ? 1 : 0, lArm: [12, 14], rArm: [-30, 40] } as any;
  const mom = { x: 720, y: hip(ms), s: ms, flip: true, ...idle(f + 9), expr: f > minus ? 'neutral' : 'happy', rArm: [-10, 25] } as any;
  const kg = solve(kid);
  return (
    <>
    <Camera keys={[{ f: 0, x: 540, y: 1030, z: 1.28 }, { f: d, x: 540, y: 1020, z: 1.42 }]} ease={Easing.quadInOut}>
      <Room />
      {/* untouched homework on the floor, game controller in hand */}
      <g transform={`translate(230 ${FL + 4})`}>
        <rect x={-60} y={-22} width={120} height={22} fill="#fff" stroke={INK} strokeWidth={5} />
        <rect x={-52} y={-40} width={110} height={20} fill="#ff8f8f" stroke={INK} strokeWidth={5} />
        <text y={-50} textAnchor="middle" fontFamily={FONT} fontWeight={700} fontSize={30} fill={INK}>homework</text>
      </g>
      <Shadow x={390} y={FL + 6} w={90} /><Shadow x={720} y={FL + 6} w={100} />
      <Stickman pose={kid} />
      <rect x={kg.hand.r[0] - 26} y={kg.hand.r[1] - 12} width={52} height={26} rx={10} fill="#3b82f6" stroke={INK} strokeWidth={5} />
      <Mom pose={mom} />
      {f >= hw && f < minus + 40 && <Bubble x={430} y={780} text="Homework: done!" size={50} s={pop(f, hw)} tail="down" />}
      <Bills f={f} at={minus} from={[kg.hand.l[0], kg.hand.l[1]]} to={[300, 700]} n={5} />
      <Cost f={f} at={minus} x={540} y={900} />
    </Camera>
    <ColdOpen f={f} />
    </>
  );
};

/** Cold-open hook: slams a rule card in the first second, then dissolves into the scene. */
const ColdOpen: React.FC<{ f: number }> = ({ f }) => {
  if (f > 34) return null;
  const p = pop(f, 1);
  const out = clamp((f - 24) / 8);
  return (
    <g opacity={1 - out}>
      <rect x={0} y={0} width={W} height={1920} fill="#1b1b2f" opacity={0.78 * (1 - out)} />
      <g transform={`translate(540 640) scale(${p * (1 + out * 0.4)}) rotate(-4)`}>
        <text y={-120} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={92} fill="#fff" stroke={INK} strokeWidth={16} paintOrder="stroke" strokeLinejoin="round">EVERY LIE</text>
        <text y={20} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={150} fill="#ff4d5e" stroke={INK} strokeWidth={20} paintOrder="stroke" strokeLinejoin="round">COSTS $100</text>
      </g>
      {[0, 1, 2, 3, 4, 5].map((i) => <Bill key={i} x={150 + i * 155} y={1120 + Math.sin(f * 0.4 + i) * 14} r={(i - 3) * 14 + Math.sin(f * 0.3 + i) * 6} s={1.1} />)}
    </g>
  );
};

// ---------- 2. friend text ----------
export const LieFriend: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const five = wf(cfg, 'five'), minus = wf(cfg, 'Minus'), asks = wf(cfg, 'asks');
  const s = 1.0;
  const kid = { x: 400, y: FL - 74 - 158 * s * 0.0 - 4, s, ...sit(), ...holdPhone(), expr: f > five ? 'smug' : 'neutral', lean: -4, talk: f > five && f < five + 28 ? 1 : 0 } as any;
  const g = solve(kid);
  return (
    <Camera keys={[{ f: 0, x: 520, y: 1050, z: 1.28 }, { f: d, x: 510, y: 1040, z: 1.42 }]} ease={Easing.quadInOut}>
      <Room wall="#cfe4ff" floor="#9d7bd0" />
      {/* couch */}
      <g>
        <rect x={150} y={FL - 150} width={460} height={150} rx={30} fill="#e0577a" stroke={INK} strokeWidth={7} />
        <rect x={120} y={FL - 250} width={90} height={250} rx={30} fill="#c9446a" stroke={INK} strokeWidth={7} />
      </g>
      <Stickman pose={kid} />
      <rect x={g.hand.r[0] - 18} y={g.hand.r[1] - 38} width={36} height={64} rx={9} fill="#2a2a3f" stroke={INK} strokeWidth={5} />
      {f >= asks && <Bubble x={700} y={720} text="where are you??" size={44} s={pop(f, asks)} tail="down" fill="#dff4ff" />}
      {f >= five && f < minus + 40 && <Bubble x={360} y={880} text="5 min away!" size={50} s={pop(f, five)} tail="down" />}
      <g transform={`translate(470 ${FL - 220})`} opacity={0.9}>
        <circle r={12} fill="#fff" stroke={INK} strokeWidth={3} />
      </g>
      <Bills f={f} at={minus} from={[g.hand.l[0], g.hand.l[1]]} to={[700, 760]} n={5} />
      <Cost f={f} at={minus} x={540} y={1130} />
    </Camera>
  );
};

// ---------- 3. broke ----------
export const LieBroke: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const broke = wf(cfg, 'broke');
  const s = 1.1;
  const pose = { x: 540, y: hip(s, STREET + 60), s, ...shrug(), expr: f > broke ? 'cry' : 'deadpan', lLeg: [4, 0], rLeg: [-4, 0] } as any;
  const g = solve(pose);
  const stamp = pop(f, broke);
  return (
    <Camera keys={[{ f: 0, x: 540, y: 1060, z: 1.25 }, { f: d, x: 540, y: 1030, z: 1.38 }]} ease={Easing.quadInOut}>
      <CityBG f={f} tod={0.15} id="sky_b" />
      <Shadow x={540} y={STREET + 66} w={100} />
      <Stickman pose={pose} />
      {/* empty pockets */}
      {[-1, 1].map((k) => <ellipse key={k} cx={540 + k * 58} cy={g.head[1] + 300} rx={22} ry={34} fill="#fff" stroke={INK} strokeWidth={5} />)}
      <g transform={`translate(300 ${g.head[1] - 20}) scale(0.75)`}>
        <rect x={-150} y={-52} width={300} height={104} rx={22} fill="#1b1b2f" stroke={INK} strokeWidth={6} />
        <text y={26} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={74} fill="#ff5a5a">8:59 AM</text>
      </g>
      <Tumbleweed x={((f * 7) % 1500) - 200} y={STREET + 30} spin={f * 12} />
      {f >= broke && (
        <g transform={`translate(660 ${g.head[1] - 170}) scale(${stamp * 0.8}) rotate(-8)`}>
          <rect x={-300} y={-80} width={600} height={160} rx={26} fill="#ff3b4e" stroke={INK} strokeWidth={9} />
          <text y={30} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={112} fill="#fff">BROKE</text>
        </g>
      )}
    </Camera>
  );
};

// ---------- 4. the whole world ----------
export const LieWorld: React.FC<ShotProps> = ({ d }) => {
  const f = useCurrentFrame();
  const z = interpolate(f, [0, d], [1.7, 0.95], { easing: Easing.quadOut });
  return (
    <Camera keys={[{ f: 0, x: 540, y: 1150, z: 2.0 }, { f: d, x: 540, y: 1060, z: 1.25 }]} ease={Easing.quadOut}>
      <CityBG f={f} tod={0} id="sky_w" />
      {Array.from({ length: 9 }, (_, i) => {
        const s = 0.62 + (i % 3) * 0.1, x = 80 + i * 118, dir = i % 2 ? 1 : -1;
        const dist = f * 3 * dir * 0.6 + i * 40;
        const pose = { x: x + Math.sin(f * 0.04 + i) * 14, y: hip(s, STREET + 90 + (i % 3) * 24) + walkBob(dist) * 0.3, s, flip: dir < 0, ...walk(dist, 0.9), expr: 'neutral' } as any;
        const t0 = 6 + i * 6, ph = ((f - t0) % 54 + 54) % 54;
        return (
          <g key={i}>
            <Stickman pose={pose} />
            {f > t0 && ph < 30 && (
              <text x={x} y={STREET - 190 - ph * 1.6 + (i % 3) * 24} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={64} fill="#ff3b4e" stroke={INK} strokeWidth={10} paintOrder="stroke" opacity={1 - ph / 30}>-$100</text>
            )}
          </g>
        );
      })}
    </Camera>
  );
};

// ---------- 5. dating / interviews / politicians ----------
export const LieChaos: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const a = wf(cfg, 'Dating'), b = wf(cfg, 'Job'), c = wf(cfg, 'Politicians');
  const ph = f >= c ? 2 : f >= b ? 1 : 0;
  const t0 = [a, b, c][ph], lf = f - t0;
  const s = 1.0;
  const slide = (1 - Easing.out(clamp(lf / 10))) * 900;
  const bgs = [['#ffd0e0', '#e88fb0'], ['#d8e6ff', '#7f8fb8'], ['#ffe9b8', '#b9894f']];
  return (
    <Camera keys={[{ f: 0, x: 540, y: 1040, z: 1.18 }, { f: d, x: 540, y: 1030, z: 1.28 }]}>
      <Room wall={bgs[ph][0]} floor={bgs[ph][1]} win={false} />
      <g transform={`translate(${slide} 0)`}>
        {ph === 0 && (() => {
          const pose = { x: 300, y: hip(s), s, ...holdPhone(), expr: lf > 22 ? 'worried' : 'happy' } as any;
          const g = solve(pose);
          return (
            <g>
              <Shadow x={300} y={FL + 6} /><Stickman pose={pose} />
              <rect x={g.hand.r[0] - 14} y={g.hand.r[1] - 34} width={30} height={52} rx={7} fill="#2a2a3f" stroke={INK} strokeWidth={4} />
              <Phone x={760} y={830} w={300} h={540} glow screen={
                <g fontFamily={FONT} fontWeight={700}>
                  <rect width={282} height={522} fill="#ffe8f1" />
                  <circle cx={141} cy={110} r={60} fill="#fff" stroke={INK} strokeWidth={5} />
                  <text x={141} y={225} textAnchor="middle" fontSize={34} fill={INK}>I love hiking!</text>
                  {lf > 16 && <g transform="translate(141 330) rotate(-8)"><rect x={-110} y={-36} width={220} height={72} rx={12} fill="#ff3b4e" stroke={INK} strokeWidth={5} /><text y={14} textAnchor="middle" fontSize={40} fill="#fff">-$100</text></g>}
                  {lf > 30 && <text x={141} y={440} textAnchor="middle" fontSize={32} fill="#3b3b5c">(I hate hiking.)</text>}
                </g>} />
            </g>
          );
        })()}
        {ph === 1 && (
          <g>
            <Shadow x={380} y={FL + 6} /><Shadow x={760} y={FL + 6} />
            <Stickman pose={{ x: 380, y: hip(s), s, ...idle(f), expr: lf > 20 ? 'worried' : 'panic', rArm: [-20, 30] } as any} />
            <Mom pose={{ x: 760, y: hip(1.1), s: 1.1, flip: true, ...idle(f + 4), expr: 'deadpan' } as any} />
            <Table x={590} y={FL - 130} w={280} />
            <Bubble x={400} y={700} text="My weakness is..." size={46} tail="down" s={pop(f, t0 + 8)} />
            {lf > 24 && <Cost f={lf} at={26} x={540} y={900} s={0.8} text="-$100" />}
            <text x={780} y={900} fontSize={0} />
          </g>
        )}
        {ph === 2 && (() => {
          const pose = { x: 650, y: hip(1.05), s: 1.05, flip: true, ...idle(f), expr: 'deadpan' } as any;
          const g = solve(pose);
          return (
            <g>
              <Shadow x={650} y={FL + 6} />
              <Stickman pose={{ x: 330, y: hip(0.9), s: 0.9, ...idle(f + 5), expr: 'shock', rArm: [-150, 40] } as any} />
              <Stickman pose={pose} />
              <Zip x={g.head[0] - 4} y={g.head[1] + 22} s={1.2} p={clamp((lf - 14) / 8)} />
              <g transform={`translate(650 ${FL - 220})`}>
                <rect x={-120} y={0} width={240} height={220} rx={12} fill="#9c6b3a" stroke={INK} strokeWidth={7} />
                <g transform="translate(-78 0)"><rect x={-6} y={-70} width={12} height={72} fill="#2a2a3f" /><circle cy={-82} r={18} fill="#2a2a3f" /></g>
              </g>
              <Bubble x={380} y={700} text="Will you answer?" size={42} tail="down" s={pop(f, t0 + 6)} />
              <Bubble x={720} y={620} text="..." size={64} tail="down" s={pop(f, t0 + 24)} fill="#f3f3f3" />
            </g>
          );
        })()}
      </g>
    </Camera>
  );
};

// ---------- 6. haircut ----------
export const LieHaircut: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const love = wf(cfg, 'haircut'), fin = wf(cfg, 'financial');
  const s = 1.05;
  const A = { x: 350, y: hip(s), s, ...idle(f), expr: f > fin ? 'cry' : 'worried', rArm: [-20, 30] } as any;
  const B = { x: 730, y: hip(s), s, flip: true, ...idle(f + 6), expr: 'smug' } as any;
  const gB = solve(B), gA = solve(A);
  return (
    <Camera keys={[{ f: 0, x: 540, y: 1040, z: 1.22 }, { f: d, x: 540, y: 1030, z: 1.36 }]} ease={Easing.quadInOut}>
      <Room wall="#dff3d8" floor="#8fb88a" win={false} />
      <Shadow x={350} y={FL + 6} /><Shadow x={730} y={FL + 6} />
      <Stickman pose={B} />
      {/* terrible haircut */}
      <g stroke={INK} strokeWidth={6} strokeLinecap="round" fill="none">
        {[-34, -18, -2, 14, 30].map((o, i) => <path key={i} d={`M ${gB.head[0] + o * 0.9 + 10} ${gB.head[1] - 40} q ${(i - 2) * 8} -${30 + (i % 2) * 28} ${(i - 2) * 16} -${52 + (i % 3) * 18}`} />)}
      </g>
      <Stickman pose={A} />
      {f >= love - 6 && f < fin - 6 && <Bubble x={380} y={720} text="Love the haircut!" size={52} tail="down" s={pop(f, love - 6)} />}
      {f >= fin - 4 && <Bubble x={700} y={720} text="...thanks?" size={50} tail="down" s={pop(f, fin - 4)} fill="#f3f3f3" />}
      <Bills f={f} at={love + 8} from={[gA.hand.l[0], gA.hand.l[1]]} to={[540, 800]} n={4} />
      <Cost f={f} at={love + 8} x={540} y={880} s={0.9} />
    </Camera>
  );
};

// ---------- 7. loophole ----------
export const LieLoophole: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const loop = wf(cfg, 'loophole'), silent = wf(cfg, 'silent'), nothing = wf(cfg, 'nothing');
  const s = 1.15;
  const pose = { x: 540, y: hip(s), s, ...idle(f), expr: f > silent ? 'smug' : f > loop ? 'wow' : 'neutral', lArm: f > silent ? [20, 120] : [6, 12] } as any;
  const g = solve(pose);
  const bulb = pop(f, loop);
  return (
    <Camera keys={[{ f: 0, x: 540, y: 1030, z: 1.35 }, { f: d, x: 540, y: 1000, z: 1.5 }]} ease={Easing.quadInOut}>
      <Room wall="#2b2f5c" floor="#3a3f73" win={false} />
      <Shadow x={540} y={FL + 6} />
      <Stickman pose={pose} />
      <Zip x={g.head[0] + 6} y={g.head[1] + 22} s={1.3} p={clamp((f - silent) / 8)} />
      {f >= loop && (
        <g transform={`translate(540 ${g.head[1] - 190}) scale(${bulb})`}>
          <g stroke="#ffe14d" strokeWidth={8} strokeLinecap="round">{Array.from({ length: 8 }, (_, i) => <path key={i} d={`M ${Math.cos(i * 0.785) * 78} ${Math.sin(i * 0.785) * 78} L ${Math.cos(i * 0.785) * 112} ${Math.sin(i * 0.785) * 112}`} />)}</g>
          <circle r={58} fill="#ffe14d" stroke={INK} strokeWidth={7} />
          <rect x={-24} y={52} width={48} height={32} rx={8} fill="#cfcfd8" stroke={INK} strokeWidth={6} />
        </g>
      )}
      {f >= nothing && (
        <g transform={`translate(540 760) scale(${pop(f, nothing)}) rotate(-5)`}>
          <rect x={-260} y={-90} width={520} height={180} rx={30} fill="#5fd38d" stroke={INK} strokeWidth={9} />
          <text y={34} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={130} fill="#fff" stroke={INK} strokeWidth={10} paintOrder="stroke">$0</text>
        </g>
      )}
    </Camera>
  );
};

// ---------- 8. awkward nods ----------
export const LieNods: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const thumbs = wf(cfg, 'thumbs-ups') || wf(cfg, 'suspicious');
  const rows = [[200, 440, 700, 900], [320, 560, 800]];
  return (
    <Camera keys={[{ f: 0, x: 540, y: 1080, z: 1.3 }, { f: d, x: 540, y: 1070, z: 1.25 }]}>
      <CityBG f={f} tod={0} id="sky_n" />
      {rows.map((xs, r) => xs.map((x, i) => {
        const s = 0.8 + r * 0.12, y = hip(s, STREET + 60 + r * 90);
        const nod = Math.sin(f * 0.28 + i * 1.3 + r) * 9;
        const up = f > thumbs;
        const pose = { x, y, s, ...idle(f + i * 3), expr: up ? 'smug' : 'deadpan', headRot: nod, rArm: up ? [150, 20] : [-6, 12], flip: (i + r) % 2 === 0 } as any;
        const g = solve(pose);
        return (
          <g key={`${r}-${i}`}>
            <Shadow x={x} y={STREET + 66 + r * 90} w={70} />
            <Stickman pose={pose} />
            {up && <Thumb x={g.hand.r[0]} y={g.hand.r[1] - 14} s={0.9 + r * 0.1} />}
          </g>
        );
      }))}
    </Camera>
  );
};

// ---------- 9. honesty is a luxury ----------
export const LieLuxury: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const lux = wf(cfg, 'luxury'), sil = wf(cfg, 'silence');
  const s = 1.05;
  const pose = { x: 760, y: hip(s), s, flip: true, ...idle(f), expr: f > sil ? 'smug' : 'yum', lArm: [20, 110] } as any;
  const g = solve(pose);
  return (
    <Camera keys={[{ f: 0, x: 540, y: 1040, z: 1.22 }, { f: d, x: 540, y: 1020, z: 1.35 }]} ease={Easing.quadInOut}>
      <Room wall="#f4ead6" floor="#b8a07a" win={false} />
      {/* museum pedestal with glass dome */}
      <g transform="translate(330 0)">
        <rect x={-110} y={FL - 220} width={220} height={220} fill="#fff" stroke={INK} strokeWidth={7} />
        <path d={`M -100 ${FL - 220} v -150 a 100 100 0 0 1 200 0 v 150 z`} fill="#bfe8ff" opacity={0.55} stroke={INK} strokeWidth={6} />
        <text y={FL - 330} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={34} fill="#d98a00">HONESTY</text>
        <path d={`M 0 ${FL - 260} c -40 -36 -70 -2 -40 28 l 40 36 l 40 -36 c 30 -30 0 -64 -40 -28 z`} fill="#ffd84d" stroke={INK} strokeWidth={5} />
        {f >= lux && (
          <g transform={`translate(0 ${FL - 120}) scale(${pop(f, lux)})`}>
            <rect x={-70} y={-30} width={140} height={60} rx={14} fill="#ffd84d" stroke={INK} strokeWidth={6} />
            <text y={14} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={44} fill={INK}>$$$$</text>
          </g>
        )}
      </g>
      <Shadow x={760} y={FL + 6} />
      <Stickman pose={pose} />
      <Zip x={g.head[0] - 4} y={g.head[1] + 20} s={1.2} p={clamp((f - sil) / 8)} />
      {f >= sil && [0, 1, 2].map((i) => <Bill key={i} x={760 - 30 + i * 30} y={FL - 14 - i * 22 - Math.min(1, (f - sil) / 12) * 0} r={(i - 1) * 8} s={0.8} />)}
    </Camera>
  );
};

// ---------- 10. "Am I annoying?" ----------
export const LieAnnoying: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const am = wf(cfg, 'Am');
  const s = 1.1;
  const me = { x: 340, y: hip(s), s, ...idle(f), expr: f > am + 6 ? 'panic' : 'neutral', rArm: [-14, 24] } as any;
  const fr = { x: 760, y: hip(s), s, flip: true, ...idle(f + 5), expr: f > am ? 'sad' : 'neutral' } as any;
  return (
    <Camera keys={[{ f: 0, x: 550, y: 1040, z: 1.4 }, { f: d, x: 540, y: 1020, z: 1.65 }]} ease={Easing.quadInOut}>
      <Room wall="#e7e0ff" floor="#9a8fc4" win={false} />
      <Shadow x={340} y={FL + 6} /><Shadow x={760} y={FL + 6} />
      <Stickman pose={me} />
      <Stickman pose={fr} />
      {f >= am - 4 && <Bubble x={760} y={600} text="Am I annoying?" size={56} tail="down" s={pop(f, am - 4)} />}
    </Camera>
  );
};

// ---------- 11. $100 left ----------
export const LieLeft: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const left = wf(cfg, 'left');
  const s = 1.5;
  const me = { x: 540, y: hip(s), s, ...idle(f), expr: 'worried', lArm: [8, 20], rArm: [-8, 20] } as any;
  const Btn: React.FC<{ x: number; at: number; top: string; sub: string; c: string }> = ({ x, at, top, sub, c }) => (
    <g transform={`translate(${x} 560) scale(${pop(f, at)})`}>
      <rect x={-210} y={-110} width={420} height={220} rx={30} fill={c} stroke={INK} strokeWidth={8} />
      <text y={-20} textAnchor="middle" fontFamily={FONT} fontWeight={700} fontSize={48} fill={INK}>{top}</text>
      <text y={56} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={60} fill={INK}>{sub}</text>
    </g>
  );
  return (
    <Camera keys={[{ f: 0, x: 540, y: 1000, z: 1.0 }, { f: d, x: 540, y: 990, z: 1.1 }]}>
      <Room wall="#e7e0ff" floor="#9a8fc4" win={false} />
      <Shadow x={540} y={FL + 6} />
      <Stickman pose={me} />
      <Btn x={300} at={left + 4} top={'"No, you\'re great!"'} sub="-$100" c="#ff9aa8" />
      <Btn x={780} at={left + 12} top={'"Kinda."'} sub="FREE" c="#9ae6b4" />
    </Camera>
  );
};

// ---------- 12. CTA ----------
export const LieCta: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const say = wf(cfg, 'saying');
  const s = 1.5;
  const me = { x: 540, y: hip(s), s, ...shrug(), expr: 'worried' } as any;
  const t = pop(f, 4);
  return (
    <Camera keys={[{ f: 0, x: 540, y: 1000, z: 1.0 }, { f: d, x: 540, y: 990, z: 1.08 }]}>
      <Room wall="#ffd0e0" floor="#e88fb0" win={false} />
      <Shadow x={540} y={FL + 6} />
      <Stickman pose={me} />
      <g transform={`translate(540 560) scale(${t}) rotate(-3)`}>
        <text y={-70} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={96} fill="#fff" stroke={INK} strokeWidth={16} paintOrder="stroke" strokeLinejoin="round">WHAT ARE</text>
        <text y={50} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={118} fill="#ffe14d" stroke={INK} strokeWidth={16} paintOrder="stroke" strokeLinejoin="round">YOU SAYING?</text>
      </g>
      {f >= say && (
        <g transform={`translate(540 ${FL - 380}) scale(${pop(f, say)})`}>
          <rect x={-250} y={-44} width={500} height={88} rx={44} fill="#ff4d5e" stroke={INK} strokeWidth={7} />
          <text y={14} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={42} fill="#fff" letterSpacing={2}>COMMENT BELOW</text>
        </g>
      )}
    </Camera>
  );
};
