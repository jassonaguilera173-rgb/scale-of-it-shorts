import {AbsoluteFill, Audio, Sequence, staticFile, useCurrentFrame} from 'remotion';
import {LightRaceVO} from './LightRaceVO';

// 3-second countdown, a beep on "1" (sync point), then the Short with the teleprompter.
export const LightRaceRecord = () => {
  const frame = useCurrentFrame();
  const n = 3 - Math.floor(frame / 30);
  return (
    <AbsoluteFill style={{background: '#07080f'}}>
      <Audio src={staticFile('sync-beep.wav')} />
      {frame < 90 ? (
        <AbsoluteFill style={{justifyContent: 'center', alignItems: 'center', color: 'white', fontFamily: 'Inter, Helvetica, Arial, sans-serif', textAlign: 'center'}}>
          <div style={{fontSize: 48, color: '#9aa0c8'}}>Start recording now. Read the red box out loud.</div>
          <div style={{fontSize: 360, fontWeight: 800, color: n === 1 ? '#ffd84d' : 'white'}}>{n}</div>
          <div style={{fontSize: 40, color: '#9aa0c8'}}>Keep the beep in your recording</div>
        </AbsoluteFill>
      ) : null}
      <Sequence from={90}>
        <LightRaceVO prompter />
      </Sequence>
    </AbsoluteFill>
  );
};
