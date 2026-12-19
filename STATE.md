# STATE — read this first (compact; the build run rewrites it at the end of every run, ≤ 6 KB)
Updated: 19 Dec 2026 ~18:20 EET (production run). History: CAMPAIGN_LOG / STRATEGY / EPISODES .md (append-only, never read in full).

## Cadence and publishing
- **DAILY** (Claudio, 5 Dec). Guard task posts 16:00 EET (fires 15:54) and captures stats; build task 16:07: checks the slot (fallback publish only if empty after 16:05), reads the guard capture (store 250779), builds one reel into READY.
- 19 Dec: guard published **TIL-43** skates 16:00 — exec bc9a3096…, FB f0309f54…, IG DhIfjFqShG0, YT _DM4F8ORhEg.
- READY now: **TIL-44** "Your dad's wet shirt steals his heat" (N1, E25 r7; SHA ea988dcc…; raw URL verified 200 + SHA) → guard slot **Sun 20 Dec 16:00**. TIL-35 What-If turkey PARKED (do not publish unless Claudio asks).
- Next build (20 Dec 16:07): **TIL-45 = N2 "Does cold weather give you a cold?" — BINDING** (TIL-44 end card). Verdict: cold alone doesn't infect you, viruses do (verify CDC / NHS; hedge: cold air may weaken nasal defences — check the 2022 J Allergy Clin Immunol nasal-EV study before using it). E25 hook with a person by role + verdict ≤ 2 s, unless the 20 Dec weekly check changes the instruction. Its TOMORROW card binds TIL-46 = N3.
- Store 250779: 48 superseded rows deleted 19 Dec, 84 left. Make tool names: `scenario_execution_list`, `data_store_record_list` (50 per page, `offset`), `data_store_record_delete`.

## FORMAT (Claudio, 10 Dec: "Go back to normal format everyday") — normal 15 s Blender
What-If (TIL-33/34/35) STOPPED. Spec: STRATEGY.md "NEXT BUILD INSTRUCTION (10 Dec 2026 …)", template episodes/32 + 43 + 44 (brief.md), pipeline/ (voice.py → timeline.py → scene.py → overlay.py → audio_mix.py → encode.sh), config.py (15.0 s, af_heart 1.10), NARRATION.md, README.md build notes, pipeline/reference/scene_ep44.py (night street + rain streaks, jointed dad with shiver, camera-space towel hand, heat wisps / steam spheres, fabric cross-section with air pockets + rising water box, table set with draining glass + wall clock), scene_ep43.py (rink, tracking camera, skater, mitten + cup, molecule lattice), scene_ep42.py (jointed person poses, heart mesh, jars, treadmill, armchair, clock), scene_ep41.py, scene_ep40.py. Elements: series pill + title, fact chips, FOLLOW pill, THE REAL SCIENCE card + red disclaimer, TOMORROW end card (binds next topic), FOLLOW pill, E22 hand in first 0.5 s, loop. Hook states the verdict in ≤ 2 s (A1). No Higgsfield.
- ep44: render ≈ 72 min for 360 frames (2 processes, 22–26 s/frame each; test stills 10–13 s single). Check composited stills (overlay on) before the full render. bpy 5.2.6 (cp313 wheel via proxy).
- Build tips: keyframes on material sockets don't render in this bpy build → frame_change_pre handler. Title + chips own y 190–480 px: body shots need the head top below 27 % of the height. Captions at ~64–73 %: keep readouts above the subject. Moving particles (steam) cross 3D labels: put labels in front (closer to camera) of particle paths. Run the overlay after the render. box() bakes location — give world coords with origin-located parents.

## Standing rules (Claudio) — unchanged
Verified science, sources in meta.json · "⚠️ Don't try this." on caption + card (✅ only for harmless self-tests) · follow invite in video end + caption 🔔 line · caption v2 (share line + series line, no bait) · safe content (no graphic harm, no brands/real people) · no planets/space · W-lane rules (body / everyday myth-buster, named second person, verdict + source in caption, amplify hits in 48 h) · never resend locked/registered episodes, never clear locks, webhook URL never in the repo.

## Active experiments
- **E25** (TIL-38..44) — read at the 20 Dec weekly check: IG reach r1–r5 = 104 / 1,127 / 2 / 608 / 494; **TIL-42 (r5, "your dad") = first IG shares since TIL-24: 3 shares + 1 repost at 24 h (6.1 / 1,000 reach)**. TIL-44 repeats "your dad". TIL-40's ≈ 0 was a single-post IG failure. E22 PASS (standing). W-lane + E27: read 20 Dec.
- Targets: ≥ 1 breakout and shares ≥ 1 per 1,000 reach by 27 Dec (TIL-42 alone meets the share rate; weekly basis still < 1). Pivot gate 27 Dec: the "0 shares" condition is now broken by TIL-42; 0 breakouts still holds.

## NEXT BUILD (13 Dec weekly check, TIL-38..44): E25 — r1–r7 built (TIL-44 last under this instruction)
Spoken line 1 + on-screen title involve the everyday object AND one specific other person by role, verdict ≤ 2 s, hook ≤ 7 words, true, no send/tag wording; caption share line names the same person. Full text: STRATEGY.md "NEXT BUILD INSTRUCTION (from 13 Dec 2026 weekly check". The 20 Dec weekly check writes the next instruction (TIL-45 onwards).

## Winner family (rule D)
Top IG reels: olive-oil pool 3,285 · hot water 1,944 · mercury pool 1,779 · ice warship 1,739 · coffee 1,731 · push a ship 1,664 · toast 1,663 · egg 1,661. Low tier (≤ 600 reach): space, bacteria, mantis, phone self-test, ice cube. Rule: YOU/your body + a kitchen or everyday object/liquid + an outcome that sounds wrong. Shortlist (EPISODES.md): N2 (TIL-45, binding) · N3 salt in pasta water · N4 freezer shrinks ice · N5 glass condensation · N6 chilli · N7 onions · N8 mint · N9 flat soda · N10 cold drink cools you little (9 untaken).

## Latest numbers (guard capture 19 Dec 15:02 CET)
IG followers 7 · YT subs 12 · views 83,646 (IG 41,720 + YT 41,926) · IG shares: 3 (all TIL-42) · 0 breakouts · median IG reach (TIL-23..31) 1,058, hook hold 62.4 %. TIL-42 at 24 h 494 reach (0.47×), hold 65.2 %, watch 58 %, 3 shares. TIL-41 48 h 608. TIL-40 72 h 2 (YT 1,244). TIL-36 7 d 1,098.

## Checkpoint rule (Claudio, 9 Dec)
No capture in a checkpoint window → read the first capture ≥ 44 h after posting (free), state the actual age; never add snapshot runs for checkpoints. Make 8451991 fails loudly on an IG API error; still verify new IG rows exist after each run.

## Checkpoints due next
20 Dec: TIL-37 7 d · TIL-41 72 h · TIL-43 24 h (+ weekly check). 21 Dec: TIL-38 7 d · TIL-42 72 h · TIL-44 24 h.

## Pending Claudio decisions
- 19 Dec (push): TIL-42 got the first IG shares — W-lane "amplify within 48 h" (pin TIL-42 on the IG grid, by Sun 20 Dec 16:00) needs Claudio in the app.
- Asked 17 Dec (push): check TIL-40 / Account Status in the Instagram app. No answer yet.
- Heads-up sent 13 Dec: pivot gate 27 Dec (0 breakouts so far; shares condition now broken).
