import type { TopicConfig } from '../../src/types';
const config: TopicConfig = {
  id: 'sit2', title: 'Situationship Day 2 - the coffee invite', brand: 'SITUATIONSHIP', fps: 30, width: 1080, height: 1920,
  voice: { name: 'rms', tempo: 1.0 },
  beats: [
    { id: 'w', shot: 's2Wait', text: "Two hours. No reply. Jordan has checked his phone forty-one times.", mood: 'mystery', transition: 'cut', lead: 0.05, pad: 0.25,
      sfx: [{ word: 'Two', name: 'tick', vol: 0.6 }, { word: 'reply.', name: 'cricket', vol: 0.5 }, { word: 'forty-one', name: 'boing', vol: 0.5 }] },
    { id: 'p', shot: 's2Reply', text: "Then it buzzes. Maya. Okay, that made me laugh. Want to get coffee tomorrow?", mood: 'hopeful', transition: 'cut', lead: 0.05, pad: 0.25,
      sfx: [{ word: 'buzzes.', name: 'buzz', vol: 0.8 }, { word: 'Maya.', name: 'ding', vol: 0.7 }, { word: 'coffee', name: 'twinkle', vol: 0.7 }] },
    { id: 'a', shot: 's2Advice', text: "Dre says show up late. Play it cool. Kiki says bring her flowers. Neither of them has been on a date this year.", mood: 'hopeful', transition: 'cut', lead: 0.05, pad: 0.25,
      sfx: [{ word: 'Dre', name: 'pop' }, { word: 'cool.', name: 'clink', vol: 0.5 }, { word: 'Kiki', name: 'pop' }, { word: 'flowers.', name: 'twinkle', vol: 0.6 }, { word: 'year.', name: 'sad', vol: 0.5 }] },
    { id: 's', shot: 's2Stakes', text: "Tomorrow. Three o'clock. The cafe. One shot.", mood: 'tense', transition: 'cut', lead: 0.05, pad: 0.25,
      sfx: [{ word: 'Tomorrow.', name: 'tick', vol: 0.6 }, { word: 'cafe.', name: 'pop' }, { word: 'shot.', name: 'stamp', vol: 0.8 }] },
    { id: 'c', shot: 's2Cta', text: "So what does Jordan do? A, bring her flowers. Or B, show up late and act chill. Comment A or B. Follow to become a friend. Like to boost his confidence. Day three... is the date.", mood: 'hopeful', transition: 'cut', lead: 0.05, pad: 2.4,
      sfx: [{ word: 'A,', name: 'pop' }, { word: 'B,', name: 'pop' }, { word: 'Comment', name: 'pop' }, { word: 'Follow', name: 'pop' }, { word: 'Like', name: 'clink' }, { word: 'date.', name: 'stamp', vol: 0.7 }] },
  ],
};
export default config;
