# STATE — read this first (compact; the build run rewrites it at the end of every run, ≤ 6 KB)
Updated: 17 Dec 2026 ~17:50 EET (production run). History: CAMPAIGN_LOG / STRATEGY / EPISODES .md (append-only, never read in full).

## Cadence and publishing
- **DAILY** (Claudio, 5 Dec). Guard task posts 16:00 EET (fires 15:54) and captures stats; build task 16:07: checks the slot (fallback publish only if empty after 16:05), reads the guard capture (store 250779), builds one reel into READY.
- 17 Dec: guard published **TIL-41** kitchen air 16:00 — exec 89e22e99…, FB 3a328a2b…, IG DhDV8YlSIjQ, YT sFmvdmFiEWA.
- READY now: **TIL-42** "Running saves your dad's heartbeats" (E25 r5; SHA 566c19c7…; raw URL verified 200 + SHA) → guard slot **Fri 18 Dec 16:00**. TIL-35 What-If turkey PARKED (do not publish unless Claudio asks).
- Next build (18 Dec 16:07): **TIL-43 = I7 "Your skate blade doesn't melt the ice" — BINDING** (TIL-42 end card). E25 hook with a person by role + verdict ≤ 2 s. Verify: pressure melting ≈ −0.0074 °C/atm (Clausius–Clapeyron) and the premelted surface layer / friction as the real cause. Its TOMORROW card binds TIL-44 = N1 (wet clothes steal heat).
- Store 250779: 48 superseded rows deleted 17 Dec, 80 left. Make tool names: `scenario_execution_list`, `data_store_record_list` (50 per page, `offset`), `data_store_record_delete`.

## FORMAT (Claudio, 10 Dec: "Go back to normal format everyday") — normal 15 s Blender
What-If (TIL-33/34/35) STOPPED. Spec: STRATEGY.md "NEXT BUILD INSTRUCTION (10 Dec 2026 …)", template episodes/32 + 36 + 37 (brief.md), pipeline/ (voice.py → timeline.py → scene.py → overlay.py → audio_mix.py → encode.sh), config.py (15.0 s, af_heart 1.10), NARRATION.md, README.md build notes, pipeline/reference/scene_ep42.py (jointed person: run / sit / stand poses, heart mesh, glass jars, treadmill, armchair, racing clock), scene_ep41.py (kitchen + macro molecule set, two-joint arms, airliner, curtain, particle stream), scene_ep40.py (ground cut-away, mannequin with aimed arms, labels with dark plates, rope + car rig); older sets: ep37 freezer, ep38 glass + sea tank, ep39 see-through pipe. Elements: series pill + title, fact chips, FOLLOW pill, THE REAL SCIENCE card + red disclaimer, TOMORROW end card (binds next topic), FOLLOW pill, E22 hand in first 0.5 s, loop. Hook states the verdict in ≤ 2 s (A1). No Higgsfield.
- ep42: Render ≈ 69 min for 360 frames, no re-renders (20–25 s/frame per process, 2 CPUs). Check composited stills (overlay on) before the full render. Use bpy 5.2.6 LTS.
- Build tips: keyframes on material sockets don't render in this bpy build → use a frame_change_pre handler. Title + chips own y 190–480 px: body shots need the head top below 27 % of the height (chip now at y 440). Captions sit at ~64–73 % of the height: keep readouts above the subject. Run the overlay after the render, not alongside. ovl_follow.py processes frames in order: re-run overlay.py on the boundary frame (179) when two processes split the range.

## Standing rules (Claudio) — unchanged
Verified science, sources in meta.json · "⚠️ Don't try this." on caption + card (✅ only for harmless self-tests) · follow invite in video end + caption 🔔 line · caption v2 (share line + series line, no bait) · safe content (no graphic harm, no brands/real people) · no planets/space · W-lane rules (body / everyday myth-buster, named second person, verdict + source in caption, amplify hits in 48 h) · never resend locked/registered episodes, never clear locks, webhook URL never in the repo.

## Active experiments
- **E25** (TIL-38..44, below) — **FLAGGED for 20 Dec**: IG reach 104 / 1,126 / 2 on r1–r3, two of three far below median (cause not separable). E22 PASS (standing). E19: gate not triggered, mix unchanged. W-lane + E27: read 20 Dec. What-If closed.
- Targets: ≥ 1 breakout and shares ≥ 1 per 1,000 reach by 27 Dec (now 0); pivot gate 27 Dec on course to trigger.

## NEXT BUILD (13 Dec weekly check, TIL-38..44): E25 — TIL-38 r1, TIL-39 r2, TIL-40 r3, TIL-41 r4 posted, TIL-42 r5 built
Spoken line 1 + on-screen title involve the everyday object AND one specific other person by role (your dad / friend / barista), verdict ≤ 2 s, hook ≤ 7 words, true, no send/tag wording; caption share line names the same person. All else unchanged. E22 hand = PASS, standing. Full text: STRATEGY.md "NEXT BUILD INSTRUCTION (from 13 Dec 2026 weekly check". Read 20 Dec on TIL-38..41.

## Winner family (rule D)
Top IG reels: olive-oil pool 3,285 · hot water 1,942 · mercury pool 1,779 · ice warship 1,739 · coffee 1,731 · push a ship 1,664 · toast 1,663 · egg 1,661. Low tier (≤ 600 reach): space, bacteria, mantis, phone self-test, ice cube. Rule: YOU/your body + a kitchen or everyday object/liquid + an outcome that sounds wrong. Shortlist (EPISODES.md): I7 (TIL-43, binding) · N1 · N2 · N3 · N4 · N5 · N6 · N7 onions · N8 mint (9 untaken).

## Latest numbers (guard capture 17 Dec 15:02 CET)
IG followers 7 · YT subs 12 · views 79,886 (IG 40,254 + YT 39,632) · 0 shares in 40 IG reels · 0 breakouts · median IG reach ≈ 1,100, hook hold 62.4 %. **TIL-40 (E25 r3) at 24 h: 2 IG views / 2 reach, YT 983 normal → IG distribution failure, cause unknown; push sent to Claudio.** TIL-39 at 48 h 1,126 reach, hook hold 70.2 %. TIL-38 at 72 h 104. TIL-34 at 7 d 1,075.

## Checkpoint rule (Claudio, 9 Dec)
No capture in a checkpoint window → read the first capture ≥ 44 h after posting (free), state the actual age; never add snapshot runs for checkpoints. Make 8451991 fails loudly on an IG API error; still verify new IG rows exist after each run.

## Checkpoints due next
18 Dec: TIL-32 7 d · TIL-39 72 h · TIL-41 24 h (watch: if TIL-41 is also ≈ 0 on IG, treat it as an account-level problem and push). 19 Dec: TIL-36 7 d · TIL-40 72 h · TIL-42 24 h.

## Pending Claudio decisions
- Asked 17 Dec (push): open TIL-40 in the Instagram app and check Account Status for a restriction. No answer yet.
- Heads-up sent 13 Dec: pivot gate 27 Dec on course to trigger (0 breakouts, 0 shares since TIL-24).

