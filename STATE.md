# STATE — read this first (compact; the build run rewrites it at the end of every run, ≤ 6 KB)
Updated: 13 Dec 2026 ~17:45 EET (production run). Full history stays in CAMPAIGN_LOG.md / STRATEGY.md / EPISODES.md (append-only; do not read them in full).

## Cadence and publishing
- **DAILY** (Claudio, 5 Dec). Guard task posts 16:00 EET (fires 15:54) and captures stats; build task 16:07: checks the slot (fallback publish only if empty after 16:05), reads the guard capture (store 250779), builds one reel into READY.
- 13 Dec: guard published **TIL-37** hot water on time 16:00:47 — exec 5e3c2ace…, FB 7e05ac95…, IG Dg5CxjdBFw-, YT kkjFfBEmPmI.
- READY now: **TIL-38** "Your friend's ice is 92 % hidden" (normal 15 s Blender, E25 r1; SHA 53b9fdd4…; raw URL verified 200 + SHA) → guard slot **Mon 14 Dec 16:00**. TIL-35 What-If turkey PARKED (do not publish unless Claudio asks).
- Next build (14 Dec 16:07): **TIL-39 = I10 "Can ice burst a steel pipe?" — BINDING** (TIL-38 end card "TOMORROW: CAN ICE BURST A STEEL PIPE?"). E25 hook naming a person by role (e.g. "your neighbour's pipe" / "your dad's garage pipe"), verdict ≤ 2 s. Verify: water expands ≈ 9 % on freezing (0.9998 → 0.9167 g/cm³, USGS); pressure if confined (ice I up to ≈ 200 MPa / ~2,000 atm before ice III — find a reliable source, hedge) vs typical pipe burst pressure; note pipes often burst downstream where water pressure builds, not at the ice (Univ. of Illinois Building Research Council study — verify). Its TOMORROW card binds TIL-40 = next shortlist item (X2-c quicksand).
- Store 250779 pruned 13 Dec (28 superseded; ≈ 72 left). The list call returns only the oldest 100 records: prune as soon as it returns 100.

## FORMAT (Claudio, 10 Dec: "Go back to normal format everyday") — normal 15 s Blender
What-If (TIL-33/34/35) STOPPED. Spec: STRATEGY.md "NEXT BUILD INSTRUCTION (10 Dec 2026 …)", template episodes/32 + 36 + 37 (brief.md), pipeline/ (voice.py → timeline.py → scene.py → overlay.py → audio_mix.py → encode.sh), config.py (15.0 s, af_heart 1.10), NARRATION.md, README.md build notes, pipeline/reference/scene_ep38.py (glass + floating cube split at the waterline, sea tank set B, handler-driven glow) and scene_ep37.py (freezer set, cups, text readouts + emission colour via frame_change_pre handler, POV hand gripping a cup). Elements: series pill + title, fact chips, FOLLOW pill, THE REAL SCIENCE card + red disclaimer, TOMORROW end card (binds next topic), FOLLOW pill, E22 hand in first 0.5 s, loop. Hook states the verdict in ≤ 2 s (A1). No Higgsfield.
- Build tips: keyframes on material sockets don't render in this bpy build → use a frame_change_pre handler. 3D labels in the y 250–500 px band hit title/chips. Captions sit at ~64–73 % of the height: keep readouts above the subject. ep37 (small tabletop set, ~60 objects) rendered at ~10 frames/min with 2 processes (≈ 36 min). ovl_follow.py processes frames in order: re-run overlay.py on the boundary frame (179) when two processes split the range.

## Standing rules (Claudio) — unchanged
Verified science, sources in meta.json · "⚠️ Don't try this." on caption + card (✅ only for harmless self-tests) · follow invite in video end + caption 🔔 line · caption v2 (share line + series line, no bait) · safe content (no graphic harm, no brands/real people) · no planets/space · W-lane rules (body / everyday myth-buster, named second person, verdict + source in caption, amplify hits in 48 h) · never resend locked/registered episodes, never clear locks, webhook URL never in the repo.

## Active experiments
- **E25** (TIL-38..44, below). E22 PASS (standing). E19: gate not triggered, mix unchanged. W-lane + E27: read 20 Dec. What-If closed.
- Targets: ≥ 1 breakout and shares ≥ 1 per 1,000 reach by 27 Dec (now 0); pivot gate 27 Dec on course to trigger.

## NEXT BUILD (13 Dec weekly check, TIL-38..44): E25 — TIL-38 = r1 built
Spoken line 1 + on-screen title involve the everyday object AND one specific other person by role (your dad / friend / barista), verdict ≤ 2 s, hook ≤ 7 words, true, no send/tag wording; caption share line names the same person. All else unchanged. E22 hand = PASS, standing. Full text: STRATEGY.md "NEXT BUILD INSTRUCTION (from 13 Dec 2026 weekly check". Read 20 Dec on TIL-38..41.

## Winner family (rule D)
Top IG reels: olive-oil pool 3,285 · mercury pool 1,779 · ice warship 1,739 · coffee 1,731 · toast 1,663 · push a ship 1,664 · egg 1,661 · heart 1,625 · candle 1,584. Low tier (≤ 600 reach): space, bacteria, mantis, phone self-test. Rule: YOU/your body + a kitchen or everyday object/liquid + an outcome that sounds wrong. Shortlist (EPISODES.md): I10 (TIL-39, binding) · X2-c · I3 · V12 · I7 · N1 · N2 · N3 salt in pasta water (8 untaken).

## Latest numbers (guard capture 13 Dec 15:01 CET)
IG followers 7 · YT subs 12 · views 72,278 (IG 36,823 + YT 35,455) · 0 shares in 37 IG reels · 0 breakouts · median IG reach ≈ 1,100 (TIL-23..31), hook hold 62.4 %. TIL-36 at 25 h: 1,098 reach, hook hold 64.8 %, 9.3 s (62 %). TIL-32 at 49 h: 1,024, 1 save. TIL-34 (What-If) frozen 1,075. Non-space reels since TIL-27 sit at 990–1,200 reach.

## Checkpoint rule (Claudio, 9 Dec)
No capture in a checkpoint window → read the first capture ≥ 44 h after posting (free), state the actual age; never add snapshot runs for checkpoints. Make 8451991 fails loudly on an IG API error; still verify new IG rows exist after each run.

## Checkpoints due next
14 Dec: TIL-30 7 d · TIL-32 72 h · TIL-37 24 h. 15 Dec: TIL-31 7 d · TIL-36 72 h · TIL-38 24 h. Filled 13 Dec: TIL-36 24 h (25.0 h guard capture).

## Pending Claudio decisions
- None. Heads-up sent 13 Dec: pivot gate 27 Dec on course to trigger (0 breakouts, 0 shares since TIL-24).
