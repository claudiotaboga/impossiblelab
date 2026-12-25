# STATE — read this first (compact; the build run rewrites it at the end of every run, ≤ 6 KB)
Updated: 25 Dec 2026 ~17:50 EET (production run). History: CAMPAIGN_LOG / STRATEGY / EPISODES .md (append-only, never read in full).

## Cadence and publishing
- **DAILY** (Claudio, 5 Dec). Guard task posts 16:00 EET (fires 15:54) and captures stats; build task 16:07: checks the slot (fallback publish only if empty after 16:05), reads the guard capture (store 250779), builds one reel into READY.
- 25 Dec: guard published **TIL-49** knuckles 16:00 — exec b8463388…, FB cabcba78…, IG DhX8YdUhxML, YT YBGQ3lFeURg.
- READY now: **TIL-50** "Sugar doesn't make kids hyper." (N12, E29 r6; SHA 558c0b92…; raw URL verified 200 + SHA) → guard slot **Sat 26 Dec 16:00**. TIL-35 What-If turkey PARKED (do not publish unless Claudio asks).
- Next build (26 Dec 16:07): **TIL-51 = N13 "Swallowed gum doesn't stay 7 years" — BINDING** (TIL-50 end card "TOMORROW: SWALLOWED GUM, 7 YEARS?"). Verify: NIH/NIDDK or Cleveland Clinic / paediatric source (gum base indigestible, passes in days); hedge rare child blockages (Milov 1998 Pediatrics, large amounts + other objects); "⚠️ Don't try this." + no medical advice. Then N14 dim light.
- Store 250779: pruned 25 Dec 16:12 (48 superseded 24 Dec rows), 96 left.

## FORMAT (Claudio, 10 Dec: "Go back to normal format everyday") — normal 15 s Blender
What-If (TIL-33/34/35) STOPPED. Spec: STRATEGY.md "NEXT BUILD INSTRUCTION (10 Dec 2026 …)", template episodes/32 + 46 + 47 (brief.md), pipeline/ (voice.py → timeline.py → scene.py → overlay.py → audio_mix.py → encode.sh; ovl_follow.py composites while rendering), config.py (15.0 s, af_heart 1.10), NARRATION.md, README.md build notes, pipeline/reference/scene_ep50.py (kitchen + seated mom + standing `kid()` + Christmas tree, POV cupcake `cupcake()`, blind-test set with two kids, 2-bar chart, red zigzag ring); older refs scene_ep49/48/47/46/45/44/43/42. Hook states the verdict in ≤ 2 s (A1). No Higgsfield.
- ep50: SPP 6 ran 32 s/frame per process (≈ 95 min) → SPP 4: 18–25 s/frame, 360 frames ≈ 67 min (2 processes + a 3rd descending from 359 when the first half ends). Kokoro: 42 words overran, 39 fit (card 1.57 s). Polling tip: repeated identical bash poll commands returned cached output — vary the command text. 3D labels in the lower half of a shot (below ~62 % of the height) collide with captions. bpy 5.3.1 (cp313 wheel via proxy). Kokoro models into /home/claude/reel/models/.
- Build tips: TOMORROW pill text must measure ≤ ~900 px at Inter Black 36 (≈ 40 chars) or it overflows — measure before rendering. Card row labels + refs must not collide: keep labels ≤ ~400 px at SemiBold 40 when a ref sits under it (ep48 + ep49 fixes). Material keyframes don't render → frame_change_pre handler. Title + chips own y 190–480 px: subject tops below 27 % of the height. Captions at ~64–73 %: keep 3D labels above. box() bakes location: give world coords; use `bar()` for anything vis-scaled; sphere(parent=) takes LOCAL coords.

## Standing rules (Claudio) — unchanged
Verified science, sources in meta.json · "⚠️ Don't try this." on caption + card (✅ only for harmless self-tests) · follow invite in video end + caption 🔔 line · caption v2 (share line + series line, no bait) · safe content (no graphic harm, no brands/real people) · no planets/space · W-lane rules (body / everyday myth-buster, verdict + source in caption, amplify hits in 48 h) · no medical advice (see-a-doctor line where health is touched) · never resend locked/registered episodes, never clear locks, webhook URL never in the repo.

## Active experiments
- **E29 care-stake premise (TIL-45..51)**: reach r1 TIL-45 556 (2 shares), r2 TIL-46 205 (72 h), r3 TIL-47 441 (48 h), r4 TIL-48 110 (24 h, hold 50.9 %), r5 TIL-49 posted 25 Dec, r6 TIL-50 READY. 27 Dec signal (≥ 2 shares across TIL-45..48 AND median reach ≥ 900): shares met, **reach gate failed (median 323)** → weekly check 27 Dec drops E29 and sends the pivot proposal to Claudio (draft reports/pivot-proposal-DRAFT-2026-12-27.md). E22 standing; W-lane content rules standing.
- E31 (Claudio yes): one reel, first-hour pinned reply by Claudio — no run tool can post IG comments.

## NEXT BUILD (20 Dec weekly check + "swap" amendment, TIL-45..51)
Order: TIL-45..49 = N2, N17, N18, N19, N11 (all posted), TIL-50 = N12 (READY), **TIL-51 = N13 gum (binding)**, then N14 dim light, N15 5-second rule, N16 shaving (verify each); kitchen N3..N10 wait. Constants: normal 15 s Blender, E22 hand, verdict ≤ 2 s, source in caption, caption v2 share line + follow invite, disclaimer, safe content, no medical advice. Full text: STRATEGY.md (20 Dec).

## Winner family (rule D)
Top IG: olive-oil pool 3,285 · hot water 1,946 · mercury 1,779 · ice warship 1,739 · coffee 1,731. Low tier: space, bacteria, mantis, ice cube. Rule: YOU/your body + a kitchen or everyday object/liquid + an outcome that sounds wrong. Untaken shortlist (EPISODES.md): N3 salt in pasta water · N4 freezer shrinks ice · N5 glass condensation · N6 chilli · N7 onions · N8 mint · N9 flat soda · N10 cold drink cools you little (8 kitchen) + N13–N16.

## Latest numbers (guard capture 25 Dec 15:01 CET)
IG followers 7 · YT subs 12 · views ≈ 90,950 (IG ≈ 45,256 + YT 45,696) · IG shares 5 lifetime (TIL-42 3, TIL-45 2) · 0 breakouts · median IG reach (TIL-23..31) 1,058, hook hold 62.4 %. TIL-48 24 h 110 reach (0.10×), hold 50.9 %, 33 % watched, 0 shares. TIL-47 48 h 441. TIL-46 72 h 205. TIL-42 7 d 513 (final). IG reach flat after day 1 on every reel; E29 reels TIL-45..48 at 0.10–0.53× median.

## Checkpoint rule (Claudio, 9 Dec)
No capture in a checkpoint window → read the first capture ≥ 44 h after posting (free), state the actual age; never add snapshot runs for checkpoints. Verify new IG rows exist after each 8451991 run.

## Checkpoints due next
26 Dec: TIL-43 7 d · TIL-47 72 h · TIL-49 24 h. 27 Dec: TIL-44 7 d · TIL-48 72 h · TIL-50 24 h (+ weekly check / pivot gate).

## Pending Claudio decisions
- 17 Dec (push): check TIL-40 / Account Status in the IG app. No answer yet.
- Heads-up sent 13 Dec: pivot gate 27 Dec.
