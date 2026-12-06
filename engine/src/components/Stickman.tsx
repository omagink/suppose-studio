/**
 * Reusable stickman character.
 * Pose = pure data; the rig solves forward kinematics so props can be attached to hands/feet via solve().
 * Angles are degrees measured from "straight down"; positive swings toward the facing direction (+x, or -x if flipped).
 */
import React from 'react';
import { rad, useCurrentFrame } from '../engine';
import { INK, SKIN, SCARF } from '../theme';
import { LOOKS, type Look } from './looks';

export const D = { head: 56, torso: 140, upperArm: 62, foreArm: 58, thigh: 80, shin: 78, foot: 24 };

export type Expr = 'neutral' | 'happy' | 'sad' | 'shock' | 'panic' | 'smug' | 'sleepy' | 'deadpan' | 'laugh' | 'disgust' | 'yum' | 'worried' | 'angry' | 'cry' | 'wow';

export type Pose = {
  x: number; y: number;            // hip position in world
  s?: number; flip?: boolean; rot?: number;
  lean?: number; headRot?: number;
  lArm?: [number, number]; rArm?: [number, number];  // [shoulder abs angle, elbow bend]
  lLeg?: [number, number]; rLeg?: [number, number];  // [thigh abs angle, knee bend (negative = bends back)]
  expr?: Expr; look?: [number, number]; blink?: number; talk?: number;
  hat?: 'party' | 'none'; scarf?: boolean; wind?: number; who?: string;
};

type ExprDef = { eyes: 'open' | 'wide' | 'happy' | 'half' | 'closed' | 'x'; brow: 'flat' | 'up' | 'worry' | 'angry' | 'smug'; mouth: string; sweat?: boolean; blush?: boolean; tear?: boolean };
const EXPR: Record<Expr, ExprDef> = {
  neutral: { eyes: 'open', brow: 'flat', mouth: 'smile' },
  happy: { eyes: 'happy', brow: 'up', mouth: 'big' },
  sad: { eyes: 'open', brow: 'worry', mouth: 'frown' },
  shock: { eyes: 'wide', brow: 'up', mouth: 'o' },
  panic: { eyes: 'wide', brow: 'worry', mouth: 'grit', sweat: true },
  smug: { eyes: 'half', brow: 'smug', mouth: 'smirk' },
  sleepy: { eyes: 'closed', brow: 'flat', mouth: 'flat' },
  deadpan: { eyes: 'half', brow: 'flat', mouth: 'flat' },
  laugh: { eyes: 'happy', brow: 'up', mouth: 'big', blush: true },
  disgust: { eyes: 'half', brow: 'worry', mouth: 'wavy', sweat: true },
  yum: { eyes: 'happy', brow: 'up', mouth: 'tongue', blush: true },
  worried: { eyes: 'open', brow: 'worry', mouth: 'wavy', sweat: true },
  angry: { eyes: 'open', brow: 'angry', mouth: 'grit' },
  cry: { eyes: 'open', brow: 'worry', mouth: 'frown', tear: true },
  wow: { eyes: 'wide', brow: 'up', mouth: 'smile' },
};

const dir = (a: number): [number, number] => [Math.sin(rad(a)), Math.cos(rad(a))];

export function solve(p: Pose) {
  const lean = p.lean ?? 0;
  const t: [number, number] = [Math.sin(rad(lean)), -Math.cos(rad(lean))];
  const shoulder: [number, number] = [t[0] * D.torso, t[1] * D.torso];
  const head: [number, number] = [shoulder[0] + t[0] * (D.head + 4), shoulder[1] + t[1] * (D.head + 4)];
  const armRoot: [number, number] = [shoulder[0] - t[0] * 12, shoulder[1] - t[1] * 12];
  const lA = p.lArm ?? [6, 12], rA = p.rArm ?? [-6, 12], lL = p.lLeg ?? [3, 0], rL = p.rLeg ?? [-3, 0];
  const limb = (root: [number, number], a: [number, number], l1: number, l2: number) => {
    const d1 = dir(a[0]); const mid: [number, number] = [root[0] + d1[0] * l1, root[1] + d1[1] * l1];
    const d2 = dir(a[0] + a[1]); const end: [number, number] = [mid[0] + d2[0] * l2, mid[1] + d2[1] * l2];
    return { mid, end };
  };
  const la = limb(armRoot, lA, D.upperArm, D.foreArm), ra = limb(armRoot, rA, D.upperArm, D.foreArm);
  const ll = limb([-5, 0], lL, D.thigh, D.shin), rl = limb([5, 0], rL, D.thigh, D.shin);
  const s = p.s ?? 1, fx = p.flip ? -1 : 1, r = rad(p.rot ?? 0);
  const world = (pt: [number, number]): [number, number] => {
    const sx = pt[0] * s * fx * HEIGHT, sy = pt[1] * s * HEIGHT;
    const oy = 158 * s * (1 - HEIGHT);
    return [p.x + sx * Math.cos(r) - sy * Math.sin(r), p.y + oy + sx * Math.sin(r) + sy * Math.cos(r)];
  };
  return {
    local: { shoulder, head, armRoot, lHand: la.end, rHand: ra.end, lElbow: la.mid, rElbow: ra.mid, lKnee: ll.mid, rKnee: rl.mid, lFoot: ll.end, rFoot: rl.end },
    hand: { l: world(la.end), r: world(ra.end) }, foot: { l: world(ll.end), r: world(rl.end) },
    head: world(head), shoulder: world(shoulder), world,
    // lowest point of the figure (for grounding), in local px
    groundOffset: Math.max(ll.end[1], rl.end[1]),
  };
}

const eyeX = [-17, 17];

const Eye: React.FC<{ kind: ExprDef['eyes']; cx: number; look: [number, number]; blink: number }> = ({ kind, cx, look, blink }) => {
  const cy = -4;
  if (kind === 'happy') return <path d={`M ${cx - 11} ${cy + 6} Q ${cx} ${cy - 12} ${cx + 11} ${cy + 6}`} fill="none" stroke={INK} strokeWidth={6} strokeLinecap="round" />;
  if (kind === 'closed') return <path d={`M ${cx - 11} ${cy} Q ${cx} ${cy + 9} ${cx + 11} ${cy}`} fill="none" stroke={INK} strokeWidth={6} strokeLinecap="round" />;
  if (kind === 'x') return <path d={`M ${cx - 9} ${cy - 9} L ${cx + 9} ${cy + 9} M ${cx + 9} ${cy - 9} L ${cx - 9} ${cy + 9}`} stroke={INK} strokeWidth={6} strokeLinecap="round" />;
  const wide = kind === 'wide';
  const rx = wide ? 15 : 12, ry = (wide ? 19 : 15) * (1 - blink * 0.92);
  const px = look[0] * 5, py = look[1] * 6;
  if (kind === 'half') {
    return (
      <g>
        <path d={`M ${cx - 12} ${cy + 1} A 12 14 0 0 0 ${cx + 12} ${cy + 1} Z`} fill="#fff" stroke={INK} strokeWidth={4} strokeLinejoin="round" />
        <circle cx={cx + px} cy={cy + 6 + py * 0.3} r={5.5} fill={INK} />
        <line x1={cx - 14} y1={cy + 1} x2={cx + 14} y2={cy + 1} stroke={INK} strokeWidth={6} strokeLinecap="round" />
      </g>
    );
  }
  return (
    <g>
      <ellipse cx={cx} cy={cy} rx={rx} ry={Math.max(1.5, ry)} fill="#fff" stroke={INK} strokeWidth={4} />
      {ry > 6 && <circle cx={cx + px} cy={cy + py} r={wide ? 4.8 : 6.5} fill={INK} />}
      {ry > 9 && <circle cx={cx + px - 2} cy={cy + py - 2.5} r={1.8} fill="#fff" />}
    </g>
  );
};

const Brows: React.FC<{ kind: ExprDef['brow'] }> = ({ kind }) => {
  const by = -30;
  const cfg: Record<string, { o: number; i: number; off: number; offR?: number }> = {
    flat: { o: 0, i: 0, off: 0 }, up: { o: -3, i: -3, off: -9 }, worry: { o: 4, i: -8, off: -2 },
    angry: { o: -5, i: 7, off: 0 }, smug: { o: 0, i: 0, off: 0, offR: -9 },
  };
  const c = cfg[kind];
  const mk = (cx: number, left: boolean, off: number) => {
    const y0 = by + off + c.o, y1 = by + off + c.i;
    const a = left ? [cx - 12, y0] : [cx - 12, y1], b = left ? [cx + 12, y1] : [cx + 12, y0];
    return <path d={`M ${a[0]} ${a[1]} L ${b[0]} ${b[1]}`} stroke={INK} strokeWidth={6} strokeLinecap="round" />;
  };
  return <g>{mk(eyeX[0], true, c.off)}{mk(eyeX[1], false, c.offR ?? c.off)}</g>;
};

const Mouth: React.FC<{ kind: string; talk: number }> = ({ kind, talk }) => {
  const st = { stroke: INK, strokeWidth: 6, strokeLinecap: 'round' as const, strokeLinejoin: 'round' as const };
  switch (kind) {
    case 'smile': return <path d="M -15 20 Q 0 34 15 20" fill="none" {...st} />;
    case 'big': return <g><path d="M -21 17 L 21 17 Q 19 44 0 44 Q -19 44 -21 17 Z" fill="#8c2438" stroke={INK} strokeWidth={5} strokeLinejoin="round" /><ellipse cx={0} cy={38} rx={10} ry={6} fill="#ff7b95" /></g>;
    case 'frown': return <path d="M -14 34 Q 0 18 14 34" fill="none" {...st} />;
    case 'o': return <ellipse cx={0} cy={32} rx={9 + talk * 3} ry={12 + talk * 4} fill="#8c2438" stroke={INK} strokeWidth={5} />;
    case 'flat': return <path d="M -12 28 L 12 28" fill="none" {...st} />;
    case 'wavy': return <path d="M -17 28 Q -9 20 0 28 T 17 28" fill="none" {...st} />;
    case 'grit': return <g><rect x={-19} y={20} width={38} height={17} rx={5} fill="#fff" stroke={INK} strokeWidth={5} /><path d="M -9 20 V 37 M 0 20 V 37 M 9 20 V 37" stroke={INK} strokeWidth={3} /></g>;
    case 'smirk': return <path d="M -14 28 Q 4 34 17 20" fill="none" {...st} />;
    case 'tongue': return <g><path d="M -17 20 Q 0 36 17 20" fill="none" {...st} /><ellipse cx={7} cy={32} rx={7} ry={9} fill="#ff7b95" stroke={INK} strokeWidth={4} /></g>;
    default: return <ellipse cx={0} cy={30} rx={9} ry={3 + talk * 12} fill="#8c2438" stroke={INK} strokeWidth={5} />;
  }
};

const HairBack: React.FC<{ look: Look }> = ({ look }) => {
  const h = look.hair; const c = look.hc ?? INK; const st = { fill: c, stroke: INK, strokeWidth: 5, strokeLinejoin: 'round' as const };
  if (h === 'afro') return <circle cx={-2} cy={-14} r={78} {...st} />;
  if (h === 'long') return <path d="M -54 -20 Q -86 40 -64 128 L -10 128 L 0 0 Z" {...st} />;
  if (h === 'ponytail') return <path d="M -46 -32 Q -104 -20 -88 60 Q -70 20 -44 0 Z" {...st} />;
  if (h === 'pigtails') return <g><circle cx={-68} cy={20} r={22} {...st} /><circle cx={60} cy={24} r={22} {...st} /></g>;
  if (h === 'bun') return <circle cx={-8} cy={-74} r={24} {...st} />;
  if (h === 'curly') return <g>{[-50, -26, 0, 26, 50].map((x, i) => <circle key={i} cx={x} cy={-46 - (i % 2) * 8} r={22} {...st} />)}</g>;
  return null;
};
const HairFront: React.FC<{ look: Look }> = ({ look }) => {
  const h = look.hair ?? 'bald'; const c = look.hc ?? INK; const st = { fill: c, stroke: INK, strokeWidth: 5, strokeLinejoin: 'round' as const };
  const cap = 'M -55 -14 A 56 56 0 0 1 55 -14 Q 24 -50 -8 -46 Q -40 -48 -55 -14 Z';
  if (h === 'bald') return null;
  if (h === 'spiky') return <g><path d={cap} {...st} />{[-36, -14, 10, 34].map((x, i) => <path key={i} d={`M ${x - 12} -48 L ${x + 2} ${-86 - (i % 2) * 8} L ${x + 14} -46 Z`} {...st} />)}</g>;
  if (h === 'mohawk') return <g>{[-26, -6, 14, 32].map((x, i) => <path key={i} d={`M ${x - 11} -48 L ${x + 2} ${-96 - (i % 2) * 10} L ${x + 13} -48 Z`} {...st} />)}<path d="M -22 -50 Q 6 -66 34 -48" {...st} fill="none" /></g>;
  if (h === 'side') return <path d="M -55 -14 A 56 56 0 0 1 55 -14 Q 40 -38 -2 -44 Q -34 -34 -55 -14 Z" {...st} />;
  if (h === 'bob' || h === 'long' || h === 'ponytail' || h === 'bun' || h === 'pigtails') return <g><path d={cap} {...st} /><path d="M -55 -14 Q -70 20 -56 44 L -40 30 Z" {...st} /></g>;
  if (h === 'afro') return <path d="M -50 -22 A 56 56 0 0 1 56 -22 Q 20 -50 -8 -46 Q -34 -48 -50 -22 Z" {...st} />;
  if (h === 'curly') return <path d="M -52 -18 A 56 56 0 0 1 56 -18 Q 24 -48 -8 -44 Q -34 -46 -52 -18 Z" {...st} />;
  return <path d="M -8 -52 Q -22 -82 -4 -84 M 6 -54 Q 8 -86 24 -78" stroke={INK} strokeWidth={6} strokeLinecap="round" fill="none" />;
};
const FaceExtras: React.FC<{ look: Look }> = ({ look }) => (
  <g>
    {look.lash && [-17, 17].map((cx, i) => <path key={i} d={`M ${cx + (i ? 10 : -10)} -12 l ${i ? 9 : -9} -8 M ${cx + (i ? 12 : -12)} -4 l ${i ? 10 : -10} -2`} stroke={INK} strokeWidth={5} strokeLinecap="round" />)}
    {look.stache && <path d="M -22 14 Q -10 8 0 15 Q 10 8 22 14 Q 10 22 0 18 Q -10 22 -22 14 Z" fill={look.hc ?? INK} stroke={INK} strokeWidth={4} />}
    {look.beard && <path d="M -44 10 Q -40 78 0 82 Q 40 78 44 10 Q 28 44 0 40 Q -28 44 -44 10 Z" fill={look.hc ?? INK} stroke={INK} strokeWidth={5} strokeLinejoin="round" />}
    {look.glasses && <g fill="none" stroke={INK} strokeWidth={5}><circle cx={-17} cy={-4} r={19} /><circle cx={17} cy={-4} r={19} /><path d="M -1 -4 h 2" /></g>}
  </g>
);

// overall character height vs. world props (feet stay planted)
export const HEIGHT = 0.78;
export const Stickman: React.FC<{ pose: Pose; frame?: number }> = ({ pose, frame: fProp }) => {
  const ctxFrame = useCurrentFrame();
  const f = fProp ?? ctxFrame;
  const g = solve(pose).local;
  const e = EXPR[pose.expr ?? 'neutral'];
  const s = pose.s ?? 1;
  const ph = (f % 96);
  const autoBlink = ph < 5 ? Math.sin((ph / 5) * Math.PI) : 0;
  const blink = pose.blink ?? autoBlink;
  const look = pose.look ?? [0.4, 0];
  const lw = 11 / HEIGHT;
  const stroke = { stroke: INK, strokeWidth: lw, strokeLinecap: 'round' as const, strokeLinejoin: 'round' as const, fill: 'none' };
  const wind = pose.wind ?? Math.sin(f * 0.25) * 6;
  const sh = g.shoulder;
  const hr = pose.headRot ?? 0;
  const hx = g.head[0], hy = g.head[1];
  const lk: Look | null = pose.who ? (LOOKS[pose.who] ?? null) : null;
  const skin = lk?.skin ?? SKIN;
  const scarfCol = lk && lk.scarf !== undefined ? lk.scarf : SCARF;
  const showScarf = pose.scarf !== false && !!scarfCol;
  const wide = lk?.wide ?? 1;
  return (
    <g transform={`translate(${pose.x} ${pose.y + 158 * s * (1 - HEIGHT)}) rotate(${pose.rot ?? 0}) scale(${pose.flip ? -s * HEIGHT : s * HEIGHT} ${s * HEIGHT})`}>
      {/* back limbs first */}
      <path d={`M -5 0 L ${g.lKnee[0]} ${g.lKnee[1]} L ${g.lFoot[0]} ${g.lFoot[1]} l ${D.foot} 0`} {...stroke} />
      <path d={`M ${g.armRoot[0]} ${g.armRoot[1]} L ${g.lElbow[0]} ${g.lElbow[1]} L ${g.lHand[0]} ${g.lHand[1]}`} {...stroke} />
      <circle cx={g.lHand[0]} cy={g.lHand[1]} r={8} fill={INK} />
      {/* torso */}
      <path d={`M 0 0 L ${sh[0]} ${sh[1]}`} {...stroke} strokeWidth={13} />
      {lk?.shirt && <g><path d={`M 0 -4 L ${sh[0]} ${sh[1] + 6}`} stroke={INK} strokeWidth={(50 + 26 * (wide - 1))} strokeLinecap="round" /><path d={`M 0 -4 L ${sh[0]} ${sh[1] + 6}`} stroke={lk.shirt} strokeWidth={(38 + 26 * (wide - 1))} strokeLinecap="round" />{lk.tie && <path d={`M ${sh[0]} ${sh[1] + 8} l 0 56`} stroke={lk.tie} strokeWidth={9} strokeLinecap="round" />}</g>}
      {lk?.dress && <path d={`M ${sh[0] - 18} ${sh[1] + 6} L ${sh[0] + 18} ${sh[1] + 6} L 52 66 Q 0 82 -52 66 Z`} fill={lk.dress} stroke={INK} strokeWidth={5} strokeLinejoin="round" />}
      {/* scarf tail */}
      {showScarf && (
        <path d={`M ${sh[0] - 4} ${sh[1] + 6} Q ${sh[0] - 36} ${sh[1] + 14 + wind} ${sh[0] - 78} ${sh[1] + 4 - wind * 0.6} L ${sh[0] - 72} ${sh[1] + 26 - wind * 0.6} Q ${sh[0] - 34} ${sh[1] + 30 + wind} ${sh[0] + 2} ${sh[1] + 22} Z`} fill={scarfCol ?? SCARF} stroke={INK} strokeWidth={4} strokeLinejoin="round" />
      )}
      {/* front limbs */}
      <path d={`M 5 0 L ${g.rKnee[0]} ${g.rKnee[1]} L ${g.rFoot[0]} ${g.rFoot[1]} l ${D.foot} 0`} {...stroke} />
      <path d={`M ${g.armRoot[0]} ${g.armRoot[1]} L ${g.rElbow[0]} ${g.rElbow[1]} L ${g.rHand[0]} ${g.rHand[1]}`} {...stroke} />
      <circle cx={g.rHand[0]} cy={g.rHand[1]} r={8} fill={INK} />
      {showScarf && <rect x={sh[0] - 22} y={sh[1] - 4} width={44} height={20} rx={10} fill={scarfCol ?? SCARF} stroke={INK} strokeWidth={4} transform={`rotate(${pose.lean ?? 0} ${sh[0]} ${sh[1]})`} />}
      {/* head */}
      <g transform={`translate(${hx} ${hy}) rotate(${hr})`}>
        {lk ? <HairBack look={lk} /> : <path d="M -8 -52 Q -22 -82 -4 -84 M 6 -54 Q 8 -86 24 -78" stroke={INK} strokeWidth={6} strokeLinecap="round" fill="none" />}
        <circle r={D.head} fill={skin} stroke={INK} strokeWidth={9} />
        {lk && <HairFront look={lk} />}
        {pose.hat === 'party' && (
          <g transform="translate(6 -52) rotate(12)">
            <path d="M -30 8 L 0 -92 L 30 8 Z" fill="#a78bfa" stroke={INK} strokeWidth={5} strokeLinejoin="round" />
            <path d="M -17 -30 L 17 -30 M -24 -8 L 24 -8" stroke="#ffd166" strokeWidth={8} />
            <circle cx={0} cy={-96} r={11} fill="#ff4d5e" stroke={INK} strokeWidth={4} />
          </g>
        )}
        <g transform="translate(9 0)">
          <Brows kind={e.brow} />
          <Eye kind={e.eyes} cx={eyeX[0]} look={look} blink={blink} />
          <Eye kind={e.eyes} cx={eyeX[1]} look={look} blink={blink} />
          {e.blush && <g fill="#ff9aa8" opacity={0.7}><ellipse cx={-30} cy={14} rx={9} ry={5} /><ellipse cx={30} cy={14} rx={9} ry={5} /></g>}
          <Mouth kind={e.mouth} talk={pose.talk ?? 0} />
          {lk && <FaceExtras look={lk} />}
          {e.sweat && <path d={`M 40 ${-30 + Math.sin(f * 0.3) * 3} q 8 14 0 20 q -9 -6 0 -20 z`} fill="#6ec6ff" stroke={INK} strokeWidth={3} />}
          {e.tear && <path d={`M -26 ${6 + ((f * 3) % 40)} q 6 10 0 14 q -7 -4 0 -14 z`} fill="#6ec6ff" stroke={INK} strokeWidth={3} opacity={1 - ((f * 3) % 40) / 50} />}
        </g>
      </g>
    </g>
  );
};
