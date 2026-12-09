# STATE — read this first (compact; the build run rewrites it at the end of every run, ≤ 6 KB)
Updated: 8 Dec 2026 ~17:55 EET (production run). Full history stays in CAMPAIGN_LOG.md / STRATEGY.md / EPISODES.md (append-only; do not read them in full).

## Cadence and publishing
- **DAILY** (Claudio, 5 Dec: "run everyday"). Guard task posts 16:00 EET (fires 15:54) and captures stats; build task 16:07: checks the slot (fallback publish only if empty after 16:05), reads the guard capture (store 250779), builds one reel into READY.
- **8 Dec incident:** the guard did not publish (no exec, no lock, no row). Fallback webhook sent 16:14:06; Make held it 34 min in the queue (API Bad Gateway / connector timeouts) → TIL-31 live 16:48:26 (exec cba80444…, IG DgsQRTxSt1U, YT 29RWqC9YXl4, FB e3f2b6ef…). Claudio notified. If the guard misses again, check its scheduled task runs.
- READY now: **TIL-33** "What one coffee really does to your brain" (episodes/33-caffeine-whatif, SHA c28ec680…, 30 s **What-If format**) → guard slot **Wed 9 Dec 16:00**. TIL-32 paper boat PARKED (emergency fallback only, see EPISODES.md).
- Next build (9 Dec 16:07): **TIL-34 = X4-b steel spoon vs wooden spoon in the What-If format** (Claudio 9 Dec). Then winner-family topics (rule D), all What-If format.
- Store 250779 pruned 8 Dec (38 superseded snapshots; 61 left). Prune again when the listing returns ≥ 90.

## Standing rules (Claudio) — unchanged
15 s / Kokoro af_heart 1.10 (pipeline/config.py) · verified science, sources in meta.json · "⚠️ Don't try this." on caption + card (E24 "✅ Safe to try" only for harmless self-tests) · FOLLOW pill 5.0–8.2 s + end-card follow + caption follow line · caption v2 (share line + series line, no bait, ≤ 8 hashtags) · safe content (mannequins, no graphic harm) · no planets/space (25 Nov) · lane rotation A/B/C/D/E never twice in a row · Playbook v3: 3 of 7 EXPLORE, send test in every brief, breakout protocol · never resend locked/registered episodes, never clear locks, webhook URL never in the repo · "TOMORROW" on the end card = the next post (daily = literal) · weekly run produces the infographic report (6 Dec).

## Active experiments
- NEXT BUILD INSTRUCTION in force: STRATEGY.md "from 5 Dec 2026 weekly check" + "5 Dec Claudio-approved addendum" (E27 on TIL-31/33/35), confirmed "keep current" by the 6 Dec weekly check. Next weekly check Sun 13 Dec.
- E22 POV hand (CORE): r1 TIL-25 = 129 (FAIL), r2 TIL-27 = 1,199, r3 TIL-29 = 1,142 → criterion met (2 of 3 ≥ 1,000); formal verdict 13 Dec; topic confound noted. Hand kept as a constant on CORE (TIL-30 1,098 at 24.8 h; TIL-32).
- E27 "same ___, one change" (EXPLORE TIL-31/33/35): r1 TIL-31 posted 8 Dec 16:48 (49 min late = confound for its day-1 reach); primary IG shares per 1,000 reach (baseline 0 on 31 reels); review ≈ 19 Dec.
- E19 portfolio: four upper-tier reels in a row (TIL-27..30: 1,199 / 1,051 / 1,142 / 1,098) across CORE and EXPLORE → tier tracks topic family. Mid gate 13 Dec. E25 waits for 13 Dec.

## Winner family (topic gate from 2 Dec)
Top IG reels: olive-oil pool 3,285 · mercury pool 1,779 · ice warship 1,738 · coffee 1,731 · toast 1,663 · push a ship 1,663 · egg 1,661 · heart vs hummingbird 1,624 · sound at walking speed 1,489 (24 h). Low tier (≤ 600 reach): space premises, bacteria, mantis, phone self-test. Rule: YOU/your body + a kitchen or everyday object/liquid + an outcome that sounds wrong; deprioritise animal/biology close-ups and history.

## Latest numbers (build-run capture 8 Dec 16:49 / 17:02 EET; guard did not capture)
Totals 59,843 views (IG 31,033 + YT channel 28,810) · IG followers 7 · YT subs 9 · 0 shares ever · 0 breakouts. Medians TIL-01..28: IG views 884, reach 670.
| Reel | Age | IG views / reach | Hook hold | Watch | YT |
|---|---|---|---|---|---|
| TIL-27 ice warship (E22 r2) | 4.0 d | 1,738 / 1,199 | 61.6 % | 9.2 s | 265 |
| TIL-28 avalanche (EXPLORE) | 70.4 h | 1,425 / 1,051 | 62.4 % | 8.8 s | 1,386 |
| TIL-29 heart (E22 r3) | 48.8 h | 1,624 / 1,142 | 69.1 % | 9.1 s | 1,149 |
| TIL-30 sound (CORE) | 24.8 h | 1,489 / 1,098 | 68.0 % | 9.2 s | 1,439 |
| TIL-31 microwave (E27 r1) | 0 h | 0 / 0 | – | – | 3 |

## FORMAT SWITCH (Claudio, 9 Dec, chat): What-If format from the 9 Dec slot — overrides the 15 s template
Spec: STRATEGY.md last NEXT BUILD INSTRUCTION + episodes/33-caffeine-whatif/README.md + pipeline/whatif/ (voice_wi.py → wi.py mix → wi.py ovl → assemble.sh; edit LINES, NOTES and slot durations per episode). 30 s · 6 Higgsfield shots (Seedance auto, 9:16, **480p** (Claudio 9 Dec), no AI audio, 15 credits each ≈ 90/reel; balance ≈ 1,126 ⇒ ≈ 12 reels) · am_michael 0.98 · 2–4-word captions · tiny source notes · end: follow line + disclaimer note · caption ⚠️ + 🔔 lines unchanged. No title, chips, FOLLOW pill, card or TOMORROW end card. If a shot is flagged by Higgsfield, regenerate once with a safer prompt. If credits < 150 or Higgsfield fails: push-notify; move the parked TIL-32 into READY so the slot is never empty.

## Format direction (Claudio, 9 Dec) — see BRIEF.md amendment
W-lane = what.if.explainer-type premises (body / everyday myth-buster, named second person, verdict + source in caption, amplify hits in 48 h). Replaces EXPLORE X-rotation from TIL-34; TIL-33 (E27 spoons) and TIL-35 stay. E25 starts with first W reel. Principles only, no copying. Judge at 13 Dec check.

## Checkpoint rule (Claudio, 9 Dec)
No capture in a checkpoint window → read the first capture ≥ 44 h after posting (free), state the actual age; never add snapshot runs for checkpoints. Make 8451991 now fails loudly on an IG API error; still verify new IG rows exist after each run.

## Checkpoints due next
9 Dec: TIL-26 7 d · TIL-29 72 h · TIL-31 24 h (≈ 16:48). 10 Dec: TIL-30 72 h · TIL-32 24 h (if posted 9 Dec). 11 Dec: TIL-27 7 d · TIL-31 72 h. 12 Dec: TIL-28 7 d. 13 Dec: TIL-29 7 d. Filled 8 Dec: TIL-30 24 h, TIL-28 72 h (70.4 h), TIL-25 7 d (168.7 h).

## Pending Claudio decisions
- Guard miss on 8 Dec: check scheduled task "TIL publish-only — 16:00 slot guard" ran today (Make was degraded; cause unconfirmed from this run).
- Proposal: make IG insights scenario 8451991 fail loudly on 0 media.
- Higgsfield A/B test of an AI-generated hook shot (needs an API key at open.higgsfield.ai if automated).

## Build tips (full notes: README.md, last 20 lines)
Install bpy wheel via proxy (~1 min, background at run start). Episode 32 (tank + set B hull, ~110 objects) rendered at only ~4–5 frames/min with 2 processes (≈ 75 min) — start the full render early. Max 2 rounds of test stills. `loft()` in scene_ep32.py builds tapered hulls/paper boats from two outlines. TexCoord "Object" returns 0 in this bpy build — use Geometry Position − centre. Keep camera-facing labels between 27 % and 65 % of frame height (chips at 470 px, captions from ~1250 px).
