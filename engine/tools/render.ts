/**
 * Step 3 – render.
 *   tsx tools/render.ts <topic> [--preview] [--frames a-b] [--workers 2] [--out file.mp4]
 *   tsx tools/render.ts <topic> --sheet 10,40,80 --out sheet.png      (contact sheet for review)
 * React -> SVG string (per frame) -> sharp/librsvg raster -> ffmpeg (H.264, yuv420p, 30 fps).
 */
import React from 'react';
import { renderToStaticMarkup } from 'react-dom/server';
import sharp from 'sharp';
import fs from 'node:fs';
import path from 'node:path';
import { spawn, spawnSync } from 'node:child_process';
import { FrameProvider } from '../src/engine';
import { Video } from '../src/Video';
import { shots } from '../src/shots';
import type { Timeline } from '../src/types';

const root = path.resolve(path.dirname(new URL(import.meta.url).pathname), '..');
const argv = process.argv.slice(2);
const flag = (n: string) => argv.includes(n);
const opt = (n: string, d?: string) => { const i = argv.indexOf(n); return i >= 0 ? argv[i + 1] : d; };
const topic = argv[0] && !argv[0].startsWith('--') ? argv[0] : 'last-person-on-earth';
const buildDir = path.join(root, 'build', topic);
const timeline: Timeline = JSON.parse(fs.readFileSync(path.join(buildDir, 'timeline.json'), 'utf8'));
const config = { fps: timeline.fps, width: timeline.width, height: timeline.height, durationInFrames: timeline.durationInFrames };

export const frameSvg = (frame: number) =>
  renderToStaticMarkup(
    React.createElement(FrameProvider, { frame, config, children: React.createElement(Video, { timeline, shots }) }),
  );
const frameRaw = async (frame: number) => sharp(Buffer.from(frameSvg(frame))).ensureAlpha().raw().toBuffer();

async function encodeRange(a: number, b: number, out: string) {
  const ff = spawn('ffmpeg', ['-hide_banner', '-loglevel', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', `${config.width}x${config.height}`, '-r', String(config.fps), '-i', '-',
    '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '17', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', out], { stdio: ['pipe', 'inherit', 'inherit'] });
  const done = new Promise<void>((res, rej) => { ff.on('close', (c) => (c === 0 ? res() : rej(new Error('ffmpeg exit ' + c)))); });
  for (let f = a; f < b; f++) {
    const buf = await frameRaw(f);
    if (!ff.stdin.write(buf)) await new Promise((r) => ff.stdin.once('drain', r));
    if ((f - a) % 60 === 0) process.stderr.write(`  frame ${f}/${b}\n`);
  }
  ff.stdin.end();
  await done;
}

async function main() {
  // ---- worker mode ----
  if (flag('--segment')) {
    const i = argv.indexOf('--segment');
    await encodeRange(parseInt(argv[i + 1]), parseInt(argv[i + 2]), argv[i + 3]);
    return;
  }
  // ---- contact sheet ----
  if (flag('--sheet')) {
    const frames = opt('--sheet')!.split(',').map(Number);
    const tw = 360, th = 640, cols = Math.min(frames.length, parseInt(opt('--cols', '6')!));
    const rows = Math.ceil(frames.length / cols);
    const tiles = await Promise.all(frames.map(async (f, k) => ({
      input: await sharp(Buffer.from(frameSvg(f))).resize(tw, th).png().toBuffer(), left: (k % cols) * tw, top: Math.floor(k / cols) * th,
    })));
    const out = opt('--out', path.join(buildDir, 'sheet.png'))!;
    await sharp({ create: { width: cols * tw, height: rows * th, channels: 3, background: '#222' } }).composite(tiles).png().toFile(out);
    console.log('sheet ->', out);
    return;
  }
  // ---- single frame ----
  if (flag('--frame')) {
    const f = parseInt(opt('--frame')!);
    const out = opt('--out', path.join(buildDir, `frame_${f}.png`))!;
    await sharp(Buffer.from(frameSvg(f))).png().toFile(out);
    console.log('frame ->', out);
    return;
  }
  // ---- video ----
  const preview = flag('--preview');
  let a = 0, b = timeline.durationInFrames;
  if (preview) b = Math.min(b, 150);
  const fr = opt('--frames');
  if (fr) { [a, b] = fr.split('-').map(Number); }
  const workers = parseInt(opt('--workers', '2')!);
  const outDir = path.join(root, 'output', preview ? 'preview' : 'final');
  fs.mkdirSync(outDir, { recursive: true });
  const final = opt('--out', path.join(outDir, preview ? `${topic}_preview_5s.mp4` : `${topic}.mp4`))!;
  const segDir = path.join(buildDir, 'segments');
  fs.rmSync(segDir, { recursive: true, force: true });
  fs.mkdirSync(segDir, { recursive: true });
  const per = Math.ceil((b - a) / workers);
  const segs: string[] = [];
  const t0 = Date.now();
  await Promise.all(Array.from({ length: workers }, (_, w) => {
    const s = a + w * per, e = Math.min(b, s + per);
    if (s >= e) return Promise.resolve();
    const out = path.join(segDir, `seg${w}.mp4`);
    segs.push(out);
    return new Promise<void>((res, rej) => {
      const p = spawn('tsx', [path.join(root, 'tools/render.ts'), topic, '--segment', String(s), String(e), out], { stdio: ['ignore', 'inherit', 'inherit'] });
      p.on('close', (c) => (c === 0 ? res() : rej(new Error('segment failed ' + w))));
    });
  }));
  segs.sort();
  fs.writeFileSync(path.join(segDir, 'list.txt'), segs.map((s) => `file '${s}'`).join('\n'));
  const silent = path.join(segDir, 'video_only.mp4');
  spawnSync('ffmpeg', ['-hide_banner', '-loglevel', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', path.join(segDir, 'list.txt'), '-c', 'copy', silent], { stdio: 'inherit' });
  const audio = path.join(buildDir, 'mix.wav');
  if (fs.existsSync(audio)) {
    const ss = a / config.fps, len = (b - a) / config.fps;
    spawnSync('ffmpeg', ['-hide_banner', '-loglevel', 'error', '-y', '-i', silent, '-ss', String(ss), '-t', String(len), '-i', audio, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', '-shortest', final], { stdio: 'inherit' });
  } else {
    fs.copyFileSync(silent, final);
    console.warn('no audio mix found, wrote silent video');
  }
  console.log(`rendered ${b - a} frames in ${((Date.now() - t0) / 1000).toFixed(1)}s -> ${final}`);
}
main().catch((e) => { console.error(e); process.exit(1); });
