# STATE — read this first (compact; the build run rewrites it at the end of every run, ≤ 6 KB)
Updated: 30 Dec 2026 ~17:45 EET (daily build run). History: CAMPAIGN_LOG / STRATEGY / EPISODES .md (append-only).

## Cadence and publishing
- **DAILY** (Claudio, 5 Dec). Guard task posts 16:00 EET (fires 15:54) and captures stats; build task 16:07: checks the slot (fallback publish only if empty after 16:05), reads the guard capture (store 250779), builds one reel into READY.
- 30 Dec: guard published **TIL-55** teaspoon of neutron star 16:00 — exec 41628666…, FB 6504b333…, IG Dhk0SDiJcyE, YT 29bVbI8PgKA.
- READY now: **TIL-56** "ICE ON WOOD OR METAL?" (recovery r5, B2 BASE, bet = the two objects with WOOD / METAL pills, all-Blender; SHA 9870a3f8…; raw URL verified 200 + SHA) → guard slot **Thu 31 Dec 16:00**. **PARKED** (never publish unless Claudio asks): TIL-51 gum myth, TIL-35 What-If turkey.
- Next build (31 Dec 16:07): **TIL-57 = V5 "WHAT IF YOU SWAM IN THE DEAD SEA?" — BINDING** (TIL-56 end card "TOMORROW: SWIM IN THE DEAD SEA?"). OUTLIER, all-Blender control; bet e.g. "FLOAT HIGHER OR SINK?" (same person, fresh water vs Dead Sea side by side); verify density (≈ 1.24 g/cm³) and salinity (≈ 34 %) with a university/USGS-grade source.
- Store 250779: pruned 30 Dec, 106 left.

## FORMAT — normal 15 s Blender + RECOVERY PLAN / PLAYBOOK v4 (Claudio 26 Dec "ok all")
Spec: STRATEGY.md "RECOVERY PLAN / PLAYBOOK v4" (line ~1093). Topic families alternate: BASE = everyday objects / kitchen physics with a visible consequence; OUTLIER = "WHAT IF YOU…" with body/food in a strange liquid or condition. Opening = a BET in the first second (two options on screen, side by side), reveal ~5–7 s, last line = true personal kicker or funny/gross fact. Banned: space/planets, family bolt-ons, health myths, E29. Hit amplification: ≥ 2× rolling median at ~24 h → sequel into READY within 48 h. **AI-picture test = HYBRID (Claudio 27 Dec): TIL-58/60/62 open on a realistic Higgsfield shot, see Active experiments**; everything else Blender. Spec: pipeline/ (voice.py → timeline.py → scene.py → overlay.py → audio_mix.py → encode.sh), config.py (15.0 s, af_heart 1.10), NARRATION.md, pipeline/reference/scene_ep56.py (two boards + transmissive ice cubes with volume-preserving melt, puddles, heat dots, POV finger, cut-away blocks), scene_ep55.py (seesaw, trapdoor, atoms, mannequin), ep54 (eggs, bmesh cut-away), ep52 (race, beakers). overlay.py: BET pills (y 426, x = 540 ± BET_X) until BET_END, then the reveal pill (y 552) REVEAL_START–OUT_END.
- ep56: 486×864, 8 samples, 2 processes ≈ 22 s/frame each → 360 frames ≈ 60 min (started 16:18, done 17:17).
- Build tips: fact chips share the bet band (y ~426): end the bet pills before the first chip (ep55 BET_END 2.4 s, REVEAL_START separate); title + chips own y 190–480; captions ~64–73 %; bpy 5.3.1 cp313 wheel via proxy; `rm` is blocked in the shell → find -delete; delete stale test stills before the full render (it skips existing frames).

## Standing rules (Claudio) — unchanged
Verified science, sources in meta.json · "⚠️ Don't try this." on caption + card · follow invite in video end + caption 🔔 line · caption v2 (share line + series line, no bait) · safe content (no graphic harm, no brands/real people) · no planets/space · recovery plan rules (bet opening, two families, no family bolt-ons/health myths, amplify hits in 48 h) · no medical advice · never resend locked/registered episodes, never clear locks, webhook URL never in the repo.

## Active experiments
- Recovery plan gates: 3 Jan median IG reach TIL-52..58 ≥ 1,000 (now TIL-52 1,117 · TIL-53 110 · TIL-54 372 → median 372, at risk) · 10 Jan shares + saves per 1,000 reach ≥ 3 (now 0.35) · 17 Jan ≥ 1 reel ≥ 5× median (≈ 3,000 reach / 5,000 views) else report to Claudio · 31 Jan IG ≥ 100 followers, YT ≥ 50 subs.
- Bet opening (rule 2) TIL-53+: 24 h hold TIL-53 51.8 %, TIL-54 49.5 % vs TIL-52 (no bet) 68.8 % — two confounded points. TIL-55 = visual bet (seesaw), TIL-56 = objects-as-options + obvious answer voiced at 2 s, reveal 4.5 s. Read TIL-55 (31 Dec) and TIL-56 (1 Jan) before any change.
- YouTube watch: 24 h YT views fell from ≈ 1,000 (TIL-52 1,051) to 126 (TIL-53) and 53 (TIL-54); hypothesis: question-style titles; check TIL-55/56.
- Hybrid test TIL-57..62: TIL-58/60/62 open on a Higgsfield realistic shot (spec STRATEGY.md "AI-picture test — HYBRID"; cap 45 credits/reel, stop < 60 balance); TIL-57/59/61 all-Blender controls. Credits used so far: 0.

## NEXT BUILD
TIL-57 = V5 Dead Sea (binding, all-Blender control). Then RECOVERY QUEUE in EPISODES.md: TIL-58 hybrid = V4 penny from the Empire State Building (realistic street/penny hook shot) · V6 bubbly water · B3 ice in tap vs salt water (verified 28 Dec) · B4 egg in tap vs salty water · B5 paper on a book (added 30 Dec). 6 untaken items incl. V5.

## Winner family (rule D)
Top IG views: olive oil 3,285 · hot water 1,947 · mercury 1,779. Rule: YOU/your body + a kitchen object/liquid + an outcome that sounds wrong; a visible object beats an invisible body process; space-adjacent premises underperform (TIL-53).

## Latest numbers (30 Dec 15:02 CET guard capture)
IG followers 7 · YT subs 12 · views ≈ 96,150 (IG 47,762 + YT 48,389) · IG shares + saves 12 lifetime (0.35 / 1,000 reach) · 0 breakouts · rolling median IG reach 573 (52 reels ≥ 20 h). TIL-54 24 h: reach 372 (0.65×), views 464, hold 49.5 %, watch 7.2 s (48 %), 0 sends, YT 53. TIL-52 72 h 1,117 (flat), YT 1,188. TIL-53 48 h 110.

## Checkpoint rule (Claudio, 9 Dec)
No capture in a checkpoint window → read the first capture ≥ 44 h after posting (free), state the actual age; never add snapshot runs for checkpoints.

## Checkpoints due next
31 Dec: TIL-48 7 d · TIL-53 72 h · TIL-55 24 h. 1 Jan: TIL-49 7 d · TIL-54 72 h · TIL-56 24 h.

## Pending Claudio decisions
- 17 Dec: check TIL-40 / IG Account Status (no answer yet).
- Claudio pins any hit reel (≥ 2× median at ~24 h) on IG when told.
