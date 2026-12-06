// Virtual camera: pan / zoom / roll / shake driven by keyframes (frames are local to the current Sequence).
import React from 'react';
import { useCurrentFrame, interpolate, Easing, noise1 } from '../engine';
import { W, H } from '../theme';

export type CamKey = { f: number; x?: number; y?: number; z?: number; r?: number };

export function camAt(keys: CamKey[], f: number, ease: (t: number) => number = Easing.inOut) {
  const track = (k: 'x' | 'y' | 'z' | 'r', def: number) => {
    const ks = keys.filter((q) => q[k] !== undefined);
    if (!ks.length) return def;
    if (ks.length === 1) return ks[0][k] as number;
    return interpolate(f, ks.map((q) => q.f), ks.map((q) => q[k] as number), { easing: ease });
  };
  return { x: track('x', W / 2), y: track('y', H / 2), z: track('z', 1), r: track('r', 0) };
}

export const Camera: React.FC<{
  keys: CamKey[]; ease?: (t: number) => number; shake?: { amp: number; from?: number; to?: number }; children: React.ReactNode;
}> = ({ keys, ease = Easing.inOut, shake, children }) => {
  const f = useCurrentFrame();
  const c = camAt(keys, f, ease);
  let x = c.x, y = c.y;
  const z = c.z, r = c.r;
  if (shake && f >= (shake.from ?? 0) && f <= (shake.to ?? 1e9)) {
    const fade = Math.max(0, 1 - (f - (shake.from ?? 0)) / Math.max(1, (shake.to ?? f + 20) - (shake.from ?? 0)));
    x += noise1(f * 0.9, 1) * shake.amp * fade; y += noise1(f * 0.9, 2) * shake.amp * fade;
  }
  return <g transform={`translate(${W / 2} ${H / 2}) rotate(${r}) scale(${z}) translate(${-x} ${-y})`}>{children}</g>;
};
