import React from 'react';
import {AbsoluteFill, interpolate, useCurrentFrame, useVideoConfig} from 'remotion';
import {C, EASE, EASE_IN, F} from '../brand';
import {Grain} from '../components/Grain';
import {Route} from '../components/Route';

export type ChapterCardProps = {number: string; label: string; title: string; chapter: number; total: number};

// Full-frame chapter break. The route at the bottom shows how far into the journey we are.
export const ChapterCard: React.FC<ChapterCardProps> = ({number, label, title, chapter, total}) => {
  const f = useCurrentFrame();
  const {width: W, height: H, durationInFrames: D} = useVideoConfig();
  const u = Math.min(W, H) / 1080;
  const e = (a: number, b: number) => interpolate(f, [a, b], [0, 1], {easing: EASE, extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  const out = interpolate(f, [D - 14, D], [0, 1], {easing: EASE_IN, extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  const num = e(0, 24);
  const ttl = e(8, 30);
  const prevP = (chapter - 1) / total;
  const nowP = chapter / total;
  const travel = interpolate(e(14, 50), [0, 1], [prevP, nowP]);
  const x1 = W * 0.1;
  const x2 = W * 0.9;
  const ry = H * 0.84;

  return (
    <AbsoluteFill style={{backgroundColor: C.ink, opacity: 1 - out}}>
      <AbsoluteFill dir="rtl" style={{alignItems: 'center', justifyContent: 'center', transform: `translateY(${-H * 0.04}px)`}}>
        <div style={{fontFamily: F.latin, fontWeight: 700, fontSize: 300 * u, lineHeight: 1, color: 'transparent', WebkitTextStroke: `${2.5 * u}px ${C.sand}`, opacity: num * 0.9, transform: `scale(${interpolate(num, [0, 1], [1.12, 1])})`}}>{number}</div>
        <div style={{fontFamily: F.arBody, fontWeight: 700, fontSize: 30 * u, color: C.amber, letterSpacing: 2, marginTop: 10 * u, opacity: ttl}}>{label}</div>
        <div style={{overflow: 'hidden', marginTop: 8 * u}}>
          <div style={{fontFamily: F.ar, fontWeight: 800, fontSize: 92 * u, color: C.sand, transform: `translateY(${(1 - ttl) * 110}%)`, maxWidth: W * 0.84, textAlign: 'center', lineHeight: 1.2}}>{title}</div>
        </div>
      </AbsoluteFill>
      {/* journey bar: right to left, Arabic direction */}
      <Route id="chap" from={[x2, ry]} to={[x1, ry]} lift={0.0001} draw={e(2, 20)} dot={-1} pinFrom={0} pinTo={0} stroke={3 * u} color={C.teal} />
      <Route id="chap2" from={[x2, ry]} to={[x2 - (x2 - x1) * travel, ry]} lift={0.0001} draw={1} dot={1} pinFrom={e(2, 12)} pinTo={0} stroke={3 * u} />
      <Grain />
    </AbsoluteFill>
  );
};
