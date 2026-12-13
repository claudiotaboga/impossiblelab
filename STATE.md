# STATE — read this first (compact; the build run rewrites it at the end of every run, ≤ 6 KB)
Updated: 12 Dec 2026 ~17:00 EET (production run). Full history stays in CAMPAIGN_LOG.md / STRATEGY.md / EPISODES.md (append-only; do not read them in full).

## Cadence and publishing
- **DAILY** (Claudio, 5 Dec). Guard task posts 16:00 EET (fires 15:54) and captures stats; build task 16:07: checks the slot (fallback publish only if empty after 16:05), reads the guard capture (store 250779), builds one reel into READY.
- 12 Dec: guard published **TIL-36** head-heat myth on time 16:00:45 — exec 13b1f6be…, FB ef617620…, IG Dg2d-ojJzW-, YT A66JKLLWAL0.
- READY now: **TIL-37** "Hot water doesn't freeze faster" (normal 15 s Blender; SHA fc51716d…; raw URL verified 200 + SHA) → guard slot **Sun 13 Dec 16:00**. TIL-35 What-If turkey PARKED (do not publish unless Claudio asks).
- Next build (13 Dec 16:07): **TIL-38 = I11 "How much of your ice cube is hidden?" — BINDING** (TIL-37 end card "TOMORROW: HOW MUCH OF YOUR ICE CUBE IS HIDDEN?"). Verify ice ≈ 917 kg/m³ vs fresh water 1,000 (≈ 92 % under) and seawater ≈ 1,025 (≈ 89–90 %) before scripting; your glass = fresh water. Verdict hook e.g. "Your ice cube is 90 % hidden." Its TOMORROW card binds TIL-39 (next shortlist item: I10 pipe → X2-c …).
- Store 250779 pruned 12 Dec (31 superseded; ≈ 70 left). The list call returns only the oldest 100 records: prune as soon as it returns 100.

## FORMAT (Claudio, 10 Dec: "Go back to normal format everyday") — normal 15 s Blender
What-If (TIL-33/34/35) STOPPED. Spec: STRATEGY.md "NEXT BUILD INSTRUCTION (10 Dec 2026 …)", template episodes/32 + 36 + 37 (brief.md), pipeline/ (voice.py → timeline.py → scene.py → overlay.py → audio_mix.py → encode.sh), config.py (15.0 s, af_heart 1.10), NARRATION.md, README.md build notes, pipeline/reference/scene_ep37.py (freezer set, cups, text readouts + emission colour via frame_change_pre handler, POV hand gripping a cup). Elements: series pill + title, fact chips, FOLLOW pill, THE REAL SCIENCE card + red disclaimer, TOMORROW end card (binds next topic), FOLLOW pill, E22 hand in first 0.5 s, loop. Hook states the verdict in ≤ 2 s (A1). No Higgsfield.
- Build tips: keyframes on material sockets don't render in this bpy build → use a frame_change_pre handler. 3D labels in the y 250–500 px band hit title/chips. Captions sit at ~64–73 % of the height: keep readouts above the subject. ep37 (small tabletop set, ~60 objects) rendered at ~10 frames/min with 2 processes (≈ 36 min). ovl_follow.py processes frames in order: re-run overlay.py on the boundary frame (179) when two processes split the range.

## Standing rules (Claudio) — unchanged
Verified science, sources in meta.json · "⚠️ Don't try this." on caption + card (✅ only for harmless self-tests) · follow invite in video end + caption 🔔 line · caption v2 (share line + series line, no bait) · safe content (no graphic harm, no brands/real people) · no planets/space · W-lane rules (body / everyday myth-buster, named second person, verdict + source in caption, amplify hits in 48 h) · never resend locked/registered episodes, never clear locks, webhook URL never in the repo.

## Active experiments
- **E25** (TIL-38..44, below). E22 PASS (standing). E19: gate not triggered, mix unchanged. W-lane + E27: read 20 Dec. What-If closed.
- Targets: ≥ 1 breakout and shares ≥ 1 per 1,000 reach by 27 Dec (now 0); pivot gate 27 Dec on course to trigger.

## NEXT BUILD (13 Dec weekly check, TIL-38..44): E25
Spoken line 1 + on-screen title involve the everyday object AND one specific other person by role (your dad / friend / barista), verdict ≤ 2 s, hook ≤ 7 words, true, no send/tag wording; caption share line names the same person. All else unchanged. E22 hand = PASS, standing. Full text: STRATEGY.md "NEXT BUILD INSTRUCTION (from 13 Dec 2026 weekly check". Read 20 Dec on TIL-38..41.

## Winner family (rule D)
Top IG reels: olive-oil pool 3,285 · mercury pool 1,779 · ice warship 1,739 · coffee 1,731 · toast 1,663 · push a ship 1,664 · egg 1,661 · heart 1,625 · candle 1,584. Low tier (≤ 600 reach): space, bacteria, mantis, phone self-test. Rule: YOU/your body + a kitchen or everyday object/liquid + an outcome that sounds wrong. Shortlist (EPISODES.md): I11 (TIL-38, binding) · I10 · X2-c · I3 · V12 · I7 · N1 · N2 (8 untaken).

## Latest numbers (weekly capture 13 Dec 10:07 CET)
IG followers 7 · YT subs 12 · views 72,258 (IG 36,815 + YT 35,443) · 0 shares in 35 IG reels · 0 breakouts · median IG reach 1,024, hook hold 62.4 %, YT 1,139. Reels TIL-27..36 (except What-If TIL-33, 116) sit at 990–1,200 reach.

## Checkpoint rule (Claudio, 9 Dec)
No capture in a checkpoint window → read the first capture ≥ 44 h after posting (free), state the actual age; never add snapshot runs for checkpoints. Make 8451991 fails loudly on an IG API error; still verify new IG rows exist after each run.

## Checkpoints due next
14 Dec: TIL-30 7 d · TIL-32 72 h · TIL-37 24 h. 15 Dec: TIL-31 7 d · TIL-36 72 h. Filled 13 Dec (weekly): TIL-29 7 d, TIL-34 72 h, TIL-36 24 h (19 h).

## Pending Claudio decisions
- None. Heads-up sent 13 Dec: pivot gate 27 Dec on course to trigger (0 breakouts, 0 shares since TIL-24).
