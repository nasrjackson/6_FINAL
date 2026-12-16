import React from 'react';
import {AbsoluteFill, interpolate, useCurrentFrame, useVideoConfig} from 'remotion';
import {C, EASE, F} from '../brand';
import {Grain} from '../components/Grain';
import {Route} from '../components/Route';

export type EndScreenProps = {thanks: string; next: string; subscribe: string};

// 20 s end screen. The outlined boxes sit where you place YouTube's end-screen
// elements (two videos left, subscribe right) so they line up exactly.
export const EndScreen: React.FC<EndScreenProps> = ({thanks, next, subscribe}) => {
  const f = useCurrentFrame();
  const {width: W, height: H} = useVideoConfig();
  const u = Math.min(W, H) / 1080;
  const e = (a: number, b: number) => interpolate(f, [a, b], [0, 1], {easing: EASE, extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  const drift = interpolate(f, [0, 600], [0, -40 * u]);
  const boxW = W * 0.3;
  const boxH = boxW * 9 / 16;
  const box = (x: number, y: number, a: number) => (
    <div style={{position: 'absolute', left: x, top: y, width: boxW, height: boxH, border: `${2 * u}px solid rgba(241,230,210,0.35)`, borderRadius: 10 * u, opacity: a, transform: `translateY(${(1 - a) * 30 * u}px)`}} />
  );
  return (
    <AbsoluteFill style={{backgroundColor: C.ink}}>
      <AbsoluteFill style={{opacity: 0.25, transform: `translateX(${drift}px)`}}>
        <Route id="e1" from={[W * 0.05, H * 0.9]} to={[W * 0.55, H * 0.78]} lift={H * 0.2} draw={e(0, 60)} dot={-1} pinFrom={1} pinTo={1} stroke={2 * u} color={C.teal} />
        <Route id="e2" from={[W * 0.5, H * 0.95]} to={[W * 1.0, H * 0.7]} lift={H * 0.25} draw={e(20, 90)} dot={-1} pinFrom={1} pinTo={1} stroke={2 * u} color={C.teal} />
      </AbsoluteFill>
      <div dir="rtl" style={{position: 'absolute', top: H * 0.09, width: '100%', textAlign: 'center', fontFamily: F.ar, fontWeight: 800, fontSize: 72 * u, color: C.sand, opacity: e(0, 20), transform: `translateY(${(1 - e(0, 20)) * 20 * u}px)`}}>
        {thanks}
      </div>
      <div dir="rtl" style={{position: 'absolute', top: H * 0.25, left: W * 0.06, width: boxW, textAlign: 'right', fontFamily: F.arBody, fontWeight: 700, fontSize: 34 * u, color: C.amber, opacity: e(10, 28)}}>
        {next}
      </div>
      {box(W * 0.06, H * 0.32, e(12, 32))}
      {box(W * 0.06 + boxW + W * 0.03, H * 0.32, e(18, 38))}
      <div style={{position: 'absolute', right: W * 0.08, top: H * 0.32 + boxH / 2 - 110 * u, width: 220 * u, height: 220 * u, borderRadius: '50%', border: `${3 * u}px solid ${C.amber}`, opacity: e(24, 44), transform: `scale(${interpolate(e(24, 44), [0, 1], [0.8, 1])})`}} />
      <div dir="rtl" style={{position: 'absolute', right: W * 0.08, width: 220 * u, top: H * 0.32 + boxH / 2 + 130 * u, textAlign: 'center', fontFamily: F.ar, fontWeight: 700, fontSize: 32 * u, color: C.sand, opacity: e(30, 50)}}>
        {subscribe}
      </div>
      <Grain />
    </AbsoluteFill>
  );
};
