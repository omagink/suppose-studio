// GREG'S COUNTRY (2.5D series, viewer-driven). Original art, no brands. Greg stands ON the land, camera moves constantly.
// Series rules shown in the HUD: 1 follower = 1 citizen, 1 like = $1 into the treasury.
import React from 'react';
import { useCurrentFrame, Easing, pop, clamp, interpolate, noise1 } from '../engine';
import { INK, FONT, FONT_HEAD } from '../theme';
import type { ShotProps } from '../types';
import { Camera, camAt } from '../components/Camera';
import type { CamKey } from '../components/Camera';
import { wf } from './common';

const lerp = (a: number, b: number, t: number) => a + (b - a) * t;
export const rnd = (n: number) => { const x = Math.sin(n * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };
const lin = (t: number) => t;

/* ---- the country: a big organic landmass (squashed for the 2.5D view) ---- */
const LCX = 540, LCY = 960, LRX = 900, LRY = 470, DEPTH = 84;
const rr = (th: number) => 1 + 0.10 * Math.sin(3 * th + 0.8) + 0.07 * Math.sin(5 * th + 2.1) + 0.045 * Math.sin(9 * th + 4.0);
const landPt = (th: number, k = 1, dy = 0): [number, number] => [LCX + Math.cos(th) * LRX * rr(th) * k, LCY + Math.sin(th) * LRY * rr(th) * k + dy];
const landPath = (k = 1, dy = 0) => 'M ' + Array.from({ length: 96 }, (_, i) => landPt((i / 96) * Math.PI * 2, k, dy).map((v) => v.toFixed(1)).join(' ')).join(' L ') + ' Z';
export const inLand = (x: number, y: number, k = 0.9) => { const dx = (x - LCX) / LRX, dy = (y - LCY) / LRY; return Math.hypot(dx, dy) < rr(Math.atan2(dy, dx)) * k; };
const P_TOP = landPath(1), P_GRASS = landPath(0.93), P_HALO1 = landPath(1.1, 30), P_HALO2 = landPath(1.22, 46), P_HALO3 = landPath(1.36, 60), P_BASE = landPath(1.0, DEPTH), P_FOAM = landPath(1.02, DEPTH + 6);
const CLIFF = Array.from({ length: 15 }, (_, i) => landPath(1, DEPTH - i * (DEPTH / 14)));
const cliffCol = (i: number) => { const t = i / 14; const c = (a: number, b: number) => Math.round(lerp(a, b, t)); return `rgb(${c(96, 214)},${c(62, 160)},${c(34, 104)})`; };

export const GX = 540, GY = 1120, GS = 0.52;           // Greg's feet (world) - on the grass near the front of the country
export const LAKE = { x: 790, y: 870, rx: 150, ry: 52 };

export type Tree = { x: number; y: number; s: number; kind: number };
export const TREES: Tree[] = (() => {
  const out: Tree[] = [];
  for (let i = 0; i < 260 && out.length < 52; i++) {
    const x = -300 + rnd(i * 7 + 1) * 1680, y = 600 + rnd(i * 11 + 2) * 600;
    if (!inLand(x, y, 0.84)) continue;
    if (x > 230 && x < 850 && y > 840) continue;                       // spawn clearing
    if (Math.hypot((x - LAKE.x) / (LAKE.rx + 70), (y - LAKE.y) / (LAKE.ry + 40)) < 1) continue;
    if (Math.abs(x - 440) < 270 && y < 800 && y > 600) continue;        // mountains
    if (Math.hypot((x - 480) / 60, (y - 930) / 150) < 1.3) continue;    // dirt path
    if (out.some((t) => Math.hypot(t.x - x, (t.y - y) * 1.6) < 105)) continue;
    out.push({ x, y, s: (0.72 + ((y - 560) / 700) * 0.7) * 1.75, kind: Math.floor(rnd(i * 5) * 3) });
  }
  return out.sort((a, b) => a.y - b.y);
})();

export const GDefs: React.FC = () => (
  <defs>
    <linearGradient id="gSea" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#4fc9ea" /><stop offset="0.5" stopColor="#2a96d4" /><stop offset="1" stopColor="#176aa8" /></linearGradient>
    <radialGradient id="gSand" cx="0.45" cy="0.35" r="0.8"><stop offset="0" stopColor="#fff0c2" /><stop offset="1" stopColor="#e9c887" /></radialGradient>
    <radialGradient id="gGrass" cx="0.4" cy="0.3" r="0.9"><stop offset="0" stopColor="#9bea7e" /><stop offset="0.65" stopColor="#52c063" /><stop offset="1" stopColor="#2f9558" /></radialGradient>
    <radialGradient id="gHill" cx="0.35" cy="0.3" r="0.8"><stop offset="0" stopColor="#d6ffb8" stopOpacity="0.55" /><stop offset="1" stopColor="#d6ffb8" stopOpacity="0" /></radialGradient>
    <radialGradient id="gDark" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stopColor="#1d7a45" stopOpacity="0.55" /><stop offset="1" stopColor="#1d7a45" stopOpacity="0" /></radialGradient>
    <linearGradient id="gLake" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#8af0f4" /><stop offset="1" stopColor="#2d9fd6" /></linearGradient>
    <linearGradient id="gPine" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stopColor="#4cc774" /><stop offset="0.55" stopColor="#25994f" /><stop offset="1" stopColor="#176b3a" /></linearGradient>
    <radialGradient id="gBush" cx="0.35" cy="0.3" r="0.8"><stop offset="0" stopColor="#7be07e" /><stop offset="1" stopColor="#23904b" /></radialGradient>
    <linearGradient id="gRockL" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stopColor="#c7cde0" /><stop offset="1" stopColor="#8c95b2" /></linearGradient>
    <linearGradient id="gRockD" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stopColor="#8c95b2" /><stop offset="1" stopColor="#5a6384" /></linearGradient>
    <radialGradient id="gSkin" cx="0.36" cy="0.3" r="0.9"><stop offset="0" stopColor="#ffe3cf" /><stop offset="0.55" stopColor="#f6bf9c" /><stop offset="1" stopColor="#d58f6a" /></radialGradient>
    <linearGradient id="gHair" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stopColor="#ff9a4a" /><stop offset="1" stopColor="#b84a14" /></linearGradient>
    <linearGradient id="gBeard" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stopColor="#ef8438" /><stop offset="1" stopColor="#a63f10" /></linearGradient>
    <linearGradient id="gHood" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stopColor="#ffe36a" /><stop offset="0.55" stopColor="#f6bf2a" /><stop offset="1" stopColor="#c98a0e" /></linearGradient>
    <linearGradient id="gPants" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stopColor="#6f85cf" /><stop offset="1" stopColor="#3b4a86" /></linearGradient>
    <linearGradient id="gCase" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stopColor="#c47a45" /><stop offset="1" stopColor="#8a4e26" /></linearGradient>
    <linearGradient id="gLeaf" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stopColor="#5bd47a" /><stop offset="1" stopColor="#1f8a52" /></linearGradient>
    <linearGradient id="gRay" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#fff6c8" stopOpacity="0.55" /><stop offset="1" stopColor="#fff6c8" stopOpacity="0" /></linearGradient>
    <linearGradient id="gGrade" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#ffe9a8" stopOpacity="0.22" /><stop offset="0.5" stopColor="#ffe9a8" stopOpacity="0" /><stop offset="1" stopColor="#1a2a6a" stopOpacity="0.16" /></linearGradient>
    <linearGradient id="gTile" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#262c52" /><stop offset="1" stopColor="#14182e" /></linearGradient>
    <linearGradient id="gPot" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stopColor="#dfe5f2" /><stop offset="1" stopColor="#7b84a2" /></linearGradient>
    <linearGradient id="gCoin" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stopColor="#fff08a" /><stop offset="1" stopColor="#f2a81d" /></linearGradient>
    <filter id="gBlur" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="9" /></filter>
    <filter id="gBlurS" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="4" /></filter>
  </defs>
);

/* ------------------------------------------------------------------ world */
export const Sea: React.FC<{ f: number; far: (k: number) => string }> = ({ f, far }) => (
  <g>
    <rect x={-2600} y={-2200} width={6400} height={6600} fill="url(#gSea)" />
    <g transform={far(0.1)} fill="none" stroke="#fff" strokeWidth={5} strokeLinecap="round">
      {Array.from({ length: 110 }, (_, i) => {
        const x = -1200 + rnd(i * 3) * 3400, y = -500 + rnd(i * 5 + 1) * 3000;
        return <path key={i} d={`M ${x + Math.sin(f * 0.03 + i) * 9} ${y} q 16 -11 32 0 q 16 11 32 0`} opacity={0.2 + rnd(i * 7) * 0.25} />;
      })}
    </g>
    {/* distant boats */}
    {[[-380, 1560, 1], [1500, 420, 0.8], [1380, 1640, 0.7]].map(([x, y, s], i) => (
      <g key={i} transform={`translate(${(x as number) + Math.sin(f * 0.03 + i) * 10} ${(y as number) + Math.sin(f * 0.07 + i) * 3}) scale(${s})`}>
        <ellipse cx={0} cy={14} rx={70} ry={12} fill="#0a3560" opacity={0.25} />
        <path d="M -56 0 L 56 0 L 40 24 L -40 24 Z" fill="#fff" stroke="#c9d6ea" strokeWidth={3} /><path d="M -56 0 L 56 0 L 52 8 L -52 8 Z" fill="#ff6f6f" />
        <line x1={0} y1={0} x2={0} y2={-92} stroke="#8a6a4a" strokeWidth={5} /><path d="M 4 -88 L 4 -8 L 50 -8 Z" fill="#fff" stroke="#c9d6ea" strokeWidth={2} /><path d="M -4 -80 L -4 -8 L -38 -8 Z" fill="#ffe14d" />
      </g>
    ))}
    {/* drifting cloud shadows */}
    <g filter="url(#gBlur)" fill="#0b3f6e">
      <ellipse cx={-100 + f * 1.6} cy={560} rx={300} ry={120} opacity={0.12} /><ellipse cx={1200 - f * 1.1} cy={1500} rx={340} ry={130} opacity={0.12} />
    </g>
  </g>
);

const Pine: React.FC<{ t: Tree; f: number }> = ({ t, f }) => {
  const sway = Math.sin(f * 0.05 + t.x) * 1.4;
  return (
    <g transform={`translate(${t.x} ${t.y}) scale(${t.s})`}>
      <ellipse cx={14} cy={4} rx={36} ry={10} fill="#1a6a3a" opacity={0.45} />
      <rect x={-6} y={-18} width={12} height={22} rx={3} fill="#7a4b26" />
      {t.kind === 2 ? (
        <g transform={`rotate(${sway * 0.6} 0 -20)`}>
          <circle cx={-16} cy={-48} r={26} fill="url(#gBush)" /><circle cx={16} cy={-48} r={26} fill="url(#gBush)" /><circle cx={0} cy={-70} r={30} fill="url(#gBush)" />
          <circle cx={-6} cy={-80} r={10} fill="#d6ffb8" opacity={0.35} />
        </g>
      ) : (
        <g transform={`rotate(${sway} 0 -20)`}>
          {[0, 1, 2].map((i) => <polygon key={i} points={`0,${-110 + i * 26} ${-30 + i * -6},${-54 + i * 20 - 2} ${30 + i * 6},${-54 + i * 20 - 2}`} fill="url(#gPine)" stroke="#145a30" strokeWidth={2} />)}
          <polygon points="0,-110 -9,-84 0,-84" fill="#d6ffb8" opacity={0.3} />
        </g>
      )}
    </g>
  );
};

const Mountain: React.FC<{ x: number; y: number; w: number; h: number }> = ({ x, y, w, h }) => (
  <g>
    <ellipse cx={x + w * 0.1} cy={y + 8} rx={w * 0.6} ry={w * 0.12} fill="#1a6a3a" opacity={0.4} />
    <polygon points={`${x - w / 2},${y} ${x},${y - h} ${x + w / 2},${y}`} fill="url(#gRockL)" />
    <polygon points={`${x},${y - h} ${x + w / 2},${y} ${x + w * 0.08},${y}`} fill="url(#gRockD)" />
    <polygon points={`${x},${y - h} ${x - w * 0.17},${y - h * 0.68} ${x - w * 0.06},${y - h * 0.74} ${x + w * 0.02},${y - h * 0.64} ${x + w * 0.1},${y - h * 0.74} ${x + w * 0.17},${y - h * 0.68}`} fill="#fff" />
    <polygon points={`${x},${y - h} ${x + w * 0.17},${y - h * 0.68} ${x + w * 0.1},${y - h * 0.74} ${x + w * 0.02},${y - h * 0.64}`} fill="#d6e4ff" />
  </g>
);

export const Land: React.FC<{ f: number; flagPop: number }> = ({ f, flagPop }) => {
  const dashOff = -f * 1.2;
  return (
    <g>
      {/* shallow water halo + shadow */}
      <path d={landPath(1.0, DEPTH + 40)} fill="#0a3560" opacity={0.22} transform="translate(30 20)" />
      <path d={P_HALO3} fill="#5fe0e6" opacity={0.18} /><path d={P_HALO2} fill="#6fe8e2" opacity={0.26} /><path d={P_HALO1} fill="#9af2e8" opacity={0.4} />
      {/* cliff extrusion */}
      <path d={P_BASE} fill={cliffCol(14)} />
      {CLIFF.map((p, i) => <path key={i} d={p} fill={cliffCol(14 - i)} />)}
      <path d={P_FOAM} fill="none" stroke="#fff" strokeWidth={12} opacity={0.55} strokeDasharray="46 26" strokeDashoffset={dashOff} strokeLinecap="round" />
      <path d={P_FOAM} fill="none" stroke="#fff" strokeWidth={5} opacity={0.35} />
      {/* sand, grass, shading */}
      <path d={P_TOP} fill="url(#gSand)" />
      <path d={P_GRASS} fill="url(#gGrass)" />
      {[[300, 760, 260, 90], [820, 700, 300, 100], [160, 1000, 220, 120], [930, 1040, 240, 120], [540, 1200, 400, 90]].map(([x, y, rx, ry], i) => (
        <g key={i}><ellipse cx={x} cy={y} rx={rx} ry={ry} fill="url(#gHill)" /><ellipse cx={(x as number) + 40} cy={(y as number) + 30} rx={(rx as number) * 0.8} ry={(ry as number) * 0.7} fill="url(#gDark)" /></g>
      ))}
      {Array.from({ length: 150 }, (_, i) => {
        const x = -300 + rnd(i * 4) * 1680, y = 520 + rnd(i * 4 + 1) * 880;
        if (!inLand(x, y, 0.88)) return null;
        return <path key={i} d={`M ${x - 7} ${y + 3} L ${x - 3} ${y - 11} L ${x} ${y + 3} L ${x + 4} ${y - 13} L ${x + 8} ${y + 3} Z`} fill={i % 3 ? '#3da85c' : '#6fd078'} />;
      })}
      {[...Array(26)].map((_, i) => {
        const x = -200 + rnd(i * 9 + 3) * 1480, y = 700 + rnd(i * 9 + 4) * 640;
        if (!inLand(x, y, 0.85) || (x > 330 && x < 760 && y > 1060) ) return null;
        const c = ['#ff6f9c', '#fff', '#ffd84d', '#b48cff'][i % 4];
        return <g key={i}><circle cx={x} cy={y} r={7} fill={c} /><circle cx={x} cy={y} r={2.6} fill="#ffd84d" /></g>;
      })}
      {/* dirt path from the spawn to the mountains */}
      <path d="M 500 1150 C 400 1060 610 990 480 900 C 400 840 470 800 450 740" fill="none" stroke="#a9753f" strokeWidth={44} strokeLinecap="round" opacity={0.55} />
      <path d="M 500 1150 C 400 1060 610 990 480 900 C 400 840 470 800 450 740" fill="none" stroke="#e8c58a" strokeWidth={34} strokeLinecap="round" />
      <path d="M 500 1150 C 400 1060 610 990 480 900 C 400 840 470 800 450 740" fill="none" stroke="#fff3cf" strokeWidth={8} strokeLinecap="round" strokeDasharray="2 26" opacity={0.7} />
      {/* lake */}
      <ellipse cx={LAKE.x} cy={LAKE.y + 6} rx={LAKE.rx + 26} ry={LAKE.ry + 14} fill="#f2d79a" />
      <ellipse cx={LAKE.x} cy={LAKE.y} rx={LAKE.rx} ry={LAKE.ry} fill="url(#gLake)" stroke="#fff" strokeWidth={4} opacity={0.98} />
      {[0, 1, 2, 3].map((i) => <path key={i} d={`M ${LAKE.x - 90 + i * 55 + Math.sin(f * 0.05 + i) * 6} ${LAKE.y - 10 + (i % 2) * 22} q 14 -8 28 0`} fill="none" stroke="#fff" strokeWidth={4} strokeLinecap="round" opacity={0.7} />)}
      {[0, 1, 2].map((i) => <circle key={i} cx={LAKE.x - 70 + i * 70} cy={LAKE.y - 22 + (i % 2) * 10} r={3 + ((f / 6 + i * 3) % 6) * 0.5} fill="#fff" opacity={0.5 + 0.4 * Math.sin(f * 0.2 + i)} />)}
      {/* empty building plots (future episodes) */}
      {[[250, 1085], [790, 1100], [215, 930]].map(([x, y], i) => (
        <g key={i} transform={`translate(${x} ${y}) scale(1 0.5)`}>
          <rect x={-84} y={-64} width={168} height={128} rx={14} fill="#fff" opacity={0.14} />
          <rect x={-84} y={-64} width={168} height={128} rx={14} fill="none" stroke="#fff" strokeWidth={6} strokeDasharray="20 14" opacity={0.85} />
          <text y={22} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={76} fill="#fff" opacity={0.85}>$</text>
        </g>
      ))}
      {/* rocks */}
      {[[130, 1100, 1], [920, 880, 0.8], [660, 700, 0.7]].map(([x, y, s], i) => (
        <g key={i} transform={`translate(${x} ${y}) scale(${s})`}><ellipse cx={8} cy={6} rx={46} ry={12} fill="#1a6a3a" opacity={0.4} /><polygon points="-44,0 -30,-30 6,-40 40,-18 46,0" fill="url(#gRockL)" /><polygon points="6,-40 40,-18 46,0 6,0" fill="url(#gRockD)" /></g>
      ))}
      {/* mountains (back) + trees sorted by depth */}
      <Mountain x={330} y={720} w={440} h={300} />
      <Mountain x={600} y={700} w={320} h={210} />
      <Mountain x={150} y={760} w={260} h={160} />
      {TREES.map((t, i) => <Pine key={i} t={t} f={f} />)}
      {/* palms on the beach, front right + left */}
      {[[900, 1090, 1.3, 1], [120, 1170, 1.15, -1]].map(([x, y, s, fl], i) => (
        <g key={i} transform={`translate(${x} ${y}) scale(${(s as number) * (fl as number)} ${s})`}>
          <ellipse cx={0} cy={4} rx={48} ry={13} fill="#1a6a3a" opacity={0.5} />
          <path d="M 0 0 Q -34 -140 0 -290" fill="none" stroke="#7a4b26" strokeWidth={32} strokeLinecap="round" />
          <path d="M 0 0 Q -34 -140 0 -290" fill="none" stroke="#b07a47" strokeWidth={13} strokeLinecap="round" transform="translate(-7 0)" opacity={0.7} />
          <g transform="translate(0 -290)">
            {[-80, -40, 0, 40, 80, 125].map((rot, k) => <g key={k} transform={`rotate(${rot + Math.sin(f * 0.06 + k + i) * 3.5})`}><ellipse cx={0} cy={-70} rx={26} ry={80} fill="url(#gLeaf)" stroke="#16603a" strokeWidth={3} /></g>)}
            <circle cx={-14} cy={10} r={14} fill="#7a4b26" /><circle cx={14} cy={12} r={14} fill="#8d5a2e" />
          </g>
        </g>
      ))}
      {/* flag (plain white with a ? : the country has no name yet) */}
      <g transform={`translate(${GX - 122} ${GY - 14}) scale(${flagPop * 0.62})`}>
        <ellipse cx={0} cy={4} rx={24} ry={8} fill="#1a6a3a" opacity={0.5} />
        <rect x={-5} y={-290} width={10} height={294} rx={5} fill="#e9e3d6" stroke="#9a9484" strokeWidth={2} />
        <circle cx={0} cy={-296} r={9} fill="#ffd84d" />
        <path d={`M 5 -280 Q ${35 + Math.sin(f * 0.22) * 4} ${-290 + Math.sin(f * 0.22 + 1) * 5} 70 -278 Q ${100 + Math.sin(f * 0.22 + 2) * 4} ${-268 + Math.sin(f * 0.22 + 3) * 5} 128 -280 L 128 -196 Q ${100 + Math.sin(f * 0.22 + 2) * 4} ${-184 + Math.sin(f * 0.22 + 3) * 5} 70 -196 Q ${35 + Math.sin(f * 0.22) * 4} ${-206 + Math.sin(f * 0.22 + 1) * 5} 5 -196 Z`} fill="#fff" stroke="#c9c3b4" strokeWidth={3} />
        <text x={68} y={-222} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={52} fill="#9aa3b8">?</text>
      </g>
      {/* suitcase */}
      <g transform={`translate(${GX + 112} ${GY - 2}) scale(0.5)`}>
        <ellipse cx={0} cy={6} rx={60} ry={14} fill="#1f6e3e" opacity={0.45} />
        <path d="M -20 -78 Q -20 -100 0 -100 Q 20 -100 20 -78" fill="none" stroke="#5a3318" strokeWidth={8} strokeLinecap="round" />
        <rect x={-54} y={-80} width={108} height={82} rx={14} fill="url(#gCase)" stroke="#5a3318" strokeWidth={3} />
        <rect x={-54} y={-48} width={108} height={8} fill="#5a3318" opacity={0.45} />
        <rect x={-10} y={-52} width={20} height={16} rx={4} fill="#ffd84d" stroke="#8a6a10" strokeWidth={2} />
        <circle cx={-30} cy={-64} r={8} fill="#ff6f9c" /><circle cx={34} cy={-20} r={8} fill="#6ec6ff" />
      </g>
    </g>
  );
};

export type Pt = [number, number];
const Arm: React.FC<{ s: Pt; h: Pt; side: number }> = ({ s, h, side }) => {
  const e: Pt = [(s[0] + h[0]) / 2 + side * 30, (s[1] + h[1]) / 2 + 24];
  return (
    <g strokeLinecap="round" strokeLinejoin="round" fill="none">
      <path d={`M ${s[0]} ${s[1]} L ${e[0]} ${e[1]} L ${h[0]} ${h[1]}`} stroke="#b07a0c" strokeWidth={42} />
      <path d={`M ${s[0]} ${s[1]} L ${e[0]} ${e[1]} L ${h[0]} ${h[1]}`} stroke="url(#gHood)" strokeWidth={36} />
      <path d={`M ${s[0] - 5} ${s[1] - 2} L ${e[0] - 5} ${e[1] - 2}`} stroke="#fff3a8" strokeWidth={8} opacity={0.5} />
    </g>
  );
};

export type GMood = { brow: number; mouth: number; look: [number, number]; blink: number; tilt: number };
export const Greg: React.FC<{ f: number; mood: GMood; hl: Pt; hr: Pt; paper: boolean; helmet?: boolean }> = ({ f, mood, hl, hr, paper, helmet }) => {
  const bob = Math.sin(f * 0.13) * 2.2;
  const ey = Math.max(1.5, 17 * mood.blink);
  const eyes = [-1, 1].map((sg) => (
    <g key={sg}>
      <clipPath id={`gE${sg}`}><ellipse cx={sg * 25} cy={-308} rx={15} ry={ey} /></clipPath>
      <ellipse cx={sg * 25} cy={-308} rx={15} ry={ey} fill="#fffdf8" />
      <g clipPath={`url(#gE${sg})`}><circle cx={sg * 25 + mood.look[0]} cy={-308 + mood.look[1]} r={9.5} fill="#3f7a4a" /><circle cx={sg * 25 + mood.look[0]} cy={-308 + mood.look[1]} r={5} fill="#101a12" /><circle cx={sg * 25 + mood.look[0] - 3} cy={-308 + mood.look[1] - 4} r={2.8} fill="#fff" /></g>
      <path d={`M ${sg * 25 - 16} -308 Q ${sg * 25} ${-308 - ey * 1.1 - 2} ${sg * 25 + 16} -308`} fill="none" stroke="#6a2a0c" strokeWidth={4} strokeLinecap="round" />
    </g>
  ));
  const b = mood.brow; // -1 annoyed .. 0 neutral .. 1 raised
  const by = -338 - b * 8;
  return (
    <g transform={`translate(0 ${bob})`}>
      {/* legs + shoes */}
      {[-1, 1].map((sg) => (
        <g key={sg}>
          <line x1={sg * 24} y1={-108} x2={sg * 28} y2={-16} stroke="#2c3868" strokeWidth={46} strokeLinecap="round" />
          <line x1={sg * 24} y1={-108} x2={sg * 28} y2={-16} stroke="url(#gPants)" strokeWidth={40} strokeLinecap="round" />
          <ellipse cx={sg * 32} cy={-6} rx={36} ry={16} fill="#8a1f1a" /><ellipse cx={sg * 32} cy={-10} rx={34} ry={14} fill="#e0493c" /><rect x={sg * 32 - 30} y={-2} width={60} height={6} rx={3} fill="#fff" />
        </g>
      ))}
      {/* torso */}
      <rect x={-66} y={-240} width={132} height={148} rx={46} fill="url(#gHood)" />
      <path d="M -50 -150 Q 0 -128 50 -150 L 56 -104 Q 0 -90 -56 -104 Z" fill="#c98a0e" opacity={0.45} />
      <path d="M -66 -228 Q -72 -160 -62 -100" fill="none" stroke="#fff3a8" strokeWidth={9} opacity={0.45} strokeLinecap="round" />
      <ellipse cx={0} cy={-236} rx={52} ry={18} fill="#d99a14" />
      <path d="M -14 -226 L -16 -190 M 14 -226 L 16 -190" stroke="#fff" strokeWidth={5} strokeLinecap="round" />
      {/* arms */}
      <Arm s={[-60, -214]} h={hl} side={-1} />
      <circle cx={hl[0]} cy={hl[1]} r={21} fill="url(#gSkin)" />
      <Arm s={[60, -214]} h={hr} side={1} />
      {paper && (
        <g transform={`translate(${hr[0]} ${hr[1] - 36}) rotate(-12)`}>
          <rect x={-30} y={-42} width={60} height={78} rx={5} fill="#fff" stroke="#b9b2a0" strokeWidth={3} />
          <text y={-14} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={19} fill="#e0383c">RENT</text>
          <text y={18} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={20} fill="#2a8a4a">$$$</text>
        </g>
      )}
      <circle cx={hr[0]} cy={hr[1]} r={21} fill="url(#gSkin)" />
      {/* neck + head */}
      <rect x={-24} y={-262} width={48} height={34} rx={16} fill="#d58f6a" />
      <g transform={`rotate(${mood.tilt} 0 -250)`}>
        <circle cx={-64} cy={-298} r={13} fill="#e8a583" /><circle cx={64} cy={-298} r={13} fill="#e8a583" />
        <circle cx={0} cy={-300} r={66} fill="url(#gSkin)" />
        <ellipse cx={46} cy={-284} rx={12} ry={9} fill="#ff7a8a" opacity={0.25} /><ellipse cx={-46} cy={-284} rx={12} ry={9} fill="#ff7a8a" opacity={0.25} />
        {eyes}
        <path d={`M -42 ${by + b * 2 + 4 * (b < 0 ? -b : 0)} Q -26 ${by - 8} -8 ${by - 4 * (b < 0 ? -b : 0)}`} fill="none" stroke="#9a3f12" strokeWidth={8} strokeLinecap="round" />
        <path d={`M 42 ${by + b * 2 + 4 * (b < 0 ? -b : 0)} Q 26 ${by - 8} 8 ${by - 4 * (b < 0 ? -b : 0)}`} fill="none" stroke="#9a3f12" strokeWidth={8} strokeLinecap="round" />
        <ellipse cx={3} cy={-290} rx={9} ry={7} fill="#c97c58" opacity={0.55} />
        {/* beard + mouth */}
        <path d="M -64 -296 Q -72 -224 0 -218 Q 72 -224 64 -296 Q 44 -262 0 -262 Q -44 -262 -64 -296 Z" fill="url(#gBeard)" />
        <path d="M -30 -270 Q -14 -282 0 -272 Q 14 -282 30 -270 Q 14 -260 0 -265 Q -14 -260 -30 -270 Z" fill="#b8501a" />
        {mood.mouth > 0.05
          ? <ellipse cx={0} cy={-250} rx={12} ry={2 + mood.mouth * 11} fill="#5a1b22" />
          : <path d="M -12 -252 Q 0 -243 12 -252" fill="none" stroke="#5a1b22" strokeWidth={5} strokeLinecap="round" />}
        {/* hair */}
        <path d="M -68 -296 C -76 -380 -22 -392 8 -378 C 42 -396 84 -356 68 -296 C 58 -332 30 -346 8 -342 C -20 -344 -52 -334 -68 -296 Z" fill="url(#gHair)" />
        <path d="M -44 -364 Q -16 -382 14 -372" fill="none" stroke="#ffd0a0" strokeWidth={7} strokeLinecap="round" opacity={0.65} />
        {helmet && (
          <g>
            <ellipse cx={0} cy={-352} rx={80} ry={14} fill="#59607a" />
            <path d="M -70 -350 Q -72 -428 0 -432 Q 72 -428 70 -350 Z" fill="url(#gPot)" stroke="#3b4156" strokeWidth={3} />
            <path d="M -46 -392 Q -30 -418 -4 -420" fill="none" stroke="#fff" strokeWidth={6} strokeLinecap="round" opacity={0.55} />
            <rect x={-12} y={-446} width={24} height={16} rx={6} fill="#3b4156" />
            <rect x={-92} y={-368} width={24} height={14} rx={5} fill="#3b4156" /><rect x={68} y={-368} width={24} height={14} rx={5} fill="#3b4156" />
          </g>
        )}
      </g>
    </g>
  );
};

/* ------------------------------------------------------------------ overlays */
const Person: React.FC<{ c?: string }> = ({ c = '#fff' }) => <g fill={c}><circle cx={0} cy={-14} r={11} /><path d="M -20 14 Q -20 -2 0 -2 Q 20 -2 20 14 Z" /></g>;
const Heart: React.FC<{ c?: string }> = ({ c = '#ff4d6d' }) => <path d="M 0 14 C -26 -4 -16 -24 0 -10 C 16 -24 26 -4 0 14 Z" fill={c} stroke="#fff" strokeWidth={3} strokeLinejoin="round" />;

/** Viewer-driven HUD: followers = citizens, likes = treasury */
const Hud: React.FC<{ f: number; at: number; citizens: string; treasury: string; hot?: number }> = ({ f, at, citizens, treasury, hot = -999 }) => {
  if (f < at) return null;
  const tile = (x: number, delay: number, title: string, value: string, rule: string, icon: React.ReactNode, accent: string) => {
    const p = Math.min(pop(f, at + delay), 1.04);
    const hp = f >= hot && f < hot + 14 ? 1 + 0.03 * Math.sin(((f - hot) / 14) * Math.PI) : 1;
    return (
      <g transform={`translate(${x + 244} 264) scale(${p * hp}) translate(-244 -78)`}>
        <rect x={5} y={9} width={488} height={156} rx={30} fill="#000" opacity={0.3} />
        <rect x={0} y={0} width={488} height={156} rx={30} fill="url(#gTile)" stroke={accent} strokeWidth={6} opacity={0.96} />
        <rect x={0} y={0} width={488} height={52} rx={30} fill={accent} opacity={0.16} />
        <g transform="translate(54 80)">{icon}</g>
        <text x={104} y={42} fontFamily={FONT_HEAD} fontWeight={800} fontSize={30} fill={accent} letterSpacing={3}>{title}</text>
        <text x={104} y={112} fontFamily={FONT_HEAD} fontWeight={800} fontSize={70} fill="#fff">{value}</text>
        <text x={104} y={146} fontFamily={FONT} fontWeight={700} fontSize={27} fill="#c4cdf5">{rule}</text>
      </g>
    );
  };
  return (
    <g transform="translate(14 0)" style={{ transformOrigin: '0 0' }}>
      {tile(0, 0, 'CITIZENS', citizens, '1 follower = 1 citizen', <Person c="#7be3ff" />, '#7be3ff')}
      {tile(530 - 14, 3, 'TREASURY', treasury, '1 like = $1', <g><circle r={26} fill="url(#gCoin)" stroke="#b97a0a" strokeWidth={4} /><text y={10} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={30} fill="#8a5a00">$</text></g>, '#ffd84d')}
    </g>
  );
};

export const Fore: React.FC<{ f: number; camX: number }> = ({ f, camX }) => {
  const sh = -(camX - 540) * 0.5;
  return (
    <g>
      {/* god rays */}
      <g opacity={0.8}>
        {[0, 1, 2, 3].map((i) => {
          const x0 = -120 + i * 250 + Math.sin(f * 0.02 + i) * 24;
          return <polygon key={i} points={`${x0},0 ${x0 + 120},0 ${x0 + 620},1500 ${x0 + 330},1500`} fill="url(#gRay)" opacity={0.22 + 0.1 * Math.sin(f * 0.04 + i * 1.7)} />;
        })}
      </g>
      <rect x={0} y={0} width={1080} height={1920} fill="url(#gGrade)" />
      {/* seagulls */}
      {[0, 1, 2].map((i) => {
        const x = ((f * (3.2 + i * 0.7) + i * 420) % 1500) - 200, y = 330 + i * 70 + Math.sin(f * 0.06 + i) * 14;
        const fl = Math.sin(f * 0.5 + i * 2);
        return <path key={i} d={`M ${x - 22} ${y} Q ${x - 11} ${y - 14 * fl} ${x} ${y} Q ${x + 11} ${y - 14 * fl} ${x + 22} ${y}`} fill="none" stroke="#fff" strokeWidth={5} strokeLinecap="round" opacity={0.9} />;
      })}
      <g transform={`translate(${sh} 0)`} filter="url(#gBlur)" opacity={0.9}>
        <g transform={`translate(1110 1560) rotate(${28 + Math.sin(f * 0.04) * 3})`}><ellipse cx={-10} cy={-120} rx={56} ry={210} fill="url(#gLeaf)" /></g>
        <g transform={`translate(-30 1600) rotate(${-26 + Math.sin(f * 0.05) * 3})`}><ellipse cx={10} cy={-120} rx={52} ry={190} fill="url(#gLeaf)" /></g>
      </g>
      <g filter="url(#gBlurS)" fill="#fff">
        {Array.from({ length: 10 }, (_, i) => {
          const x = (rnd(i * 3) * 1080 + f * (0.5 + rnd(i) * 0.5) + sh * 0.5) % 1180 - 50;
          const y = 520 + rnd(i * 5 + 1) * 900 + Math.sin(f * 0.03 + i) * 25;
          return <circle key={i} cx={x} cy={y} r={6 + rnd(i * 9) * 16} opacity={0.14 + rnd(i * 4) * 0.18} />;
        })}
      </g>
    </g>
  );
};

/* ------------------------------------------------------------------ shot */
export const GrOpening: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const wGreg = wf(cfg, 'Greg', 0), wPaying = wf(cfg, 'paying'), wStarted = wf(cfg, 'started'), wCountry = wf(cfg, 'country');
  const wPop = wf(cfg, 'citizen');
  const wNow = cfg.words.some((x: any) => /^now/i.test(x.w)) ? wf(cfg, 'Now') + 4 : 99999;
  const sec = (s: number) => Math.round(s * 30);
  // camera: close on Greg -> orbit back -> rise to reveal how big the country is
  const T4 = [0, sec(1.3), sec(3.2), sec(5.2)];
  const base = (g: number) => ({
    x: interpolate(g, T4, [530, 548, 585, 560], { easing: Easing.inOut }),
    y: interpolate(g, T4, [1040, 1050, 1010, 930], { easing: Easing.inOut }),
    z: interpolate(g, T4, [3.2, 3.4, 1.9, 0.95], { easing: Easing.inOut }),
    r: interpolate(g, T4, [-2.4, 0.4, 2.8, 0.5], { easing: Easing.inOut }),
  });
  const keys: CamKey[] = [];
  for (let g = 0; g <= d + 2; g += 2) {
    const b = base(g);
    const punch = (at: number, amt: number) => { const t = g - at; return t < 0 ? 0 : amt * Math.exp(-t / 6); };
    keys.push({ f: g, x: b.x + noise1(g * 0.04, 5) * 6, y: b.y + noise1(g * 0.05, 6) * 6, z: b.z * (1 + punch(wStarted, 0.06) + punch(wPop, 0.05)), r: b.r + noise1(g * 0.035, 7) * 0.4 });
  }
  const c = camAt(keys, f, lin);
  const far = (k: number) => `translate(${(c.x - 540) * k} ${(c.y - 1000) * k})`;

  const T = (cfg.startFrame + f) / 30;
  const talking = cfg.words.some((w) => T >= w.t0 && T <= w.t1);
  const mouth = talking ? 0.25 + 0.75 * Math.abs(Math.sin(f * 1.35)) : 0;
  const blink = (f % 58) < 3 ? 0.1 : 1;
  const annoyed = clamp((f - (wPaying - 2)) / 6) * (1 - clamp((f - wStarted) / 4));
  const proud = clamp((f - (wCountry - 4)) / 6);
  const mood: GMood = { brow: -annoyed + proud * 0.8, mouth, look: [lerp(0, -3, annoyed) + noise1(f * 0.03, 9) * 2, lerp(2, 5, annoyed)], blink, tilt: -annoyed * 4 + proud * 3 + Math.sin(f * 0.07) * 1.2 };

  const waveEnd = Math.max(wGreg + 18, 24);
  const wv = clamp(1 - (f - waveEnd) / 8);
  const hl: Pt = f < waveEnd
    ? [-128 + Math.sin(f * 0.55) * 14, -296 + Math.cos(f * 0.55) * 4]
    : [lerp(-128, -88, 1 - wv), lerp(-296, -132, 1 - wv)];
  const s1 = Math.max(wPaying - 4, waveEnd + 2), s2 = Math.max(wPaying + 8, s1 + 4), s3 = Math.max(wStarted, s2 + 2), s4 = s3 + 6, s5 = s3 + 16, s6 = Math.max(wCountry, s5 + 2);
  const hr: Pt = [
    interpolate(f, [0, s1, s2, s3, s4, s5, s6], [96, 96, 124, 124, 156, 126, 90], { easing: Easing.inOut }),
    interpolate(f, [0, s1, s2, s3, s4, s5, s6], [-128, -128, -208, -208, -278, -252, -134], { easing: Easing.inOut }),
  ];
  const holding = f < s3 + 3;
  const tp = f - (s3 + 3);
  const flagPop = pop(f, Math.max(2, sec(0.2)));

  return (
    <>
      <Camera keys={keys} ease={lin}>
        <GDefs />
        <Sea f={f} far={far} />
        <Land f={f} flagPop={flagPop} />
        <g transform={`translate(${GX} ${GY}) scale(${GS})`}>
          <ellipse cx={10} cy={4} rx={90} ry={21} fill="#1f6e3e" opacity={0.55} />
          <Greg f={f} mood={mood} hl={hl} hr={hr} paper={holding} />
          {tp >= 0 && tp < 52 && (
            <g transform={`translate(${hr[0] - 1.5 * tp} ${hr[1] - 36 - 13 * tp + 0.5 * tp * tp}) rotate(${-12 + tp * 14}) scale(${1 - tp / 200})`} opacity={clamp(1 - (tp - 36) / 14)}>
              <rect x={-30} y={-42} width={60} height={78} rx={5} fill="#fff" stroke="#b9b2a0" strokeWidth={3} />
              <text y={-14} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={19} fill="#e0383c">RENT</text>
              <text y={18} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={20} fill="#2a8a4a">$$$</text>
            </g>
          )}
        </g>
      </Camera>
      <Fore f={f} camX={c.x} />
      <Hud f={f} at={wPop} citizens={f >= wNow ? "77" : "1"} treasury={f >= wNow ? "$178" : "$0"} hot={f >= wNow ? wNow : wPop} />
    </>
  );
};

export const gregMood = (cfg: any, f: number, o: Partial<GMood> = {}): GMood => {
  const T = (cfg.startFrame + f) / 30;
  const talking = cfg.words.some((w: any) => T >= w.t0 && T <= w.t1);
  return { brow: 0, mouth: talking ? 0.25 + 0.75 * Math.abs(Math.sin(f * 1.35)) : 0, look: [noise1(f * 0.03, 9) * 2, 2], blink: (f % 58) < 3 ? 0.1 : 1, tilt: Math.sin(f * 0.07) * 1.2, ...o };
};

/** camera path sampled every 2 frames (smooth punches + handheld sway); use ease=linear */
export const mkKeys = (d: number, base: (g: number) => { x: number; y: number; z: number; r: number }, punches: { at: number; amt: number }[] = []): CamKey[] => {
  const keys: CamKey[] = [];
  for (let g = 0; g <= d + 2; g += 2) {
    const b = base(g);
    let k = 1;
    for (const p of punches) { const t = g - p.at; if (t >= 0) k += p.amt * Math.exp(-t / 6); }
    keys.push({ f: g, x: b.x + noise1(g * 0.04, 5) * 6, y: b.y + noise1(g * 0.05, 6) * 6, z: b.z * k, r: b.r + noise1(g * 0.035, 7) * 0.4 });
  }
  return keys;
};
