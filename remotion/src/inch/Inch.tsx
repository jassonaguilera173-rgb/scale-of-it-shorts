import React from 'react';

export type Mood = 'happy' | 'shock' | 'tired' | 'determined' | 'proud';

/**
 * Inch, the channel's mascot: a small gold tape measure who tries to measure things far too big for it.
 * Drawn in SVG so every pose is code (original art, no AI images). (x, y) = point between the feet; s = body height in px.
 */
export const Inch: React.FC<{
  x: number; y: number; s: number; t: number;
  mood?: Mood; look?: number; walk?: number; tape?: number; flip?: boolean; readout?: string; o?: number; sweat?: boolean; jump?: number;
}> = ({x, y, s, t, mood = 'happy', look = 0, walk = 0, tape = 0, flip, readout, o = 1, sweat, jump = 0}) => {
  const u = s / 100; // design units: body is 100 tall
  const bob = Math.sin(t * (walk ? 14 : 2.4)) * (walk ? 3 : 1.5);
  const hop = -Math.abs(Math.sin(jump * Math.PI)) * 30;
  const blink = (t % 3.7) < 0.12 || mood === 'tired' && (t % 1.6) < 0.25 ? 0.12 : 1;
  const step = walk ? Math.sin(t * 14) : 0;
  const eyeH = mood === 'shock' ? 17 : mood === 'tired' ? 9 : 14;
  const pupil = mood === 'shock' ? 4.5 : 6;
  const lx = look * 4;
  const W = 110 + Math.max(0, tape); // svg width in design units, room for the tape
  const mouth = {
    happy: <path d="M 40 58 Q 50 68 60 58" stroke="#3a2a00" strokeWidth={4} fill="none" strokeLinecap="round" />,
    proud: <path d="M 38 56 Q 50 72 62 56 Z" fill="#3a2a00" />,
    determined: <path d="M 42 61 L 58 59" stroke="#3a2a00" strokeWidth={4} strokeLinecap="round" />,
    tired: <path d="M 41 63 Q 50 57 59 63" stroke="#3a2a00" strokeWidth={4} fill="none" strokeLinecap="round" />,
    shock: <ellipse cx={50} cy={62} rx={6} ry={8} fill="#3a2a00" />,
  }[mood];
  const brows = mood === 'determined' ? (
    <g stroke="#3a2a00" strokeWidth={4} strokeLinecap="round"><path d="M 26 22 L 42 27" /><path d="M 74 22 L 58 27" /></g>
  ) : mood === 'shock' ? (
    <g stroke="#3a2a00" strokeWidth={3.5} strokeLinecap="round"><path d="M 27 16 Q 35 12 42 16" /><path d="M 58 16 Q 65 12 73 16" /></g>
  ) : null;
  return (
    <svg
      width={W * u} height={130 * u} viewBox={`-5 -15 ${W} 130`}
      style={{position: 'absolute', left: x - 50 * u, top: y - 112 * u + (bob + hop) * u, opacity: o, transform: flip ? 'scaleX(-1)' : undefined, transformOrigin: `${55 * u}px 50%`, overflow: 'visible'}}
    >
      {/* feet */}
      <ellipse cx={32 + step * 6} cy={108} rx={13} ry={6} fill="#2b2f45" />
      <ellipse cx={68 - step * 6} cy={108} rx={13} ry={6} fill="#2b2f45" />
      <rect x={29 + step * 6} y={94} width={6} height={13} fill="#2b2f45" />
      <rect x={65 - step * 6} y={94} width={6} height={13} fill="#2b2f45" />
      {/* tape strip out of the right side */}
      {tape > 0 ? (
        <g>
          <rect x={96} y={78} width={tape} height={10} fill="#fff3b0" stroke="#c99a00" strokeWidth={1} />
          {Array.from({length: Math.floor(tape / 6)}).map((_, i) => (
            <rect key={i} x={98 + i * 6} y={78} width={1} height={i % 5 === 0 ? 6 : 3} fill="#5a4600" />
          ))}
          <rect x={94 + tape} y={74} width={5} height={18} rx={1} fill="#9aa3b5" />
        </g>
      ) : null}
      {/* body: rounded case */}
      <rect x={0} y={0} width={100} height={96} rx={26} fill="#ffd84d" stroke="#d9a400" strokeWidth={4} />
      <rect x={8} y={6} width={84} height={20} rx={10} fill="#fff" opacity={0.25} />
      {/* belt clip */}
      <rect x={-6} y={30} width={8} height={34} rx={3} fill="#d9a400" />
      {/* eyes */}
      <g transform={`translate(0 ${(1 - blink) * 6})`}>
        <ellipse cx={35} cy={38} rx={11} ry={eyeH * blink} fill="white" stroke="#3a2a00" strokeWidth={2} />
        <ellipse cx={65} cy={38} rx={11} ry={eyeH * blink} fill="white" stroke="#3a2a00" strokeWidth={2} />
        {blink > 0.5 ? (
          <>
            <circle cx={36 + lx} cy={39} r={pupil} fill="#1b1f3a" />
            <circle cx={66 + lx} cy={39} r={pupil} fill="#1b1f3a" />
            <circle cx={38 + lx} cy={36} r={1.8} fill="white" />
            <circle cx={68 + lx} cy={36} r={1.8} fill="white" />
          </>
        ) : null}
      </g>
      {brows}
      {mouth}
      {/* little readout window on the belly */}
      <rect x={24} y={70} width={52} height={18} rx={5} fill="#1b1f3a" />
      <text x={50} y={83.5} fontSize={readout && readout.length > 7 ? 8.5 : 11} fontFamily="Inter, Helvetica, sans-serif" fontWeight={800} fill="#7dffb0" textAnchor="middle">{readout ?? '0 cm'}</text>
      {sweat ? <path d="M 92 10 Q 98 22 92 26 Q 86 22 92 10 Z" fill="#8fd3ff" opacity={0.5 + 0.5 * Math.sin(t * 6)} /> : null}
    </svg>
  );
};
