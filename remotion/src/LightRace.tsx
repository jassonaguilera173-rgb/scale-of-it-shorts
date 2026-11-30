import {AbsoluteFill, interpolate, spring, useCurrentFrame, useVideoConfig, Easing} from 'remotion';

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
const MAX_MIN = minutes(30.07);

const INTRO = 90; // 3 s hook
const RACE = 630; // 21 s race
const TRACK_TOP = 540;
const ROW = 135; // even spacing; distances are not to scale
const FONT = 'Inter, Helvetica, Arial, sans-serif';

const fmt = (m: number) => {
  if (m < 60) return `${m.toFixed(1)} min`;
  const h = Math.floor(m / 60);
  const mm = Math.round(m - h * 60);
  return `${h} h ${mm} min`;
};

export const LightRace = () => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();

  const raceT = Math.min(Math.max((frame - INTRO) / RACE, 0), 1); // 0..1
  const elapsed = MAX_MIN * raceT * raceT; // minutes since light left the Sun
  const yOf = (au: number) => TRACK_TOP + ROW * PLANETS.findIndex((p) => p.au === au);
  // light position: piecewise between planets by elapsed time
  const times = [0, ...PLANETS.map((p) => minutes(p.au))];
  const ys = [TRACK_TOP - 90, ...PLANETS.map((p) => yOf(p.au))];
  const lightY = interpolate(elapsed, times, ys, {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});

  const hookOpacity = interpolate(frame, [0, 10, INTRO - 10, INTRO], [0, 1, 1, 0]);
  const raceOpacity = interpolate(frame, [INTRO - 10, INTRO + 10], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  const outroStart = INTRO + RACE + 15;
  const outro = spring({frame: frame - outroStart, fps, config: {damping: 200}});

  return (
    <AbsoluteFill style={{background: 'radial-gradient(circle at 50% 0%, #1b1f3a 0%, #07080f 70%)', fontFamily: FONT, color: 'white'}}>
      {/* Hook */}
      <AbsoluteFill style={{justifyContent: 'center', alignItems: 'center', opacity: hookOpacity, padding: 90, textAlign: 'center'}}>
        <div style={{fontSize: 92, fontWeight: 800, lineHeight: 1.1}}>
          Sunlight takes <span style={{color: '#ffd84d'}}>8 minutes</span> to reach you.
        </div>
        <div style={{fontSize: 60, marginTop: 40, color: '#c9cbe0'}}>How long to reach the rest?</div>
      </AbsoluteFill>

      {/* Race */}
      <AbsoluteFill style={{opacity: raceOpacity * (1 - outro)}}>
        <div style={{position: 'absolute', top: 90, width: '100%', textAlign: 'center'}}>
          <div style={{fontSize: 44, color: '#9aa0c8', letterSpacing: 4}}>TIME SINCE LIGHT LEFT THE SUN</div>
          <div style={{fontSize: 120, fontWeight: 800, color: '#ffd84d', fontVariantNumeric: 'tabular-nums'}}>{fmt(elapsed)}</div>
        </div>
        {/* Sun */}
        <div style={{position: 'absolute', left: 540 - 60, top: TRACK_TOP - 170, width: 120, height: 120, borderRadius: 60, background: 'radial-gradient(circle, #fff6b0, #ffb300)', boxShadow: '0 0 80px 30px rgba(255,190,40,0.45)'}} />
        {/* Track */}
        <div style={{position: 'absolute', left: 539, top: TRACK_TOP - 20, width: 2, height: ROW * 7 + 20, background: 'rgba(255,255,255,0.15)'}} />
        <div style={{position: 'absolute', left: 536, top: TRACK_TOP - 20, width: 8, height: lightY - TRACK_TOP + 20, background: 'linear-gradient(#ffd84d, #fff3b0)', boxShadow: '0 0 24px 6px rgba(255,216,77,0.6)', borderRadius: 4}} />
        {PLANETS.map((p, i) => {
          const y = yOf(p.au);
          const reached = lightY >= y;
          const arriveFrame = INTRO + RACE * Math.sqrt(minutes(p.au) / MAX_MIN);
          const pop = spring({frame: frame - arriveFrame, fps, config: {damping: 12}});
          const left = i % 2 === 0;
          return (
            <div key={p.name}>
              <div style={{position: 'absolute', left: 540 - p.r, top: y - p.r, width: p.r * 2, height: p.r * 2, borderRadius: p.r, background: p.color, opacity: reached ? 1 : 0.35, transform: `scale(${1 + 0.4 * pop * (reached ? 1 : 0) - 0.4 * (reached ? Math.max(pop - 1, 0) : 0)})`, boxShadow: reached ? `0 0 30px 6px ${p.color}88` : 'none'}} />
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

      {/* Outro */}
      <AbsoluteFill style={{justifyContent: 'center', alignItems: 'center', textAlign: 'center', padding: 90, opacity: outro}}>
        <div style={{fontSize: 70, fontWeight: 700, color: '#c9cbe0'}}>Neptune waits</div>
        <div style={{fontSize: 130, fontWeight: 800, color: '#ffd84d'}}>4 h 10 min</div>
        <div style={{fontSize: 64, marginTop: 70, lineHeight: 1.2, transform: `translateY(${interpolate(outro, [0, 1], [40, 0], {easing: Easing.out(Easing.cubic)})}px)`}}>
          The next star?<br /><span style={{color: '#ffd84d', fontWeight: 800}}>4.2 years.</span>
        </div>
      </AbsoluteFill>
    </AbsoluteFill>
  );
};
