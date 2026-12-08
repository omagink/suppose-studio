import type { TopicConfig } from '../../src/types';
// Day 2 re-cut (2026-12-08 night): stakes first. Cold open = Maya's coffee invite landing, then the B reveal, reply, advice, stakes, vote.
const config: TopicConfig = {
  id: 'sit2x', title: 'Situationship Day 2 (stakes-first cut, B won)', brand: 'SITUATIONSHIP', fps: 30, width: 1080, height: 1920,
  voice: { name: 'rms', tempo: 1.0 },
  beats: [
    { id: 'k', shot: 's2Cold', text: "Two hours on read. Then she asked him out.", mood: 'tense', transition: 'cut', lead: 0.0, pad: 0.15,
      sfx: [{ word: 'Two', name: 'buzz', vol: 0.9 }, { word: 'Two', name: 'stamp', vol: 0.6 }, { word: 'Then', name: 'ding', vol: 0.7 }, { word: 'out.', name: 'stamp', vol: 0.8 }] },
    { id: 'r', shot: 's2Reveal', props: { opt: 'B' }, text: "You voted B. So he sent it. Who's this? Delivered. Read. And then... nothing.", mood: 'tense', transition: 'cut', lead: 0.05, pad: 0.35,
      sfx: [{ word: 'voted', name: 'stamp', vol: 0.6 }, { word: 'sent', name: 'whoosh', vol: 0.6 }, { word: 'Read.', name: 'ding', vol: 0.6 }, { word: 'nothing.', name: 'cricket', vol: 0.6 }] },
    { id: 'p', shot: 's2Reply', text: "Then it buzzes. Maya. Okay, that made me laugh. Want to get coffee tomorrow?", mood: 'hopeful', transition: 'cut', lead: 0.05, pad: 0.25,
      sfx: [{ word: 'buzzes.', name: 'buzz', vol: 0.8 }, { word: 'Maya.', name: 'ding', vol: 0.7 }, { word: 'coffee', name: 'twinkle', vol: 0.7 }] },
    { id: 'a', shot: 's2Advice', text: "Dre says show up late. Play it cool. Kiki says bring her flowers. Neither of them has been on a date this year.", mood: 'hopeful', transition: 'cut', lead: 0.05, pad: 0.25,
      sfx: [{ word: 'Dre', name: 'pop' }, { word: 'cool.', name: 'clink', vol: 0.5 }, { word: 'Kiki', name: 'pop' }, { word: 'flowers.', name: 'twinkle', vol: 0.6 }, { word: 'year.', name: 'sad', vol: 0.5 }] },
    { id: 's', shot: 's2Stakes', text: "Tomorrow. Three o'clock. The cafe. One shot.", mood: 'tense', transition: 'cut', lead: 0.05, pad: 0.25,
      sfx: [{ word: 'Tomorrow.', name: 'tick', vol: 0.6 }, { word: 'cafe.', name: 'pop' }, { word: 'shot.', name: 'stamp', vol: 0.8 }] },
    { id: 'c', shot: 's2Cta', props: { send: true }, text: "So what does Jordan do? A, bring her flowers. Or B, show up late and act chill. Comment A or B. Follow to become a friend. Day three... is the date.", mood: 'hopeful', transition: 'cut', lead: 0.05, pad: 1.5,
      sfx: [{ word: 'A,', name: 'pop' }, { word: 'B,', name: 'pop' }, { word: 'Comment', name: 'pop' }, { word: 'Follow', name: 'pop' }, { word: 'date.', name: 'stamp', vol: 0.7 }] },
  ],
};
export default config;
