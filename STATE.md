# STATE — read this first (compact; the build run rewrites it at the end of every run, ≤ 6 KB)
Updated: 27 Dec 2026 ~08:30 EET (interactive: recovery plan approved 26 Dec; hybrid AI test 27 Dec). History: CAMPAIGN_LOG / STRATEGY / EPISODES .md (append-only, never read in full).

## Cadence and publishing
- **DAILY** (Claudio, 5 Dec). Guard task posts 16:00 EET (fires 15:54) and captures stats; build task 16:07: checks the slot (fallback publish only if empty after 16:05), reads the guard capture (store 250779), builds one reel into READY.
- 26 Dec: guard published **TIL-50** sugar 16:00 — exec b27a25e6…, FB 9a81d9e5…, IG DhahHy1IOMK, YT 3OJWA8t8qnw.
- READY now: **TIL-52** "WHAT IF YOU SWAM IN SYRUP?" (recovery plan r1, V1; SHA 20905a85…; raw URL verified 200 + SHA) → guard slot **Sun 27 Dec 16:00**. **PARKED** (never publish unless Claudio asks): TIL-51 gum myth (pulled 26 Dec), TIL-35 What-If turkey.
- Next build (27 Dec 16:07): **TIL-53 = V2 "WHAT IF YOU JUMPED INTO A HOLE THROUGH THE EARTH?" — BINDING** (TIL-52 end card "TOMORROW: FALL THROUGH THE EARTH"). Verify Klotz 2015 Am J Phys (≈ 38 min with real density; ≈ 42 min uniform), speed at centre; air drag caveat. Open on a BET (rule 2 of the recovery plan). Note: cleoabram did this topic 4 Dec (597 k, 1.4×) — make ours visually different (you + a dropped ball control).
- Store 250779: pruned 26 Dec 16:12 (48 superseded 25 Dec rows), 98 left.

## FORMAT — normal 15 s Blender + RECOVERY PLAN / PLAYBOOK v4 (Claudio approved 26 Dec 17:37 CET "ok all")
Read STRATEGY.md "RECOVERY PLAN / PLAYBOOK v4" (last NEXT BUILD INSTRUCTION). Topic families alternate: BASE = everyday objects / kitchen physics with a visible consequence; OUTLIER = "WHAT IF YOU…" with body/food in a strange liquid or condition. Opening = a BET in the first second (two options on screen, side by side), reveal ~5–7 s, last line = true personal kicker or funny/gross fact. Banned: space/planets, family bolt-ons, health myths, E29. Hit amplification: ≥ 2× rolling median at ~24 h → sequel into READY within 48 h. **AI-picture test = HYBRID (Claudio 27 Dec "yes to hybrid"): TIL-58, TIL-60, TIL-62 (posts 2, 4, 6 Jan) open on a realistic Higgsfield shot (0–2 s; optional 2nd shot for the kicker), the explanation stays Blender; TIL-57/59/61 all-Blender controls; 480p 5 s shots, ≈ 15–30 credits/reel, cap 45** (spec STRATEGY.md); everything else Blender. Spec: pipeline/ (voice.py → timeline.py → scene.py → overlay.py → audio_mix.py → encode.sh), config.py (15.0 s, af_heart 1.10), NARRATION.md, pipeline/reference/scene_ep52.py (two-lane race set, beakers, sacks + splashes, DRAG/PUSH arrows, standing swimmer with goo strands; set offsets x 0/200/300/400; cam_for() per mode), older refs scene_ep51/50/32.
- ep52: 486×864, 8 samples, 1 process ≈ 10 s/frame → 360 frames ≈ 60 min. Test stills caught: oversized floating labels, a deck box overlapping the camera view (black wedge), duplicate 3D label under the captions.
- Build tips: TOMORROW pill text must measure ≤ ~900 px at Inter Black 36 (≈ 40 chars) (measure). Card row labels ≤ ~400 px at SemiBold 40. Material keyframes don't render → frame_change_pre handler. Title + chips own y 190–480 px: subject tops below 27 % of the height. Captions at ~64–73 %. box() bakes location: give world coords; use `bar()` for anything vis-scaled; sphere(parent=) takes LOCAL coords. bpy 5.3.1 cp313 wheel via proxy; Kokoro models into /home/claude/reel/models/.

## Standing rules (Claudio) — unchanged
Verified science, sources in meta.json · "⚠️ Don't try this." on caption + card (✅ only for harmless self-tests) · follow invite in video end + caption 🔔 line · caption v2 (share line + series line, no bait) · safe content (no graphic harm, no brands/real people) · no planets/space · recovery plan rules (bet opening, two families, no family bolt-ons/health myths, amplify hits in 48 h) · no medical advice (see-a-doctor line where health is touched) · never resend locked/registered episodes, never clear locks, webhook URL never in the repo.

## Active experiments
- E29 care-stake STOPPED 26 Dec (reach gate failed, median ≈ 323; Claudio's recovery decision). 27 Dec weekly check: report the plan's start, do not reopen the pivot.
- Recovery plan gates: 3 Jan median IG reach TIL-52..58 ≥ 1,000 · 10 Jan shares + saves per 1,000 reach ≥ 3 (now ≈ 0.4) · 17 Jan ≥ 1 reel ≥ 5× median (≈ 5,000 views) else report to Claudio (pause or move budget) · 31 Jan IG ≥ 100 followers, YT ≥ 50 subs.
- Hybrid test TIL-57..62 (see FORMAT); record Higgsfield credits per reel; win = ≥ 1.5× reach or ≥ +8 pts hook hold vs controls.
- E31 (Claudio yes): one reel, first-hour pinned reply by Claudio — no run tool can post IG comments.

## NEXT BUILD
TIL-53 = V2 hole through the Earth (binding). Then the RECOVERY QUEUE in EPISODES.md, alternating V/B: B1 raw vs boiled egg spin · V3 teaspoon of neutron star · B2 ice cube on wood vs metal · V4 penny from the Empire State Building · V5 Dead Sea swim · V6 bubbly water sinking (verify each). Constants: Standing rules + bet opening + follow invite.

## Winner family (rule D)
Top IG: olive-oil pool 3,285 · hot water 1,947 · mercury 1,779 · ice warship 1,739 · coffee 1,731 · skates 1,531. Rule: YOU/your body + a kitchen or everyday object/liquid + an outcome that sounds wrong; object you can SEE beats invisible body process.

## Latest numbers (26 Dec 15:39 CET)
IG followers 7 · YT subs 12 · views 91,978 (IG 45,507 + YT 46,471) · IG shares 5 / saves 9 lifetime · 0 breakouts · median IG reach 48 reels 599; ceiling: 19 reels at 1,000–1,249, 2 above. Eras: what-if 555 · everyday physics 1,066 · family myths 370.

## Checkpoint rule (Claudio, 9 Dec)
No capture in a checkpoint window → read the first capture ≥ 44 h after posting (free), state the actual age; never add snapshot runs for checkpoints. 

## Checkpoints due next
27 Dec: TIL-44 7 d · TIL-48 72 h · TIL-50 24 h (+ weekly check / pivot gate). 28 Dec: TIL-45 7 d · TIL-49 72 h · TIL-51 24 h.

## Pending Claudio decisions
- 17 Dec (push): check TIL-40 / Account Status in the IG app. No answer yet.
- Pivot settled 26 Dec (recovery plan approved). Claudio pins any hit reel on IG when told.
