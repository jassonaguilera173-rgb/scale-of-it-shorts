import React from 'react';
import {AbsoluteFill, Audio, Sequence, staticFile} from 'remotion';
import {Center, DIM, FONT, GOLD, ramp, Shell, ShortDef, SUN, usePop, useT} from '../kit';
import {LightRaceVO} from '../LightRaceVO';
import {speed, pluto, sun, everest} from '../shorts/a';
import {day, trillion, jupiter, gap, drive, star, galaxy, daylen, heat} from '../shorts/b';

/**
 * TikTok / Instagram cuts: 3 or 4 week-1 Shorts joined into one 60 s+ video.
 * Each Short is cut where its spoken "Subscribe..." line starts (found from the narration's silences),
 * so no YouTube wording or button is left. Short spoken bridges join them, and a platform-neutral
 * "Follow" card ends the video.
 */
const FPS = 30;
const f = (s: number) => Math.round(s * FPS);

type Clip = {kind: 'short'; def: ShortDef; cut: number} | {kind: 'light'; cut: number};
type Bridge = {kind: 'bridge'; audio: string; voice: number; next: string};
type Seg = Clip | Bridge;
export type ComboDef = {id: string; hook?: string; segs: Seg[]};

// Second where each Short's spoken subscribe line begins (start of the pause before it, +0.1 s).
const CUT = {Speed: 24.35, Light: 22.1, Pluto: 20.0, Sun: 20.0, Everest: 17.5, EarthDay: 18.43, Trillion: 17.05, Jupiter: 16.9, MoonGap: 15.0, Drive: 13.36, BigStar: 15.52, MilkyWay: 13.64, DayLength: 15.15, SunHeat: 15.42};
const short = (def: ShortDef): Clip => ({kind: 'short', def, cut: CUT[def.id as keyof typeof CUT]});
const bridge = (audio: string, voice: number, next: string): Bridge => ({kind: 'bridge', audio, voice, next});

const LEAD = 0.25; // silence before a bridge line
const TAIL = 0.45; // and after it
const END_SECONDS = 3.4;
const FOLLOW_VOICE_AT = 0.3;

export const COMBOS: ComboDef[] = [
  {id: 'TT1-Sun', hook: '3 Sun facts that sound made up', segs: [
    short(sun), bridge('bridge-sun-heat.wav', 1.47, 'How hot is the Sun?'),
    short(heat), bridge('bridge-sun-light.wav', 1.61, 'How far does sunlight go?'),
    {kind: 'light', cut: CUT.Light},
  ]},
  {id: 'TT2-Time', hook: 'Your sense of time is broken. Here’s proof.', segs: [
    short(speed), bridge('bridge-time-day.wav', 2.03, 'Earth’s whole history in one day'),
    short(day), bridge('bridge-time-trillion.wav', 1.25, 'How big is a trillion seconds?'),
    short(trillion),
  ]},
  {id: 'TT3-Planets', hook: '4 planet facts nobody taught you', segs: [
    short(pluto), bridge('bridge-planets-gap.wav', 1.14, 'Do all the planets fit between Earth and the Moon?'),
    short(gap), bridge('bridge-planets-jupiter.wav', 1.22, 'How many Earths fit inside Jupiter?'),
    short(jupiter), bridge('bridge-planets-day.wav', 1.40, 'How long is a day on each planet?'),
    short(daylen),
  ]},
  {id: 'TT4-ZoomOut', hook: 'From the deepest ocean to the edge of the galaxy', segs: [
    short(everest), bridge('bridge-zoom-drive.wav', 1.07, 'How long would it take to drive to the Moon?'),
    short(drive), bridge('bridge-zoom-star.wav', 1.68, 'How big is the biggest star we know?'),
    short(star), bridge('bridge-zoom-galaxy.wav', 1.23, 'How big is the Milky Way?'),
    short(galaxy),
  ]},
];

/** Instagram Reels: each week-1 Short on its own, with the Follow ending instead of Subscribe. */
export const SINGLES: ComboDef[] = (
  [['01', speed], ['02', null], ['03', pluto], ['04', sun], ['05', everest], ['06', day], ['07', trillion], ['08', jupiter], ['09', gap], ['10', drive], ['11', star], ['12', galaxy], ['13', daylen], ['14', heat]] as [string, ShortDef | null][]
).map(([n, d]) => ({id: `IG${n}-${d ? d.id : 'Light'}`, segs: [d ? short(d) : {kind: 'light', cut: CUT.Light}]}));

const segSeconds = (s: Seg) => (s.kind === 'bridge' ? LEAD + s.voice + TAIL : s.cut);
export const comboFrames = (c: ComboDef) => c.segs.reduce((n, s) => n + f(segSeconds(s)), 0) + f(END_SECONDS);

const BridgeCard: React.FC<{b: Bridge; part: number; parts: number}> = ({b, part, parts}) => {
  const p = usePop(0.05);
  return (
    <Center style={{background: 'radial-gradient(circle at 50% 40%, #1b1f3a 0%, #07080f 75%)', fontFamily: FONT}}>
      <div style={{fontSize: 44, letterSpacing: 6, color: DIM, fontWeight: 700}}>PART {part} OF {parts}</div>
      <div style={{fontSize: 96, fontWeight: 800, color: GOLD, marginTop: 40, lineHeight: 1.1, transform: `scale(${0.85 + 0.15 * Math.min(p, 1)})`, opacity: Math.min(p, 1)}}>{b.next}</div>
      <Audio src={staticFile('social/' + b.audio)} />
    </Center>
  );
};

const FollowCard: React.FC = () => {
  const t = useT();
  const p = usePop(0);
  const btn = usePop(0.4);
  const press = t > 1.6;
  return (
    <Center style={{opacity: Math.min(p, 1), background: '#07080f', fontFamily: FONT, color: 'white'}}>
      <Sequence from={f(FOLLOW_VOICE_AT)}><Audio src={staticFile('social/follow-cta.wav')} /></Sequence>
      <div style={{width: 150, height: 150, borderRadius: 75, background: SUN, boxShadow: '0 0 90px 30px rgba(255,190,40,0.45)'}} />
      <div style={{fontSize: 92, fontWeight: 800, marginTop: 70}}>The Scale of It</div>
      <div style={{fontSize: 50, color: GOLD, marginTop: 16}}>The universe, to scale</div>
      <div style={{marginTop: 70, transform: `scale(${Math.min(btn, 1.05)})`, padding: '30px 90px', borderRadius: 60, fontSize: 64, fontWeight: 800, letterSpacing: 2, color: press ? '#cfcfcf' : '#07080f', background: press ? '#3a3a3a' : GOLD, boxShadow: press ? 'none' : '0 0 50px 8px rgba(255,216,77,0.45)'}}>
        {press ? 'FOLLOWING ✓' : '+ FOLLOW'}
      </div>
      <div style={{fontSize: 44, color: DIM, marginTop: 40}}>for more of the universe, to scale</div>
    </Center>
  );
};

/** Hook text for the first seconds, low on screen where the Shorts' openings leave space. */
const Hook: React.FC<{text: string}> = ({text}) => {
  const t = useT();
  const o = Math.min(ramp(t, 0, 0.2), 1 - ramp(t, 2.6, 3.0));
  return (
    <div style={{position: 'absolute', top: 1270, left: 50, right: 50, textAlign: 'center', opacity: o, fontFamily: FONT}}>
      <span style={{display: 'inline-block', background: GOLD, color: '#07080f', fontSize: 54, fontWeight: 800, lineHeight: 1.15, padding: '18px 30px', textWrap: 'balance', borderRadius: 22}}>{text}</span>
    </div>
  );
};

export const Combo: React.FC<{def: ComboDef}> = ({def}) => {
  const parts = def.segs.filter((s) => s.kind !== 'bridge').length;
  let at = 0;
  let part = 1;
  const seqs = def.segs.map((s, i) => {
    const from = at;
    const dur = f(segSeconds(s));
    at += dur;
    if (s.kind === 'bridge') part += 1;
    const body =
      s.kind === 'bridge' ? <Sequence from={f(LEAD)}><BridgeCard b={s} part={part} parts={parts} /></Sequence>
      : s.kind === 'light' ? <LightRaceVO audio="light-clone-mix.wav" />
      : <Shell def={s.def} audio={`${s.def.id}-clone.wav`} noEnd />;
    return (
      <Sequence key={i} from={from} durationInFrames={dur}>
        {s.kind === 'bridge' ? <AbsoluteFill style={{background: '#07080f'}} /> : null}
        {body}
      </Sequence>
    );
  });
  return (
    <AbsoluteFill style={{background: '#07080f'}}>
      {seqs}
      {def.hook ? <Sequence from={0} durationInFrames={f(3)}><Hook text={def.hook} /></Sequence> : null}
      <Sequence from={at}><FollowCard /></Sequence>
    </AbsoluteFill>
  );
};
