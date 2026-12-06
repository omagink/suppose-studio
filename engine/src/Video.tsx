// Root composition: sequences the beats, applies transitions, and layers overlays + subtitles.
import React from 'react';
import { useCurrentFrame, Sequence, interpolate, Easing } from './engine';
import { W, H } from './theme';
import type { Timeline, ShotProps, TransitionKind } from './types';
import { wf } from './shots/common';
import { Subtitles, ChapterCard, ChapterPill, Wallet, Meter, Bug, Progress, Vignette } from './components/Overlays';

const TLEN: Record<TransitionKind, number> = { cut: 0, slideLeft: 10, slideRight: 10, slideUp: 10, zoom: 11, iris: 14, flash: 10, wipe: 11 };

const runStart = (beats: Timeline['beats'], i: number, key: (b: Timeline['beats'][number]) => string | undefined) => {
  let j = i;
  while (j > 0 && key(beats[j - 1]) === key(beats[i]) && key(beats[i]) !== undefined) j--;
  return beats[j].startFrame;
};

export const Video: React.FC<{ timeline: Timeline; shots: Record<string, React.FC<ShotProps>> }> = ({ timeline, shots }) => {
  const f = useCurrentFrame();
  const { beats } = timeline;
  let i = beats.findIndex((b) => f >= b.startFrame && f < b.startFrame + b.durFrames);
  if (i < 0) i = beats.length - 1;
  const b = beats[i], prev = beats[i - 1];
  const kind: TransitionKind = i === 0 ? 'cut' : b.transition ?? 'cut';
  const T = TLEN[kind];
  const lf = f - b.startFrame;
  const inT = T > 0 && lf < T;
  const p = inT ? Easing.inOut(lf / T) : 1;
  const Shot = shots[b.shot];
  const PrevShot = prev ? shots[prev.shot] : null;

  const cur = (
    <Sequence from={b.startFrame} durationInFrames={b.durFrames}><Shot d={b.durFrames} cfg={b} /></Sequence>
  );
  const out = inT && PrevShot ? (
    <Sequence from={prev.startFrame} durationInFrames={prev.durFrames + T + 2}><PrevShot d={prev.durFrames} cfg={prev} /></Sequence>
  ) : null;

  let scene: React.ReactNode = cur;
  let after: React.ReactNode = null;
  if (inT && out) {
    switch (kind) {
      case 'slideLeft': scene = <><g transform={`translate(${-W * p} 0)`}>{out}</g><g transform={`translate(${W * (1 - p)} 0)`}>{cur}</g></>; break;
      case 'slideRight': scene = <><g transform={`translate(${W * p} 0)`}>{out}</g><g transform={`translate(${-W * (1 - p)} 0)`}>{cur}</g></>; break;
      case 'slideUp': scene = <><g transform={`translate(0 ${-H * p})`}>{out}</g><g transform={`translate(0 ${H * (1 - p)})`}>{cur}</g></>; break;
      case 'zoom': {
        const s1 = 1 + p * 1.2, s2 = 0.7 + 0.3 * p;
        scene = <><g transform={`translate(${W / 2} ${H / 2}) scale(${s1}) translate(${-W / 2} ${-H / 2})`} opacity={1 - p}>{out}</g><g transform={`translate(${W / 2} ${H / 2}) scale(${s2}) translate(${-W / 2} ${-H / 2})`} opacity={Math.min(1, p * 1.6)}>{cur}</g></>;
        break;
      }
      case 'iris':
        scene = <>{out}<defs><clipPath id="iris"><circle cx={W / 2} cy={H * 0.5} r={p * 1500} /></clipPath></defs><g clipPath="url(#iris)">{cur}</g><circle cx={W / 2} cy={H * 0.5} r={p * 1500} fill="none" stroke="#1b1b2f" strokeWidth={14} /></>;
        break;
      case 'wipe': {
        const x = interpolate(p, [0, 1], [-500, W + 500]);
        scene = <>{out}<defs><clipPath id="wipe"><polygon points={`${x - 1400},0 ${x},0 ${x - 300},${H} ${x - 1700},${H}`} /></clipPath></defs><g clipPath="url(#wipe)">{cur}</g></>;
        break;
      }
      case 'flash':
        scene = p < 0.5 ? out : cur;
        after = <rect x={0} y={0} width={W} height={H} fill="#fff" opacity={1 - Math.abs(2 * p - 1)} />;
        break;
    }
  }
  if (inT && (kind === 'slideLeft' || kind === 'slideRight')) {
    after = <g opacity={0.55 * (1 - Math.abs(2 * p - 1))} stroke="#fff" strokeWidth={6} strokeLinecap="round">{Array.from({ length: 9 }, (_, k) => <line key={k} x1={0} y1={160 + k * 190} x2={W} y2={160 + k * 190} />)}</g>;
  }

  // overlays: restart chapter animations only when they change
  const chStart = b.chapter ? runStart(beats, i, (x) => x.chapter) : b.startFrame;

  return (
    <svg xmlns="http://www.w3.org/2000/svg" width={W} height={H} viewBox={`0 0 ${W} ${H}`}>
      <defs><clipPath id="frame"><rect x={0} y={0} width={W} height={H} /></clipPath></defs>
      <g clipPath="url(#frame)">
        {scene}
        {after}
        <Vignette />
        {b.chapter && <Sequence from={chStart}><ChapterPill label={b.chapter} /></Sequence>}
        {b.chapterCard && <Sequence from={b.startFrame}><ChapterCard label={b.chapterCard.label} sub={b.chapterCard.sub} /></Sequence>}
        {b.wallet && <Sequence from={b.startFrame}><Wallet from={b.wallet.from} to={b.wallet.to} at={b.wallet.word ? wf(b, b.wallet.word, b.wallet.nth ?? 0) : 0} /></Sequence>}
        {b.meter && <Sequence from={b.startFrame}><Meter label={b.meter.label} from={b.meter.from} to={b.meter.to} at={b.meter.word ? wf(b, b.meter.word, b.meter.nth ?? 0) : 0} /></Sequence>}
        <Subtitles words={timeline.words} chunks={timeline.chunks} />
        <Bug title={timeline.brand} size={timeline.brand === "GREG'S COUNTRY" ? 50 : 72} y={timeline.brand === "GREG'S COUNTRY" ? 112 : 150} />
        <Progress total={timeline.durationInFrames} />
      </g>
    </svg>
  );
};
