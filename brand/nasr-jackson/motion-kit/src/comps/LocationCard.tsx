import React from 'react';
import {AbsoluteFill, interpolate, useCurrentFrame, useVideoConfig} from 'remotion';
import {C, EASE, EASE_IN, F} from '../brand';

export type LocationCardProps = {city: string; country: string; coords: string};

// "Where are we now": pin drops, city lands, coordinates type out. Transparent.
export const LocationCard: React.FC<LocationCardProps> = ({city, country, coords}) => {
  const f = useCurrentFrame();
  const {width: W, height: H, durationInFrames: D} = useVideoConfig();
  const u = Math.min(W, H) / 1080;
  const e = (a: number, b: number) => interpolate(f, [a, b], [0, 1], {easing: EASE, extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  const out = interpolate(f, [D - 16, D - 2], [0, 1], {easing: EASE_IN, extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  const vis = 1 - out;
  const drop = e(0, 16);
  const typed = Math.round(interpolate(f, [24, 24 + coords.length * 1.2], [0, coords.length], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'}));
  const caret = f % 16 < 8 && typed < coords.length;

  return (
    <AbsoluteFill style={{opacity: vis}}>
      <div dir="rtl" style={{position: 'absolute', right: W * 0.06, top: H * 0.08, display: 'flex', gap: 22 * u, alignItems: 'flex-start'}}>
        <svg width={44 * u} height={60 * u} viewBox="0 0 44 60" style={{transform: `translateY(${(1 - drop) * -40 * u}px)`, opacity: drop, marginTop: 10 * u}}>
          <path d="M22 2C11 2 3 10.5 3 21c0 14 19 35 19 35s19-21 19-35C41 10.5 33 2 22 2z" fill={C.amber} />
          <circle cx="22" cy="21" r="7" fill={C.ink} />
        </svg>
        <div>
          <div style={{fontFamily: F.ar, fontWeight: 800, fontSize: 84 * u, color: C.sand, lineHeight: 1.05, opacity: e(6, 22), transform: `translateY(${(1 - e(6, 22)) * 26 * u}px)`, textShadow: '0 4px 24px rgba(0,0,0,0.45)'}}>{city}</div>
          <div style={{fontFamily: F.arBody, fontWeight: 700, fontSize: 34 * u, color: C.amber, marginTop: 6 * u, opacity: e(14, 28)}}>{country}</div>
          <div dir="ltr" style={{fontFamily: F.latin, fontWeight: 400, fontSize: 24 * u, color: C.sand, opacity: 0.8, marginTop: 10 * u, letterSpacing: '0.12em', textAlign: 'right', textShadow: '0 2px 12px rgba(0,0,0,0.5)'}}>
            {coords.slice(0, typed)}
            <span style={{opacity: caret ? 1 : 0}}>▍</span>
          </div>
        </div>
      </div>
    </AbsoluteFill>
  );
};
