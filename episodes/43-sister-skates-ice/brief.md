# TIL-43 brief — Skates don't melt your sister's ice (W-lane · E25 r6 · normal 15 s Blender)
Built 18 Dec 2026 (production run) for the 19 Dec 16:00 slot. Topic I7 — BINDING (TIL-42 end card "TOMORROW: DOES A SKATE MELT THE ICE?").

## 1. Performance update (guard capture 18 Dec 15:02 CET)
- TIL-41 kitchen air (E25 r4) at 24 h: 761 IG views / 605 reach (0.57× the 1,058 TIL-23..31 median), hook hold 63.6 %, watch 51 %, YT 814.
- TIL-40 quicksand (E25 r3) at 48 h: still 2 / 2 on IG, YT 1,242 → single-post IG failure (TIL-41 is distributed, so not account-wide).
- TIL-39 pipes at 72 h: 1,356 / 1,127, hook hold 70.3 %. TIL-32 at 7 d: 1,462 / 1,024.
- 0 IG shares in 42 reels. IG followers 7, YT subs 12. Views IG 41,019 + YT 40,704 = 81,723.

## 2. Evidence → decision
| Observation | Evidence | Creative decision |
|---|---|---|
| Flat role + verdict hooks hold | TIL-39 "your dad's pipes" 70.3 % hold | "Your sister's skates don't melt ice." (verdict in 1.9 s, no number) |
| Myth-busters on everyday cold/ice land | TIL-37 hot water 1,259 reach · TIL-39 1,127 | Classic school myth (pressure melting) with a 2026 PRL source |
| Mid-reel loss | TIL-41 51 % watched | New set every ≈ 2 s; question at 10.5 s; payoff number at 11.7 s |
| Bottleneck = sends | 0 shares in 42 reels | E25 r6: "your sister" in voice + title; she is the skater on screen |

## 3. Concept · audience · send test
Sister glides across a rink while YOUR mitten holds a hot cup (E22). Macro: the blade presses ≈ 100 atm, a thermometer shows the melting point drop only to ≈ −1 °C while rink ice sits at −9 °C ("8° SHORT"). Molecule view: loose surface molecules glow warm under the sliding blade. Back on the rink: −7 °C = least friction.
Audience: families with a skater / hockey kid; anyone taught the pressure-melting story at school. Send test: "you send this to your sister because she's the one on the ice every weekend".

## 4. Five hooks
1. **"Your sister's skates don't melt ice."** — WINNER (person + everyday object + verdict that sounds wrong; ends 1.94 s).
2. "Your sister skates on loose molecules." — accurate but abstract.
3. "Skates melt ice? Your teacher was wrong." — mocks a person; rejected.
4. "Hockey ice is too cold to melt." — no person.
5. "Your sister's blade: 100 atmospheres." — number hook, weaker hold in our data.

## 5. Script (15.0 s, Kokoro af_heart 1.10; real line starts)
| t (s) | Visual | Speech | On screen | Audio |
|---|---|---|---|---|
| 0.20 | sister glides past the boards, your mitten + steaming cup | Your sister's skates don't melt ice. | TITLE SKATES DON'T MELT / YOUR SISTER'S ICE | blade hiss |
| 2.14 | macro blade on ice, three arrows press | Her blade presses a hundred atmospheres. | ≈ 100 ATM · chip ≈ 1 kN ON ≈ 1 CM² | rumble, thud |
| 4.37 | thermometer, red MELTS AT marker slides 0 → −1 | That lowers melting by one degree. | chip ≈ −0.0075 °C PER ATM; FOLLOW 5.0–8.2 | ticks |
| 6.28 | blue column drops to −9: RINK ICE, 8° SHORT | Hockey ice is minus nine. | labels | ticks, clink |
| 7.97 | ice lattice; loose top molecules turn orange under the sliding blade | Loose, friction-warmed surface molecules do it. | LOOSE SURFACE MOLECULES · chip PREMELTED FILM + FRICTION HEAT | crackle, hiss |
| 10.52 | back on the rink, fast glide | Slipperiest ice? | — | glide |
| 11.67 | speed lean, −7 °C LEAST FRICTION label | Minus seven. Speed rinks use it. | −7 °C | plink |
| 13.67 | card; 13.60 TOMORROW + FOLLOW; loop to the hook framing | — | THE REAL SCIENCE + red disclaimer | thud |
Words: 37 (timing-bound: 46-word draft ran 15.6 s). Speech ends 13.62 s.

## 6. Scene notes
pipeline/reference/scene_ep43.py. New: rink (boards, coloured panels, lines) with a camera that tracks the skater; simple jointed skater (leg/arm empties, push cycle, speed lean); camera-parented mitten + cup + steam (E22); macro blade + thermometer (MELTS AT marker, blue column); molecule lattice with a jittering top layer (cold/warm sphere pairs toggled by `vis()`). ≈ 10 s/frame per process.

## 7. Caption / title / hashtags
Caption v2 in meta.json. YT/FB title: "Do ice skates really melt the ice?"

## 8. Experiment record
E25 r6 (one variable: named second person in hook + title). Primary metric: IG shares per 1,000 reach at ≥ 48 h (baseline 0 in 42 reels). Secondary: reach vs ≈ 1,058 median, hook hold vs 62.4 %. Read: 20 Dec weekly check (TIL-38..41); TIL-42..44 feed the next read. Disclaimer ⚠️ (thin / natural ice).

## 9. Sources and limits
Rosenberg, "Why is ice slippery?", Physics Today 58(12) 2005 (Joly 1886: 466 atm → −3.5 °C; best ice −5.5 °C figure, −9 °C hockey; pressure melting can't explain skating far below 0 °C). J. Wolfe, UNSW Physics (1 kN on ≈ 100 mm² ≈ 100 atm → ≈ 1 °C; an estimate, real contact area varies). Weber et al., J Phys Chem Lett 2018 (mobile surface molecules; lowest friction ≈ −7 °C, used on speed rinks). Bore, Persson & Sveinsson, PRL 137, 216201 (2026) (premelted film made slippery by frictional heating). Debate continues on the exact mechanism (film vs friction melting); the pressure-melting part is settled.
