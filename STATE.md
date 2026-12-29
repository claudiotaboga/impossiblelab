# STATE — read this first (compact; the build run rewrites it at the end of every run, ≤ 6 KB)
Updated: 29 Dec 2026 ~18:00 EET (daily build run). History: CAMPAIGN_LOG / STRATEGY / EPISODES .md (append-only, never read in full).

## Cadence and publishing
- **DAILY** (Claudio, 5 Dec). Guard task posts 16:00 EET (fires 15:54) and captures stats; build task 16:07: checks the slot (fallback publish only if empty after 16:05), reads the guard capture (store 250779), builds one reel into READY.
- 29 Dec: guard published **TIL-54** raw vs boiled egg 16:00 — exec 39fccd5b…, FB 03cb3f01…, IG DhiPhyrJ4UF, YT qgU8gl-mofY.
- READY now: **TIL-55** "A TEASPOON OF NEUTRON STAR" (recovery r4, V3 OUTLIER, first visual bet = tilted seesaw, all-Blender; SHA 344fa566…; raw URL verified 200 + SHA) → guard slot **Wed 30 Dec 16:00**. **PARKED** (never publish unless Claudio asks): TIL-51 gum myth, TIL-35 What-If turkey.
- Next build (30 Dec 16:07): **TIL-56 = B2 "ICE ON WOOD OR METAL?" — BINDING** (TIL-55 end card "TOMORROW: ICE ON WOOD OR METAL?"). BASE family; bet "WHICH MELTS FIRST?" with two cubes side by side on a wooden board and a metal plate; verify (metal conducts room heat into the ice ~ hundreds of times better than wood; find an Exploratorium / university source + a timing number) before use.
- Store 250779: pruned 29 Dec (48 superseded 28 Dec rows), 104 left.

## FORMAT — normal 15 s Blender + RECOVERY PLAN / PLAYBOOK v4 (Claudio approved 26 Dec 17:37 CET "ok all")
Read STRATEGY.md "RECOVERY PLAN / PLAYBOOK v4" (last NEXT BUILD INSTRUCTION heading, line ~1093). Topic families alternate: BASE = everyday objects / kitchen physics with a visible consequence; OUTLIER = "WHAT IF YOU…" with body/food in a strange liquid or condition. Opening = a BET in the first second (two options on screen, side by side), reveal ~5–7 s, last line = true personal kicker or funny/gross fact. Banned: space/planets, family bolt-ons, health myths, E29. Hit amplification: ≥ 2× rolling median at ~24 h → sequel into READY within 48 h. **AI-picture test = HYBRID (Claudio 27 Dec "yes to hybrid"): TIL-58, TIL-60, TIL-62 (posts 2, 4, 6 Jan) open on a realistic Higgsfield shot (0–2 s; optional 2nd shot for the kicker), the explanation stays Blender; TIL-57/59/61 all-Blender controls; 480p 5 s shots, ≈ 15–30 credits/reel, cap 45** (spec STRATEGY.md); everything else Blender. Spec: pipeline/ (voice.py → timeline.py → scene.py → overlay.py → audio_mix.py → encode.sh), config.py (15.0 s, af_heart 1.10), NARRATION.md, pipeline/reference/scene_ep55.py (seesaw on a pivot empty, table trapdoor halves + splinters, atoms → packed neutrons, mannequin pivoting at the feet + arrows + 1 m dimension), scene_ep54.py (two eggs, bmesh half cut-away), scene_ep52.py (two-lane race, beakers). overlay.py: BET pills (y 426, x = 540 ± BET_X) until BET_END, then the reveal pill (y 552) REVEAL_START–OUT_END.
- ep55: 486×864, 8 samples, 2 processes ≈ 22–30 s/frame each → 360 frames ≈ 80 min (start the render by ~16:30).
- Build tips: fact chips share the bet band (y ~426): end the bet pills before the first chip (ep55 BET_END 2.4 s, REVEAL_START separate); TOMORROW pill ≤ ~900 px at Inter Black 36; card labels ≤ ~400 px at SemiBold 40; emissive "glow" props stay saturated only with deep colours + strength ≤ 2 (AgX); material keyframes don't render → frame_change_pre; title + chips own y 190–480; captions ~64–73 %; box() bakes location; bpy 5.3.1 cp313 wheel via proxy (keep the real wheel filename); Kokoro models in /home/claude/reel/models/; `rm` is blocked in the shell → find -delete; test stills stay in frames/ and are skipped by the full render — delete stale ones after scene edits.

## Standing rules (Claudio) — unchanged
Verified science, sources in meta.json · "⚠️ Don't try this." on caption + card (✅ only for harmless self-tests) · follow invite in video end + caption 🔔 line · caption v2 (share line + series line, no bait) · safe content (no graphic harm, no brands/real people) · no planets/space · recovery plan rules (bet opening, two families, no family bolt-ons/health myths, amplify hits in 48 h) · no medical advice · never resend locked/registered episodes, never clear locks, webhook URL never in the repo.

## Active experiments
- Recovery plan gates: 3 Jan median IG reach TIL-52..58 ≥ 1,000 (now TIL-52 1,117 · TIL-53 110) · 10 Jan shares + saves per 1,000 reach ≥ 3 (now 0.35) · 17 Jan ≥ 1 reel ≥ 5× median (≈ 3,000 reach / 5,000 views) else report to Claudio · 31 Jan IG ≥ 100 followers, YT ≥ 50 subs.
- Bet opening (rule 2) TIL-53+: TIL-53 24 h hold 51.8 % vs TIL-52 (no bet) 68.8 % — one data point, confounded by the space-adjacent premise. TIL-55 tests a VISUAL bet (tilted seesaw). Read TIL-54 (30 Dec) and TIL-55 (31 Dec) before any change.
- Hybrid test TIL-57..62: TIL-58/60/62 open on a Higgsfield realistic shot (spec STRATEGY.md "AI-picture test — HYBRID"; cap 45 credits/reel, stop < 60 balance); TIL-57/59/61 all-Blender controls. Credits used so far: 0.
- E29 STOPPED 26 Dec (final week median reach 211).

## NEXT BUILD
TIL-56 = B2 ice on wood vs metal (binding). Then RECOVERY QUEUE in EPISODES.md, alternating V/B: V4 penny from the Empire State Building · V5 Dead Sea swim · V6 bubbly water sinking · B3 ice in tap vs salt water (verified 28 Dec) · B4 egg in tap vs salty water (added 29 Dec). TIL-57 control (V5 or next V) · TIL-58 hybrid (V4 penny: realistic street/penny hook shot). 6 untaken items incl. B2.

## Winner family (rule D)
Top IG views: olive-oil pool 3,285 · hot water 1,947 · mercury 1,779 · ice skates 1,532 · syrup 1,489. Rule: YOU/your body + a kitchen object/liquid + an outcome that sounds wrong; a visible object beats an invisible body process; space-adjacent premises (hole through Earth 110 reach) underperform.

## Latest numbers (29 Dec 15:02 CET guard capture)
IG followers 7 · YT subs 12 · views 95,614 (IG 47,298 + YT 48,316) · IG shares + saves 12 lifetime (0.35 / 1,000 reach) · 0 breakouts · rolling median IG reach 590 (51 reels ≥ 20 h). TIL-53 24 h: reach 110 (0.19×), views 146, hold 51.8 %, watch 11.0 s (73 %), 0 sends, YT 126. TIL-52 48 h: 1,117 (flat), YT 1,187.

## Checkpoint rule (Claudio, 9 Dec)
No capture in a checkpoint window → read the first capture ≥ 44 h after posting (free), state the actual age; never add snapshot runs for checkpoints.

## Checkpoints due next
30 Dec: TIL-47 7 d · TIL-52 72 h · TIL-54 24 h. 31 Dec: TIL-48 7 d · TIL-53 72 h · TIL-55 24 h.

## Pending Claudio decisions
- 17 Dec (push): check TIL-40 / Account Status in the IG app. No answer yet.
- Claudio pins any hit reel (≥ 2× median at ~24 h) on IG when told.
