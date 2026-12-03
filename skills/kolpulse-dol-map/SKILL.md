---
name: kolpulse-dol-map
description: Use when a medical-affairs, brand or agency user wants a KOL Pulse map of the digital opinion leaders (DOLs) in an oncology area - the physicians who post most about a tumor type, drug class or set of trials at one or more meetings, what each focuses on, how they posted in their own words, and their Open Payments context - for example "who are the DOLs in ALK+ lung cancer", "map the myeloma oncologists active on X at ASH 2026", "digital opinion leaders for ADCs in breast". Needs a full KOL Pulse account. For one physician use kolpulse-msl-prep or the kol-brief playbook.
allowed-tools:
  - mcp__plugin_kolpulse_kolpulse-discovery__kolpulse_guide
  - mcp__plugin_kolpulse_kolpulse-discovery__suggest_conferences
  - mcp__plugin_kolpulse_kolpulse-discovery__set_corpus
  - mcp__plugin_kolpulse_kolpulse-discovery__trial_kols
  - mcp__plugin_kolpulse_kolpulse-discovery__kol_profile
  - mcp__plugin_kolpulse_kolpulse-discovery__kol_posts
  - Read
---

# KOL Pulse DOL map

A shortlist of the physicians leading the public conversation in one area, built from who actually posted about
the trials, with each person's focus and words. It identifies active voices; it does not score influence.

Read [skill-rules.md](../kolpulse-discovery/skill-rules.md) first. Load the `trial-kol-map` playbook with
`kolpulse_guide`. This needs a full account; on a free account say so and stop.

## Ask first
- The area: a tumor type, a drug class from [drug-classes.md](../kolpulse-discovery/drug-classes.md), or named
  trials. Turn it into a trial list from those files and confirm it.
- The meetings: one, or several (default: the two most recent from `suggest_conferences` for that disease). Each
  meeting is counted separately.
- How many physicians (default 15) and whether to include patient advocates (default no).

## Steps
1. Per meeting, validate the tag with `set_corpus`, then `trial_kols` (trial, corpus) for each trial.
2. Per physician: curated posts and trials posted on, per meeting. Keep only physician categories unless the user
   asked for advocates (label them).
3. Rank by number of trials posted on, then posts. This favours physicians who cover the area broadly over those
   who posted many times on one trial; say so.
4. For the top N: `kol_profile` (institution, country, focus tags, Open Payments state), then `kol_posts` on their
   most-posted trial in the area to pick one representative post, quoted whole.
5. Group the shortlist by what they post about (for example "sequencing ADCs", "ctDNA-guided therapy"), from their
   tags and posts. A group needs two physicians.

## Output
1. Header: area, trials included, meetings, accounts counted, date prepared.
2. Shortlist table: rank | name, @handle | institution, country | trials posted on | posts (per meeting) | top
   trials | Open Payments chip as returned.
3. One card per physician: focus in their own tags, one post quoted whole with link, conference and date.
4. Focus groups, each with the physicians in it.
5. Method note: "Ranked by curated KOL Pulse posts on these trials at these meetings. Not an influence score;
   X posts only." Then the plain-language line from skill-rules.md.

No contact details, no outreach advice, no guesses about relationships or advisory roles. Offer an .xlsx of the
shortlist if the host supports it.
