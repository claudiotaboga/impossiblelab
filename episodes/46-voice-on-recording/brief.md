# TIL-46 brief — Others hear your recorded voice (W-lane · E29 care-stake r2 · normal 15 s Blender)
Built 21 Dec 2026 (production run) for the 22 Dec 16:00 slot. Topic N17 — BINDING (TIL-45 end card "TOMORROW: YOUR VOICE ON A RECORDING").

## 1. Performance update (guard capture 21 Dec 15:01 CET)
- TIL-44 wet shirt (E25 r7, "your dad") at 24 h: 351 IG views / 296 reach (0.28× the 1,058 median), hook hold 61.9 %, watch 7.1 s = 47 %, 0 shares. YT 396.
- TIL-43 skates at 48 h: 1,069 reach (flat since 24 h), hold 72.2 %, 0 shares. TIL-42 heartbeats at 72 h: 513 reach, 3 shares (still the only sends). TIL-38 ice cube 7 d: 104 reach.
- IG followers 7, YT subs 12. Views IG 43,609 + YT 43,740 = 87,349. 0 breakouts.

## 2. Evidence → decision
| Observation | Evidence | Creative decision |
|---|---|---|
| Myth-verdict hooks hold best | TIL-43 72 %, TIL-37 70 %, TIL-39 70 % | Hook = flat verdict, ends 1.73 s, no number |
| Sends came on family + own-body stakes | TIL-42 3 shares / 513 reach | E29 r2: payoff names mom ("the voice your mom knows") |
| Low-watch reels lose viewers on long single scenes | TIL-44 47 % watched | 4 sets, a new picture every 1.5–3 s; speech ends 12.3 s (shortest yet) |
| Reach is bimodal (104 / 2 / 296 vs ≈ 1,000–1,260) | TIL-38, TIL-40, TIL-44 | Not a content read; format held constant |

## 3. Concept · audience · send test
POV: YOUR hand holds a phone playing your voice; mom on the sofa. Cut-away head: amber AIR path around the outside into the ear canals, blue BONE path straight through the skull to the inner ears. Bar chart low → high: the bone part boosts only the low notes. Amber rings travel to mom's ear: "AIR ONLY". Back to the phone: "THE VOICE SHE KNOWS".
Audience: everyone who cringes at their voice note. Send test: "you send this to your sister who refuses to send voice notes because she hates her voice".

## 4. Five hooks
1. **"Others hear your recorded voice."** — WINNER (verdict, 5 words, ends 1.73 s, sounds wrong to most people).
2. "Your voice note is the real you." — strong, slightly absolute.
3. "You've never heard your own voice." — curiosity hook, verdict implied not stated.
4. "Your skull lies about your voice." — punchy, but needs the payoff to land.
5. "Mom hears the voice you hate." — care-stake first; kept as an alternative opening for a later test.

## 5. Script (15.0 s, Kokoro af_heart 1.10; real line starts)
| t (s) | Visual | Speech | On screen | Audio |
|---|---|---|---|---|
| 0.20 | room, mom on sofa; your hand + phone playing (E22) | Others hear your recorded voice. | TITLE OTHERS HEAR YOUR / RECORDED VOICE | playback blips |
| 1.93 | head cut-away, both paths running | You hear yourself two ways. | chip 2 WAYS: AIR + BONE | whoosh |
| 3.39 | AIR label (3.4), BONE label + bright blue path (4.1) | Through the air, and through your skull. | AIR · BONE | whoosh, low hum |
| 5.06 | bars LOW → HIGH, blue bone part grows on the low bars | Bone boosts the low notes, so you sound deeper inside. | chip BONE BOOSTS LOW NOTES → DEEPER; FOLLOW 5.0–8.2 | low counter, hum |
| 7.99 | amber rings travel to mom's ear | Everyone else gets only the air. | AIR ONLY · chip OTHERS + MICS: AIR PATH ONLY | whooshes |
| 9.76 | back to phone + mom (hook framing) | So the voice your mom knows? | — | music drop |
| 11.31 | "THE VOICE SHE KNOWS" (11.46) | The one on your phone. | — | thud |
| 12.33 | card; 12.75 TOMORROW + FOLLOW; loop framing 12.78 | — | THE REAL SCIENCE + red disclaimer | thud |
Words: 44 in 7 lines. Speech ends 12.28 s.

## 6. Scene notes
pipeline/reference/scene_ep46.py: living room (ep45 room moved to x = 0, seated mom with smile + ears), hand + phone parented to the camera (local z −0.85; waveform = 9 unbaked bars scaled per frame); coronal head cut-away from bisected half-ellipsoids (skin / skull / brain layered 3 mm apart, `bmesh.ops.contextual_create` fill), ear canals, cochlea tori, amber/blue dot streams on Bézier paths; `bar()` helper bakes x/y and scales z from the base (vis-safe); amber torus rings aligned with `to_track_quat`. Stills ≈ 4 s/frame single process.

## 7. Caption / title / hashtags
Caption v2 in meta.json (verdict + hedge + sources, share line naming a sister, series line with N18 + follow invite, ⚠️ line). Title: "Why does your voice sound weird on a recording?" Cover headline: OTHERS HEAR YOUR RECORDED VOICE.

## 8. Experiment record
E29 r2 (care-stake premise; TIL-45..51). Primary metric: IG shares per 1,000 reach at ≥ 48 h (baseline 3 in 45 reels; TIL-42 5.8). Signal (27 Dec): ≥ 2 shares across TIL-45..48 with median reach ≥ 900. Secondary: hook hold vs 62.4 %, watch ratio. Disclaimer: ⚠️ (no objects in the ears to "test" bone conduction) — not the ✅ variant, because the QA rule requires the ⚠️ line and earplug/bone-conduction self-tests invite ear contact.

## 9. Sources and limits
Scientific American "Why does my voice sound different?": we hear our voice by air + bone conduction; bone-conducted sound reaches the cochlea directly through the head; the head enhances deeper, lower-frequency vibrations; a recording gives only the air-conducted component. Toya et al. 2020, J Speech Lang Hear Res (via Medical Xpress 2021): bone-conducted speech is dominated by low frequencies. Popular Science (Neel Bhatt, Univ. of Washington otolaryngology): we "may actually sound more like our recorded voice to others". Limit: a phone mic and speaker colour the sound, so "recorded voice ≈ what others hear" is hedged in the caption and card; no dB/frequency figures used.
