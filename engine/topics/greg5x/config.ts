import type { TopicConfig } from '../../src/types';
// Day 5 re-cut (2026-12-08): stakes first. Cold open = the housing crisis, then the TAX reveal, hiring, vote.
const config: TopicConfig = {
  id: 'greg5x', title: "Greg's Country Day 5 (stakes-first cut, 2 won)", brand: "GREG'S COUNTRY", fps: 30, width: 1080, height: 1920,
  voice: { name: 'rms', tempo: 1.0 },
  beats: [
    { id: 'c', shot: 'gr5Cold', text: "199 citizens. One house. Everyone else is sleeping in tents.", mood: 'tense', transition: 'cut', lead: 0.0, pad: 0.15,
      sfx: [{ word: '199', name: 'stamp', vol: 0.8 }, { word: '199', name: 'rumble', vol: 0.5 }, { word: 'One', name: 'stamp', vol: 0.7 }, { word: 'tents.', name: 'boing', vol: 0.5 }] },
    { id: 'r', shot: 'gr5Reveal', props: { opt: '2' }, text: "You picked two. The casino stays open... but now Greg takes a cut.", mood: 'hopeful', transition: 'cut', lead: 0.0, pad: 0.2,
      sfx: [{ word: 'picked', name: 'stamp', vol: 0.7 }, { word: 'stays', name: 'spark', vol: 0.6 }, { word: 'cut.', name: 'clink', vol: 0.8 }] },
    { id: 'h', shot: 'gr5Hire', text: "Now Greg's Country is hiring. And you sent in a lot of applications.", mood: 'hopeful', transition: 'cut', lead: 0.05, pad: 0.2,
      sfx: [{ word: 'hiring.', name: 'stamp', vol: 0.7 }, { word: 'sent', name: 'whoosh', vol: 0.6 }, { word: 'applications.', name: 'pop' }] },
    { id: 'j', shot: 'gr5Jobs', text: "A taxi driver. A lead hunter. A shopkeeper. A builder. And a pet chicken... for everyone.", mood: 'hopeful', transition: 'cut', lead: 0.05, pad: 0.25,
      sfx: [{ word: 'taxi', name: 'pop' }, { word: 'hunter.', name: 'pop' }, { word: 'shopkeeper.', name: 'pop' }, { word: 'builder.', name: 'pop' }, { word: 'chicken...', name: 'boing', vol: 0.6 }, { word: 'everyone.', name: 'cheer', vol: 0.6 }] },
    { id: 'b', shot: 'gr5CtaBuild', text: "So what does Greg build? One: an apartment tower. It fits everyone, but costs almost everything. Two: ten small houses. Cheaper, but they take up the land. Comment one or two. And we still don't have a flag... comment the colors. Follow to become a citizen.", mood: 'hopeful', transition: 'cut', lead: 0.05, pad: 2.2,
      sfx: [{ word: 'One:', name: 'pop' }, { word: 'Two:', name: 'pop' }, { word: 'Comment', name: 'pop' }, { word: 'flag...', name: 'twinkle', vol: 0.6 }, { word: 'Follow', name: 'stamp', vol: 0.6 }] },
  ],
};
export default config;
