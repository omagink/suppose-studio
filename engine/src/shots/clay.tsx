// CLAY kit: clay-shaded shapes, characters (Dev, Kayla, Mason, Tori, new roommate), face, IK arms, walk cycle. Original art only.
import React from 'react';
import { clamp, noise1 } from '../engine';

/* ------------------------------------------------------------------ colour helpers + gradient registry */
const h2r = (h: string): [number, number, number] => { const n = parseInt(h.slice(1), 16); return [(n >> 16) & 255, (n >> 8) & 255, n & 255]; };
export const mix = (a: string, b: string, t: number) => { const A = h2r(a), B = h2r(b); const c = A.map((v, i) => Math.round(v + (B[i] - v) * t)); return '#' + c.map((v) => v.toString(16).padStart(2, '0')).join(''); };
export const lite = (h: string, t = 0.3) => mix(h, '#fff4e6', t);
export const dk = (h: string, t = 0.3) => mix(h, '#3a1840', t);
const USED = new Set<string>();
/** radial clay gradient for a fill colour (light upper-left, dark rim) */
export const G = (h: string) => { USED.add(h); return `url(#cg${h.slice(1)})`; };
export const ClayDefs: React.FC = () => (
  <defs>
    {[...USED].map((h) => (
      <radialGradient key={h} id={`cg${h.slice(1)}`} cx="0.34" cy="0.26" r="1">
        <stop offset="0" stopColor={lite(h, 0.3)} /><stop offset="0.5" stopColor={h} /><stop offset="1" stopColor={dk(h, 0.3)} />
      </radialGradient>
    ))}
    {/* fingerprint bumps + slightly wobbly edge: attached to the object, so texture moves with it */}
    <filter id="clayT" x="-6%" y="-6%" width="112%" height="112%" colorInterpolationFilters="sRGB">
      <feTurbulence type="fractalNoise" baseFrequency="0.022" numOctaves="2" seed="4" result="w" />
      <feDisplacementMap in="SourceGraphic" in2="w" scale="5" xChannelSelector="R" yChannelSelector="G" result="d" />
      <feTurbulence type="fractalNoise" baseFrequency="0.42" numOctaves="3" seed="9" result="n" />
      <feDiffuseLighting in="n" surfaceScale="0.9" diffuseConstant="1.22" lightingColor="#ffffff" result="lt"><feDistantLight azimuth="235" elevation="58" /></feDiffuseLighting>
      <feComposite in="lt" in2="d" operator="in" result="lm" />
      <feBlend in="d" in2="lm" mode="multiply" />
    </filter>
    <filter id="clayBlur" x="-5%" y="-5%" width="110%" height="110%"><feGaussianBlur stdDeviation="2.4" /></filter>
    <filter id="softBlur" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="10" /></filter>
    <radialGradient id="shadowG"><stop offset="0" stopColor="#1a0c24" stopOpacity="0.5" /><stop offset="0.6" stopColor="#1a0c24" stopOpacity="0.22" /><stop offset="1" stopColor="#1a0c24" stopOpacity="0" /></radialGradient>
    <radialGradient id="glowG"><stop offset="0" stopColor="#ffd9a0" stopOpacity="0.55" /><stop offset="1" stopColor="#ffd9a0" stopOpacity="0" /></radialGradient>
  </defs>
);
export const Shd: React.FC<{ x: number; y: number; w: number; o?: number }> = ({ x, y, w, o = 1 }) => <ellipse cx={x} cy={y} rx={w} ry={w * 0.2} fill="url(#shadowG)" opacity={o} />;

/** clay limb: dark under-stroke, base stroke, soft highlight stroke */
export const Limb: React.FC<{ d: string; w: number; c: string }> = ({ d, w, c }) => (
  <g fill="none" strokeLinecap="round" strokeLinejoin="round">
    <path d={d} stroke={dk(c, 0.38)} strokeWidth={w + 5} transform="translate(2 3)" />
    <path d={d} stroke={c} strokeWidth={w} />
    <path d={d} stroke={lite(c, 0.55)} strokeWidth={w * 0.3} opacity={0.55} transform={`translate(${-w * 0.2} ${-w * 0.2})`} />
  </g>
);

/** a clay blob (ellipse) with gradient + small specular */
export const Blob: React.FC<{ cx: number; cy: number; rx: number; ry: number; c: string; spec?: boolean; rot?: number }> = ({ cx, cy, rx, ry, c, spec = true, rot = 0 }) => (
  <g transform={rot ? `rotate(${rot} ${cx} ${cy})` : undefined}>
    <ellipse cx={cx} cy={cy} rx={rx} ry={ry} fill={G(c)} />
    {spec && <ellipse cx={cx - rx * 0.36} cy={cy - ry * 0.4} rx={rx * 0.26} ry={ry * 0.15} fill="#fff" opacity={0.3} transform={`rotate(-28 ${cx - rx * 0.36} ${cy - ry * 0.4})`} />}
  </g>
);
export const RBox: React.FC<{ x: number; y: number; w: number; h: number; r?: number; c: string; spec?: boolean }> = ({ x, y, w, h, r = 18, c, spec = true }) => (
  <g>
    <rect x={x} y={y} width={w} height={h} rx={r} fill={G(c)} />
    {spec && <rect x={x + r * 0.5} y={y + 3} width={Math.max(6, w - r)} height={Math.min(8, h * 0.12)} rx={4} fill="#fff" opacity={0.18} />}
  </g>
);

/* ------------------------------------------------------------------ IK for arms */
type V = [number, number];
const ik = (S: V, T: V, a: number, b: number, side: 1 | -1): { E: V; H: V } => {
  let dx = T[0] - S[0], dy = T[1] - S[1], d = Math.hypot(dx, dy);
  const dm = a + b - 2;
  if (d > dm) { dx *= dm / d; dy *= dm / d; d = dm; }
  if (d < 12) d = 12;
  const ca = clamp((a * a + d * d - b * b) / (2 * a * d), -1, 1), ang = Math.acos(ca) * side;
  const base = Math.atan2(dy, dx);
  const E: V = [S[0] + a * Math.cos(base + ang), S[1] + a * Math.sin(base + ang)];
  return { E, H: [S[0] + dx, S[1] + dy] };
};

/* ------------------------------------------------------------------ characters */
export type Mouth = 'smile' | 'grin' | 'flat' | 'o' | 'frown' | 'smirk' | 'talk' | 'gasp' | 'chew' | 'wobble';
export type Face = { eyes?: 'open' | 'wide' | 'half' | 'closed' | 'narrow'; mouth?: Mouth; brow?: number; browL?: number; look?: V; blush?: number; sweat?: number; tilt?: number };
type Look = { skin: string; hair: string; top: string; top2: string; bottom: string; shoes: string; style: 'dev' | 'kayla' | 'mason' | 'tori' | 'new' | 'jordan' | 'maya' | 'dre' | 'kiki'; w: number };
export const LOOKS_R: Record<string, Look> = {
  dev: { skin: '#c98a5f', hair: '#1f1620', top: '#4fb0a8', top2: '#eaf3f0', bottom: '#b9a27a', shoes: '#5a3a28', style: 'dev', w: 1 },
  kayla: { skin: '#8a5a3c', hair: '#2a1a2e', top: '#9a80e0', top2: '#7a62c8', bottom: '#4d4d6e', shoes: '#f4a3c4', style: 'kayla', w: 1 },
  mason: { skin: '#f1bf98', hair: '#6b4426', top: '#f2b43a', top2: '#d99a22', bottom: '#4f79b5', shoes: '#f5f0ea', style: 'mason', w: 0.9 },
  tori: { skin: '#e3a577', hair: '#d9532f', top: '#f8f4ee', top2: '#e8663d', bottom: '#3d4a66', shoes: '#55c5b3', style: 'tori', w: 1.08 },
  jordan: { skin: '#b97a50', hair: '#1c1418', top: '#8392ad', top2: '#6c7a96', bottom: '#3a4058', shoes: '#f2f2f2', style: 'jordan', w: 1 },
  maya: { skin: '#f0c4a0', hair: '#4a2a1c', top: '#f59ab4', top2: '#fff2f6', bottom: '#5c6fb0', shoes: '#ffffff', style: 'maya', w: 0.96 },
  dre: { skin: '#6b4430', hair: '#1a1214', top: '#2fa874', top2: '#f4f0e6', bottom: '#3d3d52', shoes: '#ff5a4a', style: 'dre', w: 1.04 },
  kiki: { skin: '#d99a6c', hair: '#2b1a14', top: '#ffb03b', top2: '#ff6b8b', bottom: '#5a4a8a', shoes: '#9fe0ff', style: 'kiki', w: 0.98 },
  newb: { skin: '#f6d2b0', hair: '#3b2a1c', top: '#5e8fe8', top2: '#486fc0', bottom: '#2f3a78', shoes: '#e24a4a', style: 'new', w: 1 },
};

const Eye: React.FC<{ x: number; y: number; open: number; look: V; dark?: number; wide?: number; skin: string }> = ({ x, y, open, look, dark = 0, wide = 1, skin }) => {
  const rx = 15.5 * wide, ry = 19 * wide, cl = clamp(1 - open, 0, 1), cy = -ry + 2 * ry * cl; // lid chord
  const hw = rx * Math.sqrt(Math.max(0, 1 - (cy / ry) ** 2));
  return (
    <g transform={`translate(${x} ${y})`}>
      {dark > 0 && <ellipse cx={0} cy={ry * 0.95} rx={rx * 1.05} ry={ry * 0.32} fill="#6a4a78" opacity={0.34 * dark} />}
      <ellipse cx={0} cy={0} rx={rx} ry={ry} fill="#fffdf8" />
      <ellipse cx={0} cy={0} rx={rx} ry={ry} fill="none" stroke="#caa89a" strokeWidth={1.6} opacity={0.6} />
      <g>
        <circle cx={look[0] * 0.8} cy={look[1] * 0.8 + 1} r={9.2 * wide} fill="#2c1b14" />
        <circle cx={look[0] * 0.8 - 3} cy={look[1] * 0.8 - 3} r={3} fill="#fff" />
        <circle cx={look[0] * 0.8 + 3} cy={look[1] * 0.8 + 4} r={1.5} fill="#fff" opacity={0.7} />
      </g>
      {cl > 0.02 && <path d={`M ${-hw} ${cy} A ${rx} ${ry} 0 0 1 ${hw} ${cy} Z`} fill={skin} />}
      {cl > 0.02 && <path d={`M ${-hw} ${cy} Q 0 ${cy + 3} ${hw} ${cy}`} stroke={dk(skin, 0.5)} strokeWidth={2.4} fill="none" strokeLinecap="round" />}
    </g>
  );
};

const MouthS: React.FC<{ m: Mouth; f: number; skin: string }> = ({ m, f, skin }) => {
  const dkm = '#4a1c1c', tg = '#e8707a';
  switch (m) {
    case 'smile': return <path d="M -17 0 Q 0 15 17 0" stroke={dk(skin, 0.55)} strokeWidth={4.5} fill="none" strokeLinecap="round" />;
    case 'grin': return <g><path d="M -22 -2 Q 0 26 22 -2 Q 0 4 -22 -2 Z" fill={dkm} /><path d="M -17 0 Q 0 5 17 0 L 15 5 Q 0 9 -15 5 Z" fill="#fffdf6" /><ellipse cx={0} cy={13} rx={9} ry={5} fill={tg} /></g>;
    case 'flat': return <path d="M -14 4 L 14 4" stroke={dk(skin, 0.55)} strokeWidth={4.5} strokeLinecap="round" />;
    case 'frown': return <path d="M -16 10 Q 0 -4 16 10" stroke={dk(skin, 0.55)} strokeWidth={4.5} fill="none" strokeLinecap="round" />;
    case 'smirk': return <path d="M -15 6 Q 4 10 17 -4" stroke={dk(skin, 0.55)} strokeWidth={4.5} fill="none" strokeLinecap="round" />;
    case 'o': return <g><ellipse cx={0} cy={6} rx={9} ry={11} fill={dkm} /><ellipse cx={0} cy={13} rx={6} ry={4} fill={tg} /></g>;
    case 'gasp': return <g><ellipse cx={0} cy={8} rx={13} ry={16} fill={dkm} /><ellipse cx={0} cy={17} rx={8} ry={5} fill={tg} /></g>;
    case 'talk': { const o = 0.5 + 0.5 * Math.abs(Math.sin(f * 0.55)); return <g><ellipse cx={0} cy={5} rx={13} ry={3 + 10 * o} fill={dkm} /><ellipse cx={0} cy={5 + 7 * o} rx={8} ry={2 + 3 * o} fill={tg} /></g>; }
    case 'chew': { const o = 0.5 + 0.5 * Math.sin(f * 0.7); return <g><ellipse cx={0} cy={4 + o * 2} rx={13} ry={4 + 6 * o} fill={dkm} /></g>; }
    case 'wobble': return <path d={`M -17 6 Q -8 ${-2 + Math.sin(f * 0.8) * 3} 0 6 T 17 6`} stroke={dk(skin, 0.55)} strokeWidth={4.5} fill="none" strokeLinecap="round" />;
  }
};

export type GuyP = {
  glow?: number; messy?: number;
  who: keyof typeof LOOKS_R; x: number; y: number; s?: number; f: number; flip?: boolean; op?: number; face?: Face;
  hl?: V; hr?: V; walk?: boolean; sway?: number; hands?: ('fist' | 'open' | 'point')[]; hold?: React.ReactNode; holdR?: React.ReactNode; sauce?: boolean; lean?: number; seed?: number; headTurn?: number; dy?: number;
};
const SH_L: V = [-50, -158], SH_R: V = [50, -158];
export const Guy: React.FC<GuyP> = ({ glow = 0, messy = 0, who, x, y, s = 1, f, flip, op = 1, face = {}, hl, hr, walk, sway = 1, hands = [], hold, holdR, sauce, lean = 0, seed = 0, headTurn = 0, dy = 0 }) => {
  if (op <= 0) return null;
  const L = LOOKS_R[who], sk = L.skin, W = L.w;
  const ph = f * 0.32 + seed * 2.1;
  const bob = walk ? Math.abs(Math.sin(ph)) * -7 : Math.sin(f * 0.075 + seed) * 1.6 * sway;
  const rock = walk ? Math.sin(ph) * 1.8 : Math.sin(f * 0.045 + seed * 3) * 1.2 * sway;
  const blinkT = (f + seed * 37) % 118, blink = blinkT < 5 ? Math.sin((blinkT / 5) * Math.PI) : 0;
  let eyesT = face.eyes ?? 'open';
  const open = (eyesT === 'wide' ? 1 : eyesT === 'open' ? 0.92 : eyesT === 'half' ? 0.46 : eyesT === 'narrow' ? 0.62 : 0.04) * (1 - blink * 0.96);
  const wide = eyesT === 'wide' ? 1.12 : 1;
  const look = face.look ?? [0, 0];
  const brow = face.brow ?? 0, browL = face.browL ?? brow;
  const tilt = (face.tilt ?? 0) + Math.sin(f * 0.05 + seed) * 1.2 * sway + headTurn * 2;
  const hY = -150;
  // arms (IK) – default hang
  const defL: V = [-60 + (walk ? Math.sin(ph) * 18 : 0), -52 + (walk ? -Math.abs(Math.sin(ph)) * 6 : 0)], defR: V = [60 + (walk ? -Math.sin(ph) * 18 : 0), -52];
  const tl = hl ?? defL, tr = hr ?? defR, sl: V = [SH_L[0] * W, SH_L[1]], sr: V = [SH_R[0] * W, SH_R[1]];
  const aL = ik(sl, tl, 62, 58, 1), aR = ik(sr, tr, 62, 58, -1);
  const sleeve = L.style === 'dev' ? L.top2 : L.style === 'tori' ? L.top2 : L.top;
  const hand = (p: V, k: 'fist' | 'open' | 'point' | undefined, right: boolean) => (
    <g transform={`translate(${p[0]} ${p[1]})`}>
      <ellipse cx={0} cy={0} rx={k === 'open' ? 17 : 16} ry={k === 'fist' ? 15 : 17} fill={G(sk)} />
      {k === 'open' && [0, 1, 2, 3].map((i) => <ellipse key={i} cx={(right ? 1 : -1) * (6 + i * 5)} cy={-15 - (i === 1 || i === 2 ? 3 : 0)} rx={4} ry={9} fill={G(sk)} />)}
      {k === 'point' && <ellipse cx={(right ? 1 : -1) * 20} cy={-4} rx={14} ry={6} fill={G(sk)} />}
      {k !== 'point' && <ellipse cx={(right ? -1 : 1) * 8} cy={-6} rx={7} ry={6} fill={lite(sk, 0.18)} />}
      {sauce && <g><ellipse cx={3} cy={4} rx={9} ry={7} fill="#d93a2c" /><circle cx={-8} cy={-1} r={3.4} fill="#e65a3c" /><circle cx={11} cy={-6} r={2.6} fill="#d93a2c" /></g>}
    </g>
  );
  const legSw = walk ? Math.sin(ph) * 22 : 0;
  const leg = (sx: number, sw: number) => {
    const hx = sx * 24 * W, foot = hx + sw, lift = walk ? Math.max(0, Math.sin(ph + (sx > 0 ? Math.PI : 0)) * 14) : 0;
    return (
      <g>
        <Limb d={`M ${hx} -92 L ${foot * 0.96 + (sx > 0 ? 0 : 0)} ${-16 - lift}`} w={32 * W} c={L.bottom} />
        <ellipse cx={foot + sx * 3} cy={-10 - lift} rx={25} ry={14} fill={G(L.shoes)} />
        <ellipse cx={foot + sx * 3 - 6} cy={-16 - lift} rx={9} ry={4} fill="#fff" opacity={0.3} />
      </g>
    );
  };
  const style = L.style;
  const torsoW = 56 * W + (style === 'mason' ? 8 : 0);
  const crease = style === 'kayla';
  return (
    <g transform={`translate(${x} ${y + dy}) scale(${flip ? -s : s} ${s})`} opacity={op}>
      <Shd x={0} y={4} w={78} />
      <g filter="url(#clayT)">
        <g transform={`translate(0 ${bob}) rotate(${rock + lean} 0 0)`}>
          {leg(-1, -legSw)}{leg(1, legSw)}
          {/* back hood (kayla) */}
          {style === 'kayla' && <g><ellipse cx={0} cy={-168} rx={74} ry={36} fill={G(L.top2)} /></g>}
          {/* torso */}
          <g>
            <path d={`M ${-torsoW} -92 Q ${-torsoW - 8} -150 ${-torsoW + 10} -178 Q 0 -196 ${torsoW - 10} -178 Q ${torsoW + 8} -150 ${torsoW} -92 Q 0 -78 ${-torsoW} -92 Z`} fill={G(L.top)} />
            {style === 'dev' && <g>
              <path d={`M ${-torsoW + 8} -176 L 0 -122 L ${torsoW - 8} -176 Q 0 -190 ${-torsoW + 8} -176 Z`} fill={G('#f4f7f4')} />
              <path d={`M ${-torsoW + 2} -96 Q ${-torsoW - 2} -150 ${-torsoW + 12} -176 L 0 -120 L ${torsoW - 12} -176 Q ${torsoW + 2} -150 ${torsoW - 2} -96 Q 0 -82 ${-torsoW + 2} -96 Z`} fill={G(L.top)} />
              <path d="M -16 -182 L 0 -160 L 16 -182 Z" fill="#fff" />
              <rect x={22} y={-148} width={5} height={26} rx={2.5} fill="#3a6fd8" /><rect x={22} y={-150} width={5} height={5} rx={2} fill="#223c80" />
            </g>}
            {style === 'kayla' && <g>
              <path d={`M ${-30} -128 Q 0 -112 30 -128 L ${38} -92 Q 0 -82 ${-38} -92 Z`} fill={G(L.top2)} />
              <path d="M -16 -190 Q -20 -150 -18 -128" stroke="#f1ebff" strokeWidth={4} fill="none" strokeLinecap="round" /><path d="M 16 -190 Q 20 -150 18 -128" stroke="#f1ebff" strokeWidth={4} fill="none" strokeLinecap="round" />
              <path d={`M -30 -188 Q 0 -172 30 -188`} stroke={dk(L.top, 0.2)} strokeWidth={6} fill="none" strokeLinecap="round" />
            </g>}
            {style === 'mason' && <g><path d={`M ${-torsoW + 4} -98 Q 0 -84 ${torsoW - 4} -98`} stroke={dk(L.top, 0.25)} strokeWidth={5} fill="none" /><circle cx={-18} cy={-130} r={11} fill="#fff3d0" opacity={0.0} /></g>}
            {style === 'tori' && <g>
              <path d={`M ${-34} -166 Q 0 -152 34 -166 L ${46} -90 Q 0 -78 ${-46} -90 Z`} fill={G(L.top2)} />
              <path d="M -30 -168 Q -50 -176 -52 -180" stroke={L.top2} strokeWidth={5} fill="none" strokeLinecap="round" /><path d="M 30 -168 Q 50 -176 52 -180" stroke={L.top2} strokeWidth={5} fill="none" strokeLinecap="round" />
              <rect x={-18} y={-128} width={36} height={24} rx={7} fill={dk(L.top2, 0.12)} opacity={0.8} />
            </g>}
            {style === 'jordan' && <g><path d={`M -24 -186 Q 0 -168 24 -186`} stroke={dk(L.top, 0.25)} strokeWidth={6} fill="none" strokeLinecap="round" /><path d={`M ${-torsoW + 6} -100 Q 0 -88 ${torsoW - 6} -100`} stroke={dk(L.top, 0.2)} strokeWidth={4} fill="none" opacity={0.6} /></g>}
            {style === 'maya' && <g><path d="M -26 -186 Q 0 -150 26 -186" fill={G(L.top2)} /><path d="M -22 -176 Q 0 -150 22 -176" stroke="#f7d36a" strokeWidth={3} fill="none" /><circle cx={0} cy={-158} r={5} fill="#f7d36a" />{[-120, -138, -104].map((y, i) => <path key={i} d={`M ${-torsoW + 8} ${y} Q 0 ${y + 8} ${torsoW - 8} ${y}`} stroke={lite(L.top, 0.25)} strokeWidth={3} fill="none" opacity={0.5} />)}</g>}
            {style === 'dre' && <g><rect x={-torsoW + 4} y={-140} width={torsoW * 2 - 8} height={14} fill={L.top2} opacity={0.9} /><path d={`M -22 -186 Q 0 -170 22 -186`} stroke={dk(L.top, 0.25)} strokeWidth={6} fill="none" strokeLinecap="round" /></g>}
            {style === 'kiki' && <g><path d={`M ${-torsoW + 6} -150 L ${torsoW - 6} -150 L ${torsoW - 2} -132 L ${-torsoW + 2} -132 Z`} fill={L.top2} /><path d="M -20 -186 Q 0 -172 20 -186" stroke={dk(L.top, 0.25)} strokeWidth={6} fill="none" strokeLinecap="round" /></g>}
            {style === 'new' && <g>
              <path d={`M ${-36} -150 L ${-36} -92 Q 0 -80 36 -92 L 36 -150 Z`} fill={G(L.top2)} />
              <circle cx={-26} cy={-148} r={7} fill="#f2d36b" /><circle cx={26} cy={-148} r={7} fill="#f2d36b" />
            </g>}
            <ellipse cx={-torsoW * 0.5} cy={-150} rx={14} ry={22} fill="#fff" opacity={0.12} transform="rotate(14 0 0)" />
          </g>
          {/* arms (sleeves) */}
          <Limb d={`M ${sl[0]} ${sl[1]} L ${aL.E[0]} ${aL.E[1]} L ${aL.H[0]} ${aL.H[1]}`} w={30 * W} c={style === 'mason' ? L.top : sleeve} />
          <Limb d={`M ${sr[0]} ${sr[1]} L ${aR.E[0]} ${aR.E[1]} L ${aR.H[0]} ${aR.H[1]}`} w={30 * W} c={style === 'mason' ? L.top : sleeve} />
          {/* forearm skin for short sleeves */}
          {(style === 'mason' || style === 'tori' || style === 'new' || style === 'jordan' || style === 'dre' || style === 'kiki') && (
            <g>
              <Limb d={`M ${aL.E[0] * 0.5 + aL.H[0] * 0.5} ${aL.E[1] * 0.5 + aL.H[1] * 0.5} L ${aL.H[0]} ${aL.H[1]}`} w={26 * W} c={sk} />
              <Limb d={`M ${aR.E[0] * 0.5 + aR.H[0] * 0.5} ${aR.E[1] * 0.5 + aR.H[1] * 0.5} L ${aR.H[0]} ${aR.H[1]}`} w={26 * W} c={sk} />
            </g>
          )}
          {hand(aL.H, hands[0], false)}{hand(aR.H, hands[1], true)}
          {hold && <g transform={`translate(${aL.H[0]} ${aL.H[1]})`}>{hold}</g>}
          {holdR && <g transform={`translate(${aR.H[0]} ${aR.H[1]})`}>{holdR}</g>}
          {/* neck */}
          <rect x={-18} y={-196} width={36} height={26} rx={12} fill={G(dk(sk, 0.1))} />
          {/* head */}
          <g transform={`rotate(${tilt} 0 ${hY}) translate(${headTurn * 5} 0)`}>
            {style === 'tori' && <g><ellipse cx={46} cy={-318} rx={34} ry={44} fill={G(L.hair)} transform="rotate(26 46 -318)" /><ellipse cx={60} cy={-346} rx={22} ry={26} fill={G(L.hair)} /></g>}
            {style === 'kayla' && <ellipse cx={0} cy={-318} rx={40} ry={38} fill={G(L.hair)} />}
            {style === 'maya' && <path d="M -80 -250 C -96 -190 -92 -140 -70 -128 C -40 -118 40 -118 70 -128 C 92 -140 96 -190 80 -250 Z" fill={G(L.hair)} />}
            {style === 'kiki' && <g><circle cx={-60} cy={-292} r={34} fill={G(L.hair)} /><circle cx={60} cy={-292} r={34} fill={G(L.hair)} /></g>}
            {style === 'kayla' && <path d="M -78 -240 C -90 -170 -70 -150 -50 -150 L 50 -150 C 70 -150 90 -170 78 -240 Z" fill={G(L.hair)} />}
            <ellipse cx={-66} cy={-232} rx={13} ry={18} fill={G(dk(sk, 0.05))} /><ellipse cx={66} cy={-232} rx={13} ry={18} fill={G(dk(sk, 0.05))} />
            <ellipse cx={0} cy={-232} rx={68} ry={64} fill={G(sk)} />
            <ellipse cx={-26} cy={-268} rx={22} ry={11} fill="#fff" opacity={0.2} transform="rotate(-24 -26 -268)" />
            {/* hair */}
            {style === 'dev' && <g>
              <path d="M -68 -236 C -76 -310 -24 -322 22 -316 C 64 -310 80 -268 68 -236 C 52 -270 10 -276 -22 -270 C -48 -264 -62 -254 -68 -236 Z" fill={G(L.hair)} />
              <path d="M -22 -270 C -2 -266 18 -268 34 -280" stroke={lite(L.hair, 0.35)} strokeWidth={3} fill="none" opacity={0.6} />
            </g>}
            {style === 'kayla' && <g>
              <path d="M -70 -236 C -80 -312 -26 -310 0 -300 C 30 -310 80 -312 70 -236 C 56 -280 24 -284 0 -284 C -24 -284 -56 -280 -70 -236 Z" fill={G(L.hair)} />
              <rect x={-12} y={-296} width={24} height={9} rx={4} fill="#ff7bb0" />
            </g>}
            {style === 'mason' && <g>
              {[[-48, -280, 22], [-20, -296, 24], [10, -298, 24], [40, -286, 22], [58, -262, 16], [-62, -258, 16], [-4, -278, 18]].map((p, i) => <circle key={i} cx={p[0]} cy={p[1]} r={p[2]} fill={G(L.hair)} />)}
            </g>}
            {style === 'tori' && <g>
              <path d="M -68 -236 C -78 -300 -22 -316 8 -310 C 52 -308 78 -276 68 -236 C 56 -266 20 -270 -10 -268 C -40 -266 -60 -256 -68 -236 Z" fill={G(L.hair)} />
              <rect x={30} y={-316} width={14} height={10} rx={4} fill="#ffd84d" transform="rotate(26 36 -310)" />
            </g>}
            {style === 'jordan' && <g>
              <path d="M -68 -238 C -74 -300 -30 -314 0 -312 C 34 -314 76 -300 68 -238 C 60 -262 36 -270 0 -268 C -36 -270 -60 -262 -68 -238 Z" fill={G(L.hair)} />
              {[[-44, -296], [-20, -306], [6, -308], [32, -302], [52, -288], [-58, -280]].map((p, i) => <circle key={i} cx={p[0] + (messy ? Math.sin(i * 2.3) * 8 * messy : 0)} cy={p[1] - (messy ? Math.abs(Math.cos(i * 1.7)) * 16 * messy : 0)} r={14 + (messy ? 4 * messy : 0)} fill={G(L.hair)} />)}
            </g>}
            {style === 'maya' && <g>
              <path d="M -72 -232 C -84 -306 -20 -318 10 -312 C 60 -306 84 -276 72 -230 C 64 -262 40 -282 6 -280 C -10 -262 -44 -250 -72 -232 Z" fill={G(L.hair)} />
              <path d="M -72 -236 C -84 -200 -82 -160 -74 -136" stroke={L.hair} strokeWidth={18} fill="none" strokeLinecap="round" />
              <path d="M 72 -236 C 84 -200 82 -160 74 -136" stroke={L.hair} strokeWidth={18} fill="none" strokeLinecap="round" />
              <circle cx={-68} cy={-210} r={6} fill="none" stroke="#f7d36a" strokeWidth={3} /><circle cx={68} cy={-210} r={6} fill="none" stroke="#f7d36a" strokeWidth={3} />
            </g>}
            {style === 'dre' && <g>
              <path d="M -70 -246 C -72 -310 -24 -322 4 -320 C 44 -320 76 -300 70 -246 C 50 -262 -50 -262 -70 -246 Z" fill={G('#e0483a')} />
              <path d="M 20 -258 C 70 -262 108 -254 116 -244 C 96 -236 56 -240 20 -244 Z" fill={G('#c43a2e')} />
              <rect x={-14} y={-300} width={28} height={10} rx={5} fill="#fff" opacity={0.8} />
            </g>}
            {style === 'kiki' && <g>
              <path d="M -68 -236 C -74 -296 -26 -306 0 -304 C 30 -306 74 -296 68 -236 C 58 -264 30 -268 0 -266 C -30 -268 -58 -264 -68 -236 Z" fill={G(L.hair)} />
              <rect x={-30} y={-306} width={60} height={12} rx={6} fill="#ff6b8b" />
            </g>}
            {style === 'new' && <g>
              <path d="M -68 -230 C -72 -300 -26 -312 0 -310 C 30 -312 74 -300 68 -230 C 60 -258 40 -262 0 -258 C -40 -262 -60 -258 -68 -230 Z" fill={G(L.hair)} />
            </g>}
            {/* cheeks */}
            <ellipse cx={-42} cy={-206} rx={15} ry={9} fill="#ff7b8a" opacity={0.22 + (face.blush ?? 0) * 0.4} /><ellipse cx={42} cy={-206} rx={15} ry={9} fill="#ff7b8a" opacity={0.22 + (face.blush ?? 0) * 0.4} />
            {crease && <path d="M 38 -222 q 7 8 4 20 M 46 -222 q 7 8 3 20" stroke={dk(sk, 0.4)} strokeWidth={2} fill="none" opacity={0.5} strokeLinecap="round" />}
            {/* eyes + brows */}
            <Eye x={-26} y={-236} open={open} look={look} dark={crease ? 1 : 0} wide={wide} skin={sk} />
            <Eye x={26} y={-236} open={open} look={look} dark={crease ? 1 : 0} wide={wide} skin={sk} />
            <g stroke={L.hair} strokeWidth={style === 'kayla' ? 7 : 8} strokeLinecap="round" fill="none">
              <path d={`M ${-42} ${-266 - browL * 7 + (browL < 0 ? browL * 0 : 0)} L ${-10} ${-268 + browL * 9}`} />
              <path d={`M ${42} ${-266 - brow * 7} L ${10} ${-268 + brow * 9}`} />
            </g>
            {/* nose + mouth */}
            <ellipse cx={0} cy={-214} rx={9} ry={7.5} fill={G(dk(sk, 0.08))} /><ellipse cx={-2.5} cy={-217} rx={3} ry={2} fill="#fff" opacity={0.35} />
            <g transform="translate(0 -190)"><MouthS m={face.mouth ?? 'smile'} f={f} skin={sk} /></g>
            {sauce && <path d="M -14 -192 q 14 8 28 0" stroke="#d93a2c" strokeWidth={0} fill="none" />}
            {style === 'dev' && <g stroke="#2a2a3c" strokeWidth={5} fill="none" strokeLinejoin="round"><rect x={-47} y={-258} width={42} height={42} rx={14} /><rect x={5} y={-258} width={42} height={42} rx={14} /><path d="M -5 -240 Q 0 -246 5 -240" /></g>}
            {style === 'dev' && <g fill="#fff" opacity={0.22}><rect x={-42} y={-254} width={14} height={5} rx={2.5} /><rect x={10} y={-254} width={14} height={5} rx={2.5} /></g>}
            {glow > 0 && <ellipse cx={0} cy={-226} rx={74} ry={70} fill="#9fd4ff" opacity={0.28 * glow} />}
            {face.sweat ? <g opacity={clamp(face.sweat, 0, 1)}><path d={`M 62 ${-262 + Math.sin(f * 0.2) * 3} q 8 14 0 20 q -8 -6 0 -20 Z`} fill="#8fd7ff" /><path d={`M -66 ${-250 + Math.sin(f * 0.2 + 1) * 3} q 7 12 0 17 q -7 -5 0 -17 Z`} fill="#8fd7ff" /></g> : null}
          </g>
        </g>
      </g>
    </g>
  );
};
