# STATE — read this first (compact; the build run rewrites it at the end of every run, ≤ 6 KB)
Updated: 18 Dec 2026 ~17:10 EET (production run). History: CAMPAIGN_LOG / STRATEGY / EPISODES .md (append-only, never read in full).

## Cadence and publishing
- **DAILY** (Claudio, 5 Dec). Guard task posts 16:00 EET (fires 15:54) and captures stats; build task 16:07: checks the slot (fallback publish only if empty after 16:05), reads the guard capture (store 250779), builds one reel into READY.
- 18 Dec: guard published **TIL-42** heartbeats 16:00 — exec e193b1a1…, FB 7563764f…, IG DhF6xNRKSRo, YT DLDeNgGCFms.
- READY now: **TIL-43** "Your sister's skates don't melt ice" (I7, E25 r6; SHA 6f41713e…; raw URL verified 200 + SHA) → guard slot **Sat 19 Dec 16:00**. TIL-35 What-If turkey PARKED (do not publish unless Claudio asks).
- Next build (19 Dec 16:07): **TIL-44 = N1 "Do wet clothes steal your heat?" — BINDING** (TIL-43 end card). E25 hook with a person by role + verdict ≤ 2 s. Verify: water conducts heat ≈ 25× better than air (thermal conductivity ≈ 0.6 vs 0.025 W/m·K) and wet-clothing insulation loss from a physiology source. Its TOMORROW card binds TIL-45 = N2 (cold weather alone doesn't give you a cold).
- Store 250779: 48 superseded rows deleted 18 Dec, 82 left. Make tool names: `scenario_execution_list`, `data_store_record_list` (50 per page, `offset`), `data_store_record_delete`.

## FORMAT (Claudio, 10 Dec: "Go back to normal format everyday") — normal 15 s Blender
What-If (TIL-33/34/35) STOPPED. Spec: STRATEGY.md "NEXT BUILD INSTRUCTION (10 Dec 2026 …)", template episodes/32 + 36 + 37 (brief.md), pipeline/ (voice.py → timeline.py → scene.py → overlay.py → audio_mix.py → encode.sh), config.py (15.0 s, af_heart 1.10), NARRATION.md, README.md build notes, pipeline/reference/scene_ep43.py (ice rink + tracking camera, simple jointed skater, camera-parented mitten + cup, macro blade + thermometer, molecule lattice), scene_ep42.py (jointed person: run / sit / stand poses, heart mesh, glass jars, treadmill, armchair, racing clock), scene_ep41.py (kitchen + macro molecule set, two-joint arms, airliner, curtain, particle stream), scene_ep40.py (ground cut-away, mannequin with aimed arms, labels with dark plates, rope + car rig); older sets: ep37 freezer, ep38 glass + sea tank, ep39 see-through pipe. Elements: series pill + title, fact chips, FOLLOW pill, THE REAL SCIENCE card + red disclaimer, TOMORROW end card (binds next topic), FOLLOW pill, E22 hand in first 0.5 s, loop. Hook states the verdict in ≤ 2 s (A1). No Higgsfield.
- ep42: Render ≈ 69 min for 360 frames, no re-renders (20–25 s/frame per process, 2 CPUs). Check composited stills (overlay on) before the full render. Use bpy 5.2.6 LTS.
- Build tips: keyframes on material sockets don't render in this bpy build → use a frame_change_pre handler. Title + chips own y 190–480 px: body shots need the head top below 27 % of the height (chip now at y 440). Captions sit at ~64–73 % of the height: keep readouts above the subject. Run the overlay after the render, not alongside. ovl_follow.py processes frames in order: re-run overlay.py on the boundary frame (179) when two processes split the range.

## Standing rules (Claudio) — unchanged
Verified science, sources in meta.json · "⚠️ Don't try this." on caption + card (✅ only for harmless self-tests) · follow invite in video end + caption 🔔 line · caption v2 (share line + series line, no bait) · safe content (no graphic harm, no brands/real people) · no planets/space · W-lane rules (body / everyday myth-buster, named second person, verdict + source in caption, amplify hits in 48 h) · never resend locked/registered episodes, never clear locks, webhook URL never in the repo.

## Active experiments
- **E25** (TIL-38..44) — **FLAGGED for 20 Dec**: IG reach 104 / 1,127 / 2 / 605 on r1–r4 (3 of 4 below median, 0 shares). TIL-40's ≈ 0 was a single-post IG failure (TIL-41 distributed). E22 PASS (standing). E19: gate not triggered. W-lane + E27: read 20 Dec. What-If closed.
- Targets: ≥ 1 breakout and shares ≥ 1 per 1,000 reach by 27 Dec (now 0); pivot gate 27 Dec on course to trigger.

## NEXT BUILD (13 Dec weekly check, TIL-38..44): E25 — TIL-38..42 r1–r5 posted, TIL-43 r6 built
Spoken line 1 + on-screen title involve the everyday object AND one specific other person by role (your dad / friend / barista), verdict ≤ 2 s, hook ≤ 7 words, true, no send/tag wording; caption share line names the same person. All else unchanged. E22 hand = PASS, standing. Full text: STRATEGY.md "NEXT BUILD INSTRUCTION (from 13 Dec 2026 weekly check". Read 20 Dec on TIL-38..41.

## Winner family (rule D)
Top IG reels: olive-oil pool 3,285 · hot water 1,942 · mercury pool 1,779 · ice warship 1,739 · coffee 1,731 · push a ship 1,664 · toast 1,663 · egg 1,661. Low tier (≤ 600 reach): space, bacteria, mantis, phone self-test, ice cube. Rule: YOU/your body + a kitchen or everyday object/liquid + an outcome that sounds wrong. Shortlist (EPISODES.md): N1 (TIL-44, binding) · N2 · N3 · N4 · N5 · N6 · N7 onions · N8 mint · N9 flat soda (9 untaken).

## Latest numbers (guard capture 18 Dec 15:02 CET)
IG followers 7 · YT subs 12 · views 81,723 (IG 41,019 + YT 40,704) · 0 shares in 42 IG reels · 0 breakouts · median IG reach (TIL-23..31) 1,058, hook hold 62.4 %. TIL-41 at 24 h 605 reach (0.57×), hook hold 63.6 %, watch 51 %. TIL-40 at 48 h still 2 (YT 1,242). TIL-39 at 72 h 1,127. TIL-32 at 7 d 1,024.

## Checkpoint rule (Claudio, 9 Dec)
No capture in a checkpoint window → read the first capture ≥ 44 h after posting (free), state the actual age; never add snapshot runs for checkpoints. Make 8451991 fails loudly on an IG API error; still verify new IG rows exist after each run.

## Checkpoints due next
19 Dec: TIL-36 7 d · TIL-40 72 h · TIL-42 24 h. 20 Dec: TIL-37 7 d · TIL-41 72 h · TIL-43 24 h (+ weekly check).

## Pending Claudio decisions
- Asked 17 Dec (push): check TIL-40 / Account Status in the Instagram app. No answer yet; TIL-41 distributing normally suggests no account-wide restriction.
- Heads-up sent 13 Dec: pivot gate 27 Dec on course to trigger (0 breakouts, 0 shares since TIL-24).
