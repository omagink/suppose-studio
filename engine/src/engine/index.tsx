/**
 * Mini Remotion-compatible engine.
 * Same mental model as Remotion: every component is a pure function of the current frame.
 * API subset: useCurrentFrame, useVideoConfig, Sequence, interpolate, spring, Easing.
 * (Remotion itself could not be installed in this sandbox, so frames are rendered by
 *  tools/render.ts: React -> SVG string -> sharp/librsvg -> ffmpeg.)
 */
import React, { createContext, useContext } from 'react';

export type VideoConfig = { fps: number; width: number; height: number; durationInFrames: number };

const FrameCtx = createContext<number>(0);
const ConfigCtx = createContext<VideoConfig>({ fps: 30, width: 1080, height: 1920, durationInFrames: 1 });

export const useCurrentFrame = () => useContext(FrameCtx);
export const useVideoConfig = () => useContext(ConfigCtx);

export const FrameProvider: React.FC<{ frame: number; config: VideoConfig; children: React.ReactNode }> = ({ frame, config, children }) => (
  <ConfigCtx.Provider value={config}>
    <FrameCtx.Provider value={frame}>{children}</FrameCtx.Provider>
  </ConfigCtx.Provider>
);

/** Shifts time: children see frame 0 at `from`. Renders nothing outside [from, from+duration). */
export const Sequence: React.FC<{ from?: number; durationInFrames?: number; children: React.ReactNode }> = ({ from = 0, durationInFrames = Infinity, children }) => {
  const f = useCurrentFrame();
  const local = f - from;
  if (local < 0 || local >= durationInFrames) return null;
  return <FrameCtx.Provider value={local}>{children}</FrameCtx.Provider>;
};

/** Children see a fixed frame. */
export const Freeze: React.FC<{ frame: number; children: React.ReactNode }> = ({ frame, children }) => (
  <FrameCtx.Provider value={frame}>{children}</FrameCtx.Provider>
);

// ---------- math ----------
export const clamp = (v: number, a = 0, b = 1) => Math.min(b, Math.max(a, v));
export const lerp = (a: number, b: number, t: number) => a + (b - a) * t;
export const rad = (d: number) => (d * Math.PI) / 180;

export const Easing = {
  linear: (t: number) => t,
  in: (t: number) => t * t * t,
  out: (t: number) => 1 - Math.pow(1 - t, 3),
  inOut: (t: number) => (t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2),
  quadOut: (t: number) => 1 - (1 - t) * (1 - t),
  quadInOut: (t: number) => (t < 0.5 ? 2 * t * t : 1 - Math.pow(-2 * t + 2, 2) / 2),
  back: (t: number) => { const c1 = 1.70158, c3 = c1 + 1; return 1 + c3 * Math.pow(t - 1, 3) + c1 * Math.pow(t - 1, 2); },
  elastic: (t: number) => (t === 0 ? 0 : t === 1 ? 1 : Math.pow(2, -10 * t) * Math.sin((t * 10 - 0.75) * ((2 * Math.PI) / 3)) + 1),
  bounce: (t: number) => {
    const n1 = 7.5625, d1 = 2.75;
    if (t < 1 / d1) return n1 * t * t;
    if (t < 2 / d1) return n1 * (t -= 1.5 / d1) * t + 0.75;
    if (t < 2.5 / d1) return n1 * (t -= 2.25 / d1) * t + 0.9375;
    return n1 * (t -= 2.625 / d1) * t + 0.984375;
  },
};

type InterpOpts = { easing?: (t: number) => number; extrapolateLeft?: 'clamp' | 'extend'; extrapolateRight?: 'clamp' | 'extend' };

export function interpolate(input: number, inRange: number[], outRange: number[], opts: InterpOpts = {}): number {
  const { easing = Easing.linear, extrapolateLeft = 'clamp', extrapolateRight = 'clamp' } = opts;
  const n = inRange.length;
  if (input <= inRange[0]) {
    if (extrapolateLeft === 'clamp') return outRange[0];
    const s = (outRange[1] - outRange[0]) / (inRange[1] - inRange[0]);
    return outRange[0] + (input - inRange[0]) * s;
  }
  if (input >= inRange[n - 1]) {
    if (extrapolateRight === 'clamp') return outRange[n - 1];
    const s = (outRange[n - 1] - outRange[n - 2]) / (inRange[n - 1] - inRange[n - 2]);
    return outRange[n - 1] + (input - inRange[n - 1]) * s;
  }
  let i = 0;
  while (i < n - 2 && input > inRange[i + 1]) i++;
  const t = easing((input - inRange[i]) / (inRange[i + 1] - inRange[i]));
  return outRange[i] + (outRange[i + 1] - outRange[i]) * t;
}

/** Closed-form damped spring 0 -> 1 (like Remotion's spring()). */
export function spring({ frame, fps, delay = 0, config = {} }: { frame: number; fps: number; delay?: number; config?: { damping?: number; stiffness?: number; mass?: number } }): number {
  const { damping = 10, stiffness = 100, mass = 1 } = config;
  const t = Math.max(0, frame - delay) / fps;
  if (t <= 0) return 0;
  const w0 = Math.sqrt(stiffness / mass);
  const z = damping / (2 * Math.sqrt(stiffness * mass));
  if (z < 1) {
    const wd = w0 * Math.sqrt(1 - z * z);
    return 1 - Math.exp(-z * w0 * t) * (Math.cos(wd * t) + ((z * w0) / wd) * Math.sin(wd * t));
  }
  return 1 - Math.exp(-w0 * t) * (1 + w0 * t);
}

/** Deterministic pseudo-random in [0,1) from an integer seed. */
export const rand = (seed: number) => {
  const x = Math.sin(seed * 127.1 + 311.7) * 43758.5453123;
  return x - Math.floor(x);
};

/** Cheap smooth noise in [-1,1]. */
export const noise1 = (t: number, seed = 0) => {
  const i = Math.floor(t), f = t - i;
  const a = rand(i + seed * 17) * 2 - 1, b = rand(i + 1 + seed * 17) * 2 - 1;
  const u = f * f * (3 - 2 * f);
  return a + (b - a) * u;
};

export const pop = (frame: number, delay = 0, fps = 30) =>
  spring({ frame, fps, delay, config: { damping: 9, stiffness: 170, mass: 0.7 } });
