# STATE — read this first (compact; the build run rewrites it at the end of every run, ≤ 6 KB)
Updated: 27 Dec 2026 ~17:10 EET (daily build run). History: CAMPAIGN_LOG / STRATEGY / EPISODES .md (append-only, never read in full).

## Cadence and publishing
- **DAILY** (Claudio, 5 Dec). Guard task posts 16:00 EET (fires 15:54) and captures stats; build task 16:07: checks the slot (fallback publish only if empty after 16:05), reads the guard capture (store 250779), builds one reel into READY.
- 27 Dec: guard published **TIL-52** syrup 16:00 — exec 7239b593…, FB 6776114…, IG DhdF58tTSPI, YT 95_nw3t8yjM.
- READY now: **TIL-53** "WHAT IF YOU FELL THROUGH THE EARTH?" (recovery r2, V2, first BET opening, all-Blender; SHA 5bac333e…; raw URL verified 200 + SHA) → guard slot **Mon 28 Dec 16:00**. **PARKED** (never publish unless Claudio asks): TIL-51 gum myth, TIL-35 What-If turkey.
- Next build (28 Dec 16:07): **TIL-54 = B1 "RAW EGG OR BOILED EGG?" — BINDING** (TIL-53 end card "TOMORROW: RAW EGG OR BOILED EGG?"). BASE family. Bet "WHICH ONE IS RAW?" two eggs side by side spinning; verify (Exploratorium / physics teaching source): raw spins slower + restarts after a brief stop (liquid keeps moving), boiled spins fast/stands up. Kicker true + personal.
- Store 250779: pruned 27 Dec 17:00 (48 superseded rows), 100 left.

## FORMAT — normal 15 s Blender + RECOVERY PLAN / PLAYBOOK v4 (Claudio approved 26 Dec 17:37 CET "ok all")
Read STRATEGY.md "RECOVERY PLAN / PLAYBOOK v4" (last NEXT BUILD INSTRUCTION). Topic families alternate: BASE = everyday objects / kitchen physics with a visible consequence; OUTLIER = "WHAT IF YOU…" with body/food in a strange liquid or condition. Opening = a BET in the first second (two options on screen, side by side), reveal ~5–7 s, last line = true personal kicker or funny/gross fact. Banned: space/planets, family bolt-ons, health myths, E29. Hit amplification: ≥ 2× rolling median at ~24 h → sequel into READY within 48 h. **AI-picture test = HYBRID (Claudio 27 Dec "yes to hybrid"): TIL-58, TIL-60, TIL-62 (posts 2, 4, 6 Jan) open on a realistic Higgsfield shot (0–2 s; optional 2nd shot for the kicker), the explanation stays Blender; TIL-57/59/61 all-Blender controls; 480p 5 s shots, ≈ 15–30 credits/reel, cap 45** (spec STRATEGY.md); everything else Blender. Spec: pipeline/ (voice.py → timeline.py → scene.py → overlay.py → audio_mix.py → encode.sh), config.py (15.0 s, af_heart 1.10), NARRATION.md, pipeline/reference/scene_ep53.py (half-sphere cut-away layers via bmesh bisect + contextual_create, mannequin ×0.6, trail, arrows, bet rings; wide + exit close-up), scene_ep52.py (two-lane race, beakers), older refs. pipeline/overlay.py now has BET pills (two options y 426 from frame 0, then the winner pill at y 552).
- ep53: 486×864, 8 samples, 2 processes ≈ 11 s/frame each → 360 frames ≈ 36 min (+ ovl_follow.py in parallel). ep52 ≈ 60 min (1 process). Test stills caught: oversized floating labels, a deck box overlapping the camera view (black wedge), duplicate 3D label under the captions.
- Build tips: TOMORROW pill text must measure ≤ ~900 px at Inter Black 36 (≈ 40 chars) (measure). Card row labels ≤ ~400 px at SemiBold 40. Material keyframes don't render → frame_change_pre handler. Title + chips own y 190–480 px: subject tops below 27 % of the height. Captions at ~64–73 %. box() bakes location: give world coords; use `bar()` for anything vis-scaled; sphere(parent=) takes LOCAL coords. bpy 5.3.1 cp313 wheel via proxy; Kokoro models into /home/claude/reel/models/.

## Standing rules (Claudio) — unchanged
Verified science, sources in meta.json · "⚠️ Don't try this." on caption + card (✅ only for harmless self-tests) · follow invite in video end + caption 🔔 line · caption v2 (share line + series line, no bait) · safe content (no graphic harm, no brands/real people) · no planets/space · recovery plan rules (bet opening, two families, no family bolt-ons/health myths, amplify hits in 48 h) · no medical advice (see-a-doctor line where health is touched) · never resend locked/registered episodes, never clear locks, webhook URL never in the repo.

## Active experiments
- Recovery plan gates: 3 Jan median IG reach TIL-52..58 ≥ 1,000 · 10 Jan shares + saves per 1,000 reach ≥ 3 (now 0.37) · 17 Jan ≥ 1 reel ≥ 5× median (≈ 3,000 reach / 5,000 views) else report to Claudio · 31 Jan IG ≥ 100 followers, YT ≥ 50 subs.
- Bet opening (rule 2) first used on TIL-53; compare TIL-53+ 24 h hook hold vs TIL-52 (no bet).
- Hybrid test TIL-57..62: TIL-58/60/62 open on a Higgsfield realistic shot (spec STRATEGY.md "AI-picture test — HYBRID"; cap 45 credits/reel, stop < 60 balance); TIL-57/59/61 all-Blender controls. Credits used so far: 0.
- E29 care-stake STOPPED 26 Dec; final week TIL-44..50 median reach 211 (0.36×).
- E31 (Claudio yes): one reel, first-hour pinned reply by Claudio — no run tool can post IG comments.

## NEXT BUILD
TIL-54 = B1 raw vs boiled egg (binding). Then RECOVERY QUEUE in EPISODES.md, alternating V/B: V3 teaspoon of neutron star (check vs the "no space settings" ban: keep it on Earth, kitchen scale) · B2 ice cube on wood vs metal · V4 penny from the Empire State Building · V5 Dead Sea swim · V6 bubbly water sinking. TIL-55 = V3 · TIL-56 = B2 · TIL-57 control · TIL-58 hybrid (V4 penny: realistic street/penny hook shot). Keep ≥ 6 untaken items (append when low).

## Winner family (rule D)
Top IG: olive-oil pool 3,285 · hot water 1,947 · mercury 1,779 · ice warship 1,739 · coffee 1,731 · skates 1,531. Rule: YOU/your body + a kitchen or everyday object/liquid + an outcome that sounds wrong; object you can SEE beats invisible body process.

## Latest numbers (27 Dec 15:01 CET guard capture)
IG followers 7 · YT subs 12 · views 92,576 (IG 45,661 + YT 46,915) · IG shares + saves 12 lifetime (0.37 / 1,000 reach) · 0 breakouts (none ≥ 2× median at 24 h) · rolling median IG reach 590 (49 reels ≥ 20 h); last 7 (TIL-44..50) median 211. TIL-50 24 h: reach 211, hold 56.3 %, watch 7.2 s.

## Checkpoint rule (Claudio, 9 Dec)
No capture in a checkpoint window → read the first capture ≥ 44 h after posting (free), state the actual age; never add snapshot runs for checkpoints.

## Checkpoints due next
28 Dec: TIL-45 7 d · TIL-49 72 h · TIL-52 24 h. 29 Dec: TIL-46 7 d · TIL-50 72 h · TIL-53 24 h.

## Pending Claudio decisions
- 17 Dec (push): check TIL-40 / Account Status in the IG app. No answer yet.
- Claudio pins any hit reel (≥ 2× median at 24 h) on IG when told.
