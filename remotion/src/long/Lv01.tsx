import React from 'react';
import {AbsoluteFill, Audio, staticFile} from 'remotion';
import {useT, usePop} from '../kit';
import TL from './lv01-timeline.json';
import {Abs, Dim, fmt, Galaxy, GOLD, DIM, FONT, lerp, loglerp, on, Pip, Planet, Probe, rng, Rocket, Star, Starfield, SubscribeButton, Txt, W, H, win} from './lkit';

type P = {t: number; c: number[]; a: number; b: number};
const SEC: Record<string, {start: number; end: number; cues: number[]}> = Object.fromEntries(TL.sections.map((s) => [s.id, s]));
export const LV01_SECONDS = TL.total;

// ---------------------------------------------------------------- open
const Open: React.FC<P> = ({t, c, a}) => {
  const ph1 = win(t, a, c[2] + 0.2), ph2 = win(t, c[2], c[3] + 0.2), ph3 = win(t, c[3], c[4] + 0.1), ph4 = on(t, c[4], 0.6);
  const px = lerp(t, [c[1], c[1] + 1], [820, 360]);
  const tape = lerp(t, [c[1] + 0.5, c[1] + 2.5], [0, 1]);
  const icons: [string, React.ReactNode][] = [
    ['Pip', <Pip key="p" x={0} y={50} h={100} t={t} />], ['Earth', <Planet key="e" x={0} y={0} d={90} kind="earth" />], ['the Sun', <Planet key="s" x={0} y={0} d={100} kind="sun" />],
    ['a galaxy', <Galaxy key="g" x={0} y={0} r={60} rot={t * 6} />], ['the universe', <div key="u" style={{position: 'absolute', left: -55, top: -55, width: 110, height: 110, borderRadius: '50%', border: `3px dashed ${GOLD}`}} />],
  ];
  const count = lerp(t, [c[3], c[3] + 1.6], [0, 93e9]);
  return (
    <AbsoluteFill>
      <div style={{opacity: ph1}}>
        <Pip x={px} y={860} h={380} t={t} wave={win(t, a, c[0] + 2.5)} point={on(t, c[1] + 0.3) * (1 - on(t, c[2]))} />
        <div style={{opacity: win(t, c[0], c[1] + 0.3)}}>
          <div style={{position: 'absolute', left: 1000, top: 480, width: 3, height: 380, background: GOLD}} />
          <div style={{position: 'absolute', left: 986, top: 480, width: 30, height: 3, background: GOLD}} />
          <div style={{position: 'absolute', left: 986, top: 857, width: 30, height: 3, background: GOLD}} />
          <Abs x={1040} y={670} anchor="l"><Txt s={84} c={GOLD} w={800}>1.7 m</Txt><Txt s={36} c={DIM}>about one person</Txt></Abs>
        </div>
        <div style={{position: 'absolute', left: 470, top: 660, height: 18, width: 1300 * tape, background: 'repeating-linear-gradient(90deg, #ffd84d 0 38px, #c9a42a 38px 40px)', borderRadius: 4, opacity: on(t, c[1] + 0.5) * (1 - on(t, c[2]))}} />
        <Abs x={1120} y={600} o={on(t, c[1] + 1.2) * (1 - on(t, c[2]))}><Txt s={48}>Let's measure the universe</Txt></Abs>
      </div>
      <div style={{opacity: ph2}}>
        <Abs x={960} y={190}><Txt s={54}>Each thing becomes the ruler for the next</Txt></Abs>
        {icons.map(([name, node], i) => {
          const x = 250 + i * 355, o = on(t, c[2] + 0.4 + i * 0.45);
          return (
            <React.Fragment key={name}>
              <div style={{position: 'absolute', left: x, top: 560, opacity: o, transform: `scale(${0.6 + 0.4 * o})`}}>{node}</div>
              <Abs x={x} y={720} o={o}><Txt s={36} c={DIM}>{name}</Txt></Abs>
              {i < 4 ? <Abs x={x + 178} y={560} o={on(t, c[2] + 0.6 + i * 0.45)}><Txt s={60} c={GOLD}>→</Txt></Abs> : null}
            </React.Fragment>
          );
        })}
      </div>
      <div style={{opacity: ph3}}>
        <Abs x={960} y={480}><Txt s={150} c={GOLD} w={900}>{fmt(count)}</Txt></Abs>
        <Abs x={960} y={620}><Txt s={60}>light-years across</Txt></Abs>
      </div>
      <div style={{opacity: ph4}}>
        <Abs x={960} y={430}><div style={{transform: `scale(${0.85 + 0.15 * on(t, c[4], 0.8)})`}}><Txt s={124} w={900}>HOW BIG IS</Txt><Txt s={124} w={900} c={GOLD}>EVERYTHING IN SPACE?</Txt></div></Abs>
        <Pip x={1660} y={1010} h={260} t={t} wave={1} />
      </div>
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------- earth
const PIPS_ROW = Array.from({length: 46}, (_, i) => i);
const EarthS: React.FC<P> = ({t, c, a}) => {
  const ex = lerp(t, [c[3] - 0.2, c[3] + 0.8, c[5] + 3, c[5] + 4], [960, 640, 640, 960]);
  const ed = 620;
  const lap = lerp(t, [c[6] + 0.6, c[7] + 2.2], [0, 7.5]);
  return (
    <AbsoluteFill>
      <Planet x={ex} y={540} d={ed} kind="earth" o={on(t, a - 0.2, 0.8)} />
      <div style={{opacity: win(t, a + 0.5, c[1])}}>
        <Pip x={1480} y={860} h={110} t={t} wave={1} />
        <Abs x={1480} y={900}><Txt s={30} c={DIM}>Pip (very much not to scale)</Txt></Abs>
      </div>
      <Dim x1={ex - ed / 2} x2={ex + ed / 2} y={540} o={win(t, c[1], c[3] - 0.1)} label={<>{fmt(lerp(t, [c[1], c[1] + 1.5], [0, 12742]))} km</>} s={64} />
      <div style={{opacity: win(t, c[2], c[3] - 0.1)}}>
        {PIPS_ROW.map((i) => <div key={i} style={{position: 'absolute', left: 650 + i * 13.5, top: 580, width: 8, height: 22, borderRadius: 4, background: '#f4f6ff', opacity: on(t, c[2] + i * 0.03, 0.2)}} />)}
        <Abs x={960} y={660}><Txt s={50} c={GOLD}>≈ 7,500,000 Pips head to toe</Txt></Abs>
      </div>
      <div style={{opacity: win(t, c[3], c[6])}}>
        <svg width={700} height={420} style={{position: 'absolute', left: 1120, top: 170}}>
          <rect x={0} y={0} width={700} height={420} rx={24} fill="#0b1030" stroke="#ffffff30" strokeWidth={2} />
          <path d={`M0 330 Q350 300 700 330 L700 420 L0 420 Z`} fill="#2a6fd1" />
          <path d="M210 322 L350 120 L380 160 L420 110 L520 318 Z" fill="#d8dde8" opacity={on(t, c[3] + 0.3)} />
          <path d="M350 120 L380 160 L420 110 L440 150 L395 175 L360 150 Z" fill="white" opacity={on(t, c[3] + 0.3)} />
        </svg>
        <Abs x={1470} y={230}><Txt s={46}>Mount Everest</Txt></Abs>
        <Abs x={1470} y={640}><Txt s={56} c={GOLD}>8.85 km tall</Txt></Abs>
        <Abs x={1470} y={760} o={on(t, c[4])}><Txt s={46}>= 0.07% of Earth's width</Txt></Abs>
      </div>
      <div style={{opacity: win(t, c[5], c[6])}}>
        <div style={{position: 'absolute', left: ex + ed / 2 - 3, top: 520, width: 6, height: 40, background: '#ff4d4d', borderRadius: 3}} />
        <Abs x={ex} y={940}><Txt s={44}>Everest at this size: <span style={{color: GOLD}}>less than half a pixel</span></Txt></Abs>
      </div>
      <div style={{opacity: win(t, c[6] + 0.2, c[7] + 3.5)}}>
        <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0}}>
          {Array.from({length: 18}, (_, k) => { const ang = (lap - k * 0.012) * Math.PI * 2 - Math.PI / 2; return <circle key={k} cx={ex + Math.cos(ang) * 360} cy={540 + Math.sin(ang) * 360} r={12 - k * 0.6} fill="#fff6a0" opacity={1 - k / 18} />; })}
        </svg>
        <Abs x={300} y={420}><Txt s={44} c={DIM}>Light, in</Txt><Txt s={90} c={GOLD} w={900}>1 second</Txt></Abs>
        <Abs x={1620} y={420}><Txt s={44} c={DIM}>trips around Earth</Txt><Txt s={90} c={GOLD} w={900}>{lap.toFixed(1)}</Txt></Abs>
      </div>
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------- moon
const LINEUP: [string, number][] = [['mercury', 4879], ['venus', 12104], ['mars', 6779], ['jupiter', 139820], ['saturn', 116460], ['uranus', 50724], ['neptune', 49244]];
const MoonS: React.FC<P> = ({t, c, a, b}) => {
  const k = lerp(t, [c[2] + 0.2, c[2] + 2.4], [0, 1]);
  const ex = lerp(t, [c[2] + 0.2, c[2] + 2.4], [700, 160]), mx = lerp(t, [c[2] + 0.2, c[2] + 2.4], [1320, 160 + 1560]);
  const ed = lerp(t, [c[2] + 0.2, c[2] + 2.4], [440, 52]), md = ed * 0.2727;
  const kmpx = 1560 / 384400;
  const lineup = on(t, c[4] - 0.2);
  let acc = 160;
  const rk = lerp(t, [c[6], c[6] + 3.5], [0, 1]);
  return (
    <AbsoluteFill>
      <Planet x={ex} y={560} d={ed} kind="earth" o={1 - 0.6 * lineup * (1 - on(t, c[6]))} />
      <Planet x={mx} y={560} d={md} kind="moon" o={on(t, a, 0.6) * (1 - 0.6 * lineup * (1 - on(t, c[6])))} />
      <div style={{opacity: win(t, a + 0.3, c[2] + 0.3)}}>
        <Abs x={700} y={830}><Txt s={44}>Earth</Txt><Txt s={36} c={DIM}>12,742 km</Txt></Abs>
        <Abs x={1320} y={700} o={on(t, c[0] + 0.5)}><Txt s={44}>Moon</Txt><Txt s={36} c={DIM}>3,474 km</Txt></Abs>
        <Abs x={1320} y={820} o={on(t, c[1])}><Txt s={50} c={GOLD}>27% of Earth</Txt></Abs>
      </div>
      <Dim x1={160} x2={1720} y={lerp(t, [c[4] - 0.5, c[4]], [360, 190])} o={win(t, c[3], b)} label="384,400 km (on average)" s={46} />
      <Abs x={960} y={200} o={win(t, c[2] + 2.4, c[4])}><Txt s={50}>Both shown to scale</Txt></Abs>
      {LINEUP.map(([kind, km], i) => {
        const d = km * kmpx, x = acc + d / 2; acc += d;
        const o = on(t, c[4] + i * 0.55, 0.4) * (1 - on(t, c[6]));
        return (
          <React.Fragment key={kind}>
            <Planet x={x} y={560 + (1 - on(t, c[4] + i * 0.55, 0.6)) * 400} d={d} kind={kind} o={o} />
            <Abs x={x} y={880} o={o * (d > 100 ? 1 : 0)}><Txt s={30} c={DIM}>{kind[0].toUpperCase() + kind.slice(1)}</Txt></Abs>
          </React.Fragment>
        );
      })}
      <Abs x={230} y={880} o={on(t, c[4] + 1.6) * (1 - on(t, c[6]))}><Txt s={28} c={DIM}>Mercury, Venus, Mars</Txt></Abs>
      <Abs x={1690} y={720} o={win(t, c[5], c[6])}><Txt s={36} c={GOLD}>~4,400 km to spare</Txt></Abs>
      <div style={{opacity: win(t, c[6], b + 0.3)}}>
        <Rocket x={190 + rk * 1500} y={560 - Math.sin(rk * Math.PI) * 140} s={90} t={t} rot={-25 + rk * 50} />
        <Abs x={960} y={800}><Txt s={56}>Apollo: <span style={{color: GOLD}}>about 3 days</span> to the Moon</Txt></Abs>
      </div>
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------- planets
const JUP_DOTS = (() => { const d: [number, number][] = []; for (let y = -329; y <= 329; y += 16) for (let x = -329; x <= 329; x += 16) if (x * x + y * y < 320 * 320) d.push([x, y]); return d; })();
const Planets: React.FC<P> = ({t, c, a, b}) => {
  const e1 = 220;
  const small = on(t, c[2] - 0.3, 0.8);
  const ed = lerp(t, [c[2] - 0.3, c[2] + 0.5], [e1, 60]), exx = lerp(t, [c[2] - 0.3, c[2] + 0.5], [360, 200]);
  const jx = 1060, jd = 659;
  const sat = win(t, c[5], c[8] + 0.2);
  const ringW = (282000 / 12742) * 60;
  const ue = on(t, c[8]);
  return (
    <AbsoluteFill>
      <Planet x={exx} y={560} d={ed} kind="earth" />
      <Abs x={exx} y={560 + ed / 2 + 50}><Txt s={36}>Earth</Txt></Abs>
      <div style={{opacity: 1 - small}}>
        <Planet x={760} y={560} d={e1 * 0.95} kind="venus" o={on(t, c[0])} />
        <Abs x={760} y={720} o={on(t, c[0])}><Txt s={40}>Venus</Txt><Txt s={36} c={GOLD}>95% of Earth</Txt></Abs>
        <Planet x={1160} y={560} d={e1 * 0.53} kind="mars" o={on(t, c[1])} />
        <Abs x={1160} y={720} o={on(t, c[1])}><Txt s={40}>Mars</Txt><Txt s={36} c={GOLD}>53% of Earth</Txt></Abs>
      </div>
      <div style={{opacity: win(t, c[2], c[5] + 0.3)}}>
        <Planet x={jx} y={540} d={jd} kind="jupiter" />
        <Abs x={jx} y={130}><Txt s={56}>Jupiter</Txt></Abs>
        {Array.from({length: 11}, (_, i) => <Planet key={i} x={jx - jd / 2 + 30 + i * 59.9} y={540} d={57} kind="earth" o={win(t, c[3] + i * 0.12, c[4])} />)}
        <Abs x={jx} y={950} o={win(t, c[3], c[4])}><Txt s={50} c={GOLD}>11 Earths across</Txt></Abs>
        <svg width={700} height={700} style={{position: 'absolute', left: jx - 350, top: 190, opacity: on(t, c[4])}}>
          {JUP_DOTS.map(([x, y], i) => <circle key={i} cx={350 + x} cy={350 + y} r={6.2} fill="#5aa8ff" opacity={on(t, c[4] + (i / JUP_DOTS.length) * 2, 0.2)} />)}
        </svg>
        <Abs x={jx} y={950} o={on(t, c[4])}><Txt s={50} c={GOLD}>≈ 1,300 Earths inside</Txt></Abs>
      </div>
      <div style={{opacity: sat * (1 - on(t, c[7] - 0.2))}}>
        <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0}}>
          <ellipse cx={jx} cy={520} rx={ringW / 2} ry={ringW * 0.09} fill="none" stroke="#e9d3a0" strokeWidth={50} opacity={0.55} />
          <ellipse cx={jx} cy={520} rx={ringW / 2 - 45} ry={ringW * 0.09 - 10} fill="none" stroke="#cdb27a" strokeWidth={22} opacity={0.6} />
        </svg>
        <Planet x={jx} y={520} d={549} kind="saturn" />
        <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0}}>
          <path d={`M ${jx - ringW / 2} 520 A ${ringW / 2} ${ringW * 0.09} 0 0 0 ${jx + ringW / 2} 520`} fill="none" stroke="#f7ead0" strokeWidth={50} opacity={0.9} />
          <path d={`M ${jx - ringW / 2 + 45} 520 A ${ringW / 2 - 45} ${ringW * 0.09 - 10} 0 0 0 ${jx + ringW / 2 - 45} 520`} fill="none" stroke="#a88a52" strokeWidth={22} opacity={0.9} />
        </svg>
        <Abs x={jx} y={110}><Txt s={56}>Saturn</Txt></Abs>
        <div style={{opacity: on(t, c[5] + 1.5)}}><Dim x1={jx - ringW / 2} x2={jx + ringW / 2} y={850} label="main rings ≈ 280,000 km" below s={42} /></div>
        <div style={{opacity: on(t, c[6])}}>
          <div style={{position: 'absolute', left: 700, top: 930, width: 803 * on(t, c[6] + 0.2, 1), height: 14, background: '#e9d3a0', borderRadius: 7}} />
          <div style={{position: 'absolute', left: 700, top: 975, width: 1100 * 0.7, height: 14, background: '#5aa8ff', borderRadius: 7, transform: 'scaleX(1.4286)', transformOrigin: 'left'}} />
          <Abs x={680} y={937} anchor="r"><Txt s={30}>Saturn's rings</Txt></Abs>
          <Abs x={680} y={982} anchor="r"><Txt s={30}>Earth to Moon</Txt></Abs>
          <Abs x={1250} y={1040}><Txt s={36} c={GOLD}>≈ 73%</Txt></Abs>
        </div>
      </div>
      <div style={{opacity: win(t, c[7] - 0.2, c[8] + 0.1)}}>
        <div style={{position: 'absolute', left: 260, top: 538, width: 1500, height: 4, background: '#e9d3a0'}} />
        <Abs x={1010} y={440}><Txt s={50}>Rings seen edge-on</Txt></Abs>
        <Abs x={1010} y={660}><Txt s={56} c={GOLD}>often only about 10 meters thick</Txt><Txt s={36} c={DIM}>roughly a three-story building</Txt></Abs>
      </div>
      <div style={{opacity: ue * on(t, c[8])}}>
        <Planet x={800} y={560} d={60 * 3.98} kind="uranus" />
        <Planet x={1300} y={560} d={60 * 3.86} kind="neptune" />
        <Abs x={800} y={760}><Txt s={42}>Uranus</Txt></Abs>
        <Abs x={1300} y={760}><Txt s={42}>Neptune</Txt></Abs>
        <Abs x={1050} y={900}><Txt s={50} c={GOLD}>each about 4× wider than Earth</Txt></Abs>
      </div>
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------- sun
const SunS: React.FC<P> = ({t, c, a}) => {
  const big = 1 - on(t, c[3] - 0.3, 0.8);
  const sd = 960 * big + 300 * (1 - big), sx = 1140 * big + 330 * (1 - big);
  const far = on(t, c[5] - 0.3, 0.8);
  const travel = lerp(t, [c[5] + 0.6, c[6] - 0.2], [0, 1]);
  const secs = travel * 500;
  return (
    <AbsoluteFill>
      <div style={{opacity: 1 - far}}>
        <Planet x={sx} y={540} d={sd} kind="sun" o={on(t, a - 0.2, 1)} />
        <div style={{opacity: big}}>
          <Planet x={300} y={540} d={8.8} kind="earth" />
          <Abs x={300} y={590}><Txt s={36}>Earth</Txt></Abs>
          {Array.from({length: 109}, (_, i) => <Planet key={i} x={sx - sd / 2 + 4.4 + i * 8.8} y={540} d={8.2} kind="earth" o={win(t, c[1] + i * 0.02, c[2])} />)}
          <Abs x={sx} y={460} o={win(t, c[1], c[2])}><Txt s={60} c="#3a1d00" w={900}>109 Earths across</Txt></Abs>
          <Abs x={sx} y={540} o={win(t, c[2], c[3])}><Txt s={110} c="#3a1d00" w={900}>{fmt(lerp(t, [c[2], c[2] + 1.8], [0, 1.3e6]))}</Txt><Txt s={50} c="#3a1d00">Earths would fit inside</Txt></Abs>
        </div>
        <div style={{opacity: on(t, c[3])}}>
          <Abs x={1180} y={330}><Txt s={46}>All the mass in the solar system</Txt></Abs>
          <div style={{position: 'absolute', left: 620, top: 400, width: 1100, height: 110, borderRadius: 14, overflow: 'hidden', background: '#ffffff20'}}>
            <div style={{width: `${99.86 * on(t, c[3] + 0.2, 1.2)}%`, height: '100%', background: 'linear-gradient(90deg, #ff9f1a, #ffd84d)'}} />
          </div>
          <Abs x={1100} y={455}><Txt s={56} c="#3a1d00" w={900}>Sun: 99.86%</Txt></Abs>
          <Abs x={1720} y={600} anchor="r" o={on(t, c[4])}><Txt s={42}>Everything else: <span style={{color: GOLD}}>0.14%</span></Txt><Txt s={34} c={DIM}>every planet, moon, asteroid and comet</Txt></Abs>
          <div style={{position: 'absolute', left: 1716, top: 400, width: 4, height: 150, background: '#5aa8ff', opacity: on(t, c[4])}} />
        </div>
      </div>
      <div style={{opacity: far}}>
        <Planet x={140} y={540} d={180} kind="sun" />
        <Planet x={1780} y={540} d={14} kind="earth" />
        <Abs x={1780} y={600}><Txt s={36}>Earth</Txt></Abs>
        <div style={{position: 'absolute', left: 230, top: 538, width: 1540 * travel, height: 4, background: 'linear-gradient(90deg, #fff6a000, #fff6a0)'}} />
        <div style={{position: 'absolute', left: 230 + 1540 * travel - 12, top: 528, width: 24, height: 24, borderRadius: 12, background: '#fff6a0', boxShadow: '0 0 30px 10px #fff6a088', opacity: travel > 0 && travel < 1 ? 1 : 0}} />
        <Abs x={960} y={330}><Txt s={46} c={DIM}>sunlight travel time</Txt><Txt s={120} c={GOLD} w={900}>{Math.floor(secs / 60)}:{String(Math.floor(secs % 60)).padStart(2, '0')}</Txt></Abs>
        <Abs x={960} y={800} o={on(t, c[6])}><Txt s={50}>You see the Sun as it was 8 minutes ago</Txt></Abs>
      </div>
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------- cta
const Cta: React.FC<P> = ({t, c, a}) => {
  const fly = lerp(t, [c[3] + 0.6, c[3] + 2.2], [0, 1]);
  return (
    <AbsoluteFill>
      <Pip x={620 + fly * 1500} y={820 - fly * 700} h={380} t={t} wave={win(t, a, c[1])} point={on(t, c[1]) * (1 - on(t, c[3]))} tilt={fly * 30} />
      <SubscribeButton x={1240} y={460} p={on(t, c[1] - 0.2, 0.5)} pressed={t > c[1] + 1.4} s={1.15} />
      <Abs x={1240} y={640} o={on(t, c[2])}><Txt s={46}>New long video every two weeks</Txt><Txt s={46} c={GOLD}>New Shorts every day</Txt></Abs>
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------- stars
const STARS: [string, number, string, number][] = [ // name, radius in Suns, colour, cue index
  ['Sun', 1, '#ffc93a', 0], ['Sirius', 1.71, '#cfe3ff', 1], ['Rigel', 79, '#9cc2ff', 2], ['Betelgeuse', 700, '#ff6a2a', 3], ['Stephenson 2-18', 2150, '#c8202e', 7],
];
const ORBITS: [string, number, number][] = [['Mercury', 83, 5], ['Venus', 155, 5], ['Earth', 215, 5], ['Mars', 328, 5], ['Jupiter', 1118, 9]];
const StarsS: React.FC<P> = ({t, c, a}) => {
  const pp = loglerp(t, [a, c[1], c[1] + 1, c[2], c[2] + 1.2, c[3], c[3] + 1.5, c[5] + 1, c[7], c[7] + 1.8], [150, 150, 130, 130, 4.4, 4.4, 0.52, 0.52, 0.52, 0.19]);
  const cx = 720, cy = 560;
  const val: Record<string, string> = {Sun: '1×', Sirius: '1.7×', Rigel: '~79×', Betelgeuse: '~700×', 'Stephenson 2-18': '~2,150×'};
  return (
    <AbsoluteFill>
      {[...STARS].reverse().map(([n, r, col, ci]) => <Star key={n} x={cx} y={cy} d={2 * r * pp} color={col} o={on(t, ci === 0 ? a - 0.3 : c[ci] + (ci >= 2 ? 0.9 : 0), 0.5)} />)}
      <div style={{position: 'absolute', left: 0, top: 0, opacity: on(t, c[7] + 1) * (1 - on(t, c[9] + 3)) * on(t, c[8], 0.6)}}>
        <div style={{position: 'absolute', left: cx - 2150 * 1.2 * pp, top: cy - 2150 * 1.2 * pp, width: 2 * 2150 * 1.2 * pp, height: 2 * 2150 * 1.2 * pp, borderRadius: '50%', border: '30px solid #c8202e30', boxSizing: 'border-box'}} />
      </div>
      <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0}}>
        {ORBITS.map(([n, r, ci]) => (
          <g key={n} opacity={on(t, c[ci] + (n === 'Jupiter' ? 0 : 0.2))}>
            <circle cx={cx} cy={cy} r={r * pp} fill="none" stroke={n === 'Jupiter' ? GOLD : '#ffffff'} strokeOpacity={n === 'Jupiter' ? 0.95 : 0.7} strokeWidth={n === 'Jupiter' ? 4 : 2} strokeDasharray="10 8" />
            <text x={cx} y={cy - r * pp - 10} fill="white" fontSize={r * pp > 60 && n !== 'Mercury' && n !== 'Venus' ? 26 : 0} textAnchor="middle" fontFamily={FONT} fontWeight={700}>{n}'s orbit</text>
          </g>
        ))}
      </svg>
      <div style={{position: 'absolute', left: 1290, top: 230, fontFamily: FONT}}>
        <Txt s={34} c={DIM}>width compared with the Sun</Txt>
        {STARS.map(([n, , col, ci]) => (
          <div key={n} style={{display: 'flex', alignItems: 'center', gap: 22, marginTop: 26, opacity: on(t, ci === 0 ? a : c[ci])}}>
            <div style={{width: 30, height: 30, borderRadius: 15, background: col, boxShadow: `0 0 14px ${col}`}} />
            <div style={{fontSize: 42, fontWeight: 700, color: 'white', width: 360}}>{n}</div>
            <div style={{fontSize: 42, fontWeight: 800, color: GOLD}}>{val[n]}</div>
          </div>
        ))}
        <div style={{marginTop: 40, opacity: on(t, c[8])}}><Txt s={32} c={DIM}>Giant star sizes are estimates</Txt></div>
      </div>
      <Abs x={cx} y={90} o={win(t, c[5], c[7])}><Txt s={46}>Betelgeuse in the Sun's place</Txt></Abs>
      <Abs x={cx} y={90} o={on(t, c[9])}><Txt s={46}>Stephenson 2-18 in the Sun's place</Txt></Abs>
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------- solar system
const PL: [string, number, string][] = [['Mercury', 0.39, 'mercury'], ['Venus', 0.72, 'venus'], ['Earth', 1, 'earth'], ['Mars', 1.52, 'mars'], ['Jupiter', 5.2, 'jupiter'], ['Saturn', 9.5, 'saturn'], ['Uranus', 19.2, 'uranus'], ['Neptune', 30.1, 'neptune']];
const KUIPER = (() => { const r = rng(9); return Array.from({length: 160}, () => ({au: 30 + r() * 20, y: (r() - 0.5) * 120})); })();
const OORT = (() => { const r = rng(11); return Array.from({length: 600}, () => ({au: 2000 + Math.pow(r(), 0.8) * 98000, y: (r() - 0.5) * 520})); })();
const System: React.FC<P> = ({t, c, a}) => {
  const ppa = loglerp(t, [a, c[1] + 1.2, c[2], c[2] + 1.4, c[4] - 0.4, c[4] + 1, c[9] - 0.3, c[9] + 2.5], [330, 330, 330, 48, 48, 8.6, 8.6, 0.0148]);
  const sx = 140, y = 560, X = (au: number) => sx + au * ppa;
  const light = lerp(t, [c[3], c[3] + 3], [0, 30.1]);
  const radio = lerp(t, [c[6], c[6] + 3.5], [170, 1]);
  const late = on(t, c[9] - 0.3);
  return (
    <AbsoluteFill>
      <Planet x={sx} y={y} d={Math.max(16, Math.min(60, 0.00465 * 2 * ppa))} kind="sun" />
      <div style={{position: 'absolute', left: sx, top: y - 1, width: W, height: 2, background: '#ffffff22'}} />
      {PL.map(([n, au, k]) => {
        const x = X(au), idx = PL.findIndex((p) => p[0] === n);
        const crowd = idx > 0 && ((au - PL[idx - 1][1]) * ppa < 60 || (idx + 1 < PL.length && (PL[idx + 1][1] - au) * ppa < 60 && n !== 'Neptune'));
        return (
          <React.Fragment key={n}>
            <Planet x={x} y={y} d={n === 'Jupiter' || n === 'Saturn' ? 22 : 14} kind={k} o={on(t, a, 0.6) * (1 - late)} />
            <Abs x={x} y={y + (PL.indexOf(PL.find((p) => p[0] === n)!) % 2 ? 50 : -46)} o={(crowd ? 0 : 1) * (1 - late) * on(t, a, 0.6)}><Txt s={28}>{n}</Txt></Abs>
          </React.Fragment>
        );
      })}
      <div style={{opacity: win(t, c[1], c[2] + 0.5)}}>
        <Dim x1={sx} x2={X(1)} y={y - 120} label="1 step" s={44} />
        <Abs x={(sx + X(1)) / 2} y={y - 220}><Txt s={32} c={DIM}>Earth to Sun: 150 million km</Txt></Abs>
      </div>
      <Abs x={X(30.1)} y={y - 120} o={win(t, c[2] + 1.2, c[4])}><Txt s={50} c={GOLD}>30 steps</Txt></Abs>
      <div style={{opacity: win(t, c[3], c[4] + 0.3)}}>
        <div style={{position: 'absolute', left: sx, top: y - 3, width: light * ppa, height: 6, background: 'linear-gradient(90deg, #fff6a000, #fff6a0)'}} />
        <Abs x={960} y={240}><Txt s={42} c={DIM}>sunlight to Neptune</Txt><Txt s={84} c={GOLD} w={900}>{(light / 30.1 * 4.17).toFixed(1)} hours</Txt></Abs>
      </div>
      <div style={{opacity: on(t, c[4]) * (1 - late)}}>
        <Probe x={X(170)} y={y} s={70} />
        <Abs x={X(170)} y={y - 90} anchor="r"><Txt s={40}>Voyager 1</Txt><Txt s={30} c={DIM}>launched 1977</Txt></Abs>
        <Abs x={X(170)} y={y + 80} anchor="r" o={on(t, c[5])}><Txt s={44} c={GOLD}>≈ 170 steps</Txt></Abs>
      </div>
      <div style={{opacity: win(t, c[6], c[7] + 0.3)}}>
        {[0, 1, 2].map((k) => <div key={k} style={{position: 'absolute', left: X(Math.max(1, radio - k * 4)) - 30, top: y - 30, width: 60, height: 60, borderRadius: '50%', border: '4px solid #4dd2ff', borderLeftColor: 'transparent', borderBottomColor: 'transparent', borderTopColor: 'transparent', opacity: 1 - k * 0.3}} />)}
        <Abs x={960} y={240}><Txt s={42} c={DIM}>a radio message to Voyager</Txt><Txt s={84} c={GOLD} w={900}>almost 1 day</Txt></Abs>
      </div>
      <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0, opacity: on(t, c[7]) * (1 - late)}}>
        {KUIPER.map((k, i) => <circle key={i} cx={X(k.au)} cy={y + k.y} r={2.6} fill="#a9c7ff" opacity={0.8} />)}
      </svg>
      <Abs x={X(40)} y={y + 140} o={on(t, c[7]) * (1 - late)}><Txt s={40}>Kuiper Belt</Txt></Abs>
      <div style={{opacity: win(t, c[8], c[9])}}>
        <div style={{position: 'absolute', left: 1200, top: 650, width: 620, height: 340, borderRadius: 24, background: '#0b1030ee', border: '2px solid #ffffff30'}} />
        <Planet x={1390} y={800} d={174} kind="moon" />
        <Planet x={1640} y={800} d={119} kind="pluto" />
        <Abs x={1390} y={930}><Txt s={32}>Moon</Txt></Abs>
        <Abs x={1640} y={930}><Txt s={32}>Pluto</Txt></Abs>
        <Abs x={1510} y={690}><Txt s={36} c={GOLD}>Pluto ≈ 2/3 the Moon's width</Txt></Abs>
      </div>
      <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0, opacity: late}}>
        {OORT.map((k, i) => <circle key={i} cx={X(k.au)} cy={y + k.y} r={2.2} fill="#a9c7ff" opacity={0.65} />)}
      </svg>
      <div style={{opacity: late}}>
        <Abs x={X(30) + 4} y={y - 60} anchor="l"><Txt s={30} c={DIM}>everything so far is in this dot</Txt></Abs>
        <Abs x={X(50000)} y={200}><Txt s={54}>The Oort Cloud</Txt><Txt s={34} c={DIM}>estimated, never seen directly</Txt></Abs>
        <Abs x={1880} y={y} anchor="r" o={on(t, c[9] + 2.5)}><Txt s={34} c={GOLD}>nearest star →</Txt><Txt s={28} c={DIM}>268,000 steps</Txt></Abs>
        {[0, 1, 2].map((k) => { const p = (t - c[10] - k * 0.9); const q = Math.max(0, Math.min(1, p / 2)); return <div key={k} style={{position: 'absolute', left: 1500 - q * 1250 - k * 100, top: 260 + k * 170 + q * 220 * (k % 2 ? -1 : 1) * 0.3, width: 120, height: 4, background: 'linear-gradient(90deg, #ffffff, #4dd2ff00)', transform: 'rotate(10deg)', opacity: p > 0 && q < 1 ? 1 : 0}} />; })}
      </div>
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------- beach ball model
const ModelS: React.FC<P> = ({t, c, a, b}) => {
  const X = (m: number) => 180 + (m / 2250) * 1560;
  const walk = lerp(t, [c[4] + 1, b - 0.5], [0, 1]);
  const cards: [string, number, number, React.ReactNode, string, string][] = [
    ['sun', 0, 1, <Planet key="s" x={0} y={0} d={90} kind="sun" />, 'Sun = a beach ball', '70 cm wide'],
    ['earth', 75, 2, <Planet key="e" x={0} y={0} d={22} kind="earth" />, 'Earth = a pea', '75 m away'],
    ['jupiter', 390, 3, <Planet key="j" x={0} y={0} d={60} kind="jupiter" />, 'Jupiter = a tennis ball', '~390 m away'],
    ['neptune', 2250, 4, <Planet key="n" x={0} y={0} d={30} kind="neptune" />, 'Neptune = a grape', '2.25 km away'],
  ];
  const cx = [260, 690, 1120, 1640];
  return (
    <AbsoluteFill>
      <div style={{position: 'absolute', left: 0, top: 820, width: W, height: 260, background: 'linear-gradient(180deg, #1c3b26, #0c1d12)', opacity: on(t, a, 0.8)}} />
      <div style={{position: 'absolute', left: X(0), top: 818, width: X(2250) - X(0), height: 0, borderTop: '4px dashed #ffffff55', opacity: on(t, c[1])}} />
      {cards.map(([k, m, ci, node, title, sub], i) => (
        <React.Fragment key={k}>
          <div style={{position: 'absolute', left: X(m) - 6, top: 812, width: 12, height: 12, borderRadius: 6, background: GOLD, opacity: on(t, c[ci])}} />
          <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0, opacity: on(t, c[ci])}}><line x1={X(m)} y1={812} x2={cx[i]} y2={600} stroke="#ffffff55" strokeWidth={2} /></svg>
          <div style={{position: 'absolute', left: cx[i] - 190, top: 230, width: 380, height: 370, borderRadius: 26, background: '#0b1030ee', border: '2px solid #ffffff30', opacity: on(t, c[ci]), transform: `scale(${0.8 + 0.2 * on(t, c[ci])})`}}>
            <div style={{position: 'absolute', left: k === 'sun' ? 140 : 190, top: k === 'sun' ? 222 : 150}}>{node}</div>
            {k === 'sun' ? <Pip x={280} y={267} h={90 * (1.7 / 0.7)} t={t} /> : null}
            <div style={{position: 'absolute', top: 280, width: '100%', textAlign: 'center', fontFamily: FONT}}><Txt s={34}>{title}</Txt><Txt s={32} c={GOLD}>{sub}</Txt></div>
          </div>
        </React.Fragment>
      ))}
      <Pip x={X(walk * 2250)} y={830} h={70} t={t} walk={walk > 0 && walk < 1 ? 1 : 0} o={on(t, c[4] + 0.5)} />
      <Abs x={960} y={950} o={on(t, c[5])}><Txt s={50}>Everything in between: <span style={{color: GOLD}}>empty</span></Txt></Abs>
      <Abs x={960} y={130} o={on(t, a + 0.3)}><Txt s={50}>The solar system, shrunk</Txt></Abs>
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------- proxima
const Proxima: React.FC<P> = ({t, c, a}) => {
  const globe = win(t, c[2], c[3] + 0.2);
  const yrs = lerp(t, [c[4], c[4] + 2], [0, 74000]);
  const arc = lerp(t, [c[2] + 0.6, c[2] + 3], [0, 1]);
  return (
    <AbsoluteFill>
      <div style={{opacity: win(t, a, c[2] + 0.2)}}>
        <Planet x={200} y={540} d={30} kind="sun" />
        <Star x={1720} y={540} d={26} color="#ff5a3a" />
        <Abs x={200} y={610}><Txt s={36}>Sun</Txt></Abs>
        <Abs x={1720} y={610}><Txt s={36}>Proxima Centauri</Txt></Abs>
        <Dim x1={215} x2={1705} y={440} label="4.2 light-years" s={56} />
        <Abs x={960} y={720} o={on(t, c[1])}><Txt s={48} c={GOLD}>≈ 268,000 Earth-to-Sun steps</Txt><Txt s={34} c={DIM}>the whole solar system out to Neptune would be a fraction of a pixel here</Txt></Abs>
      </div>
      <div style={{opacity: globe}}>
        <Planet x={960} y={560} d={620} kind="earth" />
        <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0}}>
          <path d="M 680 560 A 280 120 0 0 0 1240 560" fill="none" stroke={GOLD} strokeWidth={8} strokeDasharray={`${arc * 800} 2000`} />
          <circle cx={680} cy={560} r={12} fill={GOLD} />
        </svg>
        <Abs x={960} y={140}><Txt s={46}>In the beach ball model, Proxima is</Txt><Txt s={56} c={GOLD}>~20,000 km away: halfway around Earth</Txt></Abs>
      </div>
      <div style={{opacity: on(t, c[3] - 0.1)}}>
        <Probe x={lerp(t, [c[3], c[5]], [300, 520])} y={540} s={80} />
        <Star x={1720} y={540} d={26} color="#ff5a3a" />
        <Abs x={1100} y={420}><Txt s={42} c={DIM}>Voyager at 17 km per second</Txt><Txt s={100} c={GOLD} w={900}>{fmt(yrs)} years</Txt></Abs>
        <Abs x={960} y={850} o={on(t, c[5])}><Txt s={50}>Space between stars is almost entirely empty</Txt></Abs>
      </div>
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------- galaxy
const GalaxyS: React.FC<P> = ({t, c, a}) => {
  const gx = 900, gy = 560, gr = 430;
  const rot = t * 2;
  const orbit = lerp(t, [c[3] + 0.3, c[3] + 6], [0, 1]);
  const sa = rot * Math.PI / 180 + 2.2 + orbit * Math.PI * 2;
  const srr = gr * 0.52;
  const light = lerp(t, [c[2] + 0.4, c[2] + 3.4], [0, 1]);
  return (
    <AbsoluteFill>
      <Galaxy x={gx} y={gy} r={gr} rot={rot} o={on(t, a - 0.2, 1)} />
      <Abs x={1600} y={300} o={on(t, c[0] + 1)}><Txt s={42} c={DIM}>stars in the Milky Way</Txt><Txt s={70} c={GOLD} w={900}>100–400 billion</Txt></Abs>
      <Dim x1={gx - gr} x2={gx + gr} y={gy + gr + 20} o={win(t, c[1], c[3])} label="≈ 100,000 light-years" below s={46} />
      <div style={{opacity: win(t, c[2], c[3])}}>
        <div style={{position: 'absolute', left: gx - gr + light * 2 * gr - 12, top: gy - 12, width: 24, height: 24, borderRadius: 12, background: '#fff6a0', boxShadow: '0 0 30px 10px #fff6a088'}} />
        <Abs x={1600} y={560}><Txt s={42} c={DIM}>light needs</Txt><Txt s={70} c={GOLD} w={900}>100,000 years</Txt></Abs>
      </div>
      <div style={{opacity: on(t, c[3])}}>
        <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0}}><circle cx={gx} cy={gy} r={srr} fill="none" stroke={GOLD} strokeWidth={2} strokeDasharray="8 8" opacity={0.6} /></svg>
        <div style={{position: 'absolute', left: gx + Math.cos(sa) * srr - 10, top: gy + Math.sin(sa) * srr - 10, width: 20, height: 20, borderRadius: 10, background: GOLD, boxShadow: `0 0 20px 6px ${GOLD}`}} />
        <Abs x={1600} y={560} o={win(t, c[3], c[5])}><Txt s={42} c={DIM}>one lap of the Sun</Txt><Txt s={70} c={GOLD} w={900}>230 million years</Txt></Abs>
        <Abs x={1600} y={760} o={win(t, c[4], c[5])}><Txt s={42}>Last time here:</Txt><Txt s={42} c={GOLD}>the first dinosaurs</Txt></Abs>
      </div>
      <div style={{opacity: on(t, c[5])}}>
        <div style={{position: 'absolute', left: gx - 40, top: gy - 40, width: 80, height: 80, borderRadius: 40, background: 'radial-gradient(circle, #000 35%, #ffb84d 55%, transparent 70%)', transform: `scale(${1 + 0.1 * Math.sin(t * 4)})`}} />
        <Abs x={1600} y={560}><Txt s={42}>Sagittarius A*</Txt><Txt s={38} c={GOLD}>a black hole of ~4 million Suns</Txt></Abs>
      </div>
      <div style={{opacity: on(t, c[6])}}>
        <Abs x={gx + Math.cos(sa) * srr} y={gy + Math.sin(sa) * srr - 50}><Txt s={36} c={GOLD}>You are here</Txt></Abs>
        <Abs x={1600} y={760}><Txt s={42} c={DIM}>26,000 light-years from the center</Txt></Abs>
      </div>
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------- local group / Laniakea
const LG = (() => { const r = rng(5); return Array.from({length: 40}, () => ({x: 960 + (r() - 0.5) * 1300, y: 540 + (r() - 0.5) * 700, s: r() * 5 + 2})); })();
const LANI = (() => { const r = rng(17); const p: {x: number; y: number; s: number; c: string}[] = []; for (let i = 0; i < 1600; i++) { const a = r() * Math.PI * 2, d = Math.pow(r(), 0.6) * 440; const arm = Math.sin(a * 3 + d / 90) * 40; p.push({x: 960 + Math.cos(a) * (d + arm), y: 540 + Math.sin(a) * (d + arm) * 0.8, s: r() * 2 + 0.8, c: r() < 0.3 ? '#ffd9a0' : '#bcd4ff'}); } return p; })();
const Local: React.FC<P> = ({t, c, a}) => {
  const lg = on(t, c[3]) * (1 - on(t, c[4] - 0.3));
  const lani = on(t, c[4] - 0.3, 1) * (1 - on(t, c[6] - 0.3));
  const pair = 1 - on(t, c[3]) + on(t, c[6] - 0.3);
  const close = lerp(t, [c[6] + 0.5, c[6] + 5], [0, 1]);
  return (
    <AbsoluteFill>
      <div style={{opacity: Math.min(1, pair)}}>
        <Galaxy x={420 + close * 400} y={540} r={23} rot={t * 6} />
        <Galaxy x={1500 - close * 400} y={540} r={40} rot={-t * 4} tilt={0.4} o={on(t, c[1] - 0.3)} />
        <Abs x={420 + close * 400} y={610}><Txt s={36}>Milky Way</Txt></Abs>
        <Abs x={1500 - close * 400} y={610} o={on(t, c[1])}><Txt s={36}>Andromeda</Txt></Abs>
        <div style={{opacity: on(t, c[1]) * (1 - on(t, c[6] - 0.3))}}><Dim x1={445} x2={1460} y={430} label="2.5 million light-years" s={50} /></div>
        <Abs x={960} y={150} o={on(t, c[1]) * (1 - on(t, c[6] - 0.3))}><Txt s={36} c={DIM}>sizes and distance to scale</Txt></Abs>
        <div style={{opacity: win(t, c[2], c[3])}}>
          <div style={{position: 'absolute', left: 360, top: 820, width: 1200, height: 10, background: '#ffffff30', borderRadius: 5}} />
          <div style={{position: 'absolute', left: 360, top: 800, width: 4, height: 50, background: GOLD}} />
          <div style={{position: 'absolute', left: 360 + 1200 * (1 - 0.3 / 2.5), top: 800, width: 4, height: 50, background: '#4dd2ff'}} />
          <Abs x={360} y={890} anchor="l"><Txt s={32} c={GOLD}>light leaves Andromeda, 2.5 million years ago</Txt></Abs>
          <Abs x={1560} y={760} anchor="r"><Txt s={32} c="#4dd2ff">modern humans, ~300,000 years ago</Txt></Abs>
          <Abs x={1560} y={890} anchor="r"><Txt s={32}>today</Txt></Abs>
        </div>
        <Abs x={960} y={860} o={on(t, c[6])}><Txt s={50}>Falling toward each other:</Txt><Txt s={50} c={GOLD}>a possible collision in several billion years</Txt></Abs>
      </div>
      <div style={{opacity: lg}}>
        {LG.map((g, i) => <div key={i} style={{position: 'absolute', left: g.x, top: g.y, width: g.s * 2, height: g.s * 2, borderRadius: '50%', background: '#cfe0ff', boxShadow: '0 0 8px #cfe0ff', opacity: on(t, c[3] + i * 0.03)}} />)}
        <Galaxy x={760} y={560} r={23} rot={t * 6} />
        <Galaxy x={1150} y={520} r={40} rot={-t * 4} tilt={0.4} />
        <Abs x={960} y={150}><Txt s={50}>The Local Group</Txt><Txt s={36} c={DIM}>dozens of smaller galaxies</Txt></Abs>
      </div>
      <div style={{opacity: lani}}>
        <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0}}>
          {LANI.map((p, i) => <circle key={i} cx={p.x} cy={p.y} r={p.s} fill={p.c} opacity={0.7} />)}
          <circle cx={1180} cy={470} r={10} fill="none" stroke={GOLD} strokeWidth={3} />
        </svg>
        <Abs x={1180} y={430}><Txt s={30} c={GOLD}>we are in here</Txt></Abs>
        <Abs x={960} y={110}><Txt s={56}>Laniakea supercluster</Txt></Abs>
        <Abs x={960} y={1020} o={on(t, c[5])}><Txt s={50} c={GOLD}>~500 million light-years across</Txt></Abs>
      </div>
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------- universe
const WEB = (() => {
  const r = rng(23); const n: {x: number; y: number}[] = [];
  for (let i = 0; i < 170; i++) n.push({x: r() * 2100 - 90, y: r() * 1260 - 90});
  const e: [number, number][] = [];
  n.forEach((p, i) => n.forEach((q, j) => { if (j > i && Math.hypot(p.x - q.x, p.y - q.y) < 170) e.push([i, j]); }));
  return {n, e};
})();
const DEEP = (() => { const r = rng(31); return Array.from({length: 420}, () => ({x: r() * W, y: r() * H, rx: r() * 14 + 2, ry: r() * 7 + 1.5, a: r() * 180, c: ['#ffe3b0', '#bcd4ff', '#ffb3c6', '#fff'][Math.floor(r() * 4)]})); })();
const Universe: React.FC<P> = ({t, c, a}) => {
  const z = loglerp(t, [c[1], c[2] + 1.2], [1, 0.62]);
  const deep = win(t, c[5] + 0.6, c[9] - 0.3);
  const beyond = on(t, c[10]);
  return (
    <AbsoluteFill>
      <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0, opacity: on(t, a - 0.3, 1.2) * (1 - deep)}}>
        <defs><radialGradient id="obs"><stop offset="0.92" stopColor="white" stopOpacity="1" /><stop offset="1" stopColor="white" stopOpacity={0.12 + 0.6 * beyond} /></radialGradient><mask id="obsm"><rect width={W} height={H} fill={`rgba(255,255,255,${on(t, c[2]) ? 0.15 + 0.55 * beyond : 1})`} /><circle cx={960} cy={540} r={440} fill="white" /></mask></defs>
        <g transform={`translate(960 540) scale(${z}) translate(-960 -540)`} mask={on(t, c[2]) > 0 ? 'url(#obsm)' : undefined}>
          {WEB.e.map(([i, j], k) => <line key={k} x1={WEB.n[i].x} y1={WEB.n[i].y} x2={WEB.n[j].x} y2={WEB.n[j].y} stroke="#9fb8ff" strokeWidth={2.2} opacity={0.35 * on(t, a + (k % 30) * 0.05, 0.8)} />)}
          {WEB.n.map((p, i) => <circle key={i} cx={p.x} cy={p.y} r={4 + (i % 5)} fill="#e8eeff" opacity={0.85} />)}
        </g>
        <circle cx={960} cy={540} r={440} fill="none" stroke={GOLD} strokeWidth={3} opacity={on(t, c[2]) * (1 - 0.5 * beyond)} />
      </svg>
      <div style={{opacity: 1 - deep}}>
        <Abs x={960} y={110} o={win(t, c[1], c[2] + 0.2)}><Txt s={60}>The cosmic web</Txt></Abs>
        <Abs x={1560} y={110} o={on(t, c[2])}><Txt s={52}>The observable universe</Txt></Abs>
        <div style={{opacity: win(t, c[3], c[5] + 0.6)}}><Dim x1={520} x2={1400} y={540} label="≈ 93 billion light-years" s={52} /></div>
        <Abs x={960} y={1030} o={win(t, c[4], c[5] + 0.6)}><Txt s={46} c={GOLD}>hundreds of billions of galaxies, maybe 2 trillion</Txt></Abs>
        <Abs x={960} y={1030} o={on(t, c[10])}><Txt s={50} c={GOLD}>and likely much more beyond what we can see</Txt></Abs>
        <div style={{position: 'absolute', left: 1180, top: 300, width: 22, height: 22, border: '3px solid white', opacity: win(t, c[5], c[5] + 0.8, 0.2)}} />
      </div>
      <div style={{opacity: deep, background: '#020208', position: 'absolute', left: 0, top: 0, width: W, height: H}}>
        <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0}}>
          {DEEP.map((g, i) => <ellipse key={i} cx={g.x} cy={g.y} rx={g.rx} ry={g.ry} transform={`rotate(${g.a} ${g.x} ${g.y})`} fill={g.c} opacity={0.75 * on(t, c[5] + 0.6 + (i % 40) * 0.04, 0.4)} />)}
          <ellipse cx={1380} cy={300} rx={5} ry={3} fill="#ff3a3a" opacity={on(t, c[8])} />
          <circle cx={1380} cy={300} r={30} fill="none" stroke={GOLD} strokeWidth={3} opacity={on(t, c[8])} />
        </svg>
        <Abs x={960} y={80}><div style={{background: '#000a', padding: '10px 24px', borderRadius: 14}}><Txt s={46}>One deep image from the James Webb telescope (illustration)</Txt></div></Abs>
        <Abs x={960} y={1000} o={win(t, c[6], c[8])}><div style={{background: '#000a', padding: '10px 24px', borderRadius: 14}}><Txt s={46} c={GOLD}>a patch the size of a grain of sand at arm's length</Txt></div></Abs>
        <Abs x={960} y={1000} o={on(t, c[8])}><div style={{background: '#000a', padding: '10px 24px', borderRadius: 14}}><Txt s={46} c={GOLD}>light from the farthest: 13+ billion years old</Txt></div></Abs>
      </div>
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------- outro
const Outro: React.FC<P> = ({t, c, a, b}) => {
  const items: [number, React.ReactNode, string][] = [
    [c[0], <div key="u" style={{width: 220, height: 220, borderRadius: '50%', border: `4px dashed ${GOLD}`}} />, 'the universe'],
    [c[1], <svg key="w" width={360} height={300} style={{position: 'absolute', left: -70, top: -40}}>{WEB.e.map(([i, j], k) => <line key={k} x1={(WEB.n[i].x / W) * 360} y1={(WEB.n[i].y / H) * 300} x2={(WEB.n[j].x / W) * 360} y2={(WEB.n[j].y / H) * 300} stroke="#9fb8ff" strokeWidth={1.5} opacity={0.7} />)}</svg>, 'galaxies'],
    [c[2], <Galaxy key="g" x={110} y={110} r={200} rot={t * 6} />, 'the Milky Way'],
    [c[3], <Planet key="s" x={110} y={110} d={180} kind="sun" />, 'one star'],
    [c[4], <Planet key="e" x={110} y={110} d={180} kind="earth" />, 'a blue planet'],
    [c[5], <Pip key="p" x={110} y={220} h={220} t={t} wave={1} />, 'Pip'],
  ];
  const cur = items.reduce((acc, it, i) => (t >= it[0] - 0.2 ? i : acc), 0);
  const next = on(t, c[6]);
  return (
    <AbsoluteFill>
      <div style={{opacity: 1 - next}}>
        {items.map(([at, node, name], i) => (
          <div key={name} style={{position: 'absolute', left: 960 - 110, top: 300 - 110 + 100, width: 220, height: 220, opacity: i === cur ? 1 : 0, transform: `scale(${0.7 + 0.3 * on(t, at - 0.2, 0.5)})`}}>
            <div style={{position: 'relative', width: 220, height: 220, display: 'flex', alignItems: 'center', justifyContent: 'center'}}>{node}</div>
          </div>
        ))}
        <div style={{position: 'absolute', top: 760, left: 0, width: W, display: 'flex', justifyContent: 'center', gap: 22, fontFamily: FONT}}>
          {items.map(([at, , name], i) => <div key={name} style={{fontSize: 38, fontWeight: 700, color: i === cur ? GOLD : '#ffffff99', opacity: on(t, at - 0.2)}}>{name}{i < items.length - 1 ? '  ←' : ''}</div>)}
        </div>
      </div>
      <div style={{opacity: next}}>
        <Abs x={960} y={330}><Txt s={46} c={DIM}>NEXT TIME</Txt><Txt s={90} w={900}>How far away is</Txt><Txt s={90} w={900} c={GOLD}>everything in space?</Txt></Abs>
        <SubscribeButton x={960} y={720} p={on(t, c[7] - 0.1, 0.5)} pressed={t > c[7] + 1.3} />
        <Pip x={1640} y={1000} h={280} t={t} wave={1} />
      </div>
    </AbsoluteFill>
  );
};

// ---------------------------------------------------------------- end screen (YouTube end screen elements go on top in Studio)
const EndScreen: React.FC<{t: number; a: number}> = ({t, a}) => (
  <AbsoluteFill style={{opacity: on(t, a, 0.8)}}>
    <Abs x={960} y={140}><Txt s={70} w={900}>The Scale of It</Txt><Txt s={38} c={DIM}>the universe, to scale</Txt></Abs>
    <div style={{position: 'absolute', left: 230, top: 330, width: 800, height: 450, borderRadius: 20, border: '3px dashed #ffffff25'}} />
    <div style={{position: 'absolute', left: 1230, top: 380, width: 340, height: 340, borderRadius: '50%', border: '3px dashed #ffffff25'}} />
    <Pip x={1400} y={1040} h={200} t={t} wave={0.6} />
  </AbsoluteFill>
);

const CHAPTER: Record<string, [string, string]> = {
  earth: ['Step 1 · Earth', 'Pip · 1.7 m'], moon: ['Step 2 · The Moon', 'Earth · 12,742 km'], planets: ['Step 3 · The planets', 'Earth · 12,742 km'],
  sun: ['Step 4 · The Sun', 'Earth · 12,742 km'], stars: ['Step 5 · Giant stars', 'the Sun · 1.39 million km'], system: ['Step 6 · The solar system', 'Earth to Sun · 150 million km'],
  model: ['Step 6 · A model you could walk', 'a beach ball Sun'], proxima: ['Step 7 · The nearest star', 'Earth to Sun · 150 million km'],
  galaxy: ['Step 8 · The Milky Way', 'light-years'], local: ['Step 9 · Our neighbors', 'the Milky Way · 100,000 light-years'], universe: ['Step 10 · The observable universe', 'galaxies'],
};
const SCENES: Record<string, React.FC<P>> = {open: Open, earth: EarthS, moon: MoonS, planets: Planets, sun: SunS, cta: Cta, stars: StarsS, system: System, model: ModelS, proxima: Proxima, galaxy: GalaxyS, local: Local, universe: Universe, outro: Outro};

const Hud: React.FC<{t: number}> = ({t}) => {
  const s = TL.sections.find((x) => t >= x.start - 0.3 && t < x.end - 0.3);
  if (!s || !CHAPTER[s.id]) return null;
  const [title, ruler] = CHAPTER[s.id];
  const o = win(t, s.start - 0.3, s.end - 0.3, 0.5);
  return (
    <>
      <div style={{position: 'absolute', left: 40, top: 32, opacity: o, fontFamily: FONT, fontSize: 30, fontWeight: 800, letterSpacing: 2, color: GOLD, textTransform: 'uppercase'}}>{title}</div>
      <div style={{position: 'absolute', left: 40, bottom: 30, opacity: o * 0.9, fontFamily: FONT, fontSize: 26, color: '#c9cdea', background: '#0008', padding: '8px 18px', borderRadius: 20}}>Ruler: {ruler}</div>
    </>
  );
};

export const Lv01: React.FC<{audio?: string}> = ({audio}) => {
  const t = useT();
  return (
    <AbsoluteFill style={{background: 'radial-gradient(circle at 50% 30%, #141a3a 0%, #05060d 75%)', fontFamily: FONT, color: 'white', overflow: 'hidden'}}>
      {audio ? <Audio src={staticFile(audio)} /> : null}
      <Starfield t={t} />
      {TL.sections.map((s, k) => {
        const S = SCENES[s.id];
        const a = s.start, b = s.end;
        if (t < a - 0.8 || t > b + 0.6) return null;
        const o = Math.min(on(t, a - 0.8, 0.7), 1 - on(t, b - 0.1, 0.6));
        return <AbsoluteFill key={s.id} style={{opacity: k === 0 ? 1 - on(t, b - 0.1, 0.6) : o}}><S t={t} c={s.cues} a={a} b={b} /></AbsoluteFill>;
      })}
      {t > TL.endcard - 0.5 ? <EndScreen t={t} a={TL.endcard} /> : null}
      <Hud t={t} />
    </AbsoluteFill>
  );
};
