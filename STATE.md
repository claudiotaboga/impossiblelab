# STATE — read this first (compact; the build run rewrites it at the end of every run, ≤ 6 KB)
Updated: 2 Dec 2026 16:20 EET (production run). Full history stays in CAMPAIGN_LOG.md / STRATEGY.md / EPISODES.md (append-only; do not read them in full).

## Cadence and publishing
- Posts Mon/Wed/Fri 16:00 EET via the guard task (15:54). Build task Mon/Wed/Fri **16:07** (from 4 Dec, Claudio 2 Dec "cheaper creation"): it checks the slot first (fallback publish if empty), then reads the guard's post-publish stats capture, then builds one reel into READY.
- READY now: **TIL-27** "A warship made of ice" (episodes/27-ship-made-of-ice, SHA c264d227…) → next guard slot Fri 4 Dec.
- Next build: **TIL-28 = EXPLORE X2-a "Could you outrun an avalanche?"** (binding: TIL-27 end card "TOMORROW: OUTRUN AN AVALANCHE?"; lane E). Then TIL-29 = CORE V6 heart vs hummingbird (A, E22 r3), TIL-30 = CORE V5 sound at walking speed (E). From TIL-31 EXPLORE rotation X1 → X3 → X2, **X1 next = X1-d microwave myth** (kitchen, winner family).

## Standing rules (Claudio) — unchanged
15 s / Kokoro af_heart 1.10 (pipeline/config.py) · verified science, sources in meta.json · "⚠️ Don't try this." on caption + card (E24 "✅ Safe to try" only for harmless self-tests) · FOLLOW pill 5.0–8.2 s + end-card follow + caption follow line · caption v2 (share line + series line, no bait, ≤ 8 hashtags) · safe content · no planets/space (25 Nov) · lane rotation A/B/C/D/E never twice in a row · Playbook v3: 3 of 7 EXPLORE (X1 myth / X2 real stakes / X3 could you), send test in every brief, breakout protocol · never resend locked/registered episodes, never clear locks, webhook URL never in the repo.

## Active experiments
- NEXT BUILD INSTRUCTION in force: STRATEGY.md "from 29 Nov 2026" + Claudio "1 ok 2 ok" (to 5 Dec). Weekly check Sun 6 Dec 11:07 writes the next one.
- E22 POV hand (CORE TIL-25/27/29, TIL-30 constant): r1 TIL-25 = 128 IG accounts at 24 h (FAIL vs 1,000 target) with best-ever hook hold 72.6 %; verdict 13 Dec.
- E19 portfolio (EXPLORE 24 ✓, 26 ✓ live 2 Dec, 28 next). E24 self-test r1 = TIL-26 (24 h read 3 Dec).

## Winner family (topic gate from 2 Dec, Claudio "more successful")
Top IG reels: olive-oil pool 3,285 · mercury pool 1,779 · coffee/Earth stops 1,731 · toast 1,663 · egg on Everest 1,661 · push a ship 1,658. Low tier (≤ 600 accounts): space premises, bacteria (TIL-22), mantis shrimp (TIL-25). Rule: within the slot the plan assigns, pick the queue item that best matches **YOU/your body + a kitchen or everyday object/liquid + an outcome that sounds wrong**; deprioritise animal/biology close-ups and history until data says otherwise. The weekly check may override with evidence.

## Latest numbers (guard capture 2 Dec 16:02 EET)
Totals 48,973 views (IG 24,505 + YT 24,468) · IG followers 6 · YT subs 9 · 0 shares ever · 0 breakouts. Medians TIL-01..24: IG views 884, reach 670, YT 1,065, hook hold 62.5 %.
| Reel | IG views / reach | Hook hold | YT |
|---|---|---|---|
| TIL-21 toast | 1,663 / 1,146 | 60.5 % | 1,038 |
| TIL-22 bacteria | 187 / 138 | 61.6 % | 1,010 |
| TIL-23 push a ship | 1,658 / 1,168 | 66.8 % | 1,187 |
| TIL-24 lightning (EXPLORE) | 1,410 / 1,048 | 62.5 % | 333 |
| TIL-25 mantis (E22 r1) | 165 / 128 | 72.6 % | 1,063 |
| TIL-26 phone (EXPLORE, E24) | 0 at 0 h | – | 0 |

## Checkpoints due next
TIL-26 24 h → 4 Dec run (≈ 48 h, nearest) · TIL-25 72 h (4 Dec) · TIL-24 7 d (7 Dec, weekly) · TIL-23 7 d (6 Dec, weekly) · TIL-20/21/22 7 d already past → fill from the nearest capture.

## Pending Claudio decisions (2 Dec)
- ✅ Applied 4 Dec (Claudio "1 approve"): build task now Mon/Wed/Fri 16:07, runs from STATE.md (rules A–E in the task prompt).
- Higgsfield A/B test of an AI-generated hook shot (needs an API key at open.higgsfield.ai if automated).

## Build tips (full notes: README.md, last 20 lines)
Install bpy wheel via proxy (~1 min). Render ≈ 7 frames/min with 2 processes (≈ 50 min). Steep ≈ 50° camera at 24 mm fits a long model in portrait. Max 2 rounds of test stills.
