# TIL-32 brief — Paper boat vs cargo ship: why both float (CORE V13 · lane D · E22 hand constant)
Built 8 Dec 2026 (production run) for the next 16:00 slot. Binding: TIL-31 end card "TOMORROW: PAPER BOAT VS CARGO SHIP".

## 1. Performance update (latest capture = guard 7 Dec 16:01 EET; no capture 8 Dec — Make degraded, guard did not run)
- Shows: E22 POV hand 2 of 3 rounds ≥ 1,000 IG reach (TIL-27 1,199 · TIL-29 1,140); upper tier = winner-family topics.
- Shows: 0 IG shares on 30 reels; IG followers 7; YT subs 9.
- Uncertain: TIL-30 (sound) and TIL-31 (microwave, E27 r1) have no ≥ 24 h data yet.
- Changes: none (NEXT BUILD INSTRUCTION "keep current"). CORE, hand constant, winner-family stake (your kitchen tank + your paper boat).

## 2. Evidence → decision
| Observation | Evidence | Creative decision |
|---|---|---|
| Ships + water + YOU win | push a ship 1,175 · ice warship 1,199 reach | Your paper boat beside a cargo ship, same tank |
| Hand in first 0.5 s (E22) | 2 of 3 rounds ≥ 1,000 | Hand drops the paper boat at 0.10 s |
| "Sounds wrong" hook | olive-oil 2,149 reach | 8× heavier steel floats; your boat and the ship obey one rule |
| 0 shares | 30 reels | Twist line people repeat: "Paper drinks water." |

## 3. Concept · audience · send test
Concept: one tank, your paper boat and a cargo ship; a bolt sinks; a cut-away hull is mostly air and settles until it pushes aside its own weight; teaspoon vs 200,000+ tonnes; the paper boat soaks and sinks.
Audience: parents + kids folding boats, curious adults, ship/engineering fans.
Send test: "This is why your paper boat sinks and the ship doesn't" → to the parent who folds boats with their kid.

## 4. Five hooks
1. **"Paper boat. Cargo ship. Same trick."** + hand drops the boat beside the ship — WINNER (both subjects on screen, promise of one rule, 6 words).
2. "Steel sinks. So why don't ships?" — classic, more generic.
3. "Your paper boat floats like a tanker." — 7 words, weaker image.
4. Visual: steel bolt sinks next to the ship, no line — strong but no YOU.
5. "Which one sinks first?" — bait-adjacent, answer obvious.
Why 1: names both subjects in 1.9 s, the hand action carries the first 0.5 s (E22).

## 5. Script (15.0 s, Kokoro af_heart 1.10; real line starts)
| t (s) | Visual | Speech | On screen | Edit / audio |
|---|---|---|---|---|
| 0.20 | tank, cargo ship back-left; hand drops paper boat 0.10 s | Paper boat. Cargo ship. Same trick. | TITLE PAPER BOAT VS / CARGO SHIP; labels | rustle, plink |
| 2.50 | low view through the pane: steel bolt splashes and sinks | Steel is eight times heavier than water. | chip 1 STEEL ≈ 8× HEAVIER THAN WATER | gloop, thud |
| 4.59 | set B: giant cut-away hull floating, "AIR", "THIN STEEL SKIN" | But a hull is mostly air. | FOLLOW pill 5.0–8.2 | whoosh |
| 6.10 | three crates drop in, hull settles; below-waterline volume glows blue | It sinks until it shoves aside its own weight. | chip 2 FLOAT = PUSH ASIDE YOUR OWN WEIGHT; WATER PUSHED ASIDE | thuds |
| 8.39 | close on paper boat, teaspoon of water | Your boat: one teaspoon. | ≈ 1 TEASPOON | clink |
| 9.88 | cargo ship: two more container tiers stack, ship settles | The ship: over two hundred thousand tonnes. | chip 3 LOADED GIANT: ≈ 16 m BELOW THE WATER; 200,000+ TONNES | ticks, rumble |
| 12.16 | paper boat turns grey, tilts, sinks lower | The catch? Paper drinks water. | SOAKING UP WATER | squish |
| 13.71 | card + TOMORROW + FOLLOW; 13.96 hook framing, boat drops 14.70 (loop) | — | THE REAL SCIENCE + red disclaimer | thud |
Words: 41. Speech ends 13.66 s.

## 6. Scene notes
pipeline/reference/scene_ep32.py (from scene_ep27 tank + hand). loft() helper builds the paper boat and pointed hull from two outlines; paper colour keyed dry → wet via a Mix node; displaced volume = emissive/transparent box scaled to the draft.

## 7. Caption / cover / hashtags
Caption v2 in meta.json (share line + series line with follow invite + "⚠️ Don't try this." line, 8 hashtags).
Cover: PAPER BOAT VS CARGO SHIP · YouTube/Facebook title: "Why a paper boat and a cargo ship float the same way" (52 chars).

## 8. Alternative openings (not produced)
A. Bolt sinks first at t = 0, "Steel sinks. Ships don't."
B. Paper boat already soggy and sinking, rewind: "This boat lost to physics."

## 9. Experiment record
No new variable (E22 hand constant; E22 verdict 13 Dec). Read-out: IG reach at nearest capture ≥ 24 h vs CORE median ≈ 1,169; shares per 1,000 reach (baseline 0).

## 10. Sources
Britannica "Archimedes' principle"; Physics Factbook "Density of Steel" (7.75–8.05 g/cm³); Wikipedia "Grammage" (80 g/m²) + ISO 216 A4 = 0.06237 m² → 4.99 g; Wikipedia "MSC Oscar" (395.4 m, 197,362 DWT, draught 16 m); Hamburg port / Wikipedia Evergreen A-class (400 m, draught up to 17 m).
