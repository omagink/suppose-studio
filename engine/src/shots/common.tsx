import React from 'react';
import { rand, interpolate, Easing } from '../engine';
import { INK, W, H, FONT, FONT_HEAD, C } from '../theme';
import type { TimelineBeat } from '../types';
import { mixColor } from '../components/Scenery';

export const GROUND = 1250;
export const FPS = 30;
/** Hip height that puts straight legs on the ground for scale s. */
export const hipY = (s: number, ground = GROUND) => ground - 158 * s;

const norm = (w: string) => w.toLowerCase().replace(/[^a-z0-9']/g, '');
/** Local frame (within the beat) at which a spoken word starts – lets visuals hit exact words. */
export const wf = (cfg: TimelineBeat, word: string, nth = 0): number => {
  const m = cfg.words.filter((x) => norm(x.w) === norm(word));
  const w = m[nth] ?? cfg.words[Math.min(nth, cfg.words.length - 1)];
  return Math.round(w.t0 * FPS - cfg.startFrame);
};

export const ease = Easing;
export const seg = (f: number, a: number, b: number, e: (t: number) => number = Easing.inOut) => interpolate(f, [a, b], [0, 1], { easing: e });

export const Shadow: React.FC<{ x: number; y?: number; w?: number }> = ({ x, y = GROUND + 6, w = 90 }) => <ellipse cx={x} cy={y} rx={w} ry={w * 0.12} fill="#000" opacity={0.18} />;

export const Bedroom: React.FC<{ f: number; beam?: number; dark?: number }> = ({ f, beam = 1, dark = 0 }) => (
  <g>
    <defs>
      <linearGradient id="wall" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#ffd9b0" /><stop offset="1" stopColor="#ffb98a" /></linearGradient>
      <linearGradient id="beam" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stopColor="#fff6b0" stopOpacity={0.8} /><stop offset="1" stopColor="#fff6b0" stopOpacity={0} /></linearGradient>
    </defs>
    <rect x={-300} y={-300} width={W + 600} height={1700} fill="url(#wall)" />
    <rect x={-300} y={930} width={W + 600} height={360} fill="#f6a97b" />
    <rect x={-300} y={922} width={W + 600} height={16} fill="#fff4e0" stroke={INK} strokeWidth={4} />
    <rect x={-300} y={1275} width={W + 600} height={H} fill="#c98b57" />
    {Array.from({ length: 6 }, (_, i) => <line key={i} x1={-300} y1={1330 + i * 120} x2={W + 300} y2={1330 + i * 120} stroke="#a8734a" strokeWidth={5} />)}
    <rect x={-300} y={1268} width={W + 600} height={14} fill="#fff4e0" stroke={INK} strokeWidth={4} />
    {/* window + sun beam */}
    <g transform="translate(780 430)">
      <rect x={-150} y={-12} width={300} height={400} rx={14} fill="#f4ead6" stroke={INK} strokeWidth={6} />
      <rect x={-136} y={0} width={272} height={376} fill="#9fe0ff" stroke={INK} strokeWidth={5} />
      <circle cx={-50} cy={90} r={38} fill="#ffd84d" />
      <path d="M -136 250 Q -60 200 10 250 T 136 230 V 376 H -136 Z" fill="#8fd18f" />
      <path d="M 0 0 V 376 M -136 188 H 136" stroke={INK} strokeWidth={6} />
      <path d="M -200 30 Q -170 200 -190 400 L -150 400 Q -140 200 -150 30 Z" fill="#ff8fa3" stroke={INK} strokeWidth={5} />
      <path d="M 200 30 Q 170 200 190 400 L 150 400 Q 140 200 150 30 Z" fill="#ff8fa3" stroke={INK} strokeWidth={5} />
    </g>
    <path d="M 690 450 L 860 450 L 420 1230 L 150 1230 Z" fill="url(#beam)" opacity={0.38 * beam} />
    {/* picture frame */}
    <g transform="translate(220 560)"><rect x={-90} y={-70} width={180} height={140} rx={8} fill="#fff" stroke={INK} strokeWidth={6} /><circle r={36} fill="#ffd84d" stroke={INK} strokeWidth={4} /><circle cx={-12} cy={-8} r={4} fill={INK} /><circle cx={12} cy={-8} r={4} fill={INK} /><path d="M -14 10 Q 0 22 14 10" stroke={INK} strokeWidth={4} fill="none" strokeLinecap="round" /></g>
    {/* rug */}
    <ellipse cx={560} cy={1500} rx={520} ry={120} fill="#7aa7ff" opacity={0.55} stroke={INK} strokeWidth={5} />
    {dark > 0 && <rect x={-300} y={-300} width={W + 600} height={1700} fill="#0a1030" opacity={dark} />}
  </g>
);

export const Nightstand: React.FC<{ x: number; y: number }> = ({ x, y }) => (
  <g transform={`translate(${x} ${y})`}>
    <rect x={-80} y={0} width={160} height={150} rx={10} fill="#a8734a" stroke={INK} strokeWidth={6} />
    <rect x={-80} y={0} width={160} height={22} rx={8} fill="#c98b57" stroke={INK} strokeWidth={6} />
    <rect x={-56} y={42} width={112} height={44} rx={6} fill="#8a5a3a" stroke={INK} strokeWidth={5} /><circle cx={0} cy={64} r={7} fill="#ffd166" stroke={INK} strokeWidth={3} />
    <rect x={-56} y={96} width={112} height={44} rx={6} fill="#8a5a3a" stroke={INK} strokeWidth={5} /><circle cx={0} cy={118} r={7} fill="#ffd166" stroke={INK} strokeWidth={3} />
  </g>
);

export const Rain: React.FC<{ f: number; amt?: number }> = ({ f, amt = 1 }) => (
  <g stroke="#cfe6ff" strokeWidth={4} strokeLinecap="round" opacity={0.75 * amt}>
    {Array.from({ length: Math.round(70 * amt) }, (_, i) => {
      const x = (rand(i * 3) * (W + 300) - 100 + f * 8) % (W + 200), y = ((rand(i * 7) * H + f * 46 + i * 31) % (H + 100)) - 50;
      return <line key={i} x1={x} y1={y} x2={x - 12} y2={y + 38} />;
    })}
  </g>
);

export const SpeedLines: React.FC<{ f: number; o?: number }> = ({ f, o = 0.5 }) => (
  <g stroke="#fff" strokeWidth={5} strokeLinecap="round" opacity={o}>
    {Array.from({ length: 12 }, (_, i) => {
      const y = 200 + rand(i + 4) * 1000, len = 160 + rand(i * 3) * 260, x = ((rand(i * 5) * 1600 - f * 90 * (0.6 + rand(i))) % 1500 + 1500) % 1500 - 200;
      return <line key={i} x1={x} y1={y} x2={x + len} y2={y} />;
    })}
  </g>
);

/** Rolling hills + horizon strip for outdoor night/day scenes. */
export const Hills: React.FC<{ y: number; c1?: string; c2?: string; vines?: number }> = ({ y, c1 = '#7bd88f', c2 = '#4fb36e' }) => (
  <g>
    <path d={`M -100 ${y} Q 250 ${y - 160} 560 ${y - 40} T 1200 ${y - 90} V 2800 H -100 Z`} fill={c2} />
    <path d={`M -100 ${y + 70} Q 300 ${y - 70} 640 ${y + 30} T 1200 ${y} V 2800 H -100 Z`} fill={c1} />
  </g>
);

export const ShopFront: React.FC<{ x: number; y: number; w?: number; h?: number; color: string; label: string; open?: boolean }> = ({ x, y, w = 340, h = 420, color, label }) => (
  <g transform={`translate(${x} ${y})`}>
    <rect x={0} y={-h} width={w} height={h} rx={6} fill={color} stroke={INK} strokeWidth={6} />
    <rect x={20} y={-h + 20} width={w - 40} height={70} rx={10} fill="#fff" stroke={INK} strokeWidth={5} />
    <text x={w / 2} y={-h + 72} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={44} fill={INK}>{label}</text>
    <path d={`M 4 ${-h + 130} h ${w - 8} l 20 40 h ${-(w + 32)} z`} fill="#ff4d5e" stroke={INK} strokeWidth={5} strokeLinejoin="round" />
    {Array.from({ length: 6 }, (_, i) => <path key={i} d={`M ${4 + i * ((w - 8) / 6)} ${-h + 130} l ${-10 + 0} 40 h ${(w + 32) / 6} z`} fill={i % 2 ? '#fff' : '#ff4d5e'} opacity={i % 2 ? 0.9 : 0} />)}
    <rect x={30} y={-h + 190} width={w - 60} height={h - 190} rx={8} fill="#cfeeff" stroke={INK} strokeWidth={5} />
    <rect x={w / 2 - 36} y={-110} width={72} height={110} rx={8} fill="#6d4f35" stroke={INK} strokeWidth={5} />
    <circle cx={w / 2 + 22} cy={-54} r={5} fill="#ffd166" />
    <g transform={`translate(${w / 2} ${-h + 150})`}><rect x={-40} y={-14} width={80} height={30} rx={15} fill="#4cd964" stroke={INK} strokeWidth={4} /><text y={7} textAnchor="middle" fontFamily={FONT} fontWeight={700} fontSize={22} fill={INK}>OPEN</text></g>
  </g>
);

export const Bunting: React.FC<{ y: number; f: number; n?: number }> = ({ y, f, n = 9 }) => (
  <g>
    <path d={`M -20 ${y} Q 540 ${y + 140} 1100 ${y}`} stroke={INK} strokeWidth={5} fill="none" />
    {Array.from({ length: n }, (_, i) => {
      const t = (i + 0.5) / n, x = -20 + 1120 * t, yy = y + 140 * 2 * t * (1 - t) * 1.0 + 0;
      return <path key={i} d={`M ${x - 28} ${yy} L ${x + 28} ${yy} L ${x} ${yy + 64 + Math.sin(f * 0.3 + i) * 6} Z`} fill={['#ff4d5e', '#ffd84d', '#4cd964', '#5ac8fa', '#a78bfa'][i % 5]} stroke={INK} strokeWidth={4} strokeLinejoin="round" />;
    })}
  </g>
);

export const Balloon: React.FC<{ x: number; y: number; color: string; s?: number }> = ({ x, y, color, s = 1 }) => (
  <g transform={`translate(${x} ${y}) scale(${s})`}><path d="M 0 0 Q -4 40 6 90" stroke={INK} strokeWidth={4} fill="none" /><ellipse cx={0} cy={-46} rx={38} ry={48} fill={color} stroke={INK} strokeWidth={5} /><ellipse cx={-12} cy={-62} rx={8} ry={14} fill="#fff" opacity={0.55} /><path d="M -6 2 h 12 l -6 -10 z" fill={color} stroke={INK} strokeWidth={3} /></g>
);

export const Flower: React.FC<{ x: number; y: number; color: string; s?: number }> = ({ x, y, color, s = 1 }) => (
  <g transform={`translate(${x} ${y}) scale(${s})`}><path d="M 0 0 V -56" stroke={C.leafDark} strokeWidth={6} /><g transform="translate(0 -62)">{[0, 72, 144, 216, 288].map((a) => <circle key={a} cx={Math.cos((a * Math.PI) / 180) * 15} cy={Math.sin((a * Math.PI) / 180) * 15} r={11} fill={color} stroke={INK} strokeWidth={3} />)}<circle r={9} fill="#ffd84d" stroke={INK} strokeWidth={3} /></g></g>
);

export { mixColor };

import { Sky, Skyline, Street, Cloud, Stars, Lit } from '../components/Scenery';
export const STREET = 1230;
/** Whole city backdrop (sky + two skyline layers + street) driven by simple knobs. */
export const CityBG: React.FC<{
  f: number; tod?: number; scroll?: number; vines?: number; broken?: number; dim?: number; lit?: Lit; cracks?: number; id?: string; cloudSpeed?: number; camX?: number; roadColor?: string;
}> = ({ f, tod = 0, scroll = 0, vines = 0, broken = 0, dim = 0, lit, cracks = 0, id = 'bgsky', cloudSpeed = 0.6, camX = 540, roadColor }) => {
  const night = clamp01(tod - 1);
  const cloudCol = tod > 1 ? '#6a73b0' : tod > 0.5 ? '#ffd9c2' : '#fff';
  return (
    <g>
      <Sky tod={tod} id={id} />
      {night > 0 && <Stars n={80} seed={5} frame={f} o={night} h={900} />}
      <g transform={`translate(${(camX - 540) * 0.7} 0)`}>
        <Cloud x={((120 + f * cloudSpeed) % 1400) - 150} y={430} s={1.3} color={cloudCol} o={0.9 - night * 0.5} />
        <Cloud x={((760 + f * cloudSpeed * 0.6) % 1400) - 150} y={330} s={1.0} color={cloudCol} o={0.9 - night * 0.5} />
        <Skyline scroll={scroll} parallax={0.5} baseY={STREET - 40} seed={11} scale={0.7} palette={['#a8c4f0', '#c3b4f0', '#a8e0d6', '#f0c4d0']} dim={Math.max(dim, night * 0.55) + 0.1} outline={false} vines={vines * 0.6} lit={lit} />
      </g>
      <g transform={`translate(${(camX - 540) * 0.2} 0)`}>
        <Skyline scroll={scroll} parallax={1} baseY={STREET} seed={4} dim={Math.max(dim, night * 0.5)} vines={vines} broken={broken} lit={lit} frame={f} />
      </g>
      <Street y={STREET} scroll={scroll} tint="#0a1030" tintO={night * 0.45 + dim * 0.2} cracks={cracks} roadColor={roadColor} />
    </g>
  );
};
const clamp01 = (v: number) => Math.min(1, Math.max(0, v));
