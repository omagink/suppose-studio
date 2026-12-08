# Greg's Country Day 6 - the build + the flag + the water crisis (built 2026-12-08, 15:30 series run)
Roadmap (CLAUDE.md): 1 housing (Day 5 vote) -> 2 FLAG (colours from Day 5 comments) -> 3 WATER (new vote: well vs water tower).
Post in the 12-09 15:30 series slot, after the Day 5 vote closes (~24 h after IG/YouTube Day 5 went up on 12-08 ~15:30 ET).

## 1. Count the Day 5 vote (IG + YouTube comments, one per username, case-insensitive; tie -> the funnier option = 2 houses)
- 1 APARTMENT TOWER wins -> reveal `greg6a`, body `greg6w1`, flag `greg6f1`
- 2 TEN SMALL HOUSES wins -> reveal `greg6b`, body `greg6w2`, flag `greg6f2`

## 2. Count flag colours from the same comments (one list per username; top 2-3 colours by number of people)
Write them to `engine/topics/greg6-flag.json`, e.g. {"colors": ["#e84a4a", "#ffd84d", "#3d6fd1"], "names": "RED, GOLD, BLUE"}
(stripes top -> bottom; names shown on the pill, keep under ~20 chars).
- If NOBODY named colours: leave colors [] -> skip the flag layer, post reveal + body as they are (the white "?" flag stays; the body never claims a flag).
- If colours were named: the flag also appears in the body, so re-render BOTH the flag layer and the body (about 25 min with 2 workers):
```
cd engine
for t in greg6f1 greg6w1; do REFINE=1 npx tsx tools/narrate.ts $t --keep; python3 tools/synth_audio.py $t; python3 tools/music_groove.py $t 100; MUSIC_GAIN=0.4 python3 tools/mix_audio.py $t; done   # (use f2/w2 for houses)
npx tsx tools/render.ts greg6f1 --sheet 0,60,120 --cols 3 --out /tmp/f.png      # LOOK first
npx tsx tools/render.ts greg6f1 --out output/final/greg6f1.mp4
npx tsx tools/render.ts greg6w1 --out output/final/greg6w1.mp4
cd .. && python pipeline/splice.py out.mp4 engine/output/final/greg6a.mp4 engine/output/final/greg6f1.mp4 engine/output/final/greg6w1.mp4
python pipeline/qa.py out.mp4 --frames /tmp/qa
```
(engine/output is not in git: if the reveal/body mp4s are missing on a fresh machine, re-render them the same way; voice wavs are committed.)

## Ready now (no flag; valid if no colours were requested)
- 1-tower-won.mp4 = greg6a + greg6w1, 31.2 s, QA PASS (-14.3 LUFS)
- 2-houses-won.mp4 = greg6b + greg6w2, 31.5 s, QA PASS (-14.4 LUFS)

## HUD
Citizens 202 = IG 40 + YT 162 (read 12-08 13:10 ET). Treasury starts at $248 (Day 5), tower costs $200 -> $48, ten houses $100 -> $148.
To refresh: edit CIT6 / TRE6 in engine/src/shots/greg8.tsx (and the 248 in after$) and re-render all three layers. Optional; the numbers are labelled per-episode.

## Script
Reveal: "The tents are coming down... You picked one: an apartment tower goes up! / You picked two: ten small houses pop up! Every citizen finally gets a bed."
Flag:   "And you picked the colors... Greg's Country finally has a flag!"
Body:   "But there's a new problem. The lake is turning green... and there's nothing clean to drink. So what does Greg do? One: dig a well. Cheap, but it could run dry.
         Two: build a water tower. Clean water for everyone, but it costs almost all our money. Comment one or two. And name our first street! Follow to become a citizen."
Next vote: 1 WELL / 2 WATER TOWER + street names (Day 7 can name the street from comments).

## Frame notes / score (1-tower-won, checked on a 13-frame contact sheet + sheets before render)
f0: wide on the tent field already shaking, camera punch in, rumble; tents collapse with a dust puff by 1 s; tower rises floor by floor at "tower" (stamp),
coins fly from the chest, treasury -$200; "NO MORE TENTS" pill; murky green lake with dead fish + green cups; options appear with ghost well / water tower
on the right; street sign "??? STREET". Captions ~75% height, pills in the safe band, nothing clipped.
Blemish: the tower partly covers the casino sign in the wide shots (reads as "behind"); WATER CRISIS pill sits over the casino sign for ~2 s.
Score 92/100: hook 27/30 (payoff in motion from frame 1, stakes "tents coming down" in the first line), visuals 18/20, story 14/15, pacing 14/15,
audio 9/10, originality 5/5, share 5/5. Rewatch test: viewers who voted stay to see their choice get built, then the new crisis asks them to vote again.

## IG caption (fill the vote result)
Day 6. The tents are coming down! You voted [1: an apartment tower / 2: ten small houses], and every citizen finally has a bed.
But now the lake is turning green and nobody has clean water.
Comment 1: dig a well (cheap, but it could run dry)
Comment 2: build a water tower (clean water for everyone, costs almost all our money)
And name our first street! Follow = 1 citizen.
#gregscountry #viewerchoice #commentsdecide #interactivestory #animation #reels #suppose

YouTube title: The tents are gone... now the water is green (Greg's Country Day 6) #shorts
Description must include "Made with AI animation and voice."
