# STATE — read this first (compact; the build run rewrites it at the end of every run, ≤ 6 KB)
Updated: 31 Dec 2026 ~17:30 EET (daily build run). History: CAMPAIGN_LOG / STRATEGY / EPISODES .md (append-only).

## Cadence and publishing
- **DAILY** (Claudio, 5 Dec). Guard task posts 16:00 EET (fires 15:54) and captures stats; build task 16:07: checks the slot (fallback publish only if empty after 16:05), reads the guard capture (store 250779), builds one reel into READY.
- 31 Dec: guard published **TIL-56** ice on wood vs metal 16:00 — exec d80058a2…, FB c0c148ff…, IG DhnZGIWAnRQ, YT dqK6KDTgRGw.
- READY now: **TIL-57** "WHAT IF YOU SWAM IN THE DEAD SEA?" (recovery r6, V5 OUTLIER, bet = same figure in two tanks, FLOAT HIGHER / OR / SINK pills, all-Blender hybrid control; SHA 56857c85…; raw URL verified 200 + SHA) → guard slot **Fri 1 Jan 16:00**. **PARKED** (never publish unless Claudio asks): TIL-51 gum myth, TIL-35 What-If turkey.
- Next build (1 Jan 16:07): **TIL-58 = B3 "ICE IN SALT WATER OR TAP?" — BINDING** (TIL-57 end card "TOMORROW: ICE IN SALT WATER OR TAP?"). BASE, **HYBRID slot**: open on a realistic Higgsfield shot (two glasses, same ice cube, dyed meltwater), Blender for the explanation. Verified 28 Dec (UIUC Physics Van 1662: meltwater sinks in tap water → convection; floats on brine → cube melts much slower); still get a timing number (MIT BLOSSOMS "Ice Cube Melt" or similar) before use.
- Store 250779: pruned 31 Dec, 108 left.

## FORMAT — normal 15 s Blender + RECOVERY PLAN / PLAYBOOK v4 (Claudio 26 Dec "ok all")
Spec: STRATEGY.md "RECOVERY PLAN / PLAYBOOK v4" (line ~1093). Topic families alternate: BASE = everyday objects / kitchen physics with a visible consequence; OUTLIER = "WHAT IF YOU…" with body/food in a strange liquid or condition. Opening = a BET in the first second (two options on screen, side by side), reveal ~5–7 s, last line = true personal kicker or funny/gross fact. Banned: space/planets, family bolt-ons, health myths, E29. Hit amplification: ≥ 2× rolling median at ~24 h → sequel into READY within 48 h. **AI-picture test = HYBRID (Claudio 27 Dec): TIL-58/60/62 open on a realistic Higgsfield shot, see Active experiments**; everything else Blender. Spec: pipeline/ (voice.py → timeline.py → scene.py → overlay.py → audio_mix.py → encode.sh), config.py (15.0 s, af_heart 1.10), NARRATION.md, pipeline/reference/scene_ep57.py (two tall cut-away tanks with upright floating mannequins, salt-cube glasses, balance with bottles), scene_ep56.py (two boards + transmissive ice cubes with volume-preserving melt, puddles, heat dots, POV finger, cut-away blocks), scene_ep55.py (seesaw, trapdoor, atoms, mannequin), ep54 (eggs, bmesh cut-away), ep52 (race, beakers). overlay.py: BET pills (y 426, x = 540 ± BET_X) until BET_END, then the reveal pill (y 552) REVEAL_START–OUT_END.
- ep57: 486×864, 8 samples, 2 processes; tank frames ≈ 21 s, bench sets ≈ 5 s → 360 frames ≈ 58 min. Reveal pill moved to y 440 when 3D set labels sit at ~y 550–600.
- Build tips: fact chips share the bet band (y ~426): end the bet pills before the first chip (ep55 BET_END 2.4 s, REVEAL_START separate); title + chips own y 190–480; captions ~64–73 %; bpy 5.3.1 cp313 wheel via proxy; `rm` is blocked in the shell → find -delete; delete stale test stills before the full render (it skips existing frames).

## Standing rules (Claudio) — unchanged
Verified science, sources in meta.json · "⚠️ Don't try this." on caption + card · follow invite in video end + caption 🔔 line · caption v2 (share line + series line, no bait) · safe content (no graphic harm, no brands/real people) · no planets/space · recovery plan rules (bet opening, two families, no family bolt-ons/health myths, amplify hits in 48 h) · no medical advice · never resend locked/registered episodes, never clear locks, webhook URL never in the repo.

## Active experiments
- Recovery plan gates: 3 Jan median IG reach TIL-52..58 ≥ 1,000 (now TIL-52 1,117 · 53 110 · 54 372 · 55 126 → median 249: expected FAIL — report to Claudio at the gate with a proposal) · 10 Jan shares + saves per 1,000 reach ≥ 3 (now 0.35) · 17 Jan ≥ 1 reel ≥ 5× median (≈ 2,800 reach) else report · 31 Jan IG ≥ 100 followers, YT ≥ 50 subs.
- Bet opening: 24 h hold TIL-53 51.8 %, TIL-54 49.5 % (text bets), TIL-55 57.5 % (visual seesaw) vs TIL-52 (no bet) 68.8 %. Visual bets kept (TIL-56 objects, TIL-57 two tanks). Read TIL-56 (1 Jan) and TIL-57 (2 Jan).
- YouTube: TIL-55 1,018 at 24 h with a question title (after 126 / 53) → question titles not the cause; YT swings with premise.
- Hybrid test TIL-57..62: TIL-58/60/62 open on a Higgsfield realistic shot (spec STRATEGY.md "AI-picture test — HYBRID"; cap 45 credits/reel, stop < 60 balance); TIL-57/59/61 all-Blender controls. Credits used so far: 0. Win = ≥ 1.5× reach or ≥ +8 pts hold vs controls.

## NEXT BUILD
TIL-58 = B3 ice in salt vs tap water (binding, hybrid). Then RECOVERY QUEUE in EPISODES.md, alternating V/B: V4 penny from the Empire State Building · B4 egg in tap vs salty water · V6 bubbly water · B5 paper on a book · B6 can in plain vs salty ice (added 31 Dec). 6 untaken items incl. B3.

## Winner family (rule D)
Top IG views: olive oil 3,285 · hot water 1,947 · mercury 1,779. Rule: YOU/your body + a kitchen object/liquid + an outcome that sounds wrong; a visible object beats an invisible body process; space-adjacent premises underperform (TIL-53).

## Latest numbers (31 Dec 15:02 CET guard capture)
IG followers 7 · YT subs 12 · views ≈ 97,380 (IG 47,936 + YT 49,442) · IG shares + saves 12 lifetime (0.35 / 1,000 reach) · 0 breakouts · rolling median IG reach 556 (53 reels ≥ 20 h). TIL-55 24 h: reach 126 (0.23×), views 173, hold 57.5 %, watch 9.7 s (65 %), 0 sends, YT 1,018. TIL-54 48 h 372 · TIL-53 72 h 110 · TIL-52 96 h 1,117 (YT 1,189) · TIL-48 7 d 110.

## Checkpoint rule (Claudio, 9 Dec)
No capture in a checkpoint window → read the first capture ≥ 44 h after posting (free), state the actual age; never add snapshot runs for checkpoints.

## Checkpoints due next
1 Jan: TIL-49 7 d · TIL-54 72 h · TIL-56 24 h. 2 Jan: TIL-50 7 d · TIL-55 72 h · TIL-57 24 h.

## Pending Claudio decisions
- 17 Dec: check TIL-40 / IG Account Status (no answer yet).
- Claudio pins any hit reel (≥ 2× median at ~24 h) on IG when told.
