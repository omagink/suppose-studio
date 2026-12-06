// TOPIC: "What if every deleted message became public?"
import React from 'react';
import { useCurrentFrame, interpolate, Easing, pop, clamp } from '../engine';
import { INK, FONT, FONT_HEAD } from '../theme';
import type { ShotProps } from '../types';
import { Stickman, solve } from '../components/Stickman';
import { walk, idle } from '../components/poses';
import { Camera } from '../components/Camera';
import { Say } from '../components/Box';
import { CityBG, wf, Shadow } from './common';

const FL = 1250;
const hip = (s: number, g = FL) => g - 158 * s;

const Msg: React.FC<{ x: number; y: number; w?: number; text: string; s?: number; mine?: boolean; fs?: number; red?: boolean; lines?: string[] }> = ({ x, y, text, s = 1, mine, fs = 34, red, lines }) => (
  <Say x={x} y={y} lines={lines ?? [text]} size={Math.round(fs * 1.35)} s={s} tail="none" fill={red ? '#ffd9dc' : mine ? '#3b82f6' : '#fff'} color={mine && !red ? '#fff' : INK} stroke={red ? '#ff3b4e' : INK} />
);
const Notif: React.FC<{ x: number; y: number; f: number; at: number; text?: string; rot?: number }> = ({ x, y, f, at, text = 'DELETED MESSAGE', rot = 0 }) => f < at ? null : (
  <g transform={`translate(${x} ${y}) rotate(${rot}) scale(${pop(f, at) * 0.95})`}>
    <rect x={-290} y={-62} width={580} height={124} rx={28} fill="#fff" stroke={INK} strokeWidth={8} />
    <rect x={-268} y={-38} width={76} height={76} rx={18} fill="#ff3b4e" stroke={INK} strokeWidth={6} />
    <text x={-230} y={18} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={60} fill="#fff">!</text>
    <text x={-170} y={-8} fontFamily={FONT_HEAD} fontWeight={800} fontSize={42} fill={INK}>{text}</text>
    <text x={-170} y={36} fontFamily={FONT} fontWeight={700} fontSize={32} fill="#666">now public · tap to read</text>
  </g>
);
const Glasses: React.FC<{ pose: any }> = ({ pose }) => {
  const g = solve(pose); const s = pose.s ?? 1; const fx = pose.flip ? -1 : 1; const [x, y] = g.head;
  return <g transform={`translate(${x + fx * 8 * s} ${y - 4 * s}) scale(${s})`}><circle cx={-16} r={13} fill="none" stroke={INK} strokeWidth={4} /><circle cx={16} r={13} fill="none" stroke={INK} strokeWidth={4} /><path d="M -3 0 h 6" stroke={INK} strokeWidth={4} /></g>;
};
const Phone: React.FC<{ x: number; y: number; s?: number; children?: React.ReactNode }> = ({ x, y, s = 1, children }) => (
  <g transform={`translate(${x} ${y}) scale(${s})`}>
    <rect x={-170} y={-300} width={340} height={600} rx={38} fill="#1b1b2f" stroke={INK} strokeWidth={8} />
    <rect x={-150} y={-270} width={300} height={540} rx={20} fill="#eaf1ff" />
    {children}
  </g>
);
const Room: React.FC<{ c?: string; fl?: string }> = ({ c = '#fff4e0', fl = '#b9835a' }) => (
  <g><rect x={-400} y={-400} width={1880} height={1700} fill={c} /><rect x={-400} y={FL - 36} width={1880} height={900} fill={fl} /></g>
);

// 1 hook
export const DmHook: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const del = wf(cfg, 'deleted'), ev = wf(cfg, 'everyone'), no = wf(cfg, 'notification');
  const kid = { x: 540, y: hip(1.2), s: 1.2, ...idle(f), expr: f > ev ? 'shock' : 'worried' } as any;
  const spots = [[540, 470, 0], [330, 560, -8], [760, 640, 7], [330, 730, 5], [760, 810, -6]];
  return (
    <Camera keys={[{ f: 0, x: 540, y: 1000, z: 1.1 }, { f: d, x: 540, y: 1010, z: 1.3 }]} ease={Easing.quadInOut}>
      <Room c="#e6efff" fl="#9db4d8" />
      <Shadow x={540} y={FL + 6} />
      <Shadow x={200} y={FL + 6} /><Shadow x={880} y={FL + 6} />
      <Stickman pose={{ who: 'c5', x: 200, y: hip(1.0), s: 1.0, ...idle(f + 4), expr: f > ev ? 'shock' : 'neutral' } as any} /><Stickman pose={{ who: 'dad', x: 880, y: hip(1.1), s: 1.1, flip: true, ...idle(f + 9), expr: f > ev ? 'shock' : 'neutral' } as any} />
      <Stickman pose={kid} />
      
      {spots.map(([x, y, r], i) => <Notif key={i} x={x as number} y={y as number} f={f} at={ev + i * 4} rot={r as number} />)}
    </Camera>
  );
};

// 2 teacher + mom
export const DmTeacherMom: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const ty = wf(cfg, 'typo'), mom = wf(cfg, 'mom'), lv = wf(cfg, 'love');
  const seg = f < mom - 4 ? 0 : 1;
  const t = { who: seg === 0 ? 'teacher' : 'mom', x: 540, y: hip(1.25), s: 1.25, ...idle(f), expr: seg === 0 ? (f > ty ? 'smug' : 'neutral') : 'sad' } as any;
  return (
    <Camera keys={[{ f: 0, x: 540, y: 1000, z: 1.2 }, { f: d, x: 540, y: 1010, z: 1.4 }]} ease={Easing.quadInOut}>
      {seg === 0 ? <Room c="#e9efe2" fl="#c8a977" /> : <Room c="#ffe7ef" fl="#d9a2b0" />}
      <Shadow x={540} y={FL + 6} /><Shadow x={180} y={FL + 6} />
      <Stickman pose={{ x: 180, y: hip(0.95), s: 0.95, ...idle(f + 3), expr: 'worried' } as any} />
      <Stickman pose={t} />
      {seg === 0 && <><Msg x={540} y={600} text={'"i hav a stomache ake"'} red fs={30} s={pop(f, 4)} /><g transform="translate(540 690)"><path d="M -110 0 q 110 28 220 0" stroke="#ff3b4e" strokeWidth={8} fill="none" strokeLinecap="round" /></g>{f > ty && <g transform={`translate(540 800) scale(${pop(f, ty)})`}><text textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={90} fill="#ff3b4e" stroke={INK} strokeWidth={13} paintOrder="stroke">TYPO ✗</text></g>}</>}
      {seg === 1 && <><Msg x={540} y={600} text={'"I love you, but..."'} red fs={36} s={pop(f, mom - 4)} />{f > lv && <g transform={`translate(540 760) scale(${pop(f, lv)})`}><text textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={160} fill="#ff3b4e" stroke={INK} strokeWidth={16} paintOrder="stroke">BUT?!</text></g>}</>}
    </Camera>
  );
};

// 3 group chat / Greg
export const DmGroup: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const dg = wf(cfg, 'Does'), rd = wf(cfg, 'read'), ty = wf(cfg, 'typing');
  const greg = { who: 'greg', x: 850, y: hip(1.1), s: 1.1, flip: true, ...idle(f), expr: f > rd ? 'shock' : 'neutral' } as any;
  const pal = { who: 'friend_f', x: 700, y: hip(1.0), s: 1.0, flip: true, ...idle(f + 5), expr: f > dg ? 'laugh' : 'neutral' } as any;
  return (
    <Camera keys={[{ f: 0, x: 540, y: 1000, z: 1.1 }, { f: d, x: 560, y: 1000, z: 1.2 }]} ease={Easing.quadInOut}>
      <Room c="#eaf1ff" fl="#9db4d8" />
      <g transform="translate(390 740) scale(0.95)">
        <rect x={-250} y={-360} width={500} height={720} rx={40} fill="#1b1b2f" stroke={INK} strokeWidth={8} />
        <rect x={-228} y={-330} width={456} height={660} rx={20} fill="#eaf1ff" />
        <text y={-270} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={42} fill={INK}>GROUP CHAT</text>
        <Say x={60} y={-160} lines={['movie friday?']} size={42} fill="#3b82f6" color="#fff" tail="none" s={pop(f, 3)} />
        <Say x={0} y={-10} lines={['Does anyone actually', 'like Greg?']} size={42} fill="#ffd9dc" stroke="#ff3b4e" tail="none" s={pop(f, dg - 2)} />
        {f > ty && <g transform={`translate(-110 150) scale(${pop(f, ty)})`}><rect x={-80} y={-36} width={160} height={72} rx={36} fill="#fff" stroke={INK} strokeWidth={6} />{[-34, 0, 34].map((x, i) => <circle key={i} cx={x} cy={Math.sin(f * 0.5 + i) * 7} r={11} fill="#777" />)}</g>}
        {f > rd && <text x={190} y={250} textAnchor="end" fontFamily={FONT} fontWeight={700} fontSize={32} fill="#555">Read by Greg ✓✓</text>}
      </g>
      <Shadow x={850} y={FL + 6} /><Shadow x={700} y={FL + 6} />
      <Stickman pose={pal} /><Stickman pose={greg} />
      {f > rd && <g transform={`translate(850 ${FL - 480}) scale(${pop(f, rd)})`}><text textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={84} fill="#ff3b4e" stroke={INK} strokeWidth={12} paintOrder="stroke">Greg</text></g>}
    </Camera>
  );
};

// 4 fourteen heys
export const DmHeys: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const fo = wf(cfg, 'fourteen'), hey = wf(cfg, 'hey'), n2 = wf(cfg, 'Fourteen', 2);
  const count = Math.min(14, Math.max(0, Math.floor((f - Math.max(0, fo - 6)) / 3)));
  const crush = { who: 'crush', x: 800, y: hip(1.15), s: 1.15, flip: true, ...idle(f), expr: count > 6 ? 'shock' : 'happy' } as any;
  return (
    <Camera keys={[{ f: 0, x: 540, y: 1000, z: 1.15 }, { f: d, x: 560, y: 1000, z: 1.3 }]} ease={Easing.quadInOut}>
      <Room c="#ffe7ef" fl="#d9a2b0" />
      <Shadow x={800} y={FL + 6} />
      <Stickman pose={crush} />
      <Phone x={330} y={840} s={1.25}>
        {Array.from({ length: count }).map((_, i) => <g key={i} transform={`translate(0 ${-230 + (i % 7) * 76})`}><Msg x={(i >= 7 ? 64 : -64)} y={0} text="hey" fs={24} red s={0.85} /></g>)}
      </Phone>
      {count > 0 && <g transform={`translate(540 560) scale(${pop(f, fo)})`}><text textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={220} fill="#ff3b4e" stroke={INK} strokeWidth={20} paintOrder="stroke">{count}</text></g>}
      {f > n2 - 4 && <g transform={`translate(540 360) scale(${pop(f, n2 - 4)})`}><text textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={0} /></g>}
    </Camera>
  );
};

// 5 awkward waving
export const DmWave: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const aw = wf(cfg, 'awkwardly'), nb = wf(cfg, 'Nobody'), wv = wf(cfg, 'waving');
  const xs = [200, 370, 540, 710, 880];
  return (
    <Camera keys={[{ f: 0, x: 540, y: 960, z: 1.0 }, { f: d, x: 540, y: 1000, z: 1.2 }]} ease={Easing.quadInOut}>
      <CityBG f={f} tod={0} id="dm_w" />
      {xs.map((x, i) => {
        const waving = f > wv - 2;
        const arm = waving ? 140 + Math.sin(f * 0.8 + i) * 35 : -6;
        const pose = { who: ['c1', 'c2', 'dad', 'c5', 'c6'][i], x, y: hip(0.95, FL + 20), s: 0.95, flip: i > 2, ...idle(f + i * 5), rArm: [arm, 0], expr: waving ? 'worried' : 'neutral', headRot: !waving && f > aw ? (i % 2 ? 22 : -22) : 0 } as any;
        return <g key={i}><Shadow x={x} y={FL + 26} w={60} /><Stickman pose={pose} /></g>;
      })}
      {f > nb && f < wv - 2 && <g transform={`translate(540 560) scale(${pop(f, nb)})`}><g><rect x={-300} y={-70} width={600} height={140} rx={24} fill="#fff" stroke={INK} strokeWidth={8} /><text y={20} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={64} fill="#ff3b4e">NO TEXTING</text></g></g>}
      {f > wv - 2 && <g transform={`translate(540 560) scale(${pop(f, wv - 2)})`}><text textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={140} fill="#ffe14d" stroke={INK} strokeWidth={16} paintOrder="stroke">*wave*</text></g>}
    </Camera>
  );
};

// 6 weird: reading each other's deleted messages
export const DmReading: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const wd = wf(cfg, 'weird'), rd = wf(cfg, 'reading'), sa = wf(cfg, 'same');
  const a = { who: 'friend_f', x: 300, y: hip(1.1), s: 1.1, ...idle(f), expr: f > rd ? 'shock' : 'neutral', headRot: f > rd ? 10 : 0 } as any;
  const b = { who: 'c6', x: 780, y: hip(1.1), s: 1.1, flip: true, ...idle(f + 5), expr: f > rd ? 'shock' : 'neutral', headRot: f > rd ? -10 : 0 } as any;
  return (
    <Camera keys={[{ f: 0, x: 540, y: 1030, z: 1.15 }, { f: d, x: 540, y: 1000, z: 1.4 }]} ease={Easing.quadInOut}>
      <CityBG f={f} tod={1} id="dm_r" />
      <Shadow x={300} y={FL + 6} /><Shadow x={780} y={FL + 6} />
      <Stickman pose={a} /><Stickman pose={b} />
      {f > wd && f < rd && <g transform={`translate(540 640) scale(${pop(f, wd)})`}><text textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={120} fill="#ffe14d" stroke={INK} strokeWidth={14} paintOrder="stroke">hmm...</text></g>}
      {f > rd && <><Msg x={340} y={FL - 480} w={260} text="...?" red fs={36} s={pop(f, rd)} /><Msg x={740} y={FL - 480} w={260} text="...?" red fs={36} s={pop(f, rd + 6)} /></>}
      {f > sa && <g transform={`translate(540 ${FL - 640}) scale(${pop(f, sa)})`}><text textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={84} fill="#fff" stroke={INK} strokeWidth={13} paintOrder="stroke">THEY ALL SAY</text><text y={90} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={84} fill="#ffe14d" stroke={INK} strokeWidth={13} paintOrder="stroke">THE SAME THING</text></g>}
    </Camera>
  );
};

// 7 "hey are you free this weekend? never mind"
export const DmNeverMind: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const fr = wf(cfg, 'free'), nm = wf(cfg, 'never');
  const me = { who: 'date_m', x: 300, y: hip(1.15), s: 1.15, ...idle(f), expr: f > nm ? 'sad' : 'happy' } as any;
  const it = { who: 'crush', x: 780, y: hip(1.15), s: 1.15, flip: true, ...idle(f + 4), expr: f > nm ? 'sad' : 'happy' } as any;
  return (
    <Camera keys={[{ f: 0, x: 540, y: 1000, z: 1.15 }, { f: d, x: 540, y: 1000, z: 1.4 }]} ease={Easing.quadInOut}>
      <Room c="#eaf1ff" fl="#9db4d8" />
      <Shadow x={300} y={FL + 6} /><Shadow x={780} y={FL + 6} />
      <Stickman pose={me} /><Stickman pose={it} />
      <Msg x={540} y={600} lines={['Hey, are you free', 'this weekend?']} text="" red fs={34} s={pop(f, 3)} />
      {f > nm - 2 && <Msg x={540} y={780} text="...never mind." red fs={38} s={pop(f, nm - 2)} />}
      {f > nm + 10 && <g transform={`translate(540 930)`} opacity={clamp((f - nm - 10) / 12)}><text textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={110} fill="#ff3b4e" stroke={INK} strokeWidth={14} paintOrder="stroke">DELETED</text></g>}
    </Camera>
  );
};

// 8 everyone just wanted to hang
export const DmHang: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const hf = wf(cfg, 'Half'), hg = wf(cfg, 'hang'), ns = wf(cfg, 'nervous');
  const xs = [200, 370, 540, 710, 880];
  const together = f > ns;
  return (
    <Camera keys={[{ f: 0, x: 540, y: 980, z: 1.0 }, { f: d, x: 540, y: 1000, z: 1.25 }]} ease={Easing.quadInOut}>
      <CityBG f={f} tod={2} id="dm_h" />
      {xs.map((x, i) => {
        const tx = together ? 540 + (x - 540) * (1 - clamp((f - ns) / 40) * 0.55) : x;
        const pose = { who: ['c8', 'c2', undefined, 'c6', 'c5'][i], x: tx, y: hip(0.95, FL + 20), s: 0.95, flip: i > 2, ...(together && clamp((f - ns) / 40) < 1 ? walk((f - ns) * 6, 0.8) : idle(f + i * 4)), expr: together ? 'happy' : 'worried' } as any;
        return <g key={i}><Shadow x={tx} y={FL + 26} w={60} /><Stickman pose={pose} />
          {f > hf + i * 6 && !together && <Msg x={tx} y={FL - 480 - (i % 2) * 120} text="free?" fs={30} s={pop(f, hf + i * 6) * 0.9} red />}
        </g>;
      })}
      {together && [0, 1, 2, 3, 4].map((i) => <path key={i} d="M 0 40 C -90 -20 -50 -80 0 -34 C 50 -80 90 -20 0 40 Z" transform={`translate(${200 + i * 170} ${FL - 520 - ((f * 3 + i * 40) % 140)}) scale(0.5)`} fill="#ff4d6d" stroke={INK} strokeWidth={8} opacity={0.9} />)}
    </Camera>
  );
};
