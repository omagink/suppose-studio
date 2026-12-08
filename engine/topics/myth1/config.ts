import type { TopicConfig } from '../../src/types';
// MYTH OR TRUE? #1 (test format, 2026-12-08). Facts: NWS weather.gov/safety/lightning-myths ("hit an average of 23 times a year"),
// NOAA 5-striking-facts story ("about 25 times per year"): narration says "over twenty". Goldfish answer (next episode): Live Science, Culum Brown.
const config: TopicConfig = {
  id: 'myth1', title: 'Myth or true: lightning never strikes twice', brand: 'MYTH OR TRUE?', fps: 30, width: 1080, height: 1920,
  voice: { name: 'rms', tempo: 1.0 },
  beats: [
    { id: 'q', shot: 'mtQ', props: {}, text: "Lightning never strikes the same place twice. Myth or true?", mood: 'tense', transition: 'cut', lead: 0.3, pad: 0.15,
      sfx: [{ t: 0, name: 'spark', vol: 0.9 }, { t: 0.02, name: 'rumble', vol: 1.0 }, { t: 0, name: 'rain', vol: 0.35 }, { word: 'twice.', name: 'spark', vol: 0.8 }, { word: 'twice.', name: 'rumble', vol: 0.8 }, { word: 'Myth', name: 'pop', vol: 0.7 }, { word: 'true?', name: 'pop', vol: 0.7 }] },
    { id: 't', shot: 'mtT', props: {}, text: "You get three seconds. Three. Two. One.", mood: 'tense', transition: 'cut', lead: 0.05, pad: 0.2,
      sfx: [{ word: 'three', nth: 1, name: 'tick', vol: 0.9 }, { word: 'two', name: 'tick', vol: 0.9 }, { word: 'one', name: 'tick', vol: 0.9 }] } as any,
    { id: 'a', shot: 'mtA', props: {}, text: "Myth! The Empire State Building gets hit over twenty times a year.", mood: 'tense', transition: 'cut', lead: 0.12, pad: 0.6,
      sfx: [{ t: 0, name: 'spark', vol: 0.9 }, { t: 0.02, name: 'rumble', vol: 0.9 }, { word: 'Myth!', name: 'stamp', vol: 0.9 }, { word: 'Empire', name: 'whoosh', vol: 0.6 }, { word: 'hit', name: 'spark', vol: 0.6 }, { word: 'twenty', name: 'spark', vol: 0.6 }, { word: 'year.', name: 'stamp', vol: 0.7 }] },
    { id: 'n', shot: 'mtN', props: {}, text: "Next one. Goldfish only remember three seconds. Comment myth or true. Answer tomorrow.", mood: 'hopeful', transition: 'cut', lead: 0.05, pad: 1.4,
      sfx: [{ t: 0, name: 'whoosh', vol: 0.7 }, { word: 'Goldfish', name: 'splash', vol: 0.5 }, { word: 'seconds.', name: 'boing', vol: 0.5 }, { word: 'Comment', name: 'pop', vol: 0.7 }, { word: 'Answer', name: 'ding', vol: 0.6 }] },
  ],
};
export default config;
