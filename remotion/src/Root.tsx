import {Composition} from 'remotion';
import {LightRace} from './LightRace';
import {LightRaceVO, LIGHT_VO_SECONDS} from './LightRaceVO';

export const RemotionRoot = () => (
  <>
    <Composition id="LightRace" component={LightRace} durationInFrames={900} fps={30} width={1080} height={1920} />
    <Composition id="LightRaceVO" component={LightRaceVO} durationInFrames={LIGHT_VO_SECONDS * 30} fps={30} width={1080} height={1920} />
  </>
);
