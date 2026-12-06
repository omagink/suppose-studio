import React from 'react';
import { renderToStaticMarkup } from 'react-dom/server';
import sharp from 'sharp';
import { FrameProvider } from '../src/engine';
import { Stickman, Expr } from '../src/components/Stickman';
import { walk, cheer, point, shrug, holdPhone, run } from '../src/components/poses';
const exprs: Expr[] = ['neutral','happy','sad','shock','panic','smug','sleepy','deadpan','laugh','disgust','yum','worried','angry','cry','wow'];
const cfg = { fps: 30, width: 1080, height: 1920, durationInFrames: 100 };
const el = (
  <FrameProvider frame={20} config={cfg}>
    <svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1920" viewBox="0 0 1080 1920">
      <rect width="1080" height="1920" fill="#dff3ff" />
      {exprs.map((e, i) => <Stickman key={e} pose={{ x: 120 + (i % 5) * 210, y: 380 + Math.floor(i / 5) * 400, s: 0.9, expr: e, ...(i%5===1?cheer(20):{}), ...(i%5===2? point():{}), ...(i%5===3?shrug():{}), ...(i%5===4?walk(60):{}) }} />)}
      <Stickman pose={{ x: 300, y: 1500, s: 1.4, expr: 'neutral', ...holdPhone() }} />
      <Stickman pose={{ x: 700, y: 1500, s: 1.4, expr: 'panic', hat: 'party', ...run(70) }} />
    </svg>
  </FrameProvider>
);
const svg = renderToStaticMarkup(el);
await sharp(Buffer.from(svg)).png().toFile('build/rigtest.png');
console.log('ok', svg.length);
