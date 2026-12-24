# TIL-49 brief — Knuckle cracking doesn't cause arthritis (W-lane · E29 care-stake r5 · normal 15 s Blender)
Built 24 Dec 2026 (production run) for the 25 Dec 16:00 slot. Topic N11 — BINDING (TIL-48 end card "TOMORROW: CRACKED KNUCKLES VS ARTHRITIS").

## 1. Performance update (guard capture 24 Dec 15:02 CET)
- TIL-47 stomach (E29 r3) at 23 h: 584 IG views / 440 reach (0.42× the 1,058 median), hold 55.3 %, watch 6.9 s = 46 %, 0 shares, 0 saves.
- TIL-45 colds at 71 h: 556 reach (flat since day 1), 2 shares. TIL-46 voice 47 h: 205 reach. TIL-41 kitchen air 7 d: 608 reach.
- Totals 90,593 views (IG 45,130 + YT 45,463); IG followers 7, YT subs 12; 0 breakouts.

## 2. Evidence → decision
| Observation | Evidence | Creative decision |
|---|---|---|
| E29 reels sit below median reach | TIL-45..47 reach 556 / 205 / 440 | Keep E29 to the 27 Dec read (instruction), but use the strongest myth-buster in the queue: a habit everyone has been warned about |
| Flat-verdict hooks hold best | TIL-39/43 70–72 % vs 50–56 % for TIL-45..47 | Hook = flat verdict, 5 words, title on screen from frame 0 |
| Short avg watch (6.9 s) | TIL-47 | 6 sets, a new picture every ~2 s, motion + SFX in every beat (pop, sparks, bars rise) |
| Rule D winner family | olive-oil pool, coffee, toast | YOUR family + everyday habit + an outcome that sounds wrong ("all that cracking, no arthritis") |

## 3. Concept · audience · send test
POV: YOUR hand holds a glass of milk; Dad at the kitchen table cracks his knuckles (POP!), Christmas tree behind. Joint cut-away: the bones pull apart and a gas pocket forms in the joint fluid. Two hands: left cracked ≥ 36,500×, right rarely; both glow green "no arthritis". Bar chart 18 % vs 22 %. Back to Dad cracking again, loop to the hook framing: "ANNOYING ≠ ARTHRITIS".
Audience: families together over Christmas. Send test: "you send this to the parent who has warned your dad for 30 years".

## 4. Five hooks
1. **"Knuckle cracking doesn't cause arthritis."** — WINNER (flat verdict, 5 words, everyone knows the myth).
2. "Your dad's knuckles are fine." — vaguer, rejected.
3. "That pop isn't your bones." — mechanism-first, weaker verdict.
4. "One man cracked one hand for 50 years." — story-first, verdict too late.
5. "Mom was wrong about the knuckles." — conflict angle, reserved for a later test.

## 5. Script (15.0 s, Kokoro af_heart 1.10; real line starts)
| t (s) | Visual | Speech | On screen | Audio |
|---|---|---|---|---|
| 0.20 | kitchen, Dad cracks (POP 0.85 s); your hand holds milk (E22) | Knuckle cracking doesn't cause arthritis. | TITLE KNUCKLE CRACKING / DOESN'T CAUSE ARTHRITIS · POP! | clinks, pops |
| 2.65 | joint cut-away; bones pull apart, gas pocket forms | The pop? A gas pocket forming. | JOINT FLUID → GAS POCKET FORMS · POP! · chip THE POP = A GAS POCKET FORMING (MRI) | pop + thud |
| 4.53 | two hands, left knuckles flash | One doctor cracked one hand for fifty years. | CRACKED ≥ 36,500× / RARELY CRACKED · chip ≥ 36,500 CRACKS IN 50 YEARS · FOLLOW 5.0–8.2 | crack ticks |
| 7.00 | both hands glow green | Neither got arthritis. | ✓ NO ARTHRITIS IN EITHER HAND | plinks |
| 8.43 | bar chart rises | A study of two hundred people: no link. | 18 % / 22 % · 215 PEOPLE · NO LINK · chip HAND ARTHRITIS: 18 % VS 22 % | whoosh, chime |
| 10.71 | close on Dad, POP again | So Dad's habit? | POP! | pops |
| 11.85 | back to hook framing | Annoying. Not arthritis. | ANNOYING ≠ ARTHRITIS | thud |
| 13.34 | card; 13.74 TOMORROW + FOLLOW; loop framing 13.79 | — | THE REAL SCIENCE + red disclaimer | thud |
Words: 35 in 7 lines (below the 40-word floor: Kokoro ran slow on these words; 45- and 38-word drafts overran the card budget). Speech ends 13.29 s (card 1.66 s).

## 6. Scene notes
pipeline/reference/scene_ep49.py: ep48 kitchen with Dad (short hair, moustache, green sweater, fists raised to chest, 8 amber spark spheres + POP label on pops); camera-parented milk glass (E22). Joint: metacarpal + head + cartilage cap, phalanx group moved +28 mm, translucent `liquid()` capsule, emissive gas sphere scaled 0 → 24 mm. Hands: two upright hands, amber knuckle spheres strobing on the left (L3), green spheres on both (L4). Chart: two `bar()` bars (×0.90 m per 100 %). Stills 5–10 s; full render ≈ 22 s/frame per process (2 processes).

## 7. Caption / title / hashtags
Caption v2 in meta.json (verdict + mechanism + Unger / DeWeber numbers with sources + Castellanos 1990 hedge: more swelling and weaker grip in habitual crackers, so "no arthritis link" ≠ "no effect"; share line naming Dad; series line with N12 + follow invite; ⚠️ line: pain or swelling → see a doctor). Title: "Does cracking your knuckles cause arthritis? No link found".

## 8. Experiment record
E29 r5 (care-stake premise; TIL-45..51). Primary metric: IG shares per 1,000 reach at ≥ 48 h. Signal (27 Dec): ≥ 2 shares across TIL-45..48 with median reach ≥ 900 — reach not on track (205–556). Secondary: hook hold vs 62.4 %, watch ratio.

## 9. Sources and limits
Unger DL 1998, Arthritis Rheum 41:949–950 (letter; left hand ≥ 2×/day for 50 years, ≥ 36,500 cracks; no arthritis either hand; one person, anecdotal). DeWeber K et al. 2011, J Am Board Fam Med 24(2):169–174 (215 adults 50–89 y; hand OA 18.1 % crackers vs 21.5 % non-crackers, P = .548; no dose effect). Kawchuk GN et al. 2015, PLOS ONE 10(4):e0119470 (real-time MRI: cracking = cavity inception, not collapse of a pre-existing bubble). Castellanos J & Axelrod D 1990, Ann Rheum Dis 49:308 (300 people: no excess hand arthritis; more hand swelling, lower grip strength). Limits: "no link found", never "harmless"; the voice says "two hundred" for 215.
