import React from 'react';
import {AbsoluteFill, interpolate, useCurrentFrame, useVideoConfig} from 'remotion';
import {C, EASE, EASE_IN, F} from '../brand';
import {Grain} from '../components/Grain';
import {Route} from '../components/Route';

export type IntroProps = {name: string; nameAr: string; from: string; to: string; tagline: string};

// 4 s sting: a route draws from home to away, then the name lands.
export const Intro: React.FC<IntroProps> = ({name, nameAr, from, to, tagline}) => {
  const f = useCurrentFrame();
  const {width: W, height: H} = useVideoConfig();
  const u = Math.min(W, H) / 1080;
  const vertical = H > W;
  const e = (a: number, b: number, ease = EASE) => interpolate(f, [a, b], [0, 1], {easing: ease, extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});

  const routeY = H * (vertical ? 0.4 : 0.42);
  const x1 = W * (vertical ? 0.12 : 0.18);
  const x2 = W * (vertical ? 0.88 : 0.82);
  const settle = e(52, 80);
  const routeShift = -settle * H * 0.08;
  const routeFade = 1 - settle * 0.7;

  const word = e(58, 88);
  const ar = e(70, 92);
  const line = e(74, 98);
  const close = e(104, 120, EASE_IN);

  const label = (txt: string, x: number, a: number) => (
    <div style={{position: 'absolute', left: x, top: routeY + 34 * u + routeShift, transform: 'translateX(-50%)', opacity: a * (1 - settle), fontFamily: F.ar, fontWeight: 600, fontSize: 30 * u, color: C.sand, letterSpacing: 0.5}}>
      {txt}
    </div>
  );

  return (
    <AbsoluteFill style={{backgroundColor: C.ink, opacity: e(0, 10)}}>
      <AbsoluteFill style={{transform: `translateY(${routeShift}px)`, opacity: routeFade}}>
        <Route id="intro" from={[x1, routeY]} to={[x2, routeY]} lift={H * (vertical ? 0.12 : 0.22)} draw={e(6, 52)} dot={f < 8 ? -1 : e(8, 58)} pinFrom={e(4, 16)} pinTo={e(46, 58)} stroke={4 * u} />
      </AbsoluteFill>
      {label(from, x1, e(8, 22))}
      {label(to, x2, e(48, 60))}

      <AbsoluteFill style={{alignItems: 'center', justifyContent: 'center', top: H * 0.06}}>
        <div style={{fontFamily: F.latin, fontWeight: 600, color: C.sand, fontSize: (vertical ? 86 : 132) * u, letterSpacing: `${interpolate(word, [0, 1], [0.55, 0.16])}em`, opacity: word, filter: `blur(${(1 - word) * 14 * u}px)`, whiteSpace: 'nowrap', marginRight: `-${interpolate(word, [0, 1], [0.55, 0.16])}em`}}>
          {name.toUpperCase()}
        </div>
        <div style={{width: interpolate(line, [0, 1], [0, 220 * u]), height: 3 * u, background: C.amber, marginTop: 26 * u, borderRadius: 2}} />
        <div dir="rtl" style={{fontFamily: F.ar, fontWeight: 700, color: C.sand, fontSize: 56 * u, marginTop: 18 * u, opacity: ar, transform: `translateY(${(1 - ar) * 24 * u}px)`}}>
          {nameAr}
        </div>
        {tagline ? (
          <div dir="rtl" style={{fontFamily: F.arBody, color: C.amber, fontSize: 32 * u, marginTop: 10 * u, opacity: e(82, 100)}}>
            {tagline}
          </div>
        ) : null}
      </AbsoluteFill>

      <Grain />
      {/* Letterbox closes to black */}
      <div style={{position: 'absolute', left: 0, right: 0, top: 0, height: (H / 2) * close, background: '#000'}} />
      <div style={{position: 'absolute', left: 0, right: 0, bottom: 0, height: (H / 2) * close, background: '#000'}} />
    </AbsoluteFill>
  );
};
