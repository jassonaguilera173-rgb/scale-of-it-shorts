import {Composition} from 'remotion';
import {LightRace} from './LightRace';
import {LightRaceVO, LIGHT_SECONDS, LIGHT_FINAL_SECONDS} from './LightRaceVO';
import {LightRaceRecord} from './Countdown';
import {RecordAlong, Shell, ShortDef} from './kit';
import {speed, pluto, sun, everest} from './shorts/a';
import {day, trillion, jupiter, gap, drive, star, galaxy, daylen, heat} from './shorts/b';
import {inch1} from './inch/ep1';
import {INCH_EPS} from './inch/eps';
import {Combo, COMBOS, SINGLES, comboFrames} from './social/Combo';

export const SHORTS: ShortDef[] = [speed, pluto, sun, everest, day, trillion, jupiter, gap, drive, star, galaxy, daylen, heat, inch1, ...INCH_EPS];

export const RemotionRoot = () => (
  <>
    <Composition id="LightRace" component={LightRace} durationInFrames={900} fps={30} width={1080} height={1920} />
    <Composition id="LightRaceRecord" component={LightRaceRecord} durationInFrames={Math.round((LIGHT_SECONDS + 3) * 30)} fps={30} width={1080} height={1920} />
    <Composition id="LightRaceFinal" component={LightRaceVO} defaultProps={{audio: 'light-final-mix.wav'}} durationInFrames={Math.round(LIGHT_FINAL_SECONDS * 30)} fps={30} width={1080} height={1920} />
    {SHORTS.map((d) => (
      <Composition key={d.id} id={`${d.id}Record`} component={() => <RecordAlong def={d} />} durationInFrames={Math.round((d.seconds + 3) * 30)} fps={30} width={1080} height={1920} />
    ))}
    {SHORTS.map((d) => (
      <Composition key={d.id + 'F'} id={`${d.id}Final`} component={(p: {audio?: string}) => <Shell def={d} audio={p.audio} />} defaultProps={{audio: undefined as string | undefined}} durationInFrames={Math.round((d.seconds + 1) * 30)} fps={30} width={1080} height={1920} />
    ))}
    {[...COMBOS, ...SINGLES].map((c) => (
      <Composition key={c.id} id={c.id} component={() => <Combo def={c} />} durationInFrames={comboFrames(c)} fps={30} width={1080} height={1920} />
    ))}
  </>
);
