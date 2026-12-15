# STATE — read this first (compact; the build run rewrites it at the end of every run, ≤ 6 KB)
Updated: 15 Dec 2026 ~17:20 EET (production run). History: CAMPAIGN_LOG / STRATEGY / EPISODES .md (append-only, never read in full).

## Cadence and publishing
- **DAILY** (Claudio, 5 Dec). Guard task posts 16:00 EET (fires 15:54) and captures stats; build task 16:07: checks the slot (fallback publish only if empty after 16:05), reads the guard capture (store 250779), builds one reel into READY.
- 15 Dec: guard published **TIL-39** pipes 16:01 — exec 951f39e3…, FB 6a903750…, IG Dg-MW6xxF2X, YT DFXYq_clMdo.
- READY now: **TIL-40** "Quicksand can't swallow your brother" (normal 15 s Blender, E25 r3; SHA b5f6813b…; raw URL verified 200 + SHA) → guard slot **Wed 16 Dec 16:00**. TIL-35 What-If turkey PARKED (do not publish unless Claudio asks).
- Next build (16 Dec 16:07): **TIL-41 = I3 "Is the air in your room faster than a jet?" — BINDING** (TIL-40 end card "TOMORROW: IS YOUR AIR FASTER THAN A JET?"). E25 hook with a person by role + flat denial/verdict, no number in the hook, ≤ 2 s. Verify: N₂ at 20 °C average ≈ 470 m/s, rms ≈ 511 m/s (OpenStax College Physics 13.4) vs airliner cruise ≈ 250 m/s; molecules collide constantly, so no wind. Its TOMORROW card binds TIL-42 = next shortlist item (V12 your life in heartbeats).
- Store 250779: 89 superseded rows deleted 15 Dec, ≈ 76 left (one per media). Each guard capture adds ≈ 65 rows and the list call returns only the oldest 100, so the newest rows are hidden: list → delete superseded → list again until today's YT rows show (3 passes on 15 Dec).

## FORMAT (Claudio, 10 Dec: "Go back to normal format everyday") — normal 15 s Blender
What-If (TIL-33/34/35) STOPPED. Spec: STRATEGY.md "NEXT BUILD INSTRUCTION (10 Dec 2026 …)", template episodes/32 + 36 + 37 (brief.md), pipeline/ (voice.py → timeline.py → scene.py → overlay.py → audio_mix.py → encode.sh), config.py (15.0 s, af_heart 1.10), NARRATION.md, README.md build notes, pipeline/reference/scene_ep40.py (ground cut-away, mannequin with aimed arms, labels with dark plates, rope + car rig), scene_ep39.py (horizontal see-through pipe, segment cylinders re-scaled per frame, handler-driven colour + readout, crack + spray), scene_ep38.py (glass + floating cube, sea tank) and scene_ep37.py (freezer set, cups, text readouts + emission colour via frame_change_pre handler, POV hand gripping a cup). Elements: series pill + title, fact chips, FOLLOW pill, THE REAL SCIENCE card + red disclaimer, TOMORROW end card (binds next topic), FOLLOW pill, E22 hand in first 0.5 s, loop. Hook states the verdict in ≤ 2 s (A1). No Higgsfield.
- ep40: ~110 objects at 540×960, 8 samples ≈ 13 s/frame per process, ≈ 47 min with 2 processes; overlay.py now auto-fits long titles.
- Build tips: keyframes on material sockets don't render in this bpy build → use a frame_change_pre handler. 3D labels in the y 250–500 px band hit title/chips. Captions sit at ~64–73 % of the height: keep readouts above the subject. Run the overlay after the render, not alongside. ovl_follow.py processes frames in order: re-run overlay.py on the boundary frame (179) when two processes split the range.

## Standing rules (Claudio) — unchanged
Verified science, sources in meta.json · "⚠️ Don't try this." on caption + card (✅ only for harmless self-tests) · follow invite in video end + caption 🔔 line · caption v2 (share line + series line, no bait) · safe content (no graphic harm, no brands/real people) · no planets/space · W-lane rules (body / everyday myth-buster, named second person, verdict + source in caption, amplify hits in 48 h) · never resend locked/registered episodes, never clear locks, webhook URL never in the repo.

## Active experiments
- **E25** (TIL-38..44, below). E22 PASS (standing). E19: gate not triggered, mix unchanged. W-lane + E27: read 20 Dec. What-If closed.
- Targets: ≥ 1 breakout and shares ≥ 1 per 1,000 reach by 27 Dec (now 0); pivot gate 27 Dec on course to trigger.

## NEXT BUILD (13 Dec weekly check, TIL-38..44): E25 — TIL-38 r1 + TIL-39 r2 posted, TIL-40 r3 built
Spoken line 1 + on-screen title involve the everyday object AND one specific other person by role (your dad / friend / barista), verdict ≤ 2 s, hook ≤ 7 words, true, no send/tag wording; caption share line names the same person. All else unchanged. E22 hand = PASS, standing. Full text: STRATEGY.md "NEXT BUILD INSTRUCTION (from 13 Dec 2026 weekly check". Read 20 Dec on TIL-38..41.

## Winner family (rule D)
Top IG reels: olive-oil pool 3,285 · mercury pool 1,779 · ice warship 1,739 · coffee 1,731 · toast 1,663 · push a ship 1,664 · egg 1,661 · heart 1,625 · candle 1,584. Low tier (≤ 600 reach): space, bacteria, mantis, phone self-test. Rule: YOU/your body + a kitchen or everyday object/liquid + an outcome that sounds wrong. Shortlist (EPISODES.md): I3 (TIL-41, binding) · V12 · I7 · N1 · N2 · N3 · N4 · N5 glass sweat comes from the air · N6 chilli is pain, not taste (9 untaken).

## Latest numbers (guard capture 15 Dec 15:02 CET)
IG followers 7 · YT subs 12 · views 76,464 (IG 38,895 + YT 37,569) · 0 shares in 38 IG reels · 0 breakouts · median IG reach ≈ 1,100 (TIL-23..31), hook hold 62.4 %. **TIL-38 (E25 r1) at 24 h: 103 reach (0.09×, series low)**, hook hold 60.2 %, 5.8 s (39 %), YT 889 normal — IG low tier like TIL-18/22/25, cause unproven (n = 1): if TIL-39 is also < 300 at 24 h, flag E25 as a suspect to the 20 Dec check. TIL-37 at 48 h 1,258 reach, hook hold 69.6 %, 2 saves. TIL-36 at 72 h 1,098. TIL-31 at 7 d 992.

## Checkpoint rule (Claudio, 9 Dec)
No capture in a checkpoint window → read the first capture ≥ 44 h after posting (free), state the actual age; never add snapshot runs for checkpoints. Make 8451991 fails loudly on an IG API error; still verify new IG rows exist after each run.

## Checkpoints due next
16 Dec: TIL-33 7 d · TIL-37 72 h · TIL-39 24 h. 17 Dec: TIL-34 7 d · TIL-38 72 h · TIL-40 24 h. Filled 15 Dec: TIL-31 7 d, TIL-36 72 h, TIL-38 24 h.

## Pending Claudio decisions
- None. Heads-up sent 13 Dec: pivot gate 27 Dec on course to trigger (0 breakouts, 0 shares since TIL-24).
