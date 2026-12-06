/** Character variants: skin tone, hair style/colour, clothes, face accessories, build. Use via pose.who */
export type Hair = 'tuft' | 'spiky' | 'bob' | 'long' | 'ponytail' | 'bun' | 'afro' | 'bald' | 'side' | 'curly' | 'mohawk' | 'pigtails';
export type Look = {
  skin?: string; hair?: Hair; hc?: string; scarf?: string | null; shirt?: string; dress?: string; pants?: string;
  lash?: boolean; glasses?: boolean; stache?: boolean; beard?: boolean; wide?: number; cheeks?: boolean; tie?: string;
};
const T = { fair: '#fffdf6', peach: '#ffe3cf', tan: '#f1c9a5', brown: '#c68f64', deep: '#8a5a3b', dark: '#5e3b27' };
export const LOOKS: Record<string, Look> = {
  hero: { hair: 'tuft' },
  // staff / adults
  guard: { skin: T.brown, hair: 'bald', stache: true, scarf: null, shirt: '#2b3a67', wide: 1.35 },
  cashier: { skin: T.tan, hair: 'bob', hc: '#3a2a1f', lash: true, scarf: null, shirt: '#e0577a' },
  boss: { skin: T.peach, hair: 'side', hc: '#444', scarf: null, shirt: '#3d3d56', tie: '#ff4d5e', glasses: true },
  boss_f: { skin: T.tan, hair: 'bun', hc: '#8a8a95', lash: true, scarf: null, dress: '#3d3d56', glasses: true },
  mannequin: { skin: '#e9e2d0', hair: 'bald', scarf: null, shirt: '#d4a017' },
  date_f: { skin: T.deep, hair: 'afro', hc: '#1f1410', lash: true, scarf: null, dress: '#7b5cff' },
  date_m: { skin: T.tan, hair: 'side', hc: '#2a1d14', scarf: null, shirt: '#4a8f6a', stache: false },
  rich1: { skin: T.peach, hair: 'side', hc: '#cfcfd6', scarf: null, shirt: '#1b1b2f', stache: true, wide: 1.3 },
  rich2: { skin: T.tan, hair: 'bald', scarf: null, shirt: '#7a1f2b', stache: true, wide: 1.45 },
  rich3: { skin: T.brown, hair: 'long', hc: '#e8c36a', lash: true, scarf: null, dress: '#ffd84d' },
  teacher: { skin: T.peach, hair: 'bun', hc: '#6b4a3a', lash: true, scarf: null, dress: '#4a8f6a', glasses: true },
  mom: { skin: T.tan, hair: 'ponytail', hc: '#7b4a2d', lash: true, scarf: null, dress: '#ff9aa8' },
  dad: { skin: T.peach, hair: 'side', hc: '#4a3a2a', scarf: null, shirt: '#3b82f6', stache: true, wide: 1.2 },
  grandpa: { skin: T.peach, hair: 'side', hc: '#e6e6ea', scarf: null, shirt: '#a0674a', beard: true, glasses: true, wide: 1.15 },
  grandma: { skin: T.tan, hair: 'bun', hc: '#e6e6ea', lash: true, scarf: null, dress: '#b58cff', glasses: true },
  friend_f: { skin: T.brown, hair: 'pigtails', hc: '#2a1d14', lash: true, scarf: null, dress: '#5ab8e0' },
  friend_m: { skin: T.deep, hair: 'curly', hc: '#1f1410', scarf: '#ffd84d', shirt: '#ff8f3a' },
  greg: { skin: T.peach, hair: 'mohawk', hc: '#ff7b3a', scarf: null, shirt: '#444', glasses: true, wide: 1.1 },
  crush: { skin: T.tan, hair: 'long', hc: '#3a2a1f', lash: true, scarf: null, dress: '#ff6b8a' },
  thief: { skin: T.fair, hair: 'bald', scarf: '#222', shirt: '#2a2a2a' },
  hero_old: { hair: 'side', hc: '#e6e6ea', beard: true },
  // crowd pool
  c1: { skin: T.peach, hair: 'spiky', hc: '#8a5a2b', scarf: '#3b82f6', shirt: '#7be3a8' },
  c2: { skin: T.deep, hair: 'bob', hc: '#1f1410', lash: true, scarf: null, dress: '#ffb86b' },
  c3: { skin: T.tan, hair: 'mohawk', hc: '#5a3ad0', scarf: null, shirt: '#ff6b8a' },
  c4: { skin: T.brown, hair: 'afro', hc: '#2a1d14', scarf: null, shirt: '#5ab8e0', wide: 1.15 },
  c5: { skin: T.fair, hair: 'ponytail', hc: '#c9772b', lash: true, scarf: null, dress: '#7be3a8' },
  c6: { skin: T.dark, hair: 'bald', scarf: '#ffe14d', shirt: '#7a1f2b', stache: true, wide: 1.2 },
  c7: { skin: T.peach, hair: 'long', hc: '#1f1410', lash: true, scarf: null, dress: '#e0577a' },
  c8: { skin: T.tan, hair: 'curly', hc: '#6b4a3a', scarf: null, shirt: '#ffd84d', glasses: true },
};
export const CROWD = ['c1', 'c2', 'c3', 'c4', 'c5', 'c6', 'c7', 'c8'];
export { T as SKINS };
