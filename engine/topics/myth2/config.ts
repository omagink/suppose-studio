import type { TopicConfig } from '../../src/types';
// MYTH OR TRUE? #2 (answers #1's teaser). Facts: Live Science goldfish-memory (Culum Brown: memories span weeks, months, even years;
// trained tasks remembered weeks and months later); Discover Wildlife goldfish-memory ("at least three months", time-place learning:
// a lever that worked one hour a day, fish learned to nudge it at the right time). Teaser for #3: penny (Live Science 18832 / SciAm,
// Louis Bloomfield: ~25 mph, "like being flicked in the forehead") -> MYTH.
const config: TopicConfig = {
  id: 'myth2', title: 'Myth or true: goldfish 3-second memory', brand: 'MYTH OR TRUE?', fps: 30, width: 1080, height: 1920,
  voice: { name: 'rms', tempo: 1.0 },
  beats: [
    { id: 'q', shot: 'm2Q', props: {}, text: "Your goldfish forgets you every three seconds. Myth or true?", mood: 'tense', transition: 'cut', lead: 0.25, pad: 0.15,
      sfx: [{ t: 0, name: 'whoosh', vol: 0.8 }, { t: 0.2, name: 'thud', vol: 1.0 }, { t: 0.22, name: 'boing', vol: 0.6 }, { t: 0, name: 'splash', vol: 0.4 }, { word: 'three', name: 'pop', vol: 0.6 }, { word: 'Myth', name: 'pop', vol: 0.7 }, { word: 'true?', name: 'pop', vol: 0.7 }] },
    { id: 't', shot: 'm2T', props: {}, text: "You get three seconds. Three. Two. One.", mood: 'tense', transition: 'cut', lead: 0.05, pad: 0.2,
      sfx: [{ word: 'three', nth: 1, name: 'tick', vol: 0.9 }, { word: 'two', name: 'tick', vol: 0.9 }, { word: 'one', name: 'tick', vol: 0.9 }] } as any,
    { id: 'a', shot: 'm2A', props: {}, text: "Myth! Goldfish remember things for months. They can even learn when dinner is.", mood: 'hopeful', transition: 'cut', lead: 0.12, pad: 0.5,
      sfx: [{ word: 'Myth!', name: 'stamp', vol: 0.9 }, { word: 'Goldfish', name: 'pop', vol: 0.6 }, { word: 'remember', name: 'clink', vol: 0.5 }, { word: 'months.', name: 'ding', vol: 0.6 }, { word: 'dinner', name: 'twinkle', vol: 0.6 }] },
    { id: 'n', shot: 'm2N', props: {}, text: "Next one. A penny dropped from the Empire State Building could kill someone. Comment myth or true. Answer tomorrow.", mood: 'tense', transition: 'cut', lead: 0.05, pad: 1.4,
      sfx: [{ t: 0, name: 'whoosh', vol: 0.7 }, { t: 0, name: 'rain', vol: 0.25 }, { word: 'penny', name: 'clink', vol: 0.6 }, { word: 'dropped', name: 'slide_down', vol: 0.5 }, { word: 'kill', name: 'stamp', vol: 0.7 }, { word: 'Comment', name: 'clink', vol: 0.9 }, { word: 'Answer', name: 'ding', vol: 0.6 }] },
  ],
};
export default config;
