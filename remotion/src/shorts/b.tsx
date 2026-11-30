import React from 'react';
import {AbsoluteFill, interpolate} from 'remotion';
import {Ball, Big, Center, DIM, GOLD, Label, ramp, ShortDef, SUN, usePop, useT} from '../kit';

// ---------- 06 Earth's history in a day ----------
const MARKS: [number, string, string, number][] = [
  // [hours on the 24h clock, label, time text, appears at second]
  [4.5, 'First life', '4:30 AM', 4.2],
  [22.75, 'Dinosaurs arrive', '10:45 PM', 7.2],
  [23.65, 'Dinosaurs gone', '11:39 PM', 9.6],
  [23.9984, 'Modern humans', '11:59:54 PM', 12.4],
];
const DayScene = () => {
  const t = useT();
  const hours = interpolate(t, [2.4, 4.2, 7.2, 9.6, 12.4, 15.0], [0, 4.5, 22.75, 23.65, 23.9984, 24], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  const cx = 540, cy = 640, R = 340;
  const ang = (h: number) => (h / 24) * 2 * Math.PI - Math.PI / 2;
  const hh = Math.floor(hours) % 24, mm = Math.floor((hours * 60) % 60), ss = Math.floor((hours * 3600) % 60);
  const clock = hours >= 24 ? 'MIDNIGHT' : `${String(hh).padStart(2, '0')}:${String(mm).padStart(2, '0')}:${String(ss).padStart(2, '0')}`;
  return (
    <AbsoluteFill>
      <div style={{position: 'absolute', top: 110, width: '100%', textAlign: 'center'}}><Label size={56}>Earth's history as one day</Label></div>
      <div style={{position: 'absolute', left: cx - R, top: cy - R, width: 2 * R, height: 2 * R, borderRadius: R, border: '6px solid #ffffff22'}} />
      <div style={{position: 'absolute', left: cx - R, top: cy - R, width: 2 * R, height: 2 * R, borderRadius: R, background: `conic-gradient(${GOLD}55 ${(hours / 24) * 360}deg, transparent 0)`}} />
      <div style={{position: 'absolute', left: cx - 3, top: cy - R + 10, width: 6, height: R - 10, background: 'white', transformOrigin: `3px ${R - 10}px`, transform: `rotate(${(hours / 24) * 360}deg)`}} />
      <div style={{position: 'absolute', top: cy - 50, width: '100%', textAlign: 'center'}}><Big size={84} color="white">{clock}</Big></div>
      {MARKS.map(([h, , , at]) => (
        <Ball key={h} x={cx + R * Math.cos(ang(h))} y={cy + R * Math.sin(ang(h))} r={14} color={GOLD} glow style={{opacity: ramp(t, at, at + 0.2)}} />
      ))}
      <div style={{position: 'absolute', top: 1040, left: 120, right: 120}}>
        {MARKS.map(([h, label, time, at]) => (
          <div key={h} style={{display: 'flex', justifyContent: 'space-between', fontSize: 46, marginBottom: 18, opacity: ramp(t, at, at + 0.3)}}>
            <span style={{fontWeight: 700}}>{label}</span><span style={{color: GOLD, fontWeight: 800}}>{time}</span>
          </div>
        ))}
        <div style={{textAlign: 'center', marginTop: 20, opacity: ramp(t, 15.0, 15.4)}}><Label size={42} color={DIM}>All of written history: the last 0.1 seconds</Label></div>
      </div>
    </AbsoluteFill>
  );
};
export const day: ShortDef = {
  id: 'EarthDay', title: "If Earth's history were one day, when do humans show up?", seconds: 21, source: 'Earth age 4.54 billion years (USGS); rounded',
  lines: [[0, "Squeeze Earth's whole history into one day."], [2.4, 'At midnight, Earth forms.'], [4.2, 'Life appears around 4:30 in the morning.'], [7.2, 'Dinosaurs arrive at 10:45 at night,'], [9.6, "and they're gone by 11:39."], [12.4, 'Humans? Six seconds before midnight.'], [15.0, 'All of written history fits in the last tenth of a second.'], [17.8, 'Subscribe for more of the universe, to scale.']],
  Scene: DayScene,
};

// ---------- 07 A trillion seconds ----------
const TrillionScene = () => {
  const t = useT();
  const rows: [string, string, string, number, number][] = [
    ['1 million seconds', '11.6 days', 'mid-November', 0, 0.01],
    ['1 billion seconds', '31.7 years', '1995', 3.6, 0.1],
    ['1 trillion seconds', '31,700 years', '29,700 BC', 7.2, 1],
  ];
  return (
    <AbsoluteFill>
      <div style={{position: 'absolute', top: 120, width: '100%', textAlign: 'center'}}><Label size={60}>How long ago was…</Label></div>
      {rows.map(([n, d, ago, at, w], i) => (
        <div key={n} style={{position: 'absolute', left: 80, right: 80, top: 300 + i * 330, opacity: ramp(t, at, at + 0.3)}}>
          <Label size={48} color={DIM}>{n}</Label>
          <Big size={96}>{d}</Big>
          <div style={{height: 40, marginTop: 12, background: '#ffffff14', borderRadius: 10}}>
            <div style={{height: 40, width: `${Math.max(w * 100 * ramp(t, at + 0.3, at + 1.8), 0.8)}%`, background: GOLD, borderRadius: 10}} />
          </div>
          <div style={{fontSize: 40, marginTop: 10, color: 'white'}}>ago: <b>{ago}</b></div>
        </div>
      ))}
      <div style={{position: 'absolute', top: 1310, width: '100%', textAlign: 'center', opacity: ramp(t, 11.6, 12)}}><Label size={46}>Before farming, cities or writing.</Label></div>
    </AbsoluteFill>
  );
};
export const trillion: ShortDef = {
  id: 'Trillion', title: 'How big is a trillion seconds?', seconds: 19, source: 'arithmetic (1 trillion s ≈ 31,700 years)',
  lines: [[0, 'A million seconds ago was mid-November.'], [3.6, 'A billion seconds ago was 1995.'], [7.2, 'A trillion seconds ago? Around 29,700 BC,'], [11.6, 'before farming, cities or writing existed.'], [13.8, 'Same zeros. Completely different universe.'], [15.8, 'Subscribe for more of the universe, to scale.']],
  Scene: TrillionScene,
};

// ---------- 08 Jupiter ----------
const JupiterScene = () => {
  const t = useT();
  const R = 420, er = R / 11;
  const n = Math.round(1300 * ramp(t, 5.2, 8.0));
  return (
    <AbsoluteFill>
      <div style={{position: 'absolute', top: 100, width: '100%', textAlign: 'center'}}><Label size={60}>How many Earths fit inside Jupiter?</Label></div>
      <div style={{position: 'absolute', left: 540 - R, top: 720 - R, width: 2 * R, height: 2 * R, borderRadius: R, background: 'repeating-linear-gradient(0deg, #c99a6b 0 50px, #e3c7a0 50px 85px, #b57f53 85px 110px)', opacity: ramp(t, 0, 0.6)}} />
      <div style={{position: 'absolute', left: 540 + 60, top: 720 + 110, width: 2.6 * er, height: 1.6 * er, borderRadius: '50%', background: '#b8452f', opacity: ramp(t, 9.0, 9.4)}} />
      {Array.from({length: 11}).map((_, i) => (
        <Ball key={i} x={540 - R + er + i * 2 * er} y={720} r={er} color="#4f9dff" style={{opacity: ramp(t, 2.4 + i * 0.12, 2.6 + i * 0.12) * (1 - ramp(t, 8.6, 9.0))}} />
      ))}
      <Ball x={540 + 60 + 1.3 * er} y={720 + 110 + 0.8 * er} r={er * 0.6} color="#4f9dff" style={{opacity: ramp(t, 9.6, 10)}} />
      <div style={{position: 'absolute', top: 1180, width: '100%', textAlign: 'center'}}>
        <div style={{opacity: ramp(t, 2.4, 2.8) * (1 - ramp(t, 5.0, 5.2))}}><Label size={52}>11 Earths across</Label></div>
        <div style={{opacity: ramp(t, 5.2, 5.5) * (1 - ramp(t, 8.8, 9.0))}}><Big size={110}>{n.toLocaleString('en-US')}</Big><Label size={44} color={DIM}>Earths inside</Label></div>
        <div style={{opacity: ramp(t, 9.0, 9.4)}}><Label size={50}>The Great Red Spot is <span style={{color: GOLD}}>wider than Earth</span></Label></div>
      </div>
    </AbsoluteFill>
  );
};
export const jupiter: ShortDef = {
  id: 'Jupiter', title: 'How many Earths fit inside Jupiter?', seconds: 20, source: 'NASA Jupiter facts',
  lines: [[0, 'How many Earths fit inside Jupiter?'], [2.4, 'Line them up across its face, and you need eleven.'], [5.2, 'Fill it up, and about thirteen hundred fit inside.'], [9.0, 'Even its Great Red Spot, a storm, is wider than our whole planet.'], [13.2, 'And the Sun is a thousand times bigger again.'], [16.6, 'Subscribe for more of the universe, to scale.']],
  Scene: JupiterScene,
};

// ---------- 09 Planets between Earth and the Moon ----------
const D = [['Mercury', 4879, '#b5b1a8'], ['Venus', 12104, '#e8c07a'], ['Mars', 6792, '#e0603c'], ['Jupiter', 142984, '#d9a066'], ['Saturn', 120536, '#e6cf8f'], ['Uranus', 51118, '#8fd8e0'], ['Neptune', 49528, '#4a6cf0']] as const;
const GapScene = () => {
  const t = useT();
  const avgGap = 384400 - 6371 - 1737; // surface to surface, km
  const farGap = 405500 - 6371 - 1737;
  const gap = interpolate(ramp(t, 9.0, 11.0), [0, 1], [avgGap, farGap]);
  const S = 900 / farGap; // px per km
  const x0 = 90;
  let acc = 0;
  return (
    <AbsoluteFill>
      <div style={{position: 'absolute', top: 120, width: '100%', textAlign: 'center'}}><Label size={56}>Do all the planets fit between Earth and the Moon?</Label></div>
      <Ball x={x0 - 6371 * S} y={760} r={6371 * S} color="#4f9dff" />
      <Ball x={x0 + gap * S + 1737 * S} y={760} r={Math.max(1737 * S, 3)} color="#d8d8d8" />
      <div style={{position: 'absolute', left: x0 - 80, top: 640, fontSize: 34}}>Earth</div>
      <div style={{position: 'absolute', left: x0 + gap * S - 30, top: 640, fontSize: 34}}>Moon</div>
      {D.map(([n, d, c], i) => {
        const left = acc; acc += d;
        const r = (d * S) / 2;
        return <Ball key={n} x={x0 + (left + d / 2) * S} y={760} r={r} color={c} style={{opacity: ramp(t, 2.6 + i * 0.25, 2.9 + i * 0.25)}} />;
      })}
      <div style={{position: 'absolute', top: 920, width: '100%', textAlign: 'center'}}>
        <div style={{opacity: ramp(t, 5.2, 5.6) * (1 - ramp(t, 8.8, 9.0))}}><Label size={50}>Average distance: <span style={{color: '#ff6b6b'}}>3,500 km short</span></Label></div>
        <div style={{opacity: ramp(t, 11.0, 11.4)}}><Label size={50}>At its farthest: <span style={{color: GOLD}}>they all fit</span></Label></div>
      </div>
    </AbsoluteFill>
  );
};
export const gap: ShortDef = {
  id: 'MoonGap', title: 'Can all the planets fit between Earth and the Moon?', seconds: 18, source: 'NASA planet diameters; Moon 384,400 km average, ~405,500 km farthest',
  lines: [[0, "You've heard every planet fits between Earth and the Moon."], [2.6, "Let's line them up."], [5.2, 'At the average distance, they come up 3,500 kilometers short.'], [9.0, 'But when the Moon swings to its farthest point,'], [11.0, 'they all fit, with room to spare.'], [14.4, 'Subscribe for more of the universe, to scale.']],
  Scene: GapScene,
};

// ---------- 10 Driving to the Moon ----------
const DriveScene = () => {
  const t = useT();
  const p1 = ramp(t, 2.4, 6.4);
  const p2 = ramp(t, 9.4, 12.4);
  const Road: React.FC<{y: number; p: number; to: string; color: string}> = ({y, p, to, color}) => (
    <div style={{position: 'absolute', left: 90, right: 90, top: y}}>
      <div style={{height: 10, background: '#ffffff22', borderRadius: 5}} />
      <div style={{height: 10, width: `${p * 100}%`, background: GOLD, borderRadius: 5, marginTop: -10}} />
      <div style={{position: 'absolute', left: `calc(${p * 100}% - 30px)`, top: -44, width: 60, height: 32, borderRadius: 10, background: '#ff4d4d'}} />
      <div style={{position: 'absolute', right: -30, top: -40, width: 60, height: 60, borderRadius: 30, background: color}} />
      <div style={{fontSize: 40, color: DIM, marginTop: 20}}>to the {to}</div>
    </div>
  );
  const days = Math.round(160 * p1);
  const years = Math.round(171 * p2);
  return (
    <AbsoluteFill>
      <div style={{position: 'absolute', top: 120, width: '100%', textAlign: 'center'}}><Label size={60}>Drive to the Moon at 100 km/h</Label></div>
      <Road y={500} p={p1} to="Moon · 384,400 km" color="#d8d8d8" />
      <div style={{position: 'absolute', top: 640, width: '100%', textAlign: 'center'}}><Big size={110}>{days} days</Big><div style={{opacity: ramp(t, 6.4, 6.8)}}><Label size={46} color={DIM}>about 5 months, nonstop</Label></div></div>
      <div style={{opacity: ramp(t, 9.0, 9.4)}}>
        <Road y={1020} p={p2} to="Sun · 150 million km" color={SUN} />
        <div style={{position: 'absolute', top: 1160, width: '100%', textAlign: 'center'}}><Big size={110}>{years} years</Big></div>
      </div>
    </AbsoluteFill>
  );
};
export const drive: ShortDef = {
  id: 'Drive', title: 'How long would it take to drive to the Moon?', seconds: 17.5, source: 'NASA distances; arithmetic',
  lines: [[0, 'How long would it take to drive to the Moon?'], [2.4, 'At highway speed, nonstop, no bathroom breaks,'], [5.0, 'about five months.'], [9.0, 'Want to keep going to the Sun?'], [11.0, "That's about 170 years."], [14.0, 'Subscribe for more of the universe, to scale.']],
  Scene: DriveScene,
};

// ---------- 11 Biggest star ----------
const StarScene = () => {
  const t = useT();
  const PX = 40; // px per AU
  const cx = 540, cy = 760;
  const orbits: [string, number][] = [['Earth', 1], ['Mars', 1.52], ['Jupiter', 5.2], ['Saturn', 9.54]];
  const starR = interpolate(ramp(t, 3.0, 8.0), [0, 1], [0.0047, 10.0]) * PX; // 2,150 solar radii ≈ 10 AU
  return (
    <AbsoluteFill>
      <div style={{position: 'absolute', top: 110, width: '100%', textAlign: 'center'}}><Label size={56}>Put the biggest known star where our Sun is</Label></div>
      <div style={{position: 'absolute', left: cx - starR, top: cy - starR, width: 2 * starR, height: 2 * starR, borderRadius: '50%', background: 'radial-gradient(circle, #ffb08a, #d1442b 70%, #7a1d10)', boxShadow: '0 0 60px 10px #d1442b66'}} />
      {orbits.map(([n, au]) => (
        <div key={n}>
          <div style={{position: 'absolute', left: cx - au * PX, top: cy - au * PX, width: 2 * au * PX, height: 2 * au * PX, borderRadius: '50%', border: '2px solid #ffffff55'}} />
          {au > 4 ? <div style={{position: 'absolute', left: cx + au * PX * 0.71 + 10, top: cy - au * PX * 0.71 - 40, fontSize: 34, color: 'white'}}>{n}</div> : null}
        </div>
      ))}
      <Ball x={cx} y={cy} r={4} color={GOLD} glow style={{opacity: 1 - ramp(t, 3.0, 3.6)}} />
      <div style={{position: 'absolute', top: 1250, width: '100%', textAlign: 'center'}}>
        <div style={{opacity: ramp(t, 3.0, 3.4)}}><Label size={50}>Stephenson 2-18: about <span style={{color: GOLD}}>2,150×</span> the Sun's width (estimated)</Label></div>
        <div style={{opacity: ramp(t, 8.4, 8.8), marginTop: 16}}><Label size={46} color={DIM}>It would reach past Saturn's orbit</Label></div>
      </div>
    </AbsoluteFill>
  );
};
export const star: ShortDef = {
  id: 'BigStar', title: 'How big is the biggest star we know?', seconds: 18, source: 'published estimates (~2,150 solar radii; uncertain)',
  lines: [[0, 'Put the biggest known star where our Sun is.'], [3.0, "It's called Stephenson 2-18, estimated at over two thousand times the Sun's width."], [8.4, "Its surface would reach past Saturn's orbit."], [11.2, 'Our Sun next to it is a speck of dust.'], [14.4, 'Subscribe for more of the universe, to scale.']],
  Scene: StarScene,
};

// ---------- 12 Milky Way ----------
const GalaxyScene = () => {
  const t = useT();
  const z = ramp(t, 3.2, 6.0);
  return (
    <AbsoluteFill>
      <div style={{position: 'absolute', top: 110, width: '100%', textAlign: 'center'}}><Label size={56}>Shrink the solar system to a coin</Label></div>
      <Ball x={540} y={650} r={interpolate(z, [0, 1], [180, 4])} color="radial-gradient(circle, #f3d27a, #b8892c)" />
      <div style={{position: 'absolute', top: 650 - 80, left: 140, right: 140, opacity: ramp(t, 6.0, 6.4)}}>
        <div style={{height: 8, background: GOLD, borderRadius: 4, width: `${ramp(t, 6.0, 8.0) * 100}%`}} />
        <div style={{display: 'flex', justifyContent: 'space-between', fontSize: 40, marginTop: 20}}><span>New York</span><span>Denver</span></div>
      </div>
      <div style={{position: 'absolute', top: 820, width: '100%', textAlign: 'center', opacity: ramp(t, 6.0, 6.4)}}><Label size={52}>The Milky Way: about <span style={{color: GOLD}}>2,500 km</span> across</Label></div>
      {Array.from({length: 140}).map((_, i) => (
        <Ball key={i} x={60 + ((i * 263 + i * i * 17) % 960)} y={1000 + ((i * 577 + i * i * 31) % 420)} r={3} color="#c9cbe0" style={{opacity: ramp(t, 9.4 + (i % 20) * 0.05, 9.8 + (i % 20) * 0.05) * 0.8}} />
      ))}
      <div style={{position: 'absolute', top: 1180, width: '100%', textAlign: 'center', opacity: ramp(t, 9.4, 9.8)}}><Big size={70} color="white">…and hundreds of billions more galaxies</Big></div>
    </AbsoluteFill>
  );
};
export const galaxy: ShortDef = {
  id: 'MilkyWay', title: 'How big is the Milky Way, really?', seconds: 17, source: 'Milky Way ~100,000 light-years (NASA); Neptune orbit ~60 AU',
  lines: [[0, 'Shrink our whole solar system down to the size of a coin.'], [3.2, 'Now zoom out.'], [6.0, 'The Milky Way would stretch from New York to Denver.'], [9.4, "And that's just one galaxy. There are hundreds of billions more."], [13.4, 'Subscribe for more of the universe, to scale.']],
  Scene: GalaxyScene,
};

// ---------- 13 Day length ----------
const DayLenScene = () => {
  const t = useT();
  const rows: [string, number, string][] = [['Jupiter', 9.9, '10 hours'], ['Earth', 23.9, '24 hours'], ['Mars', 24.6, '24 h 37 min'], ['Venus', 243 * 24, '243 days']];
  const max = 243 * 24;
  return (
    <AbsoluteFill>
      <div style={{position: 'absolute', top: 120, width: '100%', textAlign: 'center'}}><Label size={60}>How long is one spin?</Label></div>
      <div style={{position: 'absolute', top: 300, left: 90, right: 90}}>
        {rows.map(([n, h, txt], i) => {
          const at = [8.6, 0.4, 10.6, 2.6][i];
          const w = Math.max(Math.sqrt(h / max), 0.04);
          return (
            <div key={n} style={{marginBottom: 46, opacity: ramp(t, at, at + 0.3)}}>
              <div style={{display: 'flex', justifyContent: 'space-between', fontSize: 48, fontWeight: 700}}><span>{n}</span><span style={{color: GOLD}}>{txt}</span></div>
              <div style={{height: 48, marginTop: 10, width: `${w * 100 * ramp(t, at + 0.2, at + 1.4)}%`, background: n === 'Venus' ? '#e8c07a' : '#4f9dff', borderRadius: 10}} />
            </div>
          );
        })}
        <div style={{opacity: ramp(t, 5.4, 5.8), marginTop: 30}}>
          <div style={{display: 'flex', justifyContent: 'space-between', fontSize: 44, color: DIM}}><span>Venus's year</span><span>225 days</span></div>
          <div style={{height: 20, marginTop: 10, width: `${Math.sqrt(225 / 243) * 100}%`, background: '#ffffff55', borderRadius: 10}} />
        </div>
      </div>
      <div style={{position: 'absolute', top: 1260, width: '100%', textAlign: 'center', opacity: ramp(t, 5.4, 5.8)}}><Label size={54}>On Venus, a day is <span style={{color: GOLD}}>longer than a year</span>.</Label></div>
    </AbsoluteFill>
  );
};
export const daylen: ShortDef = {
  id: 'DayLength', title: 'How long is a day on each planet?', seconds: 17.5, source: 'NASA Planetary Fact Sheet (rotation periods)',
  lines: [[0, 'Earth spins once every 24 hours.'], [2.6, 'Venus takes 243 Earth days.'], [5.4, 'But it orbits the Sun in just 225. So a day there is longer than a year.'], [8.6, 'Jupiter is the opposite: about ten hours.'], [10.6, 'Mars is our closest match.'], [14.0, 'Subscribe for more of the universe, to scale.']],
  Scene: DayLenScene,
};

// ---------- 14 How hot is the Sun ----------
const HeatScene = () => {
  const t = useT();
  // log scale: 1,000 °C (bottom) .. 100 million (top)
  const yOf = (c: number) => 1380 - ((Math.log10(c) - 3) / 5) * 1000;
  const marks: [number, string, string, number][] = [[5500, 'Surface', '5,500 °C', 0], [15000000, 'Core', '15 million °C', 3.0], [1000000, 'Corona (outer atmosphere)', '1+ million °C', 6.4]];
  const shown = marks.filter((m) => t >= m[3]);
  const top = Math.min(...shown.map((m) => yOf(m[0])));
  return (
    <AbsoluteFill>
      <div style={{position: 'absolute', top: 110, width: '100%', textAlign: 'center'}}><Label size={60}>How hot is the Sun?</Label></div>
      <div style={{position: 'absolute', left: 180, top: 360, width: 60, height: 1020, borderRadius: 30, background: '#ffffff14'}} />
      <div style={{position: 'absolute', left: 180, top: top, width: 60, height: 1380 - top, borderRadius: 30, background: 'linear-gradient(#ff3b1f, #ffd84d)', transition: 'none'}} />
      {marks.map(([c, n, txt, at]) => (
        <div key={n} style={{position: 'absolute', left: 280, top: yOf(c) - 40, opacity: ramp(t, at, at + 0.3)}}>
          <div style={{fontSize: 42, color: DIM}}>{n}</div><div style={{fontSize: 64, fontWeight: 800, color: GOLD}}>{txt}</div>
        </div>
      ))}
      <div style={{position: 'absolute', top: 1420, width: '100%', textAlign: 'center', fontSize: 30, color: DIM}}>log scale</div>
      <div style={{position: 'absolute', top: 260, width: '100%', textAlign: 'center', opacity: ramp(t, 10.4, 10.8)}}><Label size={46}>Hotter than the surface below it. Still a mystery.</Label></div>
    </AbsoluteFill>
  );
};
export const heat: ShortDef = {
  id: 'SunHeat', title: 'How hot is the Sun?', seconds: 18, source: 'NASA Sun facts',
  lines: [[0, "The Sun's surface is about 5,500 degrees."], [3.0, 'Its core? 15 million.'], [6.4, 'But here is the weird part. Its outer atmosphere is over a million degrees,'], [10.4, 'far hotter than the surface beneath it. Scientists are still working out why.'], [14.6, 'Subscribe for more of the universe, to scale.']],
  Scene: HeatScene,
};
