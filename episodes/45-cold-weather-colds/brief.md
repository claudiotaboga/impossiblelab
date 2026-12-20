# TIL-45 brief — Cold can't give you a cold (W-lane · E29 care-stake r1 · normal 15 s Blender)
Built 20 Dec 2026 (production run) for the 21 Dec 16:00 slot. Topic N2 — BINDING (TIL-44 end card "TOMORROW: DOES COLD WEATHER GIVE YOU A COLD?").

## 1. Performance update (guard capture 20 Dec 15:02 CET)
- TIL-43 skates (E25 r6, "your sister") at 24 h: 1,528 IG views / 1,069 reach (1.01× the 1,058 TIL-23..31 median), **hook hold 72.2 % (best of the normal format), watch 12.4 s = 83 %**, 0 shares. YT 1,085.
- TIL-42 heartbeats at 48 h: 513 reach, hold 64.3 %, 3 shares (still the only IG shares since TIL-24). TIL-41 72 h 608. TIL-40 4 d still 2 reach (YT 1,244). TIL-37 7 d 1,260 reach, hold 69.6 %.
- IG followers 7, YT subs 12. Views IG 43,256 + YT 42,936 = 86,192. 0 breakouts.

## 2. Evidence → decision
| Observation | Evidence | Creative decision |
|---|---|---|
| Myth verdict hooks hold best | TIL-43 72 %, TIL-39 70 %, TIL-37 70 % | Hook = flat verdict, ends 1.8 s, no number |
| Sends came on family + own-body stakes | TIL-42: 3 shares / 494 reach | E29: belief mom repeats ("coat on or you'll catch a cold"), payoff names mom |
| Mid-reel loss on long single scenes | TIL-41 51 % watched | 5 sets, new one every 1.5–2 s; the long L5 is split by a temp change + a −42 % cut |
| Reach bimodal (104 / 2 vs ≈ 1,000–1,260) | TIL-38, TIL-40 | Not a content read; keep the format constant |

## 3. Concept · audience · send test
Dad in the snow, cold but smiling; YOUR hand holds out a scarf (E22). Virus zoo ("200+ KINDS", big rhinovirus). Family on a sofa indoors, viruses drifting between them, snow outside. Nose-lining macro: blue antiviral vesicles stream out to meet red viruses; lining chills 37 → 32 °C, almost half the vesicles vanish (−42 %), viruses reach the wall. Dad now wears the scarf: "HALF RIGHT".
Audience: parents, adult children of "wear a coat" mothers, anyone in winter. Send test: "you send this to your mom because she always says you'll catch a cold".

## 4. Five hooks
1. **"Cold alone can't give you colds."** — WINNER (verdict, 6 words, ends 1.84 s).
2. "Your mom is half wrong about colds." — care-stake, but the verdict is vague.
3. "Freezing air has never infected anyone." — strong, slightly absolute.
4. "Two hundred viruses, zero from the cold." — number hook, clunky.
5. "Your coat doesn't stop a virus." — off-target (the twist says warmth may help a little).
Alternatives for later tests: #2 as a person-first hook.

## 5. Script (15.0 s, Kokoro af_heart 1.10; real line starts)
| t (s) | Visual | Speech | On screen | Audio |
|---|---|---|---|---|
| 0.20 | dad in falling snow; your hand + scarf | Cold alone can't give you colds. | TITLE COLD CAN'T GIVE / YOU A COLD | wind |
| 2.04 | virus zoo, big rhinovirus | Over two hundred viruses do. | 200+ KINDS · chip 200+ VIRUSES · RHINOVIRUS IS #1 | pops |
| 3.76 | family on a sofa, viruses drift, snow outside | Winter crowds us indoors. | SHARED AIR · chip MORE TIME INDOORS | room rumble |
| 5.35 | nose lining, blue vesicles meet red viruses | And a chilled nose fights back weaker. | VIRUS FIGHTERS; FOLLOW 5.0–8.2 | blips |
| 7.36 | lining chills, then 5 of 12 vesicles vanish (9.1 s) | In the lab, five degrees colder cut almost half its virus fighters. | NOSE 37 → 32 °C, −42 % · chip LAB: COLDER NOSE, −42 % VESICLES | wind, counter, pops |
| 11.24 | dad wears the scarf | So mom's coat warning? Half right. | HALF RIGHT (12.3 s) | wind, thud |
| 13.22 | card; 13.65 TOMORROW + FOLLOW; loop to the hook framing 13.67 | — | THE REAL SCIENCE + red disclaimer | thud |
Words: 40 in 6 lines. Speech ends 13.17 s.

## 6. Scene notes
pipeline/reference/scene_ep45.py: snowy street (ep44 street, snow ground + 70 flakes), jointed dad from ep42/44 (smile, worn scarf torus), camera-space scarf hand; one joined virus mesh per colour (core + 26 spikes), instanced by `copy()` (zoo 19, room 9, nose 6); living room (sofa boxes, 3 seated figures, night window); nose set (noise-pink lining box swapped for a cold-blue one, 40 vesicle spheres, 5 of every 12 hidden at T5B). Test stills 5–10 s; full render ≈ 13–16 s/frame per process (2 CPUs).

## 7. Caption / title / hashtags
Caption v2 in meta.json (verdict + sources, share line naming mom, series line with N17 + follow invite, ⚠️ line). Title: "Does cold weather really give you a cold?" Cover headline: COLD CAN'T GIVE YOU A COLD.

## 8. Experiment record
E29 r1 (care-stake premise; TIL-45..51). Primary metric: IG shares per 1,000 reach at ≥ 48 h (baseline 3 in 43 reels; TIL-42 5.8). Signal (27 Dec): ≥ 2 shares across TIL-45..48 with median reach ≥ 900. Secondary: hook hold vs 62.4 %, watch ratio. Disclaimer ⚠️ (don't underdress to test it; not medical advice).

## 9. Sources and limits
MedlinePlus (NIH) "Common Cold": more than 200 viruses can cause a cold; rhinoviruses most common; colds more common in winter and spring. CDC "About Rhinoviruses": rhinoviruses are the most frequent cause of the common cold. Cleveland Clinic "Does cold weather make you sick?": the weather isn't infecting you; time indoors + dry air raise exposure/vulnerability. Huang, Taha, Nocera, Workman, Amiji, Bleier 2022, J Allergy Clin Immunol "Cold exposure impairs extracellular vesicle swarm–mediated nasal antiviral immunity" (via ScienceDaily 6 Dec 2022): 15 min at 4.4 °C cooled the nasal interior ≈ 5 °C; at that temperature tissue EV secretion fell ≈ 42 %. Lab/tissue result — not proof a cold day causes infection; hedged in voice ("in the lab") and card.
