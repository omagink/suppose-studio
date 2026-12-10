# Our Diner: 2D cartoon pipeline (built 2026-12-09)

Look modelled on the flat 2D cartoon "A or B?" format the owner picked (thick outlines, bright flat
colours, Anton captions 2-4 words with one yellow word, HUD props that live in the scene).
Everything is drawn in code with skia-python (`pip install --break-system-packages skia-python`).
Font: Anton (SIL OFL) in fonts/.

- `full.py`: all drawing (street, diner, overhead map, characters with styles: YOU / GRANDMA / KID,
  register HUD, rent sign, customers pill, choice cards, phone, end card) and the Day 1 timeline
  (`frame(cv, t)`). `python full.py stills 3.5 20.0` renders PNG checks.
- `fit_to_vo_day1.py`: retimes the animation to the owner's voiceover. OLD/NEW anchor lists map
  animation beats to the words' times (get word times with faster-whisper `word_timestamps=True`),
  CAPS holds the captions in VO time. `python fit_to_vo_day1.py video f0 f1 out.mp4`.
- `music_day1.py`: synthesized lo-fi bed that follows the story beats (drops out on reveals, warm
  for flashbacks, drone for tension). `sfx_day1.py`: SFX, mapped through the same OLD/NEW anchors.
- Mix: VO 1.0, music volume 0.2 + sidechaincompress keyed on the VO (owner: music must be REALLY
  subtle and match the beats), SFX 0.42, loudnorm -14 LUFS.

Voice: owner records narration in ElevenLabs ("Adam - Compelling") with tags; the narrator voices
other characters via tags (e.g. [in a small, innocent child's voice]). Owner rejected free TTS
(piper) as too robotic: never use robotic TTS for this series.

Day 1 assets: episodes/2026-12-09-our-diner-day1/ (VO), published/2026-12-09-our-diner-day1.mp4.
