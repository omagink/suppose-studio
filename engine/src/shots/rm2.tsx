// ROOMMATES Day 2 – "the second name". Two vote reveals (Kayla / Mason) + one shared body.
// Reveal topics: rm2k / rm2m (one beat each). Body topic: rm2.
import React from 'react';
import { useCurrentFrame, clamp, pop } from '../engine';
import type { ShotProps } from '../types';
import { wf } from './common';
import { Guy, G } from './clay';
import { Apartment, Sticky, PizzaBox, CPill, CBtn, Tag, DishPile, lerp } from './clay2';
import { Frame, keysOf, Suitcase, Bubble, OptBar, sm } from './clay3';

const RY = 1400;
const Halo: React.FC<{ f: number; x: number; y: number }> = ({ f, x, y }) => <ellipse cx={x} cy={y + Math.sin(f * 0.15) * 3} rx={46} ry={11} fill="none" stroke="#ffd84d" strokeWidth={9} />;
const Bubbles: React.FC<{ f: number; x: number; y: number }> = ({ f, x, y }) => (
  <g>{Array.from({ length: 8 }, (_, i) => { const t = ((f * 0.02 + i * 0.13) % 1); return <circle key={i} cx={x + Math.sin(i * 2.1 + f * 0.05) * 60} cy={y - t * 260} r={8 + (i % 3) * 5} fill="#fff" opacity={0.75 * (1 - t)} stroke="#bfe6ff" strokeWidth={2} />; })}</g>
);

/* ================================================================== REVEAL: the loser does the dishes */
export const Rm2Reveal: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const who: 'kayla' | 'mason' = cfg.props?.who ?? 'kayla';
  const name = who === 'kayla' ? 'KAYLA' : 'MASON';
  const wVoted = wf(cfg, 'voted.'), wDoes = wf(cfg, 'does'), wEvery = wf(cfg, 'Every'), wSays = wf(cfg, 'says'), wNobody = wf(cfg, 'Nobody');
  const SX = 1060;
  const keys = keysOf(d, [[0, 760, 1060, 1.12], [wDoes - 4, 780, 1060, 1.15], [wDoes + 14, 980, 1150, 1.55], [wEvery + 20, 1000, 1170, 1.7], [wSays, 980, 1120, 1.75], [wNobody - 4, 800, 1080, 1.2], [d, 790, 1070, 1.18]],
    [{ at: wVoted, amt: 0.06 }, { at: wDoes, amt: 0.08 }, { at: wNobody, amt: 0.06 }], 0.5);
  const pile = 4 + Math.round(6 * sm(f, wDoes, wEvery + 10));
  const scrub = f >= wDoes + 8;
  const judging = f >= wNobody - 4;
  const loserFace = { eyes: (scrub ? 'half' : 'wide') as any, mouth: (f >= wSays && f < wNobody ? 'talk' : scrub ? 'frown' : 'gasp') as any, brow: 0.8, sweat: scrub ? 1 : sm(f, wDoes, wDoes + 8) };
  const other = who === 'kayla' ? 'mason' : 'kayla';
  const world = (
    <g>
      <Apartment f={f} dishes={3} jar={1} />
      <g filter="url(#clayT)"><DishPile x={SX + 50} y={1405} n={pile} wob={scrub ? 1.5 : 0} f={f} s={1.5} /></g>
      {scrub && <Bubbles f={f} x={SX - 20} y={1180} />}
      <Guy who="dev" x={460} y={RY} s={1.12} f={f} seed={0} face={{ mouth: judging ? 'smirk' : 'flat', brow: -0.4, look: [8, 0] }} hr={judging ? [100, -150] : undefined} hands={['open', 'point']} />
      <Guy who="tori" x={650} y={RY} s={1.08} f={f} seed={1} face={{ mouth: judging ? 'smirk' : 'smile', brow: 0.2, look: [8, 0] }} />
      <Guy who={other} x={830} y={RY} s={1.1} f={f} seed={3} face={{ mouth: f >= wDoes ? 'grin' : 'flat', brow: 0.5, look: [8, 0] }} />
      <Guy who={who} x={SX - 70} y={RY} s={1.14} f={f} seed={2} face={loserFace}
        hl={scrub ? [-60 + Math.sin(f * 0.9) * 16, -170] : undefined} hr={scrub ? [70 + Math.sin(f * 0.9 + 1) * 16, -170] : undefined} hands={['open', 'open']} />
      {f >= wSays && f < wNobody && <Halo f={f} x={SX - 70} y={1000} />}
    </g>
  );
  return (
    <Frame f={f} keys={keys} world={world} rent={1}
      ui={<>
        <CPill f={f} at={0} until={wDoes} text="THE VOTES ARE IN" col="#ffd24a" w={640} y={470} />
        <CPill f={f} at={wDoes} until={wSays} text={`${name} DOES THE DISHES`} col={who === 'kayla' ? '#c9b4ff' : '#ffe08a'} w={860} y={470} size={46} />
        <CPill f={f} at={wSays} until={wNobody} text={`"I'M INNOCENT"`} col="#ffffff" w={560} y={470} />
        <CPill f={f} at={wNobody} text="NOBODY BELIEVES IT" col="#ff9f9f" w={720} y={470} />
      </>} />
  );
};

/* ================================================================== 1. TWIST: a second name */
export const Rm2Twist: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const wBut = wf(cfg, 'But'), wFinds = wf(cfg, 'something.'), wBox = wf(cfg, 'box...'), wSecond = wf(cfg, 'second'), wName = wf(cfg, 'name');
  const BX = 790, BY = 1236;
  const keys = keysOf(d, [[0, 640, 1080, 1.15], [wFinds - 6, 700, 1150, 1.4], [wBox - 4, BX + 40, 1170, 2.2], [wSecond, BX + 60, 1150, 2.8], [d, BX + 60, 1140, 3.0]],
    [{ at: wFinds, amt: 0.05 }, { at: wSecond, amt: 0.1 }], 0.6);
  const flip = sm(f, wBox, wBox + 14);
  const world = (
    <g>
      <Apartment f={f} dishes={6} jar={1} box={false} />
      <g filter="url(#clayT)"><PizzaBox x={BX} y={BY} s={0.7} slice={false} note={false} lid={lerp(0.7, 1, flip)} /></g>
      {f >= wBox + 6 && <g transform={`translate(0 ${(1 - sm(f, wBox + 6, wBox + 16)) * 40})`} opacity={sm(f, wBox + 6, wBox + 14)}>
        <Sticky x={BX + 30} y={BY - 140} rot={-6} s={0.75} lines={["DEV'S", 'DO NOT', 'TOUCH']} />
        <Sticky x={BX + 115} y={BY - 128} rot={8} s={0.75} lines={["TORI'S", 'HANDS', 'OFF']} peel={sm(f, wSecond, wSecond + 10)} />
      </g>}
      <Guy who="dev" x={lerp(520, 640, sm(f, 0, wFinds))} y={RY} s={1.15} f={f} seed={0} walk={f < wFinds}
        face={{ eyes: f >= wSecond ? 'wide' : 'narrow', mouth: f >= wSecond ? 'gasp' : 'flat', brow: f >= wSecond ? 1 : -0.4, look: [8, 4] }} lean={f >= wFinds ? 5 : 0} />
    </g>
  );
  return (
    <Frame f={f} keys={keys} world={world} rent={1}
      ui={<>
        <CPill f={f} at={wBut} until={wSecond} text="WAIT..." col="#ffffff" w={360} y={470} />
        <CPill f={f} at={wSecond} text="A SECOND NAME" col="#ff7b7b" w={620} y={470} />
      </>} />
  );
};

/* ================================================================== 2. TORI */
export const Rm2Tori: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const wTori = wf(cfg, 'Tori.'), wLoud = wf(cfg, 'loud'), wSays = wf(cfg, 'says'), wSoup = wf(cfg, 'soup'), wThere = wf(cfg, 'There'), wNo = wf(cfg, 'no');
  const TX = 400;
  const keys = keysOf(d, [[0, TX, 1150, 1.7], [wSays, TX + 20, 1140, 1.9], [wThere - 4, TX + 120, 1150, 1.45], [wNo + 6, 300, 1150, 1.6], [d, 300, 1150, 1.65]],
    [{ at: wTori, amt: 0.06 }, { at: wNo, amt: 0.1 }], 0.5);
  const busted = f >= wNo;
  const world = (
    <g>
      <Apartment f={f} dishes={6} jar={1} />
      {/* the empty soup pot */}
      <g filter="url(#clayT)" transform="translate(250 1040)">
        <rect x={-70} y={-10} width={140} height={90} rx={22} fill={G('#8a93a8')} /><rect x={-82} y={-20} width={164} height={22} rx={11} fill={G('#a7b0c4')} />
        <rect x={-104} y={10} width={26} height={14} rx={7} fill={G('#6a7288')} /><rect x={78} y={10} width={26} height={14} rx={7} fill={G('#6a7288')} />
        {busted && <ellipse cx={0} cy={-10} rx={64} ry={12} fill="#2a2a34" />}
      </g>
      <Guy who="tori" x={TX} y={RY} s={1.18} f={f} seed={1}
        face={{ mouth: busted ? 'wobble' : f >= wSays ? 'talk' : 'grin', brow: busted ? 1 : 0.3, sweat: busted ? 1 : 0, look: busted ? [-8, 0] : [0, 0], eyes: busted ? 'wide' : 'open' }}
        hr={f >= wSays && !busted ? [96, -210 + Math.sin(f * 0.4) * 10] : undefined} hands={['open', 'open']} />
    </g>
  );
  return (
    <Frame f={f} keys={keys} world={world} rent={1}
      ui={<>
        {f < wSays + 10 && <Tag f={f} at={wTori} x={540} y={620} name="TORI" sub="LOUD COOK" col="#ffa98a" s={1.15} />}
        <CPill f={f} at={wSays + 6} until={wThere} text={'"I WAS MAKING SOUP"'} col="#ffffff" w={680} y={470} size={44} />
        <CPill f={f} at={wNo} text="THERE IS NO SOUP" col="#ff7b7b" w={660} y={470} />
      </>} />
  );
};

/* ================================================================== 3. NEW ROOMMATE: Kaden */
export const Rm2New: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const wNew = wf(cfg, 'new', 1), wMoved = wf(cfg, 'moved'), wKaden = wf(cfg, 'Kaden.'), wBrought = wf(cfg, 'brought'), wEmpty = wf(cfg, 'empty'), wStomach = wf(cfg, 'stomach.');
  const arrive = sm(f, wNew - 6, wMoved + 18);
  const kx = lerp(1560, 1000, arrive);
  const walking = f >= wNew - 6 && f < wMoved + 18;
  const growl = f >= wStomach - 4;
  const keys = keysOf(d, [[0, 760, 1060, 1.12], [wMoved, 820, 1060, 1.12], [wKaden - 4, 980, 1140, 1.6], [wBrought, 1000, 1150, 1.7], [wStomach, 1000, 1190, 2.1], [d, 1000, 1190, 2.2]],
    [{ at: wKaden, amt: 0.06 }, { at: wStomach, amt: 0.08 }], 0.5);
  const world = (
    <g>
      <Apartment f={f} dishes={6} jar={1} />
      <Guy who="dev" x={460} y={RY} s={1.12} f={f} seed={0} face={{ mouth: f >= wKaden ? 'o' : 'flat', brow: 0.6, look: [8, 0], eyes: f >= wKaden ? 'wide' : 'open' }} />
      <Guy who="kayla" x={640} y={RY} s={1.08} f={f} seed={2} face={{ eyes: 'half', mouth: 'flat', look: [8, 0] }} />
      <Guy who="mason" x={800} y={RY} s={1.06} f={f} seed={3} face={{ mouth: f >= wEmpty ? 'grin' : 'o', brow: 0.4, look: [8, 0] }} />
      <Guy who="newb" x={kx} y={RY + 10} s={1.12} f={f} seed={5} walk={walking}
        face={{ mouth: growl ? 'wobble' : 'grin', brow: growl ? 0.9 : 0.3, sweat: growl ? 0.6 : 0, look: [-8, 0] }}
        hold={<Suitcase />} hl={growl ? [-30, -120] : undefined} hands={['open', 'open']} />
      {growl && <g transform={`translate(${kx + 70} 1210)`}>{[0, 1, 2].map((i) => { const t = ((f - wStomach) * 0.04 + i * 0.3) % 1; return <path key={i} d={`M ${20 + t * 60} ${-10 - i * 14} q 10 -8 20 0 t 20 0`} stroke="#5a3a28" strokeWidth={5} fill="none" opacity={1 - t} />; })}</g>}
    </g>
  );
  return (
    <Frame f={f} keys={keys} world={world} rent={1} room={f >= wMoved + 10 ? 5 : 4} hotRoom={wMoved + 10}
      ui={<>
        <CPill f={f} at={0} until={wMoved} text="NEW PROBLEM" col="#ffffff" w={520} y={470} />
        {f >= wKaden - 2 && <Tag f={f} at={wKaden - 2} x={1000 - (1000 - 540) * 0.6} y={640} name="KADEN" sub="NEW ROOMMATE" col="#9fc4ff" s={1.15} />}
        <CPill f={f} at={wBrought} until={wEmpty} text="BROUGHT: NOTHING" col="#ffd24a" w={660} y={470} />
        <CPill f={f} at={wEmpty} text="EXCEPT AN EMPTY STOMACH" col="#ff9f9f" w={880} y={470} size={44} />
      </>} />
  );
};

/* ================================================================== 4. RENT */
export const Rm2Rent: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const wRent = wf(cfg, 'Rent'), wFri = wf(cfg, 'Friday.'), wJar = wf(cfg, 'jar'), wThree = wf(cfg, 'three'), wDollars = wf(cfg, 'dollars.');
  const keys = keysOf(d, [[0, 900, 1000, 1.3], [wFri, 920, 980, 1.5], [wJar - 2, 952, 900, 2.6], [d, 952, 890, 3.0]],
    [{ at: wFri, amt: 0.08 }, { at: wThree, amt: 0.1 }], 0.5);
  const world = <g><Apartment f={f} dishes={6} jar={3} stamp={sm(f, wFri, wFri + 8)} /></g>;
  return (
    <Frame f={f} keys={keys} world={world} rent={3} room={5} hotRent={wThree}
      ui={<>
        <CPill f={f} at={wRent} until={wJar} text="$1,600 DUE FRIDAY" col="#ff7b7b" w={700} y={470} />
        <CPill f={f} at={wThree} text="IN THE JAR: $3" col="#ffd24a" w={600} y={470} />
      </>} />
  );
};

/* ================================================================== 5. CTA: Tori or Kaden */
export const Rm2Cta: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const wTori = wf(cfg, 'Tori,'), wKaden = wf(cfg, 'Kaden?'), wCom = wf(cfg, 'Comment'), wFol = wf(cfg, 'Follow'), wLike = wf(cfg, 'Like'), wDay = wf(cfg, 'Day'), wTruth = wf(cfg, 'truth');
  const TX = 560, KX = 880;
  const keys = keysOf(d, [[0, 760, 1062, 1.15], [wTori - 6, 740, 1070, 1.2], [wTori + 10, TX, 1235, 1.9], [wKaden - 6, TX + 40, 1235, 1.9], [wKaden + 10, KX, 1235, 1.9], [wCom, 760, 1065, 1.15], [d, 760, 1062, 1.15]],
    [{ at: wTori, amt: 0.05 }, { at: wKaden, amt: 0.05 }, { at: wCom, amt: 0.05 }, { at: wTruth, amt: 0.08 }], 0.5);
  const world = (
    <g>
      <Apartment f={f} dishes={6} jar={3} />
      <Guy who="dev" x={340} y={RY} s={1.12} f={f} seed={0} face={{ mouth: f < wTori - 4 ? 'talk' : 'flat', brow: -0.4, look: [8, 0] }} hr={[100, -150]} hands={['open', 'point']} />
      <Guy who="tori" x={TX} y={RY} s={1.14} f={f} seed={1} face={{ mouth: f >= wTori ? 'wobble' : 'smile', brow: 0.9, sweat: sm(f, wTori, wTori + 12), eyes: f >= wTori ? 'wide' : 'open', look: [8, 0] }} />
      <Guy who="newb" x={KX} y={RY + 10} s={1.12} f={f} seed={5} face={{ mouth: f >= wKaden ? 'wobble' : 'grin', brow: 0.9, sweat: sm(f, wKaden, wKaden + 12), eyes: f >= wKaden ? 'wide' : 'open', look: [-8, 0] }} hold={<Suitcase />} />
    </g>
  );
  return (
    <Frame f={f} keys={keys} world={world} rent={3} room={5}
      ui={<>
        <CPill f={f} at={wCom} text="COMMENT: TORI or KADEN" col="#ffd24a" w={880} y={462} size={44} />
        <OptBar f={f} at={wCom + 6} y={580} n={1} label="TORI" col="#ffa98a" hot={wCom + 6} />
        <OptBar f={f} at={wCom + 14} y={694} n={2} label="KADEN" col="#9fc4ff" hot={wCom + 14} />
        <CBtn f={f} at={wFol} label="FOLLOW" sub="= 1 ROOMMATE" x={290} col="#5aa8ff" hot={wFol} />
        <CBtn f={f} at={wLike} label="LIKE" sub="= $1 RENT" x={790} col="#ff6f95" heart hot={wLike} />
        <CPill f={f} at={wDay} text="DAY 3: THE TRUTH" col="#ffffff" w={680} y={822} />
      </>} />
  );
};

export { Bubble, clamp, pop };
