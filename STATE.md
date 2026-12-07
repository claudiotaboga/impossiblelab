# STATE — read this first (compact; the build run rewrites it at the end of every run, ≤ 6 KB)
Updated: 7 Dec 2026 17:45 EET (production run). Full history stays in CAMPAIGN_LOG.md / STRATEGY.md / EPISODES.md (append-only; do not read them in full).

## Cadence and publishing
- **DAILY** (Claudio, 5 Dec: "run everyday"). Guard task posts 16:00 EET (fires 15:54) and captures stats; build task 16:07: checks the slot (fallback publish only if empty after 16:05), reads the guard capture (store 250779), builds one reel into READY.
- Last post: TIL-30 "If sound travelled at walking speed" 7 Dec 16:01:25 by the guard (exec 573c69d1…, IG DgpmFsNSH7i, YT oWrGhyIv9O4, FB 47f8aa53…).
- READY now: **TIL-31** "The microwave myth: same soup, plate vs mug" (episodes/31-microwave-myth, SHA 4cbdfe3a…) → guard slot **Tue 8 Dec 16:00**. EXPLORE X1-d, E27 r1.
- Next build (8 Dec): **TIL-32 = CORE V13 paper boat vs cargo ship (lane D)** (binding: TIL-31 end card "TOMORROW: PAPER BOAT VS CARGO SHIP"; Archimedes — both float because each displaces its own weight of water; pick ONE real ship class, verify displacement/draft from a reliable source; keep a YOU/everyday stake, e.g. your paper boat in the sink vs the ship; "⚠️ Don't try this." reason e.g. never play near harbour/canal edges). Then TIL-33 = EXPLORE X4-b steel vs wooden spoon (E27 r2), TIL-34 = CORE (lane ≠ C/D; rule D), TIL-35 = X4-c ladder angle (E27 r3).
- Store 250779 pruned 7 Dec (40 superseded snapshots; newest per media kept). Prune again when the listing returns ≥ 90.

## Standing rules (Claudio) — unchanged
15 s / Kokoro af_heart 1.10 (pipeline/config.py) · verified science, sources in meta.json · "⚠️ Don't try this." on caption + card (E24 "✅ Safe to try" only for harmless self-tests) · FOLLOW pill 5.0–8.2 s + end-card follow + caption follow line · caption v2 (share line + series line, no bait, ≤ 8 hashtags) · safe content (mannequins, no graphic harm) · no planets/space (25 Nov) · lane rotation A/B/C/D/E never twice in a row · Playbook v3: 3 of 7 EXPLORE, send test in every brief, breakout protocol · never resend locked/registered episodes, never clear locks, webhook URL never in the repo · "TOMORROW" on the end card = the next post (daily = literal) · weekly run produces the infographic report (6 Dec).

## Active experiments
- NEXT BUILD INSTRUCTION in force: STRATEGY.md "from 5 Dec 2026 weekly check" + "5 Dec Claudio-approved addendum" (E27 on TIL-31/33/35), confirmed "keep current" by the 6 Dec weekly check.
- E22 POV hand (CORE): r1 TIL-25 = 129 (FAIL), r2 TIL-27 = 1,199 (PASS), r3 TIL-29 = 1,140 at 24 h (PASS) → **criterion met (2 of 3 ≥ 1,000)**; formal verdict 13 Dec; topic confound noted (all passes are winner-family topics).
- E27 "same ___, one change" (EXPLORE TIL-31/33/35): r1 TIL-31 posts 8 Dec; primary IG shares per 1,000 reach (baseline 0 on 29 reels); review ≈ 19 Dec.
- E19 portfolio (since TIL-23): three consecutive upper-tier reels across CORE and EXPLORE (TIL-27/28/29: 1,199 / 1,044 / 1,140) → tier tracks topic family. Mid gate 13 Dec. E25 waits for 13 Dec.

## Winner family (topic gate from 2 Dec)
Top IG reels: olive-oil pool 3,285 · mercury pool 1,779 · ice warship 1,738 · coffee 1,731 · toast 1,663 · push a ship 1,661 · egg 1,661 · heart vs hummingbird 1,623 · avalanche 1,415. Low tier (≤ 600 reach): space premises, bacteria, mantis, phone self-test. Rule: YOU/your body + a kitchen or everyday object/liquid + an outcome that sounds wrong; deprioritise animal/biology close-ups and history.

## Latest numbers (guard capture 7 Dec 15:01 CET = 16:01 EET)
Totals 58,266 views (IG 29,532 + YT 28,734) · IG followers 7 · YT subs 9 · 0 shares ever · 0 breakouts. Medians TIL-01..28: IG views 884, reach 670.
| Reel | Age | IG views / reach | Hook hold | Watch | YT |
|---|---|---|---|---|---|
| TIL-26 phone (EXPLORE, E24) | 5.0 d | 245 / 189 | 59.3 % | 7.3 s | 1,213 |
| TIL-27 ice warship (E22 r2) | 72 h | 1,738 / 1,199 | 61.6 % | 9.2 s | 265 |
| TIL-28 avalanche (EXPLORE) | 45.6 h | 1,415 / 1,044 | 62.2 % | 8.7 s | 1,290 |
| TIL-29 heart (E22 r3) | 24 h | 1,623 / 1,140 | 69.2 % | 9.1 s | 1,139 |
| TIL-30 sound (CORE) | 0 h | 0 / 0 | – | – | 0 |

## Checkpoints due next
8 Dec: TIL-28 72 h (≈ 69.6 h) · TIL-25 7 d · TIL-30 24 h. 9 Dec: TIL-26 7 d · TIL-29 72 h · TIL-31 24 h. 10 Dec: TIL-30 72 h. 11 Dec: TIL-27 7 d · TIL-31 72 h. 12 Dec: TIL-28 7 d. 13 Dec: TIL-29 7 d. Filled 7 Dec: TIL-29 24 h, TIL-27 72 h, TIL-24 7 d.

## Pending Claudio decisions
- Proposal: make IG insights scenario 8451991 fail loudly on 0 media (first 6 Dec pull returned SUCCESS with no rows; retry worked).
- Higgsfield A/B test of an AI-generated hook shot (needs an API key at open.higgsfield.ai if automated).

## Build tips (full notes: README.md, last 20 lines)
Install bpy wheel via proxy (~1 min, background at run start). Render ≈ 8 frames/min with 2 processes (ep 31 cut-away kitchen ≈ 45 min) — start the full render early. Max 2 rounds of test stills; targeted partial re-renders (`scene.py a b --force` + `overlay.py a b`). TexCoord "Object" returns 0 in this bpy build — use Geometry Position − centre. Keep camera-facing labels between 27 % and 65 % of frame height (chips at 470 px, captions from ~1250 px).
