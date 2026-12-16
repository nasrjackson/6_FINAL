import React from 'react';
import {AbsoluteFill, interpolate, useCurrentFrame} from 'remotion';
import {C} from '../brand';

// Stand-in "footage" so overlays can be previewed. Not part of the kit output.
export const Footage: React.FC = () => {
  const f = useCurrentFrame();
  const x = interpolate(f, [0, 300], [30, 70]);
  return (
    <AbsoluteFill
      style={{
        background: `radial-gradient(circle at ${x}% 35%, #5d6f78 0%, #2a3640 40%, ${C.ink} 100%)`,
      }}
    />
  );
};
