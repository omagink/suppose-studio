// Reusable cartoon objects. Every prop is drawn with its base/anchor at (0,0) inside translate(x y) scale(s).
import React from 'react';
import { rand, rad } from '../engine';
import { INK, C, FONT } from '../theme';
import { mixColor } from './Scenery';

const OL = { stroke: INK, strokeWidth: 6, strokeLinejoin: 'round' as const, strokeLinecap: 'round' as const };
type T = { x: number; y: number; s?: number; flip?: boolean; rot?: number; o?: number };
const G: React.FC<T & { children: React.ReactNode }> = ({ x, y, s = 1, flip, rot = 0, o = 1, children }) => (
  <g transform={`translate(${x} ${y}) rotate(${rot}) scale(${flip ? -s : s} ${s})`} opacity={o}>{children}</g>
);

// ---------- vehicles ----------
export const Car: React.FC<T & { color?: string; wheel?: number; tree?: number; vines?: number; rust?: number; honk?: boolean; flat?: boolean; lights?: boolean }> = ({ color = C.blue, wheel = 0, tree = 0, vines = 0, rust = 0, honk, flat, lights = false, ...t }) => {
  const body = mixColor(color, '#8a4b24', rust * 0.6);
  return (
    <G {...t}>
      <ellipse cx={0} cy={2} rx={190} ry={12} fill="#000" opacity={0.18} />
      {tree > 0 && <g transform={`scale(${tree})`}><rect x={-12} y={-420} width={24} height={290} fill={C.wood} stroke={INK} strokeWidth={5} /><circle cx={0} cy={-440} r={96} fill={C.leaf} stroke={INK} strokeWidth={5} /><circle cx={-70} cy={-400} r={64} fill={C.leafDark} stroke={INK} strokeWidth={5} /><circle cx={70} cy={-410} r={70} fill={C.leaf} stroke={INK} strokeWidth={5} /></g>}
      <path d="M -172 -42 L -172 -88 Q -172 -98 -160 -98 L -105 -98 L -72 -150 L 52 -150 L 106 -98 L 160 -98 Q 174 -98 174 -84 L 174 -42 Z" fill={body} stroke={INK} strokeWidth={6} strokeLinejoin="round" />
      <path d="M -88 -104 L -62 -142 L -6 -142 L -6 -104 Z M 8 -104 L 8 -142 L 46 -142 L 88 -104 Z" fill="#cfeeff" stroke={INK} strokeWidth={5} strokeLinejoin="round" />
      <rect x={-172} y={-58} width={346} height={16} rx={6} fill="#000" opacity={0.15} />
      <circle cx={158} cy={-76} r={10} fill={lights ? '#fff7a8' : '#ffe27a'} stroke={INK} strokeWidth={4} />
      <rect x={-174} y={-84} width={12} height={22} rx={4} fill="#ff4d5e" stroke={INK} strokeWidth={4} />
      <path d="M -10 -76 h 22" stroke={INK} strokeWidth={5} strokeLinecap="round" />
      {[-105, 105].map((wx) => (
        <g key={wx} transform={`translate(${wx} ${flat ? -28 : -36})`}>
          <circle r={flat ? 30 : 38} fill="#2b2b3c" stroke={INK} strokeWidth={5} />
          <g transform={`rotate(${wheel})`}><circle r={17} fill="#c5cae0" stroke={INK} strokeWidth={4} /><path d="M -17 0 H 17 M 0 -17 V 17" stroke={INK} strokeWidth={4} /></g>
        </g>
      ))}
      {vines > 0 && Array.from({ length: Math.round(vines * 16) }, (_, i) => <circle key={i} cx={-160 + rand(i + 9) * 320} cy={-40 - rand(i * 3) * 120 * vines} r={9 + rand(i * 7) * 12} fill={i % 2 ? C.leaf : C.leafDark} />)}
      {honk && <g stroke={INK} strokeWidth={6} strokeLinecap="round" fill="none"><path d="M 196 -112 l 30 -14 M 200 -90 h 36 M 196 -68 l 30 14" /></g>}
    </G>
  );
};

// ---------- gadgets ----------
export const Phone: React.FC<T & { w?: number; h?: number; screen?: React.ReactNode; glow?: boolean }> = ({ w = 150, h = 280, screen, glow, ...t }) => (
  <G {...t}>
    {glow && <rect x={-w / 2 - 14} y={-h / 2 - 14} width={w + 28} height={h + 28} rx={34} fill="#fff" opacity={0.35} />}
    <rect x={-w / 2} y={-h / 2} width={w} height={h} rx={26} fill="#2a2a3f" stroke={INK} strokeWidth={6} />
    <rect x={-w / 2 + 9} y={-h / 2 + 9} width={w - 18} height={h - 18} rx={18} fill="#0e1330" />
    <rect x={-w * 0.17} y={-h / 2 + 12} width={w * 0.34} height={9} rx={4.5} fill="#2a2a3f" />
    <g transform={`translate(${-w / 2 + 9} ${-h / 2 + 9})`}>{screen}</g>
  </G>
);

export const Clock: React.FC<T & { r?: number; hour?: number; min?: number; face?: string }> = ({ r = 90, hour = 0, min = 0, face = '#fff', ...t }) => (
  <G {...t}>
    <circle r={r} fill={face} stroke={INK} strokeWidth={7} />
    {Array.from({ length: 12 }, (_, i) => <line key={i} x1={0} y1={-r + 10} x2={0} y2={-r + (i % 3 ? 18 : 26)} stroke={INK} strokeWidth={i % 3 ? 3 : 5} transform={`rotate(${i * 30})`} strokeLinecap="round" />)}
    <line x1={0} y1={8} x2={0} y2={-r * 0.5} stroke={INK} strokeWidth={8} strokeLinecap="round" transform={`rotate(${hour})`} />
    <line x1={0} y1={10} x2={0} y2={-r * 0.75} stroke={INK} strokeWidth={5} strokeLinecap="round" transform={`rotate(${min})`} />
    <circle r={7} fill={C.red} stroke={INK} strokeWidth={3} />
  </G>
);

export const AlarmClock: React.FC<T & { frame?: number; ringing?: boolean; hour?: number; min?: number }> = ({ frame = 0, ringing, hour = 210, min = 0, ...t }) => {
  const sh = ringing ? Math.sin(frame * 1.9) * 4 : 0;
  return (
    <G {...t}>
      <g transform={`translate(${sh} ${ringing ? Math.cos(frame * 2.3) * 2 : 0}) rotate(${sh * 1.5})`}>
        <path d="M -40 -4 L -54 22 M 40 -4 L 54 22" {...OL} strokeWidth={8} />
        <g transform="translate(0 -92)">
          <circle cx={-50} cy={-4} r={22} fill="#ffd166" stroke={INK} strokeWidth={5} transform={`rotate(${ringing ? Math.sin(frame * 2.1) * 12 : 0} -50 -4)`} />
          <circle cx={50} cy={-4} r={22} fill="#ffd166" stroke={INK} strokeWidth={5} transform={`rotate(${ringing ? -Math.sin(frame * 2.1) * 12 : 0} 50 -4)`} />
          <path d="M -10 -26 h 20" {...OL} strokeWidth={8} />
        </g>
        <circle cy={-50} r={66} fill={C.red} stroke={INK} strokeWidth={7} />
        <circle cy={-50} r={48} fill="#fff" stroke={INK} strokeWidth={4} />
        {Array.from({ length: 12 }, (_, i) => <line key={i} x1={0} y1={-50 - 40} x2={0} y2={-50 - (i % 3 ? 35 : 31)} stroke={INK} strokeWidth={3} transform={`rotate(${i * 30} 0 -50)`} />)}
        <line x1={0} y1={-50} x2={0} y2={-50 - 26} stroke={INK} strokeWidth={6} strokeLinecap="round" transform={`rotate(${hour} 0 -50)`} />
        <line x1={0} y1={-50} x2={0} y2={-50 - 38} stroke={INK} strokeWidth={4} strokeLinecap="round" transform={`rotate(${min} 0 -50)`} />
      </g>
      {ringing && <g stroke={INK} strokeWidth={6} strokeLinecap="round" fill="none" opacity={0.8}>
        <path d="M -92 -120 q -14 -16 -2 -34 M -110 -110 q -22 -26 -4 -52" /><path d="M 92 -120 q 14 -16 2 -34 M 110 -110 q 22 -26 4 -52" />
      </g>}
    </G>
  );
};

// ---------- nature ----------
export const Tree: React.FC<T & { sway?: number; grow?: number; dark?: boolean }> = ({ sway = 0, grow = 1, dark, ...t }) => (
  <G {...t} s={(t.s ?? 1) * grow}>
    <rect x={-16} y={-190} width={32} height={190} rx={8} fill={C.wood} stroke={INK} strokeWidth={6} />
    <g transform={`rotate(${sway} 0 -190)`}>
      <circle cx={0} cy={-270} r={96} fill={dark ? C.leafDark : C.leaf} stroke={INK} strokeWidth={6} />
      <circle cx={-72} cy={-220} r={64} fill={dark ? '#277f45' : C.leafDark} stroke={INK} strokeWidth={6} />
      <circle cx={74} cy={-228} r={70} fill={dark ? C.leafDark : C.leaf} stroke={INK} strokeWidth={6} />
      <circle cx={-14} cy={-290} r={20} fill="#fff" opacity={0.18} />
    </g>
  </G>
);

export const Tuft: React.FC<T & { grow?: number; flower?: string }> = ({ grow = 1, flower, ...t }) => (
  <G {...t} s={(t.s ?? 1) * grow}>
    <path d="M -22 0 Q -26 -34 -14 -52 Q -8 -30 -4 0 Z M -4 0 Q 0 -60 8 -78 Q 14 -40 14 0 Z M 12 0 Q 22 -34 34 -46 Q 28 -20 26 0 Z" fill={C.leaf} stroke={INK} strokeWidth={4} strokeLinejoin="round" />
    {flower && <g transform="translate(8 -80)"><circle r={13} fill={flower} stroke={INK} strokeWidth={3.5} />{[0, 72, 144, 216, 288].map((a) => <circle key={a} cx={Math.cos(rad(a)) * 15} cy={Math.sin(rad(a)) * 15} r={9} fill={flower} stroke={INK} strokeWidth={3} />)}<circle r={7} fill="#ffd84d" /></g>}
  </G>
);

export const Bush: React.FC<T & { grow?: number }> = ({ grow = 1, ...t }) => (
  <G {...t} s={(t.s ?? 1) * grow}>
    <circle cx={-40} cy={-34} r={44} fill={C.leaf} stroke={INK} strokeWidth={5} /><circle cx={30} cy={-44} r={54} fill={C.leafDark} stroke={INK} strokeWidth={5} /><circle cx={92} cy={-28} r={38} fill={C.leaf} stroke={INK} strokeWidth={5} />
  </G>
);

export const Bird: React.FC<T & { flap?: number; head?: number; color?: string; fly?: boolean }> = ({ flap = 0, head = 0, color = '#8d9ab8', fly, ...t }) => (
  <G {...t}>
    {!fly && <path d="M -6 -26 v 26 M 10 -26 v 26 M -14 0 h 16 M 4 0 h 16" stroke="#ff9f43" strokeWidth={5} fill="none" strokeLinecap="round" />}
    <ellipse cx={0} cy={-52} rx={44} ry={32} fill={color} stroke={INK} strokeWidth={5} />
    <path d="M -44 -56 L -74 -44 L -46 -40 Z" fill="#6c7896" stroke={INK} strokeWidth={4} strokeLinejoin="round" />
    <path d={`M -10 -58 Q -30 ${-80 + Math.sin(flap) * 26} -44 ${-54 + Math.sin(flap) * 20} Q -20 -44 -10 -58 Z`} fill="#6c7896" stroke={INK} strokeWidth={4} />
    <g transform={`rotate(${head} 24 -70)`}>
      <circle cx={28} cy={-76} r={22} fill={color} stroke={INK} strokeWidth={5} />
      <path d="M 46 -80 L 66 -74 L 46 -68 Z" fill="#ffb84d" stroke={INK} strokeWidth={4} strokeLinejoin="round" />
      <circle cx={32} cy={-82} r={8} fill="#fff" stroke={INK} strokeWidth={3} /><circle cx={34} cy={-82} r={3.5} fill={INK} />
    </g>
  </G>
);

export const Cat: React.FC<T & { crown?: boolean; frame?: number; color?: string }> = ({ crown, frame = 0, color = '#ffb36b', ...t }) => (
  <G {...t}>
    <path d={`M 52 -26 Q 100 ${-30 + Math.sin(frame * 0.12) * 14} 84 -86`} stroke={INK} strokeWidth={22} fill="none" strokeLinecap="round" />
    <path d={`M 52 -26 Q 100 ${-30 + Math.sin(frame * 0.12) * 14} 84 -86`} stroke={color} strokeWidth={11} fill="none" strokeLinecap="round" />
    <ellipse cx={0} cy={-38} rx={58} ry={40} fill={color} stroke={INK} strokeWidth={6} />
    <path d="M -22 -2 v 6 M 20 -2 v 6" stroke={INK} strokeWidth={6} strokeLinecap="round" />
    <g transform="translate(-34 -84)">
      <path d="M -38 -14 L -34 -52 L -10 -34 M 10 -34 L 34 -52 L 38 -14" fill={color} stroke={INK} strokeWidth={5} strokeLinejoin="round" />
      <ellipse rx={44} ry={36} fill={color} stroke={INK} strokeWidth={6} />
      <ellipse cx={-14} cy={-4} rx={7} ry={Math.max(2, 9 - (Math.floor(frame / 3) % 40 === 0 ? 7 : 0))} fill={INK} /><ellipse cx={14} cy={-4} rx={7} ry={Math.max(2, 9 - (Math.floor(frame / 3) % 40 === 0 ? 7 : 0))} fill={INK} />
      <path d="M -6 8 L 6 8 L 0 15 Z" fill="#ff8fb8" stroke={INK} strokeWidth={3} /><path d="M 0 15 q -8 12 -16 4 M 0 15 q 8 12 16 4" stroke={INK} strokeWidth={3} fill="none" strokeLinecap="round" />
      <path d="M -44 6 h -24 M -44 14 l -22 8 M 44 6 h 24 M 44 14 l 22 8" stroke={INK} strokeWidth={3} strokeLinecap="round" />
      {crown && <g transform="translate(0 -40)"><path d="M -24 8 L -28 -22 L -12 -6 L 0 -28 L 12 -6 L 28 -22 L 24 8 Z" fill="#ffd84d" stroke={INK} strokeWidth={4} strokeLinejoin="round" /><circle cx={0} cy={-3} r={4.5} fill="#ff4d5e" /></g>}
    </g>
  </G>
);

export const Deer: React.FC<T & { walkPh?: number }> = ({ walkPh = 0, ...t }) => {
  const a = (k: number) => Math.sin(walkPh + k) * 22;
  return (
    <G {...t}>
      {[[-52, 0], [-34, Math.PI], [46, Math.PI], [64, 0]].map(([lx, k], i) => (
        <path key={i} d={`M ${lx} -92 L ${lx + a(k) * 0.6} -46 L ${lx + a(k)} 0`} stroke={INK} strokeWidth={13} fill="none" strokeLinecap="round" strokeLinejoin="round" opacity={i % 2 ? 1 : 0.82} />
      ))}
      <ellipse cx={4} cy={-118} rx={84} ry={44} fill="#c98b57" stroke={INK} strokeWidth={6} />
      <ellipse cx={4} cy={-100} rx={62} ry={22} fill="#f2d3a8" opacity={0.9} />
      <path d="M 70 -134 L 108 -190 L 134 -178 L 96 -124 Z" fill="#c98b57" stroke={INK} strokeWidth={6} strokeLinejoin="round" />
      <ellipse cx={130} cy={-190} rx={32} ry={26} fill="#c98b57" stroke={INK} strokeWidth={6} />
      <ellipse cx={156} cy={-182} rx={12} ry={9} fill={INK} /><circle cx={124} cy={-196} r={6} fill={INK} />
      <path d="M 112 -208 L 100 -234 L 120 -214 Z" fill="#c98b57" stroke={INK} strokeWidth={4} strokeLinejoin="round" />
      <path d="M 126 -214 L 124 -262 M 124 -240 L 100 -258 M 124 -240 L 150 -254 M 132 -214 L 150 -246" stroke="#6d4f35" strokeWidth={8} fill="none" strokeLinecap="round" />
      <circle cx={-6} cy={-132} r={7} fill="#fff" opacity={0.8} /><circle cx={30} cy={-142} r={6} fill="#fff" opacity={0.8} /><circle cx={-30} cy={-114} r={5} fill="#fff" opacity={0.8} />
      <path d="M -80 -128 q -14 -4 -12 12" stroke={INK} strokeWidth={6} fill="#fff" />
    </G>
  );
};

export const Rock: React.FC<T & { frame?: number; expr?: 'happy' | 'meh' }> = ({ frame = 0, expr = 'happy', ...t }) => {
  const bl = Math.floor(frame / 4) % 36 === 0;
  return (
    <G {...t}>
      <ellipse cx={0} cy={2} rx={90} ry={10} fill="#000" opacity={0.15} />
      <path d="M -90 0 Q -100 -60 -50 -96 Q 10 -120 62 -86 Q 104 -50 90 0 Z" fill="#9aa3b5" stroke={INK} strokeWidth={6} strokeLinejoin="round" />
      <path d="M -30 -92 Q 6 -108 40 -92" stroke="#c4cada" strokeWidth={8} fill="none" strokeLinecap="round" />
      <ellipse cx={-22} cy={-52} rx={10} ry={bl ? 2 : 13} fill="#fff" stroke={INK} strokeWidth={4} /><ellipse cx={24} cy={-52} rx={10} ry={bl ? 2 : 13} fill="#fff" stroke={INK} strokeWidth={4} />
      {!bl && <><circle cx={-20} cy={-50} r={4.5} fill={INK} /><circle cx={26} cy={-50} r={4.5} fill={INK} /></>}
      <path d="M -36 -72 L -12 -76 M 12 -76 L 38 -72" stroke={INK} strokeWidth={5} strokeLinecap="round" />
      {expr === 'happy' ? <path d="M -18 -22 Q 0 -6 18 -22" stroke={INK} strokeWidth={5} fill="none" strokeLinecap="round" /> : <path d="M -14 -20 H 14" stroke={INK} strokeWidth={5} strokeLinecap="round" />}
    </G>
  );
};

// ---------- street furniture ----------
export const StreetLamp: React.FC<T & { on?: boolean; h?: number }> = ({ on = true, h = 360, ...t }) => (
  <G {...t}>
    {on && <path d={`M -34 ${-h + 12} L -130 0 L 130 0 L 34 ${-h + 12} Z`} fill="#fff3a0" opacity={0.2} />}
    <rect x={-10} y={-h} width={20} height={h} rx={6} fill="#4a5070" stroke={INK} strokeWidth={5} />
    <rect x={-22} y={-8} width={44} height={14} rx={5} fill="#4a5070" stroke={INK} strokeWidth={5} />
    <path d={`M 0 ${-h} q 0 -26 36 -26`} stroke={INK} strokeWidth={14} fill="none" strokeLinecap="round" /><path d={`M 0 ${-h} q 0 -26 36 -26`} stroke="#4a5070" strokeWidth={6} fill="none" strokeLinecap="round" />
    <ellipse cx={42} cy={-h - 20} rx={28} ry={14} fill={on ? '#fff3a0' : '#7e84a3'} stroke={INK} strokeWidth={5} />
  </G>
);

export const TrafficLight: React.FC<T & { state?: 'red' | 'yellow' | 'green' | 'off'; nest?: number; h?: number }> = ({ state = 'red', nest = 0, h = 420, ...t }) => (
  <G {...t}>
    <rect x={-9} y={-h} width={18} height={h} fill="#4a5070" stroke={INK} strokeWidth={5} rx={5} />
    <rect x={-34} y={-h - 130} width={68} height={140} rx={16} fill="#2b2f45" stroke={INK} strokeWidth={6} />
    {(['red', 'yellow', 'green'] as const).map((c, i) => <circle key={c} cx={0} cy={-h - 98 + i * 42} r={15} fill={state === c ? { red: '#ff4d5e', yellow: '#ffd84d', green: '#4cd964' }[c] : '#474c68'} stroke={INK} strokeWidth={3} />)}
    {nest > 0 && <g transform={`translate(0 ${-h - 136}) scale(${nest})`}><path d="M -44 0 Q -44 -26 0 -26 Q 44 -26 44 0 Q 30 14 0 14 Q -30 14 -44 0 Z" fill="#a87c52" stroke={INK} strokeWidth={5} /><path d="M -34 -4 l 24 6 M -10 -12 l 30 8 M 12 -4 l 20 4" stroke="#6d4f35" strokeWidth={4} /><ellipse cx={-14} cy={-24} rx={11} ry={14} fill="#fff" stroke={INK} strokeWidth={3} /><ellipse cx={14} cy={-26} rx={11} ry={14} fill="#dff" stroke={INK} strokeWidth={3} /></g>}
  </G>
);

export const Hydrant: React.FC<T> = (t) => (
  <G {...t}><rect x={-22} y={-70} width={44} height={70} rx={10} fill="#ff5a5f" stroke={INK} strokeWidth={5} /><rect x={-28} y={-82} width={56} height={18} rx={9} fill="#ff5a5f" stroke={INK} strokeWidth={5} /><circle cy={-96} r={14} fill="#ff5a5f" stroke={INK} strokeWidth={5} /><rect x={-38} y={-52} width={16} height={22} rx={5} fill="#d94048" stroke={INK} strokeWidth={4} /><rect x={22} y={-52} width={16} height={22} rx={5} fill="#d94048" stroke={INK} strokeWidth={4} /></G>
);

// ---------- indoor ----------
export const Bed: React.FC<T & { part?: 'all' | 'bed' | 'blanket'; pillow?: boolean }> = ({ part = 'all', pillow = true, ...t }) => {
  const blanket = part !== 'bed', base = part !== 'blanket';
  return (
    <G {...t}>
      {base && (
        <g>
          <rect x={-330} y={-130} width={30} height={170} rx={8} fill="#8a5a3a" stroke={INK} strokeWidth={6} />
          <rect x={300} y={-90} width={26} height={130} rx={8} fill="#8a5a3a" stroke={INK} strokeWidth={6} />
          <rect x={-310} y={-60} width={622} height={52} rx={10} fill="#a8734a" stroke={INK} strokeWidth={6} />
          <rect x={-300} y={-96} width={600} height={46} rx={20} fill="#fff" stroke={INK} strokeWidth={6} />
          <rect x={-310} y={-8} width={26} height={48} fill="#8a5a3a" stroke={INK} strokeWidth={5} /><rect x={286} y={-8} width={26} height={48} fill="#8a5a3a" stroke={INK} strokeWidth={5} />
          {pillow && <ellipse cx={-218} cy={-118} rx={78} ry={30} fill="#cfe9ff" stroke={INK} strokeWidth={6} />}
        </g>
      )}
      {blanket && <path d="M -130 -92 Q -100 -142 40 -140 L 280 -136 Q 306 -130 306 -92 L 306 -50 L -130 -50 Z" fill="#7aa7ff" stroke={INK} strokeWidth={6} strokeLinejoin="round" />}
      {blanket && <path d="M -60 -132 v 74 M 40 -138 v 84 M 140 -138 v 84 M 230 -134 v 80" stroke="#5a86e8" strokeWidth={8} />}
    </G>
  );
};

export const Window: React.FC<T & { w?: number; h?: number; sky?: string; sun?: boolean }> = ({ w = 260, h = 340, sky = '#9fe0ff', sun = true, ...t }) => (
  <G {...t}>
    <rect x={-w / 2 - 12} y={-12} width={w + 24} height={h + 24} rx={12} fill="#f4ead6" stroke={INK} strokeWidth={6} />
    <rect x={-w / 2} y={0} width={w} height={h} fill={sky} stroke={INK} strokeWidth={5} />
    {sun && <circle cx={w * 0.18} cy={h * 0.28} r={34} fill="#ffd84d" />}
    <path d={`M ${-w / 2} ${h * 0.55} Q ${-w * 0.2} ${h * 0.4} 0 ${h * 0.58} T ${w / 2} ${h * 0.5} V ${h} H ${-w / 2} Z`} fill="#8fd18f" />
    <path d={`M 0 0 V ${h} M ${-w / 2} ${h / 2} H ${w / 2}`} stroke={INK} strokeWidth={6} />
  </G>
);

export const Fridge: React.FC<T & { open?: number; frame?: number; stink?: number }> = ({ open = 0, frame = 0, stink = 0, ...t }) => {
  const doorW = 200 * Math.cos(rad(open * 70));
  return (
    <G {...t}>
      <rect x={-100} y={-440} width={200} height={440} rx={14} fill="#e9eef7" stroke={INK} strokeWidth={7} />
      <rect x={-86} y={-426} width={172} height={412} rx={8} fill="#fffbe9" />
      {[-330, -230, -130].map((sy) => <path key={sy} d={`M -86 ${sy} H 86`} stroke="#c7d0e0" strokeWidth={8} />)}
      <g>
        <rect x={-60} y={-390} width={26} height={58} rx={5} fill="#fff" stroke={INK} strokeWidth={4} /><rect x={-60} y={-390} width={26} height={22} fill="#5aa9ff" />
        <ellipse cx={20} cy={-352} rx={36} ry={22} fill={stink ? '#9bbf5a' : C.leaf} stroke={INK} strokeWidth={4} />
        <path d="M -70 -240 q 40 -40 90 0 q -10 20 -40 20 t -50 -20 z" fill={stink ? '#8fa6a0' : '#ff9a8a'} stroke={INK} strokeWidth={4} /><path d="M 20 -246 l 20 -6 l 4 14 l -22 6 z" fill="#ffd54d" stroke={INK} strokeWidth={3.5} />
        <ellipse cx={-30} cy={-150} rx={26} ry={16} fill="#fff" stroke={INK} strokeWidth={4} /><ellipse cx={32} cy={-150} rx={26} ry={16} fill="#f6e3b8" stroke={INK} strokeWidth={4} />
        <rect x={-70} y={-70} width={60} height={50} rx={6} fill="#ffb84d" stroke={INK} strokeWidth={4} /><rect x={10} y={-80} width={60} height={60} rx={6} fill="#fff" stroke={INK} strokeWidth={4} />
      </g>
      <g transform={`translate(-100 0)`}>
        <rect x={0} y={-440} width={Math.max(18, doorW)} height={440} rx={14} fill="#f4f7fc" stroke={INK} strokeWidth={7} />
        {open < 0.5 && <rect x={Math.max(18, doorW) - 34} y={-300} width={12} height={120} rx={6} fill="#aab3c8" stroke={INK} strokeWidth={4} />}
      </g>
      {stink > 0 && (
        <g stroke="#7ac04a" strokeWidth={9} fill="none" strokeLinecap="round" opacity={0.85}>
          {[-50, 0, 50].map((sx, i) => <path key={i} d={`M ${sx} -440 q ${-16 + Math.sin(frame * 0.2 + i) * 10} -40 0 -80 t 0 -80`} />)}
        </g>
      )}
      {stink > 0 && Array.from({ length: 3 }, (_, i) => {
        const a = frame * 0.18 + i * 2.1;
        return <g key={i} transform={`translate(${Math.cos(a) * 80} ${-460 + Math.sin(a * 1.3) * 40})`}><ellipse rx={8} ry={5} fill={INK} /><ellipse cx={-5} cy={-6} rx={6} ry={3.5} fill="#fff" stroke={INK} strokeWidth={1.5} transform={`rotate(${Math.sin(frame * 3 + i) * 30})`} /></g>;
      })}
    </G>
  );
};

export const Faucet: React.FC<T & { frame?: number; flow?: number }> = ({ frame = 0, flow = 0, ...t }) => {
  const dropT = (frame % 54) / 54;
  return (
    <G {...t}>
      <rect x={-130} y={-60} width={260} height={60} rx={10} fill="#dfe6f2" stroke={INK} strokeWidth={6} />
      <path d="M -60 -60 V -210 Q -60 -260 -10 -260 H 90 V -224" fill="none" stroke={INK} strokeWidth={34} strokeLinecap="round" strokeLinejoin="round" />
      <path d="M -60 -60 V -210 Q -60 -260 -10 -260 H 90 V -224" fill="none" stroke="#c9d3e6" strokeWidth={20} strokeLinecap="round" strokeLinejoin="round" />
      <rect x={-96} y={-270} width={28} height={24} rx={6} fill="#ff5a5f" stroke={INK} strokeWidth={4} />
      {flow > 0 ? <rect x={82} y={-216} width={16} height={216 * flow} fill="#7fd0ff" opacity={0.85} /> : <ellipse cx={90} cy={-205 + dropT * dropT * 170} rx={9 - dropT * 2} ry={13 - dropT * 2} fill="#7fd0ff" stroke={INK} strokeWidth={3} opacity={dropT > 0.05 ? 1 : 0} />}
    </G>
  );
};

export const Sundae: React.FC<T & { left?: number }> = ({ left = 1, ...t }) => (
  <G {...t}>
    <path d="M -56 -34 L 56 -34 L 38 -4 L -38 -4 Z" fill="none" />
    <path d="M -64 -120 Q -64 -60 -22 -44 L -16 -8 H -34 V 4 H 34 V -8 H 16 L 22 -44 Q 64 -60 64 -120 Z" fill="#dff3ff" stroke={INK} strokeWidth={6} strokeLinejoin="round" opacity={0.95} />
    <path d="M -50 -108 Q -50 -64 -18 -52 H 18 Q 50 -64 50 -108 Z" fill="#8c5a3c" opacity={0.85} />
    {left > 0.66 && <circle cx={-34} cy={-132} r={42} fill="#ff9ec5" stroke={INK} strokeWidth={5} />}
    {left > 0.33 && <circle cx={34} cy={-132} r={42} fill="#fff3c9" stroke={INK} strokeWidth={5} />}
    {left > 0.1 && <circle cx={0} cy={-176} r={44} fill="#a0e8c8" stroke={INK} strokeWidth={5} />}
    {left > 0.1 && <path d="M -40 -150 q 40 -14 80 0 q -10 24 -40 22 q -34 2 -40 -22 z" fill="#fff" stroke={INK} strokeWidth={4} />}
    {left > 0.1 && <g><circle cx={0} cy={-214} r={13} fill="#ff4d5e" stroke={INK} strokeWidth={4} /><path d="M 0 -226 q 6 -22 22 -26" stroke={INK} strokeWidth={4} fill="none" /></g>}
  </G>
);

export const Table: React.FC<T & { w?: number }> = ({ w = 360, ...t }) => (
  <G {...t}><rect x={-w / 2} y={-30} width={w} height={26} rx={8} fill="#c98b57" stroke={INK} strokeWidth={6} /><rect x={-w / 2 + 28} y={-6} width={22} height={150} fill="#a8734a" stroke={INK} strokeWidth={5} /><rect x={w / 2 - 50} y={-6} width={22} height={150} fill="#a8734a" stroke={INK} strokeWidth={5} /></G>
);

// ---------- fx ----------
export const Confetti: React.FC<{ frame: number; n?: number; x?: number; y?: number; spread?: number; seed?: number; gravity?: number }> = ({ frame, n = 50, x = 540, y = 800, spread = 520, seed = 4, gravity = 0.55 }) => (
  <g>
    {Array.from({ length: n }, (_, i) => {
      const a = rand(seed + i) * Math.PI * 2, v = 6 + rand(seed + i * 3) * 16;
      const px = x + Math.cos(a) * v * frame * 0.7 + Math.sin(frame * 0.2 + i) * 6;
      const py = y + Math.sin(a) * v * frame * 0.7 * (a > Math.PI ? 1 : 0.55) + gravity * frame * frame * 0.5 * 0.3 - (a > Math.PI ? 30 : 0);
      const col = ['#ff4d5e', '#ffd84d', '#4cd964', '#5ac8fa', '#a78bfa', '#ff9ec5'][i % 6];
      return frame > 0 && Math.abs(px - 540) < spread ? <rect key={i} x={px} y={py} width={14} height={8} fill={col} transform={`rotate(${frame * 14 + i * 40} ${px} ${py})`} opacity={Math.max(0, 1 - frame / 90)} /> : null;
    })}
  </g>
);

export const Bubble: React.FC<{ x: number; y: number; text: string; s?: number; tail?: 'left' | 'right' | 'down'; size?: number; w?: number; fill?: string }> = ({ x, y, text, s = 1, tail = 'down', size = 64, w, fill = '#fff' }) => {
  const bw = w ?? text.length * size * 0.56 + 70, bh = size + 56;
  return (
    <g transform={`translate(${x} ${y}) scale(${s})`}>
      <path d={`M ${-bw / 2} ${-bh / 2} h ${bw} v ${bh} h ${tail === 'down' ? -bw / 2 + 30 : -bw} ${tail === 'down' ? `l -20 36 l -10 -36` : ''} h ${tail === 'down' ? -bw / 2 + 30 : 0} z`} fill={fill} stroke={INK} strokeWidth={6} strokeLinejoin="round" />
      <rect x={-bw / 2} y={-bh / 2} width={bw} height={bh} rx={32} fill={fill} stroke={INK} strokeWidth={6} />
      <text x={0} y={size * 0.34} textAnchor="middle" fontFamily={FONT} fontWeight={700} fontSize={size} fill={INK}>{text}</text>
      {tail === 'down' && <path d={`M ${-24} ${bh / 2 - 3} l -12 40 l 46 -40`} fill={fill} stroke={INK} strokeWidth={6} strokeLinejoin="round" />}
      {tail === 'down' && <path d={`M ${-21} ${bh / 2 - 3} h 44`} stroke={fill} strokeWidth={8} />}
    </g>
  );
};

export const Zzz: React.FC<{ x: number; y: number; frame: number }> = ({ x, y, frame }) => (
  <g fontFamily={FONT} fontWeight={700} fill="#fff" stroke={INK} strokeWidth={5} paintOrder="stroke">
    {[0, 1, 2].map((i) => {
      const t = ((frame * 0.02 + i / 3) % 1);
      return <text key={i} x={x + t * 70 + i * 6} y={y - t * 150} fontSize={44 + i * 14} opacity={Math.sin(t * Math.PI)}>Z</text>;
    })}
  </g>
);

export const Tumbleweed: React.FC<T & { spin?: number }> = ({ spin = 0, ...t }) => (
  <G {...t}><g transform={`translate(0 -34) rotate(${spin})`}><circle r={34} fill="none" stroke="#b08a52" strokeWidth={5} />{Array.from({ length: 7 }, (_, i) => <path key={i} d={`M ${Math.cos(i) * 30} ${Math.sin(i) * 30} Q 0 ${i * 4 - 12} ${-Math.cos(i * 1.7) * 30} ${-Math.sin(i * 1.7) * 30}`} stroke="#b08a52" strokeWidth={4} fill="none" />)}</g></G>
);

export const Planet: React.FC<{ x: number; y: number; r: number; rot?: number }> = ({ x, y, r, rot = 0 }) => (
  <g transform={`translate(${x} ${y})`}>
    <circle r={r + 26} fill="#7fd0ff" opacity={0.18} /><circle r={r + 12} fill="#7fd0ff" opacity={0.18} />
    <clipPath id="planetclip"><circle r={r} /></clipPath>
    <circle r={r} fill="#2f8be0" stroke={INK} strokeWidth={8} />
    <g clipPath="url(#planetclip)" transform={`translate(${rot} 0)`}>
      {[0, 1].map((k) => (
        <g key={k} transform={`translate(${k * r * 2.6 - r * 1.3} 0)`} fill="#58c36a">
          <path d={`M ${-r * 0.6} ${-r * 0.5} q ${r * 0.3} ${-r * 0.3} ${r * 0.6} ${-r * 0.1} q ${r * 0.3} ${r * 0.3} ${r * 0.1} ${r * 0.6} q ${-r * 0.4} ${r * 0.2} ${-r * 0.5} ${r * 0.05} q ${-r * 0.3} ${-r * 0.1} ${-r * 0.2} ${-r * 0.55} z`} />
          <path d={`M ${r * 0.5} ${r * 0.1} q ${r * 0.3} ${-r * 0.1} ${r * 0.4} ${r * 0.2} q ${-r * 0.1} ${r * 0.4} ${-r * 0.3} ${r * 0.5} q ${-r * 0.3} ${-r * 0.2} ${-r * 0.1} ${-r * 0.7} z`} />
          <path d={`M ${-r * 0.2} ${r * 0.45} q ${r * 0.3} ${-r * 0.1} ${r * 0.3} ${r * 0.2} q ${-r * 0.1} ${r * 0.2} ${-r * 0.3} ${r * 0.1} z`} />
        </g>
      ))}
      <ellipse cx={-r * 0.35} cy={-r * 0.45} rx={r * 0.3} ry={r * 0.13} fill="#fff" opacity={0.7} />
    </g>
    <circle r={r} fill="none" stroke={INK} strokeWidth={8} />
  </g>
);
