# Strategy, analytics and experiments

Read by the daily production run before every episode; updated by it after every run.

## Goal
Grow @the.impossible.lab (Instagram) and The Impossible Lab (YouTube Shorts) with one reel a day at **16:00 Europe/Bucharest**, improving every day from real statistics.

## KPIs (in priority order)
1. **Hook hold** = 100 − `reels_skip_rate` (Instagram). Target ≥ 70 %.
2. **Watch ratio** = `ig_reels_avg_watch_time` ÷ video length. Target ≥ 60 %.
3. **Sends** (`shares`) and **saves** per 1,000 views: the strongest growth signals.
4. Views (IG + YT) and followers (IG followers + YT subscribers).
5. **Breakout rate (Claudio, 28 Nov 2026 — reported first in every stats block from now on):** share of the last 14 reels whose IG views or YT views at ~24 h are ≥ 5× the rolling median of the previous 14 reels at the same age, plus the **max ÷ median ratio**. Baseline at 28 Nov: 0 of 22 reels ≥ 5×; best IG reel TIL-09 3,285 ≈ 2× median; best YT ≈ 1.7 k ≈ 1.7× median. Growth on short-form comes from outliers (benchmark @what.if.explainer: 1 reel = 1.4 M views ≈ 200× its median produced almost all of its 3,456 followers), so this KPI now ranks above hook hold and watch ratio, which stay as diagnostics.

Judge a reel at 48 h, not before. Compare against the median of all reels, not against one post.

## Playbook v1 (8 Nov 2026)
- Format: 16.5 s, 1080×1920, Blender scene built from primitives, Kokoro `af_heart` at speed 1.00. Pacing in `pipeline/config.py`, narration rules in `NARRATION.md`.
- Hook: a claim that sounds wrong but is true, spoken and shown on screen at t = 0, with the most striking visual in the first second.
- Three science beats, each with one rounded number and the reason why.
- A twist near the end that people rewatch, then THE REAL SCIENCE card with the precise values.
- On-screen: series tag "THE IMPOSSIBLE LAB · #NN", two-line title, word-by-word captions, one fact chip per beat, footer "@the.impossible.lab".
- Caption: line 1 = the hook; 3–4 short lines of the science; a comment question that asks for an opinion or prediction; a send line naming a person type; "Follow @the.impossible.lab for more impossible science."; the "⚠️ Don't try this." line; ≤ 10 hashtags.
- YouTube title: "What if you …?" style, ≤ 60 characters (the scenario appends " #Shorts").
- No drinking, brands, real people or graphic harm on screen.
- **Disclaimer on every post (Claudio, 8 Nov 2026, mandatory):** the caption carries a line starting "⚠️ Don't try this." with a premise-specific reason (e.g. "Mercury vapour is toxic"), placed just before the hashtags, and THE REAL SCIENCE card shows a one-line "Don't try this. …" in red. The YouTube description is the caption, so it carries the same line. A post without it fails QA.

## Change rule
One adjustment per day at most, logged in the experiment table with its hypothesis. Keep it for at least 3 reels before judging. On Sundays, write a weekly review and, if the evidence supports it, a new playbook version.

## Experiments
| ID | Started | Change | Hypothesis | Status / result |
|---|---|---|---|---|
| E1 | 9 Nov 2026 | 16.5 s + slower voice (speed 1.00 vs 1.10) | Clearer narration raises watch ratio | running (3 of 3 reels published at 16.5 s: TIL-02 68 %, TIL-03 59 % vs TIL-01 80 % at 15 s; first read at 48 h on 11 Nov, so far the slower/longer format holds viewers less) |
| E2 | 10 Nov 2026 00:46 (TIL-03) | Caption comment prompt as a one-tap yes/no question ("Would this ship ever make it to port? Yes or no") instead of an open opinion question | A one-tap answer lowers the effort to comment: comments > 0 per 1,000 IG views (0 so far on ~2,000 views) | 3 of 3 published; provisional fail (12 Nov: 0 comments on 973 IG views: TIL-03 0/160, TIL-04 0/169, TIL-05 0/644 at 19 h); final read 13 Nov at 48 h |
| E3 | 10 Nov 2026 19:00 (TIL-04, 3 h after the slot) | Flash-forward cold open: the first ~2 s show the climax (mannequin at the 10 m mark, high camera looking down), and the spoken + on-screen hook is a concrete number ("One second. Ten metres up.") before the story restarts from the ground | Hook hold is falling (72 → 67.5 → 61 %); opening on the payoff image + a number raises hook hold back to ≥ the median (67.5 %) | running |
| E4 | TIL-05 (11 Nov 2026, approved by Claudio) | Back to 15 s and Kokoro speed 1.10 (from 16.5 s / 1.00); E3 cold open kept | At 48 h the 15 s / 1.10 reel held better (hook 72 %, watch 80 %) than 16.5 s / 1.00 (67.5 %, 68 %), and TIL-03/04 kept falling: a tighter, faster reel lifts hook hold and watch ratio back above the median | running (TIL-05 at 21 h: hook 60.5 %, watch 60 %, ≈ median, no lift yet; TIL-06 posts 12 Nov 16:00; TIL-07, the third E4 reel, built and in READY for 13 Nov; judge on 15 Nov when all three are ≥ 48 h) → **verdict 15 Nov: no retention lift** (15 s / 1.10 mean hook 60.0 % / watch 61 % over TIL-05..07 vs 62.5 % / 63 % for 16.5 s / 1.00 over TIL-02..04; IG counts frozen after ~12 h so TIL-07 at 43 h is final). Length is not the retention lever; 15 s kept as the default (Claudio's rule; TIL-08's breakout was at 15 s). Closed. |
| E5 | TIL-08 (14 Nov 2026), 3 reels | Premise must put stakes on the viewer's own body or an everyday object/food (topic selection rule); caption v2 (E2 stopped) applied at the same time as a minor confound | Own top IG reaches (mercury 1,144, pasta 510 accounts) are body/food; competitor over-performers are body/mind/food (CAMPAIGN_LOG.md, 13 Nov): IG reach at 24 h ≥ 2× the baseline median of 136 accounts | selected 13 Nov; TIL-08 built 13 Nov (shrunk to 1 cm, in READY for 14 Nov 16:00); checkpoints 24 h / 72 h; verdict after TIL-10 at 72 h. **15 Nov early read, reel 1/3:** TIL-08 IG reach 1,090 at 19 h = 8.0× baseline (target ≥ 2×), YT 1,480 at 19 h (1.32× median); retention ≈ median (hook 63.1 %, watch 64 %). Strong positive, n = 1: running (TIL-09 15 Nov, TIL-10 16 Nov) | **16 Nov early read, reel 2/3:** TIL-09 2,132 accounts at 19.1 h = 15.7× baseline, hook hold 72.0 %, watch 74 %; 2 of 2 measured E5 reels ≥ 2× → on track; verdict 19 Nov. **19 Nov verdict: PASS** — 4 of 5 E5 reels ≥ 2× baseline at ~24 h (8.0×, 15.7×, 7.9×, 0.9×, 4.7× at 19.1 h) vs 0 of 5 non-body/food premises; competitor over-performers confirm (3 checks). **Retained as a standing topic rule** (necessary, not sufficient: TIL-11) |
| E7 | TIL-11 (17 Nov 2026), 3 reels | End card names tomorrow's experiment ("TOMORROW: <next premise>", on screen for the last ~1.5 s, spoken only if it fits the 15 s) as the single reason to return; caption series line names the same premise. Topic rule E5 kept as control | E5 reels now bring 1,000–2,100 new accounts each but convert ≈ 0.9 IG follows per 1,000 reach (1 → 4 over TIL-08/09) and 0 shares: a concrete next-episode promise gives a reason to follow | selected 16 Nov 11:09; baseline ≈ 0.9 IG follows / 1,000 reach (TIL-08+09); review at TIL-13's 72 h (22 Nov), first read 18 Nov; 19 Nov provisional: 0 follows over TIL-11+12 (766 accounts) vs control ≈ 1.2 per 1,000; end card at ~13.45 s vs avg watch ≈ 9 s |
| E13 | TIL-14 (20 Nov 2026), 3 reels | Opening visual: in the first 0.5 s the familiar object (food, body, household item) physically reacts to the impossible condition beside an Earth control — shatters, sinks, sags, chars — not a number readout or thermometer alone; hook line, length, voice, caption v2, E7 end card unchanged | TIL-11 (condition-only opening) had the lowest hook hold (53.2 %); TIL-08/09 (object visibly reacting) 63–72 %; TIL-12 (thermometers climbing, readout) 60.3 %; competitor over-performer zackdfilms drywall anchors (objects tested until they fail, 4.2×): a visible physical consequence at t = 0 lifts hook hold and reach | selected 19 Nov 11:08; primary hook hold vs median 61.1 % (target ≥ 65 % mean over 3 reels); secondary IG reach at 24 h vs E5 median 1,093; review at TIL-16 48 h (24 Nov) → **verdict 29 Nov: not proven, retained as the default CORE opening** — hook hold TIL-14/15/16 = 66.9 / 64.8 / 62.4 % (mean 64.7 % vs target 65 %, +3.6 pp vs the 61.1 % median); IG reach 329 / 1,212 / 1,157 (mean 899 vs E5 median 1,093): no reach lift. Low cost, kept as a constant, not a lever. Closed. |
| E16 | TIL-14 caption / TIL-15 full (20–21 Nov 2026), standing rule (Claudio) | Explicit follow invite: FOLLOW pill 5.0–8.2 s + end-card handle + caption follow line | A direct ask lifts IG follows + YT subs per 1,000 IG reach above ≈ 1.2 (TIL-08..10) | **review 29 Nov: no lift** — TIL-15..22 (8 full-invite reels, 5,868 IG accounts): IG followers 6 → 6, YT subs 7 → 9 = **0.34 per 1,000 IG reach** (≈ 0.3× the pre-invite baseline; confounded by the space/low-tier reels). Rule stays (Claudio's); wording/timing is the next lever once E22 ends (backlog E23). |
| E17 | TIL-18 (24 Nov 2026), 3 reels (+ TIL-21/22 as constant) | Cascade middle: a new familiar object reacts every 1–2 s from 3 to 10 s | Continuous change lifts watch ratio (TIL-15 84 %) and so IG reach | **verdict 29 Nov: FAIL (no completion lift)** — watch ratio TIL-18/19/20 = 54 / 55 / 70 % (mean 60 % = median 60 %); incl. TIL-21/22 (55 / 59 %) the 5 cascade reels have median 55 %; IG reach 125 / 419 / 1,083 / 1,145 / 137. Stopped as a rule: builds may keep continuous change as normal pacing, but it is not required and not credited. Closed. |
| E19 | TIL-24 (30 Nov 2026), 14 reels (Claudio's decision 28 Nov) | **Variance portfolio (Playbook v3):** 3 of every 7 reels are EXPLORE reels in a different format family (X1 myth-buster, X2 real-world survival/"what actually happens", X3 "could you…?" human challenge), allowed to break the visual template; the other 4 are CORE reels in the current format | 22 reels of one template produced zero outliers (max ≈ 2× median); outliers need variance in topic + format, and relevance to things the viewer owns, does or fears (benchmark @what.if.explainer, 28 Nov): ≥ 1 reel ≥ 5× median in 14 reels, and explore reels' max ÷ median > core's | selected 28 Nov by Claudio; runs TIL-24..TIL-37; core slots keep running one-variable experiments (E16 constant, E17 verdict 29 Nov); review at TIL-37 + 72 h (~16 Dec), first read at the 6 Dec weekly check |
| E22 | TIL-25 (30 Nov 2026), CORE slots TIL-25 / TIL-27 / TIL-29 (TIL-30 keeps it as a constant) | **POV hand in frame 0:** in the first 0.5 s the viewer's own hand (first-person, entering from the bottom edge, primitive-built, skin tone neutral) touches, holds or taps the everyday object as it reacts — the hook gate's "you / your body" made literal; hook line, E13 opening logic, 15 s / 1.10, caption v2 + follow invite, ⚠️ disclaimer unchanged | IG distribution is two-tier (≈ 125 vs ≈ 1.1 k accounts, set within ~20 h) and the tier is decided by the first impression more than by the middle (E17 fail); a body part in frame 0 makes the premise personal at a glance (recovery-plan hook gate; @what.if.explainer "Wiggle one toe" 64× own median, 29 Nov) → more reels clear the first tier | selected 29 Nov weekly check; primary **IG reach at 24 h** vs the median of TIL-15..22 at ~24 h (830 accounts, nearest captures 17–31 h; tier-share baseline 4 of 8 reels ≥ 1,000) — target: ≥ 2 of 3 E22 reels ≥ 1,000 accounts; secondary hook hold vs median 62.4 %, follows per 1,000 reach; first read 6 Dec (TIL-25/27 ≥ 48 h), verdict 13 Dec (TIL-29 ≥ 48 h). Observational pre-read: TIL-23 (finger on the ship, built before the selection). |

## Snapshots
| Captured (EET) | Episode | Age | IG views | IG reach | Hook hold | Avg watch s | Shares | Saves | YT views | Followers IG / subs YT |
|---|---|---|---|---|---|---|---|---|---|---|
| 8 Nov 18:42 | TIL-01 | 1.5 h | 2 | 0 | n/a | 0 | 0 | 0 | 3 | n/a / 0 |
| 8 Nov 21:53 | TIL-01 | 4.8 h | 200 | 134 | 72.5 % | 12.2 (81 % of 15 s) | 0 | 0 | 489 (13 likes) | n/a / 1 |
| 8 Nov 21:53 | TIL-02 | 0 h | 0 | 0 | n/a | 0 | 0 | 0 | 0 | n/a / 1 |
| 9 Nov 22:57 | TIL-01 | 27.8 h | 205 | 136 | 72.4 % | 12.0 (80 % of 15 s) | 0 | 0 | 1,250 (16 likes) | n/a / 2 |
| 9 Nov 22:57 | TIL-02 | 25.1 h | 1,774 | 1,144 | 67.5 % | 11.2 (68 % of 16.5 s) | 0 | 0 | 1,135 (9 likes) | n/a / 2 |
| 10 Nov 13:15 | TIL-01 | 42.1 h | 207 | 137 | 71.9 % | 12.0 (80 % of 15 s) | 0 | 0 | 1,371 (16 likes) | n/a / 2 |
| 10 Nov 13:15 | TIL-02 | 39.4 h | 1,776 | 1,146 | 67.5 % | 11.2 (68 % of 16.5 s) | 0 | 0 | 1,210 (9 likes) | n/a / 2 |
| 10 Nov 13:15 | TIL-03 | 12.5 h | 160 | 111 | 61.3 % | 9.8 (59 % of 16.5 s) | 0 | 0 | 969 (19 likes) | n/a / 2 |
| 11 Nov 01:55 | TIL-01 | 54.8 h | 207 | 137 | 71.9 % | 12.0 (80 % of 15 s) | 0 | 0 | 1,628 (17 likes) | n/a / 2 |
| 11 Nov 01:55 | TIL-02 | 52.1 h | 1,776 | 1,146 | 67.5 % | 11.2 (68 % of 16.5 s) | 0 | 0 | 1,219 (9 likes) | n/a / 2 |
| 11 Nov 01:55 | TIL-03 | 27.2 h | 160 | 111 | 61.3 % | 9.8 (59 % of 16.5 s) | 0 | 0 | 975 (19 likes) | n/a / 2 |
| 11 Nov 01:55 | TIL-04 | 6.9 h | 169 | 113 | 58.6 % | 10.3 (62 % of 16.5 s) | 0 | 0 | 382 (7 likes) | n/a / 2 |
| 11 Nov 11:08 | TIL-01 | 64.0 h | 207 | 137 | 71.9 % | 12.0 (80 % of 15 s) | 0 | 0 | 1,677 (17 likes) | n/a / 2 |
| 11 Nov 11:08 | TIL-02 | 61.3 h | 1,776 | 1,146 | 67.5 % | 11.2 (68 % of 16.5 s) | 0 | 0 | 1,222 (9 likes) | n/a / 2 |
| 11 Nov 11:08 | TIL-03 | 34.4 h | 160 | 111 | 61.3 % | 9.8 (59 % of 16.5 s) | 0 | 0 | 969 (19 likes) | n/a / 2 |
| 11 Nov 11:08 | TIL-04 | 16.1 h | 169 | 113 | 58.6 % | 10.2 (62 % of 16.5 s) | 0 | 0 | 464 (9 likes) | n/a / 2 |
| 11 Nov 13:21 | TIL-01 | 66.2 h | 207 | 137 | 71.9 % | 12.0 (80 % of 15 s) | 0 | 0 | 1,688 (17 likes) | n/a / 2 |
| 11 Nov 13:21 | TIL-02 | 63.5 h | 1,776 | 1,146 | 67.5 % | 11.2 (68 % of 16.5 s) | 0 | 0 | 1,222 (9 likes) | n/a / 2 |
| 11 Nov 13:21 | TIL-03 | 36.6 h | 160 | 111 | 61.3 % | 9.8 (59 % of 16.5 s) | 0 | 0 | 1,060 (19 likes) | n/a / 2 |
| 11 Nov 13:21 | TIL-04 | 18.3 h | 169 | 113 | 58.6 % | 10.2 (62 % of 16.5 s) | 0 | 0 | 464 (9 likes) | n/a / 2 |
| 12 Nov 11:08 | TIL-01 | 88.0 h | 207 | 137 | 71.9 % | 12.0 (80 % of 15 s) | 0 | 0 | 1,722 (17 likes) | n/a / 3 |
| 12 Nov 11:08 | TIL-02 | 85.3 h | 1,776 | 1,146 | 67.5 % | 11.2 (68 % of 16.5 s) | 0 | 0 | 1,226 (9 likes) | n/a / 3 |
| 12 Nov 11:08 | TIL-03 | 58.4 h | 160 | 111 | 61.3 % | 9.8 (59 % of 16.5 s) | 0 | 0 | 1,166 (19 likes) | n/a / 3 |
| 12 Nov 11:08 | TIL-04 | 40.1 h | 169 | 113 | 58.6 % | 10.2 (62 % of 16.5 s) | 0 | 0 | 517 (9 likes) | n/a / 3 |
| 12 Nov 11:08 | TIL-05 | 19.1 h | 644 | 465 | 60.7 % | 9.2 (61 % of 15 s) | 0 | 0 | 1,117 (13 likes) | n/a / 3 |
| 12 Nov 13:16 | TIL-01 | 90.2 h | 207 | 137 | 71.9 % | 12.0 (80 % of 15 s) | 0 | 0 | 1,729 (17 likes) | n/a / 3 |
| 12 Nov 13:16 | TIL-02 | 87.4 h | 1,776 | 1,146 | 67.5 % | 11.2 (68 % of 16.5 s) | 0 | 0 | 1,228 (9 likes) | n/a / 3 |
| 12 Nov 13:16 | TIL-03 | 60.5 h | 160 | 111 | 61.3 % | 9.8 (59 % of 16.5 s) | 0 | 0 | 1,166 (19 likes) | n/a / 3 |
| 12 Nov 13:16 | TIL-04 | 42.2 h | 169 | 113 | 58.6 % | 10.2 (62 % of 16.5 s) | 0 | 0 | 520 (9 likes) | n/a / 3 |
| 12 Nov 13:16 | TIL-05 | 21.3 h | 670 | 486 | 60.5 % | 9.0 (60 % of 15 s) | 0 | 0 | 1,117 (13 likes) | n/a / 3 |
| 13 Nov 11:08 | TIL-01 | 112.0 h | 207 | 137 | 71.9 % | 12.0 (80 % of 15 s) | 0 | 0 | 1,735 (17 likes) | 1 / 3 |
| 13 Nov 11:08 | TIL-02 | 109.3 h | 1,776 | 1,146 | 67.5 % | 11.2 (68 % of 16.5 s) | 0 | 0 | 1,225 (9 likes) | 1 / 3 |
| 13 Nov 11:08 | TIL-03 | 82.4 h | 160 | 111 | 61.3 % | 9.8 (59 % of 16.5 s) | 0 | 0 | 1,166 (19 likes) | 1 / 3 |
| 13 Nov 11:08 | TIL-04 | 64.1 h | 169 | 113 | 58.6 % | 10.2 (62 % of 16.5 s) | 0 | 0 | 528 (9 likes) | 1 / 3 |
| 13 Nov 11:08 | TIL-05 | 43.1 h | 712 | 517 | 60.8 % | 9.3 (62 % of 15 s) | 0 | 0 | 1,119 (13 likes) | 1 / 3 |
| 13 Nov 11:08 | TIL-06 | 19.1 h | 183 | 117 | 63.9 % | 10.4 (69 % of 15 s) | 0 | 0 | 5 (0 likes) | 1 / 3 |
| 13 Nov 13:15 | TIL-01 | 114.1 h | 207 | 137 | 71.9 % | 12.0 (80 % of 15 s) | 0 | 0 | 1,735 (17 likes) | 1 / 3 |
| 13 Nov 13:15 | TIL-02 | 111.4 h | 1,776 | 1,146 | 67.5 % | 11.2 (68 % of 16.5 s) | 0 | 0 | 1,226 (9 likes) | 1 / 3 |
| 13 Nov 13:15 | TIL-03 | 84.5 h | 160 | 111 | 61.3 % | 9.8 (59 % of 16.5 s) | 0 | 0 | 1,166 (19 likes) | 1 / 3 |
| 13 Nov 13:15 | TIL-04 | 66.2 h | 169 | 113 | 58.6 % | 10.2 (62 % of 16.5 s) | 0 | 0 | 528 (9 likes) | 1 / 3 |
| 13 Nov 13:15 | TIL-05 | 45.2 h | 712 | 517 | 60.8 % | 9.3 (62 % of 15 s) | 0 | 0 | 1,119 (16 likes) | 1 / 3 |
| 13 Nov 13:15 | TIL-06 | 21.2 h | 183 | 117 | 63.9 % | 10.4 (69 % of 15 s) | 0 | 0 | 5 (0 likes) | 1 / 3 |
| 14 Nov 11:08 | TIL-01 | 136.0 h | 207 | 137 | 71.9 % | 12.0 (80 % of 15 s) | 0 | 0 | 1,736 (17 likes) | 1 / 3 |
| 14 Nov 11:08 | TIL-02 | 133.3 h | 1,776 | 1,146 | 67.5 % | 11.2 (68 % of 16.5 s) | 0 | 0 | 1,230 (9 likes) | 1 / 3 |
| 14 Nov 11:08 | TIL-03 | 106.4 h | 160 | 111 | 61.3 % | 9.8 (59 % of 16.5 s) | 0 | 0 | 1,162 (19 likes) | 1 / 3 |
| 14 Nov 11:08 | TIL-04 | 88.1 h | 169 | 113 | 58.6 % | 10.2 (62 % of 16.5 s) | 0 | 0 | 520 (9 likes) | 1 / 3 |
| 14 Nov 11:08 | TIL-05 | 67.1 h | 712 | 517 | 60.8 % | 9.3 (62 % of 15 s) | 0 | 0 | 1,378 (16 likes) | 1 / 3 |
| 14 Nov 11:08 | TIL-06 | 43.1 h | 183 | 117 | 63.9 % | 10.4 (69 % of 15 s) | 0 | 0 | 8 (0 likes) | 1 / 3 |
| 14 Nov 11:08 | TIL-07 | 19.1 h | 177 | 124 | 55.6 % | 7.9 (53 % of 15 s) | 0 | 0 | 894 (11 likes) | 1 / 3 |
| 15 Nov 11:08 | TIL-01 | 160.0 h | 207 | 137 | 71.9 % | 12.0 (80 % of 15 s) | 0 | 0 | 1,736 (17 likes) | 1 / 5 |
| 15 Nov 11:08 | TIL-02 | 157.3 h | 1,776 | 1,146 | 67.5 % | 11.2 (68 % of 16.5 s) | 0 | 0 | 1,230 (9 likes) | 1 / 5 |
| 15 Nov 11:08 | TIL-03 | 130.4 h | 160 | 111 | 61.3 % | 9.8 (59 % of 16.5 s) | 0 | 0 | 1,162 (19 likes) | 1 / 5 |
| 15 Nov 11:08 | TIL-04 | 112.1 h | 169 | 113 | 58.6 % | 10.2 (62 % of 16.5 s) | 0 | 0 | 520 (9 likes) | 1 / 5 |
| 15 Nov 11:08 | TIL-05 | 91.1 h | 712 | 517 | 60.8 % | 9.3 (62 % of 15 s) | 0 | 0 | 1,384 (16 likes) | 1 / 5 |
| 15 Nov 11:08 | TIL-06 | 67.1 h | 183 | 117 | 63.9 % | 10.4 (69 % of 15 s) | 0 | 0 | 9 (0 likes) | 1 / 5 |
| 15 Nov 11:08 | TIL-07 | 43.1 h | 178 | 125 | 55.2 % | 7.9 (52 % of 15 s) | 0 | 0 | 1,048 (13 likes) | 1 / 5 |
| 15 Nov 11:08 | TIL-08 | 19.1 h | 1,544 | 1,090 | 63.1 % | 9.5 (64 % of 15 s) | 0 | 1 | 1,480 (9 likes) | 1 / 5 |
| 15 Nov 16:02 | TIL-01 | 165.0 h | 207 | 137 | 71.9 % | 12.0 (80 % of 15 s) | 0 | 0 | 1,736 (17 likes) | 1 / 5 |
| 15 Nov 16:02 | TIL-02 | 162.2 h | 1,776 | 1,146 | 67.5 % | 11.2 (68 % of 16.5 s) | 0 | 0 | 1,230 (9 likes) | 1 / 5 |
| 15 Nov 16:02 | TIL-03 | 135.3 h | 160 | 111 | 61.3 % | 9.8 (59 % of 16.5 s) | 0 | 0 | 1,162 (19 likes) | 1 / 5 |
| 15 Nov 16:02 | TIL-04 | 117.0 h | 169 | 113 | 58.6 % | 10.2 (62 % of 16.5 s) | 0 | 0 | 520 (9 likes) | 1 / 5 |
| 15 Nov 16:02 | TIL-05 | 96.0 h | 712 | 517 | 60.8 % | 9.3 (62 % of 15 s) | 0 | 0 | 1,384 (16 likes) | 1 / 5 |
| 15 Nov 16:02 | TIL-06 | 72.0 h | 183 | 117 | 63.9 % | 10.4 (69 % of 15 s) | 0 | 0 | 9 (0 likes) | 1 / 5 |
| 15 Nov 16:02 | TIL-07 | 48.0 h | 178 | 125 | 55.2 % | 7.9 (52 % of 15 s) | 0 | 0 | 1,096 (15 likes) | 1 / 5 |
| 15 Nov 16:02 | TIL-08 | 24.0 h | 1,545 | 1,093 | 63.0 % | 9.5 (63 % of 15 s) | 0 | 1 | 1,480 (9 likes) | 1 / 5 |
| 15 Nov 16:02 | TIL-09 | 1.0 h | 0 | 0 | n/a | n/a | 0 | 0 | 0 (insights not populated yet) | 1 / 5 |
| 16 Nov 11:09 | TIL-01 | 184.0 h | 208 | 138 | 71.3 % | 11.9 (80 % of 15 s) | 0 | 0 | 1,736 (17 likes) | 4 / 6 |
| 16 Nov 11:09 | TIL-02 | 181.3 h | 1,777 | 1,148 | 67.5 % | 11.2 (68 % of 16.5 s) | 0 | 0 | 1,231 (9 likes) | 4 / 6 |
| 16 Nov 11:09 | TIL-03 | 154.4 h | 161 | 112 | 61.6 % | 9.8 (60 % of 16.5 s) | 0 | 0 | 1,162 (19 likes) | 4 / 6 |
| 16 Nov 11:09 | TIL-04 | 136.1 h | 170 | 114 | 58.0 % | 10.1 (61 % of 16.5 s) | 0 | 0 | 520 (9 likes) | 4 / 6 |
| 16 Nov 11:09 | TIL-05 | 115.1 h | 714 | 519 | 60.7 % | 9.3 (62 % of 15 s) | 0 | 0 | 1,384 (16 likes) | 4 / 6 |
| 16 Nov 11:09 | TIL-06 | 91.1 h | 186 | 119 | 64.8 % | 10.4 (69 % of 15 s) | 0 | 0 | 10 (0 likes) | 4 / 6 |
| 16 Nov 11:09 | TIL-07 | 67.1 h | 180 | 127 | 55.1 % | 7.9 (52 % of 15 s) | 0 | 0 | 1,210 (15 likes) | 4 / 6 |
| 16 Nov 11:09 | TIL-08 | 43.1 h | 1,547 | 1,093 | 63.1 % | 9.5 (63 % of 15 s) | 0 | 1 | 1,657 (9 likes) | 4 / 6 |
| 20 Nov 16:02 | TIL-07 | 168.0 h | 180 | 127 | 55.1 % | 7.8 (52 % of 15 s) | 0 | 0 | 1,209 (15 likes) | 6 / 7 |
| 20 Nov 16:02 | TIL-08 | 144.0 h | 1,548 | 1,093 | 63.0 % | 9.5 (63 % of 15 s) | 0 | 1 | 1,688 (9 likes) | 6 / 7 |
| 20 Nov 16:02 | TIL-09 | 120.0 h | 3,285 | 2,149 | 72.1 % | 11.1 (74 % of 15 s) | 0 | 0 | 1,466 (7 likes) | 6 / 7 |
| 20 Nov 16:02 | TIL-10 | 93.2 h | 1,534 | 1,079 | 61.0 % | 9.0 (60 % of 15 s) | 0 | 0 | 1,121 (9 likes) | 6 / 7 |
| 20 Nov 16:02 | TIL-11 | 70.3 h | 156 | 124 | 53.2 % | 6.2 (41 % of 15 s) | 0 | 0 | 551 (2 likes) | 6 / 7 |
| 20 Nov 16:02 | TIL-12 | 48.0 h | 968 | 749 | 61.1 % | 9.0 (60 % of 15 s) | 0 | 0 | 928 (7 likes) | 6 / 7 |
| 20 Nov 16:02 | TIL-13 | 24.0 h | 1,545 | 1,100 | 66.0 % | 8.6 (58 % of 15 s) | 0 | 0 | 1,040 (9 likes, 1 comment) | 6 / 7 |
| 20 Nov 16:02 | TIL-14 | 0.02 h | 0 | 0 | n/a | 0 | 0 | 0 | 0 | 6 / 7 |
| 16 Nov 11:09 | TIL-09 | 19.1 h | 3,259 | 2,132 | 72.0 % | 11.1 (74 % of 15 s) | 0 | 0 | 1,384 (7 likes) | 4 / 6 |
| 21 Nov 11:08 | TIL-01 | 304.0 h | 210 | 139 | 71.0 % | 11.8 (79 % of 15 s) | 0 | 0 | 1,738 (17 likes) | 6 / 7 |
| 21 Nov 11:08 | TIL-02 | 301.3 h | 1,779 | 1,150 | 67.5 % | 11.2 (68 % of 16.5 s) | 0 | 0 | 1,237 (9 likes) | 6 / 7 |
| 21 Nov 11:08 | TIL-03 | 274.4 h | 162 | 113 | 61.1 % | 9.7 (59 % of 16.5 s) | 0 | 0 | 1,162 (19 likes) | 6 / 7 |
| 21 Nov 11:08 | TIL-04 | 256.1 h | 171 | 115 | 57.5 % | 10.0 (61 % of 16.5 s) | 0 | 0 | 520 (9 likes) | 6 / 7 |
| 21 Nov 11:08 | TIL-05 | 235.1 h | 716 | 521 | 60.7 % | 9.3 (62 % of 15 s) | 0 | 0 | 1,383 (16 likes) | 6 / 7 |
| 21 Nov 11:08 | TIL-06 | 211.1 h | 186 | 120 | 64.8 % | 10.4 (69 % of 15 s) | 0 | 0 | 11 (0 likes) | 6 / 7 |
| 21 Nov 11:08 | TIL-07 | 187.1 h | 180 | 127 | 55.1 % | 7.8 (52 % of 15 s) | 0 | 0 | 1,210 (15 likes) | 6 / 7 |
| 21 Nov 11:08 | TIL-08 | 163.1 h | 1,548 | 1,093 | 63.0 % | 9.5 (63 % of 15 s) | 0 | 1 | 1,691 (10 likes) | 6 / 7 |
| 21 Nov 11:08 | TIL-09 | 139.1 h | 3,285 | 2,149 | 72.1 % | 11.1 (74 % of 15 s) | 0 | 0 | 1,471 (8 likes) | 6 / 7 |
| 21 Nov 11:08 | TIL-10 | 112.3 h | 1,534 | 1,079 | 61.0 % | 9.0 (60 % of 15 s) | 0 | 0 | 1,122 (10 likes) | 6 / 7 |
| 21 Nov 11:08 | TIL-11 | 87.4 h | 156 | 124 | 53.2 % | 6.2 (41 % of 15 s) | 0 | 0 | 549 (2 likes) | 6 / 7 |
| 21 Nov 11:08 | TIL-12 | 67.1 h | 968 | 749 | 61.1 % | 9.0 (60 % of 15 s) | 0 | 0 | 927 (8 likes) | 6 / 7 |
| 21 Nov 11:08 | TIL-13 | 43.1 h | 1,552 | 1,108 | 65.9 % | 8.6 (58 % of 15 s) | 0 | 0 | 1,067 (10 likes, 1 comment) | 6 / 7 |
| 21 Nov 11:08 | TIL-14 | 19.1 h | 413 | 295 | 68.4 % | 7.9 (52 % of 15 s) | 0 | 0 | 1,276 (9 likes) | 6 / 7 |
| 21 Nov 16:02 | TIL-08 | 168.0 h | 1,548 | 1,093 | 63.0 % | 9.5 (63 % of 15 s) | 0 | 1 | 1,692 (10 likes) | 6 / 7 |
| 21 Nov 16:02 | TIL-12 | 72.0 h | 968 | 749 | 61.1 % | 9.0 (60 % of 15 s) | 0 | 0 | 927 (8 likes) | 6 / 7 |
| 21 Nov 16:02 | TIL-13 | 48.0 h | 1,554 | 1,110 | 65.8 % | 8.6 (58 % of 15 s) | 0 | 0 | 1,068 (10 likes, 1 comment) | 6 / 7 |
| 21 Nov 16:02 | TIL-14 | 24.0 h | 444 | 327 | 66.7 % | 7.7 (51 % of 15 s) | 0 | 0 | 1,276 (9 likes) | 6 / 7 |
| 21 Nov 16:02 | TIL-15 | 0.03 h | 0 | 0 | n/a | 0 | 0 | 0 | 0 | 6 / 7 |
| 22 Nov 17:47 | TIL-09 | 169.8 h | 3,285 | 2,149 | 72.1 % | 11.1 (74 % of 15 s) | 0 | 0 | 1,478 (8 likes) | 6 / 7 |
| 22 Nov 17:47 | TIL-13 | 73.8 h | 1,564 | 1,117 | 65.4 % | 8.6 (57 % of 15 s) | 0 | 0 | 1,081 (10 likes, 1 comment) | 6 / 7 |
| 22 Nov 17:47 | TIL-14 | 49.8 h | 445 | 328 | 66.8 % | 7.7 (51 % of 15 s) | 0 | 0 | 1,292 (9 likes) | 6 / 7 |
| 22 Nov 17:47 | TIL-15 | 25.8 h | 1,730 | 1,211 | 64.8 % | 12.6 (84 % of 15 s) | 0 | 0 | 583 (7 likes) | 6 / 7 |
| 22 Nov 17:47 | TIL-16 | 0.02 h | 0 | 0 | n/a | 0 | 0 | 0 | 0 | 6 / 7 |
| 24 Nov 16:02 | TIL-13 | 120.0 h | 1,569 | 1,122 | 65.3 % | 8.6 (57 % of 15 s) | 0 | 0 | 1,088 (10 likes, 1 comment) | 6 / 8 |
| 24 Nov 16:02 | TIL-14 | 96.0 h | 445 | 328 | 66.8 % | 7.6 (51 % of 15 s) | 0 | 0 | 1,309 (9 likes) | 6 / 8 |
| 24 Nov 16:02 | TIL-15 | 72.0 h | 1,731 | 1,212 | 64.8 % | 12.6 (84 % of 15 s) | 0 | 0 | 659 (9 likes) | 6 / 8 |
| 24 Nov 16:02 | TIL-16 | 46.3 h | 1,659 | 1,155 | 62.3 % | 8.6 (58 % of 15 s) | 0 | 0 | 307 (3 likes) | 6 / 8 |
| 24 Nov 16:02 | TIL-17 | 19.5 h | 785 | 580 | 62.3 % | 8.5 (56 % of 15 s) | 0 | 0 | 605 (6 likes) | 6 / 8 |
| 24 Nov 16:02 | TIL-18 | 0.03 h | 0 | 0 | n/a | 0 | 0 | 0 | 0 | 6 / 8 |
| 29 Nov 11:08 | TIL-15 | 187.1 h | 1,731 | 1,212 | 64.8 % | 12.6 (84 % of 15 s) | 0 | 0 | 660 (9 likes) | 6 / 9 |
| 29 Nov 11:08 | TIL-16 | 161.4 h | 1,661 | 1,157 | 62.4 % | 8.7 (58 % of 15 s) | 0 | 0 | 392 (4 likes) | 6 / 9 |
| 29 Nov 11:08 | TIL-17 | 134.6 h | 800 | 590 | 62.4 % | 8.5 (57 % of 15 s) | 0 | 0 | 687 (7 likes) | 6 / 9 |
| 29 Nov 11:08 | TIL-18 | 115.1 h | 166 | 125 | 56.0 % | 8.0 (54 % of 15 s) | 0 | 0 | 459 (3 likes) | 6 / 9 |
| 29 Nov 11:08 | TIL-19 | 91.1 h | 565 | 419 | 63.7 % | 8.3 (55 % of 15 s) | 0 | 0 | 979 (3 likes) | 6 / 9 |
| 29 Nov 11:08 | TIL-20 | 67.1 h | 1,583 | 1,083 | 70.3 % | 10.5 (70 % of 15 s) | 0 | 1 | 1,126 (14 likes) | 6 / 9 |
| 29 Nov 11:08 | TIL-21 | 36.0 h | 1,662 | 1,145 | 60.5 % | 8.2 (55 % of 15 s) | 0 | 0 | 1,019 (15 likes) | 6 / 9 |
| 29 Nov 11:08 | TIL-22 | 19.1 h | 186 | 137 | 62.0 % | 8.9 (59 % of 15 s) | 0 | 0 | 993 (5 likes) | 6 / 9 |
| 20 Dec 10:07 | TIL-37 | 163.1 h | 1,944 | 1,260 | 69.6 % | 10.8 (72 % of 15 s) | 0 | 2 | 1,147 (9 likes) | 7 / 12 |
| 20 Dec 10:07 | TIL-38 | 139.1 h | 130 | 104 | 60.6 % | 5.9 (39 % of 15 s) | 0 | 0 | 1,008 (8 likes) | 7 / 12 |
| 20 Dec 10:07 | TIL-39 | 115.1 h | 1,359 | 1,129 | 70.3 % | 8.1 (54 % of 15 s) | 0 | 0 | 917 (7 likes) | 7 / 12 |
| 20 Dec 10:07 | TIL-40 | 91.1 h | 2 | 2 | n/a (50 %, 2 plays) | 9.3 (62 % of 15 s, 2 plays) | 0 | 0 | 1,244 (6 likes) | 7 / 12 |
| 20 Dec 10:07 | TIL-41 | 67.1 h | 763 | 608 | 63.7 % | 7.6 (51 % of 15 s) | 0 | 0 | 966 (2 likes) | 7 / 12 |
| 20 Dec 10:07 | TIL-42 | 43.1 h | 704 | 513 | 64.3 % | 8.7 (58 % of 15 s) | 3 (+1 repost) | 0 | 1,139 (6 likes) | 7 / 12 |
| 20 Dec 10:07 | TIL-43 | 19.1 h | 1,519 | 1,059 | 72.2 % | 12.4 (83 % of 15 s) | 0 | 0 | 1,038 (6 likes) | 7 / 12 |

## Findings log
- **9 Nov (run for TIL-03), reels < 48 h old, provisional:**
  1. Instagram distribution is one burst: TIL-02 went 1,771 → 1,774 views between 13:19 and 22:57 EET, TIL-01 has been flat at ~205 since its first evening. The first hours decide reach, so the 16:00 slot matters.
  2. TIL-02 reached 8.4× more accounts than TIL-01 (1,144 vs 136) but held them less (hook hold 67.5 % vs 72.4 %, watch ratio 68 % vs 80 %). E1 is not judgeable yet (n = 2, different reach pools).
  3. Zero shares, saves and comments across ~2,000 IG views: engagement, not reach, is the bottleneck. YouTube delivers similar volume (2,385 views, 1.0–1.3 % likes).
- **Today's adjustment:** E2 (yes/no comment prompt). TIL-03 was published at 00:46 EET on 10 Nov, 8 h 46 min after the 16:00 slot (the run itself started at ~22:56 EET); treat its reach as confounded by the night slot.

- **10 Nov (run for TIL-04), oldest reel 42 h, still provisional (no reel ≥ 48 h):**
  1. Hook hold and watch ratio fall with every episode: hook hold 71.9 → 67.5 → 61.3 %, watch ratio 80 → 68 → 59 % (TIL-01 → 03; median 67.5 % / 68 %). TIL-03 is the weakest on both, but it went out at 00:46 EET, so its audience pool is confounded.
  2. YouTube now out-delivers Instagram: 3,550 vs 2,143 views in total. TIL-03 took 969 YT views and 19 likes (2.0 %, best like rate) in 12.5 h despite the night slot, while IG gave it 160 views. IG reach stays a one-burst lottery (TIL-02 1,146 accounts, TIL-01 137, TIL-03 111).
  3. Still zero shares, saves and comments on IG across 2,143 views (E2 so far: 0 comments on 160 views, too small to judge).
- **Today's adjustment:** E3 (flash-forward cold open + number hook) aimed at KPI #1, hook hold. Everything else unchanged (16.5 s, one-tap comment prompt kept for E2). TIL-04 went out at 19:00 EET, 3 h after the 16:00 slot (the run stalled during the pre-publish wait), so its reach is partly confounded too.

- **11 Nov 01:55 (stats check), TIL-01/02 now ≥ 48 h:**
  1. Instagram stalls at ~110–140 accounts for every reel except TIL-02 (1,146). Hook hold alone does not explain it (TIL-01 had the best hold, 71.9 %, and the lowest reach); TIL-02's premise was the most visceral ("You can't drown in this pool"). Topic appeal looks like the reach lever; hook hold the gate.
  2. E3 shows no lift yet: TIL-04 hook hold 58.6 % at 7 h (lowest; median of 4 = 64.4 %), watch ratio 62 % (TIL-03: 59 %). Posted 3 h late, so one confounded data point; the rule says 3 reels before judging.
  3. YouTube: 4,204 views vs Instagram 2,312 (total 6,516). Whisky (TIL-01) still gains (+257 in 13 h): YouTube has a long tail, Instagram does not.
  4. E1 at 48 h (n = 1 vs 1): 15 s / speed 1.10 held better (72 % hold, 80 % watch) than 16.5 s / speed 1.00 (67.5 %, 68 %), and TIL-03/04 keep falling. Not reverting: the slower, longer format is Claudio's explicit request. Flagged to him as a decision.

NEXT BUILD INSTRUCTION (from 11 Nov 01:55 check): keep E3 (cold open on the climax + number/claim hook) and E2 (one-tap comment prompt) for TIL-05; change nothing else. Publish on time at 16:00 (two of the last three reels were late, which confounds every comparison). Topic: the queue's next item is fine; when choosing between equivalent premises, prefer the most visceral one (familiar danger, "you can't…" claim).

- **11 Nov (Claudio's decisions):** (1) a daily light stats check now runs at 11:07 EET and writes the NEXT BUILD INSTRUCTION; (2) test going back to 15 s / speed 1.10 (E4); (3) buffer-first publishing: the daily run publishes the reel in EPISODES.md → READY TO PUBLISH at 16:00, then builds the next one into READY. E3 can no longer be judged on its own: from TIL-05 it is confounded with E4.

NEXT BUILD INSTRUCTION (from 11 Nov 01:55 check, updated after Claudio's decisions): build at 15 s / speed 1.10 (E4), keep the cold open on the climax with a claim hook (E3) and the one-tap comment prompt (E2); no other change. Prefer the most visceral premise among equivalent ones.

- **11 Nov 11:08 (daily stats check):** total 6,644 views (IG 2,312 + YT 4,332), +128 since 01:55, all from YouTube; 2 YT subscribers, IG followers not available.
  1. Instagram is frozen: 0 new views on all four reels in 9 h. Every reel's IG life is the first ~12 h; after that, only YouTube grows (whisky +49, gravity +82 in 9 h).
  2. TIL-04 (gravity, E3 cold open) is the weakest reel at a comparable age on both platforms: YT 464 at 16 h vs ~1,000–1,130 for TIL-02/03 at 12–15 h (≈ 0.45×), IG hook hold 58.6 % (lowest; median 64.4 %). One late-posted data point, and E3 is now confounded with E4 from TIL-05, so no verdict on E3.
  3. E2 (one-tap comment prompt): 0 comments on 329 IG views across TIL-03/04 (2 of 3 reels); TIL-05 completes it. Engagement is still zero on IG (0 shares, saves, comments on 2,312 views).

NEXT BUILD INSTRUCTION (from 11 Nov 11:08 check): keep current. Build TIL-06 exactly as TIL-05 (15 s / speed 1.10 for E4, cold open on the climax with a claim hook, one-tap comment prompt); no new change until E4 has 3 reels. Hypothesis unchanged: the tighter 15 s reel lifts hook hold and watch ratio above the median (64.4 % / 65 %). Publish TIL-05 on time at 16:00.

- **11 Nov 13:21 (daily production run):** total 6,746 views (IG 2,312 + YT 4,434), +102 since 11:08, all YouTube.
  1. YouTube's long tail reaches older reels unevenly: honey (TIL-03) jumped 969 → 1,060 in 2 h after being flat for a day, while gravity (TIL-04) stayed at 464. Instagram is unchanged for every reel (frozen after ~12 h).
  2. No new IG evidence: still 0 shares, saves and comments on 2,312 views; TIL-05 (first E4 reel, posting 16:00 today) is the next data point.
- **TIL-05 published on time** at 16:00:15 EET (Make exec 1ab7499172db4e17a0eb3da4fd74e9fb, IG DfmpWn_pbJK, YT YFPL9A8-KX0): first E4 reel and the first post exactly in the slot, so it is also the first clean timing data point. E2 is now complete (3 reels); judge it at 48 h (13 Nov).
- **Adjustment applied:** none (NEXT BUILD INSTRUCTION "keep current" followed). TIL-06 built exactly like TIL-05: 15 s / speed 1.10 (E4), cold open on the climax with a claim hook (E3: the finish-line sprint, "A marathon in two minutes."), one-tap comment prompt (E2 style: "Could anyone survive the first kilometre? Yes or no"). Topic: queue #5/#6 skipped for #7 (marathon at the speed of sound), the most visceral premise with every number computable; friction-off still lacks a clean number per beat.

- **12 Nov 11:08 (daily stats check):** total 8,704 views (IG 2,956 + YT 5,748), +1,958 since 11 Nov 13:21 (IG +644, YT +1,314); YT subscribers 2 → 3; IG followers not available.
  1. TIL-05 (pasta on Mars, first on-time 16:00 post, first E4 reel) is the 2nd-best IG reel: 644 views / 465 accounts at 19 h, 3.1× the IG median (207) and 4× TIL-03/04; YT 1,117 at 19 h, in line with TIL-01/02 (~1,130–1,250 at 18–25 h). Reach improved, retention did not: hook hold 60.7 % (median of 5 = 61.3 %), watch ratio 61 % (median 62 %). The lift looks like slot/topic, not the 15 s format; n = 1, so E4 is not judged yet.
  2. Retention has not recovered with E4: 15 s / 1.10 alone did not bring hook hold back to TIL-01's 72 %. The open is now the suspect (the last three reels all open on a cold-open/claim and all sit at 59–61 %).
  3. Engagement is still zero: 0 shares, 0 saves, 0 comments on 2,956 IG views; E2 (one-tap yes/no prompt) has 0 comments on 973 IG views over its 3 reels → provisional fail, final read at 48 h tomorrow (13 Nov).

NEXT BUILD INSTRUCTION (from 12 Nov 11:08 check): keep current. Build TIL-07 exactly like TIL-05/06 (15 s / speed 1.10, cold open on the climax with a claim hook, one-tap comment prompt): TIL-07 is E4's third reel, so no new change. Topic: prefer a familiar everyday object or act in an impossible setting (pool, pasta: the two best IG reaches); from the queue, #13 basketball on the Moon or #6 shrunk to 1 cm, whichever has every number verifiable. Publish TIL-06 on time at 16:00 (on-time posting is the one variable that coincided with better reach). Planned next change after E4's read (14 Nov): retention (hook) or engagement (prompt), decided on the data.

- **12 Nov 13:16 (daily production run):** total 8,742 views (IG 2,982 + YT 5,760), +38 since 11:08; YT subscribers 3; IG followers not available.
  1. TIL-05 is the only reel still gaining on Instagram after 12 h (644 → 670 views, 465 → 486 accounts in 2 h, hook hold 60.5 %, watch ratio 60 %); every older reel stayed frozen. A slow IG tail exists only for the on-time 16:00 post, a further hint that the slot matters.
  2. YouTube was flat in the last 2 h (+38 views in total, TIL-05 unchanged at 1,117): YT counts appear to refresh in batches, so compare YT only across captures ≥ 12 h apart.
  3. Engagement still zero: 0 shares, 0 saves, 0 comments on 2,982 IG views.
- **TIL-06 published on time** at 16:00:07 EET (Make exec a1872f54522c4a3bb9f041704b30fdf7, SUCCESS, 5 operations; IG DfpOOiYlRDP, YT nV-sE7p3f4w): second consecutive on-time post from the READY buffer; E4 reel 2 of 3.
- **Adjustment applied:** none (NEXT BUILD INSTRUCTION "keep current" followed). TIL-07 built exactly like TIL-05/06: 15 s / speed 1.10 (E4's third reel), cold open on the climax with a claim hook ("You'd jump over the hoop.", player hovering 6 m up, feet above the rim), one-tap comment prompt ("Could you still sink a free throw up there? Yes or no"). Topic: queue #13 basketball on the Moon (familiar everyday act in an impossible setting, every number verifiable; set in an air-filled dome so no suit is needed and the free-throw range includes air drag).

- **13 Nov 08:10 (Claudio's creative-director brief, BRIEF.md):** campaign log started (CAMPAIGN_LOG.md: checkpoints 24 h / 72 h / 7 d, competitor group via Make 8550000, experiment backlog). Competitor check: over-performers in the peer group are about the viewer's own body, mind or food; space "what ifs" sit at the median. E2 stopped (0 comments on ~1,000 IG views). Caption v2 from TIL-08.

NEXT BUILD INSTRUCTION (from 13 Nov 08:10 brief run): build TIL-08 as E5: premise with stakes for the viewer's own body or an everyday object/food (queue reordered: shrunk to 1 cm, pool of olive oil, coffee the size of a lake lead). Keep 15 s / 1.10, cold open on the climax, 16:00. Caption v2 (see CAMPAIGN_LOG.md → Decisions): no yes/no prompt, no "Follow … for more"; one share line + one series line + disclaimer. Write episodes/NN-<slug>/brief.md with the BRIEF.md §6 deliverables (5 hooks + winner, timestamped script, evidence table, 2 alternative openings, experiment record). Primary metric: IG reach at 24 h vs baseline 136 accounts.

- **13 Nov 11:08 (daily stats check):** total 8,985 views (IG 3,207 + YT 5,778), +243 since 12 Nov 13:16 (IG +225: TIL-06 +183, TIL-05 +42; YT +18). Followers IG 1 / YT subs 3 (unchanged). Competitor check not due (Mon/Thu).
  1. **YouTube stalled channel-wide (confidence medium):** +18 views in ~21 h across all six Shorts, and TIL-06 has **5 YT views at 19 h** vs a 24 h median of 1,118 (TIL-01..05 all had 380–1,250 by 7–25 h). Channel views (5,778) equal the sum of the six videos, so the API is consistent; YT batch-refresh lag cannot explain 21 h. Cause not visible from the API (possible: limited distribution / visibility or "made for kids" setting on the TIL-06 upload, or a channel-level throttle). Needs a check in YouTube Studio by Claudio.
  2. **TIL-06 IG (marathon, non-body premise):** 183 views / 117 accounts at 19 h = 0.86× the 24 h reach baseline (136), flat since ~16 h. Best retention since TIL-01 (hook hold 63.9 %, watch ratio 69 %) but no reach: consistent with the E5 hypothesis that topic, not retention, gates IG reach (n = 1, low confidence).
  3. TIL-05 (pasta) is the only reel with an IG tail (670 → 712 views, 486 → 517 accounts in 21 h). Engagement still zero: 0 shares, 0 saves, 0 comments on 3,207 IG views (likes 20 total).
- E4 early read (verdict 15 Nov, TIL-07 still unpublished): TIL-05 hook 60.8 % / watch 62 %, TIL-06 63.9 % / 69 % vs median of 6 reels 62.6 % / 65 %: no clear lift yet.

NEXT BUILD INSTRUCTION (from 13 Nov 11:08 check): keep current. Build TIL-08 as E5 exactly as set in the 13 Nov 08:10 instruction (first queue topic A "shrunk to 1 cm", caption v2, 15 s / 1.10, cold open, 16:00); no extra variable. After publishing TIL-07 at 16:00, confirm the YouTube upload is public and record its first YT count; if TIL-07 also stays < 50 YT views by the next check, YouTube distribution is broken, not the content.

- **13 Nov 13:15 (daily production run):** total 8,986 views (IG 3,207 + YT 5,779), +1 since 11:08 (YT); IG followers 1, YT subscribers 3.
  1. Instagram is frozen on all six reels (identical counts to the 11:08 capture); TIL-06 (marathon) ends its IG burst at 117 accounts (0.86× the 136 baseline) despite the best retention since TIL-01 (hook hold 63.9 %, watch ratio 69 %). Retention without a body/food premise did not buy reach (n = 1, low confidence; supports E5).
  2. YouTube still stalled: TIL-06 at 5 views at 21 h. The publishing scenario (8451092) uploads with privacyStatus = public, selfDeclaredMadeForKids = false, notifySubscribers = true, containsSyntheticMedia = true, category 28: identical for TIL-01..05, which all got 380–1,250 views in the first day, so the Make settings are not the cause. Remaining suspects are on YouTube's side (Studio restrictions/visibility on nV-sE7p3f4w, or a channel-level distribution drop). TIL-07 at 16:00 is the test.
  3. Engagement unchanged: 0 shares, 0 saves, 0 comments on 3,207 IG views (likes 20).
- **Adjustment applied:** none beyond the NEXT BUILD INSTRUCTION (E5 started): TIL-08 = queue topic A "shrunk to 1 cm tall", 15 s / 1.10, cold open on the hook image (balance already tipping toward the raindrop at t = 0), caption v2, brief in episodes/08-shrunk-1cm/brief.md. Today's numbers do not contradict the instruction.

- **14 Nov 11:08 (daily stats check):** total 10,312 views (IG 3,384 + YT 6,928), +1,326 since 13 Nov 13:15 (IG +177, all TIL-07; YT +1,149: TIL-07 +894, TIL-05 +259). IG followers 1 / YT subs 3 (unchanged: zero follower conversion so far). Competitor check not due (Mon/Thu). TIL-07 publish confirmed: Make exec 4a57507ad5da42e08b9b204da522ad07 SUCCESS (ended 16:01:14 EET), IG Dfry8LwiPLm, YT CH-vb3eFBFI.
  1. **YouTube is not broken channel-wide (confidence medium-high):** TIL-07 took 894 YT views in 19 h (0.80× the 24 h median 1,118) and TIL-05 resumed (+259). TIL-06 is the only stuck video: 8 YT views at 43 h. The problem is specific to nV-sE7p3f4w (same upload settings as every other reel), so the Studio check on that one video is still Claudio's decision; nothing to change in the pipeline.
  2. **TIL-07 (basketball on the Moon, space premise) has the weakest retention ever:** hook hold 55.6 % (median of 7 = 61.3 %), watch ratio 53 % (median 62 %); IG reach 124 = 0.91× baseline 136 at 19 h. Second consecutive non-body premise at/below baseline reach (TIL-06 0.86×). Supports E5's topic hypothesis (n = 2 negatives vs 2 body/food positives; low-medium confidence).
  3. **E4 provisional (verdict at 48 h, 15 Nov):** the three 15 s / 1.10 reels (TIL-05/06/07) hold 60.1 % hook / 61 % watch on average vs 62.5 % / 63 % for the three 16.5 s / 1.00 reels (TIL-02..04): no lift. IG counts freeze after ~12 h, so this is unlikely to change. Length is Claudio's standing rule: decision for him (keep 15 s for simplicity, or accept that length is not the lever and move the next experiment to the opening/topic). Engagement still 0 shares / 0 saves / 0 comments on 3,384 IG views.

NEXT BUILD INSTRUCTION (from 14 Nov 11:08 check): keep current. E5 is running (TIL-08 publishes at 16:00 today = reel 1 of 3); build TIL-09 as E5 reel 2: queue topic B (pool of olive oil) or D (toast on Venus), whichever has every number verified; 15 s / 1.10, cold open on the hook image, caption v2, 16:00. No new variable until E5 has 3 reels (TIL-08..10, review 18 Nov after TIL-10's 24 h). Primary metric: IG reach at 24 h vs baseline 136 accounts; secondary: hook hold vs median 61.3 %.

- **14 Nov 13:12 (daily production run):** total 10,313 views (IG 3,385 + YT 6,928), +1 since 11:08 (IG, TIL-07); IG followers 1, YT subscribers 3.

| Reel | Age | IG views | IG reach | Hook hold | Avg watch | Watch ratio | Shares / saves | YT views |
|---|---|---|---|---|---|---|---|---|
| TIL-01 whisky | 6.0 d | 207 | 137 | 71.9 % | 12.0 s | 80 % | 0 / 0 | 1,736 |
| TIL-02 mercury | 5.9 d | 1,776 | 1,146 | 67.5 % | 11.2 s | 68 % | 0 / 0 | 1,230 |
| TIL-03 honey | 4.6 d | 160 | 111 | 61.3 % | 9.8 s | 59 % | 0 / 0 | 1,162 |
| TIL-04 gravity | 3.8 d | 169 | 113 | 58.6 % | 10.2 s | 62 % | 0 / 0 | 520 |
| TIL-05 pasta | 2.9 d | 712 | 517 | 60.8 % | 9.3 s | 62 % | 0 / 0 | 1,378 |
| TIL-06 marathon | 1.9 d | 183 | 117 | 63.9 % | 10.4 s | 69 % | 0 / 0 | 8 |
| TIL-07 basketball | 21.2 h | 178 | 125 | 55.2 % | 7.9 s | 52 % | 0 / 0 | 894 |
  1. No new evidence since the 11:08 check: Instagram is frozen on every reel (TIL-07 ends its burst at 125 accounts = 0.92× baseline, the third non-body premise in a row at or below baseline), YouTube counts unchanged (batch refresh). Findings from 11:08 stand; nothing contradicts the NEXT BUILD INSTRUCTION.
  2. Retention keeps sliding on the 15 s format (TIL-07 hook hold 55.2 % at 21 h, lowest ever) while reach follows topic: consistent with E5, and with E9 (open on a human body in the first frame) as the next retention test once E5 closes.
- **TIL-08 published on time** at 16:00:02 EET (Make exec 0bc079057dfb49d3b660793c3c6afba4, SUCCESS, 5 operations; IG DfuXtOHk5bT, YT H-dUAmQbBeg): E5 reel 1 of 3, first caption-v2 reel.
- **Adjustment applied:** none (NEXT BUILD INSTRUCTION followed). TIL-09 = E5 reel 2: queue B "swimming in a pool of olive oil" (chosen over D "toast on Venus": every number verified, and it is the buoyancy family of the best reel, TIL-02). 15 s / 1.10, cold open on a proof image (water vs oil tanks with the person visibly sinking; in-scene labels readable without sound), caption v2, 16:00 on 15 Nov. E5 status: running, 1 of 3 live; review 18 Nov after TIL-10's 24 h.

- **15 Nov 11:08 (daily stats check, Sunday):** total **13,498 views** (IG 4,929 + YT 8,569), **+3,185** since 14 Nov 13:12 (IG +1,544, all TIL-08; YT +1,641: TIL-08 +1,480, TIL-07 +153, TIL-05 +6, TIL-06 +1). YT subscribers 3 → **5**; IG followers 1 (unchanged). Competitor check not due (Mon/Thu). Data store 250779 trimmed (snapshots before 14 Nov, 42 records, removed; newest per media kept).

| Reel | Age | IG views | IG reach | Hook hold | Avg watch | Watch ratio | Shares / saves / comments | per 1,000 reach | YT views |
|---|---|---|---|---|---|---|---|---|---|
| TIL-01 whisky | 160 h | 207 | 137 | 71.9 % | 12.0 s | 80 % | 0 / 0 / 0 | 0 / 0 / 0 | 1,736 |
| TIL-02 mercury | 157 h | 1,776 | 1,146 | 67.5 % | 11.2 s | 68 % | 0 / 0 / 0 | 0 / 0 / 0 | 1,230 |
| TIL-03 honey | 130 h | 160 | 111 | 61.3 % | 9.8 s | 59 % | 0 / 0 / 0 | 0 / 0 / 0 | 1,162 |
| TIL-04 gravity | 112 h | 169 | 113 | 58.6 % | 10.2 s | 62 % | 0 / 0 / 0 | 0 / 0 / 0 | 520 |
| TIL-05 pasta | 91 h | 712 | 517 | 60.8 % | 9.3 s | 62 % | 0 / 0 / 0 | 0 / 0 / 0 | 1,384 |
| TIL-06 marathon | 67 h | 183 | 117 | 63.9 % | 10.4 s | 69 % | 0 / 0 / 0 | 0 / 0 / 0 | 9 |
| TIL-07 basketball | 43 h | 178 | 125 | 55.2 % | 7.9 s | 52 % | 0 / 0 / 0 | 0 / 0 / 0 | 1,048 |
| **TIL-08 shrunk 1 cm** | **19 h** | **1,544** | **1,090** | 63.1 % | 9.5 s | 64 % | 0 / **1** / 0 | 0 / 0.9 / 0 | **1,480** |
Medians (TIL-01..07): hook hold 61.3 %, watch ratio 62 %; 24 h IG reach baseline 136, YT 24 h 1,118.
  1. **Breakout: TIL-08 (E5 reel 1, "Big raindrops weigh more than you.")** — 1,090 accounts reached at 19 h = **8.0× the 136 baseline** (and ≈ TIL-02's 1,146 lifetime), 1,544 IG views; YT 1,480 at 19 h = 1.32× median, best YT start so far; first save ever; YT subs +2. Retention only ≈ median (hook 63.1 % vs 61.3 %, watch 64 % vs 62 %), so the lift is distribution/topic, not hold. Confidence: medium that "you vs a familiar object" premises drive reach (now 3 of 3 top IG reaches: mercury pool, pasta, shrunk-you; the other five premises all at 0.8–1.0× baseline), low on its size (one exceptional result is not a pattern; TIL-09/10 decide).
  2. **Follower conversion is the new bottleneck (confidence medium):** 1,090 new accounts reached and IG followers stayed at 1; 0 shares on 4,929 IG views across 8 reels. Reach can now be bought with the premise; nothing gives a viewer a reason to follow. This is the case for E7 (series teaser end card) after E5.
  3. **E4 verdict: no retention lift from 15 s / 1.10** (TIL-05..07 hook 60.0 % / watch 61 % vs 62.5 % / 63 % at 16.5 s). Length is not the lever; recommend keeping 15 s (simpler, breakout happened at 15 s). TIL-06 still stuck on YouTube (9 views at 67 h): Studio check on nV-sE7p3f4w still open for Claudio.
- Experiment ideas from finding 1 (backlog in CAMPAIGN_LOG.md): (a) E5 continues unchanged (TIL-09, TIL-10) — selected; (b) E10 hook pattern "<familiar object> weighs/is more than you" (viewer-vs-object comparison in the first line); (c) E7 series end card to convert the new reach into follows. One variable at a time: finish E5 first.

NEXT BUILD INSTRUCTION (from 15 Nov 11:08 check): keep current. E5 reel 3 = TIL-10 (built today, publishes 16 Nov 16:00): take queue item F "You, 10× taller" (new, top of queue: the viewer's own body at an impossible scale, the TIL-08 family; square-cube numbers) if every number verifies cleanly; otherwise C (coffee the size of a lake). 15 s / 1.10, cold open on a proof image, caption v2, 16:00. No other change. Primary metric: IG reach at 24 h vs baseline 136 (E5 target ≥ 272); secondary: hook hold vs median 61.3 %. E5 verdict at TIL-10's 72 h (19 Nov); next experiment candidate E7 (series teaser) to attack follower conversion.

### Production run 15 Nov 2026 (13:12–16:15 EET)
- **Snapshot 16:02:** totals 13,547 views (IG 4,930 + YT 8,617); followers IG 1 / YT 5. TIL-08 24 h checkpoint confirmed: 1,093 accounts (8.0× baseline), hook hold 63.0 %, watch ratio 63 %, 1 save. Older reels frozen on IG; TIL-07 YT +48 since 13:14.
- **Findings:** 1. No new evidence since the 11:08 check; the 11:08 findings stand (TIL-08 breakout driven by premise, not retention; follower conversion is the bottleneck). 2. TIL-07 at 48 h is the clearest non-body control: 125 accounts (0.92× baseline) with the lowest hook hold (55.2 %), consistent with E5. Confidence unchanged (low–medium).
- **Adjustment applied:** none (NEXT BUILD INSTRUCTION followed). TIL-10 = E5 reel 3: queue F "You, 10× taller" (every number verified: Haldane 1926; Biewener 1991 peak bone stress 40–80 MPa, safety factor ≈3–4). 15 s / 1.10, cold open on a proof image (17.5 m giant running past rooftops, red shins), caption v2, 16:00 on 16 Nov. E5 status: running, 2 of 3 live (TIL-08, TIL-09); verdict 19 Nov at TIL-10's 72 h.

- **16 Nov 11:09 (daily stats check, Monday):** total **18,496 views** (IG 8,202 + YT 10,294), **+4,949** since 15 Nov 16:02 (IG +3,272: TIL-09 +3,259, older reels +13; YT +1,677: TIL-09 +1,384, TIL-08 +177, TIL-07 +114, TIL-02 +1, TIL-06 +1). **IG followers 1 → 4** (first growth), YT subscribers 5 → 6. Competitor check done (CAMPAIGN_LOG.md, group change −physicsfun +astrumspace). Data store 250779 trimmed 98 → 68.

| Reel | Age | IG views | IG reach | Hook hold | Avg watch | Watch ratio | Shares / saves / comments | per 1,000 reach | YT views |
|---|---|---|---|---|---|---|---|---|---|
| TIL-01 whisky | 184 h | 208 | 138 | 71.3 % | 11.9 s | 80 % | 0 / 0 / 0 | 0 / 0 / 0 | 1,736 |
| TIL-02 mercury | 181 h | 1,777 | 1,148 | 67.5 % | 11.2 s | 68 % | 0 / 0 / 0 | 0 / 0 / 0 | 1,231 |
| TIL-03 honey | 154 h | 161 | 112 | 61.6 % | 9.8 s | 60 % | 0 / 0 / 0 | 0 / 0 / 0 | 1,162 |
| TIL-04 gravity | 136 h | 170 | 114 | 58.0 % | 10.1 s | 61 % | 0 / 0 / 0 | 0 / 0 / 0 | 520 |
| TIL-05 pasta | 115 h | 714 | 519 | 60.7 % | 9.3 s | 62 % | 0 / 0 / 0 | 0 / 0 / 0 | 1,384 |
| TIL-06 marathon | 91 h | 186 | 119 | 64.8 % | 10.4 s | 69 % | 0 / 0 / 0 | 0 / 0 / 0 | 10 |
| TIL-07 basketball | 67 h | 180 | 127 | 55.1 % | 7.9 s | 52 % | 0 / 0 / 0 | 0 / 0 / 0 | 1,210 |
| TIL-08 shrunk 1 cm | 43 h | 1,547 | 1,093 | 63.1 % | 9.5 s | 63 % | 0 / 1 / 0 | 0 / 0.9 / 0 | 1,657 |
| **TIL-09 olive oil** | **19 h** | **3,259** | **2,132** | **72.0 %** | 11.1 s | **74 %** | 0 / 0 / 0 | 0 / 0 / 0 | 1,384 |
Medians (TIL-01..08): hook hold 62.4 %, watch ratio 62.5 %; 24 h IG reach baseline 136, YT 24 h 1,118.
  1. **Breakout #2: TIL-09 ("You'd sink in olive oil.")** — 2,132 accounts at 19 h = **15.7× baseline** (≈ 2× TIL-08), and unlike TIL-08 the retention also moved: hook hold 72.0 % (first ≥ 70 % target since TIL-01), watch 74 %. Likely contributors: a 5-word counterintuitive claim about the viewer plus a side-by-side control image (water floats / oil sinks) readable without sound at t = 0 (hypothesis, n = 1 → E11 in backlog). Confidence: **medium-high** that E5 premises drive reach (2 of 2 E5 reels ≥ 2×, top 4 IG reaches all body/food; 0 of 5 non-body premises above 1.0×); low on why retention rose this time. YT is flatter (1.24× median): the YT lift from E5 is modest.
  2. **Conversion moved but is still the bottleneck (medium):** first follows (IG +3, ≈ 1.4 per 1,000 TIL-09 reach; YT +1). Still 0 shares on 8,202 IG views and 1 save total. A reach of 2,000+ accounts per reel is now the norm for E5 premises; the reason to follow is the gap → E7.
  3. **Competitors (medium):** food/body/"you" stakes over-perform again at every size (zackdfilms food companies 2.0×, baby survives 2.2×; kurzgesagt processed food 4.4×); space topics sit at median, also on the new small peer astrumspace (31.6 k, median 2.5 k, no over-performer). New angle to test later: survival framing (E12).
- Experiment ideas from finding 1–2 (backlog in CAMPAIGN_LOG.md): (a) **E7 series teaser end card — selected** (attacks the bottleneck, keeps the proven topic rule constant); (b) E11 side-by-side control image at t = 0 as an opening rule (hook hold); (c) E12 survival framing for body premises (reach). E5 has all 3 reels built/published, so its measurement is not disturbed: TIL-11 keeps the E5 topic rule and changes only the ending.

NEXT BUILD INSTRUCTION (from 16 Nov 11:09 check): start **E7** with TIL-11 (built today, publishes 17 Nov 16:00). Topic: queue **G "your breath on Everest's summit"** (body; reordered to the top; verify summit pressure ≈ ⅓ atm and the time-of-useful-consciousness number before use, hedge; if it does not verify cleanly, take H, then D). Keep everything else as TIL-09/10: 15 s / 1.10, cold open on a proof image readable without sound (side-by-side control vs impossible if the premise allows), caption v2, ⚠️ disclaimer on caption + card, 16:00. **The one change:** the last ~1.5 s (after THE REAL SCIENCE card, or merged into it if 15 s does not allow) shows a clean end card "TOMORROW: <next premise in ≤ 5 words>" (e.g. "TOMORROW: TOAST ON VENUS"), and the caption's series line names the same premise ("Tomorrow: toast on Venus."), replacing "A new impossible experiment every day."; no "follow" wording. Name only a premise whose numbers the run has already checked (default D toast on Venus); the named premise is then binding for TIL-12. Primary metric: IG followers + YT subscribers gained per 1,000 IG reach in the 24 h after the post vs baseline ≈ 0.9 (TIL-08+09); secondary: IG reach at 24 h vs E5 median (1,613) and hook hold vs 62.4 %. Review: first read 18 Nov, verdict after TIL-13's 72 h (22 Nov). E5 verdict 19 Nov unchanged.

### Production run 16 Nov 2026 (13:14–19:05 EET)
- **Snapshot 17:54 CET (18:54 EET):** totals **18,528 views** (IG 8,226 + YT 10,302); followers IG 4 / YT 6 (unchanged since 11:09). Checkpoints: TIL-09 24 h = 3,264 / 2,132 · YT 1,387 (21.2 h; 15.7× baseline, hook hold 72.1 %, watch 74 %); TIL-07 72 h = 180 / 127 · YT 1,213 (74.9 h). Older reels frozen on IG; YT batch unchanged.

| Reel | Age | IG views | IG reach | Hook hold | Avg watch | Watch ratio | Shares / saves | YT views |
|---|---|---|---|---|---|---|---|---|
| TIL-01 whisky | 192 h | 208 | 138 | 71.3 % | 11.9 s | 80 % | 0 / 0 | 1,736 |
| TIL-02 mercury | 189 h | 1,778 | 1,149 | 67.5 % | 11.2 s | 68 % | 0 / 0 | 1,231 |
| TIL-03 honey | 162 h | 161 | 112 | 61.6 % | 9.8 s | 60 % | 0 / 0 | 1,162 |
| TIL-04 gravity | 144 h | 170 | 114 | 58.0 % | 10.1 s | 61 % | 0 / 0 | 520 |
| TIL-05 pasta | 123 h | 715 | 520 | 60.8 % | 9.3 s | 62 % | 0 / 0 | 1,384 |
| TIL-06 marathon | 99 h | 186 | 120 | 64.8 % | 10.4 s | 69 % | 0 / 0 | 10 |
| TIL-07 basketball | 75 h | 180 | 127 | 55.1 % | 7.8 s | 52 % | 0 / 0 | 1,213 |
| TIL-08 shrunk 1 cm | 51 h | 1,548 | 1,093 | 63.0 % | 9.5 s | 63 % | 0 / 1 | 1,658 |
| TIL-09 olive oil | 27 h | 3,278 | 2,144 | 72.1 % | 11.1 s | 74 % | 0 / 0 | 1,388 |
| TIL-10 10× taller | 1 h | 2 | 0 | n/a | n/a | n/a | 0 / 0 | 0 |
- **Findings:** 1. No new evidence vs the 11:09 check (IG frozen after ~20 h; TIL-09 +19 views/+12 accounts). 11:09 findings stand. 2. **TIL-10 went out 2 h 52 min late** (process failure, see CAMPAIGN_LOG decisions); all four earlier late posts reached ~110–140 accounts, so TIL-10 is a confounded E5 data point (confidence in E5 rests on TIL-08/09: medium-high, unchanged).
- **Adjustment applied:** none (NEXT BUILD INSTRUCTION followed). TIL-11 = queue G "Your breath on Everest's summit", E7 reel 1: end card "TOMORROW: TOAST ON VENUS" (13.45–15 s, under THE REAL SCIENCE card) + caption series line "Tomorrow: toast on Venus."; everything else as TIL-09/10 (15 s / 1.10, side-by-side proof image at t = 0, caption v2, disclaimer on caption + card). E7 status: reel 1 built, publishes 17 Nov 16:00; baseline ≈0.9 follows per 1,000 IG reach; first read 18 Nov. **Binding:** TIL-12 = toast on Venus.

- **17 Nov 11:28 EET (daily stats check, Tuesday, light run):** total **21,211 views** (IG 9,756 + YT 11,455), **+2,683** since 16 Nov 17:54 CET (IG +1,530: TIL-10 +1,527, TIL-09 +3; YT +1,153: TIL-10 +1,087, TIL-09 +43, TIL-08 +12, TIL-07 +7, TIL-02 +2). IG followers 4 → **6**, YT subscribers 6. Make runs 8451991 exec 6d736234… and 8451995 exec 4fd7ef7c… SUCCESS. Competitors not due.

| Reel | Age | IG views | IG reach | Hook hold | Avg watch | Watch ratio | Shares / saves / comments | per 1,000 reach | YT views / likes |
|---|---|---|---|---|---|---|---|---|---|
| TIL-01 whisky | 208 h | 208 | 138 | 71.3 % | 11.9 s | 80 % | 0 / 0 / 0 | 0 / 0 / 0 | 1,736 / 17 |
| TIL-02 mercury | 206 h | 1,778 | 1,149 | 67.5 % | 11.2 s | 68 % | 0 / 0 / 0 | 0 / 0 / 0 | 1,235 / 9 |
| TIL-03 honey | 179 h | 161 | 112 | 61.6 % | 9.8 s | 60 % | 0 / 0 / 0 | 0 / 0 / 0 | 1,162 / 19 |
| TIL-04 gravity | 160 h | 170 | 114 | 58.0 % | 10.1 s | 61 % | 0 / 0 / 0 | 0 / 0 / 0 | 520 / 9 |
| TIL-05 pasta | 139 h | 715 | 520 | 60.8 % | 9.3 s | 62 % | 0 / 0 / 0 | 0 / 0 / 0 | 1,384 / 16 |
| TIL-06 marathon | 115 h | 186 | 120 | 64.8 % | 10.4 s | 69 % | 0 / 0 / 0 | 0 / 0 / 0 | 10 / 0 |
| TIL-07 basketball | 91 h | 180 | 127 | 55.1 % | 7.8 s | 52 % | 0 / 0 / 0 | 0 / 0 / 0 | 1,220 / 15 |
| TIL-08 shrunk 1 cm | 67.5 h | 1,548 | 1,093 | 63.0 % | 9.5 s | 63 % | 0 / 1 / 0 | 0 / 0.9 / 0 | 1,670 / 9 |
| TIL-09 olive oil | 43.5 h | 3,281 | 2,147 | 72.1 % | 11.1 s | 74 % | 0 / 0 / 0 | 0 / 0 / 0 | 1,431 / 7 |
| **TIL-10 10× taller** | **16.6 h** | **1,529** | **1,073** | 61.1 % | 9.0 s | 60 % | 0 / 0 / 0 (1 repost) | 0 / 0 / 0 | **1,087** / 9 |
Medians (TIL-01..09): hook hold 63.0 %, watch ratio 63 %; 24 h IG reach baseline 136 (TIL-01..05); E5 median IG reach ≈ 1,093 (TIL-08..10); YT 24 h median 1,118.
  1. **E5 now 3 of 3 (confidence high for direction, medium for size):** TIL-10 reached 1,073 accounts at 16.6 h = 7.9× baseline, ≈ TIL-08, with median retention (hook 61.1 %, watch 60 %). Body/"you" premises reach 1,000–2,100 accounts; all five non-body premises 112–520. Formal verdict 19 Nov (IG freezes after ~20 h, so expected: retain as rule, pending one retest window under E7).
  2. **Late posting was not the reach killer (confidence medium, n = 1 counter-example):** TIL-10 went out at 18:52 and still hit 7.9×; the earlier "late = ~110 accounts" pattern coincided with non-body premises (TIL-03/04), and TIL-02 (21:52) reached 1,146. The 16:00 slot stays (Claudio's rule; on time remains the default and removes a confound) — no decision needed now, flagged as information.
  3. **Retention is the next ceiling, not reach (medium):** only TIL-09 (side-by-side proof image, 72 %) broke the 70 % hook target; TIL-08/10 sit at 61–63 % with the same topic rule. Supports E11 (side-by-side control image at t = 0) as the next experiment after E7. Conversion still thin: IG +2 followers on 1,073 TIL-10 accounts (1.9 per 1,000), 0 shares on 9,756 IG views.
- Experiment status: E5 3/3 measured at ≥ 16 h, verdict 19 Nov. **E7 running** (TIL-11 today 16:00 = reel 1; control baseline updated with TIL-10: IG followers +5 over 4,313 accounts reached by TIL-08..10 ≈ 1.2 per 1,000; first read 18 Nov). Ideas from finding 3 (backlog): (a) E11 side-by-side control vs impossible at t = 0 as a fixed opening rule — next candidate after E7; (b) E9 human body part in frame at t = 0; (c) E10 viewer-vs-familiar-object hook line. No change while E7 runs.

NEXT BUILD INSTRUCTION (from 17 Nov 11:28 check): keep current. E7 is running (TIL-11 publishes today 16:00 from READY = reel 1). Build **TIL-12 = queue D "Making toast on Venus"** (binding: named on TIL-11's end card and caption; verify bread charring temperature and NASA Venus surface numbers, hedge), as E7 reel 2: same end card "TOMORROW: <next premise in ≤ 5 words>" + matching caption series line, naming a premise whose numbers the run has checked (default H "your weight on every planet", binding for TIL-13). Everything else as TIL-11: 15 s / 1.10, cold open on a side-by-side proof image readable without sound where the premise allows (e.g. EARTH toaster vs VENUS toaster), caption v2, ⚠️ disclaimer on caption + card, **16:00 on time** (send in short separate calls, never inside one blocking wait). Primary metric: IG followers + YT subscribers per 1,000 IG reach in the 24 h after each E7 post vs control ≈ 1.2 (IG, TIL-08..10); secondary: IG reach at 24 h vs E5 median 1,093, hook hold vs 63.0 %. Verdict after TIL-13's 72 h (22 Nov).

### Production run 17 Nov 2026 (13:12–20:50 EET)
- **Snapshot 18:44 CET (19:44 EET):** totals **21,233 views** (IG 9,767 + YT 11,466); followers IG 6 / YT 6. Make 8451991 exec 94c8bdc9… and 8451995 exec 67372d35… SUCCESS. Checkpoints filled: TIL-10 24 h = 1,534 / 1,078 · YT 1,094 (24.9 h); TIL-08 72 h = 1,548 / 1,093 · 1,670 (69.2 h); TIL-04 7 d = 171 / 115 · 520 (168.7 h).

| Reel | Age | IG views | IG reach | Hook hold | Avg watch | Watch ratio | Shares / saves | YT views |
|---|---|---|---|---|---|---|---|---|
| TIL-01 whisky | 216 h | 209 | 138 | 70.8 % | 11.9 s | 79 % | 0 / 0 | 1,736 |
| TIL-02 mercury | 214 h | 1,778 | 1,149 | 67.5 % | 11.2 s | 68 % | 0 / 0 | 1,237 |
| TIL-03 honey | 187 h | 162 | 113 | 61.1 % | 9.7 s | 59 % | 0 / 0 | 1,162 |
| TIL-04 gravity | 168.7 h | 171 | 115 | 57.5 % | 10.0 s | 61 % | 0 / 0 | 520 |
| TIL-05 pasta | 147.7 h | 715 | 520 | 60.8 % | 9.3 s | 62 % | 0 / 0 | 1,383 |
| TIL-06 marathon | 123.7 h | 186 | 120 | 64.8 % | 10.4 s | 69 % | 0 / 0 | 10 |
| TIL-07 basketball | 99.7 h | 180 | 127 | 55.1 % | 7.8 s | 52 % | 0 / 0 | 1,213 |
| TIL-08 shrunk 1 cm | 75.7 h | 1,548 | 1,093 | 63.0 % | 9.5 s | 63 % | 0 / 1 | 1,671 |
| TIL-09 olive oil | 51.7 h | 3,284 | 2,147 | 72.1 % | 11.1 s | 74 % | 0 / 0 | 1,440 |
| TIL-10 10× taller | 24.9 h | 1,534 | 1,078 | 61.1 % | 9.0 s | 60 % | 0 / 0 | 1,094 |
| TIL-11 Everest breath | 1.0 h | 0 | 0 | n/a | n/a | n/a | 0 / 0 | 0 |
- **Findings:** 1. No new performance evidence since the 11:28 check (IG frozen on all reels ≥ 24 h; YT +11). The 11:28 findings stand (E5 3/3; retention is the next ceiling; conversion thin). 2. **Process, high confidence:** two consecutive late posts (TIL-10 +2 h 52 min, TIL-11 +3 h 44 min) both came from the long production session stalling before the 16:00 send, not from the build. Publishing should not depend on that session (decision for Claudio, see CAMPAIGN_LOG).
- **Adjustment applied:** none (NEXT BUILD INSTRUCTION followed). TIL-12 = queue D "Making toast on Venus" (binding), E7 reel 2: end card "TOMORROW: YOUR WEIGHT ON JUPITER" + caption series line "Tomorrow: your weight on Jupiter."; side-by-side proof image at t = 0 (oven vs Venus thermometers), caption v2, disclaimer on caption + card. **Binding:** TIL-13 = queue H "your weight on Jupiter/every planet" (NASA gravity ratios: Moon 0.166, Mars 0.377, Jupiter 2.36). E7 status: reel 1 live (late), reel 2 in READY for 18 Nov 16:00; verdict after TIL-13's 72 h.

### Daily stats check 18 Nov 2026 (11:08 EET, Wednesday, light run)
- **Snapshot 11:08 EET** (Make 8451991 exec b1999267… and 8451995 exec 2462f0f5… SUCCESS): total **21,806 views** (IG 9,922 + YT 11,884), **+573** since 17 Nov 18:44 CET (IG +155: TIL-11 +154; YT +418: TIL-11 +403, TIL-09 +12, TIL-10 +5, TIL-08 +3). IG followers 6, YT subscribers 6 (unchanged). Competitors not due (Mon/Thu).

| Reel | Age | IG views | IG reach | Hook hold | Avg watch | Watch ratio | Shares / saves / comments | YT views |
|---|---|---|---|---|---|---|---|---|
| TIL-01 whisky | 232 h | 209 | 138 | 70.8 % | 11.9 s | 79 % | 0 / 0 / 0 | 1,736 |
| TIL-02 mercury | 229 h | 1,779 | 1,150 | 67.5 % | 11.2 s | 68 % | 0 / 0 / 0 | 1,237 |
| TIL-03 honey | 202 h | 162 | 113 | 61.1 % | 9.7 s | 59 % | 0 / 0 / 0 | 1,162 |
| TIL-04 gravity | 184 h | 171 | 115 | 57.5 % | 10.0 s | 61 % | 0 / 0 / 0 | 520 |
| TIL-05 pasta | 163 h | 715 | 520 | 60.8 % | 9.3 s | 62 % | 0 / 0 / 0 | 1,383 |
| TIL-06 marathon | 139 h | 186 | 120 | 64.8 % | 10.4 s | 69 % | 0 / 0 / 0 | 10 |
| TIL-07 basketball | 115 h | 180 | 127 | 55.1 % | 7.8 s | 52 % | 0 / 0 / 0 | 1,208 |
| TIL-08 shrunk 1 cm | 91 h | 1,548 | 1,093 | 63.0 % | 9.5 s | 63 % | 0 / 1 / 0 | 1,674 |
| TIL-09 olive oil | 67 h | 3,284 | 2,149 | 72.1 % | 11.1 s | 74 % | 0 / 0 / 0 | 1,452 |
| TIL-10 10× taller | 40 h | 1,534 | 1,079 | 61.0 % | 9.0 s | 60 % | 0 / 0 / 0 (1 repost) | 1,099 |
| **TIL-11 Everest breath** | **15.4 h** | **154** | **122** | **53.2 %** | **6.2 s** | **41 %** | 0 / 0 / 0 | **403** |
Medians (TIL-01..10): hook hold 62.1 %, watch ratio 63 %; 24 h IG reach baseline 136; E5 median ≈ 1,093; YT 24 h median 1,118.
- **Findings:**
  1. **Clear drop — TIL-11 (E5 body premise + E7 reel 1) at 15.4 h: 122 IG accounts = 0.9× the 136 baseline and 0.11× the E5 median; YT 403 = 0.37× TIL-10 at a similar age.** Hook hold 53.2 % and watch ratio 41 % are the **lowest of all 11 reels**. Confidence: medium that the weakness is real (both platforms down together, IG usually freezes after ~20 h), low on the cause (n = 1, < 48 h; not a verdict).
  2. **Likely cause = the opening, not the slot or the end card (low–medium):** the late post (19:43) is a weaker explanation because TIL-10 went out at 18:52 and still hit 7.9×, and YT (less slot-sensitive) fell in step. The E7 end card sits at 13.45 s and average watch was 6.2 s, so most viewers never saw it — it cannot explain the drop. Plausible mechanism: the first frame (sea level vs summit, breath bubbles) shows a *condition* (thin air) instead of a *visible consequence* on a familiar object; the "you'd faint" payoff only lands later. TIL-08 (balance tipping) and TIL-09 (person sinking in a labelled tank) showed the consequence moving at t = 0.
  3. **E5 is now 3 of 4, not 4 of 4:** a "you" premise is necessary but not sufficient; the opening image has to prove the claim at a glance. E7 reel 1 conversion: 0 follows on 122 accounts — unreadable at this reach.
- Experiment ideas from finding 2 (backlog): (a) **E13 consequence-in-motion at t = 0** (the familiar object visibly reacting in the first 0.5 s: needle slamming, body sinking, bread blackening) vs a static comparison; (b) E11 side-by-side control vs impossible as a fixed rule; (c) E9 a human body part in frame at t = 0. **No switch now:** E7 is running (reel 2 TIL-12 today, reel 3 TIL-13 binding) — finish it first.

NEXT BUILD INSTRUCTION (from 18 Nov 11:08 check): keep current (E7 running; one variable at a time). Build **TIL-13 = queue H "Your weight on Jupiter"** (binding: named on TIL-12's end card and caption) as E7 reel 3: end card "TOMORROW: <next premise in ≤ 5 words>" + matching caption series line, naming only a premise whose numbers the run has checked (default C coffee the size of a lake, or E ice cream on Mercury, whichever verifies). Apply the **existing** proof-image rule strictly after TIL-11's weak opening (no new variable, just the playbook): t = 0 must show the consequence already happening on a familiar object, readable without sound — e.g. two bathroom scales side by side, EARTH 70 kg vs JUPITER needle slamming to ≈165 kg (70 × 2.36; NASA, at the 1-bar level, no solid surface — say so in the science card), not a planet or a label-only frame. Everything else as TIL-12: 15 s / 1.10, caption v2, ⚠️ disclaimer on caption + card, **16:00 on time** (short separate calls). Primary metric: IG followers + YT subscribers per 1,000 IG reach in the 24 h after each E7 post vs control ≈ 1.2; secondary: IG reach at 24 h vs E5 median 1,093 and hook hold vs 62.1 %. E7 verdict after TIL-13's 72 h (22 Nov); E5 verdict 19 Nov (now 3 of 4). If TIL-12 also opens below 55 % hook hold, the next experiment after E7 is E13.

### Production run 18 Nov 2026 (13:13–16:10 EET)
- **TIL-12 published on time** 16:00:07 EET (exec f606781d… SUCCESS, IG Df4q5VSj7PI, YT kHuZS3kFJUI). **Snapshot 15:03 CET (16:03 EET)** (Make 8451991 exec d150c8b2…, 8451995 exec ce696525… SUCCESS): total **21,815 views** (IG 9,925 + YT 11,890); IG followers 6, YT subscribers 6. Checkpoints filled: TIL-05 7 d = 715 / 520 · 1,383 (168.0 h); TIL-09 72 h = 3,284 / 2,149 · 1,453 (72.0 h).

| Reel | Age | IG views | IG reach | Hook hold | Avg watch | Watch ratio | Shares / saves | YT views |
|---|---|---|---|---|---|---|---|---|
| TIL-01 whisky | 237 h | 210 | 139 | 71.0 % | 11.8 s | 79 % | 0 / 0 | 1,736 |
| TIL-02 mercury | 234 h | 1,779 | 1,150 | 67.5 % | 11.2 s | 68 % | 0 / 0 | 1,237 |
| TIL-03 honey | 207 h | 162 | 113 | 61.1 % | 9.7 s | 59 % | 0 / 0 | 1,162 |
| TIL-04 gravity | 189 h | 171 | 115 | 57.5 % | 10.0 s | 61 % | 0 / 0 | 520 |
| TIL-05 pasta | 168 h | 715 | 520 | 60.8 % | 9.3 s | 62 % | 0 / 0 | 1,383 |
| TIL-06 marathon | 144 h | 186 | 120 | 64.8 % | 10.4 s | 69 % | 0 / 0 | 10 |
| TIL-07 basketball | 120 h | 180 | 127 | 55.1 % | 7.8 s | 52 % | 0 / 0 | 1,208 |
| TIL-08 shrunk 1 cm | 96 h | 1,548 | 1,093 | 63.0 % | 9.5 s | 63 % | 0 / 1 | 1,670 |
| TIL-09 olive oil | 72 h | 3,284 | 2,149 | 72.1 % | 11.1 s | 74 % | 0 / 0 | 1,453 |
| TIL-10 10× taller | 46 h | 1,534 | 1,079 | 61.0 % | 9.0 s | 60 % | 0 / 0 | 1,104 |
| TIL-11 Everest breath | 20.3 h | 156 | 124 | 53.2 % | 6.2 s | 41 % | 0 / 0 (1 repost) | 407 |
| TIL-12 toast on Venus | 0.05 h | 0 | 0 | n/a | n/a | n/a | 0 / 0 | 0 |
- **Findings:** 1. No new performance evidence since 11:08 (IG frozen on reels ≥ 24 h; TIL-11 +2 accounts, +4 YT) — the 11:08 findings stand (TIL-11 weakest opening; E5 3 of 4). 2. **Process, high confidence:** on-time posting restored (build done 14:33, buffer hosted, send at 16:00:07 in its own call) — the README fix works when the run does not stall.
- **Adjustment applied:** none (NEXT BUILD INSTRUCTION 18 Nov 11:08 followed). TIL-13 = queue H "Your weight on Jupiter", E7 reel 3: t = 0 shows the consequence moving (JUPITER readout 100 → 165 kg, figure sagging, platform squashing) beside an EARTH 70 kg control; end card "TOMORROW: ICE CREAM ON MERCURY" + caption series line. **Binding:** TIL-14 = queue E "Ice cream on Mercury" (NASA night −180 °C checked; Tg' value still to source). E7 status: reels 1–2 live (TIL-11 late, TIL-12 on time), reel 3 in READY for 19 Nov 16:00; verdict after TIL-13's 72 h (22 Nov).

### Daily stats check 19 Nov 2026 (11:08 EET, Thursday, light run)
- **Snapshot 11:08 EET** (Make 8451991 exec ab67554d… and 8451995 exec c98e9058… SUCCESS): total **23,697 views** (IG 10,784 + YT 12,913), **+1,882** since 18 Nov 16:03 EET (IG +859: TIL-12 +858, TIL-05 +1; YT +1,023: TIL-12 +917, TIL-11 +78, TIL-10 +14, TIL-08 +9, TIL-09 +4, TIL-01 +1). IG followers 6, YT subscribers 6 (unchanged since 17 Nov). Competitors checked (Thursday): see CAMPAIGN_LOG.md.

| Reel | Age | IG views | IG reach | Hook hold | Avg watch | Watch ratio | Shares / saves / comments | YT views |
|---|---|---|---|---|---|---|---|---|
| TIL-01 whisky | 256 h | 210 | 139 | 71.0 % | 11.8 s | 79 % | 0 / 0 / 0 | 1,737 |
| TIL-02 mercury | 253 h | 1,779 | 1,150 | 67.5 % | 11.2 s | 68 % | 0 / 0 / 0 | 1,237 |
| TIL-03 honey | 226 h | 162 | 113 | 61.1 % | 9.7 s | 59 % | 0 / 0 / 0 | 1,162 |
| TIL-04 gravity | 208 h | 171 | 115 | 57.5 % | 10.0 s | 61 % | 0 / 0 / 0 | 520 |
| TIL-05 pasta | 187 h | 716 | 521 | 60.7 % | 9.3 s | 62 % | 0 / 0 / 0 | 1,383 |
| TIL-06 marathon | 163 h | 186 | 120 | 64.8 % | 10.4 s | 69 % | 0 / 0 / 0 | 10 |
| TIL-07 basketball | 139 h | 180 | 127 | 55.1 % | 7.9 s | 52 % | 0 / 0 / 0 | 1,208 |
| TIL-08 shrunk 1 cm | 115 h | 1,548 | 1,093 | 63.0 % | 9.5 s | 63 % | 0 / 1 / 0 | 1,679 |
| TIL-09 olive oil | 91 h | 3,284 | 2,149 | 72.1 % | 11.1 s | 74 % | 0 / 0 / 0 | 1,457 |
| TIL-10 10× taller | 64 h | 1,534 | 1,079 | 61.0 % | 9.0 s | 60 % | 0 / 0 / 0 (1 repost) | 1,118 |
| TIL-11 Everest breath | 39 h | 156 | 124 | 53.2 % | 6.2 s | 41 % | 0 / 0 / 0 (1 repost) | 485 |
| **TIL-12 toast on Venus** | **19.1 h** | **858** | **642** | **60.3 %** | **9.1 s** | **61 %** | 0 / 0 / 0 | **917** |
Medians (TIL-01..11): hook hold 61.1 %, watch ratio 62 %; 24 h IG reach baseline 136; E5 24 h median 1,093; YT 24 h median 1,118. Shares per 1,000 IG views: 0 (0 of 10,784 across 12 reels); saves 0.09.
- **Findings:**
  1. **E5 verdict: PASS (confidence medium).** 4 of 5 E5 reels ≥ 2× the 136 baseline at ~24 h (TIL-08 8.0×, TIL-09 15.7×, TIL-10 7.9×, TIL-11 0.9×, TIL-12 4.7× at 19.1 h; IG counts freeze after ~20 h) vs 0 of 5 non-body/food premises (0.8–1.0×); both pre-E5 body/food reels also cleared 2× (mercury 8.4×, pasta 3.8×). Competitor over-performers agree for the third check. Retained as a standing topic rule (playbook v3 candidate on Sunday); TIL-11 shows it is necessary, not sufficient.
  2. **TIL-12 is mid (low confidence, < 48 h):** 4.7× baseline but 0.59× the E5 median, hook hold 60.3 % ≈ median. Openings that showed the familiar object physically reacting (TIL-08 balance tipping, TIL-09 person sinking) held 63–72 %; a readout/condition opening (TIL-12 thermometers, TIL-11 thin air) held 53–60 %. Pattern across n = 4, two of them weak — a hypothesis, not a rule.
  3. **E7 provisional: no conversion lift (low–medium).** IG followers and YT subscribers flat at 6 / 6 across TIL-11+12 (766 accounts reached) vs ≈ 1.2 per 1,000 for the no-teaser control; average watch ≈ 9 s while the card appears at ~13.45 s, so most viewers never see it. Reel 3 (TIL-13) publishes today; verdict 22 Nov. Separately, 0 shares in 12 reels: the caption share line is not producing sends.
- Experiment ideas from finding 2: (a) **E13 consequence in motion at t = 0** — the familiar object physically reacting beside an Earth control in the first 0.5 s; (b) E10 viewer-vs-familiar-object hook line ("<object> … more than you"); (c) E9 a human body part in frame at t = 0. Plus E14 (on-screen share beat) and E15 (teaser in the first half) added from finding 3. **Selected E13** (strongest evidence: own hook-hold spread 53–72 % tracks the opening type; competitor anchors-test 4.2×). E7 is complete in production (3 reels published by today 16:00), so E13 does not overlap its measurement; the E7 end card stays unchanged as a constant until its verdict.

NEXT BUILD INSTRUCTION (from 19 Nov 11:08 check): start **E13 (reel 1 of 3) on TIL-14 = queue E "Ice cream on Mercury's night side"** (binding: named on TIL-13's end card and caption). The one variable is the opening visual: within the first 0.5 s, a familiar scoop of ice cream visibly reacts to the impossible condition beside an Earth control, readable without sound — e.g. EARTH: a spoon sinks into a soft scoop; MERCURY NIGHT −180 °C: the same spoon strikes the scoop and it shatters like glass. No thermometer/readout-only or planet-only first frame. Keep everything else as TIL-13: hook line as a claim that sounds wrong but is true, 15 s / 1.10, caption v2, ⚠️ "Don't try this." on caption + card, E7 end card "TOMORROW: <next premise>" (default C coffee the size of a lake, only if its numbers verify), 16:00 on time (short separate calls). Science: source a Tg' value for ice cream before use (Univ. of Guelph dairy e-book or a peer-reviewed source; hedge if only a range exists) and NASA Mercury night −180 °C / day 430 °C; if the glass-shatter claim cannot be sourced, show a "rock-hard, spoon bounces" consequence instead. Primary metric: hook hold vs median 61.1 % (E13 target ≥ 65 % mean over TIL-14..16); secondary: IG reach at 24 h vs E5 median 1,093. Review at TIL-16's 48 h. E7 verdict 22 Nov.

### Production run 19 Nov 2026 (13:12–16:20 EET)
- **TIL-13 published on time** 16:00:07 EET (exec bcdb68f4… SUCCESS, IG Df7PsCnDpPL, YT yABGZH8K4Yg). **Snapshot 15:03 CET (16:03 EET)** (Make 8451991 exec 0764f118…, 8451995 exec 4cfc8037… SUCCESS): total **23,826 views** (IG 10,892 + YT 12,934); IG followers 6, YT subscribers 6. Checkpoints filled: TIL-12 24 h = 966 / 744 · 920 (24.0 h); TIL-10 72 h = 1,534 / 1,079 · 1,118 (69.2 h); TIL-06 7 d = 186 / 120 · 10 (168.0 h). Snapshot store trimmed to the newest 3 captures (deleted 18 Nov 12:14 and 15:03 CET).

| Reel | Age | IG views | IG reach | Hook hold | Avg watch | Watch ratio | Shares / saves | YT views |
|---|---|---|---|---|---|---|---|---|
| TIL-01 whisky | 261 h | 210 | 139 | 71.0 % | 11.8 s | 79 % | 0 / 0 | 1,737 |
| TIL-02 mercury | 258 h | 1,779 | 1,150 | 67.5 % | 11.2 s | 68 % | 0 / 0 | 1,237 |
| TIL-03 honey | 231 h | 162 | 113 | 61.1 % | 9.7 s | 59 % | 0 / 0 | 1,162 |
| TIL-04 gravity | 213 h | 171 | 115 | 57.5 % | 10.0 s | 61 % | 0 / 0 | 520 |
| TIL-05 pasta | 192 h | 716 | 521 | 60.7 % | 9.3 s | 62 % | 0 / 0 | 1,383 |
| TIL-06 marathon | 168 h | 186 | 120 | 64.8 % | 10.4 s | 69 % | 0 / 0 | 10 |
| TIL-07 basketball | 144 h | 180 | 127 | 55.1 % | 7.8 s | 52 % | 0 / 0 | 1,208 |
| TIL-08 shrunk 1 cm | 120 h | 1,548 | 1,093 | 63.0 % | 9.5 s | 63 % | 0 / 1 | 1,679 |
| TIL-09 olive oil | 96 h | 3,284 | 2,149 | 72.1 % | 11.1 s | 74 % | 0 / 0 | 1,458 |
| TIL-10 10× taller | 69 h | 1,534 | 1,079 | 61.0 % | 9.0 s | 60 % | 0 / 0 | 1,118 |
| TIL-11 Everest breath | 44 h | 156 | 124 | 53.2 % | 6.2 s | 41 % | 0 / 0 | 502 |
| **TIL-12 toast on Venus** | **24.0 h** | **966** | **744** | **61.1 %** | **9.0 s** | **60 %** | 0 / 0 | **920** |
| TIL-13 Jupiter weight | 0.05 h | 0 | 0 | n/a | n/a | n/a | 0 / 0 | 0 |
- **Findings:** 1. **TIL-12 at 24 h = 744 IG accounts (5.5× baseline, 0.68× E5 median 1,093), hook hold 61.1 % = median** — the topic rule delivered distribution, the readout-style opening did not lift retention; consistent with the E13 rationale (confidence medium, n = 5 openings). 2. **E7 still no conversion:** IG followers / YT subscribers 6 / 6 since 17 Nov over 868 accounts reached by TIL-11+12 (0 per 1,000 vs control ≈1.2); verdict after TIL-13's 72 h on 22 Nov (low–medium). 3. YT TIL-12 920 at 24 h = 0.82× YT median 1,118 (low; YT batches).
- **Adjustment applied:** none — NEXT BUILD INSTRUCTION (19 Nov 11:08) followed: **TIL-14 = queue E "Ice cream on Mercury's night side", E13 reel 1**: t = 0 shows the consequence moving (spoon strikes the MERCURY NIGHT −180 °C scoop at 0.12 s, cracks + glassy shards by 0.3 s) beside an EARTH −18 °C control the spoon sinks into. Science sourced: NASA night −180 °C / day 430 °C / solar day 176 d; FDA freezer −18 °C; glass transition ≈ −28 to −32 °C (Physics World) and brittle glass below Tg' (Univ. of Guelph) → "shatter" kept as "cracks like glass / chips". One logged deviation: the E7 teaser names queue #10 "EARTH STOPS SPINNING" (default C coffee lake had no checkable cooling source today). **Binding:** TIL-15 = queue #10. E13 status: reel 1 in READY for 20 Nov 16:00; review at TIL-16's 48 h.

### Stats check 20 Nov 2026 11:08 EET (light run, Friday)
- Make 8451991 exec 17a30e55… and 8451995 exec d053425b… (both returned; capture 10:08 CET = 11:08 EET present for all 13 IG + 13 YT media). **Total 26,400 views (IG 12,359 + YT 14,041), +2,574 since 19 Nov 15:03 CET.** IG followers 6 (unchanged), **YT subscribers 6 → 7**. Competitors not due (Mon/Thu). Data store 250779 trimmed 100 → 52 (19 Nov 10:08 + 12:14 CET snapshots removed; newest per media kept).

| Reel | Age | IG views | IG reach | Hook hold | Avg watch | Watch ratio | Shares / saves / reposts | YT views |
|---|---|---|---|---|---|---|---|---|
| TIL-01 whisky | 280 h | 210 | 139 | 71.0 % | 11.8 s | 79 % | 0 / 0 / 1 | 1,737 |
| TIL-02 mercury | 277 h | 1,779 | 1,150 | 67.5 % | 11.2 s | 68 % | 0 / 0 / 2 | 1,237 |
| TIL-03 honey | 250 h | 162 | 113 | 61.1 % | 9.7 s | 59 % | 0 / 0 / 0 | 1,162 |
| TIL-04 gravity | 232 h | 171 | 115 | 57.5 % | 10.0 s | 61 % | 0 / 0 / 0 | 520 |
| TIL-05 pasta | 211 h | 716 | 521 | 60.7 % | 9.3 s | 62 % | 0 / 0 / 0 | 1,383 |
| TIL-06 marathon | 187 h | 186 | 120 | 64.8 % | 10.4 s | 69 % | 0 / 0 / 0 | 10 |
| TIL-07 basketball | 163 h | 180 | 127 | 55.1 % | 7.8 s | 52 % | 0 / 0 / 0 | 1,208 |
| TIL-08 shrunk 1 cm | 139 h | 1,548 | 1,093 | 63.0 % | 9.5 s | 63 % | 0 / 1 / 0 | 1,681 |
| TIL-09 olive oil | 115 h | 3,285 | 2,149 | 72.1 % | 11.1 s | 74 % | 0 / 0 / 0 | 1,464 |
| TIL-10 10× taller | 88 h | 1,534 | 1,079 | 61.0 % | 9.0 s | 60 % | 0 / 0 / 1 | 1,120 |
| TIL-11 Everest breath | 63 h | 156 | 124 | 53.2 % | 6.2 s | 41 % | 0 / 0 / 1 | 551 |
| TIL-12 toast on Venus | 43 h | 968 | 749 | 61.1 % | 9.0 s | 60 % | 0 / 0 / 0 | 928 |
| **TIL-13 Jupiter weight** | **19.1 h** | **1,464** | **1,040** | **66.1 %** | **8.6 s** | **58 %** | 0 / 0 / 2 | **1,040** |
Medians (TIL-01..12): hook hold 61.1 %, watch ratio 61 %; 24 h IG reach baseline 136; E5 24 h median 1,093; YT 24 h median 1,118. Shares: 0 of 12,359 IG views over 13 reels; saves 1.
- **Findings:**
  1. **TIL-13 (strict proof-image opening: EARTH 70 kg vs JUPITER readout racing to 165 kg with the figure sagging inside 0.65 s) = 1,040 IG accounts at 19.1 h (7.6× the 136 baseline, 0.95× E5 median; > 1,000 IG views in 24 h) and hook hold 66.1 %, the 3rd best of 13 and +5 pts on the median.** Openings where the body/object visibly reacts (TIL-08 63.0 %, TIL-09 72.1 %, TIL-13 66.1 %; mean 67.1 %) vs condition/readout-only openings (TIL-11 53.2 %, TIL-12 61.1 %; mean 57.2 %). Supports the E13 hypothesis before E13 itself starts measuring; confidence low–medium (n = 5, TIL-13 < 48 h, IG counts usually freeze after ~20 h). TIL-13 is pre-E13 evidence, not an E13 reel.
  2. **E7 (end-card teaser) heading for FAIL (low–medium):** 3 of 3 reels published; IG followers 6 → 6 and YT subs 6 → 7 since 17 Nov across 1,913 accounts reached by TIL-11..13 (≈ 0.5 per 1,000 incl. YT vs control ≈ 1.2 IG per 1,000). Avg watch 6.2–9.0 s vs card at ~13.45 s: most viewers never reach it. Verdict 22 Nov at TIL-13's 72 h; if it fails the cause is placement, which points to E15 (teaser in the first half).
  3. **Shares remain the dead metric (medium):** 0 shares on 12,359 IG views over 13 reels; the only redistribution is reposts (TIL-13: 2, total 8). The caption share line does not work; E14 (on-screen share beat) stays the next candidate after E13.
- Experiment ideas from finding 1 (backlog): (a) **E13 running** (consequence in motion at t = 0); (b) E9 human body part in frame at t = 0 — TIL-13's sagging figure suggests it compounds with E13 (later test); (c) E11 fixed side-by-side control vs impossible as the permanent opening rule after E13 passes (retest before permanent).
- **Selection: keep current** — E13 reel 1 (TIL-14) publishes today 16:00 from READY; one variable at a time, ≥ 3 reels before judging.

NEXT BUILD INSTRUCTION (from 20 Nov 11:08 check): keep current (E13 reel 2 of 3). Build **TIL-15 = queue #10 "Earth stops spinning for one second"** (binding: TIL-14 end card + caption). E13 variable unchanged: within the first 0.5 s a familiar object (and, where safe, the viewer's figure) visibly reacts beside an Earth control — e.g. NORMAL EARTH: a coffee mug standing still on a table; EARTH STOPPED: the same mug and table contents launching east at speed, readable without sound — no globe-only or speed-readout-only first frame (TIL-11/12 pattern held 53–61 %). Keep the E5 body/everyday-object framing ("you and your kitchen keep moving at 465 m/s"), safe content (objects fly; no injured people on screen), hook line as a claim that sounds wrong but is true, 15 s / 1.10, caption v2, ⚠️ "Don't try this." on caption + card, E7 end card "TOMORROW: <next premise>" unchanged as a constant until its 22 Nov verdict, 16:00 on time (short separate calls). Science: re-verify equatorial speed ≈ 465 m/s (NASA: 40,075 km / sidereal day 23.93 h) and the latitude scaling (v = 465 × cos φ; ≈ 329 m/s at 45° vs sound ≈ 343 m/s at 20 °C, so "about the speed of sound" must be stated as "close to"). Primary metric: hook hold vs median 61.1 % (E13 target ≥ 65 % mean over TIL-14..16); secondary: IG reach at 24 h vs E5 median 1,093. Review at TIL-16's 48 h (24 Nov 16:00).

## Weekly reviews
### Week 1 (8–15 Nov 2026), written 15 Nov 11:08
- Output: 8 reels published (TIL-01..08), 4 consecutive on-time 16:00 posts since TIL-05; READY buffer working (TIL-09 ready for today). Totals at 15 Nov 11:08: 13,498 views (IG 4,929 + YT 8,569); IG followers 1, YT subscribers 5.
- What worked: premises where the viewer's own body meets a familiar substance/object (mercury pool 1,146 accounts, shrunk-you 1,090 at 19 h, pasta 517); on-time 16:00 posting (every late post sat at ~110 accounts); YouTube as a steady second channel (median ~1,160 views per Short, long tail for days, IG freezes after ~12 h).
- What did not: E1 (16.5 s / slower voice) and E4 (back to 15 s / 1.10) — neither moved retention; E2 (one-tap yes/no comment prompt) — 0 comments, stopped; E3 (cold open on climax) — unresolved, confounded. Shares 0 and comments 0 across 4,929 IG views; only 1 save.
- Bottlenecks, in order: (1) follower conversion (0 IG follows from ~3,400 accounts reached); (2) sharing (0 sends); (3) hook hold stuck at 55–64 % on every reel after TIL-01 (target 70 %).
- Next week: finish E5 (TIL-09, TIL-10; verdict 19 Nov); then E7 (series teaser end card, conversion) or E9 (body in frame at t = 0, hook hold), chosen on the E5 data. Competitor check Mon 16 Nov: add 1–3 small (< 100 k) format peers.

### Playbook v2 (15 Nov 2026) — consolidates decisions already in force; supersedes v1 where different
- Format: 15 s, Kokoro `af_heart` speed 1.10 (Claudio's rule, `pipeline/config.py`); Blender primitives, 1080×1920.
- Topic (provisional rule while E5 runs): a premise with stakes for the viewer's own body or an everyday object/food; avoid pure space/abstract physics premises without a "you" angle.
- Hook: true-but-wrong-sounding claim at t = 0, proved on screen by an image readable without sound (TIL-08 balance, TIL-09 two tanks).
- Caption v2: hook line, 3–4 science lines, one share line naming a person type, one series line, "⚠️ Don't try this." line, ≤ 8 hashtags; no comment prompt, no "Follow … for more".
- **Follow invite on every reel (Claudio, 20 Nov 2026, standing rule; overrides caption v2's "no Follow … for more" and BRIEF §5's "not 'follow for more'"):** (1) video: an amber pill "FOLLOW · A NEW IMPOSSIBLE EXPERIMENT EVERY DAY" from 5.0 to 8.2 s (inside the average watch of ≈ 9 s), between the captions and Instagram's bottom UI, plus "FOLLOW @the.impossible.lab" under the TOMORROW end card — both built into pipeline/overlay.py (FOLLOW_TEXT / FOLLOW_START / FOLLOW_END / END_FOLLOW), so no per-episode work; (2) caption: the series line ends with "🔔 Follow @the.impossible.lab (or subscribe on YouTube) so you don't miss it." (this is the one CTA together with the share line; no engagement bait). Optional, only if the narration still fits the 15 s budget: a last spoken line ≤ 4 words ("Follow for tomorrow's."); never speed the voice up for it.
- Unchanged from v1: three beats with one rounded number each, twist, THE REAL SCIENCE card with the red disclaimer, series tag, word-by-word captions, safe content, verified science, 16:00 slot, buffer-first publishing.

NEXT BUILD INSTRUCTION (from 20 Nov 12:50 — Claudio's decision, added to the 20 Nov 11:08 instruction, which otherwise stands): apply the **follow invite** standing rule (Playbook v2 note, 20 Nov) to TIL-15 and every later reel: overlay.py already draws the mid-reel FOLLOW pill (5.0–8.2 s) and the end-card "FOLLOW @the.impossible.lab"; keep FACTS chips and key subjects clear of the 1440–1520 px band during 5–8.2 s; caption series line = "Tomorrow: <next premise>. 🔔 Follow @the.impossible.lab (or subscribe on YouTube) so you don't miss it." TIL-14 (READY, already rendered) carries it in the caption only. **E7 closed early as superseded** (its own read stays as recorded: no lift, card unseen at 13.45 s). **E16 started**: explicit follow invite (mid-reel pill + end card + caption) — primary metric IG followers + YT subscribers gained per 1,000 IG reach in the 24 h after each post; baseline ≈ 1.2 per 1,000 (no-teaser control TIL-08..10) and ≈ 0.5 (E7 TIL-11..13); runs as a constant alongside E13 (E13 measures hook hold in the first 3 s, the invite starts at 5 s, so the two do not overlap); review after TIL-17's 24 h (24 Nov 16:00).

### Production run 20 Nov 2026 (13:12–16:10 EET)
- **TIL-14 published on time** 16:00:04 EET (exec 5661f04e… SUCCESS, 5 operations; IG Df90gUOirkY, YT as3BaHKjHbE) — E13 reel 1 live. Snapshot 15:02 CET (16:02 EET; Make 8451991 exec 0cb393b8…, 8451995 exec eeaf317c… SUCCESS): **total 26,492 views (IG 12,440 + YT 14,052)**; IG followers 6, YT subscribers 7 (unchanged since 11:08). Snapshot rows added above.
- **Findings:** 1. **TIL-13 24 h checkpoint = 1,100 IG accounts (8.1× the 136 baseline, 1.01× E5 median 1,093), hook hold 66.0 % (+4.9 pts on the 61.1 % median), watch 58 %** — confirms the 11:08 read; the object/body-reacting opening pattern (TIL-08/09/13 mean 67.0 %) vs readout openings (TIL-11/12 mean 57.2 %) holds at 24 h (low–medium, n = 5). 2. **Conversion still flat:** 0 new IG followers and 0 new YT subs in the 5 h since 11:08; the E16 follow invite only reaches viewers from TIL-15 (video) on, so no read yet. 3. TIL-11 (72 h) and TIL-07 (7 d) are final at 124 and 127 accounts: both sit at the non-E5 baseline level, the two weakest reels of the E5/E7 era by reach.
- **Adjustment applied:** none — NEXT BUILD INSTRUCTIONS (20 Nov 11:08 + 12:50) followed: **TIL-15 = queue #10 "Earth stops spinning for one second", E13 reel 2**: frame 0 = NORMAL EARTH table (mug steaming) vs STOPPED EARTH table, whose mug, plate + apple and book launch east with streaks at 0.08 s ("MUG: 465 m/s →"); E16 in full (FOLLOW pill 5.0–8.2 s kept clear of chips/subjects, end card "FOLLOW @the.impossible.lab", caption "🔔 Follow … so you don't miss it"). Science re-verified: NASA fact sheet 6378.137 km / 23.9345 h → 465.1 m/s; × cos 45° = 328.9 m/s; sound 343 m/s at 20 °C → "near sound speed", not "at". One logged choice (not a new variable): the TIL-16 teaser names queue #16 "BOILING AN EGG ON EVEREST" (E5 food premise; C coffee lake still unverifiable). **Binding:** TIL-16 = queue #16. E13 status: reel 1 live, reel 2 in READY for 21 Nov 16:00; review at TIL-16's 48 h (24 Nov). E16 status: reel 1 (full) in READY; review after TIL-17's 24 h.

### Stats check 21 Nov 2026 11:08 EET (light run, Saturday)
- Make 8451991 exec c9abe2dd… and 8451995 exec 2fd6121c… (both returned; capture 10:08 CET = 11:08 EET present for all 14 IG + 14 YT media). **Total 28,224 views (IG 12,860 + YT 15,364), +1,732 since 20 Nov 15:02 CET** (+1,689 of it from TIL-14). IG followers 6 (unchanged since 17 Nov), YT subscribers 7 (unchanged). Competitors not due (Mon/Thu); no weekly review (not Sunday). Data store 250779: 52 records removed (20 Nov 10:08 + 12:15 CET snapshots; newest per media kept) — the listing had hit its 100-record limit before the trim.

| Reel | Age | IG views | IG reach | Hook hold | Avg watch | Watch ratio | Shares / saves / reposts | YT views |
|---|---|---|---|---|---|---|---|---|
| TIL-08 shrunk 1 cm | 163 h | 1,548 | 1,093 | 63.0 % | 9.5 s | 63 % | 0 / 1 / 0 | 1,691 |
| TIL-09 olive oil | 139 h | 3,285 | 2,149 | 72.1 % | 11.1 s | 74 % | 0 / 0 / 0 | 1,471 |
| TIL-10 10× taller | 112 h | 1,534 | 1,079 | 61.0 % | 9.0 s | 60 % | 0 / 0 / 1 | 1,122 |
| TIL-11 Everest breath | 87 h | 156 | 124 | 53.2 % | 6.2 s | 41 % | 0 / 0 / 1 | 549 |
| TIL-12 toast on Venus | 67 h | 968 | 749 | 61.1 % | 9.0 s | 60 % | 0 / 0 / 0 | 927 |
| TIL-13 Jupiter weight | 43 h | 1,552 | 1,108 | 65.9 % | 8.6 s | 58 % | 0 / 0 / 2 | 1,067 |
| **TIL-14 ice cream on Mercury (E13 reel 1)** | **19.1 h** | **413** | **295** | **68.4 %** | **7.9 s** | **52 %** | 0 / 0 / 1 | **1,276** |
TIL-01..07 unchanged vs 20 Nov (IG frozen; YT ±1; TIL-06 still 11 YT views at 211 h). Medians (TIL-01..13): hook hold 61.1 %, watch ratio 60 %; 24 h IG reach baseline 136; E5 24 h median 1,093; YT 24 h median 1,118. Shares: 0 of 12,860 IG views over 14 reels; saves 1; reposts 9.
- **Findings:**
  1. **TIL-14 decouples hold from reach (low, n = 1, < 48 h):** hook hold **68.4 %** (2nd best of 14, +7.3 pts on the median — E13's primary metric moved the right way) but IG reach **295 at 19.1 h = 0.27× the E5 median** (2.2× the old 136 baseline), and watch ratio 52 % (7.9 s), the 2nd lowest. Viewers stayed past the strike and then left before the payoff. YT went the other way: 1,276 at 19 h = 1.14× the YT median, best YT early read since TIL-08. IG counts usually freeze after ~20 h, so the reach read will barely move.
  2. **Among body/food reels, IG reach tracks watch ratio more than hook hold (low–medium, n = 7, observational):** watch ratio → 24 h reach: TIL-09 74 % → 2,149; TIL-08 63 % → 1,093; TIL-10 60 % → 1,079; TIL-12 60 % → 749; TIL-13 58 % → 1,108; TIL-14 52 % → 295; TIL-11 41 % → 124. Rank order holds except 12/13. Hook hold alone does not predict it (TIL-14 68 % → 295). Hypothesis: IG distributes on completion, so after the E13 opening the bottleneck is the 3–10 s middle (escalation/payoff), not the first second. Possible confound on TIL-14: the premise is food but framed by a planet (Mercury) — the "space framing" that sits at the median for competitors too.
  3. **E16 reel 1 (caption-only follow line on TIL-14):** IG followers 6 → 6, YT subs 7 → 7 over 295 IG accounts + 1,276 YT views — unreadable at this reach; TIL-15 today is the first full E16 reel (pill 5.0–8.2 s sits inside the 7.9–9 s average watch).
- Experiment ideas from finding 2 (backlog, E17): (a) **second escalation beat at 6–8 s** — the object's reaction gets bigger or a second familiar object reacts, inside the average watch, so the payoff does not wait for the end; (b) **payoff-first middle**: state the number that explains the shock by 5 s, then spend the rest showing the consequence (no explanation after 10 s); (c) shorter reel (e.g. 12 s) so the same watch time is a higher ratio — **this touches Claudio's 15 s / 1.10 rule, so it is a decision for him, not a lever**.
- **Selection: keep current** — E13 is at reel 1 of 3 (≥ 3 reels before judging; one variable at a time). TIL-15 (E13 reel 2 + E16 full) publishes today 16:00 from READY; TIL-16 = queue #16 egg on Everest (bound by TIL-15's end card) is E13 reel 3. E17 (a) is the next candidate once E13 is reviewed at TIL-16's 48 h (24 Nov 16:00).

NEXT BUILD INSTRUCTION (from 21 Nov 11:08 check): keep current (E13 reel 3 of 3). Build **TIL-16 = queue #16 "Boiling an egg on Everest"** (binding: TIL-15 end card "TOMORROW: BOILING AN EGG ON EVEREST"). E13 variable unchanged: within the first 0.5 s a familiar egg/pot visibly reacts beside a SEA LEVEL control (e.g. both pots at a rolling boil, the Everest egg still runny when cut / the thermometer pinned at ~70 °C while bubbling) — no mountain-only or readout-only first frame (TIL-11 Everest opening held 53 %). Keep everything else as TIL-15: E5 food/kitchen framing, hook as a claim that sounds wrong but is true, 15 s / 1.10, caption v2 with the follow line, E16 FOLLOW pill 5.0–8.2 s + end card, ⚠️ "Don't try this." on caption + card, 16:00 on time (short separate calls). Within the current format, protect the middle (finding 2): no explanation-only stretch between 3 and 10 s — keep the egg/pot on screen and changing while the number is given. Science: verify the boiling point at Everest's summit (≈ 68–71 °C at ~33–34 kPa; cite a standard source) and the egg-white/yolk setting temperatures (≈ 62–65 °C white starts, ≈ 70 °C+ yolk) and hedge to "barely cooks / stays runny" if the sources only give ranges. Primary metric: hook hold vs median 61.1 % (E13 target ≥ 65 % mean over TIL-14..16; reel 1 = 68.4 %); secondary: IG reach at 24 h vs E5 median 1,093 and watch ratio vs median 60 %. Review at TIL-16's 48 h (24 Nov 16:00).

### Production run 21 Nov 2026 (13:12–16:10 EET)
- **TIL-15 published on time** 16:00:03 EET (exec 5c5090e3… SUCCESS, 5 operations; IG DgAZSURDzAy, YT gJNJxehlwhk) — E13 reel 2 + first full E16 reel live. Make-credit rule (Claudio, 21 Nov): build used the 11:08 snapshot (2 h old); only the post-publish confirmation ran (8451991 exec d4803f27…, 8451995 exec d3a6a91a… SUCCESS, capture 15:02 CET = 16:02 EET). **Total 28,266 views (IG 12,893 + YT 15,373)**, +42 since 11:08; IG followers 6, YT subscribers 7. Snapshot rows added above (TIL-01..07/09–11 unchanged vs 11:08).
- **Findings:** 1. **TIL-14 24 h checkpoint = 327 IG accounts (0.30× E5 median 1,093), hook hold 66.7 %, watch 51 %** — E13's opening lifts the first seconds (66.7 % vs 61.1 % median) but without completion the reel did not get distributed; supports finding 2 of 11:08 (reach tracks watch ratio) (low–medium, n = 1). 2. **IG reach is final by ~20 h** on every reel (TIL-08 1,093 at 24 h = 1,093 at 7 d; TIL-12 749 at 43 h = 749 at 72 h): the 24 h checkpoint is the decisive IG read; YT keeps adding (TIL-08 YT 1,480 → 1,692 from 24 h to 7 d) (medium, n = 14). 3. E16: no conversion read yet (TIL-15 live 2 min at capture; IG 6 / YT 7 flat since 17–20 Nov).
- **Adjustment applied:** none — NEXT BUILD INSTRUCTION (21 Nov 11:08) followed: **TIL-16 = queue #16 "Boiling an egg on Everest", E13 reel 3** (binding): frame 0 = SEA LEVEL vs EVEREST stations, boiled-egg halves drop at 0.08 s and land at 0.25 s — the sea-level halves hold their dome (COOKED), the Everest half slumps and spreads (RUNNY); no mountain until line 2. Middle protected (finding 2): 3–10 s keeps the pot/egg on screen and changing every 1–2 s (2/3 of air dots vanish at 4.6 s → thermometer climbs 20 → 70 and the boil starts at 6.1 s → 80 °C "white sets" mark lights at 7.7 s → spoon taps the runny egg at 10.0/10.6 s → yolk turns matte at 12.5 s). Science: West 1983 summit 253 vs 760 mmHg (≈1/3); boiling ≈70 °C (CK-12 ~70, IFLScience 68, Antoine at 253 mmHg 71.9 → card "68–72 °C"); ovalbumin = 54 % of the white, sets ≈80 °C (IFLScience); white 60–65 °C, yolk 62–70 °C (BCcampus) → spoken "the yolk *can* set before the white" (hedged). One logged choice: TIL-17 teaser = queue #17 **"POPCORN ON MARS"** (E5 food premise; next in queue) → **binding for TIL-17**; its numbers (Mars pressure, kernel burst pressure) are verified in that build. E13 status: reels 1–2 live, reel 3 in READY for 22 Nov 16:00; verdict at TIL-16's 48 h (24 Nov 16:00). E16 status: reel 1 (full) live today, reel 2 in READY; review after TIL-17's 24 h.

### Stats check 22 Nov 2026 13:16 EET (light run, Sunday; ran ~2 h after its 11:07 slot)
- Make 8451991 exec 02856644… and 8451995 exec f5b95fc4… (both status 1; capture 12:16 CET = 13:16 EET for all 15 IG + 15 YT media). **Total 30,619 views (IG 14,628 + YT 15,991), +2,353 since 21 Nov 15:02 CET** (+1,726 IG / +583 YT from TIL-15). IG followers 6 (flat since 17 Nov), YT subscribers 7 (flat since 20 Nov). Competitors not due (Mon/Thu). Data store 250779: 56 records removed (20 Nov 15:02 + 21 Nov 10:08 CET snapshots; newest per media kept) — the 100-record listing had cut off today's YT rows before the trim.

| Reel | Age | IG views | IG reach | Hook hold | Avg watch | Watch ratio | Shares / saves / reposts | YT views |
|---|---|---|---|---|---|---|---|---|
| TIL-09 olive oil | 165 h | 3,285 | 2,149 | 72.1 % | 11.1 s | 74 % | 0 / 0 / 0 | 1,477 |
| TIL-13 Jupiter weight | 69 h | 1,562 | 1,115 | 65.5 % | 8.6 s | 57 % | 0 / 0 / 2 | 1,080 |
| TIL-14 ice cream on Mercury (E13 r1) | 45 h | 445 | 328 | 66.8 % | 7.7 s | 51 % | 0 / 0 / 1 | 1,291 |
| **TIL-15 Earth stops spinning (E13 r2, E16 r1 full)** | **21.3 h** | **1,726** | **1,211** | **64.8 %** | **12.6 s** | **84 %** | 0 / 0 / 0 (11 likes) | **583** |
Other reels unchanged vs 21 Nov 15:02 (IG frozen; YT +0–15). Medians TIL-01..14: hook hold 61.1 %, watch ratio 60 %; E5 24 h IG reach median 1,093; YT 24 h median 1,118. Shares 0 on 14,628 IG views over 15 reels.
- **Findings:**
  1. **TIL-15 = best watch ratio of 15 reels (84 %, 12.6 s avg on 15 s; previous best TIL-09 74 %) and 1,211 IG accounts at 21 h = 1.11× the E5 median (> 1,000 IG views in 24 h)**, after TIL-14's 328. Hook hold 64.8 % (E13 reels 1–2 mean 65.8 % at ~24 h vs target 65 %). The middle had a new object reacting every 1–2 s (mug → plate + apple → book). Strengthens finding 2 of 21 Nov: watch ratio → IG reach now holds on 8 body/food reels (74 % → 2,149; 84 % → 1,211; 63 % → 1,093; 60 % → 1,079; 57–60 % → 749–1,115; 52 % → 328; 41 % → 124) (medium, n = 8, observational; TIL-15 not yet 48 h). An avg watch of 12.6 s on a 15 s reel implies replays/loops are part of it.
  2. **E16 (follow invite) is not converting yet (low, n = 1 full reel):** 0 IG follows + 0 YT subs on 1,211 IG accounts + 583 YT views in 21 h, with the pill at 5.0–8.2 s now inside a 12.6 s average watch (so it was seen). Baseline ≈ 1.2 per 1,000 (TIL-08..10). Since 17 Nov: 0 net followers over ≈ 3,400 IG accounts reached (TIL-12..15). Review stays at TIL-17's 24 h (24 Nov); TIL-16 is reel 2.
  3. YT on TIL-15 is behind (583 at 21 h = 0.52× the YT median; YT refreshes in batches, compare ≥ 12 h apart) — not a drop yet; check at the 16:02 capture.
- Experiment ideas from finding 1 (backlog): (a) **E17 cascade middle** — a new familiar object reacts every 1–2 s from 3 to 10 s (TIL-15 pattern) as the tested variable; (b) **E18 loop ending** — last frame visually rhymes with frame 0 so the replay is seamless (follow end card kept, shown before the rhyme frame), to lift replays/watch ratio; (c) payoff-first middle (number by 5 s, then consequences only).
- **Selection: keep current** for TIL-17 (bound to "POPCORN ON MARS"): E13 is complete with TIL-16 and gets its verdict at TIL-16's 48 h (24 Nov); TIL-16 already applies the protected middle, so TIL-17 keeps both as constants. E17 (a) is the next variable, to start at the first build after the E13 verdict.

NEXT BUILD INSTRUCTION (from 22 Nov 13:16 check): keep current. Build **TIL-17 = queue #17 "Popcorn on Mars"** (binding: TIL-16 end card). Keep as constants: E13 opening (within 0.5 s a familiar kernel/pan visibly reacts beside an EARTH control — e.g. Earth kernels popping into fluffy popcorn vs Mars kernels that pop small/dense or just split; no planet-only or readout-only first frame), the protected middle as in TIL-15/16 (a new on-screen change every 1–2 s from 3 to 10 s while the number is given — TIL-15 cascade: 84 % watch), E5 food framing, hook as a claim that sounds wrong but is true, 15 s / 1.10, caption v2 with the follow line, E16 FOLLOW pill 5.0–8.2 s + end card, ⚠️ "Don't try this." on caption + card, 16:00 on time. Science to verify in the build: Mars surface pressure ≈ 0.6 kPa (NASA, ≈ 0.6 % of Earth); kernel pops when internal steam reaches ≈ 9 atm / ~180 °C (cite a food-science source); on Mars, water boils at ≈ 0–2 °C and the hull's pressure difference is larger, so state only what sources support (e.g. "pops early / smaller"); hedge if sources disagree; the pan heats in a pressurised habitat or note open-air assumption. Primary metric: watch ratio vs median 60 % and IG reach at 24 h vs E5 median 1,093; secondary: hook hold vs 61.1 %, E16 follows per 1,000 reach.

### Week 2 (15–22 Nov 2026), written 22 Nov 13:16
- Output: 7 reels (TIL-09..15), 2 late (TIL-10 +2 h 52, TIL-11 +3 h 44), then 5 on time in a row; READY buffer held every day (TIL-16 ready for today). Facebook Page added as a third channel (21 Nov). Totals 30,619 views (IG 14,628 + YT 15,991) vs 13,498 a week ago (+127 %); IG followers 1 → 6, YT subs 5 → 7.
- What worked: E5 body/food topic rule (verdict PASS 19 Nov); side-by-side proof openings with the object visibly reacting (E13 reels 1–2 hook hold 66.7 / 64.8 % vs 61.1 % median); a middle with continuous change (TIL-15 84 % watch).
- What did not: E7 end-card teaser (no follower lift, closed 20 Nov); hook hold alone does not drive reach (TIL-14 68 % hold, 328 accounts); shares still 0 on 14,628 IG views; follower growth stalled at 6 since 17 Nov despite the E16 invite.
- Bottlenecks, in order: (1) follower conversion (0 net follows on ≈ 3,400 accounts since 17 Nov); (2) completion/watch ratio, which decides IG distribution; (3) sharing (0).
- Next week: E13 verdict 24 Nov; E16 review 24 Nov; then E17 cascade middle. **No new playbook version:** the watch-ratio → reach link is observational (n = 8) and E17 will test it; playbook v2 + follow invite stand.

NEXT BUILD INSTRUCTION (from 22 Nov 13:20 — Claudio: "make the check weekly"; the stats/experiment check now runs Sundays only, next 29 Nov 11:07, so this instruction covers the whole week and replaces the 13:16 line where different): **TIL-17** as in the 13:16 line (Popcorn on Mars; E13 opening + protected middle as constants). **TIL-18, TIL-19, TIL-20 = E17 (cascade middle)**, the single variable: from 3 to 10 s a NEW familiar object (or a new part of the same object) visibly reacts every 1–2 s, escalating, while the number is spoken (TIL-15 pattern: mug → plate + apple → book; 84 % watch); keep E13 opening, E5 topic rule, hook style, 15 s / 1.10, caption v2 + follow line, E16 pill 5.0–8.2 s + end card, ⚠️ "Don't try this." on caption + card, 16:00 on time. Primary metric: watch ratio vs median 60 %; secondary: IG reach at 24 h vs E5 median 1,093, hook hold vs 61.1 %. **TIL-21 onward (until the 29 Nov check):** keep the TIL-20 format unchanged (no new variable). Topics: follow the queue order in EPISODES.md, each daily build binding the next one through its end card as now. Reviews moved to the weekly check of 29 Nov: E13 verdict (TIL-14..16), E16 follow-invite review (TIL-15 onward), E17 first read (TIL-18..20 at ≥ 48 h only for TIL-18/19; TIL-20 at its 24 h).

### Production run 22 Nov 2026 (17:45–19:15 EET, session started late)
- **TIL-16 published 1 h 46 min late** 17:45:56 EET (exec 6bf8b6a6… SUCCESS, 5 operations; IG DgDKLqEDmPH, YT 7OjiRahIKHk; FB exec e71b7fa5… SUCCESS) — E13 reel 3 live, slot-confounded (the scheduled session began at ~17:45). Stats: the 13:16 capture was > 3 h old, so the post-publish confirmation run served as the snapshot (17:47 EET): **total 30,628 views (IG 14,634 + YT 15,994)**; IG followers 6, YT subs 7. Medians (TIL-01..15): hook hold 63.0 %, watch ratio 61 %.
- **Findings:** 1. TIL-15 at 24 h (25.8 h) = 1,211 IG accounts with watch ratio 84 % (best of 16) — the cascade middle lifts completion and distribution (medium, observational; E17 tests it from TIL-18). 2. TIL-14 confirmed at 49.8 h: 328 accounts, hook hold 66.8 %, watch 51 % — hook hold alone does not earn reach (medium–low). 3. E16: still 0 follows on 1,211 accounts (low; review 29 Nov).
- **Adjustment applied:** none — NEXT BUILD INSTRUCTION (22 Nov 13:20) followed: **TIL-17 = queue #17 "Popcorn on Mars"** with E13 opening (EARTH vs MARS pans popping from 0.08 s, Mars flakes visibly 2× volume) and protected middle as constants (air dots vanish 4.5 s → gauge 0 → 9 ATM 6.1–7.8 s → burst 8.0 s → EARTH-size flake 8.8 s → Mars flake puffs to 2× 9.7 s → duds 12.3 s); E5 food framing; caption v2 + follow line; ⚠️ on caption + card. Science: NASA Mars 6.36 mb (≈0.6 % of 1,013); popcorn.org 135 psi ≈ 9 atm, 347 °F ≈ 175 °C; Quinn, Hong & Both 2005 (1/30 atm: expansion volume more than doubled, unpopped ÷5) — hedged as a lab result, Mars thinner still. Teaser binds **TIL-18 = #18 water on the Moon = E17 reel 1**. Experiment status: E13 3/3 published (verdict 29 Nov), E16 running, E17 starts TIL-18.

### Production run 23 Nov 2026 (20:30–21:25 EET, session started late)
- **TIL-17 published 4 h 32 min late** 20:31:46 EET (exec ca4871a9… SUCCESS, 5 operations; IG DgGB9LwjSoV, YT 2kRxqWRTU2c; FB exec 6d7d06c0… SUCCESS). Snapshot = Make 8451991 / 8451995 at 20:31–20:32 EET (no Monday 11:07 check under the weekly cadence).

| Reel | Age | IG views | IG reach | Hook hold | Avg watch | Watch ratio | Shares / saves | YT views |
|---|---|---|---|---|---|---|---|---|
| TIL-09 olive oil | 196 h | 3,285 | 2,149 | 72.1 % | 11.1 s | 74 % | 0 / 0 | 1,483 |
| TIL-10 10× taller | 170 h | 1,534 | 1,079 | 61.0 % | 9.0 s | 60 % | 0 / 0 | 1,123 |
| TIL-13 Jupiter weight | 100 h | 1,568 | 1,120 | 65.3 % | 8.6 s | 57 % | 0 / 0 | 1,087 |
| TIL-14 ice cream on Mercury | 76 h | 445 | 328 | 66.8 % | 7.6 s | 51 % | 0 / 0 | 1,308 |
| TIL-15 Earth stops spinning | 52 h | 1,730 | 1,212 | 64.8 % | 12.6 s | 84 % | 0 / 0 | 656 |
| **TIL-16 egg on Everest (late)** | **27 h** | **1,659** | **1,155** | **62.3 %** | **8.7 s** | **58 %** | 0 / 0 | **6** |
| TIL-17 popcorn on Mars | 0 h | 0 | 0 | – | – | – | – | 0 |
Other reels unchanged (IG frozen). Totals **32,406 views (IG 16,297 + YT 16,109)**; IG followers 6, YT subscribers 8. Medians TIL-01..16: hook hold 62.7 %, watch ratio 60 %; E5 24 h IG reach median 1,093.
- **Findings:** 1. TIL-16 at 24 h: 1,155 accounts (1.06× E5 median), hook hold 62.3 %, watch 58 % → E13 mean 64.6 % over 3 reels (target 65 %; verdict 29 Nov) (medium). 2. E5 reels cluster at ~1.1 k accounts (6 of 9); the one breakout had hook hold 72 % and watch 74 % — retention must be exceptional to leave the tier (low–medium). 3. YT anomaly: TIL-16 6 YT views at 27 h (cf. TIL-06), platform-side, IG/FB unaffected (low).
- **Adjustment applied:** none — 22 Nov 13:20 instruction followed: **TIL-18 = #18 "A glass of water on the Moon" = E17 reel 1** (cascade middle: glass boils 2.5 s → air vanishes 3.9 s → tea 4.7 s → soup 5.9 s → vase 6.9 s → four ice crusts 7.9–9.2 s → ice steams away 9.9 s → polar crater 11.8 s); E13 opening (EARTH glass calm vs MOON glass erupting from 0.08 s, iced over by ~1 s); caption v2 + follow line; ⚠️ on caption + card. Science: NASA NSSDC 3×10⁻¹⁵ bar (night); triple point 611.657 Pa; Harvard bell-jar demo; LRO Diviner < −397 °F (≈ −238 °C). Teaser binds **TIL-19 = #19 balloon on Mars (E17 reel 2)**. Experiment status: E13 complete (verdict 29 Nov), E16 running, **E17 reel 1 in READY for 24 Nov 16:00**.
- **Process risk:** the scheduled production session started +4 h 33 (22 Nov) and +7 h 18 (23 Nov) late; the buffer protects the build but not the 16:00 slot.

### Production run 24 Nov 2026 (13:12–16:20 EET, on schedule)
- **TIL-18 published on time** 16:00:03 EET (exec f31d65d0… SUCCESS, 5 operations; IG DgIHp5VDuHL, YT 7QnidzPiyQ0; FB exec c0ad2340… SUCCESS, 3 operations). A duplicate webhook delivery at 16:00:50 was stopped by the lock (exec 6c98317f… "Duplicate key") but auto-deactivated scenario 8451092; re-activated by this run. Snapshot = post-publish confirmation run 16:02 EET (no pre-publish stats run under the Make-credit rule).

| Reel | Age | IG views | IG reach | Hook hold | Avg watch | Watch ratio | Shares / saves | YT views |
|---|---|---|---|---|---|---|---|---|
| TIL-09 olive oil | 216 h | 3,285 | 2,149 | 72.1 % | 11.1 s | 74 % | 0 / 0 | 1,486 |
| TIL-13 Jupiter weight | 120 h | 1,569 | 1,122 | 65.3 % | 8.6 s | 57 % | 0 / 0 | 1,088 |
| TIL-14 ice cream on Mercury | 96 h | 445 | 328 | 66.8 % | 7.6 s | 51 % | 0 / 0 | 1,309 |
| TIL-15 Earth stops spinning | 72 h | 1,731 | 1,212 | 64.8 % | 12.6 s | 84 % | 0 / 0 | 659 |
| TIL-16 egg on Everest | 46 h | 1,659 | 1,155 | 62.3 % | 8.6 s | 58 % | 0 / 0 | 307 |
| **TIL-17 popcorn on Mars (late)** | **19.5 h** | **785** | **580** | **62.3 %** | **8.5 s** | **56 %** | 0 / 0 | **605** |
| TIL-18 water on the Moon | 0 h | 0 | 0 | – | – | – | – | 0 |
Totals **34,111 views (IG 17,085 + YT 17,026)**; IG followers 6, YT subscribers 8. Medians TIL-01..16: hook hold 62.7 %, watch ratio 60 %; E5 24 h IG reach median 1,093.
- **Findings:** 1. TIL-17 at 19.5 h: 580 accounts (0.53× E5 median at a younger age; posted 4 h 32 late), retention at the medians — the off-slot post is the likeliest drag (low–medium). 2. TIL-15 72 h final: watch 84 % still the best of 17 (medium). 3. TIL-16 YT 6 → 307 at 46 h: the anomaly was batch lag (medium).
| 27 Nov 16:10 | TIL-14 | 168.2 h | 446* | 329* | 66.9 %* | 7.6* (51 % of 15 s) | 0 | 0 | 1,311 (9 likes) | 6* / 8 |
| 27 Nov 16:10 | TIL-18 | 72.2 h | 166* | 125* | 56.0 %* | 8.0* (54 % of 15 s) | 0 | 0 | 404 (3 likes) | 6* / 8 |
| 27 Nov 16:10 | TIL-19 | 48.1 h | 560* | 399* | 64.3 %* | 8.2* (54 % of 15 s) | 0 | 0 | 970 (3 likes) | 6* / 8 |
| 27 Nov 16:10 | TIL-20 | 24.2 h | n/a | n/a | n/a | n/a | n/a | n/a | 1,095 (14 likes) | n/a / 8 |
(* = IG values from the 26 Nov 16:03 capture; no IG capture on 27 Nov — Instagram token invalidated, OAuth 190.)

- **Adjustment applied:** none — 22 Nov 13:20 instruction followed: **TIL-19 = #19 "A balloon on Mars" = E17 reel 2** (E13 opening: EARTH vs MARS balloons, Mars one pops at 1.0 s; cascade middle: air vanishes 4.2 s → balloon swells 4.5 → marshmallows 6.1 → snack bag 6.8 → glove 7.5 → ×2 → ×20 8.6–10.6 → tears 10.7 → pop 11.6 → rip vs sound bars 11.8); caption v2 + follow line; ⚠️ on caption + card. Teaser binds **TIL-20 = #20 candle in space (E17 reel 3)**. Experiment status: E13 complete (verdict 29 Nov), E16 running, **E17 reel 1 live, reel 2 in READY for 25 Nov 16:00**.

### Production run 25 Nov 2026 (13:12–16:20 EET, on schedule)
- **TIL-19 published on time by the guard task** 16:00:10 EET (exec db810191… SUCCESS; IG DgKsj76qPzQ, YT MZOVYps1WYU; FB exec bcb33db0… SUCCESS) — single delivery, no duplicate; this run (fallback only) sent nothing. Snapshot = guard's post-publish capture 16:02–16:03 EET.

| Reel | Age | IG views | IG reach | Hook hold | Avg watch | Watch ratio | Shares / saves | YT views |
|---|---|---|---|---|---|---|---|---|
| TIL-09 olive oil | 240 h | 3,285 | 2,149 | 72.1 % | 11.1 s | 74 % | 0 / 0 | 1,493 |
| TIL-13 Jupiter weight | 144 h | 1,571 | 1,124 | 65.3 % | 8.6 s | 57 % | 0 / 0 | 1,089 |
| TIL-14 ice cream on Mercury | 120 h | 445 | 328 | 66.8 % | 7.6 s | 51 % | 0 / 0 | 1,309 |
| TIL-15 Earth stops spinning | 96 h | 1,731 | 1,212 | 64.8 % | 12.6 s | 84 % | 0 / 0 | 660 |
| TIL-16 egg on Everest | 70 h | 1,659 | 1,155 | 62.3 % | 8.7 s | 58 % | 0 / 0 | 387 |
| TIL-17 popcorn on Mars (late) | 43.5 h | 800 | 590 | 62.4 % | 8.5 s | 57 % | 0 / 0 | 682 |
| **TIL-18 water on the Moon (E17 r1)** | **24.0 h** | **166** | **125** | **56.0 %** | **8.0 s** | **54 %** | 0 / 0 | **388** |
| TIL-19 balloon on Mars (E17 r2) | 0 h | 0 | 0 | – | – | – | – | 0 |
Totals **34,852 views (IG 17,268 + YT 17,584)**; IG followers 6, YT subscribers 8. Medians TIL-01..17: hook hold 62.4 %, watch ratio 60 %; E5 24 h IG reach median 1,093.
- **Findings:** 1. E17 reel 1 (TIL-18) at 24 h: 125 accounts (0.11× E5 median), hook 56.0 %, watch 54 % — no completion lift; the drop starts at the opening (medium–low, n = 1). 2. Two low-pressure space premises in a row fell (TIL-17 590 at 43.5 h, TIL-18 125) — supports the 24 Nov variety rule (low–medium). 3. TIL-16 final ~1.16 k accounts; YT batch lag confirmed (387) (medium).
- **Adjustment applied:** none — 22 Nov 13:20 instruction followed (n = 1 does not clearly contradict it; TIL-20 completes E17's three reels for the 29 Nov verdict): **TIL-20 = #20 "A candle in space" = E17 reel 3** (E13 opening: EARTH teardrop vs ORBIT ball flame at 0.08 s; cascade: hot air rises vs stalls 3.4 → blue 4.2 → timers 5.5 → Earth out at 10 MIN 6.7 → orbit 45 MIN 7.7 → wax ball 8.1–9.6 → pulses 10.2 → dies 11.3 → wax fog 11.3 → warning ring 12.3); caption v2 + follow line; ⚠️ on caption + card. Teaser binds **TIL-21 = V1 toast butter-side down** (lane C, variety rule). Experiment status: E13 complete, E16 running, **E17 reel 1 weak at 24 h, reel 2 live today, reel 3 in READY for 26 Nov 16:00** — verdict 29 Nov.

NEXT BUILD INSTRUCTION (from 25 Nov 16:20 — Claudio: "Change a bit the topics. Too many comparisons in earth and planets so far"; adds to the 22 Nov 13:20 instruction, which otherwise stands until the 29 Nov check): from **TIL-21**, **no planet/space premises and no EARTH-vs-planet split screens** (EPISODES.md "No-planets rule"). TIL-21 = V1 toast butter-side down (binding: TIL-20 end card). Keep the E13 principle (the object visibly reacts at t = 0 beside a control) but the control is the normal-world version of the same scene (e.g. 75 cm table vs 3 m table), and vary the frame (before/after, scale ladder or single escalating scene are allowed, not only left/right). Keep E17 cascade middle, E5, caption v2 + follow line, E16 pill + end card, ⚠️ on caption + card, 15 s / 1.10. Rotate lanes A/B/C/D/E, never the same twice in a row. TIL-20 (candle in space) stays in READY for 26 Nov — promised by TIL-19's end card; it is the last space reel.

### Production run 26 Nov 2026 (13:12–16:20 EET, on schedule)
- **TIL-20 published on time by the guard task** 16:00:13 EET (exec 0065f1ec… SUCCESS; IG DgNRRUszoi1, YT ENb5iRVbGD4; FB exec 6c005d14… SUCCESS) — single delivery; this run (fallback only) sent nothing. Snapshot = guard's post-publish capture 16:03 EET.

| Reel | Age | IG views | IG reach | Hook hold | Avg watch | Watch ratio | Shares / saves | YT views |
|---|---|---|---|---|---|---|---|---|
| TIL-09 olive oil | 264 h | 3,285 | 2,149 | 72.1 % | 11.1 s | 74 % | 0 / 0 | 1,493 |
| TIL-13 Jupiter weight (7 d) | 168 h | 1,574 | 1,127 | 65.3 % | 8.6 s | 57 % | 0 / 0 | 1,089 |
| TIL-15 Earth stops spinning | 120 h | 1,731 | 1,212 | 64.8 % | 12.6 s | 84 % | 0 / 0 | 660 |
| TIL-16 egg on Everest | 94 h | 1,661 | 1,157 | 62.4 % | 8.7 s | 58 % | 0 / 0 | 391 |
| TIL-17 popcorn on Mars (late) | 67.5 h | 800 | 590 | 62.4 % | 8.5 s | 57 % | 0 / 0 | 682 |
| TIL-18 water on the Moon (E17 r1) | 48 h | 166 | 125 | 56.0 % | 8.0 s | 54 % | 0 / 0 | 390 |
| **TIL-19 balloon on Mars (E17 r2)** | **24.0 h** | **560** | **399** | **64.3 %** | **8.2 s** | **54 %** | 0 / 0 | **969** |
| TIL-20 candle in space (E17 r3) | 0 h | 0 | 0 | – | – | – | – | 0 |
Totals **36,398 views (IG 17,834 + YT 18,564)**; IG followers 6, YT subscribers 8. Medians TIL-01..18: hook hold 62.4 %, watch ratio 60 %; E5 24 h IG reach median 1,093.
- **Findings:** 1. E17 cascade middle, 2 reels at 24 h: watch ratio 54 % / 54 % vs median 60 % — no completion lift so far (medium-low; n = 2 and both are space/low-pressure premises, so topic is a confound). 2. TIL-19 hook hold 64.3 % (above median) and YT 969 at 24 h (best early YT since TIL-14), but IG reach 0.37× the E5 median (low–medium). 3. TIL-18 frozen at 125 accounts at 48 h (final low).
- **Adjustment applied:** none — 22 Nov 13:20 + 25 Nov 16:20 instructions followed: **TIL-21 = V1 "Does toast really land butter-side down?"** (lane C, first no-planets reel): E13 reaction at t = 0 with a normal-world control (75 cm table → 3 m table as the twist), framing varied to a single escalating scene, E17 cascade middle kept (75 CM replay 2.0 s → scales 40 g vs 4 g 3.9 s → slow-mo ½ TURN 6.1–7.5 s → 8 school tables + counter 8.1–11.1 s → table grows to 3 m 11.5 s → full turn BUTTER-UP 13.7 s); caption v2 + follow line; ⚠️ on caption + card. Science: Matthews 1995 Eur. J. Phys. 16:172 (½ turn from 0.7–1.8 m; ≈ 3 m for a full turn; Ig Nobel Physics 1996); Stewart 1995 (butter ≤ 10 % of ~40 g, negligible); Matthews 2001 schools test (62 % of almost 10,000 drops). Teaser binds **TIL-22 = V2 "All your bacteria on a scale"** (lane A; Sender, Fuchs & Milo 2016, to verify in that build). Experiment status: E13 complete, E16 running, E17 3/3 published (TIL-20 today) — verdict 29 Nov.


### Production run 27 Nov 2026 (13:12–16:30 EET, on schedule)
- **TIL-21 NOT published** — guard sent the webhook once at 16:00:08 EET; Make exec d4aeb991… ERROR at the Instagram module (OAuth 190: session invalidated; connection 12732691). YouTube and Facebook did not run; scenario 8451092 inactive; queue holds the TIL-21 payload; lock TIL-21 set. This run (fallback) sent nothing: the lock means the slot counts as taken and a resend is forbidden; fix needs Claudio (reconnect → delete lock → reactivate). Push notification sent.
- Snapshot: YT 27 Nov 16:10 (this run's 8451995 exec f64f8684…); IG unavailable today (8451991 exec ad19ae3a… wrote no rows) → IG = 26 Nov 16:03.

| Reel | Age | IG views* | IG reach* | Hook hold* | Avg watch* | Watch ratio* | Shares / saves* | YT views |
|---|---|---|---|---|---|---|---|---|
| TIL-09 olive oil | 288 h | 3,285 | 2,149 | 72.1 % | 11.1 s | 74 % | 0 / 0 | 1,494 |
| TIL-14 ice cream on Mercury (7 d) | 168 h | 446 | 329 | 66.9 % | 7.6 s | 51 % | 0 / 0 | 1,311 |
| TIL-15 Earth stops spinning | 144 h | 1,731 | 1,212 | 64.8 % | 12.6 s | 84 % | 0 / 0 | 660 |
| TIL-16 egg on Everest | 118 h | 1,661 | 1,157 | 62.4 % | 8.7 s | 58 % | 0 / 0 | 391 |
| TIL-17 popcorn on Mars | 91.5 h | 800 | 590 | 62.4 % | 8.5 s | 57 % | 0 / 0 | 684 |
| TIL-18 water on the Moon (72 h) | 72 h | 166 | 125 | 56.0 % | 8.0 s | 54 % | 0 / 0 | 404 |
| TIL-19 balloon on Mars | 48 h | 560 | 399 | 64.3 % | 8.2 s | 54 % | 0 / 0 | 970 |
| **TIL-20 candle in space (24 h)** | 24 h | n/a | n/a | n/a | n/a | n/a | n/a | **1,095** |
(* IG as of 26 Nov 16:03.) Totals **≥ 37,496 views (IG 17,834 as of 26 Nov + YT 19,662)**; IG followers 6 (26 Nov), YT subscribers 8.
- **Findings:** 1. TIL-20 YT 1,095 at 24 h — best 24 h YT since TIL-14 (medium). 2. IG publishing and IG stats both blocked by the invalidated token; the 29 Nov weekly check needs the connection restored to judge E17 / TIL-21 (high). 3. YT subscribers flat at 8 since 24 Nov (low–medium; E16 review 29 Nov).
- **Adjustment applied:** none — 22 Nov 13:20 + 25 Nov 16:20 instructions followed: **TIL-22 = V2 "Every bacterium in your body on one scale"** (lane A after C; E13 balance hook with an apple as the everyday control; E17 cascade middle; caption v2 + follow line; ⚠️ on caption + card). Teaser binds **TIL-23 = V3 push a ship with one finger** (lane D). Buffer now TIL-21 (blocked) → TIL-22. Experiment status unchanged: E13 complete, E16 running, E17 3/3 published — verdict 29 Nov (IG data permitting).
- **Update 27 Nov 23:10 EET (Claudio: "fix it"):** Instagram token valid again → lock TIL-21 cleared, scenario 8451092 reactivated, queued TIL-21 published at 23:05 (exec 71258e6c… SUCCESS; IG DgQmpwfMKFu, YT Inm1PWd5Jv8; FB cb00977f… SUCCESS). 23:07 capture: **TIL-20 at 31 h — IG 1,582 views / 1,081 accounts, hook hold 70.3 %, watch 10.5 s = 70 %, 1 save; YT 1,112.** First E17 reel above the 60 % watch median and near the E5 reach median (1,093) — input for the 29 Nov E17 verdict. Totals 39,103 views (IG 19,421 + YT 19,682).

### Playbook v3 (28 Nov 2026, Claudio: "use all these recommendations and apply them") — standing rules, supersede v2 where different
Source: competitor benchmark of @what.if.explainer (CAMPAIGN_LOG.md, 28 Nov) vs our own channel. **Diagnosis:** our typical reel is close to theirs on YouTube (median ≈ 1.0 k vs ≈ 1.5 k) and is not the problem. The gaps are (1) **no outliers**: our best is ≈ 2× our median, theirs 15–35× on YT and ≈ 200× on IG; (2) **conversion**: 9 YT subs from ≈ 20 k views vs 720 from ≈ 150 k; (3) **one template**: 22 reels of the same "what if X on Y" split screen with the same numbered tag, mostly low personal stakes. These are Claudio's standing rules: the weekly check may tune them with evidence but must not drop them on its own.

1. **Variance portfolio (E19).** In every 7 consecutive builds, positions 1, 3 and 5 are **EXPLORE** reels and positions 2, 4, 6 and 7 are **CORE** reels. The cycle starts at TIL-24: EXPLORE = TIL-24, 26, 28, 31, 33, 35, 38…; CORE = TIL-25, 27, 29, 30, 32, 34, 36, 37…
   - **CORE** = current format (lane rotation A/B/C/D/E, no-planets rule, E13 opening, E17 middle, caption v2, E16 follow invite). One-variable experiments chosen by the weekly check run in CORE slots only.
   - **EXPLORE** = one of three format families, rotated X1 → X2 → X3 (the "X block" in EPISODES.md):
     - **X1 Myth-buster:** a belief almost everyone holds about something they see or do, overturned on screen in the first 2 s ("Lava is slower than you think." / "It's not the tyres."). The proof is a visible demonstration, not a number readout.
     - **X2 Real world, real stakes:** a documented natural phenomenon or situation people fear or wonder about ("Could you outrun an avalanche?", "Lightning hits your car — what saves you?"). Mannequin/primitives only, never real people, never graphic harm, no real disasters with victims.
     - **X3 "Could you…?":** the viewer's own body against a familiar challenge, answered with one hard number (reaction time, breath-hold, grip, speed).
   - EXPLORE reels **may break the visual template**: no left/right split required, no numbered "#NN" series tag (use "THE IMPOSSIBLE LAB" only), a different title card layout, a single escalating scene or POV. They **keep**: 15 s / Kokoro 1.10 (config.py), verified science, safe content, the "⚠️ Don't try this." disclaimer on caption + card, the E16 follow invite (pill + end card + caption line), the @the.impossible.lab footer.
2. **Send test (topic gate, every reel).** Before choosing a topic the brief writes one line: *"<who> sends this to <whom> because <reason>"*. Reject the topic if the honest answer is "a science fan, because it is interesting". The topic must touch something the viewer owns, does, eats, fears or argues about. Log the line in brief.md.
3. **Breakout protocol (every daily run, step 2).** A **breakout** = a reel whose IG views or YT views at ~24 h are ≥ 5× the rolling median of the previous 14 reels at the same age, or > 10,000 views on one platform. When the store shows one (first detection only, log it under CAMPAIGN_LOG.md → Decisions):
   a) **Push-notify Claudio** (manual actions, no API for them): "BREAKOUT TIL-NN (<views>, <×median>): pin it on the IG profile; add '(Subscribe ☝️)' to its YouTube title".
   b) **Sequel:** the next unbound build (CORE or EXPLORE slot, whichever comes first) becomes "<premise> — Part 2": same mechanism or same format family with a new object/situation; the breakout's caption series line is left as is (no edits after posting).
   c) **Re-cut within 7 days:** one EXPLORE slot republishes the breakout's idea as a NEW build with a different opening (one of the brief's "two alternative openings"), not a re-upload of the same file.
   d) The weekly check analyses why it broke out (topic, opening frame, hook line, send-test line) and adds the pattern to this playbook if it repeats.
4. **Measure what drives growth.** Every stats block (daily + weekly) leads with: breakout rate + max ÷ median (KPI 5), shares per 1,000 IG reach, IG followers + YT subs gained per 1,000 IG reach; hook hold and watch ratio follow as diagnostics. The weekly check splits every metric CORE vs EXPLORE.
5. **Not reintroduced:** a generic "Part 2 tomorrow" cliffhanger on every reel (E7 already tested a TOMORROW teaser: no follower lift). Sequels exist only for breakouts (3b).
6. **Known channel issues (for Claudio, not for the runs):** the YouTube handle is @TheImpossibleLab-s (the plain @TheImpossibleLab belongs to an empty channel); TIL-06 "marathon at the speed of sound" has 13 YT views — likely a restricted/failed upload, worth checking in YouTube Studio.

NEXT BUILD INSTRUCTION (from 28 Nov 2026 10:30 EET — Claudio's decision; holds until the weekly check of 6 Dec, the 29 Nov weekly check gives the E17 verdict and may change only CORE-slot variables): **TIL-23 (built today) = V3 "push a ship with one finger"** as bound by TIL-22's end card (CORE, format unchanged); its end card names **TIL-24 = X1-a** from the X block ("TOMORROW: <X1-a headline>"). **TIL-24 = EXPLORE X1** (first E19 reel), **TIL-25 = CORE V4** (lane B), **TIL-26 = EXPLORE X2**, **TIL-27 = CORE** (next V item respecting lane rotation), **TIL-28 = EXPLORE X3**, **TIL-29 / TIL-30 = CORE**. Every build applies the send test (rule 2) and the breakout check (rule 3). Primary metric E19: breakout rate and max ÷ median, CORE vs EXPLORE; secondary: shares and follows per 1,000 reach. Constants: 15 s / 1.10, disclaimer, follow invite, 16:00 slot via the guard, verified science, safe content.

### Production run 28 Nov 2026 (13:12–16:20 EET, on schedule)
- **TIL-22 published on time by the guard task** 16:00:46 EET (exec 5f0eec46… SUCCESS, 5 operations, single delivery; IG DgSa2PuNZzq, YT fqAogy09ALU; FB exec 80e2b81f… SUCCESS) — this run (fallback only) sent nothing. Snapshot = guard's post-publish capture 16:02 EET (store 250779).
- **Growth KPIs first (Playbook v3 rule 4):** breakouts 0 of 22 (none ≥ 5× the rolling median at ~24 h, none > 10 k); max ÷ median on lifetime views IG 4.1× (TIL-09 3,285 vs 800), YT 1.6× (1,741 vs 1,091). Shares per 1,000 IG reach 0 (0 shares on all reels). Follows: IG 6 (flat), YT subscribers 8 → 9 (first gain since 24 Nov) ≈ 0.05 per 1,000 total views.

| Reel | Age | IG views | IG reach | Hook hold | Avg watch | Watch ratio | Shares / saves | YT views |
|---|---|---|---|---|---|---|---|---|
| TIL-09 olive oil (best) | 312 h | 3,285 | 2,149 | 72.1 % | 11.1 s | 74 % | 0 / 0 | 1,499 |
| TIL-15 Earth stops spinning (7 d) | 168 h | 1,731 | 1,212 | 64.8 % | 12.6 s | 84 % | 0 / 0 | 660 |
| TIL-16 egg on Everest | 142 h | 1,661 | 1,157 | 62.4 % | 8.7 s | 58 % | 0 / 0 | 391 |
| TIL-17 popcorn on Mars | 115.5 h | 800 | 590 | 62.4 % | 8.5 s | 57 % | 0 / 0 | 686 |
| TIL-18 water on the Moon | 96 h | 166 | 125 | 56.0 % | 8.0 s | 54 % | 0 / 0 | 451 |
| TIL-19 balloon on Mars (72 h) | 72 h | 565 | 419 | 63.7 % | 8.3 s | 55 % | 0 / 0 | 973 |
| TIL-20 candle in space | 48 h | 1,583 | 1,083 | 70.3 % | 10.5 s | 70 % | 0 / 1 | 1,126 |
| **TIL-21 toast butter-side down (late)** | **17 h** | **1,662** | **1,145** | **60.5 %** | **8.2 s** | **55 %** | 0 / 0 | **1,021** |
| TIL-22 bacteria on a scale | 0 h | 0 | 0 | – | – | – | – | 0 |
Other reels unchanged. Totals **41,881 views (IG 21,084 + YT 20,797)**; IG followers 6, YT subscribers 9. Medians TIL-01..21: hook hold 62.4 %, watch ratio 60 %, IG views 800, YT views 1,091; E5 24 h IG reach median 1,093.
- **Findings:** 1. TIL-21 (first no-planets reel, posted 7 h late) reached 1,145 accounts in 17 h — already above the E5 24 h median and the best early read since TIL-15, with YT 1,021; retention is only median (hook 60.5 %, watch 55 %), so the topic (familiar kitchen myth), not the edit, likely carried it (low–medium, n = 1). 2. TIL-20 settles at ~1.08 k accounts despite the second-best retention ever (70 % / 70 %): high retention keeps a reel in the ~1.1 k tier but has not broken it — consistent with Playbook v3's bet on topic/format variance (medium-low). 3. Conversion is still the bottleneck: 0 shares in 22 reels, +1 YT subscriber in 4 days (medium).
- **Adjustment applied:** none — 28 Nov 10:30 instruction followed: **TIL-23 = V3 "push a 100,000-tonne ship with one finger"** (CORE, lane D, format unchanged: proof visible at t = 0 via time-lapse + paint marks, single escalating scene, caption v2 + follow line, E16 pill + end card, ⚠️ on caption + card, 15 s / 1.10); end card names **X1-a "LIGHTNING VS YOUR CAR" = TIL-24, first EXPLORE reel (E19 starts)**. Send test logged in the brief. Experiment status: E13 complete, E16 running, E17 verdict due at the 29 Nov weekly check, **E19 starts with TIL-24 (29 Nov build)**.

### Weekly check 29 Nov 2026 (Sunday 11:07 EET, light run; covers 22 Nov 13:16 → 29 Nov 11:08)
- Make 8451991 exec d876be4f… and 8451995 exec b7780cbc… (both status 1; capture 10:08 CET = 11:08 EET, all 22 IG + 22 YT media). Store 250779 trimmed: 44 rows of 28 Nov 15:02 CET removed (newest per media kept), 8 comp-* rows deleted after reading. Competitor snapshot 8550000 exec f2efdced… (status 1, 8 accounts; @what.if.explainer added to the list).
- **Growth KPIs first (v3 rule 4):** breakouts **0 of 14** (TIL-09..22; none ≥ 5× the rolling median at ~24 h, none > 10 k); max ÷ median on lifetime views IG 4.3× (TIL-09 3,285 vs 758), YT 1.65× (1,741 vs 1,055). **Shares per 1,000 IG reach: 0** (0 shares on 21,270 IG views, 23 reels). **Follows: IG 6 → 6, YT subs 7 → 9 → 0.43 per 1,000 IG reach for the week** (2 on 4,656 accounts reached by TIL-16..22). CORE vs EXPLORE: no EXPLORE reel published yet (E19 starts with TIL-24).
- **Totals 43,078 views (IG 21,270 + YT 21,808), +12,459 vs 22 Nov 13:16 (30,619)**; +1,197 vs the 28 Nov 16:02 capture.

| Reel | Age | IG views | IG reach | Hook hold | Avg watch | Watch ratio | Shares / saves | Likes /1k reach | YT views |
|---|---|---|---|---|---|---|---|---|---|
| TIL-09 olive oil | 331 h | 3,285 | 2,149 | 72.1 % | 11.1 s | 74 % | 0 / 0 | 4.7 | 1,500 |
| TIL-10 10× taller | 304 h | 1,535 | 1,081 | 60.9 % | 9.0 s | 60 % | 0 / 0 | 4.6 | 1,125 |
| TIL-11 Everest breath | 279 h | 156 | 124 | 53.2 % | 6.2 s | 41 % | 0 / 0 | 0 | 552 |
| TIL-12 toast on Venus | 259 h | 968 | 749 | 61.1 % | 9.0 s | 60 % | 0 / 0 | 4.0 | 933 |
| TIL-13 Jupiter weight | 235 h | 1,574 | 1,127 | 65.3 % | 8.6 s | 57 % | 0 / 0 | 4.4 | 1,091 |
| TIL-14 ice cream Mercury | 211 h | 446 | 329 | 66.9 % | 7.6 s | 51 % | 0 / 0 | 0 | 1,312 |
| TIL-15 Earth stops | 187 h | 1,731 | 1,212 | 64.8 % | 12.6 s | 84 % | 0 / 0 | 9.1 | 660 |
| **TIL-16 egg on Everest (+1 h 46)** | 161 h | 1,661 | 1,157 | 62.4 % | 8.7 s | 58 % | 0 / 0 | 5.2 | 392 |
| **TIL-17 popcorn on Mars (+4 h 32)** | 135 h | 800 | 590 | 62.4 % | 8.5 s | 57 % | 0 / 0 | 6.8 | 687 |
| **TIL-18 water on the Moon** | 115 h | 166 | 125 | 56.0 % | 8.0 s | 54 % | 0 / 0 | 24.0 | 459 |
| **TIL-19 balloon on Mars** | 91 h | 565 | 419 | 63.7 % | 8.3 s | 55 % | 0 / 0 | 2.4 | 979 |
| **TIL-20 candle in space** | 67 h | 1,583 | 1,083 | 70.3 % | 10.5 s | 70 % | 0 / 1 | 7.4 | 1,126 |
| **TIL-21 toast butter-side down (+7 h 05)** | 36 h | 1,662 | 1,145 | 60.5 % | 8.2 s | 55 % | 0 / 0 | 4.4 | 1,019 |
| **TIL-22 bacteria on a scale** | 19 h | 186 | 137 | 62.0 % | 8.9 s | 59 % | 0 / 0 | 7.3 | 993 |
Bold = published this week. Medians TIL-01..22: hook hold 62.4 %, watch ratio 60 %, IG views 758, YT views 1,055. Comments 0 on IG (all reels), 1 on YT (TIL-13). Missing: per-reel follows and profile visits (rejected by the IG API for Reels), retention curves (not exposed), IG 24 h captures for TIL-17/20/21 (no capture near 24 h). No cheap Make fix exists for these: proposed nothing.

- **Findings (judged at ≥ 48 h except TIL-21/22):**
  1. **Instagram distribution is two-tier and decided in the first ~20 h** (medium, n = 15 since TIL-08): final IG reach clusters at **1.08–1.21 k (8 reels)** or **124–590 (6 reels)**, plus one outlier (TIL-09 2,149); IG counts freeze after ~20 h. Watch ratio separates the tiers better than hook hold (high tier mean 65 % / 64.9 %, low tier 53 % / 60.7 %) but overlaps (55–59 % in both). 4 of the 6 low-tier reels are space premises (already parked by the no-planets rule); **TIL-22 is the first non-space reel in the low tier since TIL-11** (137 accounts at 19 h with median retention) — while its YT is normal (993 at 19 h, ≈ 0.94× the YT median at full age). One reel, not a pattern; it says topic/opening, not the edit, decides the IG tier.
  2. **E17 cascade middle FAIL** (medium): 5 cascade reels (TIL-18..22) median watch ratio 55 % vs 60 % (TIL-20's 70 % is the exception). The middle is not the lever; closed (see table).
  3. **Conversion still near zero** (medium–high): 0 shares in 23 reels; E16 follow invite 0.34 per 1,000 IG reach over 8 reels (0 IG follows since 17 Nov). The closest peer converts on outliers: @what.if.explainer gained +457 IG followers (3,456 → 3,913, +13 %) in ~1 day on one "could you / try it" body reel (CAMPAIGN_LOG.md, 29 Nov). Supports v3: conversion needs outliers, and outliers need a personal, checkable premise.
- **Experiment verdicts:** E13 not proven → retained as default opening (closed). E17 FAIL → stopped as a rule (closed). E16 review: no lift; Claudio's rule stays, wording/timing queued (E23). E19 not started (first read 6 Dec).
- **Three ideas from finding 1 (backlog):** (a) **E22 POV hand in frame 0** — the viewer's own hand touches/holds the reacting object in the first 0.5 s; (b) E6 cover/title as a concrete curiosity line instead of "WHAT IF YOU…?"; (c) E20 hook-isolation re-cut of TIL-22 (the only non-space low-tier reel; a single pair, so it cannot reach 3 reels under the no-planets rule). **Selected: (a) E22** — it attacks the first-impression bottleneck, applies the recovery-plan hook gate literally, is buildable from primitives (TIL-23's finger), stays inside the CORE format, and rehearses the 27 Dec pivot option ("hands in frame") cheaply.
- **Observation → evidence → hypothesis → variable → metric → baseline → review:** two-tier IG reach set in ~20 h; E17 fail shows the middle is not it; competitor body-part reel 64× → a hand in frame 0 makes the premise personal at a glance and lifts more CORE reels into the ≥ 1,000 tier → variable: POV hand in frame 0 (everything else constant) → primary IG reach at ~24 h (target ≥ 2 of 3 E22 reels ≥ 1,000 accounts; baseline median 830, 4 of 8) → secondary hook hold vs 62.4 %, follows per 1,000 reach → first read 6 Dec, verdict 13 Dec.

NEXT BUILD INSTRUCTION (from 29 Nov 2026 weekly check; holds for the daily builds 29 Nov → 5 Dec, i.e. TIL-24..TIL-30; the 28 Nov 10:30 E19 instruction stands and this changes only CORE-slot variables): **Slots and topics unchanged:** TIL-24 = EXPLORE X1-a "Lightning vs your car" (binding: TIL-23 end card), TIL-25 = CORE V4 mantis shrimp (lane B), TIL-26 = EXPLORE X2-a avalanche, TIL-27 = CORE V7 ship of ice (lane D; V5 would repeat lane E after X2-a), TIL-28 = EXPLORE X3-a catch your phone (A), TIL-29 = CORE V5 sound at walking speed (lane E), TIL-30 = CORE V6 your heart at a hummingbird's pace (lane A) — lanes C → B → E → D → A → E → A, never twice in a row; each end card binds the next as now; send test logged in every brief. **CORE reels TIL-25, TIL-27, TIL-29 = E22 (the one variable):** in the first 0.5 s a first-person hand (entering from the bottom edge, primitive-built, neutral skin tone, no rings/brands) touches, holds or taps the everyday object as it visibly reacts — e.g. TIL-25 your fingertip on the aquarium glass as the strike cracks it beside an untouched control pane; TIL-27 your hand dropping a freezer ice cube that floats beside the ice-hull ship; TIL-29 your hand waving "hi" while the sound ring crawls away (TIL-30, constant: your hand on your chest beside a racing hummingbird heart). Keep constant: hook gate (you + everyday object + outcome that sounds wrong), E13 reaction at t = 0 with a normal-world control, middle pacing free (E17 closed — no cascade requirement), 15 s / Kokoro 1.10, caption v2 + follow line, E16 FOLLOW pill 5.0–8.2 s + end card, ⚠️ "Don't try this." on caption + card, 16:00 via the guard, verified science, safe content. **TIL-30 (CORE) keeps the E22 hand** as a constant (no new variable) until the 6 Dec check. **EXPLORE reels (TIL-24/26/28)** follow Playbook v3 rule 1 and are not part of E22 (a hand is allowed if the scene needs it; log it). Primary metric E22: IG reach at ~24 h (≥ 2 of 3 reels ≥ 1,000; baseline median 830); secondary hook hold vs 62.4 %, follows per 1,000 reach. Daily runs: report breakouts first (v3 rule 3) and fill the 24 h / 72 h checkpoints from the post-publish capture.

### Week 3 (22–29 Nov 2026), written 29 Nov 11:08
- **Output:** 7 reels (TIL-16..22); **3 late** (TIL-16 +1 h 46, TIL-17 +4 h 32 — scheduled sessions started late; TIL-21 +7 h 05 — Instagram token invalidated, OAuth 190, fixed by Claudio 27 Nov 23:05); 4 on time via the 16:00 guard (TIL-18, 19, 20, 22). READY buffer held every day (TIL-23 ready for today; buffer depth 1). Facebook Page posting on every reel; FB backfill of TIL-10/12. Totals **43,078 views (+12,459 in the week, +41 %)**; IG followers 6 (flat since 17 Nov), YT subs 7 → 9.
- **What worked:** the 16:00 guard (4 of 4 on-time when the build was ready); the no-planets switch — TIL-21 toast reached 1,145 accounts in 17 h despite a 7 h late post; TIL-20 second-best retention ever (70 % / 70 %); YouTube steady at ~1 k per Short.
- **What did not:** E17 cascade middle (fail); space premises TIL-17..19 (125–590 accounts); TIL-22 bacteria fell to the low IG tier (137 at 19 h); 0 shares, 0 IG follows; E16 invite no lift.
- **Bottlenecks, in order:** (1) **no outliers** (max 4.3× median, 0 breakouts) → nothing to convert; (2) **IG first-tier gate** (6 of 15 reels stuck at ≈ 125–590 accounts); (3) **conversion** (0 shares; 0.43 follows per 1,000 reach); (4) process: 3 late posts (session start + token).
- **Next week:** E19 starts (TIL-24, 26, 28 EXPLORE); E22 POV hand in CORE (TIL-25, 27, 29); first E19/E22 read 6 Dec; recovery-plan targets read 6 Dec (shares > 0 by 13 Dec). **No new playbook version:** Playbook v3 (28 Nov) + recovery plan stand; E13 retained as default opening and E17 closed are recorded above, no rule change needed.
- **Decisions for Claudio:** (1) X3 "could you…?" is the strongest peer pattern this week (@what.if.explainer "Wiggle one toe. Most people can't." 113 k in < 1 day = 64× its median, +457 followers; "Could you duck a 150 km/h bouncer?" 21×) — option: bring X3 forward to TIL-26 (swap with X2-a). The E19 rotation is your rule, so the builds keep X1 → X2 → X3 unless you say so. (2) A safe self-test reel ("try it now") would clash with the mandatory "⚠️ Don't try this." line — if you want participation premises, approve a premise-specific variant for harmless self-tests (e.g. "✅ Safe to try: …"); until then the runs only use "could you…?" premises answered on screen. (3) E16: the follow invite converts ≈ 0.3× the pre-invite baseline; it stays (your rule) — next lever is its wording/timing (E23) after E22.

NEXT BUILD INSTRUCTION (from 29 Nov 2026, Claudio's reply "1 ok 2 ok" to the weekly check; amends the 29 Nov weekly-check line, which otherwise stands to 5 Dec): **Slots:** TIL-24 = EXPLORE X1-a lightning vs your car (unchanged, binding) · TIL-25 = CORE V4 mantis shrimp (B, E22 r1) · **TIL-26 = EXPLORE X3-a "Could you catch your phone before it hits the floor?" (A)** · TIL-27 = CORE V7 ship of ice (D, E22 r2) · **TIL-28 = EXPLORE X2-a "Could you outrun an avalanche?" (E)** · **TIL-29 = CORE V6 your heart at a hummingbird's pace (A, E22 r3)** · **TIL-30 = CORE V5 sound at walking speed (E, E22 constant)** — lanes C → B → A → D → E → A → E, never twice in a row. TIL-25's end card names X3-a. From TIL-31 the EXPLORE rotation is X1 → X3 → X2 (BRIEF.md amendment). **E24 self-test, first use = TIL-26:** end the phone premise with a harmless self-test the viewer can do now — the ruler-drop reaction test (a friend drops a 30 cm ruler between your open fingers; the catch distance gives your reaction time; verify the d = ½gt² conversion and typical 0.2–0.25 s source) — and use **"✅ Safe to try: use a ruler, never your phone."** on caption + card (green) instead of "⚠️ Don't try this."; caption may say "Try it with a ruler" once (an action, not a comment/follow bait). The follow invite stays. Log E24 metrics separately: breakout check, shares and follows per 1,000 reach vs EXPLORE peers. All other constants as in the weekly-check line.

### Production run 29 Nov 2026 (13:12–16:20 EET, on schedule)
- **TIL-23 published on time by the guard task** (webhook 16:00:09, IG 16:01:30; exec 9d3f7549… SUCCESS, 5 operations; IG DgU_vNGTVuz, YT EhK4qmUmCqA; FB exec 34f6c48b… SUCCESS) — this run (fallback only) sent nothing. Build decisions used the weekly check's 10:08 CET capture; this block uses the guard's post-publish capture 15:02 CET = 16:02 EET (store 250779; trimmed to the newest row per media, 46 rows).
- **Growth KPIs first (v3 rule 4):** breakouts **0** (TIL-22 at 24.0 h: 186 IG views / 137 accounts, YT 1,003 — no platform ≥ 5× the rolling median or > 10 k); max ÷ median on lifetime views IG 4.3× (TIL-09 3,285 vs 758), YT 1.65× (1,741 vs 1,058). Shares per 1,000 IG reach **0** (0 shares, 23 reels). Follows: IG 6 (flat), YT subs 9 (flat since 28 Nov). CORE vs EXPLORE: no EXPLORE reel live yet (TIL-24 publishes 30 Nov).

| Reel | Age | IG views | IG reach | Hook hold | Avg watch | Watch ratio | Shares / saves | YT views |
|---|---|---|---|---|---|---|---|---|
| TIL-09 olive oil (best) | 336 h | 3,285 | 2,149 | 72.1 % | 11.1 s | 74 % | 0 / 0 | 1,500 |
| TIL-16 egg on Everest (7 d) | 166 h | 1,661 | 1,157 | 62.4 % | 8.7 s | 58 % | 0 / 0 | 393 |
| TIL-17 popcorn on Mars | 140 h | 800 | 590 | 62.4 % | 8.5 s | 57 % | 0 / 0 | 687 |
| TIL-18 water on the Moon | 120 h | 166 | 125 | 56.0 % | 8.0 s | 54 % | 0 / 0 | 459 |
| TIL-19 balloon on Mars | 96 h | 565 | 419 | 63.7 % | 8.3 s | 55 % | 0 / 0 | 979 |
| TIL-20 candle in space (72 h) | 72 h | 1,583 | 1,083 | 70.3 % | 10.5 s | 70 % | 0 / 1 | 1,130 |
| TIL-21 toast butter-side down | 41 h | 1,662 | 1,145 | 60.5 % | 8.2 s | 55 % | 0 / 0 | 1,025 |
| **TIL-22 bacteria on a scale (24 h)** | **24 h** | **186** | **137** | 62.0 % | 8.9 s | 59 % | 0 / 0 | **1,003** |
| TIL-23 push a ship (just posted) | 0 h | 0 | 0 | – | – | – | – | 0 |
Other reels unchanged since the weekly check. Totals **43,100 views (IG 21,270 + YT 21,830)**; IG followers 6, YT subscribers 9. Medians TIL-01..22: hook hold 62.4 %, watch ratio 60 %, IG views 758, YT views 1,058.
- **Findings:** 1. TIL-22 is confirmed in the low IG tier at 24 h (137 accounts, frozen since ≤ 19 h) while YT is at the median (1,003) — the IG gate, not the content's general appeal, is the bottleneck for that premise (low–medium, n = 1). 2. No IG movement on any older reel between 11:08 and 16:02 EET (all frozen): daily IG growth now depends entirely on the newest reel's first ~20 h, so each build's opening is the main lever (medium, consistent with the weekly finding 1).
- **Adjustment applied:** none — NEXT BUILD INSTRUCTION (29 Nov, incl. Claudio's "1 ok 2 ok") followed: **TIL-24 = EXPLORE X1-a "Lightning vs your car"** (binding: TIL-23 end card; Playbook v3 rule 1: storm set, single car with cut-aways, no split screen, tag without #NN; ⚠️ disclaimer — E24 not applicable; no POV hand, not part of E22); send test logged in the brief; end card binds **TIL-25 = CORE V4 mantis shrimp (E22 r1)**, whose end card must name X3-a. Experiment status: E19 started (EXPLORE 1/3 built), E22 starts TIL-25, E24 first use TIL-26.

### Production run 30 Nov 2026 (13:12–16:20 EET, on schedule)
- **TIL-24 published on time by the guard task** (webhook 16:00:07, IG 16:00:37; exec 52af9d7a… SUCCESS, 5 operations; IG DgXkcXUhIf6, YT sE305v6GP-o; FB exec 5dfba8cc… SUCCESS) — this run (fallback only) sent nothing. Build decisions used the 29 Nov 15:02 CET capture; this block uses the guard's post-publish capture 30 Nov 15:02–15:03 CET = 16:02–16:03 EET (store 250779 trimmed to the newest row per media, 48 rows).
- **Growth KPIs first (v3 rule 4):** breakouts **0** (TIL-23 at 24.0 h: 1,657 IG views / 1,166 accounts, YT 1,148 — below 5× the rolling median and < 10 k); max ÷ median on lifetime views IG 4.1× (TIL-09 3,285 vs 800), YT 1.6× (1,741 vs 1,091). Shares per 1,000 IG reach **0** (0 shares, 24 reels). Follows: IG 6 (flat), YT subs 9 (flat). CORE vs EXPLORE: first EXPLORE reel (TIL-24) live since 16:00:37, first read at 24 h (1 Dec 16:00).

| Reel | Age | IG views | IG reach | Hook hold | Avg watch | Watch ratio | Shares / saves | YT views |
|---|---|---|---|---|---|---|---|---|
| TIL-09 olive oil (best) | 360 h | 3,285 | 2,149 | 72.1 % | 11.1 s | 74 % | 0 / 0 | 1,509 |
| TIL-17 popcorn on Mars (7 d) | 164 h | 800 | 590 | 62.4 % | 8.5 s | 57 % | 0 / 0 | 687 |
| TIL-18 water on the Moon | 144 h | 166 | 125 | 56.0 % | 8.0 s | 54 % | 0 / 0 | 460 |
| TIL-19 balloon on Mars | 120 h | 565 | 419 | 63.7 % | 8.3 s | 55 % | 0 / 0 | 980 |
| TIL-20 candle in space | 96 h | 1,583 | 1,083 | 70.3 % | 10.5 s | 70 % | 0 / 1 | 1,136 |
| TIL-21 toast butter-side down (≈ 72 h) | 65 h | 1,663 | 1,146 | 60.5 % | 8.2 s | 55 % | 0 / 0 | 1,027 |
| TIL-22 bacteria on a scale | 48 h | 187 | 138 | 61.6 % | 8.8 s | 59 % | 0 / 0 | 1,009 |
| **TIL-23 push a ship (24 h)** | **24 h** | **1,657** | **1,166** | **66.8 %** | 9.6 s | 64 % | 0 / 0 | **1,148** |
| TIL-24 lightning vs your car (just posted) | 0 h | 0 | 0 | – | – | – | – | 0 |
Other reels unchanged. Totals **45,934 views (IG 22,929 + YT 23,005)**; IG followers 6, YT subscribers 9. Medians TIL-01..23: IG views 800, IG reach 590, YT views 1,091; hook hold 62.4 %, watch ratio 60 %.
- **Findings:** 1. TIL-23 (CORE, your finger on the hull at t = 0 + an outcome that sounds wrong) reached 1,166 accounts at 24 h with hook hold 66.8 % — upper IG tier again after TIL-22's 137; consistent with the recovery-plan hook gate (low–medium, n = 1; the finger makes it a partial E22 precedent, so it cannot serve as E22's no-hand control). 2. Conversion still flat: 0 shares, IG followers 6 and YT subs 9 unchanged across ≈ 2,300 accounts reached by TIL-21..23 (medium).
- **Adjustment applied:** none — NEXT BUILD INSTRUCTION (29 Nov, incl. Claudio's "1 ok 2 ok") followed: **TIL-25 = CORE V4 mantis shrimp vs your aquarium glass, E22 r1** (your fingertip on the pane in frame 0, strike + crack under it at 0.25 s; fish behind the untouched pane = normal-world control; tag #25; ⚠️ disclaimer — E24 not applicable). End card binds **TIL-26 = EXPLORE X3-a "Could you catch your phone?"** (E24 first use, "✅ Safe to try" line). Experiment status: E19 EXPLORE 1/3 live, E22 1/3 built, E24 next build.

### Production run 1 Dec 2026 (13:12–16:30 EET)
- **TIL-25 published by this run as the fallback** (guard task did not fire — its schedule was changed on 1 Dec 15:56 EET to Mon/Wed/Fri; slot empty at 16:05, scenario active, queue empty): webhook 16:05:52, IG 16:06:47, exec 8474f074… SUCCESS 5 ops; IG DgaJ4zku1e6, YT pZabcxTicqw; FB d7977836… SUCCESS. Build decisions used the 30 Nov 16:02 EET capture; this block uses this run's post-publish capture 1 Dec 16:07–16:08 EET (8451991 + 8451995 run once, guard capture missing). Store 250779 trimmed 98 → 50 rows (newest per media).
- **Growth KPIs first (v3 rule 4):** breakouts **0** (TIL-24 at 24.1 h: 1,407 IG views / 1,044 accounts, YT 331 — 1.6× the IG median, far below 5× and < 10 k). Max ÷ median on lifetime views IG 3.7× (TIL-09 3,285 vs 884), YT 1.6× (1,741 vs 1,065). Shares per 1,000 IG reach **0** (0 shares, 25 reels). Follows: IG 6, YT subs 9 (both flat). CORE vs EXPLORE (n = 1 EXPLORE at 24 h): TIL-24 1,044 accounts vs CORE TIL-23 1,166 at 24 h.

| Reel | Age | IG views | IG reach | Hook hold | Avg watch | Watch ratio | Shares / saves | YT views |
|---|---|---|---|---|---|---|---|---|
| TIL-09 olive oil (best) | 384 h | 3,285 | 2,149 | 72.1 % | 11.1 s | 74 % | 0 / 0 | 1,514 |
| TIL-21 toast | 91 h | 1,663 | 1,146 | 60.5 % | 8.2 s | 55 % | 0 / 0 | 1,038 |
| TIL-22 bacteria (72 h) | 72 h | 187 | 138 | 61.6 % | 8.8 s | 59 % | 0 / 0 | 1,010 |
| TIL-23 push a ship | 48 h | 1,657 | 1,166 | 66.8 % | 9.6 s | 64 % | 0 / 0 | 1,165 |
| **TIL-24 lightning vs your car (24 h, EXPLORE)** | **24 h** | **1,407** | **1,044** | 62.6 % | 8.4 s | 56 % | 0 / 0 | **331** |
| TIL-25 mantis shrimp (just posted) | 0 h | 0 | 0 | – | – | – | – | 0 |
Other reels unchanged. Totals **47,709 views (IG 24,336 + YT 23,373)**; IG followers 6, YT subscribers 9. Medians TIL-01..24: IG views 884, IG reach 670, YT views 1,065; hook hold 62.5 %.
- **Findings:** 1. The first EXPLORE reel (TIL-24, myth-buster) reached the upper IG tier at 24 h (1,044 accounts) but YouTube under-delivered (331 vs a ~1.0 k norm at 24 h for TIL-21..23) — the format did not hurt IG distribution; YT may penalise the different title style ("…: it's NOT the tyres") or it is noise (low, n = 1). 2. IG reach for TIL-21..24 is 1,044–1,166 on three of four reels: the "you + everyday object" gate keeps the account in the ~1.1 k tier but no format has broken it yet; conversion (0 shares, flat followers) remains the bottleneck (medium).
- **Adjustment applied:** none — NEXT BUILD INSTRUCTION (29 Nov, incl. Claudio's "1 ok 2 ok") followed: **TIL-26 = EXPLORE X3-a "Could you catch your phone?"** (binding: TIL-25 end card; Playbook v3 rule 1: single room, real-time → slow-mo → freeze structure with a HUD stopwatch, tag without #NN; **E24 first use**: "✅ Safe to try: use a ruler, never your phone." on caption + green card line instead of "⚠️ Don't try this."; a POV hand is in frame, not part of E22). End card binds **TIL-27 = CORE V7 ship of ice (E22 r2)**. Experiment status: E19 EXPLORE 1 live + 1 built; E22 r1 live (TIL-25); E24 r1 built.
- **Cadence note:** the guard now runs Mon/Wed/Fri (changed 1 Dec 15:56 EET); this build task still fires daily with a fallback publish. Until Claudio aligns them, READY may grow by one reel per build day.

### Production run 2 Dec 2026 (13:12–16:20 EET, on schedule)
- **TIL-26 published on time by the guard task** (webhook 16:00:06, IG 16:00:40; exec 672357de… SUCCESS, 5 operations; IG DgcuBw_xicS, YT LRY3lwXAj2I; FB exec 9f6faa29… SUCCESS) — this run (fallback only) sent nothing. Build decisions used the 1 Dec 16:07–16:08 EET capture; this block uses the guard's post-publish capture 2 Dec 15:01–15:02 CET = 16:01–16:02 EET (store 250779 trimmed 100 → 52 rows, newest per media; whisky IG/YT rows are from 1 Dec 16:08, the guard capture did not include them).
- **Growth KPIs first (v3 rule 4):** breakouts **0** (TIL-25 at 23.9 h: 165 IG views / 128 accounts, YT 1,063 — far below 5× the rolling median and < 10 k). Max ÷ median on lifetime views IG 3.7× (TIL-09 3,285 vs 884), YT 1.6× (1,741 vs 1,065). Shares per 1,000 IG reach **0** (0 shares, 26 reels). Follows: IG 6, YT subs 9 (both flat since 28 Nov). CORE vs EXPLORE at 24 h: EXPLORE TIL-24 1,044 accounts; CORE TIL-23 1,166, TIL-25 128.

| Reel | Age | IG views | IG reach | Hook hold | Avg watch | Watch ratio | Shares / saves | YT views |
|---|---|---|---|---|---|---|---|---|
| TIL-09 olive oil (best) | 408 h | 3,285 | 2,149 | 72.1 % | 11.1 s | 74 % | 0 / 0 | 1,517 |
| TIL-19 balloon on Mars (7 d) | 169 h | 565 | 419 | 63.7 % | 8.3 s | 55 % | 0 / 0 | 981 |
| TIL-21 toast | 115 h | 1,663 | 1,146 | 60.5 % | 8.2 s | 55 % | 0 / 0 | 1,038 |
| TIL-22 bacteria | 96 h | 187 | 138 | 61.6 % | 8.8 s | 59 % | 0 / 0 | 1,010 |
| TIL-23 push a ship (72 h) | 73 h | 1,658 | 1,168 | 66.8 % | 9.6 s | 64 % | 0 / 0 | 1,187 |
| TIL-24 lightning vs your car (EXPLORE) | 48 h | 1,410 | 1,048 | 62.5 % | 8.4 s | 56 % | 0 / 0 | 333 |
| **TIL-25 mantis shrimp (24 h, E22 r1)** | **23.9 h** | **165** | **128** | **72.6 %** | 8.7 s | 58 % | 0 / 0 | **1,063** |
| TIL-26 catch your phone (just posted) | 0 h | 0 | 0 | – | – | – | – | 0 |
Other reels unchanged. Totals **48,973 views (IG 24,505 + YT 24,468)**; IG followers 6, YT subscribers 9. Medians TIL-01..24: IG views 884, IG reach 670, YT views 1,065; hook hold 62.5 %.
- **Findings:** 1. **E22 r1 (TIL-25) landed in the low IG tier** (128 accounts at 24 h, 0.19× the reach median) with the **best hook hold of all 25 reels (72.6 %)** and a normal YouTube day (1,063). Hand-in-frame did not get it past Instagram's first-tier gate (low, n = 1; posted 6 min late via fallback, unlikely to matter). 2. **Hook hold no longer predicts the IG tier:** TIL-22 (62 %) and TIL-25 (72.6 %) sit at 128–138 accounts while TIL-21 (60.5 %) and TIL-24 (62.5 %) reached ~1.05–1.15 k. The tier is decided before retention can act — candidate drivers are topic/category signals (both low-tier reels: biology/animal close-ups) or the first-frame classifier, not the edit (low–medium, n = 4). 3. TIL-24's YouTube stays at 333 at 48 h vs ~1.0–1.2 k for its neighbours: YT under-delivers on the EXPLORE myth title "…: it's NOT the tyres" (low, n = 1).
- **Adjustment applied:** none — NEXT BUILD INSTRUCTION (29 Nov, incl. Claudio's "1 ok 2 ok") followed: **TIL-27 = CORE V7 "A warship made of ice" (Project Habakkuk), E22 r2** (your hand drops a freezer ice cube beside a floating ice warship at 0.10 s; ICE vs ICE + SAWDUST hammer test as the normal-world control; steel carrier beside the 600 m ice ship; tag #27; ⚠️ disclaimer — E24 not applicable, a hammer is involved). One E22 reel in the low tier does not contradict the instruction (verdict 13 Dec). End card binds **TIL-28 = EXPLORE X2-a "Could you outrun an avalanche?"**. Experiment status: E19 EXPLORE 2 live (TIL-24, TIL-26); E22 r1 measured (fail at 24 h), r2 built; E24 r1 live (TIL-26, first read 3 Dec 16:00). **For the 6 Dec weekly check:** finding 2 suggests testing an IG-tier driver other than the opening (e.g. topic category or the cover/first frame).

### Production run 4 Dec 2026 (16:07–17:35 EET, build task on the new Mon/Wed/Fri 16:07 schedule)
- **Slot:** filled by the guard (TIL-27, 16:00:48, exec 80af8a53… SUCCESS; FB 9f3d33da…). No fallback.
- **Snapshot (guard capture 4 Dec 15:01–15:02 CET; IG views / reach · hook hold · watch ratio · YT):**

| Reel | Age | IG views / reach | Hook hold | Watch | YT |
|---|---|---|---|---|---|
| TIL-21 toast | 6.7 d | 1,663 / 1,146 | 60.5 % | 55 % | 1,038 |
| TIL-22 bacteria | 6.0 d | 187 / 138 | 61.6 % | 59 % | 1,017 |
| TIL-23 ship push | 5.0 d | 1,658 / 1,168 | 66.8 % | 64 % | 1,190 |
| TIL-24 lightning (EXPLORE) | 4.0 d | 1,410 / 1,048 | 62.5 % | 56 % | 332 |
| TIL-25 mantis (E22 r1) | 71.9 h | 165 / 128 | 72.6 % | 58 % | 1,396 |
| TIL-26 phone (EXPLORE, E24) | 47.0 h | 243 / 188 | 59.0 % | 49 % | 1,211 |
| TIL-27 ice warship (E22 r2) | 1 h | 0 / 0 | – | – | 0 |

Totals 50,789 views (IG 24,748 + YT 26,041) · IG followers 6 · YT subs 9 · 0 shares ever · 0 breakouts (max 3,285 = 3.7× the 884 median).
- **Findings:** (1) IG tier fixed within ~20–30 h, bimodal (upper ≈ 1.0–1.2 k reach vs low ≤ 190), unrelated to hook hold (TIL-25 best hold, low tier) — medium confidence; (2) E24 self-test r1 landed low (n = 1, low confidence); (3) YT steady and IG-independent; conversion still 0.
- **Adjustment applied:** none — NEXT BUILD INSTRUCTION (29 Nov + Claudio "1 ok 2 ok") followed: **TIL-28 = EXPLORE X2-a "Could you outrun an avalanche?"** (binding; tag without #NN; hook "Never run downhill from this." over a slab cracking above a hiker; HUD 0 → 100 km/h in 5 s; chase cam fastest human 45 km/h vs 100+ km/h; "go sideways" rule; twist ≈ 90 % triggered by the victim or their party; ⚠️ disclaimer). End card binds **TIL-29 = CORE V6 your heart vs a hummingbird (E22 r3)**.
- **Experiment status:** E19 EXPLORE 3 built (24 upper, 26 low, 28 in READY); E22 r1 fail at 24 h, r2 live 4 Dec (24 h read at the 7 Dec capture ≈ 72 h — no capture on Sat/Sun), r3 next; E24 r1 low tier at 47 h.
- **For the 6 Dec weekly check:** with posts Mon/Wed/Fri the guard capture never lands at ~24 h for Wed/Fri posts (next capture is 48–72 h later); the checkpoint grid should switch to "first capture after ≥ 44 h" or add one cheap capture — Make-credit trade-off for Claudio.

### Weekly check 5 Dec 2026 (ran Saturday 15:51 EET, one day before the usual Sunday slot; covers 29 Nov 11:08 → 5 Dec 15:51)
- Make 8451991 exec 942f209d… and 8451995 exec c09ca647… (status 1; capture 14:51 CET = 15:51 EET); competitor 8550000 exec 53411069… (status 1). Store 250779: 52 superseded rows and 8 comp-* rows deleted. IG scenario returns the newest 25 media (and ≤ 30 days): TIL-01 / TIL-02 IG rows are the 1 / 2 Dec captures.
- **Growth KPIs first (v3 rule 4):** breakouts **0 of the last 14**; max ÷ median on lifetime views (TIL-01..27) IG 4.1× (3,285 vs 800), YT 1.6× (1,741 vs 1,091). Shares **0** (27 reels). Follows: IG 6 → 6, YT subs 9 → 10 = **0.27 per 1,000 IG reach** (1 on 3,732 accounts reached by TIL-23..27; target ≥ 1). TIL-27 at 23.8 h = 1,736 IG views (> 1,000 in 24 h; 1.6× the ≈ 1.1 k same-age median of TIL-13..26; not a v3 ≥ 5× breakout).
- **Totals 52,666 views (IG 26,487 + YT 26,179), +9,588 vs 29 Nov 11:08 (43,078), +22 %** (IG +5,217, YT +4,371). Daily path: 29 Nov 16:02 43,100 · 30 Nov 45,934 · 2 Dec 48,973 · 4 Dec 50,789 · 5 Dec 52,666. IG followers 6 · YT subs 10.

| Reel | Age | IG views / reach | Hook hold | Avg watch (ratio) | Shares / saves / comments | IG likes per 1k reach | YT views / likes |
|---|---|---|---|---|---|---|---|
| TIL-16 egg on Everest | 310 h | 1,661 / 1,157 | 62.4 % | 8.65 s (58 %) | 0/0/0 | 5.2 | 396 / 4 |
| TIL-17 popcorn on Mars | 283 h | 800 / 590 | 62.4 % | 8.49 s (57 %) | 0/0/0 | 6.8 | 687 / 7 |
| TIL-18 water on the Moon | 264 h | 166 / 125 | 56.0 % | 8.03 s (54 %) | 0/0/0 | 24.0 | 460 / 3 |
| TIL-19 balloon on Mars | 240 h | 565 / 419 | 63.7 % | 8.29 s (55 %) | 0/0/0 | 2.4 | 981 / 3 |
| TIL-20 candle in space | 216 h | 1,583 / 1,083 | 70.3 % | 10.46 s (70 %) | 0/1/0 | 7.4 | 1,139 / 14 |
| TIL-21 toast | 185 h | 1,663 / 1,146 | 60.5 % | 8.22 s (55 %) | 0/0/0 | 4.4 | 1,038 / 15 |
| TIL-22 bacteria | 168 h | 187 / 138 | 61.6 % | 8.79 s (59 %) | 0/0/0 | 7.2 | 1,017 / 5 |
| TIL-23 push a ship (CORE) | 144 h | 1,659 / 1,169 | 66.8 % | 9.61 s (64 %) | 0/0/0 | 5.1 | 1,190 / 15 |
| TIL-24 lightning vs car (EXPLORE) | 120 h | 1,410 / 1,048 | 62.5 % | 8.38 s (56 %) | 0/0/0 | 6.7 | 332 / 0 |
| TIL-25 mantis (CORE, E22 r1) | 96 h | 165 / 128 | 72.6 % | 8.69 s (58 %) | 0/0/0 | 7.8 | 1,404 / 1 |
| TIL-26 phone (EXPLORE, E24) | 72 h | 245 / 189 | 59.3 % | 7.35 s (49 %) | 0/0/0 | 5.3 | 1,211 / 5 |
| TIL-27 ice warship (CORE, E22 r2) | 23.8 h | 1,736 / 1,198 | 61.7 % | 9.22 s (61 %) | 0/0/0 | 4.2 | 119 / 6 |

- **CORE vs EXPLORE (since TIL-23; n = 3 vs 2):** median IG reach 1,169 vs 619; max IG views 1,736 vs 1,410; median YT 1,190 vs 772; breakouts 0 vs 0; shares 0 vs 0; follows not attributable per reel. E19 first read: no signal for EXPLORE yet.
- **E16 / follows per reel:** IG followers flat on every daily capture; the one new YT sub appeared between 4 Dec 16:02 and 5 Dec 15:51 (TIL-27's first day, but TIL-27 has only 119 YT views: not attributed).
- **Missing:** per-reel follows and profile visits (rejected by the IG API for Reels), retention curves, 24 h captures for Wed/Fri posts under the Mon/Wed/Fri capture rhythm.
- **Findings (≥ 48 h except TIL-27):**
  1. **Conversion is the failing dated target** (high): 0 shares on 27 reels, 0 IG follows since 17 Nov, 0.27 follows+subs per 1,000 reach this week. "Shares > 0 by 13 Dec" is likely to be missed: only TIL-28..30 publish before then and the caption share line has never produced one.
  2. **IG tier stays two-level** (medium): this week upper = ship 1,169, lightning car 1,048, ice warship 1,198; low = mantis 128, phone 189. Hook hold does not predict it (72.6 % landed low). A history premise tied to a freezer ice cube reached the upper tier (n = 1), so history is not a reason to reject a topic that passes the hook gate.
  3. **Peer's largest hits name a second person** (low–medium, one account): @what.if.explainer "your lips never touch" 1.93 M (515× its median), "part of you never left your mom" 334 k (young); followers 3,913 → 5,903 since 29 Nov.
- **Experiment status:** E22 first read — r1 128 (fail), r2 1,198 (pass, 23.8 h): 1 of 2, r3 = TIL-29 decides; verdict 13 Dec. E19 first read — no verdict (above). E24 r1 final at 72 h: 189 reach, watch 49 %, 0 shares — weak, n = 1, no rule. No experiment verdict this week.
- **Three ideas from finding 1:** (a) **E25 built-in recipient:** premise + spoken hook concern the viewer AND one specific other person they know (you and your mum, whoever shares your kitchen); (b) E26 argument-settling last line (a verdict worth forwarding, no added CTA); (c) E23 follow invite tied to the series promise. **Selected variable for this week: E22, finished** (one major variable at a time). **E25 queued next** (CORE, from TIL-32, if the 13 Dec check confirms).
- **E25 record (pre-registered, not started):** observation 0 shares in 27 reels; peer pattern above → hypothesis: a named recipient inside the premise gives a reason to send → variable: premise/hook includes the second person → metric: shares per 1,000 IG reach → baseline 0 → review after 3 CORE reels at ≥ 48 h.

NEXT BUILD INSTRUCTION (from 5 Dec 2026 weekly check; holds for the builds 7 Dec → 13 Dec, i.e. TIL-29, TIL-30, TIL-31, until the next weekly check writes a new line): **keep current — finish E22, no new variable.** **TIL-29 = CORE V6 your heart at a hummingbird's pace** (binding: TIL-28 end card; E22 r3: your hand on your chest in the first 0.5 s beside the racing hummingbird heart). Read-out rule set in advance: V6 sits close to the low-tier animal/biology family, so keep the frame and hook about YOU and your hand (hummingbird as the comparison, not the subject); if it still lands low, the 13 Dec verdict treats topic as a confound. **TIL-30 = CORE V5 sound at walking speed** (E22 hand kept as constant; everyday kitchen scene). **TIL-31 = EXPLORE X1-d microwave myth** (not part of E22). Constants: 15 s / Kokoro 1.10, hook gate + send test, E13 opening on CORE, caption v2 + follow line, FOLLOW pill 5.0–8.2 s + end card, ⚠️ "Don't try this." (E24 line only for harmless self-tests), lane rotation, no planets, verified science, safe content, 16:00 guard Mon/Wed/Fri. E22 verdict 13 Dec (pass = ≥ 2 of 3 reels ≥ 1,000 IG reach at the nearest capture; TIL-29's will be ≈ 48 h, 11 Dec). E25 does not start before that check.

### Week 4 (29 Nov – 5 Dec 2026), written 5 Dec
- **Output:** 5 reels (TIL-23..27) on the new Mon/Wed/Fri rhythm from 1 Dec; none missed; 4 on time, TIL-25 +6 min (fallback after the guard schedule change). TIL-28 in READY for Mon 7 Dec 16:00.
- **Worked:** guard + READY buffer; 3 of 5 reels in the upper IG tier; YouTube ≈ 1.2–1.4 k on TIL-25/26.
- **Did not:** shares and follows; mantis and phone self-test in the low IG tier; YouTube low on TIL-24 (332) and so far on TIL-27 (119 at 23.8 h).
- **Bottlenecks:** (1) no reason to send; (2) no outlier; (3) IG first-tier gate; (4) 24 h read-outs missing for Wed/Fri posts.
- **Next week:** TIL-28 (7 Dec), TIL-29 (9), TIL-30 (11); E22 verdict and E19 mid gate 13 Dec. **No new playbook version** (v3 + recovery plan stand).
- **Retain:** E22, E19, 16:00 guard, hook gate. **Stop:** nothing new. **Retest:** E24 only if a weekly check asks.
- **Decisions for Claudio:** checkpoint for Wed/Fri posts — recommended: use the first capture at ≥ 44 h (free) instead of adding a capture (Make credits).

- **5 Dec 2026 (Claudio, chat: "ok" to the @simloop.lab finding):** new experiment **E27 "same ___, one change"** approved (evidence: CAMPAIGN_LOG.md → ad-hoc simloop.lab check; their top reels are controlled A/B setups with an everyday stake, 3.41 M / 221 k / 206 k / 147 k vs their median 6,753). Placed in EXPLORE slots so E22 (CORE) is not disturbed.

NEXT BUILD INSTRUCTION (5 Dec 2026, Claudio-approved addendum; supersedes the 5 Dec weekly line only where stated): **TIL-29 and TIL-30 unchanged** (E22 r3 + constant, exactly as the 5 Dec weekly line). **E27 starts on EXPLORE slots TIL-31, TIL-33, TIL-35:** each is a side-by-side of the SAME everyday scene with ONE change (label both sides, e.g. "SAME BOWL · SAME 2 MIN"), the viewer is asked to predict in the first 1.5 s (spoken hook names the outcome to bet on, e.g. "One of these is still cold inside."), and the reveal comes at the payoff beat; the stake is a real, everyday risk or surprise the viewer could meet tomorrow (kitchen, home, road), inside our identity (still a "what if/impossible-sounding" claim, verified science, ⚠️ "Don't try this." line). **TIL-31 = X1-d microwave myth built in the E27 frame** (same bowl of soup, same power and time: wide shallow plate vs deep mug; ~1–2 cm penetration → the mug's centre heats only by conduction; verify penetration depth and a stand-time/temperature source before use, hedge). TIL-33 = X4-b, TIL-35 = X4-c (EPISODES.md X4 block), unless the weekly check reorders. Never copy @simloop.lab topics or scripts (no car/bottle, hammer, boat, brakes): principle only. **Primary metric:** IG shares per 1,000 reach (baseline 0 on 27 reels); **secondary:** IG reach at ~24–44 h vs CORE median 1,169 and the EXPLORE median 619; breakout = ≥ 5× rolling median. **Review:** after TIL-35 at ≥ 48 h (≈ 19 Dec). Confound noted: E27 changes the EXPLORE template inside E19 (allowed: "template may break" in EXPLORE); E19 reads CORE vs EXPLORE breakout as before. All other constants from the 5 Dec weekly line stand. E25 still waits for the 13 Dec check.

- **5 Dec 2026 (Claudio, chat: "run everyday"):** cadence back to **one reel every day at 16:00 EET** from Sun 6 Dec. Scheduled tasks changed: guard trig_01Jw9wU3qh6WieLreYp8Xs8z → daily 15:54; build trig_01PSvXysB1senrDr3qnQrZSF → daily 16:07 (both were Mon/Wed/Fri since 2 Dec). Every NEXT BUILD INSTRUCTION reference to "Mon/Wed/Fri" now reads "daily"; the build order is unchanged (TIL-28 posts 6 Dec, then TIL-29, TIL-30, TIL-31 = first E27 reel ≈ 9 Dec). "TOMORROW" on the end card is literal again. Trade-off: ~2.3× the build runs and Make credits of the Mon/Wed/Fri rhythm. E22 verdict stays 13 Dec (all three reels then ≥ 48 h).

### Production run 5 Dec 2026 (manual, 18:30–19:55 EET)
Slot filled by Claudio's extra TIL-28 post (18:23:54) — nothing sent. Capture 5 Dec 17:26 CET (store 250779, trimmed −35 stale rows).
| Reel | Age | IG views / reach | Hook hold | Watch | YT |
|---|---|---|---|---|---|
| TIL-23 push a ship | 6.1 d | 1,659 / 1,169 | 66.8 % | 9.6 s | 1,190 |
| TIL-24 lightning (EXPLORE) | 5.1 d | 1,410 / 1,048 | 62.5 % | 8.4 s | 332 |
| TIL-25 mantis (E22 r1) | 98 h | 165 / 128 | 72.6 % | 8.7 s | 1,408 |
| TIL-26 phone (EXPLORE, E24) | 74 h | 245 / 189 | 59.3 % | 7.3 s | 1,211 |
| TIL-27 ice warship (E22 r2) | 26 h | 1,736 / 1,198 | 61.7 % | 9.2 s | 157 |
| TIL-28 avalanche (EXPLORE) | 0 h | 0 / 0 | – | – | 0 |
Totals 52,708 views (IG 26,487 + YT 26,221) · IG followers 6 · YT subs 10 · shares 0 · breakouts 0 (max ÷ median = 3,285 / 800 = 4.1×). Medians TIL-01..27: IG views 800, reach 590, hook hold 62.4 %, watch 9.0 s, YT 1,091.
Findings: E22 r2 pass (1,198 ≥ 1,000); low tier stays frozen after day 1; conversion 0. Adjustment: none. Built TIL-29 = V6 (E22 r3) into READY for 6 Dec 16:00; end card binds TIL-30 = V5. Experiment status: E22 r3 live 6 Dec (read 7 Dec capture, verdict 13 Dec); E27 starts TIL-31; E25 waits for 13 Dec.

### Weekly check 6 Dec 2026 (Sunday 11:07 EET; covers 5 Dec 15:51 → 6 Dec 11:07, only ~19 h because the 5 Dec check ran a day early)
- **Data gap (decision for Claudio):** Make 8451991 (IG insights, exec 3f34e727… and retry 50c4bd54…) and 8550000 (competitors, exec 35eb677c…) report status 1 / SUCCESS but write **no rows** (IG: 1 operation, ~0.6 s, zero media returned; competitor: 10 ops, 0 rows). YT scenario 8451995 (exec 3861bf68…) worked: capture 6 Dec 10:07 CET. Cause not visible through the API; the Facebook/Instagram connection 12324496 (token expiry shown 27 Jan 2027) most likely needs reauthorizing, as on 27 Nov. Last verified IG capture = 5 Dec 17:27 CET (age ≈ 17 h at run time). **Risk: the 16:00 publish may fail on the same connection.** Cheap fix proposed (not applied): remove the Ignore handler on module 6 and add a "0 media → error" filter so the run fails loudly instead of reporting SUCCESS with no data.
- Store 250779 pruned (listing had hit 100): 49 superseded rows deleted (YT 5 Dec rows, 9 stale comp-* rows from 5 Dec); newest per media kept.
- **Totals (IG as of 5 Dec 17:27 CET, YT as of 6 Dec 10:07 CET):** IG 26,487 + YT 27,485 = **53,972 views** (+1,306 vs 52,666 on 5 Dec 15:51, all YT; IG not refreshed). YT subscribers **9** (was 10 on 5 Dec, one unsubscribe or a count correction), IG followers 6 (stale). Shares 0, breakouts 0.
- **New reads:** TIL-28 avalanche (EXPLORE X2-a) at 17.7 h: **YT 1,174 views / 14 likes** (normal-high for day 1, ≈ 1.1× the 1,091 median); IG unreadable until the connection works (24 h read due 6 Dec 16:00). TIL-27 YT 233 (was 119 → 157 → 233, still low). TIL-24..26 YT unchanged (332 / 1,407 / 1,212). No reel reached a new IG checkpoint this period.
- **Competitors:** no data this week (0 rows). Last group = 5 Dec table in CAMPAIGN_LOG.md; principles unchanged.
- **Findings:** none new (≥ 48 h evidence unchanged: IG tier bimodal, 0 shares, 0 IG follows since 17 Nov). Confidence in the 5 Dec findings unchanged.
- **Experiment status:** E22 r3 = TIL-29 posts today 16:00 (≥ 48 h on 8 Dec); verdict 13 Dec. E27 starts TIL-31. E19 and E24 unchanged. No verdict this week.
- **Week review (6 Dec, short):** output 1 reel since the last check (TIL-28 extra post, 5 Dec 18:23); none missed; READY holds TIL-29. Bottleneck this run: measurement outage (IG), not production. Next: TIL-29 6 Dec, TIL-30 7 Dec, TIL-31 8 Dec (E27).

NEXT BUILD INSTRUCTION (from 6 Dec 2026 weekly check): **keep current** — the 5 Dec weekly line and the 5 Dec Claudio-approved addendum stand unchanged (no new evidence in 19 h; IG data unavailable). Builds on the daily cadence: TIL-29 (E22 r3) posts 6 Dec, TIL-30 = CORE V5 (hand constant), TIL-31 = EXPLORE X1-d microwave in the E27 frame; E22 verdict and E19 mid gate at the 13 Dec check. If the IG connection stays broken, builds continue on the 5 Dec IG data and YT data; do not change variables on YT alone.

### Weekly check 6 Dec 2026 — redo with restored data (IG capture 6 Dec 11:02 CET, YT 10:07 CET, competitors 11:02 CET)
- **Correction:** the first Instagram pull (11:07 EET) returned zero media; a retry (exec 66280ab1…, 77 ops) and the competitor run (exec b1f52e1b…) worked, so the "data gap" above is closed. Store 250779 pruned again (34 rows: 25 superseded IG, 9 comp-*). Open proposal: make 8451991 fail loudly on zero media.
- **Totals 55,369 views (IG 27,884 + YT 27,485), +2,703 vs 5 Dec 15:51 (52,666)** (IG +1,397, YT +1,306). IG followers 6 → **7** (first gain since 17 Nov), YT subs 10 → 9: net 0. Shares 0, saves 2, likes 115 on 28 reels. Breakouts 0 (max ÷ median 3,285 / 800 = 4.1×).
- **TIL-28 avalanche (EXPLORE X2-a) at 17.6 h:** IG 1,391 views / 1,029 reach, hook hold 61.9 %, watch 8.72 s (58 %), 3 likes, 0 shares; YT 1,174 / 14 likes. Upper IG tier; > 1,000 IG views in < 24 h (not a v3 breakout: ≈ 1.2× the core median).
- **E19 read (3 vs 3, since TIL-23):** median reach CORE 1,171 (1,171 / 129 / 1,199) vs EXPLORE 1,029 (1,048 / 189 / 1,029); breakouts 0 vs 0; shares 0 vs 0. Gap closed vs 5 Dec (1,169 vs 619). Mid gate 13 Dec unchanged.
- **E22:** r1 129 (fail), r2 1,199 (pass), r3 = TIL-29 posts 6 Dec 16:00; verdict 13 Dec. No experiment verdict this week.
- **Competitors (6 Dec):** small peers lead views ÷ followers: what.if.explainer 0.62 (6.2 k followers, median 3.8 k), simloop.lab 0.45 (15.1 k, median 6.8 k); big accounts 0.03–0.33. Over-performers: simloop.lab same 1 L bottle / same car / same wall 3.42 M (504×), dead-blow hammers 282 k (42×, young); what.if.explainer lips never touch 1.97 M (517×), dogs vs cats drinking 2.24 M (588×), "part of you never left your mum" 417 k (110×), grandma held you twice 33 k (8.6×, young). Supports E27 and E25. NEXT BUILD INSTRUCTION unchanged: **keep current**.
- **Report:** infographic published (artifact "Impossible Lab Weekly Report") and saved as reports/weekly-2026-12-06.html; standing rule from Claudio (6 Dec): every weekly run produces one.

### Production run 6 Dec 2026 (16:07 EET, daily)
- Slot: filled by the guard (TIL-29 16:00:47, exec 92b529d4…, FB c65503fa…). Nothing sent by this run.
- Snapshot (guard capture 6 Dec 15:01 CET; IG views / reach · hook hold · watch · YT):
| Reel | Age | IG | Hook hold | Watch | YT |
|---|---|---|---|---|---|
| TIL-23 ship (CORE) | 7.0 d | 1,661 / 1,173 | 66.7 % | 9.6 s (64 %) | 1,190 |
| TIL-24 lightning (EXPLORE) | 6.0 d | 1,410 / 1,048 | 62.5 % | 8.4 s (56 %) | 332 |
| TIL-25 mantis (E22 r1) | 5.0 d | 166 / 129 | 72.8 % | 8.7 s (58 %) | 1,407 |
| TIL-26 phone (EXPLORE, E24) | 4.0 d | 245 / 189 | 59.3 % | 7.3 s (49 %) | 1,212 |
| TIL-27 ice warship (E22 r2) | 49 h | 1,738 / 1,199 | 61.6 % | 9.2 s (61 %) | 258 |
| TIL-28 avalanche (EXPLORE) | 21.6 h | 1,403 / 1,033 | 61.9 % | 8.7 s (58 %) | 1,233 |
| TIL-29 heart (E22 r3) | 0 h | 0 / 0 | – | – | 0 |
- Totals 55,465 views (IG 27,896 + YT 27,569); IG followers 7; YT subs 9; shares 0; breakouts 0 (max ÷ median 3,285 / 758 = 4.3×). Medians TIL-01..26: IG views 758, reach 556, hook hold 62.5 %, watch 8.9 s.
- Findings: E19 CORE vs EXPLORE now ≈ 1.17 k vs 1.03 k median reach (gap closing); IG tier fixed after day 1 (TIL-23/27 flat); conversion still 0.
- Adjustment applied: none (NEXT BUILD INSTRUCTION "keep current"). Built TIL-30 = CORE V5 sound at walking speed, E22 POV hand constant, kitchen scene; end card binds TIL-31 = X1-d microwave myth (E27 r1).
- Experiment status: E22 r3 TIL-29 live (24 h read 7 Dec), verdict 13 Dec; E27 starts TIL-31 (8 Dec post); E19 mid gate 13 Dec.


### Production run 7 Dec 2026 (16:07 EET build run)
Slot: filled by the guard (TIL-30 16:01:25, exec 573c69d1… SUCCESS 5 ops, FB 47f8aa53… SUCCESS 3 ops) — this run sent nothing. Stats: guard capture 7 Dec 15:01–15:02 CET (store 250779 pruned: 40 superseded snapshots deleted; listing had returned exactly 100).
| Reel | Age | IG views / reach | Hook hold | Watch (ratio) | Shares / saves | YT |
|---|---|---|---|---|---|---|
| TIL-24 lightning (EXPLORE) | 168.0 h | 1,410 / 1,048 | 62.5 % | 8.4 s (56 %) | 0 / 0 | 332 |
| TIL-25 mantis (E22 r1) | 143.9 h | 166 / 129 | 72.8 % | 8.7 s (58 %) | 0 / 0 | 1,407 |
| TIL-26 phone (EXPLORE) | 120.0 h | 245 / 189 | 59.3 % | 7.3 s (49 %) | 0 / 0 | 1,213 |
| TIL-27 ice warship (E22 r2) | 72.0 h | 1,738 / 1,199 | 61.6 % | 9.2 s (61 %) | 0 / 0 | 265 |
| TIL-28 avalanche (EXPLORE) | 45.6 h | 1,415 / 1,044 | 62.2 % | 8.7 s (58 %) | 0 / 0 | 1,290 |
| TIL-29 heart (E22 r3) | 24.0 h | 1,623 / 1,140 | 69.2 % | 9.1 s (61 %) | 0 / 0 | 1,139 |
| TIL-30 sound (CORE) | 0 h | 0 / 0 | – | – | – | 0 |
Totals: 58,266 views (IG 29,532 + YT channel 28,734) · IG followers 7 · YT subscribers 9 · 0 IG shares on 29 reels. Medians TIL-01..28: IG views 884, reach 670.
Findings: (1) **E22 criterion met early** — TIL-29 1,140 reach at 24 h → 2 of 3 rounds ≥ 1,000 (r2 1,199, r3 1,140); high confidence on the threshold, low on causality (topic confound: all three upper-tier reels are winner-family topics). Formal verdict stays 13 Dec. (2) Three consecutive upper-tier reels (1,044–1,199 reach) across CORE and EXPLORE: the tier now looks set by topic family more than by slot type (medium confidence, n = 3). (3) Conversion unchanged: 0 shares, followers flat at 7 — the gap E27 targets.
Adjustment applied: none (NEXT BUILD INSTRUCTION "keep current" + 5 Dec addendum). Built **TIL-31 = EXPLORE X1-d microwave myth in the E27 frame** (same soup, same power, same 2 min; plate vs mug; predict hook "One is still cold inside."; thermal cut-away reveal) into READY for 8 Dec 16:00; end card binds **TIL-32 = V13 paper boat vs cargo ship (CORE, lane D)**.
Experiment status: E22 verdict 13 Dec (criterion met); E27 r1 = TIL-31 posts 8 Dec (24 h read 9 Dec); E19 mid gate 13 Dec; E25 waits for 13 Dec.

### Production run 8 Dec 2026 (16:07 EET build run)
**Slot:** the guard did not publish. Fallback TIL-31 webhook 16:14:06 → held 34 min in Make's queue (Make API degraded) → IG 16:48:26 (exec cba80444… 5 ops; FB e3f2b6ef… 3 ops). Capture by this run (8451991 16:49, 8451995 17:02); store 250779 pruned (38 rows).
| Reel | Age | IG views / reach | Hook hold | Watch | YT |
|---|---|---|---|---|---|
| TIL-25 mantis (E22 r1) | 7.0 d | 166 / 129 | 72.8 % | 8.7 s | 1,407 |
| TIL-28 avalanche (EXPLORE) | 70.4 h | 1,425 / 1,051 | 62.4 % | 8.8 s | 1,386 |
| TIL-29 heart (E22 r3) | 48.8 h | 1,624 / 1,142 | 69.1 % | 9.1 s | 1,149 |
| TIL-30 sound (CORE) | 24.8 h | 1,489 / 1,098 | 68.0 % | 9.2 s | 1,439 |
| TIL-31 microwave (E27 r1) | 0 h | 0 / 0 | – | – | 3 |
Totals 59,843 views (IG 31,033 + YT channel 28,810); IG followers 7; YT subs 9; 0 shares on 31 reels.
Findings: (1) four upper-tier reels in a row (TIL-27..30), TIL-30 hook hold 68.0 % — medium confidence: winner family + E22 hand hold the tier (retain). (2) IG reach freezes after day 1 (TIL-28 +7, TIL-29 +2 since 7 Dec) — high confidence (retain day-1 read). (3) Shares still 0 — E27 r1 posted 49 min late: note as a confound in the 19 Dec review.
Adjustment applied: none (NEXT BUILD INSTRUCTION "keep current"). Built **TIL-32 = CORE V13 paper boat vs cargo ship** (E22 hand drops the paper boat at 0.10 s; bolt sinks; cut-away hull "AIR"; crates → hull settles, displaced water glows; teaspoon vs 200,000+ t; paper soaks and sinks) into READY; end card binds **TIL-33 = X4-b steel spoon vs wooden spoon (E27 r2)**.
Experiment status: E22 verdict 13 Dec (criterion met); E27 r1 live, r2 next; E19 mid gate 13 Dec; E25 waits.

NEXT BUILD INSTRUCTION (9 Dec 2026, Claudio in chat: "similar format as whatif with audio" → test approved (Higgsfield AI video, 30 s, follow + disclaimer kept but subtle) → "strart from dec 9 slot and go on"): **every reel from the 9 Dec slot uses the What-If format** and this supersedes the 15 s / Blender / title / fact-chip / FOLLOW-pill / THE REAL SCIENCE card / TOMORROW end-card template (and the "15 s length and animated look stay" clause of the earlier 9 Dec W-lane amendment; the W-lane content rules stay). Format spec = episodes/33-caffeine-whatif + pipeline/whatif/: 30 s; second-person story ("This is you…"), 8–10 short lines, mirrored last line; 6 Higgsfield shots (Seedance 2.5 via model auto, 9:16, 720p, 5 s, generate_audio false, ≈ 35 credits each, photoreal cinematic macro, "no text"); 0.4 s cross-fades; Kokoro am_michael speed 0.98; captions 2–4 words at 1300 px; tiny top-left source notes; last ~3 s: "Follow @the.impossible.lab" + one-line disclaimer note; cinematic pad + sub drone + pulse, voice-ducked; −14 LUFS. Caption v2 unchanged (⚠️ + 🔔 lines). TIL-33 caffeine posts 9 Dec; TIL-34 = X4-b steel vs wooden spoon in this format; then winner-family topics per rule D. TIL-32 paper boat parked as emergency fallback. Experiments: E22 hand and E27 frame end (format confound); the 13 Dec check compares What-If reels with the median of TIL-23..31 on IG reach at ≈ 24 h, watch ratio and shares per 1,000 reach. Higgsfield budget: ≈ 210–245 credits per reel; balance 1,126 after TIL-33 ⇒ ≈ 4–5 reels unless Claudio tops up.

- 9 Dec 2026 (Claudio, chat: "480p"): What-If shots are generated at **480p** (15 credits per 5 s shot ≈ 90 per reel, cap 110 incl. one regeneration) and upscaled to 1080×1920 in assemble.sh; low-credit stop at < 150. Supersedes the 720p / ≈ 35 credits line above. TIL-33 (already built) stays at 720p.

- Production run 9 Dec 2026 (16:07–16:50 EET): guard filled the slot (TIL-33, first What-If reel, on time). Store 250779 pruned (97 superseded snapshots). Stats: still 0 shares in 33 reels; TIL-31 (E27 r1) 988 reach at 23 h with hook hold 56.5 %. Adjustment applied: none (9 Dec NEXT BUILD INSTRUCTION + 480p line applied). Built **TIL-34 = X4-b steel vs wooden spoon** in the What-If format (W-lane r1: verdict + sources in caption) into READY for 10 Dec; Higgsfield 7 × 15 = 105 credits (shot 6 regenerated once: steel→wood morph), balance 1,021. Next: winner-family shortlist in EPISODES.md (I8 turkey first).
- Production run 10 Dec 2026 (16:07–16:30 EET): guard filled the slot (TIL-34 on time). TIL-33 What-If r1 day-1: 114 IG reach / 46.8 % hook hold / 22 % watch ratio / YT 164 — ≈ 10× below the TIL-23..31 median; flagged to Claudio (decision: keep What-If after TIL-34/35 reads or revert to the 15 s Blender format). Adjustment A1 applied: verdict inside line 1. Built **TIL-35 = I8 turkey myth** (What-If r3, W-lane r2) into READY for 11 Dec; Higgsfield 6 × 15 = 90 credits, balance 896. Next: X1-b head heat.
NEXT BUILD INSTRUCTION (10 Dec 2026, Claudio in chat: "Go back to normal format everyday"): **every reel from the 11 Dec slot uses the normal 15 s Blender format** again; this supersedes the 9 Dec What-If NEXT BUILD INSTRUCTION and its 480p line (What-If r1 TIL-33: 114 IG reach at 25 h, hook hold 46.8 %). Template = TIL-31 / TIL-32: pipeline/ (voice.py af_heart 1.10 → timeline.py → scene.py Blender/Cycles 540×960 → overlay.py → audio_mix.py → encode), config.py 15.0 s; series pill + 2-line title, 2–3 fact chips, FOLLOW pill, THE REAL SCIENCE card with red disclaimer line, TOMORROW end card that binds the next build's topic, FOLLOW @the.impossible.lab pill, E22 POV hand in the first 0.5 s, loop to the hook framing. No Higgsfield. Content rules kept: winner-family topic gate (you/your body + kitchen or everyday object + outcome that sounds wrong), W-lane (myth-buster verdict + source in caption), and the hook states the surprising verdict inside the first 2 s (A1). 11 Dec slot = TIL-32 (READY); 11 Dec build = TIL-36 from the winner-family shortlist (first item buildable from Blender primitives; X1-b head heat first). TIL-35 (What-If turkey) parked. The 13 Dec weekly check compares TIL-32/36+ with the TIL-23..31 median; What-If is closed (TIL-33/34 reads kept for the record).
- Production run 11 Dec 2026 (16:07–17:55 EET): guard filled the slot (TIL-32 paper boat, first normal-format reel after What-If, on time). Store 250779 pruned (32). Stats: TIL-34 (What-If r2) 1,065 IG reach at 24 h = median; TIL-31 990 at 71 h; 0 shares in 35 reels. Adjustment: none (10 Dec NEXT BUILD INSTRUCTION applied). Built **TIL-36 = X1-b "you don't lose most heat through your head"** (normal 15 s Blender, W-lane verdict + BMJ source) into READY for 12 Dec; end card binds **TIL-37 = I6 "Does hot water freeze faster?"**.
- Production run 12 Dec 2026 (16:07–17:00 EET): guard filled the slot (TIL-36 head-heat myth, on time). Store 250779 pruned (31). Stats: TIL-32 (normal format back) 1,023 IG reach at 25 h = 0.93× median, hook hold 59.0 %; 0 shares in 36 reels. Adjustment: none (10 Dec NEXT BUILD INSTRUCTION applied). Built **TIL-37 = I6 "Hot water doesn't freeze faster"** (normal 15 s Blender, W-lane verdict + Sci. Rep. 2016 source) into READY for 13 Dec; end card binds **TIL-38 = I11 "How much of your ice cube is hidden?"**.

### Weekly check 13 Dec 2026 (Sunday 11:07 EET; covers 6 Dec 11:02 → 13 Dec 10:07 CET)
Capture: Make 8451991 (exec 7f11a48a…) + 8451995 (c1def3a7…) 13 Dec 10:07 CET; competitors 8550000 (c43b8da3…) 10:08 CET. Store 250779 pruned in three passes (30 + 30 + 23 superseded rows) and the 9 comp-* rows deleted. TIL-01..10 IG = their last captures (1–11 Dec, frozen).
**KPIs:** breakouts 0 (max ÷ median: IG views 2.3×, reach 2.1×, YT 1.7×) · IG shares per 1,000 reach **0** (13 Dec target > 0 **missed**) · follows+subs per 1,000 reach ≈ 0.45 this week (3 / ≈ 6.6 k reach on the week's reels; target ≥ 1) · totals **72,258** views (IG 36,815 + YT 35,443 per-video sum; channel counter 35,336), **+16,889** vs 6 Dec (IG +8,931, YT +7,958) · IG followers 7 (0) · YT subs 12 (+3; not attributable to one reel) · IG likes 159, reposts 13, saves 3, comments 0.

| Reel | Age | IG views / reach | Hook hold | Watch (ratio) | Shares / saves (per 1,000 reach) | YT views / likes |
|---|---|---|---|---|---|---|
| TIL-23 ship | 331 h | 1,664 / 1,177 | 66.7 % | 9.6 s (64 %) | 0 / 0 | 1,195 / 15 |
| TIL-24 lightning | 307 h | 1,410 / 1,048 | 62.5 % | 8.4 s (56 %) | 0 / 0 | 332 / 0 |
| TIL-25 mantis | 283 h | 168 / 130 | 72.2 % | 8.6 s (57 %) | 0 / 0 | 1,409 / 1 |
| TIL-26 phone | 259 h | 245 / 189 | 59.3 % | 7.3 s (49 %) | 0 / 0 | 1,217 / 5 |
| TIL-27 ice warship | 211 h | 1,739 / 1,200 | 61.7 % | 9.2 s (61 %) | 0 / 0 | 265 / 6 |
| TIL-28 avalanche | 185 h | 1,432 / 1,054 | 62.2 % | 8.7 s (58 %) | 0 / 0 | 1,451 / 15 |
| TIL-29 heart | 163 h | 1,625 / 1,143 | 69.1 % | 9.1 s (61 %) | 0 / 0 | 1,156 / 10 |
| TIL-30 sound | 139 h | 1,490 / 1,100 | 68.1 % | 9.2 s (61 %) | 0 / 0 | 1,943 / 13 |
| TIL-31 microwave (E27) | 114 h | 1,425 / 992 | 56.4 % | 8.3 s (55 %) | 0 / 0 | 692 / 5 |
| TIL-33 coffee (What-If) | 91 h | 120 / 116 | 47.3 % | 6.7 s (22 % of 30 s) | 0 / 0 | 228 / 8 |
| TIL-34 spoons (What-If, W) | 67 h | 1,197 / 1,075 | 68.0 % | 12.5 s (42 % of 30 s) | 0 / 0 | 1,229 / 27 |
| TIL-32 paper boat | 43 h | 1,462 / 1,024 | 59.0 % | 9.2 s (61 %) | 0 / 1 (0 / 0.98) | 1,209 / 7 |
| TIL-36 head heat (W) | 19 h | 1,564 / 1,093 | 65.0 % | 9.4 s (63 %) | 0 / 0 | 1,154 / 5 |
Medians over 35 reels: IG views 1,410, reach 1,024, hook hold 62.4 %, watch 9.0 s, YT 1,139. Follows / profile visits / retention curves per reel: not available.

**Findings**
1. **Reach plateau.** 8 of 9 reels TIL-27..36 sit at 992–1,200 IG reach (the exception: TIL-33, 30 s What-If, 116); nothing above 2.1× median since the start. High confidence on the pattern; "no sends → no wider distribution" is a hypothesis.
2. **Conversion is the bottleneck.** 0 shares on 35 reels / 26 k summed reach; IG followers flat at 7. High confidence.
3. **E22 passes** (TIL-25 130, TIL-27 1,200, TIL-29 1,143: 2 of 3 ≥ 1,000; mean hook hold 67.7 % vs 62.4 %). Retain the hand as the standing opening. Low–medium confidence on causality (topic confound).

**Experiment status:** E22 PASS → closed, retained. E19 mid gate: CORE (25, 27, 29, 30, 32) median reach 1,100, max ÷ median 1.09×; EXPLORE/W (24, 26, 28, 31, 36) 1,048, 1.03×; 0 vs 0 breakouts → gate **not triggered**, mix unchanged. W-lane vs CORE: not judged (only one W reel ≥ 48 h, in the What-If format) → 20 Dec. E27: 0 shares on TIL-31 / 34 / 32 so far → read 20 Dec. E16: ≈ 0.45 per 1,000, no lift. E25: starts TIL-38. Pivot gate 27 Dec: on course to trigger (0 breakouts, 0 shares since TIL-24).

NEXT BUILD INSTRUCTION (from 13 Dec 2026 weekly check; holds the builds 13 Dec → 19 Dec, i.e. TIL-38..TIL-44, posts 14–20 Dec): **change ONE variable = E25, a named second person in the hook.** The spoken first line AND the on-screen title involve the viewer's everyday object/body AND one specific other person they know by role (your dad, your flatmate, your barista…), with the surprising verdict still inside 2 s (A1) and the hook ≤ 7 words (e.g. TIL-38: "Your friend's ice hides 90 %."; verify the figure first). The statement must be true; no "send/tag/share" wording on screen or in voice, no real people, never mocking. Constants: normal 15 s Blender format, E22 hand (now standing after its pass), W-lane verdict + source in caption, caption v2 share line naming the same person, follow invite, disclaimer line, 16:00 slot. Topics: TIL-38 = I11 ice cube (binding), then the shortlist I10, X2-c, I3, V12, I7, N1, N2 (skip space; end cards keep binding the next one). E26 / E28 / E23 wait. Primary metric: IG shares per 1,000 reach at ≥ 48 h (baseline 0 in 35 reels). Review: 20 Dec weekly check on TIL-38..41; signal = ≥ 2 shares across them with median reach ≥ 900; TIL-42..44 keep E25 until that check rules, and no rule becomes permanent without a retest.

### Week 5 (6–13 Dec 2026), written 13 Dec
- **Output:** 7 reels (TIL-29, 30, 31, 33, 34, 32, 36); 0 missed; 1 late (TIL-31, ~49 min, guard did not publish). READY holds TIL-37 for today 16:00. Format changed twice (What-If 9–10 Dec, back to normal from 11 Dec).
- **Worked:** winner-family topics + hand in frame hold ≈ 1.1 k reach; TIL-29/30 hook hold ≈ 68–69 %; YT subs +3.
- **Did not work:** sends (0), IG follows (0), What-If r1 (116 reach).
- **Bottleneck:** a reason to send. Not production, not the hook.
- **Next week:** E25 on TIL-38..44; read W-lane, E27 and E25 on 20 Dec. No new playbook version (evidence does not support one).


- Production run 13 Dec 2026 (16:07–17:45 EET): guard filled the slot (TIL-37 hot water, on time 16:00:47). Store 250779 pruned (28). Stats: TIL-36 at 25 h 1,098 IG reach (1.0× median), hook hold 64.8 %; 0 shares in 37 reels. Adjustment: none (13 Dec E25 instruction applied). Built **TIL-38 = I11 "Your friend's ice is 92 % hidden"** (E25 r1, normal 15 s Blender) into READY for 14 Dec; end card binds **TIL-39 = I10 "Can ice burst a steel pipe?"**.

- Production run 14 Dec 2026 (16:07–17:50 EET): guard filled the slot (TIL-38 ice cube, 16:01:37). Store 250779 pruned (27). Stats: TIL-37 at 23 h 1,257 IG reach (1.14× median), hook hold 69.5 %, watch 72 %, 2 saves; 0 shares in 38 reels. Adjustment: none (13 Dec E25 instruction applied, r2). Built **TIL-39 = I10 "Ice doesn't burst your dad's pipes"** (normal 15 s Blender) into READY for 15 Dec; end card binds **TIL-40 = X2-c "Can quicksand swallow you?"**. Render ≈ 55 min + 20 min label fix (2 CPUs, ~18 s/frame per process).

- Production run 15 Dec 2026 (16:07 EET): guard filled the slot (TIL-39 pipes, on time). Store 250779 pruned (89). Stats: TIL-38 (E25 r1) 103 IG reach at 24 h (0.09× median, series low), hook hold 60.2 %, watch 39 %, YT 889 normal; 0 shares in 38 reels. Adjustment: none (13 Dec E25 instruction applied, r3; hook kept as a number-free denial). Built **TIL-40 = X2-c "Quicksand can't swallow your brother"** (normal 15 s Blender) into READY for 16 Dec; end card binds **TIL-41 = I3 "Is your air faster than a jet?"**. Render ≈ 47 min for 360 frames, 2 CPUs.

- Production run 16 Dec 2026 (16:07 EET): guard filled the slot (TIL-40 quicksand, on time). Store 250779 pruned (48). Stats: TIL-39 (E25 r2) 1,124 IG reach at 24 h (1.02× median), hook hold 70.2 %, watch 54 %, YT 915; TIL-38 still 104 at 48 h; 0 shares in 39 reels. Adjustment: none (13 Dec E25 instruction applied, r4). Built **TIL-41 = I3 "Your mom's kitchen air outruns a jet"** (normal 15 s Blender) into READY for 17 Dec; end card binds **TIL-42 = V12 "Your life in heartbeats"**. Render ≈ 75 min for 360 frames incl. four partial re-renders (15–25 s/frame per process, 2 CPUs).

- Production run 17 Dec 2026 (16:07 EET): guard filled the slot (TIL-41 kitchen air, on time). Store 250779 pruned (48). Stats: TIL-40 (E25 r3) 2 IG reach at 24 h with YT 983 normal (IG distribution failure, cause unknown, push sent); TIL-39 1,126 at 48 h; TIL-38 104 at 72 h; 0 shares in 40 reels. Adjustment: none (13 Dec E25 instruction applied, r5; E25 flagged for the 20 Dec check: 2 of 3 reels far below median). Built **TIL-42 = V12 "Running saves your dad's heartbeats"** (normal 15 s Blender) into READY for 18 Dec; end card binds **TIL-43 = I7 "Does a skate melt the ice?"**. Render ≈ 69 min for 360 frames (20–25 s/frame per process, 2 CPUs), no re-renders.

- Production run 18 Dec 2026 (16:07 EET): guard filled the slot (TIL-42 heartbeats, on time 16:00:09). Store 250779 pruned (48). Stats: TIL-41 (E25 r4) 605 IG reach at 24 h (0.57× median), hook hold 63.6 %, watch 51 %; TIL-40 still 2 at 48 h (single-post IG failure — TIL-41 distributed normally); 0 shares in 42 reels. Adjustment: none (13 Dec E25 instruction applied, r6; E25 stays flagged for 20 Dec). Built **TIL-43 = I7 "Your sister's skates don't melt ice"** (normal 15 s Blender, Physics Today 2005 / JPCL 2018 / PRL 2026) into READY for 19 Dec; end card binds **TIL-44 = N1 "Do wet clothes steal your heat?"**. Render ≈ 37 min for 360 frames, no re-renders.

- Production run 19 Dec 2026 (16:07 EET): guard filled the slot (TIL-43 skates, on time 16:00:06). Store 250779 pruned (48). Stats: **TIL-42 (E25 r5, "your dad") 3 IG shares + 1 repost at 24 h = 6.1 per 1,000 reach — first shares since TIL-24**, reach 494 (0.47× median), hook hold 65.2 %, watch 58 %; TIL-40 72 h still 2 (YT 1,244); TIL-36 7 d 1,098. Adjustment: none (13 Dec E25 instruction applied, r7; role "your dad" repeated as the only data point with sends). Built **TIL-44 = N1 "Your dad's wet shirt steals his heat"** (normal 15 s Blender; Engineering ToolBox / HyperPhysics / UMN Sea Grant) into READY for 20 Dec; end card binds **TIL-45 = N2 "Does cold weather give you a cold?"**. Render ≈ 72 min + 7 min label fix (2 CPUs).

### Weekly check 20 Dec 2026 (Sunday 11:07 EET; covers 13 Dec 10:07 → 20 Dec 10:07 CET)
Capture: Make 8451991 (exec 324129ed…) + 8451995 (b7abc689…) 20 Dec 10:07–10:08 CET, no gaps (IG token OK, 42 reels, 42 YT rows); competitors 8550000 (bc878a0d…) 10:08 CET. Store 250779: 50 superseded 19 Dec rows + 9 comp-* rows deleted (84 left, one row per media). TIL-01..10 IG = their last captures (1–11 Dec, frozen). TIL-44 posts today 16:00 (READY) and is not in this read.
**KPIs:** breakouts **0** (max ÷ median: IG views 2.57× [TIL-09, old], reach 2.13×; this week's best TIL-37 views 1.5×, reach 1.25×; YT 1.7×) · IG shares per 1,000 reach **0.64 on the week** (3 shares, all TIL-42, / 4,675 reach on TIL-37..43; target ≥ 1 by 27 Dec) · follows + subs per 1,000 reach **0** (IG followers 7, YT subs 12, both flat all week; target ≥ 1 **missed**) · totals **86,311** views (IG 43,247 + YT 43,064 per-video sum; YT channel counter 41,922), **+14,053** vs 13 Dec (IG +6,432, YT +7,621) · IG likes 191, saves 5, reposts 15, comments 0, shares 3 (42 reels, 30.8 k summed reach = 0.10 shares per 1,000).

| Reel | Age | IG views / reach | Hook hold | Watch (ratio) | Shares / saves (per 1,000 reach) | YT views / likes |
|---|---|---|---|---|---|---|
| TIL-37 hot water (W) | 163 h | 1,944 / 1,260 | 69.6 % | 10.8 s (72 %) | 0 / 2 | 1,147 / 9 |
| TIL-38 ice cube (E25 r1) | 139 h | 130 / 104 | 60.6 % | 5.9 s (39 %) | 0 / 0 | 1,008 / 8 |
| TIL-39 dad's pipes (r2) | 115 h | 1,359 / 1,129 | 70.3 % | 8.1 s (54 %) | 0 / 0 | 917 / 7 |
| TIL-40 quicksand (r3) | 91 h | 2 / 2 | n/a | n/a (2 plays) | 0 / 0 | 1,244 / 6 |
| TIL-41 kitchen air (r4) | 67 h | 763 / 608 | 63.7 % | 7.6 s (51 %) | 0 / 0 | 966 / 2 |
| TIL-42 dad's heartbeats (r5) | 43 h | 704 / 513 | 64.3 % | 8.7 s (58 %) | **3 / 0 (5.8)** + 1 repost | 1,139 / 6 |
| TIL-43 sister's skates (r6) | 19 h | 1,519 / 1,059 | 72.2 % | 12.4 s (83 %) | 0 / 0 | 1,038 / 6 |
Medians over 42 reels: IG views 1,278, reach 1,008, hook hold 62.8 %, YT 1,133. Per-reel follows / profile visits / retention curves: not available.

**Findings**
1. **E25 failed its pre-declared signal.** TIL-38..41: 0 shares, median reach 356 (bar: ≥ 2 shares, median ≥ 900). Across TIL-38..43: 3 shares on 1 of 6 reels, median reach 561 (the four reels that distributed normally: 513–1,129, median 834 vs the 1,058 CORE median). A named second person adds no reach and no consistent sends. High confidence on "no reach lift"; shares n = 1.
2. **Only one reel was ever sent this month: TIL-42, "your dad's heartbeats" (5.8 shares per 1,000 reach at below-median reach).** Same "your dad" framing on TIL-39 and TIL-44 pending gave 0, so the person is not the trigger; the premise is a candidate (a number about the life/health of someone you love, which you would repeat to them). Low confidence (n = 1) → hypothesis E29, to be retested before any rule.
3. **Retention is no longer the bottleneck.** TIL-43: hook hold 72.2 % and watch ratio 83 % (best of the normal format) yet reach 1,059 = median; TIL-39 70.3 %, TIL-37 69.6 %. The ceiling stays ≈ 1,100 reach per reel (21 of 42 reels ≥ 1,000, max 2,149; none above 2.2×) and 13 of 42 reels sit under 200 (2 of this week's 7: TIL-38 104, TIL-40 2). Bimodal: a reel either gets the ~1 k test batch or fails. "Test batch never expands because nobody sends" is a hypothesis, not proven. Medium confidence on the pattern.

**Experiment status (verdicts):** **E25 → closed, NOT passed** (not made a rule; "your <person>" stays allowed in hook and in the caption share line, no longer required). **W-lane vs CORE → no reach advantage** (W-lane TIL-36..43 median reach 834, max ÷ median 1.5×, 0 breakouts, 3 shares; CORE TIL-23..31 median 1,058, 1.1×, 0 breakouts, 0 shares): W content rules kept as standing, not credited with lift. **E27 → closed, no signal** (0 shares on TIL-31 / 34 / 32; median reach 1,024 = baseline). **E16** (follow invite): 0 follows + subs this week, 0.0 per 1,000 reach, no lift measurable in 30 days; invite stays (Claudio's standing rule). E22 stays standing. E26 / E28 / E23 wait. **Pivot gate 27 Dec:** 0 breakouts since TIL-24 holds; the "0 shares" condition no longer holds (TIL-42) → proposal to Claudio below.

NEXT BUILD INSTRUCTION (from 20 Dec 2026 weekly check; holds the builds 20 Dec → 26 Dec, i.e. TIL-45..TIL-51, posts 21–27 Dec): **change ONE variable = E29, care-stake premise.** The verdict corrects a belief a viewer would repeat to, or about, someone they care about at home (a parent's, a sibling's, a child's body, health or everyday safety), with one concrete number or action the viewer can quote. Order: TIL-45 = N2 cold weather / colds (binding, TIL-44 end card), then N11 knuckles, N12 sugar, N13 gum, N14 dim-light reading, N15 5-second rule, N16 shaving (EPISODES.md; verify every figure, hedge where evidence is mixed, cite the source in the caption; N3..N10 kitchen items wait). Applies to TIL-45..51 only. Constants: normal 15 s Blender format, E22 hand, verdict inside 2 s (A1), W-lane source in caption, caption v2 (share line naming the same kind of person + series line with the follow invite), follow invite on card, disclaimer line, 16:00 slot, safe content (no medical advice: "what the evidence shows", see-a-doctor line where health is touched). The hook may use a person by role where natural (E25 no longer required). Primary metric: IG shares per 1,000 reach at ≥ 48 h (baseline 3 in 42 reels = 0.10; TIL-42 5.8). Review: 27 Dec weekly check on TIL-45..48 (≥ 67 h old): signal = ≥ 2 shares across them with median reach ≥ 900; if met, retest on TIL-49..51 before any rule; if 0–1 shares, drop E29 and the pivot proposal goes to Claudio for 27 Dec. TIL-44 (wet shirt, care-stake, E25 r7) is the pre-read.

### Week 6 (13–20 Dec 2026), written 20 Dec
- **Output:** 7 reels (TIL-37..43), all on time, 0 missed, 0 late; READY holds TIL-44 for today 16:00.
- **Worked:** retention (TIL-43 83 % watch, hook hold 72 %); first IG shares since TIL-24 (TIL-42, 3); YT +7.6 k views (≈ 1 k per reel, stable).
- **Did not work:** E25 (no reach lift, 2 of 6 reels distribution failures), follows (0), breakouts (0), IG ceiling ≈ 1.1 k reach.
- **Bottleneck:** distribution after the first test batch (reason to send), not hook or production.
- **Next week:** E29 care-stake premises on TIL-45..51; read on 27 Dec together with the pivot gate. No new playbook version (E29 is a single data point away from a hypothesis).

**Amendment 20 Dec 2026 ~12:30 EET (Claudio: "swap"; applies to the 20 Dec NEXT BUILD INSTRUCTION, same variable E29):** order after TIL-45 = N2 becomes **TIL-46 = N17 voice (air + bone conduction), TIL-47 = N18 stomach surface lining (≈ 3 d), TIL-48 = N19 skeleton (≈ 10 %/yr)**, then N11 knuckles, N12 sugar, N13 gum, N14 dim light, N15 5-second rule, N16 shaving. Figures verified 20 Dec (sources in EPISODES.md N17–N19); use the wording limits listed there. Review and signal unchanged (27 Dec, TIL-45..48).

**Production run 20 Dec 2026 (16:07 EET):** guard published TIL-44 on time; nothing sent. Guard capture 20 Dec 15:02 CET: TIL-43 24 h 1,069 reach (1.01×), hold 72.2 %, 83 % watched, 0 shares; TIL-42 48 h 3 shares (the only sends); totals 86,192 views, IG 7 followers, YT 12 subs. Applied the 20 Dec NEXT BUILD INSTRUCTION (E29 r1) without adjustment: built TIL-45 = N2 "Cold alone can't give you colds." (care-stake: mom's coat warning, payoff "Half right"; lab result hedged in voice and card). TOMORROW card binds TIL-46 = N17 (voice on a recording).

**Production run 21 Dec 2026 (16:07 EET):** guard published TIL-45 on time; nothing sent. Guard capture 21 Dec 15:01 CET: TIL-44 24 h 296 reach (0.28×), hold 61.9 %, 0 shares; TIL-42 72 h 513 reach, 3 shares (only sends); TIL-43 48 h 1,069 (flat); totals 87,349 views, IG 7 followers, YT 12 subs. Applied the 20 Dec NEXT BUILD INSTRUCTION + swap amendment (E29 r2) without adjustment: built TIL-46 = N17 "Others hear your recorded voice." (air + bone conduction; payoff "the voice your mom knows"; hedged "much closer to what they hear"). TOMORROW card binds TIL-47 = N18 (stomach surface lining ≈ 3 d).

**Production run 22 Dec 2026 (16:07 EET):** guard published TIL-46 on time; nothing sent. Guard capture 22 Dec 15:02 CET: TIL-45 24 h 550 reach (0.52×), hold 56.5 %, **2 shares** (E29 r1, first sends since TIL-42); TIL-43 72 h 1,069 (flat), hold 72.2 %; TIL-39 7 d 1,129; totals 88,800 views, IG 7 followers, YT 12 subs. Applied the 20 Dec NEXT BUILD INSTRUCTION (E29 r3) without adjustment: built TIL-47 = N18 "Your stomach lining is days old." (flat verdict hook, payoff "Last week's stew in Dad's fridge? Older than his stomach lining."; human 3–6 d range in voice, mouse ≈ 3 d on card). TOMORROW card binds TIL-48 = N19 (skeleton ≈ 10 %/yr).

**Production run 23 Dec 2026 (16:07 EET):** guard published TIL-47 on time; nothing sent. Guard capture 23 Dec 15:02 CET: TIL-46 24 h 203 reach (0.19×), hold 50.2 % (lowest of the normal format), 0 shares, 2 saves; TIL-45 48 h 556 (flat), 2 shares; TIL-44 72 h 298; TIL-40 7 d 2 (final IG failure); totals 89,575 views, IG 7 followers, YT 12 subs. Applied the 20 Dec NEXT BUILD INSTRUCTION (E29 r4) without adjustment: built TIL-48 = N19 "Your skeleton is rebuilding right now." (osteoclast/osteoblast macro + femur cut-away; ≈ 10 %/yr, spongy 28 %, solid 4 %; payoff "Not quite the one from last Christmas."). TOMORROW card binds TIL-49 = N11 (knuckle cracking vs arthritis; DeWeber 2011 JABFM).


**Production run 24 Dec 2026 (16:07 EET):** guard published TIL-48 on time; nothing sent. Guard capture 24 Dec 15:02 CET: TIL-47 24 h 440 reach (0.42×), hold 55.3 %, 0 shares; TIL-45 72 h 556 (flat), 2 shares; TIL-41 7 d 608 (final); totals 90,593 views, IG 7 followers, YT 12 subs. E29 reach gate (median ≥ 900 by 27 Dec) is out of reach (TIL-45..47 median 440). Applied the 20 Dec NEXT BUILD INSTRUCTION (E29 r5) without adjustment: built TIL-49 = N11 "Knuckle cracking doesn't cause arthritis." (joint cavity MRI, Unger 50-year one-hand test, DeWeber 2011 18 % vs 22 %; payoff "So Dad's habit? Annoying. Not arthritis."). TOMORROW card binds TIL-50 = N12 (sugar and hyperactivity; Wolraich 1995 JAMA to verify).

**Production run 25 Dec 2026 (16:07 EET):** guard published TIL-49 on time; nothing sent. Guard capture 25 Dec 15:01 CET: TIL-48 24 h 110 reach (0.10×, lowest normal-format 24 h since TIL-40), hold 50.9 %, watch 5.0 s = 33 %, 0 shares; TIL-46 72 h 205; TIL-42 7 d 513 (3 shares, final); totals ≈ 90,950 views, IG 7 followers, YT 12 subs. E29 r1–r4 median reach 323 → 27 Dec reach gate failed; pivot proposal due at the weekly check. Applied the 20 Dec NEXT BUILD INSTRUCTION (E29 r6) without adjustment: built TIL-50 = N12 "Sugar doesn't make kids hyper." (Wolraich 1995 JAMA 23 blind trials; Hoover & Milich 1994 35 boys on placebo). TOMORROW card binds TIL-51 = N13 (swallowed gum, 7 years; verify NIH / Cleveland Clinic / paediatric source).


**Production run 26 Dec 2026 (16:07 EET):** guard published TIL-50 on time; nothing sent. Guard capture 26 Dec 15:01 CET: TIL-49 24 h 116 reach (0.11×), hold 32.8 % (lowest ever), watch 4.4 s = 29 %, 0 shares; TIL-47 72 h 441 (flat); TIL-43 7 d 1,071 (final); totals ≈ 91,850 views, IG 7 followers, YT 12 subs. Applied the 20 Dec NEXT BUILD INSTRUCTION (E29 r7, N13 binding) with ONE adjustment because today's numbers clearly contradict the body-premise order (TIL-46..49 reach 205/441/110/116 vs object-physics TIL-39/41/43 ≈ 1,070–1,130): built TIL-51 "Swallowed gum doesn't stay seven years." as an object you can follow (gum ball through stomach and gut; Mayo Clinic, Cleveland Clinic ≈ 40 h, Milov 1998), and its TOMORROW card binds TIL-52 = N5 (cold-glass condensation, kitchen physics) instead of N14. The 27 Dec weekly check / Claudio's pivot decision may override N5.

---
## NEXT BUILD INSTRUCTION — RECOVERY PLAN / PLAYBOOK v4 (approved by Claudio 26 Dec 2026 17:37 CET: "ok all")
This supersedes the 20 Dec E29 instruction and settles the 27 Dec pivot proposal (the weekly check reports on it; it does not reopen it). Full analysis: claude.ai artifact "Impossible Lab: competitor analysis and recovery plan" (26 Dec; competitor snapshot Make 8550000 exec 02a64745…, 17:17 CET).
**Diagnosis:** the bottleneck is sendability, not topic or hook. 19 of 48 reels stopped at 1,000–1,249 IG reach (Instagram's first test pool), only 2 ever passed it; 5 shares + 9 saves in 49 reels (≈ 0.4 per 1,000 reach). Best ÷ median: us 4× vs what.if.explainer 431×, simloop.lab 24×. Eras: what-if in impossible places median 555 (max 2,149); everyday physics & objects median 1,066 (13/18 ≥ 1,000); family myths median 370 (1/10).
**Rules for every build from TIL-53:**
1. Topic families (alternate): (a) BASE = everyday objects / kitchen physics with a visible consequence; (b) OUTLIER SHOT = "WHAT IF YOU…" with your body or food in a strange liquid or condition (olive oil, syrup, hole through the Earth). Banned: planets/space settings, family bolt-ons ("your dad's…" decoration), health myths.
2. Structure: line 1 + an on-screen tag pose a BET in the first second ("FASTER OR SLOWER?", "A or B?", with the two options visible side by side); the reveal lands around 5–7 s; the last spoken line is a true personal kicker about the viewer or someone they know (true in itself, never decoration) or a funny/gross fact.
3. Caption: a specific "Send this to the friend who…" line (keep), plus the follow line and "⚠️ Don't try this." before the hashtags (keep).
4. Hit amplification: any reel ≥ 2× the rolling median at ~24 h gets a sequel (same family, next premise) built into READY within 48 h; tell Claudio to pin it on IG; note a second YouTube title in the run log.
5. Keep: 15.0 s, Kokoro af_heart 1.10, follow invite 5.0–8.2 s, verified sources, safe content, 1 reel a day (budget: no extra cadence).
6. Topic order = "RECOVERY QUEUE" in EPISODES.md, top to bottom; the end card binds the next item.
**AI-picture test — HYBRID (Claudio 27 Dec 2026 07:26 CET: "yes to hybrid"; replaces the all-AI hero-shot version):** TIL-58, TIL-60, TIL-62 (posts 2, 4, 6 Jan) open on a realistic Higgsfield shot (0–2 s hook: a real-looking person/food in the impossible situation, the two bet options visible if possible) and may use one more realistic shot for the kicker (last line); everything in between (labels, arrows, side-by-side comparison, numbers) stays clean Blender 3D. TIL-57, TIL-59, TIL-61 are the all-Blender controls. Same narration rules, overlays, card, 15.0 s. Shots: Higgsfield generate_video, model auto, 9:16, 480p, 5 s, no audio, "no text" in the prompt, upscaled to 1080×1920 (as in the 9 Dec What-If notes); ≈ 15–30 credits per reel, cap 45 incl. one regeneration; low-credit stop < 60 (balance 435 at 26 Dec). Why: the 9–10 Dec all-AI What-If test (TIL-33 116 reach, TIL-34 1,075, 0 shares; confounded by 30 s, slower voice, health topic) showed realism alone does not lift reach; the hypothesis now is that a realistic first second stops the scroll, while 3D explains better. Metric: IG reach at 24 h, hook hold, shares + saves per 1,000 reach; win = ≥ 1.5× reach or ≥ +8 pts hook hold vs the controls → hybrid becomes the default. Record credits per reel. If a run has no Higgsfield tools or credits fail, build the all-Blender version and flag the slot to Claudio.
**Gates:** 3 Jan median IG reach (TIL-52..58) ≥ 1,000 · 10 Jan shares + saves per 1,000 reach ≥ 3 · 17 Jan ≥ 1 reel ≥ 5× median (≈ 5,000 views) · 31 Jan IG followers ≥ 100, YT subs ≥ 50. **17 Jan go/no-go:** no reel past 5,000 views → report to Claudio for a decision (pause the channel or move its budget to the best format); do not decide alone.

**26 Dec 2026 (interactive, Claudio present):** TIL-51 (gum myth, E29 r7) pulled from READY into PARKED; TIL-52 "WHAT IF YOU SWAM IN SYRUP?" built and put first in READY (built before the bet rule; its hook states the answer) for 27 Dec 16:00 (Gettelfinger & Cussler 2004 AIChE J, doi 10.1002/aic.10389: ≈ 310 kg guar gum in a 25 m pool, viscosity 1.92 mPa·s ≈ 2× water, 16 swimmers, times within ≈ 4 %; Cussler: "it looked like snot"; Ig Nobel 2005). Note: TIL-50's end card promised "SWALLOWED GUM" tomorrow; accepted break.

**Production run 27 Dec 2026 (16:07 EET):** guard published TIL-52 on time (exec 7239b593…, FB 6776114…); nothing sent. Guard capture 27 Dec 15:01 CET: TIL-50 24 h 211 reach (0.36×), hold 56.3 %, watch 7.2 s = 48 %, 0 sends; TIL-48 72 h 110 (flat); TIL-44 7 d 298 (final); rolling median reach 590 (49 reels), TIL-44..50 median 211; lifetime shares + saves 0.37 per 1,000 reach; IG 7 followers, YT 12 subs; views 92,576 (IG 45,661 + YT 46,915). Findings: (1) the E29 care-stake week is the weakest era (median 211, 0.36×) — confirms the recovery decision; (2) hook hold recovered from 32.8 % (TIL-49) to 56.3 % (TIL-50) but reach did not, so the first-test-pool ceiling, not the first second alone, is the constraint; (3) YouTube keeps a separate floor (TIL-49 884 views at 48 h vs 116 IG reach). Applied the recovery-plan NEXT BUILD INSTRUCTION unchanged: TIL-53 V2 hole through the Earth, first BET opening, all-Blender; TOMORROW binds B1 raw vs boiled egg (BASE).

**Production run 28 Dec 2026 (16:07 EET):** guard published TIL-53 on time (exec 9a706264…, FB 2fbebd19…); nothing sent. Guard capture 28 Dec 15:01 CET: TIL-52 (recovery r1, V1 syrup) 24 h reach 1,117 = 1.86× the 599 median (50 reels) and 5.3× the E29 median 211, views 1,489, hook hold 68.8 % (best since TIL-43), watch 9.5 s = 63 %, 0 shares/saves, YT 1,051; TIL-49 72 h 116 (flat); TIL-45 7 d 556 (final); lifetime shares + saves 0.35 per 1,000 reach; IG 7 followers, YT 12 subs; views 95,259 (IG 47,151 + YT 48,108). Findings: (1) the first recovery reel lifted hold by ≈ +13 pts and reach ≈ 5× vs the E29 week — the family choice works; (2) it still stopped in the first test pool (1,000–1,250) with 0 sends — sendability is still the bottleneck, as diagnosed; (3) YouTube matched (1,051 at 24 h). Applied the recovery-plan NEXT BUILD INSTRUCTION unchanged: TIL-54 B1 raw vs boiled egg, bet opening #2, all-Blender; TOMORROW binds V3 teaspoon of neutron star (kitchen scale). Queue +B3 (ice in tap vs salt water, verified UIUC).

**Production run 29 Dec 2026 (16:07 EET):** guard published TIL-54 on time (exec 39fccd5b…, FB 03cb3f01…); nothing sent. Guard capture 29 Dec 15:02 CET: TIL-53 (recovery r2, V2 hole through the Earth, first bet opening) 24 h reach 110 = 0.19× the 590 median (51 reels), views 146, hook hold 51.8 % (−17 pts vs TIL-52), watch 11.0 s = 73 % (best ratio of the normal format), 0 sends, YT 126; TIL-52 48 h 1,117 (flat), YT 1,187; TIL-50 72 h 211 (flat); TIL-46 7 d 205 (final); lifetime shares + saves 0.35 per 1,000 reach; IG 7 followers, YT 12 subs; views 95,614 (IG 47,298 + YT 48,316). Findings: (1) TIL-53 lost the first second (hold 51.8 %) and stayed in the lowest tier — one data point, confounded by a space-adjacent premise and the first text-only bet; (2) those who stayed watched 73 % — the explanation works, the entry does not; (3) YouTube also dropped (126 vs ~1,000), so it is the premise/hook, not an IG account issue. Applied the recovery-plan NEXT BUILD INSTRUCTION unchanged (binding V3); within the plan, the bet is now shown visually (tilted seesaw the viewer can judge at a glance) and the premise kept on a kitchen table. TIL-55 built into READY; TOMORROW binds B2 ice on wood vs metal. Queue +B4 (egg sinks/floats, UIUC 2177). Higgsfield credits used: 0.

**Production run 30 Dec 2026 (16:07 EET):** guard published TIL-55 on time (exec 41628666…, 16:00:09, 5 ops; FB 6504b333…); nothing sent. Guard capture 30 Dec 15:02 CET: TIL-54 (recovery r3, B1 raw vs boiled egg, bet opening #2) 24 h reach 372 = 0.65× the 573 median (52 reels), views 464, hook hold 49.5 %, watch 7.2 s = 48 %, 0 sends, YT 53; TIL-53 48 h 110 (flat); TIL-52 72 h 1,117 (flat), YT 1,188; TIL-47 7 d 441 (final); lifetime shares + saves 0.35 per 1,000 reach; IG 7 followers, YT 12 subs; views ≈ 96,150 (IG 47,762 + YT 48,389). Store 250779 pruned (48 superseded 29 Dec rows, 106 left). Findings: (1) BASE beat OUTLIER this week (TIL-54 372 vs TIL-53 110) but neither left the lowest tiers; (2) both bet openings held < 52 % vs 68.8 % for the no-bet TIL-52 — two confounded points, read TIL-55 (visual bet) before any change; (3) YouTube dropped from ≈ 1,000 to 126 / 53 at 24 h on the two bet reels — hypothesis: question titles, not the content. 3 Jan reach gate (median TIL-52..58 ≥ 1,000) is at risk (TIL-52..54 median 372). Applied the recovery-plan NEXT BUILD INSTRUCTION unchanged (binding B2): TIL-56 ice on wood vs metal built into READY (bet = the two objects themselves, obvious answer voiced at 2 s, reveal 4.5 s), all-Blender; TOMORROW binds V5 Dead Sea (TIL-57, all-Blender control). Queue +B5 (paper on a book). Higgsfield credits used: 0.

**Production run 31 Dec 2026 (16:08 EET):** guard published TIL-56 on time (exec d80058a2…, 16:00:08, 5 ops; FB c0c148ff…); nothing sent. Guard capture 31 Dec 15:02 CET: TIL-55 (recovery r4, V3 neutron-star teaspoon, first visual bet) 24 h reach 126 = 0.23× the 556 median (53 reels), views 173, hook hold 57.5 % (+6–8 pts vs the text-bet reels TIL-53/54), watch 9.7 s = 65 %, 0 sends, YT 1,018; TIL-53 72 h 110 (flat); TIL-48 7 d 110 (final); lifetime shares + saves 0.35 per 1,000 reach; IG 7 followers, YT 12 subs; views ≈ 97,380 (IG 47,936 + YT 49,442). Store 250779 pruned (48 superseded rows, 108 left). Findings: (1) the visual bet lifted hook hold (57.5 % vs 51.8 / 49.5 %) but IG distribution stayed in the lowest tier — the remaining gap is the premise, not the opening (neutron star = space-adjacent, the family that underperforms); (2) YouTube rebounded to 1,018 at 24 h with a question title → the "question titles hurt YT" hypothesis is weakened; YT swings with the premise; (3) the only recovery reel near 1,000 IG reach is still the body-in-liquid OUTLIER (TIL-52 syrup 1,117). 3 Jan reach gate (median TIL-52..58 ≥ 1,000) at 249 on 4 reels — expected to fail; report at the gate. Applied the recovery-plan NEXT BUILD INSTRUCTION unchanged (binding V5): TIL-57 "What if you swam in the Dead Sea?" built into READY (bet = same figure in two tanks at the same height, FLOAT HIGHER / SINK pills; reveal 3.9 s; kicker "every tiny cut stings like fire"), all-Blender hybrid-test control, 0 Higgsfield credits. TOMORROW binds B3 ice in salt vs tap water (TIL-58, hybrid slot): rule D alternation (V5 OUTLIER → BASE) takes precedence over the STATE note that pencilled V4 for TIL-58. Queue +B6.

## NEXT BUILD INSTRUCTION — PLAYBOOK v5: ANSWER-FIRST (Claudio 31 Dec 2026: "Use the suggestions explained in the video https://youtu.be/mq-lTGn-ykM")
Source: "Tested for Creators", data study of 3,098 Shorts on 47 channels (Higgsfield video analysis, 31 Dec). **Checked 1 Jan against the video file Claudio uploaded (video-only download, no audio track; all 131 on-screen frames at 4 s read):** the rules below match the charts. Corrections and additions: the headline "77 %" is the share of the view difference explained by WHICH CHANNEL posted the Short (winning channels = a format you get in 1 second, same format + new idea each time; losing channels = random topics, a new style every week, famous stories retold); a second plateau ("view jail ~30K": 19.7 % of Shorts end at 20K–50K) sits above the 1K wall (9.3 % at 1,000–1,778); streaks: after a 5× reel the chance that one of the next 5 is a hit (3× normal) goes 19 % → 38 %, after a 0.2× flop it drops for ~3 reels ("1 flop ≠ dead channel"); 14 of 24 channels with a 100K+ Short got it by Short #7, while channels that never did posted up to 174; hashtags in the title ≈ +5 % (0.95× → 1.01×), length, posting time, day, frequency and breaks ≈ no effect. Monetization slides (requirements said to double on 1 Feb 2027) are the video's claim, not verified here and not relevant at 12 subscribers. Supersedes rules 1, 2 and 4 of PLAYBOOK v4; every other v4 rule and every standing rule stays in force.
**Our own recipe audit (31 Dec, the video's 3-step method on store 250779):** median of the last 20 reels = 407 IG reach / 525 IG views / 942 YT views. Hits ≥ 3× median: IG reach = olive oil 2,149 (5.3×), hot water 1,262 (3.1×); IG views = 11 reels (mercury, olive oil, Jupiter, coffee, Everest egg, round flame, toast, finger + ship, ice warship, hummingbird heart, hot water), all 13 Nov–13 Dec. **Shared recipe: line 1 + frame 0 state the surprising ANSWER as a claim about you or an everyday object or liquid** ("You'd sink in a pool of olive oil.", "Hot water does NOT freeze faster.", "You can't drown in a pool of mercury."); hook hold 60–72 %. Bet openings since 28 Dec (TIL-53..55) held 49.5–57.5 %, so the bet costs the first second.
**Rules from TIL-57 on:**
1. ONE FORMAT, new idea every time: "the surprising true claim about YOU + an everyday object, liquid or situation, shown and then explained". BASE and OUTLIER topics are both ideas inside this one format; alternation is no longer a rule (prefer the family of the latest hit). Look and length stay the same (15 s Blender, same overlays).
2. FIRST FRAME, SOUND OFF: frame 0 shows the strangest moment, the result itself (e.g. the person already floating high in the Dead Sea), and the title + one pill make it readable without audio. Line 1 (≤ 6 words) states the answer as a claim. No bet, no "A or B?" pills, no withheld reveal; the rest of the reel explains why. QA: look at frame 0 muted. Can a stranger tell what is happening and why it is strange? If not, fix it.
3. LENGTH: as long as the story needs, never padded (the house 15.0 s stays; the data show < 20 s is fine).
4. HITS = ≥ 3× the median IG views of the last 20 reels at ~24 h → the next 5 reels use the same recipe (same format + same kind of idea + new twist), and Claudio pins the hit. A run of flops → change the IDEA, never the posting time or cadence.
5. JUDGE AFTER 10, PIVOT BY 30: judge v5 after 10 reels (TIL-57..66, ≈ 10 Jan). If no reel reaches ≥ 3× median by reel 30 of v5, change the idea, not the timing.
6. TITLES: add one topical hashtag to the YouTube/Facebook title (e.g. "What if you swam in the Dead Sea? #physics"; the publisher appends #Shorts). Caption rules unchanged.
7. Do NOT change: posting time (16:00), daily cadence, breaks (the data show no effect).
8. ORIGINALITY (monetization): every reel keeps its own scene, characters and wording; never a word-swapped template.
The hybrid picture test continues (TIL-58/60/62), with the realistic shot used as the answer-first frame 0.

**Production run 1 Jan 2027 (16:08 EET):** guard published TIL-57 on time (exec 6938d3e2…, 16:00:08, 5 ops; FB 9d9510f7…); nothing sent. Guard capture 1 Jan 15:02 CET: TIL-56 (B2 ice on wood vs metal, bet #4) 24 h reach 264 = 0.49× the 539 rolling median (54 reels), views 335, hook hold 52.7 %, watch 8.0 s = 53 %, 0 sends, YT 1,334 (best YT of the recovery run); TIL-54 73 h 372 (flat); TIL-49 7 d 116 (final). Last-20 median 408 IG views / 335 reach → hit bar 1,223 IG views; no hit since 13 Dec. IG 7 followers, YT 12 subs; views ≈ 99,100 (IG 48,271 + YT 50,868). Store 250779 pruned (48 rows, 110 left). Findings: (1) the four bet reels TIL-53..56 held 49.5–57.5 % and reached 0.2–0.65× median — consistent with v5's diagnosis that the bet costs the first second; (2) YouTube now runs ≈ 3–5× IG on the BASE kitchen reels (TIL-56 1,334 vs 335) — kitchen physics travels on YT regardless of the IG opening; (3) the 3 Jan reach gate (median TIL-52..58 ≥ 1,000) stands at 264 on 5 reels → FAIL expected; report with the v5 read at the gate. Applied Playbook v5 unchanged: TIL-58 "What if you put ice in salt water?" built into READY — first HYBRID reel: realistic Higgsfield seedance_2_5 shot (15 credits, no regeneration) for 0–2 s and the loop tail (tap glass: blue meltwater plunging; salt glass: blue layer floating, cube big), Blender explanation (sinking drops + warm water rising; cold lid; road salt kicker). Lesson: 3D labels above the glasses land in the title band in close-ups → hide them there (cost a 206-frame re-render). TOMORROW binds V4 penny from a skyscraper (TIL-59, all-Blender control).

## NEXT BUILD INSTRUCTION — PLAYBOOK v5.1 HOOK RULES (Claudio 2 Jan 2027 11:45 CET, chat: 3-level hook guide — visual, on-screen text, spoken line)
Adds to PLAYBOOK v5 ANSWER-FIRST (all v5 rules and standing rules stay; where v5.1 is more specific, v5.1 wins). Applies from the next build (TIL-59) to every reel, hybrid slots included.
1. VISUAL, frame 0: already IN MOTION (the action is happening: pouring, sinking, falling, floating, melting). Never a still set or a camera waiting to start. Show the RESULT / strangest moment first (v5 rule 2).
2. CUT at 1.5–2.0 s: a hard cut or a quick push-in/zoom between 1.5 and 2.0 s to re-trigger attention (then normal pacing).
3. ON-SCREEN TEXT from frame 0: title + answer pill together ≤ 8 words, high contrast, readable in < 1 s, inside the safe zone (x 120–900, y 190–1300; nothing in the right icon column or the bottom caption area). The text must NOT repeat line 1 word for word: it sums up the promise or adds one specific number (e.g. voice "Salty water melts ice slower." / pill "LASTS 2× LONGER").
4. SPOKEN LINE 1: no intro, no greeting, straight to the point, ≤ 6 words, answer-first. Use one of these patterns and log which in brief.md: (a) mistake/negation ("Stop putting ice in salt water."), (b) secret ("Nobody tells you your …"), (c) contrarian ("[famous belief] is wrong."), (d) direct target ("If you … , watch this."), (e) result + number ("Twice as thick. Same speed.").
5. SOUND AT 0:00: the first sound (an SFX hit or music) starts at exactly 0.000 s; the voice starts at 0.05 s (config.py START = 0.05, changed 2 Jan); trim any breath or silence before it and keep GAP 0.20 between lines.
QA additions: frame 0 is moving (frame 0 ≠ frame 3); a cut or push-in lands between frames 36 and 48; title + pill ≤ 8 words and ≠ line 1; the first audio sample above −40 dBFS is at ≤ 0.02 s.
Measure: hook hold at 24 h (target ≥ 62 %, v5 bet reels 49.5–57.5 %); judge together with v5 after TIL-66.

**Production run 2 Jan 2027 (16:08 EET):** guard published TIL-58 on time (exec 5f2db216…, 16:00:07, FB c47c625d…); nothing sent. Guard capture 2 Jan 15:02 CET: TIL-57 (v5 reel 1, Dead Sea, answer-first) 24 h reach 798 = 1.44× the 556 rolling median, views 985 = 2.4× the last-20 median 408 (hit bar 1,223: no hit), hook hold 60.8 % (bet reels 49.5–57.5 %), watch 7.9 s = 53 %, 0 sends, YT 1,277; TIL-55 72 h 127 (final); TIL-50 7 d 211 (final). IG 7 followers, YT 12 subs; views ≈ 101,600 (IG 49,256 + YT 52,352). Findings: (1) answer-first recovered 3–11 pts of hook hold on its first reel and the best reach since TIL-52 — n = 1, retest across TIL-58..66; (2) sends stay at 0 on every format — the share line alone does not create a reason to send; myth-busts people have argued about (penny) are the next test; (3) YT holds ≈ 1,250–1,350 on the last four reels regardless of the IG opening. Applied v5 + v5.1 unchanged: TIL-59 "A falling penny can't kill you." (pattern c) built into READY — frame 0 = penny landing on a physicist's forehead, hard cut at 1.65 s to a follow-cam fall down a 120 m tower with a live speed readout that stops at 40 km/h past a red 15 m band, bars 40 vs 335 km/h, kicker "It bounced off."; all-Blender control, 0 credits. TOMORROW binds B4 egg in salty water (V6 held: contested).
