import type { TopicConfig } from '../../src/types';
const config: TopicConfig = {
  id: 'greg6b', title: "Greg's Country Day 6 reveal 2 (ten houses)", brand: "GREG'S COUNTRY", fps: 30, width: 1080, height: 1920,
  voice: { name: 'rms', tempo: 1.0 },
  beats: [
    { id: 'r', shot: 'gr6Build', props: { opt: '2' }, text: "The tents are coming down... You picked two: ten small houses pop up! Every citizen finally gets a bed.", mood: 'hopeful', transition: 'cut', lead: 0.0, pad: 0.2,
      sfx: [{ word: 'The', name: 'rumble', vol: 0.6 }, { word: 'down...', name: 'thud', vol: 0.7 }, { word: 'houses', name: 'stamp', vol: 0.8 }, { word: 'bed.', name: 'cheer', vol: 0.6 }] },
  ],
};
export default config;
