# STATE — read this first (compact; the build run rewrites it at the end of every run, ≤ 6 KB)
Updated: 16 Dec 2026 ~18:00 EET (production run). History: CAMPAIGN_LOG / STRATEGY / EPISODES .md (append-only, never read in full).

## Cadence and publishing
- **DAILY** (Claudio, 5 Dec). Guard task posts 16:00 EET (fires 15:54) and captures stats; build task 16:07: checks the slot (fallback publish only if empty after 16:05), reads the guard capture (store 250779), builds one reel into READY.
- 16 Dec: guard published **TIL-40** quicksand 16:01 — exec bacdd9c8…, FB d452106c…, IG DhAxJfMQQQV, YT YBt2EIrIli8.
- READY now: **TIL-41** "Your mom's kitchen air outruns a jet" (E25 r4; SHA f9f75bd7…; raw URL verified 200 + SHA) → guard slot **Thu 17 Dec 16:00**. TIL-35 What-If turkey PARKED (do not publish unless Claudio asks).
- Next build (17 Dec 16:07): **TIL-42 = V12 "Your life in heartbeats" — BINDING** (TIL-41 end card). E25 hook with a person by role + verdict ≤ 2 s. Verify: ≈ 100,000 beats a day, ≈ 2.5–3 billion in a lifetime (Cleveland Clinic / Live Science). Its TOMORROW card binds TIL-43 = I7 (skate blade doesn't melt the ice).
- Store 250779: 48 superseded rows deleted 16 Dec, 78 left. Make's tools were renamed: `scenario_execution_list`, `data_store_record_list` (50 per page, use `offset`, so the newest rows are reachable without pruning first), `data_store_record_delete`.

## FORMAT (Claudio, 10 Dec: "Go back to normal format everyday") — normal 15 s Blender
What-If (TIL-33/34/35) STOPPED. Spec: STRATEGY.md "NEXT BUILD INSTRUCTION (10 Dec 2026 …)", template episodes/32 + 36 + 37 (brief.md), pipeline/ (voice.py → timeline.py → scene.py → overlay.py → audio_mix.py → encode.sh), config.py (15.0 s, af_heart 1.10), NARRATION.md, README.md build notes, pipeline/reference/scene_ep41.py (kitchen + macro molecule set, two-joint arms, airliner, curtain, particle stream), scene_ep40.py (ground cut-away, mannequin with aimed arms, labels with dark plates, rope + car rig), scene_ep39.py (horizontal see-through pipe, segment cylinders re-scaled per frame, handler-driven colour + readout, crack + spray), scene_ep38.py (glass + floating cube, sea tank) and scene_ep37.py (freezer set, cups, text readouts + emission colour via frame_change_pre handler, POV hand gripping a cup). Elements: series pill + title, fact chips, FOLLOW pill, THE REAL SCIENCE card + red disclaimer, TOMORROW end card (binds next topic), FOLLOW pill, E22 hand in first 0.5 s, loop. Hook states the verdict in ≤ 2 s (A1). No Higgsfield.
- ep41: Render ≈ 75 min for 360 frames incl. four partial re-renders (15–25 s/frame per process, 2 CPUs).
- Build tips: keyframes on material sockets don't render in this bpy build → use a frame_change_pre handler. 3D labels in the y 250–500 px band hit title/chips. Captions sit at ~64–73 % of the height: keep readouts above the subject. Run the overlay after the render, not alongside. ovl_follow.py processes frames in order: re-run overlay.py on the boundary frame (179) when two processes split the range.

## Standing rules (Claudio) — unchanged
Verified science, sources in meta.json · "⚠️ Don't try this." on caption + card (✅ only for harmless self-tests) · follow invite in video end + caption 🔔 line · caption v2 (share line + series line, no bait) · safe content (no graphic harm, no brands/real people) · no planets/space · W-lane rules (body / everyday myth-buster, named second person, verdict + source in caption, amplify hits in 48 h) · never resend locked/registered episodes, never clear locks, webhook URL never in the repo.

## Active experiments
- **E25** (TIL-38..44, below). E22 PASS (standing). E19: gate not triggered, mix unchanged. W-lane + E27: read 20 Dec. What-If closed.
- Targets: ≥ 1 breakout and shares ≥ 1 per 1,000 reach by 27 Dec (now 0); pivot gate 27 Dec on course to trigger.

## NEXT BUILD (13 Dec weekly check, TIL-38..44): E25 — TIL-38 r1, TIL-39 r2, TIL-40 r3 posted, TIL-41 r4 built
Spoken line 1 + on-screen title involve the everyday object AND one specific other person by role (your dad / friend / barista), verdict ≤ 2 s, hook ≤ 7 words, true, no send/tag wording; caption share line names the same person. All else unchanged. E22 hand = PASS, standing. Full text: STRATEGY.md "NEXT BUILD INSTRUCTION (from 13 Dec 2026 weekly check". Read 20 Dec on TIL-38..41.

## Winner family (rule D)
Top IG reels: olive-oil pool 3,285 · hot water 1,942 · mercury pool 1,779 · ice warship 1,739 · coffee 1,731 · push a ship 1,664 · toast 1,663 · egg 1,661. Low tier (≤ 600 reach): space, bacteria, mantis, phone self-test, ice cube. Rule: YOU/your body + a kitchen or everyday object/liquid + an outcome that sounds wrong. Shortlist (EPISODES.md): V12 (TIL-42, binding) · I7 · N1 · N2 · N3 · N4 · N5 · N6 · N7 onions (9 untaken).

## Latest numbers (guard capture 16 Dec 15:02 CET)
IG followers 7 · YT subs 12 · views 78,698 (IG 40,252 + YT 38,446) · 0 shares in 39 IG reels · 0 breakouts · median IG reach ≈ 1,100, hook hold 62.4 %. **TIL-39 (E25 r2) at 24 h: 1,124 reach (1.02×)**, hook hold 70.2 %, 8.1 s (54 %), YT 915 → E25 not flagged. TIL-38 at 48 h 104 reach (stays low tier), YT 1,004. TIL-37 at 72 h 1,259, 2 saves. TIL-33 at 7 d 116.

## Checkpoint rule (Claudio, 9 Dec)
No capture in a checkpoint window → read the first capture ≥ 44 h after posting (free), state the actual age; never add snapshot runs for checkpoints. Make 8451991 fails loudly on an IG API error; still verify new IG rows exist after each run.

## Checkpoints due next
17 Dec: TIL-34 7 d · TIL-38 72 h · TIL-40 24 h. 18 Dec: TIL-32 7 d · TIL-39 72 h · TIL-41 24 h.

## Pending Claudio decisions
- None. Heads-up sent 13 Dec: pivot gate 27 Dec on course to trigger (0 breakouts, 0 shares since TIL-24).
