# TIL-30 — If sound travelled at walking speed (CORE V5, lane E, E22 hand constant) · built 6 Dec 2026
Binding: TIL-29 end card "TOMORROW: SOUND AT WALKING SPEED". Instruction: STRATEGY.md 5 Dec weekly line + 5 Dec addendum, confirmed "keep current" by the 6 Dec weekly check. Posts Mon 7 Dec 16:00 (daily).

## Performance update (guard capture 6 Dec 15:02 CET)
- Totals 55,465 views (IG 27,896 + YT 27,569) · IG followers 7 · YT subs 9 · 0 shares in 29 reels · 0 breakouts (max ÷ median 3,285 / 758 = 4.3×).
- TIL-28 avalanche (EXPLORE) at 21.6 h: 1,403 views / 1,033 reach, hook hold 61.9 %, watch 8.7 s (58 %); YT 1,233 — upper tier.
- TIL-27 ice warship (E22 r2) at 49 h: 1,738 / 1,199 (flat since 26 h: tier fixed in day 1, confirmed again).
- Uncertain: E22 r3 (TIL-29) has no data yet; shares still 0 → conversion is the bottleneck, not reach.
- Change: none (keep current). Everyday kitchen + YOUR hand at frame 0, per the instruction.

## Evidence → decision
| Observation | Evidence | Creative decision |
|---|---|---|
| Upper tier = you + everyday object/place | TIL-27 1,199, TIL-21 toast 1,146, TIL-28 1,033 | POV in your kitchen, your waving hand at t = 0 |
| Tier decided in the first day; hold ≈ 62 % | medians 62.4 % / 8.9 s | Claim + visible problem (word stuck in front of you) in frame 0–1 s |
| Watch ≈ 9 s | median 8.9 s | 3.6 s payoff by 4.2 s; car beat by 8 s |
| 0 shares | 29 reels | Send line tied to a felt situation (the friend who replies late) |

## Concept · audience · send test
POV: you wave and say hello across your kitchen; the word "HELLO" visibly crawls over the floor at walking pace while a timer counts; your friend only hears it at 3.6 s. Street beat: a car honks and passes a pedestrian before its own honk. Twist: walk toward your friend while talking and you arrive together with your words.
Audience: curious adults 18–45, families, physics-curious teens. Send test: "someone sends this to the friend who always answers three seconds late, because now there's a physics excuse."

## Five hooks (first 1–2 s)
1. "Your hello: nearly four seconds late." + your hand waving, the word stuck in front of you, timer at 0.0 s — **WINNER**: you + everyday place + outcome that sounds wrong; image and line say the same thing.
2. "Sound just slowed to walking speed." (premise first, no personal stake).
3. "Your friend can't hear you yet." (tension but vague).
4. "A car that outruns its own horn." (strong image, not about you; kept as line 4).
5. "Say hi. Wait four seconds." (instruction, risks reading as bait).

## Script (15 s, Kokoro af_heart 1.10, 34 words, 6 lines)
| t (s) | Visual | Speech | On-screen text | Edit / audio |
|---|---|---|---|---|
| 0.0–2.3 | POV kitchen, your hand waves; friend 5 m away; HELLO leaves at 0.55 s, floor rings; timer 0.0→1.1 s | "Your hello: nearly four seconds late." | title; timer "SINCE YOU SAID IT" | chime at 0.55, ticks every 0.5 s |
| 2.3–4.1 | raised 3/4 from behind you; HELLO + "1.4 m/s" crawling along the 5 m tape | "Sound now moves at walking speed." | chip SOUND: 343 m/s → 1.4 m/s | whoosh cut |
| 4.1–6.3 | close on friend: HELLO arrives at 4.12 s, she waves back; timer freezes 3.6 s | "Five metres? Almost four seconds." | chip 5 m ÷ 1.4 m/s ≈ 3.6 s | arrival chime |
| 6.3–8.7 | street, high wide: car honks at −6 m, passes the pedestrian (you), gone; HONK ring still crawling | "Outside, a passing car beats its own horn." | chip CAR AT 50 km/h ≈ 10× WALKING SPEED; FOLLOW pill 5.0–8.2 | engine pass-by, horn only at 8.4 s |
| 8.7–9.7 | back in kitchen, raised view, you at 1.4 m | "The weirdest part?" | — | music drops |
| 9.85–12.0 | you walk toward her, "HI" rides in front of your face, arrives with you at 12.1 s | "Walk toward them: you arrive with your words." | HI · 1.4 m/s | footsteps, chime |
| 12.0–15 | card; 13.85 TOMORROW + FOLLOW; 14.0 back to the POV hook (loop) | — | THE REAL SCIENCE + red disclaimer | thud |

## Scene notes (pipeline/reference/scene_ep30.py)
Primitives only: kitchen (cabinets, worktop, fridge, table, 5 m floor tape), two mannequins (you blue, friend red), E22 POV hand, torus rings scaled at 1.4 m/s, camera-facing labels, camera-locked timer HUD; street set at x = 40 (road, pavements, houses, box car at 13.9 m/s, pedestrian). Render 486×864, 8 samples, ~15 frames/min with 2 processes.

## Caption · cover · hashtags
Cover headline: "YOUR HELLO: 4 SECONDS LATE". Caption in meta.json (v2: share line + series line with follow invite + "⚠️ Don't try this." line, 7 hashtags).

## Alternative openings (future tests, not produced)
A. Car first: "This car outruns its own horn." (street wide at t = 0).
B. Thunder: "This thunder arrives half an hour late." (3 km ÷ 1.4 m/s ≈ 36 min; needs a storm set).

## Experiment record
E22 constant (not a new round): POV hand at t = 0 kept; no new variable. Hypothesis carried: you/your hand + everyday object at t = 0 lifts IG reach into the ≥ 1,000 tier. Primary metric IG reach at ~24 h (baseline CORE median 1,171); secondary shares per 1,000 reach (baseline 0). Checkpoints 8 Dec (24 h), 10 Dec (72 h), 14 Dec (7 d). Disclaimer: "⚠️ Don't try this." (road safety; not a harmless self-test).
