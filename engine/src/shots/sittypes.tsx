// SITUATIONSHIP one-shot: "the 4 types of texters". Standalone, built to be sent to a friend.
import React from 'react';
import { useCurrentFrame } from '../engine';
import type { ShotProps } from '../types';
import { wf } from './common';
import { Phone, Bedroom, Lounge, Shot, Chip, Stamp, itemAt, even, sm } from './sit';
import type { Seg, Msg } from './sit';

const TRIPLE: Msg[] = [{ stamp: 'Today 9:02 PM' }, { me: true, t: 'hey' }, { me: true, t: 'you up?' }, { me: true, t: 'ok goodnight' }, { receipt: 'Delivered' }];
const TRIPLE2: Msg[] = [...TRIPLE.slice(0, 4), { me: true, t: 'actually one more thing' }, { receipt: 'Delivered' }];
const HAHA: Msg[] = [{ stamp: 'Today 6:15 PM' }, { me: true, t: 'i got the job!!' }, { t: 'haha' }, { me: true, t: 'my dog ran away' }, { t: 'haha' }, { me: true, t: 'are you even reading these' }, { t: 'haha' }];
const MEMO: Msg[] = [{ stamp: 'Today 1:40 PM' }, { t: 'quick question' }, { t: '[voice memo 4:12]' }, { t: 'its about a sandwich' }];
const READ: Msg[] = [{ stamp: 'Yesterday 11:58 PM' }, { me: true, t: 'can i ask you something serious' }, { receipt: 'Read 2:04 AM' }];

export const TyOpen: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const wFour = wf(cfg, 'four'), wYou = wf(cfg, 'You');
  const segs: Seg[] = [{ at: 0, cam: [[0, 540, 1100, 1.0], [d, 540, 1100, 1.12]], draw: () => <Lounge f={f} dre={{ face: { mouth: 'smirk', brow: 0.6 } }} kiki={{ face: { mouth: 'grin', brow: 0.6 } }} /> }];
  return <Shot f={f} segs={segs} punches={[wFour, wYou]} conf={41} friends={3}
    ui={<><Chip f={f} at={wFour} text="4 TYPES OF TEXTERS" y={470} size={56} /><Stamp f={f} at={wYou} text="WHICH ARE YOU?" col="#e0306a" y={860} size={96} /></>} />;
};

const Type: React.FC<ShotProps & { n: number; title: string; a: Msg[]; b?: Msg[]; stamp: string; col: string }> = ({ d, cfg, n, title, a, b, stamp, col }) => {
  const f = useCurrentFrame();
  const w1 = wf(cfg, cfg.props?.k1 ?? 'the'), w2 = wf(cfg, cfg.props?.k2 ?? 'the');
  const last = itemAt(b ?? a, false, -1), mid = itemAt(a, false, Math.min(2, a.length - 1));
  const segs: Seg[] = [
    { at: 0, cam: [[0, 540, mid[1] + 60, 1.35], [w1, 540, mid[1] + 40, 1.5]], draw: () => <Phone f={f} msgs={a} popLast={2} /> },
    { at: even(w1), cam: [[0, 540, last[1] - 140, 1.25], [d - w1, 540, last[1] - 120, 1.42]], roll: n % 2 ? -1 : 1, draw: () => <Phone f={f} msgs={b ?? a} popLast={0} /> },
  ];
  return <Shot f={f} segs={segs} punches={[0, w1, w2]} conf={41} friends={3}
    ui={<><Chip f={f} at={0} text={`#${n}  ${title}`} y={470} col="#141420" size={54} /><Stamp f={f} at={w2} text={stamp} col={col} y={1250} size={88} /></>} />;
};
export const Ty1: React.FC<ShotProps> = (p) => <Type {...p} n={1} title="THE TRIPLE TEXTER" a={TRIPLE} b={TRIPLE2} stamp="TEXT #4" col="#0a84ff" />;
export const Ty2: React.FC<ShotProps> = (p) => <Type {...p} n={2} title="THE HAHA" a={HAHA} stamp="HAHA." col="#e0306a" />;
export const Ty3: React.FC<ShotProps> = (p) => <Type {...p} n={3} title="THE VOICE MEMO" a={MEMO} stamp="4 MINUTES" col="#2fa874" />;
export const Ty4: React.FC<ShotProps> = (p) => <Type {...p} n={4} title="LEFT ON READ" a={READ} stamp="STILL THINKING" col="#8a5cff" />;

export const TyCta: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const wWhich = wf(cfg, 'Which'), wCom = wf(cfg, 'Comment'), wSend = wf(cfg, 'send'), wTwo = wf(cfg, 'two.');
  const segs: Seg[] = [
    { at: 0, cam: [[0, 600, 1130, 1.5], [wSend, 600, 1120, 1.8]], draw: () => <Bedroom f={f} j={{ face: { eyes: 'open', mouth: 'smirk', brow: 0.5, look: [6, -4] } }} /> },
    { at: even(wSend), cam: [[0, 540, 1100, 1.0], [d - wSend, 540, 1100, 1.1]], draw: () => <Lounge f={f} dre={{ face: { mouth: 'grin', brow: 0.6 }, hr: [100, -190], hands: ['open', 'point'] }} kiki={{ face: { mouth: 'gasp', brow: 0.9, eyes: 'wide' } }} /> },
  ];
  return <Shot f={f} segs={segs} punches={[wCom, wSend, wTwo]} conf={41} friends={3}
    ui={<>
      <Chip f={f} at={wWhich} until={wSend} text="COMMENT YOUR NUMBER" y={470} size={52} />
      {f >= wCom && f < wSend && <g>{['1 TRIPLE', '2 HAHA', '3 MEMO', '4 ON READ'].map((t, i) => <Chip key={t} f={f} at={wCom + i * 4} text={t} y={620 + i * 120} col={['#0a84ff', '#e0306a', '#2fa874', '#8a5cff'][i]} size={48} />)}</g>}
      <Stamp f={f} at={wSend} text="SEND TO YOUR #2" col="#e0306a" y={860} size={96} />
    </>} />;
};
export { sm };
