---
name: kolpulse-competitor-brief
description: Use when a competitive-intelligence, medical-insights or brand-strategy user wants a KOL Pulse side-by-side of how physicians reacted to their own trial and competitors' trials at ONE oncology or hematology meeting - posts, voices, criticism and Open Payments context per trial, with no verdict on who won - for example "how did KOLs react to our trial vs the competitor's at ESMO 2026", "SERENA-6 vs EMBER-3 reaction at SABCS", "competitive congress debrief for the ADC class at WCLC". For a whole drug class across trials use kolpulse-class-sentiment; for the pipeline view use kolpulse-landscape.
allowed-tools:
  - mcp__plugin_kolpulse_kolpulse-discovery__kolpulse_guide
  - mcp__plugin_kolpulse_kolpulse-discovery__suggest_conferences
  - mcp__plugin_kolpulse_kolpulse-discovery__set_corpus
  - mcp__plugin_kolpulse_kolpulse-discovery__oe_check
  - mcp__plugin_kolpulse_kolpulse-discovery__trial_posts
  - mcp__plugin_kolpulse_kolpulse-discovery__trial_kols
  - Read
---

# KOL Pulse competitor reaction brief

The competitive slice of a congress debrief: the same questions asked of each trial, answered with physicians' own
words, laid side by side. It compares reception, never efficacy.

Read [skill-rules.md](../kolpulse-discovery/skill-rules.md) first. Load the `trial-kol-map` playbook with
`kolpulse_guide` (`trial-briefing` on a free account).

## Ask first
- The meeting. One meeting per brief; a second meeting is a second brief.
- "Your" trial(s) and the competitor trial(s), by trial name. If the user names drugs or a class, find the trials in
  [drug-classes.md](../kolpulse-discovery/drug-classes.md) and confirm them; drug-name lookup in the tools is not
  available yet.

## Steps
1. Validate the conference with `set_corpus`.
2. Per trial: `oe_check` (trial, corpus); `trial_kols` (corpus) on a full account; page `trial_posts` (corpus,
   physicians) until you have read every post or 50, and say which.
3. Per trial, sort the posts you read into what physicians praised, questioned and asked for next, each item backed
   by at least one quoted post. Use the posts' own words; label anything else a summary.
4. Note physicians who posted on more than one of the trials and quote them for each, since their comparisons
   carry the most weight. Don't infer a preference they didn't state.

## Output
1. Header: meeting, trials (yours first), date prepared, coverage per trial.
2. Side-by-side table: trial | status with "as of" date (approved and investigational uses apart) | posts in corpus |
   physicians posting | leading voices | main praise (short summary) | main questions (short summary).
3. Per trial: praise, questions and asks, each with posts quoted whole and linked.
4. Physicians who compared the trials directly, in their own words.
5. Open Payments chips as returned, neutral wording; "no CMS record found" is not $0.
6. Gaps and the plain-language line from skill-rules.md.

Post counts describe how much curated discussion there was, not which trial is better. Never write "won", "beat",
"outperformed" or "stronger data", and never build a cross-trial efficacy table.
