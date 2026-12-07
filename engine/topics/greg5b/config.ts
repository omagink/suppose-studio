import type { TopicConfig } from '../../src/types';
const config: TopicConfig = {
  id: 'greg5b', title: "Greg's Country Day 5 reveal 2", brand: "GREG'S COUNTRY", fps: 30, width: 1080, height: 1920,
  voice: { name: 'rms', tempo: 1.0 },
  beats: [
    { id: 'r', shot: 'gr5Reveal', props: { opt: '2' }, text: "Day five. You picked two. The casino stays open... but now Greg takes a cut.", mood: 'hopeful', transition: 'cut', lead: 0.05, pad: 0.35,
      sfx: [{ word: 'picked', name: 'stamp', vol: 0.7 }, { word: 'stays', name: 'spark', vol: 0.6 }, { word: 'cut.', name: 'clink', vol: 0.8 }] },
  ],
};
export default config;
