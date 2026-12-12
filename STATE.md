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
- What-If CLOSED (Claudio). Record: r1 TIL-33 115 IG reach at 73 h (hook hold 46.8 %); r2 TIL-34 1,074 at 48 h.
- Normal-format return: TIL-32 = 1,023 IG reach at 25 h (0.93× the TIL-23..31 median ≈ 1,100; hook hold 59.0 % vs 62.4 %; watch 61 %). TIL-36 (12 Dec), TIL-37 (13 Dec) next. 13 Dec weekly check reads them.
- W-lane: TIL-34 r1, TIL-36 r2, TIL-37 r3 (verdict + source in caption). Primary: IG shares per 1,000 reach at 24 h (baseline 0 in 36 reels).
- E19 portfolio / Playbook v3 targets: ≥ 1 breakout by 27 Dec; shares/1,000 reach > 0 by 13 Dec (not met). Mid gate 13 Dec, pivot gate 27 Dec. Finding 12 Dec: every non-space reel since TIL-27 lands in the same 990–1,200 reach band → plateau (input for the gates).

## Winner family (rule D)
Top IG reels: olive-oil pool 3,285 · mercury pool 1,779 · ice warship 1,739 · coffee 1,731 · toast 1,663 · push a ship 1,664 · egg 1,661 · heart 1,625 · candle 1,584. Low tier (≤ 600 reach): space, bacteria, mantis, phone self-test. Rule: YOU/your body + a kitchen or everyday object/liquid + an outcome that sounds wrong. Shortlist (EPISODES.md): I11 (TIL-38, binding) · I10 · X2-c · I3 · V12 · I7 · N1 · N2 (8 untaken).

## Latest numbers (guard capture 12 Dec 15:01–15:02 CET)
IG followers 7 · YT subs 11 · YT channel 33,704 views · IG views (latest per reel) ≈ 35,250 · 0 shares in 36 reels (1 save on TIL-32) · 0 breakouts.
| Reel | Age | IG views / reach | Hook hold | Watch (ratio) | YT |
|---|---|---|---|---|---|
| TIL-28 avalanche | 7 d | 1,432 / 1,054 | 62.2 % | 8.7 s (58 %) | 1,449 |
| TIL-29 heart | 6 d | 1,625 / 1,143 | 69.1 % | 9.1 s (61 %) | 1,156 |
| TIL-30 sound | 5 d | 1,490 / 1,100 | 68.1 % | 9.2 s (61 %) | 1,943 |
| TIL-31 microwave | 4 d | 1,425 / 992 | 56.4 % | 8.3 s (55 %) | 689 |
| TIL-33 caffeine (What-If r1) | 73 h | 119 / 115 | 46.8 % | 6.7 s (22 %) | 228 |
| TIL-34 spoons (What-If r2) | 48 h | 1,196 / 1,074 | 68.1 % | 12.5 s (42 %) | 1,206 |
| TIL-32 paper boat | 25 h | 1,462 / 1,023 | 59.0 % | 9.2 s (61 %) | 1,076 |
| TIL-36 head heat | 1 h | 0 / 0 | – | – | 0 |

## Checkpoint rule (Claudio, 9 Dec)
No capture in a checkpoint window → read the first capture ≥ 44 h after posting (free), state the actual age; never add snapshot runs for checkpoints. Make 8451991 fails loudly on an IG API error; still verify new IG rows exist after each run.

## Checkpoints due next
13 Dec: TIL-29 7 d · TIL-34 72 h · TIL-36 24 h. 14 Dec: TIL-30 7 d · TIL-32 72 h · TIL-37 24 h. 15 Dec: TIL-31 7 d · TIL-36 72 h. Filled 12 Dec: TIL-28 7 d, TIL-33 72 h, TIL-32 24 h.

## Pending Claudio decisions
- Proposal: make IG insights scenario 8451991 fail loudly on 0 media (loud-failure fix approved 9 Dec — verify on the next runs).
- Higgsfield credits unused since the format return; no top-up needed.
