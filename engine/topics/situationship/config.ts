/** SITUATIONSHIP Day 1 - "haha". Clay characters + realistic phone UI closeups. */
import type { TopicConfig } from '../../src/types';
const config: TopicConfig = {
  id: 'situationship',
  title: 'Situationship Day 1 - haha',
  brand: 'SITUATIONSHIP',
  fps: 30, width: 1080, height: 1920,
  voice: { name: 'rms', tempo: 1.1 },
  beats: [
    { id: 's1', shot: 'stHook', text: "Her last text said haha. That's it. Haha. Three days ago.", mood: 'mystery', lead: 0.05, pad: 0.2,
      sfx: [{ word: 'text', name: 'buzz', vol: 0.5 }, { word: 'haha', name: 'ding', vol: 0.7 }, { word: 'Three', name: 'tick', vol: 0.5 }] },
    { id: 's2', shot: 'stJordan', text: "This is Jordan. He has been staring at that haha for seventy-two hours.", mood: 'wonder', transition: 'cut', lead: 0.05, pad: 0.2,
      sfx: [{ word: 'Jordan', name: 'pop' }, { word: 'staring', name: 'whoosh', vol: 0.5 }, { word: 'seventy', name: 'tick', vol: 0.6 }] },
    { id: 's3', shot: 'stMaya', text: "And this is Maya. She says they're just talking. Jordan says they're basically dating. Their friends call it a situationship.", mood: 'hopeful', transition: 'cut', lead: 0.05, pad: 0.2,
      sfx: [{ word: 'Maya', name: 'twinkle', vol: 0.6 }, { word: 'talking', name: 'pop' }, { word: 'dating', name: 'pop' }, { word: 'situationship', name: 'stamp', vol: 0.7 }] },
    { id: 's4', shot: 'stRules', text: "Here's how this works. Every like raises Jordan's confidence. Every follow is a friend with terrible advice. And every comment decides the text he sends.", mood: 'hopeful', transition: 'cut', lead: 0.05, pad: 0.2,
      sfx: [{ word: 'like', name: 'clink' }, { word: 'follow', name: 'pop' }, { word: 'terrible', name: 'boing', vol: 0.5 }, { word: 'comment', name: 'pop' }, { word: 'sends', name: 'whoosh', vol: 0.5 }] },
    { id: 's5', shot: 'stTexts', text: "Then it happens. Maya texts. Hey stranger. Jordan types for eleven minutes. Deletes it. Types again. She's typing... she stopped. She's typing again.", mood: 'tense', transition: 'cut', lead: 0.05, pad: 0.2,
      sfx: [{ word: 'happens', name: 'buzz', vol: 0.7 }, { word: 'stranger', name: 'ding', vol: 0.8 }, { word: 'eleven', name: 'tick', vol: 0.5 }, { word: 'Deletes', name: 'slide_down', vol: 0.5 }, { word: 'stopped', name: 'thud', vol: 0.5 }] },
    { id: 's6', shot: 'stStakes', text: "Reply too fast, he looks desperate. Wait too long, he looks distant. And whatever he sends, he can't unsend.", mood: 'tense', transition: 'cut', lead: 0.05, pad: 0.2,
      sfx: [{ word: 'desperate', name: 'boing', vol: 0.5 }, { word: 'distant', name: 'cricket', vol: 0.5 }, { word: 'unsend', name: 'stamp', vol: 0.8 }] },
    { id: 's7', shot: 'stChoice', text: "So here's the question. Does he text back, Hey I missed you... or Who's this?", mood: 'tense', transition: 'cut', lead: 0.05, pad: 0.2,
      sfx: [{ word: 'question', name: 'whoosh', vol: 0.5 }, { word: 'missed', name: 'pop' }, { word: 'this', name: 'pop' }] },
    { id: 's8', shot: 'stCta', text: "Comment A or B. Follow to become a friend. Like to boost his confidence. And whatever you pick... gets sent. No take-backs.", mood: 'hopeful', transition: 'cut', lead: 0.05, pad: 2.4,
      sfx: [{ word: 'Comment', name: 'pop' }, { word: 'Follow', name: 'pop' }, { word: 'Like', name: 'clink' }, { word: 'sent', name: 'whoosh', vol: 0.7 }, { word: 'No', name: 'stamp', vol: 0.7 }] },
  ],
};
export default config;
