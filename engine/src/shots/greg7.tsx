// GREG'S COUNTRY Day 5: vote reveal (hero or tax), Greg is hiring (viewer job requests), a villain applies, new vote.
import React from 'react';
import { useCurrentFrame, pop, clamp } from '../engine';
import { FONT_HEAD } from '../theme';
import type { ShotProps } from '../types';
import { wf } from './common';
import { mkKeys, gregMood } from './greg';
import type { Pt } from './greg';
import { Stage, Hud, Opt, Btn, Person, Heart, Chest, CH } from './greg2';
import { Vig, Pill, Card } from './greg4';
import { Fig, House3, CrowdLayer, Mailbox, hudT, way, DOOR, MOB, mkCz, lerp, ease, REST_L, REST_R } from './greg5';
import { Tank, Hero, Casino, CASINO } from './greg6';

// 1 follower = 1 citizen: Instagram 39 + YouTube 160 on 2026-12-07. Treasury: Day 4 total $238 + 10 new likes.
const CIT = '199', TRE = '$248';

/* ------------------------------------------------------------------ props */
const Sign: React.FC<{ f: number; x: number; y: number; at: number }> = ({ f, x, y, at }) => {
  if (f < at) return null;
  const p = Math.min(pop(f, at), 1.1), sw = Math.sin(f * 0.12) * 2;
  return (
    <g transform={`translate(${x} ${y}) scale(${p}) rotate(${sw})`}>
      <ellipse cx={0} cy={6} rx={90} ry={16} fill="#000" opacity={0.18} />
      <rect x={-70} y={-200} width={14} height={206} rx={5} fill="#8a5a33" /><rect x={56} y={-200} width={14} height={206} rx={5} fill="#8a5a33" />
      <rect x={-130} y={-290} width={260} height={130} rx={18} fill="#ffe7b0" stroke="#8a5a33" strokeWidth={8} />
      <text y={-236} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={40} fill="#c0396b">NOW</text>
      <text y={-186} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={48} fill="#14182e">HIRING</text>
    </g>
  );
};
const Taxi: React.FC<{ f: number; x: number; y: number; at: number }> = ({ f, x, y, at }) => {
  if (f < at) return null;
  const p = Math.min(pop(f, at), 1.08), rx = lerp(220, 0, ease(clamp((f - at) / 14)));
  return (
    <g transform={`translate(${x + rx} ${y}) scale(${0.62 * p})`}>
      <ellipse cx={0} cy={30} rx={130} ry={18} fill="#000" opacity={0.18} />
      <rect x={-120} y={-40} width={240} height={64} rx={26} fill="#ffcf1f" stroke="#b98a00" strokeWidth={5} />
      <rect x={-70} y={-88} width={140} height={56} rx={22} fill="#ffd84d" stroke="#b98a00" strokeWidth={5} />
      <rect x={-56} y={-78} width={50} height={36} rx={8} fill="#bfe6ff" /><rect x={6} y={-78} width={50} height={36} rx={8} fill="#bfe6ff" />
      <rect x={-34} y={-112} width={68} height={24} rx={8} fill="#14182e" /><text y={-93} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={18} fill="#ffd84d">TAXI</text>
      {[-70, 70].map((wx) => <circle key={wx} cx={wx} cy={24} r={24} fill="#2b2b33" stroke="#8d95ad" strokeWidth={5} />)}
    </g>
  );
};
const Chicken: React.FC<{ f: number; x: number; y: number; at: number }> = ({ f, x, y, at }) => {
  if (f < at) return null;
  const p = Math.min(pop(f, at), 1.12), hop = Math.abs(Math.sin(f * 0.35)) * 14, peck = Math.sin(f * 0.6) * 4;
  return (
    <g transform={`translate(${x} ${y - hop}) scale(${0.9 * p})`}>
      <ellipse cx={0} cy={hop + 4} rx={44} ry={10} fill="#000" opacity={0.18} />
      <path d="M -6 0 L -10 22 M 10 0 L 14 22" stroke="#f0a020" strokeWidth={6} strokeLinecap="round" />
      <ellipse cx={0} cy={-34} rx={46} ry={38} fill="#fffaf0" stroke="#d9cfb8" strokeWidth={4} />
      <path d="M -40 -40 Q -66 -64 -48 -18 Z" fill="#f4ecdc" />
      <g transform={`translate(${28 + peck} -74)`}>
        <circle r={24} fill="#fffaf0" stroke="#d9cfb8" strokeWidth={4} />
        <path d="M -6 -22 Q 0 -40 8 -24 Q 14 -38 18 -18 Z" fill="#ff4d4d" />
        <path d="M 20 -4 L 38 2 L 20 8 Z" fill="#f0a020" />
        <circle cx={8} cy={-6} r={4.5} fill="#14182e" />
        <path d="M 14 10 Q 18 22 10 24" fill="#ff4d4d" />
      </g>
    </g>
  );
};
const VILLAIN = mkCz(888, { skin: 1, hair: '#1a1a2e', style: 1, shirt: '#5e2a8a', shirt2: '#3e1a5e', pants: '#1a1a2e', dress: false });
const Villain: React.FC<{ f: number; x: number; y: number; at: number; s?: number }> = ({ f, x, y, at, s = 1.15 }) => {
  if (f < at) return null;
  const flap = Math.sin(f * 0.3) * 8, shake = Math.sin(f * 0.9) * 2;
  return (
    <g transform={`translate(${shake} 0)`}>
      <path d={`M ${x - 34} ${y - 170 * s} Q ${x - 80 - flap} ${y - 70 * s} ${x - 70 - flap} ${y - 8} L ${x + 60 + flap} ${y - 8} Q ${x + 60} ${y - 80 * s} ${x + 34} ${y - 170 * s} Z`} fill="#2a0f3a" stroke="#14061e" strokeWidth={4} />
      <path d={`M ${x - 34} ${y - 172 * s} L ${x - 60} ${y - 214 * s} L ${x - 14} ${y - 178 * s} Z M ${x + 34} ${y - 172 * s} L ${x + 60} ${y - 214 * s} L ${x + 14} ${y - 178 * s} Z`} fill="#c0396b" />
      <Fig c={VILLAIN} x={x} y={y} s={s} f={f} at={at} acc={['shades']} tool="wave" look={-0.3} mouth="grin" brow={-1} />
    </g>
  );
};
export const Coins: React.FC<{ f: number; from: { x: number; y: number }; to: { x: number; y: number }; at: number; n?: number }> = ({ f, from, to, at, n = 8 }) => (
  <g>{Array.from({ length: n }, (_, i) => {
    const t = (f - at - i * 4) / 22;
    if (t < 0 || t > 1) return null;
    const x = lerp(from.x, to.x, t), y = lerp(from.y, to.y, t) - Math.sin(t * Math.PI) * 220;
    return <g key={i} transform={`translate(${x} ${y})`}><circle r={20} fill="url(#gCoin)" stroke="#b97a0a" strokeWidth={4} /><text y={8} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={24} fill="#8a5a00">$</text></g>;
  })}</g>
);
const Mob: React.FC<{ f: number; leave: number }> = ({ f, leave }) => (
  <g>{[0, 1, 2, 3].map((i) => {
    const t = clamp(leave * 1.4 - i * 0.1);
    const x = lerp(CASINO.x - 60 + i * 44, CASINO.x + 380 + i * 30, ease(t)), y = CASINO.y + 30 + (i % 2) * 14;
    return <Fig key={i} c={MOB[i]} x={x} y={y} s={0.7} f={f} walk={t > 0 && t < 1} acc={['fedora', 'shades', ...(i === 0 ? ['tie'] : [])]} tool={i === 1 ? 'crate' : undefined} look={0.5} mouth="flat" op={t >= 1 ? 0 : 1} />;
  })}</g>
);
export const Base: React.FC<{ f: number; mouth?: string; children?: React.ReactNode }> = ({ f, mouth, children }) => (
  <g>
    <House3 f={f} x={DOOR.x} y={DOOR.y} lit={1} />
    <Chest x={CH.x} y={CH.y} open f={f} />
    <CrowdLayer f={f} p={() => 1} mouth={mouth} />
    <Tank f={f} x={DOOR.x + 250} y={DOOR.y + 230} s={0.8} at={-99} />
    {children}
  </g>
);

/* ------------------------------------------------------------------ reveal (props.opt = '1' hero | '2' tax) */
export const Gr5Reveal: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const opt: string = cfg.props?.opt ?? '1';
  const wPicked = wf(cfg, 'picked'), wMid = opt === '1' ? wf(cfg, 'flew') : wf(cfg, 'stays'), wEnd = opt === '1' ? wf(cfg, 'packed') : wf(cfg, 'cut.');
  const keys = mkKeys(d, (g) => { const [x, y, z] = way(g, [[0, 520, 1060, 1.1], [wPicked + 6, 520, 1050, 1.15], [wMid + 4, CASINO.x - 40, CASINO.y + 80, 1.45], [d, CASINO.x - 20, CASINO.y + 60, 1.55]]); return { x, y, z, r: lerp(-1, 1, clamp(g / d)) }; },
    [{ at: wPicked, amt: 0.08 }, { at: wEnd, amt: 0.1 }]);
  const mood = gregMood(cfg, f, { brow: opt === '1' ? 0.7 : 0.5, look: [6, -2], tilt: Math.sin(f * 0.08) * 1.5 });
  const hl: Pt = f >= wPicked && f < wPicked + 24 ? [-128 + Math.sin(f * 0.5) * 12, -300] : REST_L;
  const hr: Pt = f >= wPicked && f < wPicked + 24 ? [132 + Math.sin(f * 0.5 + 1) * 12, -300] : REST_R;
  // hero flies from the house to the casino
  const ft = clamp((f - wMid) / 26);
  const hx = lerp(470, CASINO.x - 120, ease(ft)), hy = lerp(1250, CASINO.y + 60, ease(ft)), lift = Math.sin(ft * Math.PI) * 160;
  const leave = opt === '1' ? clamp((f - wEnd) / 30) : 0;
  const casinoB = opt === '1' ? 1 - clamp((f - wEnd - 10) / 14) : 1;
  const before = (
    <Base f={f} mouth="o">
      <Casino f={f} b={casinoB} />
      <Mob f={f} leave={leave} />
      {opt === '2' && <Coins f={f} from={{ x: CASINO.x, y: CASINO.y - 60 }} to={{ x: CH.x, y: CH.y - 40 }} at={wEnd - 10} n={10} />}
      {opt === '2' && <Coins f={f} from={{ x: CASINO.x, y: CASINO.y - 60 }} to={{ x: CH.x, y: CH.y - 40 }} at={wEnd + 30} n={10} />}
    </Base>
  );
  const after = opt === '1'
    ? <Hero f={f} x={hx} y={hy} at={-99} fly={lift + (f >= wMid ? 0 : 0)} />
    : <Hero f={f} x={470} y={1250} at={-99} />;
  return (
    <>
      <Stage f={f} keys={keys} mood={mood} hl={hl} hr={hr} before={before} after={after} />
      <Vig a={0.4} />
      <Hud f={f} tiles={hudT(CIT, TRE)} hot={opt === '2' ? { tre: wEnd } : {}} plus={opt === '2' ? [{ k: 'tre', at: wEnd + 2, text: '+TAX' }] : []} />
      <Pill f={f} at={0} until={wMid} text={opt === '1' ? '1 WON: SEND THE HERO' : '2 WON: TAX THE CASINO'} y={440} w={opt === '1' ? 820 : 860} size={46} col={opt === '1' ? '#5fb8ff' : '#ffd84d'} />
      <Pill f={f} at={wEnd} text={opt === '1' ? 'MAFIA: GONE' : 'GREG TAKES A CUT'} y={440} w={opt === '1' ? 620 : 720} size={50} col={opt === '1' ? '#9be07a' : '#ffd84d'} />
      {f >= wPicked && f < wPicked + 3 && <rect width={1080} height={1920} fill="#fff" opacity={0.3} />}
    </>
  );
};

/* ------------------------------------------------------------------ beat: Greg is hiring */
export const Gr5Hire: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const wHiring = wf(cfg, 'hiring.'), wSent = wf(cfg, 'sent'), wLot = wf(cfg, 'lot');
  const keys = mkKeys(d, (g) => { const [x, y, z] = way(g, [[0, 540, 1040, 1.15], [wHiring, 560, 1030, 1.25], [wSent + 6, 640, 1050, 1.35], [d, 650, 1050, 1.4]]); return { x, y, z, r: lerp(1, -1, clamp(g / d)) }; },
    [{ at: wHiring, amt: 0.1 }, { at: wLot, amt: 0.06 }]);
  const mood = gregMood(cfg, f, { brow: 0.6 * clamp((f - wHiring) / 8), look: f >= wSent ? [7, 1] : [0, 0], tilt: Math.sin(f * 0.07) * 1.4 });
  const hr: Pt = f >= wHiring && f < wHiring + 30 ? [100, -280 - Math.abs(Math.sin(f * 0.4)) * 20] : REST_R;
  const open = clamp((f - wSent) / 8);
  const before = (
    <Base f={f} mouth={f >= wHiring ? 'smile' : undefined}>
      <Sign f={f} x={380} y={1180} at={2} />
      <Mailbox f={f} x={705} y={1068} open={open} />
      {f >= wSent && Array.from({ length: 12 }, (_, i) => {
        const t = (f - wSent - i * 3) / 18; if (t < 0 || t > 1) return null;
        const sx = 120 + ((i * 197) % 840), x = lerp(sx, 705, t), y = lerp(300, 1000, t) - Math.sin(t * Math.PI) * 120;
        return <g key={i} transform={`translate(${x} ${y}) rotate(${(i * 37) % 60 - 30 + t * 90})`}><rect x={-28} y={-19} width={56} height={38} rx={5} fill="#fff" stroke="#14182e" strokeWidth={3} /><path d="M -28 -19 L 0 4 L 28 -19" fill="none" stroke="#14182e" strokeWidth={3} /></g>;
      })}
    </Base>
  );
  return (
    <>
      <Stage f={f} keys={keys} mood={mood} hr={hr} before={before} after={<Hero f={f} x={470} y={1250} at={-99} />} />
      <Vig a={0.36} />
      <Hud f={f} tiles={hudT(CIT, TRE)} />
      <Pill f={f} at={0} until={wSent} text="NOW HIRING" y={440} w={560} col="#ff9f6b" />
      <Pill f={f} at={wSent} text="APPLICATIONS: 20+" y={440} w={680} size={46} col="#7be3ff" />
    </>
  );
};

/* ------------------------------------------------------------------ beat: the hires (public requests from the comments) */
type Hire = { key: string; word: string; nth?: number; user: string; text: string; role: string; col: string; x: number; y: number; c?: ReturnType<typeof mkCz>; acc?: string[]; tool?: string; chicken?: boolean; taxi?: boolean };
const HIRES: Hire[] = [
  { key: 'taxi', word: 'taxi', user: 'ChillGuyMax123', text: 'Can i be a taxi driver', role: 'TAXI DRIVER', col: '#ffcf1f', x: 250, y: 1200, c: mkCz(501, { skin: 2, shirt: '#ffcf1f', shirt2: '#d9a812', dress: false }), acc: ['cap'], taxi: true },
  { key: 'hunt', word: 'hunter.', user: 'Colorpinkhearts', text: 'I continue to request to be the lead hunter', role: 'LEAD HUNTER', col: '#ff9f3a', x: 860, y: 1180, c: mkCz(502, { skin: 0, shirt: '#ff8a1f', shirt2: '#d96a0a', pants: '#4a6a4a', dress: false }), acc: ['cap', 'badge'] },
  { key: 'shop', word: 'shopkeeper.', user: 'BabySajafanpookie', text: 'CAN I be a shopkeeper plz', role: 'SHOPKEEPER', col: '#7dff9a', x: 640, y: 1250, c: mkCz(503, { skin: 3, shirt: '#5fd490', shirt2: '#2f9e5f', dress: true }), acc: [], tool: 'crate' },
  { key: 'build', word: 'builder.', user: 'foxy1playsgames', text: "I'ma be a builder and build as many houses needed", role: 'BUILDER', col: '#ffb347', x: 140, y: 1290, c: mkCz(504, { skin: 1, shirt: '#ff9f3a', shirt2: '#d9781a', pants: '#3b4a86', dress: false }), acc: ['hardhat'], tool: 'hammer' },
  { key: 'chick', word: 'chicken...', user: 'Chicken23455', text: 'Can I be a pet chicken for everyone?', role: 'TOWN PET CHICKEN', col: '#ffffff', x: 470, y: 1330, chicken: true },
];
export const Gr5Jobs: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const ws = HIRES.map((h) => wf(cfg, h.word, h.nth ?? 0) - 6);
  const wEvery = wf(cfg, 'everyone.');
  const keys = mkKeys(d, (g) => { const [x, y, z] = way(g, [[0, 520, 1100, 1.25], [ws[2], 560, 1120, 1.3], [ws[4], 480, 1180, 1.42], [d, 480, 1190, 1.5]]); return { x, y, z, r: lerp(-1, 1, clamp(g / d)) }; },
    [...ws.map((w) => ({ at: w + 4, amt: 0.05 })), { at: wEvery, amt: 0.1 }]);
  const mood = gregMood(cfg, f, { brow: 0.6, look: [Math.sin(f * 0.05) * 5, 2], tilt: Math.sin(f * 0.08) * 1.6, ...(f >= wEvery ? { mouth: 1 } : {}) });
  const act = ws.reduce((a, w, i) => (f >= w ? i : a), -1);
  const after = (
    <g>
      {HIRES.map((h, i) => (
        <g key={h.key}>
          {act === i && <ellipse cx={h.x} cy={h.y + 4} rx={86} ry={22} fill="none" stroke={h.col} strokeWidth={6} opacity={0.9} />}
          {h.taxi && <Taxi f={f} x={h.x - 10} y={h.y + 70} at={ws[i]} />}
          {h.chicken ? <Chicken f={f} x={h.x} y={h.y} at={ws[i]} /> : <Fig c={h.c!} x={h.x} y={h.y} f={f} at={ws[i]} acc={h.acc} tool={h.tool} mouth="grin" look={h.x < 540 ? 0.3 : -0.3} />}
        </g>
      ))}
    </g>
  );
  return (
    <>
      <Stage f={f} keys={keys} mood={mood} before={<Base f={f} mouth="smile"><Sign f={f} x={380} y={1180} at={-99} /></Base>} after={after} />
      <Vig a={0.32} />
      <Hud f={f} tiles={hudT(CIT, TRE)} />
      {HIRES.map((h, i) => {
        const until = i < HIRES.length - 1 ? ws[i + 1] : d + 10;
        return (
          <React.Fragment key={h.key}>
            <Card f={f} at={ws[i]} until={until} user={h.user} text={h.text.length > 30 ? h.text.slice(0, 29).replace(/\s+\S*$/, '') + '...' : h.text} />
            <Pill f={f} at={ws[i] + 3} until={until} text={'HIRED: ' + h.role} y={575} w={h.role.length > 12 ? 820 : 680} size={40} col={h.col} />
          </React.Fragment>
        );
      })}
    </>
  );
};

/* ------------------------------------------------------------------ beat: two people applied to be the villain */
export const Gr5Villain: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const wBut = wf(cfg, 'But'), wVil = wf(cfg, 'villain.'), wNo = wf(cfg, 'not'), wJail = wf(cfg, 'jail.');
  const VX = 760, VY = 1270;
  const keys = mkKeys(d, (g) => { const [x, y, z] = way(g, [[0, 560, 1080, 1.2], [wVil - 6, 600, 1100, 1.3], [wVil + 8, VX - 40, VY - 120, 1.75], [wNo, VX - 60, VY - 140, 1.7], [wJail, 540, 1060, 1.2], [d, 540, 1060, 1.25]]); return { x, y, z, r: 0 }; },
    [{ at: wBut, amt: 0.05 }, { at: wVil, amt: 0.14 }, { at: wJail, amt: 0.12 }]);
  const mood = gregMood(cfg, f, { brow: -0.9 * clamp((f - wVil) / 8), look: [6, 1], tilt: f >= wJail ? -3 : 0 });
  const after = <g><Hero f={f} x={470} y={1250} at={-99} /><Villain f={f} x={VX} y={VY} at={wVil - 4} /></g>;
  return (
    <>
      <Stage f={f} keys={keys} mood={mood} before={<Base f={f} mouth={f >= wVil ? 'o' : 'smile'}><Sign f={f} x={380} y={1180} at={-99} /></Base>} after={after} />
      <Vig a={0.5} />
      {f >= wVil && f < wVil + 4 && <rect width={1080} height={1920} fill="#7a2aa8" opacity={0.35} />}
      <Hud f={f} tiles={hudT(CIT, TRE)} />
      <Card f={f} at={wBut} until={Math.round((wBut + wVil) / 2)} user="btcc_fan2" text="Can I be a villain please" />
      <Card f={f} at={Math.round((wBut + wVil) / 2)} until={wVil + 10} user="forever_jaden23" text="Can I be a supervillain" />
      <Pill f={f} at={wVil + 10} until={wNo} text="NEW APPLICANT: VILLAIN" y={440} w={840} size={44} col="#c58bff" />
      <Pill f={f} at={wNo} text="JAILS IN GREG'S COUNTRY: 0" y={440} w={900} size={42} col="#ff4d6d" />
    </>
  );
};

/* ------------------------------------------------------------------ beat: the choice */
export const Gr5Cta: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const wOne = wf(cfg, 'One:'), wTwo = wf(cfg, 'Two:'), wCom = wf(cfg, 'Comment'), wJob = wf(cfg, 'job?'), wFol = wf(cfg, 'Follow');
  const keys = mkKeys(d, (g) => { const [x, y, z] = way(g, [[0, 540, 1050, 1.04], [wCom, 540, 1050, 1.08], [d, 545, 1040, 1.14]]); return { x, y, z, r: lerp(-1, 1, clamp(g / d)) }; },
    [{ at: wOne, amt: 0.05 }, { at: wTwo, amt: 0.05 }, { at: wCom, amt: 0.05 }, { at: wJob, amt: 0.06 }]);
  const exc = clamp((f - wCom) / 6);
  const mood = gregMood(cfg, f, { brow: 0.6 * exc, tilt: Math.sin(f * 0.09) * 2 });
  const hl: Pt = f >= wCom && f < wJob ? [-128 + Math.sin(f * 0.5) * 12, -300] : REST_L;
  const hr: Pt = f >= wCom && f < wJob ? [132 + Math.sin(f * 0.5 + 1) * 12, -300] : REST_R;
  const after = <g><Hero f={f} x={470} y={1250} at={-99} /><Villain f={f} x={760} y={1270} at={-99} s={1.0} /></g>;
  return (
    <>
      <Stage f={f} keys={keys} mood={mood} hl={hl} hr={hr} before={<Base f={f}><Sign f={f} x={380} y={1180} at={-99} /></Base>} after={after} />
      <Vig a={0.4} />
      <Hud f={f} tiles={hudT(CIT, TRE)} hot={{ cit: wFol }} plus={[{ k: 'cit', at: wFol + 2, text: '+1' }]} />
      <Pill f={f} at={0} until={wJob} text="DAY 5: JAIL or MAYOR" y={440} w={780} size={48} />
      {f < wJob && <Opt f={f} at={wOne} y={560} n={1} text="BUILD A JAIL" col="#7ea8ff" />}
      {f < wJob && <Opt f={f} at={wTwo} y={690} n={2} text="VILLAIN FOR MAYOR" col="#c58bff" />}
      <Pill f={f} at={wJob} text="WANT A JOB? ASK BELOW" y={560} w={820} size={44} col="#7dff9a" />
      <Pill f={f} at={wJob} text="COMMENT:  1  or  2" y={690} w={600} size={44} col="#ffe14d" />
      <Btn f={f} at={wFol} x={540} label="FOLLOW" sub="= 1 CITIZEN" g1="#5fd8ff" g2="#2a8fd0" id="gBtnF5" icon={<g><Person c="#fff" /></g>} />
    </>
  );
};

/* ================================================================== growth direction (owner, 2026-12-07): real-country problems */
export const Tent: React.FC<{ f: number; x: number; y: number; s?: number; col: string; at: number; k: number }> = ({ f, x, y, s = 1, col, at, k }) => {
  if (f < at) return null;
  const p = Math.min(pop(f, at), 1.08), flap = Math.sin(f * 0.15 + k) * 3;
  return (
    <g transform={`translate(${x} ${y}) scale(${s * p})`}>
      <ellipse cx={0} cy={4} rx={70} ry={12} fill="#000" opacity={0.18} />
      <path d="M -66 0 L 0 -86 L 66 0 Z" fill={col} stroke="#2a1d14" strokeWidth={5} strokeLinejoin="round" />
      <path d={`M 0 -86 L -16 0 L ${16 + flap} 0 Z`} fill="#1d140e" opacity={0.85} />
      <line x1={0} y1={-86} x2={0} y2={-100} stroke="#2a1d14" strokeWidth={5} />
    </g>
  );
};
export const TENTS: [number, number, string][] = [[560, 945, '#4aa3e8'], [655, 1005, '#e8c84a'], [960, 990, '#7bd389'], [1000, 930, '#e84a6f'], [870, 1040, '#e8a54a'], [720, 940, '#c77be8'], [600, 1030, '#e8734a'], [1045, 1045, '#4ae8c8']];
export const Tents: React.FC<{ f: number; at: number }> = ({ f, at }) => <g>{TENTS.map(([x, y, c], k) => <Tent key={k} f={f} x={x} y={y} s={0.62} col={c} at={at + k * 3} k={k} />)}</g>;

/* beat: the housing crisis (replaces the villain beat) */
export const Gr5Housing: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const wBut = wf(cfg, 'But'), wCit = wf(cfg, 'citizens.'), wOne = wf(cfg, 'One'), wTents = wf(cfg, 'tents.');
  const keys = mkKeys(d, (g) => { const [x, y, z] = way(g, [[0, 560, 1060, 1.15], [wCit, 600, 1040, 1.05], [wOne, DOOR.x + 60, DOOR.y - 60, 1.6], [wTents - 4, 640, 1000, 1.05], [d, 660, 990, 1.12]]); return { x, y, z, r: 0 }; },
    [{ at: wBut, amt: 0.05 }, { at: wOne, amt: 0.1 }, { at: wTents, amt: 0.12 }]);
  const mood = gregMood(cfg, f, { brow: -0.7 * clamp((f - wOne) / 8), look: [4, 0], tilt: f >= wTents ? -3 : 0 });
  return (
    <>
      <Stage f={f} keys={keys} mood={mood} before={<Base f={f} mouth={f >= wTents ? 'o' : 'smile'}><Sign f={f} x={380} y={1180} at={-99} /><Tents f={f} at={wTents - 10} /></Base>} after={<Hero f={f} x={470} y={1250} at={-99} />} />
      <Vig a={0.45} />
      <Hud f={f} tiles={hudT(CIT, TRE)} />
      <Pill f={f} at={wCit} until={wOne} text={`${CIT} CITIZENS`} y={440} w={600} col="#7dff9a" />
      <Pill f={f} at={wOne} until={wTents} text="1 HOUSE" y={440} w={440} col="#ff9f6b" size={60} />
      <Pill f={f} at={wTents} text="HOUSING CRISIS" y={440} w={680} col="#ff4d6d" />
    </>
  );
};

export const Tower: React.FC<{ x: number; y: number; s?: number }> = ({ x, y, s = 1 }) => (
  <g transform={`translate(${x} ${y}) scale(${s})`}>
    <rect x={-60} y={-300} width={120} height={300} rx={8} fill="#c9d3e6" stroke="#2a3350" strokeWidth={6} />
    {Array.from({ length: 6 }, (_, r) => [0, 1, 2].map((c) => <rect key={`${r}${c}`} x={-44 + c * 32} y={-284 + r * 46} width={22} height={28} rx={3} fill={(r + c) % 3 ? '#ffd86b' : '#5a6a90'} />))}
    <rect x={-16} y={-40} width={32} height={40} fill="#2a3350" />
  </g>
);
const MiniHouses: React.FC<{ x: number; y: number }> = ({ x, y }) => (
  <g transform={`translate(${x} ${y})`}>
    {Array.from({ length: 6 }, (_, k) => { const cx = (k % 3) * 70 - 70, cy = Math.floor(k / 3) * 60; return (
      <g key={k} transform={`translate(${cx} ${cy}) scale(0.5)`}>
        <rect x={-50} y={-60} width={100} height={60} fill={['#ffb36b', '#8fd18f', '#8fbfff'][k % 3]} stroke="#2a1d14" strokeWidth={8} />
        <path d="M -62 -58 L 0 -110 L 62 -58 Z" fill="#c0396b" stroke="#2a1d14" strokeWidth={8} strokeLinejoin="round" />
      </g>); })}
  </g>
);

/* beat: the choice - apartment tower or ten small houses, plus "we still have no flag" */
export const Gr5CtaBuild: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const wOne = wf(cfg, 'One:'), wTwo = wf(cfg, 'Two:'), wCom = wf(cfg, 'Comment'), wFlag = wf(cfg, 'flag...'), wFol = wf(cfg, 'Follow');
  const keys = mkKeys(d, (g) => { const [x, y, z] = way(g, [[0, 560, 1040, 1.04], [wCom, 560, 1040, 1.08], [d, 565, 1030, 1.14]]); return { x, y, z, r: lerp(-1, 1, clamp(g / d)) }; },
    [{ at: wOne, amt: 0.05 }, { at: wTwo, amt: 0.05 }, { at: wCom, amt: 0.05 }, { at: wFlag, amt: 0.08 }]);
  const exc = clamp((f - wCom) / 6);
  const mood = gregMood(cfg, f, { brow: 0.6 * exc, tilt: Math.sin(f * 0.09) * 2 });
  const hl: Pt = f >= wCom && f < wFlag ? [-128 + Math.sin(f * 0.5) * 12, -300] : REST_L;
  const hr: Pt = f >= wCom && f < wFlag ? [132 + Math.sin(f * 0.5 + 1) * 12, -300] : REST_R;
  const ghost = (at: number, until: number) => clamp((f - at) / 8) * (1 - clamp((f - until) / 8)) * 0.85;
  return (
    <>
      <Stage f={f} keys={keys} mood={mood} hl={hl} hr={hr}
        before={<Base f={f}><Tents f={f} at={-99} />
          <g opacity={ghost(wOne, wTwo)}><Tower x={660} y={1020} s={1.35} /></g>
          <g opacity={ghost(wOne, wTwo)}><Tower x={660} y={1020} s={1.35} /><rect x={570} y={600} width={180} height={430} fill="#5fb8ff" opacity={0.25} /></g>
          <g opacity={ghost(wTwo, wCom)}><g transform="translate(640 960) scale(1.5)"><MiniHouses x={0} y={0} /></g></g>
        </Base>} after={<Hero f={f} x={470} y={1250} at={-99} />} />
      <Vig a={0.4} />
      <Hud f={f} tiles={hudT(CIT, TRE)} hot={{ cit: wFol }} plus={[{ k: 'cit', at: wFol + 2, text: '+1' }]} />
      <Pill f={f} at={0} until={wFlag} text="DAY 5: WHAT DO WE BUILD?" y={440} w={860} size={46} />
      {f < wFlag && <Opt f={f} at={wOne} y={560} n={1} text="APARTMENT TOWER" col="#7ea8ff" />}
      {f < wFlag && <Opt f={f} at={wTwo} y={690} n={2} text="10 SMALL HOUSES" col="#ffb36b" />}
      <Pill f={f} at={wFlag} text="NO FLAG YET: COMMENT COLORS" y={560} w={940} size={40} col="#ffe14d" />
      <Pill f={f} at={wFlag} text="COMMENT:  1  or  2" y={690} w={600} size={44} col="#7dff9a" />
      <Btn f={f} at={wFol} x={540} label="FOLLOW" sub="= 1 CITIZEN" g1="#5fd8ff" g2="#2a8fd0" id="gBtnF5b" icon={<g><Person c="#fff" /></g>} />
    </>
  );
};

/* cold open (Day 5 re-cut 12-08): frame 1 = tight on the crowd jammed round ONE house, zoom punch out reveals the tents */
export const Gr5Cold: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const wCit = wf(cfg, 'citizens.'), wOne = wf(cfg, 'One'), wTents = wf(cfg, 'tents.');
  const keys = mkKeys(d, (g) => { const [x, y, z] = way(g, [[0, DOOR.x + 40, DOOR.y - 40, 1.95], [12, 600, 1030, 1.12], [wOne, DOOR.x + 60, DOOR.y - 60, 1.55], [wTents - 6, 640, 1000, 1.06], [d, 660, 990, 1.14]]); return { x, y, z, r: 0 }; },
    [{ at: 0, amt: 0.12 }, { at: wOne, amt: 0.1 }, { at: wTents, amt: 0.12 }]);
  const mood = gregMood(cfg, f, { brow: -0.7, look: [4, 0], tilt: f >= wTents ? -3 : Math.sin(f * 0.3) * 2 });
  return (
    <>
      <Stage f={f} keys={keys} mood={mood} before={<Base f={f} mouth={f >= wOne ? 'o' : 'smile'}><Tents f={f} at={4} /></Base>} after={<Hero f={f} x={470} y={1250} at={-99} />} />
      <Vig a={0.45} />
      <Hud f={f} tiles={hudT(CIT, TRE)} />
      <Pill f={f} at={0} until={wOne} text={`${CIT} CITIZENS`} y={440} w={600} col="#7dff9a" />
      <Pill f={f} at={wOne} until={wTents} text="ONLY 1 HOUSE" y={440} w={560} col="#ff9f6b" size={60} />
      <Pill f={f} at={wTents} text="HOUSING CRISIS" y={440} w={680} col="#ff4d6d" />
    </>
  );
};
