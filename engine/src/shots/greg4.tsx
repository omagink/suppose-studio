// GREG'S COUNTRY Day 2: HOUSE or FLAG. Comment callbacks, the money problem, the choice, call to action. Original art only.
import React from 'react';
import { useCurrentFrame, Easing, pop, clamp } from '../engine';
import { FONT, FONT_HEAD } from '../theme';
import type { ShotProps } from '../types';
import { wf } from './common';
import { mkKeys, gregMood } from './greg';
import type { Pt } from './greg';
import { Stage, Hud, T_CIT, T_TRE, Chest, CH, Citizen, CZ, Opt, Btn, Person, Heart, House } from './greg2';

const lerp = (a: number, b: number, t: number) => a + (b - a) * t;
const REST_L: Pt = [-88, -132], REST_R: Pt = [88, -132];

export const Vig: React.FC<{ a?: number; dawn?: number }> = ({ a = 0.5, dawn = 0 }) => (
  <g pointerEvents="none">
    <defs>
      <radialGradient id="d4Vig" cx="0.5" cy="0.5" r="0.75"><stop offset="0.55" stopColor="#000" stopOpacity={0} /><stop offset="1" stopColor="#0a0414" stopOpacity={0.8} /></radialGradient>
      <linearGradient id="d4Dawn" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#1b2a6b" /><stop offset="0.55" stopColor="#ff8a5c" /><stop offset="1" stopColor="#ffd08a" /></linearGradient>
    </defs>
    {dawn > 0 && <rect width={1080} height={1920} fill="url(#d4Dawn)" opacity={dawn * 0.45} />}
    <rect width={1080} height={1920} fill="url(#d4Vig)" opacity={a} />
  </g>
);

export const Pill: React.FC<{ f: number; at: number; until?: number; text: string; y?: number; col?: string; w?: number; size?: number }> = ({ f, at, until = 99999, text, y = 440, col = '#ffd84d', w = 520, size = 50 }) => {
  if (f < at || f >= until) return null;
  const p = Math.min(pop(f, at), 1.06) * clamp((until - f) / 6 + 0.01 > 1 ? 1 : (until - f) / 6);
  return (
    <g transform={`translate(540 ${y}) scale(${p})`}>
      <rect x={-w / 2} y={-44} width={w} height={88} rx={44} fill="#14182e" stroke={col} strokeWidth={6} />
      <text y={size * 0.38} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={size} fill={col} letterSpacing={3}>{text}</text>
    </g>
  );
};

/** a viewer comment card, slides in under the HUD */
export const Card: React.FC<{ f: number; at: number; until: number; user: string; text: string; badge?: string; y?: number }> = ({ f, at, until, user, text, badge, y = 462 }) => {
  if (f < at || f >= until) return null;
  const p = Math.min(pop(f, at), 1.05), out = clamp((until - f) / 6);
  return (
    <g transform={`translate(540 ${y + (1 - out) * -40}) scale(${p})`} opacity={out}>
      <rect x={-444 + 8} y={-70 + 10} width={888} height={140} rx={34} fill="#000" opacity={0.3} />
      <rect x={-444} y={-70} width={888} height={140} rx={34} fill="#fff" stroke="#14182e" strokeWidth={6} />
      <circle cx={-370} cy={0} r={42} fill="#ffd84d" stroke="#14182e" strokeWidth={5} /><circle cx={-370} cy={-10} r={14} fill="#14182e" /><path d="M -396 26 Q -370 -2 -344 26" fill="#14182e" />
      <text x={-306} y={-14} fontFamily={FONT} fontWeight={800} fontSize={30} fill="#7a7f99">@{user}</text>
      <text x={-306} y={40} fontFamily={FONT_HEAD} fontWeight={800} fontSize={40} fill="#14182e">{text}</text>
      {badge && <g transform="translate(330 -76)"><rect x={-110} y={-24} width={220} height={48} rx={24} fill="#ff4d6d" stroke="#14182e" strokeWidth={4} /><text y={11} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={28} fill="#fff">{badge}</text></g>}
    </g>
  );
};

const base = (cfgKeys: Parameters<typeof mkKeys>[1]) => cfgKeys;

/* ------------------------------------------------------------------ beat 1 hook */
export const GrD2Hook: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const wDay = wf(cfg, 'Day'), wCit = wf(cfg, 'Day') + 8, wAff = wf(cfg, 'afford'), wThing = wf(cfg, 'thing');
  const keys = mkKeys(d, (g) => { const e = Easing.inOut(clamp(g / d)), pull = Easing.inOut(clamp((g - wAff) / 26)); return { x: lerp(lerp(525, 548, e), 540, pull), y: lerp(lerp(1050, 1030, e), 990, pull), z: lerp(lerp(3.2, 2.5, e), 1.45, pull), r: lerp(-2, 1.5, e) }; }, [{ at: wCit, amt: 0.06 }, { at: wAff, amt: 0.08 }]);
  const sleepy = 1 - clamp((f - wDay - 6) / 8);
  const mood = gregMood(cfg, f, { blink: sleepy > 0.2 ? 0.25 : (f % 58) < 3 ? 0.1 : 1, brow: -0.4 * clamp((f - wAff) / 8) });
  const glow = f >= wAff ? 0.5 + 0.5 * Math.sin((f - wAff) * 0.4) : 0;
  const before = (
    <g>
      <Chest x={CH.x} y={CH.y} open f={f} />
      {glow > 0 && [[250, 1085], [790, 1100]].map(([x, y], i) => i === 0 && <g key={i} transform={`translate(${x} ${y}) scale(1 0.5)`} opacity={glow}><rect x={-84} y={-64} width={168} height={128} rx={14} fill="none" stroke="#ffd84d" strokeWidth={10} strokeDasharray="20 14" /></g>)}
    </g>
  );
  return (
    <>
      <Stage f={f} keys={keys} mood={mood} before={before} />
      <Vig a={0.5} dawn={1 - clamp(f / 60)} />
      <Pill f={f} at={wDay} until={wAff - 2} text="DAY 2" />
      <Hud f={f} tiles={[T_CIT(wCit, '77'), T_TRE(wCit, '$178')]} hot={{ cit: wCit }} />
      <Pill f={f} at={wAff} text="HOUSE  or  FLAG ?" y={440} col="#ff8fb8" w={760} size={54} />
      {f >= wThing && f < wThing + 3 && <rect width={1080} height={1920} fill="#fff" opacity={0.25} />}
    </>
  );
};

/* ------------------------------------------------------------------ beat 2 comments */
export const GrD2Comments: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const wBut = wf(cfg, 'But', 0), wFirst = wf(cfg, 'First', 1), wOrr = wf(cfg, 'Orrio'), wJul = wf(cfg, 'But', 1), wBut2 = wJul, wHouses = wf(cfg, 'houses'), wLook = wf(cfg, 'right'), wArmy = wf(cfg, 'army'), wInt = wf(cfg, 'Thursday') - 18;
  const keys = mkKeys(d, (g) => { const look = Easing.inOut(clamp((g - wLook) / 18)); return { x: lerp(lerp(535, 548, clamp(g / d)), 360, look), y: lerp(1045, 1060, look), z: lerp(2.3, 1.7, look), r: lerp(-1.5, 1.5, clamp(g / d)) }; },
    [{ at: wFirst, amt: 0.06 }, { at: wOrr, amt: 0.06 }, { at: wJul, amt: 0.06 }, { at: wHouses, amt: 0.08 }]);
  const helmet = f >= wArmy && f < wJul - 4;
  const salute = helmet ? clamp((f - wArmy) / 6) : 0;
  const hr: Pt = [lerp(REST_R[0], 70, salute), lerp(REST_R[1], -352, salute)];
  const mood = gregMood(cfg, f, { brow: 0.5 * clamp((f - wFirst) / 6) * (f < wOrr ? 1 : 0) + 0.7 * clamp((f - wHouses) / 8) - 0.5 * clamp((f - wJul + 2) / 6) * (f < wBut2 ? 1 : 0), tilt: Math.sin(f * 0.07) * 1.2 + salute * 3 });
  const before = <g><Chest x={CH.x} y={CH.y} open f={f} /><Citizen c={{ ...CZ[0], x: 690, y: 1172, flip: true }} f={f} at={wFirst + 6} opacity={1} /></g>;
  return (
    <>
      <Stage f={f} keys={keys} mood={mood} hr={hr} helmet={helmet} before={before} />
      <Vig a={0.35} />
      <Hud f={f} tiles={[T_CIT(0, '77'), T_TRE(0, '$178')]} />
      <Card f={f} at={wFirst} until={wOrr - 4} user="donatopolidoro" text="im the first citizen" badge="CITIZEN #1" />
      <Card f={f} at={wOrr} until={wJul - 4} user="orrio.nn" text="make me commander of the army" />
      <Card f={f} at={wHouses - 4} until={wLook + 14} user="_jayth3snack_" text="Gregland needs houses" badge="TOP IDEA" />
      {f >= wInt && f < wInt + 30 && <g transform={`translate(540 570) scale(${Math.min(pop(f, wInt), 1.05)})`}><rect x={-270} y={-34} width={540} height={68} rx={34} fill="#14182e" stroke="#b7c4ff" strokeWidth={5} /><text y={14} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={36} fill="#b7c4ff">INTERVIEW: THURSDAY</text></g>}
      {f >= wBut && f < wBut + 1 && null}
    </>
  );
};

/* ------------------------------------------------------------------ beat 3 problem */
const Sleeper: React.FC<{ c: (typeof CZ)[number]; f: number; at: number }> = ({ c, f, at }) => (
  <g>
    <g transform={`translate(${c.x} ${c.y}) scale(0.82) translate(${-c.x} ${-c.y}) rotate(${c.flip ? -86 : 86} ${c.x} ${c.y})`}><Citizen c={c} f={f} at={at} opacity={1} /></g>
    {f >= at + 4 && <text x={c.x + (c.flip ? -30 : 30)} y={c.y - 70 - ((f * 0.6 + c.x) % 30)} fontFamily={FONT_HEAD} fontWeight={800} fontSize={34} fill="#fff" stroke="#14182e" strokeWidth={6} paintOrder="stroke" opacity={0.85}>z</text>}
  </g>
);
const SLEEP = [{ ...CZ[0], x: 250, y: 1140, flip: false }, { ...CZ[1], x: 810, y: 1165, flip: true }, { ...CZ[2], x: 300, y: 1205, flip: false }, { ...CZ[3], x: 760, y: 1208, flip: true }, { ...CZ[4], x: 520, y: 1212, flip: false }];
const Price: React.FC<{ f: number; at: number; x: number; label: string; price: string; col: string; shake?: number }> = ({ f, at, x, label, price, col, shake = 0 }) => {
  if (f < at) return null;
  const p = Math.min(pop(f, at), 1.06);
  return (
    <g transform={`translate(${x + Math.sin(f * 2.4) * shake} 450) scale(${p})`}>
      <rect x={-232 + 6} y={-52 + 8} width={464} height={104} rx={30} fill="#000" opacity={0.3} />
      <rect x={-232} y={-52} width={464} height={104} rx={30} fill="url(#gTile)" stroke={col} strokeWidth={7} />
      <text x={-196} y={-4} fontFamily={FONT_HEAD} fontWeight={800} fontSize={34} fill={col} letterSpacing={2}>{label}</text>
      <text x={-196} y={38} fontFamily={FONT_HEAD} fontWeight={800} fontSize={44} fill="#fff">{price}</text>
    </g>
  );
};
export const GrD2Problem: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const wSleep = wf(cfg, 'sleeping'), wNot = wf(cfg, 'bad'), wZero = wf(cfg, 'zero'), wProb = wf(cfg, 'But'), wHouse = wf(cfg, 'house'), wFlag = wf(cfg, 'flag'), wBoth = wf(cfg, 'both'), wPick = wf(cfg, 'pick'), wEvery = 999999;
  const keys = mkKeys(d, (g) => { const e = Easing.inOut(clamp(g / d)); return { x: lerp(540, 548, e), y: lerp(1010, 1000, e), z: lerp(1.5, 1.7, Easing.inOut(clamp((g - wProb) / 40))), r: lerp(1, -1.5, e) }; }, [{ at: wSleep, amt: 0.06 }, { at: wZero, amt: 0.06 }, { at: wBoth, amt: 0.08 }, { at: wPick, amt: 0.06 }]);
  const mood = gregMood(cfg, f, { brow: -0.5 * clamp((f - wNot) / 8) * (f < wZero ? 1 : 0) + 0.5 * clamp((f - wZero) / 8) * (f < wProb ? 1 : 0) + -0.8 * clamp((f - wBoth) / 6), tilt: Math.sin(f * 0.07) * 1.2 - clamp((f - wBoth) / 6) * 3 });
  const shake = f >= wBoth && f < wBoth + 18 ? 6 * (1 - (f - wBoth) / 18) : 0;
  const before = (
    <g>
      <Chest x={CH.x} y={CH.y} open f={f} />
      {SLEEP.map((c, i) => <Sleeper key={i} c={c} f={f} at={wSleep + i * 3} />)}
    </g>
  );
  return (
    <>
      <Stage f={f} keys={keys} mood={mood} before={before} />
      <Vig a={0.45} />
      <Hud f={f} tiles={[T_CIT(0, '77'), T_TRE(0, '$178')]} hot={{ tre: wNot, cit: wSleep }} />
      <Price f={f} at={wHouse} x={290} label="HOUSE" price="$120" col="#ff9f6b" shake={shake} />
      <Price f={f} at={wFlag} x={790} label="FLAG" price="$100" col="#7be3ff" shake={shake} />
      {f >= wBoth && f < wPick + 10 && <g transform={`translate(540 540) scale(${Math.min(pop(f, wBoth), 1.06)})`}><rect x={-300} y={-40} width={600} height={80} rx={40} fill="#14182e" stroke="#ff4d6d" strokeWidth={6} /><text y={16} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={42} fill="#ff4d6d" letterSpacing={2}>$178  &lt;  $220</text></g>}
      {f >= wEvery && f < wEvery + 4 && <rect width={1080} height={1920} fill="#fff" opacity={0.22} />}
    </>
  );
};

/* ------------------------------------------------------------------ beat 4 the choice */
const Panel: React.FC<{ f: number; at: number; x: number; title: string; lines: [string, string]; col: string; lit: number; icon: React.ReactNode }> = ({ f, at, x, title, lines, col, lit, icon }) => {
  if (f < at) return null;
  const p = Math.min(pop(f, at), 1.05) * (1 + 0.04 * lit);
  return (
    <g transform={`translate(${x} 520) scale(${p})`} opacity={0.55 + 0.45 * Math.max(lit, 0.0 + (f < at + 12 ? 1 : 0.0))}>
      <rect x={-250 + 8} y={-150 + 10} width={500} height={300} rx={36} fill="#000" opacity={0.3} />
      <rect x={-250} y={-150} width={500} height={300} rx={36} fill="url(#gTile)" stroke={col} strokeWidth={lit > 0.5 ? 10 : 6} />
      <g transform="translate(0 -62) scale(1.5)">{icon}</g>
      <text y={28} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={58} fill={col} letterSpacing={3}>{title}</text>
      <text y={78} textAnchor="middle" fontFamily={FONT} fontWeight={800} fontSize={32} fill="#e4e9ff">{lines[0]}</text>
      <text y={120} textAnchor="middle" fontFamily={FONT} fontWeight={800} fontSize={32} fill="#ffb4c0">{lines[1]}</text>
    </g>
  );
};
const FlagIcon = () => <g><rect x={-3} y={-30} width={6} height={60} rx={3} fill="#e8e0d0" /><path d="M 3 -30 Q 22 -38 40 -30 L 40 -4 Q 22 -12 3 -4 Z" fill="#fff" stroke="#b9b2a0" strokeWidth={2} /><text x={21} y={-12} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={16} fill="#8a90b0">?</text></g>;
export const GrD2Choice: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const wH = wf(cfg, 'House'), wF = wf(cfg, 'Flag', 1), wRoof = wf(cfg, 'roof'), wLawn = wf(cfg, 'lawn'), wOff = wf(cfg, 'official'), wOut = wf(cfg, 'outside'), wUndo = wf(cfg, 'undo');
  const keys = mkKeys(d, (g) => { const e = Easing.inOut(clamp(g / d)); return { x: lerp(548, 535, e), y: lerp(1000, 990, e), z: lerp(1.55, 1.7, e), r: lerp(-1.5, 1.5, e) }; }, [{ at: wH, amt: 0.05 }, { at: wF, amt: 0.05 }, { at: wUndo, amt: 0.09 }]);
  const litH = f >= wH && f < wF - 2 ? 1 : f >= wUndo ? 0.7 : 0.2, litF = f >= wF && f < wUndo ? 1 : f >= wUndo ? 0.7 : 0.2;
  const mood = gregMood(cfg, f, { brow: f >= wLawn ? -0.3 : 0.3 * (f >= wF ? 1 : 0) + (f >= wUndo ? -0.8 : 0), tilt: Math.sin(f * 0.07) * 1.2 });
  return (
    <>
      <Stage f={f} keys={keys} mood={mood} before={<Chest x={CH.x} y={CH.y} open f={f} />} />
      <Vig a={0.45 + 0.2 * clamp((f - wUndo) / 20)} />
      <Hud f={f} tiles={[T_CIT(0, '77'), T_TRE(0, '$178')]} />
      <Panel f={f} at={wH} x={290} title="HOUSE" lines={['77 roofs tonight', 'but no flag']} col="#ff9f6b" lit={litH} icon={<House />} />
      <Panel f={f} at={wF} x={790} title="FLAG" lines={['a real country', 'but sleep outside']} col="#7be3ff" lit={litF} icon={<FlagIcon />} />
      {f >= wLawn && f < wF - 3 && <g transform="translate(540 760)"><rect x={-330} y={-34} width={660} height={68} rx={34} fill="#14182e" stroke="#ffb4c0" strokeWidth={5} /><text y={13} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={36} fill="#ffb4c0">"A GUY ON A LAWN"</text></g>}
      {f >= wUndo && <g transform={`translate(540 760) rotate(-4) scale(${Math.min(pop(f, wUndo), 1.1)})`}><rect x={-230} y={-48} width={460} height={96} rx={20} fill="#ff4d6d" stroke="#fff" strokeWidth={7} /><text y={22} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={64} fill="#fff" letterSpacing={4}>NO UNDO</text></g>}
    </>
  );
};

/* ------------------------------------------------------------------ beat 5 call to action */
export const GrD2Cta: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const wCom = wf(cfg, 'Comment'), wFol = wf(cfg, 'Follow'), wLike = wf(cfg, 'Like'), wDay = wf(cfg, 'Day');
  const keys = mkKeys(d, (g) => { const t = clamp(g / d); return { x: lerp(560, 540, t), y: lerp(950, 940, t), z: lerp(1.6, 1.5, Easing.inOut(t)), r: lerp(-2, 2.4, t) }; }, [{ at: wCom, amt: 0.05 }]);
  const exc = clamp((f - wCom) / 6);
  const mood = gregMood(cfg, f, { brow: 0.6 * exc, tilt: Math.sin(f * 0.09) * 2 });
  const hl: Pt = f >= wCom ? [-128 + Math.sin(f * 0.5) * 12, -300] : REST_L;
  const hr: Pt = f >= wCom ? [132 + Math.sin(f * 0.5 + 1) * 12, -300] : REST_R;
  const before = (
    <g>
      <Chest x={CH.x} y={CH.y} bump={f >= wLike && f < wLike + 12 ? 1 - (f - wLike) / 12 : 0} />
      {CZ.slice(0, 4).map((c, i) => ({ ...c, x: [330, 760, 400, 690][i], y: [1075, 1082, 1198, 1200][i] })).map((c, i) => <Citizen key={i} c={c} f={f} at={wFol + 2 + i * 3} opacity={clamp(1 - (f - (wFol + 40)) / 12) * 0.92} />)}
    </g>
  );
  return (
    <>
      <Stage f={f} keys={keys} mood={mood} hl={hl} hr={hr} before={before} />
      <Hud f={f} tiles={[T_CIT(0, '77'), T_TRE(0, '$178')]} hot={{ cit: wFol, tre: wLike }} />
      <Pill f={f} at={wCom - 4} until={wDay} text="DAY 2: HOUSE OR FLAG" y={440} w={760} size={46} />
      <Opt f={f} at={wCom} y={560} n={1} text="HOUSE" col="#ff9f6b" />
      <Opt f={f} at={wCom + 8} y={690} n={2} text="FLAG" col="#7be3ff" />
      <Btn f={f} at={wFol} x={290} label="FOLLOW" sub="= 1 CITIZEN" g1="#5fd8ff" g2="#2a8fd0" id="gBtnF2" icon={<g><Person c="#fff" /></g>} />
      <Btn f={f} at={wLike} x={790} label="LIKE" sub="= $1" g1="#ff7a9a" g2="#e0306a" id="gBtnL2" icon={<g transform="scale(1.35)"><Heart /></g>} />
      <Pill f={f} at={wDay} text="DAY 3 STARTS WHEN YOU DECIDE" y={440} w={900} size={40} col="#ffe14d" />
    </>
  );
};
