// ROOMMATES Day 1 shots (clay). Beats: hook, intro, rules, search, suspects, camera, cta.
import React from 'react';
import { useCurrentFrame, clamp, pop, Easing } from '../engine';
import { FONT_HEAD } from '../theme';
import type { ShotProps } from '../types';
import { wf } from './common';
import { Camera } from '../components/Camera';
import { mkKeys } from './greg';
import { Vig } from './greg4';
import { Guy, ClayDefs, G, Blob, Limb, Shd, dk, lite } from './clay';
import type { Face } from './clay';
import { Apartment, Sticky, Pizza, Crumbs, PizzaBox, CPill, ClayHud, CBtn, Tag, Coin, RentJar, way, lerp, ease, DishPile } from './clay2';

export const sm = (f: number, a: number, b: number) => ease(clamp((f - a) / Math.max(1, b - a)));
export const INKD = '#2c1838';
export const keysOf = (d: number, pts: number[][], punches: { at: number; amt: number }[] = [], roll = 0) =>
  mkKeys(d, (g) => { const [x, y, z] = way(g, pts); return { x, y, z, r: Math.sin(g * 0.02) * roll }; }, punches);

/** shared frame: camera world + screen UI */
export const Frame: React.FC<{ f: number; keys: ReturnType<typeof keysOf>; world: React.ReactNode; ui?: React.ReactNode; room?: number; rent?: number; hotRoom?: number; hotRent?: number; vig?: number }> = ({ f, keys, world, ui, room = 4, rent = 0, hotRoom, hotRent, vig = 0.4 }) => (
  <>
    <Camera keys={keys}>{world}</Camera>
    <Vig a={vig} />
    <ClayHud f={f} room={room} rent={rent} hotRoom={hotRoom} hotRent={hotRent} />
    {ui}
    <ClayDefs />
  </>
);

/* spots (world) */
export const SP = { dev: 560, kayla: 790, mason: 1020, tori: 330, row: 1450 };

/* ================================================================== 1. HOOK */
const SHADOW_HAND = '#262c4a';
export const RmHook: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const wAte = wf(cfg, 'ate'), wLast = wf(cfg, 'last'), wName = wf(cfg, 'name'), wSticky = wf(cfg, 'sticky'), wLabel = wf(cfg, 'label'), wGone = wf(cfg, 'gone'), wNote = wf(cfg, 'note', 1);
  const keys = keysOf(d, [[0, 800, 1200, 1.85], [wAte - 8, 800, 1205, 2.0], [wAte + 14, 800, 1195, 2.1], [wName, 800, 1170, 2.3], [wSticky, 800, 1160, 2.5], [wLabel + 6, 800, 1160, 2.55], [wNote, 800, 1165, 2.55], [wGone + 2, 800, 1180, 2.2], [d, 780, 1150, 1.45]], [{ at: wAte, amt: 0.1 }, { at: wName, amt: 0.05 }, { at: wGone, amt: 0.08 }], 0.8);
  const BX = 800, BY = 1262, bs = 1.0;
  // the grab: a shadow hand enters from the right, takes the slice, leaves
  const gIn = sm(f, wAte - 14, wAte), gOut = sm(f, wAte, wAte + 16);
  const hx = f < wAte ? lerp(1150, BX + 6, gIn) : lerp(BX + 6, 1220, gOut), hy = f < wAte ? lerp(1000, BY - 28, gIn) : lerp(BY - 28, 940, gOut);
  const sliceGone = f >= wAte;
  const noteGone = f >= wGone;
  const noteP = sm(f, wGone, wGone + 14);
  const noteRot = f < wGone ? -3 + Math.sin(f * 0.5) * (f > wSticky && f < wSticky + 12 ? 4 : 0.4) : -3 + noteP * 220;
  const world = (
    <g>
      <Apartment f={f} box={false} />
      <g filter="url(#clayT)">
        <PizzaBox x={BX} y={BY} s={bs} slice={!sliceGone} note={!noteGone} noteRot={noteRot} />
        {/* peeled-note residue */}
        {noteGone && <rect x={BX - 44} y={BY - 130} width={88} height={10} rx={3} fill="#f4de6a" opacity={0.55} />}
      </g>
      {/* flying note */}
      {noteGone && noteP < 1 && <g transform={`translate(${noteP * 380} ${-noteP * 240})`} opacity={1 - noteP * 0.9}><Sticky x={BX} y={BY - 40 - 78} rot={-3 + noteP * 220} s={0.9 * (1 - noteP * 0.4)} /></g>}
      {/* shadow hand */}
      {f >= wAte - 14 && f < wAte + 18 && (
        <g>
          <Limb d={`M ${hx + 420} ${hy - 200} L ${hx + 160} ${hy - 90} L ${hx} ${hy}`} w={58} c={SHADOW_HAND} />
          <Blob cx={hx} cy={hy} rx={34} ry={30} c={SHADOW_HAND} />
          {[0, 1, 2, 3].map((i) => <ellipse key={i} cx={hx - 22 - i * 9} cy={hy - 22 + i * 12} rx={9} ry={13} fill={G(SHADOW_HAND)} transform={`rotate(${-50 + i * 14} ${hx - 22 - i * 9} ${hy - 22 + i * 12})`} />)}
          {f >= wAte && <g transform={`translate(${hx - 20} ${hy - 4}) rotate(${-30 + gOut * 20})`}><Pizza x={0} y={0} s={0.95} rot={0} /></g>}
        </g>
      )}
      {f >= wAte && f < wAte + 20 && <g opacity={1 - (f - wAte) / 20}>{[0, 1, 2, 3, 4, 5].map((i) => <circle key={i} cx={BX + Math.cos(i * 1.1) * (20 + (f - wAte) * 6)} cy={BY - 28 + Math.sin(i * 1.1) * (14 + (f - wAte) * 3)} r={9 - i} fill="#fff" />)}</g>}
    </g>
  );
  return (
    <Frame f={f} keys={keys} world={world} vig={0.5}
      ui={<>
        <CPill f={f} at={wLast} until={wLast + 52} text="THE LAST SLICE" col="#ffb3a0" w={620} y={470} />
        <CPill f={f} at={wSticky} until={wSticky + 26} text="STICKY NOTE" col="#ffe259" w={560} y={470} />
        <CPill f={f} at={wLabel} until={wLabel + 40} text="LABELED" col="#9fe6c8" w={420} y={470} />
        <CPill f={f} at={wGone} text="NOTE: GONE" col="#ff7b7b" w={540} y={470} />
      </>} />
  );
};

/* ================================================================== helpers for the remaining shots */
export const Suitcase: React.FC = () => (
  <g transform="translate(0 30)"><rect x={-34} y={-6} width={68} height={52} rx={9} fill={G('#a8683a')} /><rect x={-12} y={-16} width={24} height={14} rx={6} fill="none" stroke="#6b3f20" strokeWidth={5} /><rect x={-34} y={14} width={68} height={6} fill="#6b3f20" opacity={0.4} /></g>
);
export const Can: React.FC<{ x?: number; y?: number; s?: number }> = ({ x = 0, y = 0, s = 1 }) => (
  <g transform={`translate(${x} ${y}) scale(${s})`}><rect x={-14} y={-46} width={28} height={50} rx={7} fill={G('#2fd0ff')} /><rect x={-14} y={-30} width={28} height={14} fill="#1a8fcf" /><path d="M -3 -26 L 5 -26 L 0 -18 Z" fill="#ffe14d" /><ellipse cx={0} cy={-46} rx={14} ry={4} fill="#c6d0e0" /></g>
);
export const Remote: React.FC = () => <g transform="rotate(-70) translate(0 -8)"><rect x={-9} y={-30} width={18} height={60} rx={7} fill={G('#2e2e44')} /><circle cx={0} cy={-14} r={4} fill="#ff5a5a" /><circle cx={0} cy={0} r={4} fill="#5aa8ff" /></g>;
export const Bubble: React.FC<{ x: number; y: number; text: string; s?: number; col?: string }> = ({ x, y, text, s = 1, col = '#ffffff' }) => (
  <g transform={`translate(${x} ${y}) scale(${s})`}>
    <ellipse cx={0} cy={72} rx={90} ry={12} fill="url(#shadowG)" />
    <path d="M -20 36 L -34 62 L 8 40 Z" fill={G(col)} />
    <rect x={-100} y={-40} width={200} height={84} rx={42} fill={G(col)} />
    <text y={20} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={50} fill={INKD} letterSpacing={3}>{text}</text>
  </g>
);

/* ================================================================== 2. INTRO: this is Dev, four roommates, one apartment, rent, fridge */
export const RmIntro: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const wDev = wf(cfg, 'Dev'), wFour = wf(cfg, 'Four'), wApt = wf(cfg, 'apartment'), wSix = wf(cfg, 'Sixteen'), wDue = wf(cfg, 'due'), wFri = wf(cfg, 'Friday'), wFridge = wf(cfg, 'fridge'), wSeen = wf(cfg, 'seen'), wThings = wf(cfg, 'things');
  const keys = keysOf(d, [[0, 650, 1240, 1.72], [wDev + 6, 640, 1236, 1.8], [wFour - 2, 640, 1236, 1.76], [wFour + 16, 740, 1170, 1.08], [wApt - 6, 750, 1160, 1.0], [wApt + 14, 790, 1030, 0.86], [wSix, 830, 1050, 0.98], [wSix + 30, 880, 1030, 1.02], [wFri - 6, 940, 1040, 1.06], [wFri + 22, 940, 1040, 1.08], [wFridge - 6, 860, 1060, 1.05], [wFridge + 22, 500, 1020, 1.15], [d, 480, 1020, 1.16]],
    [{ at: wDev, amt: 0.05 }, { at: wFour, amt: 0.05 }, { at: wFri, amt: 0.07 }, { at: wSeen, amt: 0.06 }], 0.6);
  const RY = 1400;
  const talk = (a: number, b: number): 'talk' | 'smile' => (f >= a && f < b ? 'talk' : 'smile');
  const wave = (a: number): [number, number] => [70 + Math.sin(f * 0.5) * 12, -214 + Math.sin(f * 0.5) * 8];
  const showAll = f >= wFour - 4;
  const sweat = sm(f, wFri, wFri + 8) * (f < wFridge ? 1 : 0.0);
  const eyes = sm(f, wFridge, wFridge + 12), look: [number, number] = [Math.sin(f * 0.09) * 0.9, Math.sin(f * 0.13 + 1) * 0.4];
  const seen = f >= wSeen;
  const world = (
    <g>
      <Apartment f={f} stamp={sm(f, wFri, wFri + 8)} fridge={{ eyes, look: seen ? [0, 0.2] : look, sweat: seen ? 1 : 0, shake: f >= wSeen ? 3 * Math.exp(-(f - wSeen) / 40) : 0, f }} jar={0} />
      <Guy who="tori" x={450} y={RY} s={1.1} f={f} seed={1} face={{ mouth: 'smile', brow: 0.3 }} hr={f >= wFour + 4 && f < wFour + 40 ? wave(0) : undefined} hands={['open', 'open']} />
      <Guy who="kayla" x={830} y={RY} s={1.1} f={f} seed={2} face={{ eyes: 'half', mouth: f >= wFour + 10 && f < wFour + 34 ? 'o' : 'flat' }} />
      <Guy who="mason" x={1020} y={RY} s={1.1} f={f} seed={3} face={{ mouth: 'grin', brow: 0.4 }} hl={f >= wFour + 16 && f < wFour + 46 ? [-70 - Math.sin(f * 0.5) * 8, -214] : undefined} />
      <Guy who="dev" x={640} y={RY} s={1.15} f={f} seed={0} face={{ mouth: f < wDev + 40 ? talk(wDev, wDev + 30) : f >= wFri ? 'wobble' : 'smile', brow: f >= wFri ? 0.9 : 0.1, sweat }} hr={f < wDev + 40 ? [34, -126] : undefined} hands={[undefined as any, 'open']} />
      {f >= wDev && f < wFour - 2 && <Tag f={f} at={wDev} x={640} y={1015} name="DEV" sub="THE NEAT FREAK" col="#8fd9c8" s={0.95} />}
      {showAll && f < wApt + 12 && <>
        <Tag f={f} at={wFour + 2} x={450} y={1062} name="TORI" sub="LOUD COOK" col="#ffa98a" s={0.78} />
        <Tag f={f} at={wFour + 8} x={830} y={1062} name="KAYLA" sub="NIGHT OWL" col="#c9b4ff" s={0.78} />
        <Tag f={f} at={wFour + 14} x={1020} y={1062} name="MASON" sub="ALWAYS HUNGRY" col="#ffe08a" s={0.78} />
        <Tag f={f} at={wFour + 20} x={640} y={1048} name="DEV" sub="NEAT FREAK" col="#8fd9c8" s={0.78} />
      </>}
    </g>
  );
  return (
    <Frame f={f} keys={keys} world={world} hotRent={wSix}
      ui={<>
        <CPill f={f} at={wApt} until={wSix - 4} text="1 APARTMENT" col="#b5e3ff" w={520} y={500} />
        <CPill f={f} at={wSix} until={wDue - 4} text="$1,600 RENT" col="#ffd24a" w={560} y={500} />
        <CPill f={f} at={wDue} until={wFridge - 6} text="DUE FRIDAY" col="#ff7b7b" w={520} y={500} />
        <CPill f={f} at={wSeen} text="HAS SEEN THINGS" col="#ffffff" w={640} y={500} />
      </>} />
  );
};

/* ================================================================== 3. RULES */
export const RmRules: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const wLike = wf(cfg, 'like'), wPays = wf(cfg, 'pays'), wInto = wf(cfg, 'into'), wFollow = wf(cfg, 'follow'), wNew = wf(cfg, 'new'), wRoomm = wf(cfg, 'roommate'), wAfford = wf(cfg, 'afford'), wCom = wf(cfg, 'comment'), wBlamed = wf(cfg, 'blamed'), wHow = wf(cfg, 'how');
  const keys = keysOf(d, [[0, 745, 1050, 1.2], [wLike - 8, 745, 1050, 1.25], [wInto + 6, 750, 1058, 1.3], [wFollow - 6, 770, 1040, 1.12], [wRoomm, 800, 1035, 1.08], [wAfford, 780, 1040, 1.12], [wCom - 6, 745, 1050, 1.2], [wBlamed - 4, 745, 1052, 1.22], [wBlamed + 10, 745, 1058, 1.28], [d, 745, 1058, 1.3]],
    [{ at: wLike, amt: 0.05 }, { at: wFollow, amt: 0.05 }, { at: wCom, amt: 0.05 }, { at: wBlamed, amt: 0.08 }], 0.5);
  const RY = 1400;
  const coinT = sm(f, wPays, wPays + 12), jarN = f >= wPays + 12 ? 1 : 0;
  const rent = f >= wPays + 12 ? 1 : 0;
  // 5th roommate: arrives, gets shoved out
  const arrive = sm(f, wNew, wNew + 28), leave = sm(f, wAfford + 14, wAfford + 46);
  const nx = f < wAfford + 14 ? lerp(1560, 1190, arrive) : lerp(1190, 1620, leave);
  const nWalk = (f >= wNew && f < wNew + 28) || (f >= wAfford + 14 && f < wAfford + 46);
  const room = f >= wNew + 12 && f < wAfford + 40 ? 5 : 4;
  const panic = sm(f, wAfford - 2, wAfford + 6) * (f < wAfford + 40 ? 1 : 0);
  const blame = f >= wBlamed + 4;
  const P = (v: [number, number]): [number, number] | undefined => (blame ? v : undefined);
  const world = (
    <g>
      <Apartment f={f} jar={jarN} />
      {f >= wPays && f < wPays + 12 && <Coin x={952} y={lerp(640, 880, coinT)} s={1.2} />}
      {f >= wLike && f < wPays + 12 && <g transform={`translate(952 ${790 - Math.min(1, (f - wLike) / 8) * 20}) scale(${Math.min(pop(f, wLike), 1.1)})`} opacity={1 - clamp((f - wPays) / 12)}><path d="M 0 40 C -64 -10 -50 -72 0 -34 C 50 -72 64 -10 0 40 Z" fill={G('#ff5a7a')} /></g>}
      <Guy who="tori" x={450} y={RY} s={1.1} f={f} seed={1} face={{ mouth: blame ? 'frown' : 'smile', brow: blame ? -0.8 : 0.2, look: blame ? [8, 0] : [0, 0] }} hr={P([100, -150])} hands={['open', blame ? 'point' : 'open']} />
      <Guy who="dev" x={640} y={RY} s={1.15} f={f} seed={0}
        face={{ mouth: panic > 0.2 ? 'wobble' : blame ? 'frown' : f < wLike - 4 ? 'talk' : 'smile', brow: panic > 0.2 ? 1 : blame ? -0.8 : 0.1, sweat: panic, look: panic > 0.2 ? [8, 0] : blame ? [8, 0] : [0, 0] }}
        hl={panic > 0.3 ? [-34, -270] : undefined} hr={panic > 0.3 ? [34, -270] : P([100, -150])} hands={['open', blame && panic < 0.3 ? 'point' : 'open']} />
      <Guy who="kayla" x={830} y={RY} s={1.1} f={f} seed={2} face={{ eyes: blame ? 'open' : 'half', mouth: blame ? 'frown' : 'flat', brow: blame ? -0.8 : 0, look: blame ? [8, 0] : [0, 0] }} hr={P([100, -150])} hands={['open', blame ? 'point' : 'open']} />
      <Guy who="mason" x={1020} y={RY} s={1.1} f={f} seed={3} face={{ mouth: blame ? 'frown' : 'grin', brow: blame ? -0.8 : 0.3, look: blame ? [-8, 0] : [0, 0] }} hl={blame ? [-100, -150] : undefined} hands={[blame ? 'point' : 'open', 'open']} />
      {f >= wNew && f < wAfford + 50 && <Guy who="newb" x={nx} y={RY + 10} s={1.1} f={f} seed={5} walk={nWalk} face={{ mouth: panic > 0.3 ? 'frown' : 'smile', brow: 0.2 }} hold={<Suitcase />} />}
    </g>
  );
  return (
    <Frame f={f} keys={keys} world={world} room={room} rent={rent} hotRent={wPays + 12} hotRoom={wNew + 12}
      ui={<>
        <CPill f={f} at={wLike} until={wFollow - 4} text="1 LIKE = $1 FOR RENT" col="#ff9fbf" w={720} y={500} size={44} />
        <CPill f={f} at={wFollow} until={wCom - 4} text="1 FOLLOW = 1 ROOMMATE" col="#8fe6c8" w={780} y={500} size={44} />
        <CPill f={f} at={wCom} until={wBlamed + 40} text="COMMENT = WHO GETS BLAMED" col="#ffc27a" w={900} y={500} size={42} />
        <CPill f={f} at={wBlamed + 40} text="THE COMMENTS DECIDE" col="#ffffff" w={700} y={500} size={44} />
      </>} />
  );
};

/* ================================================================== 4. SEARCH: fridge, trash, crust */
export const RmSearch: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const wChecks = wf(cfg, 'checks'), wFridge = wf(cfg, 'fridge'), wEmpty = wf(cfg, 'Empty'), wTrash = wf(cfg, 'trash'), wCrust = wf(cfg, 'Crust'), wWarm = wf(cfg, 'Warm'), wSome = wf(cfg, 'Someone'), wTonight = wf(cfg, 'tonight');
  const open = sm(f, wFridge, wFridge + 14) - sm(f, wEmpty + 18, wEmpty + 32);
  // dev path: table -> fridge -> trash
  const toFr = sm(f, 0, wFridge - 2), toTr = sm(f, wEmpty + 20, wCrust - 4);
  const dx = lerp(lerp(700, 455, toFr), 985, toTr);
  const walking = (f < wFridge - 2 && f > 0) || (f > wEmpty + 20 && f < wCrust - 4);
  const trash = sm(f, wCrust, wCrust + 10), steam = sm(f, wWarm, wWarm + 14);
  const atTrash = f >= wCrust - 4;
  const keys = keysOf(d, [[0, 620, 1090, 1.3], [wFridge - 2, 400, 1050, 1.35], [wFridge + 16, 300, 1010, 1.65], [wEmpty + 14, 300, 1010, 1.7], [wEmpty + 28, 620, 1060, 1.3], [wCrust - 6, 1010, 1110, 1.5], [wWarm, 1030, 1110, 1.6], [wSome, 1030, 1120, 1.7], [wTonight - 4, 1010, 1190, 1.8], [wTonight + 18, 990, 1215, 2.5], [d, 990, 1215, 2.6]],
    [{ at: wFridge, amt: 0.05 }, { at: wCrust, amt: 0.06 }, { at: wTonight, amt: 0.06 }], 0.5);
  const squint = f >= wTonight - 4;
  const eyesF: Face['eyes'] = squint ? 'narrow' : f >= wFridge + 6 && f < wEmpty + 28 ? 'wide' : 'open';
  const mouth: Face['mouth'] = squint ? 'smirk' : f >= wEmpty && f < wEmpty + 30 ? 'frown' : atTrash ? 'o' : 'flat';
  const hr: [number, number] | undefined = atTrash && f < wWarm + 12 ? [92, -236 + Math.sin(f * 0.4) * 6] : undefined;
  const world = (
    <g>
      <Apartment f={f} fridge={{ open, f }} trash={trash} steam={steam} jar={1} />
      <Guy who="dev" x={dx} y={1380} s={1.15} f={f} seed={0} walk={walking} lean={atTrash && !squint ? 4 : 0} headTurn={0}
        face={{ eyes: eyesF, mouth, brow: squint ? -0.6 : f >= wEmpty && f < wEmpty + 30 ? 0.8 : 0, look: f < wEmpty + 28 && f >= wFridge ? [-8, 0] : atTrash && !squint ? [8, 4] : [0, 0], sweat: squint ? 0 : 0 }}
        hr={hr} hands={['open', 'open']} />
    </g>
  );
  return (
    <Frame f={f} keys={keys} world={world} rent={1} vig={0.45}
      ui={<>
        <CPill f={f} at={wEmpty} until={wTrash - 2} text="EMPTY" col="#cfe8ff" w={420} y={500} />
        <CPill f={f} at={wCrust} until={wWarm - 2} text="CRUST" col="#ffd1a0" w={420} y={500} />
        <CPill f={f} at={wWarm} until={wSome - 2} text="STILL WARM" col="#ff9b7a" w={560} y={500} />
        <CPill f={f} at={wTonight} text="ATE IT TONIGHT" col="#ff7b7b" w={680} y={500} />
      </>} />
  );
};

/* ================================================================== 5. SUSPECTS: Mason's hands, Kayla never asleep */
export const RmSuspects: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const wOut = wf(cfg, 'out'), wHands = wf(cfg, 'hands'), wOther = wf(cfg, 'otherwise'), wKayla = wf(cfg, 'Kayla'), wAsleep = wf(cfg, 'asleep'), wNever = wf(cfg, 'never');
  const keys = keysOf(d, [[0, 705, 1245, 1.72], [wOut, 705, 1240, 1.8], [wHands - 4, 705, 1245, 1.8], [wHands + 12, 705, 1290, 1.95], [wOther, 705, 1290, 2.0], [wOther + 16, 705, 1250, 1.7], [wKayla - 6, 780, 1240, 1.45], [wKayla + 16, 1000, 1240, 1.75], [wAsleep, 1000, 1240, 1.85], [wNever, 1005, 1260, 2.05], [d, 1005, 1255, 1.95]],
    [{ at: wHands, amt: 0.07 }, { at: wKayla, amt: 0.04 }, { at: wNever, amt: 0.07 }], 0.5);
  const reveal = sm(f, wHands, wHands + 12) * (f < wOther + 26 ? 1 : 0.0);
  const showing = f >= wHands && f < wOther + 26;
  const whistle = (f % 24) < 10 ? 'o' : 'flat';
  const bub = f >= wAsleep && f < wNever ? 1 : 0;
  const cans = [wNever, wNever + 6, wNever + 12, wNever + 18].filter((t) => f >= t).length;
  const world = (
    <g>
      <Apartment f={f} jar={1} />
      <Guy who="mason" x={705} y={1400} s={1.15} f={f} seed={3} sauce={showing}
        face={{ mouth: showing ? 'grin' : whistle, brow: showing ? 0.9 : 0.2, look: showing ? [0, 0] : [-8, -3], sweat: sm(f, wHands, wHands + 10) }}
        hl={showing ? [-84 + Math.sin(f * 0.8) * 3, -168] : [-40, -86]} hr={showing ? [84 + Math.sin(f * 0.8 + 1) * 3, -168] : [40, -86]} hands={showing ? ['open', 'open'] : ['fist', 'fist']} />
      <Guy who="kayla" x={1005} y={1400} s={1.15} f={f} seed={2} hold={<Can />}
        face={{ eyes: f >= wAsleep && f < wNever ? 'closed' : 'half', mouth: f >= wKayla + 20 && f < wKayla + 44 ? 'o' : 'flat', brow: f >= wNever ? -0.6 : 0, look: [0, 0] }}
        hl={[-60, -120 + Math.sin(f * 0.1) * 3]} hands={['fist', 'open']} />
      {Array.from({ length: cans }, (_, i) => <g key={i} transform={`translate(${1110 + (i % 2) * 52} ${1400 - Math.floor(i / 2) * 50})`}><Can s={1.25 * Math.min(pop(f, [wNever, wNever + 6, wNever + 12, wNever + 18][i]), 1.1)} /></g>)}
      {bub > 0 && <Bubble x={1150} y={1060} text="ZZZ" s={Math.min(pop(f, wAsleep), 1.08) * 0.85} col="#e6ddff" />}
    </g>
  );
  return (
    <Frame f={f} keys={keys} world={world} rent={1}
      ui={<>
        <CPill f={f} at={wOut} until={wHands - 2} text="OUT ALL NIGHT" col="#bfe0ff" w={640} y={500} />
        <CPill f={f} at={wOther} until={wKayla - 4} text="RED SAUCE ON HIS HANDS" col="#ff8a7a" w={900} y={500} size={42} />
        <CPill f={f} at={wAsleep} until={wNever} text="SHE WAS ASLEEP" col="#d9ccff" w={640} y={500} />
        <CPill f={f} at={wNever} text="NEVER ASLEEP" col="#ff7b7b" w={600} y={500} />
      </>} />
  );
};

/* ================================================================== 6. CAMERA: the security footage */
const Feed: React.FC<{ f: number; t: number; chinZoom: number; hoodie: number }> = ({ f, t, chinZoom, hoodie }) => {
  const fx = f >= t + 0 ? 420 - Math.min(1, Math.max(0, (f - t) / 70)) * 270 : 420;
  const fig = fx;
  return (
    <g>
      <rect x={16} y={16} width={368} height={204} fill="#1d3a2a" />
      <rect x={16} y={176} width={368} height={44} fill="#16301f" />
      <rect x={34} y={58} width={64} height={120} rx={6} fill="#2b4f3a" /><rect x={104} y={116} width={150} height={62} rx={4} fill="#25472f" />
      <rect x={290} y={74} width={76} height={50} rx={4} fill="#274a33" />
      <g transform={`translate(${fig} 178)`} opacity={f >= t ? 1 : 0}>
        <ellipse cx={0} cy={2} rx={30} ry={5} fill="#0a1a10" opacity={0.6} />
        <path d="M -22 0 L -18 -56 Q 0 -66 18 -56 L 22 0 Z" fill="#08140c" stroke="#7fcf9a" strokeWidth={1.4} />
        <circle cx={0} cy={-76} r={20} fill="#08140c" stroke={hoodie > 0 ? '#ffe14d' : '#7fcf9a'} strokeWidth={hoodie > 0 ? 3.5 : 1.4} />
        <ellipse cx={-1} cy={-74} rx={12} ry={13} fill="#24402e" />
        <g transform={`translate(0 ${-62}) scale(${1 + chinZoom * 0.5})`}><ellipse cx={0} cy={0} rx={12} ry={10} fill="#9fe0b4" /><ellipse cx={-3} cy={-3} rx={4} ry={2.4} fill="#e6ffe9" opacity={0.7} /></g>
      </g>
      {Array.from({ length: 51 }, (_, i) => <rect key={i} x={16} y={16 + i * 4} width={368} height={1.3} fill="#000" opacity={0.22} />)}
      <rect x={16} y={16 + ((f * 3) % 204)} width={368} height={6} fill="#bfffd0" opacity={0.07} />
      <circle cx={34} cy={32} r={5} fill="#ff4a4a" opacity={f % 24 < 14 ? 1 : 0.2} />
      <text x={44} y={37} fontFamily={FONT_HEAD} fontWeight={800} fontSize={14} fill="#c8ffd8">CAM 1</text>
      <text x={376} y={37} textAnchor="end" fontFamily={FONT_HEAD} fontWeight={800} fontSize={14} fill="#c8ffd8">03:07 AM</text>
      <rect x={16} y={16} width={368} height={204} fill="#9fe8c0" opacity={0.05 + 0.04 * Math.sin(f * 1.7)} />
    </g>
  );
};
export const RmCamera: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const wCam = wf(cfg, 'camera'), wFoot = wf(cfg, 'footage'), wShadow = wf(cfg, 'shadow'), wHood = wf(cfg, 'hoodie'), wChin = wf(cfg, 'chin');
  const keys = keysOf(d, [[0, 1160, 1080, 1.05], [wCam - 14, 1180, 1060, 1.2], [wCam + 10, 1300, 800, 1.7], [wFoot, 1322, 690, 2.25], [wShadow + 20, 1322, 690, 2.3], [wChin - 14, 1270, 700, 2.4], [wChin + 8, 1250, 730, 4.6], [d, 1250, 730, 4.8]],
    [{ at: wCam, amt: 0.04 }, { at: wShadow, amt: 0.05 }, { at: wHood, amt: 0.05 }, { at: wChin, amt: 0.06 }], 0.4);
  const on = sm(f, wCam, wCam + 6);
  const feedT = wShadow - 24;
  const hood = f >= wHood ? 1 : 0, chinZ = sm(f, wChin, wChin + 10);
  const tvFeed = f < wFoot ? <rect x={16} y={16} width={368} height={204} fill={`rgb(${150 + (f % 3) * 30},${170 + (f % 2) * 30},${160})`} opacity={0.5} /> : <Feed f={f} t={feedT} chinZoom={chinZ} hoodie={hood} />;
  const world = (
    <g>
      <Apartment f={f} tv={tvFeed} tvOn={on} jar={1} />
      <Guy who="dev" x={1000} y={1400} s={1.15} f={f} seed={0} lean={3}
        face={{ mouth: f >= wShadow ? 'o' : 'flat', eyes: f >= wChin ? 'wide' : 'open', brow: f >= wShadow ? 0.8 : 0, look: [8, -6] }}
        hr={[92, -226]} hands={['open', 'fist']} holdR={<Remote />} />
    </g>
  );
  return (
    <Frame f={f} keys={keys} world={world} rent={1} vig={0.5}
      ui={<>
        <CPill f={f} at={wCam} until={wShadow - 4} text="SECURITY CAMERA" col="#b9f0cf" w={700} y={500} />
        <CPill f={f} at={wShadow} until={wHood - 2} text="A SHADOW" col="#c9c9e8" w={520} y={500} />
        <CPill f={f} at={wHood} until={wChin - 2} text="A HOODIE" col="#d9ccff" w={520} y={500} />
        <CPill f={f} at={wChin} text="THAT CHIN" col="#ff7b7b" w={560} y={500} />
      </>} />
  );
};

/* ================================================================== 7. CTA: Mason or Kayla */
export const OptBar: React.FC<{ f: number; at: number; y: number; n: number; label: string; col: string; hot?: number }> = ({ f, at, y, n, label, col, hot = -999 }) => {
  if (f < at) return null;
  const p = Math.min(pop(f, at), 1.05) * (1 + 0.05 * Math.sin((f - at) * 0.2) * (f > hot ? 1 : 0));
  return (
    <g transform={`translate(540 ${y}) scale(${p})`}>
      <ellipse cx={0} cy={56} rx={380} ry={12} fill="url(#shadowG)" />
      <rect x={-420} y={-48} width={840} height={96} rx={48} fill={G(col)} />
      <rect x={-380} y={-40} width={760} height={11} rx={5} fill="#fff" opacity={0.3} />
      <circle cx={-362} cy={0} r={32} fill="#fff" opacity={0.9} /><text x={-362} y={14} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={42} fill={INKD}>{n}</text>
      <text x={-300} y={17} fontFamily={FONT_HEAD} fontWeight={800} fontSize={56} fill={INKD} letterSpacing={4}>{label}</text>
    </g>
  );
};
export const RmCta: React.FC<{ d: number; cfg: ShotProps['cfg'] }> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const wQ = wf(cfg, 'question'), wMason = wf(cfg, 'Mason'), wKayla = wf(cfg, 'Kayla'), wCom = wf(cfg, 'Comment'), wFollow = wf(cfg, 'Follow'), wLike = wf(cfg, 'Like'), wDishes = wf(cfg, 'dishes'), wEven = wf(cfg, 'Even'), wInno = wf(cfg, 'innocent'), wPick = wf(cfg, 'pick');
  const MX = 690, DX = 500, KX = 880, TX = 1110;
  const keys = keysOf(d, [[0, 800, 1062, 1.15], [wMason - 8, 790, 1070, 1.2], [wMason + 12, MX, 1235, 1.9], [wKayla - 8, MX + 20, 1235, 1.9], [wKayla + 10, KX, 1235, 1.9], [wCom, 800, 1065, 1.15], [wFollow, 800, 1062, 1.15], [wLike, 800, 1062, 1.15], [wPick + 10, 810, 1060, 1.15], [wDishes - 4, 820, 1060, 1.17], [wDishes + 16, 860, 1060, 1.2], [wEven, 830, 1062, 1.16], [d, 820, 1062, 1.15]],
    [{ at: wMason, amt: 0.04 }, { at: wKayla, amt: 0.04 }, { at: wCom, amt: 0.05 }, { at: wDishes, amt: 0.08 }, { at: wInno, amt: 0.06 }], 0.5);
  const pileN = 3 + Math.round(6 * sm(f, wPick, wDishes + 12));
  const wob = f >= wDishes ? 2.6 : 0;
  const inno = f >= wInno - 10;
  const sw = sm(f, wMason, wMason + 14);
  const halo = (x: number, y: number) => inno ? <ellipse cx={x} cy={y + Math.sin(f * 0.15) * 3} rx={46} ry={11} fill="none" stroke="#ffd84d" strokeWidth={9} /> : null;
  const world = (
    <g>
      <Apartment f={f} dishes={3} jar={1} />
      <g filter="url(#clayT)"><DishPile x={TX} y={1405} n={pileN} wob={wob} f={f} s={1.5} /></g>
      <Guy who="dev" x={DX} y={1410} s={1.15} f={f} seed={0}
        face={{ mouth: f < wMason - 4 ? 'talk' : f >= wDishes ? 'smirk' : 'flat', brow: -0.3, look: f >= wDishes ? [8, 0] : [0, 0] }} hr={f < wMason - 4 ? [100, -176] : f >= wDishes ? [96, -150] : undefined} hands={['open', 'point']} />
      <Guy who="mason" x={MX} y={1400} s={1.15} f={f} seed={3}
        face={{ mouth: f >= wInno - 10 ? 'wobble' : f >= wMason ? 'frown' : 'flat', brow: 0.9, sweat: sw, look: f >= wKayla ? [8, 0] : [0, 0], eyes: 'wide' }}
        hl={inno ? [-74, -252] : undefined} hr={inno ? [74, -252] : undefined} hands={['open', 'open']} />
      <Guy who="kayla" x={KX} y={1400} s={1.15} f={f} seed={2}
        face={{ mouth: f >= wInno - 10 ? 'wobble' : f >= wKayla ? 'frown' : 'flat', brow: 0.9, sweat: sm(f, wKayla, wKayla + 14), look: f >= wKayla ? [-8, 0] : [0, 0], eyes: f >= wKayla ? 'wide' : 'half' }}
        hl={inno ? [-74, -252] : undefined} hr={inno ? [74, -252] : undefined} hands={['open', 'open']} />
      {halo(MX, 1012)}{halo(KX, 992)}
    </g>
  );
  return (
    <Frame f={f} keys={keys} world={world} rent={1}
      ui={<>
        <CPill f={f} at={wCom} text="COMMENT: MASON or KAYLA" col="#ffd24a" w={900} y={462} size={44} />
        <OptBar f={f} at={wCom + 6} y={580} n={1} label="MASON" col="#ffe08a" hot={wCom + 6} />
        <OptBar f={f} at={wCom + 14} y={694} n={2} label="KAYLA" col="#c9b4ff" hot={wCom + 14} />
        <CPill f={f} at={wDishes} until={wEven - 2} text="LOSER DOES THE DISHES" col="#9fd6ff" w={860} y={822} size={40} />
        <CPill f={f} at={wEven} text="EVEN IF INNOCENT" col="#ffb3a0" w={720} y={822} size={46} />
        <CBtn f={f} at={wFollow} label="FOLLOW" sub="= 1 ROOMMATE" x={290} col="#5aa8ff" hot={wFollow} />
        <CBtn f={f} at={wLike} label="LIKE" sub="= $1 RENT" x={790} col="#ff6f95" heart hot={wLike} />
      </>} />
  );
};
