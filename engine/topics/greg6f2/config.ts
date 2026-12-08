import type { TopicConfig } from '../../src/types';
const config: TopicConfig = {
  id: 'greg6f2', title: "Greg's Country Day 6 flag (housing 2)", brand: "GREG'S COUNTRY", fps: 30, width: 1080, height: 1920,
  voice: { name: 'rms', tempo: 1.0 },
  beats: [
    { id: 'f', shot: 'gr6Flag', props: { opt: '2' }, text: "And you picked the colors... Greg's Country finally has a flag!", mood: 'hopeful', transition: 'cut', lead: 0.0, pad: 0.4,
      sfx: [{ word: 'colors...', name: 'whoosh', vol: 0.6 }, { word: 'flag!', name: 'cheer', vol: 0.7 }, { word: 'flag!', name: 'stamp', vol: 0.6 }] },
  ],
};
export default config;
