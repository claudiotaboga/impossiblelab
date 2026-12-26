# STATE — read this first (compact; the build run rewrites it at the end of every run, ≤ 6 KB)
Updated: 26 Dec 2026 ~17:45 EET (production run). History: CAMPAIGN_LOG / STRATEGY / EPISODES .md (append-only, never read in full).

## Cadence and publishing
- **DAILY** (Claudio, 5 Dec). Guard task posts 16:00 EET (fires 15:54) and captures stats; build task 16:07: checks the slot (fallback publish only if empty after 16:05), reads the guard capture (store 250779), builds one reel into READY.
- 26 Dec: guard published **TIL-50** sugar 16:00 — exec b27a25e6…, FB 9a81d9e5…, IG DhahHy1IOMK, YT 3OJWA8t8qnw.
- READY now: **TIL-51** "Swallowed gum doesn't stay seven years." (N13, E29 r7; SHA 85c6dcaf…; raw URL verified 200 + SHA) → guard slot **Sun 27 Dec 16:00**. TIL-35 What-If turkey PARKED (do not publish unless Claudio asks).
- Next build (27 Dec 16:07): **TIL-52 = N5 "The water on your cold glass isn't leaking from your drink" — BINDING** (TIL-51 end card "TOMORROW: YOUR WET GLASS ISN'T LEAKING"). Verify: NOAA/NWS dew point (air cooled below its dew point → water vapour condenses on the cold surface); a dry glass of the same cold drink in a sealed/dry case stays dry; hedge humidity; "⚠️ Don't try this." line or ✅ harmless self-test variant (E24). Apply the 27 Dec weekly check / Claudio's pivot decision if it overrides.
- Store 250779: pruned 26 Dec 16:12 (48 superseded 25 Dec rows), 98 left.

## FORMAT (Claudio, 10 Dec: "Go back to normal format everyday") — normal 15 s Blender
What-If (TIL-33/34/35) STOPPED. Spec: STRATEGY.md "NEXT BUILD INSTRUCTION (10 Dec 2026 …)", template episodes/32 + 50 + 51 (brief.md), pipeline/ (voice.py → timeline.py → scene.py → overlay.py → audio_mix.py → encode.sh; ovl_follow.py composites while rendering), config.py (15.0 s, af_heart 1.10), NARRATION.md, README.md build notes, pipeline/reference/scene_ep51.py (ep50 kitchen + mom + `kid()` + tree; POV gum stick; gut set: `half_ell` stomach, food spheres shrinking, serpentine gut from `cyl_between` + `bend_pts`, ball moved by `along(s)`, clump + red ring); older refs scene_ep50/49/48/47/46. Hook states the verdict in ≤ 2 s (A1). No Higgsfield.
- ep51: SPP 6, 2 processes ≈ 22 s/frame each → 360 frames ≈ 60 (+ 3 min fix) min. Kokoro: 43 words fit (card 1.90 s); ep50's 42-word draft overran because of longer words — check timeline.py, don't count words only. Labels below ~62 % of the height hit captions; edge labels get cut — test stills first.
- Build tips: TOMORROW pill text must measure ≤ ~900 px at Inter Black 36 (≈ 40 chars) (measure). Card row labels ≤ ~400 px at SemiBold 40. Material keyframes don't render → frame_change_pre handler. Title + chips own y 190–480 px: subject tops below 27 % of the height. Captions at ~64–73 %. box() bakes location: give world coords; use `bar()` for anything vis-scaled; sphere(parent=) takes LOCAL coords. bpy 5.3.1 cp313 wheel via proxy; Kokoro models into /home/claude/reel/models/.

## Standing rules (Claudio) — unchanged
Verified science, sources in meta.json · "⚠️ Don't try this." on caption + card (✅ only for harmless self-tests) · follow invite in video end + caption 🔔 line · caption v2 (share line + series line, no bait) · safe content (no graphic harm, no brands/real people) · no planets/space · W-lane rules (body / everyday myth-buster, verdict + source in caption, amplify hits in 48 h) · no medical advice (see-a-doctor line where health is touched) · never resend locked/registered episodes, never clear locks, webhook URL never in the repo.

## Active experiments
- **E29 care-stake premise (TIL-45..51) — ends with TIL-51**: reach r1 TIL-45 556 (2 shares), r2 TIL-46 205, r3 TIL-47 441 (72 h), r4 TIL-48 110 (48 h), r5 TIL-49 116 (24 h, hold 32.8 % = lowest ever), r6 TIL-50 posted 26 Dec, r7 TIL-51 READY. 27 Dec gate: shares met, **reach gate failed (median ≈ 205–323)** → weekly check 27 Dec drops E29 and sends the pivot proposal to Claudio (draft reports/pivot-proposal-DRAFT-2026-12-27.md). E22 standing; W-lane content rules standing.
- 26 Dec stats adjustment (one, logged): TOMORROW moved from N14 dim light to kitchen physics N5 — evidence: TIL-46..49 reach 205/441/110/116 vs TIL-39/41/43 object-physics 1,127/1,129/1,071.
- E31 (Claudio yes): one reel, first-hour pinned reply by Claudio — no run tool can post IG comments.

## NEXT BUILD
TIL-52 = N5 (binding). Then kitchen physics N3 salt in pasta water · N4 freezer shrinks ice · N9 flat soda · N10 cold drink cools you little · N6 chilli · N7 onions · N8 mint; body items N14 dim light, N15 5-second rule, N16 shaving wait (verify each). Constants as in Standing rules + E22 hand, verdict ≤ 2 s. The 27 Dec weekly check may rewrite this.

## Winner family (rule D)
Top IG: olive-oil pool 3,285 · hot water 1,947 · mercury 1,779 · ice warship 1,739 · coffee 1,731 · skates 1,531. Low tier: space, bacteria, mantis, ice cube, E29 body-cell reels. Rule: YOU/your body + a kitchen or everyday object/liquid + an outcome that sounds wrong; object you can SEE beats invisible body process.

## Latest numbers (guard capture 26 Dec 15:01 CET)
IG followers 7 · YT subs 12 · views ≈ 91,850 (IG ≈ 45,384 + YT ≈ 46,465) · IG shares 5 lifetime (TIL-42 3, TIL-45 2) · 0 breakouts · median IG reach (TIL-23..31) 1,058, hook hold 62.4 %. TIL-49 24 h 116 reach (0.11×), hold 32.8 %, watch 4.4 s = 29 %, 0 shares. TIL-47 72 h 441. TIL-43 7 d 1,071, hold 72.1 %, watch 82 % (final). IG reach flat after day 1 on every reel.

## Checkpoint rule (Claudio, 9 Dec)
No capture in a checkpoint window → read the first capture ≥ 44 h after posting (free), state the actual age; never add snapshot runs for checkpoints. 

## Checkpoints due next
27 Dec: TIL-44 7 d · TIL-48 72 h · TIL-50 24 h (+ weekly check / pivot gate). 28 Dec: TIL-45 7 d · TIL-49 72 h · TIL-51 24 h.

## Pending Claudio decisions
- 17 Dec (push): check TIL-40 / Account Status in the IG app. No answer yet.
- Pivot gate 27 Dec (weekly check sends the proposal).
