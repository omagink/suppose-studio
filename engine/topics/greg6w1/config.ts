import type { TopicConfig } from '../../src/types';
const config: TopicConfig = {
  id: 'greg6w1', title: "Greg's Country Day 6 body (water crisis + vote; housing 1)", brand: "GREG'S COUNTRY", fps: 30, width: 1080, height: 1920,
  voice: { name: 'rms', tempo: 1.0 },
  beats: [
    { id: 'w', shot: 'gr6Water', props: { opt: '1' }, text: "But there's a new problem. The lake is turning green... and there's nothing clean to drink.", mood: 'tense', transition: 'cut', lead: 0.0, pad: 0.25,
      sfx: [{ word: 'But', name: 'rumble', vol: 0.5 }, { word: 'green...', name: 'drip', vol: 0.7 }, { word: 'drink.', name: 'gulp', vol: 0.6 }] },
    { id: 'c', shot: 'gr6Cta', props: { opt: '1' }, text: "So what does Greg do? One: dig a well. Cheap, but it could run dry. Two: build a water tower. Clean water for everyone, but it costs almost all our money. Comment one or two. And name our first street! Follow to become a citizen.", mood: 'hopeful', transition: 'cut', lead: 0.05, pad: 2.0,
      sfx: [{ word: 'One:', name: 'pop' }, { word: 'Two:', name: 'pop' }, { word: 'Comment', name: 'pop' }, { word: 'street!', name: 'twinkle', vol: 0.6 }, { word: 'Follow', name: 'stamp', vol: 0.6 }] },
  ],
};
export default config;
