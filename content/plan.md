# Content plan (series state + posting order). Update after every run.

## Posting order (one per day at ~18:30 ET unless settings.md says more)
| Date | Video | Source | Status |
|---|---|---|---|
| 2026-12-06 | Situationship Day 1 | owner render | posted IG 17998855547844606; YouTube MavSSHpXWpM (12-07) |
| 2026-12-07 | Greg's Country Day 4 | ready/greg-day4 | posted IG 18102288329466757 (09:24 ET); YouTube hFk0gfxKShU (16:40 ET) |
| 2026-12-08 | Situationship Day 2 (coffee invite; vote A flowers / B late and chill) | ready/situationship-day2/B-whos-this.mp4 | B won 6-1 (counted 12-07 16:45 ET); recount before posting |
| 2026-12-09 | Roommates Day 2 (second name on the box, Kaden moves in; vote TORI / KADEN) | ready/roommates-day2/K-kayla-does-dishes.mp4 | KAYLA won 6-1 (counted 12-07) |
| 2026-12-10 | Roommates one-shot: every roommate when rent is due (share bait) | engine topic `rmtypes` | built |
| 2026-12-11 | Greg Day 5 (reveal + "now hiring" + villain; vote 1 JAIL / 2 VILLAIN FOR MAYOR) | ready/greg-day5: splice `greg5a` (1 won) or `greg5b` (2 won) + `greg5` body | built 12-07; Day 4 vote: 2 TAX leads 2-0 (IG) at 16:45 ET. Consider moving Greg up (anchor series; YouTube views fall in gaps) |
| 2026-12-12+ | Situationship Day 3 (the date), Roommates Day 3 (the truth), texter-types one-shot | build from Day 2 votes | to make |

Splice: `python pipeline/splice.py out.mp4 engine/output/final/<reveal>.mp4 engine/output/final/<body>.mp4`, then `qa.py`.
If a ready/ mp4 is missing (session ended before render), re-render: `cd engine && npm install && npx tsx tools/render.ts <topic> --out output/final/<topic>.mp4`
(narration wavs and timelines are rebuilt by `REFINE=1 npx tsx tools/narrate.ts <topic> --keep`, synth_audio, music, mix as in engine/README.md).

## 2026-12-08 19:30 night run (update)
- POSTED Situationship Day 2 (stakes-first re-cut, engine topic sit2x, B version): IG 18122726042127921 at ~19:29 ET. YouTube owner-manual-needed, TikTok manual.
  Vote A BRING FLOWERS / B SHOW UP LATE closes ~12-09 19:30 ET -> Day 3 (the date) is still to build, two-layer (reveal A / reveal B + date body).
- Unknown Number Part 2 (due 12-09 19:30): BODY FIX DONE (hallway behind the phone, figure looms closer sooner), files replaced in ready/,
  now 91. Hook still 26/30: the RUN/HIDE reveal openers need a brighter, punchier frame 1 + stakes line by 1 s (see its notes.md) before posting.
- Roommates D2 still needs its stakes-first re-cut (same recipe as sit2x: cold open on the strongest body moment, then the vote reveal).

## 2026-12-08 15:30 series run (update)
- POSTED Greg's Country Day 5 (stakes-first re-cut, topic greg5x): IG 18045356327641600, YouTube 6cfs457nWo0 (the day's auto upload). Day 4 vote final 3-3 -> 2 TAX.
  New vote: 1 APARTMENT TOWER / 2 TEN SMALL HOUSES + flag colours. Closes ~12-09 15:30 ET.
- BUILT Greg Day 6 (ready/greg-day6, both variants, QA pass): the build + flag (colours from comments, see notes) + WATER crisis (vote 1 WELL / 2 WATER TOWER + name the street). Post 12-09 15:30.
- Situationship D2 and Roommates D2 FAIL the hook rule as built ("You voted..." opens): re-cut stakes-first before posting (see their notes.md).
- Series queue: 12-09 Greg D6 (15:30). Situationship D2 / Roommates D2 after re-cuts (night or following series slots).

## Proposed slots for 2026-12-08 (morning report 07:14 ET)
12:30 Pick a Door #1 | 18:30 Greg Day 5 (2-tax-won after recount; uses the auto YouTube upload) | 21:30 Situationship Day 2 (B).
Unknown Number Part 2 -> 12-09 21:30 after the body fix (scored 89). Roommates Day 2 -> 12-09.

## UNKNOWN NUMBER (horror, first person) - project in horror/
- Part 1 posted IG 2026-12-07 21:30 ET (18056200643811257); YouTube pending. Vote 1 RUN / 2 HIDE.
- Cadence: every other night at 21:30 ET (Part 2 on 12-09). ~1 h render per part.
- Part 2 BUILT overnight 12-08: ready/unknown-number-part2/1-run-won.mp4 or 2-hide-won.mp4 (RUN led 3-1 at 00:48 ET; recount first). New vote 1 THROW THE PHONE / 2 TURN IT OFF.
- YouTube Part 1 = 4Ksqg2qck2I (owner upload).

## TEST BUILT (overnight 12-08)
- PICK A DOOR #1: POSTED IG 2026-12-08 ~11:00 ET (18131869024856905), published/2026-12-08-pick-a-door.mp4; YouTube owner-manual-needed. Vote 1/2/3 closes ~12-09 11:00 ET; Day 2 = winning door reveal + new room (two-layer build).
- MYTH OR TRUE #1 (lightning, score 93): ready/tests/2026-12-08-myth-or-true-1. Post in the 12-09 11:00 test slot; it promises "answer tomorrow" so #2 (goldfish = MYTH, sources in its notes.md) must post 12-10.

## Greg Day 4 vote at 00:48 ET 12-08: tied 3-3 (1 HERO: YT Colorpinkhearts, xiaoyu4183, IMNEWGUY-V; 2 TAX: IG aspikodude25913, forever_jaden23, YT MaddoxStoll-w2q). Tie -> 2 (funnier) unless the recount changes it.

## Votes counted 2026-12-08 03:30 ET (YouTube only, last 3 days, one per username; Windsor cached data, no video id in the comments table so episode is inferred from the comment text/date)
- Greg Day 4 (1 HERO / 2 TAX), YouTube: 1 HERO 3 (Colorpinkhearts "1. Also day 3 of asking to be the lead hunter", xiaoyu4183 "1pls", IMNEWGUY-V "1 btw can i swim in the lake") vs 2 TAX 1 (MaddoxStoll-w2q). Add IG from the 00:48 tally (2 TAX: aspikodude25913, forever_jaden23) -> 3-3 tie overall; tie rule -> 2 TAX unless the IG recount changes it.
- Unknown Number Part 1 (1 RUN / 2 HIDE), YouTube: 2 HIDE 1 (gboiyang4985 "Hide because you can run after") vs 1 RUN 0. Recount IG before posting Part 2 (RUN led 3-1 combined at 00:48 ET).
- Situationship Day 1 and Roommates Day 1: no new YouTube votes since the 12-07 16:45 count (B and KAYLA stand).
- New YouTube asks: restaurant for Council_ninja, lead hunter (Colorpinkhearts, day 3 of asking), swim in the lake (IMNEWGUY-V), mafia leader (MaddoxStoll-w2q, day 2 of asking), building designer (MimsiRein), builder (foxy1playsgames). gabrielarodriguez1166 noticed "Tori missing" (Roommates).

## Votes counted 2026-12-07 16:45 ET (IG + YouTube, one per username)
- Situationship Day 1: B "Who's this?" 6 (YT mysticmakesthings, AnnieSoraya, HoneyIsabel, IMNEWGUY-V, raniaalshammari2621; IG cryinginfunds) vs A 1 (IG ebr52306). -> B-whos-this.mp4
- Roommates Day 1: KAYLA 6 (IG cuti3_sky, leela_drawingandsinging; YT xiaoyu4183, alexandracoindet3490, CrimsonKlepto, Colorpinkhearts) vs MASON 1 (YT gabrielarodriguez1166). -> K-kayla-does-dishes.mp4
- Greg Day 4 (open until ~12-08 09:30 ET): 2 TAX 2 (IG aspikodude25913, forever_jaden23) vs 1 HERO 0. New job asks: villain (btcc_fan2), supervillain (forever_jaden23 named a copyrighted character: use generic villain only), celebrity (aspikodude25913).

## Votes counted 2026-12-07 09:30 ET (IG + YouTube)
- Greg Day 3: ARMY 4 (ethanjurje, RedlarpTracy, IMNEWGUY-V, IronFalconWTM) vs MAFIA 1 (MaddoxStoll). Confirmed.
- Situationship Day 1: B "Who's this?" 5-0 on YouTube so far -> recount IG + YT before posting; likely B-whos-this.mp4.
- Roommates Day 1: KAYLA 6 vs MASON 1 -> K-kayla-does-dishes.mp4.

## Greg Day 5 idea (priority: YouTube comments are the growth engine)
~20 YouTube viewers asked for a job in Greg's Country on Day 3 (chef, taxi driver, general of the armies,
pro baseball player, lead hunter, shopkeeper, building designer, pet chicken, Twitch streamer, chief of money,
resident fisher...). Day 5: "Greg is hiring" - show a jobs board with their usernames' requested roles (first
names/handles only as written publicly), resolve the HERO/TAX vote, end with a new vote AND "ask for a job below".

## Running series (and what viewers said)
- **Greg's Country** (anchor). Day 3 vote: ARMY won (ethanjurje: "Also army"; also asked "Can I be the town superhero?" -> he is the hero in Day 4).
  Day 4 asks: 1 send the hero to kick the mafia out, 2 let them stay and tax the casino. Treasury shown $238, citizens 172.
- **Roommates**. Day 1 (12-06): MASON or KAYLA ate the pizza. Comments: "Kayla definitely", "Kayla", and 4call.5 asked
  "Put me as a roommate Kaden" -> Kaden is the new roommate in Day 2. Day 2 asks TORI or KADEN. Day 3 reveals the truth.
- **Situationship**. Day 1 (12-06): A "Hey! I missed you" or B "Who's this?". Day 2: Maya asks him to coffee; vote A bring
  flowers / B show up late and act chill. Day 3 is the date.

## Ideas backlog (standalone, for experiments and shares)
- Roommates one-shots that end on "send this to your roommate": who eats your food, cleaning day, the group chat.
- Everyday-mystery clay explainers (lowest skip rates so far): why ice is slippery, why onions make you cry.
