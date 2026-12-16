import React from 'react';
import {AbsoluteFill, interpolate, useCurrentFrame, useVideoConfig} from 'remotion';
import {C, EASE, EASE_IN, F} from '../brand';

export type LowerThirdProps = {name: string; title: string};

// Name + role, right side (Arabic reads right to left). Transparent background.
export const LowerThird: React.FC<LowerThirdProps> = ({name, title}) => {
  const f = useCurrentFrame();
  const {width: W, height: H, durationInFrames: D} = useVideoConfig();
  const u = Math.min(W, H) / 1080;
  const vertical = H > W;
  const e = (a: number, b: number) => interpolate(f, [a, b], [0, 1], {easing: EASE, extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  const out = interpolate(f, [D - 18, D - 2], [0, 1], {easing: EASE_IN, extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});

  const bar = e(0, 12) * (1 - out);
  const panel = e(5, 24) * (1 - out);
  const t1 = e(10, 28) * (1 - out);
  const t2 = e(16, 32) * (1 - out);

  return (
    <AbsoluteFill>
      <div dir="rtl" style={{position: 'absolute', right: W * 0.06, bottom: H * (vertical ? 0.2 : 0.11), display: 'flex', alignItems: 'stretch', gap: 0}}>
        <div style={{width: 8 * u, background: C.amber, transform: `scaleY(${bar})`, transformOrigin: 'bottom', borderRadius: 2}} />
        <div style={{background: 'rgba(13,17,23,0.82)', backdropFilter: 'blur(6px)', padding: `${22 * u}px ${36 * u}px ${24 * u}px ${44 * u}px`, clipPath: `inset(0 0 0 ${(1 - panel) * 100}%)`, boxShadow: '0 12px 40px rgba(0,0,0,0.35)'}}>
          <div style={{fontFamily: F.ar, fontWeight: 800, fontSize: 64 * u, color: C.sand, lineHeight: 1.15, opacity: t1, transform: `translateX(${(1 - t1) * 30 * u}px)`}}>{name}</div>
          <div style={{display: 'flex', alignItems: 'center', gap: 14 * u, marginTop: 6 * u, opacity: t2}}>
            <div style={{width: 36 * u * t2, height: 2 * u, background: C.amber}} />
            <div style={{fontFamily: F.arBody, fontSize: 32 * u, color: C.sand, opacity: 0.85}}>{title}</div>
          </div>
        </div>
      </div>
    </AbsoluteFill>
  );
};
