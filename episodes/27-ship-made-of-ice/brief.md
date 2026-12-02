# TIL-27 brief — A warship made of ice (Project Habakkuk)

CORE reel · lane D (ships & engineering) · E22 reel 2 (POV hand) · built 2 Dec 2026 · publishes at the next free 16:00 slot (guard or build-run fallback)
Binding: TIL-26 end card "TOMORROW: A SHIP MADE OF ICE". This reel's end card binds **TIL-28 = X2-a "Could you outrun an avalanche?"** (EXPLORE, lane E) — "TOMORROW: OUTRUN AN AVALANCHE?".

## 1. Performance update
- **Data used:** store 250779, newest capture 1 Dec 15:07–15:08 CET (= 16:07–16:08 EET, the 1 Dec build run's post-publish capture; no newer capture before this build — Make-credit rule, no early snapshot run). TIL-25 was 0 h old at that capture; TIL-26 not yet published.
- **What the evidence shows:** 0 breakouts in 25 reels; max ÷ median IG 3.7× (TIL-09). 0 shares ever. IG reach is decided in the first ~20 h; TIL-21..24 sit at 1,044–1,166 accounts (the "you + everyday object" gate holds the ~1.1 k tier). TIL-23 (finger on the hull at t = 0) reached 1,166 at 24 h with hook hold 66.8 %; TIL-24 (EXPLORE) 1,044.
- **Uncertain:** E22 r1 (TIL-25) has no 24 h read yet (due 2 Dec ~16:07); whether a WWII-history premise clears the IG first-tier gate (first history reel).
- **What changes:** nothing beyond the instruction — E22's one variable (hand in frame 0) on a CORE reel; all other constants unchanged.

## 2. Evidence table
| Observation | Evidence | Creative decision |
|---|---|---|
| Visible reaction at t = 0 beats a static opening | E13 (TIL-08/09/13 67 % vs 57 % hook hold) | Your hand drops the cube at 0.10 s → splash at 0.28 s, the ship rocks |
| Hook gate: you + everyday object + outcome that sounds wrong | Recovery plan; TIL-09/15/21 vs remote premises | "Your freezer could build a warship." — your ice cube beside an ice warship |
| E22: first-person hand in the first 0.5 s | 29 Nov weekly check (CORE TIL-25/27/29) | Hand enters from the bottom edge holding the cube, releases it on frame 2 |
| Normal-world control | E13 rule (25 Nov) | Plain ice block vs pykrete block (hammer test); steel carrier beside the ice ship |
| Middle must advance every ~2 s | 21–22 Nov watch-ratio findings | splash → deck close-up → sawdust rain → colour change → shatter → dent → 600 m line → frost → pipes |
| 0 shares; send test required | Playbook v3 rule 2 | Built around a "wait, that was real?" history fact |
| Follow invite rule | Claudio 20 Nov | E16 pill 5.0–8.2 s + end card + caption line (kept) |

## 3. Concept, audience, reason to send
- **Concept:** the ice cube from your freezer floats beside a model ice warship. Britain really planned one in WWII: ice + ~14 % wood pulp (pykrete) is about 4× harder to snap than ice; a hammer shatters ice but only dents pykrete; the plan was ~600 m long. Twist: keeping it frozen needed more steel than simply building a steel ship.
- **Audience:** WWII/history and engineering fans, dads and teens who trade "that can't be real" facts.
- **Send test:** *"A history buff sends this to the friend who never believes his WWII stories, because 'Britain planned an aircraft carrier made of ice' sounds made up and isn't."*

## 4. Five hooks (first 1–2 s)
1. **"Your freezer could build a warship."** — your hand drops an ice cube beside a floating ice warship. ← **winner**
2. "This aircraft carrier was made of ice." — slow push over the icy deck.
3. "Plain ice shatters. This doesn't." — hammer cold open on the two blocks.
4. "Britain ordered a ship of ice." — map/era opener (weaker: no "you").
5. "Add sawdust. Ice gets 4× tougher." — sawdust raining into a block.

**Why #1:** the only one that passes the full hook gate on frame 0 (you = your hand/freezer, everyday object = an ice cube, outcome that sounds wrong = a warship) and carries the E22 variable without a second change. #3 is kept as an alternative opening.

## 5. Timestamped script (15.0 s, Kokoro af_heart 1.10; 44 words)
| t (s) | Visuals | Speech | On-screen text | Edit / audio |
|---|---|---|---|---|
| 0.0–1.95 | High 3/4 over a water tank: ICE WARSHIP model floating left; your hand from the bottom edge holds a cube, drops it at 0.10, splash 0.28, cube bobs and floats ~92 % under | "Your freezer could build a warship." | Title A WARSHIP / MADE OF ICE; labels ICE WARSHIP, YOUR ICE CUBE | plink + gloop splash |
| 1.95–3.37 | Low close-up over the icy deck: runway stripes, small planes, island | "Britain really planned one." | Chip WWII BRITAIN · PROJECT HABAKKUK | cut whoosh |
| 3.37–6.03 | Second counter: ICE block vs ICE + SAWDUST block; sawdust rains in (3.5), block turns tan (4.0–4.9) | "Add sawdust, and ice gets four times tougher." | Chip ICE + 14 % SAWDUST ≈ 4× TOUGHER; FOLLOW pill from 5.0 | soft pour hiss |
| 6.03–8.22 | Hammer smashes the ice block (6.48, shards) then hits pykrete (7.38): small dent only | "Plain ice shatters. This just dents." | FOLLOW pill to 8.2 | crack + tinkles; dull thud |
| 8.22–10.17 | Back to the tank, higher: steel carrier appears beside; amber 600 m dimension line over the ice ship | "The plan: six hundred metres long." | Chip PLANNED: 600 M · 2.2 MILLION TONNES; labels 600 m, STEEL CARRIER | steel clang |
| 10.17–10.99 | Frost puffs rise off the ice deck | "The catch?" | — | music drops; cold shimmer |
| 10.99–13.93 | Steel pipes, ribs and fridge units clamp onto the ice hull until it looks like a steel ship | "Keeping it frozen needed more steel than a steel ship." | Label STEEL TO KEEP IT FROZEN | metallic clinks |
| 13.93–15.0 | Hook framing again (hand + cube), THE REAL SCIENCE card, end card | — | Card (3 rows + red disclaimer); TOMORROW: OUTRUN AN AVALANCHE?; FOLLOW @the.impossible.lab | thud |

## 6. Scene / generation notes (pipeline)
`pipeline/reference/scene_ep27.py`: set A = kitchen counter + glass tank (pane_mat from ep25, dark tank floor/back so the ice reads); ship = bevelled box hull + deck + stripes + 5 plane crosses + island, floating 3/4 submerged; cube bob = free fall then damped oscillation to the ~92 % equilibrium; hand = primitive pinch from the bottom edge (E22). Set B (x = 3) = two 9 cm blocks; pykrete colour = Mix node (ice → tan noise) keyed by `default_value`; hammer = keyed pose function; 28 ice shards on ballistic paths; dent = flattened dark sphere. L7 pipes/ribs/fridges revealed with `vis()` in sequence. Camera: steep 3/4 (≈ 50°) at 24 mm keeps the whole ship in the portrait frame.

## 7. Caption, cover, hashtags
- **Cover headline:** A WARSHIP MADE OF ICE
- **YouTube / Facebook title:** Why Britain planned a warship made of ice
- **Caption:** see meta.json (v2: hook line, the science, one share line, series line + follow invite, ⚠️ disclaimer, 8 hashtags).
- **Disclaimer:** "⚠️ Don't try this. Hitting ice with a hammer sends sharp shards flying, and no homemade ice boat is safe to ride." (E24 does not apply: the demonstrated action uses a hammer.)

## 8. Alternative openings (future tests, not produced)
- A: cold open on the hammer test — "Plain ice shatters. This doesn't." (hand holds the hammer).
- B: top-down on the 600 m ship beside a tiny steel carrier — "This ship was made of ice."

## 9. Experiment record
- **E22 r2 (CORE):** hypothesis — a first-person hand touching/using the everyday object in the first 0.5 s makes the premise personal at a glance and lifts CORE reels into the ≥ 1,000-account IG tier. Variable: POV hand in frame 0 (only). Primary metric: IG reach at ~24 h (target ≥ 2 of 3 E22 reels ≥ 1,000; baseline median 830). Secondary: hook hold vs 62.4 %, follows per 1,000 reach. Checkpoint: 24 h after publication; E22 first read 6 Dec, verdict 13 Dec.
- **E19:** CORE slot (not EXPLORE).
