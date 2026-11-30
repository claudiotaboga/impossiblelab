# TIL-25 brief — A mantis shrimp punch vs your aquarium glass

CORE reel · lane B (animals vs you) · E22 reel 1 (POV hand) · built 30 Nov 2026 · publishes 1 Dec 2026 16:00 EET via the guard task
Binding: TIL-24 end card "TOMORROW: MANTIS SHRIMP VS YOUR GLASS". This reel's end card binds **TIL-26 = X3-a "Could you catch your phone before it hits the floor?"** (EXPLORE, E24 self-test).

## 1. Performance update
- **Data used:** store 250779, newest capture 29 Nov 15:02 CET (= 16:02 EET, the guard's post-publish capture). No newer capture exists before this build (Make-credit rule: no early snapshot run). TIL-23 was 0 h old at that capture; TIL-24 is not yet published.
- **What the evidence shows:** 0 breakouts in 23 reels; max ÷ median IG 4.3× (TIL-09 olive oil). 0 shares ever. IG reach is decided in the first ~20 h and then freezes, so the opening is the main lever. Reels where *your* body/object visibly reacts at t = 0 hold better (TIL-08/09/13 mean hook hold 67 % vs 57 % for condition/readout openings). Space/remote premises sit in the low tier (125–590 accounts).
- **Uncertain:** whether an animal premise (lane B, first since the lane rotation started) clears the IG first-tier gate; whether a hand in frame lifts hook hold (E22 is untested).
- **What changes:** exactly one variable (E22): a first-person hand touches the object in the first 0.5 s. Everything else per the 29 Nov NEXT BUILD INSTRUCTION constants.

## 2. Evidence table
| Observation | Evidence | Creative decision |
|---|---|---|
| Visible reaction at t = 0 beats a condition/readout opening | E13: TIL-08/09/13 67 % vs TIL-11/12 57 % hook hold | Strike + crack under your fingertip at 0.25 s |
| Hook gate: you + everyday object + outcome that sounds wrong | Recovery plan; TIL-09 3,285 IG views vs remote premises 156–180 | "This shrimp can crack your glass." — your aquarium glass, your fingertip |
| Normal-world control beside the reacting object | E13 rule (25 Nov) | Left tank section: a fish behind an untouched pane, calm all reel |
| Watch ratio tracks IG reach; middle must advance | 21–22 Nov findings (medium) | New visual every 1.5–2.5 s: close-up strikes → blink board → slow-mo two hits → shatter |
| 0 shares; send test required | v3 rule 2 | Built around a fact people forward to an aquarium owner |
| Follow invite rule | Claudio 20 Nov | E16 pill 5.0–8.2 s + end card + caption line (kept) |

## 3. Concept, audience, reason to send
- **Concept:** your fingertip rests on an aquarium pane; behind it a 10-cm shrimp punches the glass so fast it cracks — then the slow motion shows every punch hits twice (club, then a collapsing bubble), and the twist: one really did smash through 6 mm tank glass (1998).
- **Audience:** people who keep fish or have kids who love animal facts; animal-fact sharers.
- **Send test:** *"An aquarium owner sends this to the friend who keeps tapping on fish tanks, because a shrimp that breaks glass is the perfect 'don't tap the glass'."*

## 4. Five hooks (first 1–2 s)
1. **"This shrimp can crack your glass."** — your fingertip on the pane, strike + crack star under it at 0.25 s. ← **winner**
2. "Every punch hits twice." — macro slow-mo, two flashes.
3. "Faster than your blink, 50×." — blink bar vs strike sliver.
4. "Don't tap this tank." — finger approaching, shrimp cocked (risk: reads as a warning, delayed payoff).
5. "A 10 cm shrimp broke this." — shattered pane first, cold open on the climax.

**Why #1:** it is the only one that passes the full hook gate on frame 0 (you = fingertip, everyday object = aquarium glass, outcome that sounds wrong = a shrimp cracks it) and it carries the E22 variable without adding a second change. #5 is kept as an alternative opening.

## 5. Timestamped script (15.0 s, Kokoro af_heart 1.10)
| t (s) | Visuals | Speech | On-screen text | Edit / audio |
|---|---|---|---|---|
| 0.0–1.8 | POV high front: your hand from the bottom edge, fingertip on the right pane; mantis shrimp behind it, fish left; club strikes at 0.25 → spark + crack star; hand flinches away | "This shrimp can crack your glass." | Title MANTIS SHRIMP VS / YOUR GLASS | Aquarium hum; glass snap + crack at 0.25 |
| 1.8–4.6 | Front 3/4 close-up of the shrimp; three fast strikes (2.4, 3.2, 3.9 s) with red motion ghosts | "Its club strikes at about eighty kilometres an hour." | Chip CLUB SPEED ≈ 80 KM/H | Snap per strike; cut whoosh |
| 4.6–6.4 | Wide tank; camera-locked board: red STRIKE sliver vs white YOUR BLINK bar growing, "50× LONGER" | "Fifty times faster than you blink." | Chip WHOLE STRIKE: UNDER 3 MS; FOLLOW pill from 5.0 | Strike at 5.0 |
| 6.4–10.5 | Slow-motion macro at the glass: club creeps in, HIT 1 · CLUB (8.09), bubble swells, collapses with a flash HIT 2 · BUBBLE (9.44) | "And every punch hits twice." / "The club, then a collapsing bubble that flashes." | In-scene HIT 1 · CLUB → HIT 2 · BUBBLE; FOLLOW pill to 8.2 | Slow whoosh, low thud, bloop, sharp snap |
| 10.5–12.75 | Wide tank, cracked pane; final strike 11.6 → cracks run across the pane → shatters 12.0, water spills, shards fly | "The twist?" / "One smashed through its own tank." | Chip 1998: A 10 CM SHRIMP · 6 MM GLASS | Music drops on the twist; snap, crack, shatter + gush + tinkles |
| 12.75–15.0 | THE REAL SCIENCE card; under it the hook state returns (hand on the pane), strike at 14.7 (loop) | — | Card + red disclaimer; TOMORROW: COULD YOU CATCH YOUR PHONE? + FOLLOW @the.impossible.lab | Card thud |

## 6. Scene / generation notes
Blender primitives (`pipeline/reference/scene_ep25.py`): home tank 64 × 40 × 40 cm with a glass divider; right section = peacock mantis shrimp (7 body segments, stalked green eyes, two raptorial arms on pivots with red clubs, angle keyed per frame: rest 25°, cocked 5°, hit 100°); left = small orange fish on a calm loop. Cracks = thin emissive cylinders on the pane's outer face (small star at the hook, long rays + ring cracks at the final strike). Front panes use a near-pure transmission material (gloss only at grazing angles): the shared `liquid()` glass veiled the close-ups. Hand = cylinders + ellipsoids, neutral skin tone, no rings. Blink board = camera-parented planes/text. 486×864, 8 spp, AgX Punchy, exposure −0.2.

## 7. Caption, cover, hashtags
- **YouTube / Facebook title:** Can a mantis shrimp crack your aquarium glass?
- **Cover headline:** MANTIS SHRIMP VS YOUR GLASS
- **Caption:** see meta.json (caption v2: hook line, science lines, one share line, series line with follow invite, ⚠️ disclaimer, 8 hashtags).
- **Disclaimer used:** "⚠️ Don't try this." (E24 self-test variant not applicable: no harmless action is invited).

## 8. Alternative openings (not produced)
- A: cold open on the shattered pane, water spilling, "A 10 cm shrimp broke this." then rewind.
- B: macro slow-mo first: two flashes on the glass, "Every punch hits twice."

## 9. Experiment record (E22 r1)
- **Hypothesis:** a first-person hand touching the reacting object in the first 0.5 s raises hook hold and 24 h IG reach (viewer feels it is *their* glass).
- **One variable:** POV hand in frame at t = 0 (everything else constant per the 29 Nov instruction).
- **Primary metric:** IG reach at ~24 h (E22 pass = ≥ 2 of 3 reels ≥ 1,000 accounts). Baseline: median 830 accounts.
- **Secondary:** hook hold vs 62.4 % median; follows per 1,000 reach; shares.
- **Checkpoint:** 2 Dec 16:00 (24 h), 4 Dec 16:00 (72 h), 8 Dec 16:00 (7 d); E22 read at the 6 Dec weekly check (TIL-25, 27, 29).

## Sources
- UC Berkeley news, 21 Apr 2004 (Patek, Korff & Caldwell, Nature 428:819): peak club speeds 14–23 m/s; "in captivity … known to break the glass walls of their tank" — https://newsarchive.berkeley.edu/news/media/releases/2004/04/21_shrimp.shtml
- Patek & Caldwell 2005, J. Exp. Biol. 208:3655 (abstract): two force peaks per strike ≈ 390–480 µs apart; impact 400–1,501 N, cavitation up to 504 N; thousands of times body weight — https://scholars.duke.edu/individual/pub953836
- National Geographic (Ed Yong, 2008): strike in under 3 ms; flashes of light on impact; "Tyson", 4 in (≈ 10 cm), smashed quarter-inch (≈ 6 mm) glass in April 1998 — https://www.nationalgeographic.com/science/article/the-mantis-shrimp-has-the-worlds-fastest-punch
- National Geographic animal facts: "50 times faster than we can blink"; Tyson 1998 — https://www.nationalgeographic.com/animals/invertebrates/facts/mantis-shrimp
