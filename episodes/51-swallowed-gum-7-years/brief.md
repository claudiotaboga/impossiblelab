# TIL-51 brief — Swallowed gum doesn't stay 7 years (W-lane · E29 care-stake r7 · normal 15 s Blender)
Built 26 Dec 2026 (production run) for the 27 Dec 16:00 slot. Topic N13 — BINDING (TIL-50 end card "TOMORROW: SWALLOWED GUM, 7 YEARS?").

## 1. Performance update (guard capture 26 Dec 15:01 CET)
- TIL-49 knuckles (E29 r5) at 24 h: 128 IG views / 116 reach (0.11× the 1,058 median), hook hold 32.8 % (lowest ever), watch 4.4 s = 29 %, 0 shares.
- TIL-48 skeleton 48 h: 110 reach (flat), hold 50.9 %. TIL-47 stomach 72 h: 441 reach, hold 55.3 %. TIL-43 skates 7 d: 1,071 reach, hold 72.1 %, watch 82 % (final).
- Totals ≈ 91,850 views (IG ≈ 45,384 + YT ≈ 46,465); IG followers 7, YT subs 12; 0 breakouts; IG shares 5 lifetime.

## 2. Evidence → decision
| Observation | Evidence | Creative decision |
|---|---|---|
| Invisible-body premises keep falling | TIL-46..49 reach 205 / 441 / 110 / 116 vs object-physics TIL-39/41/43 1,262 / 1,129 / 1,071 | Gum is binding, so make it an OBJECT story: one pink gum ball you can follow from hand → stomach → gut → out |
| Weak hook hold on abstract verdicts | TIL-49 32.8 % | Hook says the myth's own number ("seven years") + a red "7 YEARS?" tag on frame 0 |
| Short watch (4–7 s) | TIL-47..49 | New picture every ~2 s: food dissolves around the ball, ball rides the gut, DAY 1/DAY 2 tags, clump + red ring |
| One adjustment allowed (STATE rule) | the numbers above | TOMORROW card moves the queue to kitchen physics: N5 cold-glass condensation (instead of N14 dim light) |

## 3. Concept · audience · send test
POV: YOUR hand holds a stick of gum in the kitchen; mom at the table, kid beside it, "7 YEARS?". Stomach cut-away: food bits shrink, the gum ball stays whole ("GUM BASE: NOT DIGESTED"). The ball rides a serpentine gut, DAY 1 → DAY 2 → "OUT IN ≈ 2 DAYS". Then a clump of wads stuck at a bend + red ring: "RARE: LOTS OF GUM". Close on the kid ("7 YEARS?"), back to the hook: "JUST A STORY".
Audience: anyone told the 7-year rule as a kid; parents. Send test: "you send this to the friend who still panics when they swallow their gum".

## 4. Five hooks
1. **"Swallowed gum doesn't stay seven years."** — WINNER (verdict + the myth's number in 6 words, by 2.2 s).
2. "Your gum is out in two days." — clear but drops the myth people recognise.
3. "Seven years? Try forty hours." — punchy, number-first; less clear on a first view.
4. "Your stomach can't digest gum. Good." — curiosity, verdict arrives late.
5. "Mom lied about the gum." — blame framing; weaker first frame.

## 5. Script (15.0 s, Kokoro af_heart 1.10; real line starts)
| t (s) | Visual | Speech | On screen | Audio |
|---|---|---|---|---|
| 0.20 | kitchen, mom + kid; your hand holds a gum stick (E22) | Swallowed gum doesn't stay seven years. | TITLE SWALLOWED GUM / DOESN'T STAY 7 YEARS · "7 YEARS?" | wrapper crinkle |
| 2.40 | stomach cut-away, food shrinks, gum ball stays | Your body can't digest gum base. | GUM BASE: NOT DIGESTED · chip GUM BASE: YOUR BODY CAN'T DIGEST IT | gurgles |
| 4.35 | ball rides the gut, DAY 1 | So it slides through your gut whole. | DAY 1 · FOLLOW 5.0–8.2 | rolling plinks |
| 5.96 | ball reaches the exit, DAY 2 | It's usually out in about two days. | DAY 2 · OUT IN ≈ 2 DAYS · chip OUT IN ≈ 40 HOURS · CLEVELAND CLINIC | plinks |
| 7.81 | clump of wads at a bend + red ring | Only big, frequent wads can block it. | RARE: LOTS OF GUM · chip RARE: LOTS OF GUM + CONSTIPATION, KIDS | pops |
| 10.06 | close on the kid | The seven-year rule? | 7 YEARS? | — |
| 11.23 | back to hook framing; loop 13.55 | Just a story to stop you swallowing. | JUST A STORY | thud |
| 13.10 | card; 13.50 TOMORROW + FOLLOW | — | THE REAL SCIENCE + red disclaimer | thud |
Words: 43 in 7 lines. Speech ends 13.05 s (card 1.90 s).

## 6. Scene notes
pipeline/reference/scene_ep51.py: ep50 kitchen (mom, `kid()`, tree, mug) + gum pack; POV hand holds a pink gum stick with a foil wrapper. Gut set x = 20: `half_ell` stomach cut-away, food spheres scaled down over L2, emissive pink gum ball; serpentine gut from `cyl_between` segments with rounded corners (`bend_pts`), ball position from `along(s)`; DAY labels placed at along(0.36)/along(0.82); clump of 9 wads + red ring at the right bend. SPP 6, 2 processes.

## 7. Caption / title / hashtags
Caption v2 in meta.json (verdict + Mayo/Cleveland Clinic/Milov 1998 with numbers + hedge; share line; series line with N5 + follow invite; ⚠️ line + see-a-doctor). Title: "Does swallowed gum stay 7 years? It's out in days".

## 8. Experiment record
E29 r7 (care-stake premise; last of TIL-45..51). Primary: IG shares per 1,000 reach at ≥ 48 h. Secondary: hook hold vs 62.4 % median and vs TIL-49 32.8 % (object-led visual inside a body premise). 27 Dec weekly check: E29 reach gate failed → pivot proposal to Claudio. Stats adjustment logged: TOMORROW = N5 (kitchen physics).

## 9. Sources and limits
Mayo Clinic Expert Answers "Swallowing gum: Is it harmful?" (body can't digest gum; it moves through relatively intact and passes in stool; very rarely large amounts + constipation have blocked children's intestines). Cleveland Clinic Health Essentials "What happens when you swallow gum" (comes out about 40 hours later; daily/frequent swallowing can cause a blockage). Scientific American "Fact or Fiction?: Chewing Gum Takes Seven Years to Digest" (gum base largely indigestible; Milov: usually not more than a week old when seen). Milov DE et al. 1998, Pediatrics 102(2):e22 (3 children with gum bezoars). Limits: transit time varies; "about two days" is a typical figure, not a guarantee; no medical advice.
