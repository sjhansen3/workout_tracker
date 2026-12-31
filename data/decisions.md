# Decisions

## 2026-10-25
- Plan starts Mon 26 Oct. Four phases to race day, under 5 h/week in phase 1. Steve: "for now this is about getting fit and having goals and sub goals."
- Winter block is balanced strength and endurance, not strength-first. Steve's choice.
- No swimming until pool access in spring. Steve's constraint.
- Runs go outside when dry; treadmill when wet. Steve: "I can run in cold but wet kinda sucks."
- Bike sessions depend on the KICKR being set up (generation, cassette, axle unconfirmed). Until then, Wednesday's bike becomes a second easy run.
- Architecture: this repo is the head coach; Runna/Fitbod/TrainerRoad run workouts; Strava is the only read-back; weather from Open-Meteo; daily brief via ntfy; site on GitHub Pages; two crons (daily brief, Sunday review).

## 2026-10-26
- Site publishes from `docs/`, not `site/`: GitHub Pages can only serve a branch's root or `/docs`. No plan change.
- Crons hold 6:00 / Sun 18:00 Chicago through the November clock change (each fires at both UTC hours; a gate keeps the right one). No plan change.
- Weather check, first live run: Tue and Sat runs stay outside (dry, 50s–60s°F). No change to the week.
- ntfy and Google Calendar do different jobs; no duplication. ntfy is the one morning nudge, with buttons to the week and to the coach chat. Steve: "calendar is just a different thing." The calendar shows the plan and carries no reminders.
- The coach can read Steve's Runna, personal and work calendars in chat sessions (Google Calendar connector). Crons can't yet; that needs a service account.
- Morning brief comes from the site itself (installed as "Training", own icon) instead of ntfy. Steve wanted it to look cooler and not come from ntfy. iOS web push can't show buttons, so tapping opens the week, which has an "Ask the coach" link.
- Steve ran the Chicago Marathon (11 Oct) and hasn't run since. Week one stays as written: easy volume is the right restart two weeks out. Runna's Tue progression run and next week's repeats are too much for phase 1; Steve to switch Runna to easy runs on Tue/Sat.
- Secrets go straight from Steve's computer into GitHub via `scripts/setup_secrets.py`, never through chat. Steve: "isnt that safer?" The keys pasted in chat today are retired: a new notification keypair, and a regenerated Strava client secret.
- 2026-10-26 (auto, Runna owns run days): Sat run dropped: not in Runna.
- 2026-10-26 (auto, Runna owns run days): Fitbod full body moved Mon→Sat for Runna's run.
- 2026-10-26 (auto, Runna owns run days): Mon run added from Runna: "3mi Easy Run", 30 min.
- 2026-10-26 (auto, Runna owns run days): Tue run now Runna's "4.5mi Progressive Long Run", 45 min.
- Runna owns run days; the repo follows Runna's calendar and moves strength/bike around it. Steve: "this is the sorta thing thats unhelpful to do. its systems fighting each other." Replaces the manual "set Runna's training days" step from the handoff. Wednesday's no-KICKR fallback is now a day off instead of an extra run, since runs come from Runna.
- Runna dropped. Steve: "the issue is you need to be able to schedule things. honestly I am tempted to dump runna." Phase 1 runs are easy and unstructured, recorded on the watch. Week restored to the coach's plan: Fitbod tonight, easy 30 Tue, easy 45 Sat. Rule from now on: any app we use takes its schedule from the repo.
- Bike tooling deferred to a mid-December checkpoint. Phase 1 rides are a single easy 45 min a week and need no app to run them. Steve: "holy complexity."
- Page redesigned like Runna's Today view (week strip with sport-colour dots, today's card with a colour bar, week overview). Steve: "i really like this bar with color coding."
- "Ask the coach" opens one standing Claude Code session ("Coach") on this repo, not a blank chat. Steve: "just opens claude app - not any conversation with any history or context."
- The home page gets a "From the coach" card (data/coach.md): the coach's own words on what's going on and why, rewritten whenever something changes. Steve: "we are missing a connection to the coach - leave it pretty wide open since we are going pretty ai first."
- Weekly AI review: a Claude Code routine ("Coach: Sunday review", Sun 18:45 Chicago) wakes the Coach session after the Strava sync. It decides, writes next week, rewrites the coach note and pushes, without asking or messaging. No AI runs mid-week. Steve: "idk if we want smart ai running in a loop without me in it because that becomes a nag."
- Apple Health Shortcut shelved. Steve: "we already have strava... what new info is here that strava doesnt have?" It only adds recovery (sleep/RHR/HRV), which matters little while phase 1 is all easy work. The receiver stays in the repo, dormant (no data = no recovery line). Revisit in spring if intensity makes recovery worth tracking. "I'm wrecked" in chat is the recovery signal for now.
- Check-in: week one load is about right (Steve). No days off-limits; the Tuesday "Trainer" calendar event is from an old trainer. Race is probably 70.3 Wisconsin, 11 Sep 2027, not registered yet. Steve has "something minor" to protect; details pending.
- Back/legs: Steve: "if I over work legs I get tight legs or back. But it's not too bad." Fitbod days carry a note to keep legs moderate and drop leg work if things tighten. Regular massage with Nicole to be added once her timing is known.
- Getting to know Steve: two young kids, works from home, trains mostly after 8pm bedtime; sleep and family plans are the usual blockers. Weekday sessions stay 45 min or less; a short-sleep day gets swapped, not made up. Strong swimmer (HS varsity), so swim stays maintenance and the bike gets the extra time once it's set up.
- Daily push moves 6am → 9am. Steve: "Later morning". Runs in the dark are fine with lights, so the weather rule is wet-only (which is what the script already did). Weekend long sessions go in the nap-time/midday window.
- How Steve wants to be coached: "be kind to myself instead of hard ass." Deciding what/where is the hard part and over-tracking backfires, so the coach decides and keeps numbers out of the way. Long sessions midday (check calendar), routine 30-min ones at night. Added to COACH.md.
- Wed 28 Oct: bike → off. KICKR isn't set up; no make-up. Steve has no watch: runs are recorded with the Strava app on his phone for now. Apple Health Shortcut stays shelved: without a wearable there's no resting HR or HRV to send, and Steve wants less tracking.
- Mon/Tue swap: easy 30 run today, Fitbod tomorrow. Steve wanted to run today; dry and 50s–60s°F. Sauna after: "It's such a nice reward." Fitbod Tue/Thu around Wed off keeps heavy legs away from Saturday's run.
- Mon run done, 30 min easy. Steve: "Legs felt heavy at the end. Feels good to be in groove though." Tue Fitbod goes light on legs (upper body and core) so Saturday's 45 starts fresh.
- Strength app: Fitbod → Hevy. Steve: "What I need out of this app is the ability to show me sets and do timing." Hevy has a public API, so the coach writes exercises/sets/reps/weights into a routine and reads back what was lifted; Fitbod has no API. Thu 29 Oct is the first Hevy session once HEVY_API_KEY is set (scripts/setup_secrets.py hevy); Fitbod Push Day as the fallback. Today (Tue) stays Fitbod Pull Day.
- Hevy is live. Key tested, first routine created from data/hevy/2026-10-29.json via the `hevy` workflow (routine ec8dc5c6). Thursday: goblet squat, one-arm row, dumbbell bench, glute bridge, shoulder press, plank, dead bug; weights left blank so Steve calibrates, coach sets them from the second session on.
- Thursday rebuilt as three supersets plus a core finisher, ~35 min. Steve: "I usually can get more done faster if we super set (but dont overdo that)." Standing rule: 2–3 pairs a session, never the whole thing.
- Strength written into PLAN.md across the phases: phase 1 is 2 × full body (A/B alternating, supersets, ~35–45 min, legs moderate, +5/+10 lb when the top of the range is easy, 4th week lighter); phase 2 1–2 ×; phases 3–4 1 × light. Steve: "we should do the whole weeks plan within the overall plan." Thursday is session A; next week adds B.
- Home gym confirmed: adjustable bench, two adjustable dumbbells, stability ball. Thursday's notes now use the bench. Coach rule added to COACH.md: ask two or three questions when something is unknown; Sunday review ends with a question. Steve: "remember to have the coach ask me questions."
- Home gym: also a Bowflex adjustable barbell set. Session B gets the hinge (RDL) and hip thrust with it. Buy: resistance bands with a door anchor. Skip: doorway pull-up bar (the doorway is bad), kettlebell (until the dumbbells top out), rack.
- Steve ordered a 57" wall-mounted pull-up bar, due Fri 30 Oct. Session B (next week) gets pull-ups or band-assisted pull-ups once it's up.
- Steve bought loop bands. Session B: band-assisted pull-ups and band rows off the bar. Steve: "I love those."
- Strength style settled: no loaded back squats ("scared of" them), nothing bro-style; trainer-style functional work, dumbbells, bar, bands, ball. Aim is durability plus stress relief, not numbers. Steve: "it helps so much with stress... im into it now."
- Correction: back squats are not off the table, they're a destination. Steve: "im okay working up to more and more things - just need to get there." Progression written into PROFILE.md.
- Steve: 180 lb, 5'11", wants body goals. Recorded; the goal itself to be set with him (leaner, stronger, a number, or how he feels).
- Body goal: ~170 lb by April, consistency not dieting, no calorie counting, weigh-in at most weekly. Steve: "i do want to loose weight. but managing life feeling, stress and building strength to prevent injury is key." Priorities in that order: feel, stress, injury-proof, then the scale.
- Weekly template set by the coach (Steve didn't pick): strength Mon + Thu, runs Tue + Sat, bike Wed when live. He can override any week.
- Intake, rest of it: no surgeries; left shoulder overuse history, better with lifting; teeth clenching and desk posture; weak breakfast, big dinners and seconds; a drink every other night, no issue. Programme: pull-biased (2 pulls per push), mobility for chest/hip flexors, shoulder-friendly pressing (neutral grip, no behind-the-neck anything). Food lever, one only: a real breakfast with protein, so dinner isn't the catch-up meal.
- PLAN.md and the coach note updated with the intake: Session B defined around the bar, bands and bench; pull-biased, neutral-grip rules; body target and the breakfast lever.
- Tue 27 Oct: Fitbod → Hevy too, since the key is live. "Tue 27 Oct · Upper body": incline press + band row, light RDL + pull-aparts, lateral raise + side plank, bird dog. Legs rest after Monday's run. Steve: "the website still links to fitbod." Fitbod is retired.
- Hevy routines are two standing ones, "Session A · Full body" and "Session B · Upper + hinge", updated in place each week (routine_id in data/hevy/A.json, B.json). The dated ones were renamed, not duplicated. Steve: "naming them with the date, thats gunna get old fast."
- Clarified: A and B are stable names, not stable content. Exercises rotate every 3–4 weeks, weights move weekly, and more routines are fine when useful. Steve: "idk if i want every week to be exactly the same."
- 28 Oct evening: the effort-target push to Session B was overwritten by the app (Steve edited set 1 to 15 reps during the session; Hevy wrote its copy back). Rule: push in the morning, verify with `show`. Re-push both routines Wed morning.
- Correction: no Bowflex barbell; Steve has two SelectTech 552 dumbbells (5–52.5 lb) plus light neoprene ones. The hinge in Session B is a dumbbell RDL. Goblet squats top out at 52.5 lb; a kettlebell or a bar comes up when that's easy.
- One-sided moves (side plank, bird dog, dead bug, one-arm row) now get one Hevy set per side, alternating L/R, so both sides are logged. Steve: "your side planks don't really account for tracking both sides." Lands with the morning re-push.
- Tue 27 Oct Session B done, felt good. Steve: "a lot of things felt very PT... unsure if we should work towards more heavy weights over time?" Plan: weeks 1–2 3×10 calibrate, weeks 3–5 3×8 heavier, weeks 6–9 4×6 on the big four; PT work becomes a 5-min finisher. Written into PLAN.md.
- Wed 28 Oct: rest day holds; massage with Nicole 4pm; Luca up at 3am. Shoulders really sore from Tuesday (8 lb lateral raises): B's lateral raise set to 5 lb; A's press note says go light if still sore. Luca (1) added to profile.
- First Hevy read-back (Tue B, 28 min): incline 25/30/35 lb (15/12/8), band row 15/14/12, RDL 30/35 (8/8), pull-aparts 15/18/18, lateral raise 5/8 (18/12/8), side plank 43/33/26 s. Next B: incline 30, RDL 35 for 3×10, side plank 30 s/side, raises 5. Session A starting guesses: goblet 35, row 30, bench 35, press 20. A stray 6-min duplicate workout (1 set) is in Hevy; Steve deletes it in the app.

## 2026-11-01 (Sunday review, automatic)
- Week one: Mon run done (Strava 67 min), Tue Session B done, Thu Session A done (Hevy: goblet 35 for 12/12/10, row 30, bench 35, press 20, plank 35 s), Sat run skipped (no Strava activity). 3 of 4. Strava sync ran at 18:00.
- Decision: stay the course. Week two is the same template (run Mon, B Tue, A Thu, run Sat); the gym goes one notch up where every set was clean: goblet 40, row 35, bench 40, press 22.5, plank 40 s. B holds its weights, RDL to 3 sets, band pull-ups added (bar arrived Fri 30 Oct). Still 3×10; the 3×8 block starts week three per PLAN.md.
- Weather: Tue/Wed wet, so the runs sit on Mon and Sat (both dry). Monday run 30 → 35 min. Calendar next week is clear after 8pm every night.
- Hevy pull also shows a stray 6-min duplicate on 28 Oct; Steve deletes it in the app.
- Sat 31 Oct run skipped: Luca didn't sleep, Halloween, napped. Steve: "Weekends are tough. I should have done the run on Friday. Good future learning." Template change: second run moves to Friday, Saturday becomes a backup day. This week: Fri 6 Nov easy 45, Sat off/backup.
- Runs now prescribed in miles (Steve: "Can you put distance in the run instead of time?"). Mon 3.5 mi, Fri 4.5 mi, easy pace. Minutes kept as the estimate for weekly totals.
- Steve: "I feel like I can do a 6mi in there? ... Too much too soon after marathon? Focus on weights?" Decision: Fri 5 mi this week, 6 mi next Friday. Aerobically he can do 6 now; the limit is legs and tendons 4 weeks after Chicago with one run back, and the gym went up this week too. Weights stay the priority this block; runs build ~1 mi a week to the 15 mi/week sub-goal.
- Mon/Tue swap: Session B tonight, easy 3.5 mi Tuesday. Steve asked. Tuesday is ~70% rain, so treadmill by default. RDLs light tonight since a run follows.

## 2026-11-08 (Sunday review, automatic)
- The scheduled Strava sync didn't fire tonight (first Sunday after the clock change); the coach ran sunday.yml by hand at 00:50 UTC and it succeeded.
- Week two: Mon Session B done (Hevy: incline 30 10/10/10, RDL 35 10/8/10, raises 5 for 12s, side plank 36–39 s); Tue run done (treadmill, Strava 62 min); Thu Session A skipped (nothing in Hevy); Fri run done (5 mi, Strava 47 min). 3 of 4.
- Calendar: SF trip Mon 9 – Fri 13 Nov (flight out Mon 8:05am, back Fri 5:05pm), dinners Tue and Wed. Decision: ease off for travel. Three sessions: Tue easy 3.5 mi in SF (morning), Thu Session A at the hotel gym (bodyweight fallback), Sat easy 5 mi. Saturday is allowed this once because Friday is a travel day.
- Gym holds: B was clean but A wasn't done, so no weight changes and no Hevy push this week. The 3×8 block starts the week of 16 Nov.
- Saturday stays 5 mi (6 deferred one week) because of travel load.
- Calendar shows "Massage" Tue 10 Nov 1pm, while Steve is in SF; flagged in the coach note.

## 2026-11-15 (Sunday review, automatic)
- The scheduled Strava sync didn't run again (none at 23:00 or 00:00 UTC). The coach dispatched it by hand at 00:46 UTC; it succeeded. Fix: the Sunday sync now runs at 17:23 Chicago (off the top of the hour, an hour before the review), and COACH.md tells the review to dispatch it itself if it's missing.
- SF week: 0 of 3. No Strava activities, nothing in Hevy. Tue run, Thu hotel session and Sat run marked skipped.
- Decision: ease off. Re-entry week, which also counts as this cycle's lighter fourth week: easy 3 mi Mon, Session A Wed (same weights, 2 sets OK), easy 4 mi Fri. Tue off (Theo's appointment, massage 1:30, family call 6pm); weekend off (Theo's soccer Sat 9am, birthday party Sun 10am). Runs drop back from 5 to 3–4 mi after a week off. No Hevy changes; the 3×8 block starts after a normal week back.
- Calendar shows two "Massage" events Tue 17 Nov (1:30 and 3:30); flagged in the coach note.
- Tue 17 Nov: rest day → long easy zone 2, 60–75 min, after the massage. Steve: "I've been not feeling great, kinda \"depressed\" I think I need a long zone 2 today." Mood comes first; this is the right kind of session for it. Friday stays easy 4 mi, optional if today runs long.
- Tue 17 Nov: Steve ran early instead of after the massage. Early runs sometimes upset his digestion; noted in PROFILE.md, runs default to midday or later. He wanted more for his mood before the massage: a 30–40 min walk outside at noon, no weights (Session A is tomorrow).
- Thu 19 Nov: Steve did an intense beach dry-land session with his brother (burpees etc.), unplanned. Logged as a strength session done. Nothing to change this weekend; the Sunday review reads it in.

## 2026-11-22 (Sunday review, automatic)
- The scheduled Strava sync didn't fire again, even at the new 17:23 slot (no run at all in Actions, while the daily brief's schedule runs fine). Dispatched by hand at 00:46 UTC; it succeeded. If it misses next week too, move the Strava sync into daily.yml on Sundays instead of relying on sunday.yml's schedule.
- Re-entry week: Tue long easy run done (Strava 40 min, morning) and Thu beach dry-land with his brother (unplanned, intense). Mon run, Wed Session A and Fri run skipped. Nothing in Hevy for three weeks.
- Context: Steve said on Tue he's been feeling low ("kinda depressed"). Mood comes first.
- Decision: hold, keep the bar low over Thanksgiving. Three sessions: easy 3 mi Mon (dry, after lunch per the digestion note), Session A Tue night with an explicit short version (first two pairs, ~20 min), easy 4 mi Fri on the treadmill (rain). Thu Thanksgiving off. The 3×8 block waits until he's had a normal week of lifting.
- Tue 24 Nov: Steve doing Session A tonight. Weights reset to his last lifted (goblet 35, row 30, bench 35, press 20, plank 35 s) after three weeks without lifting; the planned bumps never happened. KICKR is out and being set up, expected ready next week, so the Sunday review can add the first easy spin.

## 2026-11-29 (Sunday review, automatic)
- The Sunday sync ran late again last week (02:54 and 03:45 UTC, after the review); dispatched by hand at 00:45 UTC tonight. The review keeps dispatching it itself.
- Thanksgiving week: Tue Session A done, short version (20 min: goblet 35, row 30, bench 35 all 3×10, glute bridge 15s). Mon and Fri runs skipped. 1 of 3.
- Decision: hold, low bar, build on what's sticking (short lifting sessions). Week: easy 3 mi Mon, Session B Tue (short version OK, same weights, a month since last B), first easy 30-min KICKR spin Wed if it's ready (Steve said it should be), Thu off (holiday social hold 6–9pm), Fri off (Andersons arrive, rain), optional easy 3 mi Sat, Sun off. No weight changes; A's weights were clean at 35/30/35 but only one session in four weeks.
- Phase 1 checkpoint (mid-December) is near: KICKR up, then an FTP test and the bike-app decision once riding is routine.

## 2026-12-06 (Sunday review, automatic)
- Sunday sync dispatched by hand again (gh api now; the GitHub MCP tools are retired). Strava: no new activities. Hevy: nothing in the last 8 days.
- Week of 30 Nov: 0 of 4 (Andersons in town Fri–Mon; holiday social Thu). All planned sessions marked skipped.
- Pattern since 9 Nov: 0, 2, 1, 0 sessions a week. The phase 1 sub-goal (10 straight weeks of 4+) is out of reach. Decision: ease off and reset the floor to 3 short sessions a week through December, short versions count; no progression until 3 weeks in a row hit the floor.
- Week of 7 Dec: easy 3 mi Mon (dry, after lunch), short Session A Tue evening (after the 1pm massage), first KICKR spin Wed if it's set up, Thu–Sun off for Paul's visit (a walk or run with him counts).
- Mid-December checkpoint (bike app, FTP) waits until the KICKR has been ridden.
- 10 Dec: KICKR connected and working; Steve has done several Zwift rides. Bought a Garmin fenix 9 Pro Solar and an HR strap. The mid-December bike checkpoint is now live: proposed intervals.icu as the coach's calendar (API the coach can write to, syncs to the Garmin and Zwift), pending Steve's yes.
- Bike decision (mid-December checkpoint): no intervals.icu, no TrainerRoad. Rides in Zwift on the KICKR, scheduled on the week card; the coach reads results back from Strava and never writes into an app. Steve: "I feel like we can just schedule rides. I don't need you to write. Only read."

## 2026-12-13 (Sunday review, automatic)
- Sync dispatched by hand (scheduled run still unreliable). Strava: Mon 7 Dec run 75 min, Sun 13 Dec run 36 min (unplanned, added by the new sync). Garmin → Strava is now live. Hevy: Thu 10 Dec Session B short (incline 30 3×10, band pull-ups 3×6, first pull-ups). Steve reported several Zwift rides (Wed) and a 6 mi run Sat 12 Dec; neither is in Strava (Zwift not linked yet). Note: the Sun 36-min run may be the same run Steve called Saturday's 6 mi; logged both, flagged here.
- Week: about 5 sessions with Paul visiting. First week at or above the 3-session floor (1 of 3 needed before progressing).
- Decision: stay the course, one notch more structure. Four sessions: easy 4 mi Mon, Session A Tue evening, Zwift easy 45 Wed, Session B Thu (snow, indoors), optional easy 5 mi Sat (Zwift if icy). Weights unchanged; band pull-ups 3×7. No Hevy push needed (A and B already hold the right weights).
- Phase 1 ends 31 Dec; Zwift ramp test for FTP planned after Christmas to start the January bike block.
- Mon 14 Dec: Steve asked for a threshold test and an upper body workout today. Zwift ramp test (FTP) on the KICKR, then a new standing Hevy routine "Upper body" (incline press + band row, band lat pulldown + shoulder press, pull-aparts + lateral raise; two pulls per push; pull-up bar still not up). Monday's easy run moves to Saturday. Phase 1 had no intensity; a ramp test is a short, one-off exception Steve chose, and it sets the January bike block. Also: some activities aren't syncing; debugging with Steve.
- Ramp test 14 Dec (Zwift, KICKR): best 1-min power 256 W, so FTP ≈ 192 W (75% rule, the same one Zwift uses); max HR 176. Zone 2 ≈ 105–145 W. The sync now reads ride power and HR from Strava, so the coach can see these numbers directly.

## 2026-12-20 (Sunday review, automatic)
- Sync dispatched by hand. Strava: Mon ramp test (FTP ≈ 192 W) + Upper body (Hevy: incline 30, band row 15, press 20, raises 5, pull-aparts); Tue Zwift 4min Threshold Pulls 64 min; Wed At/Overs 20 min; Thu 8/6/4 Threshold 60 min; Sat Endurance Ascent 45 min; Sun Knife-edge 20 min. About 4.5 h of riding, 7 sessions. Sessions A/B and the Sat run skipped (rode instead).
- Concern: 4 hard interval rides in 6 days, in a phase planned with no intensity. Steve is clearly motivated by Zwift workouts; don't take that away. Decision: progress volume, cap intensity. Rule from here: at most 2 hard rides a week, other rides easy at 105–145 W (zone 2 on FTP 192). Keep 1–2 lifts and 1 run a week.
- Christmas week: Mon easy run 4 mi (dry); Tue Zwift workout of choice, hard OK (rain); Wed Session A; Thu Christmas Eve easy spin optional; Fri Christmas off; Sat second hard ride optional; Sun Upper body optional.
- Fixed the sync: the "ramp-test FTP" estimate now prints only for ramp tests (it was printing for every ride, which was meaningless).
- Phase 2 (bike block) starts 1 Jan; it's half-started already.
- 26 Dec: weight tracking starts at 191.6 lb (up from 180 reported in October). Steve: "I wanna do this in a statistically relevant and healthy way." Daily weigh-ins under the same conditions, judged only by a smoothed trend (EWMA α=0.1) and a 14-day weekly rate. Target 0.5–1 lb/week; goal revised from 170 by April (too fast from 191.6) to about 180 by April, 175 by race season.
- 26 Dec: Steve open to 1–2 weeks of calorie counting to calibrate, and leaning to Function Health (has One Medical). Advice: ask One Medical for a targeted panel first (lipids + ApoB, Lp(a) once, A1c, CMP, CBC, ferritin/iron, TSH, vitamin D given the November low mood); if he does Function, review results with a One Medical clinician before acting on any flag. Calorie counting proposed for 5–18 Jan, pending his yes.

## 2026-12-27 (Sunday review, automatic)
- Sync dispatched by hand. Strava: runs Mon 60 min, Tue 63 min, Sun 66 min; Zwift Thu Academy aerobic 41 min (easy, HR 117), Sat 2x15 FTP Intervals 56 min (the one hard ride). Hevy: nothing; Sessions A and Upper body skipped, so no lifting since 14 Dec. Tue's Zwift workout skipped (ran instead).
- Phase 1 close-out: 10 weeks of 4+ sessions, missed. KICKR set up and FTP done (192 W), hit. 15 easy miles a week, roughly hit this week (3 hours of running).
- Decision: progress into phase 2 on the bike, hold running, restore lifting. Running jumped from ~1 to 3 hour-long runs in a week, so running time holds and grows no more than ~10% a week. Week: Session A Mon, Zwift hard Tue, easy run 45 Wed, Zwift easy 60 Thu, New Year's Day off, long easy run 65 Sat, Upper body Sun.
- PLAN.md phase 2 rewritten for Zwift (TrainerRoad dropped 10 Dec).
- Weight: one weigh-in logged (191.6, 26 Dec); no trend yet.
- Wed 30 Dec: Steve feels "pretty shit, headache and such". Today off; Thu optional easy 30 on Zwift only if he wakes up normal; rest if fever, aches or chest symptoms. Nothing made up. Saturday's long run decided Friday.
- Thu 31 Dec: feeling better; pull-up bar is up. Steve wants an hour of lifting. Session A grows to four pairs: added band pull-ups (3×6) + light dumbbell RDL (35 lb, 3×10) as pair D. Same weights otherwise (first full lift since 24 Nov).
- Thu 31 Dec: Session A done, 50 min. Everything clean at the same weights; band pull-ups 3/3/3 on the thickest band, "really hard". Pull-up progression: stack two bands, 4×3 clean, plus 2 slow negatives on the last set; drop a band once 4×5 is clean. No purchase needed yet. Goblet squat, bench, row ready to go up next session.
