# STATE — read this first (compact; the build run rewrites it at the end of every run, ≤ 6 KB)
Updated: 4 Dec 2026 17:35 EET (production run). Full history stays in CAMPAIGN_LOG.md / STRATEGY.md / EPISODES.md (append-only; do not read them in full).

## Cadence and publishing
- **DAILY again from Sun 6 Dec** (TIL-28 went out early as an extra post on Sat 5 Dec 18:23 at Claudio's request; READY must hold TIL-29 for 6 Dec 16:00) (Claudio, 5 Dec: "run everyday"; supersedes the 2 Dec Mon/Wed/Fri rhythm). Posts every day 16:00 EET via the guard task (15:54, cron daily). Build task every day **16:07**: checks the slot first (fallback publish if empty), reads the guard's post-publish stats capture (store 250779), then builds one reel into READY.
- READY now: **TIL-28** "Could you outrun an avalanche?" (episodes/28-outrun-an-avalanche, SHA 434ae760…) → next guard slot **Mon 7 Dec 16:00**.
- Next build: **TIL-29 = CORE V6 "Your heart at a hummingbird's pace"** (binding: TIL-28 end card "TOMORROW: YOUR HEART VS A HUMMINGBIRD"; lane A; **E22 r3**: your hand on your chest in the first 0.5 s beside a racing hummingbird heart). Then TIL-30 = CORE V5 sound at walking speed (E, E22 hand constant) — unless the 6 Dec weekly check changes it. From TIL-31 EXPLORE rotation X1 → X3 → X2, **X1 next = X1-d microwave myth** (kitchen, winner family).
- Store 250779 was pruned 4 Dec (46 stale snapshots deleted, newest per media kept; 54 records left). Prune again when the listing returns ≥ 90.

## Standing rules (Claudio) — unchanged
15 s / Kokoro af_heart 1.10 (pipeline/config.py) · verified science, sources in meta.json · "⚠️ Don't try this." on caption + card (E24 "✅ Safe to try" only for harmless self-tests) · FOLLOW pill 5.0–8.2 s + end-card follow + caption follow line · caption v2 (share line + series line, no bait, ≤ 8 hashtags) · safe content (mannequins, no burial/graphic harm) · no planets/space (25 Nov) · lane rotation A/B/C/D/E never twice in a row · Playbook v3: 3 of 7 EXPLORE, send test in every brief, breakout protocol · never resend locked/registered episodes, never clear locks, webhook URL never in the repo · "TOMORROW" on the end card = the next post.

## Active experiments
- NEXT BUILD INSTRUCTION in force: STRATEGY.md "from 5 Dec 2026 weekly check" (TIL-29..31): keep current, finish E22; TIL-29 hook/frame about YOU + your hand; TIL-30 = V5; TIL-31 = X1-d. E22 r1 fail (128), r2 pass (1,198 at 23.8 h); verdict 13 Dec. E25 (built-in recipient) queued, not before 13 Dec.
- E22 POV hand (CORE TIL-25/27/29, TIL-30 constant): r1 TIL-25 = 128 IG reach at 24 h (FAIL vs 1,000) despite best hook hold 72.6 %; r2 TIL-27 live 4 Dec; verdict 13 Dec.
- E19 portfolio: EXPLORE TIL-24 upper tier (1,048), TIL-26 low (188 at 47 h), TIL-28 in READY.
- E24 self-test r1 = TIL-26: low tier at 47 h, 0 shares, watch 49 % (n = 1).

## Winner family (topic gate from 2 Dec, Claudio "more successful")
Top IG reels: olive-oil pool 3,285 · mercury pool 1,779 · coffee/Earth stops 1,731 · toast 1,663 · egg on Everest 1,661 · push a ship 1,658. Low tier (≤ 600 accounts): space premises, bacteria (TIL-22), mantis (TIL-25), phone self-test (TIL-26). Rule: within the assigned slot pick the item that best matches **YOU/your body + a kitchen or everyday object/liquid + an outcome that sounds wrong**; deprioritise animal/biology close-ups and history unless the weekly check says otherwise.

## Latest numbers (guard capture 4 Dec 15:01–15:02 CET = 16:01–16:02 EET)
Totals 50,789 views (IG 24,748 + YT 26,041) · IG followers 6 · YT subs 9 · 0 shares ever · 0 breakouts. Medians TIL-01..24: IG views 884, reach 670, YT 1,065, hook hold 62.5 %.
| Reel | Age | IG views / reach | Hook hold | YT |
|---|---|---|---|---|
| TIL-23 push a ship | 5.0 d | 1,658 / 1,168 | 66.8 % | 1,190 |
| TIL-24 lightning (EXPLORE) | 4.0 d | 1,410 / 1,048 | 62.5 % | 332 |
| TIL-25 mantis (E22 r1) | 71.9 h | 165 / 128 | 72.6 % | 1,396 |
| TIL-26 phone (EXPLORE, E24) | 47.0 h | 243 / 188 | 59.0 % | 1,211 |
| TIL-27 ice warship (E22 r2) | 1 h | 0 / 0 | – | 0 |
Findings 4 Dec: IG tier fixed within ~20–30 h and bimodal (upper ≈ 1.0–1.2 k vs low ≤ 190), unrelated to hook hold; YT steady ≈ 1.0–1.4 k and IG-independent; conversion still 0.

## Checkpoints due next (7 Dec run reads the 7 Dec 16:00 capture)
TIL-27 24 h → nearest = 7 Dec (≈ 72 h; fill both 24 h "nearest" and 72 h) · TIL-26 72 h → 7 Dec (≈ 120 h, nearest) · TIL-23 7 d (6 Dec) → 7 Dec capture (≈ 8 d) · TIL-24 7 d (7 Dec) · TIL-25 7 d (8 Dec) → 7 Dec (≈ 6 d, nearest) · TIL-28 24 h → 9 Dec capture (≈ 48 h). TIL-20/21/22 7 d filled 4 Dec.

## Pending Claudio decisions
- Higgsfield A/B test of an AI-generated hook shot (needs an API key at open.higgsfield.ai if automated).
- (Resolved by daily posting from 6 Dec: the guard capture lands at ~24 h again.) Was: with Mon/Wed/Fri posts the guard capture never lands at ~24 h for Wed/Fri reels — switch the 24 h checkpoint to "first capture ≥ 44 h" or add one cheap capture (Make-credit trade-off).

## Build tips (full notes: README.md, last 20 lines)
Install bpy wheel via proxy (~1 min, background at run start). Render ≈ 7 frames/min with 2 processes (≈ 55 min for 360; big powder spheres ≈ 20 s/frame). Max 2 rounds of test stills; targeted partial re-renders (`scene.py a b --force` + `overlay.py a b`) for fixes. Chase cams: keep the camera low (≈ 1.7 m above the slope) so the pursuer shows between the HUD and the subject; keep big soft spheres ≥ 1 radius away from the camera and subject.
