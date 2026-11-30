import {Composition} from 'remotion';
import {LightRace} from './LightRace';

export const RemotionRoot = () => (
  <Composition id="LightRace" component={LightRace} durationInFrames={900} fps={30} width={1080} height={1920} />
);
