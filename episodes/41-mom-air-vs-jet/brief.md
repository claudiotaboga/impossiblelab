# TIL-41 brief — Your mom's kitchen air outruns a jet (W-lane · E25 r4 · normal 15 s Blender)
Built 16 Dec 2026 (production run) for the 17 Dec 16:00 slot. Topic I3 — BINDING (TIL-40 end card "TOMORROW: IS YOUR AIR FASTER THAN A JET?").

## 1. Performance update (guard capture 16 Dec 15:02 CET)
- TIL-39 pipes (E25 r2) at 24 h: 1,354 IG views / **1,124 reach (1.02× the ≈ 1,100 median)**, hook hold 70.2 %, 8.1 s (54 %), 0 shares; YT 915.
- TIL-38 ice cube (E25 r1) at 48 h: 130 / 104, still IG low tier; YT 1,004. TIL-37 at 72 h: 1,942 / 1,259 · YT 1,141, 2 saves. TIL-33 at 7 d: 120 / 116 · YT 228.
- 0 IG shares in 39 reels. IG followers 7, YT subs 12. Views IG 40,252 + YT 38,446 = 78,698.
- Changes: none. TIL-39 recovered, so E25 is not flagged; the 20 Dec check rules.

## 2. Evidence → decision
| Observation | Evidence | Creative decision |
|---|---|---|
| Role + flat verdict holds viewers | TIL-39 "your dad's pipes" 70.2 % hook hold vs TIL-38 "92 % hidden" 60.6 % | "Your mom's kitchen air outruns a jet", no number in the hook |
| Mid-reel loss remains | TIL-39 watched 54 % vs TIL-37 72 % | New set or action every ≈ 2 s; smell twist kept for the end |
| Bottleneck = sends | 0 shares in 39 reels | E25 r4: "your mom" in voice + title, she is on screen |
| Hand in first 0.5 s (E22 standing) | standing since 13 Dec | Molecules launch from your open palm at t = 0 |

## 3. Concept · audience · send test
Air molecules leave your palm and overtake an airliner in mom's kitchen. Race, then the puzzle (no wind), the zig-zag collisions, the cancelling arrows, and the smell of dinner that needs a draft.
Audience: curious adults, parents and their kids. Send test: "you send this to your mom because it is her kitchen and it sounds impossible".

## 4. Five hooks
1. **"Your mom's kitchen air outruns a jet."** — WINNER (person + everyday place + verdict that sounds wrong; ends 2.21 s, title on frame 0).
2. "Still air is faster than a jet." — clean paradox, no person.
3. "Your mom breathes faster than jets fly." — ambiguous, not accurate.
4. "The air in this kitchen isn't still." — true, weak.
5. "You're being hit billions of times a second." — strong, but hides the jet promised yesterday.

## 5. Script (15.0 s, Kokoro af_heart 1.10; real line starts)
| t (s) | Visual | Speech | On screen | Audio |
|---|---|---|---|---|
| 0.20 | N₂ off your palm overtakes the airliner, mom behind | Your mom's kitchen air outruns a jet. | TITLE YOUR MOM'S KITCHEN AIR / OUTRUNS A JET | zips, rumble |
| 2.41 | two-lane race, 1.88 : 1 | Its molecules fly nearly twice as fast. | AIR MOLECULE ≈ 470 m/s · AIRLINER ≈ 250 m/s | rising zip |
| 4.81 | mom holds up a finger, curtain limp | So why no wind? | WIND: 0; FOLLOW 5.0–8.2 | tick |
| 5.97 | macro: one molecule zig-zags, sparks | They crash billions of times a second. | chip ≈ 7 BILLION HITS PER SECOND, EACH | plinks |
| 8.01 | arrows in all directions shrink to zero | In every direction, so it cancels. | NET WIND ≈ 0 | whoosh, thud |
| 10.07 | pot, smell hugging the lid | And the smell of dinner? | chip SMELLS ARE MOLECULES TOO | music drop, simmer |
| 11.21 | curtain billows, smell streams to camera | Alone, it crawls. Drafts carry it. | ON ITS OWN: A CRAWL; curtain billows | wind |
| 13.24 | card; 13.60 TOMORROW + FOLLOW; loop reset | — | THE REAL SCIENCE + red disclaimer | thud |
Words: 42. Speech ends 13.19 s.

## 6. Scene notes
pipeline/reference/scene_ep41.py. One kitchen set + one macro set at x = 20. Emissive blues/oranges: strength ≤ 1 with deep colours, otherwise AgX turns them pastel. Arms have an elbow empty (pose = upper-arm + forearm direction). Toy jet and molecules are symbolic, not to scale; race trail lengths are to scale.

## 7. Caption / cover / hashtags
Caption v2 in meta.json. Cover: YOUR MOM'S KITCHEN AIR OUTRUNS A JET. YT/FB title: "Is the air in your kitchen faster than a jet?"

## 8. Alternative openings (not produced)
A. Mom fans herself: "This air is already faster than a jet."
B. Macro first: "This is the air in your kitchen right now."

## 9. Experiment record
E25 r4 (one variable: named second person in hook + title). Primary metric: IG shares per 1,000 reach at ≥ 48 h (baseline 0 in 39 reels). Secondary: reach vs ≈ 1,100, hook hold vs 62.4 %. Read: 20 Dec on TIL-38..41. Disclaimer ⚠️ (kitchen air + smell → gas leak).

## 10. Sources
CSU East Bay, Chem 351 (N₂ at 25 °C, 1 atm: 474 m/s average, ≈ 7.1 × 10⁹ collisions/s). OpenStax College Physics 2e §13.4 (N₂ rms 511 m/s at 20 °C; all directions equally likely, so no macroscopic air movement). The Physics Factbook (747 cruise ≈ 245–260 m/s). MathBench, Univ. of Maryland (perfume: diffusion "glacial", air currents carry it). Own calculation: √(8RT/πM) for N₂ at 20 °C = 471 m/s.
