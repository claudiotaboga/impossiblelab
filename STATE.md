# STATE — read this first (compact; the build run rewrites it at the end of every run, ≤ 6 KB)
Updated: 24 Dec 2026 ~17:20 EET (production run). History: CAMPAIGN_LOG / STRATEGY / EPISODES .md (append-only, never read in full).

## Cadence and publishing
- **DAILY** (Claudio, 5 Dec). Guard task posts 16:00 EET (fires 15:54) and captures stats; build task 16:07: checks the slot (fallback publish only if empty after 16:05), reads the guard capture (store 250779), builds one reel into READY.
- 24 Dec: guard published **TIL-48** skeleton 16:00 — exec f840427f…, FB a179ee5f…, IG DhVXiyChz7E, YT otMXGlxROQw.
- READY now: **TIL-49** "Knuckle cracking doesn't cause arthritis." (N11, E29 r5; SHA d62717b0…; raw URL verified 200 + SHA) → guard slot **Fri 25 Dec 16:00**. TIL-35 What-If turkey PARKED (do not publish unless Claudio asks).
- Next build (25 Dec 16:07): **TIL-50 = N12 "Sugar doesn't make kids hyper" — BINDING** (TIL-49 end card "TOMORROW: DOES SUGAR MAKE KIDS HYPER?"). Verify: Wolraich, Wilson & White 1995 JAMA 274(20):1617 meta-analysis (verify the trial count; queue says 23), Hoover & Milich 1994 (parents' expectation). Hedge: "no effect found in blinded trials"; no medical advice. Then N13 gum.
- Store 250779: pruned 24 Dec 16:10 (48 superseded 23 Dec rows), 94 left.

## FORMAT (Claudio, 10 Dec: "Go back to normal format everyday") — normal 15 s Blender
What-If (TIL-33/34/35) STOPPED. Spec: STRATEGY.md "NEXT BUILD INSTRUCTION (10 Dec 2026 …)", template episodes/32 + 46 + 47 (brief.md), pipeline/ (voice.py → timeline.py → scene.py → overlay.py → audio_mix.py → encode.sh; ovl_follow.py composites while rendering), config.py (15.0 s, af_heart 1.10), NARRATION.md, README.md build notes, pipeline/reference/scene_ep49.py (kitchen + dad + Christmas tree, POV milk glass, knuckle-joint cut-away with gas cavity, two upright hands, 2-bar chart); older refs scene_ep48/47/46/45/44/43/42. Hook states the verdict in ≤ 2 s (A1). No Higgsfield.
- ep49: render ≈ 48 min for 360 frames (2 processes, 20–38 s/frame; kitchen frames with the glass slowest); test stills 5–10 s. Kokoro ran slow on ep49 words: 45 words overran — expect ~38 words max when lines carry long words. bpy 5.3.1 (cp313 wheel via proxy). Kokoro models into /home/claude/reel/models/.
- Build tips: TOMORROW pill text must measure ≤ ~900 px at Inter Black 36 (≈ 40 chars) or it overflows — measure before rendering. Card row labels + refs must not collide: keep labels ≤ ~400 px at SemiBold 40 when a ref sits under it (ep48 + ep49 fixes). Material keyframes don't render → frame_change_pre handler. Title + chips own y 190–480 px: subject tops below 27 % of the height. Captions at ~64–73 %: keep 3D labels above. box() bakes location: give world coords; use `bar()` for anything vis-scaled; sphere(parent=) takes LOCAL coords.

## Standing rules (Claudio) — unchanged
Verified science, sources in meta.json · "⚠️ Don't try this." on caption + card (✅ only for harmless self-tests) · follow invite in video end + caption 🔔 line · caption v2 (share line + series line, no bait) · safe content (no graphic harm, no brands/real people) · no planets/space · W-lane rules (body / everyday myth-buster, verdict + source in caption, amplify hits in 48 h) · no medical advice (see-a-doctor line where health is touched) · never resend locked/registered episodes, never clear locks, webhook URL never in the repo.

## Active experiments
- **E29 care-stake premise (TIL-45..51)**: r1 TIL-45 (2 shares, 556 reach at 71 h), r2 TIL-46 (0 shares, 205 at 47 h, hold 50.2 %), r3 TIL-47 (0 shares, 440 at 23 h, hold 55.3 %), r4 TIL-48 posted 24 Dec, r5 TIL-49 READY. Signal on 27 Dec: ≥ 2 shares across TIL-45..48 with median reach ≥ 900 — shares met (TIL-45), **reach gate cannot be met** (median 440). Expect: drop E29 on 27 Dec and send the pivot proposal to Claudio. E22 standing; W-lane content rules standing.
- E31 (Claudio yes): one reel, first-hour pinned reply by Claudio — no run tool can post IG comments. Pivot draft: reports/pivot-proposal-DRAFT-2026-12-27.md.

## NEXT BUILD (20 Dec weekly check + "swap" amendment, TIL-45..51)
Order: TIL-45 = N2, TIL-46 = N17, TIL-47 = N18 (all posted), TIL-48 = N19 (posted), TIL-49 = N11 (READY), **TIL-50 = N12 sugar (binding)**, then N13 gum, N14 dim light, N15 5-second rule, N16 shaving (verify each); kitchen N3..N10 wait. Constants: normal 15 s Blender, E22 hand, verdict ≤ 2 s, source in caption, caption v2 share line + follow invite, disclaimer, safe content, no medical advice. Full text: STRATEGY.md (20 Dec).

## Winner family (rule D)
Top IG: olive-oil pool 3,285 · hot water 1,946 · mercury 1,779 · ice warship 1,739 · coffee 1,731. Low tier: space, bacteria, mantis, ice cube. Rule: YOU/your body + a kitchen or everyday object/liquid + an outcome that sounds wrong. Untaken shortlist (EPISODES.md): N3 salt in pasta water · N4 freezer shrinks ice · N5 glass condensation · N6 chilli · N7 onions · N8 mint · N9 flat soda · N10 cold drink cools you little (8 kitchen) + N11–N16.

## Latest numbers (guard capture 24 Dec 15:02 CET)
IG followers 7 · YT subs 12 · views 90,593 (IG 45,130 + YT 45,463) · IG shares 5 lifetime (TIL-42 3, TIL-45 2) · 0 breakouts · median IG reach (TIL-23..31) 1,058, hook hold 62.4 %. TIL-47 24 h 440 reach (0.42×), hold 55.3 %, 46 % watched, 0 shares. TIL-46 48 h 205. TIL-45 72 h 556, 2 shares. TIL-41 7 d 608 (final). IG reach flat after day 1 on every recent reel; E29 reels TIL-45..47 at 0.19–0.53× median.

## Checkpoint rule (Claudio, 9 Dec)
No capture in a checkpoint window → read the first capture ≥ 44 h after posting (free), state the actual age; never add snapshot runs for checkpoints. Verify new IG rows exist after each 8451991 run.

## Checkpoints due next
25 Dec: TIL-42 7 d · TIL-46 72 h · TIL-48 24 h. 26 Dec: TIL-43 7 d · TIL-47 72 h · TIL-49 24 h.

## Pending Claudio decisions
- 17 Dec (push): check TIL-40 / Account Status in the IG app. No answer yet.
- Heads-up sent 13 Dec: pivot gate 27 Dec.
