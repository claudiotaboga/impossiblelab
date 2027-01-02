# TIL-59 brief — A PENNY FROM A SKYSCRAPER (Playbook v5 answer-first + v5.1 hooks · V4 · all-Blender control)
Built 2 Jan 2027 (scheduled build run, unattended) for the Sun 3 Jan 16:00 slot. Binding: TIL-58 end card "TOMORROW: A PENNY FROM A SKYSCRAPER".

## 1. Performance update (guard capture 2 Jan 15:02 CET)
- TIL-57 (v5 reel 1, Dead Sea) 24 h: IG views 985 / reach 798 = 1.44× the 556 rolling median (55 reels), 2.4× the last-20 median of 408 views (hit bar 1,223: not a hit); hook hold 60.8 % (bet reels 49.5–57.5 %); watch 7.9 s = 53 %; 0 shares/saves; YT 1,277.
- TIL-55 72 h: 173 / 127, YT 1,258 (final tier). TIL-50 7 d: 274 / 211 (final). TIL-58 published 16:00 today (reads 3 Jan).

## 2. Evidence → decision
| Observation | Evidence | Decision |
|---|---|---|
| Answer-first lifted hold +3–11 pts | TIL-57 60.8 % vs TIL-53..56 49.5–57.5 % | Keep v5: answer pill + claim from frame 0 |
| Still 0 sends | 12 shares + saves lifetime (0.34 / 1,000 reach) | Myth-bust everyone has heard ("penny kills") → send to the friend who believes it |
| v5.1 hook rules (Claudio 2 Jan) | — | Frame 0 in motion (penny landing on his forehead), hard cut at 1.65 s, title+pill 7 words ≠ line 1, tick at 0:00 |
| Hybrid control slot | test plan | All-Blender, 0 Higgsfield credits |

## 3. Concept, audience, send test
A physicist looks up; a penny lands on his forehead and bounces off (frame 0). Then the fall down a 120 m tower with a live speed readout that stops climbing at ≈ 40 km/h after the red 15 m band; bars: with air 40 vs no air 335 km/h; kicker: the real tester got hit in the face and it bounced off. Audience: anyone who grew up with the penny myth, city workers, kids. Send test: "send this to the friend who still believes the penny myth" — passes.

## 4. Hooks (≤ 6 words, answer-first) — pattern (c) contrarian
1. "A falling penny can't kill you." ← WINNER (kills a famous belief in 6 words; frame 0 shows it bouncing off a face)
2. "The penny myth is wrong." (c)
3. "Forty km/h. From any height." (e)
4. "Stop fearing pennies from skyscrapers." (a)
5. "Nobody tells you pennies flutter." (b)

## 5. Script (15.0 s, Kokoro af_heart 1.10, 46 words, speech 11.7 s, card 13.03 s)
| t (s) | Visual | Speech | On screen | Audio |
|---|---|---|---|---|
| 0.00 | Physicist looking up, penny landing on his forehead, bounces (in motion at frame 0), ring | A falling penny can't kill you. | title PENNY FROM A SKYSCRAPER + green pill ONLY 40 km/h | tick 0:00, tink 0.14 |
| 1.65 | HARD CUT: follow-cam down the tower, penny flutters | It's flat and light, so it flutters. | live speed readout | whoosh + wind |
| 3.61 | Passes the red 15 m band, readout stops at 40 | Air caps its speed within fifteen metres. | chip TOP SPEED AFTER ≈ 15 m | wind |
| 5.79 | Still falling, floors stream past | It lands at about forty kilometres an hour. | chip ≈ 40 km/h · 25 mph; FOLLOW 5.0–8.2 | wind |
| 8.10 | Bars: blue 40 vs red column shooting to 335 | No air? It'd hit at over three hundred. | WITH AIR ≈ 40 / NO AIR ≈ 335 km/h | whoosh + counter |
| 10.34 | Back to the physicist; push-in | A physicist got hit in the face. | chip VIRGINIA TECH WIND-TUNNEL TEST | — |
| 12.17 | Penny lands on his forehead, bounces | It bounced off. | — | tink |
| 13.03 | Card | — | THE REAL SCIENCE + red disclaimer; TOMORROW: AN EGG THAT FLOATS; FOLLOW pill | — |
| 14.58 | Loop to the frame-0 framing | — | — | tick |

## 6. Scene notes
scene_ep59.py (ep57 helpers): FACE set (mannequin in white coat, tilt-able head with glasses, 3 glass towers, road), FALL set x=100 (120 m tower, red 15 m band, cars below; penny 6 m out, terminal-speed sim v = vt·tanh(gt/vt), vt 11.18 m/s), BARS set x=200. Penny shown ×1.4 for legibility. screen.json = penny / bar screen positions for the overlay ring, readout and bar labels. 486×864, 8 samples, 2 processes, ≈ 20 s/frame.

## 7. Caption / hashtags
See meta.json (share line "the friend who still believes the penny myth", series line → tomorrow B4 + 🔔 follow, ⚠️ Don't try this, 8 hashtags). Title: "Can a penny from a skyscraper kill you? #physics".

## 8. Experiment record
Playbook v5 reel 3 + first v5.1 hook reel; hybrid test all-Blender CONTROL (TIL-57/59/61 vs TIL-58/60/62). Higgsfield credits used: 0. Metric: hook hold at 24 h (target ≥ 62 %), reach vs 556 median. Next: TIL-60 = B4 egg floats in salty water (binding, hybrid slot). V6 bubbly water skipped as tomorrow's topic: May & Monaghan's single-bubble result contradicts the simple claim → re-verify before use.

## 9. Sources (verified 2 Jan)
- LiveScience "Life's Little Mysteries" 18832 (Bloomfield, Virginia Tech wind tunnel): terminal ≈ 25 mph (40 km/h) after ≈ 50 ft (15 m); flutters like a leaf; feels like a flick; 208 mph (335 km/h) without air resistance.
- Scientific American "Could a penny dropped off a skyscraper kill you?": same figures; "one bounced off my face once".
- UIUC Physics Van Q&A 8546: order 20–30 mph; "a jolt but not enough to kill you".
- US Mint coin specifications: cent 2.500 g, 19.05 mm.
