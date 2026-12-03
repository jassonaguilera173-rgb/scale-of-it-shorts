import React from 'react';
import {AbsoluteFill, Audio, Easing, interpolate, Sequence, spring, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';

export const FONT = 'Inter, Helvetica, Arial, sans-serif';
export const GOLD = '#ffd84d';
export const DIM = '#9aa0c8';
export const BG = 'radial-gradient(circle at 50% 0%, #1b1f3a 0%, #07080f 70%)';

export type Line = [number, string];
export type ShortDef = {id: string; title: string; seconds: number; lines: Line[]; source: string; Scene: React.FC; endAt?: number /* end card start; default = last line */; voiceAt?: number[] /* when each line is actually spoken; the scene is time-warped to match */};

const Warp = React.createContext<((t: number) => number) | null>(null);

export const useT = () => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const warp = React.useContext(Warp);
  return warp ? warp(frame / fps) : frame / fps;
};
/** 0 → 1 between seconds a and b, clamped and eased. */
export const ramp = (t: number, a: number, b: number) =>
  interpolate(t, [a, b], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: Easing.inOut(Easing.cubic)});
/** Springy pop-in starting at second `at`. */
export const usePop = (at: number) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  return spring({frame: frame - at * fps, fps, config: {damping: 14}});
};
export const window01 = (t: number, a: number, b: number, fade = 0.3) => Math.min(ramp(t, a, a + fade), 1 - ramp(t, b - fade, b));

export const Center: React.FC<{children: React.ReactNode; style?: React.CSSProperties}> = ({children, style}) => (
  <AbsoluteFill style={{justifyContent: 'center', alignItems: 'center', textAlign: 'center', padding: 80, ...style}}>{children}</AbsoluteFill>
);
export const Big: React.FC<{children: React.ReactNode; size?: number; color?: string}> = ({children, size = 110, color = GOLD}) => (
  <div style={{fontSize: size, fontWeight: 800, color, lineHeight: 1.05, fontVariantNumeric: 'tabular-nums'}}>{children}</div>
);
export const Label: React.FC<{children: React.ReactNode; size?: number; color?: string}> = ({children, size = 52, color = 'white'}) => (
  <div style={{fontSize: size, fontWeight: 700, color, lineHeight: 1.2}}>{children}</div>
);
export const Ball: React.FC<{x: number; y: number; r: number; color: string; glow?: boolean; style?: React.CSSProperties}> = ({x, y, r, color, glow, style}) => (
  <div style={{position: 'absolute', left: x - r, top: y - r, width: 2 * r, height: 2 * r, borderRadius: r, background: color, boxShadow: glow ? `0 0 ${r * 0.8}px ${r * 0.25}px ${color}99` : 'none', ...style}} />
);
export const SUN = 'radial-gradient(circle, #fff6b0, #ffb300)';

const Prompter: React.FC<{lines: Line[]}> = ({lines}) => {
  const t = useT();
  const cur = lines.reduce((acc, l, i) => (t >= l[0] ? i : acc), 0);
  const next = lines[cur + 1];
  const lead = next ? Math.max(0, Math.min(1, (t - (next[0] - 0.6)) / 0.6)) : 0;
  return (
    <div style={{position: 'absolute', left: 0, right: 0, top: 1560, height: 360, background: 'rgba(0,0,0,0.85)', borderTop: '4px solid #ff4d4d', padding: '28px 60px', boxSizing: 'border-box', textAlign: 'center', fontFamily: FONT}}>
      <div style={{fontSize: 30, color: '#ff4d4d', letterSpacing: 3, fontWeight: 700}}>READ ALONG · NOT IN FINAL VIDEO</div>
      <div style={{fontSize: 58, fontWeight: 800, color: 'white', marginTop: 18, lineHeight: 1.15}}>{lines[cur][1]}</div>
      {next ? (
        <div style={{fontSize: 40, color: DIM, marginTop: 18}}>
          next: {next[1]}
          <div style={{height: 8, marginTop: 10, background: '#333', borderRadius: 4}}><div style={{height: 8, width: `${lead * 100}%`, background: GOLD, borderRadius: 4}} /></div>
        </div>
      ) : null}
    </div>
  );
};

const EndCard: React.FC<{at: number}> = ({at}) => {
  const p = usePop(at);
  const btn = usePop(at + 0.5);
  const t = useT();
  const press = t > at + 1.3 ? 1 : 0; // button turns "Subscribed"
  return (
    <Center style={{opacity: Math.min(p, 1), background: '#07080f'}}>
      <div style={{width: 150, height: 150, borderRadius: 75, background: SUN, boxShadow: '0 0 90px 30px rgba(255,190,40,0.45)'}} />
      <div style={{fontSize: 92, fontWeight: 800, marginTop: 70, color: 'white'}}>The Scale of It</div>
      <div style={{fontSize: 50, color: GOLD, marginTop: 16}}>New Shorts every day</div>
      <div style={{marginTop: 70, transform: `scale(${Math.min(btn, 1.05)})`, padding: '30px 80px', borderRadius: 60, fontSize: 64, fontWeight: 800, letterSpacing: 2, color: press ? '#cfcfcf' : 'white', background: press ? '#3a3a3a' : '#ff0033', boxShadow: press ? 'none' : '0 0 50px 8px rgba(255,0,51,0.45)'}}>
        {press ? 'SUBSCRIBED ✓' : 'SUBSCRIBE'}
      </div>
      <div style={{fontSize: 44, color: DIM, marginTop: 40}}>for more of the universe, to scale</div>
    </Center>
  );
};

/** Wraps a scene: background, source line, end card (last line; noEnd drops it), optional prompter and narration. */
export const Shell: React.FC<{def: ShortDef; prompter?: boolean; audio?: string; noEnd?: boolean}> = ({def, prompter, audio, noEnd}) => {
  const t = useT();
  const endAt = def.endAt ?? def.lines[def.lines.length - 1][0];
  const {Scene} = def;
  return (
    <AbsoluteFill style={{background: BG, fontFamily: FONT, color: 'white'}}>
      {audio ? <Audio src={staticFile(audio)} /> : null}
      {def.voiceAt ? (
        <Warp.Provider value={(x) => interpolate(x, def.voiceAt!, def.lines.map((l) => l[0]), {extrapolateLeft: 'clamp', extrapolateRight: 'extend'})}>
          <Scene />
        </Warp.Provider>
      ) : <Scene />}
      <div style={{position: 'absolute', top: 1490, width: '100%', textAlign: 'center', fontSize: 28, color: '#6f7499', opacity: noEnd ? 1 : 1 - ramp(t, endAt - 0.3, endAt)}}>Source: {def.source}</div>
      {!noEnd && t >= endAt - 0.1 ? <EndCard at={endAt} /> : null}
      {prompter ? <Prompter lines={def.lines} /> : null}
    </AbsoluteFill>
  );
};

/** 3-2-1 countdown with a sync beep on "1", then the scene with the teleprompter. */
export const RecordAlong: React.FC<{def: ShortDef}> = ({def}) => {
  const frame = useCurrentFrame();
  const n = 3 - Math.floor(frame / 30);
  return (
    <AbsoluteFill style={{background: '#07080f'}}>
      <Audio src={staticFile('sync-beep.wav')} />
      {frame < 90 ? (
        <Center style={{color: 'white', fontFamily: FONT}}>
          <div style={{fontSize: 48, color: DIM}}>Start recording now. Read the red box out loud.</div>
          <div style={{fontSize: 360, fontWeight: 800, color: n === 1 ? GOLD : 'white'}}>{n}</div>
          <div style={{fontSize: 40, color: DIM}}>{def.title}</div>
        </Center>
      ) : null}
      <Sequence from={90}>
        <Shell def={def} prompter />
      </Sequence>
    </AbsoluteFill>
  );
};
