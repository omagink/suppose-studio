import type { TopicConfig } from '../../src/types';
const config: TopicConfig = {
  id: 'rm2m', title: 'Roommates Day 2 reveal Mason', brand: 'ROOMMATES', fps: 30, width: 1080, height: 1920,
  voice: { name: 'rms', tempo: 1.0 },
  beats: [
    { id: 'r', shot: 'rm2Reveal', props: { who: 'mason' }, text: "You voted. Mason does the dishes. Every single one. Mason says he's innocent. Nobody believes him.", mood: 'hopeful', lead: 0.1, pad: 0.35,
      sfx: [{ word: 'voted.', name: 'stamp', vol: 0.6 }, { word: 'dishes.', name: 'clink', vol: 0.8 }, { word: 'innocent.', name: 'sad', vol: 0.5 }, { word: 'Nobody', name: 'boing', vol: 0.5 }] },
  ],
};
export default config;
