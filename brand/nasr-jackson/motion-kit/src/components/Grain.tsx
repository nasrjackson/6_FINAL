import React from 'react';
import {AbsoluteFill, useCurrentFrame} from 'remotion';

// Film grain + vignette. Seed steps every 2 frames so it shimmers like film, not static.
export const Grain: React.FC<{opacity?: number; vignette?: boolean}> = ({opacity = 0.07, vignette = true}) => {
  const frame = useCurrentFrame();
  const seed = Math.floor(frame / 2) % 12;
  return (
    <AbsoluteFill style={{pointerEvents: 'none'}}>
      <svg width="100%" height="100%" style={{position: 'absolute', opacity, mixBlendMode: 'overlay'}}>
        <filter id={`g${seed}`}>
          <feTurbulence type="fractalNoise" baseFrequency="0.85" numOctaves="2" seed={seed} stitchTiles="stitch" />
          <feColorMatrix type="saturate" values="0" />
        </filter>
        <rect width="100%" height="100%" filter={`url(#g${seed})`} />
      </svg>
      {vignette ? (
        <AbsoluteFill style={{background: 'radial-gradient(ellipse at center, rgba(0,0,0,0) 55%, rgba(0,0,0,0.55) 100%)'}} />
      ) : null}
    </AbsoluteFill>
  );
};
