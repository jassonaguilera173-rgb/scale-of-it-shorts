import {Composition} from 'remotion';
import {LightRace} from './LightRace';
import {LightRaceVO, LIGHT_SECONDS, LIGHT_FINAL_SECONDS} from './LightRaceVO';
import {LightRaceRecord} from './Countdown';

export const RemotionRoot = () => (
  <>
    <Composition id="LightRace" component={LightRace} durationInFrames={900} fps={30} width={1080} height={1920} />
    <Composition id="LightRaceRecord" component={LightRaceRecord} durationInFrames={Math.round((LIGHT_SECONDS + 3) * 30)} fps={30} width={1080} height={1920} />
    <Composition id="LightRaceFinal" component={LightRaceVO} defaultProps={{audio: 'light-final-mix.wav'}} durationInFrames={Math.round(LIGHT_FINAL_SECONDS * 30)} fps={30} width={1080} height={1920} />
  </>
);
