// GREG'S COUNTRY Day 4: the army won the house, a viewer becomes the town superhero, the mafia opens a casino.
import React from 'react';
import { useCurrentFrame, pop, clamp } from '../engine';
import { FONT_HEAD } from '../theme';
import type { ShotProps } from '../types';
import { wf } from './common';
import { mkKeys, gregMood, LAKE } from './greg';
import type { Pt } from './greg';
import { Stage, Hud, Opt, Btn, Person, Heart, Chest, CH } from './greg2';
import { Vig, Pill, Card } from './greg4';
import { Fig, House3, CrowdLayer, hudT, way, DOOR, ARMY, MOB, SQ_L, SQ_R, SQ_S, mkCz, lerp, ease, REST_L, REST_R } from './greg5';

export const CIT = '172', TRE = '$238';
const ARMY_IN = { x: 150, y: 1318 };
export const CASINO = { x: LAKE.x + 40, y: LAKE.y - 70 };
export const HERO = mkCz(777, { skin: 2, hair: '#120a06', style: 3, shirt: '#2a7fff', shirt2: '#1d5ed0', pants: '#1d2a6e', dress: false });

/* the army squad marching into the house (p: 0 outside -> 1 inside) */
const ArmyIn: React.FC<{ f: number; p: number }> = ({ f, p }) => (
  <g>{SQ_L.map(([ox, oy], i) => {
    const t = clamp(p * 1.6 - i * 0.12);
    const x = lerp(ARMY_IN.x + ox + 40, DOOR.x, ease(t)), y = lerp(ARMY_IN.y + oy, DOOR.y + 10, ease(t));
    return <Fig key={i} c={ARMY[i]} x={x} y={y} s={SQ_S * lerp(1, 0.75, t)} f={f} walk={t > 0 && t < 1} op={t >= 1 ? 0 : 1} acc={['helmet', ...(i === 0 ? ['badge'] : [])]} tool={i === 0 ? 'banner' : undefined} look={-0.6} />;
  })}</g>
);

/* a clay-ish tank parked by the house */
export const Tank: React.FC<{ f: number; x: number; y: number; s?: number; at: number }> = ({ f, x, y, s = 1, at }) => {
  if (f < at) return null;
  const p = Math.min(pop(f, at), 1.08), rx = lerp(-300, 0, ease(clamp((f - at) / 20)));
  return (
    <g transform={`translate(${x + rx} ${y}) scale(${s * p})`}>
      <ellipse cx={0} cy={36} rx={150} ry={22} fill="#000" opacity={0.18} />
      <rect x={-140} y={-10} width={280} height={52} rx={26} fill="#3f4a2c" />
      {[-100, -50, 0, 50, 100].map((wx) => <circle key={wx} cx={wx} cy={16} r={18} fill="#2b331e" stroke="#5a6a3a" strokeWidth={4} />)}
      <rect x={-110} y={-62} width={220} height={60} rx={20} fill="#5b7a3a" />
      <rect x={-60} y={-104} width={120} height={50} rx={22} fill="#6a8a44" />
      <rect x={50} y={-90} width={150} height={18} rx={9} fill="#4e6a30" transform={`rotate(${-8 + Math.sin(f * 0.05) * 3} 50 -81)`} />
      <circle cx={-20} cy={-80} r={8} fill="#ffd84d" />
    </g>
  );
};

/* the hero: a citizen with a cape */
export const Hero: React.FC<{ f: number; x: number; y: number; at: number; s?: number; fly?: number }> = ({ f, x, y, at, s = 1.15, fly = 0 }) => {
  if (f < at) return null;
  const flap = Math.sin(f * 0.4) * 10;
  return (
    <g transform={`translate(0 ${-fly})`}>
      <path d={`M ${x - 30} ${y - 170 * s} Q ${x - 70 - flap} ${y - 60 * s} ${x - 60 - flap * 1.5} ${y - 10} L ${x + 50 + flap} ${y - 14} Q ${x + 50} ${y - 80 * s} ${x + 30} ${y - 170 * s} Z`} fill="#ff3b4f" stroke="#b81d32" strokeWidth={4} />
      <Fig c={HERO} x={x} y={y} s={s} f={f} at={at} acc={['badge']} tool="wave" look={0.3} mouth="smile" />
      <g transform={`translate(${x} ${y - 88 * s})`}><circle r={15} fill="#ffd84d" stroke="#b97a0a" strokeWidth={3} /><text y={8} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={19} fill="#b81d32">E</text></g>
    </g>
  );
};

/* casino across the lake */
export const Casino: React.FC<{ f: number; b: number }> = ({ f, b }) => {
  if (b <= 0) return null;
  const p = ease(clamp(b)), blink = (i: number) => (Math.floor(f / 4 + i) % 3 === 0 ? '#fff6a8' : '#ffb800');
  return (
    <g transform={`translate(${CASINO.x} ${CASINO.y}) scale(${0.55 * p})`}>
      <ellipse cx={0} cy={10} rx={170} ry={26} fill="#000" opacity={0.2} />
      <rect x={-150} y={-180} width={300} height={190} rx={14} fill="#2a1840" />
      <rect x={-170} y={-200} width={340} height={40} rx={12} fill="#c0396b" />
      {Array.from({ length: 14 }, (_, i) => <circle key={i} cx={-160 + i * 24.6} cy={-180} r={6} fill={blink(i)} />)}
      <rect x={-130} y={-290} width={260} height={84} rx={16} fill="#14081f" stroke="#ffd84d" strokeWidth={6} />
      <text y={-232} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={54} fill={blink(1)} letterSpacing={4}>CASINO</text>
      <rect x={-30} y={-80} width={60} height={90} rx={8} fill="#ffcf5a" opacity={0.85} />
      {[-100, 70].map((wx) => <rect key={wx} x={wx} y={-140} width={40} height={40} rx={6} fill="#ffcf5a" opacity={0.7 + 0.3 * Math.sin(f * 0.2 + wx)} />)}
    </g>
  );
};
export const MobAtCasino: React.FC<{ f: number; p: number }> = ({ f, p }) => (
  <g>{SQ_R.slice(0, 4).map(([ox, oy], i) => {
    const t = clamp(p * 1.4 - i * 0.1);
    const x = lerp(CASINO.x + 260 + ox, CASINO.x - 60 + i * 44, ease(t)), y = CASINO.y + 30 + (i % 2) * 14;
    return <Fig key={i} c={MOB[i]} x={x} y={y} s={0.7} f={f} flip walk={t > 0 && t < 1} acc={['fedora', 'shades', ...(i === 0 ? ['tie'] : [])]} tool={i === 1 ? 'cash' : undefined} look={-0.5} />;
  })}</g>
);

/* ------------------------------------------------------------------ beat 1: day four, the army moved in */
export const Gr4Hook: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const wDay = wf(cfg, 'Day'), wArmy = wf(cfg, 'army.'), wArmy2 = wf(cfg, 'army', 1), wMoved = wf(cfg, 'moved');
  const keys = mkKeys(d, (g) => { const [x, y, z] = way(g, [[0, 400, 1060, 1.05], [wArmy, 330, 1120, 1.2], [wMoved, 260, 1150, 1.45], [d, 250, 1140, 1.6]]); return { x, y, z, r: lerp(-1, 1, clamp(g / d)) }; },
    [{ at: wDay, amt: 0.07 }, { at: wArmy, amt: 0.07 }, { at: wMoved, amt: 0.1 }]);
  const mood = gregMood(cfg, f, { brow: 0.5 * clamp((f - wArmy) / 8), tilt: Math.sin(f * 0.07) * 1.2 });
  const p = clamp((f - wArmy2) / Math.max(20, d - wArmy2 - 10));
  const hl: Pt = f >= wArmy && f < wArmy + 30 ? [-128 + Math.sin(f * 0.5) * 12, -300] : REST_L;
  const hr: Pt = f >= wArmy && f < wArmy + 30 ? [132 + Math.sin(f * 0.5 + 1) * 12, -300] : REST_R;
  const before = (
    <g>
      <House3 f={f} x={DOOR.x} y={DOOR.y} lit={0.9} />
      <Chest x={CH.x} y={CH.y} open f={f} />
      <CrowdLayer f={f} p={() => 1} mouth="o" />
    </g>
  );
  return (
    <>
      <Stage f={f} keys={keys} mood={mood} hl={hl} hr={hr} before={before} after={<ArmyIn f={f} p={p} />} />
      <Vig a={0.42} />
      <Hud f={f} tiles={hudT(CIT, TRE)} />
      <Pill f={f} at={wDay} until={wArmy} text="DAY 4" y={440} />
      <Pill f={f} at={wArmy} text="ARMY WON" y={440} w={520} col="#9be07a" />
      {f >= wArmy && f < wArmy + 3 && <rect width={1080} height={1920} fill="#fff" opacity={0.25} />}
    </>
  );
};

/* ------------------------------------------------------------------ beat 2: six soldiers, house fits ten, they brought a tank */
export const Gr4Tank: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const wSix = wf(cfg, 'Six'), wOne = wf(cfg, 'One'), wTen = wf(cfg, 'ten.'), wTank = wf(cfg, 'tank.');
  const keys = mkKeys(d, (g) => { const [x, y, z] = way(g, [[0, 260, 1100, 1.6], [wTen, 300, 1120, 1.4], [wTank - 4, 420, 1220, 1.3], [d, 420, 1220, 1.38]]); return { x, y, z, r: 0 }; },
    [{ at: wSix, amt: 0.05 }, { at: wTank, amt: 0.12 }]);
  const shake = f >= wSix ? Math.sin(f * 1.3) * 3 : 0;
  const mood = gregMood(cfg, f, { brow: -0.6 * clamp((f - wTank) / 8), look: [-6, 0], tilt: f >= wTank ? -3 : 0 });
  const before = (
    <g>
      <g transform={`translate(${shake} 0)`}><House3 f={f} x={DOOR.x} y={DOOR.y} lit={1} /></g>
      {f >= wSix && Array.from({ length: 6 }, (_, i) => { const t = ((f - wSix) * 0.03 + i * 0.17) % 1; return <circle key={i} cx={DOOR.x - 60 + i * 24} cy={DOOR.y - 240 - t * 120} r={14 + t * 18} fill="#e8e0d0" opacity={0.6 * (1 - t)} />; })}
      <Chest x={CH.x} y={CH.y} open f={f} />
      <CrowdLayer f={f} p={() => 1} mouth={f >= wTank ? 'o' : 'smile'} />
    </g>
  );
  return (
    <>
      <Stage f={f} keys={keys} mood={mood} before={before} after={<Tank f={f} x={DOOR.x + 250} y={DOOR.y + 230} s={1.0} at={wTank - 6} />} />
      <Vig a={0.42} />
      <Hud f={f} tiles={hudT(CIT, TRE)} />
      <Pill f={f} at={wSix} until={wOne} text="6 SOLDIERS" y={440} w={520} col="#9be07a" />
      <Pill f={f} at={wOne} until={wTank - 4} text="1 HOUSE (FITS 10)" y={440} w={700} col="#ff9f6b" />
      <Pill f={f} at={wTank} text="+1 TANK" y={440} w={460} col="#ff4d6d" size={60} />
    </>
  );
};

/* ------------------------------------------------------------------ beat 3: a viewer becomes the town superhero */
export const Gr4Hero: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const wAsked = wf(cfg, 'asked'), wSuper = wf(cfg, 'superhero.'), wEthan = wf(cfg, 'Ethan...'), wHired = wf(cfg, 'hired.');
  const HX = 470, HY = 1250;
  const keys = mkKeys(d, (g) => { const [x, y, z] = way(g, [[0, 480, 1060, 1.05], [wEthan - 4, 480, 1080, 1.1], [wEthan + 10, HX, 1120, 1.7], [d, HX, 1110, 1.85]]); return { x, y, z, r: 0 }; },
    [{ at: wSuper, amt: 0.05 }, { at: wEthan, amt: 0.08 }, { at: wHired, amt: 0.1 }]);
  const mood = gregMood(cfg, f, { brow: 0.6 * clamp((f - wHired) / 6), look: [-4, 0] });
  const hr: Pt = f >= wHired ? [lerp(88, 120, Math.abs(Math.sin(f * 0.4))), -260] : REST_R;
  const before = (
    <g>
      <House3 f={f} x={DOOR.x} y={DOOR.y} lit={1} />
      <Chest x={CH.x} y={CH.y} open f={f} />
      <CrowdLayer f={f} p={() => 1} mouth={f >= wHired ? 'smile' : 'o'} />
      <Tank f={f} x={DOOR.x + 250} y={DOOR.y + 230} s={0.8} at={-99} />
    </g>
  );
  return (
    <>
      <Stage f={f} keys={keys} mood={mood} hr={hr} before={before} after={<Hero f={f} x={HX} y={HY} at={wEthan - 2} fly={f >= wHired ? Math.max(0, Math.sin((f - wHired) * 0.08)) * 30 : 0} />} />
      <Vig a={0.38} />
      <Hud f={f} tiles={hudT(CIT, TRE)} />
      <Card f={f} at={wAsked} until={wEthan} user="ethanjurje" text="Can I be the town superhero?" />
      <Pill f={f} at={wEthan} text="TOWN SUPERHERO: ETHAN" y={440} w={860} size={46} col="#5fb8ff" />
      {f >= wHired && f < wHired + 3 && <rect width={1080} height={1920} fill="#fff" opacity={0.3} />}
    </>
  );
};

/* ------------------------------------------------------------------ beat 4: the mafia opened a casino */
export const Gr4Casino: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const wBut = wf(cfg, 'But'), wLeft = wf(cfg, 'left.'), wLake = wf(cfg, 'lake...'), wCasino = wf(cfg, 'casino.');
  const keys = mkKeys(d, (g) => { const [x, y, z] = way(g, [[0, 520, 1040, 1.05], [wLeft, 640, 980, 1.2], [wLake, CASINO.x, CASINO.y + 40, 1.6], [wCasino, CASINO.x, CASINO.y - 10, 2.1], [d, CASINO.x, CASINO.y - 20, 2.2]]); return { x, y, z, r: lerp(1, -1, clamp(g / d)) }; },
    [{ at: wBut, amt: 0.05 }, { at: wCasino, amt: 0.12 }]);
  const mood = gregMood(cfg, f, { brow: -0.8 * clamp((f - wLeft) / 8), look: [6, -2] });
  const before = (
    <g>
      <House3 f={f} x={DOOR.x} y={DOOR.y} lit={1} />
      <Chest x={CH.x} y={CH.y} open f={f} />
      <CrowdLayer f={f} p={() => 1} mouth="o" />
      <Casino f={f} b={clamp((f - wCasino + 8) / 12)} />
      <MobAtCasino f={f} p={clamp((f - wBut) / 40)} />
    </g>
  );
  return (
    <>
      <Stage f={f} keys={keys} mood={mood} before={before} />
      <Vig a={0.48} />
      <Hud f={f} tiles={hudT(CIT, TRE)} />
      <Pill f={f} at={wBut} until={wCasino} text="THE MAFIA NEVER LEFT" y={440} w={820} size={48} col="#c58bff" />
      <Pill f={f} at={wCasino} text="THEY OPENED A CASINO" y={440} w={820} size={48} col="#ffd84d" />
      {f >= wCasino && f < wCasino + 3 && <rect width={1080} height={1920} fill="#fff" opacity={0.3} />}
    </>
  );
};

/* ------------------------------------------------------------------ beat 5: the choice */
export const Gr4Cta: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const wOne = wf(cfg, 'One:'), wTwo = wf(cfg, 'Two:'), wCom = wf(cfg, 'Comment'), wFol = wf(cfg, 'Follow'), wLike = wf(cfg, 'Like'), wDay = wf(cfg, 'Day'), wDecide = wf(cfg, 'decide.');
  const keys = mkKeys(d, (g) => { const [x, y, z] = way(g, [[0, 520, 1040, 1.02], [wCom, 520, 1050, 1.06], [wDay, 540, 1040, 1.1], [d, 540, 1030, 1.14]]); return { x, y, z, r: lerp(-1, 1, clamp(g / d)) }; },
    [{ at: wOne, amt: 0.05 }, { at: wTwo, amt: 0.05 }, { at: wCom, amt: 0.05 }, { at: wDecide, amt: 0.1 }]);
  const exc = clamp((f - wCom) / 6);
  const mood = gregMood(cfg, f, { brow: 0.6 * exc, tilt: Math.sin(f * 0.09) * 2 });
  const hl: Pt = f >= wCom && f < wDay ? [-128 + Math.sin(f * 0.5) * 12, -300] : REST_L;
  const hr: Pt = f >= wCom && f < wDay ? [132 + Math.sin(f * 0.5 + 1) * 12, -300] : REST_R;
  const before = (
    <g>
      <House3 f={f} x={DOOR.x} y={DOOR.y} lit={1} />
      <Chest x={CH.x} y={CH.y} bump={f >= wLike && f < wLike + 12 ? 1 - (f - wLike) / 12 : 0} open f={f} />
      <CrowdLayer f={f} p={() => 1} />
      <Tank f={f} x={DOOR.x + 250} y={DOOR.y + 230} s={0.8} at={-99} />
      <Casino f={f} b={1} />
    </g>
  );
  return (
    <>
      <Stage f={f} keys={keys} mood={mood} hl={hl} hr={hr} before={before} after={<Hero f={f} x={470} y={1250} at={-99} />} />
      <Vig a={0.4} />
      <Hud f={f} tiles={hudT(CIT, TRE)} hot={{ cit: wFol, tre: wLike }} plus={[{ k: 'cit', at: wFol + 2, text: '+1' }, { k: 'tre', at: wLike + 2, text: '+$1' }]} />
      <Pill f={f} at={0} until={wDay} text="DAY 4: HERO or TAX" y={440} w={760} size={48} />
      {f < wDay && <Opt f={f} at={wOne} y={560} n={1} text="SEND THE HERO" col="#5fb8ff" />}
      {f < wDay && <Opt f={f} at={wTwo} y={690} n={2} text="TAX THE CASINO" col="#ffd84d" />}
      <Btn f={f} at={wFol} x={290} label="FOLLOW" sub="= 1 CITIZEN" g1="#5fd8ff" g2="#2a8fd0" id="gBtnF4" icon={<g><Person c="#fff" /></g>} />
      <Btn f={f} at={wLike} x={790} label="LIKE" sub="= $1" g1="#ff7a9a" g2="#e0306a" id="gBtnL4" icon={<g transform="scale(1.35)"><Heart /></g>} />
      <Pill f={f} at={wDay} text="COMMENT:  1  or  2" y={560} w={600} size={44} col="#ffe14d" />
    </>
  );
};
