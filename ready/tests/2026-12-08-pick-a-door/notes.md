# PICK A DOOR #1 (test format, built overnight 2026-12-08). NOT POSTED.
File: pick-a-door.mp4 (18.7 s, 1080x1920, 30 fps; QA result below). Source: horror/src/Doors.tsx (composition `Doors`),
timeline horror/src/doors_timeline.json, sound horror/doors/mix.py, voice engine/topics/doors1/voice.json (michael_ref narrator).
Suggested slot: 12:30 ET test slot, or a night slot when Unknown Number is off.

## The video
You stumble into a basement and door 3 BANGS (frame 1). "Three doors. Only one gets you out."
Door 1: someone laughing behind it (warm light). Door 2: total silence (its handle turns by itself for half a second: hidden rewatch clue).
Door 3: knocking from the inside (red light, the door jolts). A 10 s timer starts. "One, two, or three? Pick wrong... and it picks you."
The bulb cuts out and every handle rattles. In the red light, door 2 (the silent one) creaks open with two red eyes in the gap.
Rewatch test: people watch to the end to find out which door is the trap, and rewatch to catch the handle on door 2.

## Vote and follow-up
Count comments 1 / 2 / 3 (one per username, IG + YouTube; tie -> the funnier/scarier option).
Day 2 = a short reveal of the winning door + a new room with three new doors (build two-layer: one body + three reveals).

## Captions
Instagram (is_ai_generated: true):
Three doors. Only one gets you out. 🚪
1: someone is laughing. 2: total silence. 3: knocking from the inside.
Comment 1, 2 or 3. Tomorrow you find out what was behind it.
Did anyone else see what door 2 did? 👀
Send this to the friend who'd pick 3.
#pickadoor #horror #pov #scary #choices #animation #reels

YouTube title: Three doors. Only one gets you out. Which one? #shorts
YouTube description: Three doors. Laughing, silence, or knocking from the inside. Comment 1, 2 or 3: tomorrow you find out what was behind it. Made with AI animation and voice. #shorts #horror #pov #pickadoor
YouTube tags: pick a door, horror, pov, scary, choose your door, animation, shorts

TikTok caption (owner posts manually):
Three doors. Only one gets you out 🚪 1 laughing, 2 silence, 3 knocking from the inside. Comment 1, 2 or 3 👀 did you see door 2? #pickadoor #horror #pov #scary #fyp

## QA and score (final render, 2026-12-08 ~05:00 ET)
qa.py PASS: 18.7 s, 12.4 MB, -15.5 LUFS, peak -1.0 dBTP. I checked all 6 qa stills plus 14 evenly spaced frames, plus the last 30 frames.
Self-assessed score: 92/100. Hook 27/30, visuals 18, story 14, pacing 14, audio 9, originality 5, share 5. Meets the posting bar (>= 92, hook >= 27), but only just.
Frame notes:
- 0-1 s: you stumble in, the camera shakes, door 3 jolts and BANGS (sound hit). The stakes line comes at 0.15 s: "Three doors. Only one gets you out."
- 2.7-11.6 s: a whip pan to each door every ~3 s. Door 1 has warm flickering light and a muffled laugh. Door 2: the drone and bulb buzz cut to near silence, and its handle turns by itself (hidden clue). Door 3: three knocks, the door jolts, red light pulses.
- 11.9 s: pull back to the wide shot, 10 s timer, ticks every second. 14-15.5 s: number badges 1/2/3 pop under the doors.
- 16.9 s: the bulb cuts, every handle rattles, red wash. Door 2 creaks open with two glowing slit eyes in the gap (payoff for the clue).
Known weaknesses: about a quarter of the wide frames is plain floor. Frame 1 is a wide view, not a close impact. The synthesized laugh is a TTS laugh, low-passed to sound like it's behind a door.
Rendered twice: v1 scored 89 (no payoff, frame-1 white flash, more empty floor). Fixed: door-2 reveal, lower camera + tilt, no flash, bigger eyes.
