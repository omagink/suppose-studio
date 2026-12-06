// Reusable animation "motions" that return partial poses. Merge with spread: {x, y, ...walk(dist)}.
import { Pose, Expr } from './Stickman';
import { rad } from '../engine';

type P = Partial<Pose>;
const STRIDE = 290; // px of root travel per full walk cycle (two steps) – keeps feet from sliding

/** Walk cycle driven by distance travelled so feet match the ground. */
export const walk = (distance: number, vigor = 1): P => {
  const ph = (distance / STRIDE) * Math.PI * 2;
  const s = Math.sin(ph), c = Math.cos(ph);
  const A = 30 * vigor;
  return {
    lLeg: [A * s, -48 * Math.max(0, c) * vigor], rLeg: [-A * s, -48 * Math.max(0, -c) * vigor],
    lArm: [-A * 0.95 * s, 22], rArm: [A * 0.95 * s, 22],
    lean: 3 * vigor,
  };
};
export const walkBob = (distance: number) => Math.abs(Math.cos((distance / STRIDE) * Math.PI * 2)) * -7 + 3;

export const run = (distance: number): P => {
  const ph = (distance / 330) * Math.PI * 2;
  const s = Math.sin(ph), c = Math.cos(ph);
  return {
    lLeg: [48 * s, -80 * Math.max(0, c)], rLeg: [-48 * s, -80 * Math.max(0, -c)],
    lArm: [-50 * s, 80], rArm: [50 * s, 80], lean: 14,
  };
};

export const idle = (f: number): P => ({
  lArm: [5 + Math.sin(f * 0.09) * 2, 10], rArm: [-5 - Math.sin(f * 0.09) * 2, 10],
  lLeg: [3, 0], rLeg: [-3, 0], lean: Math.sin(f * 0.07) * 1.2,
});

export const point = (angle = 82): P => ({ rArm: [angle, 0] });
export const cheer = (f: number): P => ({
  lArm: [165 + Math.sin(f * 0.7) * 10, 10], rArm: [-165 - Math.sin(f * 0.7) * 10, 10], expr: 'happy' as Expr,
});
export const shrug = (): P => ({ lArm: [-48, 95], rArm: [48, -95], expr: 'deadpan' as Expr });
export const holdPhone = (): P => ({ rArm: [38, 98], lArm: [10, 20] });
export const cupMouth = (): P => ({ rArm: [150, 120], lArm: [-150, -120], lean: -4 });
export const crouchLegs = (): P => ({ lLeg: [58, -112], rLeg: [-22, -100] });

/** Arc jump height helper (0..1..0) for t in [0,1]. */
export const hop = (t: number, h = 90) => -Math.sin(Math.min(1, Math.max(0, t)) * Math.PI) * h;

/** Sit pose on a surface at hip; legs forward bent. */
export const sit = (): P => ({ lLeg: [90, -88], rLeg: [82, -80], lean: 0, lArm: [20, 40], rArm: [30, 50] });
export const hang = (): P => ({ lLeg: [22, -14], rLeg: [10, -6] });
export const lieDown = (): P => ({ rot: 90, lLeg: [4, 0], rLeg: [-4, 0], lArm: [6, 10], rArm: [-8, 10], headRot: -90, lean: 0 });
export const deg2rad = rad;
