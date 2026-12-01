---
name: kolpulse-class-sentiment
description: Use when the user wants to compare oncologists' sentiment across several trials in one drug class or category from KOL Pulse - for example "compare KOL sentiment on the ALK+ TKI trials", "how do physicians feel about TROP2 ADCs vs HER2 ADCs at ESMO 2026", "sentiment across the KRAS G12C trials" - scored with one rubric and charted side by side. Compares physician sentiment only, never efficacy across trials. For one trial use kolpulse-trial-sentiment.
allowed-tools:
  - mcp__plugin_kolpulse_kolpulse-discovery__kolpulse_guide
  - mcp__plugin_kolpulse_kolpulse-discovery__suggest_conferences
  - mcp__plugin_kolpulse_kolpulse-discovery__set_corpus
  - mcp__plugin_kolpulse_kolpulse-discovery__trial_posts
  - mcp__plugin_kolpulse_kolpulse-discovery__trial_kols
  - mcp__plugin_kolpulse_kolpulse-discovery__oe_check
  - Read
---

# KOL Pulse class sentiment

Same rubric, every trial in a class, one conference at a time, side by side.

Read [skill-rules.md](../kolpulse-discovery/skill-rules.md) and
[sentiment-rubrics.md](../kolpulse-discovery/sentiment-rubrics.md) first. Load the `trial-kol-map` playbook with
`kolpulse_guide` (`trial-briefing` on a free account; then `trial_kols` is unavailable, so skip voice ranking).

## Steps
1. **Class.** Find it in [drug-classes.md](../kolpulse-discovery/drug-classes.md) (e.g. "ALK TKI", "ADC: TROP2").
   Show the user the trials found, including the tumor type and setting, and let them drop or add trials before
   any calls. Classes are navigation groupings, so say when a trial is in the class for one arm only (e.g. a
   combination). If the class isn't listed, build the list from the index's Drugs column and say it was built ad hoc.
2. **Rubric.** As in kolpulse-trial-sentiment: the user's rubric, a saved one, or the default. One rubric and
   version for the whole comparison.
3. **Conference.** Ask for one conference, or "each conference separately". Never pool two conferences in one
   number or chart.
4. **Collect** with `trial_posts` (physicians, corpus filter) for each trial; up to 50 posts per trial per
   conference, and report the count read vs `matchingPosts`. Trials with under 5 posts: show them, flagged
   "too few posts to compare".
5. **Classify** each post as kolpulse-trial-sentiment does, with evidence phrases.

## Output
1. Header: class, trials, conference, rubric + version, posts per trial.
2. Comparison table: trial · setting · regulatory status (from its page block, with checked date: FDA-approved use
   vs investigational kept apart) · n · stance shares · share with design critique · safety concern · practice intent.
3. Two or three representative posts per trial, quoted whole with links.
4. Charts per sentiment-rubrics.md: stacked bars per trial (one conference per chart) and a KOL x trial heatmap.
5. What differs between trials in words, about sentiment only. Never compare efficacy figures across trials and
   never rank the drugs.
6. The plain-language line from skill-rules.md.

Differences in post volume reflect conference timing and curation, not drug quality; say so once.
