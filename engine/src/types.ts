import type { Word, Chunk } from './components/Overlays';

export type TransitionKind = 'cut' | 'slideLeft' | 'slideRight' | 'slideUp' | 'zoom' | 'iris' | 'flash' | 'wipe';
export type Sfx = { t: number; name: string; vol?: number };

/** One beat = one narration phrase + one animated shot. Edit these to make a new video. */
export type BeatCfg = {
  id: string;
  shot: string;                    // key in the shot registry (src/shots/index.ts)
  text: string;                    // narration (also becomes the subtitles)
  chapter?: string;                // label shown in the top pill, e.g. "HOUR 1"
  chapterCard?: { label: string; sub?: string };  // big slam-in card at the start of the beat
  meter?: { label: string; from: number; to: number; word?: string; nth?: number };  // percentage bar HUD (e.g. AWKWARD)
  wallet?: { from: number; to: number; word?: string; nth?: number };  // money HUD; balance changes on `word`
  transition?: TransitionKind;     // how this beat enters
  sfx?: Sfx[];                     // seconds relative to the beat start
  mood?: string;                   // drives the music section
  lead?: number;                   // seconds of silence before narration starts
  pad?: number;                    // seconds of breathing room after narration
  props?: Record<string, any>;     // free-form per-shot options
};

export type TopicConfig = {
  id: string; title: string; brand: string; fps: number; width: number; height: number;
  voice: { name: string; tempo: number };
  beats: BeatCfg[];
};

export type TimelineBeat = BeatCfg & {
  startFrame: number; durFrames: number; audioFile: string; audioStart: number; audioDur: number; words: Word[];
};
export type Timeline = {
  topic: string; title: string; brand: string; fps: number; width: number; height: number; durationInFrames: number;
  beats: TimelineBeat[]; chunks: Chunk[]; words: Word[];
};

export type ShotProps = { d: number; cfg: TimelineBeat };
