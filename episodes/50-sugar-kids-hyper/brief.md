# TIL-50 brief — Sugar doesn't make kids hyper (W-lane · E29 care-stake r6 · normal 15 s Blender)
Built 25 Dec 2026 (production run) for the 26 Dec 16:00 slot. Topic N12 — BINDING (TIL-49 end card "TOMORROW: DOES SUGAR MAKE KIDS HYPER?").

## 1. Performance update (guard capture 25 Dec 15:01 CET)
- TIL-48 skeleton (E29 r4) at 24 h: 123 IG views / 110 reach (0.10× the 1,058 median), hold 50.9 %, watch 5.0 s = 33 %, 0 shares — weakest normal-format 24 h since TIL-40.
- TIL-46 voice 72 h: 205 reach (flat), 2 saves. TIL-47 stomach 48 h: 441. TIL-42 heartbeats 7 d: 513 reach, 3 shares (final).
- Totals ≈ 90,950 views (IG ≈ 45,256 + YT 45,696); IG followers 7, YT subs 12; 0 breakouts.

## 2. Evidence → decision
| Observation | Evidence | Creative decision |
|---|---|---|
| E29 body-cell premises (stomach, skeleton) stall | TIL-47 441, TIL-48 110 reach | Sugar = behaviour myth every parent repeats, not an invisible body process; visible people, not a cell macro |
| Flat-verdict hooks hold best | TIL-39/43 70–72 % vs 50–56 % on E29 | Hook = verdict in 5 words, title from frame 0 |
| Short watch (5–7 s) | TIL-47/48 | 5 sets, a new picture every ~2 s, reveal ("?" → SUGAR/FAKE), bars, zigzags |
| Rule D | coffee, toast, egg | YOUR kitchen + a cupcake in your hand + an outcome that sounds wrong |

## 3. Concept · audience · send test
POV: YOUR hand holds a cupcake in a Christmas kitchen; mom at the table, a calm kid beside it. Blind test: two kids, two cups, "?" → SUGAR / FAKE. Two equal bars: "KIDS' BEHAVIOUR = SAME, 23 TRIALS". Mom told "SUGAR!" → kid tag "GOT: FAKE SUGAR", mom "SO HYPER!" with red zigzags. Close on the calm kid, back to the hook: "IT'S THE EXPECTATION".
Audience: parents and relatives on Christmas sugar day. Send test: "you send this to the aunt who blames the cookies for every tantrum".

## 4. Five hooks
1. **"Sugar doesn't make kids hyper."** — WINNER (flat verdict, 5 words, universal myth, fits Christmas).
2. "The sugar rush is in your head." — sharper but blames the viewer; weaker first frame.
3. "Moms saw hyper kids. It was fake sugar." — story-first, verdict later than 2 s.
4. "23 trials, zero sugar rush." — number-first, less clear.
5. "Blame the party, not the cake." — reserved for a later opening test.

## 5. Script (15.0 s, Kokoro af_heart 1.10; real line starts)
| t (s) | Visual | Speech | On screen | Audio |
|---|---|---|---|---|
| 0.20 | kitchen, mom + calm kid; your hand holds a cupcake (E22) | Sugar doesn't make kids hyper. | TITLE SUGAR DOESN'T MAKE / KIDS HYPER · CALM | clinks |
| 2.03 | blind test, two kids, "?" cups → SUGAR / FAKE at 3.3 | Blind tests gave kids real or fake sugar. | NOBODY KNEW WHICH · chip BLIND: SUGAR OR A SWEETENER, NOBODY KNEW | whoosh, plinks |
| 4.71 | two equal bars rise | Twenty-three trials: no difference. | KIDS' BEHAVIOUR · = SAME · 23 TRIALS · NO DIFFERENCE · chip 23 BLIND TRIALS · NO EFFECT FOUND · FOLLOW 5.0–8.2 | whoosh, chime |
| 6.81 | mom + kid, mom "SUGAR!" | Then moms were told their boys had sugar. | "SUGAR!" | plink |
| 9.02 | kid tag, mom "SO HYPER!", red zigzags | All fake. Moms still saw hyper. | GOT: FAKE SUGAR · "SO HYPER!" · chip 35 BOYS · ALL GOT THE FAKE SUGAR | buzz pops |
| 11.03 | close on the calm kid | So the sugar rush? | CALM | — |
| 12.18 | back to hook framing; loop 13.88 | It's in the grown-ups' eyes. | IT'S THE EXPECTATION | thud |
| 13.43 | card; 13.83 TOMORROW + FOLLOW | — | THE REAL SCIENCE + red disclaimer | thud |
Words: 39 in 7 lines (42-word draft overran the card budget). Speech ends 13.38 s (card 1.57 s).

## 6. Scene notes
pipeline/reference/scene_ep50.py: ep49 kitchen; mom (long hair, pink sweater) seated; `kid()` jointed child primitive (1.1 m) standing at the table corner; `cupcake()` (cone cup + frosting ellipsoids + cherry) in the camera-parented hand (E22) and on a plate. Blind-test set x = 20 (two kids, glass cups with sugar cubes vs blue sweetener packets, "?" labels swap to SUGAR/FAKE). Chart x = 60 (two equal `bar()` bars — illustrative, no invented scores). Red zigzag ring `ZZ` around the kid. SPP 4, 2 processes ≈ 24 s/frame each.

## 7. Caption / title / hashtags
Caption v2 in meta.json (verdict + Wolraich 1995 and Hoover & Milich 1994 with numbers + hedge "a small effect in some children can't be ruled out"; share line; series line with N13 gum + follow invite; ⚠️ line). Title: "Does sugar make kids hyper? Blind trials say no".

## 8. Experiment record
E29 r6 (care-stake premise; TIL-45..51). Primary metric: IG shares per 1,000 reach at ≥ 48 h. 27 Dec read: reach gate (median ≥ 900) already failed on TIL-45..48 → pivot proposal due. Secondary: hook hold vs 62.4 %, watch ratio. Alternative openings for later: hooks 3 and 5.

## 9. Sources and limits
Wolraich ML, Wilson DB, White JW 1995, JAMA 274(20):1617–1621 (PubMed 7474248): meta-analysis of 16 reports / 23 within-subject, placebo-controlled, blinded studies; weighted effect sizes −0.14 to +0.30 across 14 measures, every 95 % CI includes 0; a small effect or an effect in a subset of children can't be ruled out. Hoover DW, Milich R 1994, J Abnorm Child Psychol 22(4):501–515 (doi 10.1007/BF02168088): 35 boys aged 5–7 reported "sugar sensitive", all given aspartame placebo; mothers told "sugar" rated them more hyperactive and hovered/criticized more. Limits: "no effect found in blind trials", no medical advice; the voice says "moms ... boys" (the study's design).
