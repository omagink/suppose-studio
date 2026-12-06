// 2.5D TEST (Zack-D-style look): shaded rounded character, layered room with parallax, constantly moving camera,
// zoom punches on key words. All art is original (no real logos / brands).
import React from 'react';
import { useCurrentFrame, Easing, pop, clamp, interpolate, noise1 } from '../engine';
import { INK, FONT, FONT_HEAD } from '../theme';
import type { ShotProps } from '../types';
import { Camera, camAt } from '../components/Camera';
import type { CamKey } from '../components/Camera';
import { wf } from './common';

const lerp = (a: number, b: number, t: number) => a + (b - a) * t;
const rnd = (n: number) => { const x = Math.sin(n * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };

const Defs: React.FC = () => (
  <defs>
    <linearGradient id="zWall" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#ffe9cf" /><stop offset="1" stopColor="#ffc194" /></linearGradient>
    <linearGradient id="zFloor" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#b98250" /><stop offset="1" stopColor="#7a4b26" /></linearGradient>
    <linearGradient id="zWood" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stopColor="#9a6637" /><stop offset="0.5" stopColor="#b8814c" /><stop offset="1" stopColor="#7a4b26" /></linearGradient>
    <radialGradient id="zSkin" cx="0.36" cy="0.3" r="0.9"><stop offset="0" stopColor="#ffdcbc" /><stop offset="0.55" stopColor="#f0b087" /><stop offset="1" stopColor="#c98258" /></radialGradient>
    <linearGradient id="zSkinL" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stopColor="#f6c39c" /><stop offset="1" stopColor="#cf8a60" /></linearGradient>
    <linearGradient id="zShirt" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stopColor="#62dccf" /><stop offset="0.55" stopColor="#2fb3a6" /><stop offset="1" stopColor="#1b7f78" /></linearGradient>
    <linearGradient id="zBlanket" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#8f80ff" /><stop offset="1" stopColor="#4b3fc9" /></linearGradient>
    <linearGradient id="zPillow" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stopColor="#ffffff" /><stop offset="1" stopColor="#d9d3ee" /></linearGradient>
    <linearGradient id="zHair" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stopColor="#7a4f33" /><stop offset="1" stopColor="#2b190e" /></linearGradient>
    <linearGradient id="zSky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#8fd3ff" /><stop offset="1" stopColor="#ffe9c2" /></linearGradient>
    <linearGradient id="zMoney" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stopColor="#8be6a0" /><stop offset="1" stopColor="#3aa660" /></linearGradient>
    <linearGradient id="zCard" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#35e08a" /><stop offset="1" stopColor="#12945a" /></linearGradient>
    <linearGradient id="zScreen" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#14284f" /><stop offset="1" stopColor="#0a1530" /></linearGradient>
    <linearGradient id="zLamp" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stopColor="#ffe9a6" /><stop offset="1" stopColor="#f2b84b" /></linearGradient>
    <radialGradient id="zGlow" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stopColor="#c9ecff" stopOpacity="0.75" /><stop offset="1" stopColor="#c9ecff" stopOpacity="0" /></radialGradient>
    <radialGradient id="zSun" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stopColor="#fff6c8" stopOpacity="1" /><stop offset="1" stopColor="#ffe28a" stopOpacity="0" /></radialGradient>
    <linearGradient id="zBeam" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stopColor="#fff3c4" stopOpacity="0.5" /><stop offset="1" stopColor="#fff3c4" stopOpacity="0" /></linearGradient>
    <filter id="zBlur" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="9" /></filter>
    <filter id="zBlur2" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="3.5" /></filter>
  </defs>
);

/* ------------------------------------------------------------------ room (world coords, bed centred on x=540) */
const Room: React.FC<{ f: number; far: (k: number) => string }> = ({ f, far }) => (
  <g>
    {/* wall + floor */}
    <rect x={-400} y={-500} width={1880} height={1700} fill="url(#zWall)" />
    <rect x={-400} y={1170} width={1880} height={26} fill="#e8a679" />
    <polygon points="-400,1196 1480,1196 1480,2500 -400,2500" fill="url(#zFloor)" />
    {Array.from({ length: 17 }, (_, k) => k - 8).map((k) => (
      <line key={k} x1={540 + k * 120} y1={1196} x2={540 + k * 420} y2={2500} stroke="#5f3a1c" strokeWidth={4} opacity={0.35} />
    ))}
    {[1260, 1340, 1450, 1600, 1800].map((y, i) => <line key={i} x1={-400} y1={y} x2={1480} y2={y} stroke="#5f3a1c" strokeWidth={3} opacity={0.18} />)}
    {/* wall shading near the floor and top */}
    <rect x={-400} y={-500} width={1880} height={900} fill="#ffb27a" opacity={0.12} />

    {/* window with far city layer (parallax) */}
    <g>
      <clipPath id="zWin"><rect x={70} y={420} width={230} height={380} rx={14} /></clipPath>
      <rect x={52} y={402} width={266} height={416} rx={22} fill="#fff6e8" />
      <g clipPath="url(#zWin)">
        <rect x={60} y={410} width={250} height={400} fill="url(#zSky)" />
        <circle cx={230} cy={520} r={90} fill="url(#zSun)" />
        <g transform={far(0.28)}>
          {[0, 1, 2, 3, 4, 5, 6].map((i) => <rect key={i} x={30 + i * 48} y={650 - (i * 53 % 90)} width={40} height={300} fill="#a89cc8" opacity={0.85} />)}
        </g>
        <g transform={far(0.14)}>
          {[0, 1, 2, 3, 4].map((i) => <rect key={i} x={40 + i * 66} y={700 - (i * 37 % 60)} width={56} height={300} fill="#7e72ab" />)}
        </g>
      </g>
      <line x1={185} y1={410} x2={185} y2={810} stroke="#fff6e8" strokeWidth={12} /><line x1={60} y1={600} x2={310} y2={600} stroke="#fff6e8" strokeWidth={12} />
      <rect x={52} y={402} width={266} height={416} rx={22} fill="none" stroke="#d9a77c" strokeWidth={8} />
      <path d="M 30 380 Q 60 600 40 830 L 112 830 Q 110 600 120 380 Z" fill="#ff8fa3" opacity={0.95} />
      <path d="M 336 380 Q 300 600 320 830 L 252 830 Q 258 600 246 380 Z" fill="#ff8fa3" opacity={0.95} />
      <path d="M 60 400 Q 70 600 62 826" stroke="#e86a84" strokeWidth={6} fill="none" /><path d="M 322 400 Q 312 600 318 826" stroke="#e86a84" strokeWidth={6} fill="none" />
    </g>
    {/* morning light beam */}
    <polygon points="300,430 300,800 760,1180 560,1180" fill="url(#zBeam)" opacity={0.7 + 0.15 * Math.sin(f * 0.07)} />

    {/* poster (original art) */}
    <g transform={far(0.06)}>
      <rect x={770} y={430} width={230} height={260} rx={12} fill="#fffaf0" stroke="#c9946a" strokeWidth={8} />
      <rect x={790} y={450} width={190} height={220} rx={6} fill="#7be0d0" />
      <circle cx={885} cy={540} r={42} fill="#ffe14d" />
      <polygon points="790,670 850,570 900,640 935,590 980,670" fill="#2d9d78" />
    </g>

    {/* left nightstand + lamp + clock */}
    <g>
      <rect x={34} y={1090} width={170} height={210} rx={14} fill="url(#zWood)" />
      <rect x={34} y={1078} width={170} height={26} rx={10} fill="#c48b55" />
      <rect x={52} y={1130} width={134} height={62} rx={8} fill="#8a5a33" opacity={0.7} /><circle cx={119} cy={1161} r={7} fill="#ffe0a6" />
      <ellipse cx={80} cy={1078} rx={44} ry={9} fill="#000" opacity={0.18} />
      <rect x={72} y={980} width={14} height={96} fill="#7a4b26" />
      <polygon points="30,982 128,982 112,900 46,900" fill="url(#zLamp)" />
      <ellipse cx={80} cy={900} rx={34} ry={8} fill="#ffeab8" />
      <rect x={118} y={1032} width={78} height={46} rx={10} fill="#2b2f4a" />
      <text x={157} y={1066} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={30} fill="#ff4a4a">7:00</text>
    </g>

    {/* right plant */}
    <g>
      <ellipse cx={965} cy={1292} rx={72} ry={12} fill="#000" opacity={0.2} />
      <path d="M 905 1180 L 1025 1180 L 1005 1290 L 925 1290 Z" fill="#e0775a" />
      <rect x={898} y={1168} width={134} height={22} rx={8} fill="#ef8a6c" />
      {[[-60, -150, -28], [-20, -210, -8], [24, -180, 14], [62, -130, 32], [-40, -100, -50]].map(([dx, dy, rot], i) => (
        <g key={i} transform={`translate(965 1170) rotate(${rot})`}><ellipse cx={dx * 0.3} cy={dy * 0.55} rx={26} ry={Math.abs(dy) * 0.55} fill={i % 2 ? '#3fbf7a' : '#2a9a5e'} /></g>
      ))}
    </g>

    {/* bed: frame, headboard, pillows, mattress */}
    <g>
      <rect x={250} y={640} width={580} height={500} rx={40} fill="url(#zWood)" />
      <rect x={282} y={676} width={516} height={420} rx={26} fill="#a87245" opacity={0.65} />
      <rect x={250} y={640} width={580} height={30} rx={14} fill="#c48b55" />
      <rect x={300} y={780} width={220} height={170} rx={60} fill="url(#zPillow)" />
      <rect x={560} y={780} width={220} height={170} rx={60} fill="url(#zPillow)" />
      <ellipse cx={540} cy={1306} rx={400} ry={22} fill="#000" opacity={0.22} />
      <rect x={214} y={1096} width={652} height={220} rx={26} fill="#efe7da" />
      <rect x={206} y={1276} width={668} height={52} rx={16} fill="url(#zWood)" />
      <rect x={226} y={1326} width={34} height={64} rx={8} fill="#7a4b26" /><rect x={820} y={1326} width={34} height={64} rx={8} fill="#7a4b26" />
    </g>
  </g>
);

/* ------------------------------------------------------------------ phone */
const Phone: React.FC<{ f: number; thumb?: number; btn?: boolean }> = ({ f, thumb = 0, btn }) => (
  <g>
    <circle cx={0} cy={0} r={170} fill="url(#zGlow)" opacity={0.85 + 0.15 * Math.sin(f * 0.3)} />
    <rect x={-60} y={-106} width={120} height={212} rx={22} fill="#2a2f4d" stroke="#0f1226" strokeWidth={4} />
    <rect x={-54} y={-100} width={108} height={200} rx={17} fill="url(#zScreen)" />
    <rect x={-14} y={-95} width={28} height={7} rx={3.5} fill="#05070f" />
    <text x={0} y={-66} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={700} fontSize={9.5} fill="#8fb4ff" letterSpacing={1.4}>BALANCE</text>
    <text x={0} y={-40} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={16} fill="#5dffb0">$10,000,000</text>
    <polyline points="-40,26 -26,10 -14,18 0,-2 14,6 28,-14 40,-22" fill="none" stroke="#5dffb0" strokeWidth={3.5} strokeLinecap="round" strokeLinejoin="round" />
    <rect x={-42} y={-18} width={84} height={1.5} fill="#2c4a86" /><rect x={-42} y={40} width={84} height={1.5} fill="#2c4a86" />
    <rect x={-40} y={54} width={80} height={30} rx={15} fill={btn ? '#ff3b4e' : '#2fd47f'} transform={`scale(${btn ? 1 + 0.06 * Math.sin(f * 0.7) : 1})`} />
    <text x={0} y={74} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={14} fill="#fff">{btn ? 'SEND' : 'OK'}</text>
  </g>
);

/* ------------------------------------------------------------------ hero (local origin = shoulder line, centred) */
const Limb: React.FC<{ a: [number, number]; b: [number, number]; w: number; base: string; dark: string; light: string }> = ({ a, b, w, base, dark, light }) => (
  <g strokeLinecap="round" fill="none">
    <line x1={a[0]} y1={a[1]} x2={b[0]} y2={b[1]} stroke={dark} strokeWidth={w + 6} />
    <line x1={a[0]} y1={a[1]} x2={b[0]} y2={b[1]} stroke={base} strokeWidth={w} />
    <line x1={a[0] - 6} y1={a[1] - 4} x2={b[0] - 6} y2={b[1] - 4} stroke={light} strokeWidth={w * 0.28} opacity={0.55} />
  </g>
);

type Mood = { open: number; shock: number; look: [number, number]; sweat: number; tremble: number; headTilt: number };
const Hero: React.FC<{ f: number; m: Mood; thumb: number }> = ({ f, m, thumb }) => {
  const breathe = 1 + 0.012 * Math.sin(f * 0.11);
  const blink = (f % 52) < 3 && m.shock < 0.5 ? 0.12 : 1;
  const open = clamp(m.open * blink, 0, 1.2);
  const eyeRy = lerp(3, 31, clamp(open, 0, 1)) + (open > 1 ? (open - 1) * 20 : 0);
  const pr = lerp(7, 4.6, m.shock);
  const tx = m.tremble * Math.sin(f * 1.9), ty = m.tremble * Math.cos(f * 2.3);
  const eyes = [-1, 1].map((sgn) => {
    const cx = sgn * 37, cy = -128;
    return (
      <g key={sgn}>
        <clipPath id={`zEye${sgn}`}><ellipse cx={cx} cy={cy} rx={25} ry={Math.max(1, eyeRy)} /></clipPath>
        <ellipse cx={cx} cy={cy} rx={25} ry={Math.max(1, eyeRy)} fill="#fffdf8" />
        <g clipPath={`url(#zEye${sgn})`}>
          <circle cx={cx + m.look[0]} cy={cy + m.look[1]} r={15} fill="#7a4a24" />
          <circle cx={cx + m.look[0]} cy={cy + m.look[1]} r={pr} fill="#1a0f0a" />
          <circle cx={cx + m.look[0] - 5} cy={cy + m.look[1] - 6} r={4} fill="#fff" />
          <ellipse cx={cx} cy={cy - eyeRy + 4} rx={26} ry={9} fill="#000" opacity={0.12} />
        </g>
        <path d={`M ${cx - 26} ${cy} Q ${cx} ${cy - eyeRy * 1.08 - 3} ${cx + 26} ${cy}`} fill="none" stroke="#2b190e" strokeWidth={5} strokeLinecap="round" />
        {open < 0.5 && <path d={`M ${cx - 24} ${cy + 1} Q ${cx} ${cy + 9} ${cx + 24} ${cy + 1}`} fill="none" stroke="#2b190e" strokeWidth={4.5} strokeLinecap="round" />}
      </g>
    );
  });
  const browY = lerp(-176, -200, m.shock) - (1 - clamp(open, 0, 1)) * -4;
  const browTilt = lerp(8, -4, m.shock);
  const mouthOpen = m.shock;
  return (
    <g transform={`scale(1 ${breathe})`}>
      {/* torso */}
      <path d="M -108 14 Q -110 -10 -78 -14 L 78 -14 Q 110 -10 108 14 L 98 300 L -98 300 Z" fill="url(#zShirt)" />
      <path d="M -108 14 Q -110 -10 -78 -14 L -70 -14 Q -92 40 -88 300 L -98 300 Z" fill="#fff" opacity={0.12} />
      <path d="M -40 120 Q 0 140 40 120" fill="none" stroke="#1b7f78" strokeWidth={5} opacity={0.35} strokeLinecap="round" />
      <path d="M -60 200 Q 0 222 60 200" fill="none" stroke="#1b7f78" strokeWidth={5} opacity={0.3} strokeLinecap="round" />
      {/* neck */}
      <rect x={-27} y={-62} width={54} height={56} rx={22} fill="url(#zSkinL)" />
      <path d="M -44 -14 Q 0 22 44 -14 Q 0 -4 -44 -14 Z" fill="#1b7f78" opacity={0.55} />
      <ellipse cx={0} cy={-34} rx={34} ry={16} fill="#8a4a2c" opacity={0.28} />

      {/* head group */}
      <g transform={`rotate(${m.headTilt} 0 -40) translate(${tx * 0.5} ${ty * 0.5})`}>
        <ellipse cx={0} cy={-132} rx={98} ry={102} fill="#2b190e" />
        <circle cx={-92} cy={-122} r={17} fill="url(#zSkinL)" /><circle cx={92} cy={-122} r={17} fill="url(#zSkinL)" />
        <circle cx={-92} cy={-122} r={8} fill="#c98258" opacity={0.6} /><circle cx={92} cy={-122} r={8} fill="#c98258" opacity={0.6} />
        <circle cx={0} cy={-130} r={92} fill="url(#zSkin)" />
        <circle cx={0} cy={-130} r={92} fill="url(#zGlow)" opacity={0.5} />
        {/* cheeks, nose */}
        <circle cx={-58} cy={-84} r={17} fill="#ff7a8a" opacity={0.28} /><circle cx={58} cy={-84} r={17} fill="#ff7a8a" opacity={0.28} />
        <ellipse cx={6} cy={-100} rx={12} ry={9} fill="#b66a45" opacity={0.45} /><ellipse cx={2} cy={-106} rx={6} ry={4} fill="#fff" opacity={0.35} />
        {eyes}
        {/* brows */}
        <path d={`M -62 ${browY + browTilt} Q -38 ${browY - 12} -12 ${browY - browTilt * 0.4}`} fill="none" stroke="#2b190e" strokeWidth={10} strokeLinecap="round" />
        <path d={`M 62 ${browY + browTilt} Q 38 ${browY - 12} 12 ${browY - browTilt * 0.4}`} fill="none" stroke="#2b190e" strokeWidth={10} strokeLinecap="round" />
        {/* mouth */}
        {mouthOpen < 0.15 ? (
          <path d="M -22 -62 Q 0 -52 22 -62" fill="none" stroke="#7a3a2a" strokeWidth={6} strokeLinecap="round" />
        ) : (
          <g>
            <ellipse cx={0} cy={-58} rx={lerp(14, 24, mouthOpen)} ry={lerp(8, 30, mouthOpen)} fill="#5a1b22" />
            <rect x={-14} y={-58 - lerp(8, 30, mouthOpen)} width={28} height={9} rx={3} fill="#fff" />
            <ellipse cx={0} cy={-46} rx={13} ry={7} fill="#ff6f86" />
          </g>
        )}
        {/* hair */}
        <path d="M -98 -118 C -108 -204 -60 -236 -30 -222 L -24 -262 L 6 -224 L 30 -266 L 44 -220 L 78 -246 L 72 -208 C 106 -192 108 -150 98 -112 C 88 -150 66 -176 34 -172 C 4 -190 -56 -178 -98 -118 Z" fill="url(#zHair)" />
        <path d="M -70 -190 Q -40 -214 -10 -204" fill="none" stroke="#b0805a" strokeWidth={7} strokeLinecap="round" opacity={0.7} />
        <path d="M 20 -204 Q 50 -214 70 -196" fill="none" stroke="#b0805a" strokeWidth={6} strokeLinecap="round" opacity={0.55} />
        {/* sweat */}
        {m.sweat > 0 && (
          <g transform={`translate(${96} ${-196 + ((f * 2.6) % 60) * m.sweat})`} opacity={m.sweat}>
            <path d="M 0 -20 Q 14 4 0 14 Q -14 4 0 -20 Z" fill="#9fdcff" stroke="#4aa8e8" strokeWidth={3} />
          </g>
        )}
      </g>
    </g>
  );
};

/** world-space bed scene with hero, blanket, arms, phone */
const Scene: React.FC<{ f: number; m: Mood; far: (k: number) => string; btn?: boolean; thumbShake?: number }> = ({ f, m, far, btn, thumbShake = 0 }) => {
  const th = thumbShake * Math.sin(f * 2.2);
  return (
    <g>
      <Defs />
      <Room f={f} far={far} />
      <g transform="translate(540 900)">
        <Hero f={f} m={m} thumb={th} />
        {/* blanket (covers lower torso) */}
        <path d="M -330 196 Q -230 150 -110 172 Q 0 186 110 172 Q 230 150 330 196 L 336 392 L -336 392 Z" fill="url(#zBlanket)" />
        <path d="M -330 196 Q -230 150 -110 172 Q 0 186 110 172 Q 230 150 330 196 L 330 232 Q 230 190 110 210 Q 0 224 -110 210 Q -230 190 -330 232 Z" fill="#fff" opacity={0.92} />
        <path d="M -250 300 Q -120 270 -60 330" fill="none" stroke="#fff" strokeWidth={8} opacity={0.18} strokeLinecap="round" />
        <path d="M 60 320 Q 160 280 260 330" fill="none" stroke="#fff" strokeWidth={8} opacity={0.18} strokeLinecap="round" />
        <path d="M -300 350 Q -150 330 0 360 Q 150 330 300 350" fill="none" stroke="#2f2790" strokeWidth={8} opacity={0.3} strokeLinecap="round" />
        {/* left (viewer) arm resting on blanket */}
        <Limb a={[-96, 22]} b={[-150, 150]} w={44} base="#38bcae" dark="#1b7f78" light="#9ff3e8" />
        <Limb a={[-150, 150]} b={[-112, 212]} w={34} base="#f0b087" dark="#c98258" light="#ffe0c6" />
        <ellipse cx={-104} cy={218} rx={27} ry={22} fill="url(#zSkin)" />
        {[-14, 0, 14].map((o) => <ellipse key={o} cx={-84 + o * 0.4} cy={228 + o} rx={13} ry={7} fill="#e29d73" />)}
        {/* right (viewer) arm raising phone */}
        <Limb a={[96, 22]} b={[142, 150]} w={44} base="#2aa89b" dark="#1b7f78" light="#9ff3e8" />
        <Limb a={[142, 150]} b={[200, 70]} w={34} base="#f0b087" dark="#c98258" light="#ffe0c6" />
        <ellipse cx={200} cy={66} rx={28} ry={36} fill="url(#zSkin)" />
        <g transform="translate(206 -4) rotate(-5)"><Phone f={f} btn={btn} /></g>
        {/* fingers wrapped on far edge + thumb on the front */}
        {[34, 54, 74].map((y) => <rect key={y} x={246} y={y - 8} width={28} height={17} rx={8.5} fill="#f0b087" stroke="#c98258" strokeWidth={2.5} />)}
        <g transform={`translate(${th * 1.2} ${th * 0.8})`}>
          <rect x={146} y={36} width={22} height={64} rx={11} fill="#f6c39c" stroke="#c98258" strokeWidth={2.5} transform="rotate(-18 157 68)" />
        </g>
      </g>
    </g>
  );
};

/* ------------------------------------------------------------------ overlays (screen space) */
const MoneyRain: React.FC<{ f: number; at: number }> = ({ f, at }) => {
  if (f < at) return null;
  return (
    <g>
      {Array.from({ length: 18 }, (_, i) => {
        const t = (f - at - Math.floor(rnd(i * 3) * 18)) ;
        if (t < 0) return null;
        const side = i % 3 === 0 ? 0.5 : i % 3 === 1 ? 0.12 : 0.88;
        const x = 1080 * (side + (rnd(i * 5 + 1) - 0.5) * 0.24);
        const sz = 0.8 + rnd(i * 7 + 2) * 0.9;
        const y = -80 + t * (16 + rnd(i * 11) * 14);
        const flip = Math.cos(t * (0.18 + rnd(i) * 0.14) + i);
        const rot = Math.sin(t * 0.07 + i * 2) * 40 + (rnd(i * 13) - 0.5) * 60;
        const big = sz > 1.35;
        return (
          <g key={i} transform={`translate(${x} ${y}) rotate(${rot}) scale(${sz} ${sz * (0.15 + Math.abs(flip) * 0.85)})`} opacity={big ? 0.9 : 1} filter={big ? 'url(#zBlur2)' : undefined}>
            <rect x={-60} y={-30} width={120} height={60} rx={8} fill="url(#zMoney)" stroke="#1f6e3e" strokeWidth={5} />
            <ellipse cx={0} cy={0} rx={24} ry={20} fill="#c9f5d4" stroke="#1f6e3e" strokeWidth={3} />
            <text y={11} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={30} fill="#1f6e3e">$</text>
          </g>
        );
      })}
    </g>
  );
};

const Fore: React.FC<{ f: number; camX: number }> = ({ f, camX }) => {
  const sh = -(camX - 540) * 0.5;
  return (
    <g>
      <g transform={`translate(${sh} 0)`} filter="url(#zBlur)" opacity={0.9}>
        <g transform={`translate(-20 1480) rotate(${-18 + Math.sin(f * 0.05) * 3})`}><ellipse cx={20} cy={-120} rx={60} ry={190} fill="#1f8a57" /></g>
        <g transform={`translate(1090 1500) rotate(${22 + Math.sin(f * 0.04) * 3})`}><ellipse cx={-10} cy={-120} rx={56} ry={200} fill="#2aa86b" /></g>
      </g>
      <g filter="url(#zBlur2)" fill="#fff">
        {Array.from({ length: 9 }, (_, i) => {
          const x = (rnd(i * 3) * 1080 + f * (0.4 + rnd(i) * 0.5) + sh * 0.6) % 1180 - 50;
          const y = 300 + rnd(i * 5 + 1) * 1000 + Math.sin(f * 0.03 + i) * 25;
          return <circle key={i} cx={x} cy={y} r={7 + rnd(i * 9) * 20} opacity={0.18 + rnd(i * 4) * 0.2} />;
        })}
      </g>
    </g>
  );
};

const Card: React.FC<{ f: number; at: number; label: string; text: string; fill?: string; border?: string; size?: number; y?: number; rot?: number }> = ({ f, at, label, text, fill = 'url(#zCard)', border = '#fff', size = 104, y = 360, rot = -3 }) => {
  if (f < at) return null;
  const p = pop(f, at);
  const w = Math.max(text.length * size * 0.64 + 90, 560);
  return (
    <g transform={`translate(540 ${y}) rotate(${rot * p}) scale(${p})`}>
      <rect x={-w / 2 + 8} y={-92 + 14} width={w} height={196} rx={44} fill="#000" opacity={0.25} />
      <rect x={-w / 2} y={-92} width={w} height={196} rx={44} fill={fill} stroke={border} strokeWidth={10} />
      <text y={-38} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={36} fill="#eafff3" letterSpacing={6} opacity={0.95}>{label}</text>
      <text y={64} textAnchor="middle" fontFamily={FONT_HEAD} fontWeight={800} fontSize={size} fill="#fff" stroke="#0b5c37" strokeWidth={9} paintOrder="stroke">{text}</text>
    </g>
  );
};

/** camera path sampled every 2 frames so punches / sway stay smooth; interpolated linearly */
const camKeys = (d: number, base: (f: number) => { x: number; y: number; z: number; r: number }, punches: { at: number; amt: number }[]): CamKey[] => {
  const ks: CamKey[] = [];
  for (let f = 0; f <= d + 2; f += 2) {
    const b = base(f);
    let z = b.z;
    for (const p of punches) { const t = f - p.at; if (t >= -2) z *= 1 + p.amt * Math.exp(-Math.max(0, t) / 7) * (t < 0 ? 0 : Math.min(1, (t + 2) / 3)); }
    ks.push({ f, x: b.x + noise1(f * 0.04, 5) * 7, y: b.y + noise1(f * 0.05, 6) * 7, z, r: b.r + noise1(f * 0.035, 7) * 0.45 });
  }
  return ks;
};
const lin = (t: number) => t;

/* ------------------------------------------------------------------ shots */
export const ZdHook1: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const wake = wf(cfg, 'wake'), ten = wf(cfg, 'ten'), mil = wf(cfg, 'million');
  const base = (g: number) => { const t = clamp(g / d); const e = Easing.inOut(t); return { x: lerp(500, 548, e), y: lerp(1010, 900, e), z: lerp(1.0, 1.32, e), r: lerp(-3.2, 2.2, e) }; };
  const keys = camKeys(d, base, [{ at: mil, amt: 0.14 }]);
  const c = camAt(keys, f, lin);
  const open = clamp(interpolate(f, [wake - 4, wake + 6, mil - 1, mil + 4], [0.12, 0.62, 0.7, 1.14], { easing: Easing.out }), 0, 1.2);
  const shock = clamp((f - mil) / 5);
  const m: Mood = { open, shock, look: [lerp(2, 11, clamp((f - wake) / 8)), lerp(4, 9, clamp((f - wake) / 8))], sweat: clamp((f - mil - 8) / 6), tremble: shock * 2.2, headTilt: lerp(6, 0, clamp(f / (wake + 4))) - shock * 4 + Math.sin(f * 0.09) * 0.8 };
  const far = (k: number) => `translate(${(c.x - 540) * k} ${(c.y - 1000) * k})`;
  return (
    <>
      <Camera keys={keys} ease={lin}><Scene f={f} m={m} far={far} /></Camera>
      <Fore f={f} camX={c.x} />
      <Card f={f} at={ten} label="YOUR BALANCE" text="$10,000,000" />
      <MoneyRain f={f} at={mil + 2} />
    </>
  );
};

export const ZdHook2: React.FC<ShotProps> = ({ d, cfg }) => {
  const f = useCurrentFrame();
  const touch = wf(cfg, 'touch');
  const base = (g: number) => { const t = clamp(g / d); const e = Easing.out(t); return { x: lerp(625, 650, e), y: lerp(840, 870, e), z: lerp(1.9, 2.3, e), r: lerp(5, -2.5, e) }; };
  const keys = camKeys(d, base, [{ at: touch, amt: 0.1 }]);
  const c = camAt(keys, f, lin);
  const m: Mood = { open: 1.18, shock: 1, look: [13, 9], sweat: 1, tremble: 3, headTilt: -2 + Math.sin(f * 0.8) * 1.4 };
  const far = (k: number) => `translate(${(c.x - 540) * k} ${(c.y - 1000) * k})`;
  return (
    <>
      <Camera keys={keys} ease={lin}><Scene f={f} m={m} far={far} btn thumbShake={2.4} /></Camera>
      <Fore f={f} camX={c.x} />
      <Card f={f} at={Math.max(2, touch - 6)} label="WHATEVER YOU DO" text="DON'T TOUCH IT" fill="#ff3b4e" border="#fff" size={78} y={330} rot={2.5} />
    </>
  );
};
