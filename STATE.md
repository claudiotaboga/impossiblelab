# STATE — read this first (compact; the build run rewrites it at the end of every run, ≤ 6 KB)
Updated: 6 Dec 2026 16:55 EET (production run). Full history stays in CAMPAIGN_LOG.md / STRATEGY.md / EPISODES.md (append-only; do not read them in full).

## Cadence and publishing
- **DAILY** (Claudio, 5 Dec: "run everyday"). Guard task posts 16:00 EET (fires 15:54) and captures stats; build task 16:07: checks the slot (fallback publish only if empty after 16:05), reads the guard capture (store 250779), builds one reel into READY.
- Last post: TIL-29 "Your heart vs a hummingbird's" 6 Dec 16:00:47 by the guard (exec 92b529d4…, IG DgnBNMUBG9n, YT QjFKLXNJkjE, FB c65503fa…).
- READY now: **TIL-30** "If sound travelled at walking speed" (episodes/30-sound-walking-speed, SHA 1c9a14f6…) → guard slot **Mon 7 Dec 16:00**.
- Next build (7 Dec): **TIL-31 = EXPLORE X1-d microwave myth in the E27 frame** (binding: TIL-30 end card "TOMORROW: THE MICROWAVE MYTH"; same bowl of soup, same power and time: shallow plate vs deep mug; ~1–2 cm penetration; verify depth + a temperature source; "⚠️ Don't try this." (burns)). Then TIL-32 = CORE (lane ≠ C; pick per rule D, e.g. V12 your life in heartbeats is lane A but repeats TIL-29's heart → prefer V13 paper boat vs cargo ship [D] or V10 DNA [A]), TIL-33 = X4-b, TIL-35 = X4-c (E27).
- Store 250779 pruned 6 Dec 16:20 (42 superseded snapshots; newest per media kept). Prune again when the listing returns ≥ 90.

## Standing rules (Claudio) — unchanged
15 s / Kokoro af_heart 1.10 (pipeline/config.py) · verified science, sources in meta.json · "⚠️ Don't try this." on caption + card (E24 "✅ Safe to try" only for harmless self-tests) · FOLLOW pill 5.0–8.2 s + end-card follow + caption follow line · caption v2 (share line + series line, no bait, ≤ 8 hashtags) · safe content (mannequins, no graphic harm) · no planets/space (25 Nov) · lane rotation A/B/C/D/E never twice in a row · Playbook v3: 3 of 7 EXPLORE, send test in every brief, breakout protocol · never resend locked/registered episodes, never clear locks, webhook URL never in the repo · "TOMORROW" on the end card = the next post (daily = literal) · weekly run produces the infographic report (6 Dec).

## Active experiments
- NEXT BUILD INSTRUCTION in force: STRATEGY.md "from 5 Dec 2026 weekly check" + "5 Dec Claudio-approved addendum" (E27 on TIL-31/33/35), confirmed "keep current" by the 6 Dec weekly check.
- E22 POV hand (CORE): r1 TIL-25 = 129 reach (FAIL), r2 TIL-27 = 1,199 (PASS), r3 TIL-29 posted 6 Dec (24 h read 7 Dec). Verdict 13 Dec: pass = ≥ 2 of 3 ≥ 1,000 IG reach. TIL-30 keeps the hand as a constant (not a round).
- E27 "same ___, one change" (EXPLORE TIL-31/33/35): primary IG shares per 1,000 reach (baseline 0); review ≈ 19 Dec.
- E19 portfolio (since TIL-23): CORE median reach ≈ 1,171 vs EXPLORE ≈ 1,033 (3 vs 3; gap closing). Mid gate 13 Dec. E24 r1 TIL-26 low. E25 waits for 13 Dec.

## Winner family (topic gate from 2 Dec)
Top IG reels: olive-oil pool 3,285 · mercury pool 1,779 · ice warship 1,738 · coffee 1,731 · toast 1,663 · push a ship 1,661 · egg 1,661 · avalanche 1,403 (21.6 h). Low tier (≤ 600 reach): space premises, bacteria, mantis, phone self-test. Rule: YOU/your body + a kitchen or everyday object/liquid + an outcome that sounds wrong; deprioritise animal/biology close-ups and history.

## Latest numbers (guard capture 6 Dec 15:01 CET = 16:01 EET)
Totals 55,465 views (IG 27,896 + YT 27,569) · IG followers 7 · YT subs 9 · 0 shares ever · 0 breakouts (max ÷ median 4.3×). Medians TIL-01..26: IG views 758, reach 556, hook hold 62.5 %, watch 8.9 s.
| Reel | Age | IG views / reach | Hook hold | YT |
|---|---|---|---|---|
| TIL-25 mantis (E22 r1) | 5.0 d | 166 / 129 | 72.8 % | 1,407 |
| TIL-26 phone (EXPLORE, E24) | 4.0 d | 245 / 189 | 59.3 % | 1,212 |
| TIL-27 ice warship (E22 r2) | 49 h | 1,738 / 1,199 | 61.6 % | 258 |
| TIL-28 avalanche (EXPLORE) | 21.6 h | 1,403 / 1,033 | 61.9 % | 1,233 |
| TIL-29 heart (E22 r3) | 0 h | 0 / 0 | – | 0 |
Findings 6 Dec: TIL-28 EXPLORE upper tier day 1; tiers fixed after day 1 (TIL-23/27 flat); conversion still 0.

## Checkpoints due next
7 Dec: TIL-29 24 h · TIL-24 7 d · TIL-27 72 h. 8 Dec: TIL-28 72 h (≈ 69.6 h) · TIL-25 7 d · TIL-30 24 h. 9 Dec: TIL-26 7 d · TIL-29 72 h. 10 Dec: TIL-30 72 h. 11 Dec: TIL-27 7 d. 12 Dec: TIL-28 7 d. Filled 6 Dec: TIL-23 7 d, TIL-28 24 h.

## Pending Claudio decisions
- Proposal: make IG insights scenario 8451991 fail loudly on 0 media (first 6 Dec pull returned SUCCESS with no rows; retry worked).
- Higgsfield A/B test of an AI-generated hook shot (needs an API key at open.higgsfield.ai if automated).

## Build tips (full notes: README.md, last 20 lines)
Install bpy wheel via proxy (~1 min, background at run start). Render ≈ 12 frames/min with 2 processes for simple sets (ep 30 ≈ 30 min), ≈ 5–7 with transparent bodies/many objects — start the full render early. Max 2 rounds of test stills; targeted partial re-renders (`scene.py a b --force` + `overlay.py a b`). Keep camera-facing labels between 27 % and 65 % of frame height (chips at 470 px, captions from ~1250 px). Second sets at x = 40: keep planes ≤ 80 m wide total so they don't reach the main set.
