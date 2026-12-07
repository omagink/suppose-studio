import type { TopicConfig } from '../../src/types';
const config: TopicConfig = {
  id: 'greg5a', title: "Greg's Country Day 5 reveal 1", brand: "GREG'S COUNTRY", fps: 30, width: 1080, height: 1920,
  voice: { name: 'rms', tempo: 1.0 },
  beats: [
    { id: 'r', shot: 'gr5Reveal', props: { opt: '1' }, text: "Day five. You picked one. The superhero flew across the lake... and the mafia packed up and left.", mood: 'hopeful', transition: 'cut', lead: 0.05, pad: 0.35,
      sfx: [{ word: 'picked', name: 'stamp', vol: 0.7 }, { word: 'flew', name: 'whoosh', vol: 0.7 }, { word: 'packed', name: 'cheer', vol: 0.6 }] },
  ],
};
export default config;
