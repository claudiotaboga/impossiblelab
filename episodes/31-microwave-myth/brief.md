# TIL-31 brief — The microwave myth: same soup, plate vs mug (EXPLORE X1-d · lane C · E27 r1)
Built 7 Dec 2026 (production run) for the 8 Dec 16:00 slot. Binding: TIL-30 end card "TOMORROW: THE MICROWAVE MYTH".

## 1. Performance update (guard capture 7 Dec 16:01 EET)
- Shows: TIL-29 heart (E22 r3) 1,140 IG reach at 24 h → E22 now 2 of 3 rounds ≥ 1,000 (r2 1,199, r3 1,140) = pass criterion met early (formal verdict 13 Dec).
- Shows: three upper-tier reels in a row (TIL-27/28/29: 1,199 / 1,044 / 1,140 reach); tiers still fixed after day 1.
- Uncertain: conversion — 0 shares on 29 IG reels, followers 7. E27 targets exactly this (shares / 1,000 reach).
- Changes: EXPLORE template switches to E27 (controlled A/B, one change, predict-then-reveal). Nothing else changes.

## 2. Evidence → decision
| Observation | Evidence | Creative decision |
|---|---|---|
| Kitchen/everyday + "sounds wrong" wins | olive-oil 3,285 · coffee 1,731 · egg 1,661 · toast 1,663 reach | Soup, plate, mug, microwave: an object every viewer used today |
| Peers' controlled A/B setups over-perform | simloop.lab same-object A/B 3.4 M (504× median) | Same soup, same power, same 2 min; ONE change: container shape |
| 0 shares ever | 29 reels, 0 IG shares | Practical stake (cold middle) + a fix people pass on |
| Hook hold median 62.5 % | guard capture | Prediction question on screen at t = 0, both containers visible |

## 3. Concept · audience · send test
Concept: two identical bowls of soup, same microwave, same 2 minutes — the cut-away thermal view shows the deep mug's middle still cold.
Audience: anyone who reheats leftovers at work or home (students, office lunch crowd, parents).
Send test: "This is why your soup is lava on the edge and cold in the middle" → sent to the friend/partner who reheats in a giant mug.

## 4. Five hooks (first 1–2 s)
1. **"One is still cold inside."** + both containers in the open microwave, "?" over each — WINNER (E27 predict-then-reveal; names the outcome to bet on, 5 words).
2. "Microwaves don't cook from inside." — myth line, but gives the answer away before the bet.
3. "Your soup is lying to you." — vague, borders on bait.
4. Visual: thermal cut-away first, blue core glowing — strong image but skips the prediction.
5. "Same soup. Different temperature." — weaker stake than "cold inside".
Why 1: it forces a choice (plate or mug) inside 1.5 s and pays off at L5 with a visible blue core.

## 5. Script (15.0 s, Kokoro af_heart 1.10; real line starts)
| t (s) | Visual | Speech | On screen | Edit / audio |
|---|---|---|---|---|
| 0.20 | open microwave, plate (L) + mug (R), "?" labels | One is still cold inside. | TITLE "WHICH ONE IS / STILL COLD INSIDE?" | music in |
| 1.68 | wider, timer 2:00 → 0:00, amber wave dashes | Same soup, same power, same two minutes. | chip 1 SAME SOUP · SAME POWER · SAME 2 MIN | cut whoosh, magnetron hum, 3 beeps |
| 4.06 | cut-away thermal view, hot shell grows, "3 cm" bracket | Microwaves only reach about three centimetres in. | chip 2 ≈ 2.5–4 cm; FOLLOW pill 5.0–8.2 | shimmer |
| 7.04 | push in on plate, red all through | The flat plate heats all the way through. | label HOT ALL THROUGH | whoosh |
| 9.03 | push in on mug, blue middle, seeps slightly | The mug's middle waits for heat to seep in. | chip 3 BEYOND THAT: SLOW CONDUCTION ONLY; label COLD MIDDLE | whoosh |
| 11.28 | spoon lowers into mug | The fix? | — | clink |
| 12.08 | stir → uniform warm orange, STAND 3 MIN | Stir, then let it stand three minutes. | label STIR → STAND 3 MIN | stirring taps |
| 13.85 | card + TOMORROW + FOLLOW; 14.0 back to hook framing (loop) | — | THE REAL SCIENCE + red disclaimer | thud |
Words: 45 (budget 40–46). Speech ends 13.80 s.

## 6. Scene notes
Blender primitives; pipeline/reference/scene_ep31.py. Heat map shader = distance to the nearest surface ÷ δ(t) (δ → 3 cm) on world Position minus container centre (TexCoord Object returned 0 in this bpy build). Cut-away = bmesh bisect keep y > 0 + contextual_create fill. Labels camera-facing, kept between 27 % and 65 % of frame height.

## 7. Caption / cover / hashtags
Caption: see meta.json (caption v2: share line + series line with follow invite + "⚠️ Don't try this." line, 8 hashtags).
Cover headline: WHICH ONE IS STILL COLD INSIDE? · YouTube/Facebook title: "Same soup, same 2 minutes: one is still cold inside" (51 chars).

## 8. Alternative openings (future tests, not produced)
A. Thermal cut-away first (blue core visible at t = 0), question asked after.
B. POV hand lifting the mug, steam, spoon hits the cold centre — "This one lied."

## 9. Experiment record
E27 r1 — hypothesis: a controlled same-scene A/B with a predict-then-reveal hook earns shares where our explainers earn none. Variable: EXPLORE template (one change, prediction hook). Primary metric: IG shares per 1,000 reach (baseline 0 on 29 reels). Secondary: IG reach at 24–44 h vs CORE median ≈ 1,169 / EXPLORE median ≈ 619. Checkpoints 9 Dec (24 h), 11 Dec (72 h), 15 Dec (7 d); E27 review after TIL-35 at ≥ 48 h (≈ 19 Dec).

## 10. Sources
USDA FSIS "Microwave Ovens and Food Safety" (penetrate 1–1½ in; middle cooks by conduction; standing time ≥ 3 min; cold spots); Clemson HGIC / Virginia Tech FST-324 (cold spots, reheat leftovers to 165 °F); explainthatstuff.com (myth: not inside-out).
