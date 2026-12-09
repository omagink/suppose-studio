// MYTH OR TRUE? quick quiz (clay). #1: "lightning never strikes the same place twice" -> MYTH.
// Original code-drawn art only. Flash safety: full-screen flashes only on 3 big strikes, >= 1 s apart; the
// rapid strikes in the answer are small and local (no screen flash).
import React from 'react';
import { useCurrentFrame, clamp, pop, noise1 } from '../engine';
import type { ShotProps } from '../types';
import { wf } from './common';
import { Vig } from './greg4';
import { ClayDefs, G, Blob, RBox, Shd } from './clay';
import { way, lerp } from './clay2';
import { Chip, Stamp, eo } from './sit';

export const INKD = '#2c1838';
export const GROUND = 1640;
export const TIP: [number, number] = [540, 600];
export const BTN_Y = 1290;

export const rnd = (s: number) => { const x = Math.sin(s * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };
type P = [number, number];
const boltPts = (seed: number, x0: number, y0: number, x1: number, y1: number, n = 10): P[] => {
  const pts: P[] = [[x0, y0]];
  for (let i = 1; i < n; i++) { const t = i / n; pts.push([lerp(x0, x1, t) + (rnd(seed + i) - 0.5) * 110 * (1 - t * 0.6), lerp(y0, y1, t) + (rnd(seed + i * 3.3) - 0.5) * 24]); }
  pts.push([x1, y1]); return pts;
};
const pathOf = (pts: P[]) => 'M ' + pts.map((p) => `${p[0].toFixed(1)} ${p[1].toFixed(1)}`).join(' L ');
/** strength of a strike that lands at frame `at` and lasts `len` frames (solid for 3, then fades; no flicker) */
const strike = (f: number, at: number, len = 8) => (f < at || f >= at + len ? 0 : f - at < 3 ? 1 : 1 - (f - at - 2) / (len - 2));

export const Bolt: React.FC<{ seed: number; a: number; to?: P; w?: number }> = ({ seed, a, to = TIP, w = 1 }) => {
  if (a <= 0) return null;
  const x0 = to[0] + (rnd(seed * 7.1) - 0.5) * 300;
  const main = boltPts(seed, x0, 360, to[0], to[1], 8);
  const bi = 3 + Math.floor(rnd(seed + 9) * 3), bp = main[bi];
  const br = boltPts(seed + 50, bp[0], bp[1], bp[0] + (rnd(seed + 7) - 0.5) * 380, bp[1] + 240, 5);
  return (
    <g opacity={a}>
      <path d={pathOf(main)} stroke="#7fa6ff" strokeWidth={40 * w} fill="none" strokeLinejoin="round" filter="url(#softBlur)" opacity={0.9} />
      <path d={pathOf(br)} stroke="#d6e3ff" strokeWidth={6 * w} fill="none" strokeLinejoin="round" strokeLinecap="round" opacity={0.85} />
      <path d={pathOf(main)} stroke="#ffffff" strokeWidth={11 * w} fill="none" strokeLinejoin="round" strokeLinecap="round" />
      <circle cx={to[0]} cy={to[1]} r={50 * w} fill="#d6e3ff" filter="url(#softBlur)" />
      {[0, 1, 2, 3, 4, 5].map((k) => { const an = rnd(seed + k * 11) * Math.PI * 2, r = 40 + rnd(seed + k) * 60 * w; return <circle key={k} cx={to[0] + Math.cos(an) * r} cy={to[1] + Math.sin(an) * r * 0.7} r={6} fill="#ffe9a8" />; })}
    </g>
  );
};

/* ------------------------------------------------------------------ storm set */
export const Sky: React.FC<{ flash: number }> = ({ flash }) => (
  <g>
    <defs>
      <linearGradient id="mtSky" x1="0" y1="0" x2="0" y2="1">
        <stop offset="0" stopColor="#0b0f2e" /><stop offset="0.55" stopColor="#232a68" /><stop offset="1" stopColor="#4b3f80" />
      </linearGradient>
      <radialGradient id="mtMoon"><stop offset="0" stopColor="#9fb4ff" stopOpacity={0.35} /><stop offset="1" stopColor="#9fb4ff" stopOpacity={0} /></radialGradient>
    </defs>
    <rect x={-1600} y={-1400} width={4300} height={3400} fill="url(#mtSky)" />
    <ellipse cx={540} cy={560} rx={700} ry={420} fill="url(#mtMoon)" />
    {flash > 0 && <rect x={-1600} y={-1400} width={4300} height={3400} fill="#c4d2ff" opacity={flash * 0.18} />}
  </g>
);
const CLOUDS: [number, number, number, number][] = [[80, 360, 230, 90], [300, 300, 260, 110], [560, 330, 300, 120], [820, 290, 260, 105], [1030, 360, 230, 95], [180, 440, 200, 70], [700, 440, 240, 80], [440, 230, 230, 90], [940, 450, 190, 70]];
export const Clouds: React.FC<{ f: number; flash: number; glow?: number }> = ({ f, flash, glow = 0 }) => (
  <g>
    {CLOUDS.map(([x, y, rx, ry], i) => {
      const dx = noise1(f * 0.012, 20 + i) * 30;
      return <g key={i}><Blob cx={x + dx} cy={y} rx={rx} ry={ry} c="#4a4878" spec={false} />
        {flash + glow > 0 && <ellipse cx={x + dx} cy={y + ry * 0.35} rx={rx * 0.8} ry={ry * 0.5} fill="#cdd8ff" opacity={clamp(flash * 0.55 + glow * (0.5 + 0.5 * Math.sin(f * 0.7 + i)) * 0.25)} filter="url(#softBlur)" />}</g>;
    })}
  </g>
);
export const City: React.FC = () => (
  <g>
    {[[-120, 1180, 220], [120, 1260, 190], [300, 1330, 130], [790, 1300, 140], [950, 1200, 200], [1160, 1270, 200]].map(([x, t, w], i) => (
      <g key={i}>
        <RBox x={x} y={t} w={w} h={GROUND - t + 20} r={10} c="#2a2c5a" spec={false} />
        {Array.from({ length: Math.floor((GROUND - t - 40) / 52) }, (_, r) => Array.from({ length: Math.floor((w - 30) / 40) }, (_, c) =>
          rnd(i * 100 + r * 13 + c) < 0.35 ? <rect key={`${r}-${c}`} x={x + 22 + c * 40} y={t + 30 + r * 52} width={18} height={26} rx={3} fill="#ffcf6a" opacity={0.75} /> : null))}
      </g>
    ))}
  </g>
);
const TIERS: [number, number, number][] = [[380, 1160, GROUND], [290, 930, 1160], [200, 790, 930], [124, 710, 790]];
/** the tower's clay face: looks up at the clouds, squeezes shut on a strike, then stares wide-eyed */
export const Face: React.FC<{ f: number; hit: number; down?: number }> = ({ f, hit, down = 0 }) => {
  const shut = hit > 0.25, blink = f % 75 < 3, wide = hit > 0 && !shut;
  const look = Math.sin(f * 0.05) * 5;
  return (
    <g>
      {[-46, 46].map((dx) => (
        <g key={dx} transform={`translate(${540 + dx} 846)`}>
          {shut || blink
            ? <path d={dx < 0 ? 'M -24 -10 L 10 0 L -24 10' : 'M 24 -10 L -10 0 L 24 10'} stroke={INKD} strokeWidth={9} fill="none" strokeLinecap="round" strokeLinejoin="round" transform={blink && !shut ? 'scale(1 0.2)' : undefined} />
            : <><ellipse rx={wide ? 30 : 26} ry={wide ? 34 : 29} fill="#fff" /><circle cx={look * (1 - down)} cy={-10 + down * 22} r={wide ? 11 : 13} fill={INKD} /><circle cx={look * (1 - down) + 4} cy={-15 + down * 22} r={4} fill="#fff" /></>}
          <path d={`M -26 ${-44 - (shut ? 0 : 6)} q 26 ${shut ? 10 : -10} 52 0`} stroke={INKD} strokeWidth={8} fill="none" strokeLinecap="round" />
        </g>
      ))}
      <ellipse cx={540} cy={900} rx={shut ? 26 : 16} ry={shut ? 8 : 14} fill={INKD} />
    </g>
  );
};
export const Tower: React.FC<{ f: number; hit: number; down?: number }> = ({ f, hit, down = 0 }) => (
  <g>
    <Shd x={540} y={GROUND + 6} w={300} />
    {TIERS.map(([w, t, b], i) => {
      const cols = Math.floor((w - 36) / 38), rows = Math.floor((b - t - 30) / 50);
      return (
        <g key={i}>
          <RBox x={540 - w / 2} y={t} w={w} h={b - t + 4} r={12} c={i % 2 ? '#8089bd' : '#929bcc'} />
          {i === 2 ? <Face f={f} hit={hit} down={down} /> : Array.from({ length: rows }, (_, r) => Array.from({ length: cols }, (_, c) => {
            const on = rnd(i * 300 + r * 17 + c * 3) < 0.55;
            return <rect key={`${r}-${c}`} x={540 - (cols * 38) / 2 + 10 + c * 38} y={t + 24 + r * 50} width={18} height={28} rx={4} fill={on ? '#ffe27a' : '#3a3f70'} opacity={on ? 0.92 : 1} />;
          }))}
        </g>
      );
    })}
    <rect x={530} y={TIP[1]} width={20} height={712 - TIP[1]} rx={8} fill={G('#c9cfe8')} />
    <circle cx={540} cy={TIP[1]} r={13} fill={G('#e4e8ff')} />
    {hit > 0 && <circle cx={540} cy={TIP[1]} r={36 + hit * 30} fill="#fff6c8" opacity={hit * 0.8} filter="url(#softBlur)" />}
  </g>
);
export const Ground: React.FC = () => (
  <g>
    <rect x={-1600} y={GROUND} width={4300} height={1400} fill="#1b1a3d" />
    <rect x={-1600} y={GROUND} width={4300} height={14} fill="#2e2c5c" />
    <rect x={-1600} y={GROUND + 70} width={4300} height={120} fill="#242347" />
    {Array.from({ length: 14 }, (_, i) => <rect key={i} x={-1600 + i * 320} y={GROUND + 126} width={120} height={8} rx={4} fill="#f4e9b1" opacity={0.35} />)}
  </g>
);
export const Rain: React.FC<{ f: number; a?: number }> = ({ f, a = 1 }) => (
  <g stroke="#b8c6ff" strokeWidth={3} strokeLinecap="round" opacity={0.28 * a}>
    {Array.from({ length: 70 }, (_, i) => {
      const x = rnd(i * 3.7) * 1240 - 80, sp = 46 + rnd(i) * 20, y = ((rnd(i * 9.1) * 2100 + f * sp) % 2100) - 120;
      return <line key={i} x1={x} y1={y} x2={x - 10} y2={y + 46} />;
    })}
  </g>
);
export const Cars: React.FC<{ f: number }> = ({ f }) => (
  <g>
    {[0, 1, 2, 3].map((i) => {
      const dir = i % 2 ? -1 : 1, x = ((i * 520 + f * (9 + i * 2) * dir) % 2600 + 2600) % 2600 - 760, y = GROUND + (dir > 0 ? 150 : 104);
      return <g key={i} transform={`translate(${x} ${y})`}>
        <RBox x={-70} y={-34} w={140} h={44} r={16} c={['#ff6b6b', '#4dabf7', '#ffd43b', '#69db7c'][i]} spec={false} />
        <ellipse cx={dir * 90} cy={-8} rx={70} ry={12} fill="#fff3c4" opacity={0.35} filter="url(#softBlur)" />
        <circle cx={dir * 66} cy={-10} r={7} fill="#fff6d6" /><circle cx={-dir * 66} cy={-10} r={6} fill="#ff4d4d" />
      </g>;
    })}
  </g>
);
export const Storm: React.FC<{ f: number; flash: number; hit: number; glow?: number; down?: number; children?: React.ReactNode; front?: React.ReactNode }> = ({ f, flash, hit, glow = 0, down = 0, children, front }) => (
  <g>
    <Sky flash={flash} />
    <Clouds f={f} flash={flash} glow={glow} />
    {children /* bolts start at the cloud base, drawn in front so they read */}
    <City />
    <Ground />
    <Cars f={f} />
    <Tower f={f} hit={hit} down={down} />
    {front}
  </g>
);

/* ------------------------------------------------------------------ frame + UI */
export const Frame: React.FC<{ f: number; cam: number[][]; lf: number; shake?: number; world: React.ReactNode; ui?: React.ReactNode; rain?: number; flash?: number }> = ({ f, cam, lf, shake = 0, world, ui, rain = 1, flash = 0 }) => {
  const [x, y, z] = way(lf, cam);
  const sx = noise1(f * 0.9, 3) * shake * 18, sy = noise1(f * 0.9, 4) * shake * 18;
  const r = noise1(f * 0.03, 7) * 0.4;
  return (
    <>
      <g transform={`translate(540 960) rotate(${r}) scale(${z}) translate(${-x + sx} ${-y + sy})`}>{world}</g>
      {rain > 0 && <Rain f={f} a={rain} />}
      <Vig a={0.42} />
      <defs>
        <linearGradient id="mtTop" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#07070e" stopOpacity={0.7} /><stop offset="1" stopColor="#07070e" stopOpacity={0} /></linearGradient>
        <linearGradient id="mtBot" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stopColor="#07070e" stopOpacity={0.6} /><stop offset="1" stopColor="#07070e" stopOpacity={0} /></linearGradient>
      </defs>
      <rect x={0} y={0} width={1080} height={330} fill="url(#mtTop)" />
      <rect x={0} y={1360} width={1080} height={560} fill="url(#mtBot)" />
      {flash > 0 && <rect width={1080} height={1920} fill="#dfe7ff" opacity={flash * 0.12} />}
      {ui}
      <ClayDefs />
    </>
  );
};

/** answer button: state 0 = neutral, 1 = winner (grows, check), -1 = loser (fades) */
export const QBtn: React.FC<{ f: number; at: number; x: number; y?: number; label: string; col: string; state?: number; stateAt?: number; pulse?: number }> = ({ f, at, x, y = BTN_Y, label, col, state = 0, stateAt = 0, pulse = 0 }) => {
  if (f < at) return null;
  const st = state ? eo((f - stateAt) / 8) : 0;
  const s = Math.min(pop(f, at), 1.05) * (1 + pulse * 0.05 * Math.max(0, Math.sin((f - at) * 0.21))) * (state > 0 ? 1 + 0.18 * st : state < 0 ? 1 - 0.12 * st : 1);
  const c = state < 0 && st > 0.5 ? '#6b6f8a' : col;
  return (
    <g transform={`translate(${x} ${y}) scale(${s})`} opacity={state < 0 ? 1 - 0.55 * st : 1}>
      <ellipse cx={0} cy={74} rx={150} ry={14} fill="url(#shadowG)" />
      <rect x={-165} y={-62} width={330} height={124} rx={62} fill={G(c)} />
      <rect x={-130} y={-52} width={260} height={12} rx={6} fill="#fff" opacity={0.3} />
      <text y={26} textAnchor="middle" fontFamily="'Anton', sans-serif" fontSize={76} fill="#fff" stroke={INKD} strokeWidth={6} paintOrder="stroke" letterSpacing={3}>{label}</text>
      {state > 0 && st > 0.3 && <g transform={`translate(150 -56) scale(${Math.min(pop(f, stateAt + 3), 1.1)})`}><circle r={40} fill="#22c55e" stroke="#fff" strokeWidth={6} /><path d="M -18 0 L -5 14 L 19 -13" stroke="#fff" strokeWidth={9} fill="none" strokeLinecap="round" strokeLinejoin="round" /></g>}
    </g>
  );
};
export const Ring: React.FC<{ f: number; at: number; n: string; prog: number; hot: number }> = ({ f, at, n, prog, hot }) => {
  if (f < at) return null;
  const R = 82, C = 2 * Math.PI * R, k = 1 + 0.16 * Math.exp(-Math.max(0, f - hot) / 5);
  return (
    <g transform={`translate(540 ${BTN_Y}) scale(${Math.min(pop(f, at), 1.05) * k})`}>
      <circle r={R + 18} fill="#141420" opacity={0.9} />
      <circle r={R} fill="none" stroke="#ffffff" strokeOpacity={0.18} strokeWidth={14} />
      <circle r={R} fill="none" stroke="#ffd84d" strokeWidth={14} strokeLinecap="round" strokeDasharray={`${C * clamp(prog)} ${C}`} transform="rotate(-90)" />
      <text y={36} textAnchor="middle" fontFamily="'Anton', sans-serif" fontSize={104} fill="#fff">{n}</text>
    </g>
  );
};
export const MYTH = '#ef4444', TRUE = '#22a85a';

/* ================================================================== 1. QUESTION (bolt in frame 1) */
export const MtQ: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const wTwice = wf(cfg, 'twice.'), wMyth = wf(cfg, 'Myth'), wTrue = wf(cfg, 'true?');
  const s1 = strike(f, 0, 9), s2 = strike(f, wTwice - 2, 9);
  const flash = Math.max(s1, s2);
  const shake = Math.max(Math.exp(-f / 7), Math.exp(-Math.max(0, f - wTwice + 2) / 6) * (f >= wTwice - 2 ? 0.8 : 0));
  const cam = [[0, 540, 700, 1.85], [16, 540, 760, 1.55], [44, 540, 1040, 1.0], [d, 540, 1040, 1.05]];
  return <Frame f={f} lf={f} cam={cam} shake={shake} flash={flash}
    world={<Storm f={f} flash={flash} hit={flash}><Bolt seed={3} a={s1} w={1.2} /><Bolt seed={17} a={s2} w={1.1} /></Storm>}
    ui={<>
      <Chip f={f} at={10} until={wTwice - 3} text="NEVER STRIKES TWICE?" y={470} size={56} />
      <Chip f={f} at={wTwice + 9} text="NEVER STRIKES TWICE?" y={470} size={56} />
      <QBtn f={f} at={wMyth} x={250} label="MYTH" col={MYTH} />
      <QBtn f={f} at={wTrue} x={830} label="TRUE" col={TRUE} />
    </>} />;
};

/* ================================================================== 2. COUNTDOWN */
export const MtT: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const w3 = wf(cfg, 'Three.'), w2 = wf(cfg, 'Two.'), w1 = wf(cfg, 'One.');
  const n = f >= w1 ? '1' : f >= w2 ? '2' : '3';
  const prog = 1 - clamp((f - w3) / Math.max(1, d - w3));
  const hot = f >= w1 ? w1 : f >= w2 ? w2 : w3;
  const cam = [[0, 540, 1040, 1.05], [d, 540, 860, 1.3]];
  return <Frame f={f} lf={f} cam={cam} shake={0.12}
    world={<Storm f={f} flash={0} hit={0} glow={0.6 + 0.4 * clamp(f / d)} />}
    ui={<>
      <Chip f={f} at={0} text="NEVER STRIKES TWICE?" y={470} size={56} />
      <QBtn f={f} at={-30} x={250} label="MYTH" col={MYTH} pulse={1} />
      <QBtn f={f} at={-30} x={830} label="TRUE" col={TRUE} pulse={1} />
      <Ring f={f} at={0} n={n} prog={prog} hot={hot} />
    </>} />;
};

/* ================================================================== 3. ANSWER: MYTH + strike counter */
export const MtA: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const wMyth = wf(cfg, 'Myth!'), wEmp = wf(cfg, 'Empire'), wYear = wf(cfg, 'year.');
  const s0 = strike(f, 0, 9);
  // small local strikes every 12 frames after "Empire" (no screen flash)
  const ks = Array.from({ length: Math.max(0, Math.floor((d - wEmp) / 12) + 1) }, (_, k) => wEmp + 4 + k * 12);
  const small = ks.map((t, k) => ({ k, a: strike(f, t, 6) }));
  const hit = Math.max(s0, ...small.map((s) => s.a * 0.8));
  const n = f < wEmp ? 1 : Math.min(20, 1 + Math.floor(19 * clamp((f - wEmp) / Math.max(1, wYear - wEmp))));
  const shake = Math.exp(-f / 7) + small.reduce((m, s) => Math.max(m, s.a * 0.25), 0);
  const cam = f < wEmp ? [[0, 540, 860, 1.3], [wEmp, 540, 880, 1.36]] : [[0, 540, 820, 1.55], [d - wEmp, 540, 760, 1.75]];
  return <Frame f={f} lf={f < wEmp ? f : f - wEmp} cam={cam} shake={shake} flash={s0}
    world={<Storm f={f} flash={s0} hit={hit} glow={0.3}><Bolt seed={29} a={s0} w={1.2} />{small.map((s) => <Bolt key={s.k} seed={41 + s.k * 13} a={s.a} w={0.8} />)}</Storm>}
    ui={<>
      <Stamp f={f} at={wMyth} until={wEmp} text="MYTH" col={MYTH} y={860} size={150} />
      {f < wEmp && <><QBtn f={f} at={-30} x={250} label="MYTH" col={MYTH} state={1} stateAt={wMyth} /><QBtn f={f} at={-30} x={830} label="TRUE" col={TRUE} state={-1} stateAt={wMyth} /></>}
      {f >= wEmp && f < wYear && <Chip f={f} at={wEmp} text={`SAME BUILDING: STRIKE #${n}`} y={1290} col="#141420" size={52} />}
      <Chip f={f} at={wYear} text="20+ STRIKES A YEAR" y={1290} col={MYTH} size={60} />
    </>} />;
};

/* ================================================================== 4. NEXT QUESTION: goldfish */
export const Fish: React.FC<{ f: number; x: number; y: number; dir: number }> = ({ f, x, y, dir }) => {
  const wag = Math.sin(f * 0.45) * 14;
  return (
    <g transform={`translate(${x} ${y}) scale(${dir} 1)`}>
      <path d={`M -70 0 L -150 ${-58 + wag} Q -128 0 -150 ${58 + wag} Z`} fill={G('#ff7a1a')} />
      <path d="M -10 -50 Q 20 -96 50 -48 Z" fill={G('#ff7a1a')} />
      <Blob cx={0} cy={0} rx={96} ry={64} c="#ff8c2b" />
      <path d={`M -6 20 Q 8 ${44 + wag * 0.5} 26 22`} fill={G('#ff7a1a')} />
      <circle cx={46} cy={-14} r={22} fill="#fff" /><circle cx={52} cy={-12} r={11} fill={INKD} /><circle cx={56} cy={-17} r={4} fill="#fff" />
      <ellipse cx={88} cy={14} rx={8} ry={10} fill="#c2410c" />
    </g>
  );
};
export const Bowl: React.FC<{ f: number }> = ({ f }) => {
  const cx = 540, cy = 990, R = 270, wl = cy - R * 0.62;
  const fx = cx + Math.sin(f * 0.045) * 120, fy = cy + 30 + Math.sin(f * 0.09) * 36, dir = Math.cos(f * 0.045) >= 0 ? 1 : -1;
  return (
    <g>
      <defs><clipPath id="mtWater"><rect x={cx - R} y={wl} width={2 * R} height={2 * R} /></clipPath><clipPath id="mtBowl"><circle cx={cx} cy={cy} r={R} /></clipPath></defs>
      <Shd x={cx} y={cy + R + 6} w={230} />
      <g clipPath="url(#mtBowl)">
        <circle cx={cx} cy={cy} r={R} fill="#cfefff" opacity={0.18} />
        <g clipPath="url(#mtWater)">
          <rect x={cx - R} y={wl} width={2 * R} height={2 * R} fill="#4cc3f0" opacity={0.55} />
          <ellipse cx={cx} cy={cy + R - 10} rx={R} ry={60} fill={G('#c9a27a')} />
          {[[-120, 0], [-60, 1], [110, 2]].map(([dx, i]) => <path key={i} d={`M ${cx + dx} ${cy + R - 40} q ${Math.sin(f * 0.06 + i) * 14} -70 0 -150`} stroke="#2fa45a" strokeWidth={22} fill="none" strokeLinecap="round" />)}
          <Fish f={f} x={fx} y={fy} dir={dir} />
          {[0, 1, 2, 3].map((k) => { const t = ((f * 0.02 + k * 0.25) % 1); return <circle key={k} cx={fx + dir * 100 + Math.sin(t * 9 + k) * 8} cy={fy - t * (fy - wl)} r={7 + k * 2} fill="none" stroke="#fff" strokeWidth={4} opacity={0.75 * (1 - t)} />; })}
        </g>
        <ellipse cx={cx} cy={wl} rx={R * 0.79} ry={18} fill="#9fe3ff" opacity={0.6} />
      </g>
      <circle cx={cx} cy={cy} r={R} fill="none" stroke="#ffffff" strokeOpacity={0.55} strokeWidth={10} />
      <path d={`M ${cx - R * 0.72} ${cy - R * 0.3} A ${R * 0.8} ${R * 0.8} 0 0 1 ${cx - R * 0.2} ${cy - R * 0.78}`} stroke="#fff" strokeWidth={14} strokeLinecap="round" fill="none" opacity={0.55} />
      <ellipse cx={cx} cy={cy - R * 0.72} rx={R * 0.62} ry={22} fill="none" stroke="#fff" strokeOpacity={0.6} strokeWidth={8} />
    </g>
  );
};
export const Room: React.FC<{ f: number }> = ({ f }) => (
  <g>
    <defs><linearGradient id="mtWall" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#173a4a" /><stop offset="1" stopColor="#2f6476" /></linearGradient></defs>
    <rect x={-1600} y={-1400} width={4300} height={3400} fill="url(#mtWall)" />
    <ellipse cx={540} cy={900} rx={560} ry={520} fill="url(#glowG)" opacity={0.7} />
    <RBox x={-200} y={1262} w={1480} h={90} r={20} c="#b07a4f" />
    <rect x={-200} y={1352} width={1480} height={900} fill="#5c3b2a" />
    <Bowl f={f} />
  </g>
);
export const MtN: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const wGold = wf(cfg, 'Goldfish'), wSec = wf(cfg, 'seconds.'), wCom = wf(cfg, 'Comment'), wAns = wf(cfg, 'Answer');
  const wEnd = Math.round(cfg.words[cfg.words.length - 1].t1 * 30) - cfg.startFrame + 4;
  const cam = [[0, 540, 960, 1.45], [12, 540, 1000, 1.12], [d, 540, 1000, 1.2]];
  const bounce = f >= wSec ? Math.exp(-(f - wSec) / 8) : 0;
  return <Frame f={f} lf={f} cam={cam} shake={bounce * 0.3} rain={0}
    world={<Room f={f} />}
    ui={<>
      <Chip f={f} at={0} until={wGold} text="NEXT ONE" y={450} col="#141420" size={62} />
      <Chip f={f} at={wGold} until={wEnd} text="3-SECOND MEMORY?" y={450} col="#141420" size={60} />
      {f >= wCom && <Chip f={f} at={wAns} until={wEnd} text="ANSWER TOMORROW" y={556} col={MYTH} size={46} />}
      <Stamp f={f} at={wEnd} text="SEND TO A BELIEVER" col="#e0306a" y={520} size={74} rot={-5} />
      <QBtn f={f} at={wCom} x={250} y={1330} label="MYTH" col={MYTH} pulse={1} />
      <QBtn f={f} at={wCom + 4} x={830} y={1330} label="TRUE" col={TRUE} pulse={1} />
    </>} />;
};
