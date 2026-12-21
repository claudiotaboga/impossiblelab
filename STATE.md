# STATE — read this first (compact; the build run rewrites it at the end of every run, ≤ 6 KB)
Updated: 21 Dec 2026 ~17:10 EET (production run). History: CAMPAIGN_LOG / STRATEGY / EPISODES .md (append-only, never read in full).

## Cadence and publishing
- **DAILY** (Claudio, 5 Dec). Guard task posts 16:00 EET (fires 15:54) and captures stats; build task 16:07: checks the slot (fallback publish only if empty after 16:05), reads the guard capture (store 250779), builds one reel into READY.
- 21 Dec: guard published **TIL-45** cold/colds 16:00 — exec 491c6bd0…, FB 7ec58ff3…, IG DhNpIfBiXdN, YT MrriMKE-SrI (FB caption has one typo "hypermia"; not retried).
- READY now: **TIL-46** "Others hear your recorded voice." (N17, E29 r2; SHA 5c7357f4…; raw URL verified 200 + SHA) → guard slot **Tue 22 Dec 16:00**. TIL-35 What-If turkey PARKED (do not publish unless Claudio asks).
- Next build (22 Dec 16:07): **TIL-47 = N18 "The surface lining of your stomach is new in about 3 days" — BINDING** (TIL-46 end card "TOMORROW: A NEW STOMACH LINING IN 3 DAYS"). Verified 20 Dec (PMC2816264 / Stevens: surface + pit mucous cells ≈ 3 d); say "surface lining", never "the whole stomach"; do not use "3–5 days". Its TOMORROW card binds TIL-48 = N19 (skeleton ≈ 10 %/yr, wording limits in EPISODES.md).
- Store 250779: pruned 21 Dec 17:00, 88 left.

## FORMAT (Claudio, 10 Dec: "Go back to normal format everyday") — normal 15 s Blender
What-If (TIL-33/34/35) STOPPED. Spec: STRATEGY.md "NEXT BUILD INSTRUCTION (10 Dec 2026 …)", template episodes/32 + 45 + 46 (brief.md), pipeline/ (voice.py → timeline.py → scene.py → overlay.py → audio_mix.py → encode.sh; ovl_follow.py composites while rendering), config.py (15.0 s, af_heart 1.10), NARRATION.md, README.md build notes, pipeline/reference/scene_ep46.py (living room + seated mom, camera-parented POV hand + phone with waveform bars, coronal head cut-away from bisected half-ellipsoids, Bézier dot paths, vis-safe `bar()` helper, torus sound rings), scene_ep45/44/43/42 (snow street + dad, rain, rink, jointed poses, jars). Elements: series pill + title, fact chips, FOLLOW pill, THE REAL SCIENCE card + red disclaimer, TOMORROW end card (binds next topic), FOLLOW pill, E22 hand in first 0.5 s, loop. Hook states the verdict in ≤ 2 s (A1). No Higgsfield.
- ep46: render ≈ 32 min for 360 frames (2 processes, 9–12 s/frame); test stills ≈ 4 s. bpy 5.3.1 (cp313 wheel via proxy, keep its real filename). Kokoro models into /home/claude/reel/models/ (onnx 325,532,387 B).
- Build tips: keyframes on material sockets don't render → frame_change_pre handler. Title + chips own y 190–480 px: subject tops below 27 % of the height. Captions at ~64–73 %: keep 3D labels above. box() bakes location: give world coords; use `bar()` for anything vis-scaled.

## Standing rules (Claudio) — unchanged
Verified science, sources in meta.json · "⚠️ Don't try this." on caption + card (✅ only for harmless self-tests) · follow invite in video end + caption 🔔 line · caption v2 (share line + series line, no bait) · safe content (no graphic harm, no brands/real people) · no planets/space · W-lane rules (body / everyday myth-buster, verdict + source in caption, amplify hits in 48 h) · never resend locked/registered episodes, never clear locks, webhook URL never in the repo.

## Active experiments
- **E29 care-stake premise (TIL-45..51)**, r1 TIL-45 posted 21 Dec, r2 TIL-46 READY. Signal on 27 Dec: ≥ 2 shares across TIL-45..48 with median reach ≥ 900; else drop E29 and the pivot proposal goes to Claudio. E22 standing; W-lane content rules standing.
- E31 (Claudio yes): one reel (suggested TIL-45), first-hour pinned reply by Claudio — no run tool can post IG comments. Pivot draft: reports/pivot-proposal-DRAFT-2026-12-27.md.

## NEXT BUILD (20 Dec weekly check + "swap" amendment, TIL-45..51)
Order: TIL-45 = N2 (posted), TIL-46 = N17 (BUILT 21 Dec), **TIL-47 = N18 (binding)**, TIL-48 = N19, then N11 knuckles, N12 sugar, N13 gum, N14 dim light, N15 5-second rule, N16 shaving (verify each); kitchen N3..N10 wait. Constants: normal 15 s Blender, E22 hand, verdict ≤ 2 s, source in caption, caption v2 share line + follow invite, disclaimer, safe content, no medical advice (see-a-doctor line where health is touched). Full text: STRATEGY.md (20 Dec).

## Winner family (rule D)
Top IG: olive-oil pool 3,285 · hot water 1,946 · mercury 1,779 · ice warship 1,739 · coffee 1,731. Low tier: space, bacteria, mantis, ice cube. Rule: YOU/your body + a kitchen or everyday object/liquid + an outcome that sounds wrong. Untaken shortlist (EPISODES.md): N3 salt in pasta water · N4 freezer shrinks ice · N5 glass condensation · N6 chilli · N7 onions · N8 mint · N9 flat soda · N10 cold drink cools you little (8 kitchen) + N11–N16, N18, N19.

## Latest numbers (guard capture 21 Dec 15:01 CET)
IG followers 7 · YT subs 12 · views 87,349 (IG 43,609 + YT 43,740) · IG shares: 3 (all TIL-42) · 0 breakouts · median IG reach (TIL-23..31) 1,058, hook hold 62.4 %. TIL-44 24 h 296 reach (0.28×), hold 61.9 %, 47 % watched, 0 shares. TIL-43 48 h 1,069 (flat), hold 72.2 %. TIL-42 72 h 513, 3 shares. TIL-38 7 d 104. IG reach is flat after day 1 on every recent reel.

## Checkpoint rule (Claudio, 9 Dec)
No capture in a checkpoint window → read the first capture ≥ 44 h after posting (free), state the actual age; never add snapshot runs for checkpoints. Make 8451991 fails loudly on an IG API error; still verify new IG rows exist after each run.

## Checkpoints due next
22 Dec: TIL-39 7 d · TIL-43 72 h · TIL-45 24 h. 23 Dec: TIL-40 7 d · TIL-44 72 h · TIL-46 24 h.

## Pending Claudio decisions
- 19 Dec (push): pin TIL-42 on the IG grid (W-lane "amplify within 48 h") needs Claudio in the app — window passed.
- 17 Dec (push): check TIL-40 / Account Status in the IG app. No answer yet.
- Heads-up sent 13 Dec: pivot gate 27 Dec.
