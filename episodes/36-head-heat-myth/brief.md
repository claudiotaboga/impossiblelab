# TIL-36 brief — You don't lose most of your heat through your head (W-lane myth-buster · winner family · normal 15 s Blender)
Built 11 Dec 2026 (production run) for the 12 Dec 16:00 slot. Topic: X1-b, first buildable winner-family shortlist item (TIL-32 end pill named no topic).

## 1. Performance update (guard capture 11 Dec 15:01–15:02 CET)
- TIL-34 spoons (What-If r2, kitchen verdict) at 25 h: 1,065 IG reach, hook hold 68.2 %, avg watch 12.5 s (42 % of 30 s), 0 shares, YT 1,154 — recovered to the TIL-23..31 median (≈ 1,100) after TIL-33's 115.
- TIL-31 microwave at 71 h: 990 reach, hook hold 56.5 %, 8.3 s. TIL-27 ice warship at 7 d: 1,200 reach.
- Still 0 IG shares in 34 reels; IG followers 7, YT subs 11.
- Changes: none beyond Claudio's 10 Dec format return (normal 15 s Blender).

## 2. Evidence → decision
| Observation | Evidence | Creative decision |
|---|---|---|
| Kitchen/body verdicts reach the median even in a failed format | TIL-34 1,065 reach vs TIL-33 115 | Body myth-buster with a verdict in the hook |
| YOU + everyday object + outcome that sounds wrong wins | olive oil 2,149 · coffee 1,212 · toast 1,146 reach | Your head + your beanie + "most heat doesn't leave your head" |
| Hand in first 0.5 s (E22) | 2 of 3 rounds ≥ 1,000 reach | Your hand holds the beanie at t = 0, tosses it at 1.98 s |
| 0 shares | 34 reels | The line people repeat to parents: "Their test bundled everything but the head." |

## 3. Concept · audience · send test
Concept: you in the snow, bare head; a 10-block heat meter shows the head is about one block; the army's "4.5 blocks" claim gets an X; the old test put people in arctic suits with bare heads, so every wisp left the head; in T-shirt and shorts the wisps leave arms and legs; coat, trousers, gloves and the beanie pop on.
Audience: anyone told "put a hat on, you lose half your heat through your head" — parents, kids, winter-sport people.
Send test: "Your mum was half right" → sent to the parent or partner who always says the hat line.

## 4. Five hooks
1. **"Most heat doesn't leave your head."** + your hand holding a beanie — WINNER (verdict in 1.4 s, everyday object in frame 0, sounds wrong to most viewers).
2. "Your hat isn't saving you." — punchier but misleading (a hat does help).
3. "The half-your-heat-through-your-head myth." — states the myth, not the verdict.
4. Visual: steam pouring off a bare head, no line — strong image but repeats the myth.
5. "Your mum was half right." — curiosity gap, no verdict in 2 s (fails A1).

## 5. Script (15.0 s, Kokoro af_heart 1.10; real line starts)
| t (s) | Visual | Speech | On screen | Audio |
|---|---|---|---|---|
| 0.20 | snowy dusk, you in coat, bare head, faint wisps; hand + beanie bottom right | Most heat doesn't leave your head. | TITLE YOUR HEAD ISN'T / YOUR HEAT LEAK | wind bed |
| 1.83 | hand tosses the beanie out of frame | No hat in the snow? | — | whoosh |
| 3.06 | full body in shorts, skin glows evenly; 10-block HEAT LOSS meter, top block = HEAD | Your head is about a tenth of your skin, and loses about a tenth. | chip HEAD ≈ 7–10 % OF YOUR SKIN | ticks |
| 6.19 | red overlay grabs 4.5 blocks "ARMY: 40–45 %?", red X at 7.2 | The army once claimed nearly half. | chip OLD ARMY MANUAL: 40–45 %; FOLLOW pill 5.0–8.2 | beep, crack |
| 8.08 | waist-up, puffy arctic suit, bare head, all wisps stream off the head | Their nineteen-fifties test bundled everything but the head. | chip THE TEST: ARCTIC SUITS, NO HATS; HEAD BARE | shimmer |
| 11.13 | T-shirt + shorts, wisps off arms, legs, head | The real rule? | BARE SKIN LEAKS HEAT | music drop |
| 12.09 | coat, trousers, gloves, beanie pop on; wisps stop | Cover whatever's bare. | COVERED | soft thuds |
| 13.26 | card + TOMORROW + FOLLOW; 13.51 hook framing, hand + beanie rise back (loop) | — | THE REAL SCIENCE + red disclaimer | thud |
Words: 44. Speech ends 13.21 s.

## 6. Scene notes
pipeline/reference/scene_ep36.py (helpers from scene_ep32). Mannequin from capsules/ellipsoids; outfits (coat, arctic suit, shorts, tee) are parented groups toggled by `vis()`. Skin glow: keyframes on Principled "Emission Strength" did NOT render in this bpy build (value printed correctly, render unchanged) → per-frame values set by a `frame_change_pre` handler. AgX turns pale-orange emission peach: use deep orange (1.0, 0.16, 0.0).

## 7. Caption / cover / hashtags
Caption v2 in meta.json (verdict + sources, share line, series line naming tomorrow + follow invite, "⚠️ Don't try this." line, 8 hashtags). Cover: YOUR HEAD ISN'T YOUR HEAT LEAK. YT/FB title: "Do you really lose most of your heat through your head?" (55 chars).

## 8. Alternative openings (not produced)
A. Steam pouring off a bare head, freeze-frame, red X: "This is a myth."
B. Parent pulling a beanie onto a kid: "Half your heat? Not even close."

## 9. Experiment record
No new variable: first normal-format reel after What-If (format return is the change, by Claudio). Read-out at nearest capture ≥ 24 h: IG reach vs TIL-23..31 median ≈ 1,100; hook hold vs 62.4 %; shares per 1,000 reach (baseline 0). W-lane r2 (verdict + source in caption).

## 10. Sources
Vreeman & Carroll, "Festive medical myths", BMJ 2008;337:a2769 (army manual 40–45 %; arctic suits without hats; ≤ 10 % via the head; Pretorius 2006: nothing special about the head). LiveScience (head ≈ 7 % of surface, 7–10 % of heat; 1950s military study). Wallace rule of nines (head + neck 9 %).
