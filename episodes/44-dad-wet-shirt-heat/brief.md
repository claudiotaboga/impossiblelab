# TIL-44 brief — Your dad's wet shirt steals his heat (W-lane · E25 r7 · normal 15 s Blender)
Built 19 Dec 2026 (production run) for the 20 Dec 16:00 slot. Topic N1 — BINDING (TIL-43 end card "TOMORROW: DO WET CLOTHES STEAL YOUR HEAT?").

## 1. Performance update (guard capture 19 Dec 15:02 CET)
- TIL-42 heartbeats (E25 r5, "your dad") at 24 h: 696 IG views / 494 reach (0.47× the 1,058 TIL-23..31 median), hook hold 65.2 %, watch 58 %, **3 shares + 1 repost** — the first IG shares since TIL-24 (6.1 per 1,000 reach). YT 1,063.
- TIL-41 at 48 h 608 reach. TIL-40 at 72 h still 2 (YT 1,244). TIL-36 at 7 d 1,098 reach, hold 64.8 %.
- IG followers 7, YT subs 12. Views IG 41,720 + YT 41,926 = 83,646.

## 2. Evidence → decision
| Observation | Evidence | Creative decision |
|---|---|---|
| "Your dad" + body/everyday stakes got the first sends | TIL-42: 3 shares / 494 reach | Same role ("your dad"), same send test (the dad who never takes an umbrella) |
| Flat verdict hooks hold | TIL-39 70 %, TIL-42 65 % | "Your dad's wet shirt steals his heat." (verdict ends 1.9 s, no number) |
| Mid-reel loss | TIL-41 51 % watched | New set every ≈ 1.5–2 s; question at 9.0 s; payoff at 10.9 s |
| Reach dips on r1/r3/r4 | 104 / 2 / 605 | Topic stays in the winner family (YOU/body + everyday object + outcome) |

## 3. Concept · audience · send test
Dad stands soaked in the rain, orange heat wisps leaving his chest; YOUR hand holds out a dry towel (E22). Macro: fabric cross-section — fibres trap still-air pockets; water floods the gaps; heat dots race through ("≈ 23× AIR"). Dad steaming as he dries. A 250 ml glass drains next to a wet shirt while a wall clock races two hours ("UP TO ≈ 2 h").
Audience: families, outdoor people, parents of kids who play in the rain. Send test: "you send this to your dad because he never takes an umbrella".

## 4. Five hooks
1. **"Your dad's wet shirt steals his heat."** — WINNER (person + everyday object + verdict; 7 words, ends 1.9 s).
2. "Rain chills your dad twenty times faster." — false as stated (conduction ratio ≠ total heat loss); rejected.
3. "Your dad's shirt is a heat thief." — metaphor, vaguer.
4. "Drying your shirt costs two hours of heat." — strong number, no person, needs context.
5. "Wet cotton is worse than no shirt?" — not verified; rejected.
Alternative openings for future tests: #4 as a number hook; a POV towel-throw cold open.

## 5. Script (15.0 s, Kokoro af_heart 1.10; real line starts)
| t (s) | Visual | Speech | On screen | Audio |
|---|---|---|---|---|
| 0.20 | dad in the rain, heat wisps; your hand + towel | Your dad's wet shirt steals his heat. | TITLE WET SHIRT STEALS / YOUR DAD'S HEAT | rain, shimmer |
| 2.11 | fabric cross-section, still-air pockets, heat dots stall | Dry cloth traps still air. | STILL AIR · chip DRY FABRIC = TRAPPED STILL AIR | whoomph |
| 3.68 | water rises, air pockets shrink | Water floods those gaps. | WATER | gloop, drip |
| 5.21 | heat dots race up through the water | It carries heat over twenty times better. | ≈ 23× AIR · chip 0.60 vs 0.026 W/m·K; FOLLOW 5.0–8.2 | rising ticks |
| 7.49 | dad under shelter, steam off the shirt | Drying costs even more. | — | hiss |
| 9.05 | glass of water drains beside a wet shirt, steam | One glass of water off his shirt? | 250 ML · chip ≈ 2,430 J PER GRAM | drip |
| 10.85 | wall clock races 2 h | Up to two hours of his body heat. | UP TO ≈ 2 h | ticks, thud |
| 12.61 | card; 13.45 TOMORROW + FOLLOW; loop to the hook framing 13.06 | — | THE REAL SCIENCE + red disclaimer | thud |
Words: 41. Speech ends 12.56 s.

## 6. Scene notes
pipeline/reference/scene_ep44.py: street at night (wall, lit window, door, awning, puddles, 80 rain streaks), jointed dad from ep42 (soaked glossy shirt, frown, shiver), camera-space towel + hand (E22), heat wisps / steam spheres; fabric set (staggered fibre cylinders, still-air spheres that shrink, water box scaled in z, heat dots); table set (glass with draining water, folded wet shirt, wall clock from ep42). ≈ 10–13 s/frame per process.

## 7. Caption / title / hashtags
Caption v2 in meta.json (verdict + sources, share line naming dad, series line with N2 + follow invite, ⚠️ line). Title: "Do wet clothes really steal your heat?" Cover headline: WET SHIRT STEALS YOUR DAD'S HEAT.

## 8. Experiment record
E25 r7 (one variable: named second person in hook + title). Primary metric: IG shares per 1,000 reach at ≥ 48 h (baseline 0 in 41 reels before TIL-42; TIL-42 6.1). Secondary: reach vs ≈ 1,058 median, hook hold vs 62.4 %. Read: 20 Dec weekly check (TIL-38..41), TIL-42..44 feed the next read. Disclaimer ⚠️ (hypothermia risk; not a harmless self-test).

## 9. Sources and limits
Engineering ToolBox: liquid water k = 0.598 W/m·K at 20 °C; air 0.0262 W/m·K at 25 °C → ≈ 23×. U. Minnesota Sea Grant: water cools a person at least 24× faster than air. Engineering ToolBox: heat of vaporization 2,429.8 kJ/kg at 30 °C → 250 g ≈ 607 kJ. HyperPhysics (GSU): basal heat loss ≈ 90 W → 607 kJ ≈ 1.9 h if all of it came from the body (part of the evaporation heat comes from the air, hence "up to"). Broede et al. 2008 (Eur J Appl Physiol): a wet mid layer cut clothing insulation by 9–16 % in their set-up — insulation loss varies with fabric and wetness, so no insulation % is claimed on screen.
