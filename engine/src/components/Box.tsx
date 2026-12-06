import React from 'react';
import { INK, FONT, FONT_HEAD } from '../theme';
/** Big, readable speech/label box with 1-3 lines. */
export const Say: React.FC<{ x: number; y: number; lines: string[]; size?: number; fill?: string; color?: string; s?: number; tail?: 'down' | 'none'; tailX?: number; head?: boolean; stroke?: string }> = ({ x, y, lines, size = 52, fill = '#fff', color = INK, s = 1, tail = 'down', tailX = 0, head, stroke = INK }) => {
  const w = Math.max(...lines.map((l) => l.length)) * size * (head ? 0.66 : 0.56) + 64, h = lines.length * size * 1.16 + 40;
  return (
    <g transform={`translate(${x} ${y}) scale(${s})`}>
      {tail === 'down' && <path d={`M ${tailX - 26} ${h / 2 - 4} l -8 40 l 50 -40 Z`} fill={fill} stroke={stroke} strokeWidth={7} strokeLinejoin="round" />}
      <rect x={-w / 2} y={-h / 2} width={w} height={h} rx={34} fill={fill} stroke={stroke} strokeWidth={7} />
      {tail === 'down' && <path d={`M ${tailX - 22} ${h / 2 - 3} h 46`} stroke={fill} strokeWidth={9} />}
      {lines.map((l, i) => <text key={i} x={0} y={-h / 2 + 20 + size * 1.16 * (i + 0.78)} textAnchor="middle" fontFamily={head ? FONT_HEAD : FONT} fontWeight={head ? 800 : 700} fontSize={size} fill={color}>{l}</text>)}
    </g>
  );
};
