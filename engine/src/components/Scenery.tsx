// Reusable backgrounds: sky (day/dusk/night blend), buildings, skylines with parallax, streets.
import React from 'react';
import { rand, lerp, clamp } from '../engine';
import { INK, C, W, H } from '../theme';

const hex = (h: string) => [1, 3, 5].map((i) => parseInt(h.slice(i, i + 2), 16));
const mix = (a: string, b: string, t: number) => {
  const A = hex(a), B = hex(b);
  return '#' + A.map((v, i) => Math.round(lerp(v, B[i], clamp(t))).toString(16).padStart(2, '0')).join('');
};
export const mixColor = mix;

/** tod: 0 = day, 1 = dusk, 2 = night (fractional values blend). */
export const skyColors = (tod: number): [string, string, string] => {
  const day: [string, string, string] = [C.skyDayTop, '#a9e3ff', C.skyDayBot];
  const dusk: [string, string, string] = [C.skyDuskTop, C.skyDuskMid, C.skyDuskBot];
  const night: [string, string, string] = [C.skyNightTop, '#171e50', C.skyNightBot];
  const [a, b, t] = tod < 1 ? [day, dusk, tod] : [dusk, night, Math.min(1, tod - 1)];
  return [mix(a[0], b[0], t), mix(a[1], b[1], t), mix(a[2], b[2], t)];
};

export const Sky: React.FC<{ tod?: number; id?: string; y2?: number }> = ({ tod = 0, id = 'sky', y2 = H }) => {
  const [a, b, c] = skyColors(tod);
  return (
    <g>
      <defs>
        <linearGradient id={id} x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor={a} /><stop offset="0.55" stopColor={b} /><stop offset="1" stopColor={c} />
        </linearGradient>
      </defs>
      <rect x={-200} y={-200} width={W + 400} height={y2 + 200} fill={`url(#${id})`} />
    </g>
  );
};

export const Cloud: React.FC<{ x: number; y: number; s?: number; color?: string; o?: number }> = ({ x, y, s = 1, color = '#fff', o = 0.95 }) => (
  <g transform={`translate(${x} ${y}) scale(${s})`} fill={color} opacity={o}>
    <circle cx={0} cy={0} r={46} /><circle cx={52} cy={-22} r={58} /><circle cx={112} cy={0} r={44} /><rect x={0} y={0} width={112} height={44} rx={22} /><rect x={-46} y={0} width={204} height={44} rx={22} />
  </g>
);

export const Stars: React.FC<{ n?: number; seed?: number; frame?: number; o?: number; h?: number }> = ({ n = 60, seed = 3, frame = 0, o = 1, h = 1100 }) => (
  <g fill="#fff" opacity={o}>
    {Array.from({ length: n }, (_, i) => {
      const tw = 0.55 + 0.45 * Math.sin(frame * 0.12 + i * 1.7);
      return <circle key={i} cx={rand(seed + i) * W} cy={rand(seed + i * 9 + 1) * h} r={1.5 + rand(seed + i * 4) * 3.2} opacity={tw} />;
    })}
  </g>
);

export const Sun: React.FC<{ x: number; y: number; r?: number; frame?: number; color?: string }> = ({ x, y, r = 80, frame = 0, color = '#ffd84d' }) => (
  <g transform={`translate(${x} ${y})`}>
    <g transform={`rotate(${frame * 0.6})`} stroke={color} strokeWidth={12} strokeLinecap="round">
      {Array.from({ length: 12 }, (_, i) => <line key={i} x1={r + 18} y1={0} x2={r + 46} y2={0} transform={`rotate(${i * 30})`} />)}
    </g>
    <circle r={r} fill={color} stroke={INK} strokeWidth={6} />
  </g>
);

export const Moon: React.FC<{ x: number; y: number; r?: number }> = ({ x, y, r = 70 }) => (
  <g transform={`translate(${x} ${y})`}>
    <circle r={r} fill="#fff6c9" stroke={INK} strokeWidth={5} />
    <circle cx={-r * 0.3} cy={-r * 0.2} r={r * 0.17} fill="#e8dd9c" /><circle cx={r * 0.32} cy={r * 0.25} r={r * 0.22} fill="#e8dd9c" />
  </g>
);

export type Lit = (bx: number, r: number, c: number) => number; // brightness 0..1
const defaultLit: Lit = (bx, r, c) => (rand(bx * 0.13 + r * 7 + c * 3) > 0.4 ? 1 : 0);

export const Building: React.FC<{
  x: number; y: number; w: number; h: number; color?: string; roof?: 'flat' | 'antenna' | 'tank' | 'pointed' | 'none';
  lit?: Lit; vines?: number; seed?: number; broken?: number; door?: boolean; cols?: number; rows?: number; frame?: number; outline?: boolean;
}> = ({ x, y, w, h, color = C.coral, roof = 'flat', lit = defaultLit, vines = 0, seed = 1, broken = 0, door = false, cols, rows, frame = 0, outline = true }) => {
  const nc = cols ?? Math.max(2, Math.round(w / 52)), nr = rows ?? Math.max(3, Math.round((h - 70) / 62));
  const mx = 18, top = 26, cw = (w - mx * 2) / nc, ch = (h - top - (door ? 90 : 38)) / nr;
  const ww = cw * 0.62, wh = ch * 0.62;
  const sw = outline ? 6 : 0;
  return (
    <g transform={`translate(${x} ${y})`}>
      {roof === 'antenna' && <g><line x1={w / 2} y1={-h} x2={w / 2} y2={-h - 70} stroke={INK} strokeWidth={5} /><circle cx={w / 2} cy={-h - 74} r={8} fill={Math.floor(frame / 15) % 2 ? '#ff4d5e' : '#7a2a35'} stroke={INK} strokeWidth={3} /></g>}
      {roof === 'tank' && <g><rect x={w * 0.3} y={-h - 46} width={w * 0.4} height={46} rx={6} fill="#8d6b4a" stroke={INK} strokeWidth={5} /><path d={`M ${w * 0.27} ${-h - 46} L ${w * 0.5} ${-h - 74} L ${w * 0.73} ${-h - 46} Z`} fill="#6d4f35" stroke={INK} strokeWidth={5} strokeLinejoin="round" /></g>}
      {roof === 'pointed' && <path d={`M -8 ${-h} L ${w / 2} ${-h - 80} L ${w + 8} ${-h} Z`} fill={mix(color, '#000000', 0.25)} stroke={INK} strokeWidth={sw} strokeLinejoin="round" />}
      <rect x={0} y={-h} width={w} height={h} rx={6} fill={color} stroke={INK} strokeWidth={sw} />
      <rect x={w * 0.84} y={-h + 3} width={w * 0.16 - 3} height={h - 6} fill="#000" opacity={0.1} />
      {roof === 'flat' && <rect x={-6} y={-h - 14} width={w + 12} height={18} rx={4} fill={mix(color, '#000000', 0.2)} stroke={INK} strokeWidth={sw} />}
      {Array.from({ length: nr }, (_, r) => Array.from({ length: nc }, (_, c) => {
        const b = clamp(lit(x + seed * 31, r, c));
        const isBroken = rand(seed * 5 + r * 11 + c * 7) < broken;
        const wx = mx + c * cw + (cw - ww) / 2, wy = -h + top + r * ch + (ch - wh) / 2;
        return (
          <g key={`${r}-${c}`}>
            <rect x={wx} y={wy} width={ww} height={wh} rx={5} fill={mix(C.windowDark, C.windowLit, b)} stroke={INK} strokeWidth={outline ? 3.5 : 0} />
            {isBroken && <path d={`M ${wx + 4} ${wy + 4} L ${wx + ww * 0.5} ${wy + wh * 0.45} L ${wx + ww - 4} ${wy + 6} M ${wx + ww * 0.5} ${wy + wh * 0.45} L ${wx + ww * 0.3} ${wy + wh - 4}`} stroke="#c9d6ff" strokeWidth={3} fill="none" />}
          </g>
        );
      }))}
      {door && <g><rect x={w / 2 - 28} y={-78} width={56} height={78} rx={8} fill="#6d4f35" stroke={INK} strokeWidth={5} /><circle cx={w / 2 + 16} cy={-38} r={4.5} fill="#ffd166" /></g>}
      {vines > 0 && <Vines w={w} h={h} amount={vines} seed={seed} />}
    </g>
  );
};

/** Leafy growth that climbs a building from the ground. amount: 0..1 */
export const Vines: React.FC<{ w: number; h: number; amount: number; seed?: number }> = ({ w, h, amount, seed = 1 }) => {
  const n = Math.round(amount * 44);
  const reach = h * amount * 0.85;
  return (
    <g>
      {Array.from({ length: n }, (_, i) => {
        const t = i / 44;
        const px = rand(seed * 3 + i * 5) * w, py = -t * reach - rand(seed + i) * 20;
        return <circle key={i} cx={px} cy={py} r={14 + rand(seed + i * 2) * 20} fill={i % 3 ? C.leaf : C.leafDark} stroke={INK} strokeWidth={0} />;
      })}
      {Array.from({ length: Math.round(amount * 8) }, (_, i) => {
        const px = rand(seed * 7 + i * 13) * w;
        return <path key={`s${i}`} d={`M ${px} ${-reach * 0.6} q 10 ${40 + i * 6} -4 ${80 + i * 8}`} stroke={C.leafDark} strokeWidth={6} fill="none" strokeLinecap="round" />;
      })}
    </g>
  );
};

const PAL = [C.coral, C.yellow, C.teal, C.blue, C.lav, C.pink, C.cream];

export const Skyline: React.FC<{
  scroll?: number; parallax?: number; baseY: number; seed?: number; palette?: string[]; scale?: number; lit?: Lit; vines?: number; tileW?: number;
  dim?: number; broken?: number; frame?: number; outline?: boolean; xOffset?: number;
}> = ({ scroll = 0, parallax = 1, baseY, seed = 1, palette = PAL, scale = 1, lit, vines = 0, tileW = 1500, dim = 0, broken = 0, frame = 0, outline = true, xOffset = 0 }) => {
  const list: { x: number; w: number; h: number; ci: number; roof: any; door: boolean }[] = [];
  let x = 0, i = 0;
  while (x < tileW - 160) {
    const w = 150 + rand(seed + i * 3) * 120, h = 300 + rand(seed + i * 7 + 1) * 520;
    list.push({ x, w, h, ci: Math.floor(rand(seed + i * 5 + 2) * palette.length), roof: (['flat', 'antenna', 'tank', 'pointed', 'flat'] as const)[Math.floor(rand(seed + i * 11) * 5)], door: rand(seed + i * 13) > 0.5 });
    x += w + 8 + rand(seed + i * 17) * 26; i++;
  }
  const off = -(((scroll * parallax) % tileW) + tileW) % tileW + xOffset;
  return (
    <g>
      {[0, 1, 2].map((k) => (
        <g key={k} transform={`translate(${off + k * tileW} ${baseY}) scale(${scale})`}>
          {list.map((b, j) => (
            <Building key={j} x={b.x} y={0} w={b.w} h={b.h} color={mix(palette[b.ci], '#16204a', dim)} roof={b.roof} door={b.door && scale > 0.9} lit={lit} vines={vines} seed={seed + j} broken={broken} frame={frame} outline={outline} />
          ))}
        </g>
      ))}
    </g>
  );
};

/** Sidewalk + road. y = top of sidewalk. */
export const Street: React.FC<{ y: number; scroll?: number; tint?: string; tintO?: number; cracks?: number; seed?: number; roadColor?: string }> = ({ y, scroll = 0, tint = '#0a1030', tintO = 0, cracks = 0, seed = 5, roadColor = C.road }) => {
  const dash = 220;
  const off = -((scroll % dash) + dash) % dash;
  return (
    <g>
      <rect x={-100} y={y} width={W + 200} height={H - y + 100} fill={roadColor} />
      <rect x={-100} y={y} width={W + 200} height={78} fill={C.sidewalk} />
      <rect x={-100} y={y + 78} width={W + 200} height={14} fill="#8d90ab" />
      {Array.from({ length: 8 }, (_, i) => <line key={i} x1={off + i * dash + 40} y1={y + 6} x2={off + i * dash + 40} y2={y + 72} stroke="#aeb0c8" strokeWidth={4} />)}
      {Array.from({ length: 8 }, (_, i) => <rect key={`d${i}`} x={off + i * dash} y={y + 330} width={120} height={16} rx={6} fill={C.roadLine} />)}
      {cracks > 0 && Array.from({ length: Math.round(cracks * 9) }, (_, i) => {
        const cx = ((rand(seed + i * 3) * 1500 + off * 0.0) % W);
        const cy = y + 120 + rand(seed + i * 5) * 420;
        return <path key={i} d={`M ${cx} ${cy} l 30 14 l 14 -22 l 34 18`} stroke="#2a2e45" strokeWidth={5} fill="none" strokeLinecap="round" strokeLinejoin="round" />;
      })}
      {tintO > 0 && <rect x={-100} y={y} width={W + 200} height={H - y + 100} fill={tint} opacity={tintO} />}
    </g>
  );
};

export const Tint: React.FC<{ color: string; o: number }> = ({ color, o }) => (o > 0 ? <rect x={-300} y={-300} width={W + 600} height={H + 600} fill={color} opacity={o} /> : null);
