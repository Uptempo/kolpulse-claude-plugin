---
name: kolpulse-kol-compare
description: Use when the user wants to compare two to four oncology KOLs side by side from KOL Pulse - institution, focus by trial and conference, how much they posted, what they said about shared trials in their own words, and Open Payments context - as a table that can go into a deck or spreadsheet, for example "compare @StephenVLiu and @BalazsHalmosMD on lung trials", "side-by-side of these three myeloma KOLs for our advisory planning", "which of these KOLs has posted on DESTINY-Breast09". Needs a full KOL Pulse account. For one physician use kolpulse-msl-prep; to find KOLs use kolpulse-dol-map.
allowed-tools:
  - mcp__plugin_kolpulse_kolpulse-discovery__kolpulse_guide
  - mcp__plugin_kolpulse_kolpulse-discovery__kol_profile
  - mcp__plugin_kolpulse_kolpulse-discovery__kol_posts
  - Read
---

# KOL Pulse KOL compare

Two to four physicians laid out on the same rows, so a team can see who covers what, using only what KOL Pulse
holds about their public posts.

Read [skill-rules.md](../kolpulse-discovery/skill-rules.md) first. Load the `kol-brief` playbook with
`kolpulse_guide`. This needs a full account; on a free account say so and stop.

## Ask first
- The physicians: two to four names or X handles. Resolve each handle before going on; if one isn't in KOL Pulse,
  say so and compare the rest. Never search X.
- An optional focus: a trial, a drug class from [drug-classes.md](../kolpulse-discovery/drug-classes.md) or a
  conference.

## Steps
1. `kol_profile` for each: category, institution, country, Open Payments state, posts by conference and by tag.
2. Find shared ground: trials and conferences more than one of them posted on. With a focus, use the focus trials.
3. For each shared trial (up to five), `kol_posts` (tag) for each physician and pick one post each, quoted whole.
4. Note trials in the focus area that one physician posted on and another didn't, without guessing why.

## Output
1. Comparison table, one column per physician: @handle | category | institution, country | total curated posts |
   conferences covered | top five trial tags with counts | Open Payments chip as returned.
2. Shared trials: per trial, each physician's post quoted whole with link, conference and date.
3. Coverage differences: focus trials each one did and didn't post on.
4. The plain-language line from skill-rules.md.

No scores, no ranking of the people, no contact details, no claims about relationships, advisory roles or motives.
A missing Open Payments record is "no CMS record found", not $0. Offer an .xlsx or a one-slide table if the host
supports it.
