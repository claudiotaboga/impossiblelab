# STATE — read this first (compact; the build run rewrites it at the end of every run, ≤ 6 KB)
Updated: 10 Dec 2026 ~16:50 EET (Claudio: back to normal format). Full history stays in CAMPAIGN_LOG.md / STRATEGY.md / EPISODES.md (append-only; do not read them in full).

## Cadence and publishing
- **DAILY** (Claudio, 5 Dec). Guard task posts 16:00 EET (fires 15:54) and captures stats; build task 16:07: checks the slot (fallback publish only if empty after 16:05), reads the guard capture (store 250779), builds one reel into READY.
- 10 Dec: guard published **TIL-34** spoons on time 16:00:58 — exec d7951603…, FB bb1005a3…, IG DgxUa5ehHag, YT SRO0mwQltFI.
- READY now: **TIL-32** paper boat vs cargo ship (normal 15 s Blender; end pill patched to "A NEW IMPOSSIBLE EXPERIMENT EVERY DAY"; SHA bde75151…) → guard slot **Fri 11 Dec 16:00**. TIL-35 What-If turkey PARKED (do not publish unless Claudio asks).
- Next build (11 Dec 16:07): **TIL-36, normal Blender format**, first buildable winner-family shortlist item (X1-b head heat → I6 hot water → I11 ice cube → I10 pipe …); its TOMORROW card binds TIL-37.
- Store 250779 pruned 10 Dec (48 superseded; ≈ 69 left). The list call returns only the oldest 100 records: prune as soon as it returns 100.

## FORMAT (Claudio, 10 Dec: "Go back to normal format everyday") — normal 15 s Blender from the 11 Dec slot
What-If (9–10 Dec, TIL-33/34/35) is STOPPED. Spec: STRATEGY.md "NEXT BUILD INSTRUCTION (10 Dec 2026 …)", template episodes/31 + 32 (brief.md), pipeline/ (voice.py → timeline.py → scene.py → overlay.py → audio_mix.py → encode), pipeline/config.py (15.0 s, af_heart 1.10), NARRATION.md, README.md build notes, pipeline/reference/scene_ep32.py. Elements: series pill + title, fact chips, FOLLOW pill, THE REAL SCIENCE card + red disclaimer, TOMORROW end card (binds next topic), FOLLOW pill, E22 hand in first 0.5 s, loop. Hook states the verdict in ≤ 2 s (A1 kept). No Higgsfield (896 credits left, unused).

## Standing rules (Claudio) — unchanged
Verified science, sources in meta.json · "⚠️ Don't try this." on caption + end note (✅ only for harmless self-tests) · follow invite in video end + caption 🔔 line · caption v2 (share line + series line, no bait) · safe content (no graphic harm, no brands/real people) · no planets/space · W-lane rules (body / everyday myth-buster, named second person, verdict + source in caption, amplify hits in 48 h) · never resend locked/registered episodes, never clear locks, webhook URL never in the repo.

## Active experiments
- **What-If format CLOSED 10 Dec (Claudio).** r1 TIL-33 failed day 1 (114 IG reach ≈ 10× below the ≈ 1,100 TIL-23..31 median; hook hold 46.8 % series low; watch 6.75 s = 22 %; YT 164). TIL-34 read 11 Dec for the record.
- A1 (verdict in ≤ 2 s) carried into the Blender hooks. 13 Dec weekly check compares What-If reels with the median of TIL-23..31 on IG reach at ≈ 24 h, watch ratio (avg watch ÷ 30 s) and shares per 1,000 reach.
- W-lane r1 = TIL-34 (kitchen verdict that settles an argument). Primary: IG shares per 1,000 reach at 24 h (baseline 0 in 33 reels).
- E22 hand / E27 "same ___, one change" ended by the format switch (confound). E27 r1 TIL-31: 988 reach at 23 h, hook hold 56.5 % (lowest since TIL-18), 0 shares.
- E19 portfolio / Playbook v3 targets: ≥ 1 breakout by 27 Dec; shares/1,000 reach > 0 by 13 Dec. Mid gate 13 Dec, pivot gate 27 Dec.

## Winner family (rule D)
Top IG reels: olive-oil pool 3,285 · mercury pool 1,779 · ice warship 1,738 · coffee 1,731 · toast 1,663 · push a ship 1,663 · egg 1,661 · heart 1,624 · candle 1,584. Low tier (≤ 600 reach): space, bacteria, mantis, phone self-test. Rule: YOU/your body + a kitchen or everyday object/liquid + an outcome that sounds wrong.

## Latest numbers (guard capture 10 Dec 15:02 CET)
IG followers 7 · YT subs 11 · YT channel 31,649 views · 0 shares in 34 reels · 0 breakouts. Median IG reach TIL-23..31 at day 1 ≈ 1,100.
| Reel | Age | IG views / reach | Hook hold | Watch | YT |
|---|---|---|---|---|---|
| TIL-29 heart | 4.0 d | 1,624 / 1,142 | 69.1 % | 9.1 s | 1,158 |
| TIL-30 sound | 72 h | 1,490 / 1,100 | 68.1 % | 9.2 s | 1,943 |
| TIL-31 microwave | 48 h | 1,422 / 990 | 56.5 % | 8.3 s | 669 |
| TIL-33 caffeine (What-If r1) | 25 h | 119 / 114 | 46.8 % | 6.75 s (22 %) | 164 |
| TIL-34 spoons (What-If r2) | 1 h | 0 / 0 | – | – | 0 |

## Checkpoint rule (Claudio, 9 Dec)
No capture in a checkpoint window → read the first capture ≥ 44 h after posting (free), state the actual age; never add snapshot runs for checkpoints. Make 8451991 fails loudly on an IG API error; still verify new IG rows exist after each run.

## Checkpoints due next
11 Dec: TIL-27 7 d · TIL-31 72 h · TIL-34 24 h. 12 Dec: TIL-28 7 d · TIL-33 72 h · TIL-32 24 h. 13 Dec: TIL-29 7 d · TIL-34 72 h. Filled 10 Dec: TIL-33 24 h, TIL-30 72 h.

## Pending Claudio decisions
- Proposal: make IG insights scenario 8451991 fail loudly on 0 media (loud-failure fix approved 9 Dec — verify on the next runs).
- Higgsfield top-up before ≈ 9 more reels (896 left).
