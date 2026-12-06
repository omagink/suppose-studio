// CLAY set + UI: the apartment (fridge, counter, table, trash, sofa, TV, window), props, HUD, pills, buttons. Original art only.
import React from 'react';
import { Easing, pop, clamp } from '../engine';
import { FONT, FONT_HEAD } from '../theme';
import { G, lite, dk, mix, Blob, RBox, Shd, Limb } from './clay';

export const lerp = (a: number, b: number, t: number) => a + (b - a) * t;
export const ease = Easing.inOut;
export const way = (g: number, pts: number[][]): [number, number, number] => {
  if (g <= pts[0][0]) return [pts[0][1], pts[0][2], pts[0][3]];
  for (let i = 1; i < pts.length; i++) if (g <= pts[i][0]) { const a = pts[i - 1], b = pts[i], t = ease(clamp((g - a[0]) / Math.max(1, b[0] - a[0]))); return [lerp(a[1], b[1], t), lerp(a[2], b[2], t), lerp(a[3], b[3], t)]; }
  const l = pts[pts.length - 1]; return [l[1], l[2], l[3]];
};
export const FLOOR = 1196;
const INKD = '#2c1838';

/* ------------------------------------------------------------------ small props */
export const Sticky: React.FC<{ x: number; y: number; rot?: number; s?: number; op?: number; lines?: string[]; peel?: number }> = ({ x, y, rot = 0, s = 1, op = 1, lines = ["DEV'S", 'DO NOT', 'TOUCH'], peel = 0 }) => (
  <g transform={`translate(${x} ${y}) rotate(${rot}) scale(${s})`} opacity={op}>
    <rect x={-52} y={-50} width={104} height={104} rx={6} fill="#caa000" opacity={0.28} transform="translate(5 7)" />
    <rect x={-52} y={-52} width={104} height={104} rx={6} fill={G('#ffe259')} />
    <path d={`M -52 ${40 - peel * 20} Q 0 ${46 - peel * 20} 52 ${40 - peel * 20} L 52 52 Q 0 58 -52 52 Z`} fill="#f2c92a" opacity={0.9} />
    {lines.map((t, i) => <text key={i} x={0} y={-12 + i * 28 + (lines.length === 1 ? 14 : 0)} textAnchor="middle" fontFamily={FONT} fontWeight={700} fontSize={i === 0 ? 30 : 20} fill="#5a2a20">{t}</text>)}
  </g>
);
export const Pizza: React.FC<{ x: number; y: number; rot?: number; s?: number; bite?: boolean }> = ({ x, y, rot = 0, s = 1, bite = false }) => (
  <g transform={`translate(${x} ${y}) rotate(${rot}) scale(${s})`}>
    <path d="M -64 -34 Q 0 -78 64 -34 L 6 64 Q 0 72 -6 64 Z" fill={G('#f6c64a')} />
    <path d="M -64 -34 Q 0 -78 64 -34 Q 66 -22 58 -18 Q 0 -58 -58 -18 Q -66 -22 -64 -34 Z" fill={G('#e09a4a')} />
    {[[-22, -6, 11], [20, -10, 11], [2, 24, 10], [-6, -34, 7]].map((p, i) => <g key={i}><circle cx={p[0]} cy={p[1]} r={p[2]} fill={G('#d4402e')} /><circle cx={p[0] - 3} cy={p[1] - 3} r={p[2] * 0.3} fill="#fff" opacity={0.3} /></g>)}
    <path d="M -14 46 Q -10 58 -8 66 Q -4 56 0 60" stroke="#f9e08a" strokeWidth={5} fill="none" strokeLinecap="round" />
  </g>
);
export const Crumbs: React.FC<{ x: number; y: number; n?: number }> = ({ x, y, n = 9 }) => (
  <g>{Array.from({ length: n }, (_, i) => { const a = i * 2.4, r = 14 + i * 7; return <circle key={i} cx={x + Math.cos(a) * r * 1.5} cy={y + Math.sin(a) * r * 0.45} r={3 + (i % 3)} fill={i % 2 ? '#e0a050' : '#d4402e'} />; })}</g>
);
export const PizzaBox: React.FC<{ x: number; y: number; s?: number; slice?: boolean; note?: boolean; noteRot?: number; lid?: number }> = ({ x, y, s = 1, slice = true, note = true, noteRot = -3, lid = 1 }) => {
  const lh = 150 * lid; // lid height (open lid stands behind the box)
  return (
    <g transform={`translate(${x} ${y}) scale(${s})`}>
      <Shd x={0} y={66} w={210} />
      {/* open lid, standing behind */}
      <path d={`M -148 -40 L 148 -40 L 136 ${-40 - lh} L -136 ${-40 - lh} Z`} fill={G('#e6b06a')} />
      <path d={`M -136 ${-40 - lh} L 136 ${-40 - lh} L 138 ${-40 - lh + 14} L -138 ${-40 - lh + 14} Z`} fill={lite('#e6b06a', 0.35)} opacity={0.8} />
      {/* base: top surface */}
      <path d="M -148 -40 L 148 -40 L 172 54 L -172 54 Z" fill={G('#d99c52')} />
      <path d="M -126 -28 L 126 -28 L 146 44 L -146 44 Z" fill="#f4e8cf" />
      <path d="M -126 -28 L 126 -28 L 129 -14 L -129 -14 Z" fill="#000" opacity={0.07} />
      <ellipse cx={0} cy={10} rx={86} ry={20} fill="#e2c27e" opacity={0.45} />
      <path d="M -172 54 L 172 54 L 168 74 L -168 74 Z" fill={dk('#d99c52', 0.22)} />
      {slice && <Pizza x={0} y={8} s={0.9} rot={-8} />}
      {!slice && <Crumbs x={6} y={14} n={8} />}
      {note && <Sticky x={0} y={-40 - 78 * lid} rot={noteRot} s={0.92} />}
    </g>
  );
};

/* ------------------------------------------------------------------ the apartment */
const Wall: React.FC = () => (
  <g>
    <defs>
      <linearGradient id="rmWall" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#b3ddd1" /><stop offset="1" stopColor="#8cc6b8" /></linearGradient>
      <linearGradient id="rmFloor" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#e6b98a" /><stop offset="0.35" stopColor="#d8a373" /><stop offset="1" stopColor="#b97f52" /></linearGradient>
      <pattern id="rmDots" width="70" height="70" patternUnits="userSpaceOnUse"><circle cx="18" cy="18" r="6" fill="#ffffff" opacity="0.15" /><circle cx="53" cy="53" r="6" fill="#ffffff" opacity="0.15" /></pattern>
      <linearGradient id="rmNight" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#1b2358" /><stop offset="1" stopColor="#4d5fb0" /></linearGradient>
    </defs>
    <g filter="url(#clayBlur)">
      <rect x={-500} y={-500} width={2500} height={1720} fill="url(#rmWall)" />
      <rect x={-500} y={-500} width={2500} height={1720} fill="url(#rmDots)" />
      <rect x={-500} y={900} width={2500} height={300} fill="#7fbdaf" opacity={0.55} />
      <rect x={-500} y={890} width={2500} height={16} fill="#f3e6cc" />
    </g>
    <rect x={-500} y={1168} width={2500} height={34} fill={G('#f3e6cc')} />
    <rect x={-500} y={1196} width={2500} height={1300} fill="url(#rmFloor)" />
    {Array.from({ length: 22 }, (_, i) => { const y = 1208 + i * i * 2.1 + i * 14; return <line key={i} x1={-500} y1={y} x2={2000} y2={y} stroke="#a46f45" strokeWidth={2 + i * 0.18} opacity={0.35} />; })}
    {Array.from({ length: 34 }, (_, i) => { const x = -420 + i * 90 + (i % 2) * 40, r = i % 3; return <line key={i} x1={x} y1={1210 + r * 120} x2={x - 30 + r * 8} y2={1330 + r * 120} stroke="#a46f45" strokeWidth={2} opacity={0.22} />; })}
  </g>
);
const City: React.FC<{ f: number }> = ({ f }) => {
  const bl = [[0, 70, 150], [58, 56, 210], [108, 60, 120], [160, 76, 180], [228, 60, 140], [284, 70, 220]];
  return (
    <g>
      <rect x={0} y={0} width={340} height={360} fill="url(#rmNight)" />
      <circle cx={262} cy={64} r={30} fill="#fff6d0" /><circle cx={252} cy={58} r={26} fill="#1b2358" opacity={0.0} />
      {[[40, 40], [120, 90], [190, 30], [60, 130], [300, 140], [150, 140]].map((p, i) => <circle key={i} cx={p[0]} cy={p[1]} r={2 + (i % 2)} fill="#fff" opacity={0.5 + 0.4 * Math.sin(f * 0.06 + i)} />)}
      {bl.map((b, i) => (
        <g key={i}>
          <rect x={b[0]} y={360 - b[2]} width={b[1]} height={b[2]} fill={['#2c2f6e', '#383b84', '#262a62'][i % 3]} />
          {Array.from({ length: Math.floor(b[2] / 34) }, (_, r) => Array.from({ length: 2 }, (_, c) => <rect key={r * 2 + c} x={b[0] + 12 + c * 28} y={360 - b[2] + 14 + r * 34} width={14} height={18} rx={3} fill={(r * 5 + c * 3 + i) % 4 === 0 ? '#2a2f66' : '#ffd878'} opacity={0.95} />))}
        </g>
      ))}
    </g>
  );
};
const Window: React.FC<{ f: number }> = ({ f }) => (
  <g transform="translate(470 400)">
    <rect x={-22} y={-22} width={384} height={404} rx={22} fill={G('#f3e6cc')} />
    <g><clipPath id="rmWinClip"><rect x={0} y={0} width={340} height={360} rx={8} /></clipPath><g clipPath="url(#rmWinClip)"><City f={f} /></g></g>
    <rect x={165} y={0} width={10} height={360} fill={G('#f3e6cc')} /><rect x={0} y={174} width={340} height={10} fill={G('#f3e6cc')} />
    <rect x={-34} y={364} width={408} height={28} rx={12} fill={G('#e9d3ab')} />
    <path d="M 30 0 L 120 0 L 60 360 L -10 360 Z" fill="#fff" opacity={0.06} />
  </g>
);
export const Fridge: React.FC<{ open?: number; eyes?: number; look?: [number, number]; sweat?: number; f: number; shake?: number }> = ({ open = 0, eyes = 0, look = [0, 0], sweat = 0, f, shake = 0 }) => {
  const th = open * 1.5, cs = Math.cos(th), sn = Math.sin(th);
  const mint = '#c4ebdb';
  const doorR = 90 + 270 * cs, dh = 36 * sn;
  const sx = shake ? Math.sin(f * 1.7) * shake : 0;
  return (
    <g transform={`translate(${sx} 0)`}>
      <Shd x={225} y={1198} w={190} />
      {/* body / interior */}
      <RBox x={78} y={548} w={294} h={650} r={26} c="#9fd3c0" spec={false} />
      {open > 0.03 && (
        <g>
          <rect x={102} y={572} width={246} height={602} rx={14} fill="#fbf8ec" />
          <rect x={102} y={572} width={246} height={602} rx={14} fill="url(#glowG)" opacity={0.7} />
          {[760, 880, 1000].map((y) => <g key={y}><rect x={102} y={y} width={246} height={12} fill="#d6d0b8" /><rect x={102} y={y + 12} width={246} height={6} fill="#000" opacity={0.08} /></g>)}
          <rect x={102} y={572} width={246} height={14} fill="#fff" opacity={0.5} />
          {/* nearly empty: a ketchup, a lemon, a sad jar */}
          <g transform="translate(150 1000)"><rect x={-14} y={-52} width={28} height={52} rx={8} fill={G('#d4402e')} /><rect x={-6} y={-64} width={12} height={14} rx={4} fill="#f4f0e0" /></g>
          <g transform="translate(262 1000)"><ellipse cx={0} cy={-14} rx={24} ry={15} fill={G('#f4de4a')} /></g>
          <g transform="translate(206 880)"><rect x={-20} y={-34} width={40} height={34} rx={8} fill="#cfe6f2" opacity={0.85} /><rect x={-20} y={-40} width={40} height={10} rx={4} fill="#8a8aa0" /></g>
        </g>
      )}
      {/* door */}
      <g>
        <path d={`M 90 560 L ${doorR} ${560 - dh} L ${doorR} ${1190 + dh} L 90 1190 Z`} fill={G(mint)} />
        {open < 0.6 && (
          <g opacity={1 - open / 0.6}>
            <path d={`M 90 770 L ${doorR} ${770}`} stroke={dk(mint, 0.3)} strokeWidth={8} />
            <rect x={doorR - 40} y={612} width={14} height={110} rx={7} fill={G('#9a9aae')} /><rect x={doorR - 40} y={800} width={14} height={150} rx={7} fill={G('#9a9aae')} />
            {/* magnets + papers */}
            <g><rect x={150} y={852} width={96} height={118} rx={5} fill="#fffdf4" transform="rotate(-3 198 910)" /><path d="M 164 880 H 232 M 164 900 H 220 M 164 920 H 228 M 164 940 H 206" stroke="#b8b0a0" strokeWidth={5} strokeLinecap="round" transform="rotate(-3 198 910)" /><circle cx={198} cy={862} r={12} fill={G('#ff6b6b')} /></g>
            <circle cx={286} cy={870} r={13} fill={G('#5aa8ff')} /><circle cx={272} cy={920} r={11} fill={G('#ffb84a')} /><circle cx={300} cy={966} r={12} fill={G('#a46bff')} />
            {/* eyes: the fridge has seen things */}
            {eyes > 0.02 && (
              <g transform={`translate(0 ${(1 - eyes) * 20}) scale(1)`} opacity={clamp(eyes * 2)}>
                {[-1, 1].map((k) => (
                  <g key={k} transform={`translate(${doorR * 0.5 + 45 + k * 52} 676)`}>
                    <ellipse cx={0} cy={0} rx={30} ry={36} fill="#fffdf8" /><ellipse cx={0} cy={0} rx={30} ry={36} fill="none" stroke="#c9b8a8" strokeWidth={2} />
                    <circle cx={look[0] * 12} cy={look[1] * 12 + 2} r={13} fill="#2c1b14" /><circle cx={look[0] * 12 - 4} cy={look[1] * 12 - 4} r={4} fill="#fff" />
                  </g>
                ))}
                <path d={`M ${doorR * 0.5 + 45 - 84} 632 L ${doorR * 0.5 + 45 - 26} ${636 - sweat * 10}`} stroke="#3b3b4d" strokeWidth={8} strokeLinecap="round" />
                <path d={`M ${doorR * 0.5 + 45 + 84} 632 L ${doorR * 0.5 + 45 + 26} ${636 - sweat * 10}`} stroke="#3b3b4d" strokeWidth={8} strokeLinecap="round" />
                {sweat > 0 && <path d={`M ${doorR * 0.5 + 45 + 96} ${676 + Math.sin(f * 0.3) * 3} q 11 18 0 27 q -11 -9 0 -27 Z`} fill="#8fd7ff" />}
              </g>
            )}
          </g>
        )}
      </g>
    </g>
  );
};
export const DishPile: React.FC<{ x: number; y: number; n?: number; wob?: number; f: number; s?: number }> = ({ x, y, n = 6, wob = 0, f, s = 1 }) => (
  <g transform={`translate(${x} ${y}) scale(${s})`}>
    {Array.from({ length: n }, (_, i) => {
      const dx = Math.sin(f * 0.4 + i * 1.7) * wob * (i * 1.1) + ((i * 37) % 11) - 5, c = ['#f4f0e6', '#9fd6f5', '#ffd1a6', '#f4f0e6', '#c3e8b8', '#ffc6d4'][i % 6];
      return <g key={i} transform={`translate(${dx} ${-i * 15})`}><ellipse cx={0} cy={0} rx={70 - i * 1.5} ry={17} fill={G(c)} /><ellipse cx={0} cy={-3} rx={46} ry={10} fill={dk(c, 0.1)} opacity={0.5} /></g>;
    })}
    <g transform={`translate(${-72} ${-n * 15 + 4})`}><rect x={-22} y={-40} width={44} height={46} rx={9} fill={G('#ff9b6a')} /><path d="M 22 -28 q 20 4 0 26" stroke="#ff9b6a" strokeWidth={8} fill="none" /></g>
    {n > 3 && <g transform={`translate(70 ${-n * 15 + 10})`}><ellipse cx={0} cy={0} rx={34} ry={9} fill={G('#8a8a98')} /><rect x={20} y={-8} width={58} height={9} rx={4} fill={G('#5a5a68')} /></g>}
    <g>{[[-30, -n * 15 - 16], [26, -n * 15 - 26], [-4, -n * 15 - 38]].map((p, i) => <circle key={i} cx={p[0] + Math.sin(f * 0.1 + i) * 2} cy={p[1] - (f * 0.3 + i * 9) % 20} r={9 - i} fill="#fff" opacity={0.75} stroke="#cfe8ff" strokeWidth={2} />)}</g>
  </g>
);
export const Counter: React.FC<{ f: number; dishes?: number; wob?: number; dishS?: number }> = ({ f, dishes = 3, wob = 0, dishS = 0.8 }) => (
  <g>
    <Shd x={690} y={1196} w={330} />
    <RBox x={392} y={958} w={600} h={236} r={14} c="#e2a85f" spec={false} />
    {[0, 1, 2].map((i) => <g key={i}><rect x={412 + i * 192} y={984} width={172} height={190} rx={12} fill={dk('#e2a85f', 0.08)} /><rect x={412 + i * 192} y={984} width={172} height={190} rx={12} fill="none" stroke={lite('#e2a85f', 0.3)} strokeWidth={4} opacity={0.7} /><rect x={470 + i * 192} y={992} width={56} height={10} rx={5} fill={G('#c8c8d6')} /></g>)}
    <RBox x={380} y={926} w={624} h={44} r={14} c="#f7efe3" spec />
    <ellipse cx={650} cy={942} rx={92} ry={16} fill="#8d95a8" /><ellipse cx={650} cy={940} rx={80} ry={11} fill="#b5bccb" />
    <g><rect x={640} y={870} width={20} height={64} rx={10} fill={G('#b9bfce')} /><path d="M 650 876 Q 696 862 704 900" stroke="#b9bfce" strokeWidth={14} fill="none" strokeLinecap="round" /></g>
    {dishes > 0 && <DishPile x={850} y={928} n={dishes} wob={wob} f={f} s={dishS} />}
    {/* mug + toaster */}
    <g transform="translate(440 930)"><rect x={-20} y={-46} width={40} height={46} rx={10} fill={G('#ff7aa2')} /><path d="M 20 -34 q 18 4 0 22" stroke="#ff7aa2" strokeWidth={8} fill="none" /></g>
  </g>
);
export const Trash: React.FC<{ open?: number; f: number; steam?: number }> = ({ open = 0, f, steam = 0 }) => (
  <g transform="translate(1086 1190)">
    <Shd x={0} y={4} w={88} />
    <path d="M -54 -168 L 54 -168 L 44 0 L -44 0 Z" fill={G('#8ea4bf')} />
    {[-24, 0, 24].map((x) => <line key={x} x1={x * 1.1} y1={-150} x2={x * 0.9} y2={-14} stroke="#6a809a" strokeWidth={5} strokeLinecap="round" opacity={0.7} />)}
    {open > 0.05 && (
      <g>
        <ellipse cx={0} cy={-168} rx={54} ry={14} fill="#2a2438" />
        <g><path d="M -34 -176 Q -14 -204 12 -182 Q 6 -170 -18 -170 Z" fill={G('#e0a050')} /><path d="M 4 -176 Q 24 -198 40 -176 Q 30 -168 10 -168 Z" fill={G('#d99048')} /></g>
        {steam > 0 && [0, 1, 2].map((i) => <path key={i} d={`M ${-26 + i * 26} -190 q 12 -22 0 -40 q -12 -22 0 -42`} stroke="#fff" strokeWidth={7} fill="none" strokeLinecap="round" opacity={steam * (0.7 - ((f * 0.04 + i * 0.3) % 1) * 0.5)} transform={`translate(${Math.sin(f * 0.15 + i) * 4} ${-((f * 0.9 + i * 14) % 30)})`} />)}
      </g>
    )}
    <g transform={`rotate(${-open * 110} 50 -170)`}>
      <ellipse cx={0} cy={-172} rx={62} ry={16} fill={G('#a9bdd6')} /><rect x={-10} y={-192} width={20} height={14} rx={6} fill={G('#6a809a')} />
    </g>
  </g>
);
export const Table: React.FC = () => (
  <g>
    <Shd x={760} y={1412} w={200} />
    <ellipse cx={760} cy={1330} rx={228} ry={52} fill="#e86f6f" opacity={0.0} />
    <rect x={742} y={1270} width={36} height={140} rx={14} fill={G('#b27a44')} />
    <ellipse cx={760} cy={1410} rx={96} ry={18} fill={G('#a46f3c')} />
    <ellipse cx={760} cy={1264} rx={236} ry={50} fill={dk('#c98f55', 0.25)} />
    <ellipse cx={760} cy={1252} rx={236} ry={50} fill={G('#d9a064')} />
    <ellipse cx={730} cy={1240} rx={110} ry={16} fill="#fff" opacity={0.14} />
  </g>
);
export const Rug: React.FC = () => (
  <g><ellipse cx={760} cy={1390} rx={430} ry={118} fill={G('#d96a6a')} /><ellipse cx={760} cy={1390} rx={350} ry={90} fill={G('#f4e2c0')} /><ellipse cx={760} cy={1390} rx={250} ry={62} fill={G('#d96a6a')} opacity={0.9} /></g>
);
export const Sofa: React.FC = () => (
  <g>
    <Shd x={1310} y={1250} w={290} />
    <RBox x={1080} y={1030} w={460} h={190} r={44} c="#ef8a63" spec={false} />
    <RBox x={1066} y={1100} w={96} h={140} r={34} c="#e27a54" /><RBox x={1458} y={1100} w={96} h={140} r={34} c="#e27a54" />
    <RBox x={1150} y={1120} w={310} h={110} r={32} c="#f59a74" />
    <rect x={1304} y={1126} width={6} height={96} fill="#c85f3c" opacity={0.4} />
    <g transform="translate(1196 1112) rotate(-12)"><RBox x={-40} y={-40} w={80} h={80} r={26} c="#ffd25a" /><circle cx={0} cy={0} r={8} fill="#d9a812" /></g>
    <rect x={1096} y={1226} width={22} height={26} rx={8} fill={G('#8a5a3c')} /><rect x={1500} y={1226} width={22} height={26} rx={8} fill={G('#8a5a3c')} />
  </g>
);
export const Lamp: React.FC = () => (
  <g>
    <ellipse cx={1640} cy={780} rx={190} ry={170} fill="url(#glowG)" />
    <ellipse cx={1640} cy={1196} rx={50} ry={9} fill="#2a1a30" opacity={0.3} />
    <rect x={1634} y={800} width={12} height={392} rx={6} fill={G('#7a5a46')} /><ellipse cx={1640} cy={1192} rx={44} ry={12} fill={G('#7a5a46')} />
    <path d="M 1590 826 L 1690 826 L 1670 760 L 1610 760 Z" fill={G('#ffd98a')} />
  </g>
);
export const Calendar: React.FC<{ stamp?: number }> = ({ stamp = 0 }) => (
  <g transform="translate(940 600)">
    <rect x={0} y={0} width={150} height={190} rx={10} fill={G('#fffaf0')} />
    <rect x={0} y={0} width={150} height={40} rx={10} fill={G('#e85a5a')} />
    <text x={75} y={29} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={22} fill="#fff">THIS WEEK</text>
    {['M', 'T', 'W', 'T', 'F'].map((d, i) => <g key={i}><text x={18 + i * 28} y={72} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={17} fill="#8a7a6a">{d}</text><rect x={6 + i * 28} y={82} width={24} height={24} rx={5} fill="#efe6d4" /></g>)}
    {stamp > 0 && <g transform={`translate(${18 + 4 * 28} 94) scale(${stamp})`}><circle r={22} fill="none" stroke="#e03a3a" strokeWidth={6} /></g>}
    <text x={75} y={150} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={26} fill="#e03a3a" opacity={stamp}>RENT DAY</text>
  </g>
);
export const TV: React.FC<{ children?: React.ReactNode; on?: number; glow?: number }> = ({ children, on = 0, glow = 0 }) => (
  <g transform="translate(1120 540)">
    {glow > 0 && <rect x={-40} y={-40} width={480} height={320} rx={50} fill="#9fe8c0" opacity={0.15 * glow} />}
    <RBox x={0} y={0} w={400} h={236} r={22} c="#3a3a4e" spec={false} />
    <clipPath id="rmTvClip"><rect x={16} y={16} width={368} height={204} rx={10} /></clipPath>
    <rect x={16} y={16} width={368} height={204} rx={10} fill="#12121c" />
    <g clipPath="url(#rmTvClip)">{on > 0 && children}</g>
    <path d="M 24 24 L 140 24 L 80 130 L 24 130 Z" fill="#fff" opacity={0.05} />
  </g>
);

export const Apartment: React.FC<{ f: number; fridge?: React.ComponentProps<typeof Fridge>; trash?: number; steam?: number; dishes?: number; wob?: number; tv?: React.ReactNode; tvOn?: number; stamp?: number; box?: boolean; jar?: number; dishS?: number }> = ({ f, fridge, trash = 0, steam = 0, dishes = 3, wob = 0, tv, tvOn = 0, stamp = 0, box = true, jar = 0, dishS = 0.8 }) => (
  <g>
    <Wall />
    <Window f={f} />
    <Calendar stamp={stamp} />
    <TV on={tvOn} glow={tvOn}>{tv}</TV>
    <g filter="url(#clayT)"><Fridge f={f} {...(fridge ?? {})} /></g>
    <g filter="url(#clayT)"><Counter f={f} dishes={dishes} wob={wob} dishS={dishS} /></g>
    <g filter="url(#clayT)"><RentJar x={952} y={930} n={jar} s={0.95} /></g>
    <Lamp />
    <g filter="url(#clayT)"><Sofa /></g>
    <g filter="url(#clayT)"><Trash open={trash} f={f} steam={steam} /></g>
    <Rug />
    <g filter="url(#clayT)"><Table /></g>
    {box && <g filter="url(#clayT)"><PizzaBox x={790} y={1236} s={0.46} slice={false} note={false} lid={0.7} /></g>}
  </g>
);

/* ------------------------------------------------------------------ UI */
export const CPill: React.FC<{ f: number; at: number; until?: number; text: string; y?: number; col?: string; w?: number; size?: number; tc?: string; x?: number }> = ({ f, at, until = 99999, text, y = 450, col = '#ffd84d', w = 560, size = 50, tc = INKD, x = 540 }) => {
  if (f < at || f >= until) return null;
  const p = Math.min(pop(f, at), 1.07) * clamp((until - f) / 6 + 0.01 > 1 ? 1 : (until - f) / 6);
  return (
    <g transform={`translate(${x} ${y}) scale(${p})`}>
      <ellipse cx={0} cy={58} rx={w / 2 - 10} ry={12} fill="url(#shadowG)" />
      <rect x={-w / 2} y={-46} width={w} height={92} rx={46} fill={G(col)} />
      <rect x={-w / 2 + 26} y={-38} width={w - 52} height={12} rx={6} fill="#fff" opacity={0.34} />
      <text y={size * 0.36 + 4} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={size} fill={tc} letterSpacing={2}>{text}</text>
    </g>
  );
};
export const ClayHud: React.FC<{ f: number; room: number; rent: number; hotRoom?: number; hotRent?: number }> = ({ f, room, rent, hotRoom = -999, hotRent = -999 }) => {
  const bump = (h: number) => 1 + 0.12 * Math.exp(-Math.max(0, f - h) / 6) * (f >= h ? 1 : 0);
  const T = ({ x, label, val, sub, col, h }: { x: number; label: string; val: string; sub: string; col: string; h: number }) => (
    <g transform={`translate(${x} 266) scale(${bump(h)})`}>
      <ellipse cx={0} cy={74} rx={210} ry={14} fill="url(#shadowG)" />
      <rect x={-230} y={-70} width={460} height={144} rx={40} fill={G(col)} />
      <rect x={-200} y={-62} width={400} height={13} rx={6} fill="#fff" opacity={0.3} />
      <text x={-196} y={-30} fontFamily={FONT_HEAD} fontWeight={800} fontSize={28} fill={INKD} opacity={0.78} letterSpacing={2}>{label}</text>
      <text x={-196} y={50} fontFamily={FONT_HEAD} fontWeight={800} fontSize={76} fill={INKD}>{val}</text>
      <text x={206} y={60} textAnchor="end" fontFamily={FONT_HEAD} fontWeight={700} fontSize={24} fill={INKD} opacity={0.7}>{sub}</text>
    </g>
  );
  return <g><T x={272} label="ROOMMATES" val={String(room)} sub="1 follow = 1 roommate" col="#8fd9c8" h={hotRoom} /><T x={808} label="RENT FUND" val={`$${rent}`} sub="of $1,600" col="#ffcf6b" h={hotRent} /></g>;
};
export const CBtn: React.FC<{ f: number; at: number; label: string; sub: string; x: number; y?: number; col: string; heart?: boolean; hot?: number }> = ({ f, at, label, sub, x, y = 1690, col, heart, hot = -999 }) => {
  if (f < at) return null;
  const p = Math.min(pop(f, at), 1.06) * (1 + 0.07 * Math.sin((f - at) * 0.22) * (f > hot ? 1 : 0));
  return (
    <g transform={`translate(${x} ${y}) scale(${p})`}>
      <ellipse cx={0} cy={66} rx={190} ry={14} fill="url(#shadowG)" />
      <rect x={-210} y={-58} width={420} height={116} rx={58} fill={G(col)} />
      <rect x={-176} y={-50} width={352} height={13} rx={6} fill="#fff" opacity={0.34} />
      {heart ? <path d="M -150 -6 C -176 -34 -130 -48 -150 -24 C -170 -48 -124 -34 -150 -6 Z" fill="none" /> : null}
      <g transform="translate(-150 0)">{heart ? <path d="M 0 22 C -34 -4 -26 -34 0 -16 C 26 -34 34 -4 0 22 Z" fill="#fff" /> : <g fill="#fff"><circle cx={0} cy={-14} r={14} /><path d="M -24 24 Q 0 -4 24 24 Z" /></g>}</g>
      <text x={-96} y={4} fontFamily={FONT_HEAD} fontWeight={800} fontSize={46} fill="#fff" stroke={dk(col, 0.45)} strokeWidth={0} letterSpacing={2}>{label}</text>
      <text x={-96} y={38} fontFamily={FONT_HEAD} fontWeight={700} fontSize={25} fill="#fff" opacity={0.92}>{sub}</text>
    </g>
  );
};
export const Tag: React.FC<{ f: number; at: number; x: number; y: number; name: string; sub: string; col: string; s?: number }> = ({ f, at, x, y, name, sub, col, s = 1 }) => {
  if (f < at) return null;
  const p = Math.min(pop(f, at), 1.08) * s;
  return (
    <g transform={`translate(${x} ${y}) scale(${p})`}>
      <ellipse cx={0} cy={46} rx={110} ry={10} fill="url(#shadowG)" />
      <rect x={-118} y={-40} width={236} height={82} rx={30} fill={G(col)} />
      <rect x={-96} y={-34} width={192} height={10} rx={5} fill="#fff" opacity={0.34} />
      <text y={0} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={34} fill={INKD} letterSpacing={2}>{name}</text>
      <text y={30} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={700} fontSize={20} fill={INKD} opacity={0.75}>{sub}</text>
    </g>
  );
};
export const Coin: React.FC<{ x: number; y: number; s?: number; op?: number }> = ({ x, y, s = 1, op = 1 }) => (
  <g transform={`translate(${x} ${y}) scale(${s})`} opacity={op}><circle r={20} fill={G('#ffcf3a')} /><circle r={13} fill="none" stroke="#c99410" strokeWidth={3} /><text y={7} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={20} fill="#a8780c">$</text></g>
);
export const RentJar: React.FC<{ x: number; y: number; n: number; s?: number }> = ({ x, y, n, s = 1 }) => (
  <g transform={`translate(${x} ${y}) scale(${s})`}>
    <Shd x={0} y={4} w={46} />
    <path d="M -34 -92 L 34 -92 L 38 -8 Q 38 0 30 0 L -30 0 Q -38 0 -38 -8 Z" fill="#cfeaf6" opacity={0.7} />
    <path d="M -30 -92 L -34 -8" stroke="#fff" strokeWidth={5} opacity={0.6} strokeLinecap="round" />
    {Array.from({ length: Math.min(n, 6) }, (_, i) => <g key={i} transform={`translate(${((i * 17) % 40) - 20} ${-10 - i * 8})`}><ellipse rx={17} ry={7} fill={G('#ffcf3a')} /></g>)}
    <rect x={-40} y={-106} width={80} height={18} rx={8} fill={G('#e85a5a')} />
    <rect x={-26} y={-60} width={52} height={26} rx={5} fill="#fffdf4" /><text y={-40} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={17} fill="#e85a5a">RENT</text>
  </g>
);
