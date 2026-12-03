---
name: kolpulse-congress-debrief
description: Use when a medical-affairs, medical-insights or competitive-intelligence user (or an agency serving one) wants a KOL Pulse post-congress reaction report on several named trials at ONE oncology or hematology meeting - one sourced document with a summary table, physicians' posts quoted whole with links, Open Payments context and a gaps section - for example "debrief my team on ESMO 2026 for DESTINY-Breast09, SERENA-6 and EMBER-3", "KOL reaction report for ASH 2026, myeloma trials", "what did experts say at SABCS about our trials". For one trial use kolpulse-discovery; for a whole-meeting overview use kolpulse-conference-digest.
allowed-tools:
  - mcp__plugin_kolpulse_kolpulse-discovery__kolpulse_guide
  - mcp__plugin_kolpulse_kolpulse-discovery__suggest_conferences
  - mcp__plugin_kolpulse_kolpulse-discovery__set_corpus
  - mcp__plugin_kolpulse_kolpulse-discovery__oe_check
  - mcp__plugin_kolpulse_kolpulse-discovery__trial_posts
  - mcp__plugin_kolpulse_kolpulse-discovery__trial_kols
  - Read
---

# KOL Pulse congress reaction debrief

A report a medical-affairs or CI team can circulate after a meeting: what physicians posted about the trials they
care about, in their own words, with sources. It reports reaction; it does not interpret the data or rank trials.

Read [skill-rules.md](../kolpulse-discovery/skill-rules.md) first. Load the `trial-briefing` playbook with
`kolpulse_guide` (`trial-kol-map` on a full account).

## Ask first
- The meeting (or a tumor type to pick one with `suggest_conferences`). One meeting per debrief.
- The trials: 1 to 10 names. If none are given, offer the meeting's featured trials from the "Trials featured on
  each conference page" table in [public-index.md](../kolpulse-discovery/public-index.md); never invent a list.
- The audience (default medical affairs). It changes the opening line only, never the content.

## Steps
1. Validate the conference with `set_corpus`; pass the same tag to every later call.
2. Confirm the trial list in one line, then go.
3. Per trial: `oe_check` (trial, corpus) for quotes, status block, Open Payments and coverage. If it returns fewer
   than three quotes, page `trial_posts` (corpus filter, physicians) for more. On a full account add `trial_kols`
   (corpus) for the leading voices.
4. If quotes on a trial clearly disagree, name the two positions using only the posts' own words. If they don't,
   write "The posts examined do not show a split." Never invent the other side.
5. Check the draft against skill-rules.md before sending.

## Output
1. Title: "[Meeting] reaction debrief" and one line: conference, date prepared, trials covered.
2. How to read this (two lines): physicians' posts curated by KOL Pulse for this one meeting; counts are curated
   posts, not all posts on X.
3. Summary table, one row per trial: trial (page link from the index) | status with "as of" date | posts in corpus |
   posts examined | physicians quoted | Open Payments states shown. Values copied from tool output.
4. One section per trial: status line, leading voices, two to five posts quoted whole with links and dates, the
   split line, coverage.
5. Gaps: trials with no posts ("no curated posts", not "no discussion"), sampled trials, missing lookups, drug names
   that returned nothing (ask for the trial name; drug-name lookup is not available yet).
6. The plain-language line from skill-rules.md.

Offer a .docx (report) or .xlsx (summary table plus a quotes sheet) if the host can create files. Never describe a
result as positive, negative or practice-changing in your own words, and never say one trial beat another.
