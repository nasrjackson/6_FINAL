import {Easing} from 'remotion';
import {loadFont} from '@remotion/fonts';
import {staticFile} from 'remotion';

// nasr jackson — "Departure" palette. Night sky, sodium airport light, paper.
export const C = {
  ink: '#0D1117', // background, deep night
  night: '#18212C', // panels on dark
  sand: '#F1E6D2', // text on dark, paper panels
  amber: '#E9A23B', // the accent: route, pins, highlights
  teal: '#4F8A8B', // distance, sea, secondary
  stamp: '#C8553D', // passport-stamp red, use rarely
};

export const F = {
  ar: 'Cairo', // Arabic headlines
  arBody: 'IBM Plex Sans Arabic', // Arabic body, captions
  latin: 'Rubik', // wordmark, numbers, coordinates
};

// One curve for everything: fast start, long soft landing. Calm, cinematic.
export const EASE = Easing.bezier(0.22, 1, 0.36, 1);
export const EASE_IN = Easing.bezier(0.64, 0, 0.78, 0);

loadFont({family: F.ar, url: staticFile('fonts/Cairo.ttf'), weight: '200 1000'});
loadFont({family: F.arBody, url: staticFile('fonts/IBMPlexSansArabic-Regular.ttf'), weight: '400'});
loadFont({family: F.arBody, url: staticFile('fonts/IBMPlexSansArabic-Bold.ttf'), weight: '700'});
loadFont({family: F.latin, url: staticFile('fonts/Rubik.ttf'), weight: '300 900'});
