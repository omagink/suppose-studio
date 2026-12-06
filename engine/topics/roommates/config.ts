/** ROOMMATES (working title: Four Roommates, One Fridge) - Day 1: the missing pizza. Clay look. */
import type { TopicConfig } from '../../src/types';
const config: TopicConfig = {
  id: 'roommates',
  title: 'Roommates Day 1 - Who ate the pizza',
  brand: 'ROOMMATES',
  fps: 30, width: 1080, height: 1920,
  voice: { name: 'rms', tempo: 1.2 },
  beats: [
    { id: 'r1', shot: 'rmHook', text: "Someone ate the last slice of pizza. It had a name on it. A sticky note. A label. And the note... is gone.", mood: 'mystery', lead: 0.05, pad: 0.2,
      sfx: [{ word: 'ate', name: 'pop', vol: 0.8 }, { word: 'name', name: 'ding', vol: 0.6 }, { word: 'gone', name: 'whoosh', vol: 0.6 }] },
    { id: 'r2', shot: 'rmIntro', text: "This is Dev. Four roommates. One apartment. Sixteen hundred dollars rent, due Friday. And one fridge that has seen things.", mood: 'hopeful', transition: 'cut', lead: 0.05, pad: 0.25,
      sfx: [{ word: 'Dev', name: 'pop' }, { word: 'Four', name: 'pop', vol: 0.6 }, { word: 'Sixteen', name: 'clink' }, { word: 'Friday', name: 'stamp', vol: 0.7 }, { word: 'seen', name: 'rumble', vol: 0.4 }] },
    { id: 'r3', shot: 'rmRules', text: "Here's how this works. Every like pays into the rent. Every follow is a new roommate we can't afford. And every comment decides who gets blamed.", mood: 'hopeful', transition: 'cut', lead: 0.05, pad: 0.25,
      sfx: [{ word: 'like', name: 'clink' }, { word: 'follow', name: 'pop' }, { word: 'comment', name: 'pop' }, { word: 'blamed', name: 'stamp', vol: 0.7 }] },
    { id: 'r4', shot: 'rmSearch', text: "Dev checks the fridge. Empty. He checks the trash. Crust. Warm crust. Someone ate it tonight.", mood: 'mystery', transition: 'cut', lead: 0.05, pad: 0.25,
      sfx: [{ word: 'fridge', name: 'thud', vol: 0.6 }, { word: 'Empty', name: 'cricket', vol: 0.5 }, { word: 'trash', name: 'thud', vol: 0.6 }, { word: 'Crust', name: 'pop' }, { word: 'tonight', name: 'rumble', vol: 0.6 }] },
    { id: 'r5', shot: 'rmSuspects', text: "Mason says he was out all night. His hands say otherwise. Kayla says she was asleep. She has never been asleep.", mood: 'mystery', transition: 'cut', lead: 0.05, pad: 0.25,
      sfx: [{ word: 'hands', name: 'ding', vol: 0.7 }, { word: 'otherwise', name: 'stamp', vol: 0.6 }, { word: 'asleep', name: 'snore', vol: 0.4 }, { word: 'never', name: 'boing', vol: 0.5 }] },
    { id: 'r6', shot: 'rmCamera', text: "Dev opens the security camera. The footage has a shadow... a hoodie... and a very guilty-looking chin.", mood: 'tense', transition: 'cut', lead: 0.05, pad: 0.25,
      sfx: [{ word: 'camera', name: 'tick', vol: 0.6 }, { word: 'shadow', name: 'rumble', vol: 0.6 }, { word: 'hoodie', name: 'pop' }, { word: 'chin', name: 'stamp', vol: 0.8 }] },
    { id: 'r7', shot: 'rmCta', text: "So here's the question. Was it Mason... or Kayla? Comment which one did it. Follow to become a roommate. Like to pay the rent. And whoever you pick... has to do the dishes. Even if they're innocent.", mood: 'hopeful', transition: 'cut', lead: 0.05, pad: 2.4,
      sfx: [{ word: 'Mason', name: 'pop' }, { word: 'Kayla', name: 'pop' }, { word: 'Comment', name: 'pop' }, { word: 'Follow', name: 'pop' }, { word: 'Like', name: 'clink' }, { word: 'dishes', name: 'clink', vol: 0.8 }, { word: 'innocent', name: 'sad', vol: 0.5 }] },
  ],
};
export default config;
