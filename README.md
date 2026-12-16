# The Impossible Lab

Absurd premises, real science. Short vertical reels (Instagram Reels / YouTube Shorts) produced by a fully scripted pipeline.

## Episodes

| # | Episode | Video | Length |
|---|---|---|---|
| 01 | What if you biked through a lake of whisky? | [video.mp4](episodes/01-whisky-bike/video.mp4) | 15 s |

Each episode folder holds:
- `video.mp4`: final 1080×1920 H.264/AAC reel, −14 LUFS
- `meta.json`: caption, title and QA data; this is the payload the publishing webhook expects
- `narration.json`: the voice lines and their measured lengths

## Pipeline (`pipeline/`)

1. **`voice.py`**: records the narration with Kokoro (offline TTS, voice `af_heart`, speed 1.10) and logs each line's real length.
2. **`timeline.py`**: places the lines on a 15 s timeline and computes word-by-word caption timings.
3. **`scene.py`**: builds the scene in Blender from primitives, animates it frame by frame, renders with Cycles on CPU at 540×960.
4. **`overlay.py`**: Pillow upscales to 1080×1920 and adds the series tag, title, captions, fact chips, footer and "THE REAL SCIENCE" card.
5. **`audio_mix.py`**: mixes narration, an original procedural music bed and synthesized sound effects.
6. **Encode**: ffmpeg, H.264 CRF 18, two-pass loudnorm to −14 LUFS, exactly 15 s.

The scripts currently use absolute paths from the build machine (`/home/claude/reel`); adjust them before running elsewhere.

## Publishing

Finished episodes are published by a Make scenario triggered by a webhook. The scenario receives `meta.json` with a public `video_url` pointing at this repo's raw file and posts it as an Instagram Reel and a YouTube Short.

```bash
TIL_WEBHOOK_URL=<make webhook url> pipeline/publish.sh episodes/01-whisky-bike
```

The scenario only publishes payloads with `status: ready`, `qa_passed: true`, 1080×1920 and an `episode_id` matching `TIL-…`, and a data-store lock ensures each episode is published once.

## Build-environment notes
- In the cloud sandbox, `pip install bpy` can crawl at ~60 KB/s (direct route to files.pythonhosted.org). Fetch the wheel through the proxy instead, then install it locally:
  `curl -sS --noproxy "" -x "$HTTPS_PROXY" -o bpy.whl <wheel url from https://pypi.org/pypi/bpy/json>` → `pip install --break-system-packages ./bpy.whl kokoro-onnx soundfile`.
- `scene.py` accepts a comma list of frames for test stills: `python3 scene.py 12,58,110 --force`; a single number renders one frame (before episode 04 it silently rendered everything).
- Never `pkill -f scene.py` from a shell whose own command line contains `scene.py`: it kills that shell. Use the PID instead.
- Keep the actor out of the top ~520 px (title + chips) in wide shots: frame the target so the subject sits at 35–60 % of the height.
- `audio_mix.py` drops the music on the second-to-last line (the twist setup), so it works for 6- or 7-line scripts.
- `bpy.ops.mesh.primitive_torus_add` silently caps `major_radius` at 10 km (episode 06's 12 km ring came out 2 km short of the runner). For big rings build the mesh directly (see `annulus()` in `pipeline/reference/scene_ep06.py`) and check that the geometry passes where the science says it does.
- `show()`-style visibility helpers that keyframe `scale` overwrite any non-unit object scale: apply the scale first (`bpy.ops.object.transform_apply(scale=True)`) on boxes sized via `scale`.
- `encode.sh` now uses `-maxrate 3.5M -bufsize 3M`: with 4M/4M a busy shot (17,000 moving figures in ep. 06) hit 5.1 Mbps in one 1-s window, above Instagram's 5 Mbps cap.
- Text objects in Blender (shot clock, labels) can be animated per frame with a `bpy.app.handlers.frame_change_pre` handler that sets `data.body` (see `pipeline/reference/scene_ep07.py`); it runs on every `frame_set` before the render.
- Labels that extend sideways (e.g. gauge marks) crop at the frame edge in follow-cams: show them only in the shots where they fit (episode 07 hides them per segment with scale keyframes).
- See-through liquids (episode 09): a Transparent BSDF tinted with the liquid colour, mixed with a glossy Principled by facing ratio, on a box with `visible_shadow = False`. No refraction noise at 8 samples, people inside stay lit, and in-scene labels stay readable through it. Put labels that sit above a glossy surface on `visible_glossy = False`, or they mirror in the liquid.
- A full render at 486×864 / 8 samples runs ~5 frames/min on the 2-core sandbox (~65 min for 360 frames); overlaying finished frames at `nice -n 19` while the render runs saves ~10 min at the end.
- Emissive "glow" materials under AgX Punchy wash out to pink/white above ~3–4 strength; for a saturated red warning glow keep the base colour deep red and the emission strength ≤ 3 (episode 10 shins). Animate it per frame by keyframing the Principled `Emission Strength` input's `default_value`.
- Big counts (episode 10's 1,000 blocks) are fastest as one bmesh per layer (`grid_mesh()` in `pipeline/reference/scene_ep10.py`); reveal layers with scale keyframes.
- E7 series teaser (episode 11): `overlay.py` has `NEXT` / `NEXT_START` in the per-episode block; the amber "TOMORROW: …" pill sits at y = 1390 px under THE REAL SCIENCE card (clear of Instagram's bottom UI). Keep it ≤ ~800 px wide at 50 px Inter Black.
- Captions: a narration line with two sentences now shows only the current sentence once the second one starts (max 2 caption rows; a 3-row caption covered in-scene labels in episode 11).
- "Missing" items (episode 11's ghost molecules) read well as small spheres with a WIREFRAME modifier (thickness ~0.008) on a white emissive material; transparent glass versions were invisible at 8 samples.
- Hidden objects keyframed by scale must collapse on all three axes: a box with only z → 0.0001 still renders as a visible flat line (episode 11 gauge).
- Publishing at 16:00: never put the wait-until-16:00 loop and the webhook send in one shell call (the tool's 2-min timeout killed it at 15:59:58 on 16 Nov and TIL-10 went out 2 h 52 min late). Sleep in separate calls until ~15:59:30, then run `publish.sh` in its own call; check the lock store before any resend.
- Thermometer/gauge text that must stay inside a portrait frame: put the right-hand value on the inner side of its tube (`align="RIGHT"`), and hide tall props (tubes, bulbs, signs) outside their own shots or they sit on top of the subject in close-ups (episode 12).
- `overlay.py` shrinks the E7 `NEXT` pill font (50 → ≥ 36 px) until the text is ≤ 820 px wide, so longer teasers ("TOMORROW: YOUR WEIGHT ON JUPITER") still fit.
- Parallel/partial re-renders (episode 14): `scene.py` skips frames that already exist, so a second process on a frame range (`python3 scene.py 209 258`) renders those with the latest scene while the main render runs, and the main render skips them; use `--force` only for ranges already rendered with the old scene. Two processes on the 2-core sandbox give ~8–9 frames/min in total (a 360-frame reel in ~40 min).
- Cracks on a curved prop (episode 14): thin `cyl_between` segments through points projected onto the sphere surface (`C0 + R * (sin pol sin phi, −sin pol cos phi, cos pol)`), parented to the prop and shown with `vis()` at the impact frame; shards = small ico-spheres on ballistic paths recomputed from the latest impact time, so repeated strikes reuse one set.
- Keep a spoon/tool's rest height below in-scene labels: in episode 14's first cut a lifted spoon covered "−18 °C" for ~1 s; check stills at the lift/bounce peaks, not only at the impact.
- Cut/halved food (episode 16 boiled egg): UV sphere → edit mode → `bpy.ops.mesh.bisect(plane_no=(0,0,1), clear_outer=True, use_fill=True)` gives a half with a filled cut face; a yolk sphere centred on the cut face reads as the yolk dome. "Runny" = keyframe the parent's xy up / z down with a decaying wobble; "sets" = keyframe the yolk's Principled Base Color + Roughness (glossy orange → matte pale yellow).
- Labels that belong to a later beat of the same set (episode 16 thermometer marks vs the air-pressure label) must be hidden with `vis()` during the earlier beat, or they stack into a cluttered block under the fact chip; check a still from every beat of a shared set.
- `S.view_settings.exposure = -0.6` tames AgX Punchy wash-out on bright kitchen sets (white counter + light walls).
- `pipeline/ovl_follow.py` (episode 17): run it with `nohup nice -n 19 python3 ovl_follow.py &` right after starting the full render; it composites each frame as soon as the next one exists, so the overlay is finished when the render ends (saves ~10 min).
- Two cooking vessels side by side at 16 mm (episode 17 hook): point the pan handles to the back (+y) or they collide/crowd the frame; reserve the side-by-side for the hook and return to it for the twist beat.
- Hidden-by-transform trap (episode 18): in this bpy build `box()`'s `transform_apply(scale=True)` also bakes the creation location into the mesh, so setting `.location` afterwards doubles the offset (the Moon table floated 0.25 m above its legs). Pass the final location to `box()` instead of moving it later.
- Boiling / freezing liquids (episode 18 `vessel()`): bubbles = small emissive spheres cycling bottom → surface inside a see-through water column; surface drops + steam puffs above; ice = a disc that grows radially at the freeze time (hook version 6× thicker so it reads at phone size). A boil level that ramps up at the start time and down at the freeze time drives all of them, so a cascade is just a list of start/freeze times.
- Two SUN lights in different sets: keyframe each one's `energy` so only the current set's sun is on (episode 18 crater sun at 6° elevation for long rim shadows).
- Background labels behind THE REAL SCIENCE card can peek out at its edges: hide wide in-scene labels after the card starts (episode 18 "BOILS + FREEZES").
- Swelling sealed objects (episode 19 balloon on Mars): grow a balloon from its knot (sphere scaled z 1.15, centre = knot + R·1.15) so the string keeps a fixed length; inflation that happens along the camera axis is invisible, so a front-facing prop (snack bag) must also grow in x/z. A cube with a SUBSURF modifier (levels 3) reads as a pillow-shaped bag; keep its crimps keyed to the bag's top/bottom.
- Labels placed beside the subject in a medium shot get cut at the frame edge when the next shot is a close-up: hide them at the cut (episode 19 "NEEDS ×100+" peeked in at the left edge until fixed).
- A two-process render of episode 19 (simple primitives) ran at ~9 frames/min (≈40 min for 360); `ovl_follow.py` at `nice 19` fell far behind both renders — run `overlay.py` in two halves after the render instead when the renders saturate both cores.
- Spherical flames / fog clouds (episode 20 candle in space): `shell_mat()` in `pipeline/reference/scene_ep20.py` = Emission mixed with Transparent by Layer Weight *Facing* (^0.6), so the rim glows and the centre stays see-through — reads as a diffusion-flame ball at 8 samples. Keep its emission ≤ 6 under AgX Punchy; key the Emission node's colour for yellow → blue.
- Episode 20 (simple primitives, two processes) rendered at ~9 frames/min; `overlay.py` in two halves + `audio_mix.py` in parallel took < 2 min after the render.
- Readable in-scene labels from a raised 3/4 camera (episode 21): give each label a `TRACK_TO` constraint to the camera (`track_axis="TRACK_Z"`, `up_axis="UP_Y"`, rotation reset to 0) and parent a dark plane (≈ chars × size × 0.72 wide, size × 1.35 tall, local z −0.012) behind it. Emissive red/green text alone washed out to pink/mint on the light kitchen set.
- `vis(o, on, f)` keyframes `scale` to (1,1,1): for boxes sized via `scale` without `transform_apply` (`ubox()` in `scene_ep21.py`) pass `base=<size>`, or the box pops up as a 1 m cube (ep. 21 first stills: the 75 cm bar and the kitchen scales filled the frame).
- Falling flat objects (ep. 21 toast): `drop_pose()` in `scene_ep21.py` = slide 22 % of the time, then parabolic z with a linear turn to the target angle; a follow-cam (target = object z − 0.15, min 0.22) keeps a 3 m drop readable at phone size. Animated table height = top box + unit-height leg cylinders scaled in z per frame.
- Episode 21 (2 processes, simple primitives, 486×864/8 spp) rendered at ~12 frames/min (≈ 30 min for 360).
- `encode.sh` loudnorm target is now `TP=-2.0` (was −1.5): episode 22 measured −0.9 dBFS true peak with −1.5 (QA needs ≤ −1); −2.0 gave −1.3 dBFS at −14.1 LUFS.
- Balance scale (episode 22 `pan_pos()` in `scene_ep22.py`): with the beam rotated by `rotation_euler.y = −a`, the left end is `PIV + (−ARM·cos a, 0, −ARM·sin a)`; the first cut had the pans hanging opposite to the beam tilt — check a still at the hook's maximum tilt.
- Small emissive "bacteria" beads inside a see-through glass jar washed out to mint at emission 2.2; a deep base colour with emission ≈ 0.7 and the glass `liquid()` mix factor 0 keep them saturated green.
- Episode 22 (≈ 240 small spheres + 68 discs, 2 processes) rendered at only ~5 frames/min (≈ 70 min for 360) — budget more time for scenes with many small objects; partial re-renders of fixed ranges (`scene.py a b --force`) + `overlay.py a b` + re-encode took ~7 min.
- Giant subject + tiny person (episode 23 ship): a straight hull wall seen from the quay reads as "a wall". Put the action at the stern corner (transom at ship-local x = 0) and shoot from above the quay toward the open water: water, red boot-top stripe and transom make the ship readable at t = 0 while the person stays at 45–55 % of the frame height. A time-lapse is told by an in-scene timer + two paint marks (fixed START on the quay, moving mark on the hull).
- Camera-facing label plates (`nch × size × 0.72`) run off the frame edge when the label sits beside the subject in a 22 mm shot; the text stays inside but keep `nch` honest (count of characters) to avoid oversized plates.
- Episode 23 (≈ 160 small boxes, big planes, 2 processes) rendered at ~9 frames/min overall.
- EXPLORE reels (episode 24): `overlay.py` `EP_NUM = None` drops the "#NN" from the tag ("THE IMPOSSIBLE LAB" only, Playbook v3 rule 1). Captions are capped at 2 rows (`rows[-2:]`): a 10-word line wrapped to 3 rows and touched the FOLLOW pill at 1478 px.
- `cyl_between(..., caps=True)` creates the cap spheres as separate objects; when the cylinder is hidden by `vis()` (scale keyframes) the caps stay visible unless they share a parent that is hidden. For reveal-by-segment lines (episode 24 current paths) use `caps=False`.
- Clouds seen from below render black at night/dusk (no light reaches the underside): give the cloud noise material a little emission from its own colour ramp (episode 24: strength 0.35).
- Lightning (episode 24): flash only on real return strokes (point light ≈ 4,500 W + world ×3.5 for 0.2–0.3 s), but keep the bolt on screen for the whole explanation beat — a first cut that only showed it during the strokes left 1.3 s of empty sky under "Lightning just hit your car". An arc light above ~300 W at 0.3 m washes the wheel to white.
- Episode 24 (car + bolt, ~150 objects, 2 processes) rendered at ~11 frames/min (≈ 33 min for 360).
- Aquarium front glass (episode 25): the shared `liquid()` glass material veiled every close-up shot through the pane in a white haze (gloss of the fill light). Use `pane_mat()` in `pipeline/reference/scene_ep25.py` — Transparent mixed with Glossy by Layer Weight *Facing*^4 × 0.35 — so the pane reflects only at grazing angles. Shoot close-ups through the front pane, not through a side pane at a grazing angle.
- Camera-locked infographic (episode 25 blink board): parent planes/text to the camera at local z −0.5 (rotation 0); they follow the TRACK_TO-evaluated camera and stay readable while the scene moves behind them.
- `scene.py` honours `HIDE=name1,name2` (objects whose name starts with these are excluded from the render) — quick A/B to find which object causes an artefact.
- Episode 25 (tank + water + many thin crack cylinders, 2 processes) rendered at ~7 frames/min (≈ 50 min for 360).
- Live on-screen stopwatch (episode 26): a camera-parented `HUD` empty at local z −0.5 holding text + plate in "half-frame-height units", scaled per frame by `vis(HUD, on, f, base=(6/lens,)*3)` so it keeps its screen position across lens changes; the digits come from a `frame_change_pre` handler reading a per-frame dict. A single `sim(t)` (reel time → simulated time) drives real-time, slow-motion, freeze and resume segments from one physics function.
- `overlay.py` `DISC_COLOR` (per-episode block): green (110, 225, 120) for the E24 "Safe to try" card line; red (255, 120, 90) remains the default for "Don't try this.".
- Episode 26 (simple room + hands + small props, 2 processes) rendered at ~7 frames/min (≈ 50 min for 360).
- Floating models in a glass tank (episode 27 ice warship): a dark noise floor + back panel inside the tank (`tankfloor`/`tankback` in `scene_ep27.py`) and `liquid()` water with a deep teal tint (0.30, 0.62, 0.72), gloss colour dark and mix 0 make pale ice read against the water; the first cut (pale tint + 0.05 gloss mix) washed the whole tank to white.
- Portrait framing of a long horizontal model: a steep ≈ 50° camera at 24 mm, ≈ 1 m away, fits ≈ 0.55 m of width; a lower 3/4 view at the same lens cropped both the ship and the POV hand. For E22, route the forearm toward the camera (low y, mid z) so it enters from the bottom edge, not the side.
- Colour change of one prop over time (episode 27 ice → pykrete): a `ShaderNodeMix` (RGBA) between a flat colour and a noise ramp, with its `Factor` input keyed per frame (`inputs["Factor"].keyframe_insert("default_value", frame=f)`).
- Camera-facing labels above a deck with tall props: keep them ≥ 0.10 m above the props or the props cut the plate (episode 27 L7 label re-rendered for 51 frames, ~6 min with 2 processes).
- Episode 27 (two sets, ~200 small objects, 2 processes) rendered at ~7 frames/min (≈ 50 min for 360).
- Slope scenes (episode 28 avalanche): work in slope coordinates `P(u, v, h)` (u across, v up the fall line, h normal) and build every slab/snowpack piece with `slope_box()` (box at the origin, then rotation + location) — no transform_apply offset trap. Hide a slab's toe step by making it a raised 0.8 m layer with red crack cylinders on crown + flanks.
- Chase cam (episode 28): camera rides the subject (`base + P(1.2, −12, 1.7)`, target `base + P(0, 30, 4.5)`, 24 mm); a higher camera looking down put the pursuer behind the HUD. Large powder spheres (r up to ~6 m) swallowed the runner and, in a replay, the camera itself — slow the sim (12 % speed after `T_SLOW`) so the front stays ≥ 9 m behind, and slow the replay rate so the front stops short of the camera.
- Episode 28 (slope + 24 blocks + 26 powder spheres + 60 cones, 2 processes) rendered at ~6–7 frames/min (≈ 55 min for 360); chase frames ≈ 20 s each.
- Episode 29 (see-through bust + hummingbird): a body that must read as glass but stay invisible over a glowing heart = Transparent mixed with an Emission rim by Layer Weight Facing^2.5 × 0.75 (`body_mat` in `scene_ep29.py`). A heart faster than 12 Hz (1,200/min) can't be animated at 24 fps — strobe its scale/emission on alternate frames. Hummingbird wings: pivot at the shoulder, wing along +z, swing ±45° around y on alternate frames plus a translucent fan; a wing along ±y pointed straight at the camera in side views.
- Episode 29 (transparent bust + ~120 small objects, 2 processes) rendered at only ~5 frames/min (≈ 75 min for 360) — transparent bodies + many sparks/frost are slow; start the render early.
- Episode 30 (kitchen + street sets, mannequins, torus wavefronts): a second set placed at x = 40 must not use planes wider than 2 × 40 m — an 80 m road plane centred at x = 40 reached x = 0 and painted the kitchen floor black. Rendered at ~12 frames/min with 2 processes (≈ 30 min for 360). Expanding sound fronts = a torus (major radius 1) scaled per frame by `vis(..., base=(r, r, 1))`.
- Episode 31 (microwave plate vs mug, thermal cut-away): in this bpy build `ShaderNodeTexCoord` "Object" returned 0 → drive per-object maps from Geometry *Position* minus the known object centre (`heat_mat` in `scene_ep31.py`: distance to the nearest surface ÷ δ(t) → colour ramp, keyed Value/Mix nodes). `bmesh.ops.bisect_plane(..., plane_no=(0,1,0), clear_inner=True)` keeps y > 0 (the half away from a camera at −y); `holes_fill(sides=0)` filled nothing — use `bmesh.ops.contextual_create(bm, geom=cut_edges)` for the cut face. Debug a shader by routing a value ×10 into an Emission with view transform Standard. Run debug scripts as `python3 - <<EOF` from /home/claude/reel (a script file elsewhere can't import config). Rendered at ~15 s/frame per process (2 processes ≈ 45 min for 360).
- Episode 32 (paper boat vs cargo ship): `loft(name, bottom_outline, z0, top_outline, z1, mat)` in `scene_ep32.py` builds tapered hulls / a paper boat from two outlines with bmesh (no boolean ops). Displaced-water volume = Emission + Transparent mix (0.35) box scaled in z to the current draft. Two sets (tank + giant hull cut-away at x = 4) with ~110 objects rendered at only ~4–5 frames/min with 2 processes (≈ 75 min) — the slowest yet; keep set B simple.
- Make degraded on 8 Dec (connector timeouts, Bad Gateway, webhook item queued 34 min before running): after sending a fallback webhook, poll `executions_list` and `hook-incomings_list` — never resend while an item sits in the queue.
- Episode 36 (mannequin in snow, outfits as parented groups toggled by `vis()`): keyframes on a Principled **Emission Strength** socket printed the right value after `frame_set` but did NOT change the render in this bpy build → set per-frame material values in a `frame_change_pre` handler (`HEATV` + `_heat` in `scene_ep36.py`). AgX turns pale-orange emission peach; use deep orange (1.0, 0.16, 0.0). Camera-facing 3D labels at head height in full-body shots land on the title/chip band (y 250–500 px): put them beside the body. ~70 simple objects + 70 snowflakes rendered at ~8 frames/min with 2 processes (≈ 45 min for 360).
- Episode 40 (quicksand cut-away): an opaque ground slab with a front edge + dark back wall + one sand-tinted Transparent/Emission veil pane gives a see-through ground section without glass or volumes. Labels on mixed sand/sky backgrounds need a dark plate: add a box as a child of the text object (local z −0.012) so `vis()` hides both. Samples 14 → 8 at 540×960 cut the frame time from ~21 s to ~13 s per process (≈ 47 min for 360 frames, 2 CPUs). 2-line titles over ~17 characters overflowed at size 84: overlay.py now shrinks them to 960 px.
- Episode 41 (kitchen + macro molecule set): emissive blue/orange props stay saturated under AgX only with strength ≤ 1 and deep colours ((0, 0.22, 1) / (1, 0.14, 0)); strength 1.5–2.5 turned them pastel. `cyl_between(..., parent)` parents its end-cap spheres to the same parent, so to hide a limb with `vis()` put it under its own empty. `scene_ep41.py` has a two-joint arm (`pose()` = upper-arm + forearm direction), an airliner from meshes, hinged curtain strips and a Bézier particle stream. Samples 6 + `use_persistent_data` ≈ 15–24 s/frame per process with 2 processes.
