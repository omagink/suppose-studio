# Our Diner Day 2: VISUALS PRE-BUILT (2026-12-10, 11:00 test run). NOT POSTED. Needs the owner's VO.

What is here: the full Day 2 animation on a NOMINAL timeline (no voice yet), built from the draft script in
analytics/reports/2026-12-10-morning.md, two layers per the vote-driven rule:
- `draft-burger-silent.mp4`: opener 1 (BURGER wins) + shared body, 40 s, silent
- `draft-sign-silent.mp4`: opener 2 (SIGN wins) + shared body, 40 s, silent
- Source: `engine/diner/day2.py` (imports full.py's drawing kit). `python3 day2.py sheet burger out.jpg` makes a contact sheet.
  Use system `/usr/bin/python3` (skia-python is installed there; the ~/.suppose venv has no skia/pip).

## Timeline (nominal seconds; retime to the VO like fit_to_vo_day1.py)
| t | shot | VO line (draft) |
|---|---|---|
| 0-6 burger | interior, YOU behind the counter, "60% OF YOU SAID / SECRET BURGER" banner + real top comment (@sunlit.shayx "Burger recipe", 2 likes) slides in; 2.3 recipe box lid flies off, card rises; 4.9 "EMERGENCIES ONLY" tape rips, sparkle | "Sixty percent of you said... the secret burger. Grandma's recipe box. One card, taped shut. 'Emergencies only.'" |
| 0-6 sign | street, "40% OF YOU SAID / FIX THE SIGN" banner + @harris_8th_ "2"; 1.6 YOU smacks the sidewalk POWER box (BONK!), 2.15 neon flickers ON, pink glow, people on the street turn and walk up | "You said fix the sign. One kick... and the whole street can see us." (visual is a smack on the power box: a kick on a sign 4 m up doesn't read) |
| 6.0 | DING door bell, customer (blue cap, yellow jacket) walks in, CUSTOMERS 0 -> 1 pops at 7.0 | "Doors open. One customer." |
| 8.6 | he sits, reads the menu (99c / 49c / 79c, PRICES SINCE 1984); 11.6 laughs, HA! HA! | "He sits down, reads the menu... and laughs." |
| 12.8 | close-up menu board, 1984 stamp at 14.4, 99c grows at 15.6 | "These are Grandma's prices. From 1984. A burger: ninety-nine cents." |
| 17.2 | seven customers pile in, plates slide along the counter, -$3 rises off each plate, LOSING MONEY stamp at 19.4 | "If we keep them, everyone comes back... and we lose money on every plate." |
| 21.6 | menu price flips 99c -> $9, customer's eyes widen, he leans toward EXIT | "If we raise them, we might lose him." |
| 24.6 | choice cards 1 KEEP GRANDMA'S PRICES / 2 CHARGE WHAT IT'S WORTH, OR badge | "Comment 1: keep Grandma's prices. 2: charge what it's worth." |
| 31.0 | phone rises, LANDLORD notification: "Change of plans. Rent is due in 4 DAYS." red flash 36.2, rent sign 5 -> 4 DAYS | "And the landlord just texted. Friday... is now in four days." |
| 38.0 | end card 1 OR 2? DAY 3 TOMORROW | |

## Script note for the owner
The draft said "Grandma's prices. From 1987." The diner sign and Day 1's flashback say EST. 1984, so the visuals say 1984;
please say "1984" when recording (or tell the build run to change the stamp).

## Before posting (the VO run)
1. VO -> episodes/2026-12-10-our-diner-day2/vo_elevenlabs.mp3. Word times with faster-whisper (word_timestamps=True).
2. Re-count the vote (one per username, ties -> funnier option) and pick the opener. Update CFG in day2.py:
   pct + top comment for the winner (real, from Windsor), `register` = $50 + REAL like total at build time, IG + YouTube COMBINED (owner 12-10; at 13:15 ET: IG 145 + YT 33 = 178 -> $228)
   (Day 1 IG likes were 144 at 08:30 ET 12-10, so the placeholder $50 is NOT final), `customers` (see below).
3. Rewrite CAPS from the real VO words; write OLD/NEW anchors (a fit_to_vo_day2.py copy of the day-1 script) and retime.
4. Music + SFX like music_day1.py / sfx_day1.py (ding 6.0, bonk 2.1 or tape rip 4.9, HA 11.6, stamp 14.4 / 19.4, flip 21.7, buzz 31.6, hit 36.2), mix per README.
5. QA: score >= 92, hook >= 27/30, look at the stills. Known soft spots: the customer's head passes under the CUSTOMERS pill while walking
   in (~7.5-8.3 s); the burger opener's first 0.6 s is a zoom-out on a static interior (hook depends on the banner + VO; consider
   starting on the tape already half-torn for a stronger frame 1).
Open question for the owner: CUSTOMERS HUD shows 1 (the first walk-in, matching "One customer"). If "follow = 1 regular" should show
real follows since Day 1 instead, set CFG['customers'] to that real number and adjust the line.

## Retime + audio tools (added in the same run; tested with a dummy anchors file)
- `python3 engine/diner/day2.py vo anchors.json visuals.mp4` renders the VO-timed cut; `vostills anchors.json 1 5 ...` -> /tmp/diner2/vo_*.png.
  anchors.json = {"opener", "dur", "old": nominal beat times, "new": VO times, "caps": [[t0,t1,[["WORD",hl],...]],...], "cfg": {real numbers}}.
  Nominal beat times to anchor: 0, 0.5, 2.3 (box opens / sign: 1.6 smack, 2.15 lights on), 4.9 (rip), 6.0, 7.0, 8.6, 11.6, 12.8, 14.4, 15.6,
  17.2, 19.2, 19.4, 21.6, 22.3, 23.2, 24.6, 26.8, 29.2, 31.0, 32.4, 34.2, 36.2, 38.0, 40.0.
- `python3 engine/diner/day2_audio.py anchors.json outdir` -> music.wav + sfx.wav on the same anchors (engine/diner/music_tools.py holds the
  synth bits from Day 1). Dummy mix (music 0.2 + SFX 0.42, loudnorm) measured -15.7 LUFS before the VO; mix with the VO per README.

## FINAL SCRIPT v2 (owner 12-10 17:40 ET: "a tad bit longer" + every line needs a hook). ~50-55 s. Supersedes the draft above.
Most of you said... open Grandma's secret recipe. One problem: the card is taped shut. And it says "Emergencies only."
Fifty dollars in the register. Rent due Friday. If this isn't an emergency... what is?
So you rip it open. And at the bottom, in Grandma's handwriting: "Never change the prices."
Doors open. One customer. The first one in days.
He takes one bite... and stops chewing.
Then he laughs. Not at the burger. At the menu.
Grandma's prices haven't changed since 1984. A burger... ninety-nine cents.
He tells his friends. By noon, seven more walk in. And every plate we sell... loses us three dollars.
Keep the prices, like Grandma said... they keep coming, but the register keeps shrinking.
Raise them... and that first customer might never come back.
Comment 1: keep Grandma's prices. 2: charge what it's worth.
And the landlord just texted. Friday... is now in four days.
New visual beats needed in day2.py (build run): card bottom line "NEVER CHANGE THE PRICES" (handwritten) after the rip;
"$50 / RENT FRIDAY" HUD punch on line 2; bite + freeze (chewing stops, ? pops) before the laugh; register ticking DOWN on line 9;
first customer glancing at EXIT on line 10. Everything else maps to existing beats (retime to the VO).

### v2 with ElevenLabs tags (sent to owner 12-10)
[curious] Most of you said... open Grandma's secret recipe. [short pause] One problem: the card is taped shut. [whispers] And it says "Emergencies only."
[serious] Fifty dollars in the register. Rent due Friday. [pause] If this isn't an emergency... what is?
[excited] So you rip it open. [short pause] And at the bottom, in Grandma's handwriting: [softly] "Never change the prices."
[hopeful] Doors open. One customer. The first one in days.
[nervous] He takes one bite... [pause] and stops chewing.
[laughs] Then he laughs. [short pause] Not at the burger. At the menu.
[amused] Grandma's prices haven't changed since 1984. A burger... [dramatic] ninety-nine cents.
[excited] He tells his friends. By noon, seven more walk in. [serious] And every plate we sell... loses us three dollars.
[thoughtful] Keep the prices, like Grandma said... they keep coming, but the register keeps shrinking.
[worried] Raise them... and that first customer might never come back.
[energetic] Comment 1: keep Grandma's prices. 2: charge what it's worth.
[short pause] [ominous] And the landlord just texted. [pause] Friday... [whispers] is now in four days.

### v3 (owner 12-10 ~19:20 ET: "why does it still say 50 dollars, are we not adding the new followers n counting likes?")
Register and customers are REAL and combined IG + YT. At 13:15 ET: register = $50 + 145 IG likes + 33 YT likes = $228;
customers = new followers since the last read before Day 1 (12-09 07:20 ET: IG 40, YT 164 -> now IG 58, YT 178) = 32.
Recount both right before the build and put the exact numbers on screen (CFG register / customers). The VO says
"over two hundred dollars" and "over thirty of you" so it stays true as the numbers grow. Lines 2 and 4 changed:
[curious] Most of you said... open Grandma's secret recipe. [short pause] One problem: the card is taped shut. [whispers] And it says "Emergencies only."
[excited] Your likes put over two hundred dollars in the register. Over thirty of you became regulars. [serious] But rent is a thousand... due Friday. [pause] If this isn't an emergency... what is?
[excited] So you rip it open. [short pause] And at the bottom, in Grandma's handwriting: [softly] "Never change the prices."
[hopeful] Doors open. A stranger walks in. Not a regular. Someone new.
[nervous] He takes one bite... [pause] and stops chewing.
[laughs] Then he laughs. [short pause] Not at the burger. At the menu.
[amused] Grandma's prices haven't changed since 1984. A burger... [dramatic] ninety-nine cents.
[excited] He tells his friends. By noon, seven more walk in. [serious] And every plate we sell... loses us three dollars.
[thoughtful] Keep the prices, like Grandma said... they keep coming, but the register keeps shrinking.
[worried] Raise them... and that stranger might never come back.
[energetic] Comment 1: keep Grandma's prices. 2: charge what it's worth.
[short pause] [ominous] And the landlord just texted. [pause] Friday... [whispers] is now in four days.
Visual: line 2 = register counter rolls $50 -> real total, CUSTOMERS pill rolls 0 -> real follows, then RENT $1,000 slams in.
