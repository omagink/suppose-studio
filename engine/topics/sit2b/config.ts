import type { TopicConfig } from '../../src/types';
const config: TopicConfig = {
  id: 'sit2b', title: 'Situationship Day 2 reveal B', brand: 'SITUATIONSHIP', fps: 30, width: 1080, height: 1920,
  voice: { name: 'rms', tempo: 1.0 },
  beats: [
    { id: 'r', shot: 's2Reveal', props: { opt: 'B' }, text: "You voted B. So he sent it. Who's this? Delivered. Read. And then... nothing.", mood: 'tense', lead: 0.1, pad: 0.35,
      sfx: [{ word: 'voted', name: 'stamp', vol: 0.6 }, { word: 'sent', name: 'whoosh', vol: 0.6 }, { word: 'Read.', name: 'ding', vol: 0.6 }, { word: 'nothing.', name: 'cricket', vol: 0.6 }] },
  ],
};
export default config;
