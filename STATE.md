# STATE — read this first (compact; the build run rewrites it at the end of every run, ≤ 6 KB)
Updated: 1 Jan 2027 ~18:30 EET (daily build run). History: CAMPAIGN_LOG / STRATEGY / EPISODES .md (append-only).

## Cadence and publishing
- **DAILY** (Claudio, 5 Dec). Guard task posts 16:00 EET (fires 15:54) and captures stats; build task 16:07: checks the slot (fallback publish only if empty after 16:05), reads the guard capture (store 250779), builds one reel into READY.
- 1 Jan: guard published **TIL-57** Dead Sea 16:00 — exec 6938d3e2…, FB 9d9510f7…, IG Dhp95ACyx1l, YT tioFSYwBz4o.
- READY now: **TIL-58** "WHAT IF YOU PUT ICE IN SALT WATER?" (v5 answer-first, first HYBRID reel: realistic Higgsfield hook; line 1 "Salty water melts ice slower."; SHA 72f39d91… in EPISODES.md READY) → guard slot **Sat 2 Jan 16:00**. **PARKED** (never publish unless Claudio asks): TIL-51 gum myth, TIL-35 What-If turkey.
- Next build (2 Jan 16:07): **TIL-59 = V4 "A PENNY FROM A SKYSCRAPER" — BINDING** (TIL-58 end card "TOMORROW: A PENNY FROM A SKYSCRAPER"). All-Blender hybrid CONTROL. Answer-first claim e.g. "A falling penny can't kill you." Sources located 1 Jan: Scientific American, LiveScience 18832 (Bloomfield, Virginia Tech wind tunnel) — verify numbers.
- Store 250779: pruned 1 Jan, 110 left.

## FORMAT — normal 15 s Blender + PLAYBOOK v5 ANSWER-FIRST (Claudio 31 Dec; task prompt updated)
Spec: STRATEGY.md "PLAYBOOK v5: ANSWER-FIRST" (last NEXT BUILD INSTRUCTION; replaces v4 rules 1, 2, 4). ONE format: a surprising true claim about YOU + an everyday object/liquid, shown then explained. Frame 0 = the result, readable sound-off (title + one answer pill); line 1 = the answer as a claim; NO bet pills. Hit = ≥ 3× median IG views of last 20 at ~24 h → next 5 reels same recipe + pin. Judge v5 after 10 reels (≈ 10 Jan). Title ends with one topical hashtag. Banned: space/planets, family bolt-ons, health myths. Hybrid: TIL-58/60/62 (TIL-58 built: clip frames 0–47 + loop tail 350–359 via overlay.py clip_src; Blender renders 48–349 only). Spec: pipeline/ (voice.py → timeline.py → scene.py → overlay.py → audio_mix.py → encode.sh), config.py (15.0 s, af_heart 1.10), NARRATION.md, pipeline/reference/scene_ep57.py (two tall cut-away tanks with upright floating mannequins, salt-cube glasses, balance with bottles), ep56 ice cubes/boards, ep55 seesaw, ep54 eggs. overlay.py: set BET_END = 0 (no bet pills); the answer pill (y 440) shows REVEAL_START (−1 = from frame 0) to OUT_END.
- ep57: 486×864, 8 samples, 2 processes; tank frames ≈ 21 s, bench sets ≈ 5 s → 360 frames ≈ 58 min. Reveal pill moved to y 440 when 3D set labels sit at ~y 550–600.
- ep58: 3D labels above objects land in the title band (y 190–480) in close-ups → hide them there or use overlay chips; first encode hit −0.4 dBTP → re-mux audio with alimiter (limit 0.78, loudnorm I −13.5) → −14.2 LUFS / −2.0 dBTP.
- Build tips: title + chips + answer pill own y 190–480; captions ~64–73 %; bpy 5.3.1 cp313 wheel via proxy; keep the wheel filename; find -delete stale stills before the full render; a container restart kills nohup renders — re-launch, existing frames are skipped.

## Hook rules v5.1 (Claudio 2 Jan) — STRATEGY.md last NEXT BUILD INSTRUCTION
Frame 0 in motion + result first · cut/push-in at 1.5–2 s · title + pill ≤ 8 words, ≠ line 1, safe zone · line 1 ≤ 6 words, no intro, 5 patterns · first sound 0:00, voice 0.05 s (config START 0.05).

## Standing rules (Claudio) — unchanged
Verified science, sources in meta.json · "⚠️ Don't try this." on caption + card · follow invite in video end + caption 🔔 line · caption v2 (share line + series line, no bait) · safe content (no graphic harm, no brands/real people) · no planets/space · Playbook v5 (answer-first, one format, no family bolt-ons/health myths, 3× hits → 5 more of the same) · no medical advice · never resend locked/registered episodes, never clear locks, webhook URL never in the repo.

## Active experiments
- Recovery plan gates: 3 Jan median IG reach TIL-52..58 ≥ 1,000 (now TIL-52 1,117 · 53 110 · 54 372 · 55 126 · 56 264 → median 264: FAIL expected — report at the gate with the v5 read and a proposal) · 10 Jan shares + saves per 1,000 reach ≥ 3 (now 0.35) · 17 Jan ≥ 1 reel ≥ 5× median (≈ 2,700 reach) else report · 31 Jan IG ≥ 100 followers, YT ≥ 50 subs.
- v5 answer-first vs bet: bet reels 24 h hold TIL-53 51.8 %, 54 49.5 %, 55 57.5 %, 56 52.7 %; target TIL-57+ ≥ 62 % (TIL-57 reads 2 Jan, TIL-58 3 Jan). Last-20 median 1 Jan: 408 IG views / 335 reach → hit ≥ 1,223 IG views. Judge v5 after 10 reels (TIL-57..66, ≈ 10 Jan).
- YouTube: BASE kitchen reels run 3–5× IG (TIL-56 YT 1,334 vs IG 335); YT swings with premise, not title form.
- Hybrid test: TIL-58 built (15 credits, balance ≈ 1,439); TIL-60, TIL-62 next hybrid; TIL-57/59/61 all-Blender controls. Cap 45 credits/reel, stop < 60. Win = ≥ 1.5× reach or ≥ +8 pts hold vs controls.

## NEXT BUILD
TIL-59 = V4 penny from a skyscraper (binding, all-Blender control). Then RECOVERY QUEUE in EPISODES.md (one format, prefer the latest hit's family): B4 egg in tap vs salty water · V6 bubbly water · B5 paper on a book · B6 can in plain vs salty ice · B7 cloudy ice (added 1 Jan). 6 untaken incl. V4. Avoid 3 salt-water reels in a row (B4/B6 after a break).

## Winner family
Top IG views: olive oil 3,285 · hot water 1,947 · mercury 1,779 — all claim-first (v5 recipe).

## Latest numbers (1 Jan 15:02 CET guard capture)
IG followers 7 · YT subs 12 · views ≈ 99,100 (IG 48,271 + YT 50,868) · IG shares + saves 12 lifetime (0.35 / 1,000 reach) · 0 breakouts · median IG reach 539 (54 reels). TIL-56 24 h: reach 264 (0.49×), views 335, hold 52.7 %, watch 8.0 s (53 %), 0 sends, YT 1,334. TIL-54 73 h 372 · TIL-49 7 d 116.

## Checkpoint rule (Claudio, 9 Dec)
No capture in a checkpoint window → read the first capture ≥ 44 h after posting (free), state the actual age; never add snapshot runs for checkpoints.

## Checkpoints due next
2 Jan: TIL-50 7 d · TIL-55 72 h · TIL-57 24 h. 3 Jan: TIL-56 72 h · TIL-58 24 h · 3 Jan reach gate.

## Pending Claudio decisions
- 17 Dec: check TIL-40 / IG Account Status (no answer yet).
- Claudio pins any hit reel (≥ 2× median at ~24 h) on IG when told.
