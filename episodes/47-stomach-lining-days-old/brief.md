# TIL-47 brief — Your stomach lining is days old (W-lane · E29 care-stake r3 · normal 15 s Blender)
Built 22 Dec 2026 (production run) for the 23 Dec 16:00 slot. Topic N18 — BINDING (TIL-46 end card "TOMORROW: A NEW STOMACH LINING IN 3 DAYS").

## 1. Performance update (guard capture 22 Dec 15:02 CET)
- TIL-45 cold/colds (E29 r1) at 24 h: 664 IG views / 550 reach (0.52× the 1,058 median), hold 56.5 %, watch 6.4 s = 43 %, **2 shares** (first sends since TIL-42). YT 656.
- TIL-44 wet shirt at 48 h: 298 reach (flat), hold 61.9 %, 0 shares. TIL-43 skates at 72 h: 1,069 reach, hold 72.2 %, 12.4 s watched (83 %). TIL-39 pipes 7 d: 1,129 reach, 70.3 % hold.
- IG followers 7, YT subs 12. Views IG 44,273 + YT 44,527 = 88,800. 0 breakouts.

## 2. Evidence → decision
| Observation | Evidence | Creative decision |
|---|---|---|
| Care-stake premise produced sends | TIL-45 2 shares at 24 h; TIL-42 3 shares | E29 r3: payoff names dad ("Last week's stew in Dad's fridge?") |
| Verdict hooks hold best | TIL-43 72 %, TIL-39 70 % | Hook = flat verdict, 6 words, ends 1.82 s |
| TIL-45 lost viewers early (43 % watched) | 6.4 s avg watch | New picture every 1.5–2.5 s (4 sets), kitchen object in the hook (bowl of stew) |
| Rule D winner family | olive-oil pool, coffee, toast | YOUR body + kitchen object (stew/leftovers) + outcome that sounds wrong |

## 3. Concept · audience · send test
POV: YOUR hand holds a bowl of stew; dad eats at the table. Stomach cut-away: green acid pool dissolving meat cubes; acid dots bounce off the white mucus ring. Macro: worn surface cells shed upward, new ones grow from the base, DAY 1→6 counter. Open fridge: pot "STEW · 7 DAYS". Back to dad: "STOMACH LINING: 3–6 DAYS".
Audience: anyone with a parent who eats week-old leftovers. Send test: "you send this to your sibling about dad's fridge".

## 4. Five hooks
1. **"Your stomach lining is days old."** — WINNER (verdict, 6 words, sounds wrong, ends 1.82 s).
2. "Your stomach is newer than your leftovers." — strong but needs the payoff first.
3. "Acid can't eat your stomach. Here's why." — question-style, weaker verdict.
4. "Dad's stomach is younger than his stew." — care-stake first; alternative opening for a later test.
5. "You get a new stomach lining every week." — imprecise (3–6 d), rejected.

## 5. Script (15.0 s, Kokoro af_heart 1.10; real line starts)
| t (s) | Visual | Speech | On screen | Audio |
|---|---|---|---|---|
| 0.20 | kitchen, dad + bowl; your hand holds a bowl of stew (E22) | Your stomach lining is days old. | TITLE YOUR STOMACH LINING / IS DAYS OLD | spoon clinks |
| 2.02 | stomach cut-away, meat cubes shrink in green acid | Its acid breaks down meat. | ACID · chip STOMACH ACID BREAKS DOWN MEAT | bubbling, gloop |
| 3.58 | acid dots bounce off the mucus ring | Thick mucus keeps that acid off the wall. | MUCUS · chip MUCUS + BICARBONATE SHIELD THE WALL | whoosh |
| 5.76 | macro: worn grey cells shed upward | But the surface cells still wear out fast, | WORN OUT · FOLLOW 5.0–8.2 | squishes |
| 7.89 | new pink cells grow, DAY 1→6 | so they're replaced every three to six days. | DAY n · NEW CELLS · chip SURFACE LINING: NEW EVERY 3–6 DAYS | counter ticks |
| 10.15 | open fridge, pot "STEW · 7 DAYS" | Last week's stew in Dad's fridge? | STEW · 7 DAYS | creak + fridge hum, music drop |
| 11.84 | back to hook framing | Older than his stomach lining. | STOMACH LINING: 3–6 DAYS | thud |
| 13.25 | card; 13.65 TOMORROW + FOLLOW; loop framing 13.70 | — | THE REAL SCIENCE + red disclaimer | thud |
Words: 46 in 7 lines. Speech ends 13.20 s.

## 6. Scene notes
pipeline/reference/scene_ep47.py: kitchen (table, chair, seated dad from the ep46 figure with short hair + brows, bowl of stew), open-shell fridge with hinged door + pot; camera-parented bowl + hand (`BW` empty, −58° tilt); stomach = layered half-ellipsoids rotated 28° (wall / lining / mucus / cavity) with `bmesh.ops.rotate` before the bisect, acid = cavity section clipped below z (front face filled before the z-bisect); acid dots ping-pong to the cavity radius (`ell_r`); lining macro with old / worn / new `bar()` cells per slot, DAY counter via `frame_change_pre`. Stills 4–8 s; full frames ≈ 14 s each (2 processes).

## 7. Caption / title / hashtags
Caption v2 in meta.json (verdict + hedge "surface lining, not the whole stomach" + sources, share line naming dad, series line with N19 + follow invite, ⚠️ line with USDA 3–4 days + see-a-doctor). Title: "How old is your stomach lining? Only days". Cover headline: YOUR STOMACH LINING IS DAYS OLD.
Alternative openings (not produced): #4 "Dad's stomach is younger than his stew."; fridge-first cold open.

## 8. Experiment record
E29 r3 (care-stake premise; TIL-45..51). Primary metric: IG shares per 1,000 reach at ≥ 48 h (baseline 3 in 45 reels; TIL-45 2 shares / 550 reach at 24 h = 3.6). Signal (27 Dec): ≥ 2 shares across TIL-45..48 with median reach ≥ 900 (shares half already met by TIL-45; reach not). Secondary: hold vs 62.4 %, watch ratio.

## 9. Sources and limits
Clayburgh & Turner 2004 (Encyclopedia of Gastroenterology, via ScienceDirect topic page): human foveolar epithelium replaced every 3–6 days. Karam 2010 WJG (PMC2816264) citing Stevens et al.: surface/pit cells ≈ 3 d (rodent data; BioNumbers 112305 mouse). StatPearls "Physiology, Stomach": gastric content pH ≈ 1.0; mucus + bicarbonate barrier. MSD Manual: mucus/bicarbonate pH gradient. Mayo Clinic / USDA: leftovers 3–4 days. Limit: the human figure is a textbook range, so the voice says "three to six days" (not the "3 days" from the end card, which is the rodent figure / lower bound); never "the whole stomach".
