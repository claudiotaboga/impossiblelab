# TIL-42 brief — Running saves your dad's heartbeats (W-lane · E25 r5 · normal 15 s Blender)
Built 17 Dec 2026 (production run) for the 18 Dec 16:00 slot. Topic V12 — BINDING (TIL-41 end card "TOMORROW: YOUR LIFE IN HEARTBEATS").

## 1. Performance update (guard capture 17 Dec 15:02 CET)
- TIL-40 quicksand (E25 r3) at 24 h: **2 IG views / 2 reach** (series low by far; ≈ 0.002× the ≈ 1,100 median), YT 983 = normal. Cause unknown; IG-side.
- TIL-39 pipes at 48 h: 1,354 / 1,126, hook hold 70.2 %, 54 % watched. TIL-38 at 72 h: 130 / 104 · YT 1,004. TIL-34 at 7 d: 1,197 / 1,075 · YT 1,280.
- 0 IG shares in 40 reels. IG followers 7, YT subs 12. Views IG 40,254 + YT 39,632 = 79,886.

## 2. Evidence → decision
| Observation | Evidence | Creative decision |
|---|---|---|
| Role + flat verdict holds viewers | TIL-39 "your dad's pipes" 70.2 % hook hold vs TIL-38 percentage hook 60.6 % | "Running saves your dad's heartbeats", no number in the hook |
| Heart topic already landed once | TIL-29 heart vs hummingbird 1,144 reach, hook hold 69 % | Heart again, with a myth to settle (exercise "uses up" beats) |
| Mid-reel loss | TIL-39 54 % watched | New set every ≈ 2 s, question at 10 s |
| Bottleneck = sends | 0 shares in 40 reels | E25 r5: "your dad" in voice + title, he is on screen |

## 3. Concept · audience · send test
A savings jar in your hand catches the hearts dad "saves" by running. Day count, lifetime count, the cost of a run, the slower idle, then two jars drawn to scale.
Audience: adults with a parent who runs, or who says exercise wears the heart out. Send test: "you send this to your dad because it settles whether running uses up his heartbeats".

## 4. Five hooks
1. **"Running saves your dad's heartbeats."** — WINNER (person + body + verdict that sounds wrong; ends 1.94 s; title on frame 0).
2. "Your dad's heart has a budget." — implies a fixed quota, not proven.
3. "Your dad has 2.5 billion beats." — number hook, weaker hold in our data.
4. "Lazy hearts work harder." — punchy, no person, judgemental.
5. "Exercise doesn't use up your heartbeats." — denial, no person.

## 5. Script (15.0 s, Kokoro af_heart 1.10; real line starts)
| t (s) | Visual | Speech | On screen | Audio |
|---|---|---|---|---|
| 0.20 | dad on a treadmill, hearts drop into the jar in your hand | Running saves your dad's heartbeats. | TITLE RUNNING SAVES YOUR / DAD'S HEARTBEATS | steps, plinks |
| 2.14 | big beating heart, counter to 100,000 | Hearts beat 100,000 times a day. | counter | heartbeat |
| 4.47 | eight decade jars fill, 2.85 billion | Nearly three billion in a lifetime. | chip ≈ 2.6–2.9 BILLION BEATS; FOLLOW 5.0–8.2 | rising plinks |
| 6.36 | fast run, hearts spray out | A run burns extra beats. | chip EXTRA, ONLY WHILE YOU RUN | fast heartbeat |
| 7.98 | armchair, clock races, window turns to night | But fit hearts idle slower, all day. | chip 24 H AVERAGE: 68 VS 76 BPM | ticks, slow beat |
| 10.08 | two jars fill in parallel | So who uses fewer? | ATHLETES · NON-ATHLETES | music drop |
| 11.29 | athletes' jar stops 10.5 % lower, dad raises his arms | Athletes. Eleven thousand fewer a day. | 11,520 FEWER | plink |
| 13.38 | card; 13.60 TOMORROW + FOLLOW; loop reset | — | THE REAL SCIENCE + red disclaimer | thud |
Words: 38. Speech ends 13.33 s.

## 6. Scene notes
pipeline/reference/scene_ep42.py. New: jointed dad (hip/knee/shoulder/elbow empties, run cycle in `run_pose()`), heart mesh from the parametric curve, glass jars, treadmill, armchair, racing clock. Jar levels in L7 are to scale (97,920 : 109,440).

## 7. Caption / cover / hashtags
Caption v2 in meta.json. Cover: RUNNING SAVES YOUR DAD'S HEARTBEATS. YT/FB title: "Does running use up your heartbeats?"

## 8. Alternative openings (not produced)
A. Two jars first: "One of these hearts works less." B. Armchair first: "Sitting costs your dad more heartbeats."

## 9. Experiment record
E25 r5 (one variable: named second person in hook + title). Primary metric: IG shares per 1,000 reach at ≥ 48 h (baseline 0 in 40 reels). Secondary: reach vs ≈ 1,100, hook hold vs 62.4 %. Read: 20 Dec covers TIL-38..41; TIL-42 adds to the next read. Disclaimer ⚠️ (exertion).

## 10. Sources and limits
"Balancing Exercise Benefits Against Heartbeat Consumption in Elite Cyclists", JACC: Advances 2025 (109 athletes vs 38 controls, 24-h Holter with normal training: 68 ± 11 vs 76 ± 8 bpm, ≈ 11,520 fewer beats a day, 10.6 %; a Tour de France stage costs ≈ 35,000 beats, so extreme days cancel the saving). Cleveland Clinic (≈ 100,000 a day, > 2.6 billion a lifetime). Live Science (2.85 billion at 70 bpm over 77.5 years). Reimers et al., J Clin Med 2018 (endurance training lowers resting heart rate by ≈ 3–6 bpm). Comparison between groups, not proof that saved beats add years: said in the caption.
