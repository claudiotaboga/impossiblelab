# STATE — read this first (compact; the build run rewrites it at the end of every run, ≤ 6 KB)
Updated: 20 Dec 2026 ~17:20 EET (production run). History: CAMPAIGN_LOG / STRATEGY / EPISODES .md (append-only, never read in full).

## Cadence and publishing
- **DAILY** (Claudio, 5 Dec). Guard task posts 16:00 EET (fires 15:54) and captures stats; build task 16:07: checks the slot (fallback publish only if empty after 16:05), reads the guard capture (store 250779), builds one reel into READY.
- 20 Dec: guard published **TIL-44** wet shirt 16:00 — exec 0f393003…, FB a82e0330…, IG DhLEWP1xKA2, YT AwpSsS5GnGk.
- READY now: **TIL-45** "Cold alone can't give you colds." (N2, E29 r1; SHA 7c4f01d1…; raw URL verified 200 + SHA) → guard slot **Mon 21 Dec 16:00**. TIL-35 What-If turkey PARKED (do not publish unless Claudio asks).
- Next build (21 Dec 16:07): **TIL-46 = N17 "Your voice sounds different on a recording" (air + bone conduction) — BINDING** (TIL-45 end card "TOMORROW: YOUR VOICE ON A RECORDING"). Verified 20 Dec (Scientific American); no dB/frequency numbers; wording limits in EPISODES.md N17. Its TOMORROW card binds TIL-47 = N18 (stomach lining ≈ 3 d).
- Store 250779: pruned 20 Dec 17:00, 86 left.

## FORMAT (Claudio, 10 Dec: "Go back to normal format everyday") — normal 15 s Blender
What-If (TIL-33/34/35) STOPPED. Spec: STRATEGY.md "NEXT BUILD INSTRUCTION (10 Dec 2026 …)", template episodes/32 + 43 + 44 (brief.md), pipeline/ (voice.py → timeline.py → scene.py → overlay.py → audio_mix.py → encode.sh), config.py (15.0 s, af_heart 1.10), NARRATION.md, README.md build notes, pipeline/reference/scene_ep45.py (snowy street, dad + worn scarf torus, camera-space scarf hand, joined virus meshes instanced by copy(), sofa room with 3 seated figures, nose-lining set with vesicle spheres + pink/blue lining swap), scene_ep44/43/42/41/40.py (street + rain, rink + skater, jointed poses + jars, kitchen macro, ground cut-away). Elements: series pill + title, fact chips, FOLLOW pill, THE REAL SCIENCE card + red disclaimer, TOMORROW end card (binds next topic), FOLLOW pill, E22 hand in first 0.5 s, loop. Hook states the verdict in ≤ 2 s (A1). No Higgsfield.
- ep45: render ≈ 40 min for 360 frames (2 processes, 9–17 s/frame). bpy now 5.3.1 (cp313 wheel; save it under its real wheel filename or pip refuses it). Kokoro onnx download can truncate: check size 325,532,387 B. Check composited stills before the full render; hide 3D labels once the card starts (t ≥ CARD_START).
- Build tips: keyframes on material sockets don't render in this bpy build → frame_change_pre handler. Title + chips own y 190–480 px: body shots need the head top below 27 % of the height. Captions at ~64–73 %: keep readouts above the subject. Put 3D labels in front of particle paths (steam). box() bakes location: give world coords.

## Standing rules (Claudio) — unchanged
Verified science, sources in meta.json · "⚠️ Don't try this." on caption + card (✅ only for harmless self-tests) · follow invite in video end + caption 🔔 line · caption v2 (share line + series line, no bait) · safe content (no graphic harm, no brands/real people) · no planets/space · W-lane rules (body / everyday myth-buster, named second person, verdict + source in caption, amplify hits in 48 h) · never resend locked/registered episodes, never clear locks, webhook URL never in the repo.

## Active experiments
- **E29 care-stake premise (TIL-45..51)** selected 20 Dec: verdict corrects a belief viewers would repeat to/about someone they care about (parent, sibling, child; body/health/everyday safety) with a quotable number. Signal on 27 Dec: ≥ 2 shares across TIL-45..48 with median reach ≥ 900. E25 closed (not passed), E27 closed, E22 standing, W-lane content rules standing (no reach lift). Pivot gate 27 Dec: 0 breakouts holds; proposal to Claudio.

- E31 (Claudio yes): one reel, first-hour pinned reply by Claudio. Pivot draft: reports/pivot-proposal-DRAFT-2026-12-27.md.

## NEXT BUILD (20 Dec weekly check, TIL-45..51)
Order: TIL-45 = N2 (BUILT 20 Dec), then N17 voice (TIL-46, binding), N18 stomach lining, N19 skeleton (verified, wording limits in EPISODES.md), then N11..N16 (verify each); kitchen N3..N10 wait. Constants: normal 15 s Blender, E22 hand, verdict ≤ 2 s, source in caption, caption v2 share line + follow invite, disclaimer, safe content, no medical advice. Hook may use a person by role where natural, not required. Full text: STRATEGY.md (20 Dec).

## Winner family (rule D)
Top IG: olive-oil pool 3,285 · hot water 1,944 · mercury 1,779 · ice warship 1,739 · coffee 1,731. Low tier: space, bacteria, mantis, ice cube. Rule: YOU/your body + a kitchen or everyday object/liquid + an outcome that sounds wrong. Shortlist (EPISODES.md): N2 built TIL-45 · N3 salt in pasta water · N4 freezer shrinks ice · N5 glass condensation · N6 chilli · N7 onions · N8 mint · N9 flat soda · N10 cold drink cools you little (8 kitchen + N11–N19 untaken).

## Latest numbers (guard capture 20 Dec 15:02 CET)
IG followers 7 · YT subs 12 · views 86,192 (IG 43,256 + YT 42,936) · IG shares: 3 (all TIL-42) · 0 breakouts · median IG reach (TIL-23..31) 1,058, hook hold 62.4 %. TIL-43 24 h 1,069 reach (1.01×), hold 72.2 % (best), 83 % watched, 0 shares. TIL-42 48 h 513, 3 shares. TIL-41 72 h 608. TIL-40 4 d still 2 (YT 1,244). TIL-37 7 d 1,260.

## Checkpoint rule (Claudio, 9 Dec)
No capture in a checkpoint window → read the first capture ≥ 44 h after posting (free), state the actual age; never add snapshot runs for checkpoints. Make 8451991 fails loudly on an IG API error; still verify new IG rows exist after each run.

## Checkpoints due next
21 Dec: TIL-38 7 d · TIL-42 72 h · TIL-44 24 h. 22 Dec: TIL-39 7 d · TIL-43 72 h · TIL-45 24 h.

## Pending Claudio decisions
- 19 Dec (push): TIL-42 got the first IG shares — W-lane "amplify within 48 h" (pin TIL-42 on the IG grid, by Sun 20 Dec 16:00) needs Claudio in the app.
- 17 Dec (push): check TIL-40 / Account Status in the IG app. No answer yet.
- Heads-up sent 13 Dec: pivot gate 27 Dec.
