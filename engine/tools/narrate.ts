/**
 * Step 1 – narration + timeline.
 *   tsx tools/narrate.ts <topic-id>
 * Uses ffmpeg's built-in offline flite voice (free, no API). Swap voices by dropping your own
 * recordings into assets/audio/narration/<topic>/<beat-id>.wav and passing --keep (skips synthesis).
 * Output: build/<topic>/timeline.json  (frame-accurate beats, word timings, subtitle chunks, SFX cues)
 */
import { execFileSync } from 'node:child_process';
import fs from 'node:fs';
import path from 'node:path';
import { pathToFileURL } from 'node:url';
import type { TopicConfig, Timeline, TimelineBeat } from '../src/types';
import type { Word, Chunk } from '../src/components/Overlays';

const root = path.resolve(path.dirname(new URL(import.meta.url).pathname), '..');
const topicId = process.argv[2] && !process.argv[2].startsWith('--') ? process.argv[2] : 'last-person-on-earth';
const keep = process.argv.includes('--keep');

const cfg: TopicConfig = (await import(pathToFileURL(path.join(root, 'topics', topicId, 'config.ts')).href)).default;
const narrDir = path.join(root, 'assets/audio/narration', topicId);
const buildDir = path.join(root, 'build', topicId);
fs.mkdirSync(narrDir, { recursive: true });
fs.mkdirSync(buildDir, { recursive: true });

const dur = (f: string) => parseFloat(execFileSync('ffprobe', ['-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f]).toString());

const norm = (w: string) => w.toLowerCase().replace(/[^a-z0-9']/g, '');
const weight = (w: string) => {
  const letters = w.replace(/[^A-Za-z0-9']/g, '').length;
  let x = 1.6 + letters;
  if (/\.\.\.|…/.test(w)) x += 4;
  else if (/[.?!]$/.test(w)) x += 3;
  else if (/[,:;]$/.test(w)) x += 1.6;
  return x;
};

const beats: TimelineBeat[] = [];
let cursor = 0; // frames
const allWords: Word[] = [];
for (const b of cfg.beats) {
  const wav = path.join(narrDir, `${b.id}.wav`);
  if (!(keep && fs.existsSync(wav))) {
    const txt = path.join(buildDir, `${b.id}.txt`);
    fs.writeFileSync(txt, b.text.replace(/\.\.\./g, ', ').replace(/[:]/g, ','));
    const af = [
      `atempo=${cfg.voice.tempo}`,
      'silenceremove=start_periods=1:start_threshold=-48dB:start_silence=0.02',
      'areverse', 'silenceremove=start_periods=1:start_threshold=-48dB:start_silence=0.04', 'areverse',
      'highpass=f=80', 'equalizer=f=180:t=q:w=1:g=3', 'equalizer=f=2600:t=q:w=1.5:g=-4', 'equalizer=f=5500:t=q:w=1:g=-6', 'lowpass=f=9000',
      'chorus=0.6:0.9:38|55:0.18|0.14:0.25|0.3:0.4|0.3', 'aecho=0.8:0.7:22:0.12', 'acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120',
    ].join(',');
    execFileSync('ffmpeg', ['-hide_banner', '-loglevel', 'error', '-y', '-f', 'lavfi', '-i', `flite=textfile=${txt}:voice=${cfg.voice.name}`, '-af', af, '-ar', '44100', '-ac', '1', wav]);
  }
  const audioDur = dur(wav);
  const lead = b.lead ?? 0.1, pad = b.pad ?? 0.12;
  const durFrames = Math.ceil((lead + audioDur + pad) * cfg.fps);
  const startSec = cursor / cfg.fps;
  const audioStart = startSec + lead;
  // word timings: proportional to a char/punctuation weight, then (REFINE) snapped to real pauses in the recording
  const toks = b.text.split(/\s+/).filter(Boolean);
  const wts = toks.map(weight);
  const isBrk = (w: string) => /[.?!,:;]$|\.\.\.|…/.test(w);
  let sil: [number, number][] = [];
  if (process.env.REFINE !== '0') {
    try {
      const o = execFileSync('ffmpeg', ['-hide_banner', '-i', wav, '-af', 'silencedetect=noise=-34dB:d=0.12', '-f', 'null', '-'], { stdio: ['ignore', 'pipe', 'pipe'] });
      void o;
    } catch (e: any) { void e; }
    const txt = (() => { try { return execFileSync('sh', ['-c', `ffmpeg -hide_banner -i "${wav}" -af silencedetect=noise=-34dB:d=0.12 -f null - 2>&1`]).toString(); } catch (e: any) { return String(e.stdout ?? ''); } })();
    const st = [...txt.matchAll(/silence_start: ([\d.]+)/g)].map((m) => parseFloat(m[1])), en = [...txt.matchAll(/silence_end: ([\d.]+)/g)].map((m) => parseFloat(m[1]));
    sil = st.map((a, i) => [a, en[i] ?? audioDur] as [number, number]).filter(([a]) => a > 0.15 && a < audioDur - 0.12);
  }
  // model end time of each token (proportional)
  const total = wts.reduce((a, c) => a + c, 0);
  const cum: number[] = []; { let a = 0; for (const w of wts) { a += w; cum.push((a / total) * audioDur); } }
  const brk = toks.map((w, i) => (isBrk(w) && i < toks.length - 1 ? i : -1)).filter((i) => i >= 0);
  // monotonic DP: match break tokens to silences (skip cost for unmatched breaks)
  const K = brk.length, S = sil.length, SK = 0.7, INF = 1e9;
  const dp: number[][] = Array.from({ length: K + 1 }, () => Array(S + 1).fill(INF)); const bt: number[][] = Array.from({ length: K + 1 }, () => Array(S + 1).fill(0));
  for (let j = 0; j <= S; j++) dp[0][j] = 0;
  for (let k = 1; k <= K; k++) for (let j = 0; j <= S; j++) {
    let best = (dp[k - 1][j] ?? INF) + SK, how = 0;                       // break k unmatched
    if (j > 0) { const c = Math.abs(cum[brk[k - 1]] - sil[j - 1][0]); if (c < 1.3 && dp[k - 1][j - 1] + c < best) { best = dp[k - 1][j - 1] + c; how = 1; } }
    if (j > 0 && dp[k][j - 1] < best) { best = dp[k][j - 1]; how = 2; }   // silence j unused
    dp[k][j] = best; bt[k][j] = how;
  }
  const anchors: { i: number; a: number; b: number }[] = [];
  { let k = K, j = S; while (k > 0 && j >= 0) { const how = bt[k][j]; if (how === 1) { anchors.unshift({ i: brk[k - 1], a: sil[j - 1][0], b: sil[j - 1][1] }); k--; j--; } else if (how === 2) j--; else k--; } }
  const words: Word[] = new Array(toks.length);
  let wStart = 0, tStart = 0;
  const fill = (i0: number, i1: number, t0: number, t1: number) => { // tokens i0..i1 share [t0,t1] by weight
    const sw = wts.slice(i0, i1 + 1).reduce((a, c) => a + c, 0); let a = 0;
    for (let i = i0; i <= i1; i++) { const x0 = t0 + (a / sw) * (t1 - t0); a += wts[i]; words[i] = { w: toks[i], t0: audioStart + x0, t1: audioStart + t0 + (a / sw) * (t1 - t0) }; }
  };
  for (const an of anchors) { fill(wStart, an.i, tStart, Math.max(tStart + 0.05, an.a)); wStart = an.i + 1; tStart = an.b; }
  if (wStart < toks.length) fill(wStart, toks.length - 1, Math.min(tStart, audioDur - 0.05), audioDur);
  // real word times from Whisper (written by pipeline/engine_voice.py) override the estimate
  const wj = path.join(narrDir, `${b.id}.words.json`);
  if (keep && fs.existsSync(wj)) {
    const J = JSON.parse(fs.readFileSync(wj, 'utf8')) as { tokens: string[]; times: ([number, number] | null)[] };
    if (J.tokens.length === toks.length) {
      const T = J.times.map((x) => x ? [Math.min(x[0], audioDur), Math.min(x[1], audioDur)] as [number, number] : null);
      for (let i = 0; i < toks.length; i++) if (!T[i]) { // interpolate gaps between known neighbours
        let a = i - 1; while (a >= 0 && !T[a]) a--; let c = i + 1; while (c < toks.length && !T[c]) c++;
        const t0 = a >= 0 ? T[a]![1] : 0, t1 = c < toks.length ? T[c]![0] : audioDur, n = c - a - 1, k = i - a - 1;
        T[i] = [t0 + (t1 - t0) * k / n, t0 + (t1 - t0) * (k + 1) / n];
      }
      for (let i = 0; i < toks.length; i++) words[i] = { w: toks[i], t0: audioStart + T[i]![0], t1: audioStart + T[i]![1] };
    } else console.warn(`  ${b.id}: words.json token count differs, using estimate`);
  }
  allWords.push(...words);
  beats.push({ ...b, startFrame: cursor, durFrames, audioFile: path.relative(root, wav), audioStart, audioDur, words });
  cursor += durFrames;
}

// subtitle chunks: <= 4 words, break after punctuation, keep lines short
const chunks: Chunk[] = [];
let s = 0;
for (let i = 0; i < allWords.length; i++) {
  const n = i - s + 1;
  const text = allWords.slice(s, i + 1).map((x) => x.w).join(' ');
  const endsPunct = /[.?!,:;…]$/.test(allWords[i].w);
  const nextLen = i + 1 < allWords.length ? text.length + 1 + allWords[i + 1].w.length : 0;
  if (endsPunct || n >= 4 || nextLen > 24 || i === allWords.length - 1) { chunks.push({ from: s, to: i }); s = i + 1; }
}

// resolve word-anchored SFX into absolute seconds
const sfx: { t: number; name: string; vol: number; dur?: number }[] = [];
for (const b of beats) {
  for (const e of b.sfx ?? []) {
    let t = e.t ?? 0;
    const anyE = e as any;
    if (anyE.word) {
      const matches = b.words.filter((w) => norm(w.w) === norm(anyE.word));
      const w = matches[anyE.nth ?? 0] ?? b.words[0];
      t = w.t0 - b.startFrame / cfg.fps;
    }
    sfx.push({ t: b.startFrame / cfg.fps + t, name: e.name, vol: e.vol ?? 1, dur: anyE.dur });
  }
}

const timeline: Timeline & { sfx: typeof sfx } = {
  topic: cfg.id, title: cfg.title, brand: cfg.brand, fps: cfg.fps, width: cfg.width, height: cfg.height,
  durationInFrames: cursor, beats, chunks, words: allWords, sfx,
};
fs.writeFileSync(path.join(buildDir, 'timeline.json'), JSON.stringify(timeline, null, 1));
const secs = cursor / cfg.fps;
console.log(`timeline: ${beats.length} beats, ${cursor} frames = ${secs.toFixed(2)}s, ${allWords.length} words`);
beats.forEach((b) => console.log(`  ${b.id.padEnd(9)} ${(b.startFrame / cfg.fps).toFixed(2).padStart(6)}s  len ${(b.durFrames / cfg.fps).toFixed(2)}s  speech ${b.audioDur.toFixed(2)}s`));
