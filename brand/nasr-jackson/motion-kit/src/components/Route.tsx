import React from 'react';
import {getLength, getPointAtLength} from '@remotion/paths';
import {C} from '../brand';

// The brand motif: a dashed flight route between two pins, drawn over time,
// with a light travelling along it.
export const Route: React.FC<{
  from: [number, number];
  to: [number, number];
  lift: number; // how high the arc rises, in px
  draw: number; // 0..1 how much of the route is visible
  dot: number; // 0..1 where the travelling light is (-1 hides it)
  pinFrom: number; // 0..1 pin scale
  pinTo: number;
  stroke: number;
  color?: string;
  id: string;
}> = ({from, to, lift, draw, dot, pinFrom, pinTo, stroke, color = C.amber, id}) => {
  const cx = (from[0] + to[0]) / 2;
  const cy = Math.min(from[1], to[1]) - lift;
  const d = `M ${from[0]} ${from[1]} Q ${cx} ${cy} ${to[0]} ${to[1]}`;
  const len = getLength(d);
  const p = dot >= 0 ? getPointAtLength(d, len * Math.min(1, dot)) : null;
  const pin = (x: number, y: number, s: number) =>
    s > 0 ? (
      <g transform={`translate(${x} ${y}) scale(${s})`}>
        <circle r={stroke * 5} fill="none" stroke={color} strokeWidth={stroke * 0.8} opacity={0.5} />
        <circle r={stroke * 2.2} fill={color} />
      </g>
    ) : null;
  return (
    <svg width="100%" height="100%" style={{position: 'absolute', inset: 0, overflow: 'visible'}}>
      <defs>
        <mask id={`m-${id}`} maskUnits="userSpaceOnUse">
          <path d={d} stroke="white" strokeWidth={stroke * 4} fill="none" strokeDasharray={len} strokeDashoffset={len * (1 - draw)} />
        </mask>
        <radialGradient id={`glow-${id}`}>
          <stop offset="0%" stopColor={color} stopOpacity={0.9} />
          <stop offset="100%" stopColor={color} stopOpacity={0} />
        </radialGradient>
      </defs>
      <path
        d={d}
        stroke={color}
        strokeWidth={stroke}
        strokeLinecap="round"
        strokeDasharray={`${stroke * 0.1} ${stroke * 3.2}`}
        fill="none"
        mask={`url(#m-${id})`}
      />
      {pin(from[0], from[1], pinFrom)}
      {pin(to[0], to[1], pinTo)}
      {p ? (
        <g>
          <circle cx={p.x} cy={p.y} r={stroke * 9} fill={`url(#glow-${id})`} />
          <circle cx={p.x} cy={p.y} r={stroke * 1.6} fill={C.sand} />
        </g>
      ) : null}
    </svg>
  );
};
