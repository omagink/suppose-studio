import type { TopicConfig } from '../../src/types';
const config: TopicConfig = {
  id: 'rmtypes', title: 'Every roommate when rent is due', brand: 'ROOMMATES', fps: 30, width: 1080, height: 1920,
  voice: { name: 'rms', tempo: 1.0 },
  beats: [
    { id: 'o', shot: 'rtOpen', props: {}, text: "Rent is due in one hour. Here's what every roommate does.", mood: 'tense', transition: 'cut', lead: 0.05, pad: 0.25,
      sfx: [{ word: 'Rent', name: 'alarm', vol: 0.5 }, { word: 'hour.', name: 'stamp', vol: 0.7 }] },
    { id: 'd', shot: 'rtDev', props: {"k1": "spreadsheet.", "k2": "feelings."}, text: "Dev made a spreadsheet. It has four tabs. One of them is called feelings.", mood: 'hopeful', transition: 'cut', lead: 0.05, pad: 0.25,
      sfx: [{ word: 'spreadsheet.', name: 'pop' }, { word: 'feelings.', name: 'twinkle', vol: 0.6 }] },
    { id: 'm', shot: 'rtMason', props: {"k1": "couch", "k2": "fry."}, text: "Mason checks the couch for coins. He finds forty cents and a fry.", mood: 'hopeful', transition: 'cut', lead: 0.05, pad: 0.25,
      sfx: [{ word: 'couch', name: 'thud', vol: 0.5 }, { word: 'cents', name: 'clink' }, { word: 'fry.', name: 'boing', vol: 0.6 }] },
    { id: 'k', shot: 'rtKayla', props: {"k1": "asleep.", "k2": "send"}, text: "Kayla is asleep. She will wake up at eleven fifty nine and send it.", mood: 'hopeful', transition: 'cut', lead: 0.05, pad: 0.25,
      sfx: [{ word: 'asleep.', name: 'snore', vol: 0.5 }, { word: 'eleven', name: 'alarm', vol: 0.5 }, { word: 'send', name: 'whoosh', vol: 0.6 }] },
    { id: 't', shot: 'rtTori', props: {"k1": "soup.", "k2": "Nobody"}, text: "Tori is making soup. Nobody asked for soup.", mood: 'hopeful', transition: 'cut', lead: 0.05, pad: 0.25,
      sfx: [{ word: 'soup.', name: 'drip', vol: 0.6 }, { word: 'Nobody', name: 'boing', vol: 0.5 }] },
    { id: 'c', shot: 'rtCta', props: {}, text: "Which one are you? Comment your roommate. And send this to the one who still owes you money.", mood: 'hopeful', transition: 'cut', lead: 0.05, pad: 2.0,
      sfx: [{ word: 'Which', name: 'pop' }, { word: 'Comment', name: 'pop' }, { word: 'send', name: 'whoosh', vol: 0.6 }, { word: 'money.', name: 'clink' }] },
  ],
};
export default config;
