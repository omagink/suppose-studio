# Clay engine

Renders the clay-look vertical shorts (1080x1920, 30 fps, H.264 + AAC) for the Suppose channel:
**Roommates** and **Situationship**. Everything is original code-drawn art: no paid APIs, no
stock footage, no generated images.

How it works: each frame is a React tree rendered to an SVG string, rasterised by sharp
(librsvg), and piped to ffmpeg. The clay look comes from SVG radial gradients plus an
`feTurbulence` / `feDiffuseLighting` "fingerprint" filter, so there are no bitmap textures.

## Requirements
- Node 20+ and `npm install` (react, react-dom, sharp, tsx, typescript)
- Python 3 with `numpy` and `scipy`
- `ffmpeg` built with `libflite` (narrate uses its flite voice to estimate word timing)
- System fonts (all free Google / OFL fonts): **Poppins**, **Comic Relief**, **Inter**,
  **Anton**, **DejaVu Sans Mono**. librsvg falls back to another font if one is missing, and
  text will then no longer fit its boxes.

## Render an episode (example: Situationship Day 1)
```bash
cd engine
npm install

# 1. Voice: the owner's ElevenLabs recordings are already split into one wav per beat in
#    assets/audio/narration/<topic>/<beat-id>.wav. For a new recording, split it first:
#    python3 tools/split_voice.py <topic> <recording.mp3> 1.0
#    (cuts at the silences between beats; check the printed cut times)

# 2. Timeline: word-accurate timing for captions, shots and SFX -> build/<topic>/timeline.json
REFINE=1 npx tsx tools/narrate.ts situationship --keep      # --keep = use the wavs above

# 3. Audio. Order matters: synth_audio also writes a default music.wav, so put the
#    real music in place AFTER it.
python3 tools/synth_audio.py situationship                  # SFX (deterministic)
cp assets/audio/music/situationship/music.wav build/situationship/   # or regenerate, see below
MUSIC_GAIN=0.32 python3 tools/mix_audio.py situationship    # ducked, loudness-normalised mix

# 4. Check stills before the full render (it is slow)
npx tsx tools/render.ts situationship --sheet 10,300,700,1100,1500,1800 --cols 6 --out sheet.png
npx tsx tools/render.ts situationship --frame 900 --out f900.png

# 5. Full render -> output/final/situationship.mp4 (~40 min for 60 s with 2 workers)
nohup npx tsx tools/render.ts situationship --out output/final/situationship.mp4 > render.log 2>&1 &
```
For **Roommates**, use topic `roommates` and `MUSIC_GAIN=0.55`. Its render takes about 55
minutes, because full-screen clay scenes cost more than the phone close-ups.

To change only the music, you do not need to re-render the video. Remix the audio, then
swap the audio track:
```bash
python3 tools/music_mystery.py situationship 78     # or tools/music_groove.py <topic> 100
MUSIC_GAIN=0.32 python3 tools/mix_audio.py situationship
ffmpeg -i old.mp4 -i build/situationship/mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest new.mp4
```

## Folder map
| Path | What it is |
|---|---|
| `topics/<topic>/config.ts` | Episode definition. Each beat has an id, a shot name, the narration text, a mood and word-anchored SFX cues (`{ word, name, vol }`). |
| `src/shots/clay.tsx` | **Character models**: `Guy` (clay rig with IK arms, walk cycle, blink, eyes, brows, mouths, sweat, glow). Looks: dev, kayla, mason, tori, newb (Roommates) and jordan, maya, dre, kiki (Situationship). Also clay primitives (`Blob`, `RBox`, `Limb`, `Shd`) and the clay gradient and texture filters (`ClayDefs`, `G()`). |
| `src/shots/clay2.tsx` | **Roommates set and props**: apartment, fridge with eyes, counter, dish pile, trash, sofa, pizza box, sticky note. **HUD pieces**: `CPill`, `ClayHud`, `CBtn`, `Tag`, coin, rent jar. Also the `way()` camera waypoints. |
| `src/shots/clay3.tsx` | **Roommates Day 1 shots** (`rmHook` … `rmCta`). |
| `src/shots/sit.tsx` | **Situationship**: realistic dark-mode `Phone` (chat, lock screen, keyboard, typing dots), sets (`Bedroom`, `Cafe`, `Lounge`, `CalFlip`), HUD (`SitHud`, `Chip`, `Stamp`, `Say`, `Comment`, `OptBar`), the `Shot` hard-cut engine, and Day 1 shots (`stHook` … `stCta`). |
| `src/shots/index.ts` | Shot registry (maps a beat's `shot` name to a component). It also holds older 2.5D series (Greg's Country and others), which share the same engine. |
| `src/engine`, `src/Video.tsx`, `src/components` | Remotion-style core (`useCurrentFrame`, `Sequence`, `interpolate`), captions, brand bug, vignette. |
| `tools/` | `narrate.ts` (timeline), `split_voice.py`, `synth_audio.py` (SFX), `music_groove.py` (upbeat bed), `music_mystery.py` (dark ambient bed), `mix_audio.py`, `render.ts`. |
| `assets/audio/sfx/` | Synthesised sound effects, referenced by name in `config.ts`. |
| `assets/audio/narration/<topic>/` | Owner-recorded narration, one wav per beat. |
| `assets/audio/music/<topic>/music.wav` | The music used in the delivered episodes (Roommates: groove at 100 bpm; Situationship: mystery at 78 bpm). |

## Make a new episode
1. Copy `topics/situationship` (or `roommates`) to `topics/<new>` and rewrite the beats.
   Keep `voice.name` as `rms`, since it must be a flite voice.
2. Add a shot component per beat in a new `src/shots/<file>.tsx` and register it in
   `src/shots/index.ts`. Use `wf(cfg, 'word', nth)` to time actions to a spoken word. Words
   are matched lower-case, and an apostrophe is part of the word (`"That's"`). For a repeated
   word, pass `nth`.
3. Run the steps above. Check stills against these layout rules:
   - The brand bug and HUD sit at y 90–330.
   - Pills and chips go at y ≈ 470.
   - Captions sit at y ≈ 1480.
   - Nothing important belongs in the bottom 20%.

## Notes
- Rendering is CPU-bound: about 1.3 s per frame per worker for Situationship, slower for full-screen clay sets.
  Use `--sheet` and `--frame` liberally before a full render.
- The daily pipeline in `../pipeline/` (Chatterbox voice, Whisper captions, Rhubarb mouths)
  is **not wired into this engine yet**. The engine reads its own `timeline.json` and does
  not read `narration.json` or `mouth.json`, and mouths come from the `face.mouth` settings
  in each shot.
