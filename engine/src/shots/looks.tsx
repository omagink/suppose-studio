import React from 'react';
import { useCurrentFrame } from '../engine';
import type { ShotProps } from '../types';
import { Stickman } from '../components/Stickman';
import { LOOKS } from '../components/looks';
export const LooksTest: React.FC<ShotProps> = () => {
  const f = useCurrentFrame();
  const names = Object.keys(LOOKS);
  return <g><rect x={-400} y={-400} width={1880} height={2400} fill="#dfe9f5" />
    {names.map((n, i) => { const c = i % 5, r = Math.floor(i / 5); return <g key={n}><Stickman pose={{ x: 130 + c * 205, y: 380 + r * 330, s: 0.9, who: n, expr: i % 3 === 0 ? 'happy' : 'neutral', ...({} as any) }} /><text x={130 + c * 205} y={470 + r * 330} textAnchor="middle" fontSize={26} fontFamily="sans-serif">{n}</text></g>; })}
  </g>;
};
