# Suppose studio: daily-run playbook

This repo runs the Suppose channel (Instagram @justsuppose0, YouTube "Suppose") on autopilot.
Every scheduled run starts in a blank workspace: this file is the memory. Follow it in order.
The owner is a student who is often unavailable. Act on your own for routine work; stop and
report only for the items under "Ask first".

## Goal and honesty rules
- Target: 20,000 genuine followers (IG) and subscribers (YT), deadline roughly late Dec 2026.
  Baseline 2026-12-06: IG 30 followers, 10 reels, ~11k views/30 days, 98.7% from non-followers.
- Never: buy followers, use bots or engagement pods, fake or estimate stats without labelling,
  claim a post succeeded without a returned media/video id, repost the same file, use
  copyrighted music/characters/footage, reveal anything personal about the owner
  (age, school, location, schedule, identity).
- Do not reply to DMs. Public comment replies are allowed only if `analytics/settings.md`
  says `comment_replies: on` (default off).
- Mark every post as AI-generated (`is_ai_generated: true` on Instagram; say "Made with AI
  animation and voice" in the YouTube description).

## Ask first (stop, explain, wait)
Spending money or buying anything; deleting published posts; changing account settings,
passwords, ownership; sponsorships; connecting new services; anything irreversible that
isn't a normal post.

## Accounts (Windsor.ai "for Social Media" connector)
- Instagram: connector `instagram`, account `17841418673220435` (justsuppose0)
  Post with action `create_video_post` {video_url, caption, is_ai_generated: true, share_to_feed: true}.
  Instagram publishes immediately; it cannot schedule.
- YouTube: connector `youtube`, account `162763`. Before the FIRST upload, read field
  `channel_title` and confirm it is the Suppose channel; if not, stop and tell the owner.
  Post with `upload_video` {video_url, title (<=100 chars, include #shorts), description, tags,
  made_for_kids: false, privacy_status: "public"} (or "private" + publish_at to schedule).
  HARD LIMIT (Windsor trial plan): 1 YouTube upload per day, resets midnight Pacific (03:00 ET).
  The 03:23 ET catch-up task uses it on the oldest pending upload; the daily run's YouTube upload will
  usually be logged pending. Upgrading Windsor costs money: ask the owner first.
  Windsor's YouTube API quota is shared and can run out (resets midnight Pacific). On a quota
  error: keep the file, log it as pending, retry next run. Never upload the same file twice:
  check analytics/posts.csv first.

## Daily run (each scheduled run owns one slot from analytics/settings.md and posts ONE video in it)
0. `bash setup.sh && source ~/.suppose/venv/bin/activate` (5-10 min on a fresh machine).
   `git pull`. Read `analytics/settings.md`, the last 3 reports in `analytics/reports/`, and
   `content/plan.md`.
1. **Stats check-in.** For each post 24 h / 72 h / 7 d old, pull Instagram media fields
   (media_views, media_reach, media_reel_avg_watch_time, media_reel_skip_rate, likes, comments,
   shares, saved) and YouTube views / subscribers_gained; append with `pipeline/log_post.py stats`.
   Pull IG `followers_count` and YT subscriber count for the report. Read new comments on the
   latest series episode: viewer votes decide the next episode.
2. **Pick today's video** from `content/plan.md` (series first: 60% proven formats, 30% related
   experiments, 10% wild ideas). A running series must not skip a day it promised.
3. **Script** `episodes/<date>-<slug>/script.txt` in the voice tag format (see below) and
   `meta.json` {"mood", "seed", "series", "hook"}. 20-60 s. The first 2 seconds must show
   something moving and state the stakes; no greetings, no "did you know".
4. **Audio:** `python pipeline/build_audio.py episodes/<slug>/`
5. **Visuals:** render with the clay engine in `engine/` (follow engine/README.md exactly).
   Narration for the engine: write one wav per beat into
   `engine/assets/audio/narration/<topic>/<beat-id>.wav` with
   `pipeline/voice.py beat.txt beat.wav --ref assets/voice/owner_will_ref.wav` (the owner's
   series voice, cloned), then `REFINE=1 npx tsx tools/narrate.ts <topic> --keep`.
   The engine does its own captions, SFX and mix (tools/synth_audio.py, mix_audio.py), so for
   engine episodes skip finish.py and only run qa.py. Check `--sheet` stills before every full
   render. Blender (assets/blender/) is for occasional premium 3D inserts only: Cycles costs
   ~8 s/frame at 540x960.
   Keep files under 50 MB (re-encode with -crf 23 if needed).
6. **Finish:** `python pipeline/finish.py episodes/<slug>/ visuals.mp4 out.mp4 --sfx sfx.json`
   It fails if QA fails. Then `python pipeline/qa.py out.mp4 --frames /tmp/qa` and LOOK at the
   six stills: check characters, text, nothing cut off or overlapping the bottom 20%/top 12%.
   Score it /100 (hook 15, visuals 20, originality 15, story 15, pacing 15, audio 10, share 5,
   brand 5). Under 90 or any factual/technical/copyright problem: fix and re-render.
7. **Publish:** `python pipeline/publish_prep.py out.mp4 <slug>` prints the public URL. Post to
   Instagram, then YouTube, with platform-specific captions. Log each returned id with
   `pipeline/log_post.py post`. A row with media_id `pending` means that platform still needs
   the upload (usually YouTube quota): do those first in every run, then replace the row's id.
   If GitHub Pages is not live, publish_prep falls back to the raw.githubusercontent URL;
   Instagram accepted that URL on 2026-12-06.
8. **Report** to the owner (push notification + `analytics/reports/<date>.md`), readable in two
   minutes: followers/subs and change, progress to 20K and the daily pace needed, what posted
   (with links), best and worst comparable video, one thing learned, tomorrow's change, anything
   that genuinely needs the owner.
9. `git add -A && git commit && git push` (commit trailer: Co-Authored-By: Claude Opus 5.5
   <noreply@anthropic.com>).

Every 7 days add a weekly review to the report: views and follows per video by series, length
and slot; what to stop, keep, try.

## Vote-driven series (premium horror parts, Roommates, Situationship)
Part N+1 depends on the comments on part N, so build it in two layers: one shared body that
does not depend on the vote, plus a short 4-8 s reveal opening for EACH option. When the vote
closes (about 24 h after posting), count comments (case-insensitive; one vote per username;
ties go to the funnier option), splice the winning reveal onto the body, and post. Store
ready parts in `ready/<series>-dayN/` with a `notes.md` saying which file is which.
Post each series in order, never skipping a day you promised in the caption.

## Voice tag format (pipeline/voice.py, Chatterbox Turbo, Michael-style reference)
```
{speed=0.92 vol=0.85} Her last text said... haha. [sigh]
[beat 0.6]
{speed=1.25} She's typing again!
```
Tags: [sigh] [laugh] [chuckle] [gasp] [groan] [sniff] [cough] [clear throat] [shush]. Use at
most one tag per line; listen-check by reading whisper's transcript in captions.words.json:
if a line came out garbled, change the seed in meta.json and rebuild.

## FOCUS (owner, 2026-12-10 07:40 ET): "take out 7 years. Post one more myth or true. But we are honing in on the diner"
- Seven Years is CANCELLED: never post Part 2/3 (ready/premium/part2-seven-years-* stay unposted).
- OUR DINER is the focus series: it gets first claim on every slot, effort and the daily YouTube upload. Don't post filler in its place.
- Myth or True: post #2 (goldfish) on 12-10, then make no more unless the owner asks.
- Premium horror Part 1s (Fourth Plate, Mirror, ...) are not posted as filler; post only if the owner asks.

## DISCONTINUED (owner, 2026-12-16): Our Diner is stopped. Never make or post more Diner episodes. Keep the diner-STYLE engine (engine/diner/) as the house animation look for new videos.
## STYLE (owner, 2026-12-16): the stickman/procedural curiosity Shorts look 'horrible'. Make everything in the diner animation style.
## (archive) OUR DINER: DAILY series (owner, 2026-12-09: "this is an everyday affair")
Viewer-run diner, the replacement for Greg's Country. One episode EVERY day, never skip a day.
- Premise: Grandma left YOU her diner; $50 in the register; rent $1,000. Follow = 1 regular customer,
  like = $1 in the register. Each day: open with "XX% of you said..." + top comment on screen, one
  simple choice about running the diner (menu, prices, hiring, fixing things, getting found), no villains
  or side plots, end on a 1-or-2 vote + a re-hook that raises the stakes (Day 1 ended: landlord now
  wants the rent by FRIDAY, sign flipped 7 DAYS -> 5 DAYS).
- Story formula (owner reference video, 2026-12-09): stakes (character to root for + something at risk +
  urgency) -> big question -> HEAD FAKE (set up A, snap to B) -> RE-HOOK at the very end.
- Look/pipeline: engine/diner/ (README there). Voice: owner's ElevenLabs VO, retime with
  fit_to_vo; music really subtle and matching the beats.
- Day 1 posted 2026-12-09 ~21:15 ET (IG 18117355859151022; YouTube pending for the catch-up).
  Vote: 1 = Grandma's secret burger, 2 = fix the neon sign. Day 2 due 2026-12-10.
- ONE VIDEO, COMBINED ENGAGEMENT (owner, 2026-12-10: "combine the engagements for yt and ig instead of creating
  2 videos for each"): Instagram + YouTube are one audience. Votes = IG + YT comments in one tally (one vote per
  username, ties -> funnier option); register = $50 + IG likes + YT likes on the previous days; customers = follows
  from both. Make ONE version per day (the winner only), never a reveal per option. Count the combined vote in the
  morning run (~24 h after the last day posted), then write the ONE script (winning opener + body + new vote +
  re-hook) and send it to the owner; build and post as soon as the VO arrives. The same file goes to IG and YouTube.
  Retired 12-10: preparing and recording a reveal for each option.
- SCRIPT NUMBER CHECK (owner 12-10, after a script went out still saying "$50"): before sending ANY diner script,
  check every number and state line against the real, current, combined IG+YT data: register = $50 + all likes,
  customers = new follows, days left, prices, % of the vote. Never repeat Day 1's starting numbers. Use phrasing that
  stays true as numbers grow ("over two hundred dollars") and put the exact figures on screen at build time. Check
  continuity with every earlier day (e.g. "one customer" vs. the real follower count). The owner pays ElevenLabs
  credits for every re-record, so a wrong line costs him money.

## DISCONTINUED (owner, 2026-12-09): Greg's Country is cancelled. Never make or post Greg again (Day 6 in ready/ stays unposted).
## (archive) Greg's Country direction (owner, 2026-12-07)
Greg's Country must feel like a real country GROWING, bigger every episode. No more random side plots
(casinos, villains, jails for their own sake). Every episode = one real-world nation problem + a vote on
how to solve it + visible growth on screen (new buildings stay in every later episode).
Season roadmap (adapt to votes, keep the order roughly):
1. Housing crisis: 199 citizens, 1 house, tents -> apartment tower vs 10 small houses (Day 5).
2. The FLAG: viewers comment colours; the most-requested colours become the flag; raise it.
3. Water: the lake is dirty / runs low -> well vs water tower.  4. Food: farm vs fishing docks.
5. Power: night falls, no electricity -> solar panels vs a coal plant (pollution trade-off).
6. Roads + traffic (the taxi driver from Day 5 gets stuck) -> roads vs a train.
7. School and hospital (kids and a sick citizen) -> which first.  8. Taxes: who pays for it all.
9. Borders + expansion: buy land / new district / island across the lake; a neighbour country appears.
10. Weather disaster (storm/flood) tests what was built; elections; a national holiday; landmarks.
Keep: citizens = real followers (IG + YT), treasury grows with likes, viewers' job requests become
characters, end on a 1-or-2 vote + one cheap comment ask (flag colours, name the street, etc.).

## TEST-AND-SCALE MODE (owner, 2026-12-07): find what blows up, then lock in
The owner wants 3 posts/day and constant testing of new niches, styles and formats until something takes off.
You are authorised to invent ideas yourself and to install any free tool the idea needs (3D renderers,
Remotion/three.js, Blender, fonts, packages). Never spend money or sign up for paid services without asking.
- Portfolio (keep 4-6 formats live): PREMIUM first-person psychological horror "PART 1/2" stories (ready/premium/, the new anchor) | Unknown Number horror POV (horror/) |
  "In this town / in this country, ___" rule stories | Roommates / Situationship clay | share-bait one-shots |
  fresh experiments (new niches, new visual styles, POV, satisfying, mystery, "what would you do").
- Every format gets 2-3 shots before judging. Judge at 24 h on Instagram views (and YouTube when uploaded):
  KILL: two posts under ~1,000 views in 24 h.  WATCH: 1k-10k.  SCALE: any post over ~10k views ->
  make 2-3 follow-ups in that exact format immediately and give it a daily slot.
- Log every test in content/tests.md: date, format, hook, 24 h views, likes, comments, shares, saves,
  follows if known, verdict. Read it before choosing what to make.
- Ideas you invent must still follow the honesty rules: original, no copyrighted characters, no fake facts.
- Hook rule for every video: something moving + the stakes in the first 2 seconds; first-person "you" or a
  strange rule tends to win; end on a 1-or-2 choice or a "send this to..." ask.
- YouTube: Windsor allows 1 upload/day. Priority for that slot: the best performer of the last 48 h, else
  the newest premium horror part. Every other YouTube-worthy video: log media_id "owner-manual-needed" and list it in the report
  with its file link + title so the owner can upload it from his phone.
- TikTok: connected (tiktok_organic, account _000ibFOLksYp1GSTrlhl9I-N7fTDniS4o5O) but AUTO-POSTING DOES NOT WORK:
  TikTok only pulls videos from domains verified for Windsor's app and refused raw.githubusercontent.com
  (tested 2026-12-07). Do not retry. List every new video in the report under "Post these to TikTok yourself"
  (file link + ready-to-paste caption). TikTok stats/comments can still be read via tiktok_organic.

## Content direction (from the 2026-12-06 audit)
- Greg's Country was DISCONTINUED 2026-12-09 (low views). The anchor is now the premium first-person
  psychological horror PART series; post a Part 2 the day after its Part 1 (vote decides).
- Clay series on trial: Roommates (who's wrong?), Situationship (pick the text he sends).
- Single explainers (toothpaste, sneeze) had the lowest skip rates: good for experiments.
- The account mixes too many formats; favour 1-2 series so a follow has a clear promise.
- Shares and saves are very low: end videos on a choice people want to send to a friend.
- Start at 1 video/day. After 3 clean days go to 2, then 3 if QA scores stay >= 90.

## PICTURE-PERFECT + RETENTION STANDARD (owner, 2026-12-07) - applies to EVERY render, overrides lower bars above
The owner wants renders that look polished and professional, and the first 3 seconds must grab people and make
them want to finish. A video that fails any check below is NOT posted: fix and re-render (skip the slot rather
than post something sloppy, and say so in the report).

Visual checklist (check on --sheet stills BEFORE the full render, and on qa.py stills AFTER):
- Every frame composed on purpose: subject centred or on thirds, nothing cut off, nothing overlapping faces,
  text inside the safe area (not in the bottom 20% / top 12%), no stray or clipped shapes, no empty dead frames.
- Lighting/colour: one consistent palette per episode, clear contrast between subject and background,
  no muddy or flat-black frames (horror may be dark but the subject must read in one glance on a phone).
- Motion: something moves in EVERY shot (camera push, parallax, character action); ease in/out, no jerky
  jumps, no frozen stills longer than 1.5 s.
- Text: big, bold, short (max ~6 words on screen), readable at phone size, captions synced to the voice.
- Audio: voice clear over music, no clipped words or garbled TTS (check captions.words.json), SFX hit on the
  action, loudness passes qa.py.
- Look at ALL qa stills plus at least 12 evenly spaced frames; if any frame would look amateur in a
  screenshot, fix it.

Retention checklist (first 3 seconds decide everything):
- Frame 1 is already mid-action: no title cards, logos, fade-ins, greetings, or "did you know".
- 0-1 s: strong visual (something moving toward camera, a shock, a zoom punch) + a sound hit.
- 1-3 s: the stakes or a curiosity gap in one short line ("Every light just went out... then my phone buzzed").
- Open a loop early that only closes at the end; add a new beat/visual change every 2-3 s; cut every pause.
- Payoff or twist in the last 3 s, then the 1-or-2 choice so viewers comment and rewatch.
- Score /100 with hook weighted x2 (hook 30, visuals 20, story 15, pacing 15, audio 10, originality 5,
  share 5). Post only at >= 92 with hook >= 27/30. Write the score and the frame-by-frame notes into the
  episode/test notes.md.
- Rewatch test: describe in one sentence why someone would watch to the end. If you can't, rewrite.

## QUALITY UPGRADE (owner, 2026-12-08): the animation is not up to par - raise it for free
The code-drawn SVG clay engine and toon Remotion scenes have hit their ceiling (horror openers lose ~50% in 3 s).
Free path to a premium look (no paid tools without asking):
- Real 3D assets instead of code-drawn shapes: CC0 packs only (Quaternius rigged + animated characters,
  Kenney and Poly Pizza CC0 environments/props). Log every asset's source URL + licence in assets/LICENSES.md.
- Render in Blender Cycles (bpy is installed; assets/blender/): soft area lights + rim light, real materials,
  depth of field, smooth camera moves, denoiser on. ~8 s/frame at 540x960 on 2 CPUs: render overnight,
  keep premium pieces 15-25 s, or render key shots in Cycles and composite them in Remotion with captions/UI.
- Simpler formats that look clean with what we have (text-message stories, quiz/"myth or true", motion
  graphics) are fine for daily tests; avoid busy cheap-looking clay/3D scenes.
- Judge the premium look against the old one at 24 h (views + 3-second skip rate). If it wins, move the
  winning series to the new pipeline.
- Higgsfield (AI video) would be a bigger jump but costs money: only if the owner approves a plan.

## PREMIUM 3D PIPELINE (built 2026-12-08) - first-person horror "PART 1" stories
Owner reference: @paralisisaldormir (747K, first-person 3D horror, "PARTE 1/2/3" titles, 744K-2.2M views).
- Assets: `bash assets/blender/fetch_assets.sh` (CC0 Quaternius: UAL1 animated mannequin with 120 clips,
  house interior / street / buildings / animals packs) -> ~/.suppose/cc0. Licences: assets/LICENSES.md.
- Toolkit: assets/blender/prem.py (characters + NLA clips, CC0 props, lights, cameras, Cycles settings).
  Scenes: assets/blender/scenes/s_*.py  (`python s_x.py -- <episode_dir> <frames_dir> [--preview]`).
  Always run --preview (4-6 stills) and LOOK before the full render. Renders every 2nd frame at 432x768,
  8 samples + OIDN (~8-12 s/frame on 2 CPUs; a 16 s video ~45 min).
- Audio: pipeline/voice.py + captions.py + music.py bed (build_audio.py's lipsync step fails without
  rhubarb; not needed for 3D). SFX: pipeline/horror_sfx.py synthesizes knock/creak/heartbeat/hit/drone/...
- Text: episodes/<slug>/extras.json -> `python pipeline/recap.py episodes/<slug>` fixes Whisper words and adds
  big titles ("PART 1" + story name for 3 s, then the 1/2 choice). Then
  `bash assets/blender/finish_premium.sh episodes/<slug> <frames_dir> out.mp4` (interpolate, mix, burn, QA,
  12-frame sheet in episodes/<slug>/sheet.jpg - look at it).
- Series rule: each story gets a Part 2 decided by the 1/2 vote, same set + same look.
- FACES (owner 2026-12-08: "at least add a face"): use `P.human(name, "male"|"female", hair=[...], outfit={...}, hair_color=...)`
  (Quaternius Universal Base Characters, CC0, same skeleton as the UAL clips, real faces/eyes/hair; clothes are
  painted on by height in prem._dress). Faceless mannequins only for a deliberately faceless "thing".
  Scenes switch with FACES=1 (s_seven.py done; add the same switch to every scene). Hair: Hair_SimpleParted,
  Hair_Buzzed, Hair_Long, Hair_Buns, Hair_BuzzedFemale, Hair_Beard + Eyebrows_Regular/Female.

## YouTube skills (pedrambuilds/youtube-agent-skill, MIT, copied to tools/yt-skills/)
Before every YouTube post: titles through `python3 -I tools/yt-skills/yt-title/titlecheck.py check titles.txt`
(pick from its 30 formulas: "What Happens When X", "Why X", "X, Explained Simply", "Every X, Ranked");
long-form descriptions through `yt-seo/seocheck.py description` (search phrase in the first 150 chars,
chapters from 0:00, 3 hashtags) and `seocheck.py tags`; scripts and captions through `yt-human/humanizer.py`.
Before writing ANY script (Short, diner day or long-form) read analytics/retention-notes.md and avoid every listed drop.
Long-forms get a hook from yt-hook's three openings (result / problem / moment first).
