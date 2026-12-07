import type { TopicConfig } from '../../src/types';
const config: TopicConfig = {
  id: 'sittypes', title: 'The 4 types of texters', brand: 'SITUATIONSHIP', fps: 30, width: 1080, height: 1920,
  voice: { name: 'rms', tempo: 1.0 },
  beats: [
    { id: 'o', shot: 'tyOpen', props: {}, text: "There are four types of texters. You are one of them.", mood: 'hopeful', transition: 'cut', lead: 0.05, pad: 0.25,
      sfx: [{ word: 'four', name: 'pop' }, { word: 'You', name: 'stamp', vol: 0.7 }] },
    { id: 'a', shot: 'ty1', props: {"k1": "reply.", "k2": "fourth."}, text: "The triple texter. Three texts. No reply. Sends a fourth.", mood: 'hopeful', transition: 'cut', lead: 0.05, pad: 0.25,
      sfx: [{ word: 'Three', name: 'ding', vol: 0.5 }, { word: 'reply.', name: 'cricket', vol: 0.5 }, { word: 'fourth.', name: 'whoosh', vol: 0.6 }] },
    { id: 'b', shot: 'ty2', props: {"k1": "message.", "k2": "whole"}, text: "The haha. Every message. Haha. That is the whole reply.", mood: 'hopeful', transition: 'cut', lead: 0.05, pad: 0.25,
      sfx: [{ word: 'message.', name: 'ding', vol: 0.5 }, { word: 'whole', name: 'stamp', vol: 0.6 }] },
    { id: 'c', shot: 'ty3', props: {"k1": "minutes.", "k2": "sandwich."}, text: "The voice memo. Four minutes. About a sandwich.", mood: 'hopeful', transition: 'cut', lead: 0.05, pad: 0.25,
      sfx: [{ word: 'minutes.', name: 'tick', vol: 0.6 }, { word: 'sandwich.', name: 'boing', vol: 0.6 }] },
    { id: 'd', shot: 'ty4', props: {"k1": "two", "k2": "Still"}, text: "Left on read. Opened it at two a.m. Still thinking about it.", mood: 'tense', transition: 'cut', lead: 0.05, pad: 0.25,
      sfx: [{ word: 'read.', name: 'thud', vol: 0.5 }, { word: 'Still', name: 'cricket', vol: 0.5 }] },
    { id: 'e', shot: 'tyCta', props: {}, text: "Which one are you? Comment your number. And send this to your friend who is number two.", mood: 'hopeful', transition: 'cut', lead: 0.05, pad: 2.0,
      sfx: [{ word: 'Comment', name: 'pop' }, { word: 'send', name: 'whoosh', vol: 0.6 }, { word: 'two.', name: 'stamp', vol: 0.7 }] },
  ],
};
export default config;
