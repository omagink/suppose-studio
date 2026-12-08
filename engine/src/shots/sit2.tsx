// SITUATIONSHIP Day 2 – "the coffee invite". Two vote reveals (A / B) + one shared body.
// Reveal topics: sit2a / sit2b (one beat each). Body topic: sit2.
import React from 'react';
import { useCurrentFrame, clamp } from '../engine';
import type { ShotProps } from '../types';
import { wf } from './common';
import { CBtn, Tag, lerp } from './clay2';
import { G } from './clay';
import {
  Phone, Bedroom, Cafe, Lounge, CalFlip, Shot, Chip, Say, Stamp, OptBar, Comment,
  T2, itemAt, inputAt, even, sm, typed,
} from './sit';
import type { Seg, Msg } from './sit';

const CONF = 41, FR = 3;
const SENT: Record<string, string> = { A: 'Hey! I missed you', B: "Who's this?" };
const thread = (opt: string, read: boolean): Msg[] => [...T2, { me: true, t: SENT[opt] }, { receipt: read ? 'Read 2:31 AM' : 'Delivered' }];
// body thread: never shows which option won
const BODY: Msg[] = [{ stamp: 'Today 4:52 AM' }, { t: 'ok that made me laugh' }, { t: 'want to get coffee tomorrow?' }];
const BODY_ME: Msg[] = [...BODY, { me: true, t: 'yes' }, { receipt: 'Delivered' }];

const topFade = () => (<g><defs><linearGradient id="s2topfade" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#000" stopOpacity={1} /><stop offset="0.78" stopColor="#000" stopOpacity={0.96} /><stop offset="1" stopColor="#000" stopOpacity={0} /></linearGradient></defs>
  <rect x={0} y={0} width={1080} height={700} fill="url(#s2topfade)" /></g>);
/* ================================================================== REVEAL (A or B) */
export const S2Reveal: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const opt: string = cfg.props?.opt ?? 'A';
  const wVoted = wf(cfg, 'voted'), wSo = wf(cfg, 'So'), wSent = wf(cfg, 'sent'), wDel = wf(cfg, 'Delivered.'), wRead = wf(cfg, 'Read.'), wThen = wf(cfg, 'then...'), wNothing = wf(cfg, 'nothing.');
  const ip = inputAt(true);
  const pre = thread(opt, false), post = thread(opt, true);
  const lb = itemAt(pre, false, -2), rc = itemAt(post, false, -1);
  const segs: Seg[] = [
    { at: 0, cam: [[0, 540, 980, 1.0], [wSo, 540, 990, 1.06]],
      draw: (lf) => (
        <g>
          <rect x={-600} y={-600} width={2300} height={2300} fill="#141634" />
          {Array.from({ length: 12 }, (_, i) => <circle key={i} cx={(i * 233) % 1100} cy={260 + ((i * 331) % 1400)} r={50 + (i % 4) * 20} fill={opt === 'A' ? '#5aa8ff' : '#ff6b8b'} opacity={0.12} filter="url(#softBlur)" />)}
          <g transform={`translate(540 980) scale(${lerp(0.6, 1, sm(lf, wVoted - 4, wVoted + 8))})`}>
            <circle r={230} fill={G(opt === 'A' ? '#9fcfff' : '#ffb3c4')} />
            <text y={110} textAnchor="middle" fontFamily="'Anton', sans-serif" fontSize={330} fill="#2c1838">{opt}</text>
          </g>
        </g>
      ) },
    { at: even(wSo), cam: [[0, ip[0] - 90, ip[1] - 20, 1.7], [wSent - wSo, ip[0] - 80, ip[1] - 20, 1.85]],
      draw: (lf) => { const s = typed(SENT[opt], lf, 2, wSent - wSo - 4); return <Phone f={f} msgs={T2} kb input={s} send={lf > wSent - wSo - 6 ? 1 : 0} />; },
      // 12-08 fix: the zoomed thread used to peek out under the HUD; fade the top of the frame to black
      ui: topFade },
    { at: even(wSent), cam: [[0, lb[0] + 30, lb[1] + 20, 2.0], [wRead - wSent, lb[0] + 30, lb[1] + 30, 2.2]],
      draw: (lf) => <Phone f={f} msgs={lf >= wRead - wSent ? post : pre} popLast={2} />, ui: topFade },
    { at: even(wRead), cam: [[0, lb[0] + 30, lb[1] + 40, 2.3], [wThen - wRead, lb[0] + 30, lb[1] + 45, 2.55]], roll: -2,
      draw: () => <Phone f={f} msgs={post} />, ui: topFade },
    { at: even(wThen), cam: [[0, 600, 1130, 1.8], [d - wThen, 600, 1120, 2.3]],
      draw: (lf) => <Bedroom f={f} j={{ face: { eyes: lf > wNothing - wThen ? 'wide' : 'open', mouth: lf > wNothing - wThen ? 'wobble' : 'flat', brow: 0.9, sweat: sm(lf, 6, 30), look: [0, 8] } }} /> },
  ];
  return <Shot f={f} segs={segs} punches={[wVoted, wSent, wRead, wNothing]} conf={CONF} friends={FR}
    ui={<>
      <Chip f={f} at={0} until={wSo} text="YOU VOTED" y={470} />
      <Chip f={f} at={wSo} until={wSent} text="SENDING..." y={470} col={opt === 'A' ? '#0a84ff' : '#ff4d6d'} />
      <Chip f={f} at={wDel} until={wRead} text="DELIVERED" y={470} />
      <Chip f={f} at={wRead} until={wThen} text="READ 2:31 AM" y={470} col="#ff4d6d" />
      <Stamp f={f} at={wNothing} text="NOTHING." col="#e0306a" y={640} size={110} />
    </>} />;
};

/* ================================================================== 1. WAIT */
export const S2Wait: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const wTwo = wf(cfg, 'Two'), wNo = wf(cfg, 'No'), wJ = wf(cfg, 'Jordan'), wChecked = wf(cfg, 'checked'), wForty = wf(cfg, 'forty-one');
  const segs: Seg[] = [
    { at: 0, cam: [[0, 540, 920, 1.25], [wNo, 540, 930, 1.35]],
      draw: (lf) => <CalFlip f={lf} idx={1} since={2} /> },
    { at: even(wNo), cam: [[0, 560, 1060, 1.0], [d - wNo, 590, 1100, 1.35]],
      draw: (lf) => {
        const t = clamp(lf / Math.max(1, d - wNo)), checks = Math.floor(lerp(0, 41, sm(lf, wChecked - wNo, wForty - wNo + 10)));
        const up = Math.floor(lf / 9) % 2 === 0 && lf > wChecked - wNo;
        return <Bedroom f={f} clock={`${2 + Math.floor(t * 2)}:${String(31 + Math.floor(t * 28) % 29).padStart(2, '0')}`}
          j={{ messy: 0.5 + t * 0.5, face: { eyes: up ? 'wide' : 'half', mouth: up ? 'o' : 'flat', look: [0, 8], sweat: t }, ...(up ? { hl: [-30, -118], hr: [62, -272], hands: ['fist', 'fist'] } : {}) }}
          buzz={0} dark={1} />;
      } },
  ];
  const n = Math.floor(lerp(0, 41, sm(f, wChecked, wForty + 10)));
  return <Shot f={f} segs={segs} punches={[wTwo, wNo, wForty]} conf={CONF} friends={FR}
    ui={<>
      <Chip f={f} at={wTwo} until={wNo} text="2 HOURS LATER" y={470} />
      <Chip f={f} at={wNo} until={wChecked} text="NO REPLY" y={470} col="#ff4d6d" />
      <Chip f={f} at={wChecked} text={`PHONE CHECKS: ${n}`} y={470} size={56} />
      {f >= wJ && f < wChecked && <Tag f={f} at={wJ} x={540} y={600} name="JORDAN" sub="NOT OKAY" col="#9fc4ff" />}
    </>} />;
};

/* ================================================================== 2. REPLY */
export const S2Reply: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const wBuzz = wf(cfg, 'buzzes.'), wMaya = wf(cfg, 'Maya.'), wOk = wf(cfg, 'Okay,'), wWant = wf(cfg, 'Want'), wCoffee = wf(cfg, 'coffee'), wTom = wf(cfg, 'tomorrow?');
  const last = itemAt(BODY, false, -1), first = itemAt(BODY, false, 1);
  const segs: Seg[] = [
    { at: 0, cam: [[0, 600, 1140, 1.25], [wBuzz - 2, 600, 1140, 1.3], [wBuzz + 8, 600, 1110, 1.95], [wMaya, 600, 1110, 2.0]],
      draw: (lf) => { const up = lf >= wBuzz - 2; return <Bedroom f={f} buzz={up ? 1 : 0} flash={up ? Math.exp(-(lf - wBuzz) / 8) * 0.8 : 0} j={{ face: up ? { eyes: 'wide', mouth: 'gasp', brow: 1, sweat: 1 } : { eyes: 'closed', mouth: 'flat', tilt: 8 }, dy: up ? -12 : 0 }} />; } },
    { at: even(wMaya), cam: [[0, 540, 760, 1.3], [wOk - wMaya, 540, 730, 1.5]],
      draw: (lf) => <Phone f={f} mode="lock" time="4:52" shake={lf < 14 ? 4 : 0} notif={{ name: 'Maya', body: 'ok that made me laugh', p: sm(lf, 2, 10) }} /> },
    { at: even(wOk), cam: [[0, 470, first[1] + 40, 1.4], [wWant - wOk, 470, first[1] + 50, 1.5]],
      draw: () => <Phone f={f} msgs={BODY.slice(0, 2)} popLast={0} time="4:52" /> },
    { at: even(wWant), cam: [[0, 470, last[1], 1.5], [wTom - wWant, 460, last[1], 1.75], [d - wWant, 450, last[1], 1.95]], roll: 1.5,
      draw: () => <Phone f={f} msgs={BODY} popLast={0} time="4:53" /> },
  ];
  return <Shot f={f} segs={segs} punches={[wBuzz, wMaya, wCoffee, wTom]} conf={CONF} friends={FR}
    ui={<>
      <Chip f={f} at={wMaya} until={wWant} text="SHE REPLIED" y={470} col="#0a84ff" />
      <Stamp f={f} at={wCoffee} text="A DATE?!" col="#e0306a" y={1230} size={108} />
    </>} />;
};

/* ================================================================== 3. ADVICE */
export const S2Advice: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const wDre = wf(cfg, 'Dre'), wLate = wf(cfg, 'late.'), wCool = wf(cfg, 'cool.'), wKiki = wf(cfg, 'Kiki'), wFlowers = wf(cfg, 'flowers.'), wNeither = wf(cfg, 'Neither'), wYear = wf(cfg, 'year.');
  const segs: Seg[] = [
    { at: 0, cam: [[0, 400, 1110, 1.5], [wKiki - 4, 420, 1110, 1.7]],
      draw: (lf) => <Lounge f={f} dre={{ face: { mouth: lf < wCool + 10 ? 'talk' : 'smirk', brow: 0.7, look: [6, 0] }, hr: [100, -190], hands: ['open', 'point'] }} kiki={{ face: { mouth: 'flat', eyes: 'half' } }} /> },
    { at: even(wKiki), cam: [[0, 680, 1110, 1.5], [wNeither - wKiki, 660, 1110, 1.7]],
      draw: (lf) => <Lounge f={f} kiki={{ face: { mouth: lf < wFlowers - wKiki + 10 ? 'talk' : 'grin', brow: 0.8, look: [-6, 0] }, hl: [-100, -230], hands: ['open', 'open'] }} dre={{ face: { mouth: 'frown', brow: -0.6 } }} /> },
    { at: even(wNeither), cam: [[0, 540, 1100, 1.0], [d - wNeither, 540, 1100, 1.12]],
      draw: () => <Lounge f={f} dre={{ face: { mouth: 'grin', brow: 0.6 } }} kiki={{ face: { mouth: 'grin', brow: 0.6 } }} /> },
  ];
  return <Shot f={f} segs={segs} punches={[wDre, wCool, wFlowers, wYear]} conf={CONF} friends={FR}
    ui={<>
      <Chip f={f} at={0} until={wNeither} text="THE ADVICE" y={470} />
      <Say f={f} at={wLate - 4} until={wKiki} x={600} y={700} text="SHOW UP LATE. PLAY IT COOL." col="#c8f5de" size={38} />
      <Say f={f} at={wFlowers - 4} until={wNeither} x={480} y={700} text="BRING HER FLOWERS!" col="#ffe0b0" size={40} />
      {f >= wNeither && <><Tag f={f} at={wNeither} x={320} y={720} name="DRE" sub="SINGLE SINCE 2023" col="#9ff0c8" s={1.25} /><Tag f={f} at={wNeither + 6} x={760} y={720} name="KIKI" sub="SINGLE SINCE 2022" col="#ffd59a" s={1.25} /></>}
      <Stamp f={f} at={wYear} text="DATES THIS YEAR: 0" col="#e0306a" y={1220} size={80} />
    </>} />;
};

/* ================================================================== 4. STAKES */
export const S2Stakes: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const wTom = wf(cfg, 'Tomorrow.'), wThree = wf(cfg, 'Three'), wCafe = wf(cfg, 'cafe.'), wOne = wf(cfg, 'One'), wShot = wf(cfg, 'shot.');
  const segs: Seg[] = [
    { at: 0, cam: [[0, 540, 920, 1.25], [wCafe, 540, 930, 1.4]], draw: (lf) => <CalFlip f={lf} idx={2} since={2} /> },
    { at: even(wCafe), cam: [[0, 520, 1100, 1.0], [wOne - wCafe, 480, 1120, 1.25], [d - wCafe, 470, 1150, 1.7]],
      draw: () => <Cafe f={f} m={{ face: { mouth: 'smile', eyes: 'open', brow: 0.3, look: [6, 0] } }} /> },
  ];
  return <Shot f={f} segs={segs} punches={[wTom, wThree, wOne, wShot]} conf={CONF} friends={FR}
    ui={<>
      <Chip f={f} at={wThree} until={wCafe} text="3:00 PM" y={470} size={72} />
      <Chip f={f} at={wCafe} until={wOne} text="THE CAFE" y={470} />
      <Stamp f={f} at={wShot} text="ONE SHOT" col="#e0306a" y={860} size={120} />
    </>} />;
};

/* ================================================================== 5. CTA */
export const S2Cta: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const wWhat = wf(cfg, 'what'), wA = wf(cfg, 'A,'), wB = wf(cfg, 'B,'), wCom = wf(cfg, 'Comment'), wFol = wf(cfg, 'Follow'), wLike = cfg.words.some((x) => /^like$/i.test(x.w.replace(/[^a-z]/gi, ''))) ? wf(cfg, 'Like') : 99999, wDay = wf(cfg, 'Day'), wDate = wf(cfg, 'date.');
  const segs: Seg[] = [
    { at: 0, cam: [[0, 600, 1130, 1.6], [wA, 600, 1110, 2.0]], draw: () => <Bedroom f={f} j={{ face: { eyes: 'open', mouth: 'wobble', brow: 0.8, look: [6, -6], sweat: 0.6 } }} /> },
    { at: even(wA), cam: [[0, 540, 1100, 1.05], [wB - wA, 540, 1100, 1.1]],
      draw: (lf) => <g>
        <Lounge f={f} kiki={{ face: { mouth: 'grin', brow: 0.8 }, hl: [-100, -230], hands: ['open', 'open'] }} dre={{ face: { mouth: 'frown', brow: -0.6 } }} />
        <g transform={`translate(540 ${lerp(1500, 1180, sm(lf, 0, 14))})`}>{[-60, 0, 60].map((x, i) => <g key={i} transform={`translate(${x} 0) rotate(${(i - 1) * 18})`}><rect x={-6} y={0} width={12} height={180} rx={6} fill={G('#3fae5a')} /><circle cy={-10} r={46} fill={G(['#ff6b8b', '#ffd166', '#ff9ff3'][i])} /><circle cy={-10} r={16} fill={G('#ffe08a')} /></g>)}</g>
      </g> },
    { at: even(wB), cam: [[0, 540, 1100, 1.05], [wCom - wB, 540, 1100, 1.1]],
      draw: () => <Lounge f={f} dre={{ face: { mouth: 'smirk', brow: 0.7 }, hr: [100, -190], hands: ['open', 'point'] }} kiki={{ face: { mouth: 'frown', brow: -0.6 } }} /> },
    { at: even(wDay), cam: [[0, 520, 1100, 1.0], [d - wDay, 470, 1150, 1.5]], draw: () => <Cafe f={f} m={{ face: { mouth: 'smile', eyes: 'open', brow: 0.3, look: [6, 0] } }} /> },
  ];
  const showOpts = f >= wA && f < wDay;
  return <Shot f={f} segs={segs} punches={[wA, wB, wCom, wFol, wLike, wDate]} conf={CONF} friends={FR} hotF={wFol} hotC={wLike}
    ui={<>
      <Chip f={f} at={0} text="COMMENT: A or B" y={470} col="#141420" size={54} />
      {showOpts && <><OptBar f={f} at={wA} y={600} n="A" label="Bring her flowers" col="#ffd1e0" /><OptBar f={f} at={wB} y={720} n="B" label="Show up late, act chill" col="#c8f5de" /></>}
      <CBtn f={f} at={wFol} label="FOLLOW" sub="= 1 FRIEND" x={wLike > 9999 ? 540 : 290} col="#2fa874" hot={wFol} />
      <CBtn f={f} at={wLike} label="LIKE" sub="= CONFIDENCE" x={790} col="#ff6f95" heart hot={wLike} />
      <Stamp f={f} at={wDate} text="DAY 3: THE DATE" col="#e0306a" y={860} size={96} />
      {cfg.props?.send && <Chip f={f} at={wDate + 12} text="TAG A FRIEND WHO'S ALWAYS LATE" y={1290} col="#ffd23f" tc="#2c1838" size={46} />}
    </>} />;
};

export { Comment };

/* ================================================================== COLD OPEN (stakes-first re-cut, topic sit2x, 2026-12-08)
   Frame 1: the lock screen is already flying at camera and buzzing, Maya's invite drops in.
   "Two hours on read. Then she asked him out." -> Jordan jolts awake, stamp. */
export const S2Cold: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const wRead = wf(cfg, 'read.'), wThen = wf(cfg, 'Then'), wAsked = wf(cfg, 'asked'), wOut = wf(cfg, 'out.');
  const segs: Seg[] = [
    { at: 0, cam: [[0, 540, 800, 1.18], [10, 540, 775, 1.36], [wThen, 540, 765, 1.44], [wAsked - 2, 540, 740, 1.62]], roll: 2,
      draw: (lf) => <Phone f={f} mode="lock" time="4:52" shake={lf < 22 || (lf > wThen - 4 && lf < wThen + 8) ? 6 : 1.5}
        notif={{ name: 'Maya', body: 'want to get coffee tomorrow?', p: lf < 1 ? 0.85 : sm(lf, -6, 4) }} /> },
    { at: even(wAsked), cam: [[0, 600, 1110, 1.6], [6, 600, 1110, 2.0], [d - wAsked, 600, 1100, 2.15]],
      draw: (lf) => <Bedroom f={f} buzz={1} flash={Math.exp(-lf / 7) * 0.8}
        j={{ face: { eyes: 'wide', mouth: 'gasp', brow: 1, sweat: 1 }, dy: -14 }} /> },
  ];
  return <Shot f={f} segs={segs} punches={[0, wRead, wAsked]} conf={CONF} friends={FR}
    ui={<>
      <Chip f={f} at={0} until={wThen} text="ON READ: 2 HOURS" y={470} col="#ff4d6d" />
      <Chip f={f} at={wThen} until={wAsked} text="NEW MESSAGE" y={470} col="#0a84ff" />
      <Stamp f={f} at={wOut} text="SHE ASKED HIM OUT?!" col="#e0306a" y={1230} size={92} />
    </>} />;
};
