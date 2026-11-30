import {Composition} from 'remotion';
import {LightRace} from './LightRace';
import {LightRaceVO, LIGHT_SECONDS, LIGHT_FINAL_SECONDS} from './LightRaceVO';
import {LightRaceRecord} from './Countdown';
import {Lv01, LV01_SECONDS} from './long/Lv01';
import {Thumb01} from './long/Thumb01';
import {RecordAlong, Shell, ShortDef} from './kit';
import {speed, pluto, sun, everest} from './shorts/a';
import {day, trillion, jupiter, gap, drive, star, galaxy, daylen, heat} from './shorts/b';

export const SHORTS: ShortDef[] = [speed, pluto, sun, everest, day, trillion, jupiter, gap, drive, star, galaxy, daylen, heat];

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
    <Composition id="Thumb01" component={Thumb01} durationInFrames={1} fps={30} width={1280} height={720} />
    <Composition id="Lv01" component={Lv01} defaultProps={{audio: 'lv01-mix.wav' as string | undefined}} durationInFrames={Math.round(LV01_SECONDS * 30)} fps={30} width={1920} height={1080} />
  </>
);
