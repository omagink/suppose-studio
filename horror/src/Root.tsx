import React from 'react';
import { Composition } from 'remotion';
import { Hall } from './Hall';
import { Doors } from './Doors';
import { H2Run, H2Hide, H2Body } from './H2';
import T from './timeline.json';
import D from './doors_timeline.json';
import A from './h2a_timeline.json';
import B from './h2b_timeline.json';
import Y from './h2body_timeline.json';
const C = (id: string, c: React.FC, d: number) => <Composition id={id} component={c} durationInFrames={Math.ceil(d * 30)} fps={30} width={1080} height={1920} />;
export const Root: React.FC = () => (
  <>
    {C('Hall', Hall, T.duration)}
    {C('Doors', Doors, D.duration)}
    {C('H2Run', H2Run, A.duration)}
    {C('H2Hide', H2Hide, B.duration)}
    {C('H2Body', H2Body, Y.duration)}
  </>
);
