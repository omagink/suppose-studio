// GREG'S COUNTRY Day 3: ARMY or MAFIA. One house, 172 citizens, a crowd that is busy in the background the whole episode. Original art only.
import React from 'react';
import { useCurrentFrame, Easing, pop, clamp } from '../engine';
import { FONT, FONT_HEAD } from '../theme';
import type { ShotProps } from '../types';
import { wf } from './common';
import { mkKeys, gregMood, GS, rnd, inLand, TREES, LAKE } from './greg';
import type { Pt } from './greg';
import { Stage, Hud, T_CIT, T_TRE, Opt, Btn, Person, Heart, Chest, CH } from './greg2';
import { Vig, Pill, Card } from './greg4';

export const lerp = (a: number, b: number, t: number) => a + (b - a) * t;
export const ease = Easing.inOut;
export const REST_L: Pt = [-88, -132], REST_R: Pt = [88, -132];
export const DOOR = { x: 235, y: 1090 };

/* ------------------------------------------------------------------ figures (citizens with outfits, tools, walk cycle) */
export type Cz = { x: number; y: number; skin: number; hair: string; style: number; shirt: string; shirt2: string; pants: string; dress?: boolean; flip?: boolean };
const SK = ['#ffe2cc', '#f2b48c', '#c98458', '#8d5a3b', '#5e3b27'];
const HAIR = ['#2b190e', '#120a06', '#d9a441', '#3a2416', '#0d0806', '#c0392b', '#1a1a2e', '#5a3318', '#8a8a96', '#e8d9a0'];
const SHIRTS = [['#ff6f9c', '#d94a78'], ['#6ec6ff', '#3a92d6'], ['#b48cff', '#8a5fe0'], ['#ffb347', '#e8892a'], ['#5fd490', '#2f9e5f'], ['#ffd84d', '#d9a812'], ['#ff7e67', '#d8523d'], ['#7be3ff', '#3fb0d8'], ['#f5f5f5', '#cfd3e0'], ['#ff9fd0', '#d46aa6']];
const PANTS = ['#3b4a86', '#2c3868', '#8a5a33', '#5a6384', '#3a3a4a', '#4a6a4a'];
export const mkCz = (i: number, o: Partial<Cz> = {}): Cz => {
  const r = (k: number) => rnd(i * 13 + k), sh = SHIRTS[Math.floor(r(1) * SHIRTS.length)];
  return { x: 0, y: 0, skin: Math.floor(r(2) * 5), hair: HAIR[Math.floor(r(3) * HAIR.length)], style: Math.floor(r(4) * 5), shirt: sh[0], shirt2: sh[1], pants: PANTS[Math.floor(r(5) * PANTS.length)], dress: r(6) < 0.3, ...o };
};

type FigP = { c: Cz; x?: number; y?: number; f: number; s?: number; at?: number; op?: number; acc?: string[]; tool?: string; walk?: boolean; look?: number; mouth?: string; brow?: number; flip?: boolean; lod?: boolean; hand?: [number, number] };
export const Fig: React.FC<FigP> = ({ c, x = c.x, y = c.y, f, s = 1, at = -9999, op = 1, acc = [], tool, walk, look = 0, mouth = 'smile', brow = 0, flip = c.flip, lod, hand }) => {
  if (f < at || op <= 0) return null;
  const p = at < -999 ? 1 : Math.min(pop(f, at), 1.12);
  const sk = SK[c.skin];
  const ph = f * 0.5 + c.x * 0.37 + (c.hair.charCodeAt(1) % 7);
  const bob = walk ? Math.abs(Math.sin(ph)) * 8 : Math.sin(f * 0.14 + c.x) * 2;
  const sw = walk ? Math.sin(ph) : 0;
  const sw2 = Math.sin(f * 0.3 + c.x * 0.1);
  let hr: [number, number] = hand ?? [86, -128 - sw * 10], hl: [number, number] = [-86, -128 + sw * 10], toolRot = 0;
  if (tool === 'hammer') { hr = [84, -150 - 50 * sw2]; toolRot = 25 - 65 * sw2; }
  if (tool === 'dig') { const q = Math.sin(f * 0.18 + c.x); hr = [78, -112 + 22 * q]; toolRot = -18 + 18 * q; }
  if (tool === 'rod') { hr = [90, -150 + Math.sin(f * 0.05 + c.x) * 6]; toolRot = 18; }
  if (tool === 'wave') { hr = [100, -262 - 36 * Math.abs(Math.sin(f * 0.3 + c.x))]; }
  if (tool === 'crate') { hl = [-44, -146]; hr = [44, -146]; }
  const legL = (sg: number) => sg * 26 + (sg < 0 ? sw : -sw) * 18, lift = (sg: number) => Math.max(0, (sg < 0 ? sw : -sw)) * 7;
  const toolEl = (() => {
    switch (tool) {
      case 'hammer': return <g><rect x={-5} y={-76} width={10} height={80} rx={4} fill="#8a5a33" /><rect x={-22} y={-98} width={44} height={26} rx={6} fill="#8d95ad" stroke="#5a6384" strokeWidth={3} /></g>;
      case 'dig': return <g><rect x={-4} y={-80} width={8} height={196} rx={3} fill="#8a5a33" /><path d="M -22 112 L 22 112 L 16 168 L -16 168 Z" fill="#b0b7cc" stroke="#6b7390" strokeWidth={3} /></g>;
      case 'rod': return <g><line x1={0} y1={0} x2={54} y2={-176} stroke="#8a5a33" strokeWidth={7} strokeLinecap="round" /><line x1={54} y1={-176} x2={96} y2={-292} stroke="#fff" strokeWidth={2.5} opacity={0.9} /><circle cx={96} cy={-292} r={9} fill="#ff4d6d" stroke="#fff" strokeWidth={3} /></g>;
      case 'banner': return <g><rect x={-4} y={-352} width={8} height={366} rx={3} fill="#e8e0d0" /><path d="M 4 -350 L 120 -318 L 4 -286 Z" fill="#4f9a3e" stroke="#ffd84d" strokeWidth={4} /><circle cx={34} cy={-318} r={9} fill="#ffd84d" /></g>;
      case 'cash': return <g transform="translate(0 -4)"><rect x={-28} y={-44} width={56} height={30} rx={4} fill="#5fd490" stroke="#2f9e5f" strokeWidth={3} transform="rotate(-10)" /><rect x={-26} y={-36} width={56} height={30} rx={4} fill="#7be3a0" stroke="#2f9e5f" strokeWidth={3} /><text x={2} y={-14} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={26} fill="#1f7a46">$</text></g>;
      case 'pad': return <g><rect x={-34} y={-58} width={68} height={56} rx={6} fill="#cfe8ff" stroke="#5b8bd0" strokeWidth={4} /><path d="M -22 -40 H 22 M -22 -26 H 8 M -22 -14 H 18" stroke="#5b8bd0" strokeWidth={4} /></g>;
      case 'pad2': return <g><rect x={-32} y={-34} width={64} height={38} rx={16} fill="#3a3f5c" stroke="#1b1f33" strokeWidth={3} /><circle cx={-14} cy={-15} r={6} fill="#7be3ff" /><circle cx={14} cy={-20} r={4} fill="#ff4d6d" /><circle cx={22} cy={-12} r={4} fill="#ffd84d" /></g>;
      case 'crate': return null;
      default: return null;
    }
  })();
  const crate = tool === 'crate' ? <g transform="translate(0 -138)"><rect x={-66} y={-36} width={132} height={74} rx={8} fill="#c98a4a" stroke="#7a4b26" strokeWidth={4} /><path d="M -66 -12 H 66 M -66 14 H 66" stroke="#7a4b26" strokeWidth={4} opacity={0.6} /><rect x={-10} y={-36} width={20} height={74} fill="#ffd84d" opacity={0.7} /></g> : null;
  const eyeX = look * 6;
  const Acc = (id: string) => acc.includes(id);
  return (
    <g transform={`translate(${x} ${y}) scale(${GS * s * p * (flip ? -1 : 1)} ${GS * s * p})`} opacity={op}>
      <ellipse cx={4} cy={4} rx={74} ry={17} fill="#1f6e3e" opacity={0.5} />
      <g transform={`translate(0 ${-bob})`}>
        {c.dress ? <path d="M -48 -112 L 48 -112 L 76 -16 L -76 -16 Z" fill={c.shirt2} /> : [-1, 1].map((sg) => <line key={sg} x1={sg * 22} y1={-108} x2={legL(sg)} y2={-16 - lift(sg)} stroke={c.pants} strokeWidth={38} strokeLinecap="round" />)}
        {[-1, 1].map((sg) => <ellipse key={sg} cx={sg * 30 + (sg < 0 ? sw : -sw) * 18} cy={-6 - lift(sg)} rx={32} ry={14} fill="#3b3550" />)}
        <rect x={-60} y={-228} width={120} height={132} rx={42} fill={c.shirt} />
        {!lod && <path d="M -60 -210 Q -66 -150 -56 -100" fill="none" stroke="#fff" strokeWidth={9} opacity={0.35} strokeLinecap="round" />}
        {!lod && <path d="M 60 -200 Q 64 -150 56 -100 L 30 -100 Q 52 -150 40 -226 Z" fill="#000" opacity={0.1} />}
        {Acc('tie') && <g><path d="M -22 -228 L 0 -206 L 22 -228 L 14 -232 L -14 -232 Z" fill="#fff" /><path d="M 0 -210 L -11 -196 L -7 -120 L 0 -106 L 7 -120 L 11 -196 Z" fill="#c8202f" /></g>}
        {Acc('sash') && <g><path d="M -58 -222 L -26 -228 L 60 -108 L 26 -100 Z" fill="#2c5fff" stroke="#ffd84d" strokeWidth={4} /><text x={4} y={-150} textAnchor="middle" transform="rotate(48 4 -150)" fontFamily={FONT_HEAD} fontWeight={800} fontSize={34} fill="#fff">VP</text></g>}
        {Acc('badge') && <polygon points="-30,-206 -23,-188 -4,-188 -19,-176 -13,-158 -30,-168 -47,-158 -41,-176 -56,-188 -37,-188" fill="#ffd84d" stroke="#b97a0a" strokeWidth={3} />}
        {[-1, 1].map((sg) => { const h = sg < 0 ? hl : hr; return <g key={sg}><line x1={sg * 58} y1={-206} x2={h[0]} y2={h[1]} stroke={c.shirt} strokeWidth={34} strokeLinecap="round" /><circle cx={h[0]} cy={h[1] + 4} r={17} fill={sk} /></g>; })}
        {toolEl && <g transform={`translate(${hr[0]} ${hr[1]}) rotate(${toolRot})`}>{toolEl}</g>}
        {crate}
        <rect x={-20} y={-258} width={40} height={34} rx={14} fill={sk} />
        {c.style === 1 && <path d="M -62 -270 Q -80 -190 -58 -170 L -40 -250 Z M 62 -270 Q 80 -190 58 -170 L 40 -250 Z" fill={c.hair} />}
        {c.style === 2 && <circle cx={0} cy={-352} r={22} fill={c.hair} />}
        <circle cx={0} cy={-286} r={58} fill={sk} />
        {!lod && <ellipse cx={-20} cy={-308} rx={24} ry={16} fill="#fff" opacity={0.22} />}
        {Acc('ninja') && <g><path d="M -60 -290 Q -62 -352 0 -352 Q 62 -352 60 -290 L 60 -246 Q 0 -226 -60 -246 Z" fill="#14141c" /><rect x={-42} y={-312} width={84} height={34} rx={17} fill={sk} /><path d="M -62 -318 H 62 V -300 H -62 Z" fill="#d92b3a" /><path d="M 60 -314 L 100 -300 L 70 -290 Z" fill="#d92b3a" /></g>}
        <circle cx={-22 + eyeX} cy={-290} r={7.5} fill="#1a0f0a" /><circle cx={22 + eyeX} cy={-290} r={7.5} fill="#1a0f0a" />
        {!lod && <><circle cx={-19 + eyeX} cy={-293} r={2.6} fill="#fff" /><circle cx={25 + eyeX} cy={-293} r={2.6} fill="#fff" /></>}
        {brow < 0 && <><path d="M -40 -318 L -8 -304" stroke="#14141c" strokeWidth={8} strokeLinecap="round" /><path d="M 40 -318 L 8 -304" stroke="#14141c" strokeWidth={8} strokeLinecap="round" /></>}
        {brow > 0 && <><path d="M -38 -312 Q -22 -326 -6 -314" fill="none" stroke="#14141c" strokeWidth={6} strokeLinecap="round" /><path d="M 38 -312 Q 22 -326 6 -314" fill="none" stroke="#14141c" strokeWidth={6} strokeLinecap="round" /></>}
        {mouth === 'smile' && <path d="M -16 -262 Q 0 -246 16 -262" fill="none" stroke="#7a2a2a" strokeWidth={5} strokeLinecap="round" />}
        {mouth === 'o' && <ellipse cx={0} cy={-256} rx={9} ry={12} fill="#7a2a2a" />}
        {mouth === 'flat' && <path d="M -14 -256 H 14" stroke="#7a2a2a" strokeWidth={6} strokeLinecap="round" />}
        {mouth === 'frown' && <path d="M -18 -250 Q 0 -268 18 -250" fill="none" stroke="#7a2a2a" strokeWidth={6} strokeLinecap="round" />}
        {mouth === 'grin' && <path d="M -22 -266 Q 0 -236 22 -266 Z" fill="#fff" stroke="#7a2a2a" strokeWidth={4} strokeLinejoin="round" />}
        {!lod && <><circle cx={-40} cy={-268} r={9} fill="#ff7a8a" opacity={0.3} /><circle cx={40} cy={-268} r={9} fill="#ff7a8a" opacity={0.3} /></>}
        {c.style === 0 && <path d="M -58 -290 C -60 -352 -10 -352 4 -344 C 30 -354 60 -330 58 -290 C 44 -318 20 -326 0 -322 C -26 -324 -46 -314 -58 -290 Z" fill={c.hair} />}
        {c.style === 1 && <path d="M -58 -284 C -64 -350 -8 -352 6 -344 C 34 -352 64 -330 58 -284 C 40 -318 12 -326 -4 -322 C -30 -324 -46 -312 -58 -284 Z" fill={c.hair} />}
        {c.style === 2 && <path d="M -58 -290 C -60 -348 -10 -350 4 -342 C 30 -350 60 -330 58 -290 C 44 -316 20 -324 0 -320 C -26 -322 -46 -312 -58 -290 Z" fill={c.hair} />}
        {c.style === 4 && [-44, -22, 0, 22, 44].map((xx, i) => <circle key={i} cx={xx} cy={-326 + Math.abs(xx) * 0.25} r={22} fill={c.hair} />)}
        {Acc('shades') && <g><rect x={-48} y={-304} width={42} height={24} rx={9} fill="#0b0b12" /><rect x={6} y={-304} width={42} height={24} rx={9} fill="#0b0b12" /><rect x={-8} y={-298} width={16} height={6} fill="#0b0b12" /><rect x={-42} y={-300} width={14} height={5} rx={2} fill="#fff" opacity={0.35} /></g>}
        {Acc('goggles') && <g><rect x={-50} y={-306} width={44} height={28} rx={13} fill="#8fe3ff" stroke="#14182e" strokeWidth={5} opacity={0.9} /><rect x={6} y={-306} width={44} height={28} rx={13} fill="#8fe3ff" stroke="#14182e" strokeWidth={5} opacity={0.9} /><rect x={-8} y={-296} width={16} height={6} fill="#14182e" /></g>}
        {Acc('helmet') && <g><path d="M -64 -292 Q -68 -380 0 -382 Q 68 -380 64 -292 Q 40 -306 0 -306 Q -40 -306 -64 -292 Z" fill="#5f8a3c" stroke="#3e5e26" strokeWidth={5} /><polygon points="0,-368 6,-352 22,-352 9,-342 14,-326 0,-336 -14,-326 -9,-342 -22,-352 -6,-352" fill="#ffd84d" /></g>}
        {Acc('fedora') && <g><ellipse cx={0} cy={-326} rx={94} ry={17} fill="#15151d" /><path d="M -50 -330 Q -46 -394 0 -396 Q 46 -394 50 -330 Z" fill="#23232e" /><rect x={-50} y={-350} width={100} height={15} fill="#b3202f" /></g>}
        {Acc('chef') && <g><rect x={-48} y={-366} width={96} height={38} rx={8} fill="#fff" stroke="#d9dcec" strokeWidth={3} /><circle cx={-34} cy={-392} r={28} fill="#fff" stroke="#d9dcec" strokeWidth={3} /><circle cx={0} cy={-408} r={33} fill="#fff" stroke="#d9dcec" strokeWidth={3} /><circle cx={34} cy={-392} r={28} fill="#fff" stroke="#d9dcec" strokeWidth={3} /><rect x={-46} y={-368} width={92} height={36} rx={8} fill="#fff" /></g>}
        {Acc('hardhat') && <g><path d="M -62 -314 Q -62 -384 0 -386 Q 62 -384 62 -314 Z" fill="#ffcf1f" stroke="#b78e00" strokeWidth={4} /><rect x={-74} y={-320} width={148} height={15} rx={7} fill="#ffcf1f" stroke="#b78e00" strokeWidth={4} /><rect x={-9} y={-390} width={18} height={70} fill="#ffe066" /></g>}
        {Acc('cap') && <g><path d="M -58 -330 Q -58 -378 0 -380 Q 58 -378 58 -330 Z" fill="#1f3a7a" stroke="#0f1f4a" strokeWidth={4} /><path d="M -58 -330 Q 0 -318 74 -326 L 70 -312 Q 0 -304 -58 -316 Z" fill="#0f1f4a" /><circle cx={0} cy={-356} r={12} fill="#ffd84d" stroke="#b97a0a" strokeWidth={3} /></g>}
        {Acc('crown') && <g><polygon points="-46,-338 -46,-392 -23,-364 0,-404 23,-364 46,-392 46,-338" fill="#ffd84d" stroke="#b97a0a" strokeWidth={4} /><circle cx={0} cy={-366} r={7} fill="#ff4d6d" /></g>}
        {Acc('headset') && <g><path d="M -58 -300 Q -60 -378 0 -380 Q 60 -378 58 -300" fill="none" stroke="#2a2a3a" strokeWidth={11} strokeLinecap="round" /><rect x={-70} y={-316} width={20} height={44} rx={9} fill="#3a3f5c" stroke="#14182e" strokeWidth={3} /><rect x={50} y={-316} width={20} height={44} rx={9} fill="#3a3f5c" stroke="#14182e" strokeWidth={3} /><path d="M -60 -278 Q -52 -250 -26 -246" fill="none" stroke="#2a2a3a" strokeWidth={6} strokeLinecap="round" /><circle cx={-24} cy={-246} r={8} fill="#ff4d6d" /></g>}
      </g>
    </g>
  );
};

/* ------------------------------------------------------------------ the house (builds up with dust) */
export const House3: React.FC<{ f: number; x: number; y: number; b?: number; lit?: number }> = ({ f, x, y, b = 1, lit = 0 }) => {
  if (b <= 0) return null;
  const wallsP = ease(clamp(b / 0.55)), roofP = ease(clamp((b - 0.5) / 0.35)), detP = ease(clamp((b - 0.8) / 0.2));
  const settle = b >= 1 ? 1 : 1;
  const glow = lit * (0.7 + 0.3 * Math.sin(f * 0.35));
  return (
    <g transform={`translate(${x} ${y}) scale(${settle})`}>
      <defs>
        <linearGradient id="h3Wall" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#ffe0bd" /><stop offset="1" stopColor="#f2a56e" /></linearGradient>
        <linearGradient id="h3Roof" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#e8625c" /><stop offset="1" stopColor="#b8403c" /></linearGradient>
        <linearGradient id="h3Glass" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#bff3ff" /><stop offset="1" stopColor="#6cc4ee" /></linearGradient>
        <radialGradient id="h3Glow" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stopColor="#fff6a8" stopOpacity={0.95} /><stop offset="1" stopColor="#ffd84d" stopOpacity={0} /></radialGradient>
        <clipPath id="h3Clip"><rect x={-260} y={-190 + (1 - wallsP) * 190} width={520} height={200} /></clipPath>
      </defs>
      <ellipse cx={40} cy={8} rx={210} ry={30} fill="#1f6e3e" opacity={0.5} />
      {b < 0.35 && [0, 1, 2, 3, 4, 5].map((i) => { const u = clamp(b / 0.35); return <circle key={i} cx={-150 + i * 60} cy={-10 - u * 30 * (1 + (i % 2))} r={20 + u * 26} fill="#f4ecd8" opacity={0.7 * (1 - u)} />; })}
      <g clipPath="url(#h3Clip)">
        <polygon points="140,-180 214,-158 214,-6 140,0" fill="#dd8d58" />
        <rect x={-140} y={-180} width={280} height={180} fill="url(#h3Wall)" stroke="#b9693a" strokeWidth={4} />
        {[-150, -120, -90, -60, -30].map((yy) => <line key={yy} x1={-140} y1={yy} x2={140} y2={yy} stroke="#b9693a" strokeWidth={2.5} opacity={0.3} />)}
        <rect x={-140} y={-16} width={280} height={16} fill="#b8a58a" stroke="#8a7a62" strokeWidth={3} />
      </g>
      <g transform={`translate(0 ${-(1 - roofP) * 170})`} opacity={roofP}>
        <polygon points="170,-168 0,-322 74,-300 244,-146" fill="#a83a38" stroke="#7a2624" strokeWidth={4} />
        <polygon points="-170,-168 0,-322 170,-168" fill="url(#h3Roof)" stroke="#7a2624" strokeWidth={5} strokeLinejoin="round" />
        <path d="M -128 -196 L 0 -306 L 128 -196" fill="none" stroke="#fff" strokeWidth={5} opacity={0.18} strokeLinecap="round" />
        <rect x={90} y={-352} width={38} height={78} fill="#a8a0a0" stroke="#6d6666" strokeWidth={4} />
        <rect x={84} y={-360} width={50} height={14} fill="#c9c2c2" stroke="#6d6666" strokeWidth={4} />
        {[0, 1, 2].map((i) => { const t = ((f * 0.8 + i * 24) % 72) / 72; return <circle key={i} cx={110 + Math.sin(t * 6 + i) * 10 + t * 20} cy={-372 - t * 90} r={12 + t * 22} fill="#fff" opacity={0.7 * (1 - t) * detP} />; })}
      </g>
      <g opacity={detP}>
        <ellipse cx={0} cy={14} rx={150 * glow} ry={22 * glow} fill="url(#h3Glow)" opacity={glow} />
        <path d="M -45 0 L -45 -108 Q -45 -152 0 -152 Q 45 -152 45 -108 L 45 0 Z" fill="#8a5a33" stroke="#5a3318" strokeWidth={5} />
        <path d="M 0 -152 V 0 M -22 -140 V 0 M 22 -140 V 0" stroke="#5a3318" strokeWidth={3} opacity={0.5} />
        <circle cx={28} cy={-66} r={7} fill="#ffd84d" stroke="#b97a0a" strokeWidth={2} />
        {glow > 0 && <path d="M -45 0 L -45 -108 Q -45 -152 0 -152 Q 45 -152 45 -108 L 45 0 Z" fill="none" stroke="#ffe14d" strokeWidth={8} opacity={glow} />}
        <rect x={-62} y={-8} width={124} height={12} rx={4} fill="#c9b79a" stroke="#8a7a62" strokeWidth={3} />
        {[-100, 100].map((wx) => (
          <g key={wx}>
            <rect x={wx - 30} y={-132} width={60} height={60} rx={7} fill="url(#h3Glass)" stroke="#8a5a33" strokeWidth={6} />
            <path d={`M ${wx} -132 V -72 M ${wx - 30} -102 H ${wx + 30}`} stroke="#8a5a33" strokeWidth={4} />
            <rect x={wx - 36} y={-68} width={72} height={14} rx={4} fill="#8a5a33" /><circle cx={wx - 18} cy={-72} r={8} fill="#ff6f9c" /><circle cx={wx} cy={-74} r={8} fill="#ffd84d" /><circle cx={wx + 18} cy={-72} r={8} fill="#fff" />
          </g>
        ))}
      </g>
    </g>
  );
};

export const Mailbox: React.FC<{ f: number; x: number; y: number; open: number }> = ({ f, x, y, open }) => (
  <g transform={`translate(${x} ${y}) scale(0.9)`}>
    <ellipse cx={6} cy={4} rx={38} ry={10} fill="#1f6e3e" opacity={0.5} />
    <rect x={-6} y={-96} width={12} height={96} rx={4} fill="#8a5a33" />
    <rect x={-44} y={-150} width={88} height={64} rx={30} fill="#4f7fe0" stroke="#2a4a9a" strokeWidth={5} />
    <rect x={-44} y={-118} width={88} height={32} fill="#4f7fe0" />
    <path d={`M -44 -118 H 44 V -88 H -44 Z`} fill="#3f6cc8" />
    <ellipse cx={-42} cy={-118} rx={8 + open * 10} ry={32} fill={open > 0.3 ? '#1b2540' : '#3f6cc8'} stroke="#2a4a9a" strokeWidth={4} />
    <g transform={`translate(30 -134) rotate(${-60 * (1 - open) * 0 - 40})`}><rect x={-4} y={-38} width={8} height={40} rx={3} fill="#e8e0d0" /><rect x={-4} y={-38} width={30} height={18} rx={3} fill="#ff4d6d" /></g>
  </g>
);

/* ------------------------------------------------------------------ the crowd (everyone is doing something) */
export type Mem = { extra?: boolean; i: number; kind: string; hx: number; hy: number; A: number; sp: number; ph: number; c: Cz; acc: string[]; sx: number; sy: number; d: number };
const SLOTS: [number, number][] = [];
for (let k = 0; k < 6; k++) for (let j = 0; j < 8; j++) {
  const x = DOOR.x + (j - 3.5) * 50 + (k % 2 ? 25 : 0) + (rnd(k * 9 + j) - 0.5) * 10, y = 1160 + k * 23 + (rnd(k * 5 + j * 3) - 0.5) * 6;
  if (k < 4 && Math.abs(x - DOOR.x) < 27) continue;
  SLOTS.push([x, y]);
}
const N = SLOTS.length, NX = 20;
const KINDS = ['walk', 'talkA', 'talkB', 'haul', 'hammer', 'walk', 'wave', 'dig', 'idle', 'talkA', 'talkB', 'walk', 'haul', 'idle', 'hammer', 'walk'];
const mulberry = (a: number) => () => { a |= 0; a = (a + 0x6d2b79f5) | 0; let t = Math.imul(a ^ (a >>> 15), 1 | a); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
export const MEM: Mem[] = (() => {
  const R = mulberry(20261203);
  const out: Mem[] = [], perm = Array.from({ length: N }, (_, i) => i).sort((a, b) => rnd(a * 3 + 1) - rnd(b * 3 + 1));
  const fish = [[700, 962], [760, 966], [868, 964], [930, 960]];
  const hats = ['', '', '', '', '', '', 'cap'];
  const near = (x: number, y: number) => out.some((m) => Math.hypot(m.hx - x, (m.hy - y) * 1.5) < 44);
  const okHome = (x: number, y: number) => {
    if (!inLand(x, y, 0.8)) return false;
    if (x > 400 && x < 680 && y > 770 && y < 1140) return false;                           // Greg
    if (x > 55 && x < 460 && y > 760 && y < 1110) return false;                            // the house
    if (x > 90 && x < 1000 && y > 1100 && y < 1265) return false;                          // lineup row (jobs scene)
    if (Math.hypot((x - LAKE.x) / (LAKE.rx + 50), (y - LAKE.y) / (LAKE.ry + 60)) < 1) return false;
    if (x > 730 && x < 870 && y > 1020 && y < 1120) return false;                          // chest
    if (TREES.some((t) => Math.hypot(t.x - x, (t.y - y) * 1.5) < 62)) return false;
    return !near(x, y);
  };
  let i = 0, fi = 0, tries = 0;
  while (out.length < N + NX && tries < 6000) {
    tries++;
    const kind = i % 17 === 5 && fi < 4 ? 'fish' : KINDS[i % KINDS.length];
    let hx: number, hy: number;
    if (kind === 'fish') { [hx, hy] = fish[fi]; fi++; } else { hx = -30 + R() * 1160; hy = 785 + R() * 550; if (!okHome(hx, hy)) continue; }
    if (kind === 'talkB') { const a = out[out.length - 1]; if (!a || a.kind !== 'talkA') { i++; continue; } hx = a.hx + 58; hy = a.hy; if (!okHome(hx, hy)) { out.pop(); i--; continue; } }
    const c = mkCz(i * 5 + 2);
    const sl = SLOTS[perm[out.length]] ?? [hx, hy], extra = out.length >= N;
    out.push({ extra, i: out.length, kind, hx, hy, A: 40 + rnd(i * 9 + 1) * 90, sp: 0.7 + rnd(i * 4 + 2) * 0.8, ph: rnd(i * 6) * 6.28, c, acc: (kind === 'hammer' ? ['hardhat'] : [hats[Math.floor(rnd(i * 8 + 3) * hats.length)]]).filter(Boolean), sx: sl[0], sy: sl[1], d: rnd(i * 17 + 4) * 28 });
    i++;
  }
  return out;
})();
const sOf = (y: number) => 0.46 + clamp((y - 760) / 540) * 0.26;

type CS = { x: number; y: number; flip: boolean; walk: boolean; look: number; tool?: string; mouth: string; s: number; m: Mem };
const idleOf = (m: Mem, f: number) => {
  let x = m.hx, y = m.hy, walk = false, flip = !!m.c.flip, tool: string | undefined, look = Math.sin(f * 0.04 + m.ph) * 0.9;
  switch (m.kind) {
    case 'walk': case 'haul': { const a = f * 0.02 * m.sp + m.ph; x += m.A * Math.sin(a); flip = Math.cos(a) < 0; walk = true; look = 0; if (m.kind === 'haul') tool = 'crate'; break; }
    case 'talkA': flip = false; look = 1; break;
    case 'talkB': flip = true; look = 1; break;
    case 'fish': tool = 'rod'; look = 0; break;
    case 'hammer': tool = 'hammer'; look = 0.6; break;
    case 'dig': tool = 'dig'; look = 0; break;
    case 'wave': tool = 'wave'; break;
  }
  return { x, y, walk, flip, tool, look };
};
/** p: 0 = busy at home, 1 = standing at the door; push: crowd squeezes in; every: all members get this look/mouth */
const memState = (m: Mem, f: number, p0: number, push0 = 0, o: { mouth?: string } = {}): CS => {
  const p = m.extra ? 0 : p0, push = m.extra ? 0 : push0;
  const b = idleOf(m, f), e = ease(clamp(p));
  let x = lerp(b.x, m.sx, e), y = lerp(b.y, m.sy, e);
  let walk = b.walk, flip = b.flip, tool = b.tool, look = b.look;
  if (p > 0 && p < 1) { walk = true; flip = m.sx < b.x; tool = undefined; look = 0; }
  if (p >= 1) { walk = false; tool = undefined; look = Math.abs(DOOR.x - m.sx) < 25 ? 0 : Math.sign(DOOR.x - m.sx) * 0.95; flip = false; }
  if (push > 0) { x = lerp(x, DOOR.x + (m.sx - DOOR.x) * 0.84, push); y -= push * 16; walk = push < 1 && push > 0.02 ? Math.sin(f * 0.5) > -0.2 : walk; }
  return { x, y, flip, walk, look, tool, mouth: o.mouth ?? (m.kind === 'talkA' || m.kind === 'talkB' ? 'grin' : 'smile'), s: sOf(y), m };
};
export const CrowdLayer: React.FC<{ f: number; p: (m: Mem) => number; push?: number; mouth?: string; mark?: number; stare?: number }> = ({ f, p, push = 0, mouth, mark = 0 }) => {
  const st = MEM.map((m) => memState(m, f, p(m), push, { mouth })).sort((a, b) => a.y - b.y);
  return (
    <g>
      {st.map((q) => <Fig key={q.m.i} c={q.m.c} x={q.x} y={q.y} s={q.s} f={f} flip={q.flip} walk={q.walk} look={q.look} tool={q.tool} mouth={q.mouth} acc={q.m.acc} lod />)}
      {st.map((q) => {
        if (q.m.kind === 'talkA' && mark === 0 && p(q.m) === 0 && ((f + q.m.i * 9) % 90) < 50) return <g key={'b' + q.m.i} transform={`translate(${q.x + 30} ${q.y - 120 * q.s * 1.5})`}><ellipse rx={26} ry={16} fill="#fff" stroke="#14182e" strokeWidth={3} /><circle cx={-10} r={3} fill="#14182e" /><circle r={3} fill="#14182e" /><circle cx={10} r={3} fill="#14182e" /></g>;
        return null;
      })}
      {mark > 0 && st.map((q) => {
        const t = f - mark - q.m.d * 0.5;
        if (t < 0) return null;
        return <text key={'x' + q.m.i} x={q.x} y={q.y - 190 * q.s - Math.abs(Math.sin(t * 0.4)) * 8} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={44} fill="#ff4d6d" stroke="#fff" strokeWidth={6} paintOrder="stroke" transform={`scale(${Math.min(pop(f, mark + q.m.d * 0.5), 1.1)})`} style={{ transformOrigin: `${q.x}px ${q.y}px` }}>!</text>;
      })}
    </g>
  );
};

export type Way = number[];
export const way = (g: number, pts: Way[]): [number, number, number] => {
  if (g <= pts[0][0]) return [pts[0][1], pts[0][2], pts[0][3]];
  for (let i = 1; i < pts.length; i++) if (g <= pts[i][0]) { const a = pts[i - 1], b = pts[i], t = ease(clamp((g - a[0]) / Math.max(1, b[0] - a[0]))); return [lerp(a[1], b[1], t), lerp(a[2], b[2], t), lerp(a[3], b[3], t)]; }
  const l = pts[pts.length - 1]; return [l[1], l[2], l[3]];
};
export const hudT = (v: string, t: string) => [T_CIT(0, v), T_TRE(0, t)];
export const TREAS = '$58';

/* ------------------------------------------------------------------ beat 1: hook */
export const GrD3Hook: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const wCit = wf(cfg, 'hundred'), wHouse = wf(cfg, 'house'), wStare = wf(cfg, 'staring'), wDoor = wf(cfg, 'door');
  const keys = mkKeys(d, (g) => { const [x, y, z] = way(g, [[0, 345, 1050, 1.15], [wHouse, 335, 1045, 1.28], [wStare, 330, 1050, 1.38], [wDoor, 322, 1060, 1.72], [d, 322, 1058, 1.78]]); return { x, y, z, r: lerp(-1.5, 1.2, clamp(g / d)) }; },
    [{ at: wCit, amt: 0.05 }, { at: wHouse, amt: 0.06 }, { at: wDoor, amt: 0.1 }]);
  const n = Math.round(172 * ease(clamp((f - wCit) / 26)));
  const stare = f >= wStare, tense = clamp((f - wStare) / 30);
  const mood = gregMood(cfg, f, { brow: -0.5 * tense, look: stare ? [-6, 0] : [noise(f), 2], tilt: Math.sin(f * 0.07) * 1.2 });
  const lit = clamp((f - wHouse) / 10);
  const before = (
    <g>
      <House3 f={f} x={DOOR.x} y={DOOR.y} lit={lit} />
      <Chest x={CH.x} y={CH.y} open f={f} />
      <CrowdLayer f={f} p={() => 1} />
    </g>
  );
  return (
    <>
      <Stage f={f} keys={keys} mood={mood} before={before} />
      <Vig a={0.5 + 0.25 * tense} />
      <Hud f={f} tiles={hudT('172', TREAS)} hot={{ cit: wCit }} />
      {f >= wCit && <Pill f={f} at={wCit} text={`${n} CITIZENS`} y={440} w={640} size={56} col="#7be3ff" />}
      <Pill f={f} at={wHouse} text="1 HOUSE" y={560} w={460} size={56} col="#ff9f6b" />
      {f >= wDoor && f < wDoor + 3 && <rect width={1080} height={1920} fill="#fff" opacity={0.28} />}
    </>
  );
};
const noise = (f: number) => Math.sin(f * 0.05) * 2;

/* ------------------------------------------------------------------ beat 2: you voted house, Greg built it, the country turns */
export const GrD3Reveal: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const wDay = wf(cfg, 'Day'), wVoted = wf(cfg, 'voted'), wHouse = wf(cfg, 'house'), wBuilt = wf(cfg, 'built'), wTurn = wf(cfg, 'turned'), wEvery = wf(cfg, 'Every'), wNobody = wf(cfg, 'Nobody'), wJust = wf(cfg, 'just');
  const keys = mkKeys(d, (g) => { const [x, y, z] = way(g, [[0, 430, 1020, 1.2], [wBuilt, 390, 1010, 1.28], [wBuilt + 40, 305, 985, 1.5], [wTurn - 4, 305, 995, 1.48], [wTurn + 26, 560, 1000, 1.0], [wNobody - 10, 580, 1000, 1.04], [wNobody + 8, 540, 975, 2.3], [wJust - 6, 540, 975, 2.3], [wJust + 20, 330, 1070, 1.12], [d, 320, 1065, 1.18]]); return { x, y, z, r: lerp(1.5, -1.2, clamp(g / d)) }; },
    [{ at: wDay, amt: 0.07 }, { at: wBuilt, amt: 0.08 }, { at: wEvery, amt: 0.07 }, { at: wNobody, amt: 0.05 }, { at: wJust, amt: 0.08 }]);
  const b = f < wBuilt ? 0 : clamp((f - wBuilt) / 40);
  const worried = clamp((f - wNobody) / 8) * (f < wJust + 20 ? 1 : 0.6);
  const mood = gregMood(cfg, f, { brow: 0.4 * clamp((f - wBuilt) / 10) * (f < wTurn ? 1 : 0) - 0.8 * worried, tilt: Math.sin(f * 0.07) * 1.2 - worried * 3 });
  const hr: Pt = f >= wBuilt && f < wBuilt + 36 ? [lerp(88, 110, Math.abs(Math.sin(f * 0.5))), -190 + Math.sin(f * 0.6) * 24] : REST_R;
  const walkP = (m: Mem) => clamp((f - wJust - m.d) / 62);
  const before = (
    <g>
      <House3 f={f} x={DOOR.x} y={DOOR.y} b={b} lit={clamp((f - wJust) / 20)} />
      <Chest x={CH.x} y={CH.y} open f={f} />
      <CrowdLayer f={f} p={walkP} mark={wEvery} />
    </g>
  );
  return (
    <>
      <Stage f={f} keys={keys} mood={mood} hr={hr} before={before} />
      <Vig a={0.4 + 0.3 * clamp((f - wJust) / 30)} />
      <Hud f={f} tiles={hudT('172', TREAS)} />
      <Pill f={f} at={wDay} until={wVoted - 2} text="DAY 3" y={440} />
      <Pill f={f} at={wHouse} until={wBuilt + 24} text="HOUSE WON" y={560} w={520} col="#7dff9a" />
      <Pill f={f} at={wEvery} until={wNobody + 20} text="EVERYONE WANTS IN" y={440} w={780} col="#ff7a8a" size={50} />
      <Pill f={f} at={wJust} text="THEY MARCH" y={440} w={540} col="#ff4d6d" />
    </>
  );
};

/* ------------------------------------------------------------------ beat 3: everyone shows up with a job */
type Job = { key: string; c: Cz; x: number; y: number; acc: string[]; tool?: string; user: string; text: string; role: string; word: string; nth?: number; col: string };
const JOBS: Job[] = [
  { key: 'jack', c: mkCz(101, { skin: 3, hair: '#120a06', style: 3, shirt: '#5b8a3a', shirt2: '#3f6a26', pants: '#3f5a2a', dress: false }), x: 185, y: 1150, acc: ['helmet', 'badge'], tool: 'banner', user: 'KeilynJohnson-n6t', text: "I'm chief of military", role: 'CHIEF OF THE MILITARY', word: 'Jackson', col: '#9be07a' },
  { key: 'vp', c: mkCz(102, { skin: 1, hair: '#2b190e', style: 0, shirt: '#2a2f55', shirt2: '#1b1f3a', pants: '#1b1f3a', dress: false }), x: 690, y: 1235, acc: ['tie', 'sash'], user: 'paullaroose-oc9wd', text: 'make me the vice president', role: 'VICE PRESIDENT', word: 'Paullaroose', col: '#7ea8ff' },
  { key: 'chef', c: mkCz(103, { skin: 2, hair: '#1a1a2e', style: 3, shirt: '#14141c', shirt2: '#0b0b12', pants: '#14141c', dress: false }), x: 300, y: 1215, acc: ['ninja', 'chef'], user: 'Council_ninja', text: 'can I be the chef?', role: 'THE CHEF', word: 'ninja', col: '#ffffff' },
  { key: 'eng', c: mkCz(104, { skin: 0, hair: '#d9a441', style: 1, shirt: '#ff9f3a', shirt2: '#d9781a', pants: '#3b4a86', dress: false }), x: 925, y: 1225, acc: ['hardhat', 'goggles'], tool: 'pad', user: 'cyrojenesismparis', text: 'I will be your engineer', role: 'ENGINEER', word: 'engineer', col: '#ffcf1f' },
  { key: 'cop', c: mkCz(105, { skin: 4, hair: '#0d0806', style: 3, shirt: '#2f56b8', shirt2: '#1f3a7a', pants: '#1f2f5a', dress: false }), x: 430, y: 1240, acc: ['cap', 'badge'], user: 'NurhaniMangonta', text: 'Can I be head chief of police?', role: 'CHIEF OF POLICE', word: 'chief', nth: 1, col: '#7ea8ff' },
  { key: 'pro', c: mkCz(106, { skin: 1, hair: '#5a3318', style: 4, shirt: '#8a5fe0', shirt2: '#5e3aa8', pants: '#2c3868', dress: false }), x: 800, y: 1175, acc: ['headset'], tool: 'pad2', user: 'bad_gaming101', text: "I'm the pro Fortnite player", role: 'PRO PLAYER', word: 'pro', col: '#c58bff' },
  { key: 'ceath', c: mkCz(107, { skin: 2, hair: '#3a2416', style: 0, shirt: '#ffd84d', shirt2: '#d9a812', pants: '#5a6384', dress: false }), x: 865, y: 1100, acc: ['shades'], tool: 'cash', user: 'Ceath-m5s', text: 'giving 300 dollars to gregland', role: 'PROMISED $300', word: 'Ceath', col: '#7dff9a' },
];
export const GrD3Jobs: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const wJob = wf(cfg, 'job'), wMail = wf(cfg, 'mailbox'), wCheck = wf(cfg, 'checking'), wStill = wf(cfg, 'still');
  const ws = JOBS.map((j) => wf(cfg, j.word, j.nth ?? 0) - 3);
  const keys = mkKeys(d, (g) => { const [x, y, z] = way(g, [[0, 540, 1010, 1.2], [wCheck - 8, 545, 1010, 1.22], [wCheck + 24, 600, 1050, 1.34], [d, 602, 1052, 1.38]]); return { x, y, z, r: lerp(-1, 1, clamp(g / d)) }; }, [...ws.map((w) => ({ at: w, amt: 0.05 })), { at: wMail, amt: 0.08 }]);
  const look = f >= wCheck ? [7, 1] as [number, number] : [Math.sin(f * 0.03) * 3, 2] as [number, number];
  const mood = gregMood(cfg, f, { brow: 0.7 * clamp((f - wJob) / 8) * (f < wStill ? 1 : 0) - 0.4 * clamp((f - wStill) / 8), look, tilt: Math.sin(f * 0.07) * 1.2 });
  const open = clamp((f - wMail) / 10);
  const before = (
    <g>
      <House3 f={f} x={DOOR.x} y={DOOR.y} />
      <Chest x={CH.x} y={CH.y} open f={f} />
      <CrowdLayer f={f} p={() => 0} />
      <Mailbox f={f} x={705} y={1068} open={open} />
    </g>
  );
  const act = ws.reduce((a, w, i) => (f >= w ? i : a), -1);
  const after = (
    <g>
      {[...JOBS.map((j, i) => ({ j, i }))].sort((a, b) => a.j.y - b.j.y).map(({ j, i }) => (
        <g key={j.key}>
          {act === i && <ellipse cx={j.x} cy={j.y + 4} rx={86} ry={22} fill="none" stroke={j.col} strokeWidth={6} opacity={0.9} />}
          <Fig c={j.c} x={j.x} y={j.y} f={f} at={ws[i]} acc={j.acc} tool={j.tool} mouth={j.key === 'chef' ? 'flat' : 'grin'} look={j.x < 540 ? 0.3 : -0.3} />
        </g>
      ))}
      {f >= ws[6] + 8 && f < wMail && [0, 1, 2].map((i) => { const t = (f - ws[6] - 8 - i * 6); if (t < 0) return null; return <g key={i} transform={`translate(${JOBS[6].x - 10 + i * 12} ${JOBS[6].y - 220 - t * 2.4})`} opacity={clamp(1 - t / 36)}><circle r={22} fill="url(#gCoin)" stroke="#b97a0a" strokeWidth={4} /><text y={9} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={26} fill="#8a5a00">$</text></g>; })}
      {f >= wMail + 6 && f < wMail + 60 && <text x={705} y={1068 - 190 - (f - wMail) * 0.8} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={54} fill="#ff4d6d" stroke="#fff" strokeWidth={7} paintOrder="stroke">$0</text>}
    </g>
  );
  return (
    <>
      <Stage f={f} keys={keys} mood={mood} before={before} after={after} />
      <Vig a={0.3} />
      <Hud f={f} tiles={hudT('172', TREAS)} />
      {JOBS.map((j, i) => {
        const until = i < JOBS.length - 1 ? ws[i + 1] : wMail - 6;
        return (
          <React.Fragment key={j.key}>
            <Card f={f} at={ws[i]} until={until} user={j.user} text={j.text} />
            <Pill f={f} at={ws[i] + 3} until={until} text={j.role} y={575} w={720} size={42} col={j.col} />
          </React.Fragment>
        );
      })}
      <Pill f={f} at={wMail} text="RECEIVED:  $0" y={462} w={640} size={52} col="#ff4d6d" />
    </>
  );
};

/* ------------------------------------------------------------------ beat 4: the problem */
export const GrD3Problem: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const wTre = wf(cfg, 'treasury'), wHit = wf(cfg, 'hit'), wEnough = wf(cfg, 'Enough'), wTen = wf(cfg, 'ten'), wCit = wf(cfg, 'citizens'), wEvery = wf(cfg, 'Everyone'), wDoor = wf(cfg, 'door');
  const v = Math.round(lerp(58, 234, ease(clamp((f - wHit) / 34))));
  const push = ease(clamp((f - wEvery) / 70));
  const keys = mkKeys(d, (g) => { const [x, y, z] = way(g, [[0, 330, 1045, 1.2], [wEnough, 330, 1045, 1.26], [wCit, 326, 1048, 1.36], [wEvery, 324, 1050, 1.42], [d, 322, 1055, 1.68]]); return { x, y, z, r: lerp(-1.2, 1.4, clamp(g / d)) }; },
    [{ at: wHit, amt: 0.05 }, { at: wEnough, amt: 0.05 }, { at: wTen, amt: 0.06 }, { at: wCit, amt: 0.09 }]);
  const mood = gregMood(cfg, f, { brow: 0.5 * clamp((f - wEnough) / 8) * (f < wTen ? 1 : 0) - 0.8 * clamp((f - wTen) / 8), look: [-6, 0], tilt: Math.sin(f * 0.07) * 1.2 - clamp((f - wCit) / 8) * 3 });
  const before = (
    <g>
      <House3 f={f} x={DOOR.x} y={DOOR.y} lit={0.7} />
      <Chest x={CH.x} y={CH.y} bump={f >= wHit && f < wHit + 12 ? 1 - (f - wHit) / 12 : 0} open f={f} />
      <CrowdLayer f={f} p={() => 1} push={push} mouth={push > 0.1 ? 'o' : 'smile'} />
    </g>
  );
  const sh = f >= wCit && f < wCit + 18 ? 6 * (1 - (f - wCit) / 18) : 0;
  return (
    <>
      <Stage f={f} keys={keys} mood={mood} before={before} />
      <Vig a={0.45 + 0.3 * push} />
      <Hud f={f} tiles={hudT('172', `$${v}`)} hot={{ tre: wHit, cit: wCit }} plus={[{ k: 'tre', at: wHit + 14, text: '+$176' }]} />
      <Pill f={f} at={wEnough} until={wTen - 2} text="ONE MORE HOUSE  =  $120" y={575} w={860} size={46} col="#7dff9a" />
      <Pill f={f} at={wTen} until={wCit - 2} text="1 HOUSE  =  10 PEOPLE" y={575} w={760} size={48} col="#ff9f6b" />
      {f >= wCit && <g transform={`translate(${Math.sin(f * 2.4) * sh} 0)`}><Pill f={f} at={wCit} text="10 BEDS  <  172 PEOPLE" y={575} w={880} size={46} col="#ff4d6d" /></g>}
      {f >= wDoor - 6 && f < wDoor && <rect width={1080} height={1920} fill="#ff4d6d" opacity={0.1} />}
    </>
  );
};

/* ------------------------------------------------------------------ beat 5: army vs mafia at the door */
export const SQ_L = [[0, 0], [-62, 10], [-118, -4], [-34, 36], [-90, 42], [-142, 22]];
export const SQ_R = [[0, 0], [62, 10], [118, -4], [34, 36], [90, 42], [142, 22]];
export const FIN_L = { x: 150, y: 1318 }, FIN_R = { x: 325, y: 1318 };
export const ARMY: Cz[] = SQ_L.map((_, i) => mkCz(200 + i, { skin: [3, 1, 2, 0, 4, 1][i], style: [3, 3, 3, 3, 3, 3][i], shirt: '#5b8a3a', shirt2: '#3f6a26', pants: '#3f5a2a', dress: false }));
export const MOB: Cz[] = SQ_R.map((_, i) => mkCz(300 + i, { skin: [0, 2, 1, 3, 0, 2][i], hair: ['#d9a441', '#0d0806', '#2b190e', '#0d0806', '#8a8a96', '#1a1a2e'][i], style: [0, 1, 0, 1, 0, 1][i], shirt: '#23232e', shirt2: '#14141c', pants: '#15151d', dress: false }));
export const SQ_S = 1.08;
export const standoff = (f: number, wArmy: number, wRight: number, wBoth: number, ang: number) => {
  const tA = ease(clamp((f - wArmy) / 62)), tM = ease(clamp((f - wRight) / Math.max(30, wBoth - wRight - 6)));
  const army = SQ_L.map(([ox, oy], i) => ({ x: lerp(FIN_L.x + ox - 460, FIN_L.x + ox, tA), y: FIN_L.y + oy, walk: tA < 1 && f >= wArmy, c: ARMY[i], i }));
  const mob = SQ_R.map(([ox, oy], i) => ({ x: lerp(FIN_R.x + ox + 760, FIN_R.x + ox, tM), y: FIN_R.y + oy, walk: tM < 1 && f >= wRight, c: MOB[i], i }));
  const a = ang;
  const zz = f >= wBoth && f < wBoth + 70 && (f % 4) < 3;
  const zig = Array.from({ length: 9 }, (_, i) => `${FIN_L.x + 34 + i * ((FIN_R.x - FIN_L.x - 68) / 8)},${FIN_L.y - 130 + (i % 2 ? -1 : 1) * (6 + rnd(f * 3 + i) * 22)}`).join(' ');
  return (
    <g>
      {[...army.map((q) => ({ ...q, side: 0 })), ...mob.map((q) => ({ ...q, side: 1 }))].sort((p, q) => p.y - q.y).map((q) => (
        <Fig key={q.side + '-' + q.i} c={q.c} x={q.x} y={q.y} s={SQ_S} f={f} flip={q.side === 1} walk={q.walk} look={q.side === 0 ? 0.9 : -0.9} brow={a > 0.5 ? -1 : 0} mouth={a > 0.5 ? 'flat' : 'smile'}
          acc={q.side === 0 ? ['helmet', ...(q.i === 0 ? ['badge'] : [])] : ['fedora', 'shades', ...(q.i === 0 ? ['tie'] : [])]} tool={q.side === 0 && q.i === 0 ? 'banner' : undefined} />
      ))}
      {zz && <g><polyline points={zig} fill="none" stroke="#ffe14d" strokeWidth={12} strokeLinejoin="round" /><polyline points={zig} fill="none" stroke="#fff" strokeWidth={4} strokeLinejoin="round" /></g>}
    </g>
  );
};
export const GrD3Standoff: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const wArmy = wf(cfg, 'army') - 6, wLeft = wf(cfg, 'left'), wRight = wf(cfg, 'right'), wSome = wf(cfg, 'someone'), wBoth = wf(cfg, 'Both'), wDoor = wf(cfg, 'door'), wLet = wf(cfg, 'let');
  const keys = mkKeys(d, (g) => { const [x, y, z] = way(g, [[0, 305, 1135, 1.2], [wRight, 310, 1150, 1.24], [wBoth, 300, 1195, 1.55], [wDoor + 14, 300, 1205, 1.65], [wLet - 6, 300, 1200, 1.5], [d, 400, 1090, 1.05]]); return { x, y, z, r: lerp(1, -1, clamp(g / d)) }; },
    [{ at: wArmy + 10, amt: 0.05 }, { at: wRight, amt: 0.05 }, { at: wBoth, amt: 0.1 }, { at: wDoor, amt: 0.1 }]);
  const ang = clamp((f - wBoth) / 8);
  const worry = clamp((f - wLet) / 8);
  const mood = gregMood(cfg, f, { brow: -0.9 * clamp((f - wBoth) / 10), look: [Math.sin(f * 0.12) * 6, 1], tilt: -worry * 3 + Math.sin(f * 0.07) });
  const before = (
    <g>
      <House3 f={f} x={DOOR.x} y={DOOR.y} lit={0.9} />
      <Chest x={CH.x} y={CH.y} open f={f} />
      <CrowdLayer f={f} p={() => 1} mouth="o" />
    </g>
  );
  const sweat = worry > 0.4 ? clamp((f - wLet - 8) / 6) : 0;
  return (
    <>
      <Stage f={f} keys={keys} mood={mood} before={before} after={standoff(f, wArmy, wRight, wBoth, ang)} />
      <Vig a={0.45 + 0.3 * ang} />
      <Hud f={f} tiles={hudT('172', '$234')} />
      <Pill f={f} at={wLeft - 4} until={wRight - 2} text="THE ARMY" y={462} w={520} col="#9be07a" />
      <Card f={f} at={wSome} until={wBoth - 4} user="A_Famous_Brand" text="Let me be part of the Mafia" />
      <Pill f={f} at={wBoth} text="ARMY   VS   MAFIA" y={445} w={760} size={52} col="#ff4d6d" />
      {f >= wBoth && f < wBoth + 3 && <rect width={1080} height={1920} fill="#fff" opacity={0.3} />}
      {f >= wDoor && f < wDoor + 3 && <rect width={1080} height={1920} fill="#fff" opacity={0.22} />}
      {sweat > 0 && null}
    </>
  );
};

/* ------------------------------------------------------------------ beat 6: call to action + the cliffhanger */
export const GrD3Cta: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const wArmy = wf(cfg, 'Army'), wMaf = wf(cfg, 'mafia'), wCom = wf(cfg, 'Comment'), wFol = wf(cfg, 'Follow'), wLike = wf(cfg, 'Like'), wLose = wf(cfg, 'whoever'), wHappy = wf(cfg, 'happy');
  const keys = mkKeys(d, (g) => { const [x, y, z] = way(g, [[0, 400, 1070, 1.05], [wCom + 20, 400, 1065, 1.1], [wLose, 390, 1075, 1.1], [wHappy + 6, 236, 1160, 1.3], [d, 236, 1158, 1.32]]); return { x, y, z, r: lerp(-1.2, 1.2, clamp(g / d)) }; }, [{ at: wCom, amt: 0.04 }, { at: wLose, amt: 0.08 }, { at: wHappy, amt: 0.1 }]);
  const exc = clamp((f - wCom) / 6) * (f < wLose ? 1 : 0), dread = clamp((f - wLose) / 10);
  const mood = gregMood(cfg, f, { brow: 0.6 * exc - 0.8 * dread, tilt: Math.sin(f * 0.09) * 2 * (1 - dread) });
  const hl: Pt = f >= wCom && f < wLose ? [-128 + Math.sin(f * 0.5) * 12, -300] : REST_L;
  const hr: Pt = f >= wCom && f < wLose ? [132 + Math.sin(f * 0.5 + 1) * 12, -300] : REST_R;
  const before = (
    <g>
      <House3 f={f} x={DOOR.x} y={DOOR.y} lit={0.9} />
      <Chest x={CH.x} y={CH.y} bump={f >= wLike && f < wLike + 12 ? 1 - (f - wLike) / 12 : 0} open f={f} />
      <CrowdLayer f={f} p={() => 1} mouth={f >= wLose ? 'frown' : 'smile'} />
    </g>
  );
  return (
    <>
      <Stage f={f} keys={keys} mood={mood} hl={hl} hr={hr} before={before} after={standoff(f + 9999, -9999, -9999, 0, 1)} />
      <Vig a={0.4 + 0.45 * dread} />
      <Hud f={f} tiles={hudT('172', '$234')} hot={{ cit: wFol, tre: wLike }} plus={[{ k: 'cit', at: wFol + 2, text: '+1' }, { k: 'tre', at: wLike + 2, text: '+$1' }]} />
      <Pill f={f} at={wArmy} until={wLose - 2} text="DAY 3: ARMY OR MAFIA" y={440} w={800} size={46} />
      {f < wLose && <Opt f={f} at={wArmy + 2} y={560} n={1} text="ARMY" col="#9be07a" />}
      {f < wLose && <Opt f={f} at={wMaf} y={690} n={2} text="MAFIA" col="#c58bff" />}
      <Pill f={f} at={wLose} text="COMMENT:  ARMY  or  MAFIA" y={560} w={680} size={38} col="#ffe14d" />
      <Btn f={f} at={wFol} x={290} label="FOLLOW" sub="= 1 CITIZEN" g1="#5fd8ff" g2="#2a8fd0" id="gBtnF3" icon={<g><Person c="#fff" /></g>} />
      <Btn f={f} at={wLike} x={790} label="LIKE" sub="= $1" g1="#ff7a9a" g2="#e0306a" id="gBtnL3" icon={<g transform="scale(1.35)"><Heart /></g>} />
      <Pill f={f} at={wLose} text="THE LOSER IS NOT HAPPY" y={440} w={900} size={46} col="#ff4d6d" />
    </>
  );
};
