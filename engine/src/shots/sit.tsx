// SITUATIONSHIP Day 1 – clay sets + realistic dark-mode phone UI, many cuts, camera zooms. Original art only.
import React from 'react';
import { useCurrentFrame, clamp, pop, noise1, Easing } from '../engine';
import { FONT_HEAD } from '../theme';
import type { ShotProps } from '../types';
import { wf } from './common';
import { Vig } from './greg4';
import { Guy, ClayDefs, G, Blob, RBox, Shd, dk, lite, mix } from './clay';
import type { GuyP } from './clay';
import { CPill, CBtn, Tag, way, lerp, ease } from './clay2';

export const sm = (f: number, a: number, b: number) => ease(clamp((f - a) / Math.max(1, b - a)));
export const eo = (t: number) => 1 - Math.pow(1 - clamp(t), 3);
const PF = "'Inter', 'DejaVu Sans', sans-serif";
const INKD = '#2c1838';
const BLUE = '#0a84ff';

/* ================================================================== text helpers */
const wrap = (t: string, n: number) => {
  const out: string[] = []; let cur = '';
  t.split(' ').forEach((w) => { if ((cur + ' ' + w).trim().length > n && cur) { out.push(cur); cur = w; } else cur = (cur + ' ' + w).trim(); });
  if (cur) out.push(cur); return out;
};

/* ================================================================== PHONE (realistic dark mode) */
export type Msg = { me?: boolean; t?: string; stamp?: string; typing?: boolean; receipt?: string };
const SW = 676, SHH = 1436, KB_H = 540;
type Item = Msg & { y: number; h: number; x: number; w: number; lines?: string[] };
export const chatLay = (msgs: Msg[], kb: boolean) => {
  const areaTop = 232, areaBot = kb ? SHH - KB_H - 104 : SHH - 128;
  let y = 262; const items: Item[] = [];
  msgs.forEach((m, i) => {
    if (m.stamp) { items.push({ ...m, y, h: 34, x: 0, w: SW }); y += 52; return; }
    if (m.receipt) { items.push({ ...m, y: y - 8, h: 26, x: 0, w: SW }); y += 26; return; }
    if (m.typing) { items.push({ ...m, y, h: 74, x: 24, w: 124 }); y += 92; return; }
    const lines = wrap(m.t ?? '', 22);
    const w = Math.max(...lines.map((l) => l.length)) * 17.2 + 48, h = lines.length * 44 + 30;
    items.push({ ...m, lines, y, h, w, x: m.me ? SW - 22 - w : 22 });
    const nx = msgs[i + 1];
    y += h + (nx && !nx.stamp && !nx.receipt && !!nx.me === !!m.me ? 7 : 22);
  });
  const scroll = Math.max(0, y - areaBot);
  items.forEach((it) => (it.y -= scroll));
  return { items, areaTop, areaBot };
};
export const PH = { x: 540, y: 980, s: 1 };
/** world centre of a chat item */
export const itemAt = (msgs: Msg[], kb: boolean, idx: number, P = PH): [number, number] => {
  const it = chatLay(msgs, kb).items[idx < 0 ? chatLay(msgs, kb).items.length + idx : idx];
  return [P.x + (it.x + it.w / 2 - SW / 2) * P.s, P.y + (it.y + it.h / 2 - SHH / 2) * P.s];
};
export const inputAt = (kb: boolean, P = PH): [number, number] => [P.x, P.y + ((kb ? SHH - KB_H - 86 : SHH - 112) + 34 - SHH / 2) * P.s];

const KROWS = ['qwertyuiop', 'asdfghjkl', 'zxcvbnm'];
const Keyboard: React.FC<{ hi?: string }> = ({ hi }) => {
  const top = SHH - KB_H, kw = 57.4, kh = 86, gap = 10;
  const key = (x: number, y: number, w: number, label: string, dark = false, k = '') => {
    const on = hi && k && hi === k;
    return (
      <g key={k + x + y}>
        <rect x={x} y={y + 2} width={w} height={kh} rx={10} fill="#000" opacity={0.5} />
        <rect x={x} y={y} width={w} height={kh} rx={10} fill={on ? '#9a9aa0' : dark ? '#3a3a3e' : '#626266'} />
        <text x={x + w / 2} y={y + kh / 2 + (label.length > 1 ? 9 : 12)} textAnchor="middle" fontFamily={PF} fontWeight={400} fontSize={label.length > 1 ? 26 : 36} fill="#fff">{label}</text>
      </g>
    );
  };
  const rows: React.ReactNode[] = [];
  KROWS.forEach((r, ri) => {
    const off = ri === 0 ? 6 : ri === 1 ? 6 + (kw + gap) / 2 : 6 + 1.5 * (kw + gap);
    r.split('').forEach((c, i) => rows.push(key(off + i * (kw + gap), top + 18 + ri * 106, kw, c, false, c)));
  });
  rows.push(key(6, top + 18 + 2 * 106, 82, '⇧', true, 'shift'));
  rows.push(key(SW - 88, top + 18 + 2 * 106, 82, '⌫', true, 'del'));
  rows.push(key(6, top + 18 + 3 * 106, 130, '123', true, '123'));
  rows.push(key(146, top + 18 + 3 * 106, 360, 'space', false, ' '));
  rows.push(key(516, top + 18 + 3 * 106, 154, 'return', true, 'ret'));
  // popup for pressed letter
  let popup = null;
  if (hi && hi.length === 1 && hi !== ' ') {
    KROWS.forEach((r, ri) => {
      const i = r.indexOf(hi); if (i < 0) return;
      const off = ri === 0 ? 6 : ri === 1 ? 6 + (kw + gap) / 2 : 6 + 1.5 * (kw + gap);
      const x = off + i * (kw + gap) + kw / 2, y = top + 18 + ri * 106;
      popup = <g><rect x={x - 42} y={y - 104} width={84} height={190} rx={16} fill="#77777c" /><text x={x} y={y - 36} textAnchor="middle" fontFamily={PF} fontSize={56} fill="#fff">{hi}</text></g>;
    });
  }
  return <g><rect x={0} y={top} width={SW} height={KB_H} fill="#232325" /><rect x={0} y={top} width={SW} height={2} fill="#3a3a3c" />{rows}{popup}</g>;
};
const StatusBar: React.FC<{ time: string }> = ({ time }) => (
  <g fill="#fff">
    <text x={84} y={56} textAnchor="middle" fontFamily={PF} fontWeight={600} fontSize={30}>{time}</text>
    {[0, 1, 2, 3].map((i) => <rect key={i} x={486 + i * 12} y={52 - 8 - i * 5} width={8} height={10 + i * 5} rx={2} />)}
    <path d="M 552 50 a 22 22 0 0 1 32 0 M 558 44 a 30 30 0 0 1 20 0" stroke="#fff" strokeWidth={0} />
    <g transform="translate(568 52)"><path d="M -16 -10 Q 0 -24 16 -10" stroke="#fff" strokeWidth={4} fill="none" strokeLinecap="round" /><path d="M -9 -3 Q 0 -11 9 -3" stroke="#fff" strokeWidth={4} fill="none" strokeLinecap="round" /><circle cx={0} cy={4} r={3.5} /></g>
    <rect x={598} y={34} width={46} height={22} rx={7} fill="none" stroke="#fff" strokeWidth={2.4} opacity={0.6} /><rect x={601} y={37} width={30} height={16} rx={4} /><rect x={646} y={41} width={3} height={8} rx={1.5} opacity={0.6} />
  </g>
);
export type PhoneP = {
  f: number; x?: number; y?: number; s?: number; mode?: 'chat' | 'lock' | 'off'; msgs?: Msg[]; kb?: boolean; input?: string; hi?: string;
  time?: string; notif?: { name: string; body: string; p: number }; bright?: number; send?: number; popLast?: number; shake?: number; dotsOn?: boolean;
};
export const Phone: React.FC<PhoneP> = ({ f, x = PH.x, y = PH.y, s = PH.s, mode = 'chat', msgs = [], kb = false, input = '', hi, time = '2:14', notif, bright = 1, send = 0, popLast = 999, shake = 0, dotsOn = true }) => {
  const sx = shake ? Math.sin(f * 2.6) * shake : 0;
  const L = chatLay(msgs, kb);
  const iy = kb ? SHH - KB_H - 86 : SHH - 112;
  const tail = input.length > 26 ? '…' + input.slice(-25) : input;
  const blink = Math.floor(f / 15) % 2 === 0;
  return (
    <g transform={`translate(${x + sx} ${y}) scale(${s})`}>
      <defs>
        <linearGradient id="phFrame" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stopColor="#c9c9d0" /><stop offset="0.3" stopColor="#6f6f78" /><stop offset="0.55" stopColor="#a9a9b2" /><stop offset="1" stopColor="#4a4a52" /></linearGradient>
        <linearGradient id="phGlare" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stopColor="#fff" stopOpacity={0.12} /><stop offset="0.4" stopColor="#fff" stopOpacity={0} /></linearGradient>
        <linearGradient id="phWall" x1="0" y1="0" x2="0.4" y2="1"><stop offset="0" stopColor="#1b1446" /><stop offset="0.55" stopColor="#5b2a7a" /><stop offset="1" stopColor="#d06a7a" /></linearGradient>
        <linearGradient id="phAv" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#ffb08a" /><stop offset="1" stopColor="#ff5f8f" /></linearGradient>
        <linearGradient id="phMe" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#2b95ff" /><stop offset="1" stopColor="#0a74f0" /></linearGradient>
        <clipPath id="phScr"><rect x={0} y={0} width={SW} height={SHH} rx={92} /></clipPath>
        <clipPath id="phArea"><rect x={0} y={L.areaTop} width={SW} height={L.areaBot - L.areaTop + 40} /></clipPath>
      </defs>
      <ellipse cx={18} cy={770} rx={380} ry={40} fill="#000" opacity={0.35} filter="url(#softBlur)" />
      <rect x={-376} y={-420} width={10} height={60} rx={4} fill="#7a7a82" /><rect x={-376} y={-330} width={10} height={110} rx={4} fill="#7a7a82" /><rect x={-376} y={-200} width={10} height={110} rx={4} fill="#7a7a82" /><rect x={366} y={-300} width={10} height={160} rx={4} fill="#7a7a82" />
      <rect x={-372} y={-752} width={744} height={1504} rx={118} fill="url(#phFrame)" />
      <rect x={-364} y={-744} width={728} height={1488} rx={111} fill="#08080a" />
      <g transform={`translate(${-SW / 2} ${-SHH / 2})`} clipPath="url(#phScr)">
        <rect x={0} y={0} width={SW} height={SHH} fill="#000" />
        {mode === 'lock' && (
          <g>
            <rect x={0} y={0} width={SW} height={SHH} fill="url(#phWall)" />
            <circle cx={150} cy={1100} r={260} fill="#ff8aa0" opacity={0.18} filter="url(#softBlur)" /><circle cx={560} cy={500} r={200} fill="#7a5cff" opacity={0.2} filter="url(#softBlur)" />
            <text x={SW / 2} y={250} textAnchor="middle" fontFamily={PF} fontWeight={500} fontSize={32} fill="#fff" opacity={0.85}>Friday, December 5</text>
            <text x={SW / 2} y={436} textAnchor="middle" fontFamily={PF} fontWeight={700} fontSize={196} fill="#fff" opacity={0.92} letterSpacing={-4}>{time}</text>
            {notif && notif.p > 0 && (
              <g transform={`translate(0 ${(1 - eo(notif.p)) * -90})`} opacity={clamp(notif.p * 2)}>
                <rect x={22} y={520} width={SW - 44} height={156} rx={40} fill="#2e2a3e" opacity={0.92} />
                <rect x={52} y={552} width={74} height={74} rx={18} fill="#34c76a" />
                <path d="M 89 572 c -20 0 -28 10 -28 20 c 0 7 4 13 11 16 l -3 10 l 12 -7 c 3 1 5 1 8 1 c 20 0 28 -10 28 -20 c 0 -10 -8 -20 -28 -20 z" fill="#fff" />
                <text x={148} y={580} fontFamily={PF} fontWeight={700} fontSize={31} fill="#fff">{notif.name}</text>
                <text x={SW - 50} y={580} textAnchor="end" fontFamily={PF} fontSize={25} fill="#fff" opacity={0.6}>now</text>
                <text x={148} y={626} fontFamily={PF} fontSize={31} fill="#fff" opacity={0.92}>{notif.body}</text>
              </g>
            )}
            <circle cx={110} cy={SHH - 150} r={50} fill="#000" opacity={0.3} /><circle cx={SW - 110} cy={SHH - 150} r={50} fill="#000" opacity={0.3} />
            <rect x={SW / 2 - 70} y={SHH - 22} width={140} height={9} rx={4.5} fill="#fff" opacity={0.85} />
          </g>
        )}
        {mode === 'chat' && (
          <g>
            <g clipPath="url(#phArea)">
              {L.items.map((it, i) => {
                if (it.stamp) return <text key={i} x={SW / 2} y={it.y + 26} textAnchor="middle" fontFamily={PF} fontWeight={600} fontSize={22} fill="#8e8e93">{it.stamp}</text>;
                if (it.receipt) return <text key={i} x={SW - 30} y={it.y + 20} textAnchor="end" fontFamily={PF} fontWeight={500} fontSize={21} fill="#8e8e93">{it.receipt}</text>;
                if (it.typing) {
                  if (!dotsOn) return null;
                  return (
                    <g key={i}>
                      <circle cx={it.x + 4} cy={it.y + it.h + 2} r={9} fill="#2c2c2e" /><circle cx={it.x - 6} cy={it.y + it.h + 14} r={5} fill="#2c2c2e" />
                      <rect x={it.x} y={it.y} width={it.w} height={it.h} rx={37} fill="#2c2c2e" />
                      {[0, 1, 2].map((k) => <circle key={k} cx={it.x + 34 + k * 28} cy={it.y + 37} r={9} fill="#8e8e93" opacity={0.35 + 0.65 * Math.max(0, Math.sin(f * 0.32 - k * 0.9))} />)}
                    </g>
                  );
                }
                const p = i >= popLast ? Math.min(pop(f, popLast === i ? 0 : 0), 1) : 1;
                const sc = i === L.items.length - 1 && popLast <= f ? Math.min(pop(f, popLast), 1.06) : 1;
                const cx = it.me ? it.x + it.w : it.x, cy = it.y + it.h;
                return (
                  <g key={i} transform={`translate(${cx} ${cy}) scale(${i === L.items.length - 1 && popLast < 900 ? (f < popLast ? 0 : sc) : 1}) translate(${-cx} ${-cy})`} opacity={p}>
                    <rect x={it.x} y={it.y} width={it.w} height={it.h} rx={Math.min(36, it.h / 2)} fill={it.me ? 'url(#phMe)' : '#2c2c2e'} />
                    {(!msgs[msgs.indexOf(it as any) + 1] || true) && <path d={it.me ? `M ${it.x + it.w - 20} ${it.y + it.h - 22} q 6 18 22 22 q -18 2 -30 -8 z` : `M ${it.x + 20} ${it.y + it.h - 22} q -6 18 -22 22 q 18 2 30 -8 z`} fill={it.me ? '#0a74f0' : '#2c2c2e'} />}
                    {it.lines!.map((l, k) => <text key={k} x={it.x + 24} y={it.y + 47 + k * 44} fontFamily={PF} fontWeight={400} fontSize={33} fill="#fff">{l}</text>)}
                  </g>
                );
              })}
            </g>
            {/* header */}
            <rect x={0} y={0} width={SW} height={L.areaTop} fill="#161618" opacity={0.97} />
            <rect x={0} y={L.areaTop - 1} width={SW} height={1.5} fill="#2e2e30" />
            <path d="M 52 108 l -20 22 l 20 22" stroke={BLUE} strokeWidth={6} fill="none" strokeLinecap="round" strokeLinejoin="round" />
            <circle cx={SW / 2} cy={128} r={48} fill="url(#phAv)" />
            <text x={SW / 2} y={144} textAnchor="middle" fontFamily={PF} fontWeight={600} fontSize={42} fill="#fff">M</text>
            <text x={SW / 2} y={208} textAnchor="middle" fontFamily={PF} fontWeight={500} fontSize={24} fill="#fff">Maya ›</text>
            <StatusBar time={time} />
            <rect x={SW / 2 - 96} y={16} width={192} height={56} rx={28} fill="#000" />
            {/* input */}
            <rect x={0} y={iy - 18} width={SW} height={SHH - iy + 18} fill="#000" />
            <circle cx={46} cy={iy + 34} r={29} fill="#2c2c2e" /><path d={`M 46 ${iy + 20} v 28 M 32 ${iy + 34} h 28`} stroke="#9a9a9e" strokeWidth={4.5} strokeLinecap="round" />
            <rect x={88} y={iy} width={SW - 108} height={68} rx={34} fill="#000" stroke="#3a3a3c" strokeWidth={2.5} />
            {input ? <text x={112} y={iy + 45} fontFamily={PF} fontSize={32} fill="#fff">{tail}</text> : <text x={112} y={iy + 45} fontFamily={PF} fontSize={32} fill="#5a5a5e">Text Message</text>}
            {blink && <rect x={input ? 112 + tail.length * 16.6 + 2 : 108} y={iy + 16} width={3.5} height={38} rx={1.5} fill={BLUE} />}
            {input && (
              <g transform={`translate(${SW - 56} ${iy + 34}) scale(${1 + send * 0.25})`}>
                {send > 0 && <circle r={40} fill={BLUE} opacity={0.3 * send} />}
                <circle r={25} fill={BLUE} /><path d="M 0 12 V -11 M -10 -1 L 0 -12 L 10 -1" stroke="#fff" strokeWidth={4.5} fill="none" strokeLinecap="round" strokeLinejoin="round" />
              </g>
            )}
            {kb ? <Keyboard hi={hi} /> : <rect x={SW / 2 - 70} y={SHH - 22} width={140} height={9} rx={4.5} fill="#fff" opacity={0.85} />}
          </g>
        )}
        {mode === 'off' && <rect x={0} y={0} width={SW} height={SHH} fill="#050507" />}
        {bright < 1 && <rect x={0} y={0} width={SW} height={SHH} fill="#000" opacity={1 - bright} />}
        <rect x={0} y={0} width={SW} height={SHH} fill="url(#phGlare)" />
      </g>
    </g>
  );
};

/* ================================================================== props */
export const PhoneBack: React.FC<{ lit?: number }> = ({ lit = 1 }) => (
  <g transform="translate(30 -6)">
    <rect x={-40} y={-66} width={80} height={130} rx={16} fill={G('#2e2e36')} />
    <rect x={-30} y={-56} width={30} height={30} rx={8} fill="#1a1a20" /><circle cx={-22} cy={-48} r={6} fill="#3a3a50" /><circle cx={-8} cy={-34} r={6} fill="#3a3a50" />
    {lit > 0 && <rect x={-44} y={-70} width={88} height={6} rx={3} fill="#bfe2ff" opacity={0.7 * lit} />}
  </g>
);
export const IceCoffee: React.FC = () => (
  <g transform="translate(0 -30)">
    <path d="M -26 -50 L 26 -50 L 20 40 Q 0 46 -20 40 Z" fill="#dff2ff" opacity={0.55} />
    <path d="M -24 -24 L 24 -24 L 20 38 Q 0 44 -20 38 Z" fill={G('#a86a3c')} />
    <rect x={-16} y={-36} width={16} height={14} rx={3} fill="#fff" opacity={0.7} transform="rotate(12 -8 -29)" /><rect x={4} y={-30} width={14} height={13} rx={3} fill="#fff" opacity={0.7} />
    <rect x={4} y={-96} width={8} height={70} rx={4} fill="#ff7aa8" transform="rotate(8 8 -60)" />
    <rect x={-28} y={-54} width={56} height={8} rx={4} fill="#fff" opacity={0.8} />
  </g>
);

/* ================================================================== sets (world 1080x1920) */
export type JP = Partial<GuyP>;
const JORDAN_PHONE = (f: number, j: JP, buzz = 0) => ({ hl: [-30 + (j.dy ?? 0) * 0, -118] as [number, number], hr: [30, -118] as [number, number], hands: ['fist', 'fist'] as any, hold: <g transform={`translate(${buzz ? Math.sin(f * 2.4) * 5 * buzz : 0} 0)`}><PhoneBack lit={1} /></g> });
export const Bedroom: React.FC<{ f: number; day?: number; clock?: string; j?: JP; buzz?: number; cob?: number; flash?: number; dark?: number }> = ({ f, day = 0, clock = '2:14', j = {}, buzz = 0, cob = 0, flash = 0, dark = 1 }) => {
  const wallT = mix('#272c5c', '#a9c4f0', day), wallB = mix('#1a1d44', '#7f9fd8', day);
  const skyT = mix('#0b1030', '#5ab4ff', day), skyB = mix('#2a3470', '#cfeeff', day);
  const hp = JORDAN_PHONE(f, j, buzz);
  return (
    <g>
      <defs>
        <linearGradient id="brWall" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor={wallT} /><stop offset="1" stopColor={wallB} /></linearGradient>
        <linearGradient id="brSky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor={skyT} /><stop offset="1" stopColor={skyB} /></linearGradient>
        <radialGradient id="brGlow"><stop offset="0" stopColor="#bfe2ff" stopOpacity={0.55} /><stop offset="1" stopColor="#bfe2ff" stopOpacity={0} /></radialGradient>
        <radialGradient id="brLamp"><stop offset="0" stopColor="#ffcf7a" stopOpacity={0.5} /><stop offset="1" stopColor="#ffcf7a" stopOpacity={0} /></radialGradient>
      </defs>
      <g filter="url(#clayBlur)">
        <rect x={-600} y={-600} width={2300} height={2300} fill="url(#brWall)" />
        {Array.from({ length: 40 }, (_, i) => <circle key={i} cx={-500 + (i % 10) * 220 + (Math.floor(i / 10) % 2) * 110} cy={300 + Math.floor(i / 10) * 220} r={8} fill="#fff" opacity={0.06} />)}
      </g>
      {/* window */}
      <g transform="translate(80 420)">
        <rect x={-20} y={-20} width={380} height={440} rx={24} fill={G('#e8dcc8')} />
        <rect x={0} y={0} width={340} height={400} rx={10} fill="url(#brSky)" />
        <circle cx={240} cy={110 + day * 40} r={42} fill={day > 0.5 ? '#ffe680' : '#fff4d0'} opacity={0.95} />
        {day < 0.5 && [[40, 60], [120, 140], [300, 40], [70, 220], [200, 260]].map((p, i) => <circle key={i} cx={p[0]} cy={p[1]} r={3} fill="#fff" opacity={(0.5 + 0.4 * Math.sin(f * 0.1 + i)) * (1 - day * 2)} />)}
        {[[0, 300, 70], [70, 250, 60], [130, 320, 80], [210, 270, 60], [270, 300, 70]].map((b, i) => <g key={i}><rect x={b[0]} y={b[1]} width={b[2]} height={400 - b[1]} fill={mix('#141a40', '#7a8fc0', day)} />{[0, 1].map((r) => <rect key={r} x={b[0] + 14} y={b[1] + 16 + r * 36} width={14} height={16} rx={3} fill={day < 0.5 ? '#ffd878' : '#d9e6ff'} opacity={0.85} />)}</g>)}
        <rect x={164} y={0} width={12} height={400} fill={G('#e8dcc8')} /><rect x={0} y={194} width={340} height={12} fill={G('#e8dcc8')} />
        <path d="M -30 -30 Q 40 200 10 430 L -40 430 Z" fill={G('#8a5fbf')} /><path d="M 370 -30 Q 300 200 330 430 L 380 430 Z" fill={G('#8a5fbf')} />
      </g>
      {/* poster + string lights */}
      <g transform="translate(640 470) rotate(3)"><rect x={0} y={0} width={230} height={300} rx={8} fill={G('#ff7e67')} /><circle cx={115} cy={120} r={62} fill="#ffd166" /><rect x={30} y={210} width={170} height={20} rx={8} fill="#2c1838" opacity={0.6} /><rect x={60} y={244} width={110} height={14} rx={6} fill="#2c1838" opacity={0.4} /></g>
      <path d="M -40 380 Q 270 470 540 400 Q 810 330 1120 420" stroke="#3a2f4a" strokeWidth={3} fill="none" />
      {Array.from({ length: 13 }, (_, i) => { const t = i / 12, x = -40 + t * 1160, y = t < 0.5 ? 380 + Math.sin(t * Math.PI * 2) * 60 : 400 - Math.sin((t - 0.5) * Math.PI * 2) * 50; return <g key={i}><circle cx={x} cy={y + 14} r={28} fill="#ffd27a" opacity={0.12 + 0.06 * Math.sin(f * 0.1 + i)} /><circle cx={x} cy={y + 14} r={9} fill="#ffe2a0" /></g>; })}
      {/* bed */}
      <g filter="url(#clayT)">
        <RBox x={240} y={820} w={720} h={520} r={70} c="#6b5a9e" spec={false} />
        <RBox x={270} y={850} w={660} h={70} r={34} c="#7d6cb2" />
        <RBox x={330} y={1030} w={540} h={210} r={80} c="#eef0fa" />
      </g>
      {/* nightstand + clock + lamp */}
      <g filter="url(#clayT)">
        <Shd x={1040} y={1600} w={110} />
        <RBox x={950} y={1300} w={190} h={300} r={20} c="#b07a4c" />
        <rect x={970} y={1370} width={150} height={10} rx={5} fill={dk('#b07a4c', 0.25)} /><circle cx={1045} cy={1430} r={9} fill={G('#e6c28a')} />
        <RBox x={960} y={1226} w={140} h={74} r={16} c="#26262e" />
        <RBox x={1080} y={1100} w={46} h={126} r={18} c="#f0d6a0" />
      </g>
      <text x={1030} y={1278} textAnchor="middle" fontFamily="'DejaVu Sans Mono', monospace" fontWeight={700} fontSize={44} fill="#ff4a4a">{clock}</text>
      <rect x={-600} y={-600} width={2300} height={2300} fill="#070820" opacity={0.32 * (1 - day) * dark} />
      <ellipse cx={1100} cy={1110} rx={150} ry={150} fill="url(#brLamp)" opacity={0.6} />
      <ellipse cx={600} cy={1180} rx={300} ry={300} fill="url(#brGlow)" opacity={0.7 * (1 - day * 0.8)} />
      {/* jordan */}
      <Guy who="jordan" x={600} y={1450} s={1.5} f={f} seed={4} {...hp} {...j} glow={(j.glow ?? 1)} />
      {/* blanket over legs */}
      <g filter="url(#clayT)">
        <path d="M 190 1330 Q 300 1290 420 1316 Q 520 1340 600 1322 Q 700 1302 800 1324 Q 900 1342 1010 1310 L 1060 1800 L 140 1800 Z" fill={G('#4f7fd0')} />
        {[1400, 1480, 1560].map((y, i) => <path key={i} d={`M 180 ${y} Q 600 ${y + 26} 1030 ${y - 4}`} stroke="#fff" strokeWidth={10} opacity={0.18} fill="none" />)}
        <Blob cx={460} cy={1390} rx={140} ry={42} c="#5a8ad8" spec /><Blob cx={750} cy={1400} rx={140} ry={42} c="#5a8ad8" spec />
      </g>
      {/* cobwebs */}
      {cob > 0 && <g opacity={cob} stroke="#e8e8f0" strokeWidth={2} fill="none">
        {[[-10, 380, 1], [1090, 380, -1]].map(([cx, cy, k], i) => <g key={i}>{[0, 1, 2, 3, 4].map((a) => <line key={a} x1={cx} y1={cy} x2={cx + k * Math.cos(a * 0.38) * 260} y2={cy + Math.sin(a * 0.38) * 260} />)}{[60, 120, 180, 240].map((r) => <path key={r} d={`M ${cx + k * r} ${cy} Q ${cx + k * r * 0.8} ${cy + r * 0.5} ${cx + k * r * 0.4} ${cy + r * 0.9}`} />)}</g>)}
        <path d="M 500 930 Q 600 1000 700 930 M 520 930 L 600 1000 L 680 930 M 600 930 V 1000" />
        <path d="M 540 1250 q 60 40 120 0" />
      </g>}
      {cob > 0 && Array.from({ length: 18 }, (_, i) => <circle key={i} cx={100 + ((i * 137) % 900)} cy={500 + ((i * 263 + f * 2) % 1100)} r={3} fill="#fff" opacity={0.25 * cob} />)}
      {flash > 0 && <ellipse cx={630} cy={1150} rx={420} ry={420} fill="url(#brGlow)" opacity={flash} />}
    </g>
  );
};
export const Cafe: React.FC<{ f: number; m?: JP }> = ({ f, m = {} }) => (
  <g>
    <defs>
      <linearGradient id="cfWall" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#f6dfc0" /><stop offset="1" stopColor="#ecc9a0" /></linearGradient>
      <linearGradient id="cfSky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#8fd3ff" /><stop offset="1" stopColor="#e4f6ff" /></linearGradient>
      <radialGradient id="cfLamp"><stop offset="0" stopColor="#ffd98a" stopOpacity={0.6} /><stop offset="1" stopColor="#ffd98a" stopOpacity={0} /></radialGradient>
    </defs>
    <g filter="url(#clayBlur)"><rect x={-600} y={-600} width={2300} height={2300} fill="url(#cfWall)" /></g>
    <g transform="translate(40 380)">
      <rect x={-20} y={-20} width={500} height={640} rx={24} fill={G('#3d5c4a')} />
      <rect x={0} y={0} width={460} height={600} rx={10} fill="url(#cfSky)" />
      <circle cx={360} cy={110} r={50} fill="#fff6c0" />
      {[[10, 320, 110, '#ffb3a0'], [130, 260, 120, '#bfe0ff'], [260, 340, 100, '#ffe08a'], [360, 300, 100, '#c9b4ff']].map((b, i) => <g key={i}><rect x={b[0] as number} y={b[1] as number} width={b[2] as number} height={600 - (b[1] as number)} fill={b[3] as string} />{[0, 1, 2].map((r) => <rect key={r} x={(b[0] as number) + 20} y={(b[1] as number) + 24 + r * 60} width={24} height={34} rx={4} fill="#fff" opacity={0.7} />)}</g>)}
      <rect x={0} y={540} width={460} height={60} fill="#9aa0b4" />
      <Blob cx={120} cy={420} rx={80} ry={90} c="#5fbf6f" spec={false} /><rect x={114} y={480} width={14} height={80} fill="#8a5a3c" />
      <rect x={225} y={0} width={10} height={600} fill={G('#3d5c4a')} />
      <text x={230} y={90} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={44} fill="#3d5c4a" opacity={0.0}>.</text>
    </g>
    <g transform="translate(640 560)">
      <rect x={0} y={0} width={380} height={300} rx={18} fill={G('#2f4a3c')} />
      {['ICED LATTE  5', 'MATCHA  6', 'DRIP  3', 'CROISSANT  4'].map((t, i) => <text key={i} x={30} y={70 + i * 60} fontFamily={FONT_HEAD} fontWeight={700} fontSize={30} fill="#f4f0e0" opacity={0.92}>{t}</text>)}
    </g>
    {[300, 820].map((x, i) => <g key={i}><line x1={x} y1={-200} x2={x} y2={300} stroke="#3a2a20" strokeWidth={4} /><path d={`M ${x - 60} 300 Q ${x} 220 ${x + 60} 300 Z`} fill={G('#3d5c4a')} /><ellipse cx={x} cy={360} rx={180} ry={160} fill="url(#cfLamp)" /><circle cx={x} cy={306} r={14} fill="#fff3c0" /></g>)}
    <g filter="url(#clayT)">
      <RBox x={520} y={1040} w={620} h={300} r={20} c="#b8794a" spec={false} />
      <RBox x={500} y={1010} w={660} h={44} r={16} c="#f3ead8" />
      <RBox x={830} y={880} w={170} h={140} r={22} c="#c9ccd6" /><rect x={860} y={920} width={110} height={40} rx={8} fill="#2e2e38" />
      <g transform="translate(700 1010)"><rect x={-26} y={-60} width={52} height={60} rx={8} fill={G('#ffffff')} /><rect x={-26} y={-42} width={52} height={16} fill="#ff9b7a" /></g>
    </g>
    <g filter="url(#clayT)"><RBox x={-40} y={1170} w={160} h={170} r={24} c="#e8885f" /><Blob cx={40} cy={1110} rx={110} ry={120} c="#5ab86a" /></g>
    <rect x={-600} y={1300} width={2300} height={800} fill="#d9b48a" />
    {Array.from({ length: 12 }, (_, i) => <rect key={i} x={-200 + i * 140} y={1300} width={70} height={800} fill="#c99f72" opacity={0.5} transform={`skewX(${(i - 6) * 4})`} />)}
    <Guy who="maya" x={420} y={1500} s={1.5} f={f} seed={7} holdR={<IceCoffee />} hr={[64, -128]} {...m} />
  </g>
);
export const Lounge: React.FC<{ f: number; dre?: JP; kiki?: JP; third?: number; phoneHeld?: boolean }> = ({ f, dre = {}, kiki = {}, third = 0, phoneHeld }) => (
  <g>
    <defs><linearGradient id="lgWall" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#f2a96a" /><stop offset="1" stopColor="#e08a52" /></linearGradient><radialGradient id="lgLamp"><stop offset="0" stopColor="#fff0b0" stopOpacity={0.6} /><stop offset="1" stopColor="#fff0b0" stopOpacity={0} /></radialGradient></defs>
    <g filter="url(#clayBlur)"><rect x={-600} y={-600} width={2300} height={2300} fill="url(#lgWall)" />{Array.from({ length: 16 }, (_, i) => <rect key={i} x={-500 + i * 140} y={-600} width={60} height={1800} fill="#fff" opacity={0.05} />)}</g>
    {[[110, 470, 220, 170, '#5ec4d8'], [380, 430, 160, 210, '#ff7e9e'], [600, 480, 260, 160, '#ffd166']].map((p, i) => <g key={i} transform={`translate(${p[0]} ${p[1]})`}><rect x={-12} y={-12} width={(p[2] as number) + 24} height={(p[3] as number) + 24} rx={10} fill={G('#3a2a2a')} /><rect x={0} y={0} width={p[2] as number} height={p[3] as number} rx={6} fill={p[4] as string} /><circle cx={(p[2] as number) / 2} cy={(p[3] as number) / 2} r={(p[3] as number) * 0.25} fill="#fff" opacity={0.5} /></g>)}
    <ellipse cx={950} cy={700} rx={220} ry={220} fill="url(#lgLamp)" />
    <g filter="url(#clayT)">
      <rect x={944} y={720} width={12} height={560} rx={6} fill={G('#3a3a44')} /><path d="M 890 740 L 1010 740 L 980 640 L 920 640 Z" fill={G('#fff0b0')} />
      <RBox x={20} y={950} w={1040} h={330} r={70} c="#5a72d6" spec={false} />
      <RBox x={60} y={1080} w={960} h={170} r={50} c="#6a84e6" />
      <g transform="translate(150 1060) rotate(-10)"><RBox x={-50} y={-50} w={100} h={100} r={30} c="#ffd166" /></g>
      <g transform="translate(930 1060) rotate(12)"><RBox x={-50} y={-50} w={100} h={100} r={30} c="#ff7e9e" /></g>
    </g>
    <rect x={-600} y={1290} width={2300} height={800} fill="#8f5f44" />
    <ellipse cx={540} cy={1480} rx={520} ry={120} fill={G('#f4e2c0')} />
    <Guy who="dre" x={320} y={1520} s={1.45} f={f} seed={8} {...dre} />
    <Guy who="kiki" x={720} y={1520} s={1.45} f={f} seed={9} {...kiki} />
    {third > 0 && <Guy who="newb" x={lerp(1300, 990, eo(third))} y={1540} s={1.3} f={f} seed={10} walk={third < 1} face={{ mouth: 'grin', brow: 0.4 }} />}
  </g>
);
export const CalFlip: React.FC<{ f: number; idx: number; since: number }> = ({ f, idx, since }) => {
  const days = ['TUE', 'WED', 'THU', 'FRI'], p = sm(f, since, since + 6);
  return (
    <g>
      <rect x={-600} y={-600} width={2300} height={2300} fill="#141634" />
      {Array.from({ length: 14 }, (_, i) => <circle key={i} cx={(i * 211) % 1100} cy={300 + ((i * 397) % 1300)} r={40 + (i % 4) * 22} fill={['#ffd27a', '#7a8cff', '#ff7aa0'][i % 3]} opacity={0.12} filter="url(#softBlur)" />)}
      <g filter="url(#clayT)">
        <Shd x={540} y={1250} w={300} />
        <RBox x={290} y={640} w={500} h={600} r={40} c="#f6f1e6" />
        <RBox x={290} y={640} w={500} h={150} r={40} c="#e8524a" />
        {[400, 680].map((x) => <rect key={x} x={x - 12} y={606} width={24} height={70} rx={12} fill={G('#8a8a98')} />)}
      </g>
      <text x={540} y={1060} textAnchor="middle" fontFamily="'Anton', sans-serif" fontSize={250} fill="#2c1838">{days[idx]}</text>
      <text x={540} y={745} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={48} fill="#fff" letterSpacing={6}>DECEMBER</text>
      {idx > 0 && p < 1 && (
        <g transform={`translate(0 ${-p * 380})`} opacity={1 - p}>
          <rect x={300} y={790} width={480} height={440} rx={30} fill="#f6f1e6" />
          <text x={540} y={1060} textAnchor="middle" fontFamily="'Anton', sans-serif" fontSize={250} fill="#2c1838">{days[idx - 1]}</text>
        </g>
      )}
    </g>
  );
};

/* ================================================================== UI */
export const SitHud: React.FC<{ f: number; conf: number; friends: number; hotC?: number; hotF?: number }> = ({ f, conf, friends, hotC = -99, hotF = -99 }) => {
  const b = (h: number) => 1 + 0.12 * Math.exp(-Math.max(0, f - h) / 6) * (f >= h ? 1 : 0);
  return (
    <g>
      <g transform={`translate(350 268) scale(${b(hotC)})`}>
        <rect x={-300} y={-52} width={600} height={104} rx={52} fill="#141420" opacity={0.82} />
        <text x={-262} y={-10} fontFamily={FONT_HEAD} fontWeight={800} fontSize={26} fill="#fff" opacity={0.85} letterSpacing={2}>CONFIDENCE</text>
        <rect x={-262} y={8} width={400} height={24} rx={12} fill="#ffffff" opacity={0.18} />
        <rect x={-262} y={8} width={400 * conf / 100} height={24} rx={12} fill="#ff5f8f" />
        <text x={270} y={30} textAnchor="end" fontFamily={FONT_HEAD} fontWeight={800} fontSize={52} fill="#fff">{Math.round(conf)}%</text>
      </g>
      <g transform={`translate(860 268) scale(${b(hotF)})`}>
        <rect x={-160} y={-52} width={320} height={104} rx={52} fill="#141420" opacity={0.82} />
        <text x={-122} y={-10} fontFamily={FONT_HEAD} fontWeight={800} fontSize={26} fill="#fff" opacity={0.85} letterSpacing={2}>FRIENDS</text>
        <text x={-122} y={36} fontFamily={FONT_HEAD} fontWeight={800} fontSize={48} fill="#fff">{friends}</text>
        <path d="M 96 4 m -22 0 a 22 22 0 1 0 44 0 a 22 22 0 1 0 -44 0 M 60 46 q 36 -40 72 0" fill="#ffffff" opacity={0.85} transform="translate(-8 -10) scale(0.9)" />
      </g>
    </g>
  );
};
export const Stamp: React.FC<{ f: number; at: number; until?: number; text: string; col: string; y?: number; rot?: number; size?: number }> = ({ f, at, until = 1e9, text, col, y = 820, rot = -8, size = 120 }) => {
  if (f < at || f >= until) return null;
  const t = clamp((f - at) / 6), sc = lerp(2.2, 1, eo(t)), w = text.length * size * 0.47 + 90;
  return (
    <g transform={`translate(540 ${y}) rotate(${rot}) scale(${sc})`} opacity={clamp(t * 2)}>
      <rect x={-w / 2} y={-size * 0.78} width={w} height={size * 1.36} rx={24} fill="#fff" opacity={0.88} />
      <rect x={-w / 2 + 10} y={-size * 0.78 + 10} width={w - 20} height={size * 1.36 - 20} rx={18} fill="none" stroke={col} strokeWidth={12} />
      <text y={size * 0.36} textAnchor="middle" fontFamily="'Anton', sans-serif" fontSize={size} fill={col} letterSpacing={4}>{text}</text>
    </g>
  );
};
export const Say: React.FC<{ f: number; at: number; until?: number; x: number; y: number; text: string; col?: string; tail?: number; size?: number }> = ({ f, at, until = 1e9, x, y, text, col = '#ffffff', tail = 0, size = 38 }) => {
  if (f < at || f >= until) return null;
  const lines = wrap(text, 16), w = Math.max(...lines.map((l) => l.length)) * size * 0.62 + 60, h = lines.length * size * 1.2 + 40;
  const p = Math.min(pop(f, at), 1.06);
  return (
    <g transform={`translate(${x} ${y}) scale(${p})`}>
      <ellipse cx={0} cy={h / 2 + 40} rx={w / 2 - 20} ry={10} fill="url(#shadowG)" />
      <path d={`M ${tail - 18} ${h / 2 - 4} L ${tail * 1.6} ${h / 2 + 44} L ${tail + 22} ${h / 2 - 4} Z`} fill={G(col)} />
      <rect x={-w / 2} y={-h / 2} width={w} height={h} rx={Math.min(40, h / 2)} fill={G(col)} />
      {lines.map((l, i) => <text key={i} y={-h / 2 + 20 + size * 0.95 + i * size * 1.2} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={size} fill={INKD}>{l}</text>)}
    </g>
  );
};
export const Chip: React.FC<{ f: number; at: number; until?: number; text: string; y?: number; col?: string; tc?: string; size?: number }> = ({ f, at, until = 1e9, text, y = 470, col = '#141420', tc = '#fff', size = 54 }) => {
  if (f < at || f >= until) return null;
  const w = text.length * size * 0.62 + 90, p = Math.min(pop(f, at), 1.06);
  return <g transform={`translate(540 ${y}) scale(${p})`}><rect x={-w / 2} y={-size * 0.95} width={w} height={size * 1.75} rx={size * 0.87} fill={col} opacity={0.9} /><text y={size * 0.36} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={size} fill={tc} letterSpacing={2}>{text}</text></g>;
};
export const Comment: React.FC<{ f: number; at: number; y: number; name: string; text: string; col: string; from?: number }> = ({ f, at, y, name, text, col, from = 1 }) => {
  if (f < at) return null;
  const p = eo((f - at) / 9);
  return (
    <g transform={`translate(${540 + from * (1 - p) * 900} ${y})`}>
      <rect x={-400} y={-56} width={800} height={112} rx={30} fill="#fff" opacity={0.96} />
      <circle cx={-338} cy={0} r={34} fill={col} /><text x={-338} y={12} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={32} fill="#fff">{name[1].toUpperCase()}</text>
      <text x={-288} y={-10} fontFamily={PF} fontWeight={700} fontSize={28} fill="#555">{name}</text>
      <text x={-288} y={32} fontFamily={PF} fontWeight={600} fontSize={34} fill="#111">{text}</text>
    </g>
  );
};
export const OptBar: React.FC<{ f: number; at: number; y: number; n: string; label: string; col: string }> = ({ f, at, y, n, label, col }) => {
  if (f < at) return null;
  const p = Math.min(pop(f, at), 1.05) * (1 + 0.04 * Math.sin((f - at) * 0.2));
  return (
    <g transform={`translate(540 ${y}) scale(${p})`}>
      <ellipse cx={0} cy={56} rx={380} ry={12} fill="url(#shadowG)" />
      <rect x={-420} y={-50} width={840} height={100} rx={50} fill={G(col)} />
      <rect x={-380} y={-42} width={760} height={11} rx={5} fill="#fff" opacity={0.3} />
      <circle cx={-360} cy={0} r={34} fill="#fff" /><text x={-360} y={15} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={44} fill={INKD}>{n}</text>
      <text x={-300} y={17} fontFamily={PF} fontWeight={700} fontSize={50} fill={INKD}>{label}</text>
    </g>
  );
};

/* ================================================================== shot engine: segments with their own camera + hard cuts */
export type Seg = { at: number; cam: number[][]; draw: (lf: number) => React.ReactNode; ui?: (lf: number) => React.ReactNode; roll?: number };
export const Shot: React.FC<{ f: number; segs: Seg[]; punches?: number[]; ui?: React.ReactNode; conf: number; friends: number; hotC?: number; hotF?: number; vig?: number }> = ({ f, segs, punches = [], ui, conf, friends, hotC, hotF, vig = 0.45 }) => {
  let i = 0; for (let k = 0; k < segs.length; k++) if (f >= segs[k].at) i = k;
  const sg = segs[i], lf = f - sg.at;
  let [x, y, z] = way(lf, sg.cam);
  let k = 1; for (const p of punches) { const t = f - p; if (t >= 0) k += 0.06 * Math.exp(-t / 6); }
  if (i > 0) k += 0.05 * Math.exp(-lf / 5);
  z *= k; x += noise1(f * 0.045, 5) * 5; y += noise1(f * 0.05, 6) * 5;
  const r = noise1(f * 0.03, 7) * 0.5 + (sg.roll ?? 0);
  const flash = i > 0 && lf < 4 ? (1 - lf / 4) * 0.35 : 0;
  return (
    <>
      <g transform={`translate(540 960) rotate(${r}) scale(${z}) translate(${-x} ${-y})`}>{sg.draw(lf)}</g>
      <Vig a={vig} />
      <defs><linearGradient id="stTop" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#07070e" stopOpacity={0.78} /><stop offset="0.7" stopColor="#07070e" stopOpacity={0.35} /><stop offset="1" stopColor="#07070e" stopOpacity={0} /></linearGradient>
        <linearGradient id="stBot" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stopColor="#07070e" stopOpacity={0.55} /><stop offset="1" stopColor="#07070e" stopOpacity={0} /></linearGradient></defs>
      <rect x={0} y={0} width={1080} height={400} fill="url(#stTop)" />
      <rect x={0} y={1300} width={1080} height={620} fill="url(#stBot)" />
      {sg.ui && sg.ui(lf)}
      <SitHud f={f} conf={conf} friends={friends} hotC={hotC} hotF={hotF} />
      {ui}
      {flash > 0 && <rect width={1080} height={1920} fill="#fff" opacity={flash} />}
      <ClayDefs />
    </>
  );
};
export const even = (n: number) => Math.max(0, Math.round(n));

/* ================================================================== threads */
export const T1: Msg[] = [
  { stamp: 'Tue 9:38 PM' },
  { me: true, t: 'ok real talk. i had the best time saturday' },
  { me: true, t: 'like genuinely one of the best nights i have had in a while' },
  { me: true, t: 'anyway no pressure lol' },
  { t: 'haha' },
];
export const T2: Msg[] = [...T1, { stamp: 'Today 2:14 AM' }, { t: 'hey stranger' }];
export const T3: Msg[] = [...T2, { typing: true }];
const LONG = 'omg hey!! i was literally just thinking about you. how have you been? i have been good. like really good. not waiting on my phone or anything lol';
export const typed = (txt: string, lf: number, a: number, b: number) => txt.slice(0, Math.floor(txt.length * clamp((lf - a) / Math.max(1, b - a))));
const keyOf = (s: string) => { const c = s.slice(-1).toLowerCase(); return /[a-z ]/.test(c) ? c : undefined; };

/* ================================================================== 1. HOOK */
export const StHook: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const wHaha = wf(cfg, 'haha'), wThat = wf(cfg, "That's"), wHaha2 = wf(cfg, 'haha', 1), wThree = wf(cfg, 'Three'), wDays = wf(cfg, 'days'), wAgo = wf(cfg, 'ago');
  const hh = itemAt(T1, false, -1), top = itemAt(T1, false, 1);
  const segs: Seg[] = [
    { at: 0, cam: [[0, 540, top[1] + 150, 1.45], [wHaha - 6, 540, hh[1] - 80, 1.6], [wHaha + 10, hh[0] + 60, hh[1], 2.2], [wThat, hh[0] + 60, hh[1], 2.3]],
      draw: (lf) => <Phone f={f} msgs={T1} popLast={wHaha} bright={sm(lf, 0, 12)} /> },
    { at: even(wThat), cam: [[0, 520, top[1] + 150, 1.55], [wHaha2 - wThat, 520, top[1] + 160, 1.62]], draw: () => <Phone f={f} msgs={T1} /> },
    { at: even(wHaha2), cam: [[0, hh[0] + 20, hh[1] + 10, 3.6], [wThree - wHaha2, hh[0] + 20, hh[1] + 10, 4.2]], roll: -3, draw: () => <Phone f={f} msgs={T1} /> },
    { at: even(wThree), cam: [[0, 540, 920, 1.25], [d - wThree, 540, 930, 1.4]],
      draw: (lf) => <CalFlip f={lf} idx={lf >= wAgo - wThree ? 3 : lf >= wDays - wThree ? 2 : 1} since={lf >= wAgo - wThree ? wAgo - wThree : lf >= wDays - wThree ? wDays - wThree : 0} /> },
  ];
  return <Shot f={f} segs={segs} punches={[wHaha, wHaha2, wAgo]} conf={40} friends={2}
    ui={<>
      <Chip f={f} at={wThat} until={wHaha2} text="HIM: 3 TEXTS. HER: haha" y={470} size={46} />
      <Chip f={f} at={wAgo} text="3 DAYS AGO" y={470} col="#ff4d6d" />
    </>} />;
};

/* ================================================================== 2. JORDAN */
export const StJordan: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const wJ = wf(cfg, 'Jordan'), wHe = wf(cfg, 'He'), wStar = wf(cfg, 'staring'), wHaha = wf(cfg, 'haha'), wSev = wf(cfg, 'seventy-two');
  const hh = itemAt(T1, false, -1);
  const tl = (lf: number) => clamp(lf / (d - wSev - 6));
  const segs: Seg[] = [
    { at: 0, cam: [[0, 590, 1150, 1.0], [wHe, 600, 1150, 1.25]], draw: () => <Bedroom f={f} j={{ face: { eyes: 'open', mouth: 'flat', look: [0, 7] } }} /> },
    { at: even(wHe), cam: [[0, 600, 1130, 2.1], [wHaha - wHe, 600, 1120, 2.6]], draw: (lf) => <Bedroom f={f} j={{ face: { eyes: lf > wStar - wHe ? 'wide' : 'open', mouth: lf > wStar - wHe ? 'o' : 'flat', look: [0, 8], sweat: sm(lf, 20, 40) } }} /> },
    { at: even(wHaha), cam: [[0, hh[0], hh[1], 3.0], [wSev - wHaha, hh[0], hh[1], 3.4]], draw: () => <Phone f={f} msgs={T1} /> },
    { at: even(wSev), cam: [[0, 560, 1050, 1.0], [d - wSev, 560, 1060, 1.06]],
      draw: (lf) => { const t = tl(lf), h = Math.floor(t * 72); const day = (Math.sin(t * Math.PI * 6 - Math.PI / 2) + 1) / 2; return <Bedroom f={f} day={day} clock={`${((h + 2) % 12) + 1}:${String((lf * 7) % 60).padStart(2, '0')}`} j={{ messy: t, face: { eyes: 'half', mouth: 'flat', look: [0, 8], sweat: t } }} />; } },
  ];
  return <Shot f={f} segs={segs} punches={[wJ, wStar, wSev]} conf={40} friends={2}
    ui={<>
      {f < wHe && <Tag f={f} at={wJ} x={540} y={580} name="JORDAN" sub="OVERTHINKER" col="#9fc4ff" s={1.15} />}
      {f >= wSev && <Chip f={f} at={wSev} text={`${Math.min(72, Math.floor(tl(f - wSev) * 72))} HOURS`} y={480} size={70} />}
    </>} />;
};

/* ================================================================== 3. MAYA */
export const StMaya: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const wMaya = wf(cfg, 'Maya'), wShe = wf(cfg, 'She'), wJust = wf(cfg, 'just'), wJ = wf(cfg, 'Jordan'), wBas = wf(cfg, 'basically'), wTheir = wf(cfg, 'Their'), wFr = wf(cfg, 'friends'), wSit = wf(cfg, 'situationship');
  const segs: Seg[] = [
    { at: 0, cam: [[0, 520, 1100, 1.0], [wShe, 470, 1130, 1.2]], draw: () => <Cafe f={f} m={{ face: { mouth: 'grin', eyes: 'open', brow: 0.3 } }} /> },
    { at: even(wShe), cam: [[0, 470, 1160, 1.9], [wJ - wShe, 470, 1150, 2.1]],
      draw: (lf) => <Cafe f={f} m={{ face: { mouth: lf > wJust - wShe ? 'smirk' : 'talk', brow: 0.5, look: [4, 0] }, hl: lf > wJust - wShe ? [-96, -200] : undefined, hands: ['open', 'open'] }} /> },
    { at: even(wJ), cam: [[0, 540, 960, 1.0], [wTheir - wJ, 540, 960, 1.05]],
      draw: (lf) => (
        <g>
          <defs><clipPath id="spL"><rect x={0} y={0} width={538} height={1920} /></clipPath><clipPath id="spR"><rect x={542} y={0} width={538} height={1920} /></clipPath></defs>
          <g clipPath="url(#spL)"><g transform="translate(270 1060) scale(0.95) translate(-600 -1180)"><Bedroom f={f} j={{ face: { mouth: lf > wBas - wJ ? 'grin' : 'smile', eyes: 'open', brow: 0.4 }, hl: [-30, -118] }} /></g></g>
          <g clipPath="url(#spR)"><g transform="translate(810 1060) scale(0.95) translate(-420 -1220)"><Cafe f={f} m={{ face: { mouth: 'flat', eyes: 'half', brow: 0, look: [-6, 0] } }} /></g></g>
          <rect x={537} y={0} width={6} height={1920} fill="#fff" />
          <Say f={lf} at={wBas - wJ - 10} x={270} y={720} text="WE ARE BASICALLY DATING" col="#bfe0ff" size={34} />
          <Say f={lf} at={0} x={810} y={720} text="WE ARE JUST TALKING" col="#ffd1e0" size={34} />
        </g>
      ) },
    { at: even(wTheir), cam: [[0, 540, 1080, 1.0], [wSit - wTheir, 530, 1100, 1.2], [d - wTheir, 530, 1100, 1.1]],
      draw: (lf) => { const pt = lf >= wSit - wTheir; return <Lounge f={f} dre={{ face: { mouth: pt ? 'grin' : 'smirk', brow: 0.6, look: [6, 0] }, hr: pt ? [100, -190] : undefined, hands: ['open', pt ? 'point' : 'open'] }} kiki={{ face: { mouth: pt ? 'grin' : 'smirk', brow: 0.6, look: [-6, 0] }, hl: pt ? [-100, -190] : undefined, hands: [pt ? 'point' : 'open', 'open'] }} />; } },
  ];
  return <Shot f={f} segs={segs} punches={[wMaya, wBas, wSit]} conf={40} friends={2}
    ui={<>
      {f < wShe && <Tag f={f} at={wMaya} x={540} y={580} name="MAYA" sub="UNREADABLE" col="#ffc2d6" s={1.15} />}
      {f >= wShe && f < wJ && <Say f={f} at={wJust} x={700} y={760} text="WE ARE JUST TALKING" col="#ffd1e0" tail={-90} />}
      {f >= wTheir && f < wSit && <><Tag f={f} at={wFr} x={320} y={760} name="DRE" sub="BAD ADVICE" col="#9ff0c8" /><Tag f={f} at={wFr + 6} x={720} y={760} name="KIKI" sub="WORSE ADVICE" col="#ffd59a" /></>}
      <Stamp f={f} at={wSit} text="SITUATIONSHIP" col="#e0306a" y={860} size={104} />
    </>} />;
};

/* ================================================================== 4. RULES */
export const StRules: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const wEv = wf(cfg, 'Every'), wLike = wf(cfg, 'like'), wConf = wf(cfg, 'confidence'), wEv2 = wf(cfg, 'Every', 1), wFol = wf(cfg, 'follow'), wFr = wf(cfg, 'friend'), wTer = wf(cfg, 'terrible'), wAdv = wf(cfg, 'advice'), wAnd = wf(cfg, 'And'), wCom = wf(cfg, 'comment'), wSends = wf(cfg, 'sends');
  const conf = f >= wConf ? 41 : 40, friends = f >= wFr ? 3 : 2;
  const ip = inputAt(true);
  const segs: Seg[] = [
    { at: 0, cam: [[0, 560, 1120, 1.15], [wEv, 580, 1130, 1.3]], draw: () => <Bedroom f={f} j={{ face: { eyes: 'half', mouth: 'flat', look: [0, 8] } }} /> },
    { at: even(wEv), cam: [[0, 600, 1100, 1.5], [wConf - wEv, 600, 1080, 1.7], [wEv2 - wEv, 600, 1090, 1.6]],
      draw: (lf) => { const up = lf >= wConf - wEv; return (
        <g>
          <Bedroom f={f} j={up ? { face: { eyes: 'wide', mouth: 'grin', brow: 0.7 }, hl: [-30, -118], hr: [62, -272], hands: ['fist', 'fist'], hold: <PhoneBack /> } : { face: { eyes: 'open', mouth: 'smile', look: [0, 8] } }} />
          {Array.from({ length: 7 }, (_, i) => { const t = (lf - (wLike - wEv) - i * 6) / 40; if (t < 0 || t > 1) return null; return <path key={i} transform={`translate(${470 + i * 40 + Math.sin(t * 6 + i) * 20} ${1480 - t * 560}) scale(${0.9 + (i % 3) * 0.2})`} d="M 0 26 C -44 -6 -34 -48 0 -22 C 34 -48 44 -6 0 26 Z" fill={G('#ff5f8f')} opacity={1 - t * 0.6} />; })}
        </g>
      ); } },
    { at: even(wEv2), cam: [[0, 540, 1120, 1.0], [wTer - wEv2, 560, 1110, 1.05], [wAnd - wEv2, 560, 1110, 1.12]],
      draw: (lf) => <Lounge f={f} third={sm(lf, wFr - wEv2 - 6, wFr - wEv2 + 16)} dre={{ face: { mouth: lf > wTer - wEv2 ? 'talk' : 'smirk', brow: 0.6 } }} kiki={{ face: { mouth: lf > wAdv - wEv2 ? 'talk' : 'smile', brow: 0.6 } }} /> },
    { at: even(wAnd), cam: [[0, 540, ip[1] - 60, 1.15], [wSends - wAnd - 4, 540, ip[1] - 40, 1.2], [wSends - wAnd + 6, ip[0] + 240, ip[1], 2.2], [d - wAnd, ip[0] + 240, ip[1], 2.3]],
      draw: (lf) => <Phone f={f} msgs={T1} kb bright={lf > wSends - wAnd - 6 ? 1 : 0.4} input={lf > wSends - wAnd - 6 ? 'your comment here' : ''} send={lf > wSends - wAnd ? 0.5 + 0.5 * Math.sin(lf * 0.4) : 0} /> },
  ];
  return <Shot f={f} segs={segs} punches={[wLike, wConf, wFol, wTer, wCom, wSends]} conf={conf} friends={friends} hotC={wConf} hotF={wFr}
    ui={<>
      <Chip f={f} at={0} until={wEv} text="HOW THIS WORKS" y={470} />
      <Chip f={f} at={wLike} until={wEv2} text="1 LIKE = +1% CONFIDENCE" y={470} col="#ff5f8f" size={46} />
      <Chip f={f} at={wFol} until={wAnd} text="1 FOLLOW = 1 FRIEND" y={470} col="#2fa874" size={50} />
      {f >= wEv2 && f < wAnd && <><Say f={f} at={wTer} x={330} y={640} text="SEND HER A 4 MINUTE VOICE MEMO" col="#c8f5de" tail={0} size={34} /><Say f={f} at={wAdv + 4} x={740} y={680} text="REPLY WITH JUST K" col="#ffe0b0" tail={0} size={34} /></>}
      {f >= wAnd && <>
        {f < wSends - 4 && <><Comment f={f} at={wCom} y={620} name="@lexi.v" text="tell her you missed her" col="#ff6b8b" from={-1} />
        <Comment f={f} at={wCom + 8} y={750} name="@bigmike" text="do NOT text back" col="#3a9bdc" />
        <Comment f={f} at={wCom + 16} y={880} name="@jay.dn" text="send a meme and leave" col="#2fa874" from={-1} /></>}
        <Chip f={f} at={wCom} text="COMMENT = HIS NEXT TEXT" y={470} col="#0a84ff" size={46} />
      </>}
    </>} />;
};

/* ================================================================== 5. TEXTS */
export const StTexts: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const wHap = wf(cfg, 'happens'), wMaya = wf(cfg, 'Maya'), wTexts = wf(cfg, 'texts'), wHey = wf(cfg, 'Hey'), wJ = wf(cfg, 'Jordan'), wDel = wf(cfg, 'Deletes'), wTypes = wf(cfg, 'types', 1), wShe = wf(cfg, 'typing'), wStop = wf(cfg, 'she'), wStopped = wf(cfg, 'stopped'), wShe2 = wf(cfg, 'typing', 1);
  const sb = itemAt(T2, false, -1), ip = inputAt(true), dots = itemAt(T3, true, -1);
  const DEL0 = even(wDel), TY0 = even(wJ);
  const segs: Seg[] = [
    { at: 0, cam: [[0, 600, 1140, 1.2], [wHap - 2, 600, 1140, 1.25], [wHap + 8, 600, 1110, 1.9], [wMaya, 600, 1110, 2.0]],
      draw: (lf) => { const up = lf >= wHap; return <Bedroom f={f} buzz={up ? 1 : 0} flash={up ? Math.exp(-(lf - wHap) / 8) * 0.8 : 0} j={{ face: up ? { eyes: 'wide', mouth: 'gasp', brow: 0.9, sweat: 1 } : { eyes: 'closed', mouth: 'flat', tilt: 8 }, dy: up ? -10 : 0 }} />; } },
    { at: even(wMaya), cam: [[0, 540, 760, 1.3], [wHey - wMaya, 540, 720, 1.55]], draw: (lf) => <Phone f={f} mode="lock" time="2:14" shake={lf < 14 ? 4 : 0} notif={{ name: 'Maya', body: 'Sent you a message', p: sm(lf, wTexts - wMaya, wTexts - wMaya + 8) }} /> },
    { at: even(wHey), cam: [[0, sb[0] - 60, sb[1] - 20, 2.1], [wJ - wHey, sb[0] - 40, sb[1] - 30, 2.5]], draw: () => <Phone f={f} msgs={T2} popLast={wHey} time="2:14" /> },
    { at: TY0, cam: [[0, 540, ip[1] + 60, 1.25], [DEL0 - TY0, 520, ip[1] + 40, 1.45]],
      draw: (lf) => { const s = typed(LONG, lf, 4, DEL0 - TY0 - 4); return <Phone f={f} msgs={T2} kb input={s} hi={lf % 4 < 2 ? keyOf(s) : undefined} time="2:14" />; } },
    { at: DEL0, cam: [[0, 520, ip[1] + 40, 1.45], [even(wTypes) - DEL0, ip[0] - 60, ip[1] + 10, 1.9]],
      draw: (lf) => { const n = Math.floor(LONG.length * (1 - clamp(lf / 18))); return <Phone f={f} msgs={T2} kb input={LONG.slice(0, n)} hi={n > 0 && lf % 3 < 2 ? 'del' : undefined} time="2:25" />; } },
    { at: even(wTypes), cam: [[0, 600, 1110, 2.2], [wShe - wTypes, 600, 1120, 2.5]],
      draw: (lf) => <Bedroom f={f} j={{ face: { eyes: 'narrow', mouth: 'flat', brow: -0.6, look: [0, 8], sweat: 1 }, hl: [-30 + Math.sin(lf * 1.9) * 4, -118], hr: [30 + Math.sin(lf * 2.3) * 4, -118] }} /> },
    { at: even(wShe - 10), cam: [[0, 540, dots[1] - 120, 1.6], [wStop - wShe + 10, dots[0] + 30, dots[1], 2.8]], draw: () => <Phone f={f} msgs={T3} kb input="hey" time="2:26" /> },
    { at: even(wStop), cam: [[0, 600, 1110, 2.3], [wShe2 - wStop, 600, 1110, 2.6]], draw: () => <Bedroom f={f} j={{ face: { eyes: 'wide', mouth: 'gasp', brow: 1, sweat: 1, look: [0, 8] } }} /> },
    { at: even(wShe2 - 6), cam: [[0, dots[0] + 30, dots[1], 2.6], [d - wShe2 + 6, dots[0] + 30, dots[1], 3.6]], roll: 2, draw: () => <Phone f={f} msgs={T3} kb input="hey" time="2:26" /> },
  ];
  return <Shot f={f} segs={segs} punches={[wHap, wHey, wDel, wStopped, wShe2]} conf={41} friends={3}
    ui={<>
      {f >= TY0 && f < DEL0 && <Chip f={f} at={TY0} text={`TYPING  ${Math.floor(11 * clamp((f - TY0) / (DEL0 - TY0)))}:${String(Math.floor((60 * 11 * clamp((f - TY0) / (DEL0 - TY0))) % 60)).padStart(2, '0')}`} y={470} size={56} />}
      <Chip f={f} at={DEL0} until={even(wTypes)} text="DELETED" y={470} col="#ff4d6d" size={60} />
      <Chip f={f} at={wStopped} until={even(wShe2 - 6)} text="SHE STOPPED" y={470} col="#ff4d6d" size={60} />
      <Chip f={f} at={wShe2} text="TYPING AGAIN..." y={470} size={56} />
    </>} />;
};

/* ================================================================== 6. STAKES */
export const StStakes: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const wFast = wf(cfg, 'fast'), wDesp = wf(cfg, 'desperate'), wWait = wf(cfg, 'Wait'), wLong = wf(cfg, 'long'), wDist = wf(cfg, 'distant'), wAnd = wf(cfg, 'And'), wSends = wf(cfg, 'sends'), wUn = wf(cfg, 'unsend');
  const ip = inputAt(false);
  const segs: Seg[] = [
    { at: 0, cam: [[0, 600, 1130, 1.3], [wDesp, 600, 1110, 1.8], [wWait, 600, 1110, 1.9]],
      draw: (lf) => <g>
        <Bedroom f={f} j={{ face: { eyes: 'wide', mouth: 'grin', brow: 0.8, look: [0, 8] }, hl: [-30 + Math.sin(lf * 2.6) * 6, -118], hr: [30 + Math.sin(lf * 3.1) * 6, -118] }} />
        {lf > wFast - 4 && Array.from({ length: 10 }, (_, i) => <line key={i} x1={300 + i * 60} y1={1000 + ((i * 97 + lf * 30) % 400)} x2={300 + i * 60} y2={1060 + ((i * 97 + lf * 30) % 400)} stroke="#fff" strokeWidth={5} opacity={0.4} strokeLinecap="round" />)}
      </g> },
    { at: even(wWait), cam: [[0, 560, 1060, 1.0], [wDist - wWait, 580, 1090, 1.2], [wAnd - wWait, 590, 1100, 1.3]],
      draw: (lf) => { const t = clamp(lf / (wDist - wWait)); const day = (Math.sin(t * Math.PI * 8 - Math.PI / 2) + 1) / 2; return <Bedroom f={f} day={day} cob={t} clock={`${(Math.floor(lf * 1.7) % 12) + 1}:${String((lf * 13) % 60).padStart(2, '0')}`} j={{ messy: 1, face: { eyes: 'half', mouth: 'flat', look: [0, 8] } }} />; } },
    { at: even(wAnd), cam: [[0, 540, ip[1] - 200, 1.4], [wUn - wAnd - 6, ip[0] + 200, ip[1], 2.6], [d - wAnd, ip[0] + 220, ip[1], 3.0]],
      draw: (lf) => <Phone f={f} msgs={T2} input="hey :)" send={lf > wSends - wAnd ? 0.6 + 0.4 * Math.sin(lf * 0.5) : 0} /> },
  ];
  return <Shot f={f} segs={segs} punches={[wDesp, wDist, wUn]} conf={41} friends={3}
    ui={<>
      {f < wWait && <Chip f={f} at={wFast} text="REPLIED IN 0.3 SEC" y={470} size={54} />}
      <Stamp f={f} at={wDesp} until={even(wWait)} text="DESPERATE" col="#e0306a" y={760} />
      {f >= wWait && f < wAnd && <Chip f={f} at={wLong} text="2 WEEKS LATER" y={470} size={56} />}
      {f < wAnd && <Stamp f={f} at={wDist} until={even(wAnd)} text="DISTANT" col="#3a6fd8" y={760} rot={6} />}
      <Stamp f={f} at={wUn} text="NO UNSEND" col="#e0306a" y={780} />
    </>} />;
};

/* ================================================================== 7. CHOICE */
export const StChoice: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const wQ = wf(cfg, 'question'), wDoes = wf(cfg, 'Does'), wHey = wf(cfg, 'Hey'), wOr = wf(cfg, 'or'), wThis = wf(cfg, 'this');
  const ip = inputAt(true);
  const segs: Seg[] = [
    { at: 0, cam: [[0, 600, 1130, 1.6], [wDoes, 600, 1110, 2.2]], draw: () => <Bedroom f={f} j={{ face: { eyes: 'open', mouth: 'wobble', brow: 0.8, look: [6, -6], sweat: 0.6 } }} /> },
    { at: even(wDoes), cam: [[0, 540, ip[1] - 100, 1.3], [wHey - wDoes, ip[0] - 40, ip[1], 1.7]], draw: () => <Phone f={f} msgs={T2} kb /> },
    { at: even(wHey), cam: [[0, ip[0] - 110, ip[1] - 20, 1.7], [wOr - wHey, ip[0] - 100, ip[1] - 20, 1.85]], draw: (lf) => { const s = typed('Hey! I missed you', lf, 0, 16); return <Phone f={f} msgs={T2} kb input={s} hi={keyOf(s)} />; } },
    { at: even(wOr), cam: [[0, ip[0] - 110, ip[1] - 20, 1.85], [d - wOr, ip[0] - 120, ip[1] - 20, 2.05]], roll: -2, draw: (lf) => { const s = typed("Who's this?", lf, 0, 12); return <Phone f={f} msgs={T2} kb input={s} hi={keyOf(s)} />; } },
  ];
  return <Shot f={f} segs={segs} punches={[wQ, wHey, wThis]} conf={41} friends={3}
    ui={<>
      <Chip f={f} at={wQ} until={wDoes} text="THE QUESTION" y={470} />
      <Chip f={f} at={wHey} until={wOr} text="A" y={470} col="#0a84ff" size={80} />
      <Chip f={f} at={wOr} text="B" y={470} col="#ff4d6d" size={80} />
    </>} />;
};

/* ================================================================== 8. CTA */
export const StCta: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const wA = wf(cfg, 'A'), wFol = wf(cfg, 'Follow'), wLike = wf(cfg, 'Like'), wWhat = wf(cfg, 'whatever'), wGets = wf(cfg, 'gets'), wSent = wf(cfg, 'sent'), wNo = wf(cfg, 'No');
  const sb = itemAt(T2, false, -1), ip = inputAt(false);
  const T4: Msg[] = [...T2, { me: true, t: '??????' }, { receipt: 'Delivered' }];
  const lb = itemAt(T4, false, -2);
  const segs: Seg[] = [
    { at: 0, cam: [[0, 540, sb[1] + 120, 1.3], [wWhat, 540, sb[1] + 140, 1.38]], draw: () => <Phone f={f} msgs={T2} bright={0.4} /> },
    { at: even(wWhat), cam: [[0, 600, 1120, 2.0], [wGets - wWhat, 600, 1110, 2.5]], draw: () => <Bedroom f={f} j={{ face: { eyes: 'wide', mouth: 'wobble', brow: 1, sweat: 1, look: [0, 8] } }} /> },
    { at: even(wGets), cam: [[0, ip[0] + 160, ip[1] - 40, 2.0], [wSent - wGets, ip[0] + 160, ip[1] - 60, 2.2], [wSent - wGets + 10, lb[0] - 60, lb[1] + 30, 2.0], [wNo - wGets, lb[0] - 80, lb[1] + 30, 2.1]],
      draw: (lf) => lf < wSent - wGets ? <Phone f={f} msgs={T2} input="??????" send={1} /> : <Phone f={f} msgs={T4} popLast={wSent - wGets} /> },
    { at: even(wNo), cam: [[0, 600, 1130, 1.5], [d - wNo, 600, 1120, 1.7]], draw: () => <Bedroom f={f} j={{ face: { eyes: 'wide', mouth: 'gasp', brow: 1, sweat: 1, look: [0, 8] } }} /> },
  ];
  const showOpts = f < wWhat || f >= wNo;
  return <Shot f={f} segs={segs} punches={[wA, wFol, wLike, wSent, wNo]} conf={41} friends={3} hotF={wFol} hotC={wLike}
    ui={<>
      <Chip f={f} at={0} text="COMMENT: A or B" y={470} col="#141420" size={54} />
      {showOpts && <><OptBar f={f} at={wA} y={600} n="A" label="Hey! I missed you" col="#9fcfff" /><OptBar f={f} at={wA + 8} y={720} n="B" label="Who's this?" col="#ffb3c4" /></>}
      {f >= wNo && <Stamp f={f} at={wNo} text="NO TAKE-BACKS" col="#e0306a" y={1210} size={96} />}
      <CBtn f={f} at={wFol} label="FOLLOW" sub="= 1 FRIEND" x={290} col="#2fa874" hot={wFol} />
      <CBtn f={f} at={wLike} label="LIKE" sub="= CONFIDENCE" x={790} col="#ff6f95" heart hot={wLike} />
    </>} />;
};
