import {AbsoluteFill, Audio, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig, Easing} from 'remotion';

// Visual timeline in seconds. The narrator reads along with the teleprompter version.
const T = {raceStart: 5.2, mercury: 6.2, earth: 8.0, jupiter: 13.0, neptune: 16.0, outro: 18.0, star: 20.6, end: 23.2};
export const LIGHT_SECONDS = 26.5;
export const LIGHT_FINAL_SECONDS = 27.5;
export const LINES: [number, string][] = [
  [0.0, 'Sunlight takes eight minutes to reach you.'],
  [2.6, "Here's how long it takes to reach everything else."],
  [5.4, 'Mercury, three minutes.'],
  [7.6, 'Earth, eight.'],
  [9.4, 'So the Sun you see is always eight minutes old.'],
  [12.6, 'Jupiter waits forty-three minutes.'],
  [15.6, 'Neptune, over four hours.'],
  [18.4, 'And the nearest star after the Sun?'],
  [20.6, 'Four point two years.'],
  [23.2, 'Follow for the universe, to scale.'],
];

// Average Sun-planet distance in AU (NASA Planetary Fact Sheet). Light takes 499 s per AU.
const PLANETS = [
  {name: 'Mercury', au: 0.387, color: '#b5b1a8', r: 14},
  {name: 'Venus', au: 0.723, color: '#e8c07a', r: 20},
  {name: 'Earth', au: 1.0, color: '#4f9dff', r: 21},
  {name: 'Mars', au: 1.524, color: '#e0603c', r: 16},
  {name: 'Jupiter', au: 5.203, color: '#d9a066', r: 40},
  {name: 'Saturn', au: 9.537, color: '#e6cf8f', r: 34},
  {name: 'Uranus', au: 19.19, color: '#8fd8e0', r: 27},
  {name: 'Neptune', au: 30.07, color: '#4a6cf0', r: 26},
];
const minutes = (au: number) => (au * 499) / 60;
const KEY_S = [T.raceStart, T.mercury, T.earth, T.jupiter, T.neptune];
const KEY_MIN = [0, minutes(0.387), minutes(1), minutes(5.203), minutes(30.07)];
const elapsedAt = (s: number) => interpolate(s, KEY_S, KEY_MIN, {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
const arrivalSec = (m: number) => interpolate(m, KEY_MIN, KEY_S, {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});

const TRACK_TOP = 540;
const ROW = 135;
const FONT = 'Inter, Helvetica, Arial, sans-serif';
const fmt = (m: number) => (m < 60 ? `${m.toFixed(1)} min` : `${Math.floor(m / 60)} h ${Math.round(m - Math.floor(m / 60) * 60)} min`);

export const LightRaceVO = ({prompter = false, audio}: {prompter?: boolean; audio?: string}) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const s = frame / fps;
  const f = (sec: number) => sec * fps;

  const elapsed = elapsedAt(s);
  const yOf = (i: number) => TRACK_TOP + ROW * i;
  const lightY = interpolate(elapsed, [0, ...PLANETS.map((p) => minutes(p.au))], [TRACK_TOP - 90, ...PLANETS.map((_, i) => yOf(i))], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});

  const hook = interpolate(frame, [0, 6, f(T.raceStart) - 8, f(T.raceStart)], [0, 1, 1, 0], {extrapolateRight: 'clamp'});
  const raceIn = interpolate(frame, [f(T.raceStart) - 8, f(T.raceStart) + 8], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  const outro = spring({frame: frame - f(T.outro), fps, config: {damping: 200}});
  const star = spring({frame: frame - f(T.star), fps, config: {damping: 200}});
  const end = spring({frame: frame - f(T.end), fps, config: {damping: 200}});

  return (
    <AbsoluteFill style={{background: 'radial-gradient(circle at 50% 0%, #1b1f3a 0%, #07080f 70%)', fontFamily: FONT, color: 'white'}}>
      {audio ? <Audio src={staticFile(audio)} /> : null}

      <AbsoluteFill style={{justifyContent: 'center', alignItems: 'center', opacity: hook, padding: 90, textAlign: 'center'}}>
        <div style={{fontSize: 92, fontWeight: 800, lineHeight: 1.1}}>
          Sunlight takes <span style={{color: '#ffd84d'}}>8 minutes</span> to reach you.
        </div>
        <div style={{fontSize: 60, marginTop: 40, color: '#c9cbe0'}}>How long to reach the rest?</div>
      </AbsoluteFill>

      <AbsoluteFill style={{opacity: raceIn * (1 - outro)}}>
        <div style={{position: 'absolute', top: 90, width: '100%', textAlign: 'center'}}>
          <div style={{fontSize: 44, color: '#9aa0c8', letterSpacing: 4}}>TIME SINCE LIGHT LEFT THE SUN</div>
          <div style={{fontSize: 120, fontWeight: 800, color: '#ffd84d', fontVariantNumeric: 'tabular-nums'}}>{fmt(elapsed)}</div>
        </div>
        <div style={{position: 'absolute', left: 480, top: TRACK_TOP - 170, width: 120, height: 120, borderRadius: 60, background: 'radial-gradient(circle, #fff6b0, #ffb300)', boxShadow: '0 0 80px 30px rgba(255,190,40,0.45)'}} />
        <div style={{position: 'absolute', left: 539, top: TRACK_TOP - 20, width: 2, height: ROW * 7 + 20, background: 'rgba(255,255,255,0.15)'}} />
        <div style={{position: 'absolute', left: 536, top: TRACK_TOP - 50, width: 8, height: Math.max(lightY - TRACK_TOP + 50, 0), background: 'linear-gradient(#ffd84d, #fff3b0)', boxShadow: '0 0 24px 6px rgba(255,216,77,0.6)', borderRadius: 4}} />
        {PLANETS.map((p, i) => {
          const y = yOf(i);
          const reached = elapsed >= minutes(p.au);
          const pop = spring({frame: frame - f(arrivalSec(minutes(p.au))), fps, config: {damping: 12}});
          const left = i % 2 === 0;
          return (
            <div key={p.name}>
              <div style={{position: 'absolute', left: 540 - p.r, top: y - p.r, width: p.r * 2, height: p.r * 2, borderRadius: p.r, background: p.color, opacity: reached ? 1 : 0.35, transform: `scale(${reached ? 1 + 0.35 * Math.sin(Math.min(pop, 1) * Math.PI) : 1})`, boxShadow: reached ? `0 0 30px 6px ${p.color}88` : 'none'}} />
              <div style={{position: 'absolute', top: y - 40, [left ? 'right' : 'left']: 600, textAlign: left ? 'right' : 'left', opacity: reached ? 1 : 0.4}}>
                <div style={{fontSize: 46, fontWeight: 700}}>{p.name}</div>
                <div style={{fontSize: 40, color: '#ffd84d', opacity: reached ? pop : 0, fontVariantNumeric: 'tabular-nums'}}>{fmt(minutes(p.au))}</div>
              </div>
            </div>
          );
        })}
        <div style={{position: 'absolute', top: TRACK_TOP + ROW * 7 + 80, width: '100%', textAlign: 'center', fontSize: 30, color: '#6f7499', lineHeight: 1.4}}>
          Average distances · spacing not to scale<br />Source: NASA Planetary Fact Sheet
        </div>
      </AbsoluteFill>

      <AbsoluteFill style={{justifyContent: 'center', alignItems: 'center', textAlign: 'center', padding: 90, opacity: outro * (1 - end)}}>
        <div style={{fontSize: 70, fontWeight: 700, color: '#c9cbe0'}}>Neptune waits</div>
        <div style={{fontSize: 130, fontWeight: 800, color: '#ffd84d'}}>4 h 10 min</div>
        <div style={{fontSize: 64, marginTop: 70, lineHeight: 1.2, opacity: star, transform: `translateY(${interpolate(star, [0, 1], [40, 0], {easing: Easing.out(Easing.cubic)})}px)`}}>
          The next star?<br /><span style={{color: '#ffd84d', fontWeight: 800}}>4.2 years.</span>
        </div>
      </AbsoluteFill>

      <AbsoluteFill style={{justifyContent: 'center', alignItems: 'center', textAlign: 'center', opacity: end}}>
        <div style={{width: 160, height: 160, borderRadius: 80, background: 'radial-gradient(circle, #fff6b0, #ffb300)', boxShadow: '0 0 90px 30px rgba(255,190,40,0.45)'}} />
        <div style={{fontSize: 96, fontWeight: 800, marginTop: 80}}>The Scale of It</div>
        <div style={{fontSize: 52, color: '#ffd84d', marginTop: 20}}>The universe, to scale.</div>
      </AbsoluteFill>
      {prompter ? (() => {
        const cur = LINES.reduce((acc, l, i) => (s >= l[0] ? i : acc), 0);
        const next = LINES[cur + 1];
        const lead = next ? Math.max(0, Math.min(1, (s - (next[0] - 0.6)) / 0.6)) : 0;
        return (
          <div style={{position: 'absolute', left: 0, right: 0, top: 1560, height: 360, background: 'rgba(0,0,0,0.82)', borderTop: '4px solid #ff4d4d', padding: '28px 60px', boxSizing: 'border-box', textAlign: 'center'}}>
            <div style={{fontSize: 30, color: '#ff4d4d', letterSpacing: 3, fontWeight: 700}}>READ ALONG · NOT IN FINAL VIDEO</div>
            <div style={{fontSize: 58, fontWeight: 800, color: 'white', marginTop: 18, lineHeight: 1.15}}>{LINES[cur][1]}</div>
            {next ? <div style={{fontSize: 40, color: '#9aa0c8', marginTop: 18}}>next: {next[1]}<div style={{height: 8, marginTop: 10, background: '#333', borderRadius: 4}}><div style={{height: 8, width: `${lead * 100}%`, background: '#ffd84d', borderRadius: 4}} /></div></div> : null}
          </div>
        );
      })() : null}
    </AbsoluteFill>
  );
};
