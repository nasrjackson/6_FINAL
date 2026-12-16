import React from 'react';
import {AbsoluteFill, interpolate, useCurrentFrame, useVideoConfig} from 'remotion';
import {C, EASE, EASE_IN} from '../brand';

// 1 s transition. Fully covered at the middle frame: put your cut there. Transparent.
export const RouteWipe: React.FC = () => {
  const f = useCurrentFrame();
  const {width: W, height: H, durationInFrames: D} = useVideoConfig();
  const mid = D / 2;
  const inP = interpolate(f, [0, mid], [0, 1], {easing: EASE_IN, extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  const outP = interpolate(f, [mid, D], [0, 1], {easing: EASE, extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  // panel slides in from the right, leaves to the left (RTL reading direction)
  const x = f < mid ? (1 - inP) * W * 1.2 : -outP * W * 1.2;
  const skew = -12;
  return (
    <AbsoluteFill style={{overflow: 'hidden'}}>
      <div style={{position: 'absolute', top: -H * 0.2, height: H * 1.4, width: W * 1.4, left: -W * 0.2, transform: `translateX(${x}px) skewX(${skew}deg)`}}>
        <div style={{position: 'absolute', inset: 0, background: C.ink}} />
        <div style={{position: 'absolute', top: 0, bottom: 0, left: 0, width: Math.max(6, W * 0.008), background: C.amber, boxShadow: `0 0 40px ${C.amber}`}} />
        <div style={{position: 'absolute', top: 0, bottom: 0, right: 0, width: Math.max(6, W * 0.008), background: C.amber, boxShadow: `0 0 40px ${C.amber}`}} />
      </div>
    </AbsoluteFill>
  );
};
