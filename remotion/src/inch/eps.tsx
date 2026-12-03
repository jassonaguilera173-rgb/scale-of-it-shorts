import React from 'react';
import {AbsoluteFill, interpolate} from 'remotion';
import {Ball, Big, DIM, GOLD, Label, ramp, ShortDef, SUN, useT} from '../kit';
import {Inch} from './Inch';

const fmt = (v: number) => Math.round(v).toLocaleString('en-US');
const Top: React.FC<{t: number; a: number; b?: number; children: React.ReactNode; y?: number}> = ({t, a, b = 99, children, y = 150}) => (
  <div style={{position: 'absolute', top: y, left: 60, right: 60, textAlign: 'center', opacity: ramp(t, a, a + 0.4) * (1 - ramp(t, b - 0.3, b))}}>{children}</div>
);
const Counter: React.FC<{t: number; a: number; b?: number; big: React.ReactNode; small: string; y?: number}> = ({t, a, b = 99, big, small, y = 1170}) => (
  <div style={{position: 'absolute', top: y, width: '100%', textAlign: 'center', opacity: ramp(t, a, a + 0.3) * (1 - ramp(t, b - 0.3, b))}}>
    <Big size={96}>{big}</Big>
    <Label size={44} color={DIM}>{small}</Label>
  </div>
);
/** Places children on a circle around (cx, cy), turned to stand on its surface. */
const OnCircle: React.FC<{cx: number; cy: number; deg: number; r: number; children: React.ReactNode}> = ({cx, cy, deg, r, children}) => {
  const a = (deg * Math.PI) / 180;
  return <div style={{position: 'absolute', left: cx + r * Math.sin(a), top: cy - r * Math.cos(a), width: 0, height: 0, transform: `rotate(${deg}deg)`}}>{children}</div>;
};
const Earth: React.FC<{x: number; y: number; r: number; o?: number}> = ({x, y, r, o = 1}) => (
  <div style={{position: 'absolute', left: x - r, top: y - r, width: 2 * r, height: 2 * r, borderRadius: r, opacity: o, background: 'radial-gradient(circle at 35% 30%, #5fa8ff, #1d4f9c 60%, #0b2350)', overflow: 'hidden'}}>
    <div style={{position: 'absolute', left: '20%', top: '25%', width: '30%', height: '22%', borderRadius: '45% 55% 40% 60%', background: '#3f9b5a'}} />
    <div style={{position: 'absolute', left: '58%', top: '18%', width: '20%', height: '36%', borderRadius: '45% 55% 40% 60%', background: '#3f9b5a'}} />
    <div style={{position: 'absolute', left: '45%', top: '62%', width: '34%', height: '16%', borderRadius: '45% 55% 40% 60%', background: '#3f9b5a'}} />
  </div>
);
const Stars: React.FC<{t: number; n?: number}> = ({t, n = 90}) => (
  <>
    {Array.from({length: n}).map((_, i) => {
      const x = (i * 397) % 1080, y = (i * 691) % 1440;
      return <div key={i} style={{position: 'absolute', left: x, top: y, width: 3, height: 3, borderRadius: 2, background: 'white', opacity: 0.25 + 0.35 * Math.abs(Math.sin(t * 1.3 + i))}} />;
    })}
  </>
);

// ---------- Episode 2: stack Earths to the Sun ----------
const Ep2Scene = () => {
  const t = useT();
  const zoom = ramp(t, 10.4, 13.0);
  const groundY = 1100, sunY = 330;
  const n = 11700 * Math.pow(ramp(t, 10.4, 16.0), 2);
  const light = ramp(t, 16.6, 20.0);
  const bigR = 60;
  const stackN = Math.min(6, Math.floor(1 + ramp(t, 4.0, 9.5) * 6));
  return (
    <AbsoluteFill>
      <Top t={t} a={0.1} b={10.2}><Label size={58}>Plan: stack Earths <span style={{color: GOLD}}>all the way to the Sun</span></Label></Top>
      {/* close-up: Inch with a few big Earths */}
      <div style={{opacity: 1 - zoom}}>
        {Array.from({length: stackN}).map((_, i) => <Earth key={i} x={640} y={groundY - bigR - i * 2 * bigR} r={bigR} />)}
        <Inch x={430} y={groundY} s={170} t={t} mood={t > 7 ? 'determined' : 'happy'} tape={ramp(t, 4.0, 5.0) * 60} readout={t > 5 ? '12,742km' : '0 cm'} look={0.8} />
        <Top t={t} a={4.0} b={10.2} y={1170}><Label size={50}>1 Earth = <span style={{color: GOLD}}>12,742 km</span> wide</Label></Top>
        <Top t={t} a={7.0} b={10.2} y={1250}><Label size={50}>Sun = <span style={{color: GOLD}}>150 million km</span> away</Label></Top>
      </div>
      {/* zoomed out: a thin line of Earths reaching up to the Sun */}
      <div style={{opacity: zoom}}>
        <Ball x={540} y={sunY - 100} r={110} color={SUN} glow />
        <div style={{position: 'absolute', left: 534, width: 12, top: groundY - (groundY - sunY + 10) * Math.min(1, n / 11700), height: (groundY - sunY + 10) * Math.min(1, n / 11700), background: 'repeating-linear-gradient(#4f9dff 0 8px, #2a5fb0 8px 12px)', borderRadius: 6}} />
        <Inch x={460} y={groundY + 10} s={90} t={t} mood={t > 13 ? 'tired' : 'determined'} sweat={t > 13} readout={`${fmt(n)}`} look={0.8} />
        {/* sunlight racing down */}
        {t > 16.6 ? <Ball x={540} y={interpolate(light, [0, 1], [sunY, groundY])} r={18} color="#fff6b0" glow /> : null}
      </div>
      <Counter t={t} a={10.4} b={16.6} big={`${fmt(n)}`} small="Earths in a line" />
      <Counter t={t} a={16.6} big={`${Math.floor(light * 500 / 60)}:${String(Math.floor(light * 500) % 60).padStart(2, '0')}`} small="for sunlight to make the trip" />
      <Top t={t} a={20.6} y={1330}><Label size={58} color={GOLD}>Next: Inch climbs Mars</Label></Top>
    </AbsoluteFill>
  );
};
export const inch2: ShortDef = {
  id: 'Inch2', title: 'How many Earths would you stack to reach the Sun?', seconds: 28.0, endAt: 25.0, voiceAt: [0, 4.85, 9.11, 12.09, 15.06, 16.91, 21.31],
  source: 'NASA (Earth 12,742 km across; Sun 149.6 million km away)',
  lines: [
    [0, 'Inch has a new plan: stack Earths like blocks, all the way to the Sun.'],
    [4.0, 'One Earth is 12,742 kilometers wide.'],
    [7.0, 'The Sun is 150 million kilometers away.'],
    [10.4, "That's about 11,700 Earths in a line."],
    [14.0, 'Inch places them one by one.'],
    [16.6, 'Sunlight makes the same trip in 8 minutes and 20 seconds.'],
    [20.6, 'Next, Inch climbs the tallest mountain in the solar system. Subscribe to see it.'],
  ],
  Scene: Ep2Scene,
};

// ---------- Episode 3: Olympus Mons ----------
const Ep3Scene = () => {
  const t = useT();
  const PX = 0.03, ground = 1080;
  const ev = 8849 * PX, om = 21900 * PX;
  const mars = ramp(t, 2.4, 3.4);
  const stack = ramp(t, 8.2, 9.6);
  const base = ramp(t, 11.6, 12.4) * (1 - ramp(t, 15.0, 15.4));
  return (
    <AbsoluteFill>
      <AbsoluteFill style={{background: 'linear-gradient(#2a1410 0%, #07080f 70%)', opacity: mars}} />
      <Top t={t} a={0.1} b={2.4}><Label size={64}>Inch thinks Everest is big.</Label></Top>
      <Top t={t} a={2.6} b={15.2}><Label size={64}>Then Inch goes to <span style={{color: '#e0704a'}}>Mars</span>.</Label></Top>
      <div style={{opacity: 1 - ramp(t, 15.0, 15.4)}}>
        <div style={{position: 'absolute', left: 0, right: 0, top: ground, height: 12, background: mars > 0.5 ? '#8a3b22' : '#555b70'}} />
        {/* Olympus Mons: a wide, gentle shield */}
        <svg width={1080} height={1920} style={{position: 'absolute', left: 0, top: 0, opacity: mars}}>
          <path d={`M -200 ${ground} Q 540 ${ground - om * 2 * ramp(t, 4.6, 6.4)} 1280 ${ground} Z`} fill="#b3532f" />
          <path d={`M 470 ${ground - om * ramp(t, 4.6, 6.4) + 4} L 610 ${ground - om * ramp(t, 4.6, 6.4) + 4}`} stroke="#7a2e18" strokeWidth={8} />
        </svg>
        {/* Everest(s) */}
        {[0, 1, 2].map((i) => {
          const show = i === 0 ? 1 : stack * (i === 1 ? 1 : 0.5);
          const h = i === 2 ? ev * 0.5 : ev;
          const y = ground - ev * i;
          return show > 0 ? (
            <div key={i} style={{position: 'absolute', left: 150, top: y - h, width: 0, height: 0, opacity: Math.min(1, show * 2), borderLeft: '90px solid transparent', borderRight: '90px solid transparent', borderBottom: `${h}px solid ${i ? '#c9ccd8' : '#8a8f9e'}`}} />
          ) : null;
        })}
        <div style={{position: 'absolute', left: 60, top: ground + 30, fontSize: 36, color: DIM}}>Everest 8.8 km</div>
        <div style={{position: 'absolute', left: 560, top: ground - om - 90, fontSize: 44, fontWeight: 800, color: GOLD, opacity: ramp(t, 5.6, 6.0)}}>Olympus Mons ≈ 22 km</div>
        <div style={{position: 'absolute', left: 60, top: ground - 2.5 * ev - 70, fontSize: 40, fontWeight: 700, color: 'white', opacity: stack}}>2.5 Everests</div>
        <Inch x={800} y={ground} s={80} t={t} mood={t > 4.6 ? 'shock' : 'proud'} look={-0.6} />
      </div>
      {/* base width vs Arizona */}
      <div style={{position: 'absolute', top: 1170, left: 110, right: 110, opacity: base}}>
        {[['Olympus Mons base', 600, '#b3532f'], ['Arizona', 540, '#7a8399']].map(([n, v, c]) => (
          <div key={n as string} style={{marginBottom: 24}}>
            <Label size={44}>{n} · <span style={{color: GOLD}}>~{v as number} km</span></Label>
            <div style={{height: 46, marginTop: 8, width: `${((v as number) / 600) * 100 * ramp(t, 11.8, 12.8)}%`, background: c as string, borderRadius: 10}} />
          </div>
        ))}
      </div>
      {/* the curve of Mars hides the summit */}
      <div style={{opacity: ramp(t, 15.4, 15.9)}}>
        <svg width={1080} height={1920} style={{position: 'absolute', left: 0, top: 0}}>
          <circle cx={540} cy={2700} r={1900} fill="#8a3b22" />
          <path d="M 330 820 Q 540 770 750 820" fill="#b3532f" />
          <line x1={140} y1={860} x2={760} y2={760} stroke={GOLD} strokeWidth={4} strokeDasharray="14 10" opacity={ramp(t, 16.4, 17.2)} />
        </svg>
        <div style={{position: 'absolute', left: 60, right: 60, top: 240, textAlign: 'center'}}><Label size={56}>From the edge, the summit is <span style={{color: GOLD}}>below the horizon</span></Label></div>
        <Inch x={140} y={872} s={80} t={t} mood="shock" look={0.8} />
      </div>
      <Top t={t} a={20.4} y={1250}><Label size={58} color={GOLD}>Next: Inch vs the Sun</Label></Top>
    </AbsoluteFill>
  );
};
export const inch3: ShortDef = {
  id: 'Inch3', title: 'How tall is the tallest mountain in the solar system?', seconds: 26.0, endAt: 23.6, voiceAt: [0, 2.5, 4.7, 8.3, 11.7, 15.5, 20.87],
  source: 'NASA Mars facts (Olympus Mons about 21.9 km high, about 600 km wide)',
  lines: [
    [0, 'Inch thinks Everest is big.'],
    [2.4, 'Then Inch goes to Mars.'],
    [4.6, 'Olympus Mons is about 22 kilometers tall.'],
    [8.2, "That's two and a half Everests stacked up."],
    [11.6, 'Its base is about as wide as the state of Arizona.'],
    [15.4, 'From its edge, the summit is so far away it hides behind the curve of Mars.'],
    [20.4, 'Next, Inch tries to wrap a tape around the Sun. Subscribe.'],
  ],
  Scene: Ep3Scene,
};

// ---------- Episode 4: a tape around the Sun ----------
const Ep4Scene = () => {
  const t = useT();
  const CX = 540, CY = 760, R = 330;
  const lap = ramp(t, 5.0, 12.4) + ramp(t, 12.4, 16.4) * 0.15;
  const km = 4.37 * ramp(t, 5.0, 8.6);
  const yrs = 100 * ramp(t, 12.4, 15.6);
  const out = t > 16.4;
  return (
    <AbsoluteFill>
      <Top t={t} a={0.1} b={2.8}><Label size={58}>Inch's longest tape went <span style={{color: '#4f9dff'}}>around the Earth</span>.</Label></Top>
      <Top t={t} a={2.8} b={19.4}><Label size={58}>Now Inch wants to <span style={{color: GOLD}}>wrap the Sun</span>.</Label></Top>
      <Ball x={CX} y={CY} r={R} color={SUN} glow style={{opacity: ramp(t, 2.6, 3.4)}} />
      <svg width={1080} height={1920} style={{position: 'absolute', left: 0, top: 0}}>
        <circle cx={CX} cy={CY} r={R + 8} fill="none" stroke="#fff3b0" strokeWidth={12} strokeDasharray={`${2 * Math.PI * (R + 8) * Math.min(lap, 1)} 99999`} transform={`rotate(-90 ${CX} ${CY})`} />
      </svg>
      {/* Earth to scale beside the Sun */}
      <Earth x={CX + R + 90} y={CY - R - 30} r={3} o={ramp(t, 9.0, 9.4)} />
      <div style={{position: 'absolute', left: CX + R - 40, top: CY - R - 100, fontSize: 34, color: '#8fc0ff', opacity: ramp(t, 9.0, 9.4)}}>← Earth</div>
      {t < 2.8 ? (
        <div style={{opacity: 1 - ramp(t, 2.2, 2.8)}}>
          <Earth x={CX} y={CY} r={200} />
          <Inch x={CX - 60} y={CY + 330} s={160} t={t} mood="proud" tape={110} readout="40,075km" />
        </div>
      ) : (
        <OnCircle cx={CX} cy={CY} deg={lap * 360} r={R + 14}>
          <Inch x={0} y={0} s={100} t={t} mood={out ? 'shock' : t > 12.4 ? 'tired' : 'determined'} walk={t > 5 && t < 16.4 ? 1 : 0} sweat={t > 12.4 && !out} readout={out ? 'ERR' : `${km.toFixed(2)}M km`} look={0.6} />
        </OnCircle>
      )}
      <Counter t={t} a={5.0} b={9.0} big={`${km.toFixed(1)} million km`} small="around the Sun's middle" />
      <Counter t={t} a={9.0} b={12.4} big="109" small="trips around the Earth" />
      <Counter t={t} a={12.4} b={16.4} big={`${Math.round(yrs)} years`} small="walking nonstop" />
      <Counter t={t} a={16.4} b={19.6} big="Out of tape." small="Way out of tape." />
      <Top t={t} a={19.6} y={1200}><Label size={58} color={GOLD}>Next: Inch digs through the Earth</Label></Top>
    </AbsoluteFill>
  );
};
export const inch4: ShortDef = {
  id: 'Inch4', title: 'How long is a tape that wraps around the Sun?', seconds: 25.5, endAt: 22.3, voiceAt: [0, 3.57, 5.93, 10.64, 13.5, 16.72, 19.7],
  source: 'NASA Sun fact sheet (radius 696,000 km)',
  lines: [
    [0, "Inch's longest tape went around the Earth."],
    [2.8, 'Now Inch wants to wrap the Sun.'],
    [5.0, 'Around its middle, the Sun is 4.4 million kilometers.'],
    [9.0, "That's 109 trips around the Earth."],
    [12.4, 'Walking nonstop, Inch would need about 100 years.'],
    [16.4, 'Inch would need more tape. A lot more tape.'],
    [19.6, 'Next, Inch digs straight through the Earth. Subscribe.'],
  ],
  Scene: Ep4Scene,
};

// ---------- Episode 5: falling through the Earth ----------
const Ep5Scene = () => {
  const t = useT();
  const CX = 540, CY = 780, R = 330;
  const dig = ramp(t, 0.6, 3.0);
  // one pass top → bottom from 7.8 to 14.2 (fast in the middle), then back up after 18
  const p1 = interpolate(t, [7.8, 14.2], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  const p2 = interpolate(t, [18.0, 21.0], [0, 0.6], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  const y = t < 18 ? CY - R * Math.cos(Math.PI * p1) : CY + R * Math.cos(Math.PI * p2);
  const jumpIn = ramp(t, 6.0, 7.6);
  const inchY = t < 7.8 ? CY - R - 4 + jumpIn * 4 : y + 40;
  const mins = Math.round(38 * p1);
  return (
    <AbsoluteFill>
      <Top t={t} a={0.1} b={6.0}><Label size={58}>Inch digs a hole <span style={{color: GOLD}}>straight through the Earth</span>.</Label></Top>
      {/* cut-away Earth */}
      {[[1, '#3f6fb8'], [0.97, '#8a5a3a'], [0.55, '#d9682b'], [0.19, '#ffcc4d']].map(([f, c], i) => (
        <div key={i} style={{position: 'absolute', left: CX - R * (f as number), top: CY - R * (f as number), width: 2 * R * (f as number), height: 2 * R * (f as number), borderRadius: '50%', background: c as string}} />
      ))}
      <div style={{position: 'absolute', left: CX - 22, top: CY - R, width: 44, height: 2 * R * dig, background: '#0b0c14', borderRadius: 8}} />
      <div style={{position: 'absolute', left: 0, right: 0, textAlign: 'center', top: CY + R + 24, fontSize: 40, color: GOLD, fontWeight: 800, opacity: ramp(t, 2.8, 3.2) * (1 - ramp(t, 7.4, 7.8))}}>12,742 km</div>
      <Inch x={CX} y={inchY} s={70} t={t} mood={t > 7.8 && t < 14.2 ? 'shock' : t > 14.2 && t < 18 ? 'proud' : 'determined'} jump={t > 6 && t < 7.8 ? jumpIn : 0} look={0} />
      <Counter t={t} a={7.8} b={18.0} big={`${mins} min`} small="falling" />
      <Counter t={t} a={18.0} b={21.2} big="Forever." small="(with no air to slow it down)" />
      <Top t={t} a={21.2} y={1200}><Label size={58} color={GOLD}>Next: Inch drives to a star</Label></Top>
    </AbsoluteFill>
  );
};
export const inch5: ShortDef = {
  id: 'Inch5', title: 'What if you fell through a hole in the Earth?', seconds: 26.5, endAt: 24.6, voiceAt: [0, 3.31, 7.55, 8.82, 12.79, 15.48, 19.06, 22.6],
  source: 'Klotz, American Journal of Physics 83, 231 (2015): about 38 minutes',
  lines: [
    [0, 'Inch digs a hole straight through the Earth.'],
    [3.0, '12,742 kilometers to the other side.'],
    [6.0, 'Inch jumps in.'],
    [7.8, 'Gravity pulls Inch faster and faster toward the center,'],
    [11.4, 'then slows Inch down on the way up.'],
    [14.2, 'About 38 minutes later, Inch pops out the other side.'],
    [18.0, 'With no air to slow it down, Inch falls back. Forever.'],
    [21.2, 'Next, Inch drives to the nearest star. Subscribe.'],
  ],
  Scene: Ep5Scene,
};

// ---------- Episode 6: driving to the nearest star ----------
const Car: React.FC<{x: number; y: number; t: number}> = ({x, y, t}) => (
  <svg width={260} height={130} viewBox="0 0 260 130" style={{position: 'absolute', left: x - 130, top: y - 120}}>
    <path d="M 20 90 L 40 50 L 110 40 L 150 10 L 210 10 L 240 50 L 250 90 Z" fill="#e34b4b" />
    <rect x={160} y={18} width={42} height={30} rx={6} fill="#bfe3ff" />
    {[70, 200].map((cx) => (
      <g key={cx} transform={`rotate(${t * 720} ${cx} 98)`}>
        <circle cx={cx} cy={98} r={24} fill="#2b2f45" />
        <rect x={cx - 3} y={78} width={6} height={40} fill="#666b80" />
      </g>
    ))}
  </svg>
);
const Ep6Scene = () => {
  const t = useT();
  const drive = ramp(t, 10.0, 16.0);
  const yrs = 46 * ramp(t, 13.2, 15.8);
  const road = 1000;
  return (
    <AbsoluteFill>
      <Stars t={t} />
      <Top t={t} a={0.1} b={5.4}><Label size={60}>Inch gets a car.</Label><div style={{opacity: ramp(t, 1.8, 2.2), marginTop: 14}}><Label size={52} color={DIM}>Destination: <span style={{color: '#ff7a6b'}}>Proxima Centauri</span></Label></div></Top>
      <Top t={t} a={5.6} b={16.0}><Label size={56}>4.2 light-years = <span style={{color: GOLD}}>40 trillion km</span></Label></Top>
      <div style={{position: 'absolute', left: 60, right: 60, top: road, height: 4, background: 'repeating-linear-gradient(90deg, #ffffff55 0 30px, transparent 30px 60px)'}} />
      <Ball x={960} y={road - 40} r={44} color="radial-gradient(circle, #ffb3a1, #e0452b)" glow />
      <div style={{position: 'absolute', left: 820, top: road + 30, fontSize: 34, color: '#ff9c8c'}}>Proxima</div>
      <div style={{position: 'absolute', left: 0, top: 0}}>
        <Car x={180 + drive * 10} y={road} t={t} />
        <Inch x={260 + drive * 10} y={road - 72} s={60} t={t} mood={t > 13.2 ? 'tired' : 'determined'} sweat={t > 13.2} readout="100 km/h" look={0.8} />
      </div>
      <div style={{position: 'absolute', left: 410, top: road - 60, fontSize: 34, color: DIM, opacity: ramp(t, 10.4, 10.8)}}>moved 0.000…% of the way</div>
      <Counter t={t} a={10.0} b={16.0} big={t < 13.2 ? '100 km/h' : `${yrs.toFixed(0)} million years`} small={t < 13.2 ? 'nonstop, highway speed' : 'to arrive'} />
      <div style={{position: 'absolute', top: 1170, left: 110, right: 110, opacity: ramp(t, 16.0, 16.4) * (1 - ramp(t, 19.1, 19.4))}}>
        <Label size={48}>46 million years ago</Label>
        <div style={{height: 14, marginTop: 20, background: '#2b2f45', borderRadius: 7, position: 'relative'}}>
          <div style={{position: 'absolute', right: 0, width: `${(0.3 / 46) * 100}%`, minWidth: 8, height: 14, background: GOLD, borderRadius: 7}} />
        </div>
        <div style={{display: 'flex', justifyContent: 'space-between', marginTop: 14}}><Label size={36} color={DIM}>Inch leaves</Label><Label size={36} color={GOLD}>humans appear</Label></div>
      </div>
      <Top t={t} a={19.4} y={1200}><Label size={58} color={GOLD}>Next: what is a light-year?</Label></Top>
    </AbsoluteFill>
  );
};
export const inch6: ShortDef = {
  id: 'Inch6', title: 'How long would it take to drive to the nearest star?', seconds: 25.0, endAt: 22.6, voiceAt: [0, 1.9, 5.94, 10.22, 13.73, 16.1, 19.6],
  source: 'ESO / NASA (Proxima Centauri 4.24 light-years)',
  lines: [
    [0, 'Inch gets a car.'],
    [1.8, 'Destination: Proxima Centauri, the closest star after the Sun.'],
    [5.6, "It's 4.2 light-years away. That's 40 trillion kilometers."],
    [10.0, 'At highway speed, 100 kilometers an hour, nonstop,'],
    [13.2, 'it takes 46 million years.'],
    [16.0, "If Inch had left that long ago, humans wouldn't exist yet."],
    [19.4, 'Next, Inch finds out what a light-year really is. Subscribe.'],
  ],
  Scene: Ep6Scene,
};

// ---------- Episode 7: a light-year ----------
const Ep7Scene = () => {
  const t = useT();
  const CX = 540, CY = 700, R = 220;
  const fast = t > 4.6 && t < 8.8;
  const ang = (t - 4.6) * 7.5 * 2 * Math.PI * 0.12; // slowed down so the eye can follow
  const trillion = 9.46 * ramp(t, 8.8, 11.6);
  const yrs = 216 * ramp(t, 12.6, 15.6);
  return (
    <AbsoluteFill>
      <Stars t={t} n={140} />
      <Top t={t} a={0.1} b={4.4}><Label size={60}>Inch keeps hearing <span style={{color: GOLD}}>"light-year"</span>.</Label><div style={{opacity: ramp(t, 2.6, 3.0), marginTop: 14}}><Label size={52} color={DIM}>So Inch tries to walk one.</Label></div></Top>
      <div style={{opacity: 1 - ramp(t, 16.0, 16.4)}}>
        <Earth x={CX} y={CY} r={R} />
        {fast ? <Ball x={CX + (R + 40) * Math.cos(ang)} y={CY + (R + 40) * Math.sin(ang)} r={14} color="#fff6b0" glow /> : null}
        <OnCircle cx={CX} cy={CY} deg={t > 12.6 ? (t - 12.6) * 12 : 0} r={R + 6}>
          <Inch x={0} y={0} s={90} t={t} mood={t > 12.6 ? 'tired' : fast ? 'shock' : 'determined'} walk={t > 12.6 && t < 16 ? 1 : 0} sweat={t > 12.6} readout={t > 8.8 ? 'ERR' : '0 cm'} look={0.6} />
        </OnCircle>
      </div>
      <Counter t={t} a={4.6} b={8.8} big="7.5 laps" small="around Earth, every second (light)" />
      <Counter t={t} a={8.8} b={12.6} big={`${trillion.toFixed(2)} trillion km`} small="in one year = 1 light-year" />
      <Counter t={t} a={12.6} b={16.4} big={`${Math.round(yrs)} million years`} small="for Inch, walking nonstop" />
      <Top t={t} a={16.4} b={20.0} y={760}><Label size={60}>The light from many stars you see tonight <span style={{color: GOLD}}>left before you were born</span>.</Label></Top>
      <Top t={t} a={20.0} y={760}><Big size={92}>Inch needs a bigger tape.</Big></Top>
      {t > 19.6 ? <Inch x={540} y={1250} s={200} t={t} mood="determined" tape={140 * ramp(t, 20.0, 21.0)} readout="ERR" look={0.4} /> : null}
    </AbsoluteFill>
  );
};
export const inch7: ShortDef = {
  id: 'Inch7', title: 'How long is a light-year, really?', seconds: 27.5, endAt: 23.6, voiceAt: [0, 2.7, 5.29, 9.12, 13.32, 17.87, 21.86],
  source: 'IAU (1 light-year = 9.46 trillion km)',
  lines: [
    [0, 'Inch keeps hearing the word light-year.'],
    [2.6, 'So Inch tries to walk one.'],
    [4.6, 'Light goes around the Earth seven and a half times every second.'],
    [8.8, 'In one year, it covers 9.5 trillion kilometers.'],
    [12.6, 'Walking nonstop, Inch would need 216 million years.'],
    [16.4, 'The light from many stars you see tonight left before you were born.'],
    [20.0, 'Inch needs a bigger tape. Subscribe for more of the universe, to scale.'],
  ],
  Scene: Ep7Scene,
};

export const INCH_EPS = [inch2, inch3, inch4, inch5, inch6, inch7];
