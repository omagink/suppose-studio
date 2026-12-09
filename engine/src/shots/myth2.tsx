// MYTH OR TRUE? #2: "your goldfish forgets you every three seconds" -> MYTH (memories last weeks to months:
// Live Science quoting Culum Brown; Discover Wildlife: "at least three months", lever + feeding-time learning).
// Next question: a penny dropped from the Empire State Building (answer in #3: MYTH, ~25 mph, Louis Bloomfield).
// Original code-drawn art only; reuses the clay tower and bowl from myth.tsx.
import React from 'react';
import { useCurrentFrame, clamp, pop, noise1 } from '../engine';
import type { ShotProps } from '../types';
import { wf } from './common';
import { G, RBox, Shd } from './clay';
import { lerp } from './clay2';
import { Chip, Stamp, eo } from './sit';
import { Frame, Storm, QBtn, Ring, Fish, MYTH, TRUE, INKD, GROUND, TIP, rnd } from './myth';

const CX = 540, CY = 990, R = 270, WL = CY - R * 0.62;
const BTN = { x: CX + 196, y: CY + 70 }; // the feeding button inside the bowl (right wall)

/** bowl with a controllable fish: pos/scale/squash come from the shot */
const Bowl2: React.FC<{ f: number; fx: number; fy: number; dir: number; fs?: number; squash?: number; bonk?: number; press?: number; flakes?: number; showBtn?: number; stars?: number }> = ({ f, fx, fy, dir, fs = 1, squash = 0, bonk = 0, press = 0, flakes = -1, showBtn = 0, stars = 0 }) => (
  <g>
    <defs><clipPath id="m2Water"><rect x={CX - R} y={WL} width={2 * R} height={2 * R} /></clipPath><clipPath id="m2Bowl"><circle cx={CX} cy={CY} r={R} /></clipPath></defs>
    <Shd x={CX} y={CY + R + 6} w={230} />
    <g clipPath="url(#m2Bowl)">
      <circle cx={CX} cy={CY} r={R} fill="#cfefff" opacity={0.18} />
      <g clipPath="url(#m2Water)">
        <rect x={CX - R} y={WL} width={2 * R} height={2 * R} fill="#4cc3f0" opacity={0.55} />
        <ellipse cx={CX} cy={CY + R - 10} rx={R} ry={60} fill={G('#c9a27a')} />
        {[[-120, 0], [-60, 1], [70, 2]].map(([dx, i]) => <path key={i} d={`M ${CX + dx} ${CY + R - 40} q ${Math.sin(f * 0.06 + i) * 14} -70 0 -150`} stroke="#2fa45a" strokeWidth={22} fill="none" strokeLinecap="round" />)}
        {showBtn > 0 && <g transform={`translate(${BTN.x} ${BTN.y}) scale(${showBtn})`}>
          <rect x={10} y={-50} width={60} height={100} rx={14} fill={G('#6b7280')} />
          <circle cx={6 + press * 10} cy={0} r={34} fill={G('#ef4444')} />
          <circle cx={-2 + press * 10} cy={-10} r={10} fill="#fff" opacity={0.45} />
        </g>}
        {flakes >= 0 && Array.from({ length: 9 }, (_, k) => {
          const t = flakes - k * 1.5; if (t < 0) return null;
          const x = CX + 60 + (rnd(k * 5.3) - 0.5) * 200 + Math.sin(t * 0.15 + k) * 10, y = WL - 20 + Math.min(t * 6, 300);
          return <rect key={k} x={x} y={y} width={16} height={10} rx={3} fill={['#f59e0b', '#fde047', '#fb7185'][k % 3]} transform={`rotate(${t * 6 + k * 40} ${x + 8} ${y + 5})`} />;
        })}
        <g transform={`translate(${fx} ${fy}) scale(${fs * (1 + squash * 0.25)} ${fs * (1 - squash * 0.3)}) translate(${-fx} ${-fy})`}><Fish f={f} x={fx} y={fy} dir={dir} /></g>
        {[0, 1, 2, 3].map((k) => { const t = ((f * 0.02 + k * 0.25) % 1); return <circle key={k} cx={fx + dir * 100 + Math.sin(t * 9 + k) * 8} cy={fy - t * (fy - WL)} r={7 + k * 2} fill="none" stroke="#fff" strokeWidth={4} opacity={0.75 * (1 - t)} />; })}
      </g>
      <ellipse cx={CX} cy={WL} rx={R * 0.79} ry={18} fill="#9fe3ff" opacity={0.6} />
    </g>
    <circle cx={CX} cy={CY} r={R} fill="none" stroke="#ffffff" strokeOpacity={0.55} strokeWidth={10} />
    {bonk > 0 && (() => { const nx = fx + 150 * fs, ny = fy - 10; return <g opacity={Math.min(1, bonk * 1.6)}>
      {[-1.1, -0.55, 0, 0.55, 1.1].map((a, k) => <line key={k} x1={nx + Math.cos(a) * 40} y1={ny + Math.sin(a) * 40} x2={nx + Math.cos(a) * (95 + (1 - bonk) * 60)} y2={ny + Math.sin(a) * (95 + (1 - bonk) * 60)} stroke="#fff6c8" strokeWidth={12} strokeLinecap="round" />)}
      <text x={nx - 10} y={fy - 150 - (1 - bonk) * 30} textAnchor="middle" fontFamily="'Anton', sans-serif" fontSize={96 * Math.min(1.1, 0.6 + (1 - bonk) * 2)} fill="#ffe27a" stroke={INKD} strokeWidth={8} paintOrder="stroke" transform={`rotate(-8 ${nx} ${fy - 150})`}>BONK!</text>
    </g>; })()}
    {stars > 0 && [0, 1, 2].map((k) => { const a = f * 0.18 + k * 2.09; return <text key={k} x={fx + Math.cos(a) * 80} y={fy - 110 + Math.sin(a) * 22} fontSize={52} textAnchor="middle" fill="#ffe27a" stroke={INKD} strokeWidth={4} paintOrder="stroke" opacity={stars}>★</text>; })}
    <path d={`M ${CX - R * 0.72} ${CY - R * 0.3} A ${R * 0.8} ${R * 0.8} 0 0 1 ${CX - R * 0.2} ${CY - R * 0.78}`} stroke="#fff" strokeWidth={14} strokeLinecap="round" fill="none" opacity={0.55} />
    <ellipse cx={CX} cy={CY - R * 0.72} rx={R * 0.62} ry={22} fill="none" stroke="#fff" strokeOpacity={0.6} strokeWidth={8} />
  </g>
);

/** wall clock above the bowl: hands sweep to dinner time */
const Clock: React.FC<{ f: number; at: number; spin: number }> = ({ f, at, spin }) => {
  if (f < at) return null;
  const s = Math.min(pop(f, at), 1.05), h = -60 + spin * 240, m = spin * 360 * 4;
  return (
    <g transform={`translate(760 660) scale(${s})`}>
      <circle r={96} fill={G('#f5f0e6')} stroke="#7c5a3a" strokeWidth={14} />
      {Array.from({ length: 12 }, (_, k) => <rect key={k} x={-4} y={-82} width={8} height={16} rx={3} fill={INKD} transform={`rotate(${k * 30})`} />)}
      <rect x={-6} y={-48} width={12} height={54} rx={6} fill={INKD} transform={`rotate(${h})`} />
      <rect x={-4} y={-72} width={8} height={78} rx={4} fill="#ef4444" transform={`rotate(${m})`} />
      <circle r={10} fill={INKD} />
    </g>
  );
};

const Room2: React.FC<{ f: number; children: React.ReactNode; clock?: React.ReactNode }> = ({ children, clock }) => (
  <g>
    <defs><linearGradient id="m2Wall" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#173a4a" /><stop offset="1" stopColor="#2f6476" /></linearGradient></defs>
    <rect x={-1600} y={-1400} width={4300} height={3400} fill="url(#m2Wall)" />
    <ellipse cx={540} cy={900} rx={560} ry={520} fill="url(#glowG)" opacity={0.7} />
    {clock}
    <RBox x={-200} y={1262} w={1480} h={90} r={20} c="#b07a4f" />
    <rect x={-200} y={1352} width={1480} height={900} fill="#5c3b2a" />
    {children}
  </g>
);
const swim = (f: number) => ({ fx: CX + Math.sin(f * 0.045) * 120, fy: CY + 30 + Math.sin(f * 0.09) * 36, dir: Math.cos(f * 0.045) >= 0 ? 1 : -1 });

/* ================================================================== 1. QUESTION: fish bonks the glass in frame 1 */
export const M2Q: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const wMyth = wf(cfg, 'Myth'), wTrue = wf(cfg, 'true?'), wThree = wf(cfg, 'three');
  // frames 0-5: fish rushes the front glass (grows), 6: bonk, then it backs off dazed and swims
  const rush = clamp(f / 6), back = eo((f - 6) / 14);
  const s0 = swim(f - 20);
  const fx = f < 6 ? lerp(CX - 60, CX + 30, rush) : lerp(CX + 30, s0.fx, back);
  const fy = f < 6 ? CY + 20 : lerp(CY + 20, s0.fy, back);
  const fs = f < 6 ? lerp(1.0, 1.55, rush) : lerp(1.55, 1, back);
  const squash = f >= 6 ? Math.exp(-(f - 6) / 4) * Math.abs(Math.cos((f - 6) * 0.9)) : 0;
  const bonk = f >= 6 && f < 24 ? 1 - (f - 6) / 18 : 0;
  const stars = f >= 8 && f < 50 ? Math.min(1, (f - 8) / 4, (50 - f) / 8) : 0;
  // "three" gets a pop: the fish stops, blank stare (a joke on the claim)
  const cam = [[0, 560, 1000, 2.0], [7, 560, 1000, 1.9], [30, 540, 1000, 1.18], [d, 540, 990, 1.24]];
  return <Frame f={f} lf={f} cam={cam} shake={f >= 6 ? Math.exp(-(f - 6) / 5) : 0} rain={0}
    world={<Room2 f={f}><Bowl2 f={f} fx={fx} fy={fy} dir={f < 20 ? 1 : s0.dir} fs={fs} squash={squash} bonk={bonk} stars={stars} /></Room2>}
    ui={<>
      <Chip f={f} at={12} text="3-SECOND MEMORY?" y={470} size={60} />
      {f >= wThree && f < wMyth && <Stamp f={f} at={wThree} until={wMyth} text="3 SEC" col="#141420" y={640} size={84} rot={6} />}
      <QBtn f={f} at={wMyth} x={250} label="MYTH" col={MYTH} />
      <QBtn f={f} at={wTrue} x={830} label="TRUE" col={TRUE} />
    </>} />;
};

/* ================================================================== 2. COUNTDOWN */
export const M2T: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const w3 = wf(cfg, 'Three.'), w2 = wf(cfg, 'Two.'), w1 = wf(cfg, 'One.');
  const n = f >= w1 ? '1' : f >= w2 ? '2' : '3';
  const prog = 1 - clamp((f - w3) / Math.max(1, d - w3));
  const hot = f >= w1 ? w1 : f >= w2 ? w2 : w3;
  const s = swim(f + 40);
  const cam = [[0, 540, 990, 1.24], [d, 540, 960, 1.5]];
  return <Frame f={f} lf={f} cam={cam} shake={0.1} rain={0}
    world={<Room2 f={f}><Bowl2 f={f} {...s} /></Room2>}
    ui={<>
      <Chip f={f} at={0} text="3-SECOND MEMORY?" y={470} size={60} />
      <QBtn f={f} at={-30} x={250} label="MYTH" col={MYTH} pulse={1} />
      <QBtn f={f} at={-30} x={830} label="TRUE" col={TRUE} pulse={1} />
      <Ring f={f} at={0} n={n} prog={prog} hot={hot} />
    </>} />;
};

/* ================================================================== 3. ANSWER: MYTH, fish presses the food button, day counter, clock */
export const M2A: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const wMyth = wf(cfg, 'Myth!'), wGold = wf(cfg, 'Goldfish'), wMon = wf(cfg, 'months.'), wDin = wf(cfg, 'dinner');
  const PER = 26; // one button press every PER frames after "Goldfish"
  const k = f < wGold ? -1 : Math.floor((f - wGold) / PER), ph = f < wGold ? 0 : ((f - wGold) % PER) / PER;
  // fish darts to the button (0-.35), presses (.35-.5), backs off (.5-1)
  const s = swim(f + 40);
  const atBtn = f < wGold ? 0 : ph < 0.35 ? eo(ph / 0.35) : ph < 0.5 ? 1 : 1 - eo((ph - 0.5) / 0.5);
  const fx = lerp(s.fx, BTN.x - 150, atBtn), fy = lerp(s.fy, BTN.y, atBtn), dir = f < wGold ? s.dir : 1;
  const press = f >= wGold && ph >= 0.35 && ph < 0.5 ? 1 : 0;
  const lastPress = f < wGold ? -1 : wGold + k * PER + Math.round(0.35 * PER);
  const flakes = lastPress >= 0 && f >= lastPress ? f - lastPress : -1;
  const day = f < wGold ? 1 : Math.min(90, 1 + Math.round(89 * clamp((f - wGold) / Math.max(1, wMon - wGold))));
  const spin = clamp((f - wDin + 10) / 20);
  const cam = f < wGold ? [[0, 540, 990, 1.5], [wGold, 540, 990, 1.4]] : [[0, 570, 980, 1.42], [d - wGold, 585, 965, 1.52]];
  return <Frame f={f} lf={f < wGold ? f : f - wGold} cam={cam} shake={f < 6 ? Math.exp(-f / 4) * 0.5 : 0} rain={0}
    world={<Room2 f={f} clock={<Clock f={f} at={wDin - 10} spin={spin} />}><Bowl2 f={f} fx={fx} fy={fy} dir={dir} press={press} flakes={flakes} showBtn={f < wGold ? 0 : Math.min(pop(f, wGold), 1.05)} /></Room2>}
    ui={<>
      <Stamp f={f} at={wMyth} until={wGold} text="MYTH" col={MYTH} y={860} size={150} />
      {f < wGold && <><QBtn f={f} at={-30} x={250} label="MYTH" col={MYTH} state={1} stateAt={wMyth} /><QBtn f={f} at={-30} x={830} label="TRUE" col={TRUE} state={-1} stateAt={wMyth} /></>}
      {f >= wGold && f < wMon && <Chip f={f} at={wGold} text={`STILL REMEMBERS: DAY ${day}`} y={1300} col="#141420" size={52} />}
      {f >= wMon && f < wDin - 10 && <Chip f={f} at={wMon} text="REMEMBERS FOR MONTHS" y={1300} col={MYTH} size={58} />}
      <Chip f={f} at={wDin - 10} text="IT KNOWS DINNER TIME" y={1300} col="#22a85a" size={58} />
    </>} />;
};

/* ================================================================== 4. NEXT QUESTION: penny off the tower */
const Penny: React.FC<{ f: number; x: number; y: number; s?: number }> = ({ f, x, y, s = 1 }) => {
  const sq = Math.abs(Math.cos(f * 0.5));
  return (
    <g transform={`translate(${x} ${y}) scale(${s})`}>
      <ellipse rx={56} ry={56} fill="#ffcf8a" opacity={0.35} filter="url(#softBlur)" />
      <g transform={`scale(${0.25 + 0.75 * sq} 1)`}>
        <circle r={34} fill={G('#c86f32')} stroke="#8a4317" strokeWidth={5} />
        <circle r={23} fill="none" stroke="#f2a765" strokeWidth={4} opacity={0.8} />
        <ellipse cx={-10} cy={-12} rx={8} ry={5} fill="#fff" opacity={0.5} />
      </g>
    </g>
  );
};
export const M2N: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const wPen = wf(cfg, 'penny'), wKill = wf(cfg, 'kill'), wCom = wf(cfg, 'Comment'), wAns = wf(cfg, 'Answer');
  const wEnd = Math.round(cfg.words[cfg.words.length - 1].t1 * 30) - cfg.startFrame + 4;
  // penny drops from the spire at "penny" and lands at "Comment"
  const t = clamp((f - wPen) / Math.max(1, wCom - wPen));
  const py = f < wPen ? TIP[1] - 10 : lerp(TIP[1] - 10, GROUND - 6, t * t * 0.35 + t * 0.65);
  const px = TIP[0] + 40 + Math.sin(f * 0.2) * 26 * (f < wPen ? 0 : 1);
  const landed = f >= wCom;
  const bounce = landed ? Math.abs(Math.sin((f - wCom) * 0.5)) * 50 * Math.exp(-(f - wCom) / 8) : 0;
  const down = f < wPen ? 0 : clamp((py - 700) / 600);
  const camY = f < wPen ? 680 : landed ? 1150 : Math.min(py, 1500);
  const cam = f < wPen ? [[0, 540, 760, 1.25], [wPen, 540, 680, 1.45]] : landed ? [[0, 540, Math.min(py, 1500), 1.45], [14, 540, 1260, 1.05], [d, 540, 1260, 1.08]] : [[0, 540, camY, 1.45], [1, 540, camY, 1.45]];
  const lf = f < wPen ? f : landed ? f - wCom : 0;
  return <Frame f={f} lf={lf} cam={cam} shake={landed ? Math.exp(-(f - wCom) / 5) * 0.25 : 0} rain={0.5}
    world={<Storm f={f} flash={0} hit={0.15} glow={0.15} down={down} front={<Penny f={f} x={px} y={py - bounce} s={landed ? 1.3 : 1.15} />} />}
    ui={<>
      <Chip f={f} at={0} until={wPen} text="NEXT ONE" y={450} col="#141420" size={62} />
      <Chip f={f} at={wPen} until={wEnd} text="PENNY FROM THE TOP?" y={450} col="#141420" size={58} />
      {f >= wKill && f < wCom && <Stamp f={f} at={wKill} until={wCom} text="DEADLY?" col={MYTH} y={620} size={92} rot={-6} />}
      {f >= wCom && <Chip f={f} at={wAns} until={wEnd} text="ANSWER TOMORROW" y={556} col={MYTH} size={46} />}
      <Stamp f={f} at={wEnd} text="SEND TO A BELIEVER" col="#e0306a" y={520} size={74} rot={-5} />
      <QBtn f={f} at={wCom} x={250} label="MYTH" col={MYTH} pulse={1} />
      <QBtn f={f} at={wCom + 4} x={830} label="TRUE" col={TRUE} pulse={1} />
    </>} />;
};
