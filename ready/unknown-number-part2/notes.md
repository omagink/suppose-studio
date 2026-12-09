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

## QA and score (final, 2026-12-08 ~05:10 ET)
qa.py PASS: 1-run-won.mp4 21.7 s, -14.3 LUFS, peak -1.4 dBTP; 2-hide-won.mp4 22.1 s, -14.3 LUFS, peak -1.6 dBTP. I checked the qa stills and 14 frames of each version.
Self-assessed score: **89/100, BELOW the 92 posting bar.** Hook 26, visuals 17, story 14, pacing 14, audio 9, originality 5, share 4.
What is good: both reveals open mid-action (sprint / the figure walking past the vents). The HIDE turn, with its face through the slats, is the strongest image. The body has a beat every ~2-3 s (buzz, punch in on RULE 3, pull back into the dark, eyes open, push in, choice cards).
What keeps it under 92: the 17 s body is a phone on a black background. It is clean and readable, but visually thin next to the 3D reveals. The red eyes stay small until the last 3 s.
Suggested fix before the 21:30 ET slot (about 15 min render, body only, 2D): show a dim 3D hallway or locker interior behind the phone, lit by the phone glow, and bring the eyes closer sooner (on "turns toward you"). If there's no time, the owner decides whether to post at 89 or skip, per the PICTURE-PERFECT rule.

## 2026-12-08 ~18:00 ET (night run, early prep): BODY FIX DONE, files replaced (old versions are in git history)
- H2Body now has a dim one-point-perspective school hallway behind the phone (lockers, dead ceiling lights, floor
  reflection), lit only by the screen glow and parallaxing with the phone zoom (HallBG in horror/src/H2.tsx).
- The eyes come closer much sooner: from "turns" they grow and drop toward the phone, with a black silhouette
  (head + shoulders, rim-lit by the screen) looming right behind the phone through the vote cards.
- Re-spliced onto the existing reveals (reveal = first 135 frames of the old RUN file / 147 of the old HIDE file).
  QA PASS: RUN 21.7 s -15.2 LUFS; HIDE 22.1 s -15.3 LUFS. Checked a 15-frame sheet of RUN + qa stills.
- New score: 91/100. Hook 26, visuals 19, story 15, pacing 14, audio 9, originality 5, share 3.
  STILL NOT POSTABLE: the hook stays at 26/30 (needs >= 27), because the reveal openers are unchanged. RUN frame 1 is a very
  dark red hallway with a small "YOU CHOSE: 1 RUN" chip, and the stakes line only comes at ~1.5 s.
  Fix for the 12-09 run (reveal only, H2Run / H2Hide in horror/src/H2.tsx): brighter first frame plus a zoom punch and a sound hit
  on frame 0, and a big stakes line by 1 s ("THE EXIT IS CHAINED" / "IT STOPPED AT YOUR LOCKER"). Then re-render the reveal and re-splice
  with horror/out/H2Body.mp4 (not committed: re-render it with
  `npx remotion render src/index.ts H2Body out/H2Body_silent.mp4 --concurrency=2 --muted`, which takes ~2 min, then mux h2/h2body_mix.wav).
  Also add a share line to the caption ("send this to the friend who'd hide").

## 2026-12-09 ~17:45 ET (night run): REVEAL HOOK FIX DONE -> 93/100, POSTABLE
- Final vote recount (one per username): RUN 3 (IG john_is_here11, ri_badness8, flame_xx13) vs HIDE 2 (YT gboiyang4985, AzioHeaven). RUN wins.
- H2Run (horror/src/H2.tsx): frame 0 is bright (ambient 0.75 -> 0.16 over 22 frames + a red light burst + 0.18 white flash),
  1.22x zoom punch over 9 frames, second punch on the chained door; big stakes title "40 STEPS TO THE EXIT" from frame 1, then
  "IT'S CHAINED." (red, 150 px, moved below the exit sign so it doesn't overlap). h2/mix.py: thud + low thud hit at 0.0 s.
- Rebuilt: render H2Run (138 f, ~20 min) + h2a_mix.wav, first 135 frames + the old file from 4.5 s (the body), splice.py, qa.py PASS
  21.6 s, -13.7 LUFS, peak -1.4 dBTP. Checked the 6 qa stills, a 12-frame sheet (sheet-run-v3.jpg) and the first 32 frames.
- Score 93/100: hook 28, visuals 19, story 15, pacing 14, audio 9, originality 5, share 3.
- Rewatch test: you need to know what's behind you after the chained door, and then which choice keeps you alive.
