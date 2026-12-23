# TIL-48 brief — Your skeleton is rebuilding right now (W-lane · E29 care-stake r4 · normal 15 s Blender)
Built 23 Dec 2026 (production run) for the 24 Dec 16:00 slot. Topic N19 — BINDING (TIL-47 end card "TOMORROW: YOUR SKELETON, 10 % NEW A YEAR").

## 1. Performance update (guard capture 23 Dec 15:02 CET)
- TIL-46 voice (E29 r2) at 24 h: 263 IG views / 203 reach (0.19× the 1,058 median), hold 50.2 % (lowest of the normal format), watch 7.5 s = 50 %, 0 shares, 2 saves. YT 420.
- TIL-45 colds at 48 h: 556 reach (flat), 2 shares. TIL-44 wet shirt 72 h: 298 reach, 0 shares. TIL-40 7 d: 2 reach (IG failure, final).
- Totals 89,575 views (IG 44,542 + YT 45,033); IG followers 7, YT subs 12; IG shares 5 lifetime; 0 breakouts.

## 2. Evidence → decision
| Observation | Evidence | Creative decision |
|---|---|---|
| Care-stake sends are rare but real | TIL-42 3, TIL-45 2 shares; TIL-46 0 | E29 r4 kept (instruction holds to 26 Dec); payoff names mom + a dated moment (last Christmas, posts 24 Dec) |
| Hold dropped on TIL-45/46 (56 %, 50 %) | flat-verdict hooks held 70–72 % (TIL-39/43) | Hook = flat present-tense verdict, 6 words, a visible everyday object (glass of milk) in frame 0 |
| Early drop-off | TIL-46 7.5 s avg watch | New picture every 2–2.5 s (4 sets), motion in every beat (pit digs, pit refills, pink fills in) |
| Rule D winner family | olive-oil pool, coffee, toast | YOUR body + kitchen object (milk, mug) + outcome that sounds wrong (adult bone "rebuilding") |

## 3. Concept · audience · send test
POV: YOUR hand holds a glass of milk; mom at the kitchen table, Christmas tree behind her. Macro: a purple osteoclast digs a pit in old bone; blue osteoblasts refill it with pink new bone. Femur cut-away: pink new bone fills in (≈ 1/10 a year), faster in the spongy ends (28 %) than the solid shaft (4 %). Close on mom + tree, back to the hook framing: "≈ 1/10 REBUILT IN A YEAR".
Audience: adult children home for Christmas. Send test: "you send this to your mom, who says her bones are old and done".

## 4. Five hooks
1. **"Your skeleton is rebuilding right now."** — WINNER (flat verdict, 6 words, sounds wrong for an adult, true at all times).
2. "A tenth of your skeleton is new." — number-first, 7 words, weaker image.
3. "Mom's bones are younger than she is." — rejected (STATE wording limit: cortical bone turns over slowly).
4. "Your bones dissolve every day." — alarming without the refill, rejected.
5. "Last Christmas's skeleton? Partly gone." — alternative opening for a later test.

## 5. Script (15.0 s, Kokoro af_heart 1.10; real line starts)
| t (s) | Visual | Speech | On screen | Audio |
|---|---|---|---|---|
| 0.20 | kitchen, mom + mug + tree; your hand holds milk (E22) | Your skeleton is rebuilding right now. | TITLE YOUR SKELETON IS / REBUILDING RIGHT NOW | glass clinks |
| 2.37 | bone macro, osteoclast digs a pit | Tiny cells dissolve pits of old bone. | OLD BONE · OSTEOCLAST · chip OSTEOCLASTS DISSOLVE OLD BONE | fizz |
| 4.72 | osteoblasts refill the pit with pink bone | Others refill them over a few months. | OSTEOBLASTS · NEW BONE · chip OSTEOBLASTS REFILL IT IN MONTHS · FOLLOW 5.0–8.2 | plinks |
| 6.64 | femur cut-away, pink new bone appears | About a tenth of your skeleton, every year, | ≈ 1/10 NEW EACH YEAR · chip ≈ 10 % OF THE SKELETON PER YEAR | ticks |
| 8.83 | spongy ends pulse | faster in the spongy bone inside. | SPONGY ≈ 28 %/YR · SOLID ≈ 4 %/YR | whoosh |
| 10.70 | close on mom + tree | So Mom's skeleton? | — | chime, music drop |
| 11.98 | back to hook framing | Not quite the one from last Christmas. | ≈ 1/10 REBUILT IN A YEAR | thud |
| 13.72 | card; 14.12 TOMORROW + FOLLOW; loop framing 14.17 | — | THE REAL SCIENCE + red disclaimer | thud |
Words: 44 in 7 lines. Speech ends 13.67 s (card 1.28 s).

## 6. Scene notes
pipeline/reference/scene_ep48.py: ep47 kitchen with mom (hair cap + back hair + bun), red mug, cone Christmas tree with emissive ornaments; camera-parented milk glass (`liquid()` + white cylinder) on the ep47 palm (`BW` −72°). Macro: 11 unit-height `bar()` bone columns scaled per frame (pit profile `PIT`), pink refill bars, osteoclast ellipsoid with nuclei sinking into the pit then leaving, 5 osteoblast spheres riding the refill. Femur: vertical `half_ell` layers (cortex / yellow marrow / epiphysis cortex / red marrow) + 56 thin trabeculae, 16 pink duplicates switched on in L4 and pulsed in L5, 3 pink shaft patches; camera frames the upper end (shaft continues behind the captions). Stills 9–19 s; full render ≈ 25–30 s/frame per process (2 processes).

## 7. Caption / title / hashtags
Caption v2 in meta.json (verdict + mechanism + 10 % / 28 % / 4 % with sources + "not a whole new skeleton" hedge; share line naming mom; series line with N11 + follow invite; ⚠️ line: no home bone test, ask a doctor). Title: "Is your skeleton new every year? About a tenth is". Cover headline: YOUR SKELETON IS REBUILDING RIGHT NOW.
Alternative openings (not produced): #5 "Last Christmas's skeleton? Partly gone."; femur-first cold open.

## 8. Experiment record
E29 r4 (care-stake premise; TIL-45..51). Primary metric: IG shares per 1,000 reach at ≥ 48 h (baseline 3 in 42 reels = 0.10; TIL-42 5.8, TIL-45 3.6, TIL-46 0). Signal (27 Dec): ≥ 2 shares across TIL-45..48 with median reach ≥ 900 (shares met by TIL-45; reach not: 203–556 so far). Secondary: hook hold vs 62.4 %, watch ratio.

## 9. Sources and limits
BioNumbers 109908 (Parfitt 1994 J Cell Biochem 55:273; Manolagas 2000 Endocr Rev 21:115, table 1): ≈ 10 %/yr whole adult skeleton, a weighted average of cortical ≈ 4 %/yr (≈ 75 % of the skeleton) and trabecular ≈ 28 %/yr. US Surgeon General 2004 (NBK45504): resorption phases 2–3 weeks, formation up to 3–4 months. Limits: averages for adults, vary with age, site and health; never "replaced every 10 years" or "bones younger than you"; the payoff says "not quite", not "new".
