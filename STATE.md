# STATE — read this first (compact; the build run rewrites it at the end of every run, ≤ 6 KB)
Updated: 14 Dec 2026 ~17:50 EET (production run). Full history stays in CAMPAIGN_LOG.md / STRATEGY.md / EPISODES.md (append-only; do not read them in full).

## Cadence and publishing
- **DAILY** (Claudio, 5 Dec). Guard task posts 16:00 EET (fires 15:54) and captures stats; build task 16:07: checks the slot (fallback publish only if empty after 16:05), reads the guard capture (store 250779), builds one reel into READY.
- 14 Dec: guard published **TIL-38** ice cube 16:01:37 — exec 769ab64f…, FB 3781b18d…, IG Dg7nrMcTLRq, YT F25MQgTfuGw.
- READY now: **TIL-39** "Ice doesn't burst your dad's pipes" (normal 15 s Blender, E25 r2; SHA 37e314d2…; raw URL verified 200 + SHA) → guard slot **Tue 15 Dec 16:00**. TIL-35 What-If turkey PARKED (do not publish unless Claudio asks).
- Next build (15 Dec 16:07): **TIL-40 = X2-c "Can quicksand swallow you?" — BINDING** (TIL-39 end card "TOMORROW: CAN QUICKSAND SWALLOW YOU?"). E25 hook naming a person by role, verdict ≤ 2 s. Verify: quicksand density ≈ 2 g/cm³ vs body ≈ 1 g/cm³ → you sink to about the waist; pulling a foot out at 1 cm/s needs ~10⁶ N (Bonn et al., Nature 437, 1204, 2005); hedge. Calm scene, mannequin/hand, no distress. Its TOMORROW card binds TIL-41 = next shortlist item (I3 room air faster than a jet).
- Store 250779 pruned 14 Dec (27 superseded; ≈ 81 left). The guard's 14 Dec capture had NO YT rows (IG only) — if that repeats on 15 Dec, flag it. The list call returns only the oldest 100 records: prune as soon as it returns 100.

## FORMAT (Claudio, 10 Dec: "Go back to normal format everyday") — normal 15 s Blender
What-If (TIL-33/34/35) STOPPED. Spec: STRATEGY.md "NEXT BUILD INSTRUCTION (10 Dec 2026 …)", template episodes/32 + 36 + 37 (brief.md), pipeline/ (voice.py → timeline.py → scene.py → overlay.py → audio_mix.py → encode.sh), config.py (15.0 s, af_heart 1.10), NARRATION.md, README.md build notes, pipeline/reference/scene_ep39.py (horizontal see-through pipe, segment cylinders re-scaled per frame, handler-driven colour + readout, crack + spray), scene_ep38.py (glass + floating cube, sea tank) and scene_ep37.py (freezer set, cups, text readouts + emission colour via frame_change_pre handler, POV hand gripping a cup). Elements: series pill + title, fact chips, FOLLOW pill, THE REAL SCIENCE card + red disclaimer, TOMORROW end card (binds next topic), FOLLOW pill, E22 hand in first 0.5 s, loop. Hook states the verdict in ≤ 2 s (A1). No Higgsfield.
- Build tips: keyframes on material sockets don't render in this bpy build → use a frame_change_pre handler. 3D labels in the y 250–500 px band hit title/chips. Captions sit at ~64–73 % of the height: keep readouts above the subject. ep37 (small tabletop set, ~60 objects) rendered at ~10 frames/min with 2 processes (≈ 36 min); ep39 (pipe, ~60 objects) ~6.5 frames/min with 2 processes on this 2-CPU box (≈ 55 min) — run the overlay after the render, not alongside, or it slows both. ovl_follow.py processes frames in order: re-run overlay.py on the boundary frame (179) when two processes split the range.

## Standing rules (Claudio) — unchanged
Verified science, sources in meta.json · "⚠️ Don't try this." on caption + card (✅ only for harmless self-tests) · follow invite in video end + caption 🔔 line · caption v2 (share line + series line, no bait) · safe content (no graphic harm, no brands/real people) · no planets/space · W-lane rules (body / everyday myth-buster, named second person, verdict + source in caption, amplify hits in 48 h) · never resend locked/registered episodes, never clear locks, webhook URL never in the repo.

## Active experiments
- **E25** (TIL-38..44, below). E22 PASS (standing). E19: gate not triggered, mix unchanged. W-lane + E27: read 20 Dec. What-If closed.
- Targets: ≥ 1 breakout and shares ≥ 1 per 1,000 reach by 27 Dec (now 0); pivot gate 27 Dec on course to trigger.

## NEXT BUILD (13 Dec weekly check, TIL-38..44): E25 — TIL-38 r1 posted, TIL-39 r2 built
Spoken line 1 + on-screen title involve the everyday object AND one specific other person by role (your dad / friend / barista), verdict ≤ 2 s, hook ≤ 7 words, true, no send/tag wording; caption share line names the same person. All else unchanged. E22 hand = PASS, standing. Full text: STRATEGY.md "NEXT BUILD INSTRUCTION (from 13 Dec 2026 weekly check". Read 20 Dec on TIL-38..41.

## Winner family (rule D)
Top IG reels: olive-oil pool 3,285 · mercury pool 1,779 · ice warship 1,739 · coffee 1,731 · toast 1,663 · push a ship 1,664 · egg 1,661 · heart 1,625 · candle 1,584. Low tier (≤ 600 reach): space, bacteria, mantis, phone self-test. Rule: YOU/your body + a kitchen or everyday object/liquid + an outcome that sounds wrong. Shortlist (EPISODES.md): X2-c (TIL-40, binding) · I3 · V12 · I7 · N1 · N2 · N3 · N4 freezer shrinks ice cubes (8 untaken).

## Latest numbers (guard capture 14 Dec 15:02 CET; YT from 13 Dec)
IG followers 7 · YT subs 12 · views 74,218 (IG 38,763 + YT 35,455) · 0 shares in 38 IG reels · 0 breakouts · median IG reach ≈ 1,100 (TIL-23..31), hook hold 62.4 %. TIL-37 at 23 h: 1,257 reach (1.14×), hook hold 69.5 %, 10.8 s (72 %), 2 saves — best W-lane read so far. TIL-32 at 71 h 1,024 · TIL-30 at 7 d 1,100 (IG frozen after day 1). TIL-38 posted 16:01 (no data yet).

## Checkpoint rule (Claudio, 9 Dec)
No capture in a checkpoint window → read the first capture ≥ 44 h after posting (free), state the actual age; never add snapshot runs for checkpoints. Make 8451991 fails loudly on an IG API error; still verify new IG rows exist after each run.

## Checkpoints due next
15 Dec: TIL-31 7 d · TIL-36 72 h · TIL-38 24 h. 16 Dec: TIL-33 7 d · TIL-37 72 h · TIL-39 24 h. Filled 14 Dec: TIL-30 7 d, TIL-32 72 h, TIL-37 24 h (YT n/a).

## Pending Claudio decisions
- None. Heads-up sent 13 Dec: pivot gate 27 Dec on course to trigger (0 breakouts, 0 shares since TIL-24).
