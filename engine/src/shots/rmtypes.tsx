// ROOMMATES one-shot: "every roommate when rent is due". Standalone (no vote), built to be sent to a friend.
import React from 'react';
import { useCurrentFrame, clamp, pop } from '../engine';
import { FONT_HEAD } from '../theme';
import type { ShotProps } from '../types';
import { wf } from './common';
import { Guy, G, RBox } from './clay';
import { Apartment, CPill, Tag, Coin, lerp } from './clay2';
import { Frame, keysOf, Bubble, sm } from './clay3';

const RY = 1400, INK = '#2c1838';
const Laptop: React.FC<{ f: number }> = ({ f }) => (
  <g transform="translate(0 -6)">
    <rect x={-58} y={-70} width={116} height={74} rx={8} fill={G('#3a3f5c')} />
    <rect x={-50} y={-62} width={100} height={58} rx={4} fill="#e8f6ff" />
    {[0, 1, 2, 3].map((r) => [0, 1, 2].map((c) => <rect key={`${r}${c}`} x={-46 + c * 32} y={-58 + r * 13} width={28} height={10} fill={(r + c + Math.floor(f / 8)) % 5 === 0 ? '#7be3a0' : '#cfe0ef'} />))}
    <rect x={-66} y={2} width={132} height={10} rx={5} fill={G('#5a6080')} />
  </g>
);
const Fry: React.FC = () => <g transform="rotate(-30)"><rect x={-5} y={-26} width={10} height={52} rx={4} fill={G('#ffcf4a')} /></g>;
const Pot: React.FC<{ f: number }> = ({ f }) => (
  <g>
    <rect x={-46} y={-40} width={92} height={56} rx={16} fill={G('#8a93a8')} /><rect x={-54} y={-48} width={108} height={16} rx={8} fill={G('#a7b0c4')} />
    {[0, 1, 2].map((i) => { const t = ((f * 0.025 + i * 0.33) % 1); return <path key={i} d={`M ${-20 + i * 20} ${-56 - t * 90} q 10 -12 0 -24 q -10 -12 0 -24`} stroke="#fff" strokeWidth={6} fill="none" opacity={0.7 * (1 - t)} strokeLinecap="round" />; })}
  </g>
);
const Clock: React.FC<{ x: number; y: number; t: string; s?: number }> = ({ x, y, t, s = 1 }) => (
  <g transform={`translate(${x} ${y}) scale(${s})`}>
    <RBox x={-130} y={-56} w={260} h={112} r={30} c="#2a2a3c" spec={false} />
    <text y={30} textAnchor="middle" fontFamily="'Anton', sans-serif" fontSize={86} fill="#ff5a5a" letterSpacing={4}>{t}</text>
  </g>
);

export const RtOpen: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const wRent = wf(cfg, 'Rent'), wHour = wf(cfg, 'hour.'), wHere = wf(cfg, "Here's");
  const keys = keysOf(d, [[0, 800, 980, 1.6], [wHour, 800, 1000, 1.3], [wHere, 780, 1060, 1.1], [d, 780, 1062, 1.12]], [{ at: wRent, amt: 0.06 }, { at: wHour, amt: 0.1 }], 0.5);
  const world = (
    <g>
      <Apartment f={f} jar={0} stamp={sm(f, wHour, wHour + 8)} />
      <Guy who="tori" x={420} y={RY} s={1.08} f={f} seed={1} face={{ mouth: 'o', brow: 0.6, eyes: 'wide' }} />
      <Guy who="dev" x={600} y={RY} s={1.12} f={f} seed={0} face={{ mouth: 'gasp', brow: 1, eyes: 'wide', sweat: sm(f, wHour, wHour + 10) }} />
      <Guy who="kayla" x={800} y={RY} s={1.08} f={f} seed={2} face={{ mouth: 'flat', eyes: 'closed' }} />
      <Guy who="mason" x={990} y={RY} s={1.06} f={f} seed={3} face={{ mouth: 'wobble', brow: 0.9, eyes: 'wide' }} />
    </g>
  );
  return (
    <Frame f={f} keys={keys} world={world} rent={0}
      ui={<>
        <CPill f={f} at={wRent} text="RENT DUE IN: 1 HOUR" col="#ff7b7b" w={760} y={470} />
        {f >= wHour && <g transform={`translate(540 640) scale(${Math.min(pop(f, wHour), 1.05)})`}><Clock x={0} y={0} t={`0:${String(59 - Math.floor((f - wHour) / 15) % 60).padStart(2, '0')}`} /></g>}
      </>} />
  );
};

/* one vignette per roommate: who, where the camera goes, a prop and a bubble */
const Vignette: React.FC<ShotProps & { who: 'dev' | 'mason' | 'kayla' | 'tori' }> = ({ d, cfg, who }) => {
  const f = useCurrentFrame();
  const NAME = { dev: 'DEV', mason: 'MASON', kayla: 'KAYLA', tori: 'TORI' }[who];
  const SUB = { dev: 'THE PLANNER', mason: 'THE BROKE ONE', kayla: 'THE LAST-SECOND ONE', tori: 'THE DISTRACTED ONE' }[who];
  const COL = { dev: '#8fd9c8', mason: '#ffe08a', kayla: '#c9b4ff', tori: '#ffa98a' }[who];
  const X = { dev: 600, mason: 1250, kayla: 800, tori: 360 }[who];
  const w1 = wf(cfg, cfg.props?.k1 ?? 'the'), w2 = wf(cfg, cfg.props?.k2 ?? 'the');
  const keys = keysOf(d, [[0, X, 1150, 1.7], [w1, X + 10, 1160, 1.85], [w2, X + 20, 1170, 2.05], [d, X + 20, 1170, 2.15]], [{ at: 0, amt: 0.06 }, { at: w2, amt: 0.08 }], 0.6);
  let guy: React.ReactNode = null, extra: React.ReactNode = null, bubble = '';
  if (who === 'dev') {
    guy = <Guy who="dev" x={X} y={RY} s={1.2} f={f} seed={0} face={{ mouth: f >= w2 ? 'smirk' : 'talk', brow: 0.4, look: [6, 6] }} hl={[-40, -130]} hr={[40, -130]} hands={['fist', 'fist']} hold={<Laptop f={f} />} />;
    bubble = f >= w2 ? 'TAB 4: FEELINGS' : 'RENT.XLSX';
  } else if (who === 'mason') {
    const dig = f < w2;
    guy = <Guy who="mason" x={X} y={RY - 60} s={1.15} f={f} seed={3} lean={dig ? 7 : 0} face={{ mouth: f >= w2 ? 'grin' : 'flat', brow: 0.5, look: [0, 8] }} hr={dig ? [90 + Math.sin(f * 0.8) * 20, -60] : [100, -230]} hands={['open', 'fist']} holdR={f >= w2 ? <Fry /> : undefined} />;
    extra = f >= w1 && f < w2 + 20 ? <g transform={`translate(${X + 80} ${lerp(1180, 980, sm(f, w1, w1 + 14))})`} opacity={1 - clamp((f - w1 - 30) / 10)}><Coin x={0} y={0} s={0.9} /></g> : null;
    bubble = f >= w2 ? '$0.40 + 1 FRY' : '...';
  } else if (who === 'kayla') {
    const awake = f >= w2;
    guy = <Guy who="kayla" x={X} y={RY} s={1.15} f={f} seed={2} face={{ eyes: awake ? 'wide' : 'closed', mouth: awake ? 'gasp' : 'flat', brow: awake ? 1 : 0, tilt: awake ? 0 : 10 }} hr={awake ? [70, -200] : undefined} hands={['open', 'fist']} />;
    extra = !awake ? <g>{[0, 1, 2].map((i) => { const t = ((f * 0.03 + i * 0.33) % 1); return <text key={i} x={X + 60 + t * 60} y={1000 - t * 120} fontFamily={FONT_HEAD} fontWeight={800} fontSize={40 + i * 8} fill="#fff" opacity={1 - t}>z</text>; })}</g> : null;
    bubble = awake ? 'SENT 11:59' : 'ZZZ';
  } else {
    guy = <Guy who="tori" x={X} y={RY} s={1.18} f={f} seed={1} face={{ mouth: 'grin', brow: 0.4, look: [8, 4] }} hr={[96, -150 + Math.sin(f * 0.5) * 12]} hands={['open', 'fist']} />;
    extra = <g transform={`translate(${X + 140} 1300)`}><Pot f={f} /></g>;
    bubble = f >= w2 ? 'NOBODY ASKED' : 'SOUP TIME';
  }
  const world = <g><Apartment f={f} jar={0} />{guy}{extra}</g>;
  return (
    <Frame f={f} keys={keys} world={world} rent={0}
      ui={<>
        <Tag f={f} at={0} x={540} y={470} name={NAME} sub={SUB} col={COL} s={1.2} />
        {bubble && f >= w1 && <CPill key={bubble} f={f} at={w1} text={bubble} col="#ffffff" w={bubble.length * 34 + 140} y={640} size={52} />}
      </>} />
  );
};
export const RtDev: React.FC<ShotProps> = (p) => <Vignette {...p} who="dev" />;
export const RtMason: React.FC<ShotProps> = (p) => <Vignette {...p} who="mason" />;
export const RtKayla: React.FC<ShotProps> = (p) => <Vignette {...p} who="kayla" />;
export const RtTori: React.FC<ShotProps> = (p) => <Vignette {...p} who="tori" />;

export const RtCta: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const wWhich = wf(cfg, 'Which'), wCom = wf(cfg, 'Comment'), wSend = wf(cfg, 'send'), wOwes = wf(cfg, 'owes');
  const keys = keysOf(d, [[0, 780, 1062, 1.12], [d, 780, 1062, 1.16]], [{ at: wCom, amt: 0.05 }, { at: wSend, amt: 0.08 }], 0.5);
  const world = (
    <g>
      <Apartment f={f} jar={0} />
      {(['tori', 'dev', 'kayla', 'mason'] as const).map((w, i) => <Guy key={w} who={w} x={420 + i * 190} y={RY} s={1.08} f={f} seed={i} face={{ mouth: f >= wSend ? 'grin' : 'smile', brow: 0.3 }} hr={f >= wCom && f < wSend ? [90, -230 + Math.sin(f * 0.4 + i) * 12] : undefined} hands={['open', 'open']} />)}
    </g>
  );
  return (
    <Frame f={f} keys={keys} world={world} rent={0}
      ui={<>
        <CPill f={f} at={wWhich} until={wSend} text="WHICH ONE ARE YOU?" col="#ffd24a" w={760} y={470} />
        {f >= wCom && f < wSend && <text x={540} y={640} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={54} fill={INK} stroke="#fff" strokeWidth={10} paintOrder="stroke">DEV · MASON · KAYLA · TORI</text>}
        <CPill f={f} at={wSend} text="SEND TO THE ONE WHO OWES YOU" col="#9fd6ff" w={980} y={470} size={40} />
      </>} />
  );
};
