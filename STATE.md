# STATE — read this first (compact; the build run rewrites it at the end of every run, ≤ 6 KB)
Updated: 23 Dec 2026 ~17:45 EET (production run). History: CAMPAIGN_LOG / STRATEGY / EPISODES .md (append-only, never read in full).

## Cadence and publishing
- **DAILY** (Claudio, 5 Dec). Guard task posts 16:00 EET (fires 15:54) and captures stats; build task 16:07: checks the slot (fallback publish only if empty after 16:05), reads the guard capture (store 250779), builds one reel into READY.
- 23 Dec: guard published **TIL-47** stomach lining 16:00 — exec 61a4b4dd…, FB ad27bc08…, IG DhSytUnhU_q, YT 5isBEqbsVc8.
- READY now: **TIL-48** "Your skeleton is rebuilding right now." (N19, E29 r4; SHA af09f4de…; raw URL verified 200 + SHA) → guard slot **Thu 24 Dec 16:00**. TIL-35 What-If turkey PARKED (do not publish unless Claudio asks).
- Next build (24 Dec 16:07): **TIL-49 = N11 "Cracking your knuckles doesn't give you arthritis" — BINDING** (TIL-48 end card "TOMORROW: CRACKED KNUCKLES VS ARTHRITIS"). Sources to verify: Unger 1998 (Arthritis & Rheumatism letter, 60-year one-hand self-experiment, Ig Nobel 2009) + DeWeber 2011 (J Am Board Fam Med 24(2):169, PubMed 21383216, no association with hand OA). Hedge: "no link found", not "harmless"; popping sound = gas bubble in joint fluid (verify the source). Then N12 sugar.
- Store 250779: pruned 23 Dec 16:12 (48 superseded 22 Dec rows), 92 left.

## FORMAT (Claudio, 10 Dec: "Go back to normal format everyday") — normal 15 s Blender
What-If (TIL-33/34/35) STOPPED. Spec: STRATEGY.md "NEXT BUILD INSTRUCTION (10 Dec 2026 …)", template episodes/32 + 46 + 47 (brief.md), pipeline/ (voice.py → timeline.py → scene.py → overlay.py → audio_mix.py → encode.sh; ovl_follow.py composites while rendering), config.py (15.0 s, af_heart 1.10), NARRATION.md, README.md build notes, pipeline/reference/scene_ep48.py (kitchen + mom + Christmas tree, POV milk glass, bone-surface macro with osteoclast/osteoblasts, vertical femur half_ell cut-away); older refs scene_ep47/46/45/44/43/42. Elements: series pill + title, fact chips, FOLLOW pill, THE REAL SCIENCE card + red disclaimer, TOMORROW end card (binds next topic), FOLLOW pill, E22 hand in first 0.5 s, loop. Hook states the verdict in ≤ 2 s (A1). No Higgsfield.
- ep48: render ≈ 70 min for 360 frames (2 processes, 20–32 s/frame; kitchen frames with the glass are the slow ones); test stills 9–19 s. ep47 was 37 min. bpy 5.3.1 (cp313 wheel via proxy). Kokoro models into /home/claude/reel/models/.
- Build tips: TOMORROW pill text must measure ≤ ~900 px at Inter Black 36 (≈ 40 chars) or it overflows — measure before rendering. Card row labels + refs must not collide: label ≤ ~520 px at SemiBold 40 when a ref sits under it (ep48 fix). Material keyframes don't render → frame_change_pre handler. Title + chips own y 190–480 px: subject tops below 27 % of the height. Captions at ~64–73 %: keep 3D labels above. box() bakes location: give world coords; use `bar()` for anything vis-scaled; sphere(parent=) takes LOCAL coords.

## Standing rules (Claudio) — unchanged
Verified science, sources in meta.json · "⚠️ Don't try this." on caption + card (✅ only for harmless self-tests) · follow invite in video end + caption 🔔 line · caption v2 (share line + series line, no bait) · safe content (no graphic harm, no brands/real people) · no planets/space · W-lane rules (body / everyday myth-buster, verdict + source in caption, amplify hits in 48 h) · no medical advice (see-a-doctor line where health is touched) · never resend locked/registered episodes, never clear locks, webhook URL never in the repo.

## Active experiments
- **E29 care-stake premise (TIL-45..51)**: r1 TIL-45 (2 shares, 556 reach at 48 h), r2 TIL-46 (0 shares, 203 reach at 24 h, hold 50.2 %), r3 TIL-47 posted 23 Dec, r4 TIL-48 READY. Signal on 27 Dec: ≥ 2 shares across TIL-45..48 with median reach ≥ 900 (shares met by TIL-45; reach clearly not on track). If met, retest TIL-49..51; if not, drop E29 and the pivot proposal goes to Claudio. E22 standing; W-lane content rules standing.
- E31 (Claudio yes): one reel, first-hour pinned reply by Claudio — no run tool can post IG comments. Pivot draft: reports/pivot-proposal-DRAFT-2026-12-27.md.

## NEXT BUILD (20 Dec weekly check + "swap" amendment, TIL-45..51)
Order: TIL-45 = N2, TIL-46 = N17, TIL-47 = N18 (all posted), TIL-48 = N19 (READY), **TIL-49 = N11 knuckles (binding)**, then N12 sugar, N13 gum, N14 dim light, N15 5-second rule, N16 shaving (verify each); kitchen N3..N10 wait. Constants: normal 15 s Blender, E22 hand, verdict ≤ 2 s (flat verdicts hold best: TIL-43 72 %, TIL-39 70 %; TIL-45 56 %, TIL-46 50 %), source in caption, caption v2 share line + follow invite, disclaimer, safe content, no medical advice. Full text: STRATEGY.md (20 Dec).

## Winner family (rule D)
Top IG: olive-oil pool 3,285 · hot water 1,946 · mercury 1,779 · ice warship 1,739 · coffee 1,731. Low tier: space, bacteria, mantis, ice cube. Rule: YOU/your body + a kitchen or everyday object/liquid + an outcome that sounds wrong. Untaken shortlist (EPISODES.md): N3 salt in pasta water · N4 freezer shrinks ice · N5 glass condensation · N6 chilli · N7 onions · N8 mint · N9 flat soda · N10 cold drink cools you little (8 kitchen) + N11–N16.

## Latest numbers (guard capture 23 Dec 15:02 CET)
IG followers 7 · YT subs 12 · views 89,575 (IG 44,542 + YT 45,033) · IG shares 5 lifetime (TIL-42 3, TIL-45 2) · 0 breakouts · median IG reach (TIL-23..31) 1,058, hook hold 62.4 %. TIL-46 24 h 203 reach (0.19×), hold 50.2 %, 50 % watched, 0 shares, 2 saves. TIL-45 48 h 556, 2 shares. TIL-44 72 h 298. TIL-43 96 h 1,070 (hold 72.2 %). TIL-40 7 d 2 (final). IG reach flat after day 1 on every recent reel; the last 4 E29-era reels (TIL-44..46) sit at 0.19–0.53× median; YT ≈ 400–1,250 per reel.

## Checkpoint rule (Claudio, 9 Dec)
No capture in a checkpoint window → read the first capture ≥ 44 h after posting (free), state the actual age; never add snapshot runs for checkpoints. Make 8451991 fails loudly on an IG API error; still verify new IG rows exist after each run.

## Checkpoints due next
24 Dec: TIL-41 7 d · TIL-45 72 h · TIL-47 24 h. 25 Dec: TIL-42 7 d · TIL-46 72 h · TIL-48 24 h.

## Pending Claudio decisions
- 19 Dec (push): pin TIL-42 on the IG grid needs Claudio in the app — window passed.
- 17 Dec (push): check TIL-40 / Account Status in the IG app. No answer yet.
- Heads-up sent 13 Dec: pivot gate 27 Dec.
