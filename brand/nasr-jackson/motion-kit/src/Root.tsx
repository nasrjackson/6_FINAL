import React from 'react';
import {AbsoluteFill, Composition, Sequence, Series} from 'remotion';
import {Intro, IntroProps} from './comps/Intro';
import {LowerThird, LowerThirdProps} from './comps/LowerThird';
import {LocationCard, LocationCardProps} from './comps/LocationCard';
import {ChapterCard, ChapterCardProps} from './comps/ChapterCard';
import {RouteWipe} from './comps/RouteWipe';
import {EndScreen, EndScreenProps} from './comps/EndScreen';
import {Footage} from './components/Footage';

const FPS = 30;
const H16 = {width: 1920, height: 1080, fps: FPS};
const V916 = {width: 1080, height: 1920, fps: FPS};

const intro: IntroProps = {name: 'nasr jackson', nameAr: 'نصر جاكسون', from: 'القاهرة', to: 'نيويورك', tagline: ''};
const lower: LowerThirdProps = {name: 'نصر جاكسون', title: 'حكايات الغربة والسفر'};
const loc: LocationCardProps = {city: 'نيويورك', country: 'الولايات المتحدة', coords: '40.7128° N, 74.0060° W'};
const chap: ChapterCardProps = {number: '02', label: 'الفصل الثاني', title: 'متعطّش نفسك في سجن', chapter: 2, total: 8};
const end: EndScreenProps = {thanks: 'شكراً إنك كملت للآخر', next: 'فيديو تاني هيعجبك', subscribe: 'اشترك'};

// Everything in one clip, over stand-in footage, to review the look.
const Showcase: React.FC = () => (
  <AbsoluteFill style={{background: '#000'}}>
    <Series>
      <Series.Sequence durationInFrames={120}><Intro {...intro} /></Series.Sequence>
      <Series.Sequence durationInFrames={150}><Footage /><LowerThird {...lower} /></Series.Sequence>
      <Series.Sequence durationInFrames={150}><Footage /><LocationCard {...loc} /></Series.Sequence>
      <Series.Sequence durationInFrames={90}><ChapterCard {...chap} /></Series.Sequence>
      <Series.Sequence durationInFrames={180}><EndScreen {...end} /></Series.Sequence>
    </Series>
    {/* wipe across the location→chapter cut (cut happens at its middle frame) */}
    <Sequence from={420 - 15} durationInFrames={30}><RouteWipe /></Sequence>
  </AbsoluteFill>
);

export const RemotionRoot: React.FC = () => (
  <>
    <Composition id="Showcase" component={Showcase} durationInFrames={690} {...H16} />
    <Composition id="Intro" component={Intro} durationInFrames={120} {...H16} defaultProps={intro} />
    <Composition id="Intro-Vertical" component={Intro} durationInFrames={120} {...V916} defaultProps={intro} />
    <Composition id="LowerThird" component={LowerThird} durationInFrames={150} {...H16} defaultProps={lower} />
    <Composition id="LowerThird-Vertical" component={LowerThird} durationInFrames={150} {...V916} defaultProps={lower} />
    <Composition id="LocationCard" component={LocationCard} durationInFrames={150} {...H16} defaultProps={loc} />
    <Composition id="LocationCard-Vertical" component={LocationCard} durationInFrames={150} {...V916} defaultProps={loc} />
    <Composition id="ChapterCard" component={ChapterCard} durationInFrames={90} {...H16} defaultProps={chap} />
    <Composition id="ChapterCard-Vertical" component={ChapterCard} durationInFrames={90} {...V916} defaultProps={chap} />
    <Composition id="RouteWipe" component={RouteWipe} durationInFrames={30} {...H16} />
    <Composition id="RouteWipe-Vertical" component={RouteWipe} durationInFrames={30} {...V916} />
    <Composition id="EndScreen" component={EndScreen} durationInFrames={600} {...H16} defaultProps={end} />
  </>
);
