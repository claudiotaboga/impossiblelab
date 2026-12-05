# TIL-29 — Your heart vs a hummingbird's (CORE V6, lane A, E22 r3) · built 5 Dec 2026
Binding: TIL-28 end card "TOMORROW: YOUR HEART VS A HUMMINGBIRD". Instruction: STRATEGY.md NEXT BUILD INSTRUCTION 5 Dec weekly check + 5 Dec addendum (TIL-29 unchanged). Manual run (Claudio, Sat 5 Dec ~18:30): slot already filled by TIL-28 (18:23:54), nothing published. Posts Sun 6 Dec 16:00 (daily cadence).

## Performance update (guard capture 5 Dec 17:26 CET)
- Totals 52,708 views (IG 26,487 + YT 26,221) · IG followers 6 · YT subs 10 · 0 shares in 28 reels · 0 breakouts (max TIL-09 3,285 = 4.1× the 800 IG-view median, TIL-01..27).
- E22 r2 TIL-27 (POV hand + ice cube) at 26.4 h: 1,736 views / 1,198 reach (upper tier, ≥ 1,000 = pass), hook hold 61.7 %, watch 9.2 s (61 %); YT 157 so far.
- E22 r1 TIL-25 (mantis) frozen low: 165 / 128 at 98 h. TIL-26 (phone, EXPLORE) low: 245 / 189 at 74 h.
- Uncertain: topic vs hand — r1 low (animal close-up), r2 high (kitchen object). V6 is animal-adjacent → confound pre-registered (weekly line).
- Change: none (keep current, finish E22). Frame and hook are about YOU (your chest, your hand); the hummingbird is the comparison.

## Evidence → decision
| Observation | Evidence | Creative decision |
|---|---|---|
| Upper tier = you/your object at t = 0 | TIL-27 1,198 reach (hand + ice cube), TIL-21 toast 1,146 | Your hand flat on your chest, heart thumping, at frame 0 |
| Animal/biology close-ups land low | TIL-22 bacteria 138, TIL-25 mantis 128 | Bird is the comparison beside you; wide two-subject hook; close-ups ≤ 2 s each |
| Watch ≈ 9 s of 15 s | median watch 9.0 s | The ×17 claim in line 1, the 100,800-beat payoff by 8 s |
| 0 shares | all reels | Send test built on a felt action (hand on chest) + a surprising twist (bird drops below you) |

## Concept · audience · send test
A see-through anatomy bust with YOUR hand on its chest (heart thumping at 70/min) next to a hovering hummingbird whose heart strobes. Close-ups, then two tubes holding the same 100,800 beats: the bird's fills in 84 min, yours needs 24 h. Night falls: the bird perches in torpor and its heart thumps slower than yours.
Audience: curious adults 18–45, bird-feeder owners, fitness/heart-rate-watch people. Send test: "a smartwatch owner sends this to the friend who brags about their resting heart rate, because a sleeping hummingbird beats it."

## Five hooks (first 1–2 s)
1. "Your heart is seventeen times slower." + your hand on your chest beside the strobing bird heart — **WINNER**: about YOU, a number that sounds wrong, both hearts visible at frame 0 (E22 r3 constant).
2. "Put your hand on your heart." (action, but no claim; promise unclear).
3. "This heart beats 20 times a second." (bird-first = animal close-up family).
4. "A hummingbird would finish your day by lunch." (clever, too slow to parse).
5. "Your heart vs a hummingbird's." (title only, no tension).

## Script (15 s, Kokoro af_heart 1.10, 42 words)
| t (s) | Visual | Speech | On screen | Edit / audio |
|---|---|---|---|---|
| 0.0–1.9 | Wide: bust, your hand on chest, red heart thumping; hummingbird hovering, heart strobing; labels YOU ≈ 70/MIN, HUMMINGBIRD ≈ 1,200/MIN | Your heart is seventeen times slower. | Title YOUR HEART VS / A HUMMINGBIRD'S | heartbeat 70/min, wing hum |
| 2.1–4.1 | Close on the bird, wing blur, heart strobing | A hummingbird's can hit twelve hundred a minute. | Chip 1 ≈ 1,200 BEATS/MIN | cut whoosh, fast ticks 20/s |
| 4.3–6.0 | Close on your chest + hand, slow thump | Yours: about seventy, at rest. | — (FOLLOW pill from 5.0) | heartbeat |
| 6.2–8.1 | Two tubes, SAME 100,800 BEATS: bird tube fills (IT: 84 MIN), yours barely starts (YOU: 24 H) | A day of yours? Under ninety minutes. | Chip 2 SAME 100,800 BEATS | counter ticks + ding |
| 8.3–10.7 | Bird at a flower, orange heat sparks leave its body; label TINY BODY = LOSES HEAT FAST | Tiny bodies lose heat, so it never idles. | — | hum + soft sizzle |
| 10.9–11.5 | Night falls (blue), bird lands on a twig, frost | The twist? | — | music drop, wind |
| 11.7–13.8 | Wide night: bird heart thumps slowly (48/min) beside yours (70); labels IT ≈ 50/MIN, YOU ≈ 70/MIN | On cold nights, it drops below yours. | Chip 3 TORPOR ≈ 50 BEATS/MIN | slow heartbeat |
| 13.8–15 | Card + red disclaimer, TOMORROW: SOUND AT WALKING SPEED, FOLLOW; day hook framing returns (loop) | — | card | thud |

## Scene notes (pipeline/reference/scene_ep29.py)
Bust = Transparent + emission rim (Facing^2.5 × 0.75) so the body reads as a silhouette and the heart stays visible. Bird = primitives at 1.6× (body ellipsoid, throat, beak, wing pivots swinging ±45° on alternate frames + translucent fan); its 1,200/min heart is a per-frame strobe (20 Hz > 12 Hz frame limit). Torpor heart = thump(t, 48). Tubes: fill fraction = clock time; yours = 84/1440 of the bird's. Labels camera-facing with dark plates, kept between 27 % and 65 % of frame height.

## Caption (v2) · cover · hashtags
Cover headline: YOUR HEART VS A HUMMINGBIRD'S. Caption in meta.json (share line: the friend who brags about their resting heart rate; series line + follow invite; "⚠️ Don't try this. Wild hummingbirds are protected — never catch or handle one."). Hashtags (8): #hummingbird #heart #heartrate #science #biology #birds #sciencefacts #theimpossiblelab.
Disclaimer choice: ⚠️ line (not E24): the reel invites no self-test; the real-world risk is handling wild birds.

## Alternative openings (future tests, not produced)
A. Wrist smartwatch reading 70 BPM beside a bird-size watch racing to 1,200 (object-led hook).
B. "A hummingbird would finish your day's heartbeats by 1:30 a.m." over a clock (time-led hook).

## Experiment record
E22 r3 (CORE, POV hand constant). Hypothesis: a reel that opens on YOUR hand on your chest reaches the upper IG tier (≥ 1,000 reach at the nearest capture) even with an animal comparison. One variable: hand-in-frame-0 (unchanged vs r1/r2). Primary metric: IG reach at the nearest capture to 24 h (6 Dec post → 7 Dec 16:00 capture). Baseline: CORE median reach ≈ 1,169 (upper tier), all-reel median 590. Checkpoints 24 h (7 Dec), 72 h (9 Dec), 7 d (13 Dec). E22 verdict 13 Dec: pass = ≥ 2 of 3 reels ≥ 1,000 (r1 fail, r2 pass).
