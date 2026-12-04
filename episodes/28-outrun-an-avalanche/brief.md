# TIL-28 — Could you outrun an avalanche? (EXPLORE X2-a, lane E) · built 4 Dec 2026
Binding: TIL-27 end card "TOMORROW: OUTRUN AN AVALANCHE?". Instruction: STRATEGY.md NEXT BUILD INSTRUCTION 29 Nov (+ Claudio "1 ok 2 ok"). EXPLORE → Playbook v3 rule 1 (tag without #NN, template may break); not part of E22.

## Performance update (guard capture 4 Dec 15:01–15:02 CET)
- Totals 50,789 views (IG 24,748 + YT 26,041) · IG followers 6 · YT subs 9 · 0 shares in 27 reels · 0 breakouts (max TIL-09 3,285 = 3.7× the 884 median).
- TIL-26 (X3 phone + E24 ruler self-test) at 47 h: 243 / 188 IG, hook hold 59.0 %, watch 7.31 s (49 %) → IG LOW tier; YT 1,211 (normal).
- TIL-25 (E22 r1) at 71 h: 165 / 128, hook hold 72.6 %; YT 1,396. IG frozen since < 24 h.
- Uncertain: why IG is bimodal (≈ 1.0–1.2 k vs ≤ 190 reach) with no link to hook hold; YT ignores the split.
- Change: none to the plan; X2 slot built as instructed. Real-stakes topic with a common misbelief ("run downhill").

## Evidence → decision
| Observation | Evidence | Creative decision |
|---|---|---|
| Upper IG tier = clear, visual stakes for the viewer | TIL-24 lightning/car 1,048 reach; TIL-23 ship 1,168 | Viewer-stakes premise, the danger on screen at t = 0 |
| Low tier = abstract / close-up subjects | TIL-22 bacteria 138, TIL-25 mantis 128, TIL-26 phone 188 | Wide readable scene, one figure, no close-up gimmick |
| Watch ≈ 8–9 s of 15 s | median watch ratio ≈ 0.57 | The "2×" payoff on screen by 7.4 s (bars), escape rule by 9 s |
| 0 shares | all reels | Send test: practical, life-relevant rule ("go sideways") people forward before ski trips |

## Concept · audience · send test
A slab releases above a lone hiker. Speedometer: 0 → 100 km/h in 5 s. Chase cam: the fastest human ever (45 km/h) vs the slide (100+). Rule: go sideways. Twist: 9 in 10 are triggered by the victims' own group.
Audience: skiers, snowboarders, hikers, winter-trip planners, 18–40. Send test: "a skier sends this to the friend who always wants to go off-piste, because the 'go sideways' rule could matter."

## Five hooks (first 1–2 s)
1. "Never run downhill from this." + slab cracking above a hiker (image + counter-intuitive rule) — **WINNER**: danger visible at frame 0, implies a wrong instinct, pays off at 8.8 s.
2. "This goes 0 to 100 in five seconds." + speedometer.
3. "You can't outrun this." + chase cam (too close to the title, no surprise).
4. "The fastest human ever would lose." (abstract; no real person on screen allowed).
5. "Most avalanches are triggered by the victims." (strong twist, but spends the payoff).

## Script (15 s, Kokoro af_heart 1.10, 44 words)
| t (s) | Visual | Speech | On-screen | Edit / audio |
|---|---|---|---|---|
| 0.0–1.7 | Low view: hiker below a slab; red crack outline at 0.0, slab slides at 0.08; hiker turns | Never run downhill from this. | title, tag | crack + whumpf, rumble |
| 1.8–4.0 | Wide aerial replay; HUD 0 → 100 KM/H, "5.0 S AFTER RELEASE" | In five seconds, it hits highway speed. | chip DRY SLAB ≈ 100–130 KM/H WITHIN ~5 S | cut whoosh, speed ticks |
| 4.1–7.2 | Chase cam in front of the runner (12.4 m/s); slide closes from 38 m | The fastest human: about forty-five kilometres an hour. | bar FASTEST HUMAN 45 KM/H; chip 44.7 KM/H; FOLLOW pill 5.0–8.2 | wind + rumble, bar blip |
| 7.4–8.7 | Powder cloud towers ~3 m behind; cut before contact | This is over twice that. | bar AVALANCHE 100+ KM/H, MORE THAN 2× | blip |
| 8.8–10.4 | Replay from below: hiker runs SIDEWAYS (green arrow) off the slab's path; slide passes | So go sideways, off its path. | GO SIDEWAYS → | whoosh past |
| 10.5–11.4 | Crown: three skiers cross the slab, tracks behind | The scary part? | — | quiet wind |
| 11.6–13.6 | Red crack opens right under them | Victims' own group triggers nine in ten. | chip 9 IN 10: VICTIM'S OWN GROUP TRIGGERS IT | crack + whumpf |
| 12.9–15.0 | Back to the hook framing (loop) | — | THE REAL SCIENCE card (red disclaimer), TOMORROW + FOLLOW | card thud |

## Scene notes (pipeline/reference/scene_ep28.py)
32° slope in slope coords P(u,v,h); slab 22 × 20 m of 24 blocks + crack cylinders; powder = 26 noise-shaded spheres scaled with distance; d(s) = 2.78 s² to 27.8 m/s at 5 s then linear; runner 12.4 m/s; chase cam rides the runner (P(1.2,−12,1.7), target P(0,30,4.5)); HUD camera-parented (1 unit = half frame height). Mannequins only; no burial shown (cut at ~3 m).

## Caption, cover, hashtags
Caption v2 in meta.json (share line + series line with follow invite + "⚠️ Don't try this."). Cover headline: "COULD YOU OUTRUN AN AVALANCHE?". YouTube/FB title: "Could you outrun an avalanche? (Don't run downhill)". Hashtags (8): #avalanche #skiing #snow #science #physics #outdoors #sciencefacts #theimpossiblelab.
Disclaimer used: ⚠️ (not a harmless self-test → E24 green line not applicable).

## Alternative openings (future tests, not produced)
A. Speedometer-first: "Zero to a hundred in five seconds." on the needle, the avalanche revealed at 1.5 s.
B. Payoff-first: the hiker already safe at the side as the slide roars past: "This is why he ran sideways."

## Experiment record
E19 portfolio, EXPLORE #3 (X2 real-world stakes). Hypothesis: a real-stakes premise with a practical rule earns upper-tier IG reach and the first shares. Variable: format family (X2). Primary metric: breakout rate (≥ 5× rolling median ≈ 4.4 k IG views at ~24 h) + IG reach at ~24 h vs EXPLORE peers (TIL-24 1,044, TIL-26 ≈ 188); secondary shares + follows per 1,000 reach. Checkpoints 24 h / 72 h / 7 d after the next guard slot (Mon 7 Dec 16:00).
