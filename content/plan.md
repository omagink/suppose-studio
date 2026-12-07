# Content plan (series state + posting order). Update after every run.

## Posting order (one per day at ~18:30 ET unless settings.md says more)
| Date | Video | Source | Status |
|---|---|---|---|
| 2026-12-06 | Situationship Day 1 | owner render | posted IG 17998855547844606; YouTube MavSSHpXWpM (12-07) |
| 2026-12-07 | Greg's Country Day 4 | ready/greg-day4 | POSTED IG 18102288329466757 at 09:30 ET; YouTube pending (upload capacity) |
| 2026-12-08 | Situationship Day 2 (coffee invite; vote A flowers / B late and chill) | `sit2a` or `sit2b` reveal + `sit2` body | count Day 1 comments (A "Hey! I missed you" / B "Who's this?"), splice winner |
| 2026-12-09 | Roommates Day 2 (second name on the box, Kaden moves in; vote TORI / KADEN) | `rm2k` or `rm2m` reveal + `rm2` body | count Day 1 comments (KAYLA / MASON; Kayla led 2-0 on 12-06), splice winner |
| 2026-12-10 | Roommates one-shot: every roommate when rent is due (share bait) | engine topic `rmtypes` | built |
| 2026-12-11+ | Greg Day 5, Situationship Day 3 (the date), Roommates Day 3 (the truth) | build from Day N votes | to make |

Splice: `python pipeline/splice.py out.mp4 engine/output/final/<reveal>.mp4 engine/output/final/<body>.mp4`, then `qa.py`.
If a ready/ mp4 is missing (session ended before render), re-render: `cd engine && npm install && npx tsx tools/render.ts <topic> --out output/final/<topic>.mp4`
(narration wavs and timelines are rebuilt by `REFINE=1 npx tsx tools/narrate.ts <topic> --keep`, synth_audio, music, mix as in engine/README.md).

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
