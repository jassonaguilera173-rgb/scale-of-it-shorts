import React from 'react';
import {AbsoluteFill} from 'remotion';
import {FONT, GOLD, Pip, Planet, Star, Starfield} from './lkit';

/** 1280x720 thumbnail: a size ladder ending in a question mark. */
export const Thumb01: React.FC = () => (
  <AbsoluteFill style={{background: 'radial-gradient(circle at 70% 50%, #2a1430 0%, #05060d 70%)', fontFamily: FONT, overflow: 'hidden'}}>
    <div style={{transform: 'scale(0.6667)', transformOrigin: '0 0', width: 1920, height: 1080, position: 'absolute'}}>
      <Starfield t={3} />
      <Star x={1650} y={640} d={1100} color="#d8281e" />
      <Planet x={1000} y={700} d={330} kind="sun" />
      <Planet x={690} y={760} d={110} kind="earth" />
      <Pip x={520} y={830} h={170} t={0.5} wave={1} />
      <div style={{position: 'absolute', left: 70, top: 70, fontSize: 170, fontWeight: 900, color: 'white', lineHeight: 0.95, textShadow: '0 8px 30px #000'}}>HOW BIG<br /><span style={{color: GOLD}}>IS IT ALL?</span></div>
      <div style={{position: 'absolute', left: 1560, top: 420, fontSize: 380, fontWeight: 900, color: 'white', textShadow: '0 10px 40px #000'}}>?</div>
    </div>
  </AbsoluteFill>
);
