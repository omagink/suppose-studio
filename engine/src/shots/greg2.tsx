// GREG'S COUNTRY Day 1, beats 2-6: rules, stats + army, map zoom-out, comment decides, name poll. Original art only.
import React from 'react';
import { useCurrentFrame, Easing, pop, clamp, interpolate } from '../engine';
import { FONT, FONT_HEAD } from '../theme';
import type { ShotProps } from '../types';
import { Camera, camAt } from '../components/Camera';
import type { CamKey } from '../components/Camera';
import { wf } from './common';
import { GDefs, Sea, Land, Greg, Fore, GX, GY, GS, mkKeys, gregMood } from './greg';
import type { Pt, GMood } from './greg';

const lerp = (a: number, b: number, t: number) => a + (b - a) * t;
const lin = (t: number) => t;
const REST_L: Pt = [-88, -132], REST_R: Pt = [88, -132];

/* ------------------------------------------------------------------ shared stage */
export const Stage: React.FC<{
  f: number; keys: CamKey[]; mood: GMood; hl?: Pt; hr?: Pt; helmet?: boolean; before?: React.ReactNode; after?: React.ReactNode; flag?: number; cam?: (c: { x: number; y: number; z: number }) => void; foreOn?: boolean;
}> = ({ f, keys, mood, hl = REST_L, hr = REST_R, helmet, before, after, foreOn = true, flag = 1 }) => {
  const c = camAt(keys, f, lin);
  const far = (k: number) => `translate(${(c.x - 540) * k} ${(c.y - 1000) * k})`;
  return (
    <>
      <Camera keys={keys} ease={lin}>
        <GDefs />
        <Sea f={f} far={far} />
        <Land f={f} flagPop={flag} />
        {before}
        <g transform={`translate(${GX} ${GY}) scale(${GS})`}>
          <ellipse cx={10} cy={4} rx={90} ry={21} fill="#1f6e3e" opacity={0.55} />
          <Greg f={f} mood={mood} hl={hl} hr={hr} paper={false} helmet={helmet} />
        </g>
        {after}
      </Camera>
      {foreOn && <Fore f={f} camX={c.x} />}
    </>
  );
};

/* ------------------------------------------------------------------ HUD (generic tiles) */
export const Person: React.FC<{ c?: string }> = ({ c = '#fff' }) => <g fill={c}><circle cx={0} cy={-14} r={11} /><path d="M -20 14 Q -20 -2 0 -2 Q 20 -2 20 14 Z" /></g>;
const Coin = () => <g><circle r={26} fill="url(#gCoin)" stroke="#b97a0a" strokeWidth={4} /><text y={10} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={30} fill="#8a5a00">$</text></g>;
export const House = () => <g><path d="M -26 0 L 0 -24 L 26 0 Z" fill="#ff9f6b" /><rect x={-18} y={0} width={36} height={24} rx={3} fill="#ffd0a8" /><rect x={-5} y={8} width={10} height={16} rx={2} fill="#a8683c" /></g>;
const Pot = () => <g><path d="M -24 6 Q -24 -22 0 -24 Q 24 -22 24 6 Z" fill="url(#gPot)" stroke="#3b4156" strokeWidth={3} /><rect x={-30} y={4} width={60} height={9} rx={4} fill="#59607a" /></g>;

type Tile = { k: string; title: string; value: string; rule: string; icon: React.ReactNode; accent: string; at: number; col: number; row: number };
export const Hud: React.FC<{ f: number; tiles: Tile[]; hot?: Record<string, number>; plus?: { k: string; at: number; text: string }[] }> = ({ f, tiles, hot = {}, plus = [] }) => (
  <g>
    {tiles.map((t) => {
      if (f < t.at) return null;
      const p = Math.min(pop(f, t.at), 1.04), h = hot[t.k] ?? -999;
      const hp = f >= h && f < h + 14 ? 1 + 0.035 * Math.sin(((f - h) / 14) * Math.PI) : 1;
      const lit = f >= h && f < h + 20;
      const x = 14 + t.col * 530, y = 186 + t.row * 172;
      return (
        <g key={t.k} transform={`translate(${x + 244} ${y + 78}) scale(${p * hp}) translate(-244 -78)`}>
          <rect x={5} y={9} width={488} height={156} rx={30} fill="#000" opacity={0.3} />
          <rect x={0} y={0} width={488} height={156} rx={30} fill="url(#gTile)" stroke={t.accent} strokeWidth={lit ? 9 : 6} opacity={0.97} />
          <rect x={0} y={0} width={488} height={52} rx={30} fill={t.accent} opacity={lit ? 0.32 : 0.16} />
          <g transform="translate(54 80)">{t.icon}</g>
          <text x={104} y={42} fontFamily={FONT_HEAD} fontWeight={800} fontSize={30} fill={t.accent} letterSpacing={3}>{t.title}</text>
          <text x={104} y={112} fontFamily={FONT_HEAD} fontWeight={800} fontSize={70} fill="#fff">{t.value}</text>
          <text x={104} y={146} fontFamily={FONT} fontWeight={700} fontSize={27} fill="#c4cdf5">{t.rule}</text>
        </g>
      );
    })}
    {plus.map((q, i) => {
      const t = f - q.at;
      if (t < 0 || t > 34) return null;
      const tile = tiles.find((x) => x.k === q.k)!;
      return <text key={i} x={14 + tile.col * 530 + 440} y={186 + tile.row * 172 + 100 - t * 1.6} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={56} fill={tile.accent} stroke="#14182e" strokeWidth={8} paintOrder="stroke" opacity={clamp(1 - (t - 20) / 14)} transform={`scale(${Math.min(pop(f, q.at), 1.1)})`} style={{ transformOrigin: '0 0' }}>{q.text}</text>;
    })}
  </g>
);
export const T_CIT = (at: number, value = '1'): Tile => ({ k: 'cit', title: 'CITIZENS', value, rule: '1 follower = 1 citizen', icon: <Person c="#7be3ff" />, accent: '#7be3ff', at, col: 0, row: 0 });
export const T_TRE = (at: number, value = '$0'): Tile => ({ k: 'tre', title: 'TREASURY', value, rule: '1 like = $1', icon: <Coin />, accent: '#ffd84d', at, col: 1, row: 0 });

/* ------------------------------------------------------------------ citizens (future followers) */
const SK = ['#ffe2cc', '#f2b48c', '#c98458', '#8d5a3b', '#5e3b27'];
type Cz = { x: number; y: number; skin: number; hair: string; style: number; shirt: string; shirt2: string; pants: string; dress?: boolean; flip?: boolean };
export const CZ: Cz[] = [
  { x: 300, y: 1070, skin: 1, hair: '#2b190e', style: 0, shirt: '#ff6f9c', shirt2: '#d94a78', pants: '#3b4a86' },
  { x: 770, y: 1078, skin: 3, hair: '#120a06', style: 4, shirt: '#6ec6ff', shirt2: '#3a92d6', pants: '#2c3868', flip: true },
  { x: 215, y: 1150, skin: 0, hair: '#d9a441', style: 1, shirt: '#b48cff', shirt2: '#8a5fe0', pants: '#b48cff', dress: true },
  { x: 850, y: 1160, skin: 2, hair: '#3a2416', style: 2, shirt: '#ffb347', shirt2: '#e8892a', pants: '#8a5a33', dress: true, flip: true },
  { x: 410, y: 1192, skin: 4, hair: '#0d0806', style: 3, shirt: '#5fd490', shirt2: '#2f9e5f', pants: '#3b4a86' },
  { x: 680, y: 1198, skin: 0, hair: '#c0392b', style: 1, shirt: '#ffd84d', shirt2: '#d9a812', pants: '#5a6384', dress: true },
  { x: 120, y: 1085, skin: 2, hair: '#1a1a2e', style: 0, shirt: '#ff7e67', shirt2: '#d8523d', pants: '#2c3868' },
  { x: 930, y: 1110, skin: 1, hair: '#5a3318', style: 4, shirt: '#7be3ff', shirt2: '#3fb0d8', pants: '#3b4a86', flip: true },
];
export const Citizen: React.FC<{ c: Cz; f: number; at: number; opacity: number }> = ({ c, f, at, opacity }) => {
  if (f < at || opacity <= 0) return null;
  const p = Math.min(pop(f, at), 1.12);
  const sk = SK[c.skin];
  const bob = Math.sin(f * 0.14 + c.x) * 2;
  return (
    <g transform={`translate(${c.x} ${c.y}) scale(${GS * p * (c.flip ? -1 : 1)} ${GS * p})`} opacity={opacity}>
      <ellipse cx={4} cy={4} rx={74} ry={17} fill="#1f6e3e" opacity={0.5} />
      <g transform={`translate(0 ${bob})`}>
        {c.dress ? <path d="M -48 -112 L 48 -112 L 76 -16 L -76 -16 Z" fill={c.shirt2} /> : [-1, 1].map((sg) => <line key={sg} x1={sg * 22} y1={-108} x2={sg * 26} y2={-16} stroke={c.pants} strokeWidth={38} strokeLinecap="round" />)}
        {[-1, 1].map((sg) => <ellipse key={sg} cx={sg * 30} cy={-6} rx={32} ry={14} fill="#3b3550" />)}
        <rect x={-60} y={-228} width={120} height={132} rx={42} fill={c.shirt} />
        <path d="M -60 -210 Q -66 -150 -56 -100" fill="none" stroke="#fff" strokeWidth={9} opacity={0.35} strokeLinecap="round" />
        <path d="M 60 -200 Q 64 -150 56 -100 L 30 -100 Q 52 -150 40 -226 Z" fill="#000" opacity={0.1} />
        {[-1, 1].map((sg) => <g key={sg}><line x1={sg * 58} y1={-206} x2={sg * 84} y2={-136} stroke={c.shirt} strokeWidth={34} strokeLinecap="round" /><circle cx={sg * 86} cy={-128} r={17} fill={sk} /></g>)}
        <rect x={-20} y={-258} width={40} height={34} rx={14} fill={sk} />
        {c.style === 1 && <path d="M -62 -270 Q -80 -190 -58 -170 L -40 -250 Z M 62 -270 Q 80 -190 58 -170 L 40 -250 Z" fill={c.hair} />}
        {c.style === 2 && <circle cx={0} cy={-352} r={22} fill={c.hair} />}
        <circle cx={0} cy={-286} r={58} fill={sk} />
        <ellipse cx={-20} cy={-308} rx={24} ry={16} fill="#fff" opacity={0.22} />
        <path d="M 10 -236 Q 54 -246 56 -296 Q 58 -254 20 -232 Z" fill="#000" opacity={0.1} />
        <circle cx={-22} cy={-290} r={7.5} fill="#1a0f0a" /><circle cx={22} cy={-290} r={7.5} fill="#1a0f0a" />
        <circle cx={-19} cy={-293} r={2.6} fill="#fff" /><circle cx={25} cy={-293} r={2.6} fill="#fff" />
        <path d="M -16 -262 Q 0 -246 16 -262" fill="none" stroke="#7a2a2a" strokeWidth={5} strokeLinecap="round" />
        <circle cx={-40} cy={-268} r={9} fill="#ff7a8a" opacity={0.3} /><circle cx={40} cy={-268} r={9} fill="#ff7a8a" opacity={0.3} />
        {c.style === 0 && <path d="M -58 -290 C -60 -352 -10 -352 4 -344 C 30 -354 60 -330 58 -290 C 44 -318 20 -326 0 -322 C -26 -324 -46 -314 -58 -290 Z" fill={c.hair} />}
        {c.style === 1 && <path d="M -58 -284 C -64 -350 -8 -352 6 -344 C 34 -352 64 -330 58 -284 C 40 -318 12 -326 -4 -322 C -30 -324 -46 -312 -58 -284 Z" fill={c.hair} />}
        {c.style === 2 && <path d="M -58 -290 C -60 -348 -10 -350 4 -342 C 30 -350 60 -330 58 -290 C 44 -316 20 -324 0 -320 C -26 -322 -46 -312 -58 -290 Z" fill={c.hair} />}
        {c.style === 4 && [-44, -22, 0, 22, 44].map((x, i) => <circle key={i} cx={x} cy={-326 + Math.abs(x) * 0.25} r={22} fill={c.hair} />)}
      </g>
    </g>
  );
};

/* ------------------------------------------------------------------ treasury chest */
export const Chest: React.FC<{ x: number; y: number; bump?: number; open?: boolean; f?: number }> = ({ x, y, bump = 0, open = false, f = 0 }) => (
  <g transform={`translate(${x} ${y}) scale(${0.62 * (1 + bump * 0.1)})`}>
    <ellipse cx={0} cy={4} rx={118} ry={20} fill="#1f6e3e" opacity={0.5} />
    <rect x={-92} y={-112} width={184} height={112} rx={14} fill="url(#gCase)" stroke="#5a3318" strokeWidth={5} />
    <rect x={-92} y={-70} width={184} height={8} fill="#5a3318" opacity={0.4} />
    <rect x={-92} y={-112} width={22} height={112} fill="url(#gCoin)" stroke="#b97a0a" strokeWidth={3} /><rect x={70} y={-112} width={22} height={112} fill="url(#gCoin)" stroke="#b97a0a" strokeWidth={3} />
    {open ? (
      <g>
        <ellipse cx={0} cy={-112} rx={92} ry={16} fill="#3a2214" />
        <path d="M -92 -112 L -80 -196 Q 0 -222 80 -196 L 92 -112 Z" fill="url(#gCase)" stroke="#5a3318" strokeWidth={5} transform="translate(0 -6)" />
        <text x={0} y={-104} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={34} fill="#6b4a2c" opacity={0.7}>. . .</text>
        <g transform={`translate(${Math.sin(f * 0.04) * 60} ${-150 + Math.cos(f * 0.07) * 14})`} opacity={0.8}><ellipse rx={9} ry={5} fill="#d9d0b8" /><ellipse cx={-7} cy={-5} rx={7} ry={3} fill="#fff" opacity={0.7} /><ellipse cx={7} cy={-5} rx={7} ry={3} fill="#fff" opacity={0.7} /></g>
      </g>
    ) : (
      <g>
        <path d="M -92 -112 Q -92 -176 0 -180 Q 92 -176 92 -112 Z" fill="url(#gCase)" stroke="#5a3318" strokeWidth={5} />
        <path d="M -70 -128 Q -60 -164 -20 -168" fill="none" stroke="#fff" strokeWidth={6} strokeLinecap="round" opacity={0.3} />
        <rect x={-18} y={-132} width={36} height={34} rx={7} fill="url(#gCoin)" stroke="#8a6a10" strokeWidth={3} /><circle cx={0} cy={-117} r={5} fill="#8a5a00" />
      </g>
    )}
  </g>
);
export const CH = { x: 800, y: 1095 };

export const Heart: React.FC<{ s?: number }> = ({ s = 1 }) => <path transform={`scale(${s})`} d="M 0 18 C -34 -6 -22 -32 0 -14 C 22 -32 34 -6 0 18 Z" fill="#ff4d6d" stroke="#fff" strokeWidth={4} strokeLinejoin="round" />;

/* ------------------------------------------------------------------ beat 2: how it works */
export const GrRules: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const wFol = wf(cfg, 'follower'), wLike = wf(cfg, 'like'), wTre = wf(cfg, 'treasury');
  const keys = mkKeys(d, (g) => { const t = clamp(g / d), e = Easing.inOut(t); return { x: lerp(580, 600, e), y: lerp(1040, 1020, e), z: lerp(1.7, 1.28, e), r: lerp(-3, 2.5, e) }; }, [{ at: wFol, amt: 0.07 }, { at: wLike, amt: 0.07 }]);
  const mood = gregMood(cfg, f, { tilt: Math.sin(f * 0.09) * 2 });
  const fade = clamp(1 - (f - (wLike + 6)) / 10);
  const hl: Pt = f > wFol - 4 && f < wLike ? [-122 + Math.sin(f * 0.5) * 8, -298] : REST_L;
  // hearts fall into the chest, each one becomes a coin pop
  const hearts = Array.from({ length: 9 }, (_, i) => {
    const t = f - (wLike + 4 + i * 5);
    return { i, t, x: CH.x - 130 + ((i * 53) % 260), y0: 560 + (i % 3) * 60 };
  });
  const lastLand = hearts[8] ? hearts[8].t - 22 : 0;
  const bump = Math.max(0, ...hearts.map((h) => (h.t >= 22 && h.t < 30 ? 1 - (h.t - 22) / 8 : 0)));
  const before = (
    <g>
      <Chest x={CH.x} y={CH.y} bump={bump} />
      {CZ.map((c, i) => <Citizen key={i} c={c} f={f} at={wFol + 2 + i * 4} opacity={fade * 0.92} />)}
    </g>
  );
  const after = (
    <g>
      {CZ.map((c, i) => {
        const t = f - (wFol + 2 + i * 4);
        if (t < 0 || t > 40) return null;
        return <text key={i} x={c.x} y={c.y - GS * 380 - t * 1.4} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={58} fill="#7be3ff" stroke="#14182e" strokeWidth={9} paintOrder="stroke" opacity={clamp(1 - (t - 24) / 16)} transform={`scale(${Math.min(pop(f, wFol + 2 + i * 4), 1.1)})`} style={{ transformOrigin: `${c.x}px ${c.y}px` }}>+1</text>;
      })}
      {hearts.map((h) => {
        if (h.t < 0 || h.t > 40) return null;
        const y = Math.min(h.y0 + h.t * 22, CH.y - 120);
        const landed = h.t >= 22;
        if (!landed) return <g key={h.i} transform={`translate(${h.x + Math.sin(h.t * 0.3 + h.i) * 10} ${y}) rotate(${Math.sin(h.t * 0.3) * 14}) scale(1.5)`}><Heart /></g>;
        const u = h.t - 22;
        return (
          <g key={h.i} opacity={clamp(1 - u / 14)}>
            <g transform={`translate(${CH.x + (h.i % 3 - 1) * 24} ${CH.y - 140 - u * 5}) scale(${1 + Math.sin(u / 14 * Math.PI) * 0.15})`}><circle r={22} fill="url(#gCoin)" stroke="#b97a0a" strokeWidth={4} /><text y={8} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={26} fill="#8a5a00">$</text></g>
            <text x={CH.x + (h.i % 3 - 1) * 60} y={CH.y - 200 - u * 3} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={46} fill="#ffd84d" stroke="#14182e" strokeWidth={8} paintOrder="stroke">+$1</text>
          </g>
        );
      })}
    </g>
  );
  return (
    <>
      <Stage f={f} keys={keys} mood={mood} hl={hl} before={before} after={after} />
      <Hud f={f} tiles={[T_CIT(0), T_TRE(0)]} hot={{ cit: wFol, tre: wLike }} plus={[{ k: 'cit', at: wFol + 2, text: '+1' }, { k: 'tre', at: wLike + 26, text: '+$1' }]} />
    </>
  );
};

/* ------------------------------------------------------------------ beat 3: the numbers + army gag */
export const GrStats: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const wCit = wf(cfg, 'citizen'), wDol = wf(cfg, 'dollars'), wBld = wf(cfg, 'buildings'), wArm = wf(cfg, 'Army');
  const keys = mkKeys(d, (g) => { const t = clamp(g / d), e = Easing.inOut(t); return { x: lerp(560, 535, e), y: lerp(1050, 1040, e), z: lerp(2.5, 2.15, e), r: lerp(2, -2, e) }; }, [{ at: wCit, amt: 0.05 }, { at: wDol, amt: 0.05 }, { at: wBld, amt: 0.05 }, { at: wArm, amt: 0.07 }]);
  const helmet = f >= wArm + 2;
  const salute = clamp((f - (wArm + 4)) / 6);
  const mood = gregMood(cfg, f, { brow: -0.3 * clamp((f - wDol) / 6) * (1 - salute) + salute * 0.6, tilt: Math.sin(f * 0.07) * 1.2 + salute * 3 });
  const hr: Pt = [lerp(REST_R[0], 70, salute), lerp(REST_R[1], -352, salute)];
  const plotBlink = f >= wBld && f < wBld + 40 ? 0.5 + 0.5 * Math.sin((f - wBld) * 0.5) : 0;
  const before = (
    <g>
      <Chest x={CH.x} y={CH.y} open f={f} />
      {plotBlink > 0 && [[250, 1085], [790, 1100]].map(([x, y], i) => i === 0 && (
        <g key={i} transform={`translate(${x} ${y}) scale(1 0.5)`} opacity={plotBlink}><rect x={-84} y={-64} width={168} height={128} rx={14} fill="none" stroke="#ffd84d" strokeWidth={10} strokeDasharray="20 14" /></g>
      ))}
    </g>
  );
  const sq = f >= wArm + 2 && f < wArm + 10 ? 1 + 0.08 * Math.sin((f - wArm - 2) / 8 * Math.PI) : 1;
  return (
    <>
      <Stage f={f} keys={keys} mood={mood} hr={hr} helmet={helmet} before={before} />
      <Hud f={f} tiles={[T_CIT(0), T_TRE(0),
        { k: 'bld', title: 'BUILDINGS', value: '0', rule: 'every plot is empty', icon: <House />, accent: '#ff9f6b', at: wBld, col: 0, row: 1 },
        { k: 'arm', title: 'ARMY', value: '1', rule: "it's Greg", icon: <Pot />, accent: '#b7c4ff', at: wArm, col: 1, row: 1 }]}
        hot={{ cit: wCit, tre: wDol, bld: wBld, arm: wArm }} />
      {sq !== 1 && <rect x={0} y={0} width={1} height={1} fill="none" />}
    </>
  );
};

/* ------------------------------------------------------------------ beat 4: the whole country (map zoom-out) */
export const GrMap: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const sec = (s: number) => Math.round(s * 30);
  const zp = (g: number) => Easing.inOut(clamp(g / sec(1.9)));
  const keys = mkKeys(d, (g) => { const e = zp(g); return { x: lerp(548, 540, e), y: lerp(1030, 985, e), z: lerp(1.55, 0.47, e) * (1 + 0.012 * Math.sin(g * 0.04)), r: lerp(3, 0, e) }; });
  const c = camAt(keys, f, lin);
  const mapA = clamp((0.9 - c.z) / 0.35);
  const mood = gregMood(cfg, f, { brow: 0.2 });
  const pin = clamp((f - sec(1.5)) / 8);
  const after = (
    <g opacity={pin}>
      <g transform={`translate(${GX} ${GY - 250 - Math.abs(Math.sin(f * 0.18)) * 40}) scale(${2.6 * Math.min(pop(f, sec(1.5)), 1.1)})`}>
        <path d="M 0 0 C -30 -40 -30 -74 0 -78 C 30 -74 30 -40 0 0 Z" fill="#ff3b4e" stroke="#fff" strokeWidth={5} strokeLinejoin="round" /><circle cx={0} cy={-50} r={11} fill="#fff" />
      </g>
    </g>
  );
  // map furniture (screen space)
  const grid = Array.from({ length: 9 }, (_, i) => i);
  return (
    <>
      <Stage f={f} keys={keys} mood={mood} after={after} foreOn={mapA < 0.6} />
      <g opacity={mapA * 0.5} stroke="#fff" strokeWidth={3} strokeDasharray="12 16">
        {grid.map((i) => <line key={'v' + i} x1={120 * (i + 1)} y1={600} x2={120 * (i + 1)} y2={1360} />)}
        {[0, 1, 2, 3, 4, 5, 6].map((i) => <line key={'h' + i} x1={36} y1={660 + i * 110} x2={1044} y2={660 + i * 110} />)}
      </g>
      <g opacity={mapA}>
        <rect x={30} y={600} width={1020} height={760} rx={34} fill="none" stroke="#ffe14d" strokeWidth={10} strokeDasharray="30 16" />
        <g transform={`translate(940 1280) rotate(${Math.sin(f * 0.04) * 6})`}>
          <circle r={70} fill="#14182e" opacity={0.85} stroke="#ffe14d" strokeWidth={6} />
          <polygon points="0,-58 14,0 0,12 -14,0" fill="#ff3b4e" /><polygon points="0,58 14,0 0,-12 -14,0" fill="#fff" />
          <text y={-76} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={34} fill="#ffe14d" stroke="#14182e" strokeWidth={7} paintOrder="stroke">N</text>
        </g>
        <g transform={`translate(540 ${690 + (1 - mapA) * 30}) scale(${Math.min(pop(f, sec(0.9)), 1.05)})`}>
          <rect x={-330} y={-52} width={660} height={104} rx={52} fill="#14182e" stroke="#ffe14d" strokeWidth={8} />
          <text y={22} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={56} fill="#ffe14d" letterSpacing={3}>UNNAMED COUNTRY</text>
        </g>
      </g>
      <Hud f={f} tiles={[T_CIT(0), T_TRE(0)]} />
    </>
  );
};

/* ------------------------------------------------------------------ beat 5: the top comment decides */
const CommentCard: React.FC<{ f: number; at: number; user: string; text: string; badge?: string; bad?: boolean; y: number; rot?: number; hue: string }> = ({ f, at, user, text, badge, bad, y, rot = 0, hue }) => {
  if (f < at) return null;
  const p = Math.min(pop(f, at), 1.06);
  const w = 900;
  return (
    <g transform={`translate(540 ${y}) rotate(${rot * p}) scale(${p})`}>
      <rect x={-w / 2 + 8} y={-92 + 12} width={w} height={176} rx={36} fill="#000" opacity={0.28} />
      <rect x={-w / 2} y={-92} width={w} height={176} rx={36} fill="#fff" stroke={bad ? '#ff3b4e' : '#ffd84d'} strokeWidth={9} />
      <circle cx={-w / 2 + 84} cy={-6} r={50} fill={hue} /><circle cx={-w / 2 + 84} cy={-22} r={18} fill="#fff" opacity={0.9} /><path d={`M ${-w / 2 + 50} 28 Q ${-w / 2 + 84} -8 ${-w / 2 + 118} 28 Z`} fill="#fff" opacity={0.9} />
      <text x={-w / 2 + 164} y={-34} fontFamily={FONT_HEAD} fontWeight={800} fontSize={32} fill="#6b7390">{user}</text>
      <text x={-w / 2 + 164} y={34} fontFamily={FONT_HEAD} fontWeight={800} fontSize={54} fill="#1b1b2f">{text}</text>
      {badge && <g transform={`translate(${w / 2 - 20} -92) rotate(5)`}><rect x={-250} y={-30} width={270} height={60} rx={30} fill={bad ? '#ff3b4e' : '#ffd84d'} stroke="#1b1b2f" strokeWidth={5} /><text x={-115} y={12} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={30} fill={bad ? '#fff' : '#1b1b2f'}>{badge}</text></g>}
      <text x={w / 2 - 28} y={72} textAnchor="end" fontFamily={FONT} fontWeight={700} fontSize={24} fill="#9aa3c0">example</text>
    </g>
  );
};
export const GrComment: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const wCom = wf(cfg, 'comment'), wDec = wf(cfg, 'decision'), wLive = wf(cfg, 'live'), wBad = wf(cfg, 'bad');
  const keys = mkKeys(d, (g) => { const t = clamp(g / d); return { x: lerp(545, 540, t), y: lerp(1045, 1035, t), z: lerp(2.5, 2.9, Easing.inOut(t)), r: lerp(-2, 2, t) }; }, [{ at: wCom, amt: 0.05 }, { at: wLive, amt: 0.06 }, { at: wBad, amt: 0.06 }]);
  const worried = clamp((f - wLive) / 8), sad = clamp((f - wBad) / 8);
  const mood = gregMood(cfg, f, { brow: -worried * 0.9, look: [0, -4 * worried + 3], tilt: -worried * 3 + Math.sin(f * 0.07) });
  const cardOut = clamp((f - wBad + 4) / 6);
  const sweat = worried > 0.4 ? clamp((f - wLive - 8) / 6) : 0;
  return (
    <>
      <Stage f={f} keys={keys} mood={mood} />
      {sweat > 0 && <g transform={`translate(${590 + 0} ${640 + ((f * 3) % 70) * sweat})`} opacity={sweat}><path d="M 0 -22 Q 16 4 0 16 Q -16 4 0 -22 Z" fill="#9fdcff" stroke="#4aa8e8" strokeWidth={3} /></g>}
      <g opacity={1 - cardOut * 0.0}>
        {f < wBad - 4 + 6 ? <CommentCard f={f} at={wCom} user="@viewer" text="make Greg wear a crown" badge="TOP COMMENT" y={500 + Math.sin(f * 0.1) * 6} rot={-2} hue="#6ec6ff" /> : null}
        <CommentCard f={f} at={wBad} user="@another_viewer" text="ban all weekends" badge="TOP COMMENT" bad y={500 + Math.sin(f * 0.1) * 6} rot={2} hue="#ff7e67" />
      </g>
      {f >= wDec && f < wLive + 4 && (
        <g transform={`translate(540 590) rotate(-6) scale(${Math.min(pop(f, wDec), 1.1)})`}>
          <rect x={-250} y={-58} width={500} height={116} rx={22} fill="#ff3b4e" stroke="#fff" strokeWidth={9} />
          <text y={26} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={72} fill="#fff" letterSpacing={6}>DECISION</text>
        </g>
      )}
      <Hud f={f} tiles={[T_CIT(0), T_TRE(0)]} />
    </>
  );
};

/* ------------------------------------------------------------------ beat 6: name the country (poll) + follow / like */
export const Opt: React.FC<{ f: number; at: number; y: number; text: string; n: number; col: string }> = ({ f, at, y, text, n, col }) => {
  if (f < at) return null;
  const p = Math.min(pop(f, at), 1.05);
  return (
    <g transform={`translate(540 ${y}) scale(${p})`}>
      <rect x={-380 + 8} y={-52 + 10} width={760} height={104} rx={30} fill="#000" opacity={0.3} />
      <rect x={-380} y={-52} width={760} height={104} rx={30} fill="url(#gTile)" stroke={col} strokeWidth={7} />
      <circle cx={-318} cy={0} r={34} fill={col} /><text x={-318} y={16} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={44} fill="#14182e">{n}</text>
      <text x={-262} y={20} fontFamily={FONT_HEAD} fontWeight={800} fontSize={58} fill="#fff" letterSpacing={2}>{text}</text>
    </g>
  );
};
export const Btn: React.FC<{ f: number; at: number; x: number; label: string; sub: string; g1: string; g2: string; icon: React.ReactNode; id: string }> = ({ f, at, x, label, sub, g1, g2, icon, id }) => {
  if (f < at) return null;
  const p = Math.min(pop(f, at), 1.06) * (1 + 0.02 * Math.sin(f * 0.35));
  return (
    <g transform={`translate(${x} 1345) scale(${p})`}>
      <defs><linearGradient id={id} x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor={g1} /><stop offset="1" stopColor={g2} /></linearGradient></defs>
      <rect x={-240 + 6} y={-62 + 10} width={480} height={124} rx={62} fill="#000" opacity={0.3} />
      <rect x={-240} y={-62} width={480} height={124} rx={62} fill={`url(#${id})`} stroke="#fff" strokeWidth={8} />
      <g transform="translate(-170 0)">{icon}</g>
      <text x={-110} y={4} fontFamily={FONT_HEAD} fontWeight={800} fontSize={52} fill="#fff" stroke="#14182e" strokeWidth={8} paintOrder="stroke">{label}</text>
      <text x={-110} y={44} fontFamily={FONT_HEAD} fontWeight={800} fontSize={30} fill="#fff" opacity={0.95}>{sub}</text>
    </g>
  );
};
export const GrName: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const wName = wf(cfg, 'name'), wCom = wf(cfg, 'Comment'), wFol = wf(cfg, 'Follow'), wLike = wf(cfg, 'Like'), wTre = wf(cfg, 'treasury', 0), wDay = wf(cfg, 'Day');
  const keys = mkKeys(d, (g) => { const t = clamp(g / d); return { x: lerp(560, 540, t), y: lerp(950, 940, t), z: lerp(1.6, 1.5, Easing.inOut(t)), r: lerp(-2, 2.4, t) }; }, [{ at: wName, amt: 0.05 }, { at: wCom, amt: 0.04 }]);
  const excited = clamp((f - wCom) / 6);
  const mood = gregMood(cfg, f, { brow: 0.6 * excited, tilt: Math.sin(f * 0.09) * 2 });
  const hl: Pt = f >= wCom ? [-128 + Math.sin(f * 0.5) * 12, -300] : REST_L;
  const hr: Pt = f >= wCom ? [132 + Math.sin(f * 0.5 + 1) * 12, -300] : REST_R;
  // hearts + citizens popping in the world while the call to action is spoken
  const before = (
    <g>
      <Chest x={CH.x} y={CH.y} bump={f >= wLike && f < wLike + 12 ? 1 - (f - wLike) / 12 : 0} />
      {CZ.slice(0, 5).map((c, i) => <Citizen key={i} c={c} f={f} at={wFol + 2 + i * 3} opacity={clamp(1 - (f - (wFol + 40)) / 12) * 0.92} />)}
    </g>
  );
  return (
    <>
      <Stage f={f} keys={keys} mood={mood} hl={hl} hr={hr} before={before} />
      <Hud f={f} tiles={[T_CIT(0), T_TRE(0)]} hot={{ cit: wFol, tre: wLike }} />
      {f >= wName && f < wDay && (
        <g transform={`translate(540 410) scale(${Math.min(pop(f, wName), 1.06)})`}>
          <rect x={-330} y={-40} width={660} height={80} rx={40} fill="#ffe14d" stroke="#14182e" strokeWidth={7} />
          <text y={18} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={42} fill="#14182e" letterSpacing={2}>DAY 1: NAME THE COUNTRY</text>
        </g>
      )}
      <Opt f={f} at={wCom} y={540} n={1} text="GREGLAND" col="#7be3ff" />
      <Opt f={f} at={wCom + 6} y={664} n={2} text="NEW GREGORIA" col="#ffd84d" />
      <Opt f={f} at={wCom + 12} y={788} n={3} text="REPUBLIC OF GREG" col="#ff8fb8" />
      {f >= wCom + 18 && <text x={540} y={880} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={40} fill="#fff" stroke="#14182e" strokeWidth={8} paintOrder="stroke" opacity={clamp((f - wCom - 18) / 8)}>or comment your own</text>}
      <Btn f={f} at={wFol} x={290} label="FOLLOW" sub="= 1 CITIZEN" g1="#5fd8ff" g2="#2a8fd0" id="gBtnF" icon={<g><Person c="#fff" /><g transform="translate(22 -18)"><circle r={13} fill="#14182e" /><path d="M -7 0 H 7 M 0 -7 V 7" stroke="#fff" strokeWidth={4} strokeLinecap="round" /></g></g>} />
      <Btn f={f} at={wLike} x={790} label="LIKE" sub="= $1" g1="#ff7a9a" g2="#e0306a" id="gBtnL" icon={<g transform="scale(1.35)"><Heart /></g>} />
      {f >= wDay && (
        <g transform={`translate(540 410) scale(${Math.min(pop(f, wDay), 1.08)})`}>
          <rect x={-300} y={-44} width={600} height={88} rx={44} fill="#14182e" stroke="#ffe14d" strokeWidth={7} />
          <text y={18} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={44} fill="#ffe14d" letterSpacing={3}>SEE YOU ON DAY 2</text>
        </g>
      )}
    </>
  );
};
