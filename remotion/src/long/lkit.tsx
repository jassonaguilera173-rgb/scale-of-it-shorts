import React from 'react';
import {interpolate, Easing} from 'remotion';
import {GOLD, DIM, FONT, ramp} from '../kit';

export {GOLD, DIM, FONT, ramp};
export const W = 1920, H = 1080;

/** 0→1 starting at second a over d seconds. */
export const on = (t: number, a: number, d = 0.5) => ramp(t, a, a + d);
/** visible between a and b with fades. */
export const win = (t: number, a: number, b: number, f = 0.4) => Math.max(0, Math.min(on(t, a, f), 1 - on(t, b - f, f)));
const mono = (ts: number[]) => ts.reduce<number[]>((o, x, i) => [...o, i ? Math.max(x, o[i - 1] + 0.01) : x], []);
export const lerp = (t: number, ts: number[], vs: number[]) =>
  interpolate(t, mono(ts), vs, {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: Easing.inOut(Easing.cubic)});
/** interpolate in log space: for zooms. */
export const loglerp = (t: number, ts: number[], vs: number[]) => Math.exp(lerp(t, ts, vs.map(Math.log)));
export const fmt = (n: number) => Math.round(n).toLocaleString('en-US');

export const rng = (seed: number) => () => {
  seed |= 0; seed = (seed + 0x6d2b79f5) | 0;
  let x = Math.imul(seed ^ (seed >>> 15), 1 | seed);
  x = (x + Math.imul(x ^ (x >>> 7), 61 | x)) ^ x;
  return ((x ^ (x >>> 14)) >>> 0) / 4294967296;
};

export const Abs: React.FC<{x: number; y: number; o?: number; children: React.ReactNode; anchor?: 'c' | 'l' | 'r'; style?: React.CSSProperties}> = ({x, y, o = 1, children, anchor = 'c', style}) => (
  <div style={{position: 'absolute', left: x, top: y, opacity: o, transform: `translate(${anchor === 'c' ? '-50%' : anchor === 'r' ? '-100%' : '0'}, -50%)`, textAlign: anchor === 'c' ? 'center' : anchor === 'r' ? 'right' : 'left', whiteSpace: 'nowrap', fontFamily: FONT, ...style}}>{children}</div>
);
export const Txt: React.FC<{s?: number; c?: string; w?: number; children: React.ReactNode}> = ({s = 40, c = 'white', w = 700, children}) => (
  <div style={{fontSize: s, color: c, fontWeight: w, lineHeight: 1.15, textShadow: '0 2px 12px rgba(0,0,0,0.8)'}}>{children}</div>
);

const PLANET: Record<string, string> = {
  earth: 'radial-gradient(circle at 35% 30%, #8fd0ff 0%, #2a6fd1 40%, #123a86 75%, #061633 100%)',
  moon: 'radial-gradient(circle at 35% 30%, #f2f2f2, #a9a9a9 55%, #4b4b4b)',
  mercury: 'radial-gradient(circle at 35% 30%, #d9cfc6, #8f837a 60%, #3d3631)',
  venus: 'radial-gradient(circle at 35% 30%, #fff1c9, #e3b867 55%, #7a5320)',
  mars: 'radial-gradient(circle at 35% 30%, #ffb08a, #d0603a 55%, #6b2410)',
  jupiter: 'radial-gradient(circle at 35% 30%, rgba(255,255,255,0.35), rgba(0,0,0,0) 45%, rgba(0,0,0,0.55) 100%), repeating-linear-gradient(180deg, #e9d3b0 0 7%, #c98f5a 7% 11%, #f1e2c6 11% 17%, #b8794a 17% 20%)',
  saturn: 'radial-gradient(circle at 35% 30%, rgba(255,255,255,0.3), rgba(0,0,0,0) 45%, rgba(0,0,0,0.55) 100%), repeating-linear-gradient(180deg, #f3e1b5 0 9%, #d9b97a 9% 13%)',
  uranus: 'radial-gradient(circle at 35% 30%, #e6fffd, #8fe0e6 55%, #2f7d86)',
  neptune: 'radial-gradient(circle at 35% 30%, #b3c6ff, #4a6fe3 55%, #172a7a)',
  pluto: 'radial-gradient(circle at 35% 30%, #f5e6d3, #c9a98a 55%, #5c4634)',
  sun: 'radial-gradient(circle, #fffbe0 0%, #ffd84d 45%, #ff9f1a 100%)',
};
export const Planet: React.FC<{x: number; y: number; d: number; kind: string; o?: number; glow?: boolean}> = ({x, y, d, kind, o = 1, glow}) => (
  <div style={{position: 'absolute', left: x - d / 2, top: y - d / 2, width: d, height: d, borderRadius: '50%', background: PLANET[kind] ?? kind, opacity: o,
    boxShadow: glow || kind === 'sun' ? `0 0 ${d * 0.25 + 10}px ${d * 0.06 + 4}px rgba(255,190,40,0.45)` : kind === 'earth' ? `0 0 ${d * 0.05 + 2}px ${d * 0.02 + 1}px rgba(120,190,255,0.5)` : 'none'}} />
);
export const Star: React.FC<{x: number; y: number; d: number; color: string; o?: number}> = ({x, y, d, color, o = 1}) => (
  <div style={{position: 'absolute', left: x - d / 2, top: y - d / 2, width: d, height: d, borderRadius: '50%', opacity: o,
    background: `radial-gradient(circle, #ffffff 0%, ${color} 55%, ${color} 100%)`, boxShadow: `0 0 ${d * 0.15 + 12}px ${d * 0.04 + 4}px ${color}88`}} />
);

/** Horizontal dimension line with a label above. */
export const Dim: React.FC<{x1: number; x2: number; y: number; label: React.ReactNode; o?: number; c?: string; below?: boolean; s?: number}> = ({x1, x2, y, label, o = 1, c = GOLD, below, s = 40}) => (
  <div style={{position: 'absolute', left: 0, top: 0, opacity: o}}>
    <div style={{position: 'absolute', left: x1, top: y - 1.5, width: Math.max(0, x2 - x1), height: 3, background: c}} />
    <div style={{position: 'absolute', left: x1 - 1.5, top: y - 14, width: 3, height: 28, background: c}} />
    <div style={{position: 'absolute', left: x2 - 1.5, top: y - 14, width: 3, height: 28, background: c}} />
    <Abs x={(x1 + x2) / 2} y={below ? y + 40 : y - 40}><Txt s={s} c={c} w={800}>{label}</Txt></Abs>
  </div>
);

/** Pip, the channel's astronaut guide. (x, y) = feet. */
export const Pip: React.FC<{x: number; y: number; h: number; t: number; wave?: number; point?: number; o?: number; flip?: boolean; walk?: number; tilt?: number}> = ({x, y, h, t, wave = 0, point = 0, o = 1, flip, walk = 0, tilt = 0}) => {
  const bob = Math.sin(t * 2.2) * h * 0.012;
  const blink = (t % 3.3) < 0.12 ? 0.15 : 1;
  const armR = -(wave * (130 + Math.sin(t * 9) * 22)) - point * 85;
  const armL = 8 + Math.sin(t * 1.7) * 4;
  const step = Math.sin(t * 9) * 18 * walk;
  return (
    <svg viewBox="0 0 100 160" style={{position: 'absolute', left: x - (h * 100) / 160 / 2, top: y - h + bob, width: (h * 100) / 160, height: h, opacity: o, overflow: 'visible', transform: `${flip ? 'scaleX(-1)' : ''} rotate(${tilt}deg)`}}>
      <ellipse cx="50" cy="157" rx="26" ry="4" fill="rgba(0,0,0,0.35)" />
      <rect x="22" y="62" width="56" height="50" rx="10" fill="#aab3dc" />
      <g transform={`rotate(${step}, 40, 112)`}><rect x="33" y="106" width="14" height="40" rx="6" fill="#f4f6ff" /><rect x="31" y="138" width="18" height="14" rx="5" fill="#c4cbef" /></g>
      <g transform={`rotate(${-step}, 60, 112)`}><rect x="53" y="106" width="14" height="40" rx="6" fill="#f4f6ff" /><rect x="51" y="138" width="18" height="14" rx="5" fill="#c4cbef" /></g>
      <g transform={`rotate(${armL}, 28, 68)`}><rect x="15" y="64" width="14" height="40" rx="7" fill="#eef1ff" /><circle cx="22" cy="104" r="7" fill="#c4cbef" /></g>
      <rect x="27" y="58" width="46" height="60" rx="17" fill="#ffffff" />
      <rect x="40" y="76" width="20" height="13" rx="3" fill="#ffd84d" />
      <circle cx="45" cy="82.5" r="2.2" fill="#ff4d4d" /><circle cx="53" cy="82.5" r="2.2" fill="#4dd2ff" />
      <g transform={`rotate(${armR}, 72, 68)`}><rect x="71" y="64" width="14" height="40" rx="7" fill="#eef1ff" /><circle cx="78" cy="104" r="7" fill="#c4cbef" /></g>
      <line x1="50" y1="8" x2="50" y2="-4" stroke="#dfe4ff" strokeWidth="2.5" />
      <circle cx="50" cy="-6" r="4.5" fill="#ffd84d" opacity={0.7 + 0.3 * Math.sin(t * 4)} />
      <circle cx="50" cy="36" r="30" fill="#ffffff" />
      <ellipse cx="52" cy="38" rx="21" ry="16" fill="#18214a" />
      <ellipse cx="44" cy="31" rx="7" ry="3.5" fill="#ffffff" opacity="0.45" />
      <ellipse cx="46" cy="40" rx="2.8" ry={3.6 * blink} fill="#9fe8ff" />
      <ellipse cx="59" cy="40" rx="2.8" ry={3.6 * blink} fill="#9fe8ff" />
      <path d="M47 47 Q52.5 51 58 47" stroke="#9fe8ff" strokeWidth="1.8" fill="none" strokeLinecap="round" />
    </svg>
  );
};

/** A small rocket pointing right. */
export const Rocket: React.FC<{x: number; y: number; s: number; t: number; o?: number; rot?: number}> = ({x, y, s, t, o = 1, rot = 0}) => (
  <svg viewBox="0 0 120 60" style={{position: 'absolute', left: x - s / 2, top: y - s / 4, width: s, height: s / 2, opacity: o, overflow: 'visible', transform: `rotate(${rot}deg)`}}>
    <path d={`M10 30 L${-10 - 14 * Math.abs(Math.sin(t * 20))} 22 L${-4} 30 L${-10 - 14 * Math.abs(Math.cos(t * 17))} 38 Z`} fill="#ffb02e" />
    <path d="M18 18 L4 6 L8 24 Z" fill="#ff4d4d" /><path d="M18 42 L4 54 L8 36 Z" fill="#ff4d4d" />
    <path d="M8 22 Q60 6 110 30 Q60 54 8 38 Z" fill="#f4f6ff" />
    <circle cx="70" cy="30" r="8" fill="#4dd2ff" stroke="#18214a" strokeWidth="3" />
  </svg>
);

/** Voyager-style probe. */
export const Probe: React.FC<{x: number; y: number; s: number; o?: number}> = ({x, y, s, o = 1}) => (
  <svg viewBox="0 0 60 60" style={{position: 'absolute', left: x - s / 2, top: y - s / 2, width: s, height: s, opacity: o, overflow: 'visible'}}>
    <line x1="30" y1="30" x2="56" y2="10" stroke="#dfe4ff" strokeWidth="2" />
    <line x1="30" y1="30" x2="8" y2="52" stroke="#dfe4ff" strokeWidth="2" />
    <ellipse cx="26" cy="26" rx="18" ry="18" fill="#f4f6ff" transform="rotate(-30 26 26)" />
    <ellipse cx="26" cy="26" rx="12" ry="12" fill="#c4cbef" />
    <rect x="28" y="30" width="12" height="10" fill="#ffd84d" />
  </svg>
);

/** Deterministic starfield with slow drift. */
const STARS = (() => { const r = rng(7); return Array.from({length: 260}, () => ({x: r() * W, y: r() * H, s: r() * 2.2 + 0.4, p: r() * 6, d: r() * 0.6 + 0.2})); })();
export const Starfield: React.FC<{t: number; o?: number}> = ({t, o = 1}) => (
  <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0, opacity: o}}>
    {STARS.map((s, i) => <circle key={i} cx={(s.x - t * s.d * 3 + W * 10) % W} cy={s.y} r={s.s} fill="white" opacity={0.35 + 0.35 * Math.sin(t * 1.3 + s.p)} />)}
  </svg>
);

/** Spiral galaxy made of points. */
export const SPIRAL = (() => {
  const r = rng(42); const pts: {a: number; d: number; s: number; c: string}[] = [];
  for (let i = 0; i < 1400; i++) {
    const arm = i % 2; const d = Math.pow(r(), 0.7);
    const a = arm * Math.PI + d * 5.2 + (r() - 0.5) * (0.9 - d * 0.4);
    pts.push({a, d: d + (r() - 0.5) * 0.06, s: r() * 1.6 + 0.5, c: d < 0.25 ? '#ffe9b0' : r() < 0.25 ? '#ffb3d9' : '#bcd4ff'});
  }
  for (let i = 0; i < 500; i++) { const d = Math.pow(r(), 2) * 0.35; pts.push({a: r() * Math.PI * 2, d, s: r() * 1.8 + 0.6, c: '#fff1c4'}); }
  return pts;
})();
export const Galaxy: React.FC<{x: number; y: number; r: number; rot: number; o?: number; tilt?: number; hue?: string}> = ({x, y, r, rot, o = 1, tilt = 1}) => (
  <svg width={2 * r + 20} height={2 * r + 20} style={{position: 'absolute', left: x - r - 10, top: y - r - 10, opacity: o, overflow: 'visible'}}>
    <defs><radialGradient id={`core${Math.round(r)}`}><stop offset="0" stopColor="#fff6d8" stopOpacity="0.95" /><stop offset="1" stopColor="#ffd48a" stopOpacity="0" /></radialGradient></defs>
    <g transform={`translate(${r + 10} ${r + 10}) scale(1 ${tilt}) rotate(${rot})`}>
      <circle r={r * 0.28} fill={`url(#core${Math.round(r)})`} />
      {SPIRAL.map((p, i) => <circle key={i} cx={Math.cos(p.a) * p.d * r} cy={Math.sin(p.a) * p.d * r} r={Math.max(0.5, p.s * Math.min(1, r / 300))} fill={p.c} opacity={0.75} />)}
    </g>
  </svg>
);

export const SubscribeButton: React.FC<{x: number; y: number; p: number; pressed: boolean; s?: number}> = ({x, y, p, pressed, s = 1}) => (
  <Abs x={x} y={y} o={Math.min(1, p)}>
    <div style={{transform: `scale(${Math.min(p, 1.05) * s})`, padding: '26px 70px', borderRadius: 60, fontSize: 56, fontWeight: 800, letterSpacing: 2,
      color: pressed ? '#cfcfcf' : 'white', background: pressed ? '#3a3a3a' : '#ff0033', boxShadow: pressed ? 'none' : '0 0 50px 8px rgba(255,0,51,0.45)'}}>
      {pressed ? 'SUBSCRIBED ✓' : 'SUBSCRIBE'}
    </div>
  </Abs>
);
