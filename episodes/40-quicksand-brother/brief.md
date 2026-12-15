# TIL-40 brief — Quicksand can't swallow your brother (W-lane · E25 r3 · normal 15 s Blender)
Built 15 Dec 2026 (production run) for the 16 Dec 16:00 slot. Topic X2-c — BINDING (TIL-39 end card "TOMORROW: CAN QUICKSAND SWALLOW YOU?").

## 1. Performance update (guard capture 15 Dec 15:02 CET)
- TIL-38 ice cube (E25 r1) at 24 h: 128 IG views / **103 reach (0.09× the ≈ 1,100 median of TIL-23..31)**, hook hold 60.2 %, 5.8 s avg watch (39 %), 0 shares; YT 889 (normal). IG low tier, lowest reach of the series.
- TIL-36 at 72 h: 1,571 / 1,098 · YT 1,207. TIL-31 at 7 d: 1,425 / 992 · YT 694. TIL-37 at 48 h: 1,941 / 1,258 · YT 1,136, 2 saves.
- 0 IG shares in 38 reels. IG followers 7, YT subs 12. Views IG 38,895 + YT 37,569.
- Changes: none. One low read (n = 1) does not overturn E25; the 20 Dec check reads TIL-38..41.

## 2. Evidence → decision
| Observation | Evidence | Creative decision |
|---|---|---|
| Plain belief-breaking verdicts hold best | TIL-37 69.6 % vs TIL-38 "92 % hidden" 60.2 % | Verdict as a flat denial, no number in the hook |
| TIL-38 lost viewers early (39 % watched) | avg watch 5.8 s vs 10.8 s for TIL-37 | A person in trouble in frame 0, new action every beat |
| Bottleneck = sends | 0 shares in 38 reels | E25 r3: "your brother" in voice + title |
| Hand in first 0.5 s (E22 standing) | ≥ 1,000 reach in 4 rounds | Your hand holds his hand at t = 0 |

## 3. Concept · audience · send test
Cut-away quicksand pool. Your brother is waist-deep and calm; he sinks, bobs and stops at the waist. A rope from his foot runs over a pulley to a hanging car: the foot stays put. Then slow wiggling lets water in and he rises.
Audience: anyone raised on film quicksand; siblings. Send test: "you send this to your brother because it is about him and it kills a childhood fear".

## 4. Five hooks
1. **"Quicksand can't swallow your brother."** + your hand holding his — WINNER (person + verdict that contradicts every film, ends 1.76 s).
2. "Your brother would float in quicksand." — true, softer, less tension.
3. "Films lied about quicksand." — no second person, vague.
4. "Pulling him out takes a car." — strong number, needs context first.
5. "Stop pulling your brother's leg." — pun, verdict unclear.

## 5. Script (15.0 s, Kokoro af_heart 1.10; real line starts)
| t (s) | Visual | Speech | On screen | Audio |
|---|---|---|---|---|
| 0.20 | brother waist-deep, your hand holds his | Quicksand can't swallow your brother. | TITLE QUICKSAND CAN'T / SWALLOW YOUR BROTHER | squelch |
| 1.96 | rewind: shin-deep, wide | It's about twice as dense as him. | HIM ≈ 1 · QUICKSAND ≈ 2 g/cm³ | ticks |
| 3.81 | sinks, bobs, stops | So he sinks to his waist, then floats. | FLOATS HERE; chip BUOYANCY STOPS HIM HALFWAY; FOLLOW 5.0–8.2 | gloop |
| 5.92 | close: foot in packed grains, rope taut | But yanking one foot free? | PACKED SAND | creak |
| 7.44 | rope → pulley → hanging car | That can take the force to lift a car. | ≈ 10,000 N; chip FOOT OUT AT 1 cm/s ≈ LIFTING A CAR | clank |
| 9.30 | he shrugs | So how does he escape? | — | music drop |
| 10.54 | legs wiggle, water seeps, he rises | Wiggle slowly. Water loosens the sand. | WATER IN; chip SLOW WIGGLE LETS WATER IN | squelch, bubbles |
| 12.85 | card; 13.35 TOMORROW + FOLLOW; loop reset, hand returns | — | THE REAL SCIENCE + red disclaimer | thud |
Words: 45. Speech ends 12.80 s.

## 6. Scene notes
pipeline/reference/scene_ep40.py. Opaque ground slab with a front edge at y = −0.22, dark back wall, sand-tinted transparent veil pane = cheap cut-away. Mannequin = parented primitives, arms aimed by direction vectors, legs on hip empties. Labels carry a dark plate child (readable on sand and sky). Car and rig are symbolic, not to scale.

## 7. Caption / cover / hashtags
Caption v2 in meta.json. Cover: QUICKSAND CAN'T SWALLOW YOUR BROTHER. YT/FB title: "Can quicksand swallow you? Not completely".

## 8. Alternative openings (not produced)
A. Car hanging from a rope tied to his foot: "This car can't pull him out."
B. Split screen film myth vs reality: "Films sink him. Physics doesn't."

## 9. Experiment record
E25 r3 (one variable: named second person in hook + title). Primary metric: IG shares per 1,000 reach at ≥ 48 h (baseline 0 in 38 reels). Secondary: reach vs ≈ 1,100, hook hold vs 62.4 %. Read: 20 Dec on TIL-38..41. Disclaimer ⚠️ (tide / getting stuck is a real danger).

## 10. Sources
Khaldoun, Eiser, Wegdam, Bonn (2005) Liquefaction of quicksand under stress, Nature 437, 635 (2 g/ml; 1 g/ml bodies float; human sinks about halfway; foot at 1 cm/s ≈ 10⁴ N). Nature News 28 Sep 2005 (force ≈ lifting a medium-sized car). National Geographic News 2005 (waist; wriggle legs so water flows in; tide danger).
NB: the queue note said ~10⁶ N; the paper says 10⁴ N, used here.
