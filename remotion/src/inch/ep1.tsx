import React from 'react';
import {AbsoluteFill, interpolate} from 'remotion';
import {Big, DIM, GOLD, Label, ramp, ShortDef, usePop, useT} from '../kit';
import {Inch, Mood} from './Inch';

const CX = 540, CY = 760, R = 280;

/** Something placed on a circle around Earth, standing on it and turned to match the surface. */
const OnCircle: React.FC<{deg: number; r: number; children: React.ReactNode}> = ({deg, r, children}) => {
  const a = (deg * Math.PI) / 180;
  const x = CX + r * Math.sin(a), y = CY - r * Math.cos(a);
  return (
    <div style={{position: 'absolute', left: x, top: y, width: 0, height: 0, transform: `rotate(${deg}deg)`}}>
      {children}
    </div>
  );
};

const Jet = () => (
  <svg width={90} height={60} viewBox="0 0 90 60" style={{position: 'absolute', left: CX - 45, top: CY - 30}}>
    <path d="M 5 30 L 85 26 L 85 34 Z" fill="#e8ecf5" />
    <path d="M 40 29 L 25 5 L 35 5 L 58 29 Z M 40 31 L 25 55 L 35 55 L 58 31 Z" fill="#c4cadb" />
    <path d="M 8 30 L 2 18 L 10 18 L 18 29 Z" fill="#c4cadb" />
  </svg>
);
const Station = () => (
  <svg width={120} height={60} viewBox="0 0 120 60" style={{position: 'absolute', left: CX - 60, top: CY - 30}}>
    <rect x={5} y={8} width={30} height={44} fill="#3d6fd9" stroke="#9fb7ff" strokeWidth={2} />
    <rect x={85} y={8} width={30} height={44} fill="#3d6fd9" stroke="#9fb7ff" strokeWidth={2} />
    <rect x={35} y={27} width={50} height={6} fill="#dfe3ee" />
    <rect x={50} y={18} width={20} height={24} rx={4} fill="#f2f4f8" />
  </svg>
);

const Ep1Scene = () => {
  const t = useT();
  const intro = usePop(0.2);
  const zoom = ramp(t, 2.8, 4.6); // big close-up Inch → tiny Inch on top of Earth
  const lap = ramp(t, 5.8, 9.4) + ramp(t, 9.6, 17.0) * 0.35; // walking around the equator
  const deg = lap * 360;
  const mood: Mood = t < 2.8 ? (t > 1.2 ? 'proud' : 'happy') : t < 5.8 ? 'determined' : t > 20.4 ? 'shock' : t > 13.6 ? 'tired' : 'determined';
  const walking = t > 5.8 && t < 17.0;
  // close-up Inch, then Inch walking on the planet
  const bigS = 380 * Math.min(intro, 1.05);
  const km = Math.round(40075 * ramp(t, 5.8, 9.4));
  const steps = Math.round(1578 * ramp(t, 9.6, 12.0));
  const days = Math.round(334 * ramp(t, 13.6, 16.4));
  const jet = ramp(t, 17.6, 19.8), iss = ramp(t, 20.2, 21.2);
  return (
    <AbsoluteFill>
      {/* close-up intro */}
      {zoom < 1 ? (
        <div style={{opacity: 1 - zoom, transform: `scale(${1 - zoom * 0.7})`, transformOrigin: '540px 520px'}}>
          <div style={{position: 'absolute', top: 210, width: '100%', textAlign: 'center', opacity: ramp(t, 0.3, 0.7)}}>
            <Big size={110} color="white">This is <span style={{color: GOLD}}>Inch</span>.</Big>
            <div style={{opacity: ramp(t, 1.3, 1.7), marginTop: 20}}><Label size={58} color={DIM}>Inch measures things.</Label></div>
          </div>
          <Inch x={430} y={1250} s={bigS} t={t} mood={mood} tape={120 * ramp(t, 1.2, 2.0)} readout={t > 1.6 ? '2.54 cm' : '0 cm'} look={0.6} />
        </div>
      ) : null}

      {/* Earth */}
      <div style={{opacity: zoom}}>
        <div style={{position: 'absolute', top: 150, width: '100%', textAlign: 'center', opacity: 1 - ramp(t, 9.2, 9.6)}}>
          <Label size={58}>Mission: measure <span style={{color: GOLD}}>the whole Earth</span></Label>
        </div>
        <div style={{position: 'absolute', left: CX - R, top: CY - R, width: 2 * R, height: 2 * R, borderRadius: R, background: 'radial-gradient(circle at 35% 30%, #5fa8ff, #1d4f9c 60%, #0b2350)', boxShadow: '0 0 80px 10px rgba(80,150,255,0.25)'}} />
        {/* continents as soft blobs */}
        {[[-90, -60, 140, 90], [40, -110, 110, 150], [60, 80, 160, 80], [-140, 90, 90, 70]].map(([dx, dy, w, h], i) => (
          <div key={i} style={{position: 'absolute', left: CX + dx - w / 2, top: CY + dy - h / 2, width: w, height: h, borderRadius: '45% 55% 40% 60%', background: '#3f9b5a', opacity: 0.85}} />
        ))}
        {/* tape laid around the equator */}
        <svg width={1080} height={1920} style={{position: 'absolute', left: 0, top: 0}}>
          <circle cx={CX} cy={CY} r={R + 8} fill="none" stroke={GOLD} strokeWidth={14} strokeDasharray={`${2 * Math.PI * (R + 8) * Math.min(lap, 1)} 99999`} transform={`rotate(-90 ${CX} ${CY})`} opacity={0.95} />
        </svg>
        <OnCircle deg={deg} r={R + 6}>
          <Inch x={0} y={0} s={110} t={t} mood={mood} walk={walking ? 1 : 0} sweat={t > 13.6 && t < 20.4} readout={t > 9.4 ? '40,075km' : `${km.toLocaleString('en-US')}km`} look={t > 20.4 ? -0.8 : 0.6} />
        </OnCircle>
        {/* jet and station laps */}
        {t > 17.4 && t < 20.4 ? (
          <div style={{transform: `rotate(${jet * 360}deg)`, transformOrigin: `${CX}px ${CY}px`, position: 'absolute', inset: 0}}>
            <div style={{position: 'absolute', inset: 0, transform: `translateY(-${R + 70}px)`}}><Jet /></div>
          </div>
        ) : null}
        {t > 20.0 ? (
          <div style={{transform: `rotate(${iss * 720}deg)`, transformOrigin: `${CX}px ${CY}px`, position: 'absolute', inset: 0}}>
            <div style={{position: 'absolute', inset: 0, transform: `translateY(-${R + 110}px)`}}><Station /></div>
          </div>
        ) : null}

        {/* counter */}
        <div style={{position: 'absolute', top: 1170, width: '100%', textAlign: 'center'}}>
          {t < 9.6 ? (
            <div style={{opacity: ramp(t, 5.8, 6.2)}}><Big size={100}>{km.toLocaleString('en-US')} km</Big><Label size={44} color={DIM}>all the way around</Label></div>
          ) : t < 13.6 ? (
            <div><Big size={100}>{(steps / 1000).toFixed(2)} billion</Big><Label size={44} color={DIM}>one-inch steps</Label></div>
          ) : null}
        </div>
        {/* who gets around fastest */}
        {t > 13.6 ? (
          <div style={{position: 'absolute', top: 1180, left: 110, right: 110}}>
            {[
              ['Walking, nonstop', `${days} days`, 13.6, GOLD],
              ['Jet', 'about 2 days', 17.6, '#e8ecf5'],
              ['Space station', '90 minutes', 20.2, '#7fa8ff'],
            ].map(([who, time, at, c]) => (
              <div key={who as string} style={{display: 'flex', justifyContent: 'space-between', alignItems: 'baseline', marginBottom: 26, opacity: ramp(t, (at as number), (at as number) + 0.4), transform: `translateX(${(1 - ramp(t, at as number, (at as number) + 0.4)) * 60}px)`}}>
                <Label size={48} color={DIM}>{who}</Label>
                <div style={{fontSize: 62, fontWeight: 800, color: c as string, fontVariantNumeric: 'tabular-nums'}}>{time}</div>
              </div>
            ))}
          </div>
        ) : null}
        <div style={{position: 'absolute', top: 150, width: '100%', textAlign: 'center', opacity: ramp(t, 23.0, 23.4)}}>
          <Label size={58} color={GOLD}>Next: Inch vs the Sun</Label>
        </div>
      </div>
    </AbsoluteFill>
  );
};

export const inch1: ShortDef = {
  id: 'Inch1', title: 'How long would it take to walk around the Earth?', seconds: 28.5, endAt: 25.4,
  source: 'NASA Earth fact sheet (equator 40,075 km); ISS orbit about 92 min',
  lines: [
    [0, 'This is Inch. Inch measures things.'],
    [2.8, 'Today, Inch wants to measure the whole Earth.'],
    [5.8, "All the way around, that's 40,075 kilometers."],
    [9.6, "Inch's steps are one inch long. That's 1.6 billion steps."],
    [13.6, 'Even at your walking speed, nonstop, it takes 334 days.'],
    [17.6, 'A jet does it in about two days.'],
    [20.2, 'The space station? Ninety minutes.'],
    [23.0, "Next, Inch tries the Sun. Subscribe so you don't miss it."],
  ],
  Scene: Ep1Scene,
};
