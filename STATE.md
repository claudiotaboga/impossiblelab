# STATE — read this first (compact; the build run rewrites it at the end of every run, ≤ 6 KB)
Updated: 11 Dec 2026 ~17:55 EET (production run). Full history stays in CAMPAIGN_LOG.md / STRATEGY.md / EPISODES.md (append-only; do not read them in full).

## Cadence and publishing
- **DAILY** (Claudio, 5 Dec). Guard task posts 16:00 EET (fires 15:54) and captures stats; build task 16:07: checks the slot (fallback publish only if empty after 16:05), reads the guard capture (store 250779), builds one reel into READY.
- 11 Dec: guard published **TIL-32** paper boat on time 16:00:48 — exec a2bce7e4…, FB f92d2415…, IG Dgz5L_XAo7V, YT kP8CHalNNAs.
- READY now: **TIL-36** "you don't lose most of your heat through your head" (normal 15 s Blender; SHA 643ece93…; raw URL verified 200) → guard slot **Sat 12 Dec 16:00**. TIL-35 What-If turkey PARKED (do not publish unless Claudio asks).
- Next build (12 Dec 16:07): **TIL-37 = I6 "Does hot water freeze faster?" — BINDING** (TIL-36 end card "TOMORROW: DOES HOT WATER FREEZE FASTER?"). Verify Burridge & Linden 2016 (Sci. Rep.) before scripting; verdict hook e.g. "Hot water doesn't freeze faster." Its TOMORROW card binds TIL-38 (next shortlist item: I11 ice cube → I10 pipe …).
- Store 250779 pruned 11 Dec (32 superseded; ≈ 70 left). The list call returns only the oldest 100 records: prune as soon as it returns 100.

## FORMAT (Claudio, 10 Dec: "Go back to normal format everyday") — normal 15 s Blender
What-If (TIL-33/34/35) STOPPED. Spec: STRATEGY.md "NEXT BUILD INSTRUCTION (10 Dec 2026 …)", template episodes/32 + 36 (brief.md), pipeline/ (voice.py → timeline.py → scene.py → overlay.py → audio_mix.py → encode.sh), config.py (15.0 s, af_heart 1.10), NARRATION.md, README.md build notes, pipeline/reference/scene_ep36.py (mannequin, outfits, frame-handler glow). Elements: series pill + title, fact chips, FOLLOW pill, THE REAL SCIENCE card + red disclaimer, TOMORROW end card (binds next topic), FOLLOW pill, E22 hand in first 0.5 s, loop. Hook states the verdict in ≤ 2 s (A1). No Higgsfield.
- Build tips: keyframes on material sockets don't render in this bpy build → use a frame_change_pre handler; 3D labels at head height in full shots hit the title/chip band — place them beside the subject. ~8 frames/min with 2 processes for a simple scene.

## Standing rules (Claudio) — unchanged
Verified science, sources in meta.json · "⚠️ Don't try this." on caption + card (✅ only for harmless self-tests) · follow invite in video end + caption 🔔 line · caption v2 (share line + series line, no bait) · safe content (no graphic harm, no brands/real people) · no planets/space · W-lane rules (body / everyday myth-buster, named second person, verdict + source in caption, amplify hits in 48 h) · never resend locked/registered episodes, never clear locks, webhook URL never in the repo.

## Active experiments
- What-If CLOSED (Claudio). Record: r1 TIL-33 115 IG reach at 49 h (hook hold 46.8 %); r2 TIL-34 1,065 at 24 h (hook hold 68.2 %, watch 12.5 s = 42 % of 30 s, 0 shares) → the kitchen-verdict topic, not only the format, drove r1's collapse (low confidence, n = 2).
- Normal-format return: TIL-32 (11 Dec) and TIL-36 (12 Dec) vs the TIL-23..31 median (≈ 1,100 IG reach at 24 h; hook hold 62.4 %). 13 Dec weekly check reads them.
- W-lane: TIL-34 r1, TIL-36 r2 (verdict + BMJ source in caption). Primary: IG shares per 1,000 reach at 24 h (baseline 0 in 35 reels).
- E19 portfolio / Playbook v3 targets: ≥ 1 breakout by 27 Dec; shares/1,000 reach > 0 by 13 Dec (not met so far). Mid gate 13 Dec, pivot gate 27 Dec.

## Winner family (rule D)
Top IG reels: olive-oil pool 3,285 · mercury pool 1,779 · ice warship 1,739 · coffee 1,731 · toast 1,663 · push a ship 1,664 · egg 1,661 · heart 1,625 · candle 1,584. Low tier (≤ 600 reach): space, bacteria, mantis, phone self-test. Rule: YOU/your body + a kitchen or everyday object/liquid + an outcome that sounds wrong. Shortlist (EPISODES.md): I6 (TIL-37, binding) · I11 · I10 · X2-c · I3 · V12 · I7 · N1 · N2.

## Latest numbers (guard capture 11 Dec 15:01–15:02 CET)
IG followers 7 · YT subs 11 · YT channel 32,548 views · IG views (latest per reel) 33,778 + YT 32,987 = 66,765 · 0 shares in 35 reels · 0 breakouts.
| Reel | Age | IG views / reach | Hook hold | Watch (ratio) | YT |
|---|---|---|---|---|---|
| TIL-27 ice warship | 7.0 d | 1,739 / 1,200 | 61.7 % | 9.2 s (61 %) | 265 |
| TIL-29 heart | 5 d | 1,625 / 1,143 | 69.1 % | 9.1 s (61 %) | 1,156 |
| TIL-30 sound | 4 d | 1,490 / 1,100 | 68.1 % | 9.2 s (61 %) | 1,944 |
| TIL-31 microwave | 71 h | 1,423 / 990 | 56.5 % | 8.3 s (55 %) | 689 |
| TIL-33 caffeine (What-If r1) | 49 h | 119 / 115 | 46.8 % | 6.7 s (22 %) | 220 |
| TIL-34 spoons (What-If r2) | 24 h | 1,189 / 1,065 | 68.2 % | 12.5 s (42 %) | 1,154 |
| TIL-32 paper boat | 1 h | 0 / 0 | – | – | 0 |

## Checkpoint rule (Claudio, 9 Dec)
No capture in a checkpoint window → read the first capture ≥ 44 h after posting (free), state the actual age; never add snapshot runs for checkpoints. Make 8451991 fails loudly on an IG API error; still verify new IG rows exist after each run.

## Checkpoints due next
12 Dec: TIL-28 7 d · TIL-33 72 h · TIL-32 24 h. 13 Dec: TIL-29 7 d · TIL-34 72 h · TIL-36 24 h. 14 Dec: TIL-30 7 d · TIL-32 72 h. Filled 11 Dec: TIL-27 7 d, TIL-31 72 h, TIL-34 24 h.

## Pending Claudio decisions
- Proposal: make IG insights scenario 8451991 fail loudly on 0 media (loud-failure fix approved 9 Dec — verify on the next runs).
- Higgsfield credits (896) unused since the format return; no top-up needed.
