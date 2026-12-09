# STATE — read this first (compact; the build run rewrites it at the end of every run, ≤ 6 KB)
Updated: 9 Dec 2026 ~16:50 EET (production run). Full history stays in CAMPAIGN_LOG.md / STRATEGY.md / EPISODES.md (append-only; do not read them in full).

## Cadence and publishing
- **DAILY** (Claudio, 5 Dec). Guard task posts 16:00 EET (fires 15:54) and captures stats; build task 16:07: checks the slot (fallback publish only if empty after 16:05), reads the guard capture (store 250779), builds one reel into READY.
- 9 Dec: guard published **TIL-33** caffeine (first What-If reel) on time 16:00:45 — exec 3d1b6398…, FB 20bc97f0…, IG DguvlxxTacg, YT 5hXwLWMayt4. (8 Dec guard miss was a one-off so far.)
- READY now: **TIL-34** "Steel spoon vs wooden spoon in a hot pot" (episodes/34-spoons-whatif, SHA fd8de5b0…, 30 s What-If) → guard slot **Thu 10 Dec 16:00**. TIL-32 paper boat PARKED (emergency fallback only).
- Next build (10 Dec 16:07): first item of the **winner-family shortlist** in EPISODES.md (after X4-b): I8 turkey isn't what makes you sleepy → X1-b head heat → I6 hot water freezing → I11 ice cube … (all What-If format).
- Store 250779 pruned 9 Dec (97 superseded snapshots; ≈ 64 left). The list call returns only the oldest 100 records: prune again as soon as it returns 100, otherwise today's capture is cut off.

## FORMAT (Claudio, 9 Dec) — What-If from the 9 Dec slot; overrides the old 15 s template
Spec: STRATEGY.md last NEXT BUILD INSTRUCTION + 480p line, episodes/33-caffeine-whatif, episodes/34-spoons-whatif/README.md, pipeline/whatif/ (voice_wi.py → wi.py mix → wi.py ovl → assemble.sh; edit LINES, NOTES, end disclaimer note, slot durations D + xfade offsets). 30 s · 6 Higgsfield shots (seedance_2_5 via model auto, 9:16, **480p**, 5 s, no audio, 15 credits each; cap 110/reel incl. one regeneration) · am_michael 0.98 · START 0.30 s, GAP 0.38 s (TIL-34; speech must end ≤ ≈ 26.5 s) · 2–4-word captions at 1300 px · tiny top-left source notes, no overlap · end: Follow line + disclaimer note · caption: verdict + sources, send line, 🔔 series line, ⚠️ line, ≤ 8 hashtags. No title, chips, FOLLOW pill, card or TOMORROW card.
- Build tips: check every shot on a contact sheet (frames 10/60/110) — TIL-34 shot 6 take 1 morphed a steel spoon into wood mid-clip; a prompt saying "only one spoon … wooden from start to end" fixed it. Kokoro models download in ~1 min in the background. Last slot may be ≈ 8.6 s (clip slowed 1.35× + short freeze under the end text).
- **Higgsfield credits: 1,021** (≈ 9 reels at ≈ 105). Stop rule < 150 → push-notify + move TIL-32 into READY.

## Standing rules (Claudio) — unchanged
Verified science, sources in meta.json · "⚠️ Don't try this." on caption + end note (✅ only for harmless self-tests) · follow invite in video end + caption 🔔 line · caption v2 (share line + series line, no bait) · safe content (no graphic harm, no brands/real people) · no planets/space · W-lane rules (body / everyday myth-buster, named second person, verdict + source in caption, amplify hits in 48 h) · never resend locked/registered episodes, never clear locks, webhook URL never in the repo.

## Active experiments
- What-If format r1 TIL-33, r2 TIL-34. 13 Dec weekly check compares What-If reels with the median of TIL-23..31 on IG reach at ≈ 24 h, watch ratio (avg watch ÷ 30 s) and shares per 1,000 reach.
- W-lane r1 = TIL-34 (kitchen verdict that settles an argument). Primary: IG shares per 1,000 reach at 24 h (baseline 0 in 33 reels).
- E22 hand / E27 "same ___, one change" ended by the format switch (confound). E27 r1 TIL-31: 988 reach at 23 h, hook hold 56.5 % (lowest since TIL-18), 0 shares.
- E19 portfolio / Playbook v3 targets: ≥ 1 breakout by 27 Dec; shares/1,000 reach > 0 by 13 Dec. Mid gate 13 Dec, pivot gate 27 Dec.

## Winner family (rule D)
Top IG reels: olive-oil pool 3,285 · mercury pool 1,779 · ice warship 1,738 · coffee 1,731 · toast 1,663 · push a ship 1,663 · egg 1,661 · heart 1,624 · candle 1,584. Low tier (≤ 600 reach): space, bacteria, mantis, phone self-test. Rule: YOU/your body + a kitchen or everyday object/liquid + an outcome that sounds wrong.

## Latest numbers (guard capture 9 Dec 16:01–16:02 EET)
Totals ≈ 63.6 k views (IG ≈ 32.5 k across reels in the listing + YT channel 31,163) · IG followers 7 · YT subs 9 · 0 shares ever · 0 breakouts. Median IG reach TIL-01..28: 670.
| Reel | Age | IG views / reach | Hook hold | Watch | YT |
|---|---|---|---|---|---|
| TIL-26 phone (X3) | 7.0 d | 245 / 189 | 59.3 % | 7.3 s | 1,217 |
| TIL-29 heart | 72.0 h | 1,624 / 1,142 | 69.1 % | 9.1 s | 1,158 |
| TIL-30 sound | 48 h | 1,490 / 1,100 | 68.1 % | 9.2 s | 1,940 |
| TIL-31 microwave (E27 r1) | 23.2 h | 1,420 / 988 | 56.5 % | 8.3 s (55 %) | 514 |
| TIL-33 caffeine (What-If r1) | 1 h | 0 / 0 | – | – | 0 |

## Checkpoint rule (Claudio, 9 Dec)
No capture in a checkpoint window → read the first capture ≥ 44 h after posting (free), state the actual age; never add snapshot runs for checkpoints. Make 8451991 fails loudly on an IG API error; still verify new IG rows exist after each run.

## Checkpoints due next
10 Dec: TIL-30 72 h · TIL-33 24 h. 11 Dec: TIL-27 7 d · TIL-31 72 h · TIL-34 24 h. 12 Dec: TIL-28 7 d · TIL-33 72 h. 13 Dec: TIL-29 7 d. Filled 9 Dec: TIL-26 7 d, TIL-29 72 h, TIL-31 24 h.

## Pending Claudio decisions
- Proposal: make IG insights scenario 8451991 fail loudly on 0 media (loud-failure fix approved 9 Dec — verify on the next runs).
- Higgsfield top-up before ≈ 9 more reels.
