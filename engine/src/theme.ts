// Shared visual identity: flat colors, one ink color, one display font.
export const W = 1080;
export const H = 1920;
export const FPS = 30;

export const INK = '#1b1b2f';
export const SKIN = '#fffdf6';
export const SCARF = '#ff4d5e';
export const FONT = "'Comic Relief', 'Poppins', sans-serif";
export const FONT_HEAD = "'Poppins', 'Comic Relief', sans-serif";

export const C = {
  skyDayTop: '#69c9ff', skyDayBot: '#d9f4ff',
  skyDuskTop: '#5b4b9a', skyDuskMid: '#ff8a65', skyDuskBot: '#ffd48a',
  skyNightTop: '#070b24', skyNightBot: '#2a3470',
  road: '#444a63', roadLine: '#f4e9b1', sidewalk: '#c9cbe0', grass: '#6ccf80', grassDark: '#3fa860',
  coral: '#ff7e67', yellow: '#ffd166', teal: '#1fc8a0', blue: '#3a9bdc', lav: '#9d8cff', cream: '#f6efe0', pink: '#ff8fb8',
  windowLit: '#ffe27a', windowDark: '#2b3350', white: '#ffffff',
  leaf: '#4bbf6b', leafDark: '#2e9a52', wood: '#a8734a', red: '#ff4d5e', orange: '#ff9f43',
};

export type Shade = { day: number; dusk: number; night: number };
