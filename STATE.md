# STATE — read this first (compact; the build run rewrites it at the end of every run, ≤ 6 KB)
Updated: 6 Dec 2026 11:20 EET (weekly check; production state as of 5 Dec 19:55). Full history stays in CAMPAIGN_LOG.md / STRATEGY.md / EPISODES.md (append-only; do not read them in full).

## Cadence and publishing
- **DAILY from Sun 6 Dec** (Claudio, 5 Dec: "run everyday"). Guard task posts 16:00 EET (fires 15:54, daily) and captures stats; build task 16:07 daily: checks the slot (fallback publish only if empty after 16:05), reads the guard capture (store 250779), builds one reel into READY.
- TIL-28 went out as an extra Saturday post 5 Dec 18:23:54 (exec 46a2792a…, IG Dgks3QlhCk2, YT 05a7tVp57yU, FB 418a458a…).
- READY now: **TIL-29** "Your heart vs a hummingbird's" (episodes/29-heart-vs-hummingbird, SHA cba66654…) → guard slot **Sun 6 Dec 16:00**.
- Next build (6 Dec): **TIL-30 = CORE V5 "If sound travelled at walking speed"** (binding: TIL-29 end card "TOMORROW: SOUND AT WALKING SPEED"; lane E; E22 hand kept as constant; everyday kitchen scene). Then **TIL-31 = EXPLORE X1-d microwave myth in the E27 frame** (same bowl, one change). TIL-33 = X4-b, TIL-35 = X4-c. Weekly check Sun 6 Dec 11:07 may override.
- Store 250779 pruned 5 Dec (35 stale snapshots deleted; newest per media kept). Prune again when the listing returns ≥ 90.

## Standing rules (Claudio) — unchanged
15 s / Kokoro af_heart 1.10 (pipeline/config.py) · verified science, sources in meta.json · "⚠️ Don't try this." on caption + card (E24 "✅ Safe to try" only for harmless self-tests) · FOLLOW pill 5.0–8.2 s + end-card follow + caption follow line · caption v2 (share line + series line, no bait, ≤ 8 hashtags) · safe content (mannequins, no graphic harm) · no planets/space (25 Nov) · lane rotation A/B/C/D/E never twice in a row · Playbook v3: 3 of 7 EXPLORE, send test in every brief, breakout protocol · never resend locked/registered episodes, never clear locks, webhook URL never in the repo · "TOMORROW" on the end card = the next post (daily = literal).

## Active experiments
- NEXT BUILD INSTRUCTION in force: STRATEGY.md "from 5 Dec 2026 weekly check" + "5 Dec Claudio-approved addendum" (E27 on TIL-31/33/35). TIL-30 unchanged (V5, hand constant).
- E22 POV hand (CORE): r1 TIL-25 = 128 reach (FAIL), r2 TIL-27 = 1,198 at 26 h (PASS), r3 TIL-29 posts 6 Dec (read 7 Dec capture ≈ 24 h). Verdict 13 Dec: pass = ≥ 2 of 3 ≥ 1,000 IG reach. Topic confound pre-registered (V6 is animal-adjacent).
- E27 "same ___, one change" (EXPLORE TIL-31/33/35): primary IG shares per 1,000 reach (baseline 0); review ≈ 19 Dec.
- E19 portfolio: CORE median reach 1,169 vs EXPLORE 619. E24 r1 TIL-26 low (189 at 74 h, 0 shares). E25 waits for 13 Dec.

## Winner family (topic gate from 2 Dec)
Top IG reels: olive-oil pool 3,285 · mercury pool 1,779 · ice warship 1,736 · coffee 1,731 · toast 1,663 · egg 1,661 · push a ship 1,659. Low tier (≤ 600 reach): space premises, bacteria, mantis, phone self-test. Rule: within the assigned slot pick YOU/your body + a kitchen or everyday object/liquid + an outcome that sounds wrong; deprioritise animal/biology close-ups and history.

## Latest numbers (guard capture 5 Dec 17:26 CET = 18:26 EET)
Totals 52,708 views (IG 26,487 + YT 26,221) · IG followers 6 · YT subs 10 · 0 shares ever · 0 breakouts (max ÷ median 4.1×). Medians TIL-01..27: IG views 800, reach 590, hook hold 62.4 %, watch 9.0 s, YT 1,091.
| Reel | Age | IG views / reach | Hook hold | YT |
|---|---|---|---|---|
| TIL-24 lightning (EXPLORE) | 5.1 d | 1,410 / 1,048 | 62.5 % | 332 |
| TIL-25 mantis (E22 r1) | 98 h | 165 / 128 | 72.6 % | 1,408 |
| TIL-26 phone (EXPLORE, E24) | 74 h | 245 / 189 | 59.3 % | 1,211 |
| TIL-27 ice warship (E22 r2) | 26 h | 1,736 / 1,198 | 61.7 % | 157 |
| TIL-28 avalanche (EXPLORE) | 0 h | 0 / 0 | – | 0 |
Findings 5 Dec: E22 r2 pass; IG tier fixed in day 1 and bimodal (≈ 1.0–1.2 k vs ≤ 190 reach); conversion still 0.

## Checkpoints due next
6 Dec capture: TIL-28 24 h (≈ 21.6 h, post was 18:23) · TIL-23 7 d (≈ 7.0 d). 7 Dec: TIL-29 24 h · TIL-24 7 d. 8 Dec: TIL-28 72 h (≈ 69.6 h) · TIL-25 7 d. 9 Dec: TIL-26 7 d · TIL-29 72 h. 11 Dec: TIL-27 7 d. TIL-26/27 24 h + 72 h already filled.

## Pending Claudio decisions
- **6 Dec weekly check: IG insights + competitor scenarios return SUCCESS with 0 rows** (IG connection 12324496 likely needs reauthorizing; 16:00 publish at risk). Latest IG data = 5 Dec 17:27 CET; YT fresh 6 Dec 10:07 CET (totals 53,972; YT subs 9). Builds continue; NEXT BUILD = keep current.
- Higgsfield A/B test of an AI-generated hook shot (needs an API key at open.higgsfield.ai if automated).

## Build tips (full notes: README.md, last 20 lines)
Install bpy wheel via proxy (~1 min, background at run start). Render ≈ 5–7 frames/min with 2 processes (transparent bodies + many small objects ≈ 75 min for 360) — start the full render as early as possible. Max 2 rounds of test stills; targeted partial re-renders (`scene.py a b --force` + `overlay.py a b`) for fixes. Keep camera-facing labels between 27 % and 65 % of frame height (chips at 470 px, captions from ~1250 px).
