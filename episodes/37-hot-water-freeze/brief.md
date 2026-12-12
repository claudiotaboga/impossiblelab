# TIL-37 brief — Hot water doesn't freeze faster (W-lane myth-buster · winner family · normal 15 s Blender)
Built 12 Dec 2026 (production run) for the 13 Dec 16:00 slot. Topic I6 — BINDING (TIL-36 end card "TOMORROW: DOES HOT WATER FREEZE FASTER?").

## 1. Performance update (guard capture 12 Dec 15:01–15:02 CET)
- TIL-32 paper boat (first normal-format reel after What-If) at 24 h: 1,462 IG views / 1,023 reach (−7 % vs TIL-23..31 median ≈ 1,100), hook hold 59.0 % (median 62.4 %), 9.2 s avg watch (61 %), 0 shares, 1 save, YT 1,076.
- TIL-34 spoons at 48 h: 1,074 reach; TIL-33 caffeine at 72 h: 115 reach (frozen); TIL-28 avalanche at ~7 d: 1,054 reach, YT 1,449.
- 0 IG shares in 36 reels; IG followers 7, YT subs 11, YT channel 33,704 views.
- Changes: none (10 Dec NEXT BUILD INSTRUCTION applied as is).

## 2. Evidence → decision
| Observation | Evidence | Creative decision |
|---|---|---|
| Kitchen/body verdicts hold the ≈ 1,000 reach floor | TIL-32 1,023 · TIL-34 1,074 at 24–48 h | Kitchen myth with the verdict in the hook |
| YOU + everyday object + outcome that sounds wrong wins | olive oil 3,285 · coffee 1,731 · toast 1,663 views | Your hand + your freezer + "hot doesn't win" |
| Hand in first 0.5 s (E22) | ≥ 1,000 reach in 2 of 3 rounds | Your hand sets the steaming cup down at t = 0 |
| 0 shares | 36 reels | A line people use to win an argument: "move the thermometer 1 cm and the myth appears" |

## 3. Concept · audience · send test
Concept: inside a −18 °C freezer, a cold cup (22 °C) and your steaming hot cup (85 °C); readouts race in a time-lapse; cold hits 0 °C at 1 h 47 (ice), hot at 3 h 00; amber "heat to lose" columns 22 vs 85; then two thermometer probes: moving the hot cup's probe 1 cm into the colder top layer fakes a "hot wins" 0 °C.
Audience: everyone who heard "hot water freezes faster" (ice-tray families, science-class kids, pub-quiz people).
Send test: "the friend who fills ice trays with hot water because it's faster" gets this to settle the argument.

## 4. Five hooks
1. **"Hot water doesn't freeze faster."** + your hand with a steaming cup — WINNER (verdict in 1.6 s; everyday object in frame 0; contradicts a widely repeated claim).
2. "Hot water freezes faster? Timed it." — verdict arrives too late (fails A1).
3. "The cold cup wins by over an hour." — strong number, but loses the myth framing.
4. Visual: both cups, giant stopwatch, no line — weaker without the verdict.
5. "Scientists fooled by one centimetre." — curiosity, but no verdict in 2 s.

## 5. Script (15.0 s, Kokoro af_heart 1.10; real line starts)
| t (s) | Visual | Speech | On screen | Audio |
|---|---|---|---|---|
| 0.20 | freezer; hand sets steaming orange cup next to blue cup | Hot water doesn't freeze faster. | TITLE HOT WATER DOESN'T / FREEZE FASTER | freezer hum, clink |
| 2.02 | both cups, readouts 22 °C / 85 °C · 0 h 00 | Cold cup, hot cup, same freezer. | chip SAME FREEZER · −18 °C | — |
| 3.96 | time-lapse, readouts race; cold → 0 °C ✓ 1 h 47, ice cap | The cold one hits zero in under two hours. | chip COLD 22 °C → 0 °C: 1 h 47 min; FOLLOW pill 5.0–8.2 | ticks, crack |
| 6.43 | hot cools (orange → blue), 0 °C ✓ 3 h 00 | The hot one? Over an hour longer. | chip HOT 85 °C → 0 °C: 3 h 00 min | crack |
| 8.38 | amber columns 22° vs 85° "HEAT TO LOSE" | More heat to lose. | — | whoomph |
| 9.63 | push-in, two probes, both 4 °C | So why the myth? | — | whoosh |
| 10.69 | hot probe slides up 1 cm, reads 0 °C ✓; "1 cm" bracket | Move the thermometer one centimetre, and the myth appears. | — | beep |
| 13.48 | card + TOMORROW + FOLLOW; 13.78 hand returns, lifts hot cup to hook pose (loop) | — | THE REAL SCIENCE + red disclaimer | thud |
Words: 44. Speech ends 13.43 s.

## 6. Scene notes
pipeline/reference/scene_ep37.py (helpers from scene_ep36). Freezer interior = boxes with noise frost; cups = open cylinders (glass) + Emission/Transparent water; readouts = text bodies + hot-water emission colour/strength set in a `frame_change_pre` handler (keyframes on sockets don't render). Readout model: Newton cooling to −18 °C fitted to the paper's two measured times (intermediate values illustrative). Probe demo: below 4 °C the coldest water sits on top, so the hot cup's probe is moved UP 1 cm.

## 7. Caption / cover / hashtags
Caption v2 in meta.json (verdict + source, share line, series line naming tomorrow + follow invite, "⚠️ Don't try this." line, 8 hashtags). Cover: HOT WATER DOESN'T FREEZE FASTER. YT/FB title: "Does hot water really freeze faster?" (36 chars).

## 8. Alternative openings (not produced)
A. Ice tray being filled from a steaming kettle, freeze-frame, red X: "Stop doing this."
B. Two cups and a stopwatch already at 1:47: "The cold one won. By an hour."

## 9. Experiment record
No new variable (normal format, W-lane r3: verdict + source in caption). Read-out at nearest capture ≥ 24 h: IG reach vs TIL-23..31 median ≈ 1,100; hook hold vs 62.4 %; shares per 1,000 reach (baseline 0).

## 10. Sources
Burridge & Linden, "Questioning the Mpemba effect: hot water does not cool more quickly than cold", Sci. Rep. 6, 37665 (2016), PMC5121640: 400 g, −18 °C freezer, 21.8 / 57.3 / 84.7 °C → 0 °C in 6,397 / 9,504 / 10,812 s; 1 cm thermocouple offset can mimic the effect. Mpemba & Osborne, Phys. Educ. 1969 (original claim). Chemistry World (debate continues on special cases).
