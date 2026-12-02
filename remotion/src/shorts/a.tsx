import React from 'react';
import {AbsoluteFill, interpolate} from 'remotion';
import {Ball, Big, Center, DIM, GOLD, Label, ramp, ShortDef, SUN, usePop, useT, window01} from '../kit';

const num = (v: number) => Math.round(v).toLocaleString('en-US');

// ---------- 01 Speed ----------
const Row: React.FC<{y: number; at: number; label: string; to: number; children: React.ReactNode}> = ({y, at, label, to, children}) => {
  const t = useT();
  const p = usePop(at);
  return (
    <div style={{position: 'absolute', top: y, left: 60, right: 60, height: 300, display: 'flex', alignItems: 'center', gap: 50, opacity: Math.min(p, 1), transform: `translateX(${(1 - Math.min(p, 1)) * 80}px)`}}>
      <div style={{width: 260, height: 260, position: 'relative'}}>{children}</div>
      <div style={{textAlign: 'left'}}>
        <Label size={44} color={DIM}>{label}</Label>
        <Big size={92}>{num(to * ramp(t, at, at + 1.6))}</Big>
        <Label size={40} color={DIM}>km/h</Label>
      </div>
    </div>
  );
};
const SpeedScene = () => {
  const t = useT();
  const a = t * 1.5;
  return (
    <AbsoluteFill>
      <Center style={{opacity: 1 - ramp(t, 3.8, 4.2), justifyContent: 'flex-start', paddingTop: 500}}>
        <Label size={84}>You're sitting still.</Label>
        <div style={{opacity: ramp(t, 1.6, 2.0), marginTop: 40}}><Big size={84}>You're moving faster than a bullet.</Big></div>
      </Center>
      {t > 4 ? (
        <>
          <Row y={160} at={4.2} label="Earth's spin" to={1600}>
            <Ball x={130} y={130} r={110} color="#2d6fd6" />
            <Ball x={130 + 110 * Math.cos(a)} y={130 + 30 * Math.sin(a)} r={14} color={GOLD} style={{opacity: Math.sin(a) > -0.2 ? 1 : 0.2}} />
          </Row>
          <Row y={500} at={8.0} label="Around the Sun" to={107000}>
            <div style={{position: 'absolute', left: 10, top: 10, width: 240, height: 240, borderRadius: 120, border: '2px solid #ffffff33'}} />
            <Ball x={130} y={130} r={36} color={SUN} glow />
            <Ball x={130 + 120 * Math.cos(a * 0.6)} y={130 + 120 * Math.sin(a * 0.6)} r={14} color="#4f9dff" />
          </Row>
          <Row y={840} at={12.4} label="Around the galaxy" to={720000}>
            {Array.from({length: 90}).map((_, i) => {
              const r = 20 + i * 1.2, th = i * 0.35 + (i % 2) * Math.PI;
              return <Ball key={i} x={130 + r * Math.cos(th)} y={130 + r * Math.sin(th) * 0.9} r={3} color="#c9cbe0" style={{opacity: 0.6}} />;
            })}
            <Ball x={130 + 85 * Math.cos(a * 0.3)} y={130 + 77 * Math.sin(a * 0.3)} r={9} color={GOLD} glow />
          </Row>
          <div style={{position: 'absolute', top: 1190, width: '100%', textAlign: 'center', opacity: ramp(t, 16.8, 17.3)}}>
            <Label size={56}>One lap = <span style={{color: GOLD}}>230 million years</span></Label>
            <div style={{opacity: ramp(t, 19.6, 20.1), marginTop: 20}}><Label size={44} color={DIM}>Last time we were here: the first dinosaurs</Label></div>
          </div>
        </>
      ) : null}
    </AbsoluteFill>
  );
};
export const speed: ShortDef = {
  id: 'Speed', title: 'How fast are you moving right now?', seconds: 27, source: 'NASA',
  lines: [[0, "You're sitting still."], [1.6, "You're also moving faster than a bullet."], [4.2, 'Earth spins you at about 1,600 kilometers an hour.'], [8.0, 'It carries you around the Sun at 107,000 kilometers an hour.'], [12.4, 'And the solar system races around the galaxy at 720,000.'], [16.8, 'One lap takes 230 million years.'], [19.6, 'Last time we were here, the first dinosaurs were just showing up.'], [23.8, 'Subscribe for more of the universe, to scale.']],
  Scene: SpeedScene,
};

// ---------- 03 Pluto vs Russia ----------
const PlutoScene = () => {
  const t = useT();
  const KM = 0.09; // px per km for widths
  const plutoD = 2377 * KM, russiaW = 9000 * KM;
  const area = ramp(t, 9.6, 11.2);
  return (
    <AbsoluteFill>
      <Center style={{justifyContent: 'flex-start', paddingTop: 140}}>
        <Big size={88} color="white">Is Pluto bigger than Russia?</Big>
      </Center>
      <div style={{position: 'absolute', top: 470, left: 0, right: 0, opacity: 1 - ramp(t, 9.2, 9.6)}}>
        <div style={{position: 'absolute', left: 540 - russiaW / 2, top: 0, width: russiaW, height: 130, background: '#c0392b', borderRadius: 30, opacity: ramp(t, 2.8, 3.4)}} />
        <div style={{position: 'absolute', top: 150, width: '100%', textAlign: 'center', opacity: ramp(t, 4.8, 5.2)}}><Label size={46}>Russia: about <span style={{color: GOLD}}>9,000 km</span> wide</Label></div>
        <Ball x={540} y={480} r={plutoD / 2} color="#cdb69a" style={{opacity: ramp(t, 3.0, 3.6)}} />
        <div style={{position: 'absolute', top: 620, width: '100%', textAlign: 'center', opacity: ramp(t, 3.4, 3.8)}}><Label size={46}>Pluto: <span style={{color: GOLD}}>2,377 km</span> across</Label></div>
      </div>
      <div style={{position: 'absolute', top: 470, left: 120, right: 120, opacity: ramp(t, 9.4, 9.8)}}>
        <Label size={46} color={DIM}>Total surface area</Label>
        {[['Pluto', 17.7, '#cdb69a', 10.8], ['Russia', 17.1, '#c0392b', 13.6]].map(([n, v, c, at]) => (
          <div key={n as string} style={{marginTop: 50, opacity: ramp(t, (at as number) - 0.4, at as number)}}>
            <Label size={50}>{n} · <span style={{color: GOLD}}>{(v as number).toFixed(1)} million km²</span></Label>
            <div style={{height: 70, marginTop: 14, width: `${((v as number) / 17.7) * 100 * area}%`, background: c as string, borderRadius: 14}} />
          </div>
        ))}
        <div style={{marginTop: 80, textAlign: 'center', opacity: ramp(t, 16.0, 16.4)}}><Big size={96}>Pluto wins, barely.</Big></div>
      </div>
    </AbsoluteFill>
  );
};
export const pluto: ShortDef = {
  id: 'Pluto', title: 'Is Pluto bigger than Russia?', seconds: 22, source: 'NASA (Pluto radius 1,188 km); Russia 17.1 million km²',
  lines: [[0, 'Russia is wider than Pluto.'], [2.6, 'But Pluto is bigger.'], [4.6, 'Russia stretches about 9,000 kilometers. Pluto is only 2,400 across.'], [9.6, "But spread Pluto's surface flat,"], [11.6, 'and you get 17.7 million square kilometers.'], [14.0, 'Russia? 17.1 million.'], [16.0, 'Pluto wins, barely.'], [18.4, 'Subscribe for more of the universe, to scale.']],
  Scene: PlutoScene,
};

// ---------- 04 Sun vs Earth ----------
const SunScene = () => {
  const t = useT();
  const zoom = ramp(t, 7.0, 9.0);
  const fill = Math.round(1300000 * ramp(t, 9.5, 12.5));
  return (
    <AbsoluteFill>
      <div style={{position: 'absolute', top: 150, width: '100%', textAlign: 'center'}}>
        <Label size={60}>If Earth were a <span style={{color: '#4f9dff'}}>peppercorn</span>…</Label>
        <div style={{opacity: ramp(t, 2.4, 2.8)}}><Label size={60}>the Sun would be a <span style={{color: GOLD}}>bowling ball</span>.</Label></div>
      </div>
      <Ball x={interpolate(zoom, [0, 1], [300, 120])} y={760} r={6} color="#4f9dff" glow />
      <Ball x={interpolate(zoom, [0, 1], [640, 900])} y={760} r={interpolate(zoom, [0, 1], [109 * 6 * 0.35, 109 * 6 * 0.35])} color={SUN} glow style={{opacity: ramp(t, 2.4, 3.0)}} />
      <div style={{position: 'absolute', top: 1060, width: '100%', textAlign: 'center', opacity: ramp(t, 5.0, 5.4) * (1 - ramp(t, 9.2, 9.5))}}>
        <Label size={50}>109 Earths fit across its face</Label>
      </div>
      <div style={{position: 'absolute', left: 120, right: 120, top: 1000, height: 4, background: `linear-gradient(90deg, #4f9dff, ${GOLD})`, opacity: zoom * (1 - ramp(t, 15.5, 16))}} />
      <div style={{position: 'absolute', top: 1030, width: '100%', textAlign: 'center', opacity: ramp(t, 13.2, 13.6)}}>
        <Label size={46} color={DIM}>…and it sits about <span style={{color: GOLD}}>25 meters</span> away</Label>
      </div>
      <div style={{position: 'absolute', top: 1180, width: '100%', textAlign: 'center', opacity: ramp(t, 9.5, 9.9)}}>
        <Big size={100}>{fill.toLocaleString('en-US')}</Big>
        <Label size={44} color={DIM}>Earths would fit inside</Label>
      </div>
    </AbsoluteFill>
  );
};
export const sun: ShortDef = {
  id: 'Sun', title: 'How many Earths fit inside the Sun?', seconds: 22.5, source: 'NASA Sun facts; "thousand-yard" scale model',
  lines: [[0, 'If Earth were a peppercorn,'], [2.4, 'the Sun would be a bowling ball.'], [5.0, 'A hundred and nine Earths fit across its face.'], [9.5, 'And about 1.3 million would fit inside it.'], [13.2, 'On that scale, the bowling ball sits 25 meters away.'], [16.4, "That's the gap sunlight crosses in eight minutes."], [19.2, 'Subscribe for more of the universe, to scale.']],
  Scene: SunScene,
};

// ---------- 05 Everest in the trench ----------
// Layout budget (1080×1920): title 90–240, Everest standing on sea level fits under the title,
// trench floor ends above the source line (1490) and the record-along prompter (1560).
const EverestScene = () => {
  const t = useT();
  const PX = 0.057; // px per meter
  const sea = 274 + 8849 * PX; // ≈ 778: room for the whole mountain above the water before it drops
  const floor = sea + 10935 * PX; // ≈ 1401
  const HALF = 8849 * PX * 0.386; // mountain half-width, same slope as before
  const sink = ramp(t, 5.6, 9.0); // Everest drops from standing on sea level to the trench floor
  const base = sea + interpolate(sink, [0, 1], [0, 10935]) * PX;
  const peak = base - 8849 * PX;
  return (
    <AbsoluteFill>
      <div style={{position: 'absolute', top: 90, left: 90, right: 90, textAlign: 'center'}}><Label size={62}>Drop Everest into the deepest ocean</Label></div>
      <div style={{position: 'absolute', left: 0, right: 0, top: sea, height: floor - sea, background: 'linear-gradient(#1d4f8c, #06142b)'}} />
      <div style={{position: 'absolute', left: 540 - HALF - 50, width: 2 * HALF + 100, top: floor - 10, height: 14, background: '#3b2d1f'}} />
      <div style={{position: 'absolute', left: 40, top: sea - 46, fontSize: 32, color: DIM}}>sea level</div>
      <div style={{position: 'absolute', left: 40, top: floor + 18, fontSize: 36, color: GOLD, opacity: ramp(t, 2.6, 3.0)}}>Challenger Deep · 10,935 m</div>
      <div style={{position: 'absolute', left: 540 - HALF, top: peak, width: 0, height: 0, borderLeft: `${HALF}px solid transparent`, borderRight: `${HALF}px solid transparent`, borderBottom: `${8849 * PX}px solid #8a8f9e`}} />
      <div style={{position: 'absolute', left: 540 + 140 * 0.386 + 40, top: peak + 110, fontSize: 36, color: 'white', fontWeight: 700}}>Everest · 8,849 m</div>
      <div style={{position: 'absolute', left: 60, top: sea, height: Math.max(0, peak - sea), width: 6, background: GOLD, opacity: ramp(t, 9.2, 9.6)}} />
      <div style={{position: 'absolute', left: 90, top: sea + (peak - sea) / 2 - 27, fontSize: 44, fontWeight: 800, color: GOLD, opacity: ramp(t, 9.2, 9.6)}}>still ~2 km under water</div>
      <div style={{position: 'absolute', top: 440, left: 60, right: 60, textAlign: 'center', opacity: ramp(t, 13.0, 13.4)}}><Label size={56}>Pressure: over <span style={{color: GOLD}}>1,000×</span> the surface</Label></div>
    </AbsoluteFill>
  );
};
export const everest: ShortDef = {
  id: 'Everest', title: 'What if you dropped Everest into the deepest ocean?', seconds: 20, source: 'NOAA Ocean Exploration; Everest 8,849 m',
  lines: [[0, 'Drop Mount Everest into the deepest ocean,'], [2.6, 'the Challenger Deep, nearly eleven kilometers down.'], [5.6, 'Watch it sink.'], [9.2, 'Its peak would still be two kilometers under water.'], [13.0, 'And the pressure down there is over a thousand times what you feel right now.'], [16.6, 'Subscribe for more of the universe, to scale.']],
  Scene: EverestScene,
};
