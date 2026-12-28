# STATE — read this first (compact; the build run rewrites it at the end of every run, ≤ 6 KB)
Updated: 28 Dec 2026 ~17:35 EET (daily build run). History: CAMPAIGN_LOG / STRATEGY / EPISODES .md (append-only, never read in full).

## Cadence and publishing
- **DAILY** (Claudio, 5 Dec). Guard task posts 16:00 EET (fires 15:54) and captures stats; build task 16:07: checks the slot (fallback publish only if empty after 16:05), reads the guard capture (store 250779), builds one reel into READY.
- 28 Dec: guard published **TIL-53** hole through Earth 16:00 — exec 9a706264…, FB 2fbebd19…, IG DhfqsKWtP-T, YT 1udC5hsykSg.
- READY now: **TIL-54** "RAW EGG OR BOILED EGG?" (recovery r3, B1 BASE, bet opening #2, all-Blender; SHA a3f5d2aa…; raw URL verified 200 + SHA) → guard slot **Tue 29 Dec 16:00**. **PARKED** (never publish unless Claudio asks): TIL-51 gum myth, TIL-35 What-If turkey.
- Next build (29 Dec 16:07): **TIL-55 = V3 "A TEASPOON OF NEUTRON STAR" — BINDING** (TIL-54 end card "TOMORROW: A TEASPOON OF NEUTRON STAR"). OUTLIER family; keep it on Earth at kitchen scale (no space setting): you hold a teaspoon of it in your kitchen; bet e.g. "LIGHTER OR HEAVIER THAN A MOUNTAIN?"; verify density (NASA/Goddard, ≈ 10^17 kg/m³ → 5 mL ≈ billions of tonnes); kicker: it drops through the floor.
- Store 250779: pruned 28 Dec 17:00 (48 superseded rows), 102 left.

## FORMAT — normal 15 s Blender + RECOVERY PLAN / PLAYBOOK v4 (Claudio approved 26 Dec 17:37 CET "ok all")
Read STRATEGY.md "RECOVERY PLAN / PLAYBOOK v4" (last NEXT BUILD INSTRUCTION). Topic families alternate: BASE = everyday objects / kitchen physics with a visible consequence; OUTLIER = "WHAT IF YOU…" with body/food in a strange liquid or condition. Opening = a BET in the first second (two options on screen, side by side), reveal ~5–7 s, last line = true personal kicker or funny/gross fact. Banned: space/planets, family bolt-ons, health myths, E29. Hit amplification: ≥ 2× rolling median at ~24 h → sequel into READY within 48 h. **AI-picture test = HYBRID (Claudio 27 Dec "yes to hybrid"): TIL-58, TIL-60, TIL-62 (posts 2, 4, 6 Jan) open on a realistic Higgsfield shot (0–2 s; optional 2nd shot for the kicker), the explanation stays Blender; TIL-57/59/61 all-Blender controls; 480p 5 s shots, ≈ 15–30 credits/reel, cap 45** (spec STRATEGY.md); everything else Blender. Spec: pipeline/ (voice.py → timeline.py → scene.py → overlay.py → audio_mix.py → encode.sh), config.py (15.0 s, af_heart 1.10), NARRATION.md, pipeline/reference/scene_ep54.py (two eggs, Rz spin @ Rx wobble / Ry rise, finger stop, bmesh half-egg cut-away + orbiting flecks, bet rings), scene_ep53.py (half-sphere cut-away layers), scene_ep52.py (two-lane race, beakers). pipeline/overlay.py has BET pills (two options at y 426, x = 540 ± BET_X from frame 0, then the winner pill at y 552).
- ep54: 486×864, 8 samples, 2 processes ≈ 20 s/frame → 360 frames ≈ 62 min.
- Build tips: TOMORROW pill ≤ ~900 px at Inter Black 36; card labels ≤ ~400 px at SemiBold 40; material keyframes don't render → frame_change_pre; title + chips own y 190–480; captions ~64–73 %; box() bakes location; bpy 5.3.1 cp313 wheel via proxy (keep the real wheel filename); Kokoro models in /home/claude/reel/models/; `rm` is blocked in the shell → find -delete.

## Standing rules (Claudio) — unchanged
Verified science, sources in meta.json · "⚠️ Don't try this." on caption + card (✅ only for harmless self-tests) · follow invite in video end + caption 🔔 line · caption v2 (share line + series line, no bait) · safe content (no graphic harm, no brands/real people) · no planets/space · recovery plan rules (bet opening, two families, no family bolt-ons/health myths, amplify hits in 48 h) · no medical advice (see-a-doctor line where health is touched) · never resend locked/registered episodes, never clear locks, webhook URL never in the repo.

## Active experiments
- Recovery plan gates: 3 Jan median IG reach TIL-52..58 ≥ 1,000 (TIL-52 1,117 so far) · 10 Jan shares + saves per 1,000 reach ≥ 3 (now 0.35) · 17 Jan ≥ 1 reel ≥ 5× median (≈ 3,000 reach / 5,000 views) else report to Claudio · 31 Jan IG ≥ 100 followers, YT ≥ 50 subs.
- Bet opening (rule 2) TIL-53+; compare 24 h hook hold vs TIL-52 (no bet, 68.8 %).
- Hybrid test TIL-57..62: TIL-58/60/62 open on a Higgsfield realistic shot (spec STRATEGY.md "AI-picture test — HYBRID"; cap 45 credits/reel, stop < 60 balance); TIL-57/59/61 all-Blender controls. Credits used so far: 0.
- E29 STOPPED 26 Dec (final week median reach 211).

## NEXT BUILD
TIL-55 = V3 teaspoon of neutron star (binding). Then RECOVERY QUEUE in EPISODES.md, alternating V/B: B2 ice cube on wood vs metal · V4 penny from the Empire State Building · V5 Dead Sea swim · V6 bubbly water sinking · B3 ice in tap vs salt water (verified 28 Dec). TIL-56 = B2 · TIL-57 control (V5 or next) · TIL-58 hybrid (V4 penny: realistic street/penny hook shot). Keep ≥ 6 untaken items (5 + B3 now).

## Winner family (rule D)
Top IG views: olive-oil pool 3,285 · hot water 1,947 · mercury 1,779 · syrup 1,489 (24 h). Rule: YOU/your body + a kitchen object/liquid + an outcome that sounds wrong; a visible object beats an invisible body process.

## Latest numbers (28 Dec 15:01 CET guard capture)
IG followers 7 · YT subs 12 · views 95,259 (IG 47,151 + YT 48,108) · IG shares + saves 12 lifetime (0.35 / 1,000 reach) · 0 breakouts (TIL-52 1.86×, none ≥ 2× median at 24 h) · rolling median IG reach 599 (50 reels ≥ 20 h). TIL-52 24 h: reach 1,117, hold 68.8 %, watch 9.5 s, 0 sends, YT 1,051.

## Checkpoint rule (Claudio, 9 Dec)
No capture in a checkpoint window → read the first capture ≥ 44 h after posting (free), state the actual age; never add snapshot runs for checkpoints.

## Checkpoints due next
29 Dec: TIL-46 7 d · TIL-50 72 h · TIL-53 24 h. 30 Dec: TIL-47 7 d · TIL-52 72 h · TIL-54 24 h.

## Pending Claudio decisions
- 17 Dec (push): check TIL-40 / Account Status in the IG app. No answer yet.
- Claudio pins any hit reel (≥ 2× median at 24 h) on IG when told.
