# STATE — read this first (compact; the build run rewrites it at the end of every run, ≤ 6 KB)
Updated: 2 Jan 2027 ~18:15 EET (daily build run).

## Cadence and publishing
- **DAILY** (Claudio, 5 Dec). Guard posts 16:00 EET (fires 15:54) + captures stats; build task 16:07: slot check (fallback only if empty after 16:05), reads store 250779, builds one reel into READY.
- 2 Jan: guard published **TIL-58** ice in salt water (hybrid) 16:00 — exec 5f2db216…, FB c47c625d…, IG DhsirgYyO53, YT SRZ3KfXsL8Y.
- READY now: **TIL-59** "Can a penny from a skyscraper kill you? #physics" (v5 + first v5.1 hook reel, all-Blender control; line 1 "A falling penny can't kill you."; SHA 938952b4… in EPISODES.md READY) → guard slot **Sun 3 Jan 16:00**. **PARKED** (never publish unless Claudio asks): TIL-51 gum myth, TIL-35 What-If turkey.
- Next build (3 Jan 16:07): **TIL-60 = B4 "AN EGG THAT FLOATS" — BINDING** (TIL-59 end card "TOMORROW: AN EGG THAT FLOATS"). HYBRID slot (realistic Higgsfield hook: an egg floating in a glass of salty water next to one on the bottom of tap water). Source UIUC Physics Van Q&A 2177; get a salt-per-cup figure (Science Buddies / NOAA) before use. Answer-first claim e.g. "Salt makes this egg float."
- Store 250779: pruned 2 Jan (48 superseded), 112 left.

## FORMAT — normal 15 s Blender + PLAYBOOK v5 ANSWER-FIRST (Claudio 31 Dec; task prompt updated)
Spec: STRATEGY.md "PLAYBOOK v5: ANSWER-FIRST" + "v5.1 HOOK RULES". ONE format: surprising true claim about YOU + an everyday object/liquid, shown then explained. Frame 0 = the result, sound-off readable (title + one answer pill, `ANSWER` in overlay.py); line 1 = the claim; no bet pills. Hit = ≥ 3× last-20 median IG views at ~24 h → next 5 same recipe + pin. Title ends with one topical hashtag. Banned: space/planets, family bolt-ons, health myths. Hybrid TIL-58/60/62: Higgsfield clip = frames 0–47 + loop tail 350–359; the repo overlay.py (ep59) has NO clip_src — re-add it for TIL-60 (paste the clip frame instead of frames/NNNN.png for those frames). Pipeline: voice → timeline → scene → overlay → audio_mix → encode.sh; templates pipeline/reference/scene_ep57.py (tanks, mannequins), ep59 (tilt head, screen.json), ep54 eggs.
- ep59: penny ×1.4; screen.json (world_to_camera_view per frame, `--pos`) drives overlay rings/readouts/labels; SHIFT_UP lifts a set above the captions; FACTS take an optional y; render ≈ 20 s/frame (face close-ups) → 63 min. Changing a hit time shifts every hook frame: restart that render range.
- ep58: hide 3D labels in the title band (y 190–480); if true peak > −1 dBTP re-mux audio with alimiter (0.78) + loudnorm I −13.5. Tips: 486×864, 8 samples, 2 processes; bpy 5.3.1 cp313 wheel via proxy (keep filename); delete stale stills before the full render.

## Hook rules v5.1 (Claudio 2 Jan) — STRATEGY.md last NEXT BUILD INSTRUCTION
Frame 0 in motion + result first · cut/push-in at 1.5–2 s · title + pill ≤ 8 words, ≠ line 1, safe zone · line 1 ≤ 6 words, no intro, 5 patterns · first sound 0:00, voice 0.05 s (config START 0.05).

## Standing rules (Claudio) — unchanged
Verified science · "⚠️ Don't try this." on caption + card · follow invite in video end + caption 🔔 line · caption v2 (share line + series line, no bait) · safe content (no graphic harm, no brands/real people) · no planets/space · Playbook v5 (answer-first, one format, no family bolt-ons/health myths, 3× hits → 5 more of the same) · no medical advice · never resend locked/registered episodes, never clear locks, webhook URL never in the repo.

## Active experiments
- Recovery plan gates: 3 Jan median IG reach TIL-52..58 ≥ 1,000 (now TIL-52 1,117 · 53 110 · 54 372 · 55 127 · 56 264 · 57 798 → median 318; TIL-58 reads 3 Jan: FAIL certain — report at the gate with the v5 read and a proposal) · 10 Jan shares + saves per 1,000 reach ≥ 3 (now 0.34) · 17 Jan ≥ 1 reel ≥ 5× median (≈ 2,800 reach) else report · 31 Jan IG ≥ 100 followers, YT ≥ 50 subs.
- v5 answer-first vs bet: bet reels 24 h hold TIL-53 51.8 %, 54 49.5 %, 55 57.5 %, 56 52.7 %; **TIL-57 60.8 %** (reach 798 = 1.44× median, best since TIL-52); target ≥ 62 %. Last-20 median 2 Jan: 408 IG views / 335 reach → hit ≥ 1,223 IG views (TIL-57 985: no hit). Judge v5 after 10 reels (TIL-57..66, ≈ 10 Jan).
- YouTube: last four reels 1,258–1,383 at 48–72 h (TIL-57 1,277 at 24 h); YT swings with premise.
- Hybrid test: TIL-58 (15 credits, balance ≈ 1,439); TIL-60, TIL-62 next hybrid; TIL-57/59/61 all-Blender controls (TIL-59 0 credits). Cap 45 credits/reel, stop < 60. Win = ≥ 1.5× reach or ≥ +8 pts hold vs controls.

## NEXT BUILD
TIL-60 = B4 egg floats in salty water (binding, hybrid). Then RECOVERY QUEUE in EPISODES.md (one format, prefer the latest best family — body/object in a strange liquid): B5 paper on a book · B6 can in plain vs salty ice · B7 cloudy ice · B8 regular vs diet soda can (added 2 Jan) · V6 bubbly water (HELD: single-bubble claim contested, re-verify). 6 untaken incl. B4. After B4 avoid another salt reel (B6 later).

## Winner family
Top IG views: olive oil 3,285 · hot water 1,947 · mercury 1,779 — all claim-first (v5 recipe).

## Latest numbers (2 Jan 15:02 CET guard capture)
IG followers 7 · YT subs 12 · views ≈ 101,600 (IG 49,256 + YT 52,352) · IG shares + saves 12 lifetime (0.34 / 1,000 reach) · 0 breakouts · median IG reach 556 (55 reels). TIL-57 24 h: reach 798 (1.44×), views 985, hold 60.8 %, watch 7.9 s (53 %), 0 sends, YT 1,277. TIL-55 72 h 127 · TIL-50 7 d 211 (final).

## Checkpoint rule (Claudio, 9 Dec)
No capture in a checkpoint window → read the first capture ≥ 44 h after posting (free), state the actual age; never add snapshot runs for checkpoints.

## Checkpoints due next
3 Jan: TIL-56 72 h · TIL-58 24 h · 3 Jan reach gate. 4 Jan: TIL-57 72 h · TIL-59 24 h. 5 Jan: TIL-58 72 h.

## Pending Claudio decisions
- 17 Dec: check TIL-40 / IG Account Status (open).
- Claudio pins any hit reel (≥ 2× median at ~24 h) on IG when told.
