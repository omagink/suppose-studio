# Premium 3D batch: first-person psychological horror, "PART 1" stories

## 2026-12-10 overnight: HOOK FIX on every premium video. **Use the `-hook` files.**
Why: Seven Years P1 (posted 12-09) sat at 138 views / 51% 3-second skip / 5.8 s average watch at ~9.5 h. Its first 2.5 s
were a big "PART 1 / SEVEN YEARS" title card over a static mid-shot. Every premium file had the same opener. Unknown Number
P2 fixed the same ~50% skip down to 35.6% with stakes text from frame 0 + a zoom punch + a hit, so the same fix went
onto all seven premium videos. The faces / no-music re-render the owner asked for was already done on 12-09 (files above).
What changed (only the first camera shot is new; everything after it is the original finished video, untouched):
- No title card. Frame 0: a small yellow "PART N" + a big stakes line (<= 6 words), placed off every face.
- 1.22x -> 1x zoom punch in 0.35 s, a short brightness flash and an extra hit on frame 0.
- The opening shot re-rendered at true 30 fps (every frame) instead of 15 fps + blending: the doubled/ghosted face on
  her laugh (Seven P2-2) and mom's arms (Fourth Plate) are gone in the hook.
- Tool: `assets/blender/hook_splice.sh <ep> <opener_frames> <orig.mp4> <cut_s> <out.mp4>` (STEP=1 when every frame was
  rendered). Render the opener with `PV_FRAMES=1,2,...,cut_frame` on the scene file. recap.py now ignores {\c..} colour
  tags when sizing big text, so two-colour lines stay big.

| File | Stakes line on frame 0 | Score (was) |
|---|---|---|
| part2-seven-years-1-play-along-hook.mp4 | A STRANGER SAYS / SHE'S YOUR WIFE. (on the table, under her) | 90 (89) |
| part2-seven-years-2-ask-who-hook.mp4 | A STRANGER SAYS / SHE'S YOUR WIFE. (on the wall above her) | 91 (90) |
| part1-the-fourth-plate-faces-hook.mp4 | THERE ARE ONLY / 3 OF YOU. | **92** (91) |
| part1-the-mirror-faces-hook.mp4 | IT MOVED. / YOU DIDN'T. | **92** (91) |
| part1-dont-open-the-door-faces-hook.mp4 | HE'S OUT OF TOWN. / SO WHO'S KNOCKING? | 91 (90) |
| part1-3am-kitchen-faces-hook.mp4 | YOU LIVE ALONE. | 91 (90) |
Scoring: hook +1 on each (stakes readable from frame 0, punch + hit, no ghosting in the first 3 s); nothing else changed,
so visuals/story/pacing keep their 12-09 marks (body proportions and painted clothes are still the ceiling). Fourth Plate
and Mirror now meet the 92 bar (hook 28). Seven P2 stays under it; it goes out today anyway to keep the series promise
(same call as Part 1). Honest caveat: the +1 is a judgement from the Unknown Number P2 result; the 24 h skip rate on the
next premium post is the real test (target: under 40%).
Made with the free pipeline: CC0 Quaternius 3D models + Blender Cycles (assets/blender/), Chatterbox voice,
synthesized SFX. References: @paralisisaldormir first-person horror "PARTE 1/2/3"; the Mirror series' everyday
psychological horror. NOT POSTED. Each ends on a 1/2 vote; Part 2 scripts for both outcomes are in content/plan.md.

## 2026-12-09 overnight re-render (owner feedback: real FACES, NO music)
All five stories re-rendered with real human characters (P.human, Quaternius Universal Base Characters, CC0)
and a dark ambience bed only (pipeline/horror_sfx.py ambience, AMB_SUB=0.15) + the synthesized SFX. No music.
Story, script, voice (michael_ref, same seeds) and on-screen text kept. **Use the `-faces` files.**

| File (preferred) | Story | Who you see | Length | Score /100 |
|---|---|---|---|---|
| part1-seven-years-faces.mp4 | "Happy anniversary. Seven years." You've never seen her before. | her (red dress, long hair) | 20.0 s | 91 |
| part1-the-fourth-plate-faces.mp4 | Mom sets the table for four. There are only three of you. | mom (blue top, buns) + dad (green, beard) | 18.3 s | 91 |
| part1-the-mirror-faces.mp4 | Your reflection moves... and you didn't. | the reflection: a man in a navy shirt | 15.7 s | 91 |
| part1-dont-open-the-door-faces.mp4 | 2 AM knock. The neighbor in the peephole is out of town. | the bearded neighbor, face lit in the fisheye peephole | 17.2 s | 90 |
| part1-3am-kitchen-faces.mp4 | 3:07 AM. Someone is standing in your kitchen, facing the wall. | a woman in a long black nightgown, long black hair | 17.5 s | 90 |

Older files (part1-*.mp4 without `-faces`) are the faceless 12-08 versions with the earlier audio: keep only for comparison.

### What changed and why (frame checks)
- **Clothes:** the base bodies have painted-on clothes. A tan top on mom read as skin in the first preview, so every
  outfit now uses clearly non-skin colours, a crew neckline (`neck` 0.862 covers the shoulders) and a flattened
  normal map under clothes so the sculpted muscles don't show through (prem._dress).
- **3:07 AM:** a painted dress still read as a catsuit from behind, so she wears a real nightgown mesh (open cone
  from waist to ankles, parented to the character; `hem` option added to _dress). The long-hair asset does not fit a
  male head (bald top), so the figure stays a woman. Final shots re-aimed so the turn ends on her face, not her torso.
- **Don't Open the Door:** the neighbor was a black silhouette in the peephole (backlit by the corridor tube); a
  cold spot light outside the door now lights his face.
- **The Mirror:** frame 1 used to be a man standing still while the line says "your reflection just moved". Now
  frame 1 is a camera punch-in while the reflection starts reaching for the glass.
- **The Fourth Plate:** the "PART 1" title sat on mom's face for 2 s, moved down onto the tabletop. The last 5 s
  used to be an empty table with a tiny chair; now a wide shot holds mom (head tilted at the empty chair) and the
  empty chair sliding out by itself, with the 1/2 vote over the ceiling.
- **Seven Years:** the original narration could not be reproduced (old take's settings unknown), so it was
  re-voiced. Seed 15 came out as "every fold along the wall" in Whisper; seed 17 is clean ("every photo on the
  wall"). Captions, titles and SFX re-timed to the new take; scene re-rendered with faces.

### Scores (hook 30, visuals 20, story 15, pacing 15, audio 10, originality 5, share 5; bar to post = 92, hook 27)
- Seven Years 91: hook 27 (her talking to you over candles, push-in, "Happy anniversary. Seven years." in 2 s),
  visuals 18 (warm candlelit palette, her face carries every shot), story 15 (best story of the batch), pacing 13
  (the long single-shot middle), audio 9, originality 5, share 4.
- 3:07 AM 90: hook 27 (handheld push toward her back, flickering bulb + hit in frame 1), visuals 18 (the nightgown
  reads; the red turn lands on her face), story 14, pacing 13 (~9 s of her facing the wall, camera keeps pushing),
  audio 9, originality 5, share 4.
- Fourth Plate 91: hook 27 (mom mid-action setting a 4th place + stakes line in 2 s), visuals 18 (faces lit, warm
  consistent palette; tight painted clothes, small interpolation ghosting on fast arms), story 14, pacing 14,
  audio 9, originality 5, share 4.
- Mirror 91: hook 27 (punch-in + reflection moving in frame 1), visuals 18 (muscular base body, some ghosting on
  the fast reach), story 14, pacing 14, audio 9, originality 5, share 4.
- Door 90: hook 27 (door jolts with a knock in frame 1, "2 AM"), visuals 18 (peephole face is the money shot;
  the under-door feet shot and the final door shot are dark and static-ish), story 14, pacing 13, audio 9,
  originality 5, share 4.
- Honest read: these are a clear step up from the faceless versions but by the strict rubric they land at 90-91,
  just under the 92 posting bar. The gap is the base character bodies (superhero proportions, painted clothes).
  The next quality step is real clothing meshes (CC0 Quaternius outfit packs) instead of painted clothes.
  Owner decides which (if any) to post.

## Captions (Instagram, is_ai_generated: true)
**Seven Years:** She says you've been married 7 years. You've never seen her before. 😶 Comment 1 (play along) or 2 (ask who she is). Part 2 depends on you. #horror #pov #psychologicalhorror #scary #animation #part1
**The Fourth Plate:** Mom set the table for four. There are only three of us. 🍽️ Comment 1 (say hi) or 2 (ask her who). Part 2 depends on you. #horror #pov #creepy #psychologicalhorror #animation #part1
**The Mirror:** Your reflection just moved... and you didn't. 🪞 Comment 1 (run) or 2 (break the mirror). Part 2 depends on you. #horror #mirror #pov #scary #animation #part1
**Don't Open the Door:** 2 AM. Your neighbor is at the door. He texted you he's out of town. 🚪 Comment 1 (open it) or 2 (call the police). #horror #pov #scary #creepy #animation #part1
**3:07 AM:** Someone is standing in your kitchen. You live alone. 🔪 Comment 1 (run) or 2 (hide). Part 2 depends on you. #horror #pov #3am #scary #animation #part1

## YouTube titles (description must end with "Made with AI animation and voice.")
- She says we've been married 7 years. I've never seen her before. #shorts
- My mom set a plate for my brother. I don't have a brother. #shorts
- My reflection moved... I didn't. #shorts
- My neighbor is at the door. He's out of town. #shorts
- Someone is standing in my kitchen at 3 AM #shorts

## TikTok (owner posts manually): same as the Instagram captions, add #fyp

## 2026-12-09 series run: Seven Years PART 1 posted (long cut) + PART 2 built for both vote outcomes
Posted 12-09 ~15:30 ET: `part1-seven-years-long.mp4` (31.7 s, faces, the "first text is dated DEC 10, 2026 = tomorrow" twist,
so it had to go out on 12-09). Vote 1 PLAY ALONG / 2 ASK WHO closes ~12-10 15:30 ET (IG + YouTube comments, one per username).
Part 2 files (same set, FACES, deep narrator assets/voice/deep_ref.wav seed 21, ambience bed + synthesized SFX, no music;
scene assets/blender/scenes/s_seven_p2.py with BRANCH=1|2; episodes/2026-12-10-seven-p2-*):
| Winner | File | Length | Score | Next vote |
|---|---|---|---|---|
| 1 PLAY ALONG | part2-seven-years-1-play-along.mp4 | 19.9 s | 89 (hook 26, visuals 17, story 14, pacing 14, audio 9, orig 5, share 4) | 1 BASEMENT / 2 LAST YEAR |
| 2 ASK WHO | part2-seven-years-2-ask-who.mp4 | 17.2 s | 90 (hook 26, visuals 18, story 14, pacing 14, audio 9, orig 5, share 4) | 1 RUN / 2 THE PHOTOS |
Frame notes: (1) frame 1 = the gift box already sliding at you; open box top-down with a key + note; "DON'T TRUST HER." over
the note; her smile close-up; wide vote shot. Weak spots: the key reads pale under the box light, the box is a plain primitive.
(2) frame 1 = her laughing at you (head shaking), red rim light rises; all five photos spin to their dark backs at once on
"turns around" (5 staggered clacks); wide vote shot with the blank frames. Weak spots: the close-up caption sits over her chin;
the red light also tints the ceiling.
Both are under the 92 bar by the strict rubric (same body/clothes ceiling as Part 1); Part 1 went out on the owner's
premium-anchor instruction, so Part 2 follows the same call to keep the series promise.
**Captions:** (1) She gave you a box. Inside: a key and a note in YOUR handwriting. "Don't trust her." 🗝️ Comment 1 (open the basement) or 2 (ask what happened last year). Part 3 depends on you. #horror #pov #psychologicalhorror #scary #animation #part2
(2) You asked who she is. She laughed... "You always ask that. Every year." 🖼️ Comment 1 (run) or 2 (check the photos). Part 3 depends on you. #horror #pov #psychologicalhorror #scary #animation #part2
**YouTube titles:** (1) She gave me a key and a note in my handwriting: don't trust her #shorts  (2) I asked my wife who she is. "You ask that every year." #shorts
