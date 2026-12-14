# TIL-39 brief — Ice doesn't burst your dad's pipes (W-lane · winner family · E25 r2 · normal 15 s Blender)
Built 14 Dec 2026 (production run) for the 15 Dec 16:00 slot. Topic I10 — BINDING (TIL-38 end card "TOMORROW: CAN ICE BURST A STEEL PIPE?").

## 1. Performance update (guard capture 14 Dec 15:02 CET; YT from 13 Dec capture)
- TIL-37 hot water at 24 h: 1,940 IG views / 1,257 reach (≈ 1.14× TIL-23..31 median ≈ 1,100), hook hold 69.5 % (best since TIL-29), 10.8 s avg watch (72 %), 2 saves, 1 repost, 0 shares.
- TIL-32 paper boat at 72 h: 1,024 reach, hook hold 59 %, 9.2 s, 1 save. TIL-30 at 7 d: 1,100 reach, hook hold 68.1 %.
- TIL-38 posted 16:01:37 (no data yet). 0 IG shares in 38 reels. IG followers 7, YT subs 12. Views IG 38,763 + YT 35,455.
- Changes: none (E25 13 Dec instruction applied, r2).

## 2. Evidence → decision
| Observation | Evidence | Creative decision |
|---|---|---|
| Myth-buster verdicts hold best | TIL-37 69.5 % hook hold, 1,257 reach @24 h | Verdict that contradicts the obvious belief ("the ice did it") |
| Bottleneck = sends (0 in 38 reels) | weekly check 13 Dec | E25 r2: "your dad's pipes" in voice + title |
| Hand in first 0.5 s (E22 standing) | ≥ 1,000 reach in 4 rounds | Your hand grips the pipe at t = 0 |
| Saves rise on practical facts | TIL-37 2 saves | Useful winter takeaway (where it splits) |

## 3. Concept · audience · send test
See-through section of a water pipe on a garage wall, closed tap on the right. A cold spot freezes an ice plug; the plug grows and squeezes the trapped water toward the closed tap (water turns red, readout +0 → +4,000 psi); the pipe bulges and splits near the tap, not at the ice.
Audience: homeowners, dads who blame "the ice" every winter, DIY people, anyone with an unheated garage or loft.
Send test: "you send this to your dad because he's the one draining pipes every winter".

## 4. Five hooks
1. **"Ice doesn't burst your dad's pipes."** + your hand on the pipe — WINNER (E25 person + everyday object + verdict that sounds wrong, ends 1.95 s).
2. "Your dad blames the wrong thing." — curiosity, no verdict (fails A1).
3. "Frozen pipes split where there's no ice." — true, strong, but no second person.
4. "This pipe will burst over there." — visual pointer, verdict unclear without context.
5. "Four thousand psi from a frozen pipe." — number first; less relatable than the myth.

## 5. Script (15.0 s, Kokoro af_heart 1.10; real line starts)
| t (s) | Visual | Speech | On screen | Audio |
|---|---|---|---|---|
| 0.20 | hand grips the see-through pipe, valve right | Ice doesn't burst your dad's pipes. | TITLE ICE DOESN'T BURST / YOUR DAD'S PIPES | clink |
| 2.15 | push to the cold spot, ice starts | Freezing water swells about nine percent. | chip WATER → ICE: ≈ 9 % BIGGER; "COLD SPOT" | crystal plinks |
| 4.38 | ice plug fills the bore | An ice plug seals the pipe. | "ICE PLUG"; FOLLOW 5.0–8.2 | crack |
| 6.05 | pull back; ice grows right, trapped water reddens | More ice squeezes the trapped water. | "TRAPPED WATER +0 → psi", "tap closed" | counter ticks |
| 7.92 | readout reaches +4,000 psi | Over a hundred times a car tyre. | chip ≈ 4,000 psi vs CAR TYRE ≈ 35 psi | — |
| 9.73 | push to the tap side; pipe bulges | So where does it split? | — | creak, music drop |
| 10.28 | split + spray near the tap | Where the water is, not the ice. | "SPLITS HERE", "ice: intact"; chip IT SPLITS WHERE WATER IS TRAPPED | crack, hiss |
| 12.54 | card; 13.0 TOMORROW + FOLLOW; 12.84 reset, hand returns (loop) | — | THE REAL SCIENCE + red disclaimer | thud |
Words: 43. Speech ends 12.49 s.

## 6. Scene notes
pipeline/reference/scene_ep39.py (helpers from ep38). Horizontal see-through tube (liquid() glass, dark gloss) between copper pipes, brass ball valve with red handle across the pipe (closed). Water = two glow cylinders (left / trapped) re-scaled per frame around an ice cylinder; trapped-water colour + strength via frame_change_pre handler (blue → red with pressure); readout text in the same handler. Bulge = glass ellipsoid, crack = 4 dark segments on the front face, spray = 26 looping drops. 3D labels kept ≤ 0.09 m above the pipe (below the title band). ~9 s/frame per still, ~18 s/frame with 2 processes.

## 7. Caption / cover / hashtags
Caption v2 in meta.json (verdict + source, share line naming dad, series line naming tomorrow + follow invite, "⚠️ Don't try this." line, 8 hashtags). Cover: ICE DOESN'T BURST YOUR DAD'S PIPES. YT/FB title: "Can ice burst a pipe? Not where you think".

## 8. Alternative openings (not produced)
A. Burst pipe spraying, freeze-frame: "Your dad's pipe split here. The ice is over there."
B. Ice cube vs sealed steel cylinder: "Ice can't break this. Water can."

## 9. Experiment record
E25 r2 (one variable: named second person in hook + title). Primary metric: IG shares per 1,000 reach at ≥ 48 h (baseline 0 in 38 reels). Secondary: reach vs ≈ 1,100 median, hook hold vs 62.4 %. Read: 20 Dec weekly check on TIL-38..41. Disclaimer ⚠️ (flame-thawing risk).

## 10. Sources
Gordon, J. R. (1996) An Investigation into Freezing and Bursting Water Pipes in Residential Construction, Building Research Council, UIUC, RR 96-1 (bursts from elevated water pressure in a confined section, not ice pushing the wall; ¾″ copper test ≈ 4,000 psi at burst). USGS Water Science School, Water Density (0.99987 g/cm³ at 0 °C; ice ≈ 9 % less dense). Webb, Introduction to Oceanography §14.2 (ice ≈ 0.917 g/cm³). JLC "Understanding how water pipes freeze" (relocated water pushed to the end of the line is where bursts happen). Nationwide (35 psi example tyre pressure).
