# UNKNOWN NUMBER Part 2 (horror POV). Built overnight 2026-12-08. NOT POSTED. Due 12-09 21:30 ET (night slot).
Two-layer build. A reveal for each Part 1 vote + one shared body. Both files are already spliced and pass QA.
- 1 RUN won  -> 1-run-won.mp4  (sprint 40 steps, the exit is CHAINED, you turn around: it is standing in the hallway)
- 2 HIDE won -> 2-hide-won.mp4 (through the locker vents: it walks past... stops... turns its face to the vents)
Body (both): your phone buzzes again. RULE 3: It follows the light. Your screen is the only light in the building.
Red eyes open in the dark and turn toward you. Vote: 1 THROW THE PHONE / 2 TURN IT OFF. Comment 1 or 2.
The body shows only the phone and the dark, so it works after either reveal.

Vote count at 2026-12-08 00:48 ET (one per username, IG + YouTube): RUN 3 (IG john_is_here11, ri_badness8,
flame_xx13 "slowly walk to the exit") vs HIDE 1 (YT gboiyang4985). Recount before posting (vote closes ~21:30 ET 12-08).
Part 1: IG 18056200643811257, YouTube 4Ksqg2qck2I.

Sources: horror/src/H2.tsx (compositions H2Run, H2Hide, H2Body), timelines horror/src/h2a|h2b|h2body_timeline.json,
sound horror/h2/mix.py, voice engine/topics/horror2/voice.json (michael_ref narrator; every line checked with Whisper).
Rebuild: render the three comps (--muted), mux with h2/<name>_mix.wav, then
python pipeline/splice.py <out> horror/out/H2Run.mp4 (or H2Hide.mp4) horror/out/H2Body.mp4; qa.py.

## Captions
Instagram (is_ai_generated: true):
You chose [RUN: the exit / HIDE: the locker]. It didn't go how you planned. 😨
Rule 3: it follows the light. Your phone is at 1%.
Comment 1 (throw the phone) or 2 (turn it off). Part 3 depends on you.
#horror #pov #unknownnumber #scary #animation #viewerchoice #reels

YouTube title (RUN): The exit was chained... and then my phone lit up #shorts
YouTube title (HIDE): It walked right past my locker... then stopped #shorts
YouTube description: Part 2 of Unknown Number. Rule 3: it follows the light. Comment 1 (throw the phone) or 2 (turn it off). Made with AI animation and voice. #shorts #horror #pov

TikTok caption: Part 2 😨 Rule 3: it follows the light. Phone at 1%. Comment 1 THROW IT or 2 TURN IT OFF #horror #pov #unknownnumber #scary #fyp

## QA and score
See the QA section appended after the final render.
