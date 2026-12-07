import type { TopicConfig } from '../../src/types';
const config: TopicConfig = {
  id: 'rm2', title: 'Roommates Day 2 - the second name', brand: 'ROOMMATES', fps: 30, width: 1080, height: 1920,
  voice: { name: 'rms', tempo: 1.0 },
  beats: [
    { id: 't', shot: 'rm2Twist', text: "But then Dev finds something. The pizza box... has a second name on it.", mood: 'mystery', transition: 'cut', lead: 0.05, pad: 0.25,
      sfx: [{ word: 'something.', name: 'ding', vol: 0.6 }, { word: 'box...', name: 'whoosh', vol: 0.5 }, { word: 'second', name: 'stamp', vol: 0.8 }] },
    { id: 'o', shot: 'rm2Tori', text: "Tori. The loud cook. She says she was making soup all night. There is no soup.", mood: 'mystery', transition: 'cut', lead: 0.05, pad: 0.25,
      sfx: [{ word: 'Tori.', name: 'pop' }, { word: 'soup', name: 'drip', vol: 0.6 }, { word: 'no', name: 'stamp', vol: 0.7 }] },
    { id: 'n', shot: 'rm2New', text: "And there is a new problem. Someone new just moved in. His name is Kaden. He brought nothing... except a very empty stomach.", mood: 'hopeful', transition: 'cut', lead: 0.05, pad: 0.25,
      sfx: [{ word: 'moved', name: 'pop' }, { word: 'Kaden.', name: 'twinkle', vol: 0.6 }, { word: 'nothing...', name: 'cricket', vol: 0.5 }, { word: 'stomach.', name: 'rumble', vol: 0.7 }] },
    { id: 'j', shot: 'rm2Rent', text: "Rent is still due Friday. The jar has three dollars.", mood: 'tense', transition: 'cut', lead: 0.05, pad: 0.25,
      sfx: [{ word: 'Friday.', name: 'stamp', vol: 0.7 }, { word: 'three', name: 'clink', vol: 0.8 }] },
    { id: 'c', shot: 'rm2Cta', text: "So who really ate it? Tori, or the new guy Kaden? Comment who did it. Follow to become a roommate. Like to pay the rent. Day three... the truth comes out.", mood: 'hopeful', transition: 'cut', lead: 0.05, pad: 2.4,
      sfx: [{ word: 'Tori,', name: 'pop' }, { word: 'Kaden?', name: 'pop' }, { word: 'Comment', name: 'pop' }, { word: 'Follow', name: 'pop' }, { word: 'Like', name: 'clink' }, { word: 'truth', name: 'stamp', vol: 0.7 }] },
  ],
};
export default config;
