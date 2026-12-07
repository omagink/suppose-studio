import type { TopicConfig } from '../../src/types';
const config: TopicConfig = {
  id: 'greg4', title: "Greg's Country Day 4 - the army moved in", brand: "GREG'S COUNTRY", fps: 30, width: 1080, height: 1920,
  voice: { name: 'rms', tempo: 1.0 },
  beats: [
    { id: 'h', shot: 'gr4Hook', text: "Day four. You chose the army. And the army... moved in.", mood: 'hopeful', transition: 'cut', lead: 0.05, pad: 0.25,
      sfx: [{ word: 'Day', name: 'pop' }, { word: 'army.', name: 'stamp', vol: 0.7 }, { word: 'moved', name: 'whoosh', vol: 0.6 }] },
    { id: 't', shot: 'gr4Tank', text: "Six soldiers. One house. It fits ten. They brought a tank.", mood: 'tense', transition: 'cut', lead: 0.05, pad: 0.25,
      sfx: [{ word: 'Six', name: 'pop' }, { word: 'ten.', name: 'boing', vol: 0.5 }, { word: 'tank.', name: 'engine', vol: 0.8 }] },
    { id: 'e', shot: 'gr4Hero', text: "And one of you asked to be the town superhero. Ethan... you're hired.", mood: 'hopeful', transition: 'cut', lead: 0.05, pad: 0.25,
      sfx: [{ word: 'superhero.', name: 'twinkle', vol: 0.6 }, { word: 'Ethan...', name: 'pop' }, { word: 'hired.', name: 'cheer', vol: 0.7 }] },
    { id: 'm', shot: 'gr4Casino', text: "But the mafia never left. They moved across the lake... and opened a casino.", mood: 'mystery', transition: 'cut', lead: 0.05, pad: 0.25,
      sfx: [{ word: 'But', name: 'rumble', vol: 0.5 }, { word: 'lake...', name: 'splash', vol: 0.5 }, { word: 'casino.', name: 'spark', vol: 0.8 }] },
    { id: 'c', shot: 'gr4Cta', text: "So what does Greg do? One: send the superhero to kick them out. Two: let them stay, and tax the casino. Comment one or two. Follow to become a citizen. Like to fund the treasury. Day five starts the second you decide.", mood: 'hopeful', transition: 'cut', lead: 0.05, pad: 2.4,
      sfx: [{ word: 'One:', name: 'pop' }, { word: 'Two:', name: 'pop' }, { word: 'Comment', name: 'pop' }, { word: 'Follow', name: 'pop' }, { word: 'Like', name: 'clink' }, { word: 'decide.', name: 'stamp', vol: 0.7 }] },
  ],
};
export default config;
