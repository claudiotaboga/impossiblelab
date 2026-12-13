# TIL-38 brief — Your friend's ice is 92 % hidden (W-lane · winner family · E25 r1 · normal 15 s Blender)
Built 13 Dec 2026 (production run) for the 14 Dec 16:00 slot. Topic I11 — BINDING (TIL-37 end card "TOMORROW: HOW MUCH OF YOUR ICE CUBE IS HIDDEN?").

## 1. Performance update (guard capture 13 Dec 15:01–15:02 CET)
- TIL-36 head-heat myth at 25 h: 1,571 IG views / 1,098 reach (≈ 1.0× TIL-23..31 median ≈ 1,100), hook hold 64.8 % (median 62.4 %), 9.3 s avg watch (62 %), 0 shares, YT 1,154.
- TIL-32 paper boat at 49 h: 1,024 reach, 1 save; TIL-34 spoons (What-If 30 s) at 73 h: 1,075 reach, hook hold 68 %, 12.5 s (42 %).
- TIL-37 posted 16:00:47 (no data yet). 0 IG shares in 37 reels. IG followers 7, YT subs 12.
- Changes: E25 r1 applied (13 Dec weekly NEXT BUILD INSTRUCTION). No other change.

## 2. Evidence → decision
| Observation | Evidence | Creative decision |
|---|---|---|
| W-lane kitchen/body verdicts hold the ≈ 1,100 floor | TIL-36 1,098 @25 h · TIL-32 1,024 · TIL-34 1,075 | Kitchen verdict, number in the hook |
| Bottleneck = sends (0 in 37 reels) | weekly check 13 Dec | E25: hook + title name "your friend" (one variable) |
| Hand in first 0.5 s holds (E22 standing) | ≥ 1,000 reach in 3 rounds | Your hand holds the cube over the glass at t = 0 |
| Myth/verdict + number earns hook hold | TIL-36 64.8 %, TIL-29/30 68–69 % | "92 %" spoken + on title within 2 s |

## 3. Concept · audience · send test
Concept: your friend's brim-full glass on a counter; your hand drops one cube; only a sliver (8 %) stays above the amber waterline, the hidden 92 % glows blue; pan to a mini sea tank with an iceberg (≈ 89 % under); back to the glass: time-lapse melt, the level line never moves ("LEVEL: SAME ✓").
Audience: anyone who makes drinks for friends; quiz/trivia people; people who think a melting cube will overflow the glass.
Send test: "the friend who always asks for extra ice" gets this because their glass is the example.

## 4. Five hooks
1. **"Your friend's ice is ninety-two percent hidden."** + your hand holding a cube over their glass — WINNER (E25 person + everyday object + number verdict in 2.4 s, title states it at t = 0).
2. "Your ice cube is lying to you." — curiosity, no verdict (fails A1).
3. "Only 8 % of your friend's ice shows." — same verdict, but "8 %" undersells the surprise.
4. "Fill it to the brim. Add ice." — sets up the overflow twist; verdict too late.
5. Visual only: glowing hidden cube, no line — weaker without the number.

## 5. Script (15.0 s, Kokoro af_heart 1.10; real line starts)
| t (s) | Visual | Speech | On screen | Audio |
|---|---|---|---|---|
| 0.20 | hand holds cube over brim-full glass; drop 0.85, plop 1.25; hidden part glows | Your friend's ice is ninety-two percent hidden. | TITLE YOUR FRIEND'S ICE IS / 92 % HIDDEN | clink, plop |
| 2.71 | push in; amber waterline ring | Drop a cube in their water. | chip ONE ICE CUBE · FULL GLASS | — |
| 4.11 | slow push, cube bobs | Ice is about eight percent lighter, so it floats. | chip ICE 917 vs WATER 1,000 kg/m³; FOLLOW 5.0–8.2 | — |
| 6.66 | bracket + "8 % above" / "92 % hidden" labels | But less than a tenth pokes out. | — | — |
| 8.29 | pan to sea tank: iceberg, hidden bulk glows | Icebergs too: about ninety percent underwater. | chip SEAWATER ICEBERG: ≈ 89 % UNDER | shimmer |
| 10.99 | back to glass, time-lapse melt "melting… 0→40 min" | And when it melts? | — | clock ticks |
| 12.00 | cube gone, ring unmoved, "LEVEL: SAME ✓" | The water level stays put. | — | beep |
| 13.36 | card + TOMORROW + FOLLOW; 13.66 hand returns with a fresh cube to hook pose (loop) | — | THE REAL SCIENCE + red disclaimer | thud |
Words: 44. Speech ends 13.31 s.

## 6. Scene notes
pipeline/reference/scene_ep38.py (helpers from ep37). Cube = two boxes scaled to 91.7 % / 8.3 % of the side (blue-glow emission/transparent below, white ice above), placed so the split sits exactly on the waterline; melt = uniform shrink (volume → 0) about the waterline. Hidden-part colour/strength set in a frame_change_pre handler (white in hand → blue once floating). Sea tank set B at x = 0.60 (icosphere bulk + cone tip). Camera centred left for the melt labels, right for the 8/92 labels.

## 7. Caption / cover / hashtags
Caption v2 in meta.json (verdict + sources, share line naming the friend, series line naming tomorrow + follow invite, "⚠️ Don't try this." line, 8 hashtags). Cover: YOUR FRIEND'S ICE IS 92 % HIDDEN. YT/FB title: "How much of your ice cube is really hidden?"

## 8. Alternative openings (not produced)
A. Brim-full glass, finger poised with a cube: "Will this overflow?" → verdict at 1.5 s.
B. Split frame: cube from above (tiny) vs cut-away side (huge blue): "This is the part you see."

## 9. Experiment record
E25 r1 (one variable: named second person in hook + title). Primary metric: IG shares per 1,000 reach at ≥ 48 h (baseline 0 in 37 reels). Secondary: reach vs ≈ 1,100 median, hook hold vs 62.4 %. Read: 20 Dec weekly check on TIL-38..41 (signal ≥ 2 shares, median reach ≥ 900). Disclaimer: ⚠️ (water involved → not the ✅ self-test variant).

## 10. Sources
Webb, Introduction to Oceanography §14.2 (ice ≈ 0.917 g/cm³; ≈ 89 % of an iceberg submerged in seawater). USGS Water Science School, Water Density (water 0.99987 g/cm³ at 0 °C, 1.000 at 4 °C; ~10 % of an ice cube above water). University of Illinois Physics Van Q&A 1650 (melting floating ice: level stays the same; tiny thermal shifts). NOAA GML iceberg activity (ice 0.92, seawater ≈ 1.03 g/mL).
