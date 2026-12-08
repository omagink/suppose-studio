import React from 'react';
import { Composition } from 'remotion';
import { Hall } from './Hall';
import T from './timeline.json';
export const Root: React.FC = () => (
  <Composition id="Hall" component={Hall} durationInFrames={Math.ceil(T.duration * 30)} fps={30} width={1080} height={1920} />
);
