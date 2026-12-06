// Screen-space overlays: animated subtitles, chapter cards, brand bug, progress bar.
import React from 'react';
import { useCurrentFrame, useVideoConfig, spring, interpolate, Easing, pop } from '../engine';
import { INK, W, H, FONT, FONT_HEAD } from '../theme';

export type Word = { w: string; t0: number; t1: number };
export type Chunk = { from: number; to: number }; // word index range [from, to]

export const Subtitles: React.FC<{ words: Word[]; chunks: Chunk[]; y?: number }> = ({ words, chunks, y = 1480 }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const t = frame / fps;
  let ci = -1;
  for (let i = 0; i < chunks.length; i++) {
    const c = chunks[i];
    const start = words[c.from].t0 - 0.04;
    const next = chunks[i + 1] ? words[chunks[i + 1].from].t0 - 0.04 : Infinity;
    const end = Math.min(next, words[c.to].t1 + 0.35);
    if (t >= start && t < end) { ci = i; break; }
  }
  if (ci < 0) return null;
  const c = chunks[ci];
  const ws = words.slice(c.from, c.to + 1);
  const text = ws.map((x) => x.w).join(' ');
  const size = text.length > 26 ? 74 : text.length > 19 ? 84 : 96;
  const since = (t - (ws[0].t0 - 0.04)) * fps;
  const sc = 0.78 + 0.22 * Math.min(1.12, spring({ frame: since, fps, config: { damping: 8, stiffness: 220, mass: 0.6 } }));
  const op = interpolate(since, [0, 2.5], [0, 1], { extrapolateRight: 'clamp' });
  let active = 0;
  ws.forEach((x, i) => { if (t >= x.t0 - 0.02) active = i; });
  const spans = (stroke: boolean) =>
    ws.map((x, i) => (
      <tspan key={i} fill={stroke ? INK : i === active ? '#ffe14d' : '#ffffff'} stroke={stroke ? INK : 'none'} strokeWidth={stroke ? 20 : 0}>
        {x.w}{i < ws.length - 1 ? ' ' : ''}
      </tspan>
    ));
  const common = { x: 0, y: 0, textAnchor: 'middle' as const, fontFamily: FONT, fontWeight: 700, fontSize: size, strokeLinejoin: 'round' as const };
  return (
    <g transform={`translate(${W / 2} ${y}) scale(${sc})`} opacity={op}>
      <text {...common} xmlSpace="preserve" stroke={INK} strokeWidth={20}>{spans(true)}</text>
      <text {...common} xmlSpace="preserve">{spans(false)}</text>
    </g>
  );
};

export const ChapterCard: React.FC<{ label: string; sub?: string; color?: string }> = ({ label, sub, color = '#ffd84d' }) => {
  const f = useCurrentFrame();
  const { fps } = useVideoConfig();
  const inP = spring({ frame: f, fps, config: { damping: 11, stiffness: 190, mass: 0.7 } });
  const out = interpolate(f, [46, 62], [0, 1], { easing: Easing.in });
  if (f > 64) return null;
  const sc = 1.9 - 0.9 * inP;
  const y = 560 - out * 520;
  return (
    <g transform={`translate(${W / 2} ${y}) rotate(${-4 + out * -6}) scale(${sc})`} opacity={Math.min(1, inP * 3) * (1 - out)}>
      <rect x={-380} y={-96} width={760} height={192} rx={34} fill={INK} transform="translate(10 12)" />
      <rect x={-380} y={-96} width={760} height={192} rx={34} fill={color} stroke={INK} strokeWidth={9} />
      <text x={0} y={sub ? 22 : 46} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={sub ? 124 : 140} fill={INK} letterSpacing={3}>{label}</text>
      {sub && <text x={0} y={72} textAnchor="middle" fontFamily={FONT} fontWeight={700} fontSize={36} fill={INK}>{sub}</text>}
    </g>
  );
};

const BADGES = {
  fact: { text: 'SCIENCE-BACKED', bg: '#3ddc84', icon: 'check' },
  guess: { text: 'EDUCATED GUESS', bg: '#ffb020', icon: 'q' },
  joke: { text: 'TOTALLY MADE UP', bg: '#ff7ab8', icon: 'star' },
} as const;
export type BadgeKind = keyof typeof BADGES;

export const Badge: React.FC<{ kind: BadgeKind; delay?: number }> = ({ kind, delay = 20 }) => {
  const f = useCurrentFrame();
  const { fps } = useVideoConfig();
  const b = BADGES[kind];
  const p = spring({ frame: f, fps, delay, config: { damping: 12, stiffness: 160, mass: 0.8 } });
  if (p <= 0.001) return null;
  const w = 120 + b.text.length * 22.5;
  return (
    <g transform={`translate(${W / 2} 330) scale(${p})`} opacity={Math.min(1, p * 2)}>
      <rect x={-w / 2} y={-40} width={w} height={80} rx={40} fill={INK} transform="translate(5 6)" />
      <rect x={-w / 2} y={-40} width={w} height={80} rx={40} fill={b.bg} stroke={INK} strokeWidth={6} />
      <g transform={`translate(${-w / 2 + 40} 0)`}>
        <circle r={22} fill="#fff" stroke={INK} strokeWidth={4} />
        {b.icon === 'check' && <path d="M -10 1 L -3 9 L 11 -8" stroke={INK} strokeWidth={6} fill="none" strokeLinecap="round" strokeLinejoin="round" />}
        {b.icon === 'q' && <text y={12} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={34} fill={INK}>?</text>}
        {b.icon === 'star' && <path d="M 0 -13 L 4 -4 L 14 -4 L 6 3 L 9 13 L 0 7 L -9 13 L -6 3 L -14 -4 L -4 -4 Z" fill="#ffd84d" stroke={INK} strokeWidth={3} strokeLinejoin="round" />}
      </g>
      <text x={36} y={13} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={32} fill={INK} letterSpacing={1}>{b.text}</text>
    </g>
  );
};

/** Chapter pill (top) so viewers always know the "when". */
export const ChapterPill: React.FC<{ label: string }> = ({ label }) => {
  const f = useCurrentFrame();
  const { fps } = useVideoConfig();
  const p = spring({ frame: f, fps, delay: 50, config: { damping: 14, stiffness: 140 } });
  const w = 60 + label.length * 26;
  return (
    <g transform={`translate(${W / 2} 244) scale(${Math.min(1, p)})`} opacity={Math.min(1, p * 2)}>
      <rect x={-w / 2} y={-34} width={w} height={68} rx={34} fill="#fff" stroke={INK} strokeWidth={6} />
      <text x={0} y={13} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={38} fill={INK} letterSpacing={2}>{label}</text>
    </g>
  );
};

export const Bug: React.FC<{ title: string; size?: number; y?: number }> = ({ title, size = 72, y = 150 }) => (
  <g transform={`translate(540 ${y})`} opacity={1}>
    <text x={0} y={0} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={size} fill="#ffe14d" stroke={INK} strokeWidth={size * 0.22} strokeLinejoin="round" letterSpacing={size * 0.07}>{title}</text>
    <text x={0} y={0} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={size} fill="#ffe14d" letterSpacing={size * 0.07}>{title}</text>
  </g>
);

export const Progress: React.FC<{ total: number }> = ({ total }) => {
  const f = useCurrentFrame();
  return <g><rect x={0} y={0} width={W} height={12} fill="#000" opacity={0.25} /><rect x={0} y={0} width={(W * f) / total} height={12} fill="#ffd84d" /></g>;
};

export const Vignette: React.FC<{ o?: number }> = ({ o = 0.32 }) => (
  <g>
    <defs><radialGradient id="vig" cx="0.5" cy="0.5" r="0.75"><stop offset="0.6" stopColor="#000" stopOpacity={0} /><stop offset="1" stopColor="#000" stopOpacity={o} /></radialGradient></defs>
    <rect x={0} y={0} width={W} height={H} fill="url(#vig)" />
  </g>
);

export { pop };

/** Money HUD: counts from `from` to `to` at local frame `at` (red flash + floating "-$N"). */
export const Wallet: React.FC<{ from: number; to: number; at: number }> = ({ from, to, at }) => {
  const f = useCurrentFrame();
  const { fps } = useVideoConfig();
  const enter = spring({ frame: f, fps, delay: 2, config: { damping: 12, stiffness: 160, mass: 0.8 } });
  const t = Math.min(1, Math.max(0, (f - at) / 9));
  const val = Math.round(from + (to - from) * t);
  const hit = to !== from && f >= at && f < at + 20;
  const shake = hit ? Math.sin(f * 2.4) * 7 : 0;
  const delta = to - from;
  return (
    <g transform={`translate(${W / 2 + shake} 292) scale(${enter})`}>
      <rect x={-175} y={-44} width={350} height={88} rx={44} fill={INK} transform="translate(5 6)" />
      <rect x={-175} y={-44} width={350} height={88} rx={44} fill={hit ? '#ff6b7a' : val <= 100 ? '#ffd0d0' : '#c9f7d9'} stroke={INK} strokeWidth={6} />
      <g transform="translate(-120 0)"><rect x={-30} y={-20} width={60} height={40} rx={7} fill="#5fd38d" stroke={INK} strokeWidth={4} /><circle r={10} fill="#b6f2cf" stroke={INK} strokeWidth={3} /></g>
      <text x={30} y={20} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={58} fill={INK}>${val}</text>
      {hit && delta !== 0 && <text x={0} y={-60 - (f - at) * 1.6} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={46} fill="#ff3b4e" stroke={INK} strokeWidth={8} paintOrder="stroke" opacity={1 - (f - at) / 20}>{delta < 0 ? '-' : '+'}${Math.abs(delta)}</text>}
    </g>
  );
};

/** Percentage meter HUD (e.g. AWKWARD LEVEL). Fills from `from` to `to` at local frame `at`. */
export const Meter: React.FC<{ label: string; from: number; to: number; at: number }> = ({ label, from, to, at }) => {
  const f = useCurrentFrame();
  const { fps } = useVideoConfig();
  const enter = spring({ frame: f, fps, delay: 2, config: { damping: 12, stiffness: 160, mass: 0.8 } });
  const t = Math.min(1, Math.max(0, (f - at) / 14));
  const v = from + (to - from) * t;
  const hit = to > from && f >= at && f < at + 16;
  const shake = hit ? Math.sin(f * 2.6) * 6 : 0;
  const col = v < 40 ? '#5fd38d' : v < 75 ? '#ffd84d' : '#ff4d5e';
  return (
    <g transform={`translate(${W / 2 + shake} 292) scale(${enter})`}>
      <rect x={-250} y={-46} width={500} height={92} rx={46} fill={INK} transform="translate(5 6)" />
      <rect x={-250} y={-46} width={500} height={92} rx={46} fill="#fff" stroke={INK} strokeWidth={6} />
      <text x={0} y={-8} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={30} fill={INK} letterSpacing={3}>{label} · {Math.round(v)}%</text>
      <rect x={-210} y={6} width={420} height={28} rx={14} fill="#e5e5ef" stroke={INK} strokeWidth={4} />
      <rect x={-208} y={8} width={Math.max(10, 416 * v / 100)} height={24} rx={12} fill={col} />
      <text x={226} y={26} textAnchor="end" fontFamily={FONT_HEAD} fontWeight={800} fontSize={0} fill={INK}></text>
    </g>
  );
};
